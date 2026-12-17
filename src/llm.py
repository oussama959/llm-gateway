import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # lit le fichier .env

PROVIDERS = {
    "ollama": {
        "base_url": "http://localhost:11434/v1",  # Ollama sur ton PC
        "api_key": "ollama",                       # Ollama n'a pas besoin de vraie clé
        "model": os.getenv("OLLAMA_MODEL"),
    },
    "openai": {
        "base_url": None,                          # serveur OpenAI par défaut
        "api_key": os.getenv("OPENAI_API_KEY"),
        "model": os.getenv("OPENAI_MODEL"),
    },
}

def chat(question, provider="ollama", system=None):
    p = PROVIDERS[provider]
    client = OpenAI(base_url=p["base_url"], api_key=p["api_key"])
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": question})
    reply = client.chat.completions.create(model=p["model"], messages=messages)
    return reply.choices[0].message.content, reply.usage.total_tokens