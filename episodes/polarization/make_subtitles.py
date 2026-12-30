"""Subtitles for the Polarization episode — What is Polarization?

Created Dec 20, 2026, with the episode (Ep40 of the 101-episode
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

Outputs: subtitles/polarization.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/polarization.en.studio.srt (English, pre-shifted by the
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
        "Une onde lumineuse est une vibration, et la vibration a une direction : son champ électrique oscille d'un côté à l'autre, perpendiculairement à la direction de propagation.",
        "Le sens dans lequel elle oscille est la polarisation de l'onde.",
        "La lumière du soleil, la lumière des lampes, presque toute la lumière que vous avez jamais vue est non polarisée : ses oscillations pointent dans tous les sens à la fois, changeant d'instant en instant, sans direction préférée.",
        "Maintenant, l'outil.",
        "Un polariseur ne laisse passer que les oscillations alignées avec son axe et absorbe le reste.",
        "Tenez-en un devant une lumière ordinaire et environ la moitié passe — la moitié dont les oscillations s'alignent — et ce qui émerge est polarisé.",
        "Empilez un second polariseur et tournez-le : la lumière qui passe diminue avec le carré du cosinus de l'angle — la loi de Malus — jusqu'à ce qu'à quatre-vingt-dix degrés, des polariseurs croisés ne laissent passer essentiellement rien.",
        "Deux feuilles de plastique transparentes, et entre elles, l'obscurité sur demande.",
    ],
    [
        "Les polariseurs seraient une curiosité de laboratoire si la nature ne polarisait pas la lumière en premier.",
        "Revenez à la comptabilité de Fresnel de l'épisode soixante-douze : sur une surface inclinée, les deux polarisations de la lumière ne se réfléchissent pas également.",
        "L'oscillation qui repose dans la surface se réfléchit plus fortement que celle qui oscille contre elle — alors la lumière réfléchie quitte une surface déjà en partie polarisée, ses oscillations rassemblées vers l'horizontale.",
        "Poussez l'angle à une valeur spéciale — l'angle de Brewster, environ cinquante-trois degrés sur l'eau, environ cinquante-six sur le verre — et la réflexion la plus faible tombe à exactement zéro : la lumière réfléchie est complètement polarisée.",
        "C'est la structure cachée de l'éblouissement.",
        "L'éclat sur un lac, une route mouillée n'est pas que de la lumière brillante ; c'est de la lumière organisée, ses oscillations à plat.",
        "Et la lumière organisée peut être refusée.",
        "Un polariseur dont l'axe se tient vertical laisse passer la lumière ordinaire de la scène à sa moitié habituelle, tandis que l'éblouissement horizontal — déjà aligné contre l'axe — est bloqué presque entièrement.",
        "C'est tout le mécanisme des lunettes de soleil polarisées : pas du verre foncé, mais une porte réglée contre la seule direction que l'éblouissement préfère.",
    ],
    [
        "Mettez cette porte sur un objectif et elle devient le seul filtre que le logiciel ne peut toujours pas simuler.",
        "Un filtre polarisant tourne dans sa monture, et pendant qu'il tourne, le photographe choisit quelles réflexions vivent et lesquelles meurent.",
        "Les réflexions sur l'eau et le verre — le genre polarisé — peuvent être réduites jusqu'à ce que la surface devienne transparente : le poisson sous le ruisseau, les marchandises derrière la vitrine, soudain visibles, parce que l'éblouissement qui les voilait était une lumière organisée que le filtre refuse.",
        "Le même tour approfondit un ciel bleu : la lumière arrivant de la partie du ciel à quatre-vingt-dix degrés du soleil est fortement polarisée, alors le filtre assombrit cette région pendant que les nuages — dont la lumière est non polarisée — restent brillants contre elle.",
        "Un raffinement vaut d'être connu : le polariseur circulaire ajoute une couche qui met la lumière transmise en rotation, parce qu'un simple polariseur linéaire perturbe les systèmes de mise au point automatique et de mesure des appareils qui divisent le faisceau à l'intérieur.",
    ],
    [
        "Une porte de plus voyage dans votre poche : la lumière d'un écran de téléphone passe par un polariseur, puis par un cristal liquide qui tord son oscillation à travers un second polariseur, croisé — le pixel est allumé.",
        "Une tension détorde le cristal, la porte croisée refuse la lumière, et le pixel s'assombrit jusqu'au noir.",
        "La luminosité, là, est un angle de polarisation réglé par une tension.",
    ],
]

ES = [
    [
        "Una onda de luz es una vibración, y la vibración tiene una dirección: su campo eléctrico oscila de un lado a otro, perpendicular a la dirección de viaje.",
        "El sentido en que oscila es la polarización de la onda.",
        "La luz del sol, la luz de las lámparas, casi toda la luz que has visto es no polarizada: sus oscilaciones apuntan en todas direcciones a la vez, cambiando de instante en instante, sin dirección preferida.",
        "Ahora, la herramienta.",
        "Un polarizador deja pasar solo las oscilaciones alineadas con su eje y absorbe el resto.",
        "Sostén uno frente a luz ordinaria y pasa alrededor de la mitad: la mitad cuyas oscilaciones se alinean, y lo que emerge está polarizado.",
        "Apila un segundo polarizador y gíralo: la luz que pasa decae con el cuadrado del coseno del ángulo —la ley de Malus— hasta que, a noventa grados, los polarizadores cruzados no dejan pasar esencialmente nada.",
        "Dos láminas claras de plástico, y entre ellas, oscuridad a la carta.",
    ],
    [
        "Los polarizadores serían una curiosidad de laboratorio si la naturaleza no polarizara primero la luz.",
        "Vuelve a la contabilidad de Fresnel del episodio setenta y dos: en una superficie inclinada, las dos polarizaciones de la luz no se reflejan por igual.",
        "La oscilación que yace en la superficie se refleja más fuertemente que la que oscila contra ella —así que la luz reflejada sale de una superficie ya en parte polarizada, sus oscilaciones agrupadas hacia la horizontal.",
        "Empuja el ángulo hasta un valor especial —el ángulo de Brewster, unos cincuenta y tres grados en el agua, unos cincuenta y seis en el vidrio— y la reflexión más débil cae a exactamente cero: la luz reflejada está completamente polarizada.",
        "Esta es la estructura oculta del resplandor.",
        "El brillo sobre un lago, una carretera mojada no es solo luz brillante; es luz organizada, sus oscilaciones tumbadas.",
        "Y la luz organizada puede rechazarse.",
        "Un polarizador cuyo eje se mantiene vertical deja pasar la luz ordinaria de la escena en su mitad habitual, mientras el resplandor horizontal —que llega ya alineado contra el eje— queda bloqueado casi por completo.",
        "Ese es todo el mecanismo de las gafas de sol polarizadas: no vidrio oscuro, sino una puerta ajustada contra la única dirección que el resplandor prefiere.",
    ],
    [
        "Pon esa puerta en un objetivo y se convierte en el único filtro que el software aún no puede fingir.",
        "Un filtro polarizador gira en su montura, y mientras gira, el fotógrafo elige qué reflejos viven y cuáles mueren.",
        "Los reflejos sobre el agua y el vidrio —el tipo polarizado— pueden atenuarse hasta que la superficie se vuelve transparente: el pez bajo el arroyo, la mercancía tras el escaparate, de pronto visibles, porque el resplandor que los velaba era luz organizada que el filtro rechaza.",
        "El mismo giro profundiza un cielo azul: la luz que llega de la parte del cielo a noventa grados del sol está fuertemente polarizada, así que el filtro oscurece esa región mientras las nubes —cuya luz es no polarizada— permanecen brillantes contra ella.",
        "Un refinamiento vale la pena conocer: el polarizador circular añade una capa que pone la luz transmitida a rotar, porque un polarizador lineal simple confunde los sistemas de enfoque automático y medición de las cámaras que dividen el haz internamente.",
    ],
    [
        "Una puerta más viaja en tu bolsillo: la luz de la pantalla de un teléfono pasa por un polarizador, luego por un cristal líquido que retuerce su oscilación a través de un segundo polarizador, cruzado — el píxel está encendido.",
        "Un voltaje desenrosca el cristal, la puerta cruzada rechaza la luz, y el píxel se oscurece hasta el negro.",
        "El brillo, ahí, es un ángulo de polarización ajustado por un voltaje.",
    ],
]

IT = [
    [
        "Un'onda luminosa è una vibrazione, e la vibrazione ha una direzione: il suo campo elettrico oscilla da una parte all'altra, perpendicolarmente alla direzione di viaggio.",
        "Il verso in cui oscilla è la polarizzazione dell'onda.",
        "La luce del sole, la luce delle lampade, quasi tutta la luce che hai mai visto è non polarizzata: le sue oscillazioni puntano in ogni direzione allo stesso tempo, cambiando di istante in istante, senza direzione preferita.",
        "Ora, lo strumento.",
        "Un polarizzatore lascia passare solo le oscillazioni allineate con il suo asse e assorbe il resto.",
        "Tienine uno davanti a luce comune e ne passa circa la metà — la metà le cui oscillazioni si allineano — e ciò che emerge è polarizzato.",
        "Impila un secondo polarizzatore e ruotalo: la luce che passa diminuisce con il quadrato del coseno dell'angolo — la legge di Malus — finché, a novanta gradi, i polarizzatori incrociati non lasciano passare essenzialmente nulla.",
        "Due fogli di plastica trasparente, e tra loro, il buio su richiesta.",
    ],
    [
        "I polarizzatori sarebbero una curiosità da laboratorio se la natura non polarizzasse la luce per prima.",
        "Torna alla contabilità di Fresnel dell'episodio settantadue: su una superficie inclinata, le due polarizzazioni della luce non si riflettono in modo uguale.",
        "L'oscillazione che giace nella superficie si riflette più fortemente di quella che oscilla contro di essa — così la luce riflessa lascia una superficie già in parte polarizzata, le sue oscillazioni raggruppate verso l'orizzontale.",
        "Spingi l'angolo a un valore speciale — l'angolo di Brewster, circa cinquantatré gradi sull'acqua, circa cinquantasei sul vetro — e la riflessione più debole cade a esattamente zero: la luce riflessa è completamente polarizzata.",
        "Questa è la struttura nascosta dell'abbagliamento.",
        "Il brillio su un lago, una strada bagnata non è solo luce luminosa; è luce organizzata, le sue oscillazioni distese.",
        "E la luce organizzata può essere rifiutata.",
        "Un polarizzatore il cui asse sta verticale lascia passare la luce ordinaria della scena alla sua solita metà, mentre l'abbagliamento orizzontale — che arriva già allineato contro l'asse — viene bloccato quasi interamente.",
        "Questo è l'intero meccanismo degli occhiali da sole polarizzati: non vetro scuro, ma un cancello impostato contro l'unica direzione che l'abbagliamento preferisce.",
    ],
    [
        "Metti quel cancello su un obiettivo e diventa l'unico filtro che il software non può ancora fingere.",
        "Un filtro polarizzatore ruota nella sua montatura, e mentre ruota, il fotografo sceglie quali riflessi vivono e quali muoiono.",
        "I riflessi sull'acqua e sul vetro — il tipo polarizzato — possono essere attenuati finché la superficie diventa trasparente: il pesce sotto il ruscello, la merce dietro la vetrina, improvvisamente visibili, perché l'abbagliamento che li velava era luce organizzata che il filtro rifiuta.",
        "Lo stesso giro approfondisce un cielo blu: la luce che arriva dalla parte di cielo a novanta gradi dal sole è fortemente polarizzata, così il filtro scurisce quella regione mentre le nuvole — la cui luce è non polarizzata — restano luminose contro di essa.",
        "Un raffinamento vale la pena conoscere: il polarizzatore circolare aggiunge un secondo strato che mette la luce trasmessa in rotazione, perché un semplice polarizzatore lineare confonde i sistemi di messa a fuoco automatica e di misurazione delle fotocamere che dividono il fascio internamente.",
    ],
    [
        "Un altro cancello viaggia nella tua tasca: la luce dello schermo di un telefono passa attraverso un polarizzatore, poi un cristallo liquido che ne torce l'oscillazione attraverso un secondo polarizzatore, incrociato — il pixel è acceso.",
        "Una tensione storce il cristallo, il cancello incrociato rifiuta la luce, e il pixel si oscura fino al nero.",
        "La luminosità, lì, è un angolo di polarizzazione impostato da una tensione.",
    ],
]

PT_BR = [
    [
        "Uma onda de luz é uma vibração, e a vibração tem uma direção: seu campo elétrico oscila de um lado para o outro, perpendicular à direção de viagem.",
        "O sentido em que ela oscila é a polarização da onda.",
        "A luz do sol, a luz das lâmpadas, quase toda luz que você já viu é não polarizada: suas oscilações apontam para todos os lados ao mesmo tempo, mudando de instante em instante, sem direção preferida.",
        "Agora, a ferramenta.",
        "Um polarizador deixa passar apenas as oscilações alinhadas com seu eixo e absorve o resto.",
        "Segure um diante de luz comum e cerca de metade passa — a metade cujas oscilações se alinham — e o que emerge é polarizado.",
        "Empilhe um segundo polarizador e gire-o: a luz que passa cai com o quadrado do cosseno do ângulo — a lei de Malus — até que, a noventa graus, polarizadores cruzados não deixam passar essencialmente nada.",
        "Duas folhas de plástico transparentes, e entre elas, escuridão sob demanda.",
    ],
    [
        "Os polarizadores seriam uma curiosidade de laboratório se a natureza não polarizasse a luz primeiro.",
        "Volte à contabilidade de Fresnel do episódio setenta e dois: em uma superfície inclinada, as duas polarizações da luz não se refletem igualmente.",
        "A oscilação que jaz na superfície se reflete mais fortemente do que a que oscila contra ela — então a luz refletida sai de uma superfície já parcialmente polarizada, suas oscilações agrupadas em direção à horizontal.",
        "Empurre o ângulo até um valor especial — o ângulo de Brewster, cerca de cinquenta e três graus na água, cerca de cinquenta e seis no vidro — e a reflexão mais fraca cai a exatamente zero: a luz refletida é completamente polarizada.",
        "Esta é a estrutura oculta do ofuscamento.",
        "O brilho sobre um lago, uma estrada molhada não é apenas luz brilhante; é luz organizada, suas oscilações deitadas.",
        "E luz organizada pode ser recusada.",
        "Um polarizador cujo eixo fica vertical deixa passar a luz comum da cena em sua metade habitual, enquanto o ofuscamento horizontal — chegando já alinhado contra o eixo — é bloqueado quase inteiramente.",
        "Esse é todo o mecanismo dos óculos de sol polarizados: não vidro escuro, mas um portão ajustado contra a única direção que o ofuscamento prefere.",
    ],
    [
        "Ponha esse portão em uma lente e ele se torna o único filtro que o software ainda não pode fingir.",
        "Um filtro polarizador gira em sua montagem, e enquanto gira, o fotógrafo escolhe quais reflexos vivem e quais morrem.",
        "Os reflexos sobre água e vidro — o tipo polarizado — podem ser atenuados até a superfície ficar transparente: o peixe sob o riacho, as mercadorias atrás da vitrine, de repente visíveis, porque o ofuscamento que os velava era luz organizada que o filtro recusa.",
        "O mesmo giro aprofunda um céu azul: a luz que chega da parte do céu a noventa graus do sol é fortemente polarizada, então o filtro escurece aquela região enquanto as nuvens — cuja luz é não polarizada — ficam brilhantes contra ela.",
        "Um refinamento vale conhecer: o polarizador circular adiciona uma camada que põe a luz transmitida a girar, porque um polarizador linear simples confunde os sistemas de foco automático e medição das câmeras que dividem o feixe internamente.",
    ],
    [
        "Mais um portão viaja no seu bolso: a luz da tela de um telefone passa por um polarizador, depois por um cristal líquido que torce sua oscilação através de um segundo polarizador, cruzado — o pixel está aceso.",
        "Uma voltagem destorce o cristal, o portão cruzado recusa a luz, e o pixel escurece até o preto.",
        "O brilho, ali, é um ângulo de polarização ajustado por uma voltagem.",
    ],
]

PT_PT = [
    [
        "Uma onda de luz é uma vibração, e a vibração tem uma direção: o seu campo elétrico oscila de um lado para o outro, perpendicular à direção de viagem.",
        "O sentido em que ela oscila é a polarização da onda.",
        "A luz do sol, a luz das lâmpadas, quase toda a luz que já viu é não polarizada: as suas oscilações apontam para todos os lados ao mesmo tempo, mudando de instante em instante, sem direção preferida.",
        "Agora, a ferramenta.",
        "Um polarizador deixa passar apenas as oscilações alinhadas com o seu eixo e absorve o resto.",
        "Segure um diante de luz comum e cerca de metade passa — a metade cujas oscilações se alinham — e o que emerge é polarizado.",
        "Empilhe um segundo polarizador e rode-o: a luz que passa cai com o quadrado do cosseno do ângulo — a lei de Malus — até que, a noventa graus, polarizadores cruzados não deixam passar essencialmente nada.",
        "Duas folhas de plástico transparentes, e entre elas, escuridão a pedido.",
    ],
    [
        "Os polarizadores seriam uma curiosidade de laboratório se a natureza não polarizasse a luz primeiro.",
        "Volte à contabilidade de Fresnel do episódio setenta e dois: numa superfície inclinada, as duas polarizações da luz não se refletem igualmente.",
        "A oscilação que jaz na superfície reflete-se mais fortemente do que a que oscila contra ela — logo a luz refletida sai de uma superfície já parcialmente polarizada, as suas oscilações agrupadas em direção à horizontal.",
        "Empurre o ângulo até um valor especial — o ângulo de Brewster, cerca de cinquenta e três graus na água, cerca de cinquenta e seis no vidro — e a reflexão mais fraca cai para exatamente zero: a luz refletida é completamente polarizada.",
        "Esta é a estrutura oculta do encandeamento.",
        "O brilho sobre um lago, uma estrada molhada não é apenas luz brilhante; é luz organizada, as suas oscilações deitadas.",
        "E luz organizada pode ser recusada.",
        "Um polarizador cujo eixo fica vertical deixa passar a luz comum da cena na sua metade habitual, enquanto o encandeamento horizontal — chegando já alinhado contra o eixo — é bloqueado quase inteiramente.",
        "Esse é todo o mecanismo dos óculos de sol polarizados: não vidro escuro, mas um portão ajustado contra a única direção que o encandeamento prefere.",
    ],
    [
        "Ponha esse portão numa objetiva e ele torna-se o único filtro que o software ainda não pode fingir.",
        "Um filtro polarizador roda na sua montagem, e enquanto roda, o fotógrafo escolhe quais reflexos vivem e quais morrem.",
        "Os reflexos sobre água e vidro — o tipo polarizado — podem ser atenuados até a superfície ficar transparente: o peixe sob o riacho, as mercadorias atrás da montra, de repente visíveis, porque o encandeamento que os velava era luz organizada que o filtro recusa.",
        "O mesmo giro aprofunda um céu azul: a luz que chega da parte do céu a noventa graus do sol é fortemente polarizada, logo o filtro escurece aquela região enquanto as nuvens — cuja luz é não polarizada — ficam brilhantes contra ela.",
        "Um refinamento vale a pena conhecer: o polarizador circular adiciona uma segunda camada que põe a luz transmitida a rodar, porque um polarizador linear simples confunde os sistemas de focagem automática e medição das câmaras que dividem o feixe internamente.",
    ],
    [
        "Mais um portão viaja no seu bolso: a luz do ecrã de um telemóvel passa por um polarizador, depois por um cristal líquido que torce a sua oscilação através de um segundo polarizador, cruzado — o píxel está aceso.",
        "Uma voltagem destorce o cristal, o portão cruzado recusa a luz, e o píxel escurece até ao preto.",
        "O brilho, ali, é um ângulo de polarização ajustado por uma voltagem.",
    ],
]

ZH = [
    [
        "光波是一种振动，而振动有方向：它的电场左右摆动，与传播方向垂直。",
        "它摆动的方向就是波的偏振。",
        "阳光、灯光、你见过的几乎所有光都是非偏振的：它的摆动同时指向各个方向，瞬息万变，没有偏好的方向。",
        "现在，说工具。",
        "偏振片只让与自身轴线对齐的摆动通过，吸收其余的。",
        "把一片举到普通光前，大约一半能通过——摆动对齐的那一半——出来的就是偏振光。",
        "叠加第二片偏振片并转动它：通过的光随夹角余弦的平方而衰减——马吕斯定律——直到在九十度时，交叉的偏振片几乎什么都不让通过。",
        "两片透明的塑料片，它们之间，按需而来的黑暗。",
    ],
    [
        "如果大自然不先使光偏振，偏振片只会是实验室的奇珍。",
        "回到第七十二集的菲涅耳记账：在倾斜的表面上，光的两种偏振反射得并不相等。",
        "摆动躺在表面内的分量比逆着表面摆动的分量反射得更强——所以反射光离开表面时已经部分偏振，它的摆动被赶向水平方向。",
        "把角度推到一个特殊值——布鲁斯特角，水上约五十三度，玻璃上约五十六度——较弱的反射降到恰好为零：反射光完全偏振。",
        "这就是眩光的隐藏结构。",
        "湖面、湿路面上的光泽不只是明亮的光；它是有组织的光，它的摆动都躺平了。",
        "而有组织的光是可以被拒绝的。",
        "一片轴线竖立的偏振片让场景中普通的光以其通常的一半通过，而水平眩光——到达时已经排好队与轴线对着干——几乎被完全阻挡。",
        "这就是偏振太阳镜的全部机制：不是深色玻璃，而是一扇针对眩光所偏好的那一个方向设置的门。",
    ],
    [
        "把那扇门装到镜头上，它就成为软件仍然无法伪造的那一个滤镜。",
        "偏振滤镜在它的座圈中旋转，随着它转动，摄影师选择哪些反射活、哪些反射死。",
        "水和玻璃上的反射——偏振的那种——可以被调低，直到表面变得透明：溪流下的鱼、橱窗后的货物，突然可见，因为遮蔽它们的眩光正是滤镜拒绝的那种有组织的光。",
        "同样的转动加深蓝天：从距离太阳九十度的那部分天空到达的光强烈偏振，所以滤镜使那片区域变暗，而云——其光是非偏振的——在其衬托下保持明亮。",
        "有一个值得知道的改进：圆偏振片增加第二层，使透射光旋转起来，因为普通的线偏振片会扰乱那些在内部对光束进行分光的相机的自动对焦和测光系统。",
    ],
    [
        "还有一扇门装在你的口袋里：手机屏幕的光先通过一片偏振片，再通过一层液晶，液晶把它的摆动拧转，穿过第二片交叉的偏振片——像素被点亮。",
        "电压把液晶拧回去，交叉的门拒绝这光，像素暗到全黑。",
        "在那里，亮度是一个由电压设置的偏振角。",
    ],
]

PA = [
    [
        "ਰੋਸ਼ਨੀ ਦੀ ਤਰੰਗ ਇੱਕ ਕੰਬਣੀ ਹੈ, ਅਤੇ ਕੰਬਣੀ ਦੀ ਇੱਕ ਦਿਸ਼ਾ ਹੁੰਦੀ ਹੈ: ਇਸ ਦਾ ਬਿਜਲੀ ਖੇਤਰ ਸਫ਼ਰ ਦੀ ਦਿਸ਼ਾ ਦੇ ਲੰਬਵਤ, ਇੱਧਰ-ਉੱਧਰ ਝੂਲਦਾ ਹੈ।",
        "ਇਹ ਕਿਸ ਪਾਸੇ ਝੂਲਦਾ ਹੈ ਇਹੀ ਤਰੰਗ ਦਾ ਧਰੁਵੀਕਰਨ ਹੈ।",
        "ਸੂਰਜ ਦੀ ਰੋਸ਼ਨੀ, ਲੈਂਪ ਦੀ ਰੋਸ਼ਨੀ, ਲਗਭਗ ਹਰ ਰੋਸ਼ਨੀ ਜੋ ਤੁਸੀਂ ਕਦੇ ਵੇਖੀ ਹੈ ਅਧਰੁਵਿਤ ਹੈ: ਇਸ ਦੇ ਝੂਲੇ ਇੱਕੋ ਵਾਰ ਹਰ ਪਾਸੇ ਇਸ਼ਾਰਾ ਕਰਦੇ ਹਨ, ਪਲ-ਪਲ ਬਦਲਦੇ ਹੋਏ, ਕੋਈ ਦਿਸ਼ਾ ਪਸੰਦੀਦਾ ਨਹੀਂ।",
        "ਹੁਣ, ਸੰਦ।",
        "ਇੱਕ ਧਰੁਵੀਕਰਕ ਸਿਰਫ਼ ਆਪਣੇ ਧੁਰੇ ਨਾਲ ਇਕਸਾਰ ਝੂਲਿਆਂ ਨੂੰ ਲੰਘਣ ਦਿੰਦਾ ਹੈ ਅਤੇ ਬਾਕੀ ਨੂੰ ਸੋਖ ਲੈਂਦਾ ਹੈ।",
        "ਇੱਕ ਨੂੰ ਆਮ ਰੋਸ਼ਨੀ ਦੇ ਸਾਹਮਣੇ ਫੜੋ ਅਤੇ ਲਗਭਗ ਅੱਧੀ ਲੰਘ ਜਾਂਦੀ ਹੈ — ਉਹ ਅੱਧੀ ਜਿਸ ਦੇ ਝੂਲੇ ਇਕਸਾਰ ਹੁੰਦੇ ਹਨ — ਅਤੇ ਜੋ ਬਾਹਰ ਆਉਂਦਾ ਹੈ ਉਹ ਧਰੁਵਿਤ ਹੈ।",
        "ਦੂਜਾ ਧਰੁਵੀਕਰਕ ਰੱਖੋ ਅਤੇ ਇਸ ਨੂੰ ਘੁਮਾਓ: ਲੰਘਣ ਵਾਲੀ ਰੋਸ਼ਨੀ ਕੋਣ ਦੇ ਕੋਸਾਈਨ ਦੇ ਵਰਗ ਨਾਲ ਘਟਦੀ ਹੈ — ਮਾਲੂਸ ਦਾ ਨਿਯਮ — ਜਦੋਂ ਤੱਕ, ਨੱਬੇ ਡਿਗਰੀ 'ਤੇ, ਕਰਾਸ ਕੀਤੇ ਧਰੁਵੀਕਰਕ ਲਗਭਗ ਕੁਝ ਵੀ ਨਹੀਂ ਲੰਘਣ ਦਿੰਦੇ।",
        "ਪਲਾਸਟਿਕ ਦੀਆਂ ਦੋ ਸਾਫ਼ ਚਾਦਰਾਂ, ਅਤੇ ਇਨ੍ਹਾਂ ਵਿਚਕਾਰ, ਮੰਗ 'ਤੇ ਹਨੇਰਾ।",
    ],
    [
        "ਧਰੁਵੀਕਰਕ ਪ੍ਰਯੋਗਸ਼ਾਲਾ ਦੀ ਉਤਸੁਕਤਾ ਹੁੰਦੇ ਜੇ ਕੁਦਰਤ ਪਹਿਲਾਂ ਰੋਸ਼ਨੀ ਨੂੰ ਧਰੁਵਿਤ ਨਾ ਕਰਦੀ।",
        "ਐਪੀਸੋਡ ਬਹੱਤਰ ਦੇ ਫ੍ਰੇਨਲ ਹਿਸਾਬ-ਕਿਤਾਬ 'ਤੇ ਵਾਪਸ ਜਾਓ: ਝੁਕੀ ਹੋਈ ਸਤਹ 'ਤੇ, ਰੋਸ਼ਨੀ ਦੇ ਦੋ ਧਰੁਵੀਕਰਨ ਬਰਾਬਰ ਪਰਾਵਰਤਿਤ ਨਹੀਂ ਹੁੰਦੇ।",
        "ਜੋ ਝੂਲਾ ਸਤਹ ਵਿੱਚ ਪਿਆ ਹੁੰਦਾ ਹੈ ਉਹ ਉਸ ਨਾਲੋਂ ਵੱਧ ਜ਼ੋਰ ਨਾਲ ਪਰਾਵਰਤਿਤ ਹੁੰਦਾ ਹੈ ਜੋ ਇਸ ਦੇ ਵਿਰੁੱਧ ਝੂਲਦਾ ਹੈ — ਇਸ ਲਈ ਪਰਾਵਰਤਿਤ ਰੋਸ਼ਨੀ ਸਤਹ ਨੂੰ ਪਹਿਲਾਂ ਹੀ ਅੰਸ਼ਕ ਤੌਰ 'ਤੇ ਧਰੁਵਿਤ ਛੱਡਦੀ ਹੈ, ਇਸ ਦੇ ਝੂਲੇ ਖਿਤਿਜੀ ਵੱਲ ਇਕੱਠੇ ਕੀਤੇ ਹੋਏ।",
        "ਕੋਣ ਨੂੰ ਇੱਕ ਖਾਸ ਮੁੱਲ ਤੱਕ ਧੱਕੋ — ਬ੍ਰੂਸਟਰ ਦਾ ਕੋਣ, ਪਾਣੀ 'ਤੇ ਲਗਭਗ ਤਰਵੰਜਾ ਡਿਗਰੀ, ਸ਼ੀਸ਼ੇ 'ਤੇ ਲਗਭਗ ਛਪੰਜਾ — ਅਤੇ ਕਮਜ਼ੋਰ ਪਰਾਵਰਤਨ ਬਿਲਕੁਲ ਸਿਫ਼ਰ ਤੱਕ ਡਿੱਗ ਜਾਂਦਾ ਹੈ: ਪਰਾਵਰਤਿਤ ਰੋਸ਼ਨੀ ਪੂਰੀ ਤਰ੍ਹਾਂ ਧਰੁਵਿਤ ਹੁੰਦੀ ਹੈ।",
        "ਇਹ ਚਮਕ ਦੀ ਲੁਕੀ ਹੋਈ ਬਣਤਰ ਹੈ।",
        "ਝੀਲ, ਗਿੱਲੀ ਸੜਕ ਤੋਂ ਚਮਕ ਸਿਰਫ਼ ਚਮਕਦਾਰ ਰੋਸ਼ਨੀ ਨਹੀਂ ਹੈ; ਇਹ ਸੰਗਠਿਤ ਰੋਸ਼ਨੀ ਹੈ, ਇਸ ਦੇ ਝੂਲੇ ਸਮਤਲ ਪਏ ਹੋਏ।",
        "ਅਤੇ ਸੰਗਠਿਤ ਰੋਸ਼ਨੀ ਨੂੰ ਇਨਕਾਰ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।",
        "ਇੱਕ ਧਰੁਵੀਕਰਕ ਜਿਸ ਦਾ ਧੁਰਾ ਲੰਬਵਤ ਖੜ੍ਹਾ ਹੈ, ਸੀਨ ਦੀ ਆਮ ਰੋਸ਼ਨੀ ਨੂੰ ਇਸ ਦੇ ਆਮ ਅੱਧੇ 'ਤੇ ਲੰਘਣ ਦਿੰਦਾ ਹੈ, ਜਦੋਂ ਕਿ ਖਿਤਿਜੀ ਚਮਕ — ਪਹਿਲਾਂ ਹੀ ਧੁਰੇ ਦੇ ਵਿਰੁੱਧ ਕਤਾਰ ਵਿੱਚ ਪਹੁੰਚੀ ਹੋਈ — ਲਗਭਗ ਪੂਰੀ ਤਰ੍ਹਾਂ ਰੋਕ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ।",
        "ਇਹੀ ਧਰੁਵਿਤ ਧੁੱਪ ਦੇ ਚਸ਼ਮੇ ਦਾ ਸਾਰਾ ਤੰਤਰ ਹੈ: ਹਨੇਰਾ ਸ਼ੀਸ਼ਾ ਨਹੀਂ, ਸਗੋਂ ਉਸ ਇੱਕ ਦਿਸ਼ਾ ਦੇ ਵਿਰੁੱਧ ਲਾਇਆ ਇੱਕ ਦਰਵਾਜ਼ਾ ਜਿਸ ਨੂੰ ਚਮਕ ਪਸੰਦ ਕਰਦੀ ਹੈ।",
    ],
    [
        "ਉਸ ਦਰਵਾਜ਼ੇ ਨੂੰ ਲੈਂਜ਼ 'ਤੇ ਲਾਓ ਅਤੇ ਇਹ ਉਹ ਇੱਕ ਫਿਲਟਰ ਬਣ ਜਾਂਦਾ ਹੈ ਜਿਸ ਦਾ ਸਾਫਟਵੇਅਰ ਅਜੇ ਵੀ ਨਕਲੀ ਰੂਪ ਨਹੀਂ ਬਣਾ ਸਕਦਾ।",
        "ਇੱਕ ਧਰੁਵੀਕਰਨ ਫਿਲਟਰ ਆਪਣੀ ਮਾਊਂਟ ਵਿੱਚ ਘੁੰਮਦਾ ਹੈ, ਅਤੇ ਜਿਵੇਂ ਇਹ ਘੁੰਮਦਾ ਹੈ, ਫੋਟੋਗ੍ਰਾਫਰ ਚੁਣਦਾ ਹੈ ਕਿ ਕਿਹੜੇ ਪਰਾਵਰਤਨ ਜੀਉਂਦੇ ਹਨ ਅਤੇ ਕਿਹੜੇ ਮਰਦੇ ਹਨ।",
        "ਪਾਣੀ ਅਤੇ ਸ਼ੀਸ਼ੇ ਤੋਂ ਪਰਾਵਰਤਨ — ਧਰੁਵਿਤ ਕਿਸਮ — ਉਦੋਂ ਤੱਕ ਘਟਾਏ ਜਾ ਸਕਦੇ ਹਨ ਜਦੋਂ ਤੱਕ ਸਤਹ ਪਾਰਦਰਸ਼ੀ ਨਹੀਂ ਹੋ ਜਾਂਦੀ: ਨਾਲੇ ਹੇਠ ਮੱਛੀ, ਦੁਕਾਨ ਦੀ ਖਿੜਕੀ ਪਿੱਛੇ ਸਮਾਨ, ਅਚਾਨਕ ਦਿਖਾਈ ਦੇਣ ਲੱਗ ਪੈਂਦੇ ਹਨ, ਕਿਉਂਕਿ ਜਿਸ ਚਮਕ ਨੇ ਉਨ੍ਹਾਂ ਨੂੰ ਢੱਕਿਆ ਸੀ ਉਹ ਸੰਗਠਿਤ ਰੋਸ਼ਨੀ ਸੀ ਜਿਸ ਨੂੰ ਫਿਲਟਰ ਇਨਕਾਰ ਕਰਦਾ ਹੈ।",
        "ਉਹੀ ਘੁਮਾਅ ਨੀਲੇ ਅਸਮਾਨ ਨੂੰ ਡੂੰਘਾ ਕਰਦਾ ਹੈ: ਸੂਰਜ ਤੋਂ ਨੱਬੇ ਡਿਗਰੀ ਦੂਰ ਅਸਮਾਨ ਦੇ ਹਿੱਸੇ ਤੋਂ ਆਉਣ ਵਾਲੀ ਰੋਸ਼ਨੀ ਜ਼ੋਰਦਾਰ ਧਰੁਵਿਤ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਫਿਲਟਰ ਉਸ ਖੇਤਰ ਨੂੰ ਹਨੇਰਾ ਕਰਦਾ ਹੈ ਜਦੋਂ ਕਿ ਬੱਦਲ — ਜਿਨ੍ਹਾਂ ਦੀ ਰੋਸ਼ਨੀ ਅਧਰੁਵਿਤ ਹੈ — ਇਸ ਦੇ ਵਿਰੁੱਧ ਚਮਕਦਾਰ ਰਹਿੰਦੇ ਹਨ।",
        "ਇੱਕ ਸੁਧਾਰ ਜਾਣਨ ਯੋਗ ਹੈ: ਗੋਲਾਕਾਰ ਧਰੁਵੀਕਰਕ ਇੱਕ ਦੂਜੀ ਪਰਤ ਜੋੜਦਾ ਹੈ ਜੋ ਪ੍ਰਸਾਰਿਤ ਰੋਸ਼ਨੀ ਨੂੰ ਘੁੰਮਣ ਲਾਉਂਦੀ ਹੈ, ਕਿਉਂਕਿ ਇੱਕ ਸਾਦਾ ਰੇਖਿਕ ਧਰੁਵੀਕਰਕ ਉਨ੍ਹਾਂ ਕੈਮਰਿਆਂ ਦੇ ਆਟੋਫੋਕਸ ਅਤੇ ਮੀਟਰਿੰਗ ਪ੍ਰਣਾਲੀਆਂ ਨੂੰ ਉਲਝਾਉਂਦਾ ਹੈ ਜੋ ਬੀਮ ਨੂੰ ਅੰਦਰੂਨੀ ਤੌਰ 'ਤੇ ਵੰਡਦੇ ਹਨ।",
    ],
    [
        "ਇੱਕ ਹੋਰ ਦਰਵਾਜ਼ਾ ਤੁਹਾਡੀ ਜੇਬ ਵਿੱਚ ਸਫ਼ਰ ਕਰਦਾ ਹੈ: ਫ਼ੋਨ ਦੀ ਸਕ੍ਰੀਨ ਦੀ ਰੋਸ਼ਨੀ ਇੱਕ ਧਰੁਵੀਕਰਕ ਵਿੱਚੋਂ ਲੰਘਦੀ ਹੈ, ਫਿਰ ਇੱਕ ਤਰਲ ਕ੍ਰਿਸਟਲ ਇਸ ਦੇ ਝੂਲੇ ਨੂੰ ਮਰੋੜ ਕੇ ਦੂਜੇ, ਕਰਾਸ ਕੀਤੇ ਧਰੁਵੀਕਰਕ ਵਿੱਚੋਂ ਲੰਘਾਉਂਦਾ ਹੈ — ਪਿਕਸਲ ਜਗ ਪੈਂਦਾ ਹੈ।",
        "ਇੱਕ ਵੋਲਟੇਜ ਕ੍ਰਿਸਟਲ ਨੂੰ ਸਿੱਧਾ ਕਰ ਦਿੰਦੀ ਹੈ, ਕਰਾਸ ਕੀਤਾ ਦਰਵਾਜ਼ਾ ਰੋਸ਼ਨੀ ਨੂੰ ਇਨਕਾਰ ਕਰਦਾ ਹੈ, ਅਤੇ ਪਿਕਸਲ ਕਾਲੇ ਤੱਕ ਮੱਧਮ ਹੋ ਜਾਂਦਾ ਹੈ।",
        "ਚਮਕ, ਉੱਥੇ, ਇੱਕ ਵੋਲਟੇਜ ਦੁਆਰਾ ਤੈਅ ਕੀਤਾ ਧਰੁਵੀਕਰਨ ਕੋਣ ਹੈ।",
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
        with open(os.path.join(SUBS, f"polarization.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "polarization.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Wave Has a Direction',
              2: 'Reflection Polarizes: The Secret Life of Glare',
              3: "The Photographer's Filter",
              4: 'The Screen in Your Pocket'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Polarization? ({NAMES[lang]})",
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
