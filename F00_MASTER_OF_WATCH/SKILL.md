---
name: f00-master-of-watch
description: Frégate de contrôle d'OMNIS_LIGHT. Bot Telegram webhook (0 conteneur au repos) qui pilote F01_CERVEAU, F02_RESONANCE, F03_FULGUR et F04_MACHINA depuis le téléphone. Token et secret dédiés à ce projet, jamais partagés.
---

# F00_MASTER_OF_WATCH — Le veilleur

> **Une seule** frégate de contrôle par projet. Elle pilote les autres une par une.
> Code Telegram/Modal/Actions copié de MURUS ; seules les **commandes** et le **token**
> changent pour ce projet. **Jamais partagé** avec MURUS ou un autre projet
> (deux bots sur le même token = conflit HTTP 409).

## Rôle

- Recevoir les ordres depuis Telegram (webhook, pas de polling → 0 $ au repos).
- Lancer les frégates **une par une**, avec le **choix du moteur** (`gemini | remotion`).
- Afficher le statut, le budget, poser le gate humain (`/oui`, `/non`).
- Déployer via GitHub Actions → Modal.

## Commandes

| Commande | Action |
|---|---|
| `/start`, `/aide` | présentation |
| `/run F01` | lancer le cerveau (analyse + 4 JSON) |
| `/run F02` | mixer l'audio (nécessite music.mp3 + SFX + codex validé) |
| `/run F03` | rendu Gemini (Pillow) |
| `/run F04` | rendu Remotion (Modal + GH Actions) |
| `/gate` | afficher les 4 JSON à valider |
| `/oui` / `/non` | valider ou rejeter le gate |
| `/statut` | état courant des 4 frégates |
| `/budget`, `/seuil N` | suivi des dépenses |
| `/deploy` | GitHub Actions → Modal |

## Règles

- **Un seul bot, un seul token, un seul secret Modal nommé** `omnis-telegram`.
- Secrets **jamais** dans le code (secret Modal + secrets GitHub Actions).
- Le bot n'exécute **jamais** deux frégates en même temps.
- Le gate humain est **obligatoire** entre F01 et F02.

## Fichiers

`CODEBASE/master_commands.py` = la table des commandes (adaptée de MURUS).
`CODEBASE/modal_bot_web.py` = le webhook FastAPI/Modal.
`CODEBASE/workflows/` = les workflows GitHub Actions.
