# Episode 11 — What is YCbCr? — script (Français)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"Le RGB stocke la luminosité trois fois, une fois dans chaque canal. Pour la vidéo, c'est du gaspillage. Le Y′CbCr est une famille d'espaces de couleur utilisés dans les pipelines vidéo et photo, dans le JPEG, le MPEG, le DVB et le Blu-ray. Il sépare la luminosité de la couleur, en un canal de luminosité et deux canaux de couleur. Une fois séparés, la couleur peut être stockée à moindre coût, et l'image reste fidèle."

## Beat 2 — Television roots
"Le Y′CbCr n'a pas été inventé pour les ordinateurs. Il a été inventé pour la télévision, et la télévision avait un problème. Des millions de postes noir et blanc étaient déjà dans les foyers, et les nouvelles émissions en couleur devaient quand même fonctionner dessus. Les ingénieurs ont donc divisé l'image en deux : un signal portant la luminosité seule, que les anciens postes pouvaient afficher, et un second signal, beaucoup plus étroit, ne portant que la couleur. Les ondes étaient précieuses, et l'œil se soucie bien plus des détails de luminosité que des détails de couleur, donc la couleur a eu les restes. Le PAL a appelé sa division YUV. Le NTSC a appelé la sienne YIQ. Quand la vidéo est devenue numérique, cette même division a été numérisée. C'est le Y′CbCr."

## Beat 3 — The remap is the saving
"Alors, pourquoi cette transformation permet-elle une telle économie ? En RGB, les trois canaux sont fortement corrélés : l'essentiel de ce que dit le vert, le rouge et le bleu le disent déjà. La luminosité est stockée trois fois, et cette répétition, c'est la redondance. La transformation dépense les bits de façon inégale. La luminosité est concentrée dans Y prime, une seule fois, à pleine précision, et Cb et Cr ne portent que ce qui reste : les différences de couleur. C'est dans le détail des couleurs que se cache l'économie. L'œil ne peut pas séparer le détail fin des couleurs, ni les coins extrêmes saturés sur lesquels le RGB dépensait ses codes. Reconvertissez en RGB, et l'aller-retour ne montre son coût qu'à un seul endroit : les bords entre les couleurs. Vingt-quatre bits par pixel deviennent environ douze. La prochaine fois, nous démonterons la conversion elle-même."
