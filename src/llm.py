import os
from dotenv import load_dotenv
from openai import OpenAI
import json
from pydantic import BaseModel, ValidationError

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

def chat_json(question, schema: type[BaseModel], provider="ollama", retries=2):
    p = PROVIDERS[provider]
    client = OpenAI(base_url=p["base_url"], api_key=p["api_key"])
    json_schema = schema.model_json_schema()
    system = ("Classify the customer message. Follow these field rules strictly:\n"
              + json.dumps(json_schema))
    messages = [{"role": "system", "content": system},
                {"role": "user", "content": question}]
    fmt = {"type": "json_schema",
           "json_schema": {"name": schema.__name__, "schema": json_schema}}
    for attempt in range(retries + 1):
        reply = client.chat.completions.create(
            model=p["model"], messages=messages, response_format=fmt)
        text = reply.choices[0].message.content
        try:
            return schema.model_validate_json(text)
        except ValidationError as e:
            print(f"Essai {attempt + 1} invalide :", text[:150])
            messages += [{"role": "assistant", "content": text},
                         {"role": "user", "content": f"Invalid JSON: {e}. Fix it."}]
    raise ValueError("Le modèle n'a pas renvoyé de JSON valide")
def chat_stream(question, provider="ollama", system=None):
    p = PROVIDERS[provider]
    client = OpenAI(base_url=p["base_url"], api_key=p["api_key"])
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": question})
    stream = client.chat.completions.create(
        model=p["model"], messages=messages, stream=True)
    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content 