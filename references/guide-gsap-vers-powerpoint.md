# Guide des modèles de soutenance axi_power

Référence visuelle : `maquettes-gsap.html` (3 univers, 6 diapos chacun, contenus fictifs).

## Règle essentielle
GSAP ne s'exécute pas dans un fichier .pptx. Le HTML sert de référence de mouvement et peut servir à l'aperçu web. Le livrable client reste un .pptx natif et modifiable.

## Correspondances GSAP vers PowerPoint
| Effet HTML | Équivalent PowerPoint |
|---|---|
| Objets persistants o1, o2, o3 qui changent de place et de forme | Transition Morph (Transformation), formes nommées `!!o1`, `!!o2`, `!!o3` sur chaque diapo |
| Titre révélé par masque | Entrée « Balayage » ou « Monter » |
| Cartes et lignes en cascade | « Apparition flottante », après la précédente, décalage 0,1 s |
| Barres élastiques | Graphique natif, « Balayage » par catégorie |
| Compteur | Valeur fixe avec « Zoom » |
| Fond étoilé en mouvement, verre flou | Image de fond et transparences ; pas de flou en temps réel |

## Points techniques à vérifier
- Les états de chaque objet sont dans `D.T[univers].states` : x, y, largeur, hauteur, rayon, rotation, opacité, sur une scène 1600 x 900.
- Morph change mal le rayon d'une forme si son type change : garder le même type de forme et animer ses poignées.
- python-pptx n'offre pas d'API pour Morph ni les animations : préparer les templates avec le XML nécessaire puis ne remplacer que les contenus, et vérifier la conservation à la duplication.
- Polices : Anton, Instrument Serif, Archivo, Syne, Manrope, Unbounded, DM Sans. Incorporer ou vérifier leur présence ; contrôler les débordements avec les polices réelles.
- Tester dans Microsoft PowerPoint. Les versions anciennes remplacent Morph par un fondu.

## Qualité attendue
Travail méticuleux : chaque diapo rendue et inspectée avec textes courts et longs, en français et en anglais. Les univers sont des points de départ : les approfondir (diapos image, tableau, galerie, séparateur) sans les affadir.

## Mission
1. Ouvre le HTML et étudie les trois univers.
2. Propose un prototype .pptx de 3 diapos de « Monolithe » avec Morph, et attends la validation.
3. Étends ensuite à toutes les diapos types du cahier des charges, puis aux deux autres univers.
