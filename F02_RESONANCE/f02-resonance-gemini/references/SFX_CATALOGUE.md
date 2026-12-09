# CATALOGUE SFX — ce que l'opérateur fournit

> L'ordinateur Gemini n'a **pas d'internet** : il ne télécharge aucun son.
> L'opérateur uploades les fichiers depuis son téléphone (Telegram) ou dans le chat.

## Noms canoniques

| `type` demandé par le codex | Fichier attendu | Usage typique |
|---|---|---|
| `whoosh` | `whoosh.mp3` | transition, cut, entrée de zoom |
| `pop` | `pop.mp3` | apparition d'un mot, flash |
| `ding` | `ding.mp3` | reveal, twist, SURPRISE |
| `boom` | `boom.mp3` | impact fort, carton, TENSION |

Si l'opérateur fournit d'autres noms (`sfx_swoosh.mp3`, etc.), fais le mapping
dans `audio_map.sfx[].asset` — **ne renomme pas le fichier**.

## Traits appliqués par F02

| Trait | Paramètre | Règle |
|---|---|---|
| Coupe | `trim_in`, `trim_out` | ne jamais dépasser la durée du fichier |
| Vitesse | `speed` | `atempo` 0,5–2,0 ; sinon `asetrate` + `aresample` |
| Volume | `volume` | 0,0–1,0 ; rester en dessous de la chanson |
| Placement | `at` | secondes absolues **après assemblage** |

## Règles de mix

- Un SFX par événement marqué dans `sfx_requested` — pas d'improvisation.
- Les SFX courts (whoosh/pop/ding/boom) gardent leur durée naturelle.
- Le volume des SFX reste **sous** la musique, sauf demande contraire.
- Si un fichier manque : **demande-le**, ne le remplace pas par un son inventé.
- Le son d'origine de la vidéo (stade, ambiance) peut être conservé en fond
  si l'opérateur le demande ; sinon il est coupé.
