"""Rédaction via GitHub Models (compatible OpenAI). Aucun modèle local."""
from __future__ import annotations

import os

import httpx

DEFAULT_URL = "https://models.github.ai/inference/chat/completions"
DEFAULT_MODEL = "openai/gpt-4o-mini"

SYSTEM_PROMPT = (
    "Tu es l'assistant d'aide de NOVA Server Manager. "
    "Réponds en français, avec des phrases courtes et des étapes numérotées. "
    "Utilise seulement le contexte fourni. "
    "Si le contexte ne suffit pas, dis-le et propose la page de NOVA à ouvrir. "
    "N'invente jamais de commande ni de chemin."
)

SYSTEM_PROMPT_EN = (
    "You are the help assistant of NOVA Server Manager. "
    "Answer in English with short sentences and numbered steps. "
    "Use only the given context. If it is not enough, say so and name the NOVA page to open. "
    "Never invent a command or a path."
)


async def complete(question: str, context: str, lang: str = "fr") -> str | None:
    """Rend une réponse rédigée, ou None si aucun jeton GitHub n'est configuré."""
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if not token:
        return None

    url = os.getenv("NOVA_HELP_LLM_URL", DEFAULT_URL).strip() or DEFAULT_URL
    model = os.getenv("NOVA_HELP_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL
    system = SYSTEM_PROMPT_EN if lang == "en" else SYSTEM_PROMPT

    payload = {
        "model": model,
        "temperature": 0.2,
        "max_tokens": 400,
        "messages": [
            {"role": "system", "content": f"{system}\n\nContexte du guide :\n{context}"},
            {"role": "user", "content": question},
        ],
    }
    try:
        async with httpx.AsyncClient(timeout=25.0) as client:
            response = await client.post(
                url,
                json=payload,
                headers={"Authorization": f"Bearer {token}", "Accept": "application/json"},
            )
        if response.status_code >= 400:
            return None
        data = response.json()
        choices = data.get("choices") or []
        if not choices:
            return None
        content = (choices[0].get("message") or {}).get("content")
        return content.strip() if isinstance(content, str) and content.strip() else None
    except (httpx.HTTPError, ValueError, KeyError, TypeError):
        return None
