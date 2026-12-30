"""Subtitles for the Contrast episode — What is Contrast?

Created Dec 20, 2026, with the episode (Ep56 of the 88-episode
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

Outputs: subtitles/contrast.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/contrast.en.studio.srt (English, pre-shifted by the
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
 ["L'épisode sur les objectifs a mesuré la portée d'un système de capture en crans, et a dit que les crans viennent du logarithme d'un rapport de contraste.", "Cet épisode est le rapport.", "Dans le sens pratique du photographe, le contraste est combien de fois le plus lumineux d'une scène est plus lumineux que son plus sombre — un rapport de luminance : cent pour un, mille pour un.", "D'autres métiers le découpent autrement — les définitions de Weber et de Michelson, une différence divisée par une moyenne — pour un bord, le bon outil.", "Mais la question à laquelle une caméra fait face est le rapport : combien de fois plus lumineux, fois après fois, le haut de la scène est-il que son bas ?", "Parce que c'est un rapport, le cran est sa règle naturelle : chaque doublement est un cran de contraste de plus.", "Et gardez-le à part de son célèbre voisin.", "La plage dynamique, dans l'épisode six, nommait une capacité — l'étendue qu'un capteur, un film, un fichier peut contenir.", "Le contraste nomme la charge : l'étendue que le monde apporte réellement avec lui.", "L'un est l'étagère.", "L'autre est ce que vous lui demandez de porter."],
 ["Promenez le rapport autour du monde.", "Un matin brumeux, la lumière arrivant de partout, rien de vraiment éclairé ni de vraiment sombre, peut s'étendre sur dix pour un.", "Une pièce ordinaire, du côté de la lampe au côté de l'ombre, siège plus près de cent pour un.", "Entrez dans un soleil dur avec de l'ombre dans le cadre et le compte court dans les milliers : la pierre ensoleillée contre l'ombre.", "Incluez le ciel, ou un éclat de soleil sur du chrome, et dix mille pour un n'a rien d'inhabituel.", "Le contraste est fait par l'éclairage, pas par la caméra.", "Une source dure unique — le soleil — éclaire une face du monde et abandonne l'autre à la lumière du ciel, et l'écart est le contraste de la scène.", "Étalez la source, avec un nuage ou une boîte à lumière de studio, et l'écart s'effondre à un dixième du rapport.", "Le problème de l'épisode sur l'exposition vit ici : le cadran peut glisser le rapport vers le haut ou le bas à l'intérieur de l'étendue du capteur — le placement — mais il ne peut pas comprimer le rapport.", "Quand le contraste de la scène dépasse l'étendue, quelque chose à une extrémité va être dépensé.", "Le contraste est la facture que le placement paie."],
 ["Une seconde chose porte le même mot, et les distinguer est le dernier travail.", "Le curseur de contraste — la courbe — est un façonnage appliqué après la capture, du côté de l'affichage.", "L'épisode six a plié cette courbe : raidissez son milieu et les tons moyens s'écartent, plus punchy, les extrémités se comprimant dans le pied et l'épaule.", "C'est réel, et c'est un animal différent.", "La courbe redistribue le rapport que la capture a gardé ; elle ne peut pas fabriquer le rapport que la capture a perdu.", "Ce que l'exposition a placé hors de l'étendue, ce qui a été écrêté à une extrémité ou à l'autre — aucun raidissement ne le ressuscite, la séparation n'étant pas dans le fichier.", "Le contraste de capture se gagne dans le monde, à travers le verre ; le contraste d'affichage se dépense depuis ce qui a été gagné.", "Ce qui est la forme de toute la section : la lumière arrive portant un rapport, l'objectif le taxe, l'exposition le place, le capteur jugé contre lui.", "Une décision de capture reste, et elle ne concerne pas combien de lumière, ni combien de temps, ni à quel point elle a été poussée.", "Elle concerne la couleur qu'avait la lumière — et c'est la question qui ferme la section."],
]
ES = [
 ["El episodio de los objetivos midió el alcance de un sistema de captura en pasos, y dijo que los pasos vienen del logaritmo de una relación de contraste.", "Este episodio es la relación.", "En el sentido práctico del fotógrafo, el contraste es cuántas veces más brillante es lo más brillante de una escena que lo más oscuro — una relación de luminancia: cien a uno, mil a uno.", "Otros oficios lo cortan de otro modo — las definiciones de Weber y Michelson, una diferencia dividida por un promedio — para un borde, la herramienta correcta.", "Pero la pregunta a la que se enfrenta una cámara es la relación: ¿cuántas veces más brillante, vez tras vez, es la parte superior de la escena que la inferior?", "Como es una relación, el paso es su regla natural: cada duplicación es un paso más de contraste.", "Y mantenlo apartado de su famoso vecino.", "El rango dinámico, en el episodio seis, nombraba una capacidad — el tramo que un sensor, una película, un archivo puede contener.", "El contraste nombra la carga: el tramo que el mundo realmente trae consigo.", "Uno es la estantería.", "El otro es lo que le pides que sostenga."],
 ["Pasea la relación por el mundo.", "Una mañana con niebla, luz llegando de todas partes, nada verdaderamente iluminado ni verdaderamente oscuro, puede abarcar diez a uno.", "Una habitación ordinaria, del lado de la lámpara al lado de la sombra, se sitúa más cerca de cien a uno.", "Entra en sol duro con sombra en el encuadre y la cuenta corre a los miles: piedra soleada contra la sombra.", "Incluye el cielo, o un destello de sol sobre cromo, y diez mil a uno no es nada inusual.", "El contraste lo hace la iluminación, no la cámara.", "Una fuente dura única — el sol — ilumina una cara del mundo y abandona la otra a la luz del cielo, y la brecha es el contraste de la escena.", "Extiende la fuente, con nube o con una caja de luz de estudio, y la brecha se colapsa a una décima parte de la relación.", "El problema del episodio de la exposición vive aquí: el dial puede deslizar la relación hacia arriba o hacia abajo dentro del tramo del sensor — la colocación — pero no puede comprimir la relación.", "Cuando el contraste de la escena supera el tramo, algo en un extremo se va a gastar.", "El contraste es la factura que la colocación paga."],
 ["Una segunda cosa lleva la misma palabra, y distinguir las dos es el último trabajo.", "El control de contraste — la curva — es una forma aplicada después de la captura, del lado de la pantalla.", "El episodio seis dobló esa curva: empina su centro y los tonos medios se separan, con más pegada, los extremos comprimiéndose en el pie y el hombro.", "Es real, y es un animal diferente.", "La curva redistribuye la relación que la captura conservó; no puede fabricar la relación que la captura perdió.", "Lo que la exposición colocó fuera del tramo, lo que se recortó en cualquiera de los extremos — ningún empinado lo resucita, la separación no está en el archivo.", "El contraste de captura se gana en el mundo, a través del vidrio; el contraste de pantalla se gasta de lo que se ganó.", "Que es la forma de toda la sección: la luz llega cargando una relación, el objetivo la grava, la exposición la coloca, el sensor juzgado contra ella.", "Queda una decisión de captura, y no trata de cuánta luz, ni por cuánto tiempo, ni con qué fuerza fue empujada.", "Trata de qué color era la luz — y esa es la pregunta que cierra la sección."],
]
IT = [
 ["L'episodio sugli obiettivi ha misurato la portata di un sistema di cattura in stop, e ha detto che gli stop vengono dal logaritmo di un rapporto di contrasto.", "Questo episodio è il rapporto.", "Nel senso pratico del fotografo, il contrasto è quante volte la parte più luminosa di una scena è più luminosa della più scura — un rapporto di luminanza: cento a uno, mille a uno.", "Altri mestieri lo tagliano diversamente — le definizioni di Weber e Michelson, una differenza divisa per una media — per un bordo, lo strumento giusto.", "Ma la domanda che una fotocamera affronta è il rapporto: quante volte più luminosa, volta su volta, è la parte alta della scena rispetto alla sua parte bassa?", "Poiché è un rapporto, lo stop è il suo righello naturale: ogni raddoppio è uno stop di contrasto in più.", "E tienilo separato dal suo famoso vicino.", "La gamma dinamica, nell'episodio sei, nominava una capacità — l'intervallo che un sensore, una pellicola, un file può contenere.", "Il contrasto nomina il carico: l'intervallo che il mondo si presenta davvero portando.", "Uno è lo scaffale.", "L'altro è ciò che gli chiedi di reggere."],
 ["Porta il rapporto in giro per il mondo.", "Una mattina nebbiosa, luce che arriva da ogni parte, nulla di veramente illuminato né di veramente scuro, può estendersi su dieci a uno.", "Una stanza ordinaria, dal lato della lampada al lato dell'ombra, siede più vicino a cento a uno.", "Entra in un sole duro con ombra nell'inquadratura e il conto corre nelle migliaia: pietra soleggiata contro l'ombra.", "Includi il cielo, o un riflesso di sole sul cromo, e diecimila a uno non è niente di insolito.", "Il contrasto è fatto dall'illuminazione, non dalla fotocamera.", "Una singola fonte dura — il sole — illumina una faccia del mondo e abbandona l'altra alla luce del cielo, e il divario è il contrasto della scena.", "Allarga la fonte, con nuvole o con un softbox da studio, e il divario crolla a un decimo del rapporto.", "Il problema dell'episodio sull'esposizione vive qui: il quadrante può far scorrere il rapporto su o giù dentro l'intervallo del sensore — il piazzamento — ma non può comprimere il rapporto.", "Quando il contrasto della scena supera l'intervallo, qualcosa a un'estremità verrà speso.", "Il contrasto è il conto che il piazzamento paga."],
 ["Una seconda cosa porta lo stesso nome, e distinguerle è l'ultimo lavoro.", "Il cursore del contrasto — la curva — è una sagomatura applicata dopo la cattura, dal lato del display.", "L'episodio sei ha piegato quella curva: irripidisci il suo centro e i toni medi si allargano, più incisivi, le estremità comprimendosi nel piede e nella spalla.", "È reale, ed è un animale diverso.", "La curva ridistribuisce il rapporto che la cattura ha conservato; non può fabbricare il rapporto che la cattura ha perso.", "Ciò che l'esposizione ha piazzato fuori dall'intervallo, ciò che è stato tagliato a un'estremità o all'altra — nessun irripidimento lo resuscita, la separazione non è nel file.", "Il contrasto di cattura si guadagna nel mondo, attraverso il vetro; il contrasto del display si spende da ciò che è stato guadagnato.", "Che è la forma dell'intera sezione: la luce arriva portando un rapporto, l'obiettivo lo tassa, l'esposizione lo piazza, il sensore giudicato contro di esso.", "Resta una decisione di cattura, e non riguarda quanta luce, né per quanto tempo, né quanto forte è stata spinta.", "Riguarda di che colore era la luce — e questa è la domanda che chiude la sezione."],
]

PT_BR = [
 ["O episódio das lentes mediu o alcance de um sistema de captura em pontos, e disse que os pontos vêm do logaritmo de uma razão de contraste.", "Este episódio é a razão.", "No sentido prático do fotógrafo, contraste é quantas vezes o mais brilhante de uma cena é mais brilhante que o mais escuro — uma razão de luminância: cem para um, mil para um.", "Outros ofícios o cortam de outro modo — as definições de Weber e Michelson, uma diferença dividida por uma média — para uma borda, a ferramenta certa.", "Mas a pergunta que uma câmera enfrenta é a razão: quantas vezes mais brilhante, vez sobre vez, é o topo da cena do que sua base?", "Como é uma razão, o ponto é sua régua natural: cada dobra é mais um ponto de contraste.", "E mantenha-o separado do seu famoso vizinho.", "A faixa dinâmica, no episódio seis, nomeava uma capacidade — o intervalo que um sensor, um filme, um arquivo pode conter.", "O contraste nomeia a carga: o intervalo que o mundo realmente aparece carregando.", "Um é a prateleira.", "O outro é o que você pede que ela segure."],
 ["Leve a razão para passear pelo mundo.", "Uma manhã com neblina, luz chegando de todos os lugares, nada verdadeiramente iluminado nem verdadeiramente escuro, pode se estender por dez para um.", "Um cômodo comum, do lado da lâmpada ao lado da sombra, fica mais perto de cem para um.", "Entre em sol forte com sombra no quadro e a contagem corre para os milhares: pedra ensolarada contra a sombra.", "Inclua o céu, ou um brilho de sol no cromo, e dez mil para um não é nada incomum.", "O contraste é feito pela iluminação, não pela câmera.", "Uma fonte dura única — o sol — ilumina uma face do mundo e abandona a outra à luz do céu, e a lacuna é o contraste da cena.", "Espalhe a fonte, com nuvem ou com um softbox de estúdio, e a lacuna desaba para um décimo da razão.", "O problema do episódio da exposição vive aqui: o seletor pode deslizar a razão para cima ou para baixo dentro do intervalo do sensor — o posicionamento — mas não pode espremer a razão.", "Quando o contraste da cena excede o intervalo, algo numa das pontas vai ser gasto.", "O contraste é a conta que o posicionamento paga."],
 ["Uma segunda coisa leva a mesma palavra, e separar as duas é o último trabalho.", "O controle de contraste — a curva — é uma modelagem aplicada depois da captura, do lado da exibição.", "O episódio seis dobrou essa curva: incline seu meio e os tons médios se afastam, mais vivos, as pontas se comprimindo no pé e no ombro.", "É real, e é um animal diferente.", "A curva redistribui a razão que a captura manteve; não pode fabricar a razão que a captura perdeu.", "O que a exposição posicionou fora do intervalo, o que foi cortado numa ponta ou na outra — nenhuma inclinação ressuscita isso, a separação não está no arquivo.", "O contraste de captura se ganha no mundo, através do vidro; o contraste de exibição se gasta do que foi ganho.", "Que é a forma de toda a seção: a luz chega carregando uma razão, a lente a taxa, a exposição a posiciona, o sensor julgado contra ela.", "Resta uma decisão de captura, e ela não é sobre quanta luz, nem por quanto tempo, nem com que força foi empurrada.", "É sobre de que cor era a luz — e essa é a pergunta que fecha a seção."],
]
PT_PT = [
 ["O episódio das lentes mediu o alcance de um sistema de captura em pontos, e disse que os pontos vêm do logaritmo de uma razão de contraste.", "Este episódio é a razão.", "No sentido prático do fotógrafo, contraste é quantas vezes o mais brilhante de uma cena é mais brilhante do que o mais escuro — uma razão de luminância: cem para um, mil para um.", "Outros ofícios cortam-no de outro modo — as definições de Weber e Michelson, uma diferença dividida por uma média — para uma aresta, a ferramenta certa.", "Mas a pergunta que uma câmera enfrenta é a razão: quantas vezes mais brilhante, vez sobre vez, é o topo da cena do que sua base?", "Como é uma razão, o ponto é sua régua natural: cada dobra é mais um ponto de contraste.", "E mantenha-o separado do seu famoso vizinho.", "A faixa dinâmica, no episódio seis, nomeava uma capacidade — o intervalo que um sensor, um filme, um arquivo pode conter.", "O contraste nomeia a carga: o intervalo que o mundo realmente aparece carregando.", "Um é a prateleira.", "O outro é o que você pede que ela segure."],
 ["Leve a razão para passear pelo mundo.", "Uma manhã com neblina, luz chegando de todos os lugares, nada verdadeiramente iluminado nem verdadeiramente escuro, pode se estender por dez para um.", "Um cômodo comum, do lado da lâmpada ao lado da sombra, fica mais perto de cem para um.", "Entre em sol forte com sombra no enquadramento e a contagem corre para os milhares: pedra ao sol contra a sombra.", "Inclua o céu, ou um brilho de sol no cromo, e dez mil para um não é nada incomum.", "O contraste é feito pela iluminação, não pela câmera.", "Uma fonte dura única — o sol — ilumina uma face do mundo e abandona a outra à luz do céu, e a lacuna é o contraste da cena.", "Espalhe a fonte, com nuvem ou com um softbox de estúdio, e a lacuna desaba para um décimo da razão.", "O problema do episódio da exposição vive aqui: o seletor pode deslizar a razão para cima ou para baixo dentro do intervalo do sensor — o posicionamento — mas não pode espremer a razão.", "Quando o contraste da cena excede o intervalo, algo numa das pontas vai ser gasto.", "O contraste é a conta que o posicionamento paga."],
 ["Uma segunda coisa leva a mesma palavra, e separar as duas é o último trabalho.", "O controle de contraste — a curva — é uma modelagem aplicada depois da captura, do lado da exibição.", "O episódio seis dobrou essa curva: incline o seu meio e os tons médios afastam-se, mais vivos, as pontas comprimindo-se no pé e no ombro.", "É real, e é um animal diferente.", "A curva redistribui a razão que a captura manteve; não pode fabricar a razão que a captura perdeu.", "O que a exposição posicionou fora do intervalo, o que foi cortado numa ponta ou na outra — nenhuma inclinação o ressuscita, a separação não está no ficheiro.", "O contraste de captura se ganha no mundo, através do vidro; o contraste de exibição se gasta do que foi ganho.", "Que é a forma de toda a secção: a luz chega carregando uma razão, a lente taxa-a, a exposição posiciona-a, o sensor julgado contra ela.", "Resta uma decisão de captura, e ela não é sobre quanta luz, nem por quanto tempo, nem com que força foi empurrada.", "É sobre de que cor era a luz — e essa é a pergunta que fecha a secção."],
]
ZH = [
 ["镜头那一集以挡为单位测量了一个捕获系统的跨度，并说这些挡来自一个对比度比率的对数。", "这一集讲的就是那个比率。", "在摄影师的实用意义上，对比度是一个场景的最亮处比最暗处亮多少倍——一个亮度比率：一百比一，一千比一。", "其他行业用不同的方式切分它——韦伯与米歇尔森的定义，差除以平均值——对于一条边缘，是正确的工具。", "但相机面临的问题是比率：场景的顶部比底部亮多少倍，一倍又一倍？", "因为它是一个比率，挡就是它天然的尺子：每翻一倍就是多一个挡的对比度。", "并把它与它那位著名的邻居分开。", "动态范围，在第六集里，命名的是一种容量——一个传感器、一卷胶片、一个文件能容纳的跨度。", "对比度命名的则是负载：世界实际带来出示的跨度。", "一个是架子。", "另一个是你要求它承载的东西。"],
 ["带着这个比率环游世界。", "一个雾蒙蒙的早晨，光从四面八方来，没有什么真正被照亮，也没有什么真正黑暗，可能跨越十比一。", "一个普通的房间，从灯的一侧到阴影的一侧，更接近一百比一。", "走进强烈的阳光、画面里带着阴影，计数会跑进数千：阳光下的石头对着阴影。", "把天空算进去，或者铬面上的一道阳光闪烁，一万比一也毫不稀奇。", "对比度是由照明造就的，不是由相机造就的。", "一个单一的硬光源——太阳——照亮世界的一面，把另一面抛给天光，而那道间隙就是场景的对比度。", "把光源摊开，用云或用影棚的柔光箱，间隙就坍缩到比率的十分之一。", "曝光那一集的问题就住在这里：刻度盘可以把比率在传感器的跨度内上下滑动——放置——但它不能挤压比率。", "当场景的对比度超过跨度时，某一端的东西将被花掉。", "对比度是放置所付的账单。"],
 ["还有第二样东西用同一个词，而把两者分清是最后一项工作。", "对比度滑块——曲线——是捕获之后、在显示一侧应用的一种塑形。", "第六集弯过那条曲线：把它的中段变陡，中间调散开、更有冲击力，两端压缩进趾部和肩部。", "它是真实的，而它是另一种动物。", "曲线重新分配捕获保留下来的比率；它不能制造捕获失去的比率。", "曝光放在跨度之外的、在任一端被剪掉的——再陡的曲线也无法复活它，分离并不在文件里。", "捕获对比度是在世界中、透过玻璃挣来的；显示对比度是从挣来的里面花掉的。", "这正是整个章节的形状：光带着一个比率到达，镜头对它征税，曝光放置它，传感器对照它被评判。", "还剩一个捕获决定，它与多少光无关，与多长时间无关，与推得多用力也无关。", "它关乎光是什么颜色——而那是本节收尾的问题。"],
]
PA = [
 ["ਲੈਂਜ਼ ਵਾਲੇ ਐਪੀਸੋਡ ਨੇ ਇੱਕ ਕੈਪਚਰ ਸਿਸਟਮ ਦੀ ਪਹੁੰਚ ਨੂੰ ਸਟਾਪਾਂ ਵਿੱਚ ਮਾਪਿਆ, ਅਤੇ ਕਿਹਾ ਕਿ ਸਟਾਪ ਇੱਕ ਕੰਟ੍ਰਾਸਟ ਅਨੁਪਾਤ ਦੇ ਲਘੂਗਣਕ ਤੋਂ ਆਉਂਦੇ ਹਨ।", "ਇਹ ਐਪੀਸੋਡ ਉਹ ਅਨੁਪਾਤ ਹੈ।", "ਫੋਟੋਗ੍ਰਾਫਰ ਦੇ ਵਿਹਾਰਕ ਅਰਥ ਵਿੱਚ, ਕੰਟ੍ਰਾਸਟ ਇਹ ਹੈ ਕਿ ਇੱਕ ਸੀਨ ਦਾ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਹਿੱਸਾ ਉਸਦੇ ਸਭ ਤੋਂ ਹਨੇਰੇ ਹਿੱਸੇ ਨਾਲੋਂ ਕਿੰਨੇ ਗੁਣਾ ਚਮਕਦਾਰ ਹੈ — ਇੱਕ ਚਮਕ ਅਨੁਪਾਤ: ਇੱਕ ਸੌ ਤੋਂ ਇੱਕ, ਇੱਕ ਹਜ਼ਾਰ ਤੋਂ ਇੱਕ।", "ਦੂਜੇ ਧੰਦੇ ਇਸਨੂੰ ਵੱਖਰੇ ਤਰੀਕੇ ਨਾਲ ਕੱਟਦੇ ਹਨ — ਵੇਬਰ ਅਤੇ ਮਿਸ਼ੇਲਸਨ ਦੀਆਂ ਪਰਿਭਾਸ਼ਾਵਾਂ, ਇੱਕ ਫਰਕ ਨੂੰ ਔਸਤ ਨਾਲ ਵੰਡਿਆ — ਇੱਕ ਕਿਨਾਰੇ ਲਈ, ਸਹੀ ਸੰਦ।", "ਪਰ ਉਹ ਸਵਾਲ ਜਿਸਦਾ ਸਾਹਮਣਾ ਇੱਕ ਕੈਮਰਾ ਕਰਦਾ ਹੈ ਉਹ ਅਨੁਪਾਤ ਹੈ: ਸੀਨ ਦਾ ਉੱਪਰਲਾ ਹਿੱਸਾ ਉਸਦੇ ਹੇਠਲੇ ਹਿੱਸੇ ਨਾਲੋਂ ਕਿੰਨੇ ਗੁਣਾ ਚਮਕਦਾਰ ਹੈ, ਗੁਣਾ ਦਰ ਗੁਣਾ?", "ਕਿਉਂਕਿ ਇਹ ਇੱਕ ਅਨੁਪਾਤ ਹੈ, ਸਟਾਪ ਇਸਦਾ ਕੁਦਰਤੀ ਪੈਮਾਨਾ ਹੈ: ਹਰ ਦੁੱਗਣਾ ਹੋਣਾ ਕੰਟ੍ਰਾਸਟ ਦਾ ਇੱਕ ਹੋਰ ਸਟਾਪ ਹੈ।", "ਅਤੇ ਇਸਨੂੰ ਇਸਦੇ ਮਸ਼ਹੂਰ ਗੁਆਂਢੀ ਤੋਂ ਵੱਖਰਾ ਰੱਖੋ।", "ਡਾਇਨਾਮਿਕ ਰੇਂਜ, ਐਪੀਸੋਡ ਛੇ ਵਿੱਚ, ਇੱਕ ਸਮਰੱਥਾ ਦਾ ਨਾਮ ਸੀ — ਉਹ ਫੈਲਾਅ ਜੋ ਇੱਕ ਸੈਂਸਰ, ਇੱਕ ਫਿਲਮ, ਇੱਕ ਫਾਈਲ ਰੱਖ ਸਕਦੀ ਹੈ।", "ਕੰਟ੍ਰਾਸਟ ਭਾਰ ਦਾ ਨਾਮ ਹੈ: ਉਹ ਫੈਲਾਅ ਜੋ ਸੰਸਾਰ ਅਸਲ ਵਿੱਚ ਲੈ ਕੇ ਆਉਂਦਾ ਹੈ।", "ਇੱਕ ਸ਼ੈਲਫ ਹੈ।", "ਦੂਜਾ ਉਹ ਹੈ ਜੋ ਤੁਸੀਂ ਉਸਨੂੰ ਰੱਖਣ ਲਈ ਕਹਿੰਦੇ ਹੋ।"],
 ["ਅਨੁਪਾਤ ਨੂੰ ਸੰਸਾਰ ਦੁਆਲੇ ਘੁਮਾਓ।", "ਇੱਕ ਧੁੰਦਲੀ ਸਵੇਰ, ਰੋਸ਼ਨੀ ਹਰ ਪਾਸਿਓਂ ਆਉਂਦੀ ਹੋਈ, ਕੁਝ ਵੀ ਸੱਚਮੁੱਚ ਰੋਸ਼ਨ ਨਹੀਂ ਅਤੇ ਕੁਝ ਵੀ ਸੱਚਮੁੱਚ ਹਨੇਰਾ ਨਹੀਂ, ਦਸ ਤੋਂ ਇੱਕ ਤੱਕ ਫੈਲ ਸਕਦੀ ਹੈ।", "ਇੱਕ ਆਮ ਕਮਰਾ, ਲੈਂਪ ਵਾਲੇ ਪਾਸੇ ਤੋਂ ਪਰਛਾਵੇਂ ਵਾਲੇ ਪਾਸੇ ਤੱਕ, ਇੱਕ ਸੌ ਤੋਂ ਇੱਕ ਦੇ ਨੇੜੇ ਬੈਠਦਾ ਹੈ।", "ਫਰੇਮ ਵਿੱਚ ਪਰਛਾਵੇਂ ਨਾਲ ਸਖ਼ਤ ਧੁੱਪ ਵਿੱਚ ਕਦਮ ਰੱਖੋ ਅਤੇ ਗਿਣਤੀ ਹਜ਼ਾਰਾਂ ਵਿੱਚ ਦੌੜਦੀ ਹੈ: ਪਰਛਾਵੇਂ ਦੇ ਸਾਹਮਣੇ ਧੁੱਪ ਵਾਲਾ ਪੱਥਰ।", "ਅਸਮਾਨ ਨੂੰ ਸ਼ਾਮਲ ਕਰੋ, ਜਾਂ ਕਰੋਮ 'ਤੇ ਧੁੱਪ ਦੀ ਚਮਕ, ਅਤੇ ਦਸ ਹਜ਼ਾਰ ਤੋਂ ਇੱਕ ਕੁਝ ਵੀ ਅਸਾਧਾਰਨ ਨਹੀਂ ਹੈ।", "ਕੰਟ੍ਰਾਸਟ ਰੋਸ਼ਨੀ ਦੁਆਰਾ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ, ਕੈਮਰੇ ਦੁਆਰਾ ਨਹੀਂ।", "ਇੱਕ ਸਖ਼ਤ ਸਰੋਤ — ਸੂਰਜ — ਸੰਸਾਰ ਦੇ ਇੱਕ ਚਿਹਰੇ ਨੂੰ ਰੋਸ਼ਨ ਕਰਦਾ ਹੈ ਅਤੇ ਦੂਜੇ ਨੂੰ ਅਸਮਾਨ ਦੀ ਰੋਸ਼ਨੀ ਲਈ ਛੱਡ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਫਰਕ ਸੀਨ ਦਾ ਕੰਟ੍ਰਾਸਟ ਹੈ।", "ਸਰੋਤ ਨੂੰ ਫੈਲਾਓ, ਬੱਦਲ ਨਾਲ ਜਾਂ ਸਟੂਡੀਓ ਸਾਫਟਬਾਕਸ ਨਾਲ, ਅਤੇ ਫਰਕ ਅਨੁਪਾਤ ਦੇ ਦਸਵੇਂ ਹਿੱਸੇ ਤੱਕ ਢਹਿ ਜਾਂਦਾ ਹੈ।", "ਐਕਸਪੋਜ਼ਰ ਵਾਲੇ ਐਪੀਸੋਡ ਦੀ ਸਮੱਸਿਆ ਇੱਥੇ ਰਹਿੰਦੀ ਹੈ: ਡਾਇਲ ਅਨੁਪਾਤ ਨੂੰ ਸੈਂਸਰ ਦੇ ਫੈਲਾਅ ਦੇ ਅੰਦਰ ਉੱਪਰ ਜਾਂ ਹੇਠਾਂ ਸਰਕਾ ਸਕਦਾ ਹੈ — ਸਥਾਪਨਾ — ਪਰ ਇਹ ਅਨੁਪਾਤ ਨੂੰ ਨਿਚੋੜ ਨਹੀਂ ਸਕਦਾ।", "ਜਦੋਂ ਸੀਨ ਦਾ ਕੰਟ੍ਰਾਸਟ ਫੈਲਾਅ ਤੋਂ ਵੱਧ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਇੱਕ ਸਿਰੇ 'ਤੇ ਕੁਝ ਖਰਚ ਹੋਣਾ ਹੈ।", "ਕੰਟ੍ਰਾਸਟ ਉਹ ਬਿੱਲ ਹੈ ਜੋ ਸਥਾਪਨਾ ਅਦਾ ਕਰਦੀ ਹੈ।"],
 ["ਇੱਕ ਦੂਜੀ ਚੀਜ਼ ਉਹੀ ਸ਼ਬਦ ਲੈਂਦੀ ਹੈ, ਅਤੇ ਦੋਵਾਂ ਨੂੰ ਵੱਖ ਕਰਨਾ ਆਖਰੀ ਕੰਮ ਹੈ।", "ਕੰਟ੍ਰਾਸਟ ਸਲਾਈਡਰ — ਵਕਰ — ਕੈਪਚਰ ਤੋਂ ਬਾਅਦ, ਡਿਸਪਲੇਅ ਵਾਲੇ ਪਾਸੇ ਲਾਗੂ ਕੀਤੀ ਇੱਕ ਆਕਾਰ-ਦੇਣੀ ਹੈ।", "ਐਪੀਸੋਡ ਛੇ ਨੇ ਉਹ ਵਕਰ ਮੋੜੀ: ਇਸਦੇ ਵਿਚਕਾਰ ਨੂੰ ਖੜ੍ਹਾ ਕਰੋ ਅਤੇ ਮੱਧ ਟੋਨ ਫੈਲ ਜਾਂਦੇ ਹਨ, ਵਧੇਰੇ ਜੀਵੰਤ, ਸਿਰੇ ਪੈਰ ਅਤੇ ਮੋਢੇ ਵਿੱਚ ਸੰਕੁਚਿਤ ਹੁੰਦੇ ਹੋਏ।", "ਇਹ ਅਸਲੀ ਹੈ, ਅਤੇ ਇਹ ਇੱਕ ਵੱਖਰਾ ਜਾਨਵਰ ਹੈ।", "ਵਕਰ ਉਸ ਅਨੁਪਾਤ ਨੂੰ ਮੁੜ ਵੰਡਦੀ ਹੈ ਜੋ ਕੈਪਚਰ ਨੇ ਰੱਖਿਆ; ਇਹ ਉਹ ਅਨੁਪਾਤ ਨਹੀਂ ਬਣਾ ਸਕਦੀ ਜੋ ਕੈਪਚਰ ਨੇ ਗੁਆ ਦਿੱਤਾ।", "ਜੋ ਐਕਸਪੋਜ਼ਰ ਨੇ ਫੈਲਾਅ ਤੋਂ ਬਾਹਰ ਰੱਖਿਆ, ਜੋ ਕਿਸੇ ਵੀ ਸਿਰੇ 'ਤੇ ਕੱਟਿਆ ਗਿਆ — ਕੋਈ ਖੜ੍ਹਾਪਣ ਉਸਨੂੰ ਮੁੜ ਜੀਵਿਤ ਨਹੀਂ ਕਰਦਾ, ਵੱਖਰਾਪਣ ਫਾਈਲ ਵਿੱਚ ਨਹੀਂ ਹੈ।", "ਕੈਪਚਰ ਕੰਟ੍ਰਾਸਟ ਸੰਸਾਰ ਵਿੱਚ, ਸ਼ੀਸ਼ੇ ਰਾਹੀਂ ਕਮਾਇਆ ਜਾਂਦਾ ਹੈ; ਡਿਸਪਲੇਅ ਕੰਟ੍ਰਾਸਟ ਜੋ ਕਮਾਇਆ ਗਿਆ ਸੀ ਉਸ ਵਿੱਚੋਂ ਖਰਚ ਹੁੰਦਾ ਹੈ।", "ਜੋ ਪੂਰੇ ਭਾਗ ਦੀ ਸ਼ਕਲ ਹੈ: ਰੋਸ਼ਨੀ ਇੱਕ ਅਨੁਪਾਤ ਲੈ ਕੇ ਆਉਂਦੀ ਹੈ, ਲੈਂਜ਼ ਉਸ 'ਤੇ ਟੈਕਸ ਲਾਉਂਦਾ ਹੈ, ਐਕਸਪੋਜ਼ਰ ਉਸਨੂੰ ਰੱਖਦਾ ਹੈ, ਸੈਂਸਰ ਇਸਦੇ ਵਿਰੁੱਧ ਨਿਰਣਾਇਆ ਜਾਂਦਾ ਹੈ।", "ਇੱਕ ਕੈਪਚਰ ਫੈਸਲਾ ਬਾਕੀ ਹੈ, ਅਤੇ ਇਹ ਇਸ ਬਾਰੇ ਨਹੀਂ ਹੈ ਕਿ ਕਿੰਨੀ ਰੋਸ਼ਨੀ, ਨਾ ਕਿੰਨੀ ਦੇਰ, ਨਾ ਇਹ ਕਿੰਨੀ ਜ਼ੋਰ ਨਾਲ ਧੱਕੀ ਗਈ।", "ਇਹ ਇਸ ਬਾਰੇ ਹੈ ਕਿ ਰੋਸ਼ਨੀ ਕਿਸ ਰੰਗ ਦੀ ਸੀ — ਅਤੇ ਇਹ ਭਾਗ ਦਾ ਸਮਾਪਤੀ ਸਵਾਲ ਹੈ।"],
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
        with open(os.path.join(SUBS, f"contrast.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "contrast.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Ratio Itself',
              2: "The World's Contrast, and Lighting's Hand in It",
              3: 'After Capture, Contrast Is a Pencil, Not a Source'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Contrast? ({NAMES[lang]})",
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
