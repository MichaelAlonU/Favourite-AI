from fastapi import HTTPException

from config import (
    BASE_PROMPT,
    GEMINI_MODELS,
    GROQ_MODELS,
    HF_MODELS,
)
from . import gemini, groq, huggingface


def generate_answer(provider, model, question):
    prompt = BASE_PROMPT + question

    if provider == "gemini":
        if model not in GEMINI_MODELS:
            raise HTTPException(400, "Invalid Gemini model")
        return gemini.generate(model, prompt)

    if provider == "groq":
        if model not in GROQ_MODELS:
            raise HTTPException(400, "Invalid Groq model")
        return groq.generate(model, prompt)

    if provider == "huggingface":
        if model not in HF_MODELS:
            raise HTTPException(400, "Invalid HuggingFace model")
        return huggingface.generate(model=model, prompt=prompt)

    raise HTTPException(400, "Unknown provider")
