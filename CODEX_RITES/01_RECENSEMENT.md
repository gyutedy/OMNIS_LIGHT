# RITE I — RECENSEMENT — OMNIS_LIGHT

> Branche : `codex/light-omnis` — validée par l'opérateur.
> Sources : repos publics `kioka8877-ux/{LACRIMAE, CRUSADER, OMNIS_WATCH}` (32 branches)
> + `trnt.txt` (échange réel Gemini) + doc Google sur les sandboxes.

## Ce qui a été recensé

**OMNIS_WATCH** était le projet complet « narration texte au lieu de voix IA »,
validé en production (10 frégates, Docker Remotion 10 workers, MediaPipe).

**Correction décisive** : Gemini dispose d'un **ordinateur Linux isolé** où il
exécute du Python (OpenCV, Pillow, NumPy) et FFmpeg. Le test de l'opérateur
(1 seconde, 30 frames) a produit un mp4 réel. Durée confirmée : **~3 min**.

→ Le rendu n'a plus besoin de Docker/Node pour un clip unique.

## Dette identifiée et traitée

| Dette | Traitement |
|---|---|
| MediaPipe frame-par-frame | OpenCV à la demande seulement |
| Remotion Docker 10 workers | 1 worker, et seulement pour F04 (séries) |
| Voix off V2 (TTS) | Hors scope : on contourne la voix IA |
| SFX générés par NumPy | Remplacés par les SFX uploadés par l'opérateur |
| Musique absente du contrat | F02_RESONANCE dédiée, audio-pont unique |

## Décisions opérateur validées

1. Quatre fichiers en sortie du cerveau (cutlist, recit, codex, metadata).
2. Les SFX et la musique sont **fournis** (téléphone ou Gemini).
3. L'audio est une **frégate dédiée** (`F02_RESONANCE`).
4. Deux bras armés : Gemini (`F03_FULGUR`) et Remotion (`F04_MACHINA`).
5. Partie cerveau non-Gemini = dossier de frégate stub (CODEBASE vide).
6. Nomenclature Codex stricte (moteur jamais dans le suffixe de nom).
7. Le cerveau **propose** la fin ; l'humain **valide** au gate.

## Verdict

Recensement terminé. Prêt pour la découpe définitive (Rite II).
