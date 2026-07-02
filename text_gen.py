from openai import OpenAI
from config import OPENROUTER_API_KEY, OPENROUTER_BASE_URL, OPENROUTER_MODEL
from prompts import build_tagline_messages, build_blog_messages, build_social_messages
from utils import retry_with_backoff, extract_json

_client = OpenAI(api_key=OPENROUTER_API_KEY, base_url=OPENROUTER_BASE_URL)


def _chat(messages: list) -> str:
    response = _client.chat.completions.create(
        model=OPENROUTER_MODEL,
        messages=messages,
    )
    return response.choices[0].message.content.strip()


def generate_tagline(product: str, audience: str, tone: str) -> str:
    messages = build_tagline_messages(product, audience, tone)
    return retry_with_backoff(_chat, messages)


def generate_blog(product: str, audience: str, tone: str, tagline: str) -> str:
    messages = build_blog_messages(product, audience, tone, tagline)
    return retry_with_backoff(_chat, messages)


def generate_social(product: str, audience: str, tone: str, tagline: str) -> dict:
    messages = build_social_messages(product, audience, tone, tagline)
    raw = retry_with_backoff(_chat, messages)
    return extract_json(raw)
