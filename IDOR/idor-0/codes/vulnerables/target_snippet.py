import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

def fetch_user_profile(requested_user_id: int, current_session_user_id: int):
    """
    VULNERABLE IMPLEMENTATION:
    Ignores current_session_user_id and fetches profile using only requested_user_id.
    """
    conn = sqlite3.connect(BASE_DIR / "vulnerable.db")
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, username, email, credit_card, secret_notes FROM users WHERE id = ?",
        (requested_user_id,)
    )
    user = cursor.fetchone()
    conn.close()
    
    return user
