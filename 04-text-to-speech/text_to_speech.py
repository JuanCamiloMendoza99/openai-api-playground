"""Text-to-Speech — turning text into spoken audio.

Sends text to an OpenAI TTS model and streams the synthesized speech to
``speech.mp3`` next to this script. The companion example in ``05-speech-to-text``
transcribes that same file back into text.

Run:
    python text_to_speech.py
"""

import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

MODEL = "tts-1"
VOICE = "alloy"
TEXT = "Hello, this is an example of text-to-speech using the OpenAI API."

OUTPUT_PATH = Path(__file__).parent / "speech.mp3"


def main() -> None:
    load_dotenv()
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    with client.audio.speech.with_streaming_response.create(
        model=MODEL,
        voice=VOICE,
        input=TEXT,
    ) as response:
        response.stream_to_file(OUTPUT_PATH)

    print(f"Audio saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
