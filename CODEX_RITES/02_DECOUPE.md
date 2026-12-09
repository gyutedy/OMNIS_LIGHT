# RITE II — DÉCOUPE — OMNIS_LIGHT

> Découpe validée : **4 frégates de production + 1 contrôle**.
> Frontière : **PENSER** (F01) → **ENTENDRE** (F02) → **VOIR** (F03/F04).

## Pipeline

```
video_raw.mp4
   ↓
F01_CERVEAU  → cutlist / recit / codex / metadata
   ↓  ⛔ GATE HUMAIN (/gate → /oui)
F02_RESONANCE  → audio_final.mp3 + audio_map.json
   ↓
   ├─ F03_FULGUR   (Gemini, Pillow/OpenCV) ─┐
   └─ F04_MACHINA  (Remotion, Modal/Actions)┴─→ clean_final.mp4
```

## Tableau de découpe

| Frégate | Rôle | Code / skill | IN | OUT |
|---|---|---|---|---|
| `F01_CERVEAU` | décider | `f01-cerveau-gemini` | clip + identité/modèle | 4 JSON |
| `F02_RESONANCE` | entendre | `f02-resonance-gemini` | musique + SFX + codex validé | audio_final + audio_map |
| `F03_FULGUR` | voir (Gemini) | `f03-fulgur-gemini` | 4 JSON + audio | clean_final.mp4 |
| `F04_MACHINA` | voir (Remotion) | `f04-machina-gemini` | 4 JSON + **même audio** | clean_final.mp4 |
| `F00_MASTER_OF_WATCH` | piloter | `f00-master-of-watch-gemini` | commandes | actions |

## Justification des frontières

- **F01** = le seul endroit où l'on décide. Isolé car c'est la valeur.
- **F02** = le seul endroit où l'on touche au son. Produit **un** audio réutilisé
  par les deux bras → aucune dérive possible.
- **F03 / F04** = exécutants purs, **même contrat**, moteur différent. Le choix
  du moteur se fait par job (`gemini | remotion`).
- **F00** = un seul bot par projet, webhook, token dédié.

## Ce qui a été supprimé

MediaPipe · Docker 10 workers · voix off V2 · F01A/F01B (audio+whisper) ·
F03C_MUSIC séparée · F02_PREVIEW séparée · F04_CAMOUFLAGE + F05_LUTHER
(fusionnés dans le mux final).

## Règles non négociables

1. Texte ancré sur `segment_id` + offset, jamais une frame brute.
2. Quatre JSON distincts (auditabilité).
3. Audio mixé une seule fois par F02 ; les bras ne font jamais de musique.
4. `audio_map.ending.fade_from` = `codex.ending.start_s` (fin image = fin son).
5. Gate humain obligatoire entre F01 et F02.

## Verdict

Découpe validée. Les Rites III à VI ont été appliqués : frégates créées,
skills DEV + Gemini écrits, contract scellé (`omnis.*.v1`), log écrit.
