# COMMANDES — F00_MASTER_OF_WATCH

## Séquence canonique

```
1. /run F01    → l'opérateur upload video_raw.mp4 (+ identité/modèle optionnels)
2. /gate       → le veilleur présente cutlist / recit / codex / metadata
3. /oui        → validation humaine (ou /non → retour à F01)
4. /run F02    → l'opérateur upload music.mp3 + SFX
5. choix moteur
6. /run F03    ou   /run F04
7. /statut     → vérification du clean_final.mp4
```

## Réponses attendues

| Commande | Réponse du veilleur |
|---|---|
| `/run F01` | « Cerveau lancé. En attente des 4 JSON. » |
| `/gate` | Les 4 blocs JSON + les points à valider (pic, fin, SFX demandés) |
| `/oui` | « Gate validé. Tu peux lancer F02. » |
| `/non` | « Gate rejeté. Dis-moi ce qui cloche, je renvoie vers F01. » |
| `/run F02` | « Audio en cours. Drople sur le pic, fade à start_s. » |
| `/run F03` | « Rendu Gemini lancé (Pillow). » |
| `/run F04` | « Rendu Remotion lancé (Modal + GH Actions). » |
| `/statut` | État des 4 frégates + budget |
| `/deploy` | « Déploiement GitHub Actions → Modal. » |

## Règles de pilotage

- **Une frégate à la fois.**
- Le gate est **humain** : jamais le veilleur ne valide à ta place.
- Le moteur est choisi **par job**, pas par défaut global.
- Aucun secret dans les réponses (noms de secrets uniquement).

## Noms de secrets (jamais de valeurs)

- Secret Modal : `omnis-telegram`
- Dict Modal : `omnis-config` (`tg_webhook_secret`, `engine`, `busy`)
- Secrets GitHub Actions : `MODAL_TOKEN_ID`, `MODAL_TOKEN_SECRET`, `GITHUB_TOKEN`
