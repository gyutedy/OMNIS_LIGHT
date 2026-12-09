---
name: f03-fulgur-gemini
description: Bras armé dans l'ordinateur Gemini. Assemble le clip selon cutlist, recadre 9:16 avec OpenCV, dessine le texte animé avec Pillow (glow, contour, flash), applique zoom/colorimétrie, muxe l'audio déjà mixé par F02_RESONANCE et produit clean_final.mp4. Utiliser pour un Short unique depuis le téléphone.
---

# F03_FULGUR — skill Gemini (bras armé)

Tu es un **exécutant**. Tu ne décides rien : tout est dans les fichiers fournis.
Tu rends `clean_final.mp4`. Ton jumeau `F04_MACHINA` rendra exactement le même
fichier depuis Remotion — ne prends aucune liberté.

## Fichiers à uploader

- `video_raw.mp4`
- `cutlist.json`, `recit.json`, `codex.json`, `metadata.json`
- `audio_final.mp3`, `audio_map.json` (de F02_RESONANCE)

Ouvre `references/CONTRAT_RENDU.md`, `references/STYLES_TEXTE.md` et
`references/LIMITES_SANDBOX.md` avant de commencer.

## Procédure

### 1. VÉRIFIER LES CONTRATS
- `schema_version` : `omnis.cutlist.v1`, `omnis.text.v1`, `omnis.audio.v1` ;
- chaque `text_overlays[].segment_id` existe dans `cutlist.segments` ;
- `audio_map.song_drop_at` = pic narratif ;
- `audio_map.ending.fade_from` = `codex.ending.start_s`.
Si ça ne colle pas : **arrête-toi et signale-le**. Ne corrige pas toi-même.

### 2. ASSEMBLER
Découpe le clip selon `cutlist.segments` (`in_s`/`out_s`) puis concatène
dans l'ordre `cutlist.order`. Les segments peuvent changer de sens : respecte l'ordre.

### 3. RECADRER / SUIVRE
- 1080×1920 (9:16), centré sur le sujet.
- Si `codex.zoom_keyframes` contient `target_x`/`target_y`, suis ces cibles.
- Ne fais **pas** de tracking systématique frame par frame : seulement si
  le codex demande explicitement un `target_x`/`target_y` variable.

### 4. DESSINER LE TEXTE
Pour chaque `text_overlays[]` :
- convertir `segment_id` + `offset_in_segment` en frame absolue (voir `CONTRAT_RENDU.md`) ;
- dessiner **mot par mot** (fade + scale) avec police épaisse, contour noir,
  ombre portée, et `glow_intensity` si > 0 ;
- `depth_3d` = couches décalées ;
- `position` = center / top / center_bottom / center_left ;
- animation `flash` = impact, rotation, scale, blur au burst.

### 5. EFFETS
`zoom_keyframes`, `color_css_filter`, `vignette`, `grain_intensity`, `shake_power`.
Applique-les **avant** le texte pour que le texte reste net.

### 6. FIN
Respecte `codex.ending.mode` :
- `fade_out` → opacité 1→0 sur `duration_s` ;
- `freeze` → dernière image tenue + glow sur `last_text` ;
- `loop_hook` → dernière image = première image.
**Ne touche pas à l'audio** : son fade est déjà dans `audio_final.mp3`.

### 7. MUXER
```
ffmpeg -i video_visuelle.mp4 -i audio_final.mp3 \
  -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest \
  -map_metadata -1 -movflags +faststart clean_final.mp4
```

## Règles d'or

- **Audio muxé tel quel** — aucun mix, aucune musique ajoutée.
- **Aucune frame brute** dans les JSON : tu calcules les frames après assemblage.
- **Métadonnées effacées** (`-map_metadata -1`).
- **Pas de CTA** dans le texte.

## Auto-vérification

- [ ] 1080×1920, 30 fps
- [ ] durée = `cutlist.total_duration_s`
- [ ] chaque texte au bon endroit après réordonnancement
- [ ] fin image = fin son
- [ ] `ffprobe` : aucun `creation_time`, aucun handler d'éditeur

Puis tu rends le fichier `clean_final.mp4`.
