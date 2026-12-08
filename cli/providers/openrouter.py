# mealchk-cli
# providers/openrouter.py
# ricky@rickyhewitt.dev

import base64
import json
import mimetypes
import os
import ssl
import urllib.error
import urllib.request

try:
    import certifi
except ImportError:
    certifi = None

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL = "openrouter/free"

INGREDIENTS_PROMPT = (
    "Extract the ingredients list from this food label image. "
    "Return only the comma-separated ingredients text exactly as written, "
    "with no extra commentary, headings, or markdown formatting. "
    "If no ingredients list is visible, return an empty string."
)


# Provider must feature an image_to_string function
def image_to_string(img):
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError(
            "OPENROUTER_API_KEY environment variable is not set."
        )

    model = os.environ.get("OPENROUTER_MODEL", DEFAULT_MODEL)
    print(f"Provider: openrouter ({model})")

    mime_type, _ = mimetypes.guess_type(img)
    if not mime_type:
        mime_type = "image/jpeg"

    with open(img, "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode("utf-8")

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": INGREDIENTS_PROMPT},
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{mime_type};base64,{encoded}"
                        },
                    },
                ],
            }
        ],
    }

    req = urllib.request.Request(
        OPENROUTER_API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )

    ssl_context = (
        ssl.create_default_context(cafile=certifi.where())
        if certifi is not None
        else ssl.create_default_context()
    )

    try:
        with urllib.request.urlopen(req, timeout=60, context=ssl_context) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        detail = body
        try:
            err = json.loads(body).get("error", {})
            detail = err.get("metadata", {}).get("raw") or err.get("message") or body
        except (ValueError, AttributeError):
            pass
        raise RuntimeError(f"OpenRouter API error ({exc.code}): {detail}") from exc

    choices = data.get("choices", [])
    text = ""
    if choices:
        content = choices[0].get("message", {}).get("content", "")
        if isinstance(content, str):
            text = content.strip()

    resolved_model = data.get("model", model)
    if text:
        print(f"Image analysis complete via OpenRouter ({resolved_model}): \n")
        print(text)
    else:
        print("No text detected")

    return text
