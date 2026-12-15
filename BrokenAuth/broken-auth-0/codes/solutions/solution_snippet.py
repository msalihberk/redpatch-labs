import hashlib
import hmac
import sqlite3
from pathlib import Path

SECRET = "lab-only-session-secret"
FLAG = "redpatch{broken_auth_predictable_session_72415}"


def create_session(username: str) -> str:
    signature = hmac.new(SECRET.encode(), username.encode(), hashlib.sha256).hexdigest()
    return f"{username}.{signature}"


def authenticate(db_path: Path, username: str, password: str) -> str | None:
    """SECURE IMPLEMENTATION: Return a signed opaque session token."""
    with sqlite3.connect(db_path) as connection:
        row = connection.execute(
            "SELECT username FROM users WHERE username = ? AND password = ?",
            (username, password),
        ).fetchone()
    return create_session(row[0]) if row else None


def get_admin_data(session_token: str | None) -> dict[str, str] | None:
    if not session_token or "." not in session_token:
        return None

    username, signature = session_token.rsplit(".", 1)
    expected = hmac.new(SECRET.encode(), username.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(signature, expected):
        return None
    if username != "admin":
        return None
    return {"role": "administrator", "flag": FLAG}
