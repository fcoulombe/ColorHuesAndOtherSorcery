"""Subtitles for the BC7 episode — What is BC7?

Created Dec 21, 2026, with the episode (Ep48 of the 108-episode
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

Outputs: subtitles/bc7.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/bc7.en.studio.srt (English, pre-shifted by the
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
        "BC7 est ce qui se produit lorsque le bloc fixe cesse de s'excuser.",
        "Il est arrivé avec DirectX 11 en 2009 — OpenGL et Vulkan le connaissent sous le nom de BPTC — et il consacre cent vingt-huit bits à une tuile de quatre par quatre : huit bits par texel.",
        "C'est le double du débit de B C one, et seulement quatre fois plus petit que la texture non compressée de trente-deux bits.",
        "Personne ne dépense autant par hasard.",
        "Les formats plus anciens cherchaient la texture la plus petite ; BC7 cherche la reconstruction la plus propre, à un débit qu'un ordinateur de bureau peut se permettre.",
        "Microsoft le présente comme une compression de haute qualité pour les données RGB et RGBA, et la spécification est stricte : le matériel doit être précis au bit près, en restituant exactement les couleurs que le document décrit, sur chaque puce.",
        "Ce que ces bits achètent, c'est le choix : le bloc n'est pas un seul schéma, mais une petite boîte à outils, et le premier outil est le mode."
    ],
    [
        "Chaque bloc commence par déclarer son mode — il y en a huit, écrits dans les premiers bits du bloc — et le mode est un budget.",
        "Il décide comment les bits sont répartis entre les extrémités, les indices et tout le reste, et différents blocs peuvent choisir différemment.",
        "Les extrémités viennent en premier, et elles sont stockées avec une précision que les formats plus anciens n'ont jamais eue : quatre à sept bits par canal, mode par mode, certains modes ajoutant un bit supplémentaire partagé qui relève d'un coup chaque composante d'une extrémité.",
        "Ensuite, chaque texel porte un indice, large de deux, trois ou quatre bits, qui choisit parmi quatre, huit ou seize étapes le long de la ligne entre ses extrémités.",
        "Des indices plus larges dessinent un dégradé plus lisse ; des indices plus étroits laissent plus de bits pour les extrémités.",
        "Un ciel doux veut de nombreuses étapes entre deux couleurs ; un visage veut que les couleurs elles-mêmes soient précises.",
        "Le format refuse donc de choisir une seule fois : huit budgets, bloc par bloc, adaptés à l'image, seize texels à la fois.",
        "Mais une ligne, aussi bien financée soit-elle, ne décrit qu'un seul dégradé — et les blocs réels contiennent des contours."
    ],
    [
        "BC7 permet donc à un bloc de se diviser.",
        "Dans les modes partitionnés, les seize texels sont divisés en deux ou trois sous-ensembles — trois au maximum — et chaque sous-ensemble reçoit ses propres extrémités et sa propre ligne de couleurs.",
        "Un bloc qui contient à la fois un toit sombre et un mur clair ne les moyenne plus en un seul dégradé boueux ; chaque côté est reconstruit à partir de ses propres extrémités.",
        "La division n'est pas dessinée librement.",
        "L'encodeur choisit parmi des tables fixes de formes de partition — seize motifs dans un mode, soixante-quatre dans la plupart des autres — si bien que le bloc ne stocke que le motif choisi, et non le motif lui-même.",
        "Les partitions coûtent des bits : plus de sous-ensembles signifient plus d'extrémités à décrire, et moins de bits restants pour les indices.",
        "Les modes en débattent de trois façons : trois sous-ensembles avec des extrémités modestes, deux avec des extrémités plus riches, une paire avec les indices les plus larges.",
        "Il reste le canal que les formats plus anciens traitaient le plus mal — alpha."
    ],
    [
        "Alpha reçoit trois traitements, et le mode choisit parmi eux.",
        "Certains blocs ne dépensent rien pour lui : alpha se décode comme entièrement opaque, et chaque bit va à la couleur.",
        "Certains interpolent alpha avec la couleur, à partir des mêmes extrémités, lorsque la transparence suit l'image.",
        "Et certains encodent alpha séparément, comme son propre canal scalaire avec ses propres extrémités et ses propres indices — avec deux bits de rotation qui échangent le canal qui joue ce rôle séparé.",
        "Ensemble, ils forment la norme de qualité de bureau pour les textures de couleur : à huit bits par texel, un encodeur arrive assez près de l'original pour que les cartes d'albedo des moteurs l'adoptent par défaut.",
        "Il a un frère.",
        "BC6H, issu de l'histoire des données de couleur HDR, est la famille BPTC tournée vers la lumière elle-même, avec des extrémités en demi-flottants au lieu d'une virgule fixe.",
        "BC7 est le pendant pour l'image finie — la couleur telle que l'œil la verra.",
        "Tout ce qui précède a compressé une image fixe.",
        "La vidéo a une dimension de plus à compresser — et c'est là qu'interviennent les codecs vidéo."
    ]
]


ES = [
    [
        "BC7 es lo que ocurre cuando el bloque fijo deja de disculparse.",
        "Llegó con DirectX 11 en 2009 — OpenGL y Vulkan lo conocen como BPTC — y gasta ciento veintiocho bits en una tesela de cuatro por cuatro: ocho bits por texel.",
        "Eso es el doble de la tasa de B C one, y solo cuatro veces menor que la textura sin comprimir de treinta y dos bits.",
        "Nadie gasta tanto por accidente.",
        "Los formatos más antiguos perseguían la textura más pequeña; BC7 persigue la reconstrucción más limpia, a una tasa que un equipo de escritorio puede permitirse.",
        "Microsoft lo llama compresión de alta calidad para datos RGB y RGBA, y la especificación es estricta: el hardware debe ser preciso bit a bit, devolviendo exactamente los colores que describe el documento, en cada chip.",
        "Lo que esos bits compran es elección: el bloque no es un único esquema, sino una pequeña caja de herramientas, y la primera herramienta es el modo."
    ],
    [
        "Cada bloque comienza declarando su modo — hay ocho, escritos en los primeros bits del bloque — y el modo es un presupuesto.",
        "Decide cómo se dividen los bits entre los extremos, los índices y todo lo demás, y diferentes bloques pueden elegir de forma diferente.",
        "Los extremos vienen primero, y se almacenan con una precisión que los formatos más antiguos nunca tuvieron: de cuatro a siete bits por canal, modo por modo, con algunos modos que añaden un bit extra compartido que eleva cada componente de un extremo a la vez.",
        "Luego, cada texel lleva un índice, de dos, tres o cuatro bits de ancho, que elige entre cuatro, ocho o dieciséis pasos a lo largo de la línea entre sus extremos.",
        "Los índices más anchos dibujan un degradado más suave; los más estrechos dejan más bits para los extremos.",
        "Un cielo suave quiere muchos pasos entre dos colores; un rostro quiere que los propios colores sean precisos.",
        "Así que el formato se niega a elegir una sola vez: ocho presupuestos, bloque por bloque, ajustados a la imagen, dieciséis texels a la vez.",
        "Pero una línea, por bien financiada que esté, describe un solo degradado — y los bloques reales contienen bordes."
    ],
    [
        "Así que BC7 permite que un bloque se divida.",
        "En los modos con particiones, los dieciséis texels se dividen en dos o tres subconjuntos — tres como máximo — y cada subconjunto obtiene sus propios extremos y su propia línea de colores.",
        "Un bloque que contiene tanto un tejado oscuro como una pared brillante ya no los promedia en un solo degradado turbio; cada lado se reconstruye a partir de sus propios extremos.",
        "La división no se dibuja libremente.",
        "El codificador elige entre tablas fijas de formas de partición — dieciséis patrones en un modo, sesenta y cuatro en la mayoría de los demás — por lo que el bloque solo almacena qué patrón, no el patrón en sí.",
        "Las particiones cuestan bits: más subconjuntos significan más extremos que describir, y menos bits restantes para los índices.",
        "Los modos lo discuten de tres maneras: tres subconjuntos con extremos modestos, dos con extremos más ricos, un par con los índices más anchos.",
        "Lo que queda es el canal que los formatos más antiguos manejaron peor — alpha."
    ],
    [
        "Alpha recibe tres tratamientos, y el modo elige entre ellos.",
        "Algunos bloques no gastan nada en él: alpha se decodifica como totalmente opaco, y cada bit va al color.",
        "Algunos interpolan alpha junto con el color, desde los mismos extremos, cuando la transparencia sigue a la imagen.",
        "Y algunos codifican alpha por separado, como su propio canal escalar con sus propios extremos e índices — con dos bits de rotación que intercambian qué canal desempeña ese papel.",
        "Juntos, forman el estándar de calidad de escritorio para texturas de color: a ocho bits por texel, un codificador se acerca lo suficiente al original como para que los mapas de albedo de los motores lo usen por defecto.",
        "Tiene un hermano.",
        "BC6H, de la historia de los datos de color HDR, es la familia BPTC orientada hacia la propia luz, con sus extremos como flotantes de media precisión en lugar de punto fijo.",
        "BC7 es la contraparte para la imagen terminada — el color tal como lo verá el ojo.",
        "Todo lo visto hasta ahora ha comprimido una imagen fija.",
        "El vídeo tiene una dimensión más que comprimir — y ahí es donde entran los códecs de vídeo."
    ]
]


IT = [
    [
        "BC7 è ciò che accade quando il blocco fisso smette di scusarsi.",
        "È arrivato con DirectX 11 nel 2009 — OpenGL e Vulkan lo conoscono come BPTC — e spende centoventotto bit su una tessera quattro per quattro: otto bit per texel.",
        "È il doppio della velocità di B C one, e solo quattro volte più piccolo della texture non compressa a trentadue bit.",
        "Nessuno spende così tanto per caso.",
        "I formati più vecchi inseguivano la texture più piccola; BC7 insegue la ricostruzione più pulita, a una velocità che un computer desktop può permettersi.",
        "Microsoft lo chiama compressione di alta qualità per i dati RGB e RGBA, e la specifica è rigorosa: l'hardware deve essere preciso al bit, restituendo esattamente i colori descritti dal documento, su ogni chip.",
        "Ciò che quei bit acquistano è la scelta: il blocco non è un unico schema, ma una piccola cassetta degli attrezzi, e il primo strumento è la modalità."
    ],
    [
        "Ogni blocco si apre dichiarando la sua modalità — ce ne sono otto, scritte nei primi bit del blocco — e la modalità è un budget.",
        "Decide come i bit vengono divisi tra gli estremi, gli indici e tutto il resto, e blocchi diversi possono scegliere in modo diverso.",
        "Gli estremi vengono per primi, e sono memorizzati con una precisione che i formati più vecchi non hanno mai avuto: da quattro a sette bit per canale, modalità per modalità, con alcune modalità che aggiungono un bit extra condiviso che solleva ogni componente di un estremo in una sola volta.",
        "Poi ogni texel porta un indice, largo due, tre o quattro bit, che sceglie tra quattro, otto o sedici passaggi lungo la linea tra i suoi estremi.",
        "Indici più larghi disegnano un gradiente più uniforme; quelli più stretti lasciano più bit per gli estremi.",
        "Un cielo morbido vuole molti passaggi tra due colori; un volto vuole che i colori stessi siano precisi.",
        "Quindi il formato si rifiuta di scegliere una volta sola: otto budget, blocco per blocco, adeguati all'immagine, sedici texel alla volta.",
        "Ma una linea, per quanto ben finanziata, descrive un solo gradiente — e i blocchi reali contengono bordi."
    ],
    [
        "Quindi BC7 permette a un blocco di dividersi.",
        "Nelle modalità partizionate, i sedici texel sono divisi in due o tre sottoinsiemi — al massimo tre — e ogni sottoinsieme riceve i suoi estremi e la sua linea di colori.",
        "Un blocco che contiene sia un tetto scuro sia un muro luminoso non li media più in un unico gradiente fangoso; ogni lato del bordo viene ricostruito a partire dai suoi estremi.",
        "La divisione non viene disegnata liberamente.",
        "Il codificatore sceglie da tabelle fisse di forme di partizione — sedici modelli in una modalità, sessantaquattro nella maggior parte delle altre — quindi il blocco memorizza solo quale modello, non il modello stesso.",
        "Le partizioni costano bit: più sottoinsiemi significano più estremi da descrivere, e meno bit rimasti per gli indici.",
        "Le modalità ne dibattono in tre modi: tre sottoinsiemi con estremi modesti, due con estremi più ricchi, una coppia con gli indici più larghi.",
        "Ciò che resta è il canale che i formati più vecchi gestivano peggio — alpha."
    ],
    [
        "Alpha riceve tre trattamenti, e la modalità sceglie tra loro.",
        "Alcuni blocchi non spendono nulla per esso: alpha viene decodificato come completamente opaco, e ogni bit va al colore.",
        "Alcuni interpolano alpha insieme al colore, dagli stessi estremi, quando la trasparenza segue l'immagine.",
        "E alcuni codificano alpha separatamente, come il suo canale scalare con i suoi estremi e indici — con due bit di rotazione che scambiano quale canale svolge quel ruolo.",
        "Insieme, formano lo standard di qualità desktop per le texture a colori: a otto bit per texel, un codificatore si avvicina abbastanza all'originale che le mappe di albedo nei motori lo adottano per impostazione predefinita.",
        "Ha un fratello.",
        "BC6H, dalla storia dei dati di colore HDR, è la famiglia BPTC rivolta alla luce stessa, con i suoi estremi in virgola mobile a mezza precisione invece che in virgola fissa.",
        "BC7 è la controparte per l'immagine finita — il colore come lo vedrà l'occhio.",
        "Tutto finora ha compresso un'immagine fissa.",
        "Il video ha un'altra dimensione da comprimere — ed è qui che entrano in gioco i codec video."
    ]
]


PT_BR = [
    [
        "BC7 é o que acontece quando o bloco fixo para de se desculpar.",
        "Ele chegou com o DirectX 11 em 2009 — OpenGL e Vulkan o conhecem como BPTC — e gasta cento e vinte e oito bits em um bloco de quatro por quatro: oito bits por texel.",
        "Isso é o dobro da taxa de B C one, e apenas quatro vezes menor do que a textura não comprimida de trinta e dois bits.",
        "Ninguém gasta tanto por acaso.",
        "Os formatos mais antigos buscavam a menor textura; BC7 busca a reconstrução mais limpa, a uma taxa que um computador desktop pode pagar.",
        "A Microsoft chama isso de compressão de alta qualidade para dados RGB e RGBA, e a especificação é rigorosa: o hardware deve ser preciso bit a bit, retornando exatamente as cores que o documento descreve, em cada chip.",
        "O que esses bits compram é escolha: o bloco não é um único esquema, mas uma pequena caixa de ferramentas, e a primeira ferramenta é o modo."
    ],
    [
        "Cada bloco começa declarando seu modo — são oito deles, escritos nos primeiros bits do bloco — e o modo é um orçamento.",
        "Ele decide como os bits são divididos entre as extremidades, os índices e todo o resto, e blocos diferentes podem escolher de forma diferente.",
        "As extremidades vêm primeiro, e são armazenadas com uma precisão que os formatos mais antigos nunca tiveram: de quatro a sete bits por canal, modo a modo, com alguns modos adicionando um bit extra compartilhado que eleva cada componente de uma extremidade de uma só vez.",
        "Então, cada texel carrega um índice, com dois, três ou quatro bits de largura, escolhendo entre quatro, oito ou dezesseis etapas ao longo da linha entre suas extremidades.",
        "Índices mais largos desenham um gradiente mais suave; os mais estreitos deixam mais bits para as extremidades.",
        "Um céu suave quer muitas etapas entre duas cores; um rosto quer que as próprias cores sejam precisas.",
        "Então o formato se recusa a escolher uma única vez: oito orçamentos, bloco a bloco, ajustados à imagem, dezesseis texels por vez.",
        "Mas uma linha, por mais bem financiada que seja, descreve apenas um gradiente — e blocos reais contêm bordas."
    ],
    [
        "Então BC7 permite que um bloco se divida.",
        "Nos modos particionados, os dezesseis texels são divididos em dois ou três subconjuntos — no máximo três — e cada subconjunto recebe suas próprias extremidades e sua própria linha de cores.",
        "Um bloco que contém tanto um telhado escuro quanto uma parede clara não os mistura mais em um único gradiente lamacento; cada lado da borda é reconstruído a partir de suas próprias extremidades.",
        "A divisão não é desenhada livremente.",
        "O codificador escolhe a partir de tabelas fixas de formas de partição — dezesseis padrões em um modo, sessenta e quatro na maioria dos outros — formas que o hardware já conhece, então o bloco armazena apenas qual padrão, não o padrão em si.",
        "Partições custam bits: mais subconjuntos significam mais extremidades para descrever, e menos bits restantes para os índices.",
        "Os modos discutem isso de três maneiras: três subconjuntos com extremidades modestas, dois com extremidades mais ricas, um par com os índices mais largos.",
        "O que resta é o canal que os formatos mais antigos tratavam pior — alpha."
    ],
    [
        "Alpha recebe três tratamentos, e o modo escolhe entre eles.",
        "Alguns blocos não gastam nada com ele: alpha é decodificado como totalmente opaco, e cada bit vai para a cor.",
        "Alguns interpolam alpha junto com a cor, a partir das mesmas extremidades, quando a transparência acompanha a imagem.",
        "E alguns codificam alpha separadamente, como seu próprio canal escalar com suas próprias extremidades e índices — com dois bits de rotação que trocam qual canal desempenha esse papel.",
        "Juntos, eles formam o padrão de qualidade de desktop para texturas de cor: a oito bits por texel, um codificador chega perto o suficiente do original para que os mapas de albedo dos motores o adotem por padrão.",
        "Ele tem um irmão.",
        "BC6H, da história dos dados de cor HDR, é a família BPTC voltada para a própria luz, com suas extremidades como valores de meia precisão em ponto flutuante em vez de ponto fixo.",
        "BC7 é a contraparte para a imagem finalizada — a cor como o olho a verá.",
        "Tudo até agora comprimiu uma imagem estática.",
        "O vídeo tem mais uma dimensão para comprimir — e é aí que entram os codecs de vídeo."
    ]
]


PT_PT = [
    [
        "BC7 é o que acontece quando o bloco fixo deixa de pedir desculpa.",
        "Chegou com o DirectX 11 em 2009 — o OpenGL e o Vulkan conhecem-no como BPTC — e gasta cento e vinte e oito bits num bloco de quatro por quatro: oito bits por texel.",
        "Isso é o dobro da taxa de B C one, e apenas quatro vezes mais pequeno do que a textura não comprimida de trinta e dois bits.",
        "Ninguém gasta tanto por acaso.",
        "Os formatos mais antigos procuravam a textura mais pequena; o BC7 procura a reconstrução mais limpa, a uma taxa que um computador desktop pode suportar.",
        "A Microsoft chama-lhe compressão de alta qualidade para dados RGB e RGBA, e a especificação é rigorosa: o hardware tem de ser preciso ao bit, devolvendo exatamente as cores que o documento descreve, em cada chip.",
        "O que esses bits compram é escolha: o bloco não é um único esquema, mas uma pequena caixa de ferramentas, e a primeira ferramenta é o modo."
    ],
    [
        "Cada bloco abre ao declarar o seu modo — são oito, escritos nos primeiros bits do bloco — e o modo é um orçamento.",
        "Decide como os bits são divididos entre as extremidades, os índices e tudo o resto, e blocos diferentes na mesma textura podem escolher de forma diferente.",
        "As extremidades vêm primeiro, e são armazenadas com uma precisão que os formatos mais antigos nunca tiveram: de quatro a sete bits por canal, modo a modo, com alguns modos a acrescentarem um bit extra partilhado que eleva cada componente de uma extremidade de uma só vez.",
        "Depois, cada texel transporta um índice, com dois, três ou quatro bits de largura, a escolher entre quatro, oito ou dezasseis passos ao longo da linha entre as suas extremidades.",
        "Índices mais largos desenham um gradiente mais suave; os mais estreitos deixam mais bits para as extremidades.",
        "Um céu suave quer muitos passos entre duas cores; um rosto quer que as próprias cores sejam precisas.",
        "Por isso, o formato recusa-se a escolher uma única vez: oito orçamentos, bloco a bloco, ajustados à imagem, dezasseis texels de cada vez.",
        "Mas uma linha, por mais bem financiada que esteja, descreve apenas um gradiente — e os blocos reais contêm arestas."
    ],
    [
        "Por isso, o BC7 permite que um bloco se divida.",
        "Nos modos particionados, os dezasseis texels são divididos em dois ou três subconjuntos — no máximo três — e cada subconjunto recebe as suas próprias extremidades e a sua própria linha de cores.",
        "Um bloco que contém tanto um telhado escuro como uma parede clara já não os mistura num único gradiente lamacento; cada lado da aresta é reconstruído a partir de extremidades que lhe pertencem.",
        "A divisão não é desenhada livremente.",
        "O codificador escolhe a partir de tabelas fixas de formas de partição — dezasseis padrões num modo, sessenta e quatro na maioria dos outros — formas que o hardware já conhece, pelo que o bloco armazena apenas qual o padrão, e não o padrão em si.",
        "As partições custam bits: mais subconjuntos significam mais extremidades para descrever, e menos bits restantes para os índices.",
        "Os modos discutem-no de três maneiras: três subconjuntos com extremidades modestas, dois com extremidades mais ricas, um par com os índices mais largos.",
        "O que resta é o canal que os formatos mais antigos tratavam pior — alpha."
    ],
    [
        "Alpha recebe três tratamentos, e o modo escolhe entre eles.",
        "Alguns blocos não gastam nada com ele: alpha é descodificado como totalmente opaco, e cada bit vai para a cor.",
        "Alguns interpolam alpha juntamente com a cor, a partir das mesmas extremidades, quando a transparência acompanha a imagem.",
        "E alguns codificam alpha separadamente, como o seu próprio canal escalar com as suas próprias extremidades e índices — com dois bits de rotação que trocam qual o canal que desempenha esse papel.",
        "Juntos, formam o padrão de qualidade desktop para texturas de cor: a oito bits por texel, um codificador fica suficientemente perto do original para que os mapas de albedo nos motores sejam armazenados desta forma por predefinição.",
        "Tem um irmão.",
        "BC6H, da história dos dados de cor HDR, é a família BPTC virada para a própria luz, com as suas extremidades em vírgula flutuante de meia precisão em vez de vírgula fixa.",
        "BC7 é a contraparte para a imagem acabada — a cor tal como o olho a verá.",
        "Tudo até agora comprimiu uma imagem estática.",
        "O vídeo tem mais uma dimensão para comprimir — e é aí que entram os codecs de vídeo."
    ]
]


ZH = [
    [
        "当固定块不再道歉时，就有了 BC7。",
        "它随 DirectX 11 于 2009 年到来——OpenGL 和 Vulkan 将其称为 BPTC——它在一个四乘四的图块上花费一百二十八位：每个 texel 八位。",
        "这是 B C one 速率的两倍，且仅比未压缩的三十二位纹理小四倍。",
        "没有人会无缘无故花费这么多。",
        "较旧的格式追求最小的纹理；BC7 追求最干净的重建，其速率是台式机能够承受的。",
        "Microsoft 称其为针对 RGB 和 RGBA 数据的高质量压缩，规范严格：硬件必须做到位精确，在每一块芯片上都准确返回文档所描述的颜色。",
        "这些位买来的是选择：这个块不是一种方案，而是一个小工具箱，第一个工具就是模式。"
    ],
    [
        "每个块都以声明其模式开头——共有八种模式，写在块的最初几位中——而模式就是一份预算。",
        "它决定这些位如何在端点、索引和其余一切之间分配，不同的块可以做出不同的选择。",
        "端点排在第一位，它们以较旧格式从未有过的精度存储：每个通道四到七位，逐模式而定，某些模式还会添加一个共享的额外位，一次提升一个端点的每个分量。",
        "然后，每个 texel 携带一个索引，宽度为二、三或四位，在其端点之间的直线上从四、八或十六个步长中进行选择。",
        "更宽的索引绘制出更平滑的渐变；更窄的索引则为端点留出更多位。",
        "柔和的天空需要在两种颜色之间有许多步长；面孔需要颜色本身精确。",
        "因此，该格式拒绝只选择一次：八种预算，逐块提供，与画面相匹配，一次十六个 texel。",
        "但一条线，无论资金多么充足，只描述一种渐变——而真实的块包含边缘。"
    ],
    [
        "因此，BC7 让一个块可以拆分。",
        "在分区模式中，十六个 texel 被分成两个或三个子集——最多三个——每个子集都有自己的端点和自己的颜色线。",
        "一个同时包含深色屋顶和明亮墙壁的块，不再将它们平均成一种浑浊的渐变；边缘的每一侧都从自己的端点重建。",
        "这种拆分不是自由绘制的。",
        "编码器从固定的分区形状表中进行选择——一种模式中有十六种图案，大多数其他模式中有六十四种——这些形状是硬件已经知道的，因此块只存储选择了哪种图案，而不是图案本身。",
        "分区需要花费位：子集越多，需要描述的端点就越多，留给索引的位就越少。",
        "这些模式以三种方式争论它：三个子集配简单的端点，两个配更丰富的端点，一对配最宽的索引。",
        "剩下的就是较旧格式处理得最差的通道——alpha。"
    ],
    [
        "Alpha 有三种处理方式，模式在其中进行选择。",
        "有些块在它上面不花费任何位：alpha 解码为完全不透明，每一位都用于颜色。",
        "有些块将 alpha 与颜色一起插值，使用相同的端点，当透明度跟随画面时如此。",
        "还有一些块将 alpha 单独编码，作为它自己的标量通道，拥有自己的端点和索引——并带有两个旋转位，用于交换哪个通道扮演那个角色。",
        "它们共同造就了桌面颜色纹理的质量标准：以每个 texel 八位，编码器与原始图像足够接近，以至于引擎的 albedo 贴图默认采用它。",
        "它有一个同胞。",
        "BC6H 来自 HDR 颜色数据的故事，是 BPTC 家族转向光本身的版本，其端点是半浮点数而不是定点数。",
        "BC7 是成品画面的对应物——眼睛将看到的颜色。",
        "到目前为止，一切都在压缩一幅静态画面。",
        "视频还有一个维度可以压缩——而这正是视频编解码器发挥作用的地方。"
    ]
]


PA = [
    [
        "BC7 ਉਹ ਹੈ ਜੋ ਉਦੋਂ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਸਥਿਰ ਬਲਾਕ ਮੁਆਫ਼ੀ ਮੰਗਣਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ।",
        "ਇਹ 2009 ਵਿੱਚ DirectX 11 ਨਾਲ ਆਇਆ — OpenGL ਅਤੇ Vulkan ਇਸਨੂੰ BPTC ਵਜੋਂ ਜਾਣਦੇ ਹਨ — ਅਤੇ ਇਹ ਚਾਰ-ਬਾਈ-ਚਾਰ ਟਾਈਲ 'ਤੇ ਇੱਕ ਸੌ ਅਠਾਈ ਬਿੱਟ ਖਰਚ ਕਰਦਾ ਹੈ: ਅੱਠ ਬਿੱਟ ਪ੍ਰਤੀ texel।",
        "ਇਹ B C one ਦੀ ਦਰ ਤੋਂ ਦੁੱਗਣਾ ਹੈ, ਅਤੇ ਅਣਸੰਕੁਚਿਤ ਬੱਤੀ-ਬਿੱਟ ਟੈਕਸਚਰ ਤੋਂ ਸਿਰਫ਼ ਚਾਰ ਗੁਣਾ ਛੋਟਾ ਹੈ।",
        "ਕੋਈ ਵੀ ਏਨਾ ਖਰਚ ਸੰਜੋਗ ਨਾਲ ਨਹੀਂ ਕਰਦਾ।",
        "ਪੁਰਾਣੇ ਫਾਰਮੈਟ ਸਭ ਤੋਂ ਛੋਟੇ ਟੈਕਸਚਰ ਦੇ ਪਿੱਛੇ ਸਨ; BC7 ਸਭ ਤੋਂ ਸਾਫ਼ ਮੁੜ-ਨਿਰਮਾਣ ਦੇ ਪਿੱਛੇ ਹੈ, ਉਸ ਦਰ 'ਤੇ ਜੋ ਇੱਕ ਡੈਸਕਟਾਪ ਬਰਦਾਸ਼ਤ ਕਰ ਸਕਦਾ ਹੈ।",
        "Microsoft ਇਸਨੂੰ RGB ਅਤੇ RGBA ਡੇਟਾ ਲਈ ਉੱਚ-ਗੁਣਵੱਤਾ ਸੰਕੁਚਨ ਕਹਿੰਦਾ ਹੈ, ਅਤੇ ਨਿਰਧਾਰਨ ਸਖ਼ਤ ਹੈ: ਹਾਰਡਵੇਅਰ ਨੂੰ ਬਿੱਟ ਸਹੀ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਹਰ ਚਿੱਪ 'ਤੇ ਬਿਲਕੁਲ ਉਹੀ ਰੰਗ ਵਾਪਸ ਕਰਨੇ ਚਾਹੀਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਦਾ ਵਰਣਨ ਦਸਤਾਵੇਜ਼ ਕਰਦਾ ਹੈ।",
        "ਇਹ ਬਿੱਟ ਜੋ ਖਰੀਦਦੇ ਹਨ ਉਹ ਹੈ ਚੋਣ: ਬਲਾਕ ਇੱਕ ਸਕੀਮ ਨਹੀਂ, ਸਗੋਂ ਇੱਕ ਛੋਟਾ ਟੂਲਬਾਕਸ ਹੈ, ਅਤੇ ਪਹਿਲਾ ਸੰਦ ਮੋਡ ਹੈ।"
    ],
    [
        "ਹਰ ਬਲਾਕ ਆਪਣਾ ਮੋਡ ਘੋਸ਼ਿਤ ਕਰਕੇ ਖੁੱਲ੍ਹਦਾ ਹੈ — ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਅੱਠ ਹਨ, ਜੋ ਬਲਾਕ ਦੇ ਪਹਿਲੇ ਬਿੱਟਾਂ ਵਿੱਚ ਲਿਖੇ ਗਏ ਹਨ — ਅਤੇ ਮੋਡ ਇੱਕ ਬਜਟ ਹੈ।",
        "ਇਹ ਫੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ ਬਿੱਟ ਐਂਡਪੁਆਇੰਟਾਂ, ਸੂਚਕਾਂਕਾਂ ਅਤੇ ਬਾਕੀ ਸਭ ਕੁਝ ਵਿੱਚ ਕਿਵੇਂ ਵੰਡੇ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਵੱਖ-ਵੱਖ ਬਲਾਕ ਵੱਖ-ਵੱਖ ਚੋਣ ਕਰ ਸਕਦੇ ਹਨ।",
        "ਐਂਡਪੁਆਇੰਟ ਪਹਿਲਾਂ ਆਉਂਦੇ ਹਨ, ਅਤੇ ਉਹ ਉਸ ਸ਼ੁੱਧਤਾ ਨਾਲ ਸਟੋਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ ਜੋ ਪੁਰਾਣੇ ਫਾਰਮੈਟਾਂ ਕੋਲ ਕਦੇ ਨਹੀਂ ਸੀ: ਚਾਰ ਤੋਂ ਸੱਤ ਬਿੱਟ ਪ੍ਰਤੀ ਚੈਨਲ, ਮੋਡ ਦਰ ਮੋਡ, ਕੁਝ ਮੋਡ ਇੱਕ ਸਾਂਝਾ ਵਾਧੂ ਬਿੱਟ ਜੋੜਦੇ ਹਨ ਜੋ ਇੱਕ ਐਂਡਪੁਆਇੰਟ ਦੇ ਹਰ ਹਿੱਸੇ ਨੂੰ ਇੱਕੋ ਵਾਰ ਉੱਚਾ ਕਰਦਾ ਹੈ।",
        "ਫਿਰ ਹਰ texel ਇੱਕ ਸੂਚਕਾਂਕ ਰੱਖਦਾ ਹੈ, ਦੋ, ਤਿੰਨ ਜਾਂ ਚਾਰ ਬਿੱਟ ਚੌੜਾ, ਆਪਣੇ ਐਂਡਪੁਆਇੰਟਾਂ ਵਿਚਕਾਰ ਲਾਈਨ ਦੇ ਨਾਲ ਚਾਰ, ਅੱਠ ਜਾਂ ਸੋਲਾਂ ਕਦਮਾਂ ਵਿੱਚੋਂ ਚੁਣਦਾ ਹੈ।",
        "ਵਧੇਰੇ ਚੌੜੇ ਸੂਚਕਾਂਕ ਇੱਕ ਨਿਰਵਿਘਨ ਗਰੇਡੀਐਂਟ ਬਣਾਉਂਦੇ ਹਨ; ਸੰਕੁਚਿਤ ਸੂਚਕਾਂਕ ਐਂਡਪੁਆਇੰਟਾਂ ਲਈ ਵਧੇਰੇ ਬਿੱਟ ਛੱਡਦੇ ਹਨ।",
        "ਇੱਕ ਨਰਮ ਅਸਮਾਨ ਦੋ ਰੰਗਾਂ ਵਿਚਕਾਰ ਬਹੁਤ ਸਾਰੇ ਕਦਮ ਚਾਹੁੰਦਾ ਹੈ; ਇੱਕ ਚਿਹਰਾ ਚਾਹੁੰਦਾ ਹੈ ਕਿ ਰੰਗ ਖੁਦ ਸਹੀ ਹੋਣ।",
        "ਇਸ ਲਈ ਫਾਰਮੈਟ ਇੱਕ ਵਾਰ ਚੁਣਨ ਤੋਂ ਇਨਕਾਰ ਕਰਦਾ ਹੈ: ਅੱਠ ਬਜਟ, ਬਲਾਕ ਦਰ ਬਲਾਕ, ਤਸਵੀਰ ਨਾਲ ਮੇਲ ਖਾਂਦੇ, ਇੱਕ ਵਾਰ ਵਿੱਚ ਸੋਲਾਂ texels।",
        "ਪਰ ਇੱਕ ਲਾਈਨ, ਭਾਵੇਂ ਕਿੰਨੀ ਵੀ ਚੰਗੀ ਤਰ੍ਹਾਂ ਫੰਡ ਕੀਤੀ ਗਈ ਹੋਵੇ, ਸਿਰਫ਼ ਇੱਕ ਗਰੇਡੀਐਂਟ ਦਾ ਵਰਣਨ ਕਰਦੀ ਹੈ — ਅਤੇ ਅਸਲ ਬਲਾਕਾਂ ਵਿੱਚ ਕਿਨਾਰੇ ਹੁੰਦੇ ਹਨ।"
    ],
    [
        "ਇਸ ਲਈ BC7 ਇੱਕ ਬਲਾਕ ਨੂੰ ਵੰਡਣ ਦਿੰਦਾ ਹੈ।",
        "ਵੰਡੇ ਹੋਏ ਮੋਡਾਂ ਵਿੱਚ, ਸੋਲਾਂ texels ਨੂੰ ਦੋ ਜਾਂ ਤਿੰਨ ਉਪ-ਸਮੂਹਾਂ ਵਿੱਚ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ — ਵੱਧ ਤੋਂ ਵੱਧ ਤਿੰਨ — ਅਤੇ ਹਰ ਉਪ-ਸਮੂਹ ਨੂੰ ਆਪਣੇ ਐਂਡਪੁਆਇੰਟ ਅਤੇ ਆਪਣੀ ਰੰਗਾਂ ਦੀ ਲਾਈਨ ਮਿਲਦੀ ਹੈ।",
        "ਇੱਕ ਬਲਾਕ ਜਿਸ ਵਿੱਚ ਇੱਕ ਹਨੇਰੀ ਛੱਤ ਅਤੇ ਇੱਕ ਚਮਕਦਾਰ ਕੰਧ ਦੋਵੇਂ ਹਨ, ਹੁਣ ਉਨ੍ਹਾਂ ਨੂੰ ਇੱਕ ਮੈਲੇ ਗਰੇਡੀਐਂਟ ਵਿੱਚ ਔਸਤ ਨਹੀਂ ਕਰਦਾ; ਕਿਨਾਰੇ ਦੇ ਹਰ ਪਾਸੇ ਨੂੰ ਆਪਣੇ ਐਂਡਪੁਆਇੰਟਾਂ ਤੋਂ ਮੁੜ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ।",
        "ਵੰਡ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਨਹੀਂ ਬਣਾਈ ਗਈ।",
        "ਏਨਕੋਡਰ ਵੰਡ ਆਕਾਰਾਂ ਦੀਆਂ ਸਥਿਰ ਸਾਰਣੀਆਂ ਵਿੱਚੋਂ ਚੁਣਦਾ ਹੈ — ਇੱਕ ਮੋਡ ਵਿੱਚ ਸੋਲਾਂ ਪੈਟਰਨ, ਜ਼ਿਆਦਾਤਰ ਹੋਰਾਂ ਵਿੱਚ ਚੌਂਠ — ਉਹ ਆਕਾਰ ਜੋ ਹਾਰਡਵੇਅਰ ਪਹਿਲਾਂ ਹੀ ਜਾਣਦਾ ਹੈ, ਇਸ ਲਈ ਬਲਾਕ ਸਿਰਫ਼ ਇਹ ਸਟੋਰ ਕਰਦਾ ਹੈ ਕਿ ਕਿਹੜਾ ਪੈਟਰਨ ਹੈ, ਪੈਟਰਨ ਖੁਦ ਨਹੀਂ।",
        "ਵੰਡਾਂ ਲਈ ਬਿੱਟ ਖਰਚ ਹੁੰਦੇ ਹਨ: ਵਧੇਰੇ ਉਪ-ਸਮੂਹਾਂ ਦਾ ਮਤਲਬ ਹੈ ਵਰਣਨ ਕਰਨ ਲਈ ਵਧੇਰੇ ਐਂਡਪੁਆਇੰਟ, ਅਤੇ ਸੂਚਕਾਂਕਾਂ ਲਈ ਘੱਟ ਬਿੱਟ ਬਚੇ ਹਨ।",
        "ਮੋਡ ਇਸ ਬਾਰੇ ਤਿੰਨ ਤਰੀਕਿਆਂ ਨਾਲ ਬਹਿਸ ਕਰਦੇ ਹਨ: ਸਾਧਾਰਨ ਐਂਡਪੁਆਇੰਟਾਂ ਨਾਲ ਤਿੰਨ ਉਪ-ਸਮੂਹ, ਅਮੀਰ ਐਂਡਪੁਆਇੰਟਾਂ ਨਾਲ ਦੋ, ਸਭ ਤੋਂ ਚੌੜੇ ਸੂਚਕਾਂਕਾਂ ਨਾਲ ਇੱਕ ਜੋੜੀ।",
        "ਜੋ ਬਚਦਾ ਹੈ ਉਹ ਚੈਨਲ ਹੈ ਜਿਸਨੂੰ ਪੁਰਾਣੇ ਫਾਰਮੈਟਾਂ ਨੇ ਸਭ ਤੋਂ ਮਾੜਾ ਸੰਭਾਲਿਆ — alpha।"
    ],
    [
        "Alpha ਨੂੰ ਤਿੰਨ ਇਲਾਜ ਮਿਲਦੇ ਹਨ, ਅਤੇ ਮੋਡ ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਚੁਣਦਾ ਹੈ।",
        "ਕੁਝ ਬਲਾਕ ਇਸ 'ਤੇ ਕੁਝ ਵੀ ਖਰਚ ਨਹੀਂ ਕਰਦੇ: alpha ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਪਾਰਦਰਸ਼ੀ ਵਜੋਂ ਡੀਕੋਡ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਹਰ ਬਿੱਟ ਰੰਗ ਵੱਲ ਜਾਂਦਾ ਹੈ।",
        "ਕੁਝ alpha ਨੂੰ ਰੰਗ ਦੇ ਨਾਲ ਮਿਲਾਉਂਦੇ ਹਨ, ਉਹੀ ਐਂਡਪੁਆਇੰਟਾਂ ਤੋਂ, ਜਦੋਂ ਪਾਰਦਰਸ਼ਤਾ ਤਸਵੀਰ ਦਾ ਪਾਲਣ ਕਰਦੀ ਹੈ।",
        "ਅਤੇ ਕੁਝ alpha ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਏਨਕੋਡ ਕਰਦੇ ਹਨ, ਆਪਣੇ ਖੁਦ ਦੇ ਐਂਡਪੁਆਇੰਟਾਂ ਅਤੇ ਸੂਚਕਾਂਕਾਂ ਨਾਲ ਆਪਣੇ ਖੁਦ ਦੇ ਸਕੇਲਰ ਚੈਨਲ ਵਜੋਂ — ਦੋ ਰੋਟੇਸ਼ਨ ਬਿੱਟਾਂ ਨਾਲ ਜੋ ਬਦਲਦੇ ਹਨ ਕਿ ਕਿਹੜਾ ਚੈਨਲ ਉਹ ਭੂਮਿਕਾ ਨਿਭਾਉਂਦਾ ਹੈ।",
        "ਇਕੱਠੇ ਮਿਲ ਕੇ, ਉਹ ਰੰਗ ਟੈਕਸਚਰ ਲਈ ਡੈਸਕਟਾਪ ਗੁਣਵੱਤਾ ਮਿਆਰ ਬਣਾਉਂਦੇ ਹਨ: ਅੱਠ ਬਿੱਟ ਪ੍ਰਤੀ texel 'ਤੇ, ਇੱਕ ਏਨਕੋਡਰ ਅਸਲ ਦੇ ਏਨਾ ਨੇੜੇ ਪਹੁੰਚਦਾ ਹੈ ਕਿ ਇੰਜਣਾਂ ਦੇ albedo ਨਕਸ਼ੇ ਮੂਲ ਰੂਪ ਵਿੱਚ ਇਸਨੂੰ ਅਪਣਾਉਂਦੇ ਹਨ।",
        "ਇਸਦਾ ਇੱਕ ਭੈਣ-ਭਰਾ ਹੈ।",
        "BC6H, HDR ਰੰਗ ਡੇਟਾ ਦੀ ਕਹਾਣੀ ਤੋਂ, BPTC ਪਰਿਵਾਰ ਹੈ ਜੋ ਖੁਦ ਰੋਸ਼ਨੀ ਵੱਲ ਮੁੜਿਆ ਹੈ, ਇਸਦੇ ਐਂਡਪੁਆਇੰਟ ਸਥਿਰ ਬਿੰਦੂ ਦੀ ਬਜਾਏ ਅੱਧੇ ਫਲੋਟ ਹਨ।",
        "BC7 ਮੁਕੰਮਲ ਤਸਵੀਰ ਲਈ ਹਮਰੁਤਬਾ ਹੈ — ਰੰਗ ਜਿਵੇਂ ਅੱਖ ਇਸਨੂੰ ਦੇਖੇਗੀ।",
        "ਹੁਣ ਤੱਕ ਹਰ ਚੀਜ਼ ਨੇ ਇੱਕ ਸਥਿਰ ਤਸਵੀਰ ਨੂੰ ਸੰਕੁਚਿਤ ਕੀਤਾ ਹੈ।",
        "ਵੀਡੀਓ ਵਿੱਚ ਸੰਕੁਚਿਤ ਕਰਨ ਲਈ ਇੱਕ ਹੋਰ ਆਯਾਮ ਹੈ — ਅਤੇ ਇਹੀ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਵੀਡੀਓ ਕੋਡੇਕ ਆਉਂਦੇ ਹਨ।"
    ]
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
        with open(os.path.join(SUBS, f"bc7.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "bc7.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Expensive End',
              2: 'Eight Modes, Eight Budgets',
              3: 'Split the Block',
              4: 'Alpha, and the Family'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is BC7? ({NAMES[lang]})",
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
