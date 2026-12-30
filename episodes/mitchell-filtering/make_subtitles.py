"""Subtitles for the episode — What is Mitchell Filtering?
(Ep102, Filtering section).

Created Dec 26, 2026, with the episode. Eight languages: the
English track plus sentence-aligned translations in French,
Spanish, Italian, Brazilian Portuguese, European Portuguese,
Chinese and Punjabi (one label per language, Portuguese
split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers).

Terminology: the filter names (Mitchell, Catmull-Rom,
B-spline) and the parameters B and C stay untranslated in
every language; "texture unit", "weighted sum" and "ringing"
follow the Filtering section's existing tables' renderings.
pt-BR and pt-PT are genuinely different texts (Brazilian vs
European vocabulary and verb forms throughout), never aliased.

Timing model (identical to the neighbours): segment
durations are computed ANALYTICALLY from the fitted
Umbrella takes plus TAIL_PAD — exactly the way
build_umbrella derives them. Sentence windows come from
panels.sentence_windows (ASR word onsets). English chunks
are timed by the measured onset of the first word of each
chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages
split each sentence window by word share (character share
for Chinese).

Outputs: subtitles/mitchell-filtering.<lang>.srt
for the eight languages (timed against the PLAIN cut;
join_umbrella shifts them by the intro-card duration when
embedding) plus
subtitles/mitchell-filtering.en.studio.srt
(English, pre-shifted by the card, for YouTube Studio
upload), and the translated script files script.<lang>.md.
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
    ["Tous les filtres de cette section vivent dans l'unité de texture, à la vitesse du matériel.",
     "Mais les images se reconstruisent aussi hors de cette voie — agrandies pour une impression, réduites pour une miniature, reconstruites dans un moteur de rendu — et la question revient : étant donnés les échantillons, quelle est l'image entre eux ?",
     "La reconstruction répond par une somme pondérée : chaque échantillon proche vote pour le nouveau pixel, son poids diminuant avec la distance.",
     "Cette courbe de poids, c'est le filtre.",
     "La tente du bilinéaire est la courbe la plus simple de toutes — des droites qui descendent à zéro, à un échantillon de distance — et ces droites sont sa douceur : une tente ne peut qu'arrondir un bord.",
     "En mille neuf cent quatre-vingt-huit, Don Mitchell et Arun Netravali ont demandé quelle serait la meilleure courbe de ce genre, si c'était une cubique — et ils sont revenus non pas avec une réponse, mais avec une famille."],
    ["La famille, c'est toutes les courbes cubiques symétriques qui satisfont quatre exigences.",
     "Elle est lisse — valeur et pente sans rupture.",
     "Elle atteint zéro exactement deux échantillons plus loin, donc chaque nouveau pixel lit un voisinage de quatre par quatre.",
     "Et elle reconstruit un champ plat à plat : des échantillons constants à l'entrée, la même constante à la sortie.",
     "Ces exigences fixent tous les nombres sauf deux des huit, et les survivants sont les boutons : B et C.",
     "Tournez B à un et C à zéro : la B-spline cubique — dodue, positive partout, douce.",
     "Mettez B à zéro et C à un demi, et c'est la spline de Catmull-Rom — qui passe par chaque échantillon dont elle part, et plonge sous zéro de chaque côté.",
     "Et avec les deux boutons à un tiers se trouve le réglage célèbre de l'article : le filtre de Mitchell."],
    ["Les boutons échangent les deux façons dont une reconstruction peut échouer.",
     "Vers la B-spline, la courbe reste positive — rien ne peut dépasser — et rien ne reste net : sur ce mur de lierre, réduit au tiers, elle garde à peine un cinquième du détail fin.",
     "Vers Catmull-Rom, les lobes s'approfondissent, le bord se resserre — et la reconstruction plonge sous l'échantillon le plus sombre près du bord : des rebonds.",
     "Mitchell et Netravali ont cartographié le plan en montrant des reconstructions à neuf observateurs experts, jusqu'à ce qu'il se trie de lui-même : du flou dans une région, des rebonds dans une autre.",
     "Une ligne à travers la carte a mérité leur recommandation — B plus deux fois C égale un — là où l'ajustement converge quadratiquement.",
     "Les deux filtres célèbres sont sur cette ligne, et le compromis aussi : à un tiers, un tiers, les lobes descendent moitié moins profond que ceux de Catmull-Rom, le bord reste aussi serré que celui du bilinéaire, et sur ce bord de toit, rien ne rebondit du tout."],
    ["La famille n'est jamais partie.",
     "Dans le moteur de rendu pbrt, c'est un filtre de reconstruction intégré, et ses paramètres valent par défaut exactement un tiers et un tiers.",
     "Le bicubique de l'outil de mise à l'échelle de ffmpeg, c'est cette famille avec les boutons visibles : ses deux paramètres sont B et C.",
     "Et agrandissez une photographie dans ImageMagick sans choisir de filtre, et Mitchell est le filtre qu'il choisit.",
     "Ce qu'elle n'est jamais devenue, c'est un réglage de texture — la voie des textures garde ses cinq filtres matériels — et elle lit seize échantillons par pixel, contre quatre pour le bilinéaire.",
     "Il y a un rival, pourtant : un filtre bâti non pas sur une cubique, mais sur la seule courbe théoriquement parfaite, réduite à une taille abordable.",
     "C'est le prochain épisode."],
]

ES = [
    ["Todos los filtros de esta sección viven dentro de la unidad de texturas, a velocidad de hardware.",
     "Pero las imágenes también se reconstruyen fuera de esa vía — ampliadas para una impresión, reducidas para una miniatura, reconstruidas dentro de un renderizador — y la pregunta vuelve: dadas las muestras, ¿qué es la imagen entre ellas?",
     "La reconstrucción responde con una suma ponderada: cada muestra cercana vota por el píxel nuevo, y su peso cae a medida que crece su distancia.",
     "Esa curva de pesos es el filtro.",
     "La tienda del bilineal es la curva más simple de todas — líneas rectas hasta cero, a una muestra de distancia — y las líneas rectas son su suavidad: una tienda solo puede redondear un borde.",
     "En mil novecientos ochenta y ocho, Don Mitchell y Arun Netravali se preguntaron cuál sería la mejor curva de este tipo, si fuera una cúbica — y volvieron no con una respuesta, sino con una familia."],
    ["La familia es toda curva cúbica simétrica que cumple cuatro exigencias.",
     "Es suave — valor y pendiente sin ruptura.",
     "Llega a cero exactamente a dos muestras, así que cada píxel nuevo lee un vecindario de cuatro por cuatro.",
     "Y reconstruye un campo plano en plano: muestras constantes a la entrada, la misma constante a la salida.",
     "Esas exigencias fijan todos los números menos dos de los ocho, y los supervivientes son las perillas: B y C.",
     "Gira B a uno y C a cero: la B-spline cúbica — rellena, positiva en todas partes, suave.",
     "Pon B a cero y C a un medio, y es la spline de Catmull-Rom — que pasa por cada muestra desde la que reconstruye, y se hunde bajo cero a cada lado.",
     "Y con ambas perillas a un tercio está el ajuste famoso del artículo: el filtro de Mitchell."],
    ["Las perillas intercambian las dos maneras en que una reconstrucción puede fallar.",
     "Hacia la B-spline, la curva se mantiene positiva — nada puede sobrepasar — y nada se mantiene nítido: en este muro de hiedra, reducido a un tercio, conserva apenas un quinto del detalle fino.",
     "Hacia Catmull-Rom, los lóbulos se profundizan, el borde se aprieta — y la reconstrucción se hunde bajo la muestra más oscura junto al borde: oscilaciones.",
     "Mitchell y Netravali cartografiaron el plano mostrando reconstrucciones a nueve observadores expertos, hasta que se ordenó solo: desenfoque en una región, oscilaciones en otra.",
     "Una línea a través del mapa mereció su recomendación — B más dos veces C igual a uno — donde el ajuste converge cuadráticamente.",
     "Ambos filtros famosos están en esa línea, y también el compromiso: a un tercio, un tercio, los lóbulos bajan la mitad de profundo que los de Catmull-Rom, el borde se mantiene tan apretado como el del bilineal, y en este borde de tejado nada oscila en absoluto."],
    ["La familia nunca se fue.",
     "En el renderizador pbrt es un filtro de reconstrucción integrado, y sus parámetros valen por defecto exactamente un tercio y un tercio.",
     "El bicúbico del escalador de ffmpeg es esta familia con las perillas a la vista: sus dos parámetros son B y C.",
     "Y amplía una fotografía en ImageMagick sin elegir un filtro, y Mitchell es el filtro que elige.",
     "Lo que nunca llegó a ser es un ajuste de textura — la vía de texturas sigue con sus cinco filtros de hardware — y lee dieciséis muestras por píxel, contra las cuatro del bilineal.",
     "Hay un rival, sin embargo: un filtro construido no desde una cúbica, sino desde la única curva teóricamente perfecta, recortada a un tamaño asequible.",
     "Ese es el próximo episodio."],
]

IT = [
    ["Tutti i filtri di questa sezione vivono dentro l'unità di texture, alla velocità dell'hardware.",
     "Ma le immagini vengono ricostruite anche fuori da quel percorso — ingrandite per una stampa, ridotte per una miniatura, ricostruite dentro un renderer — e la domanda ritorna: dati i campioni, qual è l'immagine tra loro?",
     "La ricostruzione risponde con una somma pesata: ogni campione vicino vota per il nuovo pixel, e il suo peso cala man mano che cresce la sua distanza.",
     "Quella curva di pesi è il filtro.",
     "La tenda del bilineare è la curva più semplice di tutte — linee rette fino a zero, a un campione di distanza — e le linee rette sono la sua morbidezza: una tenda può solo arrotondare un bordo.",
     "Nel mille novecento ottantotto, Don Mitchell e Arun Netravali si chiesero quale fosse la curva migliore di questo tipo, se fosse una cubica — e tornarono non con una risposta, ma con una famiglia."],
    ["La famiglia è ogni curva cubica simmetrica che soddisfa quattro richieste.",
     "È liscia — valore e pendenza senza rotture.",
     "Arriva a zero esattamente a due campioni di distanza, così ogni nuovo pixel legge un intorno di quattro per quattro.",
     "E ricostruisce un campo piatto in piatto: campioni costanti in entrata, la stessa costante in uscita.",
     "Quelle richieste fissano tutti i numeri tranne due degli otto, e i sopravvissuti sono le manopole: B e C.",
     "Gira B a uno e C a zero: la B-spline cubica — paffuta, positiva ovunque, gentile.",
     "Metti B a zero e C a un mezzo, ed è la spline di Catmull-Rom — che passa per ogni campione da cui ricostruisce, e scende sotto zero a ogni lato.",
     "E con entrambe le manopole a un terzo si trova l'impostazione famosa dell'articolo: il filtro di Mitchell."],
    ["Le manopole scambiano i due modi in cui una ricostruzione può fallire.",
     "Verso la B-spline, la curva resta positiva — niente può superare — e niente resta nitido: su questo muro d'edera, ridotto a un terzo, conserva appena un quinto del dettaglio fine.",
     "Verso Catmull-Rom, i lobi si approfondiscono, il bordo si stringe — e la ricostruzione scende sotto il campione più scuro accanto al bordo: oscillazioni.",
     "Mitchell e Netravali hanno mappato il piano mostrando ricostruzioni a nove osservatori esperti, finché non si è ordinato da solo: sfocatura in una regione, oscillazioni in un'altra.",
     "Una linea attraverso la mappa ha meritato la loro raccomandazione — B più due volte C uguale uno — dove l'adattamento converge quadraticamente.",
     "Entrambi i filtri famosi sono su quella linea, e anche il compromesso: a un terzo, un terzo, i lobi scendono la metà in profondità di quelli di Catmull-Rom, il bordo resta stretto quanto quello del bilineare, e su questo bordo di tetto non oscilla niente del tutto."],
    ["La famiglia non se n'è mai andata.",
     "Nel renderer pbrt è un filtro di ricostruzione integrato, e i suoi parametri valgono per impostazione predefinita esattamente un terzo e un terzo.",
     "Il bicubico dello scaler di ffmpeg è questa famiglia con le manopole in vista: i suoi due parametri sono B e C.",
     "E ingrandisci una fotografia in ImageMagick senza scegliere un filtro, e Mitchell è il filtro che sceglie.",
     "Ciò che non è mai diventato è un'impostazione di texture — il percorso delle texture mantiene i suoi cinque filtri hardware — e legge sedici campioni per pixel, contro i quattro del bilineare.",
     "C'è un rivale, però: un filtro costruito non da una cubica, ma dall'unica curva teoricamente perfetta, ridotta a una dimensione abbordabile.",
     "È il prossimo episodio."],
]

PT_BR = [
    ["Todos os filtros desta seção vivem dentro da unidade de textura, na velocidade do hardware.",
     "Mas as imagens também são reconstruídas fora desse caminho — ampliadas para uma impressão, reduzidas para uma miniatura, reconstruídas dentro de um renderizador — e a pergunta volta: dadas as amostras, qual é a imagem entre elas?",
     "A reconstrução responde com uma soma ponderada: cada amostra próxima vota no novo pixel, e seu peso cai conforme sua distância cresce.",
     "Essa curva de pesos é o filtro.",
     "A tenda do bilinear é a curva mais simples de todas — linhas retas até zero, a uma amostra de distância — e as linhas retas são a sua suavidade: uma tenda só pode arredondar uma borda.",
     "Em mil novecentos e oitenta e oito, Don Mitchell e Arun Netravali perguntaram qual seria a melhor curva desse tipo, se fosse uma cúbica — e voltaram não com uma resposta, mas com uma família."],
    ["A família é toda curva cúbica simétrica que atende a quatro exigências.",
     "Ela é suave — valor e inclinação sem ruptura.",
     "Ela chega a zero exatamente a duas amostras de distância, então cada novo pixel lê uma vizinhança de quatro por quatro.",
     "E ela reconstrói um campo plano em plano: amostras constantes na entrada, a mesma constante na saída.",
     "Essas exigências fixam todos os números menos dois dos oito, e os sobreviventes são os botões: B e C.",
     "Gire B para um e C para zero: a B-spline cúbica — rechonchuda, positiva em toda parte, gentil.",
     "Coloque B em zero e C em um meio, e é a spline de Catmull-Rom — que passa por cada amostra da qual reconstrói, e mergulha abaixo de zero em cada lado.",
     "E com os dois botões em um terço fica o ajuste famoso do artigo: o filtro de Mitchell."],
    ["Os botões trocam as duas maneiras pelas quais uma reconstrução pode falhar.",
     "Em direção à B-spline, a curva permanece positiva — nada pode ultrapassar — e nada permanece nítido: neste muro de hera, reduzido a um terço, ela guarda apenas um quinto do detalhe fino.",
     "Em direção a Catmull-Rom, os lóbulos se aprofundam, a borda aperta — e a reconstrução mergulha abaixo da amostra mais escura ao lado da borda: oscilações.",
     "Mitchell e Netravali mapearam o plano mostrando reconstruções a nove observadores especialistas, até que ele se organizou sozinho: desfoque em uma região, oscilações em outra.",
     "Uma linha através do mapa mereceu a recomendação deles — B mais duas vezes C igual a um — onde o ajuste converge quadraticamente.",
     "Os dois filtros famosos estão nessa linha, e o compromisso também: em um terço, um terço, os lóbulos descem metade da profundidade dos de Catmull-Rom, a borda fica tão apertada quanto a do bilinear, e nesta borda de telhado nada oscila."],
    ["A família nunca foi embora.",
     "No renderizador pbrt, ele é um filtro de reconstrução integrado, e seus parâmetros valem por padrão exatamente um terço e um terço.",
     "O bicúbico do escalonador do ffmpeg é esta família com os botões à mostra: seus dois parâmetros são B e C.",
     "E amplie uma fotografia no ImageMagick sem escolher um filtro, e Mitchell é o filtro que ele escolhe.",
     "O que ele nunca se tornou foi um ajuste de textura — o caminho das texturas continua com seus cinco filtros de hardware — e ele lê dezesseis amostras por pixel, contra as quatro do bilinear.",
     "Há um rival, porém: um filtro construído não a partir de uma cúbica, mas da única curva teoricamente perfeita, cortada em um tamanho acessível.",
     "Esse é o próximo episódio."],
]

PT_PT = [
    ["Todos os filtros desta secção vivem dentro da unidade de textura, à velocidade do hardware.",
     "Mas as imagens também são reconstruídas fora desse caminho — ampliadas para uma impressão, reduzidas para uma miniatura, reconstruídas num renderizador — e a pergunta regressa: dadas as amostras, qual é a imagem entre elas?",
     "A reconstrução responde com uma soma ponderada: cada amostra próxima vota no novo pixel, com o seu peso a cair à medida que a sua distância aumenta.",
     "Essa curva de pesos é o filtro.",
     "A tenda do bilinear é a curva mais simples de todas — retas que descem até zero, a uma amostra de distância — e as retas são a sua suavidade: uma tenda só consegue arredondar uma aresta.",
     "Em mil novecentos e oitenta e oito, Don Mitchell e Arun Netravali perguntaram qual seria a melhor curva deste tipo, se fosse uma cúbica — e regressaram não com uma resposta, mas com uma família."],
    ["A família é qualquer curva cúbica simétrica que cumpra quatro exigências.",
     "É suave — valor e declive sem quebra.",
     "Atinge zero exatamente a duas amostras de distância, pelo que cada novo pixel lê uma vizinhança de quatro por quatro.",
     "E reconstrói um campo plano em plano: amostras constantes à entrada, a mesma constante à saída.",
     "Essas exigências fixam todos os números exceto dois dos oito, e os sobreviventes são os botões: B e C.",
     "Rode B para um e C para zero: a B-spline cúbica — rechonchuda, positiva em todo o lado, gentil.",
     "Ponha B a zero e C a um meio, e é a spline de Catmull-Rom — que passa por cada amostra a partir da qual reconstrói, e mergulha abaixo de zero em cada lado.",
     "E com ambos os botões a um terço fica o ajuste famoso do artigo: o filtro de Mitchell."],
    ["Os botões trocam as duas formas como uma reconstrução pode falhar.",
     "Em direção à B-spline, a curva mantém-se positiva — nada pode ultrapassar — e nada se mantém nítido: neste muro de hera, reduzido a um terço, conserva apenas um quinto do detalhe fino.",
     "Em direção a Catmull-Rom, os lóbulos aprofundam-se, a aresta aperta — e a reconstrução mergulha abaixo da amostra mais escura junto à aresta: oscilações.",
     "Mitchell e Netravali mapearam o plano ao mostrar reconstruções a nove observadores especialistas, até que este se organizou por si: desfocagem numa região, oscilações noutra.",
     "Uma linha através do mapa mereceu a recomendação deles — B mais duas vezes C igual a um — onde o ajuste converge quadraticamente.",
     "Ambos os filtros famosos estão nessa linha, e o compromisso também: a um terço, um terço, os lóbulos descem metade da profundidade dos de Catmull-Rom, a aresta mantém-se tão apertada como a do bilinear, e nesta aresta de telhado nada oscila."],
    ["A família nunca partiu.",
     "No renderizador pbrt, é um filtro de reconstrução integrado, e os seus parâmetros valem, por predefinição, exatamente um terço e um terço.",
     "O bicúbico do escalador do ffmpeg é esta família com os botões à vista: os seus dois parâmetros são B e C.",
     "E amplie uma fotografia no ImageMagick sem escolher um filtro, e Mitchell é o filtro que este escolhe.",
     "Aquilo em que nunca se tornou foi um ajuste de textura — o caminho das texturas mantém os seus cinco filtros de hardware — e lê dezasseis amostras por pixel, contra as quatro do bilinear.",
     "Há um rival, contudo: um filtro construído não a partir de uma cúbica, mas da única curva teoricamente perfeita, cortada para um tamanho acessível.",
     "É o episódio seguinte."],
]

ZH = [
    ["本节到目前为止的每种滤波器都住在纹理单元里，以硬件的速度工作。",
     "但图像也会在这条路径之外被重建——为印刷而放大、为缩略图而缩小、在渲染器内部重建——于是问题又回来了：给定这些样本，它们之间的图像是什么？",
     "重建用一个加权和来回答：每个邻近样本为新像素投票，它的权重随着距离增大而减小。",
     "那条权重曲线就是滤波器。",
     "双线性的帐篷是最简单的曲线——直线下降到零，只隔一个样本——而直线正是它的柔和之处：帐篷只能把边缘磨圆。",
     "一九八八年，唐·米切尔和阿伦·内特拉瓦利问了这样一个问题：如果允许用三次曲线，这种曲线最好能做到什么样——他们带回来的不是一个答案，而是一个家族。"],
    ["这个家族是所有满足四个要求的对称三次曲线。",
     "它是光滑的——数值和斜率都不间断。",
     "它恰好在两个样本之外降到零，所以每个新像素要读取一个四乘四的邻域。",
     "它能把平坦的场重建成平坦的：输入恒定的样本，输出同样的恒定值。",
     "这些要求把八个数字固定得只剩两个，幸存下来的就是那两个旋钮：B 和 C。",
     "把 B 转到一、C 转到零：三次 B 样条——饱满、处处为正、温和。",
     "把 B 设为零、C 设为二分之一，它就是卡特穆尔-罗姆样条——穿过它重建所依据的每一个样本，并在两侧下潜到零以下。",
     "而当两个旋钮都停在三分之一时，就是那篇论文著名的设置：米切尔滤波器。"],
    ["这两个旋钮交换的是重建失败的两种方式。",
     "朝向 B 样条，曲线保持为正——什么都不会过冲——但什么也锐利不起来：在这面常春藤墙上，缩小到三分之一时，它只保留了五分之一的精细细节。",
     "朝向卡特穆尔-罗姆，波瓣变深，边缘收紧——而重建会下潜到边缘旁最暗的样本以下：这就是振铃。",
     "米切尔和内特拉瓦利把重建结果展示给九位专家观察者，从而绘制了整个平面，直到它自己分出区域：一边是模糊，另一边是振铃。",
     "图上的一条线赢得了他们的推荐——B 加上两倍的 C 等于一——在这条线上，拟合以二次速率收敛。",
     "两个著名的滤波器都坐落在这条线上，折中方案也是：在三分之一、三分之一处，波瓣只有卡特穆尔-罗姆的一半深，边缘和双线性的一样紧凑，而在这条屋顶边缘上，什么振铃都没有。"],
    ["这个家族从未离开。",
     "在渲染器 pbrt 里，它是一个内置的重建滤波器，它的参数默认恰好是三分之一和三分之一。",
     "ffmpeg 缩放器里的双三次就是这个家族，只是把旋钮露在外面：它的两个参数就是 B 和 C。",
     "在 ImageMagick 里放大一张照片而不选滤波器，它伸手去拿的就是米切尔。",
     "它从未成为一种纹理设置——纹理路径仍然运行着它的五种硬件滤波器——而它为每个像素读取十六个样本，双线性只读四个。",
     "不过，有一个对手：一种滤波器不是由三次曲线构建的，而是由那条理论上完美的曲线构建的，只是被裁剪到了可用的尺寸。",
     "那就是下一集。"],
]

PA = [
    ["ਇਸ ਸੈਕਸ਼ਨ ਦੇ ਹੁਣ ਤੱਕ ਦੇ ਸਾਰੇ ਫਿਲਟਰ ਟੈਕਸਚਰ ਯੂਨਿਟ ਦੇ ਅੰਦਰ ਰਹਿੰਦੇ ਹਨ, ਹਾਰਡਵੇਅਰ ਦੀ ਰਫ਼ਤਾਰ ਨਾਲ।",
     "ਪਰ ਤਸਵੀਰਾਂ ਇਸ ਰਾਹ ਤੋਂ ਬਾਹਰ ਵੀ ਦੁਬਾਰਾ ਬਣਦੀਆਂ ਹਨ — ਛਪਾਈ ਲਈ ਵੱਡੀਆਂ ਕੀਤੀਆਂ, ਥੰਬਨੇਲ ਲਈ ਛੋਟੀਆਂ ਕੀਤੀਆਂ, ਰੈਂਡਰਰ ਦੇ ਅੰਦਰ ਦੁਬਾਰਾ ਬਣਾਈਆਂ — ਅਤੇ ਸਵਾਲ ਮੁੜ ਆਉਂਦਾ ਹੈ: ਨਮੂਨੇ ਦਿੱਤੇ ਹੋਣ ਤਾਂ ਉਹਨਾਂ ਦੇ ਵਿਚਕਾਰ ਦੀ ਤਸਵੀਰ ਕੀ ਹੈ?",
     "ਮੁੜ-ਨਿਰਮਾਣ ਇੱਕ ਭਾਰਿਤ ਜੋੜ ਨਾਲ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: ਹਰ ਨੇੜਲਾ ਨਮੂਨਾ ਨਵੇਂ ਪਿਕਸਲ ਲਈ ਵੋਟ ਪਾਉਂਦਾ ਹੈ, ਉਸ ਦਾ ਭਾਰ ਉਸ ਦੀ ਦੂਰੀ ਵਧਣ ਨਾਲ ਘਟਦਾ ਹੈ।",
     "ਭਾਰਾਂ ਦੀ ਉਹ ਵਕਰ ਹੀ ਫਿਲਟਰ ਹੈ।",
     "ਬਾਇਲੀਨੀਅਰ ਦਾ ਤੰਬੂ ਸਭ ਤੋਂ ਸਰਲ ਵਕਰ ਹੈ — ਸਿੱਧੀਆਂ ਲਾਈਨਾਂ ਜ਼ੀਰੋ ਤੱਕ, ਇੱਕ ਨਮੂਨੇ ਦੀ ਦੂਰੀ 'ਤੇ — ਅਤੇ ਸਿੱਧੀਆਂ ਲਾਈਨਾਂ ਹੀ ਉਸ ਦੀ ਨਰਮਾਈ ਹਨ: ਤੰਬੂ ਕਿਨਾਰੇ ਨੂੰ ਸਿਰਫ਼ ਗੋਲ ਕਰ ਸਕਦਾ ਹੈ।",
     "ਉਨੀ ਸੌ ਅਠਾਸੀ ਵਿੱਚ, ਡੌਨ ਮਿਸ਼ੇਲ ਅਤੇ ਅਰੁਣ ਨੇਤਰਾਵਲੀ ਨੇ ਪੁੱਛਿਆ ਕਿ ਜੇ ਇਹ ਕਿਊਬਿਕ ਹੋਵੇ ਤਾਂ ਇਸ ਤਰ੍ਹਾਂ ਦੀ ਸਭ ਤੋਂ ਵਧੀਆ ਵਕਰ ਕੀ ਹੋ ਸਕਦੀ ਹੈ — ਅਤੇ ਉਹ ਇੱਕ ਜਵਾਬ ਨਹੀਂ, ਇੱਕ ਪਰਿਵਾਰ ਲੈ ਕੇ ਮੁੜੇ।"],
    ["ਇਹ ਪਰਿਵਾਰ ਹਰ ਉਹ ਸਮਰੂਪ ਕਿਊਬਿਕ ਵਕਰ ਹੈ ਜੋ ਚਾਰ ਮੰਗਾਂ ਪੂਰੀਆਂ ਕਰਦੀ ਹੈ।",
     "ਇਹ ਨਿਰਵਿਘਨ ਹੈ — ਮੁੱਲ ਅਤੇ ਢਲਾਨ ਬਿਨਾਂ ਟੁੱਟੇ।",
     "ਇਹ ਠੀਕ ਦੋ ਨਮੂਨਿਆਂ ਤੋਂ ਬਾਹਰ ਜ਼ੀਰੋ 'ਤੇ ਪਹੁੰਚਦੀ ਹੈ, ਇਸ ਲਈ ਹਰ ਨਵਾਂ ਪਿਕਸਲ ਚਾਰ-ਗੁਣਾ-ਚਾਰ ਦਾ ਇਲਾਕਾ ਪੜ੍ਹਦਾ ਹੈ।",
     "ਅਤੇ ਇਹ ਸਮਤਲ ਖੇਤਰ ਨੂੰ ਸਮਤਲ ਹੀ ਦੁਬਾਰਾ ਬਣਾਉਂਦੀ ਹੈ: ਸਥਿਰ ਨਮੂਨੇ ਅੰਦਰ, ਉਹੀ ਸਥਿਰ ਬਾਹਰ।",
     "ਇਹ ਮੰਗਾਂ ਅੱਠ ਅੰਕਾਂ ਵਿੱਚੋਂ ਦੋ ਨੂੰ ਛੱਡ ਕੇ ਸਭ ਠੀਕ ਕਰ ਦਿੰਦੀਆਂ ਹਨ, ਅਤੇ ਬਚੇ ਹੋਏ ਹੀ ਨੌਬ ਹਨ: B ਅਤੇ C।",
     "B ਨੂੰ ਇੱਕ 'ਤੇ ਅਤੇ C ਨੂੰ ਜ਼ੀਰੋ 'ਤੇ ਘੁਮਾਓ: ਕਿਊਬਿਕ B-ਸਪਲਾਈਨ — ਭਰੀ ਹੋਈ, ਹਰ ਥਾਂ ਧਨਾਤਮਕ, ਨਰਮ।",
     "B ਨੂੰ ਜ਼ੀਰੋ ਅਤੇ C ਨੂੰ ਅੱਧਾ ਰੱਖੋ, ਅਤੇ ਇਹ ਕੈਟਮਲ-ਰੋਮ ਸਪਲਾਈਨ ਹੈ — ਹਰ ਉਸ ਨਮੂਨੇ ਵਿੱਚੋਂ ਲੰਘਦੀ ਹੈ ਜਿਸ ਤੋਂ ਇਹ ਦੁਬਾਰਾ ਬਣਾਉਂਦੀ ਹੈ, ਅਤੇ ਹਰ ਪਾਸੇ ਜ਼ੀਰੋ ਤੋਂ ਹੇਠਾਂ ਡੁੱਬਦੀ ਹੈ।",
     "ਅਤੇ ਦੋਵਾਂ ਨੌਬਾਂ ਦੇ ਇੱਕ-ਤਿਹਾਈ 'ਤੇ ਹੋਣ ਨਾਲ ਪੇਪਰ ਦੀ ਮਸ਼ਹੂਰ ਸੈਟਿੰਗ ਬੈਠਦੀ ਹੈ: ਮਿਸ਼ੇਲ ਫਿਲਟਰ।"],
    ["ਇਹ ਨੌਬ ਮੁੜ-ਨਿਰਮਾਣ ਦੇ ਅਸਫਲ ਹੋਣ ਦੇ ਦੋ ਤਰੀਕਿਆਂ ਦਾ ਵਟਾਂਦਰਾ ਕਰਦੇ ਹਨ।",
     "B-ਸਪਲਾਈਨ ਵੱਲ, ਵਕਰ ਧਨਾਤਮਕ ਰਹਿੰਦੀ ਹੈ — ਕੁਝ ਵੀ ਓਵਰਸ਼ੂਟ ਨਹੀਂ ਕਰ ਸਕਦਾ — ਅਤੇ ਕੁਝ ਵੀ ਤਿੱਖਾ ਨਹੀਂ ਰਹਿੰਦਾ: ਇਸ ਆਈਵੀ ਵਾਲੀ ਕੰਧ 'ਤੇ, ਇੱਕ-ਤਿਹਾਈ ਤੱਕ ਸੁੰਗੜਾਉਣ 'ਤੇ, ਇਹ ਬਾਰੀਕ ਵੇਰਵੇ ਦਾ ਸਿਰਫ਼ ਪੰਜਵਾਂ ਹਿੱਸਾ ਹੀ ਬਚਾਉਂਦੀ ਹੈ।",
     "ਕੈਟਮਲ-ਰੋਮ ਵੱਲ, ਲੋਬ ਡੂੰਘੇ ਹੁੰਦੇ ਹਨ, ਕਿਨਾਰਾ ਕੱਸਦਾ ਹੈ — ਅਤੇ ਮੁੜ-ਨਿਰਮਾਣ ਕਿਨਾਰੇ ਦੇ ਨਾਲ ਵਾਲੇ ਸਭ ਤੋਂ ਹਨੇਰੇ ਨਮੂਨੇ ਤੋਂ ਹੇਠਾਂ ਡੁੱਬਦਾ ਹੈ: ਰਿੰਗਿੰਗ।",
     "ਮਿਸ਼ੇਲ ਅਤੇ ਨੇਤਰਾਵਲੀ ਨੇ ਨੌਂ ਮਾਹਿਰ ਨਿਰੀਖਕਾਂ ਨੂੰ ਮੁੜ-ਨਿਰਮਾਣ ਦਿਖਾ ਕੇ ਪੂਰੇ ਪਲੇਨ ਦਾ ਨਕਸ਼ਾ ਬਣਾਇਆ, ਜਦ ਤੱਕ ਇਹ ਆਪਣੇ ਆਪ ਛਾਂਟ ਨਹੀਂ ਗਿਆ: ਇੱਕ ਖੇਤਰ ਵਿੱਚ ਧੁੰਦਲਾਪਨ, ਦੂਜੇ ਵਿੱਚ ਰਿੰਗਿੰਗ।",
     "ਨਕਸ਼ੇ ਉੱਤੇ ਇੱਕ ਲਾਈਨ ਨੇ ਉਹਨਾਂ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਮਾਈ — B ਜਮ੍ਹਾਂ ਦੋ ਗੁਣਾ C ਬਰਾਬਰ ਇੱਕ — ਜਿੱਥੇ ਫਿੱਟ ਕੁਆਡਰੈਟਿਕ ਢੰਗ ਨਾਲ ਕਨਵਰਜ ਹੁੰਦਾ ਹੈ।",
     "ਦੋਵੇਂ ਮਸ਼ਹੂਰ ਫਿਲਟਰ ਉਸ ਲਾਈਨ 'ਤੇ ਬੈਠਦੇ ਹਨ, ਅਤੇ ਸਮਝੌਤਾ ਵੀ: ਇੱਕ-ਤਿਹਾਈ, ਇੱਕ-ਤਿਹਾਈ 'ਤੇ, ਲੋਬ ਕੈਟਮਲ-ਰੋਮ ਦੇ ਅੱਧੇ ਡੂੰਘੇ ਜਾਂਦੇ ਹਨ, ਕਿਨਾਰਾ ਬਾਇਲੀਨੀਅਰ ਜਿੰਨਾ ਕੱਸਿਆ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਇਸ ਛੱਤ ਵਾਲੇ ਕਿਨਾਰੇ 'ਤੇ ਕੁਝ ਵੀ ਰਿੰਗ ਨਹੀਂ ਕਰਦਾ।"],
    ["ਇਹ ਪਰਿਵਾਰ ਕਦੇ ਨਹੀਂ ਗਿਆ।",
     "ਰੈਂਡਰਰ pbrt ਵਿੱਚ ਇਹ ਇੱਕ ਬਿਲਟ-ਇਨ ਮੁੜ-ਨਿਰਮਾਣ ਫਿਲਟਰ ਹੈ, ਅਤੇ ਇਸ ਦੇ ਪੈਰਾਮੀਟਰ ਡਿਫਾਲਟ ਤੌਰ 'ਤੇ ਠੀਕ ਇੱਕ-ਤਿਹਾਈ ਅਤੇ ਇੱਕ-ਤਿਹਾਈ ਹਨ।",
     "ffmpeg ਦੇ ਸਕੇਲਰ ਵਿੱਚ ਬਾਇਕਿਊਬਿਕ ਇਹੀ ਪਰਿਵਾਰ ਹੈ, ਨੌਬ ਦਿਖਦੇ ਹੋਏ: ਇਸ ਦੇ ਦੋ ਪੈਰਾਮੀਟਰ B ਅਤੇ C ਹਨ।",
     "ਅਤੇ ImageMagick ਵਿੱਚ ਬਿਨਾਂ ਫਿਲਟਰ ਚੁਣੇ ਇੱਕ ਫੋਟੋਗ੍ਰਾਫ਼ ਵੱਡਾ ਕਰੋ, ਅਤੇ ਮਿਸ਼ੇਲ ਹੀ ਉਹ ਫਿਲਟਰ ਹੈ ਜਿਸ ਵੱਲ ਇਹ ਹੱਥ ਵਧਾਉਂਦਾ ਹੈ।",
     "ਜੋ ਇਹ ਕਦੇ ਨਹੀਂ ਬਣਿਆ ਉਹ ਇੱਕ ਟੈਕਸਚਰ ਸੈਟਿੰਗ ਹੈ — ਟੈਕਸਚਰ ਰਾਹ ਅਜੇ ਵੀ ਆਪਣੇ ਪੰਜ ਹਾਰਡਵੇਅਰ ਫਿਲਟਰ ਚਲਾਉਂਦਾ ਹੈ — ਅਤੇ ਇਹ ਹਰ ਪਿਕਸਲ ਲਈ ਸੋਲਾਂ ਨਮੂਨੇ ਪੜ੍ਹਦਾ ਹੈ, ਬਾਇਲੀਨੀਅਰ ਦੇ ਚਾਰ ਦੇ ਮੁਕਾਬਲੇ।",
     "ਇੱਕ ਵਿਰੋਧੀ ਹੈ, ਪਰ: ਇੱਕ ਫਿਲਟਰ ਜੋ ਕਿਊਬਿਕ ਤੋਂ ਬਿਲਕੁਲ ਨਹੀਂ ਬਣਿਆ, ਸਗੋਂ ਉਸ ਇੱਕ ਸਿਧਾਂਤਕ ਤੌਰ 'ਤੇ ਸੰਪੂਰਨ ਵਕਰ ਤੋਂ ਬਣਿਆ ਹੈ, ਜਿਸ ਨੂੰ ਆਕਾਰ ਵਿੱਚ ਕੱਟਿਆ ਗਿਆ ਹੈ।",
     "ਉਹ ਅਗਲਾ ਐਪੀਸੋਡ ਹੈ।"],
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
        with open(os.path.join(SUBS, f"mitchell-filtering.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "mitchell-filtering.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Rebuilding the Picture",
              2: "Two Knobs",
              3: "Blur or Ring",
              4: "Where It Lives"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Mitchell Filtering? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 26, 2026) — native-speaker review recommended before publishing.",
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
