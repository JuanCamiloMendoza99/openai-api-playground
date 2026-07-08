"""Chat Completions API — the classic request/response chat endpoint.

Sends a system prompt plus a user message to an OpenAI chat model and prints the
assistant's reply. This is the "hello world" of the OpenAI API.

Run:
    python chat_completions.py
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

MODEL = "gpt-5.4-nano-2026-03-17"


def main() -> None:
    load_dotenv()
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are PlatziVision, a helpful assistant. Introduce yourself as such.",
            },
            {"role": "user", "content": "Hi, who are you?"},
        ],
    )

    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
