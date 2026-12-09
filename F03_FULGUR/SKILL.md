---
name: f03-fulgur
description: Bras armé Gemini d'OMNIS_LIGHT. Rend la vidéo finale dans l'ordinateur Gemini avec OpenCV (recadrage/suivi), Pillow (texte/glow animé) et l'audio déjà mixé par F02_RESONANCE. Pour un clip unique, depuis le téléphone. Skill DEV — la version exécutable est f03-fulgur-gemini.
---

# F03_FULGUR — Le bras rapide

> Il **n'a rien à décider**. Il lit les 4 JSON + l'audio de F02 et il grave le mp4.
> Il tourne dans l'ordinateur Gemini (Python, OpenCV, Pillow, FFmpeg).
> Son jumeau `F04_MACHINA` fait la même chose avec Remotion — **même entrée, même sortie**.

## Rôle

1. **Assembler** selon `cutlist.json` (couper, réordonner).
2. **Recadrer** en 9:16 et suivre le sujet (OpenCV) si le codex le demande.
3. **Dessiner** le texte mot par mot avec glow/contour/3D (Pillow).
4. **Appliquer** zoom, vignette, grain, shake.
5. **Muxer** `audio_final.mp3` fourni par F02 — **jamais de musique propre**.
6. **Respecter** `ending` (freeze/fade/loop) exactement comme F04.

## Entrées (`IN/`)

| Fichier | Origine |
|---|---|
| `video_raw.mp4` | toi |
| `cutlist.json`, `recit.json`, `codex.json`, `metadata.json` | `F01_CERVEAU/OUT/` après gate |
| `audio_final.mp3`, `audio_map.json` | `F02_RESONANCE/OUT/` |

## Sortie (`OUT/`)

`clean_final.mp4` — 1080×1920, 30 fps, H.264, métadonnées effacées, -14 LUFS.

## Règles d'or

- **Aucune décision de montage** : tout vient des JSON.
- **Aucune musique** : l'audio est muxé tel quel.
- **Frames absolues calculées ici** : `segment_id` + offset → frame, via `cutlist.json`.
- **Fin identique à F04** : `codex.ending` + `audio_map.ending.fade_from`.
- **Wipe métadonnées** : `-map_metadata -1` (`F04_CENSURA` fusionné ici).

## Comment lancer

Ouvrir `f03-fulgur-gemini/SKILL.md` dans Gemini et uploader les 6 fichiers.
Le skill produit le mp4 dans le chat. Voir `REFERENCE.md` pour les limites du sandbox.
