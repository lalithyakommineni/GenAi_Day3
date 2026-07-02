import time
import base64
import runwayml
from config import RUNWAY_API_KEY, RUNWAY_MODEL, VIDEO_DURATION
from prompts import VIDEO_MOTION_PROMPT, VIDEO_NEGATIVE_PROMPT
from utils import retry_with_backoff

_client = runwayml.RunwayML(api_key=RUNWAY_API_KEY)


def _submit_and_poll(image_bytes: bytes) -> str:
    """Submit image-to-video task and poll until complete. Returns video URL."""
    b64 = base64.b64encode(image_bytes).decode()
    data_uri = f"data:image/png;base64,{b64}"

    task = _client.image_to_video.create(
        model=RUNWAY_MODEL,
        prompt_image=data_uri,
        prompt_text=VIDEO_MOTION_PROMPT,
        duration=VIDEO_DURATION,
    )

    # Poll for completion
    while task.status not in ("SUCCEEDED", "FAILED"):
        time.sleep(5)
        task = _client.tasks.retrieve(task.id)

    if task.status == "FAILED":
        raise RuntimeError(f"Runway task failed: {task.failure or 'unknown error'}")

    return task.output[0]  # video URL


def generate_promo_video(image_bytes: bytes) -> str:
    """Returns URL of the generated promotional video."""
    return retry_with_backoff(_submit_and_poll, image_bytes)
