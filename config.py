import os
from dotenv import load_dotenv
load_dotenv()

# API Keys - set these as environment variables
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
RUNWAY_API_KEY = os.getenv("RUNWAY_API_KEY", "")

# OpenRouter
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
OPENROUTER_MODEL = "google/gemini-3.5-flash"

# Image generation
IMAGE_MODEL = "gpt-image-1"
IMAGE_SIZE = "1792x1024"  # 16:9

# Runway
RUNWAY_MODEL = "gen4_turbo"
VIDEO_DURATION = 8

# Retry config
MAX_RETRIES = 3
RETRY_BASE_DELAY = 2  # seconds

BRAND_TONES = ["Eco-friendly & Warm", "Premium", "Playful", "Luxury", "Professional"]
