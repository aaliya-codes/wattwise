import os
import secrets
import sqlite3
from contextlib import asynccontextmanager, contextmanager
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException, Query
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from alerts import due_status, limit_status
from explain import explain
from sms_parser import parse_sms
from stats import summary

DATABASE_URL = os.getenv("DATABASE_URL", "")
SQLITE_PATH = os.getenv("SQLITE_PATH", "wattwise.db")
APP_KEY = os.getenv("APP_KEY", "")
PG = DATABASE_URL.startswith("postgres")
IST = ZoneInfo("Asia/Kolkata")

if PG:
    import psycopg
    from psycopg.rows import dict_row


class Conn:
    """Tiny wrapper so the same SQL (written with ?) runs on SQLite and Postgres."""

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


def init_db():
    pk = "SERIAL PRIMARY KEY" if PG else "INTEGER PRIMARY KEY AUTOINCREMENT"
    real = "DOUBLE PRECISION" if PG else "REAL"
    with db() as con:
        con.q(f"""CREATE TABLE IF NOT EXISTS meters (
            id {pk},
            name TEXT NOT NULL,
            sc_no TEXT NOT NULL UNIQUE)""")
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


def auth(x_key: str = Header(default="")):
    if APP_KEY and not secrets.compare_digest(x_key.encode(), APP_KEY.encode()):
        raise HTTPException(401, "bad_key")


app = FastAPI(title="WattWise", lifespan=lifespan)
api = APIRouter(prefix="/api", dependencies=[Depends(auth)])


class Meter(BaseModel):
    name: str = Field(min_length=1, max_length=40)
    sc_no: str = Field(pattern=r"^\d{5,20}$")


class SMS(BaseModel):
    text: str = Field(min_length=1, max_length=2000)


class ManualBill(BaseModel):
    meter_id: int
    amount: float = Field(gt=0, lt=10_000_000)
    units: int | None = Field(default=None, gt=0, lt=1_000_000)
    due_date: date


def hint(sc_no):
    return "•" * 4 + sc_no[-4:]


@api.get("/ping")
def ping():
    return {"ok": True}


@api.post("/meters")
def add_meter(meter: Meter):
    with db() as con:
        row = con.q(
            "INSERT INTO meters (name, sc_no) VALUES (?, ?) "
            "ON CONFLICT (sc_no) DO NOTHING RETURNING id",
            (meter.name.strip(), meter.sc_no),
        ).fetchone()
    if not row:
        raise HTTPException(409, "sc_exists")
    return {"id": row["id"]}


@api.delete("/meters/{meter_id}")
def delete_meter(meter_id: int):
    with db() as con:
        con.q("DELETE FROM bills WHERE meter_id = ?", (meter_id,))
        cur = con.q("DELETE FROM meters WHERE id = ?", (meter_id,))
        if not cur.rowcount:
            raise HTTPException(404, "not_found")
    return {"status": "deleted"}


@api.post("/sms")
def add_sms(sms: SMS):
    rows = parse_sms(sms.text)
    if not rows:
        raise HTTPException(422, "sms_unreadable")

    results = []
    with db() as con:
        # due SMS first, so a paid SMS in the same paste finds its bill
        for r in sorted(rows, key=lambda r: r["type"] != "due"):
            meter = con.q("SELECT id FROM meters WHERE sc_no = ?", (r["sc_no"],)).fetchone()
            if not meter:
                status = "add_meter_first"
            elif r["type"] == "due":
                row = con.q(
                    "INSERT INTO bills (meter_id, amount, units, due_date) VALUES (?, ?, ?, ?) "
                    "ON CONFLICT (meter_id, due_date) DO NOTHING RETURNING id",
                    (meter["id"], r["amount"], r["units"], r["date"]),
                ).fetchone()
                status = "saved" if row else "already_exists"
            else:
                cur = con.q(
                    "UPDATE bills SET paid_date = ? WHERE id = ("
                    "SELECT id FROM bills WHERE meter_id = ? AND amount = ? "
                    "AND paid_date IS NULL ORDER BY due_date LIMIT 1)",
                    (r["date"], meter["id"], r["amount"]),
                )
                status = "marked_paid" if cur.rowcount else "no_matching_bill"
            results.append({
                "type": r["type"], "amount": r["amount"], "units": r["units"],
                "date": r["date"], "status": status,
            })
    return results


@api.post("/bills")
def add_bill(b: ManualBill):
    with db() as con:
        if not con.q("SELECT id FROM meters WHERE id = ?", (b.meter_id,)).fetchone():
            raise HTTPException(404, "not_found")
        row = con.q(
            "INSERT INTO bills (meter_id, amount, units, due_date) VALUES (?, ?, ?, ?) "
            "ON CONFLICT (meter_id, due_date) DO NOTHING RETURNING id",
            (b.meter_id, b.amount, b.units, b.due_date.isoformat()),
        ).fetchone()
    if not row:
        raise HTTPException(409, "bill_exists")
    return {"id": row["id"]}


@api.put("/bills/{bill_id}/units")
def set_units(bill_id: int, units: int = Query(gt=0, lt=1_000_000)):
    with db() as con:
        cur = con.q("UPDATE bills SET units = ? WHERE id = ?", (units, bill_id))
        if not cur.rowcount:
            raise HTTPException(404, "not_found")
    return {"status": "updated"}


@api.post("/bills/{bill_id}/pay")
def pay_bill(bill_id: int):
    today = datetime.now(IST).date().isoformat()
    with db() as con:
        cur = con.q(
            "UPDATE bills SET paid_date = ? WHERE id = ? AND paid_date IS NULL",
            (today, bill_id),
        )
        if not cur.rowcount:
            raise HTTPException(404, "not_found")
    return {"status": "paid"}


@api.get("/dashboard")
def dashboard():
    today = datetime.now(IST).date()
    with db() as con:
        meters = [dict(r) for r in con.q("SELECT * FROM meters ORDER BY id")]
        bills = [dict(r) for r in con.q("SELECT * FROM bills ORDER BY due_date DESC")]
    by_meter = {m["id"]: [] for m in meters}
    for b in bills:
        by_meter[b["meter_id"]].append(b)

    out = []
    for m in meters:
        mine = by_meter[m["id"]]
        for b in mine:
            b["status"] = "paid" if b["paid_date"] else due_status(b["due_date"], today)
        out.append({
            "id": m["id"], "name": m["name"], "sc_hint": hint(m["sc_no"]),
            "summary": summary(mine), "bills": mine[:12],
        })
    return {"today": today.isoformat(), "meters": out}


@api.get("/meters/{meter_id}/explain")
def meter_explain(meter_id: int, lang: str = "en"):
    with db() as con:
        rows = [dict(r) for r in con.q(
            "SELECT * FROM bills WHERE meter_id = ? ORDER BY due_date DESC", (meter_id,))]
    return explain(rows, lang)


@api.get("/limit-check")
def limit_check(
    start_reading: int = Query(ge=0),
    current_reading: int = Query(ge=0),
    days_passed: int = Query(gt=0, le=62),
    limit: int = Query(gt=0),
):
    if current_reading < start_reading:
        raise HTTPException(422, "bad_values")
    return limit_status(start_reading, current_reading, days_passed, limit)


app.include_router(api)

# Frontend files. Normally they live in ./static; if the repo was uploaded flat
# (all files in one folder) they are served from the project root instead.
# Only this fixed list is ever served, so source code and databases stay private.
BASE = Path(__file__).parent
STATIC_DIR = BASE / "static" if (BASE / "static").is_dir() else BASE
PUBLIC_FILES = {
    "index.html": "text/html; charset=utf-8",
    "sw.js": "application/javascript",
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
    headers = {"Cache-Control": "no-cache"} if name == "sw.js" else None
    return FileResponse(STATIC_DIR / name, media_type=PUBLIC_FILES[name], headers=headers)
