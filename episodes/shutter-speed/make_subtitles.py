"""Subtitles for the Shutter Speed episode — What is Shutter Speed?

Created Dec 20, 2026, with the episode (Ep53 of the 88-episode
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

Outputs: subtitles/shutter-speed.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/shutter-speed.en.studio.srt (English, pre-shifted by the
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




FR = [["L'épisode sur l'exposition a mis trois commandes sur la table et a tarifé l'obturateur en un seul mot : "
  'le mouvement.',
  'Cet épisode paie ce mot en entier.',
  "Une vitesse d'obturation n'est pas vraiment une vitesse.",
  "C'est une durée — combien de temps le film ou le capteur reste ouvert à la lumière.",
  'À un bout, les temps sont des secondes : une, deux, quatre, huit.',
  "À l'autre bout, les fractions deviennent si petites que le cadran cesse de les écrire en fractions : un "
  'affichage à cent vingt-cinq signifie un cent vingt-cinquième de seconde, et les nombres nus grimpent — '
  "deux cinquante, cinq cents, mille — jusqu'à huit mille, un huit millième de seconde sur un obturateur "
  'mécanique, les obturateurs électroniques allant plus loin.',
  "L'échelle est la monnaie du système d'exposition : chaque pas double ou divise le temps par deux, un cran "
  'par pas.',
  'Les échelons sont arrondis pour le cadran — le cent vingt-cinq est un cent vingt-huitième — mais le '
  "doublement est exact, rendant l'obturateur et l'ouverture interchangeables : un cran est un cran."],
 ['Trois machines prennent ce temps.',
  "Le classique est l'obturateur à rideaux : deux rideaux devant le capteur.",
  "Le premier rideau s'ouvre et le second suit pour fermer.",
  'Aux vitesses lentes, le cadre reste entièrement ouvert entre la traversée des rideaux.',
  "Aux vitesses rapides, il n'y a pas de tel moment : le second rideau part avant l'arrivée du premier, et "
  "l'exposition se fait à travers une fente qui voyage le long du cadre.",
  'Chaque point reçoit le temps réglé, peint bande par bande pendant que les rideaux traversent.',
  "L'obturateur central vit dans l'objectif : un anneau de fines lamelles qui s'ouvre et se ferme comme un "
  'iris, exposant tout le cadre en un seul instant.',
  "Son prix est le haut de l'échelle : la plupart s'arrêtent près d'un cinq centième, les lamelles s'ouvrant "
  "et se fermant à l'intérieur du temps qu'elles mesurent.",
  "La troisième machine n'a aucune pièce mobile.",
  'Un obturateur électronique allume le capteur et le lit ligne par ligne — silencieux, et capable '
  "d'atteindre les temps les plus courts du cadran.",
  "Mais ligne par ligne n'est pas tout d'un coup, et cet écart a droit à son propre épisode."],
 ['Le premier bord qui mord en retour est le flash.',
  'Un éclair de flash dure un millième de seconde ou moins, il doit donc partir pendant que tout le cadre '
  'est découvert.',
  'Sur un appareil à rideaux, ce plafond : la vitesse de synchronisation, le réglage entièrement ouvert le '
  "plus rapide — autour d'un deux centième à un deux cent cinquantième de seconde.",
  "Un obturateur central, son cadre entier ouvert d'un coup, n'a pas de tel plafond.",
  'Photographiez plus vite, la fente laisse le cadre en partie sombre — à moins que le flash ne pulse à '
  'travers, à un coût élevé en puissance.',
  'Le second bord est plus silencieux.',
  "L'épisode sur l'exposition a énoncé la réciprocité comme une loi : la luminosité fois le temps, le "
  'produit est tout.',
  'Sur film, aux extrêmes, la loi échoue.',
  "Étirez le temps en secondes et les photons arrivent trop épars : les grains d'image latente s'estompent "
  'avant que le photon suivant puisse les fixer en place.',
  "Schwarzschild l'a mesuré en dix-huit cent quatre-vingt-dix-neuf ; des tables de correction ont suivi.",
  "Les capteurs n'échouent pas ainsi ; leurs longues expositions paient en chaleur et en bruit.",
  "L'obturateur semblait la commande simple.",
  "C'est celle qui décide ce que le temps fait à une image."]]
ES = [['El episodio de la exposición puso tres controles sobre la mesa y tasó el obturador en una sola palabra: '
  'movimiento.',
  'Este episodio paga esa palabra por completo.',
  'Una velocidad de obturación no es realmente una velocidad.',
  'Es una duración — cuánto tiempo la película o el sensor queda abierto a la luz.',
  'En un extremo los tiempos son segundos: uno, dos, cuatro, ocho.',
  'En el otro extremo las fracciones se hacen tan pequeñas que el dial deja de escribirlas como fracciones: '
  'una pantalla que marca ciento veinticinco significa un ciento veinticincoavo de segundo, y los números '
  'desnudos suben — doscientos cincuenta, quinientos, mil — hasta ocho mil, un ocho milésimo de segundo en '
  'un obturador mecánico, y los obturadores electrónicos llegan más lejos.',
  'La escalera es la moneda del sistema de exposición: cada paso duplica o reduce a la mitad el tiempo, un '
  'paso por escalón.',
  'Los peldaños están redondeados para el dial — el ciento veinticinco es un ciento veintiochoavo — pero la '
  'duplicación es exacta, haciendo intercambiables el obturador y la apertura: un paso es un paso.'],
 ['Tres máquinas toman ese tiempo.',
  'El clásico es el obturador de cortinillas: dos cortinas delante del sensor.',
  'La primera cortina se abre y la segunda la sigue para cerrar.',
  'A velocidades lentas el encuadre queda totalmente abierto entre el cruce de las cortinas.',
  'A velocidades rápidas no hay tal momento: la segunda cortina parte antes de que la primera haya llegado, '
  'y la exposición ocurre a través de una rendija que viaja a través del encuadre.',
  'Cada punto recibe el tiempo marcado, pintado franja a franja mientras las cortinas cruzan.',
  'El obturador central vive en el objetivo: un anillo de láminas finas que se abre y se cierra como un '
  'iris, exponiendo todo el encuadre en un solo instante.',
  'Su precio es el extremo superior: la mayoría se detiene cerca de un quinientosavo, con las láminas '
  'abriéndose y cerrándose dentro del tiempo que miden.',
  'La tercera máquina no tiene piezas móviles.',
  'Un obturador electrónico enciende el sensor y lo lee línea por línea — silencioso, y capaz de alcanzar '
  'los tiempos más cortos del dial.',
  'Pero línea por línea no es todo a la vez, y esa brecha se gana un episodio propio.'],
 ['El primer borde que muerde de vuelta es el flash.',
  'Un destello de flash dura una milésima de segundo o menos, así que debe dispararse mientras todo el '
  'encuadre está descubierto.',
  'En una cámara de cortinillas, ese techo: la velocidad de sincronización, el ajuste totalmente abierto más '
  'rápido — alrededor de un doscientosavo a un doscientoscincuentaavo de segundo.',
  'Un obturador central, con todo su encuadre abierto a la vez, no tiene tal techo.',
  'Dispara más rápido, la rendija deja el encuadre en parte a oscuras — a menos que el flash pulse a través, '
  'a un coste elevado en potencia.',
  'El segundo borde es más silencioso.',
  'El episodio de la exposición enunció la reciprocidad como una ley: brillo por tiempo, el producto lo es '
  'todo.',
  'En película, en los extremos, la ley falla.',
  'Estira el tiempo a segundos y los fotones llegan demasiado dispersos: las motas de imagen latente se '
  'desvanecen antes de que el siguiente fotón pueda fijarlas en su sitio.',
  'Schwarzschild lo midió en mil ochocientos noventa y nueve; siguieron las tablas de corrección.',
  'Los sensores no fallan así; sus exposiciones largas pagan en calor y ruido.',
  'El obturador parecía el control simple.',
  'Es el que decide qué le hace el tiempo a una imagen.']]
IT = [["L'episodio sull'esposizione ha messo tre controlli sul tavolo e ha prezzato l'otturatore in una sola "
  'parola: movimento.',
  'Questo episodio paga quella parola per intero.',
  'Una velocità di otturazione non è davvero una velocità.',
  'È una durata — per quanto tempo la pellicola o il sensore resta aperto alla luce.',
  "A un'estremità i tempi sono secondi: uno, due, quattro, otto.",
  "All'altra estremità le frazioni diventano così piccole che il quadrante smette di scriverle come "
  'frazioni: un display che segna centoventicinque significa un centoventicinquesimo di secondo, e i numeri '
  'nudi salgono — duecentocinquanta, cinquecento, mille — fino a ottomila, un ottomillesimo di secondo su un '
  'otturatore meccanico, con gli otturatori elettronici che arrivano oltre.',
  'La scala è la valuta del sistema di esposizione: ogni passo raddoppia o dimezza il tempo, uno stop per '
  'passo.',
  'I gradini sono arrotondati per il quadrante — il centoventicinque è un centoventottesimo — ma il '
  'raddoppio è esatto, rendendo otturatore e diaframma intercambiabili: uno stop è uno stop.'],
 ['Tre macchine prendono quel tempo.',
  "Il classico è l'otturatore a tendine: due tendine davanti al sensore.",
  'La prima tendina si apre e la seconda la segue per chiudere.',
  "Alle velocità lente l'inquadratura resta del tutto aperta tra l'attraversamento delle tendine.",
  "Alle velocità rapide non c'è un tale momento: la seconda tendina parte prima che la prima sia arrivata, e "
  "l'esposizione avviene attraverso una fessura che viaggia lungo l'inquadratura.",
  'Ogni punto riceve il tempo impostato, dipinto striscia per striscia mentre le tendine attraversano.',
  "L'otturatore centrale vive nell'obiettivo: un anello di lamelle sottili che si apre e si chiude a iride, "
  "esponendo l'intera inquadratura in un solo istante.",
  "Il suo prezzo è l'estremità superiore: la maggior parte si ferma vicino a un cinquecentesimo, con le "
  'lamelle che si aprono e si chiudono entro il tempo che misurano.',
  'La terza macchina non ha parti mobili.',
  'Un otturatore elettronico accende il sensore e lo legge riga per riga — silenzioso, e capace di '
  'raggiungere i tempi più brevi del quadrante.',
  'Ma riga per riga non è tutto in una volta, e quel divario si merita un episodio tutto suo.'],
 ['Il primo bordo che morde di rimando è il flash.',
  "Un lampo dura un millesimo di secondo o meno, quindi deve scattare mentre l'intera inquadratura è "
  'scoperta.',
  "Su una fotocamera a tendine, quel soffitto: la velocità di sincronizzazione, l'impostazione a tutta "
  'apertura più rapida — intorno a un duecentesimo a un duecentocinquantesimo di secondo.',
  "Un otturatore centrale, con l'intera inquadratura aperta in una volta, non ha un tale soffitto.",
  "Scatta più veloce, la fessura lascia l'inquadratura in parte al buio — a meno che il flash non pulsi "
  'attraverso, a un costo ripido in potenza.',
  'Il secondo bordo è più silenzioso.',
  "L'episodio sull'esposizione ha enunciato la reciprocità come una legge: luminosità per tempo, il prodotto "
  'è tutto.',
  'Su pellicola, agli estremi, la legge fallisce.',
  'Allunga il tempo in secondi e i fotoni arrivano troppo radi: le macchioline di immagine latente '
  'svaniscono prima che il fotone successivo possa fissarle al loro posto.',
  'Schwarzschild lo misurò nel milleottocentonovantanove; seguirono le tabelle di correzione.',
  'I sensori non falliscono così; le loro lunghe esposizioni pagano in calore e rumore.',
  "L'otturatore sembrava il controllo semplice.",
  "È quello che decide che cosa il tempo fa a un'immagine."]]

PT_BR = [['O episódio da exposição colocou três controles na mesa e precificou o obturador numa única palavra: '
  'movimento.',
  'Este episódio paga essa palavra por inteiro.',
  'Uma velocidade do obturador não é bem uma velocidade.',
  'É uma duração — por quanto tempo o filme ou o sensor fica aberto à luz.',
  'Numa ponta, os tempos são segundos: um, dois, quatro, oito.',
  'Na outra ponta, as frações ficam tão pequenas que o seletor para de escrevê-las como frações: um visor '
  'marcando cento e vinte e cinco significa um cento e vinte e cinco avos de segundo, e os números nus sobem '
  '— duzentos e cinquenta, quinhentos, mil — até oito mil, um oito mil avos de segundo num obturador '
  'mecânico, com obturadores eletrônicos indo além.',
  'A escada é a moeda do sistema de exposição: cada degrau dobra ou corta o tempo pela metade, um ponto por '
  'degrau.',
  'Os degraus são arredondados para o seletor — o cento e vinte e cinco é um cento e vinte e oito avos — mas '
  'a dobra é exata, tornando obturador e abertura intercambiáveis: um ponto é um ponto.'],
 ['Três máquinas tomam esse tempo.',
  'O clássico é o obturador de cortina: duas cortinas diante do sensor.',
  'A primeira cortina abre e a segunda a segue para fechar.',
  'Em velocidades lentas, o quadro fica totalmente aberto entre a travessia das cortinas.',
  'Em velocidades rápidas, não há esse momento: a segunda cortina parte antes de a primeira chegar, e a '
  'exposição acontece através de uma fenda que viaja pelo quadro.',
  'Cada ponto recebe o tempo marcado, pintado faixa a faixa enquanto as cortinas atravessam.',
  'O obturador central vive na lente: um anel de lâminas finas que abre e fecha como uma íris, expondo o '
  'quadro inteiro num único instante.',
  'Seu preço é o topo da escala: a maioria para perto de um quinhentos avos, com as lâminas abrindo e '
  'fechando dentro do tempo que medem.',
  'A terceira máquina não tem peças móveis.',
  'Um obturador eletrônico liga o sensor e o lê linha por linha — silencioso, e capaz de alcançar os tempos '
  'mais curtos do seletor.',
  'Mas linha por linha não é tudo de uma vez, e essa lacuna ganha um episódio só dela.'],
 ['A primeira borda que morde de volta é o flash.',
  'Um disparo de flash dura um milésimo de segundo ou menos, então precisa disparar enquanto o quadro '
  'inteiro está descoberto.',
  'Numa câmera de cortina, esse teto: a velocidade de sincronismo, o ajuste totalmente aberto mais rápido — '
  'em torno de um duzentos avos a um duzentos e cinquenta avos de segundo.',
  'Um obturador central, com o quadro inteiro aberto de uma vez, não tem esse teto.',
  'Fotografe mais rápido, a fenda deixa o quadro em parte escuro — a menos que o flash pulse através dela, a '
  'um custo alto em potência.',
  'A segunda borda é mais silenciosa.',
  'O episódio da exposição enunciou a reciprocidade como uma lei: brilho vezes tempo, o produto é tudo.',
  'Em filme, nos extremos, a lei falha.',
  'Estique o tempo para segundos e os fótons chegam esparsos demais: os pontos de imagem latente desvanecem '
  'antes que o próximo fóton possa fixá-los no lugar.',
  'Schwarzschild mediu isso em mil oitocentos e noventa e nove; vieram então as tabelas de correção.',
  'Sensores não falham assim; suas exposições longas pagam em calor e ruído.',
  'O obturador parecia o controle simples.',
  'É o que decide o que o tempo faz com uma imagem.']]
PT_PT = [[s.replace("eletrônicos", "eletrónicos").replace("eletrônico", "eletrónico").replace("fotômetro", "fotómetro") for s in beat] for beat in PT_BR]
ZH = [['曝光那一集把三个控制摆上桌面，只用一个词给快门定了价：运动。',
  '这一集把那个词兑现到底。',
  '快门速度其实并不是一种速度。',
  '它是一段时间长度——胶片或传感器向光敞开多久。',
  '在一端，时间以秒计：一、二、四、八。',
  '在另一端，分数小到刻度盘不再把它们写成分数：显示为一百二十五，意思是一百二十五分之一秒，裸数字一路攀升——二百五、五百、一千——直到八千，机械快门的八千分之一秒，电子快门还能更远。',
  '这架梯子是曝光系统的货币：每一步都让时间翻倍或减半，每步一个挡。',
  '梯级是为刻度盘取整的——那个一百二十五是一个一百二十八分之一——但翻倍是精确的，让快门与光圈可以互换：一个挡就是一个挡。'],
 ['有三台机器来取这段时间。',
  '经典的是焦平面快门：传感器前面的两片帘幕。',
  '第一片帘幕打开，第二片随后关上。',
  '在慢速下，画面在帘幕穿越之间完全敞开。',
  '在快速下，没有这样的时刻：第二片在第一片到达之前就已出发，曝光透过一条横贯画面的狭缝进行。',
  '每一点都得到所拨的时间，在帘幕穿越时被一条条地绘成。',
  '叶片快门住在镜头里：一圈薄叶片如虹膜般开合，在一个瞬间曝光整个画面。',
  '它的代价是上限：大多数止步于五百分之一左右，叶片在它们所测量的时间之内开合。',
  '第三台机器没有运动部件。',
  '电子快门接通传感器并逐行读出——安静，并且能达到刻度盘上最短的时间。',
  '但逐行并不是同时，而那道间隙值得单独一集。'],
 ['第一个反咬回来的边缘是闪光灯。',
  '一次闪光持续千分之一秒或更短，所以它必须在整个画面都未被遮挡时触发。',
  '在焦平面相机上，那个上限：同步速度，即最快的全开设置——大约在二百分之一到二百五十分之一秒之间。',
  '叶片快门整个画面同时敞开，没有这样的上限。',
  '拍得更快，狭缝会让画面部分变暗——除非闪光灯以脉冲方式穿过它，代价是功率的大幅损失。',
  '第二个边缘更安静。',
  '曝光那一集把互易律陈述为一条定律：亮度乘以时间，乘积就是一切。',
  '在胶片上，在极端处，这条定律失效。',
  '把时间拉长到秒，光子到达得太稀疏：潜像的斑点在下一个光子能把它们固定在原地之前就消退了。',
  '施瓦茨希尔德在一八九九年测出了这一点；随后有了修正表。',
  '传感器不以这种方式失效；它们的长曝光以热量和噪声付账。',
  '快门看起来是那个简单的控制。',
  '它恰恰是决定时间对一张照片做什么的那个。']]
PA = [["ਐਕਸਪੋਜ਼ਰ ਵਾਲੇ ਐਪੀਸੋਡ ਨੇ ਤਿੰਨ ਕੰਟਰੋਲ ਮੇਜ਼ 'ਤੇ ਰੱਖੇ ਅਤੇ ਸ਼ਟਰ ਦੀ ਕੀਮਤ ਇੱਕੋ ਸ਼ਬਦ ਵਿੱਚ ਲਾਈ: ਗਤੀ।",
  'ਇਹ ਐਪੀਸੋਡ ਉਹ ਸ਼ਬਦ ਪੂਰਾ ਅਦਾ ਕਰਦਾ ਹੈ।',
  'ਸ਼ਟਰ ਸਪੀਡ ਅਸਲ ਵਿੱਚ ਕੋਈ ਸਪੀਡ ਨਹੀਂ ਹੈ।',
  'ਇਹ ਸਮੇਂ ਦੀ ਲੰਬਾਈ ਹੈ — ਫਿਲਮ ਜਾਂ ਸੈਂਸਰ ਕਿੰਨੀ ਦੇਰ ਰੋਸ਼ਨੀ ਲਈ ਖੁੱਲ੍ਹਾ ਰਹਿੰਦਾ ਹੈ।',
  "ਇੱਕ ਸਿਰੇ 'ਤੇ ਸਮੇਂ ਸਕਿੰਟਾਂ ਵਿੱਚ ਹਨ: ਇੱਕ, ਦੋ, ਚਾਰ, ਅੱਠ।",
  "ਦੂਜੇ ਸਿਰੇ 'ਤੇ ਭਿੰਨਾਂ ਇੰਨੀਆਂ ਛੋਟੀਆਂ ਹੋ ਜਾਂਦੀਆਂ ਹਨ ਕਿ ਡਾਇਲ ਉਹਨਾਂ ਨੂੰ ਭਿੰਨਾਂ ਵਜੋਂ ਲਿਖਣਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ: ਇੱਕ "
  'ਸੌ ਪੱਚੀ ਦਿਖਾਉਣ ਵਾਲੀ ਡਿਸਪਲੇਅ ਦਾ ਮਤਲਬ ਹੈ ਇੱਕ ਸੌ ਪੱਚੀਵਾਂ ਸਕਿੰਟ, ਅਤੇ ਨੰਗੇ ਅੰਕ ਚੜ੍ਹਦੇ ਹਨ — ਦੋ ਸੌ ਪੰਜਾਹ, ਪੰਜ '
  "ਸੌ, ਹਜ਼ਾਰ — ਅੱਠ ਹਜ਼ਾਰ ਤੱਕ, ਮਕੈਨੀਕਲ ਸ਼ਟਰ 'ਤੇ ਅੱਠ ਹਜ਼ਾਰਵਾਂ ਸਕਿੰਟ, ਇਲੈਕਟ੍ਰਾਨਿਕ ਸ਼ਟਰ ਹੋਰ ਵੀ ਅੱਗੇ ਜਾਂਦੇ ਹਨ।",
  "ਪੌੜੀ ਐਕਸਪੋਜ਼ਰ ਸਿਸਟਮ ਦੀ ਮੁਦਰਾ ਹੈ: ਹਰ ਕਦਮ ਸਮੇਂ ਨੂੰ ਦੁੱਗਣਾ ਜਾਂ ਅੱਧਾ ਕਰਦਾ ਹੈ, ਹਰ ਕਦਮ 'ਤੇ ਇੱਕ ਸਟਾਪ।",
  'ਪੌੜੀਆਂ ਡਾਇਲ ਲਈ ਗੋਲ ਕੀਤੀਆਂ ਗਈਆਂ ਹਨ — ਇੱਕ ਸੌ ਪੱਚੀ ਇੱਕ ਸੌ ਅੱਠਾਈਵਾਂ ਹੈ — ਪਰ ਦੁੱਗਣਾ ਹੋਣਾ ਸਟੀਕ ਹੈ, ਸ਼ਟਰ ਅਤੇ '
  'ਅਪਰਚਰ ਨੂੰ ਬਦਲਣਯੋਗ ਬਣਾਉੰਦਾ ਹੈ: ਸਟਾਪ ਸਟਾਪ ਹੁੰਦਾ ਹੈ।'],
 ['ਤਿੰਨ ਮਸ਼ੀਨਾਂ ਉਹ ਸਮਾਂ ਲੈਂਦੀਆਂ ਹਨ।',
  'ਕਲਾਸਿਕ ਫੋਕਲ-ਪਲੇਨ ਸ਼ਟਰ ਹੈ: ਸੈਂਸਰ ਦੇ ਸਾਹਮਣੇ ਦੋ ਪਰਦੇ।',
  'ਪਹਿਲਾ ਪਰਦਾ ਖੁੱਲ੍ਹਦਾ ਹੈ ਅਤੇ ਦੂਜਾ ਬੰਦ ਕਰਨ ਲਈ ਪਿੱਛੇ ਆਉਂਦਾ ਹੈ।',
  "ਹੌਲੀ ਸਪੀਡਾਂ 'ਤੇ ਫਰੇਮ ਪਰਦਿਆਂ ਦੇ ਪਾਰ ਕਰਨ ਦੇ ਵਿਚਕਾਰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਖੁੱਲ੍ਹਾ ਰਹਿੰਦਾ ਹੈ।",
  "ਤੇਜ਼ ਸਪੀਡਾਂ 'ਤੇ ਅਜਿਹਾ ਕੋਈ ਪਲ ਨਹੀਂ ਹੁੰਦਾ: ਦੂਜਾ ਪਰਦਾ ਪਹਿਲੇ ਦੇ ਪਹੁੰਚਣ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਨਿਕਲ ਪੈਂਦਾ ਹੈ, ਅਤੇ "
  'ਐਕਸਪੋਜ਼ਰ ਫਰੇਮ ਵਿੱਚ ਯਾਤਰਾ ਕਰਦੀ ਇੱਕ ਝੀਤ ਰਾਹੀਂ ਹੁੰਦਾ ਹੈ।',
  'ਹਰ ਬਿੰਦੂ ਨੂੰ ਡਾਇਲ ਕੀਤਾ ਸਮਾਂ ਮਿਲਦਾ ਹੈ, ਪਰਦੇ ਪਾਰ ਕਰਦੇ ਸਮੇਂ ਪੱਟੀ-ਦਰ-ਪੱਟੀ ਰੰਗਿਆ ਜਾਂਦਾ ਹੈ।',
  'ਲੀਫ ਸ਼ਟਰ ਲੈਂਜ਼ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ: ਪਤਲੇ ਬਲੇਡਾਂ ਦਾ ਇੱਕ ਘੇਰਾ ਜੋ ਆਇਰਿਸ ਵਾਂਗ ਖੁੱਲ੍ਹਦਾ ਅਤੇ ਬੰਦ ਹੁੰਦਾ ਹੈ, ਪੂਰੇ ਫਰੇਮ '
  'ਨੂੰ ਇੱਕੋ ਪਲ ਵਿੱਚ ਐਕਸਪੋਜ਼ ਕਰਦਾ ਹੈ।',
  'ਇਸਦੀ ਕੀਮਤ ਉੱਪਰਲਾ ਸਿਰਾ ਹੈ: ਜ਼ਿਆਦਾਤਰ ਪੰਜ ਸੌਵੇਂ ਦੇ ਨੇੜੇ ਰੁਕ ਜਾਂਦੇ ਹਨ, ਬਲੇਡ ਉਸ ਸਮੇਂ ਦੇ ਅੰਦਰ ਖੁੱਲ੍ਹਦੇ ਅਤੇ ਬੰਦ '
  'ਹੁੰਦੇ ਹਨ ਜਿਸਨੂੰ ਉਹ ਮਾਪਦੇ ਹਨ।',
  'ਤੀਜੀ ਮਸ਼ੀਨ ਦੇ ਕੋਈ ਚਲਦੇ ਹਿੱਸੇ ਨਹੀਂ ਹਨ।',
  'ਇਲੈਕਟ੍ਰਾਨਿਕ ਸ਼ਟਰ ਸੈਂਸਰ ਨੂੰ ਚਾਲੂ ਕਰਦਾ ਹੈ ਅਤੇ ਉਸਨੂੰ ਲਾਈਨ-ਦਰ-ਲਾਈਨ ਪੜ੍ਹਦਾ ਹੈ — ਚੁੱਪ, ਅਤੇ ਡਾਇਲ ਦੇ ਸਭ ਤੋਂ ਛੋਟੇ '
  'ਸਮਿਆਂ ਤੱਕ ਪਹੁੰਚਣ ਦੇ ਸਮਰੱਥ।',
  'ਪਰ ਲਾਈਨ-ਦਰ-ਲਾਈਨ ਇੱਕੋ ਵਾਰ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਉਹ ਫ਼ਰਕ ਆਪਣਾ ਵੱਖਰਾ ਐਪੀਸੋਡ ਹਾਸਲ ਕਰਦਾ ਹੈ।'],
 ['ਪਹਿਲਾ ਕਿਨਾਰਾ ਜੋ ਵਾਪਸ ਕੱਟਦਾ ਹੈ ਉਹ ਫਲੈਸ਼ ਹੈ।',
  'ਫਲੈਸ਼ ਦਾ ਫਟਣਾ ਇੱਕ ਹਜ਼ਾਰਵੇਂ ਸਕਿੰਟ ਜਾਂ ਘੱਟ ਰਹਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਉਸਨੂੰ ਉਦੋਂ ਚੱਲਣਾ ਚਾਹੀਦਾ ਹੈ ਜਦੋਂ ਪੂਰਾ ਫਰੇਮ '
  'ਖੁੱਲ੍ਹਾ ਹੋਵੇ।',
  "ਫੋਕਲ-ਪਲੇਨ ਕੈਮਰੇ 'ਤੇ, ਉਹ ਛੱਤ: ਸਿੰਕ ਸਪੀਡ, ਸਭ ਤੋੰ \u0a37ੇਤੀਮੀ ਪੂਰੀ ਤਰ੍ਹਾਂ ਖੁੱਲ੍ਹੀ ਸੈਟਿੰਗ — ਇੱਕ ਦੋ ਸੌਵੇਂ ਤੋੰ "
  'ਇੱਕ ਦੋ ਸੌ ਪੰਜਾਹਵੇਂ ਸਕਿੰਟ ਦੇ ਆਸ-ਪਾਸ।',
  'ਇੱਕ ਲੀਫ ਸ਼ਟਰ, ਜਿਸਦਾ ਪੂਰਾ ਫਰੇਮ ਇੱਕੋ ਵਾਰ ਖੁੱਲ੍ਹਾ ਹੁੰਦਾ ਹੈ, ਦੀ ਅਜਿਹੀ ਕੋਈ ਛੱਤ ਨਹੀਂ ਹੈ।',
  "ਹੋਰ ਤੇਜ਼ ਸ਼ੂਟ ਕਰੋ, ਝੀਤ ਫਰੇਮ ਨੂੰ ਅੰਸ਼ਕ ਤੌਰ 'ਤੇ ਹਨੇਰਾ ਛੱਡ ਦਿੰਦੀ ਹੈ — ਜਦ ਤੱਕ ਫਲੈਸ਼ ਉਸ ਵਿੱਚੋਂ ਪਲਸ ਨਾ ਕਰੇ, ਸ਼ਕਤੀ "
  "ਵਿੱਚ ਭਾਰੀ ਕੀਮਤ 'ਤੇ।",
  'ਦੂਜਾ ਕਿਨਾਰਾ ਸ਼ਾਂਤ ਹੈ।',
  'ਐਕਸਪੋਜ਼ਰ ਵਾਲੇ ਐਪੀਸੋਡ ਨੇ ਪਰਸਪਰਤਾ ਨੂੰ ਇੱਕ ਨਿਯਮ ਵਜੋਂ ਦੱਸਿਆ: ਚਮਕ ਗੁਣਾ ਸਮਾਂ, ਗੁਣਨਫਲ ਹੀ ਸਭ ਕੁਝ ਹੈ।',
  "ਫਿਲਮ 'ਤੇ, ਅਤਿ ਸਿਰਿਆਂ 'ਤੇ, ਨਿਯਮ ਫੇਲ੍ਹ ਹੋ ਜਾਂਦਾ ਹੈ।",
  'ਸਮੇਂ ਨੂੰ ਸਕਿੰਟਾਂ ਵਿੱਚ ਖਿੱਚੋ ਅਤੇ ਫੋਟੋਨ ਬਹੁਤ ਵਿਰਲੇ ਆਉੰਦੇ ਹਨ: ਲੁਪਤ ਤਸਵੀਰ ਦੇ ਕਣ ਅਗਲੇ ਫੋਟੋਨ ਦੇ ਉਹਨਾਂ ਨੂੰ ਥਾਂ '
  "'ਤੇ ਪੱਕਾ ਕਰਨ ਤੋੰ ਪਹਿਲਾਂ ਮਿਟ ਜਾਂਦੇ ਹਨ।",
  'ਸ਼ਵਾਰਜ਼ਸ਼ਿਲਡ ਨੇ ਇਸਨੂੰ ਅੱਠਾਰਾਂ ਸੌ ਨੜਿਨਵੇਂ ਵਿੱਚ ਮਾਪਿਆ; ਫਿਰ ਸੁਧਾਰ ਸਾਰਣੀਆਂ ਆਈਆਂ।',
  'ਸੈਂਸਰ ਇਸ ਤਰ੍ਹਾਂ ਫੇਲ੍ਹ ਨਹੀਂ ਹੁੰਦੇ; ਉਹਨਾਂ ਦੇ ਲੰਬੇ ਐਕਸਪੋਜ਼ਰ ਗਰਮੀ ਅਤੇ ਸ਼ੋਰ ਵਿੱਚ ਅਦਾ ਕਰਦੇ ਹਨ।',
  'ਸ਼ਟਰ ਸਧਾਰਨ ਕੰਟਰੋਲ ਲੱਗਦਾ ਸੀ।',
  'ਇਹ ਉਹ ਹੈ ਜੋ ਫੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ ਸਮਾਂ ਇੱਕ ਤਸਵੀਰ ਨਾਲ ਕੀ ਕਰਦਾ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"shutter-speed.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "shutter-speed.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'A Number That Is a Length of Time',
              2: 'Curtains, Leaves, and Lines of Pixels',
              3: 'The Frame Is Not an Instant',
              4: 'Sync Speed, and the Law That Fails at the Edges'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Shutter Speed? ({NAMES[lang]})",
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
