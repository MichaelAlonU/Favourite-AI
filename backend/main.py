from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import AskRequest, AskResponse
# from providers.router import generate_answer delete
from services.ai_service import ask_ai
from db import save_log, init_db
from config import GEMINI_MODELS, GROQ_MODELS, HF_MODELS
#uvicorn main:app --reload --port 8000

init_db()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/models")
def get_models():
    return {
        "gemini": sorted(GEMINI_MODELS),
        "groq": sorted(GROQ_MODELS),
        "huggingface": sorted(HF_MODELS),
    }

@app.post("/ask", response_model=AskResponse)
async def ask(req: AskRequest):
    if not req.question.strip():
        raise HTTPException(status_code=400, detail="Empty question")

    result = await ask_ai(req.question, req.provider, req.model);
    answer = result["response"]
    provider_used = result["provider"]  
    latency_ms = result["latency_ms"]

    save_log(provider_used, req.model, req.question, answer, latency_ms)
    print(f"Logged: {provider_used}, latency: {latency_ms}ms")

    return AskResponse(
        status="ok",
        model=req.model,
        answer=answer,
        fallback = result["fallback"], 
        cached = result["cached"],
        latency_ms = latency_ms
        )
