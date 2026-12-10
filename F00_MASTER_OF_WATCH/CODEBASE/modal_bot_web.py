"""modal_bot_web.py — webhook Telegram du bot OMNIS_LIGHT.

Secret Modal : omnis-telegram
  TELEGRAM_BOT_TOKEN        (token du bot, dedie a CE projet)
  TELEGRAM_ALLOWED_USER_ID  (ID Telegram autorise)
Dict Modal   : omnis-config  (tg_webhook_secret, engine, busy, gate)

Webhook = 0 conteneur au repos (pas de polling, pas de watchdog).
Aucun secret en clair dans ce fichier : tout vient de os.environ.
"""
import os
import modal

app = modal.App("omnis-bot-web")

image = modal.Image.debian_slim(python_version="3.11").pip_install(
    "fastapi[standard]", "httpx"
)

CONFIG = modal.Dict.from_name("omnis-config", create_if_missing=True)

HELP = """*OMNIS_LIGHT — Veilleur*

/start · /aide — présentation
/run F01 — cerveau (analyse + 4 JSON)
/run F02 — audio (musique + SFX)
/run F03 — rendu Gemini
/run F04 — rendu Remotion
/gate — voir les 4 JSON à valider
/oui · /non — valider / rejeter
/statut — état des frégates
/budget · /seuil N — budget
/deploy — GitHub Actions → Modal

Séquence : F01 → gate → F02 → F03 ou F04."""

FRIGATES = {
    "F01": "F01_CERVEAU — analyse, coupe, 4 JSON",
    "F02": "F02_RESONANCE — mix audio",
    "F03": "F03_FULGUR — rendu Gemini (Pillow)",
    "F04": "F04_MACHINA — rendu Remotion (Modal/Actions)",
}


def _allowed(user_id: int) -> bool:
    raw = os.environ.get("TELEGRAM_ALLOWED_USER_ID", "").strip()
    if not raw:
        return True
    return str(user_id) in [x.strip() for x in raw.split(",") if x.strip()]


@app.function(
    image=image,
    secrets=[modal.Secret.from_name("omnis-telegram")],
    min_containers=0,
    timeout=120,
)
@modal.asgi_app()
def webhook():
    import httpx
    from fastapi import FastAPI, Request
    from fastapi.responses import JSONResponse

    api = FastAPI()
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "")
    base = "https://api.telegram.org/bot" + token

    def send(chat_id: int, text: str) -> None:
        with httpx.Client(timeout=10) as client:
            client.post(base + "/sendMessage", json={
                "chat_id": chat_id,
                "text": text,
                "parse_mode": "Markdown",
            })

    def handle(text: str, chat_id: int) -> None:
        cmd = text.strip().split()[0].lower() if text.strip() else ""
        if cmd in ("/start", "/aide"):
            send(chat_id, HELP)
        elif cmd == "/statut":
            gate = CONFIG.get("gate", "ouvert")
            engine = CONFIG.get("engine", "non choisi")
            busy = CONFIG.get("busy", False)
            send(chat_id, f"*Statut OMNIS_LIGHT*\nGate: {gate}\nMoteur: {engine}\nOccupé: {busy}")
        elif cmd == "/run":
            parts = text.strip().split()
            key = parts[1].upper() if len(parts) > 1 else ""
            if key not in FRIGATES:
                send(chat_id, "Usage : /run F01 | F02 | F03 | F04")
                return
            if key != "F01" and CONFIG.get("gate") != "valide":
                send(chat_id, "⛔ Gate non validé. Lance /gate puis /oui.")
                return
            CONFIG.put("busy", True)
            send(chat_id, FRIGATES[key] + "\n→ job lancé.")
        elif cmd == "/gate":
            send(chat_id, "Gate : 4 JSON à valider avant F02.\n/cutlist · /recit · /codex · /metadata\nRéponds /oui ou /non.")
        elif cmd == "/oui":
            CONFIG.put("gate", "valide")
            send(chat_id, "✅ Gate validé. Tu peux lancer /run F02.")
        elif cmd == "/non":
            CONFIG.put("gate", "ouvert")
            send(chat_id, "❌ Gate rejeté. Retour vers F01.")
        elif cmd == "/budget":
            send(chat_id, "Budget : voir le dashboard Modal du profil nickzabi90.")
        elif cmd == "/deploy":
            send(chat_id, "Déploiement GitHub Actions → Modal (à brancher sur le workflow).")
        else:
            send(chat_id, "Commande inconnue. Tape /aide.")

    @api.get("/")
    def health():
        return {"ok": True, "project": "OMNIS_LIGHT"}

    @api.post("/tg")
    async def tg(request: Request):
        expected = await CONFIG.get.aio("tg_webhook_secret", "")
        if expected and request.headers.get("x-telegram-bot-api-secret-token", "") != expected:
            return JSONResponse({"ok": False}, status_code=403)
        data = await request.json()
        message = data.get("message") or {}
        user = message.get("from") or {}
        uid = int(user.get("id", 0))
        text = message.get("text", "")
        print(f"TG_UPDATE chat_id={uid} username={user.get('username')} text={text!r}", flush=True)
        if not _allowed(uid):
            return {"ok": True}
        handle(text, int(message.get("chat", {}).get("id", uid)))
        return {"ok": True}

    return api
