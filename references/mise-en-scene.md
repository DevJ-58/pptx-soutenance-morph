# Règles de mise en scène (obligatoires, issues des retours de Bigflo)

Constat sur les versions précédentes : objets 3D et vidéo ne se déplaçaient qu'entre gauche et droite ; transitions trop uniformes. Référence corrigée : `styles/seve/build.py` (fond blanc, vert).

## 1. Occuper tout le canevas (1280 x 720)
Découper en grille 3 x 3 (zones A à I). Un objet principal occupe une zone par diapo ; interdit de répéter la même zone deux diapos de suite.
- Trajectoires : au moins une diapo sur trois change de zone en diagonale ou verticalement ; haut vers bas et centre vers coin sont exigés autant que gauche-droite.
- Échelle : alterner trois cadrages, objet minuscule (moins de 100 px, point de départ), objet moyen (200 à 400), objet géant coupé par le bord (plus de 600 px, jamais plus de 55 % du texte recouvert).
- Rotation : chaque passage change l'angle de 25 à 120 degrés ; un objet qui revient ne reprend jamais la même pose.
- Profondeur : trois plans (fond flou ou grand halo, plan médian, premier plan net). Les objets du premier plan sortent du cadre.
- Hors champ : tout acteur inutilisé reste sur la diapo, hors cadre, avec le même nom `!!`, pour que Morph le fasse entrer ou sortir.
- Vidéo : le cadre vidéo n'est pas limité à deux côtés : le placer en bas, en grand plein cadre, en médaillon rond, en bande horizontale, ou en carte inclinée. Au maximum 2 diapos de suite avec la même place.

## 2. Transitions : catalogue et rythme
Morph pour la continuité de l'objet principal. Dans une même présentation, utiliser au moins 6 familles :
- Morph (par défaut, 1,5 s), Cercle (ouverture d'un plan), Diamant (point d'orgue), Roue (cycle), Fractionner (avant/après), Pousser vers le haut (changement de sujet), Couvrir (révélation d'un chiffre) ; effets PowerPoint 2010 : Vagues, Portes, Fenêtre, Traversée, Prisme, Tourbillon.
- Règles : un changement de partie utilise une famille différente de la partie précédente ; jamais deux fois la même famille de suite hors Morph ; durée 1,2 à 1,8 s ; toujours un repli en fondu pour les anciennes versions.
- Choix par sens : cycle = Roue, avant/après = Fractionner, preuve ou chiffre = Couvrir, plongée dans un sujet = Traversée, conclusion = Cercle ou Diamant.

## 3. Animations d'éléments (`anim.py`)
Effets disponibles : `wipe` (balayage), `up`, `down`, `left`, `right` (entrée depuis un côté), `rise` (montée en fondu), `zoom` (apparition par agrandissement), `fade`. Rotation lente et flottement pour les objets 3D.
- Chaque diapo de contenu a au moins 3 effets différents ; un même effet n'est pas répété plus de 3 fois par diapo.
- Entrées automatiques pour le titre et le contexte, au clic pour chaque argument ; ordre de lecture = ordre de la parole.
- Un chiffre clé entre toujours en `zoom`, un tableau ligne par ligne, un graphique en `up` ou `zoom` (anneau).
- Les éléments qui persistent par Morph ne sont pas animés une seconde fois.

## 4. Variété de composition
Aucune mise en page identique deux fois dans la soutenance. Familles : mosaïque de tuiles, cycle circulaire, tableau, escalier, avant/après en parallélogrammes, frise de croissance, cercles de résultats, intercalaire en grande marée de couleur. Les cinq intercalaires ont cinq compositions distinctes (voir `divider()` dans `styles/seve/build.py`).

## 5. Qualité typographique
- Police large (Syne) : titres de 28 pt maximum en une ou deux lignes, grands mots de 36 à 44 pt ; rendre les diapos et contrôler un par un les retours à la ligne.
- Aucun mot coupé, aucun texte sur un objet 3D, marges de 70 px.
- Palette : trois couleurs. Seve = blanc, vert, vert très foncé, plus un vert citron d'accent.

## 6. Contrôle avant livraison
Rendre en images, relire chaque diapo ; compter familles de transitions et effets ; vérifier que chaque objet 3D visite au moins 5 zones sur l'ensemble ; tester dans PowerPoint avec F5.
