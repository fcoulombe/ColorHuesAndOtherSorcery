# Episode 12 — What is HDR? (High Dynamic Range) — script (Français)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — High Dynamic Range
"Qu'est-ce que le HDR ? La vidéo à grande plage dynamique n'est pas un seul truc. C'est un ensemble. De nouvelles fonctions de transfert, PQ ou HLG, remplacent l'ancienne courbe gamma. Le gamut de couleurs s'élargit, jusqu'à Rec.2020. Et la profondeur de couleur passe à dix ou douze bits, pour que la plage élargie ne se désagrège pas en bandes. Tout cet ensemble, c'est ce que Rec.2100 standardise, et nous détaillons cette norme dans l'épisode dix."

## Beat 2 — Wide Color Gamut
"Commençons par la couleur. Mesurez un gamut par rapport à toutes les couleurs qu'un humain peut voir, le diagramme CIE 1931, et les écarts sont frappants. Rec.2020 couvre soixante-quinze virgule huit pour cent de toutes les couleurs visibles. DCI-P3 en couvre cinquante-trois virgule six pour cent. Rec.709, l'ancien standard SDR, n'en couvre que trente-cinq virgule neuf pour cent. Un gamut plus large étire davantage les mêmes bits — c'est pourquoi la livraison HDR utilise dix ou douze bits, et pourquoi des formats de production comme ACES stockent l'image en flottants demi-précision de seize bits, pour garder des dégradés lisses. Et ACES, le système d'encodage de l'Academy, a été conçu exactement pour ce travail."

## Beat 3 — Transfer: PQ/HLG
"Passons à la fonction de transfert. PQ, le Perceptual Quantizer, publié sous le nom SMPTE ST 2084, remplace complètement le gamma. Ses valeurs, de zéro à un, correspondent à zéro à dix mille candelas par mètre carré : dix mille nits. Il est construit autour de notre perception réelle du banding. Douze bits de PQ ne montrent aucun banding visible, là où une simple courbe de puissance étirée à la même plage en exigerait quinze. PQ est le moteur au cœur de HDR10, HDR10+ et Dolby Vision."

## Beat 4 — HLG
"HLG, Hybrid Log-Gamma, prend une autre route. Il a été développé conjointement par la BBC et la NHK. Dans les ombres, il se comporte comme la courbe gamma familière. Dans les hautes lumières, il passe à une courbe logarithmique, d'où son nom hybride. Parce que sa moitié d'ombre suit la courbe gamma familière, HLG est rétrocompatible : un écran SDR qui peut traiter le conteneur Rec. 2020 peut quand même afficher une image regardable. Le format HLG lui-même associe les primaires BT.2020 à une profondeur de dix bits."

## Beat 5 — HDR10 / HDR10+
"Une luminosité aussi extrême a besoin d'instructions. HDR10 transporte des métadonnées statiques : une seule description pour tout le film. ST 2086 enregistre le volume de couleur de l'écran d'étalonnage, tandis que MaxCLL et MaxFALL enregistrent le pixel le plus lumineux et l'image moyenne la plus lumineuse. Utile, mais fixe. HDR10+ rend ces métadonnées dynamiques : elles se mettent à jour scène par scène, voire image par image, pour que chaque écran fasse son tone mapping avec l'image complète, pas avec une moyenne devinée."

## Beat 6 — Dolby Vision
"Dolby Vision est arrivé en premier. Lancé en deux mille quatorze, ce fut le premier format HDR disponible. Il utilise aussi des métadonnées dynamiques, ajustant l'image plan par plan ou image par image, selon ce que votre écran peut réellement faire. Certains profils livrent deux couches : une couche de base, plus une couche d'amélioration qui reconstruit l'image en pleine qualité par-dessus. Et ses écrans d'étalonnage doivent couvrir au moins quatre-vingt-dix-neuf pour cent de DCI-P3. Le HDR, au fond, c'est la plage, la couleur et les instructions, qui travaillent ensemble."
