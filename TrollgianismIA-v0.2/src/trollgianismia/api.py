"""API HTTP opcional: iniciar com `uvicorn trollgianismia.api:app` após instalar [api]."""
from .cli import build_engine

try:
    from fastapi import FastAPI, HTTPException
    from pydantic import BaseModel, Field
except ImportError as exc:  # pragma: no cover - opcional
    raise RuntimeError("Instale a extra opcional com: pip install -e '.[api]'") from exc

app = FastAPI(title="TrollgianismIA API", version="0.2.0")
engine = build_engine()


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=20000)
    conversation_id: str = Field(default="default", min_length=1, max_length=100)


class ChatResponse(BaseModel):
    reply: str


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "name": "TrollgianismIA"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    try:
        return ChatResponse(reply=engine.chat(request.message, request.conversation_id))
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
