import csv
import io
import os
import sqlite3
from contextlib import asynccontextmanager, contextmanager
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from fastapi import APIRouter, BackgroundTasks, Depends, FastAPI, HTTPException, Query, Request, Response
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel, Field

from alerts import due_status, limit_status
from auth import (DUMMY_HASH, Limiter, check_password, hash_password, new_token,
                  normalize_email, token_hash, verify_password)
import mailer
from explain import explain
from sms_parser import parse_sms
from stats import summary
from tariff import THRESHOLD, domestic_bill

DATABASE_URL = os.getenv("DATABASE_URL", "")
SQLITE_PATH = os.getenv("SQLITE_PATH", "wattwise.db")
PG = DATABASE_URL.startswith("postgres")
IST = ZoneInfo("Asia/Kolkata")
COOKIE = "ww_session"
SESSION_DAYS = 30

if PG:
    import psycopg
    from psycopg.rows import dict_row

login_limiter = Limiter(limit=5, window=15 * 60)      # per email + IP
email_limiter = Limiter(limit=20, window=15 * 60)     # per email, any IP
signup_limiter = Limiter(limit=10, window=60 * 60)    # per IP
delete_limiter = Limiter(limit=5, window=15 * 60)     # per account
forgot_ip_limiter = Limiter(limit=10, window=60 * 60)     # per IP
forgot_email_limiter = Limiter(limit=3, window=60 * 60)   # per email
reset_limiter = Limiter(limit=10, window=15 * 60)         # per IP


# ---------------------------------------------------------------- database
class Conn:
    """Same SQL (written with ?) runs on SQLite and Postgres."""

    def __init__(self, raw):
        self.raw = raw

    def q(self, sql, params=()):
        if PG:
            sql = sql.replace("?", "%s")
        return self.raw.execute(sql, params)


@contextmanager
def db():
    if PG:
        raw = psycopg.connect(DATABASE_URL, row_factory=dict_row)
    else:
        raw = sqlite3.connect(SQLITE_PATH)
        raw.row_factory = sqlite3.Row
        raw.execute("PRAGMA foreign_keys = ON")
    try:
        yield Conn(raw)
        raw.commit()
    except Exception:
        raw.rollback()
        raise
    finally:
        raw.close()


def table_exists(con, name):
    if PG:
        sql = ("SELECT 1 FROM information_schema.tables "
               "WHERE table_schema = current_schema() AND table_name = ?")
    else:
        sql = "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = ?"
    return bool(con.q(sql, (name,)).fetchone())


def column_exists(con, table, col):
    if PG:
        return bool(con.q(
            "SELECT 1 FROM information_schema.columns WHERE table_schema = current_schema() "
            "AND table_name = ? AND column_name = ?", (table, col)).fetchone())
    return any(r["name"] == col for r in con.q(f"PRAGMA table_info({table})").fetchall())


def init_db():
    pk = "SERIAL PRIMARY KEY" if PG else "INTEGER PRIMARY KEY AUTOINCREMENT"
    real = "DOUBLE PRECISION" if PG else "REAL"
    with db() as con:
        if table_exists(con, "meters") and not column_exists(con, "meters", "user_id"):
            print("WattWise: upgrading from the single-user version, old test data is dropped")
            con.q("DROP TABLE IF EXISTS bills")
            con.q("DROP TABLE IF EXISTS meters")
        con.q(f"""CREATE TABLE IF NOT EXISTS users (
            id {pk},
            email TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL)""")
        con.q("""CREATE TABLE IF NOT EXISTS sessions (
            token_hash TEXT PRIMARY KEY,
            user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            expires_at TEXT NOT NULL)""")
        con.q("""CREATE TABLE IF NOT EXISTS password_resets (
            token_hash TEXT PRIMARY KEY,
            user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            expires_at TEXT NOT NULL)""")
        con.q(f"""CREATE TABLE IF NOT EXISTS meters (
            id {pk},
            user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
            name TEXT NOT NULL,
            sc_no TEXT NOT NULL,
            UNIQUE (user_id, sc_no))""")
        con.q(f"""CREATE TABLE IF NOT EXISTS bills (
            id {pk},
            meter_id INTEGER NOT NULL REFERENCES meters(id) ON DELETE CASCADE,
            amount {real} NOT NULL,
            units INTEGER,
            due_date TEXT NOT NULL,
            paid_date TEXT,
            UNIQUE (meter_id, due_date))""")


@asynccontextmanager
async def lifespan(app):
    init_db()
    yield


# ---------------------------------------------------------------- helpers
def now_iso(delta=timedelta(0)):
    return (datetime.now(timezone.utc) + delta).isoformat(timespec="seconds")


def client_ip(request: Request):
    fwd = request.headers.get("x-forwarded-for", "")
    if fwd:
        return fwd.split(",")[0].strip()
    return request.client.host if request.client else "unknown"


def is_https(request: Request):
    return request.url.scheme == "https" or request.headers.get("x-forwarded-proto") == "https"


def start_session(con, request, response, user_id):
    token = new_token()
    con.q("DELETE FROM sessions WHERE expires_at < ?", (now_iso(),))
    con.q("INSERT INTO sessions (token_hash, user_id, expires_at) VALUES (?, ?, ?)",
          (token_hash(token), user_id, now_iso(timedelta(days=SESSION_DAYS))))
    response.set_cookie(COOKIE, token, max_age=SESSION_DAYS * 86400, httponly=True,
                        samesite="lax", secure=is_https(request), path="/")


def current_user(request: Request):
    token = request.cookies.get(COOKIE)
    if not token:
        raise HTTPException(401, "not_logged_in")
    with db() as con:
        row = con.q(
            "SELECT u.id, u.email, u.name FROM sessions s JOIN users u ON u.id = s.user_id "
            "WHERE s.token_hash = ? AND s.expires_at > ?",
            (token_hash(token), now_iso())).fetchone()
    if not row:
        raise HTTPException(401, "not_logged_in")
    return dict(row)


def owned_meter(con, meter_id, user_id):
    row = con.q("SELECT * FROM meters WHERE id = ? AND user_id = ?", (meter_id, user_id)).fetchone()
    if not row:
        raise HTTPException(404, "not_found")
    return dict(row)


def owned_bill(con, bill_id, user_id):
    row = con.q(
        "SELECT b.* FROM bills b JOIN meters m ON m.id = b.meter_id "
        "WHERE b.id = ? AND m.user_id = ?", (bill_id, user_id)).fetchone()
    if not row:
        raise HTTPException(404, "not_found")
    return dict(row)


def hint(sc_no):
    return "•" * 4 + sc_no[-4:]


# ---------------------------------------------------------------- models
class Signup(BaseModel):
    name: str = Field(min_length=1, max_length=40)
    email: str = Field(max_length=254)
    password: str = Field(max_length=128)


class Login(BaseModel):
    email: str = Field(max_length=254)
    password: str = Field(max_length=128)


class Forgot(BaseModel):
    email: str = Field(max_length=254)


class ResetIn(BaseModel):
    token: str = Field(max_length=200)
    password: str = Field(max_length=128)


class PasswordOnly(BaseModel):
    password: str = Field(max_length=128)


class MeterIn(BaseModel):
    name: str = Field(min_length=1, max_length=40)
    sc_no: str = Field(pattern=r"^\d{5,20}$")


class SMS(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


class BillIn(BaseModel):
    meter_id: int
    amount: float = Field(gt=0, lt=10_000_000)
    units: int | None = Field(default=None, gt=0, lt=1_000_000)
    due_date: date


class BillEdit(BaseModel):
    amount: float = Field(gt=0, lt=10_000_000)
    units: int | None = Field(default=None, gt=0, lt=1_000_000)
    due_date: date
    paid_date: date | None = None


# ---------------------------------------------------------------- routers
public = APIRouter(prefix="/api")
private = APIRouter(prefix="/api", dependencies=[Depends(current_user)])


@public.get("/calc")
def calc(units: int = Query(ge=0, le=20000)):
    return domestic_bill(units)


@public.post("/auth/signup")
def signup(body: Signup, request: Request, response: Response):
    ip = client_ip(request)
    if signup_limiter.blocked(ip):
        raise HTTPException(429, "too_many_attempts")
    email = normalize_email(body.email)
    if not email:
        raise HTTPException(422, "bad_email")
    name = body.name.strip()
    if not name:
        raise HTTPException(422, "bad_values")
    if check_password(body.password, email):
        raise HTTPException(422, "weak_password")
    signup_limiter.hit(ip)
    with db() as con:
        row = con.q(
            "INSERT INTO users (email, name, password_hash, created_at) VALUES (?, ?, ?, ?) "
            "ON CONFLICT (email) DO NOTHING RETURNING id",
            (email, name, hash_password(body.password), now_iso())).fetchone()
        if not row:
            raise HTTPException(409, "email_exists")
        start_session(con, request, response, row["id"])
    return {"name": name, "email": email}


@public.post("/auth/login")
def login(body: Login, request: Request, response: Response):
    email = normalize_email(body.email) or ""
    k_ip, k_email = f"{email}|{client_ip(request)}", email or "-"
    if login_limiter.blocked(k_ip) or email_limiter.blocked(k_email):
        raise HTTPException(429, "too_many_attempts")
    with db() as con:
        user = con.q("SELECT * FROM users WHERE email = ?", (email,)).fetchone() if email else None
        ok = verify_password(body.password, user["password_hash"] if user else DUMMY_HASH)
        if not (user and ok):
            login_limiter.hit(k_ip)
            email_limiter.hit(k_email)
            raise HTTPException(401, "bad_credentials")
        login_limiter.reset(k_ip)
        start_session(con, request, response, user["id"])
    return {"name": user["name"], "email": user["email"]}


@public.get("/auth/features")
def features():
    return {"reset_email": mailer.configured() and bool(mailer.public_url())}


@public.post("/auth/forgot")
def forgot(body: Forgot, request: Request, tasks: BackgroundTasks):
    """Always answers the same way, so nobody can use it to find out which emails have accounts."""
    ip = client_ip(request)
    email = normalize_email(body.email)
    if forgot_ip_limiter.blocked(ip):
        raise HTTPException(429, "too_many_attempts")
    forgot_ip_limiter.hit(ip)
    if not (email and mailer.configured() and mailer.public_url()):
        return {"status": "ok"}
    if forgot_email_limiter.blocked(email):
        return {"status": "ok"}
    forgot_email_limiter.hit(email)
    with db() as con:
        user = con.q("SELECT id FROM users WHERE email = ?", (email,)).fetchone()
        if user:
            token = new_token()
            con.q("DELETE FROM password_resets WHERE expires_at < ? OR user_id = ?", (now_iso(), user["id"]))
            con.q("INSERT INTO password_resets (token_hash, user_id, expires_at) VALUES (?, ?, ?)",
                  (token_hash(token), user["id"], now_iso(timedelta(minutes=30))))
            link = f"{mailer.public_url()}/#/reset?token={token}"
            tasks.add_task(mailer.send, email, "Reset your WattWise password",
                           "Open this link within 30 minutes to choose a new password:\n\n" + link +
                           "\n\nIf you did not ask for this, ignore this email. Your password stays the same.")
    return {"status": "ok"}


@public.post("/auth/reset")
def reset_password(body: ResetIn, request: Request):
    ip = client_ip(request)
    if reset_limiter.blocked(ip):
        raise HTTPException(429, "too_many_attempts")
    reset_limiter.hit(ip)
    with db() as con:
        row = con.q("SELECT r.user_id, u.email FROM password_resets r JOIN users u ON u.id = r.user_id "
                    "WHERE r.token_hash = ? AND r.expires_at > ?", (token_hash(body.token), now_iso())).fetchone()
        if not row:
            raise HTTPException(400, "bad_reset_link")
        if check_password(body.password, row["email"]):
            raise HTTPException(422, "weak_password")
        con.q("UPDATE users SET password_hash = ? WHERE id = ?", (hash_password(body.password), row["user_id"]))
        con.q("DELETE FROM password_resets WHERE user_id = ?", (row["user_id"],))
        con.q("DELETE FROM sessions WHERE user_id = ?", (row["user_id"],))
    return {"status": "ok"}


@public.post("/auth/logout")
def logout(request: Request, response: Response):
    token = request.cookies.get(COOKIE)
    if token:
        with db() as con:
            con.q("DELETE FROM sessions WHERE token_hash = ?", (token_hash(token),))
    response.delete_cookie(COOKIE, path="/")
    return {"status": "ok"}


@private.get("/me")
def me(user: dict = Depends(current_user)):
    return {"name": user["name"], "email": user["email"]}


@private.post("/me/delete")
def delete_me(body: PasswordOnly, response: Response, user: dict = Depends(current_user)):
    key = f"del|{user['id']}"
    if delete_limiter.blocked(key):
        raise HTTPException(429, "too_many_attempts")
    with db() as con:
        row = con.q("SELECT password_hash FROM users WHERE id = ?", (user["id"],)).fetchone()
        if not verify_password(body.password, row["password_hash"]):
            delete_limiter.hit(key)
            raise HTTPException(403, "bad_credentials")
        con.q("DELETE FROM bills WHERE meter_id IN (SELECT id FROM meters WHERE user_id = ?)", (user["id"],))
        con.q("DELETE FROM meters WHERE user_id = ?", (user["id"],))
        con.q("DELETE FROM sessions WHERE user_id = ?", (user["id"],))
        con.q("DELETE FROM users WHERE id = ?", (user["id"],))
    response.delete_cookie(COOKIE, path="/")
    return {"status": "deleted"}


# ---- meters
@private.post("/meters")
def add_meter(meter: MeterIn, user: dict = Depends(current_user)):
    with db() as con:
        row = con.q(
            "INSERT INTO meters (user_id, name, sc_no) VALUES (?, ?, ?) "
            "ON CONFLICT (user_id, sc_no) DO NOTHING RETURNING id",
            (user["id"], meter.name.strip(), meter.sc_no)).fetchone()
    if not row:
        raise HTTPException(409, "sc_exists")
    return {"id": row["id"]}


@private.put("/meters/{meter_id}")
def edit_meter(meter_id: int, meter: MeterIn, user: dict = Depends(current_user)):
    with db() as con:
        owned_meter(con, meter_id, user["id"])
        clash = con.q("SELECT id FROM meters WHERE user_id = ? AND sc_no = ? AND id <> ?",
                      (user["id"], meter.sc_no, meter_id)).fetchone()
        if clash:
            raise HTTPException(409, "sc_exists")
        con.q("UPDATE meters SET name = ?, sc_no = ? WHERE id = ?",
              (meter.name.strip(), meter.sc_no, meter_id))
    return {"status": "updated"}


@private.delete("/meters/{meter_id}")
def delete_meter(meter_id: int, user: dict = Depends(current_user)):
    with db() as con:
        owned_meter(con, meter_id, user["id"])
        con.q("DELETE FROM bills WHERE meter_id = ?", (meter_id,))
        con.q("DELETE FROM meters WHERE id = ?", (meter_id,))
    return {"status": "deleted"}


# ---- bills
@private.post("/sms")
def add_sms(sms: SMS, user: dict = Depends(current_user)):
    rows = parse_sms(sms.text)
    if not rows:
        raise HTTPException(422, "sms_unreadable")
    results = []
    with db() as con:
        # due SMS first, so a paid SMS in the same paste finds its bill
        for r in sorted(rows, key=lambda r: r["type"] != "due"):
            meter = con.q("SELECT id FROM meters WHERE user_id = ? AND sc_no = ?",
                          (user["id"], r["sc_no"])).fetchone()
            if not meter:
                status = "add_meter_first"
            elif r["type"] == "due":
                row = con.q(
                    "INSERT INTO bills (meter_id, amount, units, due_date) VALUES (?, ?, ?, ?) "
                    "ON CONFLICT (meter_id, due_date) DO NOTHING RETURNING id",
                    (meter["id"], r["amount"], r["units"], r["date"])).fetchone()
                status = "saved" if row else "already_exists"
            else:
                cur = con.q(
                    "UPDATE bills SET paid_date = ? WHERE id = ("
                    "SELECT id FROM bills WHERE meter_id = ? AND amount = ? "
                    "AND paid_date IS NULL ORDER BY due_date LIMIT 1)",
                    (r["date"], meter["id"], r["amount"]))
                status = "marked_paid" if cur.rowcount else "no_matching_bill"
            results.append({"type": r["type"], "amount": r["amount"], "units": r["units"],
                            "date": r["date"], "status": status})
    return results


@private.post("/bills")
def add_bill(b: BillIn, user: dict = Depends(current_user)):
    with db() as con:
        owned_meter(con, b.meter_id, user["id"])
        row = con.q(
            "INSERT INTO bills (meter_id, amount, units, due_date) VALUES (?, ?, ?, ?) "
            "ON CONFLICT (meter_id, due_date) DO NOTHING RETURNING id",
            (b.meter_id, b.amount, b.units, b.due_date.isoformat())).fetchone()
    if not row:
        raise HTTPException(409, "bill_exists")
    return {"id": row["id"]}


@private.put("/bills/{bill_id}")
def edit_bill(bill_id: int, b: BillEdit, user: dict = Depends(current_user)):
    with db() as con:
        old = owned_bill(con, bill_id, user["id"])
        clash = con.q("SELECT id FROM bills WHERE meter_id = ? AND due_date = ? AND id <> ?",
                      (old["meter_id"], b.due_date.isoformat(), bill_id)).fetchone()
        if clash:
            raise HTTPException(409, "bill_exists")
        con.q("UPDATE bills SET amount = ?, units = ?, due_date = ?, paid_date = ? WHERE id = ?",
              (b.amount, b.units, b.due_date.isoformat(),
               b.paid_date.isoformat() if b.paid_date else None, bill_id))
    return {"status": "updated"}


@private.delete("/bills/{bill_id}")
def delete_bill(bill_id: int, user: dict = Depends(current_user)):
    with db() as con:
        owned_bill(con, bill_id, user["id"])
        con.q("DELETE FROM bills WHERE id = ?", (bill_id,))
    return {"status": "deleted"}


@private.put("/bills/{bill_id}/units")
def set_units(bill_id: int, units: int = Query(gt=0, lt=1_000_000), user: dict = Depends(current_user)):
    with db() as con:
        owned_bill(con, bill_id, user["id"])
        con.q("UPDATE bills SET units = ? WHERE id = ?", (units, bill_id))
    return {"status": "updated"}


@private.post("/bills/{bill_id}/pay")
def pay_bill(bill_id: int, user: dict = Depends(current_user)):
    today = datetime.now(IST).date().isoformat()
    with db() as con:
        owned_bill(con, bill_id, user["id"])
        con.q("UPDATE bills SET paid_date = ? WHERE id = ? AND paid_date IS NULL", (today, bill_id))
    return {"status": "paid"}


# ---- views
@private.get("/dashboard")
def dashboard(user: dict = Depends(current_user)):
    today = datetime.now(IST).date()
    with db() as con:
        meters = [dict(r) for r in con.q("SELECT * FROM meters WHERE user_id = ? ORDER BY id", (user["id"],))]
        bills = [dict(r) for r in con.q(
            "SELECT b.* FROM bills b JOIN meters m ON m.id = b.meter_id "
            "WHERE m.user_id = ? ORDER BY b.due_date DESC", (user["id"],))]
    by_meter = {m["id"]: [] for m in meters}
    for b in bills:
        b["status"] = "paid" if b["paid_date"] else due_status(b["due_date"], today)
        by_meter[b["meter_id"]].append(b)

    out, unpaid = [], []
    for m in meters:
        mine = by_meter[m["id"]]
        unpaid += [{**b, "meter": m["name"]} for b in mine if not b["paid_date"]]
        sm = summary(mine)
        out.append({"id": m["id"], "name": m["name"], "sc_hint": hint(m["sc_no"]), "sc_no": m["sc_no"],
                    "summary": sm, "watch": watch(sm), "bills": mine[:24]})
    upcoming = sorted((b for b in unpaid if b["status"] != "overdue"), key=lambda b: b["due_date"])
    nxt = upcoming[0] if upcoming else None
    return {
        "today": today.isoformat(),
        "meters": out,
        "totals": {
            "meter_count": len(meters),
            "unpaid_count": len(unpaid),
            "unpaid_amount": round(sum(b["amount"] for b in unpaid), 2),
            "overdue_count": sum(1 for b in unpaid if b["status"] == "overdue"),
            "next_due": {"date": nxt["due_date"], "amount": nxt["amount"], "meter": nxt["meter"]} if nxt else None,
        },
    }


def watch(sm):
    """Is the estimated next bill near or above the 500-unit mark where free units drop?"""
    est = sm.get("next_units_estimate")
    if not est:
        return None
    level = "over" if est > THRESHOLD else "near" if est >= THRESHOLD * 0.9 else "safe"
    if level == "safe":
        return None
    jump = domestic_bill(THRESHOLD + 1)["total"] - domestic_bill(THRESHOLD)["total"]
    return {"level": level, "estimate": est, "threshold": THRESHOLD, "jump": jump}


def csv_safe(v):
    v = "" if v is None else str(v)
    return "'" + v if v[:1] in ("=", "+", "-", "@", "\t", "\r") else v


@private.get("/export.csv")
def export_csv(user: dict = Depends(current_user)):
    with db() as con:
        rows = [dict(r) for r in con.q(
            "SELECT m.name AS meter, m.sc_no, b.due_date, b.amount, b.units, b.paid_date "
            "FROM bills b JOIN meters m ON m.id = b.meter_id WHERE m.user_id = ? "
            "ORDER BY m.id, b.due_date DESC", (user["id"],))]
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["meter", "sc_no", "due_date", "amount_rs", "units", "paid_date"])
    for r in rows:
        w.writerow([csv_safe(r["meter"]), csv_safe(r["sc_no"]), r["due_date"], r["amount"],
                    r["units"] or "", r["paid_date"] or ""])
    return Response("\ufeff" + buf.getvalue(), media_type="text/csv; charset=utf-8",
                    headers={"Content-Disposition": 'attachment; filename="wattwise-bills.csv"'})


@private.get("/meters/{meter_id}/explain")
def meter_explain(meter_id: int, lang: str = "en", user: dict = Depends(current_user)):
    with db() as con:
        owned_meter(con, meter_id, user["id"])
        rows = [dict(r) for r in con.q(
            "SELECT * FROM bills WHERE meter_id = ? ORDER BY due_date DESC", (meter_id,))]
    return explain(rows, lang if lang in ("en", "ta") else "en")


@private.get("/limit-check")
def limit_check(start_reading: int = Query(ge=0), current_reading: int = Query(ge=0),
                days_passed: int = Query(gt=0, le=62), limit: int = Query(gt=0)):
    if current_reading < start_reading:
        raise HTTPException(422, "bad_values")
    return limit_status(start_reading, current_reading, days_passed, limit)


# ---------------------------------------------------------------- app
app = FastAPI(title="WattWise", lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)
app.include_router(public)
app.include_router(private)

CSP = ("default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
       "font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self'; "
       "frame-ancestors 'none'; base-uri 'none'; form-action 'self'")


@app.middleware("http")
async def security_headers(request: Request, call_next):
    resp = await call_next(request)
    resp.headers["X-Content-Type-Options"] = "nosniff"
    resp.headers["Referrer-Policy"] = "same-origin"
    resp.headers["Content-Security-Policy"] = CSP
    if is_https(request):
        resp.headers["Strict-Transport-Security"] = "max-age=31536000"
    if request.url.path.startswith("/api/"):
        resp.headers["Cache-Control"] = "no-store"
    return resp


# Frontend files live in ./static, or next to main.py if the repo was uploaded flat.
# Only this fixed list is ever served, so source code and databases stay private.
BASE = Path(__file__).parent
STATIC_DIR = BASE / "static" if (BASE / "static").is_dir() else BASE
PUBLIC_FILES = {
    "index.html": "text/html; charset=utf-8",
    "styles.css": "text/css; charset=utf-8",
    "app.js": "application/javascript; charset=utf-8",
    "sw.js": "application/javascript; charset=utf-8",
    "manifest.webmanifest": "application/manifest+json",
    "icon-192.png": "image/png",
    "icon-512.png": "image/png",
    "icon-maskable-512.png": "image/png",
}


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(STATIC_DIR / "index.html", media_type=PUBLIC_FILES["index.html"])


@app.get("/{name}", include_in_schema=False)
def public_file(name: str):
    if name not in PUBLIC_FILES:
        raise HTTPException(404, "not_found")
    headers = {"Cache-Control": "no-cache"}
    return FileResponse(STATIC_DIR / name, media_type=PUBLIC_FILES[name], headers=headers)
