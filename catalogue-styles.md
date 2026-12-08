# Catalogue de styles

Chaque style a un script dans `styles/` (sauf mention). `python render.py` crée les images 3D, `python build.py` crée le .pptx. Tous les contenus sont fictifs.

| Style | Quand l'utiliser | Palette | Polices | Signature visuelle et mouvement | Script |
|---|---|---|---|---|---|
| **Portail** | Sobriété éditoriale, jury classique | Blanc, rouge, noir | Anton, Archivo | Cadran d'anneaux fins, arcs, satellite ; barre de progression ; colonnes extensibles ; frise | `styles/portail` |
| **Cinéma** | Impact, thèmes techniques, ouverture spectaculaire | Rouge, noir, blanc | Anton, Archivo | Sphère et anneaux 3D, soie rouge panoramique, verre dépoli, chiffres géants fantômes, passage sombre vers clair pour les résultats | `styles/cinema` |
| **Story** | Soutenance à récit, fil conducteur | Rouge, noir, blanc | Anton, Archivo | Cinéma + animations d'éléments au clic, personnage fictif, retour au point de départ, diapo image + chiffre | `styles/story` |
| **Sève** | Sujets vivants, agricoles, santé, durable, fond blanc | Blanc, vert, vert foncé, citron | Syne, Manrope | Feuilles, goutte, anneau 3D vert ; occupation de tout le canevas ; 12 familles de transitions ; 5 intercalaires distincts | `styles/seve` |
| **Maison vidéo** | Visite, immobilier, hôtellerie, lieux | Ivoire, anthracite, terre cuite (tirées de la vidéo) | Instrument Serif, Archivo | Vidéo découpée par pièce en lecture automatique, anneau 3D repris du luminaire, fond flou, loupes, barre des lieux | `styles/maison-video` |
| **Monolithe** | Maquette GSAP blanc/rouge/noir, très éditoriale | Blanc, rouge, noir | Anton, Instrument Serif | Typographie géante ; équivalent Morph noté par diapo | `references/maquettes-gsap.html` |
| **Orbite** | Maquette GSAP bleu nuit, informatique, science | Bleu nuit, cyan, ambre | Syne, Manrope | Orbites, étoiles, cartes de verre | `references/maquettes-gsap.html` |
| **Prisme** | Maquette GSAP géométrique, communication | Crème, cobalt, orange, citron | Unbounded, DM Sans | Formes géométriques, mots larges | `references/maquettes-gsap.html` |

Les maquettes GSAP sont des références de mouvement : voir `guide-gsap-vers-powerpoint.md` pour l'équivalent PowerPoint de chaque effet.

## Motifs retenus des vidéos de référence (inspiration, pas de copie)
Les marques, logos, personnages, photos et comptes des auteurs ne sont jamais repris.
- Objet détouré qui traverse les diapos en changeant d'angle et d'échelle (Morph).
- Éventail chronologique, ruban sinueux, rosace qui tourne en grandissant (formes natives).
- Intro en anneaux concentriques ; carte du sommaire qui devient la vignette de la rubrique.
- Médaillon central avec rubriques en orbite qui glissent vers un rail vertical.
- Sujet géant et disque de couleur qui devient plein écran ; un fond par chapitre.
- Anneaux lumineux, grands numéros, grille 2x2, cartes en verre.
- Vignette qui s'agrandit en grand panneau, la suivante prend sa place.
- Photo plein écran sombre, panoramique continu, photos qui pivotent.

## Choisir
- Pas d'images dans le document : Sève, Cinéma, Portail (formes).
- Documents illustrés : Maison vidéo (mode vidéo), photos grand format dans Story ou Sève.
- Jury sobre : Portail. Jury à captiver : Cinéma, Story ou Sève.
- Une seule couleur imposée par l'étudiant : garder la composition, remplacer la teinte.

## Style 9 — Orbes (référence « Infographic 28 », vert/blanc)
**Principe : un seul jeu d'objets qui se transforment d'une diapo à l'autre (Morph partout).**
- Fond gris très clair, anneau pâle qui grandit en anneau vert autour du titre, puis cadre vert + carte blanche + dôme.
- Hub : 6 boutons ronds dégradés en orbite autour du titre. À chaque étape, le bouton choisi quitte l'orbite et devient une pastille cerclée de la couleur d'accent ; une flèche mène à un grand cercle clair (numéro, titre, texte, note).
- Le grand demi-cercle vert à gauche garde un arc pointillé qui pivote ; l'arc de boutons tourne d'un cran par étape ; un halo pâle dérive derrière le cercle de droite.
- Les mêmes boutons deviennent ensuite un chemin pointillé, puis des anneaux numérotés en vague, puis un dôme à arc coloré avec image circulaire.
- 6 particules (points) changent de formation à chaque diapo : cercle, rangée, orbite autour du dôme.
- Palette : vert + bleu + or (3 couleurs max) sur neutres. Police : Manrope. Icônes = formes natives dessinées, jamais celles du modèle.
- Code : `styles/orbes/build.py` (objets nommés `!!nom`, états par diapo, objets inutiles garés hors écran, animations d'entrée en cascade).
- Règle d'adaptation : changer le **motif** (boutons ronds → hexagones, anneaux, cartes…) selon le sujet ; ne pas réutiliser le même qu'un deck précédent.

## Style 10 — Diagonale (référence « voiture jaune/anthracite », ivoire + jaune + anthracite)
**Principe : un objet héros découpé qui voyage et change d'échelle, sur de grands plans de couleur qui pivotent.**
- Fond ivoire. Un **plan jaune** (rectangle géant tourné) devient bande basse, panneau latéral, grande diagonale, bande horizontale, bandeau vertical, puis plein écran avec **bandes blanches inclinées** : c'est ce plan, un seul objet, qui structure chaque diapo.
- **Objet héros** (ici une pile de cartes dessinée en formes natives ; dans la référence, une voiture) : il glisse, grossit, tourne et se recadre d'une diapo à l'autre. Il est remplacé par un **disque à rayons** (jante) qui grossit, se recadre à gauche et tourne.
- Titres en **script italique** noir (Yellowtail), très grands, parfois penchés ; petite marque en script en haut à droite ; texte courant en condensé (Barlow Condensed).
- Grille de vignettes d'images qui se déploient ; une image pleine largeur peut ouvrir une partie, titre blanc par-dessus.
- Ouverture : blason seul sur fond ivoire → la bande jaune monte → titre écrit dessus. Fermeture : blason entre deux bandes, puis seul.
- 3 couleurs : ivoire, jaune, anthracite. Polices : installer Yellowtail et Barlow Condensed (voir README), sinon repli lisible.
- Code : `styles/diagonale/build.py` (fonctions `plane`, `hero`, `wheel`, `blason`, `tile`).
- Règle d'adaptation : l'objet héros se choisit selon le sujet (jamais une voiture ni un logo de marque tiers) ; ne pas réutiliser le héros d'un deck précédent.

## Style 11 — Cartes (référence « deck rouge à anneaux », rouge/rouge sombre/blanc + point jaune)
**Principe : des anneaux concentriques qui s'ouvrent, puis des cartes qui deviennent des diapos.**
- Ouverture : point jaune sur fond blanc → disque jaune concentrique → zoom, anneaux rouges avec emblème central → les anneaux glissent sur le côté et une carte blanche annonce le titre.
- Sommaire : 3 grandes cartes rouges. Au choix d'une carte, **elle s'agrandit en panneau de contenu**, une vignette image apparaît à côté, et les autres cartes **rétrécissent en onglets** en bas. Le même mécanisme se répète pour chaque carte.
- Les anneaux ne disparaissent jamais : ils se retirent dans un coin et reviennent à la fin.
- Diapo « citation » : un plan blanc monte sous un grand titre blanc, deux vignettes en bas ; diapo conclusion : l'objet héros grossit à côté d'un texte fort ; fermeture : anneaux + « Merci ».
- Palette : rouge, rouge sombre, blanc + point d'accent jaune. Polices : Anton (titres), Manrope (texte).
- Code : `styles/cartes/build.py` (`rings`, `emb`, `tile`, `hero`).
- Règle d'adaptation : l'emblème et le héros sont dessinés avec des formes natives, jamais ceux de la référence (personnages, logos).

## Style 12 — Iris (référence « template violet à pétales », violet/lavande/crème) — v2 fidèle
Chorégraphie reconstruite à 10 images/s :
1. Bouton rond avec logo sur fond clair.
2. **Iris** : dix **croissants** (forme Lune) en turbine, deux tons de violet, sur un grand disque crème ; le fond passe au violet (durée 1,9 s).
3. Les croissants se **resserrent vers le centre** pendant que 4 disques concentriques de plus en plus clairs apparaissent (ondes).
4. Les ondes se rangent en **anneau à gauche** (disque blanc cerclé de violet) ; une carte crème entre par la droite avec le titre.
5. Le disque reçoit le mot « Plan » ; la carte s'élargit derrière lui, **échancrée d'un cercle violet** (halo) placé entre la carte et les anneaux.
6. Le disque et l'anneau s'ouvrent : 6 pastilles lettrées A–F sur l'anneau, 6 titres autour.
7. Les pastilles se rangent en **colonne à gauche** ; la lettre active grossit en blanc. Les sections sont toutes présentes sur chaque diapo, empilées verticalement (une par 640 px) : chaque diapo décale la pile, donc Morph produit un **défilement vertical** dans la carte.
8. Fin : retour aux ondes concentriques.
- Ordre des couches : fond, carte, halo, disque crème, ondes, croissants, disque logo, icône, bouton, pastilles. Le halo doit passer **sous** les anneaux.
- Durées Morph par diapo (paramètre `durs` de `morph.appliquer`) : 1,9 / 1,7 / 1,6 / 1,5 / 1,5 / 1,3 s.
- Code : `styles/iris/build.py`.
