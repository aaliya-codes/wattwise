# WattWise

Track TANGEDCO electricity bills for homes, shops and offices. Installable on phones (PWA), in English, Tamil and Tanglish.

**Features:** multiple meters per account, add a bill by pasting the TANGEDCO SMS (units, amount, due date are parsed; payment SMS marks the bill paid), manual bill entry, bill history, rough next-bill estimate, due and overdue status, mid-cycle usage limit check, and a rule-based "why did my bill change?" explanation.

**Stack:** FastAPI, SQLite (local) or Postgres (hosted), plain HTML/JS frontend, service worker + web manifest.

## Run locally

    pip install -r requirements.txt
    uvicorn main:app --reload

Open http://127.0.0.1:8000. With no `DATABASE_URL`, a local `wattwise.db` SQLite file is used. With no `APP_KEY`, the API is open (fine for local use only).

## Deploy (free tiers)

1. **Database:** create a free project on Neon, copy the connection string (`postgresql://...`).
2. **Code:** push this folder to a GitHub repo.
3. **Hosting:** on Render, create a Blueprint from the repo (it reads `render.yaml`). Paste the Neon string into `DATABASE_URL`. Render generates `APP_KEY`; open the service's Environment tab to read it.
4. Open the Render URL on your phone, enter the access code, then use the browser's "Add to Home screen".

Render's free web service sleeps after 15 minutes without traffic and takes about a minute to wake. Its disk is not persistent, which is why data lives in Neon. Check both providers' current free-tier terms before relying on them.

## Configuration

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | Postgres connection string. If unset, SQLite is used. |
| `SQLITE_PATH` | SQLite file path (default `wattwise.db`). |
| `APP_KEY` | Access code required for every `/api` call. Set it on any public deployment. |

## Privacy notes

- All `/api` routes require the `X-Key` header when `APP_KEY` is set. The app shell itself is public and contains no data.
- SC numbers are never returned by the API after saving; only the last four digits are shown.
- The service worker caches only the app shell, never bill data.
- There are no user accounts: everyone with the access code shares the same data. Do not add real bills to a deployment whose code you have shared widely.
- Do not commit real SMS texts, SC numbers or database files.

## Tests

    pip install pytest
    pytest -q                                   # SQLite
    DATABASE_URL=postgresql://... pytest -q     # Postgres (tests empty the tables)

## Limitations

- The estimate is an average of up to the last three bills. Per-unit cost is averaged, so slab rates and tariff changes are not modelled.
- Daily and monthly figures assume a 60-day billing cycle because the SMS carries the due date, not the billing period.
- Bill explanations are rule-based and list possible reasons only. They cannot know the real cause.
- Tamil text was written by Claude and should be reviewed by a native speaker.
