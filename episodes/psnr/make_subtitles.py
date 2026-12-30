"""Subtitles for the Reflection episode — What is Reflection?

Created Dec 20, 2026, with the episode (Ep36 of the 101-episode
order). Eight languages: the English track plus sentence-aligned
translations in French, Spanish, Italian, Brazilian Portuguese,
European Portuguese, Chinese and Punjabi (one label per language,
Portuguese split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/psnr.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/psnr.en.studio.srt (English, pre-shifted by the
card, for YouTube Studio upload), and the translated script
files script.<lang>.md.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402

SUBS = os.path.join(HERE, "subtitles")
os.makedirs(SUBS, exist_ok=True)
SEG = os.path.join(HERE, "out", "seg")


EN = [panels.split_sentences(t) for t in panels.DISPLAY]




FR = [
    [
        "Chaque épisode sur les codecs à venir fera la même promesse en d'autres mots : la même image, pour moins de bits.",
        "Moins de bits, c'est facile à compter.",
        "La même image, non — et le nombre de l'industrie, c'est le rapport signal sur bruit de crête : le PSNR.",
        "Il lui faut deux images, l'originale et la copie traitée, et il leur pose la question.",
        'Pixel par pixel, à quelle distance sont-elles ?',
        "Élevez chaque différence au carré et faites-en la moyenne sur toute l'image : c'est l'erreur quadratique moyenne.",
        "Ensuite le PSNR l'habille.",
        'Il compare cette erreur au plus grand signal — 255, pour une image en huit bits — et le rapporte en décibels.',
        'Aucune erreur, et le score est infini.',
        "La compression avec perte d'images atterrit entre trente et cinquante décibels.",
        "Plus haut, c'est plus proche.",
        "C'est toute la métrique.",
        "Aucun modèle de l'œil, aucun contenu — de l'arithmétique.",
    ],
    [
        'Un instrument aussi brutal dirige une industrie — pour de vraies raisons.',
        "Le PSNR est bon marché : il ne coûte rien à calculer, sur n'importe quel matériel.",
        "Il est sans ambiguïté : deux laboratoires, avec les mêmes deux images, obtiennent le même nombre jusqu'à la dernière décimale — pas de panels de spectateurs, pas de disputes.",
        "Il est lisse : rendez l'image un peu plus mauvaise, le nombre glisse un peu — un cadran parfait pour un encodeur qui optimise contre lui.",
        "À l'intérieur d'un seul encodeur, sur un seul contenu, en comparant deux réglages de la même machine, l'erreur est la question, et le PSNR y répond exactement.",
        'Les normes ont été réglées contre lui.',
        "Le problème n'est pas que la métrique mente.",
        "Le problème est le pas fait après l'avoir calculée : lire un score de fidélité comme un score de qualité.",
        "À quel point ça a l'air bien.",
        "Ce sont des questions différentes, et cet écart est là où le PSNR s'effondre.",
    ],
    [
        'En 2004, Wang, Bovik, Sheikh et Simoncelli ont publié une démonstration de cet écart.',
        "Ils ont pris une photographie d'un bateau et l'ont abîmée de cinq façons, réglées pour que les cinq portent exactement la même erreur quadratique moyenne.",
        "L'une a été légèrement éclaircie.",
        "L'une a eu son contraste étiré.",
        "L'une a été floutée.",
        "L'une a été compressée en JPEG.",
        "L'une a été saupoudrée de points de bruit.",
        'Pour le PSNR, les cinq portent la même erreur et le même score.',
        'Pour quiconque les regarde, elles ne se ressemblent pas du tout.',
        "Le bateau éclairci a l'air intact.",
        "Les bateaux flouté et JPEG ont l'air visiblement abîmés.",
        "La métrique ne peut pas les distinguer : son erreur n'a pas d'adresse — elle sait de combien les nombres ont bougé, mais pas où, ni si le dommage se trouve dans un ciel plat ou une texture chargée.",
        "La vision humaine n'est pas un comparateur de pixels.",
        "C'est un extracteur de structure — elle lit les contours, jugeant les dommages qu'elle leur fait.",
        'Une métrique qui ignore la structure donne le même score à une image ruinée et à une image retouchée.',
    ],
    [
        "Leur réponse a été l'indice de similarité structurelle — SSIM.",
        'Au lieu de pixels, il compare des fenêtres, de trois façons : leur luminosité, leur contraste, et si leurs motifs montent et descendent ensemble — la structure.',
        'Multipliez les trois jugements, faites glisser la fenêtre, et faites la moyenne : un score entre zéro et un, où un signifie identique.',
        "Sur les cinq bateaux, SSIM sépare ce que le PSNR avait fusionné : l'image éclaircie marque près du sommet, les abîmées s'effondrent.",
        "Ce n'est pas un œil — des métriques plus tardives, apprises de spectateurs, font mieux — mais c'était la preuve qu'une métrique doit modéliser la vision avant que ses nombres suivent ce que la vision rapporte.",
        'Alors à quoi sert encore le PSNR ?',
        "Un contrôle de fidélité rapide, à l'intérieur d'un seul système, sur un seul ensemble de contenus.",
        'Lisez-le ainsi : un bel instrument.',
        "Lisez-le comme « à quel point ça a l'air bien », et il certifie des dommages qu'il ne peut pas voir.",
        "La prochaine question est celle de la couleur : pas à quelle distance des images sont, mais à quel point deux couleurs ont l'air différentes.",
        'Cette différence a une métrique — et un argument de cinquante ans sur la façon de la calculer.',
    ],
]

ES = [
    [
        'Cada episodio de códecs por venir hará la misma promesa con otras palabras: la misma imagen, por menos bits.',
        'Menos bits es fácil de contar.',
        'La misma imagen no — y el número de la industria es la relación señal a ruido de pico: PSNR.',
        'Necesita dos imágenes, la original y la copia procesada, y les plantea la pregunta.',
        'Píxel a píxel, ¿a qué distancia están?',
        'Eleva cada diferencia al cuadrado y promédialas sobre toda la imagen: ese es el error cuadrático medio.',
        'Luego el PSNR lo viste.',
        'Compara ese error con la mayor señal — 255, para una imagen de ocho bits — y lo informa en decibelios.',
        'Ningún error, y la puntuación es infinita.',
        'La compresión con pérdida de imágenes aterriza entre treinta y cincuenta decibelios.',
        'Más alto es más cercano.',
        'Esa es toda la métrica.',
        'Ningún modelo del ojo, ningún contenido — aritmética.',
    ],
    [
        'Un instrumento tan tosco dirige una industria — por razones reales.',
        'El PSNR es barato: cuesta nada calcularlo, en cualquier hardware.',
        'Es inequívoco: dos laboratorios, dadas las mismas dos imágenes, obtienen el mismo número hasta el último decimal — sin paneles de espectadores, sin discusiones.',
        'Es suave: haz la imagen un poco peor, el número se desliza un poco — un dial perfecto para que un codificador optimice contra él.',
        'Dentro de un solo codificador, sobre un solo contenido, comparando dos ajustes de la misma máquina, el error es la pregunta, y el PSNR la responde con exactitud.',
        'Los estándares se ajustaron contra él.',
        'El problema no es que la métrica mienta.',
        'El problema es el paso dado después de calcularla: leer una puntuación de fidelidad como una puntuación de calidad.',
        'Qué bien se ve.',
        'Esas son preguntas diferentes, y esa brecha es donde el PSNR se desmorona.',
    ],
    [
        'En 2004, Wang, Bovik, Sheikh y Simoncelli publicaron una demostración de esa brecha.',
        'Tomaron una fotografía de un barco y la dañaron de cinco maneras, ajustadas para que las cinco llevaran exactamente el mismo error cuadrático medio.',
        'Una fue aclarada ligeramente.',
        'A una se le estiró el contraste.',
        'Una fue desenfocada.',
        'Una fue comprimida como JPEG.',
        'Una fue salpicada con motas de ruido.',
        'Para el PSNR, las cinco llevan el mismo error y la misma puntuación.',
        'Para cualquiera que las mire, no se parecen en nada.',
        'El barco aclarado parece intacto.',
        'Los barcos desenfocado y JPEG se ven visiblemente dañados.',
        'La métrica no puede distinguirlas: su error no tiene dirección — sabe cuánto se movieron los números, pero no dónde, ni si el daño está en un cielo plano o en una textura cargada.',
        'La visión humana no es un comparador de píxeles.',
        'Es un extractor de estructura — lee bordes, juzgando el daño que les hace.',
        'Una métrica que ignora la estructura puntúa igual una imagen arruinada y una retocada.',
    ],
    [
        'Su respuesta fue el índice de similitud estructural — SSIM.',
        'En lugar de píxeles, compara ventanas, de tres maneras: su brillo, su contraste, y si sus patrones suben y bajan juntos — la estructura.',
        'Multiplica los tres juicios, desliza la ventana y promedia: una puntuación entre cero y uno, donde uno significa idéntico.',
        'En los cinco barcos, SSIM separa lo que el PSNR había fusionado: la imagen aclarada puntúa cerca de la cima, las dañadas se desploman.',
        'No es un ojo — métricas posteriores, aprendidas de espectadores, lo hacen mejor — pero fue la prueba de que una métrica tiene que modelar la visión antes de que sus números sigan lo que la visión reporta.',
        'Entonces, ¿para qué sirve todavía el PSNR?',
        'Una comprobación de fidelidad rápida, dentro de un solo sistema, sobre un solo conjunto de contenidos.',
        'Léelo así: un buen instrumento.',
        'Léelo como «qué bien se ve», y certifica daños que no puede ver.',
        'La siguiente pregunta es la del color: no a qué distancia están las imágenes, sino qué tan diferentes se ven dos colores.',
        'Esa diferencia tiene una métrica — y una discusión de cincuenta años sobre cómo calcularla.',
    ],
]

IT = [
    [
        'Ogni episodio sui codec a venire farà la stessa promessa con parole diverse: la stessa immagine, con meno bit.',
        'Meno bit è facile da contare.',
        "La stessa immagine no — e il numero dell'industria è il rapporto segnale-rumore di picco: PSNR.",
        "Gli servono due immagini, l'originale e la copia elaborata, e pone loro la domanda.",
        'Pixel per pixel, quanto sono distanti?',
        "Eleva ogni differenza al quadrato e fanne la media su tutta l'immagine: quello è l'errore quadratico medio.",
        'Poi il PSNR lo veste.',
        "Confronta quell'errore con il segnale più grande — 255, per un'immagine a otto bit — e lo riporta in decibel.",
        'Nessun errore, e il punteggio è infinito.',
        'La compressione con perdita di immagini atterra tra trenta e cinquanta decibel.',
        'Più alto è più vicino.',
        'È tutta la metrica.',
        "Nessun modello dell'occhio, nessun contenuto — aritmetica.",
    ],
    [
        "Uno strumento così rozzo guida un'industria — per ragioni reali.",
        'Il PSNR è economico: costa nulla calcolarlo, su qualsiasi hardware.',
        "È inequivocabile: due laboratori, date le stesse due immagini, ottengono lo stesso numero fino all'ultimo decimale — niente panel di spettatori, niente discussioni.",
        "È liscio: rendi l'immagine un po' peggiore, il numero scivola un po' — una manopola perfetta contro cui un codificatore può ottimizzare.",
        "Dentro un singolo codificatore, su un singolo contenuto, confrontando due impostazioni della stessa macchina, l'errore è la domanda, e il PSNR risponde esattamente.",
        'Gli standard sono stati tarati contro di esso.',
        'Il problema non è che la metrica menta.',
        'Il problema è il passo fatto dopo averla calcolata: leggere un punteggio di fedeltà come un punteggio di qualità.',
        'Quanto sembra buona.',
        'Sono domande diverse, e quel divario è dove il PSNR crolla.',
    ],
    [
        'Nel 2004, Wang, Bovik, Sheikh e Simoncelli pubblicarono una dimostrazione di quel divario.',
        'Presero una fotografia di una barca e la danneggiarono in cinque modi, tarati in modo che tutti e cinque portassero esattamente lo stesso errore quadratico medio.',
        'Una fu leggermente schiarita.',
        'A una fu stirato il contrasto.',
        'Una fu sfocata.',
        'Una fu compressa in JPEG.',
        'Una fu cosparsa di granelli di rumore.',
        'Per il PSNR, le cinque portano lo stesso errore e lo stesso punteggio.',
        'Per chiunque le guardi, non si assomigliano affatto.',
        'La barca schiarita sembra intatta.',
        'Le barche sfocata e JPEG sembrano visibilmente danneggiate.',
        'La metrica non può distinguerle: il suo errore non ha indirizzo — sa di quanto si sono mossi i numeri, ma non dove, né se il danno sta in un cielo piatto o in una texture fitta.',
        'La visione umana non è un comparatore di pixel.',
        'È un estrattore di struttura — legge bordi, giudicando il danno che fa loro.',
        "Una metrica che ignora la struttura dà lo stesso voto a un'immagine rovinata e a una ritoccata.",
    ],
    [
        "La loro risposta fu l'indice di similarità strutturale — SSIM.",
        'Invece di pixel, confronta finestre, in tre modi: la loro luminosità, il loro contrasto, e se i loro motivi salgono e scendono insieme — la struttura.',
        'Moltiplica i tre giudizi, fai scorrere la finestra e fai la media: un punteggio tra zero e uno, dove uno significa identico.',
        "Sulle cinque barche, SSIM separa ciò che il PSNR aveva fuso: l'immagine schiarita segna vicino alla cima, quelle danneggiate crollano.",
        'Non è un occhio — metriche successive, apprese da spettatori, fanno ancora meglio — ma fu la prova che una metrica deve modellare la visione prima che i suoi numeri seguano ciò che la visione riporta.',
        'Allora a cosa serve ancora il PSNR?',
        'Un controllo di fedeltà veloce, dentro un solo sistema, su un solo insieme di contenuti.',
        'Leggilo così: un buono strumento.',
        'Leggilo come «quanto sembra buona», e certifica danni che non può vedere.',
        'La prossima domanda è quella del colore: non quanto sono distanti le immagini, ma quanto due colori sembrano diversi.',
        "Quella differenza ha una metrica — e una discussione di cinquant'anni su come calcolarla.",
    ],
]

PT_BR = [
    [
        'Cada episódio de codecs que virá fará a mesma promessa com palavras diferentes: a mesma imagem, por menos bits.',
        'Menos bits é fácil de contar.',
        'A mesma imagem não — e o número da indústria é a relação sinal-ruído de pico: PSNR.',
        'Ele precisa de duas imagens, a original e a cópia processada, e faz a pergunta a elas.',
        'Pixel por pixel, a que distância elas estão?',
        'Eleve cada diferença ao quadrado e tire a média sobre toda a imagem: esse é o erro quadrático médio.',
        'Depois o PSNR o veste.',
        'Ele compara esse erro com o maior sinal — 255, para uma imagem de oito bits — e o relata em decibéis.',
        'Nenhum erro, e a pontuação é infinita.',
        'A compressão com perdas de imagens pousa entre trinta e cinquenta decibéis.',
        'Mais alto é mais perto.',
        'É toda a métrica.',
        'Nenhum modelo do olho, nenhum conteúdo — aritmética.',
    ],
    [
        'Um instrumento tão brusco comanda uma indústria — por razões reais.',
        'O PSNR é barato: custa nada computá-lo, em qualquer hardware.',
        'É inequívoco: dois laboratórios, dadas as mesmas duas imagens, obtêm o mesmo número até a última casa decimal — sem painéis de espectadores, sem discussões.',
        'É suave: torne a imagem um pouco pior, o número desliza um pouco — um botão perfeito para um codificador otimizar contra ele.',
        'Dentro de um único codificador, sobre um único conteúdo, comparando duas configurações da mesma máquina, o erro é a pergunta, e o PSNR a responde exatamente.',
        'Os padrões foram ajustados contra ele.',
        'O problema não é que a métrica minta.',
        'O problema é o passo dado depois de calculá-la: ler uma pontuação de fidelidade como uma pontuação de qualidade.',
        'Quão bem ela parece.',
        'Essas são perguntas diferentes, e essa lacuna é onde o PSNR desmorona.',
    ],
    [
        'Em 2004, Wang, Bovik, Sheikh e Simoncelli publicaram uma demonstração dessa lacuna.',
        'Eles pegaram uma fotografia de um barco e a danificaram de cinco maneiras, ajustadas para que todas as cinco carregassem exatamente o mesmo erro quadrático médio.',
        'Uma foi levemente clareada.',
        'Uma teve seu contraste esticado.',
        'Uma foi desfocada.',
        'Uma foi comprimida como JPEG.',
        'Uma foi salpicada com pontos de ruído.',
        'Para o PSNR, as cinco carregam o mesmo erro e a mesma pontuação.',
        'Para quem olhar para elas, elas não são nem remotamente parecidas.',
        'O barco clareado parece intocado.',
        'Os barcos desfocado e JPEG parecem visivelmente danificados.',
        'A métrica não consegue distingui-las: seu erro não tem endereço — ela sabe quanto os números se moveram, mas não onde, nem se o dano está em um céu plano ou em uma textura ocupada.',
        'A visão humana não é um comparador de pixels.',
        'É um extrator de estrutura — ela lê bordas, julgando o dano que faz a eles.',
        'Uma métrica que ignora a estrutura pontua uma imagem arruinada e uma retocada da mesma forma.',
    ],
    [
        'A resposta deles foi o índice de similaridade estrutural — SSIM.',
        'Em vez de pixels, ele compara janelas, de três maneiras: seu brilho, seu contraste, e se seus padrões sobem e descem juntos — a estrutura.',
        'Multiplique os três julgamentos, deslize a janela e tire a média: uma pontuação entre zero e um, onde um significa idêntico.',
        'Nos cinco barcos, o SSIM separa o que o PSNR fundiu: a imagem clareada pontua perto do topo, as danificadas despencam.',
        'Não é um olho — métricas posteriores, aprendidas com espectadores, fazem melhor — mas foi a prova de que uma métrica precisa modelar a visão antes que seus números acompanhem o que a visão relata.',
        'Então para que o PSNR ainda serve?',
        'Uma verificação de fidelidade rápida, dentro de um único sistema, sobre um único conjunto de conteúdo.',
        'Leia-o assim: um bom instrumento.',
        'Leia-o como “quão bem parece”, e ele certifica danos que não consegue ver.',
        'A próxima pergunta é a da cor: não a que distância as imagens estão, mas quão diferentes duas cores parecem.',
        'Essa diferença tem uma métrica — e uma discussão de cinquenta anos sobre como calculá-la.',
    ],
]

PT_PT = [
    [
        'Cada episódio de codecs que virá fará a mesma promessa com palavras diferentes: a mesma imagem, por menos bits.',
        'Menos bits é fácil de contar.',
        'A mesma imagem não — e o número da indústria é a relação sinal-ruído de pico: PSNR.',
        'Ele precisa de duas imagens, a original e a cópia processada, e faz-lhes a pergunta.',
        'Pixel por pixel, a que distância elas estão?',
        'Eleve cada diferença ao quadrado e tire a média sobre toda a imagem: esse é o erro quadrático médio.',
        'Depois o PSNR veste-o.',
        'Ele compara esse erro com o maior sinal — 255, para uma imagem de oito bits — e o relata em decibéis.',
        'Nenhum erro, e a pontuação é infinita.',
        'A compressão com perdas de imagens pousa entre trinta e cinquenta decibéis.',
        'Mais alto é mais perto.',
        'É toda a métrica.',
        'Nenhum modelo do olho, nenhum conteúdo — aritmética.',
    ],
    [
        'Um instrumento tão brusco comanda uma indústria — por razões reais.',
        'O PSNR é barato: custa nada computá-lo, em qualquer hardware.',
        'É inequívoco: dois laboratórios, dadas as mesmas duas imagens, obtêm o mesmo número até à última casa decimal — sem painéis de espectadores, sem discussões.',
        'É suave: torne a imagem um pouco pior e o número desliza um pouco — um botão perfeito para um codificador otimizar contra ele.',
        'Dentro de um único codificador, sobre um único conteúdo, comparando duas configurações da mesma máquina, o erro é a pergunta, e o PSNR responde exatamente.',
        'Os padrões foram ajustados contra ele.',
        'O problema não é que a métrica minta.',
        'O problema é o passo dado depois de calculá-la: ler uma pontuação de fidelidade como uma pontuação de qualidade.',
        'Quão bem ela parece.',
        'Essas são perguntas diferentes, e essa lacuna é onde o PSNR desmorona.',
    ],
    [
        'Em 2004, Wang, Bovik, Sheikh e Simoncelli publicaram uma demonstração dessa lacuna.',
        'Eles pegaram numa fotografia de um barco e danificaram-na de cinco maneiras, ajustadas para que todas as cinco carregassem exatamente o mesmo erro quadrático médio.',
        'Uma foi levemente clareada.',
        'Uma teve o seu contraste esticado.',
        'Uma foi desfocada.',
        'Uma foi comprimida como JPEG.',
        'Uma foi salpicada com pontos de ruído.',
        'Para o PSNR, as cinco carregam o mesmo erro e a mesma pontuação.',
        'Para quem olhar para elas, elas não são nem remotamente parecidas.',
        'O barco clareado parece intocado.',
        'Os barcos desfocado e JPEG parecem visivelmente danificados.',
        'A métrica não consegue distingui-las: o seu erro não tem endereço — ela sabe quanto os números se moveram, mas não onde, nem se o dano está num céu plano ou numa textura ocupada.',
        'A visão humana não é um comparador de pixels.',
        'É um extrator de estrutura — ela lê bordas, julgando o dano que faz a eles.',
        'Uma métrica que ignora a estrutura pontua uma imagem arruinada e uma retocada da mesma forma.',
    ],
    [
        'A resposta deles foi o índice de similaridade estrutural — SSIM.',
        'Em vez de pixels, ele compara janelas, de três maneiras: o seu brilho, o seu contraste, e se os seus padrões sobem e descem juntos — a estrutura.',
        'Multiplique os três julgamentos, deslize a janela e tire a média: uma pontuação entre zero e um, onde um significa idêntico.',
        'Nos cinco barcos, o SSIM separa o que o PSNR fundiu: a imagem clareada pontua perto do topo, as danificadas despencam.',
        'Não é um olho — métricas posteriores, aprendidas com espectadores, fazem melhor — mas foi a prova de que uma métrica precisa de modelar a visão antes que os seus números acompanhem o que a visão relata.',
        'Então para que o PSNR ainda serve?',
        'Uma verificação de fidelidade rápida, dentro de um único sistema, sobre um único conjunto de conteúdo.',
        'Leia-o assim: um bom instrumento.',
        'Leia-o como “quão bem parece”, e ele certifica danos que não consegue ver.',
        'A próxima pergunta é a da cor: não a que distância as imagens estão, mas quão diferentes duas cores parecem.',
        'Essa diferença tem uma métrica — e uma discussão de cinquenta anos sobre como calculá-la.',
    ],
]

ZH = [
    [
        '本系列每一集将要到来的编解码器节目都会用不同的说法做出同一个承诺：同样的画面，更少的比特。',
        '更少的比特很容易数。',
        '同样的画面却不然——而业界的数字是峰值信噪比：PSNR。',
        '它需要两幅图像，原始图像和处理后的副本，它向它们提出那个问题。',
        '逐个像素，它们相差多远？',
        '把每个差值平方，然后对整幅图像取平均：这就是均方误差。',
        '然后 PSNR 把它包装一番。',
        '它把这个误差与最大的信号——对八位图像来说是 255——作比较，并以分贝报告它。',
        '完全没有误差，分数就是无穷大。',
        '图像的有损压缩落在三十到五十分贝之间。',
        '越高越接近。',
        '这就是整个指标的全部。',
        '没有眼睛模型，没有内容——只有算术。',
    ],
    [
        '如此粗糙的工具能主导一个行业——理由是真实的。',
        'PSNR 很便宜：在任何硬件上，计算它的成本为零。',
        '它毫不含糊：两个实验室，给定同样的两幅图像，得到小数点后最后一位都相同的数字——不需要观众小组，不需要争论。',
        '它很平滑：让图像稍微变差一点，数字就稍微滑动一点——一个供编码器优化的完美旋钮。',
        '在单个编码器内部、对单个内容、比较同一台机器的两种设置时，误差就是问题所在，而 PSNR 精确地回答了它。',
        '标准是针对它调校的。',
        '问题不在于这个指标说谎。',
        '问题在于算完之后迈出的那一步：把保真度分数读成质量分数。',
        '看起来有多好。',
        '这是两个不同的问题，而那道鸿沟正是 PSNR 崩塌的地方。',
    ],
    [
        '2004 年，Wang、Bovik、Sheikh 和 Simoncelli 发表了对这一鸿沟的演示。',
        '他们取了一张船的照片，用五种方式损坏它，并调校，使五种损坏都带有完全相同的均方误差。',
        '一张被略微提亮。',
        '一张的对比度被拉伸。',
        '一张被模糊。',
        '一张被压缩为 JPEG。',
        '一张被撒上噪点。',
        '对 PSNR 来说，这五张带有同样的误差和同样的分数。',
        '对任何看它们的人来说，它们一点都不像。',
        '提亮的那条船看起来完好无损。',
        '模糊的和 JPEG 的船看起来明显受损。',
        '这个指标分不清它们：它所计的误差没有地址——它知道数字移动了多少，却不知道在哪里，也不知道损伤是位于平坦的天空还是繁忙的纹理中。',
        '人类视觉不是像素比较器。',
        '它是一个结构提取器——读取边缘，判断它对它们造成的损伤。',
        '一个忽略结构的指标，会把一幅毁坏的图像和一幅修饰过的图像评得一样。',
    ],
    [
        '他们的回答是结构相似性指数——SSIM。',
        '它不比较像素，而是以三种方式比较窗口：它们的亮度、它们的对比度，以及它们的图案是否一起升降——即结构。',
        '把三个判断相乘，让窗口滑过，再取平均：一个介于零和一之间的分数，一表示完全相同。',
        '在五条船上，SSIM 分开了 PSNR 合并的东西：提亮的图像得分接近顶部，受损的则大幅落后。',
        '它不是一只眼睛——后来的指标，从观众那里学习，做得还要更好——但它证明了：一个指标必须对视觉有所建模，它的数字才能跟上视觉所报告的东西。',
        '那么 PSNR 还有什么用？',
        '在一个系统内部、对一组内容进行快速的保真度检查。',
        '这样读它，它就是一件好工具。',
        '把它读成“看起来有多好”，它便为它看不见的损伤背书。',
        '下一个问题是颜色的问题：不是图像相差多远，而是两种颜色看起来有多不同。',
        '这个差异有一个指标——以及一场关于如何计算它的五十年争论。',
    ],
]

PA = [
    [
        'ਇਸ ਲੜੀ ਦਾ ਹਰ ਆਉਣ ਵਾਲਾ ਕੋਡੈਕ ਐਪੀਸੋਡ ਵੱਖਰੇ ਸ਼ਬਦਾਂ ਵਿੱਚ ਇੱਕੋ ਵਾਅਦਾ ਕਰੇਗਾ: ਉਹੀ ਤਸਵੀਰ, ਘੱਟ ਬਿੱਟਾਂ ਵਿੱਚ।',
        'ਘੱਟ ਬਿੱਟ ਗਿਣਨੇ ਸੌਖੇ ਹਨ।',
        'ਉਹੀ ਤਸਵੀਰ ਨਹੀਂ — ਅਤੇ ਉਦਯੋਗ ਦਾ ਨੰਬਰ ਹੈ ਪੀਕ ਸਿਗਨਲ ਟੂ ਨੋਇਜ਼ ਰੇਸ਼ੋ: PSNR।',
        'ਇਸਨੂੰ ਦੋ ਤਸਵੀਰਾਂ ਚਾਹੀਦੀਆਂ ਹਨ, ਅਸਲੀ ਅਤੇ ਪ੍ਰੋਸੈਸ ਕੀਤੀ ਕਾਪੀ, ਅਤੇ ਇਹ ਉਹਨਾਂ ਨੂੰ ਸਵਾਲ ਪੁੱਛਦਾ ਹੈ।',
        'ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ, ਉਹ ਕਿੰਨੀ ਦੂਰ ਹਨ?',
        "ਹਰ ਫਰਕ ਦਾ ਵਰਗ ਕਰੋ ਅਤੇ ਪੂਰੀ ਤਸਵੀਰ 'ਤੇ ਉਹਨਾਂ ਦਾ ਔਸਤ ਕੱਢੋ: ਇਹ ਮੀਨ ਸਕੁਏਅਰਡ ਐਰਰ ਹੈ।",
        'ਫਿਰ PSNR ਇਸਨੂੰ ਸਜਾਉਂਦਾ ਹੈ।',
        'ਇਹ ਉਸ ਗਲਤੀ ਦੀ ਤੁਲਨਾ ਸਭ ਤੋਂ ਵੱਡੇ ਸਿਗਨਲ ਨਾਲ ਕਰਦਾ ਹੈ — 255, ਅੱਠ-ਬਿੱਟ ਤਸਵੀਰ ਲਈ — ਅਤੇ ਇਸਨੂੰ ਡੈਸੀਬਲਾਂ ਵਿੱਚ ਦੱਸਦਾ ਹੈ।',
        'ਕੋਈ ਗਲਤੀ ਨਹੀਂ, ਅਤੇ ਸਕੋਰ ਅਨੰਤ ਹੈ।',
        'ਤਸਵੀਰਾਂ ਦੀ ਲੌਸੀ ਕੰਪ੍ਰੈਸ਼ਨ ਤੀਹ ਅਤੇ ਪੰਜਾਹ ਡੈਸੀਬਲਾਂ ਵਿਚਕਾਰ ਆਉਂਦੀ ਹੈ।',
        'ਉੱਚਾ ਮਤਲਬ ਨੇੜੇ।',
        'ਇਹੀ ਪੂਰਾ ਮੈਟ੍ਰਿਕ ਹੈ।',
        'ਅੱਖ ਦਾ ਕੋਈ ਮਾਡਲ ਨਹੀਂ, ਕੋਈ ਸਮੱਗਰੀ ਨਹੀਂ — ਗਣਿਤ।',
    ],
    [
        'ਇੰਨਾ ਭੱਦਾ ਯੰਤਰ ਇੱਕ ਉਦਯੋਗ ਚਲਾਉਂਦਾ ਹੈ — ਅਸਲੀ ਕਾਰਨਾਂ ਕਰਕੇ।',
        "PSNR ਸਸਤਾ ਹੈ: ਇਸਨੂੰ ਗਿਣਨਾ ਮੁਫ਼ਤ ਹੈ, ਕਿਸੇ ਵੀ ਹਾਰਡਵੇਅਰ 'ਤੇ।",
        'ਇਹ ਸਪੱਸ਼ਟ ਹੈ: ਦੋ ਪ੍ਰਯੋਗਸ਼ਾਲਾਵਾਂ, ਇੱਕੋ ਦੋ ਤਸਵੀਰਾਂ ਦਿੱਤੀਆਂ, ਆਖਰੀ ਦਸ਼ਮਲਵ ਤੱਕ ਇੱਕੋ ਨੰਬਰ ਪ੍ਰਾਪਤ ਕਰਦੀਆਂ ਹਨ — ਦਰਸ਼ਕਾਂ ਦੇ ਪੈਨਲ ਨਹੀਂ, ਕੋਈ ਬਹਿਸ ਨਹੀਂ।',
        'ਇਹ ਨਿਰਵਿਘਨ ਹੈ: ਤਸਵੀਰ ਨੂੰ ਥੋੜ੍ਹਾ ਬੁਰਾ ਬਣਾਓ, ਨੰਬਰ ਥੋੜ੍ਹਾ ਖਿਸਕਦਾ ਹੈ — ਇੱਕ ਏਨਕੋਡਰ ਲਈ ਇਸਦੇ ਵਿਰੁੱਧ ਅਨੁਕੂਲ ਬਣਾਉਣ ਲਈ ਸੰਪੂਰਨ ਡਾਇਲ।',
        "ਇੱਕੋ ਏਨਕੋਡਰ ਦੇ ਅੰਦਰ, ਇੱਕੋ ਸਮੱਗਰੀ 'ਤੇ, ਇੱਕੋ ਮਸ਼ੀਨ ਦੀਆਂ ਦੋ ਸੈਟਿੰਗਾਂ ਦੀ ਤੁਲਨਾ ਕਰਦੇ ਹੋਏ, ਗਲਤੀ ਸਵਾਲ ਹੈ, ਅਤੇ PSNR ਇਸਦਾ ਸਹੀ ਜਵਾਬ ਦਿੰਦਾ ਹੈ।",
        'ਮਿਆਰ ਇਸਦੇ ਵਿਰੁੱਧ ਟਿਊਨ ਕੀਤੇ ਗਏ।',
        'ਮੁਸ਼ਕਲ ਇਹ ਨਹੀਂ ਕਿ ਮੈਟ੍ਰਿਕ ਝੂਠ ਬੋਲਦਾ ਹੈ।',
        'ਮੁਸ਼ਕਲ ਉਹ ਕਦਮ ਹੈ ਜੋ ਇਸਨੂੰ ਗਿਣਨ ਤੋਂ ਬਾਅਦ ਚੁੱਕਿਆ ਜਾਂਦਾ ਹੈ: ਇੱਕ ਵਫ਼ਾਦਾਰੀ ਸਕੋਰ ਨੂੰ ਗੁਣਵੱਤਾ ਸਕੋਰ ਵਜੋਂ ਪੜ੍ਹਨਾ।',
        'ਇਹ ਕਿੰਨਾ ਚੰਗਾ ਲੱਗਦਾ ਹੈ।',
        'ਇਹ ਵੱਖਰੇ ਸਵਾਲ ਹਨ, ਅਤੇ ਉਹ ਫਰਕ ਉਹੀ ਹੈ ਜਿੱਥੇ PSNR ਢਹਿ ਜਾਂਦਾ ਹੈ।',
    ],
    [
        '2004 ਵਿੱਚ, ਵਾਂਗ, ਬੋਵਿਕ, ਸ਼ੇਖ ਅਤੇ ਸਿਮੋਨਸੇਲੀ ਨੇ ਉਸ ਫਰਕ ਦਾ ਪ੍ਰਦਰਸ਼ਨ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ।',
        'ਉਹਨਾਂ ਨੇ ਇੱਕ ਕਿਸ਼ਤੀ ਦੀ ਇੱਕ ਤਸਵੀਰ ਲਈ, ਅਤੇ ਇਸਨੂੰ ਪੰਜ ਤਰੀਕਿਆਂ ਨਾਲ ਨੁਕਸਾਨਿਆ, ਟਿਊਨ ਕੀਤਾ ਤਾਂ ਜੋ ਪੰਜਾਂ ਵਿੱਚ ਬਿਲਕੁਲ ਇੱਕੋ ਮੀਨ ਸਕੁਏਅਰਡ ਐਰਰ ਹੋਵੇ।',
        'ਇੱਕ ਨੂੰ ਥੋੜ੍ਹਾ ਚਮਕਾਇਆ ਗਿਆ।',
        'ਇੱਕ ਦਾ ਕੰਟ੍ਰਾਸਟ ਖਿੱਚਿਆ ਗਿਆ।',
        'ਇੱਕ ਨੂੰ ਧੁੰਦਲਾ ਕੀਤਾ ਗਿਆ।',
        'ਇੱਕ ਨੂੰ JPEG ਵਜੋਂ ਕੰਪ੍ਰੈਸ ਕੀਤਾ ਗਿਆ।',
        "ਇੱਕ 'ਤੇ ਸ਼ੋਰ ਦੇ ਧੱਬੇ ਛਿੜਕੇ ਗਏ।",
        'PSNR ਲਈ, ਪੰਜੇ ਇੱਕੋ ਗਲਤੀ ਅਤੇ ਇੱਕੋ ਸਕੋਰ ਰੱਖਦੇ ਹਨ।',
        'ਉਹਨਾਂ ਨੂੰ ਦੇਖਣ ਵਾਲੇ ਕਿਸੇ ਲਈ, ਉਹ ਬਿਲਕੁਲ ਇੱਕੋ ਜਿਹੇ ਨਹੀਂ ਹਨ।',
        'ਚਮਕਾਈ ਕਿਸ਼ਤੀ ਅਛੂਤੀ ਲੱਗਦੀ ਹੈ।',
        "ਧੁੰਦਲੀਆਂ ਅਤੇ JPEG ਕਿਸ਼ਤੀਆਂ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ ਨੁਕਸਾਨੀਆਂ ਲੱਗਦੀਆਂ ਹਨ।",
        'ਮੈਟ੍ਰਿਕ ਉਹਨਾਂ ਨੂੰ ਵੱਖ ਨਹੀਂ ਕਰ ਸਕਦਾ: ਜਿਸ ਗਲਤੀ ਨੂੰ ਇਹ ਗਿਣਦਾ ਹੈ ਉਸਦਾ ਕੋਈ ਪਤਾ ਨਹੀਂ ਹੈ — ਇਹ ਜਾਣਦਾ ਹੈ ਕਿ ਨੰਬਰ ਕਿੰਨੇ ਹਿੱਲੇ, ਪਰ ਕਿੱਥੇ ਨਹੀਂ, ਕੀ ਨੁਕਸਾਨ ਸਮਤਲ ਅਸਮਾਨ ਵਿੱਚ ਹੈ ਜਾਂ ਵਿਅਸਤ ਬਣਤਰ ਵਿੱਚ।',
        'ਮਨੁੱਖੀ ਦ੍ਰਿਸ਼ਟੀ ਪਿਕਸਲ ਤੁਲਨਾਕਾਰ ਨਹੀਂ ਹੈ।',
        'ਇਹ ਇੱਕ ਬਣਤਰ ਕੱਢਣ ਵਾਲਾ ਹੈ — ਕਿਨਾਰੇ ਪੜ੍ਹਦਾ ਹੈ, ਉਸ ਨੁਕਸਾਨ ਨੂੰ ਨਿਰਣਾ ਕਰਦਾ ਹੈ ਜੋ ਇਹ ਉਹਨਾਂ ਨਾਲ ਕਰਦਾ ਹੈ।',
        'ਇੱਕ ਮੈਟ੍ਰਿਕ ਜੋ ਬਣਤਰ ਨੂੰ ਨਜ਼ਰਅੰਦਾਜ਼ ਕਰਦਾ ਹੈ, ਇੱਕ ਬਰਬਾਦ ਤਸਵੀਰ ਅਤੇ ਇੱਕ ਰੀਟੱਚ ਕੀਤੀ ਤਸਵੀਰ ਨੂੰ ਇੱਕੋ ਜਿਹਾ ਸਕੋਰ ਕਰਦਾ ਹੈ।',
    ],
    [
        'ਉਹਨਾਂ ਦਾ ਜਵਾਬ ਸਟ੍ਰਕਚਰਲ ਸਿਮਿਲੈਰਿਟੀ ਇੰਡੈਕਸ ਸੀ — SSIM।',
        'ਪਿਕਸਲਾਂ ਦੀ ਬਜਾਏ, ਇਹ ਖਿੜਕੀਆਂ ਦੀ ਤੁਲਨਾ ਤਿੰਨ ਤਰੀਕਿਆਂ ਨਾਲ ਕਰਦਾ ਹੈ: ਉਹਨਾਂ ਦੀ ਚਮਕ, ਉਹਨਾਂ ਦਾ ਕੰਟ੍ਰਾਸਟ, ਅਤੇ ਕੀ ਉਹਨਾਂ ਦੇ ਪੈਟਰਨ ਇਕੱਠੇ ਚੜ੍ਹਦੇ ਅਤੇ ਡਿੱਗਦੇ ਹਨ — ਬਣਤਰ।',
        'ਤਿੰਨਾਂ ਨਿਰਣਿਆਂ ਨੂੰ ਗੁਣਾ ਕਰੋ, ਖਿੜਕੀ ਨੂੰ ਖਿਸਕਾਓ ਅਤੇ ਔਸਤ ਕੱਢੋ: ਜ਼ੀਰੋ ਅਤੇ ਇੱਕ ਵਿਚਕਾਰ ਇੱਕ ਸਕੋਰ, ਜਿੱਥੇ ਇੱਕ ਦਾ ਮਤਲਬ ਹੈ ਇੱਕੋ ਜਿਹਾ।',
        "ਪੰਜ ਕਿਸ਼ਤੀਆਂ 'ਤੇ, SSIM ਉਸਨੂੰ ਵੱਖ ਕਰਦਾ ਹੈ ਜੋ PSNR ਨੇ ਮਿਲਾ ਦਿੱਤਾ ਸੀ: ਚਮਕਾਈ ਤਸਵੀਰ ਸਿਖਰ ਦੇ ਨੇੜੇ ਸਕੋਰ ਕਰਦੀ ਹੈ, ਨੁਕਸਾਨੀਆਂ ਦੂਰ ਡਿੱਗ ਜਾਂਦੀਆਂ ਹਨ।",
        'ਇਹ ਅੱਖ ਨਹੀਂ ਹੈ — ਬਾਅਦ ਦੇ ਮੈਟ੍ਰਿਕਸ, ਦਰਸ਼ਕਾਂ ਤੋਂ ਸਿੱਖੇ, ਹੋਰ ਵੀ ਵਧੀਆ ਕਰਦੇ ਹਨ — ਪਰ ਇਸਨੇ ਸਾਬਤ ਕੀਤਾ ਕਿ ਇੱਕ ਮੈਟ੍ਰਿਕ ਨੂੰ ਦ੍ਰਿਸ਼ਟੀ ਨੂੰ ਮਾਡਲ ਕਰਨਾ ਪੈਂਦਾ ਹੈ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਇਸਦੇ ਨੰਬਰ ਦ੍ਰਿਸ਼ਟੀ ਦੀ ਰਿਪੋਰਟ ਨਾਲ ਮੇਲ ਖਾਣ।',
        'ਤਾਂ PSNR ਅਜੇ ਕਿਸ ਲਈ ਹੈ?',
        "ਇੱਕ ਤੇਜ਼ ਵਫ਼ਾਦਾਰੀ ਜਾਂਚ, ਇੱਕ ਸਿਸਟਮ ਦੇ ਅੰਦਰ, ਇੱਕ ਸਮੱਗਰੀ ਸੈੱਟ 'ਤੇ।",
        'ਇਸਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਪੜ੍ਹੋ: ਇੱਕ ਵਧੀਆ ਯੰਤਰ।',
        "ਇਸਨੂੰ 'ਇਹ ਕਿੰਨਾ ਚੰਗਾ ਲੱਗਦਾ ਹੈ' ਵਜੋਂ ਪੜ੍ਹੋ, ਅਤੇ ਇਹ ਉਸ ਨੁਕਸਾਨ ਨੂੰ ਪ੍ਰਮਾਣਿਤ ਕਰਦਾ ਹੈ ਜੋ ਇਹ ਦੇਖ ਨਹੀਂ ਸਕਦਾ।",
        'ਅਗਲਾ ਸਵਾਲ ਰੰਗ ਵਾਲਾ ਹੈ: ਤਸਵੀਰਾਂ ਕਿੰਨੀ ਦੂਰ ਹਨ ਇਹ ਨਹੀਂ, ਪਰ ਦੋ ਰੰਗ ਕਿੰਨੇ ਵੱਖਰੇ ਲੱਗਦੇ ਹਨ।',
        'ਉਸ ਫਰਕ ਦਾ ਇੱਕ ਮੈਟ੍ਰਿਕ ਹੈ — ਅਤੇ ਇਸਨੂੰ ਗਿਣਨ ਬਾਰੇ ਪੰਜਾਹ ਸਾਲਾਂ ਦੀ ਬਹਿਸ।',
    ],
]

LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt-br": PT_BR, "pt-pt": PT_PT, "zh": ZH, "pa": PA}
NAMES = {"fr": "Français", "es": "Español", "it": "Italiano", "pt-br": "Português (Brasil)", "pt-pt": "Português (Portugal)",
         "zh": "中文", "pa": "ਪੰਜਾਬੀ"}


ATEMPO = 0.92  # build_umbrella.py applies atempo=0.92 to every take


def _probe(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "json", p],
                       capture_output=True, text=True)
    return float(json.loads(o.stdout)["format"]["duration"])


def seg_durs():
    """Segment durations, computed analytically exactly as
    build_umbrella derives them (fitted take + TAIL_PAD). A built
    segment, when present, is only a cross-check."""
    ds = []
    for beat in range(1, len(panels.DISPLAY) + 1):
        a = os.path.join(HERE, "audio-umbrella", f"beat{beat}.mp3")
        d = _probe(a) / ATEMPO + panels.TAIL_PAD.get(beat, 0.0)
        p = os.path.join(SEG, f"seg{beat}.mp4")
        if os.path.exists(p) and abs(_probe(p) - d) > 0.1:
            print(f"warning: out/seg/seg{beat}.mp4 is stale "
                  f"({_probe(p):.3f} vs analytic {d:.3f}); using analytic")
        ds.append(d)
    return ds


def srt_time(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def weight(lang, s):
    return len(s) if lang == "zh" else len(s.split())


def sent_chunks(sentence, lang):
    """Cues for ONE sentence, chunked by panels.cue_chunks. English uses
    the PIL line measure too, so its cues are identical to the burned
    portrait .ass cues."""
    measure = (lambda t: len(panels.cap_lines(t))) if lang == "en" else None
    return panels.cue_chunks(sentence, lang, measure)


def main():
    for lang, beats in LANGS.items():
        assert len(beats) == len(EN), lang
        for i, (a, b) in enumerate(zip(EN, beats)):
            if not b:
                continue  # translation pending for this beat
            assert len(a) == len(b), f"{lang} beat {i + 1}: {len(a)} vs {len(b)}"
    ds = seg_durs()
    stats = {}
    en_timed = []
    for lang, beats in LANGS.items():
        cues, t0, n = [], 0.0, 0
        for bi, sents in enumerate(beats):
            wins = panels.sentence_windows(
                bi, ds[bi] - panels.TAIL_PAD.get(bi + 1, 0.0))
            for si, s in enumerate(sents):
                chunks = sent_chunks(s, lang)
                w0, w1, _ = wins[si]
                if lang == "en":
                    bounds = panels.chunk_bounds(chunks, wins[si])
                else:
                    tot = sum(weight(lang, c) for c in chunks)
                    bounds, t = [], w0
                    for c in chunks:
                        d = (w1 - w0) * weight(lang, c) / tot
                        bounds.append((t, t + d))
                        t += d
                for (b0, b1), c in zip(bounds, chunks):
                    n += 1
                    cues.append(f"{n}\n{srt_time(t0 + b0)} --> "
                                f"{srt_time(t0 + b1)}\n{c}\n")
                    if lang == "en":
                        en_timed.append((t0 + b0, t0 + b1, c))
            t0 += ds[bi]
        with open(os.path.join(SUBS, f"psnr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "psnr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Bounce, and Its One Law",
              2: "The Untidy Bounce That Shows Us Everything",
              3: "Fresnel: How Much Bounces at All",
              4: "Why Metal Shines Colored and Plastic Shines White"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Reflection? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 21, 2026) — native-speaker review recommended before publishing.",
                 ""]
        for bi, sents in enumerate(LANGS[lang], 1):
            if not sents:
                continue  # translation pending — no placeholder text
            lines.append(f"## Beat {bi} — {titles[bi]}")
            lines.append('"' + " ".join(sents) + '"')
            lines.append("")
        with open(os.path.join(HERE, f"script.{lang}.md"), "w") as f:
            f.write("\n".join(lines))
    print("STATS", stats)


if __name__ == "__main__":
    main()
