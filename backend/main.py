from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import AskRequest, AskResponse
from services.ai_service import ask_ai
from db import save_log, init_db
from config import GEMINI_MODELS, GROQ_MODELS, HF_MODELS
from fastapi import Request
import time

RATE_LIMIT = 15          # Max requests
WINDOW_SECONDS = 360     # 15 req per 6 minutes per IP.. 

requests_log = {}  # {ip: [timestamps]}

#uvicorn main:app --reload --port 8000

init_db()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def check_rate_limit(ip: str) -> bool:
    now = time.time()
    if ip not in requests_log:
        requests_log[ip] = []

    requests_log[ip] = [
        timestamp for timestamp in requests_log[ip] 
        if now - timestamp < WINDOW_SECONDS
    ]
    if len(requests_log[ip]) >= RATE_LIMIT:
        return False
    
    requests_log[ip].append(now) 
    return True

@app.get("/models")
def get_models():
    return {
        "gemini": sorted(GEMINI_MODELS),
        "groq": sorted(GROQ_MODELS),
        "huggingface": sorted(HF_MODELS),
    }

@app.post("/ask", response_model=AskResponse)
async def ask(req: AskRequest, request: Request):

    client_ip = request.client.host

    if not check_rate_limit(client_ip):
        raise HTTPException(status_code=429, detail="Too many requests. Try again later.")

    if not req.question.strip():
        raise HTTPException(status_code=400, detail="Empty question")

    result = await ask_ai(req.question, req.provider, req.model)
    answer = result["response"]
    provider_used = result["provider"]  
    latency_ms = result["latency_ms"]

    save_log(provider_used, req.model, req.question, answer, latency_ms)
    print(f"Logged: {provider_used}, latency: {latency_ms}ms")

    return AskResponse(
        status="ok",
        model=provider_used,
        answer=answer,
        fallback = result["fallback"], 
        cached = result["cached"],
        latency_ms = latency_ms
        )
