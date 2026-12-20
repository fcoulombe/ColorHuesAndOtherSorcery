# Episode 2 — What's a Color Model — script (Français)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Chapter 1 — A color model is math
"Un modèle de couleur est une façon mathématique d'écrire une couleur. Au lieu de montrer une couleur du doigt, vous la décrivez avec une courte liste de nombres, appelée un tuple : trois nombres, ou parfois quatre. C'est tout ce qu'est un modèle. Une recette pour transformer une couleur en nombres, et des nombres en une couleur. Et le modèle seul n'est pas absolu. Ces nombres ne désignent pas une couleur réelle exacte tant qu'un espace de couleur ne les associe pas à une."

## Chapter 2 — RGB Color Model
"Le modèle derrière chaque écran est RGB : rouge, vert et bleu, les trois couleurs primaires additives de la lumière. Chaque couleur est juste un mélange : combien de rouge, combien de vert, combien de bleu. Tout à zéro, c'est noir. Tout au maximum, c'est blanc. Le rouge est la primaire de grande longueur d'onde, le vert se situe au milieu du spectre, et le bleu est l'extrémité de courte longueur d'onde. Trois nombres, des millions de couleurs."

## Chapter 3 — Many kinds of models
"Il existe plein de modèles de couleur différents. HSV : teinte, saturation et valeur. YCbCr sépare la luminosité de la couleur, pour la vidéo. LMS copie vos yeux : un nombre par type de cône. Certains sont additifs : on part du noir, on ajoute de la lumière. RGB en est un. D'autres sont soustractifs : on part du blanc, et chaque couche d'encre, de teinture ou de peinture retire de la lumière. C'est le CMYK : cyan, magenta, jaune et noir, les encres de l'imprimeur. La vraie peinture est plus désordonnée que le modèle, c'est pourquoi la peinture bleue et la peinture jaune donnent du vert, pas du gris."

## Chapter 4 — Color Depth
"Mais quels nombres sont permis ? Dans un ordinateur, chaque composante est un entier avec un ensemble limité de valeurs. Cette limite, c'est la profondeur de couleur. Un bit par composante donne deux valeurs : zéro ou un. Huit bits donnent deux cent cinquante-six valeurs, de zéro à deux cent cinquante-cinq. Seize bits en donnent plus de soixante-cinq mille. Additionnez les trois composantes, et huit bits chacune donnent la fameuse couleur vingt-quatre bits : environ seize virgule sept millions de couleurs possibles."

## Chapter 5 — Quantization: the staircase
"Limiter les valeurs de cette façon s'appelle la quantification. Le monde réel est continu : un coucher de soleil change en douceur, sans paliers. La quantification force ce changement doux sur un escalier. Chaque couleur intermédiaire est arrondie au palier permis le plus proche. La profondeur de couleur est la taille de cet escalier. Plus de bits, des marches plus fines. Moins de bits, des marches plus grossières."

## Chapter 6 — Banding: when steps show
"Et ça se voit. À huit bits par canal, un dégradé de ciel compte deux cent cinquante-six marches, et il semble lisse. Descendez à sept bits, puis six, puis cinq, puis quatre — seulement seize marches — et le ciel lisse se brise lentement en bandes visibles. C'est le banding, ou postérisation. Alors retenez ceci : un modèle de couleur écrit la couleur en nombres. La profondeur de couleur quantifie ces nombres. Et c'est cette quantification qui décide à quel point vos couleurs peuvent être lisses."
