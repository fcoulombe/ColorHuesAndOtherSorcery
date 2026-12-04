# Episode 13 — Light and Perception — script (Français)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — The Human Visual System
"Tout ce que vous voyez commence comme de la lumière, et votre système visuel la transforme en image du monde. Il fonctionne en deux moitiés. La moitié optique, la cornée et le cristallin, recueille la lumière et la focalise dans l'œil. La moitié neuronale, la rétine et le cortex visuel, détecte cette lumière, la convertit en signaux et les interprète, construisant un modèle mental de tout ce qui vous entoure."

## Beat 2 — Rods — night vision
"À l'intérieur de la rétine se trouvent deux types de photorécepteurs. Le premier est le bâtonnet. Les bâtonnets assurent la vision scotopique : voir dans la pénombre et la nuit. Ils sont extrêmement sensibles, ils captent le mouvement, et ils couvrent votre conscience périphérique, le mouvement au bord de votre champ de vision. Mais les bâtonnets ne rapportent que la luminosité. La nuit, le monde a encore une forme et du mouvement, mais il n'a pas de couleur."

## Beat 3 — Cones — daylight detail
"Les cônes sont le deuxième photorécepteur, et ils font le travail inverse. Ils assurent la vision photopique : voir en pleine lumière, avec une grande acuité spatiale et des détails nets. Les cônes existent en trois types, répartis par longueur d'onde. Les cônes L répondent aux grandes longueurs d'onde, l'extrémité rouge. Les cônes M aux longueurs d'onde moyennes, les verts. Les cônes S aux courtes longueurs d'onde, les bleus. Trois canaux qui se chevauchent : c'est la trichromie, la base de la couleur humaine."

## Beat 4 — LMS — your input color space
"Combinez les trois réponses des cônes et vous obtenez un espace de couleur : LMS. Chaque couleur que vous avez jamais vue est arrivée sous forme de trois nombres, l'intensité de réponse de vos cônes L, M et S. Mais ne vous imaginez pas un type de cône par canal RVB : ça ne fonctionne pas comme ça. Les cônes L et M se chevauchent largement, et aucun primaire ne s'adresse à un seul type de cône. Ce que RVB vous donne, c'est le contrôle : mélangez les trois primaires, et vous pouvez obtenir presque n'importe quelle réponse LMS. Chaque étape d'un pipeline graphique parle son propre espace de couleur. Pour le système visuel au bout de ce pipeline, LMS est l'espace de couleur d'entrée."

## Beat 5 — Light
"Alors, qu'est-ce que la lumière elle-même ? La lumière visible est un rayonnement électromagnétique que votre œil peut percevoir, rien de plus. C'est une mince tranche du spectre électromagnétique, des longueurs d'onde d'environ quatre cents à sept cents nanomètres. D'un côté se trouve l'infrarouge, longueurs d'onde plus grandes, fréquences plus basses. De l'autre, l'ultraviolet, plus courtes et plus hautes. Tout ce que vous avez jamais vu vit à l'intérieur de cette bande étroite."

## Beat 6 — Color Temperature
"Une lumière a une couleur, et la température de couleur la nomme. Imaginez un corps noir idéal, opaque et non réfléchissant, et chauffez-le. Il rayonne, et la couleur de son rayonnement ne dépend que de sa température. Associez une lumière au corps noir dont le rayonnement semble identique, et cette température, en kelvins, est sa température de couleur. Chauffez-le davantage et le rayonnement se déplace, du rouge, à travers le blanc, vers le bleu."

## Beat 7 — Contrast
"Enfin, le contraste : la différence de luminance, ou de couleur, qui permet à un objet de se détacher de son arrière-plan. Et voici le fait clé. Votre vision est bien plus sensible aux différences relatives qu'à la luminance absolue. Doublez la lumière dans une pièce, et la scène semble presque inchangée. L'apparence reste stable malgré d'énormes changements d'éclairage, parce que votre système visuel lit des rapports, pas des quantités brutes."
