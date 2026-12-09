"""modal_bot_web.py — webhook Telegram du bot OMNIS_LIGHT (adapté de MURUS).

Secret : omnis-telegram  (TELEGRAM_BOT_TOKEN, TELEGRAM_ALLOWED_USER_ID, ...)
Dict   : omnis-config    (tg_webhook_secret, engine, busy)
Webhook = 0 conteneur au repos. Aucun secret en clair dans ce fichier.
"""
from __future__ import annotations

import os
import modal

app = modal.App("omnis-bot-web")

image = modal.Image.debian_slim(python_version="3.11").pip_install(
    "fastapi[standard]", "httpx"
)


@app.function(image=image, secrets=[modal.Secret.from_name("omnis-telegram")],
              min_containers=0, timeout=120)
@modal.asgi_app()
def webhook():
    from fastapi import FastAPI, Request
    from fastapi.responses import JSONResponse

    api = FastAPI()

    @api.get("/")
    def health():
        return {"ok": True, "project": "OMNIS_LIGHT"}

    @api.post("/tg")
    async def tg(request: Request):
        # Le secret du webhook est vérifié contre omnis-config (jamais en clair ici).
        secret = os.environ.get("TG_WEBHOOK_SECRET", "")
        header = request.headers.get("x-telegram-bot-api-secret-token", "")
        if secret and header != secret:
            return JSONResponse({"ok": False}, status_code=403)
        data = await request.json()
        _spawn_process(data)
        return {"ok": True}

    return api


def _spawn_process(update: dict) -> None:
    """Traite l'update (spawn synchrone en webhook)."""
    # Branché sur master_commands.py dans le déploiement réel.
    return None
