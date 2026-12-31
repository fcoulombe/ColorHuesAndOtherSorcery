"""Subtitles for the What is Focal Length? episode — What is Focal Length?

Created Dec 21, 2026, with the episode (Ep47 of the 108-episode order). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/focal-length.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/focal-length.en.studio.srt (English, pre-shifted by the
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
        'Chaque objectif photographique porte son identité dans un seul nombre, gravé sur le fût : cinquante millimètres, vingt-quatre, deux cents.',
        "Ce nombre, c'est la distance focale, et les deux derniers épisodes l'ont dépensée sans la définir.",
        'Voici la définition.',
        "Le point focal, de l'épisode sur les lentilles convexes : l'endroit où se rejoignent les rayons arrivant parallèles — la lumière venant, en pratique, de l'infini.",
        "La distance focale est la distance entre le centre optique de l'objectif et ce point.",
        'Une courte distance focale dévie fortement les rayons et les fait se rejoindre rapidement ; une longue les dévie doucement, et la rencontre prend un chemin plus long.',
        "C'est une propriété de l'objectif seul.",
        "Elle se moque de l'appareil sur lequel l'objectif est monté, ou de ce que l'objectif vise.",
        'Mais son effet sur votre image dépend entièrement de ce qui se trouve derrière — et ce partenariat aura droit à son propre épisode, juste après.',
        "Une chose que le nombre fait seul, avant tout partenariat : il fixe la taille de l'image d'une chose lointaine.",
        "Doublez la distance focale et le disque de la Lune sur le capteur double en largeur — l'objectif est un levier sur l'échelle du monde, et la distance focale est la longueur du levier.",
    ],
    [
        "Un raffinement avant que le nombre se mette au travail, car la définition cache une condition : la mise au point à l'infini.",
        "Visez un objectif vers quelque chose d'effectivement infiniment loin — la Lune convient — et l'image nette se forme exactement à une distance focale derrière le centre optique de l'objectif.",
        "C'est là qu'un appareil tient son capteur, et faire la mise au point sur quelque chose de plus proche signifie faire glisser l'objectif un peu plus vers l'avant, en poursuivant l'image comme l'épisode sur l'image réelle l'a décrit — un cinquante mis au point sur un sujet à un mètre avance de moins de trois millimètres pour y arriver.",
        "Petit déplacement, adresse exacte : la distance focale est l'adresse autour de laquelle tout le mécanisme de mise au point est construit.",
        "Pour un objectif réel à plusieurs éléments, le centre optique devient un plan comptable à l'intérieur du verre, le plan principal arrière, et une conception astucieuse peut le déplacer.",
        "Un vrai téléobjectif place ce plan devant son propre élément frontal, et c'est ainsi qu'un objectif de quatre cents millimètres peut être physiquement plus court que quatre cents millimètres de long.",
        'Le nombre sur le fût est honnête.',
        "Il est simplement mesuré à partir d'un point qui n'a pas du tout besoin de se trouver à l'intérieur de l'objectif.",
    ],
]


ES = [
    [
        'Cada objetivo fotográfico lleva su identidad en un solo número, grabado en el barrilete: cincuenta milímetros, veinticuatro, doscientos.',
        'Ese número es la distancia focal, y los dos últimos episodios la han estado gastando sin definirla.',
        'Aquí está la definición.',
        'El punto focal, del episodio convexo: el lugar donde se reúnen los rayos que llegan paralelos — luz que viene, en la práctica, del infinito.',
        'La distancia focal es la distancia desde el centro óptico del objetivo hasta ese punto.',
        'Una distancia focal corta desvía con fuerza y reúne sus rayos rápidamente; una larga los desvía suavemente, y el encuentro toma un camino más largo.',
        'Es una propiedad del objetivo solo.',
        'No le importa a qué cámara está atornillado el objetivo, ni hacia qué apunta.',
        'Pero lo que le hace a tu imagen depende por completo de lo que hay detrás — y esa alianza tendrá su propio episodio, a continuación.',
        'Una cosa que el número hace solo, antes de cualquier alianza: fija el tamaño de la imagen de algo lejano.',
        'Duplica la distancia focal y el disco de la Luna sobre el sensor se duplica en anchura — el objetivo es una palanca sobre la escala del mundo, y la distancia focal es la longitud de la palanca.',
    ],
    [
        'Un refinamiento antes de que el número se ponga a trabajar, porque la definición esconde una condición: enfocado al infinito.',
        'Apunta un objetivo hacia algo efectivamente infinitamente lejano — la Luna sirve — y la imagen nítida se forma exactamente a una distancia focal detrás del centro óptico del objetivo.',
        'Ahí es donde una cámara mantiene su sensor, y enfocar algo más cercano significa deslizar el objetivo un poco más hacia adelante, persiguiendo la imagen como describió el episodio de la imagen real — un cincuenta enfocado en un sujeto a un metro avanza menos de tres milímetros para lograrlo.',
        'Pequeño recorrido, dirección exacta: la distancia focal es la dirección alrededor de la cual está construido todo el mecanismo de enfoque.',
        'Para un objetivo real de muchos elementos, el centro óptico se convierte en un plano contable dentro del cristal, el plano principal posterior, y un diseño ingenioso puede moverlo.',
        'Un verdadero teleobjetivo aparca ese plano por delante de su propio elemento frontal, y así es como un objetivo de cuatrocientos milímetros puede ser físicamente más corto que cuatrocientos milímetros de largo.',
        'El número del barrilete es honesto.',
        'Simplemente se mide desde un punto que no necesita estar dentro del objetivo en absoluto.',
    ],
]


IT = [
    [
        'Ogni obiettivo fotografico porta la sua identità in un solo numero, inciso sul barilotto: cinquanta millimetri, ventiquattro, duecento.',
        "Quel numero è la lunghezza focale, e gli ultimi due episodi l'hanno spesa senza definirla.",
        'Ecco la definizione.',
        "Il punto focale, dall'episodio convesso: il luogo dove si riuniscono i raggi che arrivano paralleli — luce che viene, in pratica, dall'infinito.",
        "La lunghezza focale è la distanza dal centro ottico dell'obiettivo a quel punto.",
        "Una lunghezza focale corta piega con forza e riunisce i suoi raggi rapidamente; una lunga li piega dolcemente, e l'incontro prende una strada più lunga.",
        'È una proprietà del solo obiettivo.',
        "Non gli importa a quale fotocamera l'obiettivo è avvitato, né verso cosa è puntato.",
        'Ma ciò che fa alla tua immagine dipende interamente da ciò che sta dietro di esso — e quella partnership avrà un episodio tutto suo, subito dopo.',
        "Una cosa che il numero fa da solo, prima di qualsiasi partnership: fissa la dimensione dell'immagine di una cosa lontana.",
        "Raddoppia la lunghezza focale e il disco della Luna sul sensore raddoppia in larghezza — l'obiettivo è una leva sulla scala del mondo, e la lunghezza focale è la lunghezza della leva.",
    ],
    [
        "Un raffinamento prima che il numero si metta al lavoro, perché la definizione nasconde una condizione: messo a fuoco all'infinito.",
        "Punta un obiettivo verso qualcosa di effettivamente infinitamente lontano — la Luna va bene — e l'immagine nitida si forma esattamente a una lunghezza focale dietro il centro ottico dell'obiettivo.",
        "È lì che una fotocamera tiene il suo sensore, e mettere a fuoco qualcosa di più vicino significa far scorrere l'obiettivo un po' più avanti, inseguendo l'immagine come descriveva l'episodio dell'immagine reale — un cinquanta messo a fuoco su un soggetto a un metro avanza di meno di tre millimetri per farlo.",
        "Piccolo spostamento, indirizzo esatto: la lunghezza focale è l'indirizzo attorno al quale è costruito l'intero meccanismo di messa a fuoco.",
        'Per un obiettivo reale con molti elementi, il centro ottico diventa un piano contabile dentro il vetro, il piano principale posteriore, e un progetto ingegnoso può spostarlo.',
        'Un vero teleobiettivo parcheggia quel piano davanti al suo stesso elemento frontale, ed è così che un obiettivo da quattrocento millimetri può essere fisicamente più corto di quattrocento millimetri.',
        'Il numero sul barilotto è onesto.',
        "È semplicemente misurato da un punto che non deve affatto trovarsi dentro l'obiettivo.",
    ],
]


PT_BR = [
    [
        'Toda lente fotográfica carrega sua identidade em um único número, gravado no corpo: cinquenta milímetros, vinte e quatro, duzentos.',
        'Esse número é a distância focal, e os dois últimos episódios a gastaram sem defini-la.',
        'Aqui está a definição.',
        'O ponto focal, do episódio convexo: o lugar onde os raios que chegam paralelos — luz vinda, na prática, do infinito — se encontram.',
        'A distância focal é a distância do centro óptico da lente até esse ponto.',
        'Uma distância focal curta desvia com força e reúne seus raios rapidamente; uma longa desvia suavemente, e o encontro faz um caminho mais longo.',
        'É uma propriedade da lente sozinha.',
        'Ela não se importa com a câmera à qual a lente está acoplada, nem com aquilo para o que a lente está apontada.',
        'Mas o que ela faz com a sua imagem depende inteiramente do que está atrás dela — e essa parceria terá seu próprio episódio, em seguida.',
        'Uma coisa que o número faz sozinho, antes de qualquer parceria: ele define o tamanho da imagem de algo distante.',
        'Dobre a distância focal e o disco da Lua no sensor dobra de largura — a lente é uma alavanca sobre a escala do mundo, e a distância focal é o comprimento da alavanca.',
    ],
    [
        'Um refinamento antes que o número comece a trabalhar, porque a definição esconde uma condição: focado no infinito.',
        'Aponte uma lente para algo efetivamente infinitamente distante — a Lua serve — e a imagem nítida se forma exatamente a uma distância focal atrás do centro óptico da lente.',
        'É ali que uma câmera mantém seu sensor, e focar algo mais próximo significa deslizar a lente um pouco mais para frente, perseguindo a imagem como descreveu o episódio da imagem real — uma cinquenta focada em um assunto a um metro avança menos de três milímetros para fazer isso.',
        'Pequeno deslocamento, endereço exato: a distância focal é o endereço em torno do qual todo o mecanismo de foco é construído.',
        'Para uma lente real de muitos elementos, o centro óptico se torna um plano contábil dentro do vidro, o plano principal traseiro, e um projeto inteligente pode movê-lo.',
        'Uma verdadeira teleobjetiva estaciona esse plano à frente do seu próprio elemento frontal, e é assim que uma lente de quatrocentos milímetros pode ser fisicamente mais curta do que quatrocentos milímetros de comprimento.',
        'O número no corpo é honesto.',
        'Ele é simplesmente medido a partir de um ponto que não precisa estar dentro da lente de forma alguma.',
    ],
]


PT_PT = [
    [
        'Toda a objetiva fotográfica traz a sua identidade num único número, gravado no corpo: cinquenta milímetros, vinte e quatro, duzentos.',
        'Esse número é a distância focal, e os dois últimos episódios gastaram-na sem a definir.',
        'Aqui está a definição.',
        'O ponto focal, do episódio convexo: o lugar onde os raios que chegam paralelos — luz vinda, na prática, do infinito — se juntam.',
        'A distância focal é a distância do centro ótico da objetiva até esse ponto.',
        'Uma distância focal curta desvia com força e junta os seus raios rapidamente; uma longa desvia suavemente, e o encontro faz um caminho mais longo.',
        'É uma propriedade da objetiva sozinha.',
        'Não quer saber a que câmara a objetiva está acoplada, nem para onde a objetiva está apontada.',
        'Mas o que faz à sua imagem depende inteiramente do que está atrás dela — e essa parceria terá o seu próprio episódio, já a seguir.',
        'Uma coisa que o número faz sozinho, antes de qualquer parceria: define o tamanho da imagem de algo distante.',
        'Duplique a distância focal e o disco da Lua no sensor duplica em largura — a objetiva é uma alavanca sobre a escala do mundo, e a distância focal é o comprimento da alavanca.',
    ],
    [
        'Um refinamento antes de o número começar a trabalhar, porque a definição esconde uma condição: focado no infinito.',
        'Aponte uma objetiva para algo efetivamente infinitamente distante — a Lua serve — e a imagem nítida forma-se exatamente a uma distância focal atrás do centro ótico da objetiva.',
        'É aí que uma câmara mantém o seu sensor, e focar algo mais próximo significa fazer deslizar a objetiva um pouco mais para a frente, perseguindo a imagem como descreveu o episódio da imagem real — uma cinquenta focada num assunto a um metro avança menos de três milímetros para o fazer.',
        'Pequena deslocação, endereço exato: a distância focal é o endereço em torno do qual todo o mecanismo de focagem é construído.',
        'Para uma objetiva real de muitos elementos, o centro ótico torna-se um plano contabilístico dentro do vidro, o plano principal traseiro, e um projeto inteligente pode movê-lo.',
        'Uma verdadeira teleobjetiva estaciona esse plano à frente do seu próprio elemento frontal, e é assim que uma objetiva de quatrocentos milímetros pode ser fisicamente mais curta do que quatrocentos milímetros de comprimento.',
        'O número no corpo é honesto.',
        'É simplesmente medido a partir de um ponto que não precisa de estar dentro da objetiva de forma alguma.',
    ],
]


ZH = [
    [
        '每一个摄影镜头都把自己的身份浓缩在一个数字里，刻在镜筒上：五十毫米、二十四、二百。',
        '这个数字就是焦距，而过去两集一直在花用它，却没有定义它。',
        '定义如下。',
        '焦点，来自凸透镜那一集：平行射入的光线——实际上来自无穷远的光——汇聚到一起的地方。',
        '焦距就是从镜头的光学中心到那个点的距离。',
        '短焦距弯折得猛烈，让光线迅速汇聚；长焦距弯折得温和，相遇要走更长的路。',
        '它是镜头本身独有的属性。',
        '它不在乎镜头装在哪台相机上，也不在乎镜头对着什么。',
        '但它对你的画面产生什么影响，完全取决于它后面是什么——而这种伙伴关系，下一集将有专门的一集来讲。',
        '在任何伙伴关系之前，这个数字独自做的一件事是：它决定远处事物成像的大小。',
        '焦距加倍，传感器上月亮圆盘的宽度也加倍——镜头是作用于世界尺度的杠杆，而焦距就是杠杆的长度。',
    ],
    [
        '在让这个数字发挥作用之前，先补充一点，因为定义里藏着一个条件：对焦于无穷远。',
        '把镜头对准某个实际上无限远的东西——月亮就可以——清晰的影像恰好在镜头光学中心后方一个焦距处形成。',
        '相机正是把传感器放在那里，而对焦于更近的东西，就意味着把镜头稍微向前滑动，追逐影像，正如实像那一集所描述的——一支五十毫米镜头对焦于一米外的被摄体时，为此向前移动不到三毫米。',
        '移动很小，地址却精确：焦距就是整个对焦机构围绕其建造的地址。',
        '对于由许多镜片组成的真实镜头，光学中心变成了玻璃内部的一个记账平面，即后主平面，而巧妙的设计可以移动它。',
        '真正的长焦镜头把那个平面停在它自己最前面镜片的前方，这就是为什么一支四百毫米镜头在物理上可以比四百毫米还短。',
        '镜筒上的数字是诚实的。',
        '它只是从一个根本不必位于镜头内部的点量起的。',
    ],
]


PA = [
    [
        'ਹਰ ਫੋਟੋਗ੍ਰਾਫਿਕ ਲੈਂਜ਼ ਆਪਣੀ ਪਛਾਣ ਇੱਕੋ ਨੰਬਰ ਵਿੱਚ ਰੱਖਦਾ ਹੈ, ਜੋ ਬੈਰਲ ਉੱਤੇ ਉੱਕਰਿਆ ਹੁੰਦਾ ਹੈ: ਪੰਜਾਹ ਮਿਲੀਮੀਟਰ, ਚੌਵੀ, ਦੋ ਸੌ।',
        'ਉਹ ਨੰਬਰ ਫੋਕਲ ਲੰਬਾਈ ਹੈ, ਅਤੇ ਪਿਛਲੇ ਦੋ ਐਪੀਸੋਡ ਇਸ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਬਿਨਾਂ ਖਰਚਦੇ ਆਏ ਹਨ।',
        'ਇਹ ਹੈ ਪਰਿਭਾਸ਼ਾ।',
        'ਫੋਕਲ ਬਿੰਦੂ, ਉੱਤਲ ਐਪੀਸੋਡ ਤੋਂ: ਉਹ ਥਾਂ ਜਿੱਥੇ ਸਮਾਂਤਰ ਆਉਂਦੀਆਂ ਕਿਰਨਾਂ — ਅਸਲ ਵਿੱਚ ਅਨੰਤ ਤੋਂ ਆਉਂਦੀ ਰੋਸ਼ਨੀ — ਇਕੱਠੀਆਂ ਹੁੰਦੀਆਂ ਹਨ।',
        'ਫੋਕਲ ਲੰਬਾਈ ਲੈਂਜ਼ ਦੇ ਆਪਟੀਕਲ ਕੇਂਦਰ ਤੋਂ ਉਸ ਬਿੰਦੂ ਤੱਕ ਦੀ ਦੂਰੀ ਹੈ।',
        'ਛੋਟੀ ਫੋਕਲ ਲੰਬਾਈ ਜ਼ੋਰ ਨਾਲ ਮੋੜਦੀ ਹੈ ਅਤੇ ਆਪਣੀਆਂ ਕਿਰਨਾਂ ਨੂੰ ਛੇਤੀ ਇਕੱਠਾ ਕਰਦੀ ਹੈ; ਲੰਬੀ ਇੱਕ ਹੌਲੀ ਮੋੜਦੀ ਹੈ, ਅਤੇ ਮਿਲਣ ਨੂੰ ਲੰਬਾ ਰਸਤਾ ਲੈਣਾ ਪੈਂਦਾ ਹੈ।',
        'ਇਹ ਸਿਰਫ਼ ਲੈਂਜ਼ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ।',
        'ਇਸ ਨੂੰ ਇਸ ਗੱਲ ਦੀ ਪਰਵਾਹ ਨਹੀਂ ਕਿ ਲੈਂਜ਼ ਕਿਸ ਕੈਮਰੇ ਨਾਲ ਜੁੜਿਆ ਹੈ, ਜਾਂ ਲੈਂਜ਼ ਕਿਸ ਵੱਲ ਤੱਕਿਆ ਹੋਇਆ ਹੈ।',
        'ਪਰ ਇਹ ਤੁਹਾਡੀ ਤਸਵੀਰ ਨਾਲ ਕੀ ਕਰਦਾ ਹੈ, ਇਹ ਪੂਰੀ ਤਰ੍ਹਾਂ ਇਸ ਗੱਲ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ ਕਿ ਇਸ ਦੇ ਪਿੱਛੇ ਕੀ ਹੈ — ਅਤੇ ਇਹ ਸਾਂਝੇਦਾਰੀ ਅਗਲੀ ਐਪੀਸੋਡ ਵਿੱਚ ਆਪਣੀ ਵੱਖਰੀ ਐਪੀਸੋਡ ਪਾਏਗੀ।',
        'ਇੱਕ ਗੱਲ ਜੋ ਨੰਬਰ ਕਿਸੇ ਵੀ ਸਾਂਝੇਦਾਰੀ ਤੋਂ ਪਹਿਲਾਂ ਇਕੱਲਾ ਕਰਦਾ ਹੈ: ਇਹ ਕਿਸੇ ਦੂਰ ਦੀ ਚੀਜ਼ ਦੀ ਤਸਵੀਰ ਦਾ ਆਕਾਰ ਤੈਅ ਕਰਦਾ ਹੈ।',
        'ਫੋਕਲ ਲੰਬਾਈ ਦੁੱਗਣੀ ਕਰੋ ਅਤੇ ਸੈਂਸਰ ਉੱਤੇ ਚੰਦ ਦੀ ਡਿਸਕ ਚੌੜਾਈ ਵਿੱਚ ਦੁੱਗਣੀ ਹੋ ਜਾਂਦੀ ਹੈ — ਲੈਂਜ਼ ਦੁਨੀਆ ਦੇ ਪੈਮਾਨੇ ਉੱਤੇ ਇੱਕ ਲੀਵਰ ਹੈ, ਅਤੇ ਫੋਕਲ ਲੰਬਾਈ ਲੀਵਰ ਦੀ ਲੰਬਾਈ ਹੈ।',
    ],
    [
        'ਨੰਬਰ ਦੇ ਕੰਮ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇੱਕ ਸੁਧਾਰ, ਕਿਉਂਕਿ ਪਰਿਭਾਸ਼ਾ ਇੱਕ ਸ਼ਰਤ ਲੁਕਾਉਂਦੀ ਹੈ: ਅਨੰਤ ਉੱਤੇ ਫੋਕਸ ਕੀਤਾ ਹੋਇਆ।',
        'ਕਿਸੇ ਲੈਂਜ਼ ਨੂੰ ਕਿਸੇ ਅਸਲ ਵਿੱਚ ਅਨੰਤ ਦੂਰ ਚੀਜ਼ ਵੱਲ ਕਰੋ — ਚੰਦ ਚੱਲੇਗਾ — ਅਤੇ ਤਿੱਖੀ ਤਸਵੀਰ ਲੈਂਜ਼ ਦੇ ਆਪਟੀਕਲ ਕੇਂਦਰ ਦੇ ਪਿੱਛੇ ਠੀਕ ਇੱਕ ਫੋਕਲ ਲੰਬਾਈ ਉੱਤੇ ਬਣਦੀ ਹੈ।',
        'ਇਹੀ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਕੈਮਰਾ ਆਪਣਾ ਸੈਂਸਰ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਕਿਸੇ ਨੇੜਲੀ ਚੀਜ਼ ਉੱਤੇ ਫੋਕਸ ਕਰਨ ਦਾ ਮਤਲਬ ਹੈ ਲੈਂਜ਼ ਨੂੰ ਥੋੜ੍ਹਾ ਹੋਰ ਅੱਗੇ ਖਿਸਕਾਉਣਾ, ਤਸਵੀਰ ਦਾ ਪਿੱਛਾ ਕਰਨਾ ਜਿਵੇਂ ਅਸਲ-ਤਸਵੀਰ ਐਪੀਸੋਡ ਨੇ ਦੱਸਿਆ ਸੀ — ਇੱਕ ਪੰਜਾਹ, ਇੱਕ ਮੀਟਰ ਦੂਰ ਵਿਸ਼ੇ ਉੱਤੇ ਫੋਕਸ ਕੀਤਾ ਹੋਇਆ, ਇਸ ਲਈ ਤਿੰਨ ਮਿਲੀਮੀਟਰ ਤੋਂ ਘੱਟ ਅੱਗੇ ਵਧਦਾ ਹੈ।',
        'ਛੋਟੀ ਯਾਤਰਾ, ਸਹੀ ਪਤਾ: ਫੋਕਲ ਲੰਬਾਈ ਉਹ ਪਤਾ ਹੈ ਜਿਸ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਸਾਰਾ ਫੋਕਸ ਕਰਨ ਵਾਲਾ ਤੰਤਰ ਬਣਿਆ ਹੈ।',
        'ਬਹੁਤ ਸਾਰੇ ਤੱਤਾਂ ਵਾਲੇ ਅਸਲ ਲੈਂਜ਼ ਲਈ, ਆਪਟੀਕਲ ਕੇਂਦਰ ਸ਼ੀਸ਼ੇ ਦੇ ਅੰਦਰ ਇੱਕ ਹਿਸਾਬ-ਕਿਤਾਬ ਵਾਲਾ ਤਲ ਬਣ ਜਾਂਦਾ ਹੈ, ਪਿਛਲਾ ਪ੍ਰਮੁੱਖ ਤਲ, ਅਤੇ ਚਲਾਕ ਡਿਜ਼ਾਈਨ ਇਸ ਨੂੰ ਹਿਲਾ ਸਕਦਾ ਹੈ।',
        'ਇੱਕ ਸੱਚਾ ਟੈਲੀਫੋਟੋ ਉਸ ਤਲ ਨੂੰ ਆਪਣੇ ਸਭ ਤੋਂ ਅੱਗੇ ਵਾਲੇ ਤੱਤ ਦੇ ਸਾਹਮਣੇ ਖੜ੍ਹਾ ਕਰਦਾ ਹੈ, ਅਤੇ ਇਸੇ ਤਰ੍ਹਾਂ ਇੱਕ ਚਾਰ ਸੌ ਮਿਲੀਮੀਟਰ ਲੈਂਜ਼ ਸਰੀਰਕ ਤੌਰ ਉੱਤੇ ਚਾਰ ਸੌ ਮਿਲੀਮੀਟਰ ਲੰਬਾਈ ਤੋਂ ਛੋਟਾ ਹੋ ਸਕਦਾ ਹੈ।',
        'ਬੈਰਲ ਉੱਤੇ ਨੰਬਰ ਇਮਾਨਦਾਰ ਹੈ।',
        'ਇਹ ਸਿਰਫ਼ ਇੱਕ ਬਿੰਦੂ ਤੋਂ ਮਾਪਿਆ ਜਾਂਦਾ ਹੈ ਜਿਸ ਨੂੰ ਲੈਂਜ਼ ਦੇ ਅੰਦਰ ਹੋਣ ਦੀ ਬਿਲਕੁਲ ਲੋੜ ਨਹੀਂ।',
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
        with open(os.path.join(SUBS, f"focal-length.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "focal-length.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Number on the Barrel', 2: 'Measured at Infinity'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Focal Length? ({NAMES[lang]})",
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
