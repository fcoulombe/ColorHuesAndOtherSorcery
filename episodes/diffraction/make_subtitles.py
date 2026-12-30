"""Subtitles for the Diffraction episode — What is Diffraction?

Created Dec 20, 2026, with the episode (Ep38 of the 101-episode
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

Outputs: subtitles/diffraction.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/diffraction.en.studio.srt (English, pre-shifted by the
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
        "Les deux derniers épisodes traitaient la lumière comme des rayons — des lignes nettes qui rebondissent et plient.",
        "Les rayons sont un outil de comptabilité, et c'est ici que la comptabilité échoue.",
        "La lumière est une onde, et une onde fait quelque chose qu'aucun rayon ne peut faire : elle s'étale.",
        "Faites passer une onde à travers une ouverture et elle s'évente de l'autre côté, comme si chaque point de l'ouverture était devenu une petite source à lui tout seul, rayonnant dans toutes les directions.",
        "Cet éventail, c'est la diffraction.",
        "Vous ne le remarquez jamais à l'échelle des portes et des fenêtres, parce que les ouvertures de la vie quotidienne font des millions de longueurs d'onde de large et que l'éventail est compressé en une lamelle bien en face.",
        "Mais réduisez l'ouverture vers la longueur d'onde de la lumière elle-même — quelques centaines de nanomètres — et l'étalement prend complètement le dessus : la lumière à travers un trou d'épingle ne fait pas un petit point brillant, elle fait une lueur large et structurée.",
        "La diffraction est la taxe que la nature ondulatoire de la lumière prélève sur toute tentative de la confiner.",
    ],
    [
        "À quoi ressemble l'étalement de près ?",
        "Envoyez de la lumière à travers une fente étroite et elle atterrit non comme une bande nette mais comme une bande centrale brillante flanquée de bandes plus faibles, s'estompant par paliers — les ondelettes venues de toute l'ouverture se renforçant dans certaines directions et s'annulant dans d'autres.",
        "Envoyez-la à travers un trou rond et le motif est la forme la plus importante de cette section : un disque central brillant entouré de cercles concentriques ténus.",
        "On l'appelle le motif d'Airy, pour l'astronome qui l'a le premier calculé en mille huit cent trente-cinq, et sa taille est fixée par une relation nette : l'angle jusqu'au premier anneau sombre vaut environ un virgule vingt-deux fois la longueur d'onde, divisée par le diamètre de l'ouverture.",
        "Plus grand trou, tache plus resserrée ; plus grande longueur d'onde, tache plus large — la lumière rouge s'étale plus que la bleue.",
        "Et le disque n'est pas un halo mineur : environ quatre-vingt-quatre pour cent de la lumière atterrit à l'intérieur.",
        "Focalisez un objectif parfait sur une seule étoile, et son portrait entier est ce disque et ses anneaux.",
        "Le disque n'est pas un défaut de l'objectif ; c'est à quoi ressemble un point de lumière, une fois que les ondes sont honnêtes.",
    ],
    [
        "Multipliez les ouvertures et l'étalement devient un instrument.",
        "Tracez sur une surface des milliers de rainures fines et régulièrement espacées — un réseau de diffraction — et chaque rainure diffracte, tandis qu'ensemble elles conspirent : leurs ondes se renforcent seulement à des angles précis, différents pour chaque longueur d'onde.",
        "De la lumière blanche entre ; des couleurs séparées sortent, étalées en éventail dans l'ordre, du rouge au violet — un spectre sans prisme et sans verre, trié par la pure géométrie.",
        "Vous en possédez plusieurs.",
        "La piste en spirale d'un disque compact est assez fine pour agir comme un réseau, et c'est pourquoi un disque lance des arcs-en-ciel sous une lampe : ses pistes de données trient la lumière.",
        "Les laboratoires prennent le même tour au sérieux : un spectrographe à réseau étale la lumière assez finement pour lire quels éléments brillent dans une étoile lointaine, à partir des lignes brillantes et sombres que l'éventail laisse exposées.",
        "La réfraction triait les couleurs comme effet secondaire, et les opticiens l'appelaient un défaut.",
        "La diffraction les trie exprès, précisément, et la mesure est bâtie dessus.",
    ],
    [
        "Deux points dont les disques se chevauchent trop fusionnent en une seule tache, et aucun réglage de mise au point ne peut les séparer.",
        "C'est la limite de diffraction — fixée par l'onde elle-même, pas par un mauvais verre ni une mauvaise mise au point.",
        "Ce que cela fait à l'ouverture d'une caméra, c'est l'histoire de la section Caméras — l'épisode sur le nombre F conclut ce marché en chiffres.",
        "Rien n'est flou ; c'est la lumière elle-même qui s'est étalée.",
        "La netteté a un plafond, et le plafond est une onde.",
    ],
]

ES = [
    [
        "Los dos últimos episodios trataron la luz como rayos: líneas ordenadas que rebotan y se doblan.",
        "Los rayos son una herramienta de contabilidad, y aquí es donde la contabilidad falla.",
        "La luz es una onda, y una onda hace algo que ningún rayo puede hacer: se extiende.",
        "Haz pasar una onda a través de una abertura y se abre en abanico al otro lado, como si cada punto de la abertura se hubiera convertido en una pequeña fuente propia, irradiando en todas direcciones.",
        "Ese abanico es la difracción.",
        "Nunca lo notas a la escala de puertas y ventanas, porque las aberturas de la vida diaria tienen millones de longitudes de onda de ancho y el abanico queda comprimido en una rendija justo al frente.",
        "Pero reduce la abertura hacia la longitud de onda de la propia luz —unos cientos de nanómetros— y la extensión se impone por completo: la luz a través de un agujerito no forma un pequeño punto brillante, forma un resplandor amplio y estructurado.",
        "La difracción es el impuesto que la naturaleza ondulatoria de la luz cobra por todo intento de confinarla.",
    ],
    [
        "¿Cómo se ve la extensión de cerca?",
        "Envía luz a través de una rendija estrecha y aterriza no como una franja limpia sino como una banda central brillante flanqueada por bandas más tenues, desvaneciéndose por escalones: las onditas de toda la abertura reforzándose en algunas direcciones y cancelándose en otras.",
        "Envíala a través de un agujero redondo y el patrón es la forma más importante de esta sección: un disco central brillante rodeado de círculos concéntricos tenues.",
        "Se llama patrón de Airy, por el astrónomo que lo calculó por primera vez en mil ochocientos treinta y cinco, y su tamaño lo fija una relación limpia: el ángulo hasta el primer anillo oscuro es aproximadamente uno coma veintidós veces la longitud de onda, dividida por el diámetro de la abertura.",
        "Agujero más grande, mancha más ceñida; longitud de onda más larga, mancha más ancha: la luz roja se extiende más que la azul.",
        "Y el disco no es un halo menor: alrededor del ochenta y cuatro por ciento de la luz aterriza dentro de él.",
        "Enfoca un objetivo perfecto sobre una sola estrella, y su retrato entero es este disco y sus anillos.",
        "El disco no es un defecto del objetivo; es el aspecto que tiene un punto de luz, una vez que las ondas son honestas.",
    ],
    [
        "Multiplica las aberturas y la extensión se convierte en un instrumento.",
        "Graba en una superficie miles de ranuras finas y uniformemente espaciadas —una red de difracción— y cada ranura difracta, mientras juntas conspiran: sus ondas se refuerzan solo en ángulos específicos, diferentes para cada longitud de onda.",
        "Entra luz blanca; salen colores separados, desplegados en orden, del rojo al violeta: un espectro sin prisma y sin vidrio, ordenado por pura geometría.",
        "Tú tienes varias.",
        "La pista en espiral de un disco compacto es lo bastante fina para actuar como una red, y por eso un disco lanza arcoíris bajo una lámpara: sus pistas de datos están ordenando la luz.",
        "Los laboratorios se toman el mismo truco en serio: un espectrógrafo de red extiende la luz lo bastante fino para leer qué elementos brillan en una estrella lejana, a partir de las líneas brillantes y oscuras que el abanico deja expuestas.",
        "La refracción ordenaba los colores como efecto secundario, y los fabricantes de objetivos lo llamaban un defecto.",
        "La difracción los ordena a propósito, con precisión, y la medición se construye sobre ello.",
    ],
    [
        "Dos puntos cuyos discos se solapan demasiado se fusionan en una sola mancha, y ningún ajuste de enfoque puede separarlos.",
        "Ese es el límite de difracción: lo fija la propia onda, no un mal cristal ni un mal enfoque.",
        "Lo que esto le hace a la abertura de una cámara es la historia de la sección Cámaras: el episodio del número F cierra ese trato en cifras.",
        "Nada está desenfocado; es la propia luz la que se ha extendido.",
        "La nitidez tiene un techo, y el techo es una onda.",
    ],
]

IT = [
    [
        "Gli ultimi due episodi trattavano la luce come raggi — linee ordinate che rimbalzano e si piegano.",
        "I raggi sono uno strumento di contabilità, ed è qui che la contabilità fallisce.",
        "La luce è un'onda, e un'onda fa qualcosa che nessun raggio può fare: si allarga.",
        "Fai passare un'onda attraverso un'apertura e si apre a ventaglio dall'altra parte, come se ogni punto dell'apertura fosse diventato una piccola sorgente a sé, che irradia in tutte le direzioni.",
        "Quel ventaglio è la diffrazione.",
        "Non lo noti mai alla scala di porte e finestre, perché le aperture della vita quotidiana sono larghe milioni di lunghezze d'onda e il ventaglio è compresso in una fessura dritta davanti.",
        "Ma restringi l'apertura verso la lunghezza d'onda della luce stessa — qualche centinaio di nanometri — e l'allargamento prende completamente il sopravvento: la luce attraverso un forellino non fa un piccolo punto luminoso, fa un bagliore ampio e strutturato.",
        "La diffrazione è la tassa che la natura ondulatoria della luce riscuote su ogni tentativo di confinarla.",
    ],
    [
        "Che aspetto ha l'allargamento da vicino?",
        "Manda luce attraverso una fessura stretta e atterra non come una striscia pulita ma come una banda centrale luminosa affiancata da bande più deboli, che svaniscono a gradini — le ondine da tutta l'apertura che si rinforzano in alcune direzioni e si cancellano in altre.",
        "Mandala attraverso un foro rotondo e il motivo è la forma più importante di questa sezione: un disco centrale luminoso circondato da cerchi concentrici deboli.",
        "Si chiama figura di Airy, per l'astronomo che per primo la calcolò nel milleottocentotrentacinque, e la sua dimensione è fissata da una relazione pulita: l'angolo fino al primo anello scuro è circa uno virgola ventidue volte la lunghezza d'onda, divisa per il diametro dell'apertura.",
        "Foro più grande, macchia più stretta; lunghezza d'onda più lunga, macchia più larga — la luce rossa si allarga più di quella blu.",
        "E il disco non è un alone da poco: circa l'ottantaquattro per cento della luce atterra al suo interno.",
        "Metti a fuoco un obiettivo perfetto su una singola stella, e il suo intero ritratto è questo disco e i suoi anelli.",
        "Il disco non è un difetto dell'obiettivo; è l'aspetto che ha un punto di luce, una volta che le onde sono oneste.",
    ],
    [
        "Moltiplica le aperture e l'allargamento diventa uno strumento.",
        "Incidi su una superficie migliaia di scanalature fini e uniformemente distanziate — un reticolo di diffrazione — e ogni scanalatura diffrange, mentre insieme cospirano: le loro onde si rinforzano solo ad angoli specifici, diversi per ogni lunghezza d'onda.",
        "Entra luce bianca; escono colori separati, a ventaglio in ordine, dal rosso al violetto — uno spettro senza prisma e senza vetro, ordinato da pura geometria.",
        "Ne possiedi diversi.",
        "La traccia a spirale di un compact disc è abbastanza fine da agire come un reticolo, ed è perché un disco lancia arcobaleni sotto una lampada: le sue tracce di dati stanno ordinando la luce.",
        "I laboratori prendono lo stesso trucco sul serio: uno spettrografo a reticolo allarga la luce abbastanza finemente da leggere quali elementi brillano in una stella lontana, dalle linee luminose e scure che il ventaglio lascia esposte.",
        "La rifrazione ordinava i colori come effetto collaterale, e i costruttori di obiettivi lo chiamavano un difetto.",
        "La diffrazione li ordina di proposito, precisamente, e la misurazione è costruita su di essa.",
    ],
    [
        "Due punti i cui dischi si sovrappongono troppo si fondono in un'unica macchia, e nessuna regolazione della messa a fuoco può separarli.",
        "Questo è il limite di diffrazione — fissato dall'onda stessa, non da un cattivo vetro né da una cattiva messa a fuoco.",
        "Ciò che questo fa all'apertura di una fotocamera è la storia della sezione Fotocamere — l'episodio sul numero F conclude quel patto in cifre.",
        "Niente è fuori fuoco; è la luce stessa che si è allargata.",
        "La nitidezza ha un soffitto, e il soffitto è un'onda.",
    ],
]

PT_BR = [
    [
        "Os dois últimos episódios trataram a luz como raios — linhas organizadas que ricocheteiam e se dobram.",
        "Os raios são um instrumento de contabilidade, e é aqui que a contabilidade falha.",
        "A luz é uma onda, e uma onda faz algo que nenhum raio pode fazer: ela se espalha.",
        "Passe uma onda por uma abertura e ela se abre em leque do outro lado, como se cada ponto da abertura tivesse se tornado uma pequena fonte própria, irradiando em todas as direções.",
        "Esse leque é a difração.",
        "Você nunca o nota na escala de portas e janelas, porque as aberturas da vida diária têm milhões de comprimentos de onda de largura e o leque é comprimido em uma frestinha bem à frente.",
        "Mas encolha a abertura em direção ao comprimento de onda da própria luz — algumas centenas de nanômetros — e o espalhamento assume o controle por completo: a luz por um furinho não faz um pequeno ponto brilhante, faz um brilho amplo e estruturado.",
        "A difração é o imposto que a natureza ondulatória da luz cobra de toda tentativa de confiná-la.",
    ],
    [
        "Como é o espalhamento de perto?",
        "Envie luz por uma fenda estreita e ela aterrissa não como uma faixa limpa, mas como uma faixa central brilhante ladeada por faixas mais fracas, desvanecendo em degraus — as ondinhas de toda a abertura se reforçando em algumas direções e se cancelando em outras.",
        "Envie-a por um buraco redondo e o padrão é o formato mais importante desta seção: um disco central brilhante cercado por círculos concêntricos fracos.",
        "Chama-se padrão de Airy, pelo astrônomo que o calculou pela primeira vez em mil oitocentos e trinta e cinco, e seu tamanho é fixado por uma relação limpa: o ângulo até o primeiro anel escuro é cerca de um vírgula vinte e dois vezes o comprimento de onda, dividido pelo diâmetro da abertura.",
        "Buraco maior, mancha mais apertada; comprimento de onda maior, mancha mais larga — a luz vermelha se espalha mais do que a azul.",
        "E o disco não é um halo menor: cerca de oitenta e quatro por cento da luz aterrissa dentro dele.",
        "Focalize uma lente perfeita em uma única estrela, e o retrato inteiro dela é este disco e seus anéis.",
        "O disco não é um defeito da lente; é a aparência de um ponto de luz, uma vez que as ondas são honestas.",
    ],
    [
        "Multiplique as aberturas e o espalhamento vira um instrumento.",
        "Risque uma superfície com milhares de sulcos finos e uniformemente espaçados — uma rede de difração — e cada sulco difrata, enquanto juntos eles conspiram: suas ondas se reforçam apenas em ângulos específicos, diferentes para cada comprimento de onda.",
        "Entra luz branca; saem cores separadas, em leque e em ordem, do vermelho ao violeta — um espectro sem prisma e sem vidro, ordenado por pura geometria.",
        "Você possui vários.",
        "A trilha em espiral de um disco compacto é fina o bastante para agir como uma rede, e é por isso que um disco lança arco-íris sob uma lâmpada: suas trilhas de dados estão ordenando a luz.",
        "Os laboratórios levam o mesmo truque a sério: um espectrógrafo de rede espalha a luz finamente o bastante para ler quais elementos estão brilhando em uma estrela distante, a partir das linhas brilhantes e escuras que o leque deixa expostas.",
        "A refração ordenava as cores como efeito colateral, e os fabricantes de lentes chamavam isso de defeito.",
        "A difração as ordena de propósito, com precisão, e a medição é construída sobre isso.",
    ],
    [
        "Dois pontos cujos discos se sobrepõem demais se fundem em uma única mancha, e nenhum ajuste de foco pode separá-los.",
        "Esse é o limite de difração — definido pela própria onda, não por um vidro ruim nem por um foco ruim.",
        "O que isso faz com a abertura de uma câmera é a história da seção Câmeras — o episódio do número F fecha esse acordo em números.",
        "Nada está fora de foco; foi a própria luz que se espalhou.",
        "A nitidez tem um teto, e o teto é uma onda.",
    ],
]

PT_PT = [
    [
        "Os dois últimos episódios trataram a luz como raios — linhas organizadas que ressaltam e se dobram.",
        "Os raios são um instrumento de contabilidade, e é aqui que a contabilidade falha.",
        "A luz é uma onda, e uma onda faz algo que nenhum raio pode fazer: espalha-se.",
        "Passe uma onda por uma abertura e ela abre-se em leque do outro lado, como se cada ponto da abertura se tivesse tornado uma pequena fonte própria, irradiando em todas as direções.",
        "Esse leque é a difração.",
        "Nunca o nota à escala de portas e janelas, porque as aberturas da vida diária têm milhões de comprimentos de onda de largura e o leque é comprimido numa frestinha bem à frente.",
        "Mas encolha a abertura em direção ao comprimento de onda da própria luz — algumas centenas de nanómetros — e o espalhamento assume o controlo por completo: a luz por um furinho não faz um pequeno ponto brilhante, faz um brilho amplo e estruturado.",
        "A difração é o imposto que a natureza ondulatória da luz cobra a toda a tentativa de a confinar.",
    ],
    [
        "Como é o espalhamento de perto?",
        "Envie luz por uma fenda estreita e ela aterra não como uma faixa limpa, mas como uma faixa central brilhante ladeada por faixas mais fracas, desvanecendo em degraus — as ondinhas de toda a abertura a reforçarem-se nalgumas direções e a cancelarem-se noutras.",
        "Envie-a por um buraco redondo e o padrão é o formato mais importante desta secção: um disco central brilhante rodeado por círculos concêntricos ténues.",
        "Chama-se padrão de Airy, pelo astrónomo que o calculou pela primeira vez em mil oitocentos e trinta e cinco, e o seu tamanho é fixado por uma relação limpa: o ângulo até ao primeiro anel escuro é cerca de um vírgula vinte e dois vezes o comprimento de onda, dividido pelo diâmetro da abertura.",
        "Buraco maior, mancha mais apertada; comprimento de onda maior, mancha mais larga — a luz vermelha espalha-se mais do que a azul.",
        "E o disco não é um halo menor: cerca de oitenta e quatro por cento da luz aterra dentro dele.",
        "Focalize uma objetiva perfeita numa única estrela, e o retrato inteiro dela é este disco e os seus anéis.",
        "O disco não é um defeito da objetiva; é o aspeto de um ponto de luz, uma vez que as ondas são honestas.",
    ],
    [
        "Multiplique as aberturas e o espalhamento torna-se um instrumento.",
        "Risque uma superfície com milhares de sulcos finos e uniformemente espaçados — uma rede de difração — e cada sulco difrata, enquanto juntos conspiram: as suas ondas reforçam-se apenas em ângulos específicos, diferentes para cada comprimento de onda.",
        "Entra luz branca; saem cores separadas, em leque e em ordem, do vermelho ao violeta — um espetro sem prisma e sem vidro, ordenado por pura geometria.",
        "Possui vários.",
        "A trilha em espiral de um disco compacto é fina o bastante para agir como uma rede, e é por isso que um disco lança arco-íris sob uma lâmpada: as suas trilhas de dados estão a ordenar a luz.",
        "Os laboratórios levam o mesmo truque a sério: um espectrógrafo de rede espalha a luz finamente o bastante para ler quais os elementos que brilham numa estrela distante, a partir das linhas brilhantes e escuras que o leque deixa expostas.",
        "A refração ordenava as cores como efeito secundário, e os fabricantes de objetivas chamavam-lhe um defeito.",
        "A difração ordena-as de propósito, com precisão, e a medição constrói-se sobre isso.",
    ],
    [
        "Dois pontos cujos discos se sobrepõem demasiado fundem-se numa única mancha, e nenhum ajuste de focagem pode separá-los.",
        "Esse é o limite de difração — definido pela própria onda, não por um mau vidro nem por uma má focagem.",
        "O que isto faz à abertura de uma câmara é a história da secção Câmaras — o episódio do número F fecha esse acordo em números.",
        "Nada está desfocado; foi a própria luz que se espalhou.",
        "A nitidez tem um teto, e o teto é uma onda.",
    ],
]

ZH = [
    [
        "前两集把光当作光线——整齐的线条，反弹和弯曲。",
        "光线是一种记账工具，而记账正是在这里失效。",
        "光是一种波，而波能做一件光线做不到的事：它会扩散。",
        "让一列波穿过一个缺口，它会在另一侧扇形展开，仿佛开口的每一点都变成了自己的一个小源，向各个方向辐射。",
        "这种扇形展开就是衍射。",
        "你在门窗的尺度上从未注意到它，因为日常生活的开口有数百万个波长宽，扇面被挤压成正前方的一条细缝。",
        "但把开口缩小到光本身的波长——几百纳米——扩散便完全接管：穿过针孔的光不形成一个小亮点，而是形成一片宽阔的、有结构的光晕。",
        "衍射是光的波动本性对一切试图约束它的尝试征收的税。",
    ],
    [
        "近看扩散是什么样子？",
        "让光穿过一条窄缝，它落下时不是一条干净的条纹，而是一条明亮的中央带，两侧是较暗的带，逐级变淡——来自整个开口的小波在某些方向上相互增强，在另一些方向上相互抵消。",
        "让它穿过一个圆孔，图案便是本节最重要的形状：一个明亮的中央圆盘，周围环绕着淡淡的同心圆环。",
        "它被称为艾里图案，以一八三五年首先把它计算出来的天文学家命名，它的大小由一个干净的关系决定：到第一个暗环的角度约为一点二二乘以波长，再除以光圈的直径。",
        "孔越大，光斑越紧；波长越长，光斑越宽——红光比蓝光扩散得更多。",
        "而且这个圆盘不是什么小光晕：约百分之八十四的光落在它里面。",
        "把一支完美的镜头对准一颗星星，它的全貌就是这个圆盘和它的环。",
        "圆盘不是镜头的缺陷；它是一点光在波诚实以对时的样子。",
    ],
    [
        "把开口倍增，扩散便成为一种仪器。",
        "在一块表面上刻上数千条细而均匀间隔的凹槽——衍射光栅——每条凹槽都发生衍射，而它们共同合谋：它们的波只在特定的角度上增强，每个波长各不相同。",
        "白光进入；分离的颜色出来，按顺序扇形展开，从红到紫——一个没有棱镜、没有玻璃的光谱，由纯粹的几何分拣。",
        "你拥有好几个。",
        "光盘的螺旋轨道细到足以充当光栅，这就是为什么光盘在灯下会闪出彩虹：它的数据轨道正在分拣光。",
        "实验室认真对待同样的把戏：光栅摄谱仪把光展开得足够细，能从扇面留下的明暗线条中读出遥远恒星中哪些元素在发光。",
        "折射分拣颜色是副作用，镜头制造商称之为缺陷。",
        "衍射则是有意、精确地分拣它们，测量正是建立在此之上。",
    ],
    [
        "两个点，若它们的圆盘重叠太多，就会融成一团模糊，任何对焦调整都无法把它们分开。",
        "这就是衍射极限——由波本身设定，不是因为玻璃不好，也不是因为对焦不准。",
        "这对相机光圈意味着什么，是相机部分的故事——F 数那一集会用数字把这笔交易算清楚。",
        "没有任何东西失焦；是光本身扩散了。",
        "锐度有天花板，而天花板就是波。",
    ],
]

PA = [
    [
        "ਪਿਛਲੇ ਦੋ ਐਪੀਸੋਡਾਂ ਨੇ ਰੋਸ਼ਨੀ ਨੂੰ ਕਿਰਨਾਂ ਵਜੋਂ ਲਿਆ — ਸੁਥਰੀਆਂ ਲਕੀਰਾਂ ਜੋ ਉਛਲਦੀਆਂ ਅਤੇ ਮੁੜਦੀਆਂ ਹਨ।",
        "ਕਿਰਨਾਂ ਇੱਕ ਹਿਸਾਬ-ਕਿਤਾਬ ਦਾ ਸੰਦ ਹਨ, ਅਤੇ ਇਹੀ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਹਿਸਾਬ-ਕਿਤਾਬ ਫੇਲ੍ਹ ਹੋ ਜਾਂਦਾ ਹੈ।",
        "ਰੋਸ਼ਨੀ ਇੱਕ ਤਰੰਗ ਹੈ, ਅਤੇ ਤਰੰਗ ਇੱਕ ਅਜਿਹੀ ਚੀਜ਼ ਕਰਦੀ ਹੈ ਜੋ ਕੋਈ ਕਿਰਨ ਨਹੀਂ ਕਰ ਸਕਦੀ: ਇਹ ਫੈਲਦੀ ਹੈ।",
        "ਕਿਸੇ ਤਰੰਗ ਨੂੰ ਇੱਕ ਖਾਲੀ ਥਾਂ ਵਿੱਚੋਂ ਲੰਘਾਓ ਅਤੇ ਇਹ ਦੂਜੇ ਪਾਸੇ ਪੱਖੇ ਵਾਂਗ ਫੈਲ ਜਾਂਦੀ ਹੈ, ਜਿਵੇਂ ਖੁੱਲ੍ਹਣ ਦਾ ਹਰ ਬਿੰਦੂ ਆਪਣਾ ਇੱਕ ਛੋਟਾ ਸਰੋਤ ਬਣ ਗਿਆ ਹੋਵੇ, ਸਾਰੀਆਂ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਕਿਰਨਾਂ ਛੱਡਦਾ ਹੋਇਆ।",
        "ਇਹ ਪੱਖਾ-ਫੈਲਾਅ ਹੀ ਵਿਵਰਤਨ (ਡਿਫ੍ਰੈਕਸ਼ਨ) ਹੈ।",
        "ਤੁਸੀਂ ਇਸ ਨੂੰ ਦਰਵਾਜ਼ਿਆਂ ਅਤੇ ਖਿੜਕੀਆਂ ਦੇ ਪੈਮਾਨੇ 'ਤੇ ਕਦੇ ਨਹੀਂ ਦੇਖਦੇ, ਕਿਉਂਕਿ ਰੋਜ਼ਾਨਾ ਜ਼ਿੰਦਗੀ ਦੇ ਖੁੱਲ੍ਹਣ ਲੱਖਾਂ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਚੌੜੇ ਹੁੰਦੇ ਹਨ ਅਤੇ ਪੱਖਾ ਸਿੱਧੇ ਸਾਹਮਣੇ ਇੱਕ ਪਤਲੀ ਜਿਹੀ ਝਿਰੀ ਵਿੱਚ ਸੁੰਗੜਿਆ ਹੁੰਦਾ ਹੈ।",
        "ਪਰ ਖੁੱਲ੍ਹਣ ਨੂੰ ਖੁਦ ਰੋਸ਼ਨੀ ਦੀ ਤਰੰਗ-ਲੰਬਾਈ ਵੱਲ ਸੁੰਗੋੜੋ — ਕੁਝ ਸੌ ਨੈਨੋਮੀਟਰ — ਅਤੇ ਫੈਲਾਅ ਪੂਰੀ ਤਰ੍ਹਾਂ ਕਾਬੂ ਕਰ ਲੈਂਦਾ ਹੈ: ਸੂਈ-ਮੋਰੀ ਵਿੱਚੋਂ ਲੰਘਦੀ ਰੋਸ਼ਨੀ ਇੱਕ ਛੋਟਾ ਚਮਕਦਾਰ ਬਿੰਦੂ ਨਹੀਂ ਬਣਾਉਂਦੀ, ਇਹ ਇੱਕ ਚੌੜੀ, ਬਣਤਰ ਵਾਲੀ ਚਮਕ ਬਣਾਉਂਦੀ ਹੈ।",
        "ਵਿਵਰਤਨ ਉਹ ਟੈਕਸ ਹੈ ਜੋ ਰੋਸ਼ਨੀ ਦਾ ਤਰੰਗ ਸੁਭਾਅ ਇਸ ਨੂੰ ਕੈਦ ਕਰਨ ਦੀ ਹਰ ਕੋਸ਼ਿਸ਼ 'ਤੇ ਲਾਉਂਦਾ ਹੈ।",
    ],
    [
        "ਨੇੜਿਓਂ ਫੈਲਾਅ ਕਿਹੋ ਜਿਹਾ ਦਿਸਦਾ ਹੈ?",
        "ਰੋਸ਼ਨੀ ਨੂੰ ਇੱਕ ਤੰਗ ਝਿਰੀ ਵਿੱਚੋਂ ਭੇਜੋ ਅਤੇ ਇਹ ਇੱਕ ਸਾਫ਼ ਪੱਟੀ ਵਜੋਂ ਨਹੀਂ ਡਿੱਗਦੀ, ਸਗੋਂ ਇੱਕ ਚਮਕਦਾਰ ਕੇਂਦਰੀ ਪੱਟੀ ਵਜੋਂ ਜਿਸ ਦੇ ਦੋਵੇਂ ਪਾਸੇ ਹਲਕੀਆਂ ਪੱਟੀਆਂ ਹਨ, ਪੌੜੀਆਂ ਵਿੱਚ ਮੱਧਮ ਪੈਂਦੀਆਂ ਹੋਈਆਂ — ਖੁੱਲ੍ਹਣ ਭਰ ਤੋਂ ਆਈਆਂ ਛੋਟੀਆਂ ਤਰੰਗਾਂ ਕੁਝ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਇੱਕ ਦੂਜੀ ਨੂੰ ਮਜ਼ਬੂਤ ਕਰਦੀਆਂ ਅਤੇ ਕੁਝ ਵਿੱਚ ਰੱਦ ਕਰਦੀਆਂ ਹੋਈਆਂ।",
        "ਇਸ ਨੂੰ ਇੱਕ ਗੋਲ ਮੋਰੀ ਵਿੱਚੋਂ ਭੇਜੋ ਅਤੇ ਨਮੂਨਾ ਇਸ ਭਾਗ ਦਾ ਸਭ ਤੋਂ ਮਹੱਤਵਪੂਰਨ ਆਕਾਰ ਹੈ: ਇੱਕ ਚਮਕਦਾਰ ਕੇਂਦਰੀ ਡਿਸਕ ਜਿਸ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਹਲਕੇ ਸੰਕੇਂਦਰੀ ਚੱਕਰ ਹਨ।",
        "ਇਸ ਨੂੰ ਏਅਰੀ ਨਮੂਨਾ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਉਸ ਖਗੋਲ-ਵਿਗਿਆਨੀ ਲਈ ਜਿਸ ਨੇ ਪਹਿਲਾਂ ਅਠਾਰਾਂ ਸੌ ਪੈਂਤੀ ਵਿੱਚ ਇਸ ਦਾ ਹਿਸਾਬ ਲਾਇਆ ਸੀ, ਅਤੇ ਇਸ ਦਾ ਆਕਾਰ ਇੱਕ ਸਾਫ਼ ਸੰਬੰਧ ਦੁਆਰਾ ਤੈਅ ਹੁੰਦਾ ਹੈ: ਪਹਿਲੇ ਹਨੇਰੇ ਚੱਕਰ ਤੱਕ ਦਾ ਕੋਣ ਲਗਭਗ ਇੱਕ ਦਸ਼ਮਲਵ ਦੋ ਦੋ ਗੁਣਾ ਤਰੰਗ-ਲੰਬਾਈ ਹੁੰਦਾ ਹੈ, ਅਪਰਚਰ ਦੇ ਵਿਆਸ ਨਾਲ ਭਾਗ ਕੀਤਾ ਹੋਇਆ।",
        "ਵੱਡੀ ਮੋਰੀ, ਕੱਸੀ ਹੋਈ ਥਾਂ; ਲੰਬੀ ਤਰੰਗ-ਲੰਬਾਈ, ਚੌੜੀ ਥਾਂ — ਲਾਲ ਰੋਸ਼ਨੀ ਨੀਲੀ ਨਾਲੋਂ ਵੱਧ ਫੈਲਦੀ ਹੈ।",
        "ਅਤੇ ਡਿਸਕ ਕੋਈ ਛੋਟਾ ਜਿਹਾ ਘੇਰਾ ਨਹੀਂ ਹੈ: ਲਗਭਗ ਚੁਰਾਸੀ ਪ੍ਰਤੀਸ਼ਤ ਰੋਸ਼ਨੀ ਇਸ ਦੇ ਅੰਦਰ ਡਿੱਗਦੀ ਹੈ।",
        "ਇੱਕ ਸੰਪੂਰਨ ਲੈਂਜ਼ ਨੂੰ ਇੱਕੋ ਤਾਰੇ 'ਤੇ ਫੋਕਸ ਕਰੋ, ਅਤੇ ਇਸ ਦੀ ਸਾਰੀ ਤਸਵੀਰ ਇਹੀ ਡਿਸਕ ਅਤੇ ਇਸ ਦੇ ਚੱਕਰ ਹਨ।",
        "ਡਿਸਕ ਲੈਂਜ਼ ਦਾ ਨੁਕਸ ਨਹੀਂ ਹੈ; ਇਹ ਉਹ ਹੈ ਜੋ ਰੋਸ਼ਨੀ ਦਾ ਇੱਕ ਬਿੰਦੂ ਦਿਸਦਾ ਹੈ, ਜਦੋਂ ਤਰੰਗਾਂ ਇਮਾਨਦਾਰ ਹੋ ਜਾਂਦੀਆਂ ਹਨ।",
    ],
    [
        "ਖੁੱਲ੍ਹਣਾਂ ਨੂੰ ਗੁਣਾ ਕਰੋ ਅਤੇ ਫੈਲਾਅ ਇੱਕ ਸੰਦ ਬਣ ਜਾਂਦਾ ਹੈ।",
        "ਕਿਸੇ ਸਤਹ 'ਤੇ ਹਜ਼ਾਰਾਂ ਬਾਰੀਕ, ਬਰਾਬਰ ਦੂਰੀ ਵਾਲੀਆਂ ਝਿਰੀਆਂ ਬਣਾਓ — ਇੱਕ ਵਿਵਰਤਨ ਜਾਲੀ — ਅਤੇ ਹਰ ਝਿਰੀ ਵਿਵਰਤਨ ਕਰਦੀ ਹੈ, ਜਦੋਂ ਕਿ ਇਕੱਠੇ ਇਹ ਸਾਜ਼ਿਸ਼ ਕਰਦੀਆਂ ਹਨ: ਇਨ੍ਹਾਂ ਦੀਆਂ ਤਰੰਗਾਂ ਸਿਰਫ਼ ਖਾਸ ਕੋਣਾਂ 'ਤੇ ਮਜ਼ਬੂਤ ਹੁੰਦੀਆਂ ਹਨ, ਹਰ ਤਰੰਗ-ਲੰਬਾਈ ਲਈ ਵੱਖਰੇ।",
        "ਚਿੱਟੀ ਰੋਸ਼ਨੀ ਅੰਦਰ ਜਾਂਦੀ ਹੈ; ਵੱਖਰੇ ਰੰਗ ਬਾਹਰ ਆਉਂਦੇ ਹਨ, ਕ੍ਰਮ ਵਿੱਚ ਪੱਖੇ ਵਾਂਗ ਫੈਲੇ ਹੋਏ, ਲਾਲ ਤੋਂ ਜਾਮਨੀ ਤੱਕ — ਇੱਕ ਸਪੈਕਟ੍ਰਮ ਬਿਨਾਂ ਪ੍ਰਿਜ਼ਮ ਅਤੇ ਬਿਨਾਂ ਸ਼ੀਸ਼ੇ ਦੇ, ਸ਼ੁੱਧ ਜਿਓਮੈਟਰੀ ਦੁਆਰਾ ਛਾਂਟਿਆ ਹੋਇਆ।",
        "ਤੁਹਾਡੇ ਕੋਲ ਕਈ ਹਨ।",
        "ਕੰਪੈਕਟ ਡਿਸਕ ਦੀ ਚੱਕਰਦਾਰ ਪਟੜੀ ਏਨੀ ਬਾਰੀਕ ਹੈ ਕਿ ਇਹ ਜਾਲੀ ਵਜੋਂ ਕੰਮ ਕਰ ਸਕਦੀ ਹੈ, ਅਤੇ ਇਸੇ ਲਈ ਡਿਸਕ ਲੈਂਪ ਹੇਠ ਸਤਰੰਗੀਆਂ ਚਮਕਾਂ ਮਾਰਦੀ ਹੈ: ਇਸ ਦੀਆਂ ਡਾਟਾ ਪਟੜੀਆਂ ਰੋਸ਼ਨੀ ਨੂੰ ਛਾਂਟ ਰਹੀਆਂ ਹਨ।",
        "ਪ੍ਰਯੋਗਸ਼ਾਲਾਵਾਂ ਉਸੇ ਚਾਲ ਨੂੰ ਗੰਭੀਰਤਾ ਨਾਲ ਲੈਂਦੀਆਂ ਹਨ: ਇੱਕ ਜਾਲੀ ਸਪੈਕਟ੍ਰੋਗ੍ਰਾਫ ਰੋਸ਼ਨੀ ਨੂੰ ਏਨਾ ਬਾਰੀਕ ਫੈਲਾਉਂਦਾ ਹੈ ਕਿ ਇਹ ਪੜ੍ਹ ਸਕੇ ਕਿ ਦੂਰ ਦੇ ਤਾਰੇ ਵਿੱਚ ਕਿਹੜੇ ਤੱਤ ਚਮਕ ਰਹੇ ਹਨ, ਉਨ੍ਹਾਂ ਚਮਕਦਾਰ ਅਤੇ ਹਨੇਰੀਆਂ ਲਕੀਰਾਂ ਤੋਂ ਜੋ ਪੱਖਾ ਖੁੱਲ੍ਹੀਆਂ ਛੱਡਦਾ ਹੈ।",
        "ਅਪਵਰਤਨ ਨੇ ਰੰਗਾਂ ਨੂੰ ਇੱਕ ਪਾਸੇ ਦੇ ਅਸਰ ਵਜੋਂ ਛਾਂਟਿਆ, ਅਤੇ ਲੈਂਜ਼ ਬਣਾਉਣ ਵਾਲਿਆਂ ਨੇ ਇਸ ਨੂੰ ਨੁਕਸ ਕਿਹਾ।",
        "ਵਿਵਰਤਨ ਉਨ੍ਹਾਂ ਨੂੰ ਜਾਣ-ਬੁੱਝ ਕੇ, ਸਹੀ ਤਰੀਕੇ ਨਾਲ ਛਾਂਟਦਾ ਹੈ, ਅਤੇ ਮਾਪ ਇਸ 'ਤੇ ਬਣਿਆ ਹੈ।",
    ],
    [
        "ਦੋ ਬਿੰਦੂ ਜਿਨ੍ਹਾਂ ਦੀਆਂ ਡਿਸਕਾਂ ਬਹੁਤ ਜ਼ਿਆਦਾ ਓਵਰਲੈਪ ਕਰਦੀਆਂ ਹਨ, ਇੱਕੋ ਧੱਬੇ ਵਿੱਚ ਰਲ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਕੋਈ ਫੋਕਸ ਅਡਜਸਟਮੈਂਟ ਉਨ੍ਹਾਂ ਨੂੰ ਵੱਖ ਨਹੀਂ ਕਰ ਸਕਦੀ।",
        "ਇਹੀ ਵਿਵਰਤਨ ਸੀਮਾ ਹੈ — ਇਹ ਲਹਿਰ ਆਪ ਤੈਅ ਕਰਦੀ ਹੈ, ਨਾ ਮਾੜੇ ਸ਼ੀਸ਼ੇ ਨੇ, ਨਾ ਮਾੜੇ ਫੋਕਸ ਨੇ।",
        "ਇਹ ਕਿਸੇ ਕੈਮਰੇ ਦੇ ਅਪਰਚਰ ਨਾਲ ਕੀ ਕਰਦਾ ਹੈ, ਇਹ ਕੈਮਰਾ ਭਾਗ ਦੀ ਕਹਾਣੀ ਹੈ — F-ਨੰਬਰ ਵਾਲਾ ਐਪੀਸੋਡ ਉਸ ਸੌਦੇ ਨੂੰ ਅੰਕੜਿਆਂ ਵਿੱਚ ਪੂਰਾ ਕਰਦਾ ਹੈ।",
        "ਕੁਝ ਵੀ ਫੋਕਸ ਤੋਂ ਬਾਹਰ ਨਹੀਂ ਹੈ; ਰੌਸ਼ਨੀ ਆਪ ਹੀ ਫੈਲ ਗਈ ਹੈ।",
        "ਤਿੱਖਾਪਣ ਦੀ ਇੱਕ ਛੱਤ ਹੈ, ਅਤੇ ਉਹ ਛੱਤ ਇੱਕ ਲਹਿਰ ਹੈ।",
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
        with open(os.path.join(SUBS, f"diffraction.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "diffraction.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Light Refuses to Travel in Perfectly Straight Lines',
              2: 'The Pattern: Rings Around Every Point',
              3: 'Gratings: Diffraction as a Sorting Machine',
              4: 'The Camera Pays: The Diffraction Limit'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Diffraction? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 20, 2026) — native-speaker review recommended before publishing.",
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
