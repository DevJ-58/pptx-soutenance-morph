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
