import time
import json
import re
from config import MAX_RETRIES, RETRY_BASE_DELAY


def retry_with_backoff(fn, *args, **kwargs):
    """Call fn with exponential backoff. Raises last exception on exhaustion."""
    last_exc = None
    for attempt in range(MAX_RETRIES):
        try:
            return fn(*args, **kwargs)
        except Exception as e:
            last_exc = e
            if attempt < MAX_RETRIES - 1:
                time.sleep(RETRY_BASE_DELAY ** (attempt + 1))
    raise last_exc


def extract_json(text: str) -> dict:
    """Extract first JSON object from text, even if surrounded by prose."""
    match = re.search(r'\{.*\}', text, re.DOTALL)
    if not match:
        raise ValueError(f"No JSON found in response: {text[:200]}")
    return json.loads(match.group())
