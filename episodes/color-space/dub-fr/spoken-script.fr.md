# Episode 5 — What is a Color Space? — spoken script (Français, dub)

Voice: Savvy Trinket (avocado_v2:vd3_vd2_r82_rep5k_2157_v068_28k_g5k),
the owner's pick for the French dub (Nov 27, 2026 — see
ep1-intro/dub-fr/casting-fr.md). Adapted from script.fr.md to spoken
form, following the Ep1 dub-fr conventions exactly: acronyms as spaced
letter names ("R G B", "s R G B", "O E T F", "E O T F", "O O T F"),
em dashes turned into colons/commas, the illuminant names written as
words ("D soixante-cinq", "D cinquante"); all other numbers were
already in words in the source. Seven beats, aligned 1:1 with the
English audio-umbrella beat1–beat7 files.

## Beat 1 — Model vs space
"Un modèle de couleur n'est qu'une idée : une façon d'écrire une couleur comme un tuple de nombres. Trois nombres pour R G B. Mais les nombres seuls ne disent pas à un écran quoi afficher. Un espace de couleur fixe ce modèle. Il définit les primaires exactes, et le blanc exact, pour que les mêmes nombres signifient la même couleur sur un appareil réel, à chaque fois. Certains espaces sont même physiques : un livre d'échantillons imprimés, chacun avec un nom et un numéro, que l'on compare à l'œil."

## Beat 2 — Color Gamut
"Une fois un espace défini, il ne peut atteindre que certaines couleurs, pas toutes. Cet ensemble atteignable, c'est son gamut. Pour un système à trois primaires, on dessine le gamut comme un triangle. Chaque point à l'intérieur du triangle est une couleur que l'espace peut reproduire, en mélangeant ses trois primaires en quantités différentes. Chaque point à l'extérieur est hors d'atteinte. Deux coordonnées suffisent pour situer toute couleur contenue dans le triangle : ses x et y sur le diagramme."

## Beat 3 — The chromaticity diagram
"Voici maintenant la carte sous chaque gamut : le diagramme de chromaticité. Chaque couleur qu'un œil humain peut voir y a sa place, fixée par deux coordonnées : son x et son y. Tracez-les toutes, et elles remplissent cette étrange forme de chausse-pied. Son bord courbe est le lieu spectral : la lumière spectrale pure, une longueur d'onde à la fois. Le bord droit est la ligne des pourpres : les deux extrémités mélangées, qu'aucune longueur d'onde unique ne peut produire. Chaque triangle de gamut vit à l'intérieur de ce chausse-pied, et aucun ne peut jamais le remplir."

## Beat 4 — Primary Colors
"Les primaires sont les ingrédients : les trois lumières, ou colorants, à partir desquels tout le reste est mélangé. Changez une primaire, et vous changez tout le triangle. s R G B et Adobe R G B utilisent le même modèle R G B, et partagent leurs primaires rouge et bleue. Mais Adobe R G B choisit une primaire verte plus verte, plus saturée. Ce seul coin tire vers l'extérieur, le triangle grandit, et l'espace peut reproduire des verts et des cyans vifs que s R G B ne peut tout simplement pas atteindre."

## Beat 5 — Remapping is geometry
"Déplacer une couleur d'un espace de couleur à un autre semble abstrait, mais imaginez-le comme de la géométrie. Une couleur est un point dans un espace en trois dimensions, et un gamut est un volume : sur un diagramme de chromaticité, son ombre est un triangle. Le remapping soulève tout le volume et le transporte dans le nouvel espace : étiré, tourné, cisaillé. Entre deux espaces R G B, ce déplacement est une matrice trois par trois. Les points qui atterrissent hors du nouveau volume n'ont pas de place : ils sont écrêtés, ou recompressés à l'intérieur. Et il y a un piège quand le nouveau gamut est plus grand. Vos valeurs de code forment une grille : à huit bits, deux cent cinquante-six pas par axe. Étalez cette grille sur un volume plus grand, et chaque pas couvre plus de couleur. Les couleurs du petit espace finissent par n'utiliser qu'une fraction des codes : effectivement moins de bits par couleur, une quantification plus grossière, un banding plus proche qu'on ne le pense. C'est pourquoi les conversions vers un large gamut ont leur place en seize bits, ou en virgule flottante."

## Beat 6 — White points: white is a definition
"Le blanc semble évident, jusqu'à ce qu'il faille le définir. Dans un espace de couleur, le blanc est un point choisi, pas un fait de la nature. D soixante-cinq signifie un blanc comme la lumière moyenne du jour, à six mille cinq cents kelvins. D cinquante est plus chaud, à cinq mille kelvins. Ces nombres sont des températures de couleur : la couleur d'un corps noir chauffé jusqu'à briller. Choisissez la lumière du jour comme blanc, puis corrigez une photo prise sous une lumière intérieure orange, et toute l'image se rebelle contre vous. Mauvais blanc, mauvaises couleurs."

## Beat 7 — Transfer function
"Enfin, un espace a besoin d'une fonction de transfert : comment la lumière devient un signal, et inversement. Dans l'appareil photo, l'O E T F, la fonction de transfert opto-électronique, transforme la lumière de la scène en signal d'image. Dans l'écran, l'E O T F fait l'inverse, transformant le signal en lumière. Combinez les deux et vous obtenez l'O O T F, de la lumière de la scène jusqu'à la lumière affichée, habituellement non linéaire par conception. La prochaine fois, nous plongerons dans les fonctions de transfert."
