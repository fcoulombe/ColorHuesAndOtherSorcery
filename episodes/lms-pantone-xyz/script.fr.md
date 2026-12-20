# Épisode 4 — Qu'est-ce qu'un modèle de couleur ? LMS, Pantones, LUV, XYZ (Français)

> Machine draft — native review recommended before publishing.

Traduction du script anglais (script.md), phrase par phrase, même structure
en 6 temps. Termes techniques selon files/i18n/glossary.md.

## Temps 1 — LMS : un modèle construit à partir de l'œil lui-même
"Commençons par l'œil lui-même. Le modèle de couleur LMS décrit la couleur telle que votre rétine la détecte. Dans votre œil se trouvent trois types de cellules coniques, et chaque type réagit le plus fortement à une partie différente du spectre. L'un atteint son pic aux grandes longueurs d'onde, l'autre aux moyennes, et le dernier aux courtes — L, M et S. Dans ce modèle, toute couleur se résume donc à trois nombres : à quel point chacun de vos trois types de cônes s'active."

## Temps 2 — LMS au travail : adaptation et daltonisme
"Pourquoi modéliser l'œil directement ? Parce qu'il prédit des choses que des nombres sur un écran ne peuvent pas prédire. D'abord : l'adaptation chromatique. Changez la lumière d'une pièce, et votre système visuel rééchelonne ces signaux des cônes, si bien qu'une feuille de papier blanche paraît toujours blanche. En travaillant en LMS, vous pouvez estimer l'apparence d'un échantillon sous une lumière complètement différente. Ensuite : le daltonisme. Quand un type de cône est défectueux, le modèle montre exactement quelles distinctions de couleur s'effondrent."

## Temps 3 — CIE 1931 XYZ : l'observateur standard
"En 1931, la CIE — la Commission internationale de l'éclairage — est allée un pas plus loin. Au lieu de votre œil ou du mien, elle a défini un observateur standard : une moyenne idéalisée de la vision humaine des couleurs, construite à partir d'expériences d'appariement. Le résultat est l'espace de couleur XYZ. Toute couleur qu'une personne peut voir devient trois nombres. Y porte la luminosité ; X et Z portent la couleur. Pour la première fois, la couleur avait une définition mathématique universelle, indépendante des yeux de quiconque."

## Temps 4 — Le mélange en ligne droite, et le défaut de XYZ
"XYZ possède une belle propriété : mélangez deux couleurs dans n'importe quelle proportion, et le résultat se trouve exactement sur la ligne droite qui les relie. Le mélange devient de la géométrie. Mais il a un défaut. XYZ n'est pas perceptuellement uniforme — des pas égaux dans les nombres ne paraissent pas égaux à l'œil. Des modèles ultérieurs, CIELUV et CIELAB, ont donc été construits sur XYZ, en étirant l'espace jusqu'à ce que les distances correspondent à la perception."

## Temps 5 — Pantone : la bibliothèque physique
"Pantone adopte l'approche opposée : pas de mathématiques du tout. Le Pantone Matching System est une bibliothèque physique — des nuanciers, chaque échantillon correspondant à une formule d'encre standardisée. Il compte actuellement deux mille trois cent quatre-vingt-dix couleurs. Un designer dans un pays choisit un échantillon ; un fabricant sur un autre continent imprime à partir de la même formule. Ils ne se rencontrent jamais, ne partagent jamais un écran — et les couleurs correspondent, parce que la norme n'est pas un nombre. C'est l'encre elle-même."

## Temps 6 — Récapitulatif : œil, mathématiques, encre
"Voici donc trois philosophies des modèles de couleur. LMS modélise l'œil : la couleur comme biologie. XYZ modélise l'observateur moyen : la couleur comme mathématiques — et la fondation sur laquelle presque tout le reste a été construit depuis. Et Pantone modélise l'encre : la couleur comme norme physique que l'on peut tenir dans la main. Trois réponses différentes à la même question : comment fixer une couleur avec assez de précision pour que quelqu'un d'autre obtienne exactement la même ?"
