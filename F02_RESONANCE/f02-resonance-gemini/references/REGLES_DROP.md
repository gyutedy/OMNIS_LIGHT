# RÈGLES DU DROP — aligner chanson et émotion

## Principe

> **Le drop de la chanson tombe sur le pic narratif. Pas avant. Pas après.**

C'est cet alignement qui produit le frisson. Le cerveau a marqué
`codex.emotional_peak` selon le mode émotionnel ; ton rôle est de faire
coïncider l'énergie de la chanson avec ce point précis.

## Conversion

```
pic_s = Σ durées des segments avant emotional_peak.segment_id (dans l'ordre de cutlist)
        + emotional_peak.offset
```

Exemple : `order = ["A","B","C"]`, A = 4,0 s, pic sur B à 2,1 s → `pic_s = 6,1 s`.

## Les 4 stratégies

| Situation | Stratégie |
|---|---|
| La chanson a un drop à `source_drop_s` | Décale la piste pour que `source_drop_s` tombe sur `pic_s` |
| Pas de drop marqué, mais un refrain | Place le début du refrain sur `pic_s` |
| `edit = loop` |Choisis `loop_in`/`loop_out` pour que le pic de la boucle tombe sur `pic_s` |
| `edit = slowed` | Ralentis **avant** d'aligner (le speed change tous les timings) |

⚠️ **Ordre important** : applique d'abord l'édition (slowed/sped/loop),
**puis** calcule l'alignement sur le résultat. Sinon le drop dérive.

## Par mode émotionnel

| Mode | Drop attendu |
|---|---|
| TRISTE | Montée douce, pas de gros drop ; pic = changement de texture |
| WHOLESOME | Swell chaleureux sur le payoff |
| TENSION | Impact sec, pile sur le twist |
| SURPRISE | Ding + montée sur le reveal |

## Vérification finale

Écoute le mix et réponds :

1. Le moment le plus fort de la chanson est-il **au même instant** que le texte le plus fort ?
2. Le fade commence-t-il exactement quand l'image commence sa fin ?
3. L'audio se termine-t-il **avec** l'image, pas avant ?

Si une réponse est non, corrige avant de livrer.
