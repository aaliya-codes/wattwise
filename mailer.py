"""Sends email over HTTPS (Brevo API) because Render's free plan blocks SMTP ports.
Does nothing unless BREVO_API_KEY and MAIL_FROM are set."""
import json
import os
import sys
import urllib.request


def configured():
    return bool(os.getenv("BREVO_API_KEY") and os.getenv("MAIL_FROM"))


def public_url():
    return (os.getenv("PUBLIC_URL") or os.getenv("RENDER_EXTERNAL_URL") or "").rstrip("/")


def send(to, subject, body):
    if not configured():
        return False
    payload = json.dumps({
        "sender": {"name": "WattWise", "email": os.environ["MAIL_FROM"]},
        "to": [{"email": to}],
        "subject": subject,
        "textContent": body,
    }).encode()
    req = urllib.request.Request(
        "https://api.brevo.com/v3/smtp/email", data=payload, method="POST",
        headers={"api-key": os.environ["BREVO_API_KEY"], "content-type": "application/json", "accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return 200 <= r.status < 300
    except urllib.error.HTTPError as e:
        print(f"WattWise mail failed: HTTP {e.code} {e.read()[:200]!r}", file=sys.stderr)
    except Exception as e:  # network problems must not break the request
        print(f"WattWise mail failed: {type(e).__name__}", file=sys.stderr)
    return False
