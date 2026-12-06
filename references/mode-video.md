# Mode vidéo : la vidéo est le sujet

Référence : `styles/maison-video/build.py` (usage : `python build.py video.mp4`).
1. Droits : filigrane, compte ou musique d'un tiers = maquette uniquement. Ne jamais retirer un filigrane. Pour une vente : vidéo du client ou autorisation écrite.
2. Plans : `ffmpeg -i v.mp4 -vf "select='gt(scene,0.25)',showinfo" -f null -`, puis une image par plan ; regrouper par lieu ou idée ; retirer écrans de fin.
3. Découper avec une petite marge, un extrait par diapo, première image en poster, lecture automatique en boucle, muet par défaut.
4. Style tiré de la vidéo : 3 couleurs relevées, typographie assortie, motif repris d'un objet visible (ex. luminaire annulaire).
5. Textes : ce qui se voit ; prix, surface, adresse, contact restent entre crochets.
6. Vidéo verticale : cadre en hauteur qui change de place (pas seulement gauche/droite), fond flou tiré du plan, loupes sur les détails, barre des lieux.
7. Le script est propre à la vidéo d'exemple : refaire bornes, recadrages et textes.
8. Le fichier devient lourd : le dire, et tester la lecture dans PowerPoint.
