# CONTRAT DE RENDU — F03_FULGUR / F04_MACHINA

> Ces deux bras lisent **le même contrat**. C'est ce qui garantit un mp4 identique.

## Ancrage → frame absolue

Le codex ne donne **jamais** de frame de la vidéo brute. Il donne :
`segment_id` + `offset_in_segment` + `duration_s`.

```
frame_abs = (Σ durées des segments AVANT ce segment dans cutlist.order
             + offset_in_segment - in_s du segment) * fps
```

Le résultat est une frame de la **vidéo assemblée**.

## Ordre des calques (du fond vers le dessus)

| Calque | Contenu | Source |
|---|---|---|
| 1 | Vidéo assemblée + recadrage 9:16 + zoom + shake | `cutlist`, `codex.zoom_keyframes` |
| 2 | Colorimétrie (contrast/saturate/brightness) | `codex.color_css_filter` |
| 3 | Vignette + grain | `codex.vignette`, `codex.grain_intensity` |
| 4 | Texte animé | `codex.text_overlays[]` |
| 5 | Fin (fade / freeze / loop) | `codex.ending` |
| — | Audio **muxé**, jamais modifié | `audio_final.mp3` |

⚠️ Le texte est dessiné **après** les effets : il reste net.

## Vérifications croisées obligatoires

| Vérification | Action si échec |
|---|---|
| `cutlist.order` = ids de `segments` | Arrêt + signalement |
| `text_overlays[].segment_id` existe | Arrêt + signalement |
| `audio_map.song_drop_at` = pic narratif | Arrêt + signalement |
| `audio_map.ending.fade_from` = `codex.ending.start_s` | Arrêt + signalement |
| durée audio = durée vidéo | Arrêt + signalement |

**Le bras ne corrige jamais un JSON.** Il le signale à l'opérateur.

## Sortie attendue

`clean_final.mp4` :
- 1080×1920, 30 fps, H.264 High, yuv420p, bt709 ;
- SAR ~1:1, faststart (`moov` avant `mdat`) ;
- aucun `creation_time`, aucun tag device/GPS/éditeur, `vendor_id=[0][0][0][0]` ;
- loudnorm -14 LUFS (déjà dans l'audio) ;
- métadonnées effacées.

Ces caractéristiques correspondent au profil observé sur `clip_C01.mp4`.

## Différence avec F04_MACHINA

| | F03_FULGUR | F04_MACHINA |
|---|---|---|
| Moteur | OpenCV + Pillow (Gemini) | Remotion (React) sur Modal + GH Actions |
| Texte | dessiné image par image | composé en JSX |
| Audio | muxé | muxé (identique) |
| Contrat | **le même** | **le même** |
| Usage | clip unique, depuis le téléphone | séries / lots |
