# HANDOFF — OMNIS_LIGHT (projet clos, prêt à être repris)

## État au 2026-12-10

**But** : pipeline light de « narration texte » pour YouTube Shorts, sans voix IA,
transformé via le Codex en frégates. Testé et validé.

## Livrables

- **Repo** : https://github.com/gyutedy/OMNIS_LIGHT
- **Branche** : `codex/light-omnis` — commit `076ff83`
- **check_codex.py** : PASS ✓ (9/9 points)
- **Bot Telegram** : @Drogon134_bot — `/start`, `/aide`, `/statut` testés OK
- **Webhook** : `https://nickzabi90--omnis-bot-web-webhook.us-east.modal.run/tg`
- **Compte Modal** : profil `nickzabi90` (0 task au repos)
- **Secret Modal** : `omnis-telegram` (TELEGRAM_BOT_TOKEN + TELEGRAM_ALLOWED_USER_ID=7710898895)

## Architecture — 4 frégates + 1 contrôle

```
F01_CERVEAU   → cutlist.json / recit.json / codex.json / metadata.json
       ⛔ GATE HUMAIN (/gate → /oui)
F02_RESONANCE → audio_final.mp3 + audio_map.json  (audio-pont UNIQUE)
       ├─ F03_FULGUR  → clean_final.mp4 (ordinateur Gemini, Pillow/OpenCV, ~3 min)
       └─ F04_MACHINA → clean_final.mp4 (Remotion, Modal + GH Actions)
F00_MASTER_OF_WATCH → bot Telegram webhook
```

## Contrats (schema_version)

`omnis.cutlist.v1` · `omnis.recit.v1` · `omnis.text.v1` · `omnis.metadata.v1` · `omnis.audio.v1`

## Règles d'or (à réutiliser sur tout projet Codex)

1. Texte ancré sur `segment_id` + offset — jamais une frame brute.
2. 4 JSON séparés pour auditabilité.
3. Audio mixé **une seule fois**, muxé tel quel par les deux bras → aucune dérive.
4. `song_drop_at` = `emotional_peak` ; `fade_from` = `ending.start_s`.
5. Gate humain obligatoire entre le cerveau et l'exécution.
6. Nomenclature Codex stricte : le moteur n'est **jamais** un suffixe de nom
   (sinon `f03-fulgur-gemini-gemini/`).
7. Un seul bot/token par projet, secrets uniquement dans des secrets nommés.

## Leçons apprises (important pour le projet suivant)

- **Gemini exécute du code** dans son « ordinateur » : OpenCV + Pillow + NumPy + FFmpeg,
  ~3 min vérifiées, 100 Mo max, **pas d'internet** (les assets sont uploadés).
  Ne jamais affirmer que Gemini ne peut pas rendre une vidéo.
- **MediaPipe = le piège lourd** : supprimé. OpenCV à la demande suffit.
- **`from __future__ import annotations` casse FastAPI/UploadFile sous Modal** → interdit.
- **`charmap` Windows** : toujours `PYTHONIOENCODING=utf-8 PYTHONUTF8=1` pour `modal deploy`.
- **Push GitHub** : URL avec token en mémoire puis `git remote set-url` propre immédiatement
  (sinon le token reste dans `.git/config`).
- Les mkdir+cp initiaux (`CODEX.md`, `check_codex.py`, `MRM_CUSTOS.py`) viennent de MURUS.

## Sécurité — À FAIRE

- ⚠️ **Révoquer le token GitHub `ghp_fTfa…`** (compromis, affiché en clair dans le chat).
- ⚠️ Token du bot également exposé dans le chat → `/revoke` + `/token` chez BotFather si stricte sécurité voulue, puis mettre à jour le secret Modal.

## Non fait

- Aucun rendu vidéo réel testé (il faut uploader un clip + musique/SFX).
- `/deploy` (GitHub Actions → Modal) non câblé : le bot affiche un message générique.
- F00 est fonctionnel pour les commandes de base ; les `/run F0X` ne lancent pas encore
  de vrais jobs (état `busy` seulement).
