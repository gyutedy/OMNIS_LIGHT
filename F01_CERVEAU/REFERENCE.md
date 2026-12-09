# F01_CERVEAU — REFERENCE (DEV)

## Contrat de données — `omnis.cutlist.v1`

```json
{
  "schema_version": "omnis.cutlist.v1",
  "source": "video_raw.mp4",
  "fps": 30,
  "segments": [
    { "id": "A", "in_s": 12.0, "out_s": 28.5, "new_meaning": "Le setup" },
    { "id": "B", "in_s": 41.2, "out_s": 47.0, "new_meaning": "Le retournement" }
  ],
  "order": ["A", "B"],
  "total_duration_s": 22.3
}
```

## Contrat de données — `omnis.recit.v1`

```json
{
  "schema_version": "omnis.recit.v1",
  "emotion_mode": "WHOLESOME|TRISTE|TENSION|SURPRISE",
  "narrative_arc": "setup -> twist -> peak -> resolution",
  "lines": [
    { "id": "l1", "segment_id": "A", "offset_in_segment": 0.4,
      "duration_s": 2.6, "content": "He's only five.",
      "role": "setup" }
  ]
}
```

## Contrat de données — `omnis.text.v1` (le codex)

```json
{
  "schema_version": "omnis.text.v1",
  "emotion_mode": "WHOLESOME",
  "video": { "fps": 30, "width": 1080, "height": 1920 },
  "emotional_peak": { "segment_id": "B", "offset": 2.1 },
  "text_overlays": [
    { "id": "txt_01", "segment_id": "A", "offset_in_segment": 0.4,
      "duration_s": 2.6, "content": "He's only five.",
      "animation": "word_by_word|pop|fade_in|fade_in_slow|flash",
      "position": "center|top|center_bottom|center_left",
      "size": 96, "color": "#FFFFFF", "stroke_color": "#000000",
      "stroke_width": 3, "glow_intensity": 0, "depth_3d": 0 }
  ],
  "zoom_keyframes": [ { "segment_id": "A", "offset": 0.0,
      "scale": 1.05, "target_x": 0.5, "target_y": 0.35 } ],
  "color_css_filter": "contrast(1.5) saturate(1.3) brightness(1.0)",
  "vignette": 0.35, "grain_intensity": 0.26, "shake_power": 60,
  "sfx_requested": [
    { "id": "s1", "segment_id": "A", "offset": 1.2,
      "type": "whoosh|pop|ding|boom", "note": "sur le carton jaune" }
  ],
  "ending": {
    "mode": "fade_out|freeze|loop_hook",
    "start_s": 15.1, "duration_s": 1.2,
    "last_text": "Love has no age.",
    "audio_fade_from": 15.1,
    "loop_seam": false
  }
}
```

## Contrat de données — `omnis.metadata.v1`

```json
{
  "schema_version": "omnis.metadata.v1",
  "title": "...", "hook": "...", "description": "...",
  "tags": ["shorts", "..."], "language": "en-US",
  "synthetic_content_disclosure": true
}
```

## Règle d'or — ancrage segment

Le texte **ne porte jamais une frame absolue de la vidéo brute**. Il porte :
`segment_id` + `offset_in_segment` + `duration_s`.
C'est `F03_FULGUR` / `F04_MACHINA` qui calculent les frames absolues **après** assemblage
selon `cutlist.json`. Sans ça, tout se décale au moindre réordonnancement.

## Règle de fin (proposition du cerveau, validée par l'humain)

| Mode | Fin | Durée |
|---|---|---|
| TRISTE | `fade_out` lent | 2,0 s |
| WHOLESOME | `freeze` sur le dernier texte | 1,2 s |
| TENSION | `loop_hook` | 0,6 s |
| SURPRISE | `loop_hook` + ding | 0,5 s |

Règle dure : clip > 30 s → `loop_hook` obligatoire (PERTURABO S4).
`ending.audio_fade_from` **doit** égaler `ending.start_s` (image et son finissent ensemble).

## Dette / décisions

- `CODEBASE/` vide : le cerveau s'exécute dans Gemini, pas dans un runner externe.
- Pas de MediaPipe : le suivi est fait à la demande par OpenCV dans `F03_FULGUR`.
- Les règles PERTURABO sont embarquées dans `f01-cerveau-gemini/references/`
  (pas de réseau dans le sandbox).
