import json
from json import JSONDecodeError
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
CACHE_FILE = BASE_DIR / "data" / "cache.json"


def load_cache(cache_file: Path = CACHE_FILE):
    if not cache_file.exists():
        return []

    try:
        text = cache_file.read_text(encoding="utf-8").strip()
        if not text:
            return []
        data = json.loads(text)
        return data if isinstance(data, list) else []
    except (OSError, JSONDecodeError):
        return []


def save_cache(quotes, cache_file: Path = CACHE_FILE):
    cache_file.parent.mkdir(parents=True, exist_ok=True)
    cache_file.write_text(
        json.dumps(quotes, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )