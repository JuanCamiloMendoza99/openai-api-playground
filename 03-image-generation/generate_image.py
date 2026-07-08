"""Image generation — creating an image from a text prompt.

Generates an image with an OpenAI image model, decodes the base64 payload, and
saves it next to this script as ``generated_image.png``.

Run:
    python generate_image.py
"""

import base64
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

MODEL = "gpt-image-2-2026-04-21"
PROMPT = "A sunset on the beach with palm trees and a colorful sky, oil painting style."
QUALITY = "low"  # "low" | "medium" | "high" — trades cost/latency for fidelity.

OUTPUT_PATH = Path(__file__).parent / "generated_image.png"


def main() -> None:
    load_dotenv()
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    response = client.images.generate(
        model=MODEL,
        prompt=PROMPT,
        quality=QUALITY,
        n=1,
    )

    image_bytes = base64.b64decode(response.data[0].b64_json)
    OUTPUT_PATH.write_bytes(image_bytes)
    print(f"Image saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
