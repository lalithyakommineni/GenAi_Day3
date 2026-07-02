import base64, requests
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL
from prompts import build_image_prompt
from utils import retry_with_backoff

_HEADERS = {"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json"}


def _generate(prompt: str) -> bytes:
    r = requests.post(
        f"{OPENROUTER_BASE_URL}/chat/completions",
        headers=_HEADERS,
        json={
            "model": "google/gemini-2.5-flash-image",
            "messages": [{"role": "user", "content": prompt}],
        },
    )
    r.raise_for_status()
    data = r.json()
    msg = data["choices"][0]["message"]
    images = msg.get("images") or []
    if images:
        url = images[0]["image_url"]["url"]
        b64 = url.split(",", 1)[1]
        return base64.b64decode(b64)
    raise ValueError(f"No image in response: {str(data)[:200]}")


def generate_hero_image(product: str, tagline: str, tone: str) -> bytes:
    prompt = build_image_prompt(product, tagline, tone)
    return retry_with_backoff(_generate, prompt)
