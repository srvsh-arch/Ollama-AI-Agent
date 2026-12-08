# Local LLM Chat (Ollama + Python)

A minimal command-line chatbot that talks to a locally hosted LLM through the [Ollama](https://ollama.com) HTTP API. It keeps conversation history across turns and streams replies token by token.

I built this with plain `requests` (no SDK, no framework) to understand what happens under the hood before moving on to agents.

## Features

- Multi-turn chat: the full message history is resent on every turn
- Streaming responses, printed as they are generated
- Runs fully offline on your own hardware, with no API keys or cost
- Works with a remote Ollama server on the local network
- About 30 lines of Python, easy to read end to end

## Tech

- Python 3.10+
- [`requests`](https://requests.readthedocs.io)
- Ollama server running `qwen2.5:3b` (small enough for a 4 GB GPU)

## Setup

### 1. Install Ollama and pull a model

Install Ollama from [ollama.com](https://ollama.com), then:

```bash
ollama pull qwen2.5:3b
```

**Optional: change where models are stored.** Set the `OLLAMA_MODELS` environment variable to your folder *before* starting the server, then restart Ollama.

**Optional: serve over the local network.** By default Ollama only listens on localhost. To reach it from another machine, set `OLLAMA_HOST=0.0.0.0` before running `ollama serve`. Only do this on a network you trust (see [Security notes](#security-notes)).

### 2. Install the Python dependency

```bash
pip install requests
```

### 3. Point the script at your server

Edit the `URL` at the top of `quickstart.py`:

```python
URL = "http://localhost:11434/api/chat"   # or your server's LAN IP
```

## Usage

```bash
python quickstart.py
```

```
> hi my name is john
Nice to meet you, John! How can I help you today?
> what is my name?
Your name is John.
```

Stop with `Ctrl+C`.

## How it works

1. Your input is appended to a `messages` list with the role `"user"`.
2. The whole list is POSTed to `/api/chat` with `"stream": true`.
3. Ollama replies with newline-delimited JSON (NDJSON), one small chunk per line.
4. Each chunk's text is printed immediately (`flush=True`) and collected into one string.
5. When a chunk arrives with `"done": true`, the full reply is appended to `messages` with the role `"assistant"`.

The model has no memory of its own. It only "remembers" because the full history is sent each time.

## Things I learned building this

- **Roles matter.** Labeling user input as `"system"` made the model treat my words as developer instructions, and it answered as if the message were blank.
- **Silent bugs are the dangerous ones.** A stray space in a dict key (`" content"`) caused no error, only strange replies. Printing the `messages` list exposed it.
- **Streaming vs. buffering.** The server was already streaming, but Python's output buffering made the text appear in clumps until I added `flush=True`.
- **Save the assistant's reply to the history *before* resetting the buffer**, or the model forgets what it just said.

## Known limitations

- History grows without limit, so long chats will slow down and eventually exceed the model's context window
- No handling for connection errors, empty stream lines, or `Ctrl+C` mid-reply
- Server address is hardcoded
- No tools, so this is a chatbot, not yet an agent

## Roadmap

- [ ] Rewrite using the official `ollama` Python library
- [ ] Trim or summarize history to stay within the context window
- [ ] Add error handling and a config file or environment variable for the URL
- [ ] Add a tool (function calling) and a step-limited agent loop
- [ ] Build a small RAG pipeline with local embeddings and Chroma

## Security notes

- An Ollama server exposed on a network has **no authentication**. Anyone who can reach the port can use your GPU and your models. Don't expose it to the internet.
- Never commit API keys or secrets. This project doesn't use any, but future ones will.

## License

MIT Copyright (c) 2026 Your Name