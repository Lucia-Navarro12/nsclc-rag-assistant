import sqlite3
import json
from datetime import datetime

DB_PATH = "db/query_logs.db"


def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS query_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            model TEXT NOT NULL,
            retrieved_chunks INTEGER NOT NULL,
            sources TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
        """
    )

    conn.commit()
    conn.close()


def log_query(question, answer, model, retrieved_chunks, sources):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO query_logs (
            question,
            answer,
            model,
            retrieved_chunks,
            sources,
            timestamp
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            question,
            answer,
            model,
            retrieved_chunks,
            json.dumps(sources),
            datetime.now().isoformat(timespec="seconds"),
        ),
    )

    conn.commit()
    conn.close()
