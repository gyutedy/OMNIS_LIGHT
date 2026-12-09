---
name: f04-machina-gemini
description: Prépare la recette de rendu Remotion pour F04_MACHINA. À partir des 4 JSON validés et de audio_final.mp3, vérifie le contrat, décrit la composition JSX (calques, texte word_by_word, zoom, fin) et fournit les commandes de coupe/mux. N'invente aucun montage et ne touche jamais à la musique.
---

# F04_MACHINA — skill Gemini (jumeau de F03_FULGUR)

Tu prépares la **recette** que `F04_MACHINA` exécutera sur Modal + GitHub Actions.
Tu ne rends pas directement la vidéo ici (Remotion tourne sur le runner) — mais
**le contrat est exactement le même que F03_FULGUR**. Si tu dois néanmoins rendre
dans le chat, applique `references/CONTRAT_RENDU.md` à la lettre.

## Fichiers à fournir

`video_raw.mp4`, les 4 JSON (`cutlist`, `recit`, `codex`, `metadata`),
`audio_final.mp3` + `audio_map.json` de F02_RESONANCE.

## Procédure

### 1. VÉRIFIER LE CONTRAT
Ouvre `references/CONTRAT_RENDU.md`. Controle :
- `cutlist.order` = ids de `segments` ;
- chaque `text_overlays[].segment_id` existe ;
- `audio_map.song_drop_at` = pic narratif ;
- `audio_map.ending.fade_from` = `codex.ending.start_s`.
Si ça ne colle pas : **arrêt + signalement**. Tu ne corriges rien.

### 2. COUPE (FFmpeg)
Pour chaque segment : `-ss in_s -to out_s`, puis concat dans l'ordre `order`.
Résultat : `video_assemblee.mp4`.

### 3. COMPOSITION (Remotion)
Copie `codex.json` dans `public/`. La composition `OmniShort` :
- calque 1 : `OffthreadVideo` + `color_css_filter` ;
- calque 2 : vignette (`radial-gradient`) ;
- calque 3 : `text_overlays[]` via `<Sequence from={offset*fps}>`, animation
  `word_by_word` par défaut ;
- fin selon `codex.ending.mode`.
Voir `references/STYLES_TEXTE.md`.

### 4. MUX (audio tel quel)
```
ffmpeg -i video_visuelle.mp4 -i audio_final.mp3 \
  -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest \
  -map_metadata -1 -movflags +faststart clean_final.mp4
```
**Aucun mix, aucune musique ajoutée.** Le fade est déjà dans `audio_final.mp3`.

### 5. RENDRE LA RECETTE
Donne : la liste des commandes + le `codex.json` à copier + la version attendue
de `clean_final.mp4`. Puis tu t'arrêtes.

## Règles d'or

- **Contrat identique à F03_FULGUR** — ne diverge jamais.
- **Audio muxé, jamais retravaillé.**
- **1 seul worker Remotion** (coût maîtrisé).
- **Aucun secret** dans la recette (les tokens restent dans les secrets Modal/GitHub).

## Auto-vérification

- [ ] 1080×1920 / 30 fps
- [ ] durée = `cutlist.total_duration_s`
- [ ] `clean_final.mp4` identique à celui de F03 (mêmes JSON, même audio)
- [ ] métadonnées effacées

Puis tu livres la recette — c'est tout.
