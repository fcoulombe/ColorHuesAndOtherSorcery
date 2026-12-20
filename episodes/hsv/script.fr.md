# Episode 3 — What is a Color Model? HSV — script (Français)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — HSV / HSL
"La dernière fois, RGB écrivait chaque couleur sous forme de trois nombres : la quantité de rouge, de vert et de bleu. Ce cube est parfait pour les machines. Mais ce n'est pas ainsi que les gens parlent. Personne ne décrit une peinture comme soixante pour cent de rouge et vingt pour cent de vert. Nous disons : c'est un orange profond, assez vif, plutôt sombre. HSV et HSL sont deux modèles de couleur qui réarrangent exactement les mêmes couleurs, avec des mots plus proches de notre façon de les voir."

## Beat 2 — What is a Hue?
"Première coordonnée : la teinte. La teinte est la partie d'une couleur qui permet de la nommer : rouge, orange, jaune, vert, bleu, violet. Dans HSV, la teinte est un angle sur un cercle. Le rouge se trouve à zéro degré. Tournez jusqu'à cent vingt degrés et vous atteignez le vert. Deux cent quarante : le bleu. Continuez de tourner et vous revenez au rouge à trois cent soixante. Un tour complet du cercle visite toutes les familles de couleurs qui existent."

## Beat 3 — What is Saturation?
"Deuxième coordonnée : la saturation. La saturation, c'est la pureté : à quel point une couleur semble colorée par rapport à sa propre luminosité. Ou, dit autrement, à quel point elle est libre de blancheur. Une saturation totale est vive : une tomate mûre, un feu de signalisation net. Réduisez la saturation et le blanc s'infiltre. La couleur devient pâle, délavée, puis grise. Et une surface garde à peu près la même saturation quand la lumière change, jusqu'à ce que la luminosité devienne extrême."

## Beat 4 — Value vs Lightness
"Troisième coordonnée — et c'est ici que les deux modèles se séparent. HSV l'appelle la valeur : à quel point la couleur est lumineuse, du noir jusqu'à la teinte pure et complète. HSL l'appelle plutôt la luminosité. La luminosité n'est pas la lumière elle-même. La luminance est la mesure physique. La luminosité est votre perception de cette luminance, jugée par rapport à un objet éclairé de façon semblable, tout près. Même lumière, environnement différent, luminosité différente. C'est pourquoi HSL semble souvent plus proche de la perception."

## Beat 5 — HSV / HSL Geometries
"Imaginez la géométrie. HSV est souvent dessiné comme un cône, ou un cylindre : la teinte tout autour, la saturation du centre gris vers l'extérieur, la valeur du point noir jusqu'au bord lumineux. HSL étire cette forme pour que le blanc et le noir se terminent tous deux en pointe, avec les couleurs les plus pures vers le milieu. Vous avez déjà rencontré les deux : presque chaque sélecteur de couleur sur votre téléphone ou votre ordinateur est l'une de ces formes déguisée."

## Beat 6 — HSV — the same colors, human coordinates
"Alors retenez ceci : HSV et HSL n'inventent aucune couleur nouvelle. Ils prennent le cube RGB et lui donnent des coordonnées humaines. La teinte nomme la famille, sous forme d'angle. La saturation mesure la pureté, l'absence de blanc. Et la valeur, ou la luminosité, dit à quel point elle semble lumineuse. Les mêmes couleurs. Les mêmes nombres en dessous. Simplement arrangés comme les gens décrivent vraiment ce qu'ils voient."
