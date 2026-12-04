# Episode 9 — What is Y'CbCr / YUV? — script (Français)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"Le RGB stocke la luminosité trois fois, une fois dans chaque canal. Pour la vidéo, c'est du gaspillage. Le Y′CbCr est une famille d'espaces de couleur utilisés dans les pipelines vidéo et photo, dans le JPEG, le MPEG, le DVB et le Blu-ray. Il sépare la luminosité de la couleur, en un canal de luminosité et deux canaux de couleur. Une fois séparés, la couleur peut être stockée à moindre coût, et l'image reste fidèle."

## Beat 2 — Luma vs luminance
"Ce canal de luminosité s'appelle la luma, et le prime compte. Y prime n'est pas Y. Le Y simple est la luminance, une mesure linéaire de la lumière. Y prime est une luminosité encodée en gamma, calculée à partir d'un RGB corrigé en gamma. Dans le BT.601, c'est une somme pondérée : zéro virgule deux neuf neuf fois le rouge, plus zéro virgule cinq huit sept fois le vert, plus zéro virgule un un quatre fois le bleu. Cb est le signal de différence de bleu, et Cr est le signal de différence de rouge. Le vert n'est jamais stocké. Il revient par soustraction."

## Beat 3 — Conversion sRGB to Y'CbCr
"La conversion n'est donc qu'une matrice. Multipliez le pixel RGB par une matrice trois par trois, et il en sort Y′, Cb et Cr. La première ligne contient ces poids de luma : zéro virgule deux neuf neuf, zéro virgule cinq huit sept, zéro virgule un un quatre. Les autres lignes mélangent les canaux pour former les deux signaux de différence. Le retour utilise la matrice inverse. Mais les coefficients viennent des primaires de la norme, six zéro un, sept zéro neuf ou deux mille vingt. Décodez avec la mauvaise, et chaque couleur se décale."

## Beat 4 — Range — full vs TV
"Ensuite, la plage. En plage limitée, aussi appelée plage TV, la luma huit bits n'utilise que les valeurs de code seize à deux cent trente-cinq, et la chroma seize à deux cent quarante. Les valeurs en dessous et au-dessus sont la marge haute et la marge basse, une convention de l'ère de la diffusion qui laissait de la place au dépassement. La plage complète utilise tout, de zéro à deux cent cinquante-cinq. Si un lecteur lit du limité comme du complet, ou l'inverse, l'image semble délavée, ou ses ombres s'écrasent vers le noir."

## Beat 5 — Chroma subsampling
"C'est là que se fait la vraie économie : le sous-échantillonnage de la chroma. Vos yeux résolvent les détails de luminosité bien mieux que les détails de couleur, donc la couleur peut être échantillonnée à une résolution plus basse que la luma. La notation compte les échantillons dans un bloc de quatre par deux. Le 4:4:4 garde la couleur complète à chaque pixel. Le 4:2:2 garde la moitié de la résolution horizontale de couleur. Le 4:2:0 ne garde qu'un quart des échantillons de couleur. Mais le ratio ne dit pas où se trouve l'échantillon conservé. En vidéo, il se trouve sur le bord gauche de son bloc, à mi-hauteur. Dans une image fixe JPEG, il se trouve en plein centre. Un demi-échantillon d'écart. Reconstruisez l'image avec la mauvaise position, et la couleur se décale des contours auxquels elle appartient. C'est le frangeage de couleur. Les contours restent nets, parce que la luma ne baisse jamais."

## Beat 6 — Plane layout
"Enfin, comment c'est stocké. Dans les formats packed, tous les composants sont ensemble dans un seul tableau, pixel après pixel. Dans les formats planar, chaque composant a son propre tableau : toute la luma d'abord, puis toute la chroma. Le YUV420 planar est la disposition vidéo la plus courante de toutes. Strictement, YUV désigne l'ancien encodage analogique PAL. Le Y′CbCr numérique est quand même appelé YUV, et les codes FourCC existent pour tuer cette ambiguïté."
