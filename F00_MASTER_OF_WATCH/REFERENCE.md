# F00_MASTER_OF_WATCH — REFERENCE (DEV)

## Architecture

```
Telegram (webhook)
   → POST /tg  (FastAPI sur Modal)
   → process_update()
   → master_commands.py
        ├── /run F01  → job cerveau
        ├── /run F02  → job audio
        ├── /run F03  → job rendu Gemini
        ├── /run F04  → job rendu Remotion (Modal + GH Actions)
        └── /deploy   → workflow GitHub Actions
```

Webhook = **0 conteneur au repos** (pas de polling, pas de watchdog).
Cold start ~1–10 s au premier message.

## Secrets (noms uniquement, jamais de valeurs)

| Emplacement | Nom |
|---|---|
| Secret Modal | `omnis-telegram` |
| Variable secret | `TELEGRAM_BOT_TOKEN` |
| Variable secret | `TELEGRAM_ALLOWED_USER_ID` |
| Variables secret | `MODAL_TOKEN_ID`, `MODAL_TOKEN_SECRET`, `GITHUB_TOKEN`, `GITHUB_REPO` |
| Dict Modal | `omnis-config` (clés : `tg_webhook_secret`, `engine`, `busy`) |

⚠️ **Un seul bot par projet** : ne jamais réutiliser le token de MURUS.
Un token différent pour chaque projet (sinon HTTP 409).

## Choix du moteur

`engine = gemini | remotion`
- `gemini` → F03_FULGUR (dans l'ordinateur Gemini).
- `remotion` → F04_MACHINA (Modal + GitHub Actions).

Le choix est demandé par le bot avant chaque rendu (`/oui` `/non`).

## Convention de nommage des secrets

Le préfixe `omnis-` est **propre à ce projet** :
- secret Modal : `omnis-telegram`
- Dicts : `omnis-config`, `omnis-botstate`, `omnis-spend`
- Volume : `omnis-assets`

Aucune valeur de token n'est écrite dans les fichiers de ce dépôt.

## Dette / décisions

- Polling supprimé (drip ~5 $/mois) → webhook seul.
- Watchdog supprimé.
- Le code est une **adaptation** de MURUS : seules les commandes et le token changent.
- Le gate humain reste dans le bot (`/gate`, `/oui`, `/non`).
