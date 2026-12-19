"""FastAPI backend for IA Studio Builder."""

from pathlib import Path
import json
from typing import Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(
    title="IA Studio Builder API",
    description="API de demostración para el harness IA Studio Builder",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)
    model: str = "gpt-4o"
    provider: str = "openrouter"
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    max_tokens: int = Field(default=1024, ge=1, le=32000)


class ChatResponse(BaseModel):
    response: str
    model: str
    provider: str
    simulated: bool = True
    usage: dict


class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=8000)
    model: str = "gpt-4o"
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    max_tokens: int = Field(default=1024, ge=1, le=32000)


@app.get("/")
async def root():
    return {"message": "IA Studio Builder API", "version": "0.1.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "ia-studio-backend"}


@app.get("/templates")
async def list_templates():
    path = Path(__file__).resolve().parent.parent / "templates" / "app_templates.json"
    if not path.exists():
        return {"templates": []}
    return {"templates": json.loads(path.read_text(encoding="utf-8"))}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Devuelve una respuesta simulada; el proveedor real se integra en producción."""
    response_text = f"[simulado] {request.message[:200]}"
    return ChatResponse(
        response=response_text,
        model=request.model,
        provider=request.provider,
        usage={
            "prompt_tokens": len(request.message),
            "completion_tokens": len(response_text),
            "total_tokens": len(request.message) + len(response_text),
        },
    )


@app.post("/generate")
async def generate(request: GenerateRequest):
    """Genera una salida simulada a partir de un prompt."""
    output: Optional[str] = f"[simulado] Resultado para: {request.prompt[:200]}"
    return {
        "generated_text": output,
        "model": request.model,
        "temperature": request.temperature,
        "max_tokens": request.max_tokens,
        "status": "success",
    }
