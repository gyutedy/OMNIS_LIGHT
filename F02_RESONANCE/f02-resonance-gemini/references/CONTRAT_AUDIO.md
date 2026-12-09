# CONTRAT AUDIO — omnis.audio.v1

## Format de sortie

```json
{
  "schema_version": "omnis.audio.v1",
  "audio_final": "audio_final.mp3",
  "duration_s": 16.3,
  "song": {
    "source": "music.mp3",
    "edit": "slowed|sped|loop|none",
    "speed": 0.85,
    "loop_in": 12.0,
    "loop_out": 28.0,
    "source_drop_s": 6.2
  },
  "song_drop_at": 7.4,
  "sfx": [
    { "id": "s1", "asset": "whoosh_02.mp3", "at": 3.2,
      "speed": 1.2, "volume": 0.3, "trim_in": 0.0, "trim_out": 0.8 }
  ],
  "ending": { "fade_from": 15.1, "fade_duration_s": 1.2 },
  "loudness_lufs": -14,
  "derived_from": { "codex_schema": "omnis.text.v1", "emotion_mode": "WHOLESOME" }
}
```

## Correspondance stricte avec le codex

| `codex.json` (F01) | `audio_map.json` (F02) | Contrainte |
|---|---|---|
| `emotional_peak` → secondes | `song_drop_at` | **=** |
| `ending.start_s` | `ending.fade_from` | **=** |
| `ending.duration_s` | `ending.fade_duration_s` | **=** |
| `sfx_requested[].id` | `sfx[].id` | tous résolus |
| `sfx_requested[].type` | `sfx[].asset` | fichier fourni |

## Règle de conversion du pic

Le pic est marqué `{"segment_id": "B", "offset": 2.1}` dans le codex.
Pour le convertir en secondes :

```
pic_s = cumul(des durées des segments AVANT B dans cutlist.order) + 2.1
```

Utiliser `cutlist.json` (le même que celui des bras). C'est la seule façon d'éviter
un décalage quand les segments sont réordonnés.

## Ce que les bras font de ce fichier

`F03_FULGUR` et `F04_MACHINA` :
- lisent `audio_final.mp3` et **ne le modifient pas** ;
- utilisent `ending.fade_from` pour synchroniser leur propre fin d'image ;
- utilisent `sfx[].at` uniquement pour déclencher un flash visuel si le codex le demande.

Ils ne Mixent jamais la musique. Jamais.
