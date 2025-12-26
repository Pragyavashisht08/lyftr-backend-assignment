from datetime import datetime, timezone
from typing import Any, Dict
import sqlite3

from app.db import get_connection

def insert_message(payload: Dict[str, Any]) -> bool:
    """
    Returns True if inserted, False if already existed (idempotent).
    """
    msg_id = payload["message_id"]
    from_msisdn = payload["from"]
    to_msisdn = payload["to"]
    ts = payload["timestamp"]
    text = payload.get("text")

    created_at = datetime.now(timezone.utc).isoformat()

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO messages (message_id, from_msisdn, to_msisdn, ts, text, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (msg_id, from_msisdn, to_msisdn, ts, text, created_at),
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        # message_id already exists
        return False
    finally:
        conn.close()
