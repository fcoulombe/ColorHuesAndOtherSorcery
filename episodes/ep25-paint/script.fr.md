# Episode 19 — How does paint work? — script (Français)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Subtractive colour
"La peinture est soustractive. Un écran crée la couleur en ajoutant de la lumière. La peinture fait l'inverse : elle retire de la lumière. La lumière blanche tombe sur une couche de peinture, un milieu partiellement absorbant, et la couche la filtre. Certaines longueurs d'onde sont avalées. Ce qui atteint votre œil, c'est seulement ce qui reste. Ce filtrage est le principe essentiel derrière les colorants et les pigments : dans l'impression, la photographie et la peinture."

## Beat 2 — One layer of paint
"Prenez une seule couche. Son pigment absorbe certaines longueurs d'onde, et réfléchit le reste. Une peinture que nous appelons rouge est rouge parce qu'elle absorbe la majeure partie du spectre non rouge, et vous renvoie la bande rouge. La couleur que vous voyez n'est pas quelque chose que la peinture ajoute. C'est ce que la peinture épargne : les longueurs d'onde qu'elle n'a pas retirées."

## Beat 3 — Mixing layers
"Mélanger la peinture, c'est empiler ces filtres. Ajoutez une deuxième couche, et les absorptions se multiplient : chaque couche retire sa part de ce qui reste. Dans le modèle idéal des colorants en blocs, le bleu plus le jaune donne le vert. La couche bleue retire une partie du spectre. La couche jaune en retire une autre. La bande que les deux couches laissent passer, la bande qu'elles partagent, est le vert."

## Beat 4 — Kubelka–Munk
"La vraie peinture est moins nette. Le modèle idéal ne peut pas, à lui seul, prédire des résultats réalistes, comme le bleu et le jaune produisant du vert au lieu du gris. Prédire la réflectance d'un mélange réel, à partir de ses composants, demande un modèle plus complexe : la théorie de Kubelka–Munk. Mélanger la peinture, autrement dit, ce n'est pas simplement multiplier des spectres."

## Beat 5 — CMYK
"L'impression a formalisé tout cela en CMYK : cyan, magenta, jaune et noir, la plaque clé. Les encres réduisent la lumière réfléchie par le papier blanc. Le blanc est le substrat, et le noir est ce dont les encres combinées s'approchent. Mais l'encre noire mérite sa place : elle réduit la consommation d'encre, produit des tons sombres plus réguliers, et imprime un texte net. Un noir construit à un pour un pour un en CMY serait coûteux, et boueux."

## Beat 6 — Cyan, magenta, yellow, black
"Rencontrez donc les trois filtres, en tant que couleurs. Le cyan absorbe le rouge, et réfléchit la bande bleu-vert, environ quatre cent quatre-vingt-dix à cinq cent vingt nanomètres. Le magenta absorbe le vert. Il se situe à mi-chemin entre le bleu et le rouge, et le magenta d'imprimerie tire davantage sur le rouge que le magenta d'écran. Le jaune absorbe le bleu, autour de cinq cent soixante-quinze à cinq cent quatre-vingt-cinq nanomètres. Et le noir est l'absorption totale : le point final achromatique, une couleur sans chroma du tout."
