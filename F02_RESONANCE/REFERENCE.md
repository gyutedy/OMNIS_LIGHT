# F02_RESONANCE — REFERENCE (DEV)

## Contrat de données — `omnis.audio.v1` (`audio_map.json`)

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

## Correspondance avec le codex

| Champ codex (F01) | Champ audio (F02) | Règle |
|---|---|---|
| `emotional_peak` | `song_drop_at` | **égalité stricte** |
| `ending.start_s` | `ending.fade_from` | **égalité stricte** |
| `ending.duration_s` | `ending.fade_duration_s` | **égalité stricte** |
| `sfx_requested[].id` | `sfx[].id` | chaque demande est résolue |
| `sfx_requested[].type` | `sfx[].asset` | l'opérateur fournit le fichier |

## Formules FFmpeg

```bash
# ralenti modéré (0.5 à 2.0)
ffmpeg -i music.mp3 -filter:a "atempo=0.85" out.mp3

# ralenti extrême (< 0.5) : changer le sample rate puis rééchantillonner
ffmpeg -i music.mp3 -filter:a "asetrate=44100*0.7,aresample=44100" out.mp3

# accéléré
ffmpeg -i music.mp3 -filter:a "atempo=1.25" out.mp3

# boucle d'un extrait
ffmpeg -ss 12 -to 28 -i music.mp3 -filter:a "aloop=loop=-1:size=44100*16" -t 16 out.mp3

# coupe + vitesse d'un SFX
ffmpeg -ss 0 -to 0.8 -i whoosh.mp3 -filter:a "atempo=1.2,volume=0.3" whoosh_cut.mp3

# fade de fin + loudnorm
ffmpeg -i mix.mp3 -af "afade=t=out:st=15.1:d=1.2,loudnorm=I=-14:TP=-1:LRA=11" audio_final.mp3
```

## Limites du sandbox (vérifiées)

| Limite | Valeur | Conséquence |
|---|---|---|
| Temps par exécution | ~3 min (interface utilisée) | un mix complet passe |
| Taille fichier | 100 Mo | un mp3 passe largement |
| Internet | fermé | **aucun téléchargement de son** |
| Libs installables | non | rester sur numpy + ffmpeg |

## Dette / décisions

- Pas de F03C_MUSIC séparé (fusionné ici).
- Les SFX ne sont pas générés par NumPy : **fournis par l'opérateur** (décision validée).
- `audio_recipe.py` est une référence technique ; dans Gemini c'est le skill qui applique
  ces recettes directement, sans runner externe.
