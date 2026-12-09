# F04_MACHINA — REFERENCE (DEV)

## Différence avec F03_FULGUR

| | F03_FULGUR | F04_MACHINA |
|---|---|---|
| Moteur | OpenCV + Pillow | Remotion (React) |
| Runner | ordinateur Gemini | Modal + GitHub Actions |
| Texte | dessiné image par image | composant JSX `TextOverlay` |
| Audio | muxé | muxé (**le même fichier**) |
| Contrat | `omnis.text.v1` + `omnis.audio.v1` | **identique** |
| Usage | clip unique, téléphone | séries, lots |

## Architecture du code

```
CODEBASE/
├── src/
│   ├── Root.jsx              # enregistre la composition
│   └── OmniComposition.jsx   # calques vidéo → vignette → grain → texte
├── Dockerfile                # image Remotion (polices incluses)
├── package.json              # remotion + @remotion/google-fonts (Anton)
├── remotion.config.js
└── machina_render.py         # orchestration : FFmpeg coupe → Remotion → mux
```

## Flux d'exécution

1. **Coupe** : `ffmpeg -ss/-to` selon `cutlist.json`, concat dans `order`.
2. **Composition** : Remotion lit `codex.json` et génère `video_visuelle.mp4` (muette).
3. **Mux** : `ffmpeg -i video_visuelle.mp4 -i audio_final.mp3 ... clean_final.mp4`.
4. **Wipe** : `-map_metadata -1 -movflags +faststart`.

## Contrat de données

Voir `f04-machina-gemini/references/CONTRAT_RENDU.md` — **le même** que F03.
Schémas : `omnis.cutlist.v1`, `omnis.text.v1`, `omnis.audio.v1`.

## Secrets

Aucun secret dans le code. Les tokens (Modal, GitHub, Telegram) vivent dans :
- secret Modal nommé `omnis-telegram` (spécifique à ce projet, **jamais partagé**) ;
- secrets GitHub Actions.

## Dette / décisions

- F03C_MUSIC ancestral supprimé : F02_RESONANCE fait tout l'audio.
- 10 workers Remotion réduits à 1 (un seul rendu à la fois, coût maîtrisé).
- Le rendu Remotion n'est lancé que **sous validation humaine** du gate F01.
