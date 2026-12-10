"""Run: pytest -q   (SQLite)   or   DATABASE_URL=postgresql://... pytest -q   (Postgres; empties the tables)"""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("SQLITE_PATH", os.path.join(tempfile.mkdtemp(), "t.db"))

from datetime import date, timedelta
import pytest
from fastapi.testclient import TestClient
import main
from tariff import domestic_bill

PW = "Correct-horse-42"


@pytest.fixture(scope="module")
def apps():
    with TestClient(main.app) as a, TestClient(main.app) as b:
        with main.db() as con:
            for t in ("bills", "meters", "sessions", "users"):
                con.q(f"DELETE FROM {t}")
        yield a, b


def signup(c, email, name="Asha", pw=PW):
    return c.post("/api/auth/signup", json={"name": name, "email": email, "password": pw})


# ---------------------------------------------------------------- calculator
@pytest.mark.parametrize("units,total", [
    (0, 0), (150, 0), (200, 0), (201, 5), (250, 235), (400, 940), (500, 1570),
    (501, 2048), (627, 3135), (727, 4080), (1200, 9180),
])
def test_calculator(units, total):
    assert domestic_bill(units)["total"] == total


def test_calc_endpoint_is_public(apps):
    a, _ = apps
    r = a.get("/api/calc?units=627")
    assert r.status_code == 200 and r.json()["total"] == 3135
    assert a.get("/api/calc?units=-1").status_code == 422
    assert a.get("/api/calc?units=abc").status_code == 422
    lines = r.json()["lines"]
    assert sum(l["amount"] for l in lines) == pytest.approx(3135.15)


# ---------------------------------------------------------------- accounts
def test_public_files_and_headers(apps):
    a, _ = apps
    for p in ("/", "/app.js", "/styles.css", "/sw.js", "/manifest.webmanifest", "/icon-192.png"):
        r = a.get(p)
        assert r.status_code == 200, p
        assert r.headers["x-content-type-options"] == "nosniff"
        assert "script-src 'self'" in r.headers["content-security-policy"]
    for p in ("/main.py", "/auth.py", "/wattwise.db", "/requirements.txt", "/docs", "/openapi.json"):
        assert a.get(p).status_code == 404, p
    assert a.get("/api/dashboard").headers["cache-control"] == "no-store"


def test_signup_login_logout(apps):
    a, _ = apps
    assert a.get("/api/me").status_code == 401
    assert a.get("/api/dashboard").status_code == 401
    r = signup(a, "  Asha@Example.com ")
    assert r.status_code == 200 and r.json() == {"name": "Asha", "email": "asha@example.com"}
    cookie = r.headers["set-cookie"].lower()
    assert "httponly" in cookie and "samesite=lax" in cookie
    assert a.get("/api/me").json()["email"] == "asha@example.com"

    with main.db() as con:
        h = con.q("SELECT password_hash FROM users").fetchone()["password_hash"]
    assert h.startswith("scrypt$") and PW not in h

    assert a.post("/api/auth/logout").status_code == 200
    assert a.get("/api/me").status_code == 401
    bad = a.post("/api/auth/login", json={"email": "asha@example.com", "password": "wrong-pass-1"})
    unknown = a.post("/api/auth/login", json={"email": "nobody@example.com", "password": PW})
    assert bad.status_code == unknown.status_code == 401
    assert bad.json() == unknown.json() == {"detail": "bad_credentials"}
    ok = a.post("/api/auth/login", json={"email": "ASHA@example.com", "password": PW})
    assert ok.status_code == 200 and a.get("/api/me").status_code == 200


def test_signup_validation(apps):
    a, b = apps
    assert signup(b, "asha@example.com").json() == {"detail": "email_exists"}
    assert signup(b, "not-an-email").json() == {"detail": "bad_email"}
    assert signup(b, "x@example.com", pw="short").json() == {"detail": "weak_password"}
    assert signup(b, "x@example.com", pw="password123").json() == {"detail": "weak_password"}
    assert signup(b, "x@example.com", name="   ").status_code == 422
    assert b.get("/api/me").status_code == 401


def test_login_rate_limit(apps):
    a, _ = apps
    for _ in range(5):
        assert a.post("/api/auth/login", json={"email": "lock@example.com", "password": "nope-nope-1"}).status_code == 401
    r = a.post("/api/auth/login", json={"email": "lock@example.com", "password": "nope-nope-1"})
    assert r.status_code == 429 and r.json() == {"detail": "too_many_attempts"}


# ---------------------------------------------------------------- data
def test_meters_bills_and_isolation(apps):
    a, b = apps
    assert signup(b, "ravi@example.com", name="Ravi").status_code == 200
    n = "00000000001"

    mid = a.post("/api/meters", json={"name": "Shop", "sc_no": n}).json()["id"]
    assert a.post("/api/meters", json={"name": "Dup", "sc_no": n}).json() == {"detail": "sc_exists"}
    assert a.post("/api/meters", json={"name": "x", "sc_no": "12ab"}).status_code == 422
    # another user may use the same SC number
    bmid = b.post("/api/meters", json={"name": "Home", "sc_no": n}).json()["id"]
    assert bmid != mid

    old = f"Electricity charges of Rs.1450 for 310 units for SC.No. {n} is due on 05/10/2026. -TANGEDCO"
    soon = date.today() + timedelta(days=3)
    new = f"Electricity charges of Rs.1980 for 405 units for SC.No. {n} is due on {soon:%d/%m/%Y}. -TANGEDCO"
    assert a.post("/api/sms", json={"text": old}).json()[0]["status"] == "saved"
    assert a.post("/api/sms", json={"text": new}).json()[0]["status"] == "saved"
    assert a.post("/api/sms", json={"text": new}).json()[0]["status"] == "already_exists"
    paid = f"Payment received for Rs.1450 on 03/10/2026 for SC.No:{n} by Online Ref:X. Subject to reconciliation-TANGEDCO"
    assert a.post("/api/sms", json={"text": paid}).json()[0]["status"] == "marked_paid"
    assert a.post("/api/sms", json={"text": "hello"}).json() == {"detail": "sms_unreadable"}
    assert "sc_no" not in a.post("/api/sms", json={"text": new}).json()[0]

    d = a.get("/api/dashboard").json()
    assert len(d["meters"]) == 1 and d["meters"][0]["summary"]["next_units_estimate"] == 358
    assert d["totals"]["unpaid_count"] == 1 and d["totals"]["unpaid_amount"] == 1980
    assert d["totals"]["next_due"]["meter"] == "Shop"
    # b sees only their own, empty meter
    db_ = b.get("/api/dashboard").json()
    assert [m["name"] for m in db_["meters"]] == ["Home"] and db_["meters"][0]["bills"] == []
    assert b.post("/api/sms", json={"text": new}).json()[0]["status"] == "saved"  # lands in Ravi's meter

    bill_id = next(x["id"] for x in d["meters"][0]["bills"] if x["amount"] == 1980)
    # user b cannot touch user a's data
    assert b.put(f"/api/bills/{bill_id}", json={"amount": 1, "due_date": "2026-12-08"}).status_code == 404
    assert b.delete(f"/api/bills/{bill_id}").status_code == 404
    assert b.post(f"/api/bills/{bill_id}/pay").status_code == 404
    assert b.put(f"/api/bills/{bill_id}/units?units=5").status_code == 404
    assert b.put(f"/api/meters/{mid}", json={"name": "hacked", "sc_no": "99999999"}).status_code == 404
    assert b.delete(f"/api/meters/{mid}").status_code == 404
    assert b.get(f"/api/meters/{mid}/explain").status_code == 404
    assert b.post("/api/bills", json={"meter_id": mid, "amount": 5, "due_date": "2027-01-01"}).status_code == 404
    assert a.get("/api/dashboard").json()["meters"][0]["name"] == "Shop"


def test_edit_and_delete(apps):
    a, _ = apps
    d = a.get("/api/dashboard").json()["meters"][0]
    mid = d["id"]
    bill = next(x for x in d["bills"] if x["amount"] == 1980)

    # add manually, duplicate date rejected
    body = {"meter_id": mid, "amount": 900, "units": 200, "due_date": "2026-12-28"}
    new_id = a.post("/api/bills", json=body).json()["id"]
    assert a.post("/api/bills", json=body).json() == {"detail": "bill_exists"}
    assert a.post("/api/bills", json={**body, "amount": -5, "due_date": "2027-02-01"}).status_code == 422

    # edit: fix amount and units, mark paid, then back to unpaid
    ed = {"amount": 950, "units": 210, "due_date": "2026-12-28", "paid_date": "2026-12-20"}
    assert a.put(f"/api/bills/{new_id}", json=ed).status_code == 200
    row = next(x for x in a.get("/api/dashboard").json()["meters"][0]["bills"] if x["id"] == new_id)
    assert (row["amount"], row["units"], row["paid_date"], row["status"]) == (950, 210, "2026-12-20", "paid")
    assert a.put(f"/api/bills/{new_id}", json={**ed, "paid_date": None}).status_code == 200
    # moving onto another bill's date is rejected
    assert a.put(f"/api/bills/{new_id}", json={**ed, "due_date": bill["due_date"]}).json() == {"detail": "bill_exists"}

    # delete a bill
    assert a.delete(f"/api/bills/{new_id}").status_code == 200
    assert a.delete(f"/api/bills/{new_id}").status_code == 404
    assert a.put(f"/api/bills/{bill['id']}/units?units=0").status_code == 422
    assert a.post(f"/api/bills/{bill['id']}/pay").status_code == 200

    # edit and delete a meter
    assert a.put(f"/api/meters/{mid}", json={"name": "Main shop", "sc_no": "00000000009"}).status_code == 200
    m = a.get("/api/dashboard").json()["meters"][0]
    assert (m["name"], m["sc_hint"]) == ("Main shop", "••••0009")
    extra = a.post("/api/meters", json={"name": "Spare", "sc_no": "00000000010"}).json()["id"]
    assert a.put(f"/api/meters/{extra}", json={"name": "Spare", "sc_no": "00000000009"}).json() == {"detail": "sc_exists"}
    assert a.delete(f"/api/meters/{extra}").status_code == 200
    assert a.delete(f"/api/meters/{extra}").status_code == 404


def test_explain_and_limit(apps):
    a, _ = apps
    mid = a.get("/api/dashboard").json()["meters"][0]["id"]
    a.post("/api/bills", json={"meter_id": mid, "amount": 3135, "units": 627, "due_date": "2026-06-01"})
    a.post("/api/bills", json={"meter_id": mid, "amount": 2000, "units": 400, "due_date": "2026-04-01"})
    for lang, word in (("en", "Usage"), ("ta", "பயன்பாடு"), ("tg", "Usage")):
        d = a.get(f"/api/meters/{mid}/explain?lang={lang}").json()
        assert word in d["headline"] and d["tips"]
    q = "/api/limit-check?start_reading=10000&days_passed=30&limit=500&current_reading="
    assert a.get(q + "10150").json()["status"] == "safe"
    assert a.get(q + "10300").json()["status"] == "warning"
    assert a.get(q + "10600").json()["status"] == "exceeded"
    assert a.get(q + "9000").json() == {"detail": "bad_values"}


def test_delete_account(apps):
    a, b = apps
    assert b.post("/api/me/delete", json={"password": "wrong-pass-1"}).status_code == 403
    assert b.get("/api/me").status_code == 200
    assert b.post("/api/me/delete", json={"password": PW}).status_code == 200
    assert b.get("/api/me").status_code == 401
    assert b.post("/api/auth/login", json={"email": "ravi@example.com", "password": PW}).status_code == 401
    with main.db() as con:
        assert con.q("SELECT COUNT(*) AS n FROM users WHERE email = 'ravi@example.com'").fetchone()["n"] == 0
    # a's data is untouched
    assert a.get("/api/dashboard").json()["meters"][0]["name"] == "Main shop"


def test_password_reset(apps, monkeypatch):
    import mailer
    sent = []
    monkeypatch.setattr(mailer, "configured", lambda: True)
    monkeypatch.setattr(mailer, "public_url", lambda: "https://example.test")
    monkeypatch.setattr(mailer, "send", lambda to, subj, body: sent.append((to, body)) or True)
    for lim in (main.forgot_ip_limiter, main.forgot_email_limiter, main.reset_limiter):
        lim.__init__(lim.limit, lim.window)
    c = apps[0]
    c.cookies.clear()
    signup(c, "reset@example.com")
    assert c.get("/api/auth/features").json() == {"reset_email": True}
    # unknown and known emails get the same answer
    a = c.post("/api/auth/forgot", json={"email": "nobody@example.com"})
    b = c.post("/api/auth/forgot", json={"email": "reset@example.com"})
    assert a.status_code == b.status_code == 200 and a.json() == b.json()
    assert len(sent) == 1 and sent[0][0] == "reset@example.com"
    token = sent[0][1].split("token=")[1].split()[0]
    assert c.post("/api/auth/reset", json={"token": "wrong", "password": "Brand-new-pass-9"}).status_code == 400
    assert c.post("/api/auth/reset", json={"token": token, "password": "password123"}).status_code == 422
    assert c.post("/api/auth/reset", json={"token": token, "password": "Brand-new-pass-9"}).status_code == 200
    assert c.get("/api/me").status_code == 401                      # old sessions are gone
    assert c.post("/api/auth/reset", json={"token": token, "password": "Another-pass-77"}).status_code == 400  # one use
    assert c.post("/api/auth/login", json={"email": "reset@example.com", "password": "Brand-new-pass-9"}).status_code == 200


def test_reset_without_email_setup(apps, monkeypatch):
    import mailer
    monkeypatch.setattr(mailer, "configured", lambda: False)
    c = apps[0]
    c.cookies.clear()
    assert c.get("/api/auth/features").json() == {"reset_email": False}
    assert c.post("/api/auth/forgot", json={"email": "x@example.com"}).json() == {"status": "ok"}


def test_export_csv_and_watch(apps):
    c = apps[0]
    c.cookies.clear()
    signup(c, "csv@example.com")
    m = c.post("/api/meters", json={"name": "=cmd", "sc_no": "123456789"}).json()
    for due, u, amt in ((date.today() + timedelta(days=3), 540, 2700), (date.today() - timedelta(days=50), 520, 2500)):
        assert c.post("/api/bills", json={"meter_id": m["id"], "amount": amt, "units": u, "due_date": due.isoformat()}).status_code == 200
    r = c.get("/api/export.csv")
    assert r.status_code == 200 and "attachment" in r.headers["content-disposition"]
    assert "'=cmd" in r.text and "2700" in r.text
    d = c.get("/api/dashboard").json()["meters"][0]
    assert d["watch"]["level"] == "over" and d["watch"]["jump"] == 478
    c.cookies.clear()
    assert c.get("/api/export.csv").status_code == 401
