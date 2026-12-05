# Personal AI Assistant

A small command-line chatbot powered by Ollama. It can remember your name during a chat and use tools to look up the current time and a city's weather.

## Requirements

- Python 3
- [Ollama](https://ollama.com/)

## Setup

From the project directory:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
ollama pull qwen3:4b
```

Start Ollama in a separate terminal if it is not already running:

```bash
ollama serve
```

Then start the assistant:

```bash
python simple_ai_assistant.py
```

Enter `quit` or `exit` to end the chat. Configure the Ollama endpoint and model in `.env` if needed. Keep `.env` local; it is excluded from Git.
