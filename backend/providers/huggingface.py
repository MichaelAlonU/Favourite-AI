import os
from openai import OpenAI
from config import HF_TOKEN

_client = None

def get_client():
    global _client
    if _client is None:
        _client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=HF_TOKEN,
        )
    return _client

def generate(prompt: str, model: str) -> str:
    client = get_client()

    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ],
        max_tokens=512,
        temperature=0.7,
    )

    return response.choices[0].message.content.strip()
