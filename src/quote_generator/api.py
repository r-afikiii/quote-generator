import logging
import requests

from .config import get_api_url, get_timeout

logger = logging.getLogger(__name__)


def fetch_quote():
    try:
        logger.info("Fetching quote from API...")
        response = requests.get(
            get_api_url(),
            timeout=get_timeout(),
            headers={"User-Agent": "quote-generator/1.0"},
        )

        if response.status_code == 429:
            logger.warning("API rate limited (429).")
            return None

        response.raise_for_status()
        data = response.json()

        if isinstance(data, list):
            if not data:
                logger.warning("API returned an empty list.")
                return None
            data = data[0]

        if not isinstance(data, dict):
            logger.error("Bad API response format.")
            return None

        quote = {
            "id": data.get("_id") or data.get("id") or data.get("uuid"),
            "content": data.get("content") or data.get("en") or data.get("quote"),
            "author": data.get("author") or data.get("author_name") or "Unknown",
        }

        logger.info("Quote fetched successfully.")
        return quote

    except requests.RequestException:
        logger.exception("API request failed")
        return None
    except (ValueError, TypeError, KeyError):
        logger.exception("Bad API response")
        return None