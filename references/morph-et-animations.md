# Morph, transitions et animations : technique

## Morph
- python-pptx n'a pas d'API Morph : `scripts/morph.py` injecte le XML (`p159:morph option="byObject"`) avec repli en fondu. Il l'applique à toutes les diapos sauf la première.
- Les objets doivent porter le même nom commençant par `!!` d'une diapo à l'autre (ex. `!!anneau`) et être du même type. Un objet inutile reste sur la diapo, hors cadre, avec son nom.
- Les textes qui voyagent avec leur forme doivent être nommés `!!` aussi, sinon ils se fondent au lieu de glisser.
- Ouvrir sur un état « graine » minuscule pour obtenir un vrai déploiement ; première diapo à avance automatique (`advTm`).
- Durées : 1,2 à 1,8 s.

## Familles de transitions (au moins 6 par présentation)
Morph ; cercle, diamant, roue, fractionner, pousser, couvrir ; PowerPoint 2010+ : vagues, portes, fenêtre, traversée, prisme, tourbillon. Modèle de balise dans `styles/seve/build.py` (dictionnaire `BODY`). Toujours un repli en fondu.

## Animations d'éléments : `scripts/anim.py`
`timing(slide, groupes, rotation, flottement, video)`. Groupe 0 = automatique, groupes suivants = au clic. Effets : `wipe`, `up`, `down`, `left`, `right`, `rise`, `zoom`, `fade` ; rotation lente et flottement en boucle pour un objet 3D ; lecture automatique d'une vidéo.
- Ne pas réanimer un élément qui persiste par Morph.
- Chaque diapo de contenu : au moins 3 effets différents.

## Limites connues
- LibreOffice reconnaît les animations mais ne joue pas Morph ; seul PowerPoint (2019 ou Microsoft 365) fait foi.
- Si PowerPoint propose de « réparer » le fichier : l'XML est en cause ; ouvrir le fichier, repérer la diapo, corriger `anim.py`.
- Un objet 3D est une image : on peut le déplacer, l'agrandir, le faire pivoter, pas changer son angle de vue.
- Les graphiques s'animent par bloc, pas par barre.
