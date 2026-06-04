import sqlite3
from pathlib import Path

from quote_generator.storage import init_db, save_favorite, get_favorites

def test_init_db_creates_database(tmp_path, monkeypatch):
    db_file = tmp_path / "favorites.db"
    monkeypatch.setattr("quote_generator.storage.DB_FILE", db_file)

    init_db()

    assert db_file.exists()

def test_save_favorite_inserts_row(tmp_path, monkeypatch):
    db_file = tmp_path / "favorites.db"
    monkeypatch.setattr("quote_generator.storage.DB_FILE", db_file)

    init_db()

    quote = {
        "id": "1",
        "content": "Stay hungry, stay foolish",
        "author": "Steve Jobs",
    }

    save_favorite(quote)

    with sqlite3.connect(db_file) as conn:
        rows = conn.execute(
            "SELECT id, content, author FROM favorites"
        ).fetchall()

    assert len(rows) == 1
    assert rows[0] == ("1", "Stay hungry, stay foolish", "Steve Jobs")

def test_get_favorites_returns_latest_first(tmp_path, monkeypatch):
    db_file = tmp_path / "favorites.db"
    monkeypatch.setattr("quote_generator.storage.DB_FILE", db_file)

    init_db()

    quotes = [
        {"id": "1", "content": "First quote", "author": "A"},
        {"id": "2", "content": "Second quote", "author": "B"},
        {"id": "3", "content": "Third quote", "author": "C"},
    ]

    for quote in quotes:
        save_favorite(quote)

    result = get_favorites(limit=2)

    assert result == [
        ("Third quote", "C"),
        ("Second quote", "B"),
    ]