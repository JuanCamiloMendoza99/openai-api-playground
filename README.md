# OpenAI API Playground

A hands-on collection of focused examples exploring the **OpenAI API**, built while
completing [Platzi's OpenAI API course](https://platzi.com/cursos/openai-api/). Each
module is a small, self-contained script that demonstrates one capability of the API —
from chat and vision to audio, tool calling, and fine-tuning.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?logo=openai&logoColor=white)

## What's inside

| Module | Demonstrates | OpenAI feature |
| --- | --- | --- |
| [`01-chat-completions`](01-chat-completions) | System + user prompt → assistant reply | Chat Completions API |
| [`02-vision`](02-vision) | Describing an image from a URL | Responses API (multimodal input) |
| [`03-image-generation`](03-image-generation) | Generating an image from a text prompt | Image generation |
| [`04-text-to-speech`](04-text-to-speech) | Synthesizing speech from text | Audio · text-to-speech |
| [`05-speech-to-text`](05-speech-to-text) | Transcribing audio to text | Audio · Whisper |
| [`06-function-calling`](06-function-calling) | Model calls a live weather function | Tools · function calling |
| [`07-fine-tuning`](07-fine-tuning) | Dataset + workflow for a custom assistant | Fine-tuning |

### Example output

The image-generation example produced this from the prompt
*"A sunset on the beach with palm trees and a colorful sky, oil painting style"*:

<img src="03-image-generation/sample_output.png" alt="AI-generated oil painting of a beach sunset" width="420">

## Setup

```bash
# 1. Clone and enter the repository
git clone https://github.com/JuanCamiloMendoza99/openai-api-playground.git
cd openai-api-playground

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your OpenAI API key
cp .env.example .env            # then edit .env and paste your key
```

Get an API key at <https://platform.openai.com/api-keys>.

## Running the examples

Each module is a standalone script — run any of them directly:

```bash
python 01-chat-completions/chat_completions.py
python 02-vision/image_analysis.py
python 03-image-generation/generate_image.py
python 04-text-to-speech/text_to_speech.py     # creates speech.mp3
python 05-speech-to-text/speech_to_text.py      # transcribes that speech.mp3
python 06-function-calling/function_calling.py
```

> Tip: run the text-to-speech example before speech-to-text — the second one
> transcribes the audio produced by the first.

## Final project — PlatziVision

The course culminates in **PlatziVision**, a full-stack chatbot (Flask API + Next.js
UI) that streams responses in real time, analyzes images, and generates images through
tool calling. The complete project lives in Platzi's official repository:

➡️ **[github.com/platzi/platzivision](https://github.com/platzi/platzivision)**

## Skills demonstrated

- OpenAI **Chat Completions** and the newer **Responses API**
- **Multimodal** prompts (text + image) for vision tasks
- **Image generation** with base64 decoding and file output
- **Audio**: text-to-speech synthesis and Whisper transcription
- **Function / tool calling** with a complete request → tool → response loop
- **Fine-tuning** dataset preparation in the chat JSONL format
- Practical hygiene: environment-based secrets (`python-dotenv`), a clean
  `.gitignore`, pinned dependencies, and readable, documented code

## Author

**Juan Camilo Mendoza** · [GitHub](https://github.com/JuanCamiloMendoza99)
