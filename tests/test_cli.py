from typer.testing import CliRunner

from quote_generator.cli import app

runner = CliRunner()


def test_random_when_api_returns_quote(monkeypatch):
    quote = {
        "id": "1",
        "content": "Stay hungry, stay foolish",
        "author": "Steve Jobs",
    }

    saved_cache = {}

    monkeypatch.setattr("quote_generator.cli.fetch_quote", lambda: quote)
    monkeypatch.setattr("quote_generator.cli.load_cache", lambda: [])
    monkeypatch.setattr("quote_generator.cli.show_header", lambda: None)
    monkeypatch.setattr("quote_generator.cli.show_quote", lambda q: None)

    def fake_save_cache(cache):
        saved_cache["value"] = cache

    monkeypatch.setattr("quote_generator.cli.save_cache", fake_save_cache)

    result = runner.invoke(app, ["random"])

    assert result.exit_code == 0
    assert saved_cache["value"] == [quote]


def test_random_falls_back_to_cache(monkeypatch):
    cached_quote = {
        "id": "2",
        "content": "Cached quote",
        "author": "Cached Author",
    }

    shown = {}

    monkeypatch.setattr("quote_generator.cli.fetch_quote", lambda: None)
    monkeypatch.setattr("quote_generator.cli.load_cache", lambda: [cached_quote])
    monkeypatch.setattr("quote_generator.cli.show_header", lambda: None)

    def fake_show_quote(q):
        shown["value"] = q

    monkeypatch.setattr("quote_generator.cli.show_quote", fake_show_quote)

    result = runner.invoke(app, ["random"])

    assert result.exit_code == 0
    assert shown["value"] == cached_quote


def test_favorite_saves_last_cached_quote(monkeypatch):
    cached_quote = {
        "id": "3",
        "content": "Favorite me",
        "author": "Author",
    }

    saved = {}

    monkeypatch.setattr("quote_generator.cli.load_cache", lambda: [cached_quote])
    monkeypatch.setattr("quote_generator.cli.show_header", lambda: None)
    monkeypatch.setattr("quote_generator.cli.console.print", lambda *args, **kwargs: None)

    def fake_save_favorite(quote):
        saved["value"] = quote

    monkeypatch.setattr("quote_generator.cli.save_favorite", fake_save_favorite)

    result = runner.invoke(app, ["favorite"])

    assert result.exit_code == 0
    assert saved["value"] == cached_quote


def test_list_shows_table_with_favorites(monkeypatch):
    rows = [
        ("First quote", "Author A"),
        ("Second quote", "Author B"),
    ]

    printed = {}

    monkeypatch.setattr("quote_generator.cli.get_favorites", lambda limit: rows)
    monkeypatch.setattr("quote_generator.cli.show_header", lambda: None)

    def fake_print(obj, *args, **kwargs):
        printed["obj"] = obj

    monkeypatch.setattr("quote_generator.cli.console.print", fake_print)

    result = runner.invoke(app, ["list", "--limit", "2"])

    assert result.exit_code == 0
    assert printed["obj"].title == "Favorites"
    assert len(printed["obj"].rows) == 2