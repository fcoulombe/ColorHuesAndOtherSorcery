# Episode 14 — What is ITU Recommendations BT Standards? — script (Français)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — ITU-R Recommendations
"Ces normes ont un auteur, et il vaut la peine de le rencontrer d'abord. L'ITU est l'Union internationale des télécommunications, l'agence des Nations Unies pour les technologies de la communication. Son secteur des radiocommunications, l'ITU-R, publie les Recommandations : des documents formels, chacun avec une série et un numéro, qui définissent comment la diffusion est censée fonctionner. La série BT est la série de la télévision. Rec.709, la Recommandation BT.709, est le document qui a fixé les couleurs de la HDTV. Rec.2020 est son successeur pour l'ultra haute définition, avec un gamut bien plus large. Un numéro BT n'est donc pas un espace de couleur en soi : c'est l'adresse du document qui en définit un. Et ces documents ne sont pas de vagues suggestions : ils fixent les chiffres sur lesquels tout le monde doit s'entendre, pour qu'un programme produit n'importe où se lise correctement partout."

## Beat 2 — One picture: the triangle
"Chaque norme ici peut se dessiner en une seule image. Prenez la carte de toutes les couleurs visibles : le diagramme de chromaticité. Une norme choisit trois primaires, un rouge, un vert et un bleu, et les relie en un triangle. Ce triangle, c'est le gamut : toutes les couleurs que le système peut reproduire vivent à l'intérieur. Et une chose ne change jamais : le point blanc, D65, le blanc de la lumière du jour, assis au milieu. Les normes diffèrent parce que leurs triangles diffèrent."

## Beat 3 — Rec.601 and Rec.709
"Mais une norme, c'est plus que son triangle : chaque document est un ensemble complet. Il fixe les primaires et le point blanc, mais aussi la résolution, les fréquences d'images, le balayage, la profondeur de bits, et la façon dont les couleurs deviennent des nombres. Rec.601, en 1982, a transformé la télévision analogique en vidéo numérique : 720 points par ligne, 486 ou 576 lignes, entrelacé, 25 images par seconde ou un peu moins de 30. Rec.709, dans les années 1990, l'a reconstruit pour la haute définition : 1920 par 1080, en 16:9, progressif, des fréquences d'images de 24 à 60. Son triangle grandit légèrement, sur le même D65. Et le rebondissement : sRGB utilise exactement les mêmes primaires et le même point blanc, alors les couleurs HD sont aussi les couleurs du web."

## Beat 4 — Rec.2020 and Rec.2100
"Rec.2020, en 2012, emmène l'ensemble vers l'ultra haute définition : des images 4K et 8K, progressif seulement, 10 ou 12 bits de profondeur, des fréquences d'images jusqu'à 120. Et le triangle fait un bond : ses trois primaires siègent sur le bord même de la carte visible, des longueurs d'onde uniques de couleur pure. Rec.2100, en 2016, garde ce large gamut et cette plage de fréquences, et change la seule chose qui restait : la façon dont la luminosité est encodée. Exit l'ancienne courbe gamma ; entrent PQ et HLG, deux fonctions de transfert conçues pour la grande plage dynamique. C'est cela, la télévision HDR, et le motif est l'essentiel : chaque génération garde la forme de l'ensemble, et élargit chaque chiffre qu'il contient."

## Beat 5 — BT.1886 — the SDR display curve
"Un élément que Rec.709 avait laissé ouvert : ce que l'écran lui-même fait du signal. BT.1886, en 2011, a comblé ce vide : c'est la courbe d'affichage de référence pour la plage dynamique standard. En gros, un gamma de 2,4, avec un petit décalage au niveau du noir : la réponse des anciens moniteurs studio à tube cathodique, écrite noir sur blanc pour que chaque écran vise la même cible. Elle ne dit rien de la couleur : purement comment la luminosité qui entre devient la luminosité qui sort."

## Beat 6 — H.273 / CICP — code points
"Le dernier document n'est pas une façon de fabriquer des images : c'est le dictionnaire pour les étiqueter. H.273, connu sous le nom de CICP, donne un numéro à chaque choix de couleur : quelles primaires, quel transfert, quelle matrice. Ces trois numéros voyagent dans le flux et dans le fichier, en H.264, en H.265, et dans les codecs qui ont suivi. Alors un lecteur sait si les numéros veulent dire 601, 709 ou 2020, et montre l'image comme elle devait être vue."
