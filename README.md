# pptx-soutenance-morph

Compétence pour Claude Code qui crée des présentations PowerPoint natives et immersives : transitions Morph et variées, animations d'éléments, objets 3D calculés, récit, mode vidéo. Conçue pour le projet **axi_power** (soutenances générées à partir d'un document Word ou PDF), utilisable pour tout .pptx qui doit captiver.

## Télécharger
Sur la page GitHub : bouton vert **Code**, puis **Download ZIP**. Dézippez : le dossier s'appelle `pptx-soutenance-morph-main` ; renommez-le `pptx-soutenance-morph`.

## Installation
1. Copier le dossier dans `.claude/skills/pptx-soutenance-morph/` du projet (ou `~/.claude/skills/` pour tous les projets).
2. `pip install -r requirements.txt`
3. Installer ffmpeg (mode vidéo) et LibreOffice (rendu de contrôle).
4. Installer les polices du style choisi (voir `references/catalogue-styles.md`).
5. Demander à Claude Code : « Liste les compétences disponibles », puis « Utilise pptx-soutenance-morph pour ... ».

## Compétences internes
| # | Compétence | Où |
|---|---|---|
| 1 | Cadrage : type, public, durée, style, éléments manquants entre crochets | `SKILL.md` |
| 2 | Récit : arc narratif, titres qui racontent, fil conducteur issu du document, notes de l'orateur, questions du jury | `references/principes.md` |
| 3 | Structure d'une soutenance de 25 diapos et plus, 7 mises en page minimum | `references/principes.md` |
| 4 | Catalogue de 8 styles (5 constructibles, 3 maquettes GSAP) et choix selon le sujet | `references/catalogue-styles.md`, `styles/` |
| 5 | Morph : objets nommés `!!`, états graine, hors cadre, repli en fondu | `scripts/morph.py`, `references/morph-et-animations.md` |
| 6 | 12 familles de transitions, choisies selon le sens de la diapo | `styles/seve/build.py` |
| 7 | Animations d'éléments : balayage, entrées latérales, zoom, montée, fondu, rotation et flottement, lecture vidéo | `scripts/anim.py` |
| 8 | Mise en scène spatiale : grille 3x3, trois échelles, trois plans, trajectoires non limitées aux côtés | `references/mise-en-scene.md` |
| 9 | Objets 3D procéduraux (sphère, anneau, feuille, goutte, cristal, noeud, billes) sans image tierce | `styles/*/render.py` |
| 10 | Mode vidéo : détection de plans, découpe, lecture automatique, style tiré de la vidéo | `references/mode-video.md`, `styles/maison-video` |
| 11 | Images du document : extraction, tri, rattachement, recadrage | `references/images-du-document.md` |
| 12 | Graphiques, tableaux et chiffres clés natifs et animés | `styles/seve`, `styles/cinema` |
| 13 | Équivalence GSAP vers PowerPoint pour les maquettes de mouvement | `references/guide-gsap-vers-powerpoint.md` |
| 14 | Contrôle qualité : rendu image, relecture, liste de vérification | `references/controle-qualite.md` |
| 15 | Garde-fous : aucune invention, droits d'image et de vidéo, pas de filigrane retiré | `SKILL.md` |

## Contenu
- `SKILL.md` : point d'entrée et flux de travail.
- `references/` : règles détaillées.
- `scripts/` : `morph.py` (transition Morph), `anim.py` (animations).
- `styles/` : un script par style ; `python render.py` (images 3D) puis `python build.py` (le .pptx). `maison-video` : `python build.py video.mp4`.
- `exemples/` : un .pptx d'exemple (Sève, contenu fictif).

## État et limites (honnêtes)
- Morph, les transitions 2010 et les animations ne sont validés que par un test réel sur le premier prototype ; les versions suivantes n'ont été contrôlées qu'en images (LibreOffice). Tester chaque livraison dans PowerPoint (F5).
- Les scripts de `styles/` sont des modèles complets mais écrits pour des contenus d'exemple : il manque encore le moteur générique « JSON de soutenance vers .pptx » (première étape du projet axi_power).
- Les objets 3D sont des images : déplaçables, pas orientables dans PowerPoint.
- Pas de lecture automatique de Word/PDF ni d'extraction d'images codées : méthode décrite, code à écrire.
- Les polices (Anton, Archivo, Syne, Manrope, Instrument Serif) sont libres mais à installer.

## Droits et licence
Licence MIT (voir `LICENSE`). Tous les contenus d'exemple sont fictifs. Les images 3D sont calculées par les scripts. Aucune vidéo, photo, logo ou marque de tiers n'est incluse. Les polices citées sont libres mais ne sont pas fournies : les installer depuis leur source.

Si vous utilisez des vidéos, photos ou logos pour vos propres présentations, assurez-vous d'en détenir les droits.

## Mise à jour
Style 9 « Orbes » ajouté (`styles/orbes/`, `exemples/axi_power Orbes.pptx`). Le skill est désormais centré sur les PowerPoint à Morph.

## Polices du style Diagonale
Installer Yellowtail et Barlow Condensed (Google Fonts, licence OFL). Sans elles, PowerPoint utilise une police de remplacement.

## Analyse des références
Voir `references/analyse-reference.md` : méthode à 10 images/s, tableau de chorégraphie, durées Morph par diapo.
