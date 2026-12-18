# LLM Gateway

A small, production-minded Python API that puts one clean interface in front of several LLM providers (local **Ollama** models and the **OpenAI-compatible** API), with validated JSON outputs, streaming responses and grounded answers that refuse to hallucinate.

It is the foundation I reuse in my AI chatbot and RAG projects.

## Features

- **One interface, several providers**: switch between a free local model (Ollama) and a hosted model (OpenAI) by changing a single parameter.
- **Validated structured outputs**: the model is constrained to a JSON schema, then every answer is checked with Pydantic. Invalid answers are retried automatically.
- **Safe fallback**: if classification still fails, the request is routed to a human instead of crashing. No customer is left without a reply.
- **Streaming**: answers are sent word by word, like ChatGPT.
- **Grounded answers**: the model answers only from the context it is given and replies "I don't know" otherwise.
- **Cost estimation**: a small calculator that estimates the monthly LLM bill for a chatbot.

## Architecture

```mermaid
flowchart LR
    Client[Web chat / n8n / any app] -->|HTTP| API[FastAPI<br/>api.py]
    API --> LLM[llm.py<br/>chat · chat_json · chat_stream]
    LLM --> Ollama[Ollama<br/>local model]
    LLM --> OpenAI[OpenAI API]
    API --> Models[models.py<br/>Pydantic schemas]
```

## Tech stack

Python · FastAPI · Uvicorn · Pydantic · OpenAI Python SDK · Ollama · uv

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| POST | `/chat` | Question in, answer and token count out |
| POST | `/chat/stream` | Same as `/chat`, streamed word by word |
| POST | `/classify` | Customer message in, validated support ticket out |

Interactive documentation is generated automatically at `http://127.0.0.1:8000/docs`.

### Example: classify a customer message

Request:

```json
POST /classify
{"message": "I was charged twice and I am very angry!"}
```

Response:

```json
{
  "category": "billing",
  "urgency": "high",
  "needs_human": true,
  "summary": "Customer was charged twice and is angry"
}
```

The ticket schema (`models.py`) holds explicit business rules, for example *"needs_human = true ONLY if the customer is angry, asks for a person, or lost money"*. That way the model follows the business's rules instead of guessing.

## Results

**Structured outputs.** On a test set of 5 realistic customer messages with a small local model (Llama 3.2, 3B):

| Approach | Invalid first attempts | Messages processed |
|---|---|---|
| Asking for JSON in the prompt | 3 / 5, then a crash | Stopped at message 2 |
| Schema-constrained output + validation + fallback | **0** | **5 / 5** |

**Hallucination control.** Without context, the small model invented meanings for "RAG". With a grounded prompt, it answered correctly from the given context and replied "I don't know" to a question outside it.

**Cost.** Estimated monthly LLM cost for a RAG support chatbot (4 messages per conversation, about 3,000 input and 200 output tokens per message), using list prices from December 2026:

| Model | 1,000 conversations | 10,000 conversations |
|---|---|---|
| Claude Haiku 5.5 (small) | $1.60 | $16 |
| Claude Fable 5.2 (flagship) | $128 | $1,280 |
| GPT-6.3 Astra (flagship) | $140.80 | $1,408 |

For document-based support, a small model plus good retrieval is usually enough, at a fraction of the cost.

## Getting started

Requirements: Python 3.12+, [uv](https://docs.astral.sh/uv/), [Ollama](https://ollama.com/).

```bash
git clone https://github.com/oussama959/llm-gateway.git
cd llm-gateway
uv sync
ollama pull llama3.2
```

Create a `.env` file (see `.env.example`):

```
OLLAMA_MODEL=llama3.2
OPENAI_API_KEY=your-key-here   # optional
OPENAI_MODEL=your-model-here   # optional
```

Run the API:

```bash
uv run python -m uvicorn api:app --reload --app-dir src
```

Then open `http://127.0.0.1:8000/docs`.

## Project structure

```
src/
├── llm.py          # provider interface: chat, chat_json, chat_stream
├── models.py       # Pydantic schemas (support ticket)
├── api.py          # FastAPI endpoints
├── cost.py         # monthly LLM cost calculator
├── test_chat.py    # grounded answers / "I don't know" test
├── test_json.py    # structured output test on customer messages
└── test_stream.py  # streaming client test
```

## Next steps

- Retrieval over real documents (embeddings + vector database)
- Source citations in answers
- Web chat interface and deployment

## Author

**Oussama** · AI Agent & RAG Developer · Python, LangChain, LLM chatbots
GitHub: [oussama959](https://github.com/oussama959)
