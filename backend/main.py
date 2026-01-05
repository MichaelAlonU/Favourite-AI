from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import AskRequest, AskResponse
from providers.router import generate_answer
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
def ask(req: AskRequest):
    if not req.question.strip():
        raise HTTPException(status_code=400, detail="Empty question")

    answer = generate_answer(
        provider=req.provider,
        model=req.model,
        question=req.question
    )

    save_log(req.provider, req.model, req.question, answer)

    return AskResponse(
        status="ok",
        model=req.model,
        answer=answer
    )
