from pathlib import Path
import os

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
ENV_FILE = BASE_DIR / ".env"

load_dotenv(dotenv_path=ENV_FILE)

DEFAULT_API_URL = "https://dummyjson.com/quotes/random"
DEFAULT_TIMEOUT = 5


def get_api_url() -> str:
    return os.getenv("API_URL", DEFAULT_API_URL)


def get_timeout() -> int:
    value = os.getenv("TIMEOUT", str(DEFAULT_TIMEOUT))
    try:
        return int(value)
    except ValueError:
        return DEFAULT_TIMEOUT