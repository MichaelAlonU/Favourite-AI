import os
from dotenv import load_dotenv

load_dotenv()

# --- API KEYS ---
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
HF_TOKEN = os.getenv("HF_TOKEN")

if not GEMINI_API_KEY:
    raise RuntimeError("Missing GEMINI_API_KEY")

if not HF_TOKEN:
    raise RuntimeError("Missing HF_TOKEN environment variable")

# --- MODEL WHITELISTS ---
GEMINI_MODELS = {
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
}

GROQ_MODELS = {
    "llama-3.1-8b-instant",
    "qwen/qwen3-32b",
}

HF_MODELS = {
    "moonshotai/Kimi-K2-Instruct-0905",
    "Qwen/Qwen2.5-72B-Instruct",
}

# --- PROMPT ---
BASE_PROMPT = "Answer briefly and clearly. Question: "
