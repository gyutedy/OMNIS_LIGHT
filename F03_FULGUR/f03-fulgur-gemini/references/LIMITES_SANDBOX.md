# LIMITES DE L'ORDINATEUR GEMINI — vérifiées

| Limite | Valeur observée / documentée | Conséquence |
|---|---|---|
| Durée d'exécution | **~3 min** (interface utilisée, vérifiée) | un Short de 17–30 s passe |
| Temps API code execution | ~30 s (autre interface) | si tu utilises l'API, découpe en lots |
| Fichiers | **100 Mo** max par requête/réponse | un mp4 de 19 Mo passe |
| Réseau | **fermé par défaut** | aucun téléchargement (font, SFX, musique) |
| Libs | liste fixe, pas d'install | numpy, cv2, PIL, ffmpeg uniquement |
| État | conservé entre exécutions | fichiers et JSON survivent aux lots |

## Le test de référence

Gemini a déjà rendu une vidéo de **1 seconde** (≈30 frames) en une seule exécution :
- OpenCV : recadrage 9:16 centré sur le joueur + léger zoom sur le carton jaune ;
- Pillow : halo lumineux + texte mot par mot avec contour et glow, positionné
  par rapport à la tête du joueur ;
- NumPy : SFX générés à ce moment-là (aujourd'hui remplacés par tes uploads) ;
- FFmpeg : assemblage en mp4.

**1 s = 30 frames**, **3 min ≈ 5 400 frames** → un Short de 30 s (900 frames)
largement dans la fenêtre.

## Si l'exécution approche la limite

1. Découpe en lots de ~150 frames.
2. Écris chaque lot dans le dossier de travail.
3. Assemble avec FFmpeg à la fin (`concat`).
4. Ne recommence jamais le rendu depuis zéro.

## Ce qu'on ne fait pas ici

- pas de MediaPipe (trop lourd) : OpenCV seulement si `target_x/y` variable ;
- pas de Remotion (c'est le rôle de F04_MACHINA) ;
- pas de téléchargement : tout est uploadé par l'opérateur.
