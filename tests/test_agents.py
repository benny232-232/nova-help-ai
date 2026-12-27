"""Tests du routeur d'agents (sans FastAPI ni réseau)."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.agents import agents_info, local_answer, select, sources_for  # noqa: E402


class RouterTests(unittest.TestCase):
    def test_services_question(self) -> None:
        agent, sections = select("Comment redémarrer un service ?")
        self.assertEqual(agent.name, "services")
        self.assertTrue(sections)
        self.assertIn("Redémarrer", sections[0].title)

    def test_network_question(self) -> None:
        agent, _ = select("Quelle est l'adresse IP du serveur ?")
        self.assertEqual(agent.name, "network")

    def test_ai_question(self) -> None:
        agent, _ = select("Comment lancer un entraînement de neurones ?")
        self.assertEqual(agent.name, "ai")

    def test_unknown_question_falls_back(self) -> None:
        agent, sections = select("Bonjour, qui es-tu ?")
        self.assertEqual(agent.name, "general")
        self.assertTrue(sections)

    def test_empty_question_rejected(self) -> None:
        with self.assertRaises(ValueError):
            select("   ")

    def test_answer_and_sources(self) -> None:
        agent, sections = select("Mon service minecraft est en échec")
        self.assertEqual(agent.name, "services")
        text = local_answer(sections)
        self.assertTrue(text.strip())
        sources = sources_for(sections)
        self.assertTrue(sources)
        self.assertEqual(sources[0]["doc"], "services.md")

    def test_agents_have_docs(self) -> None:
        names = {item["name"] for item in agents_info()}
        self.assertIn("general", names)
        self.assertEqual(len(names), 6)


if __name__ == "__main__":
    unittest.main()
