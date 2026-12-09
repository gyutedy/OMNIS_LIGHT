# STYLES DE TEXTE — Remotion (identique à F03)

## Composant `TextOverlay`

Le JSX (`CODEBASE/src/OmniComposition.jsx`) implémente les mêmes styles que
le rendu Pillow de F03_FULGUR :

| `animation` | Comportement JSX |
|---|---|
| `word_by_word` | chaque mot = `<span>` avec opacity/scale interpolés |
| `pop` | opacity 0→1 et scale 0.8→1 sur 6 frames |
| `fade_in` | opacity 0→1 sur 15 frames |
| `fade_in_slow` | opacity 0→1 sur 30 frames |
| `flash` | impact : rotation + scale + blur (à ajouter si demandé) |

## Options

`size`, `color`, `stroke_color`, `stroke_width`, `glow_intensity` (1–4 couches),
`depth_3d`, `position` (`center`, `top`, `center_bottom`, `center_left`).

Police : Anton (`@remotion/google-fonts`), fallback Impact / Arial Black.

## Règles de lisibilité

- texte **majuscule**, police **épaisse** ;
- contour noir systématique ;
- `maxWidth` 85 % ;
- un seul texte visible à la fois au même endroit.

## Interdit

- modifier un texte décidé par le cerveau ;
- ajouter un CTA ;
- toucher à l'audio (déjà mixé par F02_RESONANCE).
