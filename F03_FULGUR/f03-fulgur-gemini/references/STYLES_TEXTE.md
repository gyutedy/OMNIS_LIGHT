# STYLES DE TEXTE — traduit en Pillow

> Hérité de `LACRIMAE/flashText.js`, `hybridNarrative.js` et
> `OMNIS/OmniComposition.jsx`. La logique est identique, seule la lib change.

## Styles disponibles

| `animation` | Comportement |
|---|---|
| `word_by_word` | chaque mot = fade + scale, réparti sur 60 % de la durée |
| `pop` | bloc entier : opacity 0→1, scale 0.8→1, sur 6 frames |
| `fade_in` | opacity 0→1 sur 15 frames |
| `fade_in_slow` | opacity 0→1 sur 30 frames |
| `flash` | impact : rotation + scale + blur au burst, couleur normale/impact |

## Options

| Champ | Valeur | Effet Pillow |
|---|---|---|
| `size` | 96–134 | taille de police en px (référence 1080 de large) |
| `color` | `#FFFFFF` | couleur principale |
| `stroke_color` / `stroke_width` | noir / 3 | contour (`stroke_width` px) |
| `glow_intensity` | 0–100 | halo : 1 à 4 couches floutées |
| `depth_3d` | 0–4 | couches décalées pour un effet 3D |
| `position` | center / top / center_bottom / center_left | ancrage |
| `letter_spacing` | `0em` | espacement |

## Rendu du glow (Pillow)

```
si glow_intensity > 0 :
    couches = round(glow_intensity / 100 * 4)      # 1 à 4
    tailles = [3, 6, 12, 20] px de flou
    pour chaque couche : dessiner le texte avec GaussianBlur
    puis dessiner le texte net par-dessus
```

Toujours ajouter l'ombre portée noire (`shadow`) sous le glow.

## Rendu mot par mot

```
mots = content.split(" ")
reveal_duration = max(total_duration * 0.6, len(mots) * 8)   # en frames
frames_par_mot = reveal_duration / len(mots)
pour i, mot :
    start = i * frames_par_mot
    opacity = interpolate(frame - start, [0, 8], [0, 1])
    scale   = interpolate(frame - start, [0, 8], [0.8, 1])
```

## Règles de lisibilité

- police **épaisse** (type Impact / Arial Black / Anton) ;
- texte **majuscule** par défaut ;
- toujours un contour noir, même sans glow ;
- `maxWidth` = 85 % de l'image ;
- ne jamais placer deux textes au même endroit en même temps.

## Interdit

- télécharger une police (pas d'internet) → utiliser celles du sandbox ;
- modifier un texte décidé par le cerveau ;
- ajouter un « like and subscribe » (le dernier texte = payoff).
