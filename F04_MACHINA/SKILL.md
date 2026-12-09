---
name: f04-machina
description: Bras armé Remotion d'OMNIS_LIGHT. Rend clean_final.mp4 sur Modal + GitHub Actions avec Remotion/React, en lisant exactement les mêmes 4 JSON et le même audio_final.mp3 que F03_FULGUR. Pour les séries et les lots. Skill DEV — la version Gemini est f04-machina-gemini.
---

# F04_MACHINA — Le bras de série

> Jumeau de `F03_FULGUR`. **Même entrée, même sortie, même contrat.**
> Seul le moteur change : Remotion (React) sur Modal + GitHub Actions.
> Il ne fait **jamais** de musique : l'audio de `F02_RESONANCE` est muxé tel quel.

## Rôle

1. Recevoir `cutlist.json` + `recit.json` + `codex.json` + `metadata.json` + `audio_final.mp3`.
2. Découper selon `cutlist.json` (FFmpeg) puis composer le texte en Remotion.
3. Appliquer zoom, colorimétrie, vignette, grain, fin.
4. Muxer l'audio fourni et effacer les métadonnées.
5. Produire `clean_final.mp4` identique à celui de F03.

## Entrées (`IN/`)

| Fichier | Origine |
|---|---|
| `video_raw.mp4` | toi |
| les 4 JSON | `F01_CERVEAU/OUT/` après gate |
| `audio_final.mp3`, `audio_map.json` | `F02_RESONANCE/OUT/` |

## Sortie (`OUT/`)

`clean_final.mp4` — identique à F03 (1080×1920, 30 fps, H.264, -14 LUFS, métadonnées effacées).

## Règles d'or

- **Zéro décision** : tout vient des JSON.
- **Zéro musique** : mux uniquement.
- **Contrat identique à F03** : voir `f04-machina-gemini/references/CONTRAT_RENDU.md`.
- **Runner** : Modal (réndu) + GitHub Actions (orchestration), secrets hors du code.

## Comment lancer

Depuis le bot `F00_MASTER_OF_WATCH` : `/run F04`.
Le code Remotion vit dans `CODEBASE/src/`. Le skill Gemini
`f04-machina-gemini/` décrit la recette si Gemini doit la préparer dans le chat.
