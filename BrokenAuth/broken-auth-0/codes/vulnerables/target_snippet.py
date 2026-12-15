import sqlite3
from pathlib import Path

FLAG = "redpatch{broken_auth_predictable_session_72415}"


def authenticate(db_path: Path, username: str, password: str) -> str | None:
    """
    VULNERABLE IMPLEMENTATION:
    Uses the raw username as the complete session token.
    """
    with sqlite3.connect(db_path) as connection:
        row = connection.execute(
            "SELECT username FROM users WHERE username = ? AND password = ?",
            (username, password),
        ).fetchone()
    return row[0] if row else None


def get_admin_data(session_token: str | None) -> dict[str, str] | None:
    if session_token == "admin":
        return {"role": "administrator", "flag": FLAG}
    return None
