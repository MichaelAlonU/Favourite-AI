from pydantic import BaseModel


class AskRequest(BaseModel):
    provider: str = "gemini"
    model: str
    question: str

class AskResponse(BaseModel):
    status: str
    model: str
    answer: str
    fallback: bool | None = None
    cached: bool | None = None
    latency_ms: int | None = None
