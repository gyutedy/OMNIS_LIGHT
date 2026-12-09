---
name: f02-resonance
description: Frégate audio d'OMNIS_LIGHT. Reçoit la musique et les SFX uploadés par l'opérateur, les coupe/édite (slowed, sped up, loop), les mixe et place le drop sur le pic narratif marqué par F01. Produit audio_final.mp3 + audio_map.json. Skill DEV — la version exécutable est f02-resonance-gemini.
---

# F02_RESONANCE — L'oreille

> **C'est la frégate la plus importante du système.** Elle produit l'audio **une seule fois**.
> Les deux bras (`F03_FULGUR` et `F04_MACHINA`) réutilisent exactement le même fichier :
> aucune désynchronisation possible entre Gemini et Remotion.

## Rôle

1. **Couper** les SFX fournis par l'opérateur (et les accélérer/ralentir).
2. **Éditer la chanson** : `slowed`, `sped up`, ou **extraire une partie et la boucler**.
3. **Placer le drop** exactement sur `codex.emotional_peak`.
4. **Gérer la fin** : fade à `codex.ending.start_s`.
5. **Sortir** `audio_final.mp3` + `audio_map.json`.

## Entrées (`IN/`)

| Fichier | Requis | Origine |
|---|---|---|
| `music.mp3` | ✅ | uploadé par toi (Telephone ou Gemini) |
| `sfx/*.mp3` | ✅ | uploadés par toi (whoosh, pop, ding, boom…) |
| `codex.json` | ✅ | copié depuis `F01_CERVEAU/OUT/` **après le gate** |

## Sorties (`OUT/`)

| Fichier | Schéma | Rôle |
|---|---|---|
| `audio_final.mp3` | — | le mix unique, consommé par F03 **et** F04 |
| `audio_map.json` | `omnis.audio.v1` | la recette résolue (timings, drop, fade, SFX) |

## Règles d'or

- **Le drop = `codex.emotional_peak`.** Jamais avant, jamais après.
- **Le fade = `codex.ending.audio_fade_from`** = `ending.start_s`. Image et son ensemble.
- **Aucun bras ne fait de musique** : F03 et F04 muxent l'audio, point.
- **Pas d'internet** dans le sandbox : les sons sont ceux que tu uploades, pas téléchargés.

## Détails techniques (dans `CODEBASE/audio_recipe.py`)

- `slowed` / `sped` → `atempo` (0,5–2,0) ; en dessous de 0,5 → `asetrate` + `aresample`.
- `loop` → `aloop` avec `loop_in`/`loop_out`.
- coupe d'un SFX → `-ss` / `-to`.
- fade → `afade=t=out:st=<start_s>:d=<duration_s>`.
- loudnorm → `-14 LUFS`.

## Comment lancer

Ouvrir `f02-resonance-gemini/SKILL.md` dans Gemini, uploader `music.mp3` + les SFX +
le `codex.json` validé. Copier `audio_final.mp3` et `audio_map.json` dans `OUT/`.
Puis copier ces deux fichiers dans `F03_FULGUR/IN/` **et** `F04_MACHINA/IN/`.
