import sqlite3
from datetime import datetime
from typing import List, Dict


conn = sqlite3.connect("requests.db", check_same_thread=False)
cur = conn.cursor()


def setup() -> None:
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS requests (
            request_id TEXT PRIMARY KEY,
            question TEXT,
            status TEXT,
            created_at TEXT,
            resolved_at TEXT,
            response TEXT,
            caller_id TEXT
        )
        """
    )
    conn.commit()


def create_request(request_id: str, question: str, caller_id: str) -> None:
    cur.execute(
        """
        INSERT INTO requests (request_id, question, status, created_at, caller_id)
        VALUES (?, ?, 'PENDING', ?, ?)
        """,
        (request_id, question, datetime.utcnow().isoformat(), caller_id),
    )
    conn.commit()


def get_pending_requests() -> List[Dict[str, str]]:
    cur.execute(
        """
        SELECT request_id, question, created_at, caller_id FROM requests
        WHERE status = 'PENDING'
        ORDER BY created_at ASC
        """
    )
    rows = cur.fetchall()
    return [
        {
            "request_id": row[0],
            "question": row[1],
            "created_at": row[2],
            "caller_id": row[3],
        }
        for row in rows
    ]


def resolve_request(request_id: str, response_text: str) -> None:
    cur.execute(
        """
        UPDATE requests
        SET status = 'RESOLVED', resolved_at = ?, response = ?
        WHERE request_id = ?
        """,
        (datetime.utcnow().isoformat(), response_text, request_id),
    )
    conn.commit()


def get_request_by_id(request_id: str):
    cur.execute("SELECT * FROM requests WHERE request_id = ?", (request_id,))
    return cur.fetchone()
