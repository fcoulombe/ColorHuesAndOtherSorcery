# Episode 2 — What is a Color Model? — spoken script (Français, dub)

Voice: Savvy Trinket (avocado_v2:vd3_vd2_r82_rep5k_2157_v068_28k_g5k),
the owner's pick for the French dub (Nov 27, 2026 — see
ep1-intro/dub-fr/casting-fr.md). Adapted from script.fr.md to spoken
form, following the Ep1 dub-fr conventions exactly: acronyms as spaced
letter names ("R G B", "H S V", "L M S", "C M Y K", "Y C b C r" —
the YCbCr spelling ASR-verified to read as the acronym name), em dashes
turned into colons/commas, digits already written as words in the
source. Six chapters, aligned 1:1 with the English audio-umbrella
ch1–ch6 files.

## Chapter 1 — A color model is math
"Un modèle de couleur est une façon mathématique d'écrire une couleur. Au lieu de montrer une couleur du doigt, vous la décrivez avec une courte liste de nombres, appelée un tuple : trois nombres, ou parfois quatre. C'est tout ce qu'est un modèle. Une recette pour transformer une couleur en nombres, et des nombres en une couleur. Et le modèle seul n'est pas absolu. Ces nombres ne désignent pas une couleur réelle exacte tant qu'un espace de couleur ne les associe pas à une."

## Chapter 2 — RGB Color Model
"Le modèle derrière chaque écran est R G B : rouge, vert et bleu, les trois couleurs primaires additives de la lumière. Chaque couleur est juste un mélange : combien de rouge, combien de vert, combien de bleu. Tout à zéro, c'est noir. Tout au maximum, c'est blanc. Le rouge est la primaire de grande longueur d'onde, le vert se situe au milieu du spectre, et le bleu est l'extrémité de courte longueur d'onde. Trois nombres, des millions de couleurs."

## Chapter 3 — Many kinds of models
"Il existe plein de modèles de couleur différents. H S V : teinte, saturation et valeur. Y C b C r sépare la luminosité de la couleur, pour la vidéo. L M S copie vos yeux : un nombre par type de cône. Certains sont additifs : on part du noir, on ajoute de la lumière. R G B en est un. D'autres sont soustractifs : on part du blanc, et chaque couche d'encre, de teinture ou de peinture retire de la lumière. C'est le C M Y K : cyan, magenta, jaune et noir, les encres de l'imprimeur. La vraie peinture est plus désordonnée que le modèle, c'est pourquoi la peinture bleue et la peinture jaune donnent du vert, pas du gris."

## Chapter 4 — Color Depth
"Mais quels nombres sont permis ? Dans un ordinateur, chaque composante est un entier avec un ensemble limité de valeurs. Cette limite, c'est la profondeur de couleur. Un bit par composante donne deux valeurs : zéro ou un. Huit bits donnent deux cent cinquante-six valeurs, de zéro à deux cent cinquante-cinq. Seize bits en donnent plus de soixante-cinq mille. Additionnez les trois composantes, et huit bits chacune donnent la fameuse couleur vingt-quatre bits : environ seize virgule sept millions de couleurs possibles."

## Chapter 5 — Quantization: the staircase
"Limiter les valeurs de cette façon s'appelle la quantification. Le monde réel est continu : un coucher de soleil change en douceur, sans paliers. La quantification force ce changement doux sur un escalier. Chaque couleur intermédiaire est arrondie au palier permis le plus proche. La profondeur de couleur est la taille de cet escalier. Plus de bits, des marches plus fines. Moins de bits, des marches plus grossières."

## Chapter 6 — Banding: when steps show
"Et ça se voit. À huit bits par canal, un dégradé de ciel compte deux cent cinquante-six marches, et il semble lisse. Descendez à sept bits, puis six, puis cinq, puis quatre, seulement seize marches, et le ciel lisse se brise lentement en bandes visibles. C'est le banding, ou postérisation. Alors retenez ceci : un modèle de couleur écrit la couleur en nombres. La profondeur de couleur quantifie ces nombres. Et c'est cette quantification qui décide à quel point vos couleurs peuvent être lisses."
