# Contrôle qualité avant livraison

Rendu : `soffice --headless --convert-to pdf f.pptx` puis `pdftoppm -r 40 -png f.pdf pg` et planche (`montage`). Regarder chaque diapo.
- [ ] Aucun texte coupé, aucun mot cassé, aucun débordement ; texte principal 16 pt minimum, repères 10 pt minimum.
- [ ] Aucun texte sur un objet 3D ; marges de 70 px.
- [ ] 3 couleurs maximum.
- [ ] Au moins 6 familles de transitions, 3 effets d'animation par diapo de contenu.
- [ ] Chaque objet 3D visite au moins 5 zones de la grille ; jamais la même zone deux diapos de suite.
- [ ] Au moins 25 diapos (soutenance) et 7 mises en page distinctes.
- [ ] Aucune invention ; éléments manquants entre crochets ; exemples marqués « fictif ».
- [ ] Polices installées ou intégrées ; liste donnée à l'utilisateur.
- [ ] Texte alternatif sur les images importantes ; notes de l'orateur présentes.
- [ ] Annoncer ce qui n'est pas vérifié (Morph, lecture vidéo) et demander un test F5.
