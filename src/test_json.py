from typing import Literal
from pydantic import BaseModel, Field
from llm import chat_json
from models import Ticket


messages = [
    "I was charged twice this month and nobody answers my emails. This is unacceptable!",
    "Hi, where is my order #4521? It was supposed to arrive yesterday.",
    "The app crashes every time I open the settings page.",
    "Do you have a dark mode?",
    "I want to speak to a real person right now.",
]

for msg in messages:
    ticket = chat_json(msg, Ticket)
    print(msg)
    print("  ->", ticket.model_dump(), "\n")