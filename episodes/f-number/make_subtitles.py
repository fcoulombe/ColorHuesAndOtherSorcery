"""Subtitles for the F-Number episode — What is an F-Number?

Created Dec 20, 2026, with the episode (Ep54 of the 101-episode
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

Outputs: subtitles/f-number.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/f-number.en.studio.srt (English, pre-shifted by the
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
        "L'épisode sur les objectifs a défini le nombre F en une ligne : la longueur focale divisée par le diamètre de la pupille d'entrée — l'ouverture par laquelle la lumière entre à flots.",
        'Cinquante millimètres de focale derrière une ouverture de vingt-cinq millimètres font un objectif F deux.',
        "Pourquoi rapporter un rapport, quand l'ouverture a une taille parfaitement valable en millimètres ?",
        'Parce que la taille seule ne dit rien sur la photographie.',
        'Regardez deux objectifs rassembler la lumière.',
        'Un objectif de cent millimètres à F quatre a une pupille de vingt-cinq millimètres de large.',
        'Un objectif de deux cents millimètres à F quatre a une pupille de quatre fois la surface, collectant quatre fois la lumière.',
        "Mais l'objectif le plus long peint aussi son image deux fois plus haute et deux fois plus large, étalant cette lumière sur quatre fois le capteur.",
        "Les deux effets s'annulent exactement.",
        'Même nombre F, même luminosité sur le capteur, quelle que soit la focale jamais fabriquée.',
        "Cette annulation est le but du nombre : c'est la collecte de lumière avec la focale factorisée — pourquoi un réglage se transfère à chaque objectif.",
        'F deux virgule huit est F deux virgule huit sur un téléphone, un objectif de portrait, ou un télescope.',
    ],
    [
        "Les nombres d'ouverture ont l'air arbitraires — un, un virgule quatre, deux, deux virgule huit, quatre, cinq virgule six, huit, onze, seize, vingt-deux — jusqu'à ce que la machine se montre.",
        "La luminosité au capteur tombe avec le carré du nombre F, parce que la surface de la pupille va comme son diamètre au carré : doublez le nombre F et l'image devient quatre fois plus sombre, pas deux.",
        "Alors chaque barreau réduit la lumière de moitié — un stop par barreau, assortie à l'échelle de l'obturateur — puis chaque pas ne réduit le diamètre de la pupille que de la racine carrée de deux, environ un virgule quarante et un.",
        "Multipliez par racine de deux, encore et encore, et l'étrange séquence de la bague en découle : les nombres sont des puissances arrondies de racine de deux.",
        "L'iris à l'intérieur de l'objectif — des lames qui se chevauchent — parcourt l'échelle, ouvrant et fermant la pupille ; les appareils modernes subdivisent la montée en tiers de stop.",
        'Et fixez la direction du voyage : petit nombre F, pupille large, flot de lumière ; grand nombre F, pupille étroite, filet.',
    ],
    [
        'La netteté elle-même vit entre deux murs, et le nombre F marche entre eux.',
        "Vers l'extrémité ouverte, les aberrations règnent : la pupille large admet les rayons de bord qu'un objectif plie le plus mal, la plupart des objectifs mous à pleine ouverture.",
        "Fermez, et les rayons survivants sont les rayons centraux bien élevés ; l'image s'affûte.",
        "Mais continuez à fermer et la diffraction arrive : la taxe de l'épisode trente-cinq.",
        "La pupille qui rétrécit étale chaque point en un disque d'Airy grandissant, jusqu'à ce que le disque, et non l'objectif, fixe la netteté.",
        'Pour les objectifs modernes, le point doux entre les murs se situe près de F cinq virgule six à F huit.',
        "Une dernière correction : le nombre F suppose que le verre laisse passer toute la lumière qu'il rassemble, et le verre ne le fait pas.",
        "Chaque surface réfléchit quelques pour cent, les quatre pour cent de l'épisode trente et un, que les revêtements de l'épisode quarante-neuf combattent vers un, alors les objectifs livrent moins que promis.",
        "Les objectifs de cinéma portent un nombre corrigé, le T-stop : le nombre F divisé par la racine carrée de la transmittance de l'objectif.",
        'Un objectif F deux laissant passer les trois quarts de sa lumière est un T deux virgule trois.',
        "Le nombre F de votre œil glisse de la même façon : d'environ F deux dans le noir à environ F huit au soleil.",
        "La pupille est l'ouverture originelle.",
    ],
]

ES = [
    [
        'El episodio de los objetivos definió el número F en una línea: la distancia focal dividida por el diámetro de la pupila de entrada —la abertura por la que la luz entra a raudales.',
        'Cincuenta milímetros de distancia focal tras una abertura de veinticinco milímetros es un objetivo F dos.',
        '¿Por qué dar una razón, cuando la abertura tiene un tamaño perfectamente válido en milímetros?',
        'Porque el tamaño por sí solo no dice nada sobre la fotografía.',
        'Observa dos objetivos recogiendo luz.',
        'Un objetivo de cien milímetros a F cuatro tiene una pupila de veinticinco milímetros de ancho.',
        'Un objetivo de doscientos milímetros a F cuatro tiene una pupila de cuatro veces el área, recogiendo cuatro veces la luz.',
        'Pero el objetivo más largo también pinta su imagen dos veces más alta y dos veces más ancha, extendiendo esa luz sobre cuatro veces el sensor.',
        'Los dos efectos se cancelan exactamente.',
        'Mismo número F, mismo brillo sobre el sensor, cualquier distancia focal jamás fabricada.',
        'Esa cancelación es el punto del número: es recogida de luz con la distancia focal factorizada fuera —por qué un ajuste se transfiere a cada objetivo.',
        'F dos coma ocho es F dos coma ocho en un teléfono, un objetivo de retrato o un telescopio.',
    ],
    [
        'Los números de abertura parecen arbitrarios —uno, uno coma cuatro, dos, dos coma ocho, cuatro, cinco coma seis, ocho, once, dieciséis, veintidós— hasta que la máquina se muestra.',
        'El brillo en el sensor cae con el cuadrado del número F, porque el área de la pupila va como su diámetro al cuadrado: duplica el número F y la imagen se vuelve cuatro veces más tenue, no dos.',
        'Así cada peldaño reduce la luz a la mitad —un paso por peldaño, a juego con la escalera del obturador— luego cada paso solo encoge el diámetro de la pupila en la raíz cuadrada de dos, aproximadamente uno coma cuarenta y uno.',
        'Multiplica por raíz de dos, una y otra vez, y la extraña secuencia del anillo cae por sí sola: los números son potencias redondeadas de raíz de dos.',
        'El iris dentro del objetivo —láminas solapadas— recorre la escalera, abriendo y cerrando la pupila; las cámaras modernas subdividen la subida en tercios de paso.',
        'Y fija la dirección de viaje: número F pequeño, pupila ancha, torrente de luz; número F grande, pupila estrecha, hilillo.',
    ],
    [
        'La nitidez misma vive entre dos paredes, y el número F camina entre ellas.',
        'Hacia el extremo abierto, reinan las aberraciones: la pupila ancha admite los rayos de borde que un objetivo dobla peor, la mayoría de los objetivos blandos a plena abertura.',
        'Cierra, y los rayos supervivientes son los centrales, bien educados; la imagen se afila.',
        'Pero sigue cerrando y llega la difracción: el impuesto del episodio treinta y cinco.',
        'La pupila que se encoge extiende cada punto en un disco de Airy creciente, hasta que el disco, no el objetivo, fija la nitidez.',
        'Para los objetivos modernos, el punto dulce entre las paredes se sitúa cerca de F cinco coma seis a F ocho.',
        'Una última corrección: el número F supone que el vidrio deja pasar toda la luz que recoge, y el vidrio no lo hace.',
        'Cada superficie refleja unos pocos por ciento, el cuatro por ciento del episodio treinta y uno, que los recubrimientos del episodio cuarenta y nueve combaten hacia el uno, así que los objetivos entregan menos de lo prometido.',
        'Los objetivos de cine llevan un número corregido, el T-stop: el número F dividido por la raíz cuadrada de la transmitancia del objetivo.',
        'Un objetivo F dos que deja pasar tres cuartos de su luz es un T dos coma tres.',
        'El número F de tu ojo se desliza de la misma manera: de aproximadamente F dos en la oscuridad a aproximadamente F ocho al sol.',
        'La pupila es la abertura original.',
    ],
]

IT = [
    [
        "L'episodio sugli obiettivi ha definito il numero F in una riga: la lunghezza focale divisa per il diametro della pupilla d'ingresso — l'apertura attraverso cui la luce entra a fiotti.",
        "Cinquanta millimetri di focale dietro un'apertura di venticinque millimetri fanno un obiettivo F due.",
        "Perché riportare un rapporto, quando l'apertura ha una dimensione perfettamente valida in millimetri?",
        'Perché la dimensione da sola non dice nulla sulla fotografia.',
        'Guarda due obiettivi raccogliere luce.',
        'Un obiettivo da cento millimetri a F quattro ha una pupilla larga venticinque millimetri.',
        "Un obiettivo da duecento millimetri a F quattro ha una pupilla di quattro volte l'area, raccogliendo quattro volte la luce.",
        "Ma l'obiettivo più lungo dipinge anche la sua immagine due volte più alta e due volte più larga, spargendo quella luce su quattro volte il sensore.",
        'I due effetti si cancellano esattamente.',
        'Stesso numero F, stessa luminosità sul sensore, qualsiasi focale mai costruita.',
        "Quella cancellazione è il punto del numero: è raccolta di luce con la focale fattorizzata fuori — perché un'impostazione si trasferisce a ogni obiettivo.",
        'F due virgola otto è F due virgola otto su un telefono, un obiettivo da ritratto, o un telescopio.',
    ],
    [
        'I numeri di apertura sembrano arbitrari — uno, uno virgola quattro, due, due virgola otto, quattro, cinque virgola sei, otto, undici, sedici, ventidue — finché la macchina non si mostra.',
        "La luminosità al sensore cade con il quadrato del numero F, perché l'area della pupilla va come il suo diametro al quadrato: raddoppia il numero F e l'immagine diventa quattro volte più debole, non due.",
        "Così ogni gradino dimezza la luce — uno stop per gradino, in coppia con la scala dell'otturatore — poi ogni passo restringe il diametro della pupilla solo della radice quadrata di due, circa uno virgola quarantuno.",
        "Moltiplica per radice di due, ancora e ancora, e la strana sequenza dell'anello ne cade fuori: i numeri sono potenze arrotondate di radice di due.",
        "L'iride dentro l'obiettivo — lamelle sovrapposte — percorre la scala, aprendo e chiudendo la pupilla; le fotocamere moderne suddividono la salita in terzi di stop.",
        'E fissa la direzione del viaggio: numero F piccolo, pupilla larga, fiotto di luce; numero F grande, pupilla stretta, filo.',
    ],
    [
        'La nitidezza stessa vive tra due muri, e il numero F cammina tra loro.',
        "Verso l'estremità aperta, regnano le aberrazioni: la pupilla larga ammette i raggi di bordo che un obiettivo piega peggio, la maggior parte degli obiettivi morbida a tutta apertura.",
        "Chiudi, e i raggi sopravvissuti sono quelli centrali ben educati; l'immagine si affina.",
        "Ma continua a chiudere e arriva la diffrazione: la tassa dell'episodio trentacinque.",
        "La pupilla che si restringe allarga ogni punto in un disco di Airy crescente, finché il disco, non l'obiettivo, fissa la nitidezza.",
        'Per gli obiettivi moderni, il punto dolce tra i muri si situa vicino a F cinque virgola sei a F otto.',
        "Un'ultima correzione: il numero F presume che il vetro lasci passare tutta la luce che raccoglie, e il vetro non lo fa.",
        "Ogni superficie riflette i suoi pochi per cento, il quattro per cento dell'episodio trentuno, che i rivestimenti dell'episodio quarantanove combattono verso l'uno, così gli obiettivi consegnano meno di quanto promesso.",
        "Gli obiettivi da cinema portano un numero corretto, il T-stop: il numero F diviso per la radice quadrata della trasmittanza dell'obiettivo.",
        'Un obiettivo F due che lascia passare tre quarti della sua luce è un T due virgola tre.',
        'Il numero F del tuo occhio scivola allo stesso modo: da circa F due al buio a circa F otto al sole.',
        "La pupilla è l'apertura originale.",
    ],
]

PT_BR = [
    [
        'O episódio das lentes definiu o número f em uma linha: a distância focal dividida pelo diâmetro de sua pupila de entrada — a abertura pela qual a luz entra em torrente.',
        'Cinquenta milímetros de distância focal atrás de uma abertura de vinte e cinco milímetros é uma lente f/2.',
        'Por que relatar uma razão, quando a abertura tem um tamanho perfeitamente bom em milímetros?',
        'Porque o tamanho sozinho não diz nada sobre a fotografia.',
        'Observe duas lentes coletando luz.',
        'Uma lente de cem milímetros em f/4 tem uma pupila de vinte e cinco milímetros de largura.',
        'Uma lente de duzentos milímetros em f/4 tem uma pupila de quatro vezes a área, coletando quatro vezes a luz.',
        'Mas a lente mais longa também pinta sua imagem duas vezes mais alta e duas vezes mais larga, espalhando essa luz sobre quatro vezes o sensor.',
        'Os dois efeitos se cancelam exatamente.',
        'Mesmo número f, mesmo brilho no sensor, qualquer distância focal já fabricada.',
        'Esse cancelamento é o ponto do número: é coleta de luz com a distância focal fatorada para fora — por que um ajuste se transfere para cada lente.',
        'f/2.8 é f/2.8 em um telefone, uma lente de retrato ou um telescópio.',
    ],
    [
        'Os números de abertura parecem arbitrários — um, um vírgula quatro, dois, dois vírgula oito, quatro, cinco vírgula seis, oito, onze, dezesseis, vinte e dois — até a máquina se mostrar.',
        'O brilho no sensor cai com o quadrado do número f, porque a área da pupila vai como seu diâmetro ao quadrado: dobre o número f e a imagem fica quatro vezes mais escura, não duas.',
        'Então cada degrau reduz a luz pela metade — um stop por degrau, combinando com a escada do obturador — depois cada passo só encolhe o diâmetro da pupila pela raiz quadrada de dois, cerca de um vírgula quarenta e um.',
        'Multiplique por raiz de dois, de novo e de novo, e a estranha sequência do anel cai daí: os números são potências arredondadas de raiz de dois.',
        'A íris dentro da lente — lâminas sobrepostas — caminha pela escada, abrindo e fechando a pupila; as câmeras modernas subdividem a subida em terços de stop.',
        'E fixe a direção da viagem: número f pequeno, pupila larga, torrente de luz; número f grande, pupila estreita, filete.',
    ],
    [
        'A nitidez em si vive entre duas paredes, e o número f caminha entre elas.',
        'Em direção à extremidade aberta, as aberrações reinam: a pupila larga admite os raios de borda que uma lente dobra pior, a maioria das lentes suave totalmente aberta.',
        'Feche, e os raios sobreviventes são os centrais bem-comportados; a imagem afia.',
        'Mas continue fechando e a difração chega: o imposto do episódio trinta e cinco.',
        'A pupila que encolhe espalha cada ponto em um disco de Airy crescente, até que o disco, não a lente, defina a nitidez.',
        'Para lentes modernas, o ponto doce entre as paredes fica perto de f/5.6 a f/8.',
        'Uma última correção: o número f presume que o vidro deixa passar toda a luz que coleta, e o vidro não deixa.',
        'Cada superfície reflete seus poucos por cento, os quatro por cento do episódio trinta e um, que os revestimentos do episódio quarenta e nove combatem em direção a um, então as lentes entregam menos do que o prometido.',
        'As lentes de cinema vestem um número corrigido, o T-stop: o número f dividido pela raiz quadrada da transmitância da lente.',
        'Uma lente f/2 que deixa passar três quartos de sua luz é uma T2.3.',
        'O número f do seu olho desliza da mesma maneira: de cerca de f/2 no escuro a cerca de f/8 no sol.',
        'A pupila é a abertura original.',
    ],
]

PT_PT = [
    [
        'O episódio das objetivas definiu o número f numa linha: a distância focal dividida pelo diâmetro da sua pupila de entrada — a abertura pela qual a luz entra em torrente.',
        'Cinquenta milímetros de distância focal atrás de uma abertura de vinte e cinco milímetros é uma objetiva f/2.',
        'Por que relatar uma razão, quando a abertura tem um tamanho perfeitamente bom em milímetros?',
        'Porque o tamanho sozinho não diz nada sobre a fotografia.',
        'Observe duas objetivas a coletar luz.',
        'Uma objetiva de cem milímetros em f/4 tem uma pupila de vinte e cinco milímetros de largura.',
        'Uma objetiva de duzentos milímetros em f/4 tem uma pupila de quatro vezes a área, coletando quatro vezes a luz.',
        'Mas a objetiva mais longa também pinta a sua imagem duas vezes mais alta e duas vezes mais larga, espalhando essa luz sobre quatro vezes o sensor.',
        'Os dois efeitos cancelam-se exatamente.',
        'Mesmo número f, mesmo brilho no sensor, qualquer distância focal já fabricada.',
        'Esse cancelamento é o ponto do número: é coleta de luz com a distância focal fatorada para fora — por que um ajuste se transfere para cada objetiva.',
        'f/2.8 é f/2.8 num telefone, uma objetiva de retrato ou um telescópio.',
    ],
    [
        'Os números de abertura parecem arbitrários — um, um vírgula quatro, dois, dois vírgula oito, quatro, cinco vírgula seis, oito, onze, dezasseis, vinte e dois — até a máquina se mostrar.',
        'O brilho no sensor cai com o quadrado do número f, porque a área da pupila vai como o seu diâmetro ao quadrado: dobre o número f e a imagem fica quatro vezes mais escura, não duas.',
        'Então cada degrau reduz a luz para metade — um stop por degrau, combinando com a escada do obturador — depois cada passo só encolhe o diâmetro da pupila pela raiz quadrada de dois, cerca de um vírgula quarenta e um.',
        'Multiplique por raiz de dois, de novo e de novo, e a estranha sequência do anel cai daí: os números são potências arredondadas de raiz de dois.',
        'A íris dentro da objetiva — lâminas sobrepostas — caminha pela escada, abrindo e fechando a pupila; as câmaras modernas subdividem a subida em terços de stop.',
        'E fixe a direção da viagem: número f pequeno, pupila larga, torrente de luz; número f grande, pupila estreita, filete.',
    ],
    [
        'A nitidez em si vive entre duas paredes, e o número f caminha entre elas.',
        'Em direção à extremidade aberta, as aberrações reinam: a pupila larga admite os raios de borda que uma objetiva dobra pior, a maioria das objetivas suave totalmente aberta.',
        'Feche, e os raios sobreviventes são os centrais bem-comportados; a imagem afia.',
        'Mas continue a fechar e a difração chega: o imposto do episódio trinta e cinco.',
        'A pupila que encolhe espalha cada ponto num disco de Airy crescente, até que o disco, não a objetiva, defina a nitidez.',
        'Para objetivas modernas, o ponto doce entre as paredes fica perto de f/5.6 a f/8.',
        'Uma última correção: o número f presume que o vidro deixa passar toda a luz que coleta, e o vidro não deixa.',
        'Cada superfície reflete os seus poucos por cento, os quatro por cento do episódio trinta e um, que os revestimentos do episódio quarenta e nove combatem em direção a um, logo as objetivas entregam menos do que o prometido.',
        'As objetivas de cinema vestem um número corrigido, o T-stop: o número f dividido pela raiz quadrada da transmitância da objetiva.',
        'Uma objetiva f/2 que deixa passar três quartos da sua luz é uma T2.3.',
        'O número f do seu olho desliza da mesma maneira: de cerca de f/2 no escuro a cerca de f/8 no sol.',
        'A pupila é a abertura original.',
    ],
]

ZH = [
    [
        '镜头那一集用一行定义了 f 数：焦距除以入瞳的直径——光涌入的开口。',
        '五十毫米焦距配二十五毫米的开口，就是一支 f/2 镜头。',
        '当开口在毫米上有完全合适的大小时，为什么要报告一个比率？',
        '因为单凭大小对照片什么也说明不了。',
        '看两支镜头收集光。',
        '一支一百毫米 f/4 镜头有一个二十五毫米宽的瞳孔。',
        '一支二百毫米 f/4 镜头有一个四倍面积的瞳孔，收集四倍的光。',
        '但更长的镜头也把它的图像画得高两倍、宽两倍，把那份光铺在四倍的传感器上。',
        '两个效应恰好抵消。',
        '相同的 f 数，传感器上相同的亮度，任何曾经制造过的焦距都是如此。',
        '这种抵消正是这个数字的要点：它是把焦距因子除掉的集光能力——为什么一个设置能转移到每一支镜头上。',
        'f/2.8 在手机、肖像镜头或望远镜上都是 f/2.8。',
    ],
    [
        '光圈数字看起来任意——一、一点四、二、二点八、四、五点六、八、十一、十六、二十二——直到机器显现出来。',
        '传感器上的亮度随 f 数的平方而下降，因为瞳孔的面积随其直径的平方变化：f 数加倍，图像变暗四倍，而不是两倍。',
        '所以每一级都把光减半——每级一个档，与快门的梯子匹配——然后每一步只能把瞳孔直径缩小二的平方根，约一点四一。',
        '乘以根号二，一次又一次，环上奇怪的序列便掉出来：这些数字是根号二的圆整幂。',
        '镜头内部的光圈——重叠的叶片——走这架梯子，打开和关闭瞳孔；现代相机把攀登细分为三分之一档。',
        '并固定行进的方向：f 数小，瞳孔宽，光如洪流；f 数大，瞳孔窄，细流。',
    ],
    [
        '锐度本身生活在两堵墙之间，f 数在它们之间行走。',
        '朝向开放的一端，像差统治：宽瞳孔接纳镜头弯曲得最差的边缘光线，大多数镜头在全开时柔和。',
        '收小，存活的光线是行为良好的中央光线；画面变锐。',
        '但继续收小，衍射到达：第三十五集的税。',
        '收缩的瞳孔把每个点展开成一个增长的艾里斑，直到圆盘、而不是镜头，决定锐度。',
        '对现代镜头来说，两堵墙之间的甜点位于 f/5.6 到 f/8 附近。',
        '最后一个修正：f 数假设玻璃让它收集的光全部通过，而玻璃不然。',
        '每个表面都反射它的百分之几，第三十一集的百分之四，第四十九集的镀膜把它打向百分之一，所以镜头交付的比承诺的要少。',
        '电影镜头佩戴一个修正过的数字，T 档：f 数除以镜头透射率的平方根。',
        '一支通过其四分之三光量的 f/2 镜头就是 T2.3。',
        '你眼睛的 f 数以同样的方式滑动：从黑暗中约 f/2 到阳光下约 f/8。',
        '瞳孔是最初的光圈。',
    ],
]

PA = [
    [
        'ਲੈਂਜ਼ ਐਪੀਸੋਡ ਨੇ ਐਫ-ਨੰਬਰ ਨੂੰ ਇੱਕ ਲਾਈਨ ਵਿੱਚ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ: ਫੋਕਲ ਲੰਬਾਈ ਨੂੰ ਪ੍ਰਵੇਸ਼ ਪੁਤਲੀ ਦੇ ਵਿਆਸ ਨਾਲ ਭਾਗ ਕੀਤਾ ਹੋਇਆ — ਉਹ ਖੁੱਲ੍ਹਣ ਜਿਸ ਵਿੱਚੋਂ ਰੋਸ਼ਨੀ ਵਗਦੀ ਹੈ।',
        'ਪੰਜਾਹ ਮਿਲੀਮੀਟਰ ਫੋਕਲ ਲੰਬਾਈ ਪੱਚੀ ਮਿਲੀਮੀਟਰ ਖੁੱਲ੍ਹਣ ਦੇ ਪਿੱਛੇ ਇੱਕ ਐਫ/2 ਲੈਂਜ਼ ਹੈ।',
        'ਇੱਕ ਅਨੁਪਾਤ ਕਿਉਂ ਦੱਸੋ, ਜਦੋਂ ਖੁੱਲ੍ਹਣ ਦਾ ਮਿਲੀਮੀਟਰਾਂ ਵਿੱਚ ਪੂਰੀ ਤਰ੍ਹਾਂ ਚੰਗਾ ਆਕਾਰ ਹੈ?',
        'ਕਿਉਂਕਿ ਆਕਾਰ ਇਕੱਲਾ ਫੋਟੋ ਬਾਰੇ ਕੁਝ ਨਹੀਂ ਦੱਸਦਾ।',
        'ਦੋ ਲੈਂਜ਼ਾਂ ਨੂੰ ਰੋਸ਼ਨੀ ਇਕੱਠੀ ਕਰਦੇ ਵੇਖੋ।',
        "ਇੱਕ ਸੌ ਮਿਲੀਮੀਟਰ ਲੈਂਜ਼ ਐਫ/4 'ਤੇ ਪੱਚੀ ਮਿਲੀਮੀਟਰ ਚੌੜੀ ਪੁਤਲੀ ਰੱਖਦਾ ਹੈ।",
        "ਇੱਕ ਦੋ ਸੌ ਮਿਲੀਮੀਟਰ ਲੈਂਜ਼ ਐਫ/4 'ਤੇ ਚਾਰ ਗੁਣਾ ਖੇਤਰ ਵਾਲੀ ਪੁਤਲੀ ਰੱਖਦਾ ਹੈ, ਚਾਰ ਗੁਣਾ ਰੋਸ਼ਨੀ ਇਕੱਠੀ ਕਰਦਾ ਹੋਇਆ।",
        "ਪਰ ਲੰਬਾ ਲੈਂਜ਼ ਆਪਣੀ ਤਸਵੀਰ ਨੂੰ ਦੋ ਗੁਣਾ ਉੱਚਾ ਅਤੇ ਦੋ ਗੁਣਾ ਚੌੜਾ ਵੀ ਰੰਗਦਾ ਹੈ, ਉਸ ਰੋਸ਼ਨੀ ਨੂੰ ਚਾਰ ਗੁਣਾ ਸੈਂਸਰ 'ਤੇ ਫੈਲਾਉਂਦਾ ਹੋਇਆ।",
        'ਦੋਵੇਂ ਅਸਰ ਬਿਲਕੁਲ ਰੱਦ ਹੋ ਜਾਂਦੇ ਹਨ।',
        "ਉਹੀ ਐਫ-ਨੰਬਰ, ਸੈਂਸਰ 'ਤੇ ਉਹੀ ਚਮਕ, ਕੋਈ ਵੀ ਫੋਕਲ ਲੰਬਾਈ ਜੋ ਕਦੇ ਬਣਾਈ ਗਈ ਹੋਵੇ।",
        "ਉਹ ਰੱਦ ਹੋਣਾ ਹੀ ਨੰਬਰ ਦਾ ਮੁੱਦਾ ਹੈ: ਇਹ ਫੋਕਲ ਲੰਬਾਈ ਨੂੰ ਬਾਹਰ ਕੱਢ ਕੇ ਰੋਸ਼ਨੀ-ਇਕੱਠ ਹੈ — ਕਿਉਂ ਇੱਕ ਸੈਟਿੰਗ ਹਰ ਲੈਂਜ਼ 'ਤੇ ਤਬਦੀਲ ਹੋ ਜਾਂਦੀ ਹੈ।",
        "ਐਫ/2.8 ਇੱਕ ਫੋਨ, ਇੱਕ ਪੋਰਟਰੇਟ ਲੈਂਜ਼, ਜਾਂ ਇੱਕ ਦੂਰਬੀਨ 'ਤੇ ਐਫ/2.8 ਹੀ ਹੈ।",
    ],
    [
        'ਅਪਰਚਰ ਨੰਬਰ ਆਪਹੁਦਰੇ ਲੱਗਦੇ ਹਨ — ਇੱਕ, ਇੱਕ ਦਸ਼ਮਲਵ ਚਾਰ, ਦੋ, ਦੋ ਦਸ਼ਮਲਵ ਅੱਠ, ਚਾਰ, ਪੰਜ ਦਸ਼ਮਲਵ ਛੇ, ਅੱਠ, ਗਿਆਰਾਂ, ਸੋਲਾਂ, ਬਾਈ — ਜਦੋਂ ਤੱਕ ਮਸ਼ੀਨ ਨਹੀਂ ਦਿਖਦੀ।',
        "ਸੈਂਸਰ 'ਤੇ ਚਮਕ ਐਫ-ਨੰਬਰ ਦੇ ਵਰਗ ਨਾਲ ਡਿੱਗਦੀ ਹੈ, ਕਿਉਂਕਿ ਪੁਤਲੀ ਦਾ ਖੇਤਰ ਇਸ ਦੇ ਵਿਆਸ ਦੇ ਵਰਗ ਵਜੋਂ ਜਾਂਦਾ ਹੈ: ਐਫ-ਨੰਬਰ ਨੂੰ ਦੁੱਗਣਾ ਕਰੋ ਅਤੇ ਤਸਵੀਰ ਚਾਰ ਗੁਣਾ ਮੱਧਮ ਹੋ ਜਾਂਦੀ ਹੈ, ਦੋ ਨਹੀਂ।",
        'ਇਸ ਲਈ ਹਰ ਪੌੜੀ ਰੋਸ਼ਨੀ ਨੂੰ ਅੱਧਾ ਕਰਦੀ ਹੈ — ਪ੍ਰਤੀ ਪੌੜੀ ਇੱਕ ਸਟਾਪ, ਸ਼ਟਰ ਦੀ ਪੌੜੀ ਨਾਲ ਮੇਲ ਖਾਂਦੀ — ਫਿਰ ਹਰ ਕਦਮ ਸਿਰਫ਼ ਪੁਤਲੀ ਦੇ ਵਿਆਸ ਨੂੰ ਦੋ ਦੇ ਵਰਗਮੂਲ ਨਾਲ ਸੁੰਗੋੜ ਸਕਦਾ ਹੈ, ਲਗਭਗ ਇੱਕ ਦਸ਼ਮਲਵ ਚਾਰ ਇੱਕ।',
        'ਦੋ ਦੇ ਵਰਗਮੂਲ ਨਾਲ ਗੁਣਾ ਕਰੋ, ਵਾਰ-ਵਾਰ, ਅਤੇ ਰਿੰਗ ਦਾ ਅਜੀਬ ਕ੍ਰਮ ਬਾਹਰ ਆ ਜਾਂਦਾ ਹੈ: ਨੰਬਰ ਦੋ ਦੇ ਵਰਗਮੂਲ ਦੀਆਂ ਗੋਲ ਕੀਤੀਆਂ ਘਾਤਾਂ ਹਨ।',
        "ਲੈਂਜ਼ ਦੇ ਅੰਦਰ ਆਇਰਿਸ — ਓਵਰਲੈਪਿੰਗ ਬਲੇਡ — ਪੌੜੀ 'ਤੇ ਚੱਲਦਾ ਹੈ, ਪੁਤਲੀ ਨੂੰ ਖੋਲ੍ਹਦਾ ਅਤੇ ਬੰਦ ਕਰਦਾ ਹੋਇਆ; ਆਧੁਨਿਕ ਕੈਮਰੇ ਚੜ੍ਹਾਈ ਨੂੰ ਤੀਜੇ-ਸਟਾਪਾਂ ਵਿੱਚ ਵੰਡਦੇ ਹਨ।",
        'ਅਤੇ ਸਫ਼ਰ ਦੀ ਦਿਸ਼ਾ ਤੈਅ ਕਰੋ: ਛੋਟਾ ਐਫ-ਨੰਬਰ, ਚੌੜੀ ਪੁਤਲੀ, ਰੋਸ਼ਨੀ ਦਾ ਹੜ੍ਹ; ਵੱਡਾ ਐਫ-ਨੰਬਰ, ਤੰਗ ਪੁਤਲੀ, ਪਤਲੀ ਧਾਰ।',
    ],
    [
        'ਤਿੱਖਾਪਨ ਖੁਦ ਦੋ ਕੰਧਾਂ ਵਿਚਕਾਰ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਐਫ-ਨੰਬਰ ਇਨ੍ਹਾਂ ਵਿਚਕਾਰ ਚੱਲਦਾ ਹੈ।',
        "ਖੁੱਲ੍ਹੇ ਸਿਰੇ ਵੱਲ, ਵਿਗਾੜ ਰਾਜ ਕਰਦੇ ਹਨ: ਚੌੜੀ ਪੁਤਲੀ ਉਨ੍ਹਾਂ ਕਿਨਾਰੇ ਕਿਰਨਾਂ ਨੂੰ ਸਵੀਕਾਰ ਕਰਦੀ ਹੈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਲੈਂਜ਼ ਸਭ ਤੋਂ ਮਾੜਾ ਮੋੜਦਾ ਹੈ, ਜ਼ਿਆਦਾਤਰ ਲੈਂਜ਼ ਪੂਰੀ ਤਰ੍ਹਾਂ ਖੁੱਲ੍ਹੇ ਹੋਣ 'ਤੇ ਨਰਮ ਹੁੰਦੇ ਹਨ।",
        'ਬੰਦ ਕਰੋ, ਅਤੇ ਬਚੀਆਂ ਕਿਰਨਾਂ ਚੰਗੀ ਤਰ੍ਹਾਂ ਵਿਵਹਾਰ ਕਰਨ ਵਾਲੀਆਂ ਕੇਂਦਰੀ ਕਿਰਨਾਂ ਹਨ; ਤਸਵੀਰ ਤਿੱਖੀ ਹੋ ਜਾਂਦੀ ਹੈ।',
        'ਪਰ ਬੰਦ ਕਰਦੇ ਰਹੋ ਅਤੇ ਵਿਵਰਤਨ ਆ ਜਾਂਦਾ ਹੈ: ਐਪੀਸੋਡ ਪੈਂਤੀ ਦਾ ਟੈਕਸ।',
        'ਸੁੰਗੜਦੀ ਪੁਤਲੀ ਹਰ ਬਿੰਦੂ ਨੂੰ ਇੱਕ ਵਧਦੀ ਏਅਰੀ ਡਿਸਕ ਵਿੱਚ ਫੈਲਾਉਂਦੀ ਹੈ, ਜਦੋਂ ਤੱਕ ਡਿਸਕ, ਲੈਂਜ਼ ਨਹੀਂ, ਤਿੱਖਾਪਨ ਤੈਅ ਕਰਦੀ ਹੈ।',
        'ਆਧੁਨਿਕ ਲੈਂਜ਼ਾਂ ਲਈ, ਕੰਧਾਂ ਵਿਚਕਾਰ ਮਿੱਠਾ ਸਥਾਨ ਐਫ/5.6 ਤੋਂ ਐਫ/8 ਦੇ ਨੇੜੇ ਬੈਠਦਾ ਹੈ।',
        'ਇੱਕ ਆਖਰੀ ਸੋਧ: ਐਫ-ਨੰਬਰ ਮੰਨਦਾ ਹੈ ਕਿ ਸ਼ੀਸ਼ਾ ਉਹ ਸਾਰੀ ਰੋਸ਼ਨੀ ਲੰਘਣ ਦਿੰਦਾ ਹੈ ਜੋ ਇਹ ਇਕੱਠੀ ਕਰਦਾ ਹੈ, ਅਤੇ ਸ਼ੀਸ਼ਾ ਨਹੀਂ ਦਿੰਦਾ।',
        'ਹਰ ਸਤਹ ਆਪਣੇ ਕੁਝ ਪ੍ਰਤੀਸ਼ਤ ਪਰਾਵਰਤਿਤ ਕਰਦੀ ਹੈ, ਐਪੀਸੋਡ ਇਕੱਤੀ ਦੇ ਚਾਰ ਪ੍ਰਤੀਸ਼ਤ, ਜਿਨ੍ਹਾਂ ਨਾਲ ਐਪੀਸੋਡ ਉਣੰਜਾ ਦੀਆਂ ਕੋਟਿੰਗਾਂ ਇੱਕ ਵੱਲ ਲੜਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਲੈਂਜ਼ ਵਾਅਦੇ ਨਾਲੋਂ ਘੱਟ ਦਿੰਦੇ ਹਨ।',
        'ਸਿਨੇਮਾ ਲੈਂਜ਼ ਇੱਕ ਸੋਧਿਆ ਨੰਬਰ ਪਹਿਨਦੇ ਹਨ, ਟੀ-ਸਟਾਪ: ਐਫ-ਨੰਬਰ ਨੂੰ ਲੈਂਜ਼ ਦੀ ਪਾਰਗਮਤਾ ਦੇ ਵਰਗਮੂਲ ਨਾਲ ਭਾਗ ਕੀਤਾ ਹੋਇਆ।',
        'ਇੱਕ ਐਫ/2 ਲੈਂਜ਼ ਜੋ ਆਪਣੀ ਰੋਸ਼ਨੀ ਦਾ ਤਿੰਨ-ਚੌਥਾਈ ਲੰਘਣ ਦਿੰਦਾ ਹੈ ਉਹ ਟੀ2.3 ਹੈ।',
        'ਤੁਹਾਡੀ ਅੱਖ ਦਾ ਐਫ-ਨੰਬਰ ਉਸੇ ਤਰ੍ਹਾਂ ਸਰਕਦਾ ਹੈ: ਹਨੇਰੇ ਵਿੱਚ ਲਗਭਗ ਐਫ/2 ਤੋਂ ਧੁੱਪ ਵਿੱਚ ਲਗਭਗ ਐਫ/8 ਤੱਕ।',
        'ਪੁਤਲੀ ਮੂਲ ਅਪਰਚਰ ਹੈ।',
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
        with open(os.path.join(SUBS, f"f-number.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "f-number.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'A Ratio, Because Brightness Is a Ratio',
              2: 'The Ladder of Square Roots of Two',
              3: 'Two Walls, and the Tax the Glass Collects'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is an F-Number? ({NAMES[lang]})",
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
