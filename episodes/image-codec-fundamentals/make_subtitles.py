"""Subtitles for the Image Codec Fundamentals episode — What is Image Codec Fundamentals?

Created Dec 21, 2026, with the episode (Ep45 of the 108-episode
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

Outputs: subtitles/image-codec-fundamentals.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/image-codec-fundamentals.en.studio.srt (English, pre-shifted by the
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
        "Une image, stockée simplement, n'est que des nombres : une valeur pour chaque pixel, rouge, vert et bleu, rangée après rangée.",
        "C'est honnête, et c'est énorme.",
        "Un codec est la paire de programmes qui s'occupe de cette taille : l'encodeur réécrit les nombres bruts sous une forme plus petite, en suivant un ensemble fixe de règles, et le décodeur suit les mêmes règles à l'envers pour reconstruire l'image.",
        "Codec, c'est simplement codeur et décodeur dits en un seul mot.",
        'Les règles comptent plus que chacun des deux programmes.',
        "Si deux programmes suivent les mêmes règles, ils peuvent se parler à travers les décennies et les machines, et la petite forme devient un format sur lequel d'autres peuvent compter.",
        'Tout ici est une variation sur ce marché.',
        'Mais le marché existe en deux sortes très différentes.',
        "Une sorte promet chaque nombre de retour, exactement comme il est entré ; l'autre sorte promet seulement une image qui a la même apparence.",
        'Ce ne sont pas du tout les mêmes promesses.',
    ],
    [
        'Un codec sans perte ne perd rien.',
        'Décodez sa sortie, et vous récupérez les nombres originaux, bit pour bit, pixel pour pixel, à chaque fois.',
        "C'est la bonne promesse pour un travail que vous retoucherez.",
        'Un codec avec perte perd quelque chose exprès.',
        "Décodez sa sortie, et vous obtenez des nombres proches de l'original, mais pas égaux, et la différence est partie pour de bon : encodez à nouveau l'image décodée, et vous perdez encore un peu.",
        "Cela ressemble à un défaut, et utilisé sans soin, c'en est un.",
        'Mais la perte est aussi toute la source de sa puissance.',
        "Un codeur sans perte ne peut retirer que le gaspillage : des motifs qu'il peut décrire plus brièvement.",
        "Un codeur avec perte peut aussi retirer de l'information, et l'information est l'essentiel de ce dont une photographie est faite.",
        'Les fichiers avec perte peuvent donc être bien plus petits, à un coût que vous choisissez.',
        "Montez la qualité, gardez-en plus, payez plus d'octets ; baissez-la, payez moins, jusqu'à ce que les dégâts deviennent visibles — chaque codec se situe quelque part sur cette ligne.",
    ],
    [
        "La compression fonctionne tout court parce qu'une image n'est pas aléatoire.",
        'Les vraies images sont pleines de redondance.',
        "Les pixels voisins sont habituellement proches en valeur : les ciels, les murs et la peau changent lentement, et les bords nets sont l'exception, pas la règle.",
        "C'est la redondance spatiale, la similitude à l'intérieur d'une même image.",
        "Il y a aussi la redondance statistique : certaines valeurs et certains motifs reviennent bien plus souvent que d'autres, alors ils gagnent des codes plus courts, pendant que les rares paient le plein prix.",
        'La compression sans perte vit entièrement de ces deux sortes de gaspillage.',
        'La compression avec perte ajoute un troisième levier : la perception.',
        "Il est bien plus sensible à la luminosité qu'au détail fin des couleurs, et aux formes larges qu'à la texture fine.",
        "Un codeur avec perte dépense donc ses bits là où l'œil est strict, et les économise là où l'œil pardonne.",
        "La compression n'est pas de la magie : un compte soigneux de ce qu'une image répète, et de ce qui échappera au spectateur.",
    ],
    [
        "Les codecs diffèrent dans le détail, mais la plupart des codecs d'image avec perte suivent une même recette partagée, en quatre étapes.",
        "D'abord, découper l'image en petits blocs et travailler un bloc à la fois, parce que la similitude est la plus forte de près.",
        'Ensuite, transformer chaque bloc : réécrire ses pixels comme des coefficients, la plupart décrivant un changement large et doux, quelques-uns décrivant le détail fin.',
        "Une bonne transformation concentre l'énergie d'un bloc typique dans une poignée de grands coefficients.",
        'Troisièmement, quantifier : diviser ces coefficients par des pas choisis et arrondir.',
        "C'est l'étape avec perte, le seul endroit où l'information est jetée délibérément, grossièrement pour le détail fin, doucement pour les formes larges.",
        'Quatrièmement, coder en entropie ce qui reste : les valeurs communes en codes courts, les rares en codes plus longs, sans rien perdre du tout.',
        'Retenez cette recette.',
        "Nous la retrouverons d'abord dans les images fixes, puis dans les textures compressées qu'un GPU échantillonne directement, puis dans la vidéo, où les mêmes idées apprennent à utiliser le temps.",
    ],
]


ES = [
    [
        'Una imagen, almacenada sin más, son solo números: un valor para cada píxel, rojo, verde y azul, fila tras fila.',
        'Eso es honesto, y es enorme.',
        'Un códec es el par de programas que se ocupa de ese tamaño: el codificador reescribe los números simples en una forma más pequeña, siguiendo un conjunto fijo de reglas, y el decodificador sigue las mismas reglas al revés para reconstruir la imagen.',
        'Códec es simplemente codificador y decodificador dichos en una sola palabra.',
        'Las reglas importan más que cualquiera de los dos programas.',
        'Si dos programas siguen las mismas reglas, pueden hablar entre sí a través de décadas y de máquinas, y la forma pequeña se convierte en un formato en el que otros pueden confiar.',
        'Todo aquí es una variación de ese trato.',
        'Pero el trato viene en dos tipos muy diferentes.',
        'Un tipo promete cada número de vuelta, exactamente como entró; el otro tipo promete solo una imagen que se ve igual.',
        'No son la misma promesa en absoluto.',
    ],
    [
        'Un códec sin pérdidas no pierde nada.',
        'Decodifica su salida y recuperas los números originales, bit a bit, píxel a píxel, cada vez.',
        'Esa es la promesa correcta para un trabajo que volverás a editar.',
        'Un códec con pérdidas pierde algo a propósito.',
        'Decodifica su salida y obtienes números cercanos al original, pero no iguales, y la diferencia se ha ido para siempre: codifica de nuevo la imagen decodificada y pierdes un poco más.',
        'Suena como un defecto, y usado sin cuidado, lo es.',
        'Pero la pérdida es también toda la fuente de su poder.',
        'Un codificador sin pérdidas solo puede eliminar desperdicio: patrones que puede describir más brevemente.',
        'Un codificador con pérdidas también puede eliminar información, y la información es la mayor parte de lo que está hecha una fotografía.',
        'Así, los archivos con pérdidas pueden ser muchas veces más pequeños, a un costo que tú eliges.',
        'Sube la calidad, conserva más, paga más bytes; bájala, paga menos, hasta que el daño se hace visible — cada códec se sitúa en algún punto de esa línea.',
    ],
    [
        'La compresión funciona, para empezar, porque una imagen no es aleatoria.',
        'Las imágenes reales están llenas de redundancia.',
        'Los píxeles vecinos suelen estar cerca en valor: los cielos, las paredes y la piel cambian despacio, y los bordes nítidos son la excepción, no la regla.',
        'Eso es la redundancia espacial, la similitud dentro de una misma imagen.',
        'También hay redundancia estadística: algunos valores y patrones aparecen mucho más a menudo que otros, así que ganan códigos más cortos, mientras los raros pagan el precio completo.',
        'La compresión sin pérdidas vive enteramente de esos dos tipos de desperdicio.',
        'La compresión con pérdidas añade una tercera palanca: la percepción.',
        'Es mucho más sensible al brillo que al detalle fino del color, y a las formas amplias que a la textura fina.',
        'Así, un codificador con pérdidas gasta sus bits donde el ojo es estricto, y los ahorra donde el ojo perdona.',
        'La compresión no es magia: una cuenta cuidadosa de lo que una imagen repite, y de lo que el espectador no echará de menos.',
    ],
    [
        'Los códecs difieren en el detalle, pero la mayoría de los códecs de imagen con pérdidas siguen una misma receta compartida, en cuatro pasos.',
        'Primero, dividir la imagen en bloques pequeños y trabajar un bloque a la vez, porque la similitud es más fuerte de cerca.',
        'Segundo, transformar cada bloque: reescribir sus píxeles como coeficientes, la mayoría describiendo un cambio amplio y suave, unos pocos describiendo el detalle fino.',
        'Una buena transformada concentra la energía de un bloque típico en un puñado de coeficientes grandes.',
        'Tercero, cuantificar: dividir esos coeficientes por tamaños de paso elegidos y redondear.',
        'Este es el paso con pérdida, el único lugar donde la información se tira deliberadamente, con pasos gruesos para el detalle fino, suaves para las formas amplias.',
        'Cuarto, codificar por entropía lo que queda: los valores comunes en códigos cortos, los raros en códigos más largos, sin perder nada en absoluto.',
        'Quédate con esa receta.',
        'La encontraremos primero en imágenes fijas, luego en las texturas comprimidas que una GPU muestrea directamente, y luego en el video, donde las mismas ideas aprenden a usar el tiempo.',
    ],
]


IT = [
    [
        "Un'immagine, memorizzata semplicemente, è solo numeri: un valore per ogni pixel, rosso, verde e blu, riga dopo riga.",
        'È onesto, ed è enorme.',
        "Un codec è la coppia di programmi che si occupa di quella dimensione: il codificatore riscrive i numeri semplici in una forma più piccola, seguendo un insieme fisso di regole, e il decodificatore segue le stesse regole al contrario per ricostruire l'immagine.",
        'Codec è semplicemente codificatore e decodificatore detti in una parola.',
        'Le regole contano più di ciascuno dei due programmi.',
        'Se due programmi seguono le stesse regole, possono parlarsi attraverso decenni e macchine, e la forma piccola diventa un formato su cui altri possono contare.',
        'Tutto qui è una variazione su quel patto.',
        'Ma il patto esiste in due tipi molto diversi.',
        "Un tipo promette ogni numero di ritorno, esattamente com'era entrato; l'altro tipo promette solo un'immagine che sembra la stessa.",
        'Non sono affatto la stessa promessa.',
    ],
    [
        'Un codec senza perdite non perde nulla.',
        'Decodifica il suo output, e recuperi i numeri originali, bit per bit, pixel per pixel, ogni volta.',
        'È la promessa giusta per un lavoro che modificherai ancora.',
        'Un codec con perdite perde qualcosa apposta.',
        "Decodifica il suo output, e ottieni numeri vicini all'originale, ma non uguali, e la differenza è andata per sempre: codifica di nuovo l'immagine decodificata, e perdi ancora un po'.",
        'Sembra un difetto, e usato senza cura, lo è.',
        'Ma la perdita è anche tutta la fonte del suo potere.',
        'Un codificatore senza perdite può rimuovere solo spreco: motivi che può descrivere più brevemente.',
        "Un codificatore con perdite può rimuovere anche informazione, e l'informazione è la maggior parte di ciò di cui è fatta una fotografia.",
        'Così i file con perdite possono essere molte volte più piccoli, a un costo che scegli tu.',
        'Alza la qualità, tieni di più, paghi più byte; abbassala, paghi meno, finché il danno diventa visibile — ogni codec si trova da qualche parte su quella linea.',
    ],
    [
        "La compressione funziona, tanto per cominciare, perché un'immagine non è casuale.",
        'Le immagini reali sono piene di ridondanza.',
        "I pixel vicini sono di solito vicini in valore: cieli, muri e pelle cambiano lentamente, e i bordi netti sono l'eccezione, non la regola.",
        'Questa è la ridondanza spaziale, la somiglianza dentro una stessa immagine.',
        "C'è anche la ridondanza statistica: alcuni valori e motivi compaiono molto più spesso di altri, così guadagnano codici più corti, mentre quelli rari pagano il prezzo pieno.",
        'La compressione senza perdite vive interamente di quei due tipi di spreco.',
        'La compressione con perdite aggiunge una terza leva: la percezione.',
        'È molto più sensibile alla luminosità che al dettaglio fine del colore, e alle forme ampie che alla trama fine.',
        "Così un codificatore con perdite spende i suoi bit dove l'occhio è severo, e li risparmia dove l'occhio perdona.",
        "La compressione non è magia: un conto accurato di ciò che un'immagine ripete, e di ciò che sfuggirà allo spettatore.",
    ],
    [
        "I codec differiscono nei dettagli, ma la maggior parte dei codec d'immagine con perdite segue una stessa ricetta condivisa, in quattro passi.",
        "Primo, dividere l'immagine in piccoli blocchi e lavorare un blocco alla volta, perché la somiglianza è più forte da vicino.",
        'Secondo, trasformare ogni blocco: riscrivere i suoi pixel come coefficienti, la maggior parte dei quali descrive un cambiamento ampio e morbido, pochi descrivono il dettaglio fine.',
        "Una buona trasformata concentra l'energia di un blocco tipico in una manciata di grandi coefficienti.",
        'Terzo, quantizzare: dividere quei coefficienti per passi scelti e arrotondare.',
        "Questo è il passo con perdita, l'unico punto in cui l'informazione viene buttata deliberatamente, grossolanamente per il dettaglio fine, delicatamente per le forme ampie.",
        'Quarto, codificare in entropia ciò che resta: i valori comuni in codici corti, quelli rari in codici più lunghi, senza perdere nulla.',
        'Tieni a mente quella ricetta.',
        'La incontreremo prima nelle immagini fisse, poi nelle texture compresse che una GPU campiona direttamente, e poi nel video, dove le stesse idee imparano a usare il tempo.',
    ],
]


PT_BR = [
    [
        'Uma imagem, armazenada simplesmente, é só números: um valor para cada pixel, vermelho, verde e azul, linha após linha.',
        'Isso é honesto, e é enorme.',
        'Um codec é o par de programas que cuida desse tamanho: o codificador reescreve os números simples em uma forma menor, seguindo um conjunto fixo de regras, e o decodificador segue as mesmas regras ao contrário para reconstruir a imagem.',
        'Codec é simplesmente codificador e decodificador ditos em uma palavra.',
        'As regras importam mais do que qualquer um dos dois programas.',
        'Se dois programas seguem as mesmas regras, eles podem conversar entre si através de décadas e de máquinas, e a forma menor se torna um formato em que outros podem confiar.',
        'Tudo aqui é uma variação dessa barganha.',
        'Mas a barganha vem em dois tipos muito diferentes.',
        'Um tipo promete cada número de volta, exatamente como entrou; o outro tipo promete apenas uma imagem que parece a mesma.',
        'Não são a mesma promessa de forma alguma.',
    ],
    [
        'Um codec sem perdas não perde nada.',
        'Decodifique sua saída, e você recupera os números originais, bit a bit, pixel a pixel, todas as vezes.',
        'Essa é a promessa certa para um trabalho que você vai editar de novo.',
        'Um codec com perdas perde algo de propósito.',
        'Decodifique sua saída, e você obtém números próximos do original, mas não iguais, e a diferença se foi para sempre: codifique de novo a imagem decodificada, e você perde um pouco mais.',
        'Isso parece um defeito, e usado sem cuidado, é.',
        'Mas a perda também é toda a fonte do seu poder.',
        'Um codificador sem perdas só pode remover desperdício: padrões que ele pode descrever mais brevemente.',
        'Um codificador com perdas também pode remover informação, e informação é a maior parte do que uma fotografia é feita.',
        'Assim, arquivos com perdas podem ser muitas vezes menores, a um custo que você escolhe.',
        'Aumente a qualidade, guarde mais, pague mais bytes; diminua, pague menos, até que o dano aparece — cada codec fica em algum lugar nessa linha.',
    ],
    [
        'A compressão funciona, para começar, porque uma imagem não é aleatória.',
        'Imagens reais são cheias de redundância.',
        'Pixels vizinhos costumam ser próximos em valor: céus, paredes e pele mudam devagar, e bordas nítidas são a exceção, não a regra.',
        'Isso é redundância espacial, a semelhança dentro de uma mesma imagem.',
        'Há também redundância estatística: alguns valores e padrões aparecem com muito mais frequência que outros, então ganham códigos mais curtos, enquanto os raros pagam o preço cheio.',
        'A compressão sem perdas vive inteiramente desses dois tipos de desperdício.',
        'A compressão com perdas adiciona uma terceira alavanca: a percepção.',
        'Ele é muito mais sensível ao brilho do que ao detalhe fino de cor, e a formas amplas do que a textura fina.',
        'Então um codificador com perdas gasta seus bits onde o olho é rigoroso, e os economiza onde o olho perdoa.',
        'Compressão não é mágica: uma conta cuidadosa do que uma imagem repete, e do que o espectador não vai perceber.',
    ],
    [
        'Codecs diferem nos detalhes, mas a maioria dos codecs de imagem com perdas segue uma mesma receita compartilhada, em quatro passos.',
        'Primeiro, dividir a imagem em blocos pequenos e trabalhar um bloco por vez, porque a semelhança é mais forte de perto.',
        'Segundo, transformar cada bloco: reescrever seus pixels como coeficientes, a maioria descrevendo uma mudança ampla e suave, alguns descrevendo o detalhe fino.',
        'Uma boa transformada concentra a energia de um bloco típico em um punhado de coeficientes grandes.',
        'Terceiro, quantizar: dividir esses coeficientes por tamanhos de passo escolhidos e arredondar.',
        'Este é o passo com perda, o único lugar onde a informação é jogada fora deliberadamente, de forma grosseira para o detalhe fino, suavemente para as formas amplas.',
        'Quarto, codificar por entropia o que resta: valores comuns em códigos curtos, raros em códigos mais longos, sem perder nada.',
        'Guarde essa receita.',
        'Nós a encontraremos primeiro em imagens fixas, depois nas texturas comprimidas que uma GPU amostra diretamente, e depois no vídeo, onde as mesmas ideias aprendem a usar o tempo.',
    ],
]


PT_PT = [
    [
        'Uma imagem, armazenada simplesmente, é só números: um valor para cada pixel, vermelho, verde e azul, linha após linha.',
        'Isso é honesto, e é enorme.',
        'Um codec é o par de programas que trata desse tamanho: o codificador reescreve os números simples numa forma mais pequena, seguindo um conjunto fixo de regras, e o descodificador segue as mesmas regras ao contrário para reconstruir a imagem.',
        'Codec é simplesmente codificador e descodificador ditos numa só palavra.',
        'As regras importam mais do que qualquer um dos dois programas.',
        'Se dois programas seguem as mesmas regras, podem falar um com o outro através de décadas e de máquinas, e a forma pequena torna-se um formato em que outros podem confiar.',
        'Tudo aqui é uma variação desse acordo.',
        'Mas o acordo vem em dois tipos muito diferentes.',
        'Um tipo promete cada número de volta, exatamente como entrou; o outro tipo promete apenas uma imagem que parece a mesma.',
        'Não são a mesma promessa de todo.',
    ],
    [
        'Um codec sem perdas não perde nada.',
        'Descodifique a sua saída, e recupera os números originais, bit a bit, pixel a pixel, de todas as vezes.',
        'Essa é a promessa certa para um trabalho que vai editar outra vez.',
        'Um codec com perdas perde algo de propósito.',
        'Descodifique a sua saída, e obtém números próximos do original, mas não iguais, e a diferença foi-se para sempre: codifique outra vez a imagem descodificada, e perde um pouco mais.',
        'Isso parece um defeito, e usado sem cuidado, é.',
        'Mas a perda também é toda a fonte do seu poder.',
        'Um codificador sem perdas só pode remover desperdício: padrões que pode descrever mais brevemente.',
        'Um codificador com perdas também pode remover informação, e a informação é a maior parte daquilo de que uma fotografia é feita.',
        'Assim, ficheiros com perdas podem ser muitas vezes mais pequenos, a um custo que você escolhe.',
        'Aumente a qualidade, guarde mais, pague mais bytes; diminua, pague menos, até que o dano se torna visível — cada codec fica algures nessa linha.',
    ],
    [
        'A compressão funciona, para começar, porque uma imagem não é aleatória.',
        'Imagens reais estão cheias de redundância.',
        'Pixels vizinhos costumam estar próximos em valor: céus, paredes e pele mudam devagar, e arestas nítidas são a exceção, não a regra.',
        'Isso é redundância espacial, a semelhança dentro de uma mesma imagem.',
        'Há também redundância estatística: alguns valores e padrões aparecem com muito mais frequência do que outros, por isso ganham códigos mais curtos, enquanto os raros pagam o preço inteiro.',
        'A compressão sem perdas vive inteiramente desses dois tipos de desperdício.',
        'A compressão com perdas acrescenta uma terceira alavanca: a perceção.',
        'Ele é muito mais sensível ao brilho do que ao detalhe fino de cor, e a formas amplas do que a textura fina.',
        'Então um codificador com perdas gasta os seus bits onde o olho é rigoroso, e poupa-os onde o olho perdoa.',
        'Compressão não é magia: uma conta cuidadosa daquilo que uma imagem repete, e daquilo que o espetador não vai notar.',
    ],
    [
        'Os codecs diferem nos detalhes, mas a maioria dos codecs de imagem com perdas segue uma mesma receita partilhada, em quatro passos.',
        'Primeiro, dividir a imagem em blocos pequenos e trabalhar um bloco de cada vez, porque a semelhança é mais forte de perto.',
        'Segundo, transformar cada bloco: reescrever os seus pixels como coeficientes, a maioria a descrever uma mudança ampla e suave, alguns a descrever o detalhe fino.',
        'Uma boa transformada concentra a energia de um bloco típico num punhado de coeficientes grandes.',
        'Terceiro, quantizar: dividir esses coeficientes por tamanhos de passo escolhidos e arredondar.',
        'Este é o passo com perda, o único sítio onde a informação é deitada fora deliberadamente, de forma grosseira para o detalhe fino, suavemente para as formas amplas.',
        'Quarto, codificar por entropia o que resta: valores comuns em códigos curtos, raros em códigos mais longos, sem perder nada.',
        'Guarde essa receita.',
        'Vamos encontrá-la primeiro em imagens fixas, depois nas texturas comprimidas que uma GPU amostra diretamente, e depois no vídeo, onde as mesmas ideias aprendem a usar o tempo.',
    ],
]


ZH = [
    [
        '一张图像，如果朴素地存储，就只是一堆数字：每个像素一个值，红、绿、蓝，一行接一行。',
        '这很诚实，也非常庞大。',
        '编解码器是处理这种体积的一对程序：编码器把朴素的数字改写成更小的形式，遵循一套固定的规则，解码器沿着同样的规则反向工作，重建出图像。',
        '编解码器，说白了就是编码器和解码器合成的一个词。',
        '规则比任何一个程序都重要。',
        '如果两个程序遵循同样的规则，它们就能跨越几十年、跨越不同的机器彼此对话，小形式也就成为别人可以依赖的格式。',
        '这里的一切都是这个交易的变化形式。',
        '但这个交易有两种非常不同的类型。',
        '一种承诺每一个数字都会回来，与输入时完全一样；另一种只承诺一幅看起来一样的图像。',
        '这根本不是同一种承诺。',
    ],
    [
        '无损编解码器什么都不丢。',
        '解码它的输出，你会恢复原始数字，逐比特、逐像素，每一次都如此。',
        '对于还要再次编辑的工作，这是正确的承诺。',
        '有损编解码器故意丢掉一些东西。',
        '解码它的输出，你会得到接近原始的数字，但并不相等，而且差别永远消失了：把解码后的图像再编码一次，你又会多丢一点。',
        '这听起来像个缺陷，用得不小心时，它确实是。',
        '但损失也是它力量的全部来源。',
        '无损编码器只能移除浪费：它能用更简短的方式描述的模式。',
        '有损编码器还能移除信息，而信息正是一张照片的主要构成。',
        '所以有损文件可以小许多倍，代价由你选择。',
        '把质量调高，保留更多，付出更多字节；把它调低，付出更少，直到损伤显现出来——每个编解码器都处在这条线上的某处。',
    ],
    [
        '压缩之所以能工作，是因为图像不是随机的。',
        '真实的图像充满了冗余。',
        '相邻像素的值通常很接近：天空、墙壁和皮肤变化缓慢，锐利的边缘是例外，不是常态。',
        '这就是空间冗余，一幅图像内部的相似性。',
        '还有统计冗余：某些值和模式出现的频率远高于其他，于是它们赢得更短的编码，而稀有的则付出全价。',
        '无损压缩完全靠这两种浪费生存。',
        '有损压缩增加了第三个杠杆：感知。',
        '它对亮度的敏感远远超过对细微颜色细节的敏感，对宽阔形状的敏感也超过对细微纹理的敏感。',
        '所以有损编码器在眼睛严格的地方花比特，在眼睛宽容的地方省比特。',
        '压缩不是魔法：是对图像重复了什么、观看者会错过什么的仔细核算。',
    ],
    [
        '不同的编解码器在细节上不同，但大多数有损图像编解码器遵循同一套共同的配方，分四步。',
        '第一，把图像切成小块，一次处理一块，因为相似性在近处最强。',
        '第二，变换每一块：把它的像素改写成系数，大多数描述宽广平滑的变化，少数描述精细细节。',
        '一个好的变换会把典型块的能量集中到少数几个大系数里。',
        '第三，量化：把这些系数除以选定的步长并取整。',
        '这是有损的一步，是唯一故意丢弃信息的地方，对精细细节粗，对宽广形状轻。',
        '第四，对剩下的进行熵编码：常见值用短码，稀有值用长码，什么都不丢。',
        '记住这套配方。',
        '我们会先在静止图像中遇到它，然后在 GPU 直接采样的压缩纹理中遇到它，再然后在视频中遇到它，在那里同样的思想学会了利用时间。',
    ],
]


PA = [
    [
        "ਇੱਕ ਤਸਵੀਰ, ਸਾਦੇ ਤੌਰ 'ਤੇ ਸਟੋਰ ਕੀਤੀ, ਸਿਰਫ਼ ਅੰਕ ਹੈ: ਹਰ ਪਿਕਸਲ ਲਈ ਇੱਕ ਮੁੱਲ, ਲਾਲ, ਹਰਾ ਅਤੇ ਨੀਲਾ, ਕਤਾਰ ਦਰ ਕਤਾਰ।",
        'ਇਹ ਇਮਾਨਦਾਰ ਹੈ, ਅਤੇ ਇਹ ਬਹੁਤ ਵੱਡੀ ਹੈ।',
        'ਕੋਡੈਕ ਪ੍ਰੋਗਰਾਮਾਂ ਦੀ ਉਹ ਜੋੜੀ ਹੈ ਜੋ ਇਸ ਆਕਾਰ ਨਾਲ ਨਜਿੱਠਦੀ ਹੈ: ਏਨਕੋਡਰ ਸਾਦੇ ਅੰਕਾਂ ਨੂੰ ਨਿਯਮਾਂ ਦੇ ਇੱਕ ਨਿਸ਼ਚਿਤ ਸਮੂਹ ਦੀ ਪਾਲਣਾ ਕਰਦਿਆਂ ਛੋਟੇ ਰੂਪ ਵਿੱਚ ਮੁੜ ਲਿਖਦਾ ਹੈ, ਅਤੇ ਡੀਕੋਡਰ ਉਹੀ ਨਿਯਮ ਉਲਟੇ ਚਲਾ ਕੇ ਤਸਵੀਰ ਮੁੜ ਬਣਾਉਂਦਾ ਹੈ।',
        'ਕੋਡੈਕ ਸਿਰਫ਼ ਕੋਡਰ ਅਤੇ ਡੀਕੋਡਰ ਇੱਕ ਸ਼ਬਦ ਵਿੱਚ ਕਹੇ ਹੋਏ ਹਨ।',
        'ਨਿਯਮ ਦੋਵਾਂ ਪ੍ਰੋਗਰਾਮਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਨਾਲੋਂ ਵੱਧ ਮਹੱਤਵਪੂਰਨ ਹਨ।',
        "ਜੇ ਦੋ ਪ੍ਰੋਗਰਾਮ ਉਹੀ ਨਿਯਮ ਪਾਲਣ, ਤਾਂ ਉਹ ਦਹਾਕਿਆਂ ਅਤੇ ਮਸ਼ੀਨਾਂ ਦੇ ਪਾਰ ਇੱਕ ਦੂਜੇ ਨਾਲ ਗੱਲ ਕਰ ਸਕਦੇ ਹਨ, ਅਤੇ ਛੋਟਾ ਰੂਪ ਇੱਕ ਫਾਰਮੈਟ ਬਣ ਜਾਂਦਾ ਹੈ ਜਿਸ 'ਤੇ ਹੋਰ ਲੋਕ ਭਰੋਸਾ ਕਰ ਸਕਦੇ ਹਨ।",
        'ਇੱਥੇ ਹਰ ਚੀਜ਼ ਉਸ ਸੌਦੇ ਦੀ ਇੱਕ ਭਿੰਨਤਾ ਹੈ।',
        'ਪਰ ਸੌਦਾ ਦੋ ਬਹੁਤ ਵੱਖਰੀਆਂ ਕਿਸਮਾਂ ਵਿੱਚ ਆਉਂਦਾ ਹੈ।',
        'ਇੱਕ ਕਿਸਮ ਹਰ ਅੰਕ ਵਾਪਸ ਦਾ ਵਾਅਦਾ ਕਰਦੀ ਹੈ, ਬਿਲਕੁਲ ਜਿਵੇਂ ਉਹ ਅੰਦਰ ਗਿਆ ਸੀ; ਦੂਜੀ ਕਿਸਮ ਸਿਰਫ਼ ਇੱਕ ਤਸਵੀਰ ਦਾ ਵਾਅਦਾ ਕਰਦੀ ਹੈ ਜੋ ਇੱਕੋ ਜਿਹੀ ਦਿਖਦੀ ਹੈ।',
        'ਇਹ ਬਿਲਕੁਲ ਇੱਕੋ ਜਿਹਾ ਵਾਅਦਾ ਨਹੀਂ ਹੈ।',
    ],
    [
        'ਇੱਕ ਨੁਕਸਾਨ-ਰਹਿਤ ਕੋਡੈਕ ਕੁਝ ਨਹੀਂ ਗੁਆਉਂਦਾ।',
        'ਇਸ ਦੇ ਆਉਟਪੁੱਟ ਨੂੰ ਡੀਕੋਡ ਕਰੋ, ਅਤੇ ਤੁਸੀਂ ਅਸਲ ਅੰਕ ਮੁੜ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹੋ, ਬਿੱਟ ਦਰ ਬਿੱਟ, ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ, ਹਰ ਵਾਰ।',
        'ਇਹ ਉਸ ਕੰਮ ਲਈ ਸਹੀ ਵਾਅਦਾ ਹੈ ਜਿਸ ਨੂੰ ਤੁਸੀਂ ਮੁੜ ਸੰਪਾਦਿਤ ਕਰੋਗੇ।',
        'ਇੱਕ ਨੁਕਸਾਨ-ਸਹਿਤ ਕੋਡੈਕ ਜਾਣਬੁੱਝ ਕੇ ਕੁਝ ਗੁਆਉਂਦਾ ਹੈ।',
        'ਇਸ ਦੇ ਆਉਟਪੁੱਟ ਨੂੰ ਡੀਕੋਡ ਕਰੋ, ਅਤੇ ਤੁਹਾਨੂੰ ਅਸਲ ਦੇ ਨੇੜੇ ਅੰਕ ਮਿਲਦੇ ਹਨ, ਪਰ ਉਸ ਦੇ ਬਰਾਬਰ ਨਹੀਂ, ਅਤੇ ਫਰਕ ਹਮੇਸ਼ਾ ਲਈ ਗਿਆ: ਡੀਕੋਡ ਕੀਤੀ ਤਸਵੀਰ ਨੂੰ ਮੁੜ ਏਨਕੋਡ ਕਰੋ, ਅਤੇ ਤੁਸੀਂ ਥੋੜ੍ਹਾ ਹੋਰ ਗੁਆਉਂਦੇ ਹੋ।',
        'ਇਹ ਇੱਕ ਨੁਕਸ ਜਾਪਦਾ ਹੈ, ਅਤੇ ਲਾਪਰਵਾਹੀ ਨਾਲ ਵਰਤਿਆ ਜਾਵੇ ਤਾਂ ਹੈ ਵੀ।',
        'ਪਰ ਨੁਕਸਾਨ ਇਸ ਦੀ ਸ਼ਕਤੀ ਦਾ ਸਾਰਾ ਸਰੋਤ ਵੀ ਹੈ।',
        'ਇੱਕ ਨੁਕਸਾਨ-ਰਹਿਤ ਕੋਡਰ ਸਿਰਫ਼ ਫਜ਼ੂਲ ਹਟਾ ਸਕਦਾ ਹੈ: ਨਮੂਨੇ ਜਿਨ੍ਹਾਂ ਨੂੰ ਉਹ ਹੋਰ ਸੰਖੇਪ ਵਿੱਚ ਬਿਆਨ ਕਰ ਸਕਦਾ ਹੈ।',
        'ਇੱਕ ਨੁਕਸਾਨ-ਸਹਿਤ ਕੋਡਰ ਜਾਣਕਾਰੀ ਵੀ ਹਟਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਜਾਣਕਾਰੀ ਹੀ ਇੱਕ ਫੋਟੋਗ੍ਰਾਫ਼ ਦਾ ਜ਼ਿਆਦਾਤਰ ਹਿੱਸਾ ਹੈ।',
        "ਇਸ ਲਈ ਨੁਕਸਾਨ-ਸਹਿਤ ਫਾਈਲਾਂ ਕਈ ਗੁਣਾ ਛੋਟੀਆਂ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਇੱਕ ਕੀਮਤ 'ਤੇ ਜੋ ਤੁਸੀਂ ਚੁਣਦੇ ਹੋ।",
        "ਗੁਣਵੱਤਾ ਉੱਪਰ ਕਰੋ, ਵੱਧ ਰੱਖੋ, ਵੱਧ ਬਾਈਟ ਅਦਾ ਕਰੋ; ਇਸ ਨੂੰ ਹੇਠਾਂ ਕਰੋ, ਘੱਟ ਅਦਾ ਕਰੋ, ਜਦੋਂ ਤੱਕ ਨੁਕਸਾਨ ਨਜ਼ਰ ਨਹੀਂ ਆਉਂਦਾ — ਹਰ ਕੋਡੈਕ ਉਸ ਰੇਖਾ 'ਤੇ ਕਿਤੇ ਬੈਠਦਾ ਹੈ।",
    ],
    [
        'ਸੰਕੁਚਨ ਕੰਮ ਹੀ ਇਸ ਲਈ ਕਰਦਾ ਹੈ ਕਿਉਂਕਿ ਇੱਕ ਤਸਵੀਰ ਬੇਤਰਤੀਬ ਨਹੀਂ ਹੁੰਦੀ।',
        'ਅਸਲ ਤਸਵੀਰਾਂ ਫਾਲਤੂਪਣ ਨਾਲ ਭਰੀਆਂ ਹੁੰਦੀਆਂ ਹਨ।',
        "ਗੁਆਂਢੀ ਪਿਕਸਲ ਆਮ ਤੌਰ 'ਤੇ ਮੁੱਲ ਵਿੱਚ ਨੇੜੇ ਹੁੰਦੇ ਹਨ: ਅਸਮਾਨ, ਕੰਧਾਂ ਅਤੇ ਚਮੜੀ ਹੌਲੀ-ਹੌਲੀ ਬਦਲਦੇ ਹਨ, ਅਤੇ ਤਿੱਖੇ ਕਿਨਾਰੇ ਅਪਵਾਦ ਹਨ, ਨਿਯਮ ਨਹੀਂ।",
        'ਇਹ ਥਾਂ-ਸੰਬੰਧੀ ਫਾਲਤੂਪਣ ਹੈ, ਇੱਕ ਤਸਵੀਰ ਦੇ ਅੰਦਰ ਦੀ ਸਮਾਨਤਾ।',
        'ਅੰਕੜਾ-ਸੰਬੰਧੀ ਫਾਲਤੂਪਣ ਵੀ ਹੈ: ਕੁਝ ਮੁੱਲ ਅਤੇ ਨਮੂਨੇ ਹੋਰਾਂ ਨਾਲੋਂ ਕਿਤੇ ਵੱਧ ਵਾਰ ਆਉਂਦੇ ਹਨ, ਇਸ ਲਈ ਉਹ ਛੋਟੇ ਕੋਡ ਜਿੱਤਦੇ ਹਨ, ਜਦੋਂ ਕਿ ਦੁਰਲੱਭ ਪੂਰੀ ਕੀਮਤ ਅਦਾ ਕਰਦੇ ਹਨ।',
        "ਨੁਕਸਾਨ-ਰਹਿਤ ਸੰਕੁਚਨ ਪੂਰੀ ਤਰ੍ਹਾਂ ਉਨ੍ਹਾਂ ਦੋ ਕਿਸਮਾਂ ਦੇ ਫਜ਼ੂਲ 'ਤੇ ਜਿਉਂਦਾ ਹੈ।",
        'ਨੁਕਸਾਨ-ਸਹਿਤ ਸੰਕੁਚਨ ਇੱਕ ਤੀਜਾ ਲੀਵਰ ਜੋੜਦਾ ਹੈ: ਧਾਰਨਾ।',
        'ਇਹ ਰੰਗ ਦੇ ਬਾਰੀਕ ਵੇਰਵੇ ਨਾਲੋਂ ਚਮਕ ਪ੍ਰਤੀ ਕਿਤੇ ਵੱਧ ਸੰਵੇਦਨਸ਼ੀਲ ਹੈ, ਅਤੇ ਬਾਰੀਕ ਬਣਤਰ ਨਾਲੋਂ ਵੱਡੀਆਂ ਆਕ੍ਰਿਤੀਆਂ ਪ੍ਰਤੀ।',
        'ਇਸ ਲਈ ਇੱਕ ਨੁਕਸਾਨ-ਸਹਿਤ ਕੋਡਰ ਆਪਣੇ ਬਿੱਟ ਉੱਥੇ ਖਰਚਦਾ ਹੈ ਜਿੱਥੇ ਅੱਖ ਸਖ਼ਤ ਹੈ, ਅਤੇ ਉੱਥੇ ਬਚਾਉਂਦਾ ਹੈ ਜਿੱਥੇ ਅੱਖ ਮਾਫ਼ ਕਰਦੀ ਹੈ।',
        'ਸੰਕੁਚਨ ਜਾਦੂ ਨਹੀਂ ਹੈ: ਇਸ ਦਾ ਧਿਆਨ ਨਾਲ ਹਿਸਾਬ ਹੈ ਕਿ ਇੱਕ ਤਸਵੀਰ ਕੀ ਦੁਹਰਾਉਂਦੀ ਹੈ, ਅਤੇ ਦਰਸ਼ਕ ਕੀ ਗੁਆਏਗਾ।',
    ],
    [
        'ਵੱਖ-ਵੱਖ ਕੋਡੈਕ ਵੇਰਵੇ ਵਿੱਚ ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ, ਪਰ ਜ਼ਿਆਦਾਤਰ ਨੁਕਸਾਨ-ਸਹਿਤ ਤਸਵੀਰ ਕੋਡੈਕ ਇੱਕ ਸਾਂਝੀ ਵਿਧੀ ਦੀ ਪਾਲਣਾ ਕਰਦੇ ਹਨ, ਚਾਰ ਕਦਮਾਂ ਵਿੱਚ।',
        "ਪਹਿਲਾ, ਤਸਵੀਰ ਨੂੰ ਛੋਟੇ ਬਲਾਕਾਂ ਵਿੱਚ ਵੰਡੋ ਅਤੇ ਇੱਕ ਸਮੇਂ ਇੱਕ ਬਲਾਕ 'ਤੇ ਕੰਮ ਕਰੋ, ਕਿਉਂਕਿ ਸਮਾਨਤਾ ਨੇੜਿਓਂ ਸਭ ਤੋਂ ਮਜ਼ਬੂਤ ਹੁੰਦੀ ਹੈ।",
        'ਦੂਜਾ, ਹਰ ਬਲਾਕ ਨੂੰ ਬਦਲੋ: ਉਸ ਦੇ ਪਿਕਸਲਾਂ ਨੂੰ ਗੁਣਾਂਕਾਂ ਵਜੋਂ ਮੁੜ ਲਿਖੋ, ਜਿਨ੍ਹਾਂ ਵਿੱਚੋਂ ਜ਼ਿਆਦਾਤਰ ਵੱਡੀ, ਮੁਲਾਇਮ ਤਬਦੀਲੀ ਬਿਆਨ ਕਰਦੇ ਹਨ, ਕੁਝ ਬਾਰੀਕ ਵੇਰਵਾ ਬਿਆਨ ਕਰਦੇ ਹਨ।',
        'ਇੱਕ ਚੰਗਾ ਰੂਪਾਂਤਰ ਇੱਕ ਆਮ ਬਲਾਕ ਦੀ ਊਰਜਾ ਨੂੰ ਕੁਝ ਵੱਡੇ ਗੁਣਾਂਕਾਂ ਵਿੱਚ ਸਮੇਟਦਾ ਹੈ।',
        'ਤੀਜਾ, ਮਾਤਰਾ ਕਰੋ: ਉਨ੍ਹਾਂ ਗੁਣਾਂਕਾਂ ਨੂੰ ਚੁਣੇ ਹੋਏ ਕਦਮ-ਆਕਾਰਾਂ ਨਾਲ ਭਾਗ ਕਰੋ ਅਤੇ ਗੋਲ ਕਰੋ।',
        "ਇਹ ਨੁਕਸਾਨ ਵਾਲਾ ਕਦਮ ਹੈ, ਉਹ ਇੱਕ ਥਾਂ ਜਿੱਥੇ ਜਾਣਕਾਰੀ ਜਾਣਬੁੱਝ ਕੇ ਸੁੱਟੀ ਜਾਂਦੀ ਹੈ, ਬਾਰੀਕ ਵੇਰਵੇ ਲਈ ਮੋਟੇ ਤੌਰ 'ਤੇ, ਵੱਡੀਆਂ ਆਕ੍ਰਿਤੀਆਂ ਲਈ ਨਰਮੀ ਨਾਲ।",
        'ਚੌਥਾ, ਜੋ ਬਚਦਾ ਹੈ ਉਸ ਨੂੰ ਐਨਟ੍ਰੋਪੀ-ਕੋਡ ਕਰੋ: ਆਮ ਮੁੱਲਾਂ ਨੂੰ ਛੋਟੇ ਕੋਡਾਂ ਵਿੱਚ ਅਤੇ ਦੁਰਲੱਭ ਨੂੰ ਲੰਬੇ ਕੋਡਾਂ ਵਿੱਚ, ਕੁਝ ਵੀ ਨਾ ਗੁਆਉਂਦੇ ਹੋਏ।',
        'ਉਸ ਵਿਧੀ ਨੂੰ ਯਾਦ ਰੱਖੋ।',
        'ਅਸੀਂ ਇਸ ਨੂੰ ਪਹਿਲਾਂ ਸਥਿਰ ਤਸਵੀਰਾਂ ਵਿੱਚ ਮਿਲਾਂਗੇ, ਫਿਰ ਉਨ੍ਹਾਂ ਸੰਕੁਚਿਤ ਬਣਤਰਾਂ ਵਿੱਚ ਜਿਨ੍ਹਾਂ ਨੂੰ ਇੱਕ GPU ਸਿੱਧਾ ਨਮੂਨਾ ਲੈਂਦਾ ਹੈ, ਅਤੇ ਫਿਰ ਵੀਡੀਓ ਵਿੱਚ, ਜਿੱਥੇ ਉਹੀ ਵਿਚਾਰ ਸਮੇਂ ਦੀ ਵਰਤੋਂ ਕਰਨਾ ਸਿੱਖਦੇ ਹਨ।',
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
        with open(os.path.join(SUBS, f"image-codec-fundamentals.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "image-codec-fundamentals.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'What a Codec Is',
              2: 'Lossy and Lossless',
              3: 'Why Compression Works at All',
              4: 'The Shared Recipe'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Image Codec Fundamentals? ({NAMES[lang]})",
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
