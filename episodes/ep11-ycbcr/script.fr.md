# Episode 11 — What is YCbCr? — script (Français)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"Le RGB stocke la luminosité trois fois, une fois dans chaque canal. Pour la vidéo, c'est du gaspillage. Le Y′CbCr est une famille d'espaces de couleur utilisés dans les pipelines vidéo et photo, dans le JPEG, le MPEG, le DVB et le Blu-ray. Il sépare la luminosité de la couleur, en un canal de luminosité et deux canaux de couleur. Une fois séparés, la couleur peut être stockée à moindre coût, et l'image reste fidèle."

## Beat 2 — Television roots
"Le Y′CbCr n'a pas été inventé pour les ordinateurs. Il a été inventé pour la télévision, et la télévision avait un problème. Des millions de postes noir et blanc étaient déjà dans les foyers, et les nouvelles émissions en couleur devaient quand même fonctionner dessus. Les ingénieurs ont donc divisé l'image en deux : un signal portant la luminosité seule, que les anciens postes pouvaient afficher, et un second signal, beaucoup plus étroit, ne portant que la couleur. Les ondes étaient précieuses, et l'œil se soucie bien plus des détails de luminosité que des détails de couleur, donc la couleur a eu les restes. Le PAL a appelé sa division YUV. Le NTSC a appelé la sienne YIQ. Quand la vidéo est devenue numérique, cette même division a été numérisée. C'est le Y′CbCr."

## Beat 3 — Luma vs luminance
"Ce canal de luminosité s'appelle la luma, et le prime compte. Y prime n'est pas Y. Le Y simple est la luminance, une mesure linéaire de la lumière. Y prime est une luminosité encodée en gamma, calculée à partir d'un RGB corrigé en gamma. Dans le BT.601, c'est une somme pondérée : zéro virgule deux neuf neuf fois le rouge, plus zéro virgule cinq huit sept fois le vert, plus zéro virgule un un quatre fois le bleu. Cb est le signal de différence de bleu, et Cr est le signal de différence de rouge. Le vert n'est jamais stocké. Il revient par soustraction."
