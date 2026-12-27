# NOVA AI Studio

NOVA AI Studio est encore en fabrication. Il s'active avec **Paramètres → Interface → Mode Alpha**.

## Créer un projet

1. Ouvrez **NOVA AI Studio**.
2. Cliquez sur **Nouveau projet**.
3. Choisissez un nom et un modèle : `Projet NOVA` (complet) ou `Projet vide`.

Chaque projet est isolé : fichiers, datasets, modèles et terminal séparés.
Aucun projet n'est créé automatiquement.

## Importer un dataset

Ouvrez un projet, puis **Datasets**.
Importez un fichier CSV, JSON ou TXT, ou créez un dataset vide.
Le découpage par défaut est 70 % entraînement, 15 % validation, 15 % test.

## Lancer un entraînement

1. Ouvrez l'onglet **Entraînement**.
2. Choisissez le dataset et les paramètres (couches, epochs, taux d'apprentissage).
3. Cliquez sur **Démarrer**.

Vous pouvez mettre en pause, reprendre ou arrêter l'entraînement.
Les entraînements interrompus par un redémarrage sont marqués au démarrage suivant.

## Modèles

L'onglet **Modèles** permet d'évaluer, comparer, exporter et importer un modèle (`.novamodel`).
Un modèle exporté peut être réutilisé dans un autre projet.

## Assistant local

L'assistant du studio propose des corrections et des explications.
Il ne modifie jamais un fichier tout seul : vous validez chaque changement.

## GitHub Models

Ce service d'aide peut utiliser GitHub Models pour rédiger ses réponses.
Définissez `GITHUB_TOKEN` sur le service d'aide, pas dans NOVA.
