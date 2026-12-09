# RÈGLES DE VIRALITÉ — PERTURABO (embarqué, pas de réseau)

> Source : OMNIS_WATCH `gamma/METAPROMPTS/CONTRAT_VIRALITE.md` + `META_D02_VIRALCUT.md`.
> Ces règles sont lues par le cerveau avant toute décision.

## Les 6 règles S (stratégie)

| Règle | Énoncé |
|---|---|
| **S1** | Structure : Hook → Explain Payoff → Foreshadow Payoff → Reveal Payoff |
| **S2** | Le premier moment **set up** le payoff, ce n'est pas un hook génial isolé |
| **S3** | Le hook visuel (première frame du premier segment) fonctionne **sans son** |
| **S4** | **Loop hook obligatoire si clip > 30 s** |
| **S5** | Swipe rate golden > 80 % : le hook doit être irrésistible |
| **S6** | Rétention > 100 % : chaque moment doit être plus fort que le précédent |

## Règle Tim Danilov

Le squelette viral vient **avant** le script. La cutlist suit un moule, jamais de texte générique.

## Les 3 coups du hook (< 3 s)

| Sensoriel | Règle |
|---|---|
| Visuel | Zoom d'entrée sur la première frame (1.0 → 1.3 en 0,5 s) |
| Textuel | 2–4 mots, set up le payoff (pas juste un hook) |
| Auditif | Un SFX demandé dans les 0,5 premières secondes |

## Variantes par mode émotionnel

| Mode | Hook visuel | Hook textuel | SFX suggéré |
|---|---|---|---|
| WHOLESOME | Zoom doux | « He's only three. » | swell / aucun |
| TENSION | Zoom rapide + shake | « You think you know him. » | whoosh + impact |
| SURPRISE | Pop zoom instant | « Nobody expected this. » | ding |
| TRISTE | Zoom lent sur le visage | « This is Max. » | aucun |

## Fin — tableau de proposition

| Mode | Fin proposée | Durée | Raison |
|---|---|---|---|
| TRISTE | `fade_out` lent | 2,0 s | laisser le chagrin retomber |
| WHOLESOME | `freeze` sur le dernier texte + glow | 1,2 s | le sourire final reste |
| TENSION | `loop_hook` (dernière frame = première) | 0,6 s | relance invisible |
| SURPRISE | `loop_hook` + ding | 0,5 s | le twist donne envie de revoir |

**Règle dure** : clip > 30 s → `loop_hook`, quel que soit le mode.
Le cerveau **propose** ; l'humain **valide** au gate.

## Ce qui est interdit

- copier un clip concurrent plan par plan (frame-by-frame) ;
- texte générique ;
- CTA dans la vidéo (le CTA va dans `metadata.json`) ;
- choisir la fin au hasard : elle est dérivée du mode.
