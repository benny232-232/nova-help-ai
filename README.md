# NOVA Help AI

Petite IA d'aide pour **NOVA Server Manager**.

Le dépôt contient le service et sa base de connaissances. L'application NOVA ne contient **aucun modèle** : elle envoie la question à ce service par HTTP. Le poids de l'IA reste donc hors de NOVA.

## Agents

Le service utilise un petit « essaim » d'agents spécialisés :

| Agent | Domaine |
| --- | --- |
| `services` | Services systemd, redémarrage, journaux |
| `network` | IP, ports, pare-feu, DNS, Tailscale |
| `ai` | NOVA AI Studio, projets, datasets, entraînement |
| `files` | Fichiers, dossiers, droits, téléchargement |
| `diagnostic` | Rapport de diagnostic, note de santé, pannes |
| `general` | Installation, compte, sauvegardes, mises à jour |

Un **routeur** choisit l'agent. Chaque agent cherche les passages utiles dans le dossier `knowledge/`. Si `GITHUB_TOKEN` est défini, la réponse est rédigée par **GitHub Models** (aucun poids local). Sinon, le service répond avec les passages du guide.

## Lancer le service

```bash
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8090
```

Ou avec Docker :

```bash
docker build -t nova-help-ai .
docker run --rm -p 8090:8090 --env-file .env nova-help-ai
```

Test rapide :

```bash
curl -s http://127.0.0.1:8090/health
curl -s -X POST http://127.0.0.1:8090/v1/chat \
  -H 'Content-Type: application/json' \
  -d '{"question":"Comment redémarrer un service ?"}'
```

## Variables

| Variable | Défaut | Rôle |
| --- | --- | --- |
| `NOVA_HELP_API_KEY` | vide | Clé partagée exigée dans l'en-tête `X-Api-Key`. Vide = pas d'authentification (réseau local seulement). |
| `GITHUB_TOKEN` | vide | Jeton GitHub avec accès à GitHub Models. Vide = réponses locales. |
| `NOVA_HELP_MODEL` | `openai/gpt-4o-mini` | Modèle GitHub Models. |
| `NOVA_HELP_LLM_URL` | `https://models.github.ai/inference/chat/completions` | Point d'entrée compatible OpenAI. |

Voir `.env.example`.

## Routes

- `GET /health` : état, agents, mode IA.
- `POST /v1/chat` : `{"question": "..."}` → `{answer, agent, agent_label, mode, sources}`.

## Brancher NOVA

Sur le serveur NOVA, dans `/etc/nova/nova.env` :

```bash
NOVA_HELP_AI_URL=http://127.0.0.1:8090
NOVA_HELP_AI_KEY=une-cle-longue-et-aleatoire
```

Puis redémarrez `nova.service`. Le bouton **Aide** apparaît dans l'interface et utilise `POST /api/help/ask`.

Le service doit écouter sur `127.0.0.1` ou être protégé par `NOVA_HELP_API_KEY` s'il est exposé.

## Ajouter une réponse

Modifiez un fichier de `knowledge/` (sections `## Titre`). Les agents trouvent les sections par mots-clés. Aucun redémarrage du code n'est nécessaire : les fichiers sont relus au besoin.

## Tests

```bash
python -m unittest discover -s tests
```
