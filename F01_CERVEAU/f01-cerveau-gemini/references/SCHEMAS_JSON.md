# SCHÉMAS des 4 JSON — F01_CERVEAU

Rappel : **un seul ancrage** dans tout le projet = `segment_id` + `offset_in_segment` + `duration_s`.
Aucune frame absolue de la vidéo brute. Les frames sont calculées par les bras après assemblage.

## 1. cutlist.json — `omnis.cutlist.v1`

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

## 2. recit.json — `omnis.recit.v1`

```json
{
  "schema_version": "omnis.recit.v1",
  "emotion_mode": "WHOLESOME",
  "narrative_arc": "setup -> twist -> peak -> resolution",
  "lines": [
    { "id": "l1", "segment_id": "A", "offset_in_segment": 0.4,
      "duration_s": 2.6, "content": "He's only five.", "role": "setup" }
  ]
}
```

## 3. codex.json — `omnis.text.v1`

```json
{
  "schema_version": "omnis.text.v1",
  "emotion_mode": "WHOLESOME",
  "video": { "fps": 30, "width": 1080, "height": 1920 },
  "emotional_peak": { "segment_id": "B", "offset": 2.1 },
  "text_overlays": [
    { "id": "txt_01", "segment_id": "A", "offset_in_segment": 0.4,
      "duration_s": 2.6, "content": "He's only five.",
      "animation": "word_by_word", "position": "center",
      "size": 96, "color": "#FFFFFF", "stroke_color": "#000000",
      "stroke_width": 3, "glow_intensity": 0, "depth_3d": 0 }
  ],
  "zoom_keyframes": [ { "segment_id": "A", "offset": 0.0,
      "scale": 1.05, "target_x": 0.5, "target_y": 0.35 } ],
  "color_css_filter": "contrast(1.5) saturate(1.3) brightness(1.0)",
  "vignette": 0.35, "grain_intensity": 0.26, "shake_power": 60,
  "sfx_requested": [
    { "id": "s1", "segment_id": "A", "offset": 1.2,
      "type": "whoosh", "note": "sur le carton jaune" }
  ],
  "ending": {
    "mode": "freeze", "start_s": 15.1, "duration_s": 1.2,
    "last_text": "Love has no age.", "audio_fade_from": 15.1,
    "loop_seam": false
  }
}
```

### Valeurs autorisées

| Champ | Valeurs |
|---|---|
| `emotion_mode` | `WHOLESOME`, `TRISTE`, `TENSION`, `SURPRISE` |
| `animation` | `word_by_word`, `pop`, `fade_in`, `fade_in_slow`, `flash` |
| `position` | `center`, `top`, `center_bottom`, `center_left` |
| `sfx_requested[].type` | `whoosh`, `pop`, `ding`, `boom` |
| `ending.mode` | `fade_out`, `freeze`, `loop_hook` |

## 4. metadata.json — `omnis.metadata.v1`

```json
{
  "schema_version": "omnis.metadata.v1",
  "title": "He Proposed With His Last Candy",
  "hook": "He's only five.",
  "description": "A tiny story about a very big promise.",
  "tags": ["shorts", "wholesome", "story"],
  "language": "en-US",
  "synthetic_content_disclosure": true
}
```

## Règles de validation

1. `order` contient exactement les `id` de `segments`.
2. Aucun `in_s`/`out_s` qui se chevauchent dans l'ordre choisi.
3. Somme des durées = `total_duration_s` (±0,2 s).
4. Chaque `offset_in_segment` < durée de son segment.
5. `emotional_peak.segment_id` existe dans `segments`.
6. `ending.audio_fade_from` = `ending.start_s`.
7. Si `total_duration_s > 30` → `ending.mode = "loop_hook"`.
