import base64
import hashlib
import hmac
import os
import re
import secrets
import time
from collections import defaultdict, deque

N, R, P = 2**14, 8, 1
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
COMMON = {
    "password", "password1", "password123", "12345678", "123456789", "1234567890",
    "qwertyuiop", "qwerty123", "iloveyou", "abcd1234", "11111111", "00000000",
    "admin123", "welcome1", "letmein123",
}


def _b64(b: bytes) -> str:
    return base64.b64encode(b).decode()


def hash_password(password: str) -> str:
    salt = os.urandom(16)
    dk = hashlib.scrypt(password.encode(), salt=salt, n=N, r=R, p=P, dklen=32)
    return f"scrypt${N}${R}${P}${_b64(salt)}${_b64(dk)}"


def verify_password(password: str, stored: str) -> bool:
    try:
        _, n, r, p, salt, dk = stored.split("$")
        expect = base64.b64decode(dk)
        got = hashlib.scrypt(password.encode(), salt=base64.b64decode(salt),
                             n=int(n), r=int(r), p=int(p), dklen=len(expect))
        return hmac.compare_digest(got, expect)
    except Exception:
        return False


# Used when an email is unknown, so a wrong email takes as long as a wrong password.
DUMMY_HASH = hash_password("not-a-real-password")


def normalize_email(email: str):
    email = (email or "").strip().lower()
    return email if len(email) <= 254 and EMAIL_RE.match(email) else None


def check_password(password: str, email: str):
    """Returns an error code, or None when the password is acceptable."""
    if not 8 <= len(password) <= 128:
        return "weak_password"
    if password.lower() in COMMON or password.lower() == email:
        return "weak_password"
    return None


def new_token() -> str:
    return secrets.token_urlsafe(32)


def token_hash(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


class Limiter:
    """In-memory sliding window. Resets when the server restarts."""

    def __init__(self, limit: int, window: int):
        self.limit, self.window = limit, window
        self.hits = defaultdict(deque)

    def _prune(self, key):
        dq, cutoff = self.hits[key], time.monotonic() - self.window
        while dq and dq[0] < cutoff:
            dq.popleft()
        if not dq:
            self.hits.pop(key, None)

    def blocked(self, key) -> bool:
        self._prune(key)
        return len(self.hits.get(key, ())) >= self.limit

    def hit(self, key):
        self.hits[key].append(time.monotonic())

    def reset(self, key):
        self.hits.pop(key, None)
