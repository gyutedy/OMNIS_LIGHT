# F03_FULGUR — REFERENCE (DEV)

## Conversion des ancres en frames

Le codex n'a **jamais** de frame brute. Pour convertir :

```
frame_abs = (Σ durées des segments AVANT le segment dans cutlist.order)
            + offset_in_segment
            - in_s du segment courant
            ) * fps
```

Le résultat est une frame de la **vidéo assemblée**, pas de la vidéo source.

## Pile technique (dans l'ordinateur Gemini)

| Étape | Lib | Rôle |
|---|---|---|
| Lecture image par image | `cv2` (OpenCV) | recadrage 9:16, suivi visage/sujet |
| Texte + glow + contour | `PIL` (Pillow) | mots un par un, stroke, halo, 3D |
| Bruit / vignette | `numpy` | grain cinématique |
| Assemblage + mux | `ffmpeg` | H.264, -14 LUFS, `-map_metadata -1` |

## Styles de texte disponibles

Repris de `LACRIMAE/flashText.js` et `OMNIS/OmniComposition.jsx`, traduits en Pillow :

| Animation | Effet |
|---|---|
| `word_by_word` | chaque mot apparaît avec fade + scale |
| `pop` | bloc entier scale 0,8 → 1 + fade |
| `fade_in` / `fade_in_slow` | opacité 0 → 1 sur 15 / 30 frames |
| `flash` | impact, rotation, scale, blur au burst (LACRIMAE) |

Options : `glow_intensity` (0–100), `depth_3d`, `stroke_width`, `position`.

## Limites du sandbox (vérifiées)

| Limite | Valeur | Impact |
|---|---|---|
| Temps par exécution | ~3 min (interface utilisée) | suffisant pour un Short de 17–30 s |
| Taille fichier | 100 Mo | un mp4 de 19 Mo passe |
| Internet | fermé | aucun téléchargement de font/SFX |
| Libs installables | non | numpy, cv2, PIL, ffmpeg uniquement |

⚠️ Le test initial portait sur **1 s (30 frames)**. Pour un Short complet,
travailler par lots si l'exécution approaching la limite, puis assembler.

## Règle de fin

| Mode | Action image |
|---|---|
| `fade_out` | opacité 1 → 0 sur `duration_s` |
| `freeze` | dernière image maintenue, glow sur `last_text` |
| `loop_hook` | dernière image = première image (seam) |

`audio_map.ending.fade_from` = `codex.ending.start_s` → image et son ensemble.

## Dette / décisions

- **MediaPipe supprimé** : le suivi est fait par OpenCV à la demande, pas frame par frame
  systématiquement. C'était le point lourd de l'ancien OMNIS_WATCH.
- **Remotion supprimé ici** : Pillow suffit dans Gemini.
- **F04_CAMOUFLAGE + F05_LUTHER fusionnés** dans l'étape ffmpeg finale.
- `audio_recipe.py` de F02 documente les recettes ; `fulgur_render.py` documente le rendu.
