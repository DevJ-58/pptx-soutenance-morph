---
name: pptx-soutenance-morph
description: Crée des présentations PowerPoint (soutenances, rapports, pitchs, visites vidéo) immersives avec transitions Morph et variées, animations d'éléments, objets 3D calculés et récit, à partir d'un document, d'une vidéo ou de références visuelles. À utiliser pour tout .pptx qui doit captiver, notamment dans axi_power.
---

# pptx-soutenance-morph

Produit des .pptx natifs (modifiables) avec mouvement et récit. Les mouvements viennent de PowerPoint (Morph, transitions, animations), jamais d'images aplaties ni de GSAP (GSAP sert seulement de maquette).

## Flux de travail
1. **Cadrer** : type (soutenance, stage, pitch, visite), durée, public, langue, style demandé. Ne pas deviner un fait : tout élément manquant reste entre crochets.
2. **Choisir le style** dans `references/catalogue-styles.md` (3 couleurs maximum).
3. **Construire le récit** avec `references/principes.md` : au moins 25 diapos pour une soutenance, une idée par diapo, fil conducteur issu du document.
4. **Planifier la mise en scène** avec `references/mise-en-scene.md` : zones, échelles, familles de transitions, effets.
5. **Générer** : partir du script du style choisi (`styles/<nom>/build.py`), utiliser `scripts/morph.py` et `scripts/anim.py`. Détails techniques : `references/morph-et-animations.md`.
6. **Images** : `references/images-du-document.md`. **Vidéo** : `references/mode-video.md`.
7. **Contrôler** : `references/controle-qualite.md` (rendu image de chaque diapo, relecture, liste de contrôle). Livrer d'abord 3 diapos, attendre la validation.

## Règles non négociables
- Jamais d'invention : contenu, chiffres, personnages, sources. Exemples fictifs marqués « fictif ».
- Droits : pas de logo, photo, illustration, vidéo ou filigrane d'un tiers dans un produit vendu ; ne jamais retirer un filigrane.
- 3 couleurs maximum ; varier forme, échelle, lumière.
- Aucun texte débordant, coupé ou posé sur un objet 3D.
- Le mouvement ne se valide que dans PowerPoint (F5). LibreOffice ne joue pas Morph : l'annoncer clairement.

## Outils attendus
Python 3.10+, `pip install -r requirements.txt`, ffmpeg (mode vidéo), LibreOffice (rendu de contrôle), polices du style (voir le catalogue).
