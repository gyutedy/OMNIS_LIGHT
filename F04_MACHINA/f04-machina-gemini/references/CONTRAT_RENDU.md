# CONTRAT DE RENDU — F04_MACHINA (= F03_FULGUR)

> **Copie conforme du contrat F03.** Les deux bras lisent le même fichier :
> c'est la garantie qu'ils produisent le même `clean_final.mp4`.

## Schémas consommés

| Fichier | `schema_version` |
|---|---|
| `cutlist.json` | `omnis.cutlist.v1` |
| `recit.json` | `omnis.recit.v1` |
| `codex.json` | `omnis.text.v1` |
| `metadata.json` | `omnis.metadata.v1` |
| `audio_map.json` | `omnis.audio.v1` |

## Ancrage → frame

```
frame_abs = (Σ durées des segments AVANT le segment dans cutlist.order
             + offset_in_segment - in_s du segment) * fps
```

Jamais de frame brute de la vidéo source dans les JSON.

## Calques Remotion (ordre strict)

1. `OffthreadVideo` (`video_assemblee.mp4`) + `color_css_filter`
2. Vignette (`radial-gradient`, `codex.vignette`)
3. Grain (`codex.grain_intensity`)
4. `text_overlays[]` (`Sequence` + `TextOverlay`)
5. Fin (`codex.ending`)

Le texte est **au-dessus** des effets : il reste net.
L'audio est **hors** de la composition : muxé après par FFmpeg.

## Vérifications croisées (arrêt si échec)

- `cutlist.order` = ids de `segments`
- `text_overlays[].segment_id` existe
- `audio_map.song_drop_at` = pic narratif (`emotional_peak`)
- `audio_map.ending.fade_from` = `codex.ending.start_s`
- durée audio = durée vidéo

## Sortie

`clean_final.mp4` : 1080×1920, 30 fps, H.264 High, yuv420p, bt709,
faststart, `-map_metadata -1`, -14 LUFS.

## Différence autorisée avec F03

**Aucune sur le résultat.** Seul le moteur diffère (Remotion vs Pillow).
Si un décalage apparaît entre les deux rendus, c'est un bug du contrat,
pas une liberté à prendre dans un bras.
