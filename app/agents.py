"""Routeur et spécialistes de l'aide NOVA.

Aucun modèle local : les agents classent la question, cherchent les passages
utiles dans `knowledge/` et laissent la rédaction à GitHub Models quand un
jeton est disponible.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

KNOWLEDGE_DIR = Path(__file__).resolve().parent.parent / "knowledge"
MAX_QUESTION = 500

# Mots trop courants : ils ne guident pas la recherche.
STOPWORDS = {
    "le", "la", "les", "un", "une", "des", "du", "de", "d", "et", "ou", "a", "au", "aux",
    "en", "dans", "pour", "par", "sur", "avec", "sans", "que", "qui", "quoi", "quel",
    "quelle", "quels", "quelles", "comment", "pourquoi", "quand", "ou", "est", "sont",
    "etre", "avoir", "fait", "faire", "peux", "peut", "je", "tu", "il", "elle", "nous",
    "vous", "ils", "elles", "mon", "ma", "mes", "ton", "ta", "tes", "son", "sa", "ses",
    "ce", "cet", "cette", "ces", "se", "ne", "pas", "plus", "moins", "tres", "bien",
    "the", "an", "of", "to", "in", "on", "for", "and", "or", "is", "are", "it", "this",
    "that", "how", "what", "why", "when", "where", "i", "you", "we", "they", "my",
    "your", "do", "does", "can", "please", "merci", "nova",
}


@dataclass(frozen=True)
class Agent:
    name: str
    label: str
    doc: str
    keywords: tuple[str, ...]


AGENTS: tuple[Agent, ...] = (
    Agent(
        "services",
        "Services",
        "services.md",
        (
            "service", "services", "systemd", "systemctl", "unite", "unité", "redemarrer",
            "redémarrer", "demarrer", "démarrer", "arreter", "arrêter", "journal", "logs",
            "actif", "inactif", "echec", "échec", "panne", "daemon", "unit",
        ),
    ),
    Agent(
        "network",
        "Réseau",
        "network.md",
        (
            "reseau", "réseau", "ip", "adresse", "port", "ports", "pare-feu", "firewall",
            "firewalld", "dns", "tailscale", "ping", "connexion", "interface", "route",
            "socket", "ss", "nmcli", "https", "certificat",
        ),
    ),
    Agent(
        "ai",
        "NOVA AI Studio",
        "ai.md",
        (
            "ia", "studio", "projet", "projets", "modele", "modèle", "modele", "dataset",
            "datasets", "entrainement", "entraînement", "neurone", "neurones", "assistant",
            "ollama", "training", "token", "github",
        ),
    ),
    Agent(
        "files",
        "Fichiers",
        "files.md",
        (
            "fichier", "fichiers", "dossier", "dossiers", "upload", "televerser",
            "téléverser", "telecharger", "télécharger", "racine", "edition", "édition",
            "permission", "permissions", "lecture", "ecriture", "écriture", "csv",
        ),
    ),
    Agent(
        "diagnostic",
        "Diagnostic",
        "diagnostic.md",
        (
            "diagnostic", "sante", "santé", "score", "rapport", "note", "lent", "lente",
            "surchauffe", "memoire", "mémoire", "ram", "disque", "cpu", "erreur", "erreurs",
        ),
    ),
    Agent(
        "general",
        "Général",
        "general.md",
        (
            "installer", "installation", "compte", "mot", "passe", "connexion", "session",
            "sauvegarde", "backup", "mise", "jour", "update", "alpha", "theme", "thème",
            "langue", "profil", "droits", "role", "rôle",
        ),
    ),
)


@dataclass(frozen=True)
class Section:
    doc: str
    title: str
    text: str


_SECTIONS_CACHE: dict[str, tuple[Section, ...]] = {}


def _tokens(text: str) -> list[str]:
    words = re.findall(r"[a-zàâäéèêëîïôöùûüç0-9]+", text.lower())
    return [w for w in words if len(w) >= 3 and w not in STOPWORDS]


def load_sections(doc: str) -> tuple[Section, ...]:
    """Découpe un document de `knowledge/` en sections `## Titre`."""
    if doc in _SECTIONS_CACHE:
        return _SECTIONS_CACHE[doc]
    path = KNOWLEDGE_DIR / doc
    raw = path.read_text(encoding="utf-8") if path.is_file() else ""
    sections: list[Section] = []
    for part in re.split(r"^## ", raw, flags=re.MULTILINE):
        part = part.strip()
        if not part or part.startswith("# "):
            continue
        title, _, body = part.partition("\n")
        text = body.strip()
        if text:
            sections.append(Section(doc=doc, title=title.strip(), text=text))
    _SECTIONS_CACHE[doc] = tuple(sections)
    return _SECTIONS_CACHE[doc]


def _agent_score(agent: Agent, question: str, tokens: list[str]) -> tuple[int, list[Section]]:
    lowered = question.lower()
    keyword_score = sum(3 for word in agent.keywords if word in lowered)

    ranked: list[tuple[int, Section]] = []
    for section in load_sections(agent.doc):
        haystack = f"{section.title} {section.text}".lower()
        title_lower = section.title.lower()
        score = sum(2 if token in title_lower else 1 for token in set(tokens) if token in haystack)
        ranked.append((score, section))
    ranked.sort(key=lambda item: (-item[0], item[1].title))

    best_sections = [section for score, section in ranked[:2] if score > 0]
    return keyword_score + (ranked[0][0] if ranked else 0), best_sections


def select(question: str) -> tuple[Agent, list[Section]]:
    """Choisit l'agent le plus proche de la question et ses passages utiles."""
    text = (question or "").strip()[:MAX_QUESTION]
    if not text:
        raise ValueError("Question vide.")
    tokens = _tokens(text)

    best_agent = AGENTS[-1]
    best_score = -1
    best_sections: list[Section] = []
    for agent in AGENTS:
        score, sections = _agent_score(agent, text, tokens)
        if score > best_score:
            best_agent, best_score, best_sections = agent, score, sections

    if not best_sections:
        fallback = load_sections("general.md")
        best_sections = list(fallback[:1])
    return best_agent, best_sections


def build_context(sections: list[Section]) -> str:
    return "\n\n".join(f"[{section.title}]\n{section.text}" for section in sections)


def local_answer(sections: list[Section]) -> str:
    if not sections:
        return (
            "Je n'ai pas cette réponse dans mon guide. "
            "Regardez la page concernée de NOVA ou le README du projet."
        )
    return "\n\n".join(section.text for section in sections)


def sources_for(sections: list[Section]) -> list[dict[str, str]]:
    seen: set[str] = set()
    sources: list[dict[str, str]] = []
    for section in sections:
        if section.title in seen:
            continue
        seen.add(section.title)
        sources.append({"title": section.title, "doc": section.doc})
    return sources


def agents_info() -> list[dict[str, str]]:
    return [{"name": agent.name, "label": agent.label, "doc": agent.doc} for agent in AGENTS]
