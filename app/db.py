import os
import sqlite3

def get_db_path():
    db_url = os.getenv("DATABASE_URL")
    if not db_url or not db_url.startswith("sqlite:///"):
        raise RuntimeError("DATABASE_URL is not set or invalid")
    return db_url.replace("sqlite:///", "")


def get_connection():
    path = get_db_path()
    return sqlite3.connect(path, check_same_thread=False)


def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS messages (
            message_id TEXT PRIMARY KEY,
            from_msisdn TEXT NOT NULL,
            to_msisdn TEXT NOT NULL,
            ts TEXT NOT NULL,
            text TEXT,
            created_at TEXT NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()
