from quote_generator.cache import load_cache, save_cache

def test_cache_save_and_load(tmp_path):
    file = tmp_path / "cache.json"
    data = [{"id": "1", "content": "test", "author": "me"}]

    save_cache(data, file)
    result = load_cache(file)

    assert result == data