import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
DB_FILE = BASE_DIR / "data" / "favorites.db"


def init_db():
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_FILE) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS favorites (
                id TEXT PRIMARY KEY,
                content TEXT NOT NULL,
                author TEXT NOT NULL
            )
            """
        )


def save_favorite(quote):
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_FILE) as conn:
        conn.execute(
            """
            INSERT OR IGNORE INTO favorites (id, content, author)
            VALUES (?, ?, ?)
            """,
            (quote["id"], quote["content"], quote["author"]),
        )


def get_favorites(limit: int = 10):
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.execute(
            """
            SELECT content, author
            FROM favorites
            ORDER BY rowid DESC
            LIMIT ?
            """,
            (limit,),
        )
        return cursor.fetchall()