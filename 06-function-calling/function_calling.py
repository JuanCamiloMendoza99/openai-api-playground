"""Function calling (tools) — letting the model call your Python code.

Demonstrates the complete tool-calling loop:
  1. Send a question plus a tool definition to the model.
  2. The model replies with a tool call and structured JSON arguments.
  3. We run the real Python function (a live weather lookup via Open-Meteo).
  4. We send the result back so the model can write a natural-language answer.

Open-Meteo is a free weather service that needs no API key, so this example runs
end-to-end with only an OpenAI key.

Run:
    python function_calling.py
"""

import json
import os

import requests
from dotenv import load_dotenv
from openai import OpenAI

MODEL = "gpt-5.4-nano-2026-03-17"


def get_weather(lat: float, lon: float) -> str:
    """Return the current weather for a latitude/longitude as a JSON string.

    Uses the free Open-Meteo API (no API key required).
    """
    response = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={"latitude": lat, "longitude": lon, "current_weather": True},
        timeout=10,
    )
    response.raise_for_status()
    return json.dumps(response.json()["current_weather"])


# Maps each tool name exposed to the model to the Python function that runs it.
AVAILABLE_TOOLS = {"get_weather": get_weather}

# The JSON schema the model uses to decide when and how to call the tool.
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given latitude and longitude.",
            "parameters": {
                "type": "object",
                "properties": {
                    "lat": {"type": "number", "description": "Latitude of the location."},
                    "lon": {"type": "number", "description": "Longitude of the location."},
                },
                "required": ["lat", "lon"],
            },
        },
    }
]


def main() -> None:
    load_dotenv()
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    messages = [
        {
            "role": "system",
            "content": (
                "You are an assistant that reports real-time weather. "
                "Use the get_weather tool when the user asks about the weather."
            ),
        },
        {"role": "user", "content": "What is the current weather in Bogota, Colombia?"},
    ]

    # First call: the model decides whether it needs to call a tool.
    response = client.chat.completions.create(model=MODEL, messages=messages, tools=TOOLS)
    message = response.choices[0].message

    # If the model requested tools, run each one and feed the results back.
    if message.tool_calls:
        messages.append(message)  # the assistant's tool-call request

        for tool_call in message.tool_calls:
            function = AVAILABLE_TOOLS[tool_call.function.name]
            arguments = json.loads(tool_call.function.arguments)
            result = function(**arguments)

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result,
                }
            )

        # Second call: the model turns the tool result into a final answer.
        response = client.chat.completions.create(model=MODEL, messages=messages)
        message = response.choices[0].message

    print(message.content)


if __name__ == "__main__":
    main()
