"""Subtitles for the White Balance episode — What is White Balance?

Created Dec 20, 2026, with the episode (Ep57 of the 101-episode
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

Outputs: subtitles/white-balance.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/white-balance.en.studio.srt (English, pre-shifted by the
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
        "Chauffez un bloc de matériau qui absorbe tout, et il rougeoie : rouge terne, puis orange, puis blanc-jaune, blanc, blanc-bleu.",
        "Les physiciens l'appellent un corps noir ; son éclat ne dépend que de la température, donc sa couleur est nommée par cette température, en kelvin — la règle de la photographie pour la couleur de la lumière.",
        "Une flamme de bougie rougeoie à moins de deux mille kelvin.",
        "Une ampoule domestique : deux mille sept cents ; le tungstène de studio : trois mille deux cents.",
        "La lumière du jour à midi est près de cinq mille six cents, le ciel couvert plus près de six mille cinq cents, l'ombre plus haut.",
        "Remarquez le piège : la lumière que nous appelons chaude — bougie, lampe — est froide sur la règle, et celle que nous appelons froide, le bleu de l'ombre, est la plus chaude.",
        "Chaud et froid décrivent la pièce ; kelvin décrit le four qui lui correspondrait.",
        "Tubes fluorescents et DEL reçoivent une température de couleur corrélée : la température de corps noir à laquelle leur couleur ressemble le plus, plus une teinte que le nombre ne peut pas dire.",
    ],
    [
        "Alors : si la lumière de lampe est si orange, pourquoi une page blanche a-t-elle l'air blanche dessous ?",
        "Parce que votre système visuel triche, continûment et bien.",
        "Il estime la couleur de la lumière sur la scène et l'escompte — baisse l'orange, rééquilibre le monde — pour que les objets gardent leurs couleurs connues.",
        "Le tour, l'adaptation chromatique, fait que vous ne remarquez jamais le passage de la lumière du jour à une pièce éclairée à la lampe, bien que la lumière de votre rétine ait changé au-delà de toute reconnaissance.",
        "Un capteur d'appareil n'a pas un tel réflexe.",
        "Il compte les photons à travers des filtres rouge, vert, bleu, et rapporte ce qui est arrivé, dominante incluse.",
        "Photographiez cette page sous l'ampoule, réglé pour la lumière du jour, et le fichier dit orange — parce qu'au capteur, elle l'était.",
        "La balance des blancs est le substitut de l'appareil pour l'adaptation gratuite de votre cerveau : une estimation de la couleur de la lumière, et une correction qui l'enlève, pour que les choses neutres sortent neutres dans le fichier.",
        "Tout le reste est la façon dont l'estimation est faite, et dont elle échoue.",
    ],
    [
        "La correction elle-même est presque décevamment simple.",
        "La lumière chaude pousse le rouge fort, affame le bleu ; les gains corrigent — le vert comme référence, le bleu vers le haut, le rouge vers le bas — jusqu'à ce que le neutre rende des valeurs égales dans les trois.",
        "Trois boutons de volume, réglés une fois pour toute l'image.",
        "Le métier est dans l'estimation.",
        "La balance automatique doit deviner la couleur de la lumière à partir de la seule image ; son pari, l'hypothèse du monde gris : les couleurs d'une scène, moyennées, devraient sortir grises — la teinte de la moyenne est celle de la lumière, à diviser.",
        "Le pari gagne étonnamment souvent ; ses échecs sont de bonnes photographies : remplissez le cadre de pelouse verte, et l'appareil traîne l'herbe vers le gris, pousse la peau dans l'autre sens.",
        "Placez un sujet entre une lampe tungstène et une fenêtre — deux couleurs de lumière dans un cadre, et une paire de gains peut neutraliser l'une ou l'autre, jamais les deux.",
        "La carte grise, dans la lumière même de la scène, met fin aux devinettes : mesurez la lumière, ne l'inférez pas.",
    ],
    [
        "Le film n'avait pas de boutons après coup, alors la décision vivait dans le matériau.",
        "Le film couleur venait en deux balances — lumière du jour, tungstène — et choisir mal signifiait la dominante, ou un gel faisant physiquement ce que les gains font arithmétiquement.",
        "La capture numérique a déplacé la décision, et où elle atterrit dépend du fichier.",
        "Dans un fichier brut, la balance des blancs n'est pas appliquée : c'est une note — ce que la lumière a été estimée être — et les gains viennent plus tard, à la conversion, d'un logiciel libre de redécider.",
        "Dans un JPEG, les gains sont appliqués avant de sauvegarder ; la correction est cuite — un JPEG mal balancé peut être retouché, jamais redécidé.",
        "Ce qui laisse le dernier mot : la neutralité est une cible, pas une loi.",
        "Équilibrez pour la lumière de la fenêtre, et laissez la lampe partir en orange théâtral.",
        "La balance des blancs est l'appareil admettant que la couleur est une interprétation — et vous la remettant.",
        "Cela ferme le côté capture de la série : la lumière dirigée, comptée, et finalement interprétée.",
    ],
]

ES = [
    [
        "Calienta un bloque de material que lo absorbe todo, y brilla: rojo apagado, luego naranja, luego blanco amarillento, blanco, blanco azulado.",
        "Los físicos lo llaman un cuerpo negro; su brillo depende solo de la temperatura, así que su color se nombra por esa temperatura, en kelvin —la regla de la fotografía para el color de la luz.",
        "Una llama de vela brilla por debajo de dos mil kelvin.",
        "Una bombilla doméstica: dos mil setecientos; el tungsteno de estudio: tres mil doscientos.",
        "La luz del día al mediodía está cerca de cinco mil seiscientos, el cielo nublado más cerca de seis mil quinientos, la sombra más alto.",
        "Observa la trampa: la luz que llamamos cálida —vela, lámpara— es fría en la regla, y la que llamamos fría, el azul de la sombra, es la más caliente.",
        "Cálido y frío describen la habitación; kelvin describe el horno que la igualaría.",
        "Los tubos fluorescentes y los LED reciben una temperatura de color correlacionada: la temperatura de cuerpo negro a la que su color más se parece, más un tinte que el número no puede decir.",
    ],
    [
        "Entonces: si la luz de lámpara es tan naranja, ¿por qué una página blanca se ve blanca bajo ella?",
        "Porque tu sistema visual hace trampa, continuamente y bien.",
        "Estima el color de la luz sobre la escena y lo descuenta —baja el naranja, reequilibra el mundo— para que los objetos mantengan sus colores conocidos.",
        "El truco, la adaptación cromática, hace que nunca notes pasar de la luz del día a una habitación con lámpara, aunque la luz en tu retina haya cambiado más allá del reconocimiento.",
        "Un sensor de cámara no tiene tal reflejo.",
        "Cuenta fotones a través de filtros rojo, verde, azul, e informa de lo que llegó, dominante incluida.",
        "Fotografía esa página bajo la bombilla, ajustada para luz del día, y el archivo dice naranja —porque, en el sensor, lo era.",
        "El balance de blancos es el sustituto de la cámara para la adaptación gratuita de tu cerebro: una estimación del color de la luz, y una corrección que la elimina, para que las cosas neutras salgan neutras en el archivo.",
        "Todo lo demás es cómo se hace la estimación, y cómo falla.",
    ],
    [
        "La corrección en sí es casi decepcionantemente simple.",
        "La luz cálida empuja el rojo con fuerza, hambrea el azul; las ganancias lo corrigen —el verde como referencia, el azul hacia arriba, el rojo hacia abajo— hasta que lo neutro devuelva valores iguales en los tres.",
        "Tres perillas de volumen, ajustadas una vez para toda la imagen.",
        "El oficio está en la estimación.",
        "El balance automático debe adivinar el color de la luz a partir de la imagen sola; su apuesta, la suposición del mundo gris: los colores de una escena, promediados, deberían salir grises —el tinte del promedio es el de la luz, a dividir.",
        "La apuesta gana sorprendentemente a menudo; sus fallos son buenas fotografías: llena el encuadre de césped verde, y la cámara arrastra la hierba hacia el gris, empuja la piel en sentido contrario.",
        "Coloca un sujeto entre una lámpara de tungsteno y una ventana —dos colores de luz en un encuadre, y un par de ganancias puede neutralizar cualquiera de los dos, nunca ambos.",
        "La carta gris, en la propia luz de la escena, acaba con las adivinanzas: mide la luz, no la infieras.",
    ],
    [
        "La película no tenía perillas después, así que la decisión vivía en el material.",
        "La película en color venía en dos balances —luz del día, tungsteno— y elegir mal significaba la dominante, o un gel haciendo físicamente lo que las ganancias hacen aritméticamente.",
        "La captura digital movió la decisión, y dónde aterriza depende del archivo.",
        "En un archivo crudo, el balance de blancos no se aplica: es una nota —lo que se estimó que era la luz— y las ganancias vienen después, en la conversión, de un software libre de redecidir.",
        "En un JPEG, las ganancias se aplican antes de guardar; la corrección está cocida —un JPEG mal balanceado puede retocarse, nunca redecidirse.",
        "Lo que deja la última palabra: la neutralidad es un objetivo, no una ley.",
        "Balancea para la luz de la ventana, y deja que la lámpara se vaya a naranja teatral.",
        "El balance de blancos es la cámara admitiendo que el color es una interpretación —y entregándotela.",
        "Eso cierra el lado de captura de la serie: luz dirigida, contada, y finalmente interpretada.",
    ],
]

IT = [
    [
        "Scalda un blocco di materiale che assorbe tutto, e si accende: rosso spento, poi arancione, poi bianco-giallo, bianco, bianco-blu.",
        "I fisici lo chiamano un corpo nero; il suo bagliore dipende solo dalla temperatura, così il suo colore è nominato da quella temperatura, in kelvin — il righello della fotografia per il colore della luce.",
        "Una fiamma di candela brilla sotto i duemila kelvin.",
        "Una lampadina domestica: duemilasettecento; il tungsteno da studio: tremiladuecento.",
        "La luce del giorno a mezzogiorno è vicino ai cinquemilaseicento, il cielo coperto più vicino ai seimilacinquecento, l'ombra più su.",
        "Nota la trappola: la luce che chiamiamo calda — candela, lampada — è fredda sul righello, e quella che chiamiamo fredda, il blu dell'ombra, è la più calda.",
        "Caldo e freddo descrivono la stanza; kelvin descrive la fornace che la eguaglierebbe.",
        "Tubi fluorescenti e LED ricevono una temperatura di colore correlata: la temperatura di corpo nero a cui il loro colore più somiglia, più una tinta che il numero non può dire.",
    ],
    [
        "Quindi: se la luce di lampada è così arancione, perché una pagina bianca sembra bianca sotto di essa?",
        "Perché il tuo sistema visivo bara, continuamente e bene.",
        "Stima il colore della luce sulla scena e lo sconta — abbassa l'arancione, riequilibra il mondo — così che gli oggetti mantengano i loro colori noti.",
        "Il trucco, l'adattamento cromatico, fa sì che tu non noti mai il passaggio dalla luce del giorno a una stanza a lampada, benché la luce sulla tua retina sia cambiata oltre ogni riconoscimento.",
        "Un sensore di fotocamera non ha un tale riflesso.",
        "Conta i fotoni attraverso filtri rosso, verde, blu e riporta ciò che è arrivato, dominante inclusa.",
        "Fotografa quella pagina sotto la lampadina, impostata per la luce del giorno, e il file dice arancione — perché, al sensore, lo era.",
        "Il bilanciamento del bianco è il sostituto della fotocamera per l'adattamento gratuito del tuo cervello: una stima del colore della luce, e una correzione che la rimuove, così che le cose neutre escano neutre nel file.",
        "Tutto il resto è come la stima viene fatta, e come fallisce.",
    ],
    [
        "La correzione stessa è quasi deludentemente semplice.",
        "La luce calda spinge forte il rosso, affama il blu; i guadagni correggono — il verde come riferimento, il blu su, il rosso giù — finché il neutro restituisce valori uguali in tutti e tre.",
        "Tre manopole di volume, impostate una volta per l'intera immagine.",
        "Il mestiere è nella stima.",
        "Il bilanciamento automatico deve indovinare il colore della luce dalla sola immagine; la sua scommessa, l'assunzione del mondo grigio: i colori di una scena, mediati, dovrebbero uscire grigi — la tinta della media è quella della luce, da dividere via.",
        "La scommessa vince sorprendentemente spesso; i suoi fallimenti sono buone fotografie: riempi l'inquadratura di prato verde, e la fotocamera trascina l'erba verso il grigio, spinge la pelle dall'altra parte.",
        "Metti un soggetto tra una lampada al tungsteno e una finestra — due colori di luce in un'inquadratura, e un paio di guadagni può neutralizzare l'una o l'altra, mai entrambe.",
        "La carta grigia, nella luce stessa della scena, pone fine alle congetture: misura la luce, non inferirla.",
    ],
    [
        "La pellicola non aveva manopole dopo, così la decisione viveva nel materiale.",
        "La pellicola a colori veniva in due bilanciamenti — luce del giorno, tungsteno — e scegliere male significava la dominante, o un gel che faceva fisicamente ciò che i guadagni fanno aritmeticamente.",
        "La cattura digitale ha spostato la decisione, e dove atterra dipende dal file.",
        "In un file grezzo, il bilanciamento del bianco non viene applicato: è una nota — ciò che la luce è stata stimata essere — e i guadagni vengono dopo, alla conversione, da un software libero di ridecidere.",
        "In un JPEG, i guadagni sono applicati prima di salvare; la correzione è cotta — un JPEG mal bilanciato può essere ritoccato, mai rideciso.",
        "Il che lascia l'ultima parola: la neutralità è un obiettivo, non una legge.",
        "Bilancia per la luce della finestra e lascia che la lampada vada in arancione teatrale.",
        "Il bilanciamento del bianco è la fotocamera che ammette che il colore è un'interpretazione — e la consegna a te.",
        "Questo chiude il lato cattura della serie: luce guidata, contata, e infine interpretata.",
    ],
]

PT_BR = [
    [
        "Aqueça um bloco de material que absorve tudo, e ele brilha: vermelho opaco, depois laranja, depois branco-amarelado, branco, branco-azulado.",
        "Os físicos o chamam de corpo negro; seu brilho depende apenas da temperatura, então sua cor é nomeada por essa temperatura, em kelvin — a régua da fotografia para a cor da luz.",
        "Uma chama de vela brilha abaixo de dois mil kelvin.",
        "Uma lâmpada doméstica: dois mil e setecentos; o tungstênio de estúdio: três mil e duzentos.",
        "A luz do dia ao meio-dia está perto de cinco mil e seiscentos, o céu nublado mais perto de seis mil e quinhentos, a sombra mais alto.",
        "Note a armadilha: a luz que chamamos de quente — vela, lâmpada — é fria na régua, e a que chamamos de fria, o azul da sombra, é a mais quente.",
        "Quente e frio descrevem o ambiente; kelvin descreve a fornalha que corresponderia a ele.",
        "Tubos fluorescentes e LEDs recebem uma temperatura de cor correlata: a temperatura de corpo negro à qual sua cor mais se assemelha, mais um matiz que o número não pode dizer.",
    ],
    [
        "Então: se a luz da lâmpada é tão laranja, por que uma página branca parece branca sob ela?",
        "Porque seu sistema visual trapaceia, continuamente e bem.",
        "Ele estima a cor da luz sobre a cena e a desconta — abaixa o laranja, reequilibra o mundo — para que os objetos mantenham suas cores conhecidas.",
        "O truque, a adaptação cromática, faz você nunca perceber passar da luz do dia para um ambiente de lâmpada, embora a luz em sua retina tenha mudado além do reconhecimento.",
        "Um sensor de câmera não tem tal reflexo.",
        "Ele conta fótons através de filtros vermelho, verde, azul e relata o que chegou, dominante incluída.",
        "Fotografe aquela página sob a lâmpada, ajustada para luz do dia, e o arquivo diz laranja — porque, no sensor, ela era.",
        "O balanço de branco é o substituto da câmera para a adaptação gratuita do seu cérebro: uma estimativa da cor da luz, e uma correção que a remove, para que coisas neutras saiam neutras no arquivo.",
        "Todo o resto é como a estimativa é feita, e como ela falha.",
    ],
    [
        "A correção em si é quase decepcionantemente simples.",
        "A luz quente empurra o vermelho com força, faminta o azul; os ganhos corrigem — o verde como referência, o azul para cima, o vermelho para baixo — até que o neutro devolva valores iguais nos três.",
        "Três botões de volume, ajustados uma vez para toda a imagem.",
        "O ofício está na estimativa.",
        "O balanço automático deve adivinhar a cor da luz a partir da imagem sozinha; sua aposta, a suposição do mundo cinza: as cores de uma cena, mediadas, deveriam sair cinza — o matiz da média é o da luz, a dividir.",
        "A aposta vence surpreendentemente com frequência; suas falhas são boas fotografias: encha o quadro com gramado verde, e a câmera arrasta a grama em direção ao cinza, empurra a pele no sentido contrário.",
        "Coloque um assunto entre uma lâmpada de tungstênio e uma janela — duas cores de luz em um quadro, e um par de ganhos pode neutralizar qualquer uma, nunca ambas.",
        "O cartão cinza, na própria luz da cena, acaba com as adivinhações: meça a luz, não a infira.",
    ],
    [
        "O filme não tinha botões depois, então a decisão vivia no material.",
        "O filme colorido vinha em dois balanços — luz do dia, tungstênio — e escolher errado significava a dominante, ou um gel fazendo fisicamente o que os ganhos fazem aritmeticamente.",
        "A captura digital moveu a decisão, e onde ela pousa depende do arquivo.",
        "Em um arquivo raw, o balanço de branco não é aplicado: é uma anotação — o que a luz foi estimada ser — e os ganhos vêm depois, na conversão, de um software livre para redecidir.",
        "Em um JPEG, os ganhos são aplicados antes de salvar; a correção está cozida — um JPEG mal balanceado pode ser ajustado, nunca redecidido.",
        "O que deixa a última palavra: a neutralidade é um alvo, não uma lei.",
        "Balanceie para a luz da janela e deixe a lâmpada ir para o laranja teatral.",
        "O balanço de branco é a câmera admitindo que a cor é uma interpretação — e entregando-a a você.",
        "Isso fecha o lado da captura da série: luz dirigida, contada, e finalmente interpretada.",
    ],
]

PT_PT = [
    [
        "Aqueça um bloco de material que absorve tudo, e ele brilha: vermelho baço, depois laranja, depois branco-amarelado, branco, branco-azulado.",
        "Os físicos chamam-lhe um corpo negro; o seu brilho depende apenas da temperatura, pelo que a sua cor é nomeada por essa temperatura, em kelvin — a régua da fotografia para a cor da luz.",
        "Uma chama de vela brilha abaixo de dois mil kelvin.",
        "Uma lâmpada doméstica: dois mil e setecentos; o tungsténio de estúdio: três mil e duzentos.",
        "A luz do dia ao meio-dia está perto de cinco mil e seiscentos, o céu nublado mais perto de seis mil e quinhentos, a sombra mais alto.",
        "Note a armadilha: a luz a que chamamos quente — vela, lâmpada — é fria na régua, e aquela a que chamamos fria, o azul da sombra, é a mais quente.",
        "Quente e frio descrevem a divisão; kelvin descreve a fornalha que corresponderia a ela.",
        "Tubos fluorescentes e LEDs recebem uma temperatura de cor correlata: a temperatura de corpo negro à qual a sua cor mais se assemelha, mais um matiz que o número não pode dizer.",
    ],
    [
        "Então: se a luz da lâmpada é tão laranja, por que é que uma página branca parece branca sob ela?",
        "Porque o seu sistema visual faz batota, continuamente e bem.",
        "Ele estima a cor da luz sobre a cena e desconta-a — baixa o laranja, reequilibra o mundo — para que os objetos mantenham as suas cores conhecidas.",
        "O truque, a adaptação cromática, faz com que nunca repare ao passar da luz do dia para uma divisão com lâmpada, embora a luz na sua retina tenha mudado para além do reconhecimento.",
        "Um sensor de câmara não tem tal reflexo.",
        "Ele conta fotões através de filtros vermelho, verde, azul e relata o que chegou, dominante incluída.",
        "Fotografe aquela página sob a lâmpada, ajustada para luz do dia, e o ficheiro diz laranja — porque, no sensor, ela era.",
        "O balanço de brancos é o substituto da câmara para a adaptação gratuita do seu cérebro: uma estimativa da cor da luz, e uma correção que a remove, para que coisas neutras saiam neutras no ficheiro.",
        "Todo o resto é como a estimativa é feita, e como ela falha.",
    ],
    [
        "A correção em si é quase dececionantemente simples.",
        "A luz quente empurra o vermelho com força, deixa o azul faminto; os ganhos corrigem — o verde como referência, o azul para cima, o vermelho para baixo — até que o neutro devolva valores iguais nos três.",
        "Três botões de volume, ajustados uma vez para toda a imagem.",
        "O ofício está na estimativa.",
        "O balanço automático tem de adivinhar a cor da luz a partir da imagem sozinha; a sua aposta, a suposição do mundo cinzento: as cores de uma cena, mediadas, deveriam sair cinzentas — o matiz da média é o da luz, a dividir.",
        "A aposta vence surpreendentemente com frequência; as suas falhas são boas fotografias: encha o enquadramento com relva verde, e a câmara arrasta a erva em direção ao cinzento, empurra a pele no sentido contrário.",
        "Coloque um assunto entre uma lâmpada de tungsténio e uma janela — duas cores de luz num enquadramento, e um par de ganhos pode neutralizar qualquer uma, nunca ambas.",
        "O cartão cinzento, na própria luz da cena, acaba com as adivinhações: meça a luz, não a infira.",
    ],
    [
        "O filme não tinha botões depois, pelo que a decisão vivia no material.",
        "O filme a cores vinha em dois balanços — luz do dia, tungsténio — e escolher errado significava a dominante, ou um gel a fazer fisicamente o que os ganhos fazem aritmeticamente.",
        "A captura digital moveu a decisão, e onde ela pousa depende do ficheiro.",
        "Num ficheiro raw, o balanço de brancos não é aplicado: é uma nota — aquilo que a luz foi estimada ser — e os ganhos vêm depois, na conversão, de um software livre para redecidir.",
        "Num JPEG, os ganhos são aplicados antes de guardar; a correção está cozida — um JPEG mal balanceado pode ser ajustado, nunca redecidido.",
        "O que deixa a última palavra: a neutralidade é um alvo, não uma lei.",
        "Equilibre para a luz da janela e deixe a lâmpada ir para o laranja teatral.",
        "O balanço de brancos é a câmara a admitir que a cor é uma interpretação — e a entregá-la a si.",
        "Isso fecha o lado da captura da série: luz dirigida, contada, e finalmente interpretada.",
    ],
]

ZH = [
    [
        "加热一块吸收一切的物质，它就会发光：暗红，然后橙色，然后黄白、白、蓝白。",
        "物理学家称它为黑体；它的光只取决于温度，所以它的颜色可以用那个温度来命名，单位是开尔文——摄影为光的颜色所用的标尺。",
        "烛光在两千开尔文以下发光。",
        "家用灯泡：两千七百；影室钨丝灯：三千二百。",
        "正午的日光接近五千六百，阴天更接近六千五百，阴影还要更高。",
        "注意陷阱：我们称为暖的光——烛光、灯光——在标尺上是冷的，而我们称为冷的光，阴影的蓝色，是最热的。",
        "暖和冷描述的是房间；开尔文描述的是与之匹配的熔炉。",
        "荧光管和LED得到的是相关色温：它们的颜色最像的黑体温度，外加一个色调，是这个数字说不出的。",
    ],
    [
        "那么：如果灯光那么橙，为什么一张白纸在它下面看起来是白的？",
        "因为你的视觉系统作弊，持续地而且作得很好。",
        "它估计场景上光的颜色并将其扣除——调低橙色，重新平衡世界——使物体保持它们已知的颜色。",
        "这个把戏，色适应，使你从日光走进灯光房间时从未察觉，尽管你视网膜上的光已经变得面目全非。",
        "相机传感器没有这样的反射。",
        "它通过红、绿、蓝滤镜计数光子，并报告到达的东西，包括色偏。",
        "用为日光设置的相机在灯泡下拍摄那张纸，文件会说橙色——因为在传感器处，它确实是。",
        "白平衡是相机对你大脑免费适应的替代品：对光的颜色的估计，以及去除它的校正，使中性的东西在文件中出来是中性的。",
        "其余的一切都是估计如何做出，以及它如何失败。",
    ],
    [
        "校正本身几乎令人失望地简单。",
        "暖光猛推红色并饿着蓝色；增益来修正——绿色作为参考，蓝色向上，红色向下——直到中性表面在三个通道中返回相等的值。",
        "三个音量旋钮，为整张画面设置一次。",
        "工艺在于估计。",
        "自动白平衡必须仅从画面猜测光的颜色；它的赌注，灰世界假设：一个场景的颜色平均后应该出来是灰色的——平均值的色调就是光的，可以被除掉。",
        "这个赌注出人意料地经常赢；它的失败是好照片：用绿色草坪填满画面，相机便把草拖向灰色，并把皮肤推向相反方向。",
        "把一个主体放在钨丝灯和窗户之间——一个画面中两种颜色的光，一对增益可以中和任何一种，永远不能同时中和两者。",
        "灰卡，举在场景自身的光中，结束猜测：测量光，不要推断它。",
    ],
    [
        "胶片事后没有旋钮，所以决定生活在材料中。",
        "彩色胶片有两种平衡——日光和钨丝——选错意味着色偏，或者用凝胶以物理方式做增益现在以算术方式做的事。",
        "数字捕捉移动了决定，它落在哪里取决于文件。",
        "在原始文件中，白平衡不被应用：它是一个记录——光被估计的样子——增益在之后、在转换时由可以自由重新决定的软件应用。",
        "在JPEG中，增益在保存前应用；校正被烘焙进去——平衡不佳的JPEG可以被微调，永远不能重新决定。",
        "这留下了最后一句话：中性是一个目标，不是一条法律。",
        "为窗户的光设置平衡，让灯光走向戏剧性的橙色。",
        "白平衡是相机承认颜色是一种诠释——并把它交给你。",
        "这关闭了本系列的捕捉一面：光被引导、被计数，最终被诠释。",
    ],
]

PA = [
    [
        "ਸਭ ਕੁਝ ਸੋਖਣ ਵਾਲੀ ਸਮੱਗਰੀ ਦੇ ਇੱਕ ਬਲਾਕ ਨੂੰ ਗਰਮ ਕਰੋ, ਅਤੇ ਇਹ ਚਮਕਦਾ ਹੈ: ਮੱਧਮ ਲਾਲ, ਫਿਰ ਸੰਤਰੀ, ਫਿਰ ਪੀਲਾ-ਚਿੱਟਾ, ਚਿੱਟਾ, ਨੀਲਾ-ਚਿੱਟਾ।",
        "ਭੌਤਿਕ ਵਿਗਿਆਨੀ ਇਸ ਨੂੰ ਕਾਲਾ ਸਰੀਰ ਕਹਿੰਦੇ ਹਨ; ਇਸ ਦੀ ਚਮਕ ਸਿਰਫ਼ ਤਾਪਮਾਨ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ, ਇਸ ਲਈ ਇਸ ਦਾ ਰੰਗ ਉਸ ਤਾਪਮਾਨ ਨਾਲ ਨਾਮ ਦਿੱਤਾ ਜਾ ਸਕਦਾ ਹੈ, ਕੈਲਵਿਨ ਵਿੱਚ — ਫੋਟੋਗ੍ਰਾਫੀ ਦਾ ਰੋਸ਼ਨੀ ਦੇ ਰੰਗ ਲਈ ਸ਼ਾਸਕ।",
        "ਇੱਕ ਮੋਮਬੱਤੀ ਦੀ ਲਾਟ ਦੋ ਹਜ਼ਾਰ ਕੈਲਵਿਨ ਤੋਂ ਥੱਲੇ ਚਮਕਦੀ ਹੈ।",
        "ਇੱਕ ਘਰੇਲੂ ਬਲਬ: ਦੋ ਹਜ਼ਾਰ ਸੱਤ ਸੌ; ਸਟੂਡੀਓ ਟੰਗਸਟਨ: ਤਿੰਨ ਹਜ਼ਾਰ ਦੋ ਸੌ।",
        "ਦੁਪਹਿਰ ਦੀ ਰੋਸ਼ਨੀ ਪੰਜ ਹਜ਼ਾਰ ਛੇ ਸੌ ਦੇ ਨੇੜੇ ਹੈ, ਬੱਦਲਵਾਈ ਵਾਲਾ ਅਸਮਾਨ ਛੇ ਹਜ਼ਾਰ ਪੰਜ ਸੌ ਦੇ ਹੋਰ ਨੇੜੇ, ਛਾਂ ਹੋਰ ਵੀ ਉੱਚੀ।",
        "ਜਾਲ ਵੱਲ ਧਿਆਨ ਦਿਓ: ਜਿਸ ਰੋਸ਼ਨੀ ਨੂੰ ਅਸੀਂ ਗਰਮ ਕਹਿੰਦੇ ਹਾਂ — ਮੋਮਬੱਤੀ, ਲੈਂਪ — ਸ਼ਾਸਕ 'ਤੇ ਠੰਡੀ ਹੈ, ਅਤੇ ਜਿਸ ਨੂੰ ਅਸੀਂ ਠੰਡੀ ਕਹਿੰਦੇ ਹਾਂ, ਛਾਂ ਦਾ ਨੀਲਾ, ਸਭ ਤੋਂ ਗਰਮ ਹੈ।",
        "ਗਰਮ ਅਤੇ ਠੰਡਾ ਕਮਰੇ ਦਾ ਵਰਣਨ ਕਰਦੇ ਹਨ; ਕੈਲਵਿਨ ਉਸ ਭੱਠੀ ਦਾ ਵਰਣਨ ਕਰਦਾ ਹੈ ਜੋ ਇਸ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੋਵੇ।",
        "ਫਲੋਰੋਸੈਂਟ ਟਿਊਬਾਂ ਅਤੇ LED ਇੱਕ ਸਹਿਸੰਬੰਧਿਤ ਰੰਗ ਤਾਪਮਾਨ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹਨ: ਉਹ ਕਾਲਾ-ਸਰੀਰ ਤਾਪਮਾਨ ਜਿਸ ਨਾਲ ਉਨ੍ਹਾਂ ਦਾ ਰੰਗ ਸਭ ਤੋਂ ਵੱਧ ਮਿਲਦਾ ਹੈ, ਇੱਕ ਰੰਗਤ ਦੇ ਨਾਲ ਜੋ ਨੰਬਰ ਨਹੀਂ ਦੱਸ ਸਕਦਾ।",
    ],
    [
        "ਤਾਂ: ਜੇ ਲੈਂਪ ਦੀ ਰੋਸ਼ਨੀ ਇੰਨੀ ਸੰਤਰੀ ਹੈ, ਤਾਂ ਇੱਕ ਚਿੱਟਾ ਪੰਨਾ ਇਸ ਦੇ ਹੇਠਾਂ ਚਿੱਟਾ ਕਿਉਂ ਲੱਗਦਾ ਹੈ?",
        "ਕਿਉਂਕਿ ਤੁਹਾਡਾ ਦ੍ਰਿਸ਼ਟੀ ਸਿਸਟਮ ਧੋਖਾ ਕਰਦਾ ਹੈ, ਲਗਾਤਾਰ ਅਤੇ ਚੰਗੀ ਤਰ੍ਹਾਂ।",
        "ਇਹ ਦ੍ਰਿਸ਼ 'ਤੇ ਰੋਸ਼ਨੀ ਦੇ ਰੰਗ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਉਂਦਾ ਹੈ ਅਤੇ ਇਸ ਨੂੰ ਛੋਟ ਦਿੰਦਾ ਹੈ — ਸੰਤਰੀ ਨੂੰ ਥੱਲੇ ਕਰਦਾ ਹੈ, ਸੰਸਾਰ ਨੂੰ ਮੁੜ ਸੰਤੁਲਿਤ ਕਰਦਾ ਹੈ — ਤਾਂ ਜੋ ਵਸਤੂਆਂ ਆਪਣੇ ਜਾਣੇ ਰੰਗ ਰੱਖਣ।",
        "ਇਸ ਚਾਲ, ਰੰਗ ਅਨੁਕੂਲਨ, ਕਰਕੇ ਤੁਸੀਂ ਦਿਨ ਦੀ ਰੋਸ਼ਨੀ ਤੋਂ ਲੈਂਪ ਵਾਲੇ ਕਮਰੇ ਵਿੱਚ ਜਾਣਾ ਕਦੇ ਨਹੀਂ ਵੇਖਦੇ, ਹਾਲਾਂਕਿ ਤੁਹਾਡੀ ਰੈਟਿਨਾ 'ਤੇ ਰੋਸ਼ਨੀ ਪਛਾਣ ਤੋਂ ਪਰੇ ਬਦਲ ਗਈ ਹੈ।",
        "ਇੱਕ ਕੈਮਰਾ ਸੈਂਸਰ ਕੋਲ ਅਜਿਹਾ ਕੋਈ ਪ੍ਰਤਿਕਰਮ ਨਹੀਂ ਹੈ।",
        "ਇਹ ਲਾਲ, ਹਰੇ, ਨੀਲੇ ਫਿਲਟਰਾਂ ਵਿੱਚੋਂ ਫੋਟੋਨ ਗਿਣਦਾ ਹੈ ਅਤੇ ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ ਕਿ ਕੀ ਪਹੁੰਚਿਆ, ਰੰਗਤ ਸਮੇਤ।",
        "ਉਸ ਪੰਨੇ ਨੂੰ ਬਲਬ ਦੇ ਹੇਠਾਂ, ਦਿਨ ਦੀ ਰੋਸ਼ਨੀ ਲਈ ਸੈੱਟ ਕਰਕੇ, ਫੋਟੋ ਖਿੱਚੋ, ਅਤੇ ਫਾਈਲ ਕਹਿੰਦੀ ਹੈ ਸੰਤਰੀ — ਕਿਉਂਕਿ, ਸੈਂਸਰ 'ਤੇ, ਇਹ ਸੀ।",
        "ਚਿੱਟਾ ਸੰਤੁਲਨ ਕੈਮਰੇ ਦਾ ਤੁਹਾਡੇ ਦਿਮਾਗ ਦੇ ਮੁਫ਼ਤ ਅਨੁਕੂਲਨ ਦਾ ਬਦਲ ਹੈ: ਰੋਸ਼ਨੀ ਦੇ ਰੰਗ ਦਾ ਇੱਕ ਅੰਦਾਜ਼ਾ, ਅਤੇ ਇੱਕ ਸੋਧ ਜੋ ਇਸ ਨੂੰ ਹਟਾਉਂਦੀ ਹੈ, ਤਾਂ ਜੋ ਨਿਰਪੱਖ ਚੀਜ਼ਾਂ ਫਾਈਲ ਵਿੱਚ ਨਿਰਪੱਖ ਨਿਕਲਣ।",
        "ਬਾਕੀ ਸਭ ਇਹ ਹੈ ਕਿ ਅੰਦਾਜ਼ਾ ਕਿਵੇਂ ਲਗਾਇਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਇਹ ਕਿਵੇਂ ਅਸਫਲ ਹੁੰਦਾ ਹੈ।",
    ],
    [
        "ਸੋਧ ਖੁਦ ਲਗਭਗ ਨਿਰਾਸ਼ਾਜਨਕ ਤੌਰ 'ਤੇ ਸਰਲ ਹੈ।",
        "ਗਰਮ ਰੋਸ਼ਨੀ ਲਾਲ ਨੂੰ ਸਖ਼ਤ ਧੱਕਦੀ ਹੈ, ਨੀਲੇ ਨੂੰ ਭੁੱਖਾ ਰੱਖਦੀ ਹੈ; ਲਾਭ ਠੀਕ ਕਰਦੇ ਹਨ — ਹਰਾ ਹਵਾਲੇ ਵਜੋਂ, ਨੀਲਾ ਉੱਪਰ, ਲਾਲ ਥੱਲੇ — ਜਦੋਂ ਤੱਕ ਨਿਰਪੱਖ ਤਿੰਨਾਂ ਵਿੱਚ ਬਰਾਬਰ ਮੁੱਲ ਵਾਪਸ ਨਹੀਂ ਕਰਦਾ।",
        "ਤਿੰਨ ਵਾਲੀਅਮ ਨੋਬ, ਪੂਰੀ ਤਸਵੀਰ ਲਈ ਇੱਕ ਵਾਰ ਸੈੱਟ ਕੀਤੇ ਗਏ।",
        "ਸ਼ਿਲਪ ਅੰਦਾਜ਼ਾ ਲਗਾਉਣ ਵਿੱਚ ਹੈ।",
        "ਆਟੋਮੈਟਿਕ ਚਿੱਟੇ ਸੰਤੁਲਨ ਨੂੰ ਸਿਰਫ਼ ਤਸਵੀਰ ਤੋਂ ਰੋਸ਼ਨੀ ਦੇ ਰੰਗ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਉਣਾ ਪੈਂਦਾ ਹੈ; ਇਸ ਦੀ ਸ਼ਰਤ, ਸਲੇਟੀ ਸੰਸਾਰ ਧਾਰਨਾ: ਇੱਕ ਦ੍ਰਿਸ਼ ਦੇ ਰੰਗ, ਔਸਤ ਕੀਤੇ ਗਏ, ਸਲੇਟੀ ਨਿਕਲਣੇ ਚਾਹੀਦੇ ਹਨ — ਔਸਤ ਦੀ ਰੰਗਤ ਰੋਸ਼ਨੀ ਦੀ ਹੈ, ਵੰਡਣ ਲਈ।",
        "ਸ਼ਰਤ ਹੈਰਾਨੀਜਨਕ ਤੌਰ 'ਤੇ ਅਕਸਰ ਜਿੱਤਦੀ ਹੈ; ਇਸ ਦੀਆਂ ਅਸਫਲਤਾਵਾਂ ਚੰਗੀਆਂ ਫੋਟੋਆਂ ਹਨ: ਫਰੇਮ ਨੂੰ ਹਰੇ ਲਾਅਨ ਨਾਲ ਭਰ ਦਿਓ, ਅਤੇ ਕੈਮਰਾ ਘਾਹ ਨੂੰ ਸਲੇਟੀ ਵੱਲ ਖਿੱਚਦਾ ਹੈ, ਚਮੜੀ ਨੂੰ ਉਲਟ ਦਿਸ਼ਾ ਵੱਲ ਧੱਕਦਾ ਹੈ।",
        "ਇੱਕ ਵਿਸ਼ੇ ਨੂੰ ਟੰਗਸਟਨ ਲੈਂਪ ਅਤੇ ਇੱਕ ਖਿੜਕੀ ਦੇ ਵਿਚਕਾਰ ਖੜ੍ਹਾ ਕਰੋ — ਇੱਕ ਫਰੇਮ ਵਿੱਚ ਰੋਸ਼ਨੀ ਦੇ ਦੋ ਰੰਗ, ਅਤੇ ਲਾਭਾਂ ਦੀ ਇੱਕ ਜੋੜੀ ਕਿਸੇ ਇੱਕ ਨੂੰ ਨਿਰਪੱਖ ਕਰ ਸਕਦੀ ਹੈ, ਕਦੇ ਵੀ ਦੋਵਾਂ ਨੂੰ ਨਹੀਂ।",
        "ਸਲੇਟੀ ਕਾਰਡ, ਦ੍ਰਿਸ਼ ਦੀ ਆਪਣੀ ਰੋਸ਼ਨੀ ਵਿੱਚ, ਅੰਦਾਜ਼ਾ ਖਤਮ ਕਰਦਾ ਹੈ: ਰੋਸ਼ਨੀ ਨੂੰ ਮਾਪੋ, ਇਸ ਦਾ ਅਨੁਮਾਨ ਨਾ ਲਗਾਓ।",
    ],
    [
        "ਫਿਲਮ ਕੋਲ ਬਾਅਦ ਵਿੱਚ ਕੋਈ ਨੋਬ ਨਹੀਂ ਸਨ, ਇਸ ਲਈ ਫੈਸਲਾ ਸਮੱਗਰੀ ਵਿੱਚ ਰਹਿੰਦਾ ਸੀ।",
        "ਰੰਗ ਫਿਲਮ ਦੋ ਸੰਤੁਲਨਾਂ ਵਿੱਚ ਆਉਂਦੀ ਸੀ — ਦਿਨ ਦੀ ਰੋਸ਼ਨੀ, ਟੰਗਸਟਨ — ਅਤੇ ਗਲਤ ਚੁਣਨ ਦਾ ਮਤਲਬ ਸੀ ਰੰਗਤ, ਜਾਂ ਇੱਕ ਜੈੱਲ ਜੋ ਸਰੀਰਕ ਤੌਰ 'ਤੇ ਉਹ ਕਰਦਾ ਸੀ ਜੋ ਲਾਭ ਹੁਣ ਅੰਕਗਣਿਤ ਤੌਰ 'ਤੇ ਕਰਦੇ ਹਨ।",
        "ਡਿਜੀਟਲ ਕੈਪਚਰ ਨੇ ਫੈਸਲੇ ਨੂੰ ਹਿਲਾ ਦਿੱਤਾ, ਅਤੇ ਇਹ ਕਿੱਥੇ ਉਤਰਦਾ ਹੈ ਇਹ ਫਾਈਲ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ।",
        "ਇੱਕ ਕੱਚੀ ਫਾਈਲ ਵਿੱਚ, ਚਿੱਟਾ ਸੰਤੁਲਨ ਲਾਗੂ ਨਹੀਂ ਹੁੰਦਾ: ਇਹ ਇੱਕ ਨੋਟ ਹੈ — ਜੋ ਰੋਸ਼ਨੀ ਹੋਣ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਇਆ ਗਿਆ ਸੀ — ਅਤੇ ਲਾਭ ਬਾਅਦ ਵਿੱਚ, ਰੂਪਾਂਤਰਨ 'ਤੇ, ਸਾਫਟਵੇਅਰ ਦੁਆਰਾ ਆਉਂਦੇ ਹਨ ਜੋ ਮੁੜ-ਫੈਸਲਾ ਕਰਨ ਲਈ ਸੁਤੰਤਰ ਹੈ।",
        "ਇੱਕ JPEG ਵਿੱਚ, ਲਾਭ ਸੇਵ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਲਾਗੂ ਹੁੰਦੇ ਹਨ; ਸੋਧ ਪੱਕ ਜਾਂਦੀ ਹੈ — ਇੱਕ ਮਾੜੀ ਤਰ੍ਹਾਂ ਸੰਤੁਲਿਤ JPEG ਨੂੰ ਹਿਲਾਇਆ ਜਾ ਸਕਦਾ ਹੈ, ਕਦੇ ਵੀ ਮੁੜ-ਫੈਸਲਾ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ।",
        "ਜੋ ਆਖਰੀ ਸ਼ਬਦ ਛੱਡਦਾ ਹੈ: ਨਿਰਪੱਖਤਾ ਇੱਕ ਨਿਸ਼ਾਨਾ ਹੈ, ਕਾਨੂੰਨ ਨਹੀਂ।",
        "ਖਿੜਕੀ ਦੀ ਰੋਸ਼ਨੀ ਲਈ ਸੰਤੁਲਨ ਸੈੱਟ ਕਰੋ ਅਤੇ ਲੈਂਪ ਦੀ ਰੋਸ਼ਨੀ ਨੂੰ ਨਾਟਕੀ ਸੰਤਰੀ ਜਾਣ ਦਿਓ।",
        "ਚਿੱਟਾ ਸੰਤੁਲਨ ਕੈਮਰਾ ਹੈ ਜੋ ਮੰਨਦਾ ਹੈ ਕਿ ਰੰਗ ਇੱਕ ਵਿਆਖਿਆ ਹੈ — ਅਤੇ ਇਸ ਨੂੰ ਤੁਹਾਨੂੰ ਸੌਂਪਦਾ ਹੈ।",
        "ਇਹ ਲੜੀ ਦੇ ਕੈਪਚਰ ਪਾਸੇ ਨੂੰ ਬੰਦ ਕਰਦਾ ਹੈ: ਰੋਸ਼ਨੀ ਸੇਧੀ, ਗਿਣੀ ਗਈ, ਅਤੇ ਅੰਤ ਵਿੱਚ ਵਿਆਖਿਆ ਕੀਤੀ ਗਈ।",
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
        with open(os.path.join(SUBS, f"white-balance.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "white-balance.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Light Has a Temperature, and the Scale Runs Backwards',
              2: 'Your Eye Cheats, and the Sensor Refuses To',
              3: 'The Correction Is Three Volume Knobs',
              4: 'Where the Decision Lives: Film, Raw, and the Right to Change Your Mind'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is White Balance? ({NAMES[lang]})",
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
