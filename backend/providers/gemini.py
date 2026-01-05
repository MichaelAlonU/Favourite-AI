import os
from google import genai
from config import GEMINI_API_KEY

_client = None

def get_client():
    global _client
    if _client is None:
        _client = genai.Client(api_key=GEMINI_API_KEY)
    return _client

def generate(model, prompt):
    client = get_client()
    response = client.models.generate_content(
        model=model,
        contents=prompt
    )
    return (response.text or "").strip()
