import requests
from quote_generator.cli import fetch_quote

class DummyResponse:
    def __init__(self, status_code=200, json_data=None, raise_for_status_exc=None):
        self.status_code = status_code
        self._json_data = json_data
        self._raise_for_status_exc = raise_for_status_exc

    def raise_for_status(self):
        if self._raise_for_status_exc:
            raise self._raise_for_status_exc
        
    def json(self):
        return self._json_data
    
def test_fetch_quote_success(monkeypatch):
    def fake_get(*args, **kwargs):
        return DummyResponse(
            status_code=200,
            json_data={
                "id": "123",
                "content": "Hello world",
                "author": "Ada"
            },
        )
    
    monkeypatch.setattr(requests, "get", fake_get)

    quote = fetch_quote()

    assert quote is not None
    assert quote["id"] == "123"
    assert quote["content"] == "Hello world"
    assert quote["author"] == "Ada"

def test_fetch_quote_handles_list_response(monkeypatch):
    def fake_get(*args, **kwargs):
        return DummyResponse(
            status_code=200,
            json_data=[
                {
                    "_id": "abc",
                    "quote": "Keep going",
                    "author_name": "Linus",
                }
            ],
        )
    
    monkeypatch.setattr(requests, "get", fake_get)

    quote = fetch_quote()

    assert quote is not None
    assert quote["id"] == "abc"
    assert quote["content"] == "Keep going"
    assert quote["author"] == "Linus"

def test_fetch_quote_429_returns_none(monkeypatch):
    def fake_get(*args, **kwargs):
        return DummyResponse(status_code=429, json_data={})
    
    monkeypatch.setattr(requests, "get", fake_get)

    quote = fetch_quote()

    assert quote is None

def test_fetch_quote_bad_json_returns_none(monkeypatch):
    def fake_get(*args, **kwargs):
        response = DummyResponse(status_code=200, json_data=None)
        response.json = lambda: (_ for _ in ()).throw(ValueError("bad json"))
        return response
    
    monkeypatch.setattr(requests, "get", fake_get)

    quote = fetch_quote()

    assert quote is None