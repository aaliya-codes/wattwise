"""Run: pytest -q   (SQLite)   or   DATABASE_URL=postgresql://... pytest -q   (Postgres)"""
import os, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
os.environ.setdefault("SQLITE_PATH", os.path.join(tempfile.mkdtemp(), "t.db"))
os.environ["APP_KEY"] = "secret"

import pytest
from fastapi.testclient import TestClient
import main

H = {"X-Key": "secret"}


@pytest.fixture(scope="module")
def c():
    with TestClient(main.app) as client:
        with main.db() as con:
            con.q("DELETE FROM bills"); con.q("DELETE FROM meters")
        yield client


def test_auth(c):
    assert c.get("/api/dashboard").status_code == 401
    assert c.get("/api/dashboard", headers={"X-Key": "nope"}).status_code == 401
    assert c.get("/api/ping", headers=H).status_code == 200
    assert c.get("/").status_code == 200            # app shell is public
    assert c.get("/sw.js").status_code == 200
    assert c.get("/manifest.webmanifest").status_code == 200


def test_flow(c):
    n = "00000000001"
    assert c.post("/api/meters", json={"name": "Kadai", "sc_no": n}, headers=H).status_code == 200
    assert c.post("/api/meters", json={"name": "Dup", "sc_no": n}, headers=H).json()["detail"] == "sc_exists"
    assert c.post("/api/meters", json={"name": "x", "sc_no": "12ab"}, headers=H).status_code == 422

    old = f"Electricity charges of Rs.1450 for 310 units for SC.No. {n} is due on 05/10/2026. -TANGEDCO"
    new = f"Electricity charges of Rs.1980 for 405 units for SC.No. {n} is due on 08/12/2026. -TANGEDCO"
    r = c.post("/api/sms", json={"text": old}, headers=H).json()
    assert r[0]["status"] == "saved" and r[0]["units"] == 310
    assert "sc_no" not in r[0]
    assert c.post("/api/sms", json={"text": new}, headers=H).json()[0]["status"] == "saved"
    assert c.post("/api/sms", json={"text": new}, headers=H).json()[0]["status"] == "already_exists"
    paid = f"Payment received for Rs.1450 on 03/10/2026 for SC.No:{n} by Online Ref:X. Subject to reconciliation-TANGEDCO"
    assert c.post("/api/sms", json={"text": paid}, headers=H).json()[0]["status"] == "marked_paid"
    assert c.post("/api/sms", json={"text": paid}, headers=H).json()[0]["status"] == "no_matching_bill"
    assert c.post("/api/sms", json={"text": "hello"}, headers=H).json()["detail"] == "sms_unreadable"
    other = new.replace(n, "99999999999")
    assert c.post("/api/sms", json={"text": other}, headers=H).json()[0]["status"] == "add_meter_first"

    d = c.get("/api/dashboard", headers=H).json()["meters"][0]
    assert d["sc_hint"] == "••••0001" and "sc_no" not in d
    s = d["summary"]
    assert (s["last_units"], s["next_units_estimate"], s["next_amount_rough"]) == (405, 358, 1715)
    assert [b["status"] for b in d["bills"]] == [b["status"] for b in d["bills"]]
    unpaid = [b for b in d["bills"] if not b["paid_date"]]
    assert len(unpaid) == 1 and unpaid[0]["amount"] == 1980


def test_manual_units_pay_delete(c):
    mid = c.get("/api/dashboard", headers=H).json()["meters"][0]["id"]
    body = {"meter_id": mid, "amount": 900, "due_date": "2026-12-28"}
    assert c.post("/api/bills", json=body, headers=H).status_code == 200
    assert c.post("/api/bills", json=body, headers=H).json()["detail"] == "bill_exists"
    assert c.post("/api/bills", json={**body, "meter_id": 9999, "due_date": "2027-01-01"}, headers=H).status_code == 404
    assert c.post("/api/bills", json={**body, "amount": -5, "due_date": "2027-02-01"}, headers=H).status_code == 422

    bills = c.get("/api/dashboard", headers=H).json()["meters"][0]["bills"]
    bid = next(b["id"] for b in bills if b["amount"] == 900)
    assert c.put(f"/api/bills/{bid}/units?units=0", headers=H).status_code == 422
    assert c.put(f"/api/bills/{bid}/units?units=200", headers=H).status_code == 200
    assert c.post(f"/api/bills/{bid}/pay", headers=H).status_code == 200
    assert c.post(f"/api/bills/{bid}/pay", headers=H).status_code == 404


def test_explain_and_limit(c):
    mid = c.get("/api/dashboard", headers=H).json()["meters"][0]["id"]
    for lang, word in (("en", "Usage"), ("ta", "பயன்பாடு"), ("tg", "Usage")):
        d = c.get(f"/api/meters/{mid}/explain?lang={lang}", headers=H).json()
        assert word in d["headline"] and d["tips"]
    q = "/api/limit-check?start_reading=10000&days_passed=30&limit=500&current_reading="
    assert c.get(q + "10150", headers=H).json()["status"] == "safe"
    assert c.get(q + "10300", headers=H).json()["status"] == "warning"
    assert c.get(q + "10600", headers=H).json()["status"] == "exceeded"
    assert c.get(q + "9000", headers=H).json()["detail"] == "bad_values"
    assert c.get(q.replace("days_passed=30", "days_passed=0") + "10100", headers=H).status_code == 422


def test_delete_meter(c):
    mid = c.get("/api/dashboard", headers=H).json()["meters"][0]["id"]
    assert c.delete(f"/api/meters/{mid}", headers=H).status_code == 200
    assert c.delete(f"/api/meters/{mid}", headers=H).status_code == 404
    assert c.get("/api/dashboard", headers=H).json()["meters"] == []
