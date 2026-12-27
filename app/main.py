"""Service d'aide NOVA : un routeur, six agents, zéro modèle dans l'app."""
from __future__ import annotations

import hmac
import os

from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

from app.agents import (
    MAX_QUESTION,
    agents_info,
    build_context,
    local_answer,
    select,
    sources_for,
)
from app.llm import complete

app = FastAPI(
    title="NOVA Help AI",
    description="Petite IA d'aide pour NOVA Server Manager (essaim d'agents).",
    version="0.1.0",
)


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=MAX_QUESTION)
    lang: str = Field(default="fr", pattern="^(fr|en)$")


def _check_key(api_key: str | None) -> None:
    expected = os.getenv("NOVA_HELP_API_KEY", "").strip()
    if expected and not hmac.compare_digest(api_key or "", expected):
        raise HTTPException(status_code=401, detail="Clé API invalide.")


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "service": "nova-help-ai",
        "agents": agents_info(),
        "llm": bool(os.getenv("GITHUB_TOKEN", "").strip()),
        "model": os.getenv("NOVA_HELP_MODEL", "openai/gpt-4o-mini"),
    }


@app.post("/v1/chat")
async def chat(payload: ChatRequest, x_api_key: str | None = Header(default=None)) -> dict:
    _check_key(x_api_key)
    try:
        agent, sections = select(payload.question)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    context = build_context(sections)
    written = await complete(payload.question, context, lang=payload.lang)
    answer = written or local_answer(sections)
    return {
        "answer": answer,
        "agent": agent.name,
        "agent_label": agent.label,
        "mode": "github-models" if written else "local",
        "sources": sources_for(sections),
    }
