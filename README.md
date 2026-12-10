# WattWise

Electricity bill tracker for TANGEDCO domestic consumers. English and Tamil.

## Features
- Sign up and log in with email and password. Every user sees only their own data.
- Home: greeting, amount due, overdue count, next due date.
- Meters: add meters, add / edit / delete bills, mark paid, paste a TANGEDCO SMS, "Why did my bill change?".
- Calculator: enter units, get the bi-monthly domestic bill with a slab breakdown.

- Appliance cost: watts x hours gives units and the extra rupees on a bill.
- Trend chart, 500-unit warning on Home, CSV export, calendar reminder (.ics) per unpaid bill.
- Forgot password by email (needs SMTP, see below).

## Tariff accuracy
Domestic tariff only (bi-monthly), checked on 2026-12-08 and matched against two real bills.
Free units: 200 if total units are 500 or fewer, otherwise 100. Commercial and other categories are not supported.
Rates live in `tariff.py`; update `CHECKED_ON` when you re-verify them.

## Run locally
    pip install -r requirements.txt
    uvicorn main:app --reload
    python -m pytest -q tests

## Deploy (Render + Neon)
- Build: `pip install -r requirements.txt`
- Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`
- Optional env for reset emails: `SMTP_HOST` (smtp.gmail.com), `SMTP_USER`, `SMTP_PASSWORD` (Gmail app password), `SMTP_PORT` (465 default). The site URL is read from Render automatically.
- Env: `DATABASE_URL` (Neon connection string, never commit it), `PYTHON_VERSION=3.12.8`

## Known limits
No email verification yet. Reset works only when SMTP is configured. Login rate limits are in memory and reset on restart.
Never commit real SC numbers, SMS text or .db files.
