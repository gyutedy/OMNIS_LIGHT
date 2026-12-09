---
name: f01-cerveau
description: Frégate cerveau d'OMNIS_LIGHT. Analyse un clip, décide les séquences à garder/réordonner, invente le récit en texte, et produit les 4 JSON de contrat (cutlist, recit, codex, metadata). Skill DEV — la version exécutable est f01-cerveau-gemini.
---

# F01_CERVEAU — Le stratège

> Cette frégate **ne rend aucune vidéo**. Elle décide de tout et produit 4 fichiers.
> Le code exécutable vit dans le skill Gemini `f01-cerveau-gemini/`.
> Le dossier `CODEBASE/` est volontairement vide (décision validée) — le cerveau tourne dans le chat.

## Rôle

1. **Voir** le clip et le décrire factuellement.
2. **Choisir** les séquences utiles ; couper, réordonner, et si besoin créer un nouveau sens.
3. **Écrire** le récit (texte à l'écran, jamais de voix IA).
4. **Marquer** le pic émotionnel (`emotional_peak`) et **proposer** la fin (`ending`) selon le mode.
5. **Produire 4 JSON** dans `OUT/`, puis **s'arrêter** au gate humain.

## Entrées (`IN/`)

| Fichier | Requis | Rôle |
|---|---|---|
| `video_raw.mp4` | ✅ | le clip source |
| `channel_identity.json` | ❌ | ton, audience, identité de chaîne |
| `viral_model.json` | ❌ | le clip viral à copier (mode "reccréer") |

## Sorties (`OUT/`) — les 4 contrats

| Fichier | Schéma | Contenu |
|---|---|---|
| `cutlist.json` | `omnis.cutlist.v1` | séquences, `in`/`out`, ordre, `new_meaning` |
| `recit.json` | `omnis.recit.v1` | phrases, ordre, durées |
| `codex.json` | `omnis.text.v1` | text_overlays, zoom, couleur, SFX demandés, `ending` |
| `metadata.json` | `omnis.metadata.v1` | titre, hook, description, tags |

## Règles d'or

- **Ancrage segment** : tout texte est rattaché à un `segment_id` + `offset_in_segment`, jamais à une frame de la vidéo brute.
- **4 fichiers séparés** : si le montage est plat → `cutlist` ; si l'histoire est plate → `recit`.
- **Le cerveau propose** ; l'humain valide au gate ; les bras (`F03_FULGUR`, `F04_MACHINA`) exécutent.
- **Aucun CTA** dans le dernier texte : c'est toujours le payoff.

## Comment lancer

Ouvrir `f01-cerveau-gemini/SKILL.md` dans Gemini Chat, uploader `IN/video_raw.mp4`,
puis copier les 4 JSON répondus dans `OUT/`. Voir `REFERENCE.md` pour les schémas complets.
