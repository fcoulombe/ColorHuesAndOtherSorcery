"""Subtitles for the Fresnel Effect episode — What is the Fresnel Effect?

Split Dec 26, 2026 (Light and Perception split, Package A) from
Reflection beats 3-4 (Ep32): the translation tables below are
those beats' rows, inherited verbatim. Eight languages: the
English track plus sentence-aligned translations in French,
Spanish, Italian, Brazilian Portuguese, European Portuguese,
Chinese and Punjabi (one label per language, Portuguese split
as the sole exception — the series pattern). Translations are
machine drafts (see the script.<lang>.md headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/fresnel-effect.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/fresnel-effect.en.studio.srt (English, pre-shifted by the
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
        "La loi de la réflexion dit où va le rebond.",
        "Elle ne dit rien sur la quantité de lumière qui rebondit — et la réponse est : étonnamment peu, de face, et presque tout, en biais.",
        "La comptabilité est assurée par un ensemble de relations appelées les équations de Fresnel, et pour une lumière qui arrive bien en face, elles se réduisent à une seule petite formule : la part réfléchie est le carré de la différence des deux indices de réfraction, divisé par le carré de leur somme.",
        "Appliquez-la à l'air rencontrant du verre ordinaire et vous obtenez environ quatre pour cent.",
        "Quatre pour cent seulement de la lumière rebondit sur une fenêtre ou une surface de lentille, de face ; le reste traverse.",
        "Sur l'eau, c'est encore moins, environ deux pour cent.",
        "Mais inclinez la rencontre.",
        "À mesure que l'angle d'arrivée grandit, la part réfléchie grimpe — lentement d'abord, puis vite — jusqu'à ce qu'à un angle rasant, la lumière frôlant la surface, la réflexion atteigne cent pour cent.",
        "Toute surface se transforme en miroir à un angle assez faible.",
        "C'est pourquoi une route mouillée devant vous reflète le ciel, pourquoi un lac au coucher du soleil est une nappe d'éblouissement alors que le même lac à midi est presque transparent, et pourquoi une vitrine que vous traversez du regard de face devient un miroir vue de côté.",
    ],
    [
        "Un dernier partage décide de la couleur de l'éclat lui-même.",
        "Quand la lumière se réfléchit sur la surface d'un non-métal — verre, plastique, eau, peau — le rebond est impartial : il renvoie chaque longueur d'onde dans la même proportion qu'à l'arrivée, alors le reflet prend la couleur de la lumière, pas celle de l'objet.",
        "L'éclat blanc sur une pomme rouge est le blanc de la lampe, posé sur la surface ; le rouge de la pomme vit dans le rebond diffus en dessous, fait de lumière qui est entrée et ressortie.",
        "Les métaux jouent selon d'autres règles.",
        "Dans un métal, la lumière entrante ne pénètre jamais vraiment — elle est renvoyée à la surface même, fortement, à tout angle, et inégalement à travers le spectre.",
        "L'or renvoie les jaunes et les rouges presque entièrement et avale une bonne part du bleu ; le cuivre fait de même, décalé vers le rouge.",
        "Alors pour un métal, la réflexion est la couleur : il n'y a pas de couche diffuse en dessous pour faire le travail.",
        "L'argent et l'aluminium réfléchissent presque tout, presque uniformément — c'est pourquoi les meilleurs miroirs sont en métal, et pourquoi ils vous montrent la couleur de la lumière plutôt que la leur.",
        "Ensuite, la plus grande part : la lumière qui ne rebondit pas, et qui plie à la place.",
    ],
]

ES = [
    [
        "La ley de la reflexión dice adónde va el rebote.",
        "No dice nada sobre cuánta luz rebota, y la respuesta es: sorprendentemente poca, de frente, y casi toda, en ángulo.",
        "La contabilidad la lleva un conjunto de relaciones llamadas ecuaciones de Fresnel, y para la luz que llega de frente se reducen a una pequeña fórmula: la parte reflejada es el cuadrado de la diferencia de los dos índices de refracción, dividido por el cuadrado de su suma.",
        "Aplícala al aire encontrándose con vidrio ordinario y obtienes alrededor de un cuatro por ciento.",
        "Solo el cuatro por ciento de la luz rebota en una ventana o en la superficie de una lente, de frente; el resto pasa a través.",
        "En el agua es aún menos, alrededor de un dos por ciento.",
        "Pero inclina el encuentro.",
        "A medida que crece el ángulo de llegada, la parte reflejada sube —despacio al principio, luego rápido— hasta que, en un ángulo rasante, con la luz rozando la superficie, la reflexión alcanza el cien por ciento.",
        "Toda superficie se convierte en espejo a un ángulo lo bastante bajo.",
        "Por eso una carretera mojada frente a ti refleja el cielo, por eso un lago al atardecer es una lámina de resplandor mientras que el mismo lago al mediodía es casi transparente, y por eso un escaparate que puedes atravesar con la mirada de frente se vuelve un espejo desde el lado.",
    ],
    [
        "Una división más decide el color del brillo mismo.",
        "Cuando la luz se refleja en la superficie de un no metal —vidrio, plástico, agua, piel— el rebote es imparcial: devuelve cada longitud de onda en la misma proporción en que llegó, así que el brillo toma el color de la luz, no el del objeto.",
        "El destello blanco en una manzana roja es el blanco de la lámpara, cabalgando sobre la superficie; el rojo de la manzana vive en el rebote difuso debajo de él, hecho de luz que entró y volvió a salir.",
        "Los metales juegan con otras reglas.",
        "En un metal, la luz entrante nunca llega realmente a entrar: es devuelta en la propia superficie, con fuerza, en todos los ángulos, y de manera desigual a través del espectro.",
        "El oro devuelve los amarillos y los rojos casi por completo y se traga buena parte del azul; el cobre hace lo mismo, desplazado hacia el rojo.",
        "Así que en un metal, la reflexión es el color: no hay capa difusa debajo que haga el trabajo.",
        "La plata y el aluminio reflejan casi todo, casi uniformemente, por eso los mejores espejos son de metal, y por eso te muestran el color de la luz en lugar del suyo.",
        "A continuación, la parte mayor: la luz que no rebota, y que en cambio se dobla.",
    ],
]

IT = [
    [
        "La legge della riflessione dice dove va il rimbalzo.",
        "Non dice nulla su quanta luce rimbalza — e la risposta è: sorprendentemente poca, frontalmente, e quasi tutta, di sbieco.",
        "La contabilità è tenuta da un insieme di relazioni chiamate equazioni di Fresnel, e per la luce che arriva dritta di fronte si riducono a una piccola formula: la parte riflessa è il quadrato della differenza dei due indici di rifrazione, diviso per il quadrato della loro somma.",
        "Applicala all'aria che incontra il vetro comune e ottieni circa il quattro per cento.",
        "Solo il quattro per cento della luce rimbalza su una finestra o sulla superficie di una lente, frontalmente; il resto passa attraverso.",
        "Sull'acqua è ancora meno, circa il due per cento.",
        "Ma inclina l'incontro.",
        "Man mano che l'angolo di arrivo cresce, la parte riflessa sale — lentamente all'inizio, poi in fretta — finché, a un angolo radente, con la luce che sfiora la superficie, la riflessione raggiunge il cento per cento.",
        "Ogni superficie diventa uno specchio a un angolo abbastanza basso.",
        "Ecco perché una strada bagnata davanti a te specchia il cielo, perché un lago al tramonto è una lastra di abbagliamento mentre lo stesso lago a mezzogiorno è quasi trasparente, e perché una vetrina che puoi guardare attraverso, di fronte, diventa uno specchio di lato.",
    ],
    [
        "Un'ultima divisione decide il colore della lucentezza stessa.",
        "Quando la luce si riflette sulla superficie di un non-metallo — vetro, plastica, acqua, pelle — il rimbalzo è imparziale: restituisce ogni lunghezza d'onda nella stessa proporzione in cui è arrivata, così il riflesso prende il colore della luce, non quello dell'oggetto.",
        "Il bagliore bianco su una mela rossa è il bianco della lampada, in groppa alla superficie; il rosso della mela vive nel rimbalzo diffuso sotto di esso, fatto di luce che è entrata ed è tornata fuori.",
        "I metalli giocano con altre regole.",
        "In un metallo, la luce in arrivo non riesce mai davvero a entrare: viene respinta alla superficie stessa, con forza, a ogni angolo, e in modo diseguale attraverso lo spettro.",
        "L'oro respinge i gialli e i rossi quasi completamente e inghiotte buona parte del blu; il rame fa lo stesso, spostato verso il rosso.",
        "Così per un metallo, la riflessione è il colore: non c'è uno strato diffuso sotto che faccia il lavoro.",
        "Argento e alluminio riflettono quasi tutto, quasi uniformemente — ecco perché i migliori specchi sono di metallo, e perché ti mostrano il colore della luce invece del loro.",
        "Poi, la parte più grande: la luce che non rimbalza, e che invece si piega.",
    ],
]

PT_BR = [
    [
        "A lei da reflexão diz para onde vai o ricochete.",
        "Ela não diz nada sobre quanta luz ricocheteia — e a resposta é: surpreendentemente pouca, de frente, e quase tudo, de viés.",
        "A contabilidade é feita por um conjunto de relações chamadas equações de Fresnel, e para a luz que chega bem de frente elas colapsam em uma única formulazinha: a parcela refletida é o quadrado da diferença dos dois índices de refração, dividido pelo quadrado da soma deles.",
        "Aplique isso ao ar encontrando vidro comum e você obtém cerca de quatro por cento.",
        "Apenas quatro por cento da luz ricocheteia em uma janela ou na superfície de uma lente, de frente; o resto atravessa.",
        "Na água é ainda menos, cerca de dois por cento.",
        "Mas incline o encontro.",
        "À medida que o ângulo de chegada cresce, a parcela refletida sobe — devagar no começo, depois rápido — até que, em um ângulo rasante, com a luz roçando a superfície, a reflexão atinge cem por cento.",
        "Toda superfície vira um espelho em um ângulo baixo o bastante.",
        "É por isso que uma estrada molhada à sua frente espelha o céu, por que um lago ao pôr do sol é uma lâmina de ofuscamento enquanto o mesmo lago ao meio-dia é quase transparente, e por que uma vitrine que você atravessa com o olhar de frente vira um espelho vista de lado.",
    ],
    [
        "Mais uma divisão decide a cor do próprio brilho.",
        "Quando a luz se reflete na superfície de um não metal — vidro, plástico, água, pele — o ricochete é imparcial: ele devolve cada comprimento de onda na mesma proporção em que chegou, então o brilho assume a cor da luz, não a do objeto.",
        "O fulgor branco sobre uma maçã vermelha é o branco da lâmpada, montado na superfície; o vermelho da maçã vive no ricochete difuso embaixo dele, feito de luz que entrou e voltou a sair.",
        "Os metais jogam com outras regras.",
        "Em um metal, a luz que chega nunca realmente entra — ela é devolvida na própria superfície, com força, em todos os ângulos, e de forma desigual ao longo do espectro.",
        "O ouro devolve os amarelos e vermelhos quase por completo e engole boa parte do azul; o cobre faz o mesmo, deslocado para o vermelho.",
        "Então, para um metal, a reflexão é a cor: não há camada difusa embaixo para fazer o trabalho.",
        "A prata e o alumínio refletem quase tudo, quase por igual — é por isso que os melhores espelhos são de metal, e por que eles mostram a cor da luz em vez da deles.",
        "A seguir, a parcela maior: a luz que não ricocheteia, e que em vez disso se dobra.",
    ],
]

PT_PT = [
    [
        "A lei da reflexão diz para onde vai o ressalto.",
        "Não diz nada sobre quanta luz ressalta — e a resposta é: surpreendentemente pouca, de frente, e quase tudo, de viés.",
        "A contabilidade é feita por um conjunto de relações chamadas equações de Fresnel, e para a luz que chega bem de frente elas colapsam numa única formulazinha: a parcela refletida é o quadrado da diferença dos dois índices de refração, dividido pelo quadrado da soma deles.",
        "Aplique isso ao ar a encontrar vidro comum e obtém cerca de quatro por cento.",
        "Apenas quatro por cento da luz ressalta numa janela ou na superfície de uma lente, de frente; o resto atravessa.",
        "Na água é ainda menos, cerca de dois por cento.",
        "Mas incline o encontro.",
        "À medida que o ângulo de chegada cresce, a parcela refletida sobe — devagar no início, depois depressa — até que, num ângulo rasante, com a luz a roçar a superfície, a reflexão atinge cem por cento.",
        "Toda a superfície se torna um espelho a um ângulo suficientemente baixo.",
        "É por isso que uma estrada molhada à sua frente espelha o céu, porque um lago ao pôr do sol é uma lâmina de encandeamento enquanto o mesmo lago ao meio-dia é quase transparente, e porque uma montra que atravessa com o olhar de frente se torna um espelho vista de lado.",
    ],
    [
        "Mais uma divisão decide a cor do próprio brilho.",
        "Quando a luz se reflete na superfície de um não-metal — vidro, plástico, água, pele — o ressalto é imparcial: devolve cada comprimento de onda na mesma proporção em que chegou, logo o brilho assume a cor da luz, não a do objeto.",
        "O fulgor branco sobre uma maçã vermelha é o branco da lâmpada, montado na superfície; o vermelho da maçã vive no ressalto difuso por baixo dele, feito de luz que entrou e voltou a sair.",
        "Os metais jogam com outras regras.",
        "Num metal, a luz que chega nunca entra realmente — é devolvida na própria superfície, com força, em todos os ângulos, e de forma desigual ao longo do espetro.",
        "O ouro devolve os amarelos e vermelhos quase por completo e engole boa parte do azul; o cobre faz o mesmo, deslocado para o vermelho.",
        "Então, para um metal, a reflexão é a cor: não há camada difusa por baixo para fazer o trabalho.",
        "A prata e o alumínio refletem quase tudo, quase por igual — é por isso que os melhores espelhos são de metal, e porque eles mostram a cor da luz em vez da deles.",
        "A seguir, a parcela maior: a luz que não ressalta, e que em vez disso se dobra.",
    ],
]

ZH = [
    [
        "反射定律说明反弹去往何处。",
        "它对有多少光发生反弹只字未提——而答案是：正面迎击时出奇地少，斜着来时则几乎全部。",
        "这笔账由一组称为菲涅耳方程的关系来记，对于正面直射的光，它们会坍缩成一个小公式：反射的份额等于两个折射率之差的平方，除以两者之和的平方。",
        "把它用在空气遇到普通玻璃上，你会得到大约百分之四。",
        "只有百分之四的光会从窗户或镜头表面正面反弹；其余的都穿了过去。",
        "在水面上还要更少，大约百分之二。",
        "但把这次相遇倾斜一下。",
        "随着到达角度增大，反射的份额随之攀升——起初缓慢，然后迅速——直到在掠射角下，光贴着表面掠过，反射达到百分之百。",
        "每块表面在足够浅的角度下都会变成一面镜子。",
        "这就是为什么你前方湿漉漉的路面会映出天空，为什么日落时的湖面是一片耀眼的强光，而同一片湖在正午却几乎透明，为什么一扇你正对着能看透的商店橱窗，从侧面看却成了一面镜子。",
    ],
    [
        "还有最后一重分野，决定着光泽本身的颜色。",
        "当光从非金属——玻璃、塑料、水、皮肤——的表面反射时，反弹是公正的：它把每个波长都按到来的相同比例送回，所以高光呈现的是光的颜色，而不是物体的颜色。",
        "红苹果上的白色亮光是灯的白色，骑在表面之上；苹果的红色活在它下面的漫反射里，来自那些进去了又出来的光。",
        "金属遵循的是另一套规则。",
        "在金属中，进来的光从未真正进入内部——它就在表面本身被送回，强劲，在每个角度都是如此，而且在整个光谱上并不均匀。",
        "金几乎完全送回黄色和红色，吞掉大部分蓝色；铜也是如此，只是偏向更红。",
        "所以对金属而言，反射就是颜色：下面没有漫反射层来做这件事。",
        "银和铝反射几乎一切，而且几乎均匀——这就是为什么最好的镜子是金属做的，也是为什么它们向你展示的是光的颜色，而不是它们自己的颜色。",
        "接下来，是更大的那一份：不反弹、而是转而弯曲的光。",
    ],
]

PA = [
    [
        "ਪਰਾਵਰਤਨ ਦਾ ਨਿਯਮ ਦੱਸਦਾ ਹੈ ਕਿ ਉਛਾਲ ਕਿੱਥੇ ਜਾਂਦਾ ਹੈ।",
        "ਇਹ ਇਸ ਬਾਰੇ ਕੁਝ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਕਿੰਨੀ ਰੋਸ਼ਨੀ ਉਛਲਦੀ ਹੈ — ਅਤੇ ਜਵਾਬ ਹੈ: ਹੈਰਾਨ ਕਰਨ ਵਾਲੀ ਥੋੜ੍ਹੀ, ਸਾਹਮਣਿਓਂ, ਅਤੇ ਲਗਭਗ ਸਾਰੀ, ਤਿਰਛੇ ਕੋਣ 'ਤੇ।",
        "ਹਿਸਾਬ-ਕਿਤਾਬ ਸੰਬੰਧਾਂ ਦੇ ਇੱਕ ਸਮੂਹ ਦੁਆਰਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਫ੍ਰੇਨਲ ਸਮੀਕਰਨ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਸਿੱਧੇ ਸਾਹਮਣਿਓਂ ਆਉਣ ਵਾਲੀ ਰੋਸ਼ਨੀ ਲਈ ਇਹ ਇੱਕ ਛੋਟੇ ਜਿਹੇ ਫਾਰਮੂਲੇ ਵਿੱਚ ਸਿਮਟ ਜਾਂਦੇ ਹਨ: ਪਰਾਵਰਤਿਤ ਹਿੱਸਾ ਦੋ ਅਪਵਰਤਨ ਸੂਚਕਾਂਕਾਂ ਦੇ ਅੰਤਰ ਦਾ ਵਰਗ ਹੁੰਦਾ ਹੈ, ਉਨ੍ਹਾਂ ਦੇ ਜੋੜ ਦੇ ਵਰਗ ਨਾਲ ਭਾਗ ਕੀਤਾ ਹੋਇਆ।",
        "ਇਸ ਨੂੰ ਹਵਾ ਦੇ ਆਮ ਸ਼ੀਸ਼ੇ ਨਾਲ ਮਿਲਣ 'ਤੇ ਚਲਾਓ ਅਤੇ ਤੁਹਾਨੂੰ ਲਗਭਗ ਚਾਰ ਪ੍ਰਤੀਸ਼ਤ ਮਿਲਦਾ ਹੈ।",
        "ਸਾਹਮਣਿਓਂ, ਖਿੜਕੀ ਜਾਂ ਲੈਂਜ਼ ਦੀ ਸਤਹ ਤੋਂ ਰੋਸ਼ਨੀ ਦਾ ਸਿਰਫ਼ ਚਾਰ ਪ੍ਰਤੀਸ਼ਤ ਹੀ ਵਾਪਸ ਉਛਲਦਾ ਹੈ; ਬਾਕੀ ਅੰਦਰੋਂ ਲੰਘ ਜਾਂਦੀ ਹੈ।",
        "ਪਾਣੀ ਤੋਂ ਇਹ ਹੋਰ ਵੀ ਘੱਟ ਹੈ, ਲਗਭਗ ਦੋ ਪ੍ਰਤੀਸ਼ਤ।",
        "ਪਰ ਮੁਲਾਕਾਤ ਨੂੰ ਝੁਕਾਓ।",
        "ਜਿਵੇਂ-ਜਿਵੇਂ ਪਹੁੰਚਣ ਦਾ ਕੋਣ ਵਧਦਾ ਹੈ, ਪਰਾਵਰਤਿਤ ਹਿੱਸਾ ਚੜ੍ਹਦਾ ਹੈ — ਪਹਿਲਾਂ ਹੌਲੀ, ਫਿਰ ਤੇਜ਼ — ਜਦੋਂ ਤੱਕ ਚਰਾਉਣ ਵਾਲੇ ਕੋਣ 'ਤੇ, ਰੋਸ਼ਨੀ ਸਤਹ ਦੇ ਨਾਲ-ਨਾਲ ਸਰਕਦੀ ਹੋਈ, ਪਰਾਵਰਤਨ ਸੌ ਪ੍ਰਤੀਸ਼ਤ ਤੱਕ ਨਹੀਂ ਪਹੁੰਚ ਜਾਂਦਾ।",
        "ਹਰ ਸਤਹ ਕਾਫ਼ੀ ਘੱਟ ਕੋਣ 'ਤੇ ਸ਼ੀਸ਼ੇ ਵਿੱਚ ਬਦਲ ਜਾਂਦੀ ਹੈ।",
        "ਇਸੇ ਲਈ ਤੁਹਾਡੇ ਸਾਹਮਣੇ ਗਿੱਲੀ ਸੜਕ ਅਸਮਾਨ ਨੂੰ ਸ਼ੀਸ਼ੇ ਵਾਂਗ ਦਿਖਾਉਂਦੀ ਹੈ, ਇਸੇ ਲਈ ਸੂਰਜ ਡੁੱਬਣ ਵੇਲੇ ਝੀਲ ਚਮਕ ਦੀ ਇੱਕ ਚਾਦਰ ਹੁੰਦੀ ਹੈ ਜਦੋਂ ਕਿ ਉਹੀ ਝੀਲ ਦੁਪਹਿਰ ਨੂੰ ਲਗਭਗ ਪਾਰਦਰਸ਼ੀ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਇਸੇ ਲਈ ਦੁਕਾਨ ਦੀ ਖਿੜਕੀ ਜਿਸ ਵਿੱਚੋਂ ਤੁਸੀਂ ਸਾਹਮਣਿਓਂ ਵੇਖ ਸਕਦੇ ਹੋ, ਪਾਸੇ ਤੋਂ ਸ਼ੀਸ਼ਾ ਬਣ ਜਾਂਦੀ ਹੈ।",
    ],
    [
        "ਇੱਕ ਹੋਰ ਵੰਡ ਖੁਦ ਚਮਕ ਦਾ ਰੰਗ ਤੈਅ ਕਰਦੀ ਹੈ।",
        "ਜਦੋਂ ਰੋਸ਼ਨੀ ਕਿਸੇ ਗੈਰ-ਧਾਤ — ਸ਼ੀਸ਼ਾ, ਪਲਾਸਟਿਕ, ਪਾਣੀ, ਚਮੜੀ — ਦੀ ਸਤਹ ਤੋਂ ਪਰਾਵਰਤਿਤ ਹੁੰਦੀ ਹੈ, ਤਾਂ ਉਛਾਲ ਨਿਰਪੱਖ ਹੁੰਦਾ ਹੈ: ਇਹ ਹਰ ਤਰੰਗ-ਲੰਬਾਈ ਨੂੰ ਉਸੇ ਅਨੁਪਾਤ ਵਿੱਚ ਵਾਪਸ ਕਰਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਇਹ ਆਈ ਸੀ, ਇਸ ਲਈ ਹਾਈਲਾਈਟ ਰੋਸ਼ਨੀ ਦਾ ਰੰਗ ਲੈਂਦੀ ਹੈ, ਵਸਤੂ ਦਾ ਨਹੀਂ।",
        "ਲਾਲ ਸੇਬ 'ਤੇ ਚਿੱਟੀ ਚਮਕ ਲੈਂਪ ਦੀ ਚਿੱਟੀ ਹੈ, ਸਤਹ 'ਤੇ ਸਵਾਰ; ਸੇਬ ਦਾ ਲਾਲ ਰੰਗ ਇਸ ਦੇ ਹੇਠਾਂ ਵਿਸਰਿਤ ਉਛਾਲ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ, ਉਸ ਰੋਸ਼ਨੀ ਤੋਂ ਜੋ ਅੰਦਰ ਗਈ ਅਤੇ ਵਾਪਸ ਬਾਹਰ ਆਈ।",
        "ਧਾਤਾਂ ਵੱਖਰੇ ਨਿਯਮਾਂ ਨਾਲ ਖੇਡਦੀਆਂ ਹਨ।",
        "ਕਿਸੇ ਧਾਤ ਵਿੱਚ, ਆਉਣ ਵਾਲੀ ਰੋਸ਼ਨੀ ਕਦੇ ਸੱਚਮੁੱਚ ਅੰਦਰ ਨਹੀਂ ਜਾਂਦੀ — ਇਹ ਸਤਹ 'ਤੇ ਹੀ, ਜ਼ੋਰ ਨਾਲ, ਹਰ ਕੋਣ 'ਤੇ, ਅਤੇ ਸਪੈਕਟ੍ਰਮ ਵਿੱਚ ਅਸਮਾਨ ਤੌਰ 'ਤੇ ਵਾਪਸ ਮੋੜ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ।",
        "ਸੋਨਾ ਪੀਲੇ ਅਤੇ ਲਾਲ ਰੰਗਾਂ ਨੂੰ ਲਗਭਗ ਪੂਰੀ ਤਰ੍ਹਾਂ ਵਾਪਸ ਮੋੜਦਾ ਹੈ ਅਤੇ ਨੀਲੇ ਦਾ ਬਹੁਤਾ ਹਿੱਸਾ ਨਿਗਲ ਜਾਂਦਾ ਹੈ; ਤਾਂਬਾ ਵੀ ਇਹੀ ਕਰਦਾ ਹੈ, ਹੋਰ ਲਾਲ ਵੱਲ ਖਿਸਕਿਆ ਹੋਇਆ।",
        "ਇਸ ਲਈ ਕਿਸੇ ਧਾਤ ਲਈ, ਪਰਾਵਰਤਨ ਹੀ ਰੰਗ ਹੈ: ਕੰਮ ਕਰਨ ਲਈ ਹੇਠਾਂ ਕੋਈ ਵਿਸਰਿਤ ਪਰਤ ਨਹੀਂ ਹੈ।",
        "ਚਾਂਦੀ ਅਤੇ ਐਲੂਮੀਨੀਅਮ ਲਗਭਗ ਸਭ ਕੁਝ, ਲਗਭਗ ਬਰਾਬਰ ਪਰਾਵਰਤਿਤ ਕਰਦੇ ਹਨ — ਇਸੇ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ ਸ਼ੀਸ਼ੇ ਧਾਤ ਦੇ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਇਸੇ ਲਈ ਉਹ ਤੁਹਾਨੂੰ ਆਪਣੇ ਰੰਗ ਦੀ ਬਜਾਏ ਰੋਸ਼ਨੀ ਦਾ ਰੰਗ ਦਿਖਾਉਂਦੇ ਹਨ।",
        "ਅੱਗੇ, ਵੱਡਾ ਹਿੱਸਾ: ਉਹ ਰੋਸ਼ਨੀ ਜੋ ਉਛਲਦੀ ਨਹੀਂ, ਅਤੇ ਇਸ ਦੀ ਬਜਾਏ ਮੁੜ ਜਾਂਦੀ ਹੈ।",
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
        with open(os.path.join(SUBS, f"fresnel-effect.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "fresnel-effect.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Fresnel: How Much Bounces at All', 2: 'Why Metal Shines Colored and Plastic Shines White'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is the Fresnel Effect? ({NAMES[lang]})",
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
