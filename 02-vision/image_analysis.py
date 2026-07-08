"""Vision — analyzing an image with the Responses API.

Passes an image URL to a multimodal model and asks it to describe the picture in
detail, showing how to combine text and image inputs in a single request.

Run:
    python image_analysis.py
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

MODEL = "gpt-5.4-nano-2026-03-17"

# A public-domain painting served by the National Gallery of Art open API.
IMAGE_URL = (
    "https://api.nga.gov/iiif/a2e6da57-3cd1-4235-b20e-95dcaefed6c8/full/!800,800/0/default.jpg"
)


def main() -> None:
    load_dotenv()
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    response = client.responses.create(
        model=MODEL,
        instructions="You are an assistant who analyzes images in great detail.",
        input=[
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": "Analyze this image in detail."},
                    {"type": "input_image", "image_url": IMAGE_URL},
                ],
            }
        ],
    )

    print(response.output_text)


if __name__ == "__main__":
    main()
