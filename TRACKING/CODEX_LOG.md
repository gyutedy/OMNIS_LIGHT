# CODEX_LOG — OMNIS_LIGHT

## 2026-12-09 — Transformation light (branche `codex/light-omnis`)

**Origine** : OMNIS_WATCH (repos `kioka8877-ux`), avec héritage LACRIMAE et CRUSADER.

**Décisions opérateur**
- 4 JSON en sortie du cerveau : `cutlist`, `recit`, `codex`, `metadata`.
- Musique et SFX **fournis par l'opérateur** (jamais téléchargés : pas d'internet).
- Audio = frégate dédiée `F02_RESONANCE`, **audio-pont unique** pour les deux bras.
- Deux bras armés : `F03_FULGUR` (ordinateur Gemini, ~3 min vérifiées)
  et `F04_MACHINA` (Remotion, Modal + GitHub Actions, pour les séries).
- Partie cerveau non-Gemini = stub (CODEBASE vide), décision validée.
- Nomenclature Codex stricte : le moteur n'est **jamais** un suffixe de nom.
- Le cerveau **propose** la fin (`ending.mode`) ; l'humain **valide** au gate.

**Frégates créées**
| Frégate | Skill | Sous-frégate Gemini |
|---|---|---|
| F01_CERVEAU | f01-cerveau | f01-cerveau-gemini |
| F02_RESONANCE | f02-resonance | f02-resonance-gemini |
| F03_FULGUR | f03-fulgur | f03-fulgur-gemini |
| F04_MACHINA | f04-machina | f04-machina-gemini |
| F00_MASTER_OF_WATCH | f00-master-of-watch | f00-master-of-watch-gemini |

**Contrats scellés**
- `omnis.cutlist.v1`
- `omnis.recit.v1`
- `omnis.text.v1`
- `omnis.metadata.v1`
- `omnis.audio.v1`

**Règles d'or**
- Ancrage sur `segment_id` + offset (aucune frame brute).
- 4 JSON séparés pour auditabilité.
- Audio mixé une fois, muxé tel quel par les bras.
- `song_drop_at` = `emotional_peak` ; `fade_from` = `ending.start_s`.
- Gate humain obligatoire entre F01 et F02.

**État** : Rites I→VI appliqués. En attente du verdict `check_codex.py`.
