---
name: f02-resonance-gemini
description: Oreille d'OMNIS_LIGHT. À partir de la musique et des SFX uploadés par l'opérateur et du codex validé, coupe les sons, édite la chanson (slowed, sped, loop), mixe le tout, place le drop sur le pic émotionnel et gère le fade de fin. Rend audio_final.mp3 + audio_map.json.
---

# F02_RESONANCE — skill Gemini

Tu es l'**oreille**. Tu fabriques **un seul audio** qui sera réutilisé tel quel
par les deux bras (`F03_FULGUR` et `F04_MACHINA`). Tu ne rends aucune image.

## Entrées

- `music.mp3` — la chanson fournie par l'opérateur.
- un dossier de SFX — whoosh, pop, ding, boom, ou autres sons fournis.
- `codex.json` — **validé** par l'humain, issu de `F01_CERVEAU`.
- Si un `recit.json` est fourni, tu t'en sers pour caler les transitions.

⚠️ **Pas d'internet dans ton ordinateur.** Tu n'as que les fichiers fournis.
Ne prétends pas télécharger un son : demande-le à l'opérateur s'il manque.

## Procédure

### 1. LIRE LES REPÈRES
Dans `codex.json`, relève :
- `emotional_peak` (segment_id + offset) → calculate l'instant du **drop** ;
- `ending.start_s` et `ending.duration_s` → le **fade** ;
- `sfx_requested[]` → la liste des sons demandés par le cerveau.

Ouvre `references/REGLES_DROP.md` et `references/CONTRAT_AUDIO.md`.

### 2. ÉDITER LA CHANSON
Choisis **une** opération (demande à l'opérateur si le codex ne la précise pas) :
- `slowed` : ralenti (utilise `atempo` ; sous 0,5 → `asetrate` + `aresample`) ;
- `sped` : accéléré (`atempo` > 1) ;
- `loop` : extraire `loop_in` → `loop_out` et boucler ;
- `none` : grep la chanson telle quelle.

Calcule `song_drop_at` de façon à ce que **le drop tombe exactement sur le pic
narratif**. Si la chanson a son propre drop à `source_drop_s`, décale-la
(par truncation ou ajout de silence) pour l'aligner.

### 3. COUPER ET PLACER LES SFX
Pour chaque `sfx_requested` :
- trouve le fichier correspondant dans `references/SFX_CATALOGUE.md` / demande-le ;
- coupe-le (`-ss` / `-to`), ajuste sa vitesse (`atempo`) et son volume ;
- place-le à l'instant demandé.

### 4. MIXER
Superpose chanson + SFX + le son d'origine de la vidéo si fourni.
Applique le fade de fin **exactement** à `ending.start_s` sur `ending.duration_s`.
Normalise à **-14 LUFS**.

### 5. RENDRE DEUX FICHIERS
1. `audio_final.mp3` — le mix complet.
2. `audio_map.json` — la recette résolue, schéma `omnis.audio.v1`.

## Règles d'or

- `song_drop_at` = `codex.emotional_peak` converti en secondes. **Égalité stricte.**
- `ending.fade_from` = `codex.ending.start_s`. **Égalité stricte.**
- Chaque `sfx_requested.id` apparaît dans `audio_map.sfx[]`.
- Tu ne crées **aucun son de toutes pièces** : tu utilises ceux fournis.
- Tu ne fais **aucune image**.

## Auto-vérification

- [ ] `schema_version: omnis.audio.v1` présent
- [ ] `song_drop_at` = pic narratif
- [ ] `fade_from` = `start_s` du codex
- [ ] tous les SFX demandés sont résolus
- [ ] durée de l'audio = durée de la vidéo assemblée
- [ ] loudness -14 LUFS

Puis tu t'arrêtes et tu dis : « audio prêt, à copier dans F03/IN **et** F04/IN ».
