from typing import Literal
from fastapi import FastAPI
from pydantic import BaseModel
from llm import chat, chat_json
from models import Ticket
from fastapi.responses import StreamingResponse
from llm import chat, chat_json, chat_stream

app = FastAPI(title="LLM Gateway")

# Ce que l'API reçoit et renvoie
class ChatRequest(BaseModel):
    question: str
    provider: Literal["ollama", "openai"] = "ollama"

class ChatResponse(BaseModel):
    answer: str
    tokens: int

class ClassifyRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
def chat_endpoint(req: ChatRequest):
    answer, tokens = chat(req.question, provider=req.provider)
    return ChatResponse(answer=answer, tokens=tokens)

@app.post("/classify", response_model=Ticket)
def classify(req: ClassifyRequest):
    try:
        return chat_json(req.message, Ticket)
    except ValueError:
        return Ticket(category="other", urgency="medium", needs_human=True,
                      summary="Automatic classification failed")

@app.post("/chat/stream")
def chat_stream_endpoint(req: ChatRequest):
    return StreamingResponse(
        chat_stream(req.question, provider=req.provider),
        media_type="text/plain")