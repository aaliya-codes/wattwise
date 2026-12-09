# WattWise

Electricity bill tracker for TANGEDCO domestic consumers. English and Tamil.

## Features
- Sign up and log in with email and password. Every user sees only their own data.
- Home: greeting, amount due, overdue count, next due date.
- Meters: add meters, add / edit / delete bills, mark paid, paste a TANGEDCO SMS, "Why did my bill change?".
- Calculator: enter units, get the bi-monthly domestic bill with a slab breakdown.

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
- Env: `DATABASE_URL` (Neon connection string, never commit it), `PYTHON_VERSION=3.12.8`

## Known limits
No password reset or email verification yet. Login rate limits are in memory and reset on restart.
Never commit real SC numbers, SMS text or .db files.
