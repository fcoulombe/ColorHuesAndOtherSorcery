"""Subtitles for the episode — What is Porter-Duff?

Created Dec 21, 2026, with the episode (Ep60 of the
108-episode order). Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian,
Brazilian Portuguese, European Portuguese, Chinese and
Punjabi (one label per language, Portuguese split as the
sole exception — the series pattern). Translations are
machine drafts (see the script.<lang>.md headers).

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

Outputs: subtitles/porter-duff.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella
shifts them by the intro-card duration when embedding)
plus subtitles/porter-duff.en.studio.srt (English, pre-shifted
by the card, for YouTube Studio upload), and the translated
script files script.<lang>.md.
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
        'En mille neuf cent quatre-vingt-quatre, Thomas Porter et Tom Duff ont publié un court article à la longue ombre : Compositing Digital Images.',
        'Prenez deux pixels, chacun avec une couleur et un alpha — chacun couvrant une partie de son carré.',
        "Posez-les l'un sur l'autre.",
        'Quelles sont toutes les manières sensées de les combiner ?',
        'Leur approche était géométrique.',
        "Là où les deux pixels se chevauchent, il n'y a que quatre régions : couverte seulement par le devant, seulement par le derrière, par les deux, et par aucun.",
        'Chaque opération de composition est une décision sur ces régions : lesquelles survivent, et la couleur de qui remplit celles qui survivent.',
        'Répondez pour les quatre et vous avez un opérateur ; répondez autrement, un autre.',
        'Leurs noms pour ses membres — over, in, out, atop, xor, plus — sont encore le vocabulaire de chaque compositeur, bibliothèque graphique et unité de fusion de GPU.',
    ],
    [
        "D'abord, over — l'opérateur autour duquel les deux derniers épisodes n'ont cessé de tourner.",
        'Le devant par-dessus le derrière.',
        "L'alpha du résultat est la couverture du pixel de devant, plus la couverture du pixel de derrière multipliée par la fraction que le devant laisse découverte.",
        'La couleur suit la même forme.',
        "Le devant contribue sa couleur pondérée par sa couverture ; le derrière, sa couleur pondérée par sa couverture et cette même fraction découverte ; le total est divisé par l'alpha du résultat pour reconvertir la lumière accumulée en une couleur.",
        "L'algorithme du peintre était un ordre de dessin ; Porter et Duff l'ont transformé en une arithmétique qui fonctionne par pixel, pour des couvertures partielles.",
        "Et over s'enchaîne.",
        'Empilez trois couches : la paire du dessus se combine en un seul résultat, qui passe par-dessus la troisième.',
        "C'est ce qu'un compositeur fait toute la journée — et l'arithmétique reste aussi simple uniquement en raison de la façon dont la couleur est stockée, un fil que l'épisode suivant reprend.",
    ],
    [
        "Les autres opérateurs traitent la couverture d'un pixel comme un pochoir pour l'autre.",
        "In ne garde le devant que là où le derrière couvre : le premier plan découpé à la forme de l'arrière-plan — l'équivalent alpha d'un emporte-pièce — et la couleur propre du derrière n'apparaît jamais.",
        'Out est le pochoir inversé : le devant gardé seulement là où le derrière est absent.',
        "L'arrière-plan perce un trou dans le premier plan — d'où son nom complet, held out by, des mattes de retenue du cinéma.",
        "Atop met le devant par-dessus le derrière, mais seulement à l'intérieur de la couverture du derrière : le résultat garde exactement l'alpha du derrière — sa silhouette — avec l'apparence du devant déposée dedans.",
        "Recolorer une forme sans toucher à ses bords, c'est atop.",
        "Xor ne garde chaque pixel que là où l'autre est absent : là où ils se chevauchent, les deux s'annulent et le résultat est transparent — un ou exclusif sur la couverture.",
        "In et out découpent les mattes ; atop ajuste une texture à l'intérieur d'une forme ; tous se calculent à partir des mêmes quatre régions que over.",
    ],
    [
        'Un membre de la famille brise son motif.',
        'Plus ne divise pas le pixel entre devant et derrière : il les additionne — couleur à couleur, couverture à couverture.',
        'Là où over demande qui est devant, plus demande ce qui se passe quand deux lumières occupent le même pixel.',
        "C'est le cas à part de la famille — et il revient deux épisodes plus tard comme un épisode entier à lui tout seul, là où ajouter de la lumière est tout le sujet.",
        "Prenez du recul : Porter et Duff n'ont pas publié une liste d'effets.",
        "Ils ont publié une algèbre : un petit ensemble d'opérateurs, chacun défini pour chaque pixel à partir de la même géométrie de couverture, enchaînables en tout empilement dont un compositeur a besoin.",
        "Quand un éditeur de photos empile ses couches, quand un système d'exploitation dessine une fenêtre par-dessus une autre, quand un moteur de jeu fond une particule, l'arithmétique en dessous est celle de cet article.",
        "Mille neuf cent quatre-vingt-quatre est aussi l'année où l'algèbre a supposé quelque chose sur la façon dont la couleur devrait être stockée — multipliée par son alpha à l'avance.",
        "Cette supposition a un nom, et c'est l'épisode suivant : l'alpha prémultiplié.",
    ],
]

ES = [
    [
        'En mil novecientos ochenta y cuatro, Thomas Porter y Tom Duff publicaron un artículo corto de sombra larga: Compositing Digital Images.',
        'Toma dos píxeles, cada uno con un color y un alfa, cada uno cubriendo parte de su cuadrado.',
        'Ponlos uno encima del otro.',
        '¿Cuáles son todas las formas sensatas de combinarlos?',
        'Su enfoque era geométrico.',
        'Donde los dos píxeles se solapan, solo hay cuatro regiones: cubierta solo por el frontal, solo por el trasero, por ambos y por ninguno.',
        'Toda operación de composición es una decisión sobre esas regiones: cuáles sobreviven, y el color de quién rellena las que lo hacen.',
        'Responde para las cuatro y tienes un operador; responde diferente, otro.',
        'Sus nombres para sus miembros —over, in, out, atop, xor, plus— siguen siendo el vocabulario de cada compositor, biblioteca gráfica y unidad de mezcla de GPU.',
    ],
    [
        'Primero, over — el operador alrededor del cual giraron los dos últimos episodios.',
        'El frente sobre el fondo.',
        'El alfa del resultado es la cobertura del píxel frontal, más la cobertura del píxel trasero escalada por la fracción que el frontal deja descubierta.',
        'El color sigue la misma forma.',
        'El frontal aporta su color ponderado por su cobertura; el trasero, su color ponderado por su cobertura y esa misma fracción descubierta; el total se divide por el alfa del resultado para convertir la luz acumulada de nuevo en un color.',
        'El algoritmo del pintor era un orden de dibujo; Porter y Duff lo convirtieron en aritmética que funciona por píxel, para cobertura parcial.',
        'Y over se encadena.',
        'Apila tres capas: el par superior se combina en un solo resultado, que va sobre la tercera.',
        'Eso es lo que un compositor hace todo el día, y la aritmética se mantiene así de simple solo por cómo se almacena el color, un hilo que retoma el siguiente episodio.',
    ],
    [
        'Los demás operadores tratan la cobertura de un píxel como una plantilla para el otro.',
        'In conserva el frontal solo donde cubre el trasero: el primer plano recortado a la forma del fondo —el equivalente en alfa de un cortador de galletas— y el color propio del trasero nunca aparece.',
        'Out es la plantilla invertida: el frontal conservado solo donde el trasero está ausente.',
        'El fondo perfora un agujero en el primer plano —por eso su nombre completo es held out by, de los mattes de reserva del cine.',
        'Atop pone el frontal sobre el trasero, pero solo dentro de la cobertura del trasero: el resultado conserva exactamente el alfa del trasero —su silueta— con la apariencia del frontal depositada dentro.',
        'Recolorear una forma sin tocar sus bordes es atop.',
        'Xor conserva cada píxel solo donde el otro está ausente: donde se solapan, ambos se cancelan y el resultado es transparente: un o exclusivo sobre la cobertura.',
        'In y out cortan los mattes; atop ajusta una textura dentro de una forma; todos se calculan a partir de las mismas cuatro regiones que over.',
    ],
    [
        'Un miembro de la familia rompe su patrón.',
        'Plus no divide el píxel entre frente y fondo: los suma, color a color, cobertura a cobertura.',
        'Donde over pregunta quién está delante, plus pregunta qué pasa cuando dos luces ocupan el mismo píxel.',
        'Es la excepción de la familia — y vuelve dentro de dos episodios como un episodio entero propio, donde sumar luz es todo el tema.',
        'Da un paso atrás: Porter y Duff no publicaron una lista de efectos.',
        'Publicaron un álgebra: un pequeño conjunto de operadores, cada uno definido para cada píxel desde la misma geometría de cobertura, encadenables en cualquier apilado que un compositor necesite.',
        'Cuando un editor de fotos apila sus capas, cuando un sistema operativo dibuja una ventana sobre otra, cuando un motor de juego mezcla una partícula, la aritmética que hay debajo es la de este artículo.',
        'Mil novecientos ochenta y cuatro es también el año en que el álgebra asumió algo sobre cómo debería almacenarse el color: multiplicado por su alfa por adelantado.',
        'Esa suposición tiene un nombre, y es el siguiente episodio: el alfa premultiplicado.',
    ],
]

IT = [
    [
        "Nel mille novecento ottantaquattro, Thomas Porter e Tom Duff pubblicarono un breve articolo dall'ombra lunga: Compositing Digital Images.",
        'Prendete due pixel, ciascuno con un colore e un alfa — ciascuno che copre parte del suo quadrato.',
        "Metteteli uno sopra l'altro.",
        'Quali sono tutti i modi sensati di combinarli?',
        'Il loro approccio era geometrico.',
        'Dove i due pixel si sovrappongono, ci sono solo quattro regioni: coperta solo dal frontale, solo dal posteriore, da entrambi, e da nessuno dei due.',
        'Ogni operazione di compositing è una decisione su quelle regioni — quali sopravvivono, e il colore di chi riempie quelle che sopravvivono.',
        'Rispondete per tutte e quattro e avete un operatore; rispondete diversamente, un altro.',
        'I loro nomi per i suoi membri — over, in, out, atop, xor, plus — sono ancora il vocabolario di ogni compositore, libreria grafica e unità di fusione GPU.',
    ],
    [
        "Primo, over — l'operatore intorno a cui gli ultimi due episodi hanno continuato a girare.",
        'Il frontale sopra il posteriore.',
        "L'alfa del risultato è la copertura del pixel frontale, più la copertura del pixel posteriore scalata per la frazione che il frontale lascia scoperta.",
        'Il colore segue la stessa forma.',
        "Il frontale contribuisce con il suo colore pesato per la sua copertura; il posteriore, con il suo colore pesato per la sua copertura e quella stessa frazione scoperta; il totale viene diviso per l'alfa del risultato per riconvertire la luce accumulata in un colore.",
        "L'algoritmo del pittore era un ordine di disegno; Porter e Duff lo trasformarono in un'aritmetica che funziona per pixel, per coperture parziali.",
        'E over si concatena.',
        'Impilate tre layer: la coppia superiore si combina in un unico risultato, che va sopra la terza.',
        "È ciò che un compositore fa tutto il giorno — e l'aritmetica resta così semplice solo per il modo in cui il colore è memorizzato, un filo che l'episodio successivo riprende.",
    ],
    [
        "Gli altri operatori trattano la copertura di un pixel come uno stencil per l'altro.",
        "In conserva il frontale solo dove il posteriore copre: il primo piano ritagliato sulla forma dello sfondo — l'equivalente alfa di una formina per biscotti — e il colore proprio del posteriore non appare mai.",
        'Out è lo stencil invertito: il frontale conservato solo dove il posteriore è assente.',
        'Lo sfondo fora il primo piano — da qui il suo nome completo, held out by, dai matte di riserva del cinema.',
        "Atop mette il frontale sopra il posteriore, ma solo dentro la copertura del posteriore: il risultato conserva esattamente l'alfa del posteriore — la sua silhouette — con l'aspetto del frontale deposto dentro.",
        'Ricolorare una forma senza toccarne i bordi è atop.',
        "Xor conserva ciascun pixel solo dove l'altro è assente: dove si sovrappongono, entrambi si cancellano e il risultato è trasparente — un or esclusivo sulla copertura.",
        'In e out ritagliano i matte; atop adatta una texture dentro una forma; tutti si calcolano dalle stesse quattro regioni di over.',
    ],
    [
        'Un membro della famiglia rompe il suo schema.',
        'Plus non divide il pixel tra frontale e posteriore: li somma — colore a colore, copertura a copertura.',
        'Dove over chiede chi sta davanti, plus chiede cosa succede quando due luci occupano lo stesso pixel.',
        "È l'eccezione della famiglia — e ritorna due episodi dopo come un intero episodio a sé stante, dove aggiungere luce è tutto l'argomento.",
        'Fate un passo indietro: Porter e Duff non pubblicarono un elenco di effetti.',
        "Pubblicarono un'algebra: un piccolo insieme di operatori, ciascuno definito per ogni pixel dalla stessa geometria di copertura, concatenabili in qualsiasi impilamento di cui un compositore abbia bisogno.",
        "Quando un editor di foto impila le sue layer, quando un sistema operativo disegna una finestra sopra un'altra, quando un motore di gioco fonde una particella, l'aritmetica sottostante è quella di questo articolo.",
        "Il mille novecento ottantaquattro è anche l'anno in cui l'algebra assunse qualcosa sul modo in cui il colore dovrebbe essere memorizzato — moltiplicato per il suo alfa in anticipo.",
        "Quell'assunzione ha un nome, ed è l'episodio successivo: l'alfa premoltiplicato.",
    ],
]

PT_BR = [
    [
        'Em mil novecentos e oitenta e quatro, Thomas Porter e Tom Duff publicaram um artigo curto de sombra longa: Compositing Digital Images.',
        'Pegue dois pixels, cada um com uma cor e um alfa — cada um cobrindo parte do seu quadrado.',
        'Coloque-os um sobre o outro.',
        'Quais são todas as maneiras sensatas de combiná-los?',
        'A abordagem deles era geométrica.',
        'Onde os dois pixels se sobrepõem, há apenas quatro regiões: coberta só pela frente, só por trás, pelos dois e por nenhum.',
        'Toda operação de composição é uma decisão sobre essas regiões — quais sobrevivem, e a cor de quem preenche as que sobrevivem.',
        'Responda para as quatro e você tem um operador; responda diferente, outro.',
        'Os nomes deles para os membros dela — over, in, out, atop, xor, plus — ainda são o vocabulário de todo compositor, biblioteca gráfica e unidade de mistura de GPU.',
    ],
    [
        'Primeiro, o over — o operador ao redor do qual os dois últimos episódios ficaram girando.',
        'A frente sobre o fundo.',
        'O alfa do resultado é a cobertura do pixel da frente, mais a cobertura do pixel de trás escalada pela fração que a frente deixa descoberta.',
        'A cor segue a mesma forma.',
        'A frente contribui com sua cor ponderada pela sua cobertura; o fundo, com sua cor ponderada pela sua cobertura e essa mesma fração descoberta; o total é dividido pelo alfa do resultado para transformar a luz acumulada de volta em uma cor.',
        'O algoritmo do pintor era uma ordem de desenho; Porter e Duff o transformaram em aritmética que funciona por pixel, para cobertura parcial.',
        'E o over se encadeia.',
        'Empilhe três camadas: o par do topo se combina em um único resultado, que vai sobre a terceira.',
        'É o que um compositor faz o dia todo — e a aritmética só continua tão simples por causa de como a cor é armazenada, um fio que o próximo episódio retoma.',
    ],
    [
        'Os outros operadores tratam a cobertura de um pixel como um estêncil para o outro.',
        'In mantém a frente apenas onde o fundo cobre: o primeiro plano recortado na forma do fundo — o equivalente em alfa de um cortador de biscoitos — e a própria cor do fundo nunca aparece.',
        'Out é o estêncil invertido: a frente mantida apenas onde o fundo está ausente.',
        'O fundo abre um buraco no primeiro plano — daí seu nome completo, held out by, dos mattes de retenção do cinema.',
        'Atop coloca a frente sobre o fundo, mas apenas dentro da cobertura do fundo: o resultado conserva exatamente o alfa do fundo — sua silhueta — com a aparência da frente depositada dentro.',
        'Recolorir uma forma sem tocar nas bordas dela é atop.',
        'Xor mantém cada pixel apenas onde o outro está ausente: onde se sobrepõem, ambos são cancelados e o resultado é transparente — um ou exclusivo sobre a cobertura.',
        'In e out recortam os mattes; atop encaixa uma textura dentro de uma forma; todos são calculados a partir das mesmas quatro regiões do over.',
    ],
    [
        'Um membro da família quebra o padrão dela.',
        'Plus não divide o pixel entre frente e fundo: ele os soma — cor a cor, cobertura a cobertura.',
        'Onde over pergunta quem está na frente, plus pergunta o que acontece quando duas luzes ocupam o mesmo pixel.',
        'É a exceção da família — e volta dois episódios depois como um episódio inteiro só dele, onde somar luz é todo o assunto.',
        'Dê um passo atrás: Porter e Duff não publicaram uma lista de efeitos.',
        'Eles publicaram uma álgebra: um pequeno conjunto de operadores, cada um definido para cada pixel a partir da mesma geometria de cobertura, encadeáveis em qualquer empilhamento de que um compositor precise.',
        'Quando um editor de fotos empilha suas camadas, quando um sistema operacional desenha uma janela sobre outra, quando um motor de jogo mistura uma partícula, a aritmética por baixo é a deste artigo.',
        'Mil novecentos e oitenta e quatro é também o ano em que a álgebra assumiu algo sobre como a cor deveria ser armazenada — multiplicada pelo seu alfa antecipadamente.',
        'Essa suposição tem um nome, e é o próximo episódio: alfa pré-multiplicado.',
    ],
]

PT_PT = [
    [
        'Em mil novecentos e oitenta e quatro, Thomas Porter e Tom Duff publicaram um artigo curto de sombra longa: Compositing Digital Images.',
        'Pegue em dois pixels, cada um com uma cor e um alfa — cada um a cobrir parte do seu quadrado.',
        'Coloque-os um sobre o outro.',
        'Quais são todas as maneiras sensatas de os combinar?',
        'A abordagem deles era geométrica.',
        'Onde os dois pixels se sobrepõem, há apenas quatro regiões: coberta só pela frente, só por trás, pelos dois e por nenhum.',
        'Toda a operação de composição é uma decisão sobre essas regiões — quais sobrevivem, e a cor de quem preenche as que sobrevivem.',
        'Responda para as quatro e tem um operador; responda de outra forma, outro.',
        'Os nomes deles para os membros dela — over, in, out, atop, xor, plus — continuam a ser o vocabulário de cada compositor, biblioteca gráfica e unidade de mistura de GPU.',
    ],
    [
        'Primeiro, o over — o operador em redor do qual os dois últimos episódios andaram a girar.',
        'A frente sobre o fundo.',
        'O alfa do resultado é a cobertura do pixel da frente, mais a cobertura do pixel de trás escalada pela fração que a frente deixa a descoberto.',
        'A cor segue a mesma forma.',
        'A frente contribui com a sua cor ponderada pela sua cobertura; o fundo, com a sua cor ponderada pela sua cobertura e essa mesma fração descoberta; o total é dividido pelo alfa do resultado para transformar a luz acumulada outra vez numa cor.',
        'O algoritmo do pintor era uma ordem de desenho; Porter e Duff transformaram-no em aritmética que funciona por pixel, para cobertura parcial.',
        'E o over encadeia-se.',
        'Empilhe três camadas: o par do topo combina-se num único resultado, que vai sobre a terceira.',
        'É aquilo que um compositor faz o dia todo — e a aritmética só se mantém tão simples por causa da forma como a cor é armazenada, um fio que o episódio seguinte retoma.',
    ],
    [
        'Os outros operadores tratam a cobertura de um pixel como um estêncil para o outro.',
        'In mantém a frente apenas onde o fundo cobre: o primeiro plano recortado à forma do fundo — o equivalente em alfa de um cortador de biscoitos — e a própria cor do fundo nunca aparece.',
        'Out é o estêncil invertido: a frente mantida apenas onde o fundo está ausente.',
        'O fundo abre um buraco no primeiro plano — daí o seu nome completo, held out by, dos mattes de retenção do cinema.',
        'Atop coloca a frente sobre o fundo, mas apenas dentro da cobertura do fundo: o resultado conserva exatamente o alfa do fundo — a sua silhueta — com a aparência da frente depositada dentro.',
        'Recolorir uma forma sem tocar nas suas bordas é atop.',
        'Xor mantém cada pixel apenas onde o outro está ausente: onde se sobrepõem, ambos são cancelados e o resultado é transparente — um ou exclusivo sobre a cobertura.',
        'In e out recortam os mattes; atop encaixa uma textura dentro de uma forma; todos são calculados a partir das mesmas quatro regiões do over.',
    ],
    [
        'Um membro da família quebra o padrão dela.',
        'Plus não divide o pixel entre frente e fundo: soma-os — cor a cor, cobertura a cobertura.',
        'Onde over pergunta quem está à frente, plus pergunta o que acontece quando duas luzes ocupam o mesmo pixel.',
        'É a exceção da família — e regressa dois episódios depois como um episódio inteiro só dele, onde somar luz é todo o assunto.',
        'Dê um passo atrás: Porter e Duff não publicaram uma lista de efeitos.',
        'Publicaram uma álgebra: um pequeno conjunto de operadores, cada um definido para cada pixel a partir da mesma geometria de cobertura, encadeáveis em qualquer empilhamento de que um compositor precise.',
        'Quando um editor de fotografias empilha as suas camadas, quando um sistema operativo desenha uma janela sobre outra, quando um motor de jogo mistura uma partícula, a aritmética por baixo é a deste artigo.',
        'Mil novecentos e oitenta e quatro é também o ano em que a álgebra assumiu algo sobre como a cor deveria ser armazenada — multiplicada pelo seu alfa antecipadamente.',
        'Essa suposição tem um nome, e é o episódio seguinte: alfa pré-multiplicado.',
    ],
]

ZH = [
    [
        '一九八四年，托马斯·波特和汤姆·达夫发表了一篇影子很长的短论文：《数字图像合成》。',
        '取两个像素，各自带有一个颜色和一个阿尔法——各自覆盖其方格的一部分。',
        '把它们叠在一起。',
        '把它们组合起来的合理方式都有哪些？',
        '他们的方法是几何的。',
        '两个像素重叠之处，只有四个区域：只有前面覆盖的、只有后面覆盖的、两者都覆盖的、以及两者都不覆盖的。',
        '每一个合成运算都是关于这些区域的决定——哪些存活下来，以及存活下来的由谁的颜色填充。',
        '为四个都给出答案，你就得到了一个运算符；换一种回答，另一个。',
        '他们为成员取的名字——over、in、out、atop、xor、plus——至今仍是每个合成师、图形库和 GPU 混合单元的词汇。',
    ],
    [
        '首先是 over，也就是前两集一直在绕着打转的运算符。',
        '前面压在后面之上。',
        '结果的阿尔法等于前面像素的覆盖率，加上后面像素的覆盖率乘以前面留下的未覆盖比例。',
        '颜色遵循同样的形状。',
        '前面以其覆盖率加权贡献它的颜色；后面，以其覆盖率和同一个未覆盖比例加权贡献它的颜色；总数除以结果的阿尔法，把累积的光变回一个颜色。',
        '画家算法是一种绘制顺序；波特和达夫把它变成了逐像素、针对部分覆盖的算术。',
        '而且 over 可以连锁。',
        '堆叠三层：最上面的两层先合并成一个结果，这个结果再压到第三层之上。',
        '这正是合成师整天在做的事——而算术之所以能保持这么简单，是因为颜色的存储方式，这条线索下一集会接上。',
    ],
    [
        '其他运算符把一个像素的覆盖当作另一个像素的模板。',
        'In 只在后面覆盖之处保留前面：被裁剪成背景形状的前景——相当于阿尔法的饼干切割模——而后面自己的颜色根本不出现。',
        'Out 是反过来的模板：前面只在后面缺席之处被保留。',
        '背景在前景上打了一个洞——因此它的全名是 held out by，来自电影中的留白遮罩。',
        'Atop 把前面放在后面之上，但只在后面的覆盖范围之内：结果恰好保留后面像素的阿尔法——它的轮廓——而前面的外观被放进其中。',
        '给一个形状重新着色而不碰它的边缘，就是 atop。',
        'Xor 只在另一个缺席之处保留每个像素：重叠之处，双方都被抵消，结果是透明的——一个运行于覆盖之上的异或运算。',
        'In 和 out 切割遮罩；atop 把纹理装进一个形状；它们全都由与 over 相同的四个区域计算得出。',
    ],
    [
        '这个家族的一个成员打破了它的模式。',
        'Plus 不在前面和后面之间瓜分像素：它把它们相加——颜色加颜色，覆盖加覆盖。',
        'Over 问的是谁在前面，plus 问的是当两束光占据同一个像素时会发生什么。',
        '它是这个家族里的异类——而且它会在两集之后回来，成为独立的一整集，在那里，添加光就是全部主题。',
        '退后一步看：波特和达夫发表的不是一份效果清单。',
        '他们发表的是一套代数：一小组运算符，每个都由同一套覆盖几何为每个像素定义，可连锁成合成师需要的任何堆叠。',
        '当照片编辑器堆叠它的图层时，当操作系统把一个窗口画在另一个之上时，当游戏引擎把一个粒子混进时，底层的算术都是这篇论文的。',
        '一九八四年也是这套代数对颜色应该如何存储作出假设的一年——提前乘上它的阿尔法。',
        '这个假设有一个名字，它就是下一集：预乘阿尔法。',
    ],
]

PA = [
    [
        'ਉਨੀ ਸੌ ਚੁਰਾਸੀ ਵਿੱਚ, ਥਾਮਸ ਪੋਰਟਰ ਅਤੇ ਟੌਮ ਡਫ਼ ਨੇ ਇੱਕ ਲੰਬੀ ਪਰਛਾਵੀਂ ਵਾਲਾ ਛੋਟਾ ਪੇਪਰ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ: ਕੰਪੋਜ਼ਿਟਿੰਗ ਡਿਜੀਟਲ ਇਮੇਜਿਜ਼।',
        'ਦੋ ਪਿਕਸਲ ਲਓ, ਹਰ ਇੱਕ ਦਾ ਇੱਕ ਰੰਗ ਅਤੇ ਇੱਕ ਐਲਫ਼ਾ — ਹਰ ਇੱਕ ਆਪਣੇ ਵਰਗ ਦਾ ਹਿੱਸਾ ਢੱਕਦਾ ਹੋਇਆ।',
        'ਉਨ੍ਹਾਂ ਨੂੰ ਇੱਕ ਦੂਜੇ ਦੇ ਉੱਪਰ ਰੱਖੋ।',
        'ਉਨ੍ਹਾਂ ਨੂੰ ਮਿਲਾਉਣ ਦੇ ਸਾਰੇ ਸਮਝਦਾਰ ਤਰੀਕੇ ਕੀ ਹਨ?',
        'ਉਨ੍ਹਾਂ ਦੀ ਪਹੁੰਚ ਜਿਓਮੈਟਰੀ ਵਾਲੀ ਸੀ।',
        "ਜਿੱਥੇ ਦੋ ਪਿਕਸਲ ਇੱਕ-ਦੂਜੇ 'ਤੇ ਚੜ੍ਹਦੇ ਹਨ, ਸਿਰਫ਼ ਚਾਰ ਖੇਤਰ ਹਨ: ਸਿਰਫ਼ ਅੱਗੇ ਨੇ ਢੱਕਿਆ, ਸਿਰਫ਼ ਪਿੱਛੇ ਨੇ, ਦੋਵਾਂ ਨੇ, ਅਤੇ ਕਿਸੇ ਨੇ ਨਹੀਂ।",
        'ਹਰ ਕੰਪੋਜ਼ਿਟਿੰਗ ਕਾਰਵਾਈ ਉਨ੍ਹਾਂ ਖੇਤਰਾਂ ਬਾਰੇ ਇੱਕ ਫੈਸਲਾ ਹੈ — ਕਿਹੜੇ ਬਚਦੇ ਹਨ, ਅਤੇ ਜੋ ਬਚਦੇ ਹਨ ਉਨ੍ਹਾਂ ਨੂੰ ਕਿਸ ਦਾ ਰੰਗ ਭਰਦਾ ਹੈ।',
        'ਚਾਰਾਂ ਲਈ ਜਵਾਬ ਦਿਓ ਅਤੇ ਤੁਹਾਡੇ ਕੋਲ ਇੱਕ ਆਪਰੇਟਰ ਹੈ; ਵੱਖਰਾ ਜਵਾਬ, ਇੱਕ ਹੋਰ।',
        'ਇਸ ਦੇ ਮੈਂਬਰਾਂ ਲਈ ਉਨ੍ਹਾਂ ਦੇ ਨਾਂ — over, in, out, atop, xor, plus — ਅਜੇ ਵੀ ਹਰ ਕੰਪੋਜ਼ਿਟਰ, ਗ੍ਰਾਫਿਕਸ ਲਾਇਬ੍ਰੇਰੀ ਅਤੇ GPU ਬਲੈਂਡ ਯੂਨਿਟ ਦੀ ਸ਼ਬਦਾਵਲੀ ਹਨ।',
    ],
    [
        'ਪਹਿਲਾਂ, over — ਉਹ ਆਪਰੇਟਰ ਜਿਸ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਪਿਛਲੇ ਦੋ ਐਪੀਸੋਡ ਘੁੰਮਦੇ ਰਹੇ।',
        'ਅੱਗਾ ਪਿੱਛੇ ਦੇ ਉੱਪਰ।',
        'ਨਤੀਜੇ ਦਾ ਐਲਫ਼ਾ ਅਗਲੇ ਪਿਕਸਲ ਦਾ ਢੱਕਣ ਹੈ, ਜੋੜ ਪਿਛਲੇ ਪਿਕਸਲ ਦਾ ਢੱਕਣ ਉਸ ਹਿੱਸੇ ਨਾਲ ਗੁਣਾ ਕੀਤਾ ਜੋ ਅੱਗਾ ਅਣਢੱਕਿਆ ਛੱਡਦਾ ਹੈ।',
        'ਰੰਗ ਵੀ ਉਹੀ ਆਕਾਰ ਅਪਣਾਉਂਦਾ ਹੈ।',
        'ਅੱਗਾ ਆਪਣਾ ਰੰਗ ਆਪਣੇ ਢੱਕਣ ਨਾਲ ਭਾਰ ਕਰਕੇ ਦਿੰਦਾ ਹੈ; ਪਿੱਛਾ, ਆਪਣਾ ਰੰਗ ਆਪਣੇ ਢੱਕਣ ਅਤੇ ਉਸੇ ਅਣਢੱਕੇ ਹਿੱਸੇ ਨਾਲ ਭਾਰ ਕਰਕੇ; ਕੁੱਲ ਨੂੰ ਨਤੀਜੇ ਦੇ ਐਲਫ਼ਾ ਨਾਲ ਭਾਗ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਤਾਂ ਜੋ ਇਕੱਠੀ ਹੋਈ ਰੋਸ਼ਨੀ ਮੁੜ ਰੰਗ ਬਣ ਜਾਵੇ।',
        'ਚਿੱਤਰਕਾਰ ਦਾ ਐਲਗੋਰਿਦਮ ਇੱਕ ਚਿੱਤਰਣ ਕ੍ਰਮ ਸੀ; ਪੋਰਟਰ ਅਤੇ ਡਫ਼ ਨੇ ਇਸ ਨੂੰ ਅਜਿਹੀ ਗਣਨਾ ਵਿੱਚ ਬਦਲ ਦਿੱਤਾ ਜੋ ਪ੍ਰਤੀ ਪਿਕਸਲ, ਅੰਸ਼ਕ ਢੱਕਣ ਲਈ ਕੰਮ ਕਰਦੀ ਹੈ।',
        'ਅਤੇ over ਲੜੀ ਬਣਾਉਂਦਾ ਹੈ।',
        'ਤਿੰਨ ਪਰਤਾਂ ਸਤਹੀ ਕਰੋ: ਉੱਪਰਲੀ ਜੋੜੀ ਇੱਕੋ ਨਤੀਜੇ ਵਿੱਚ ਮਿਲ ਜਾਂਦੀ ਹੈ, ਜੋ ਤੀਜੀ ਦੇ ਉੱਪਰ ਜਾਂਦਾ ਹੈ।',
        'ਇਹ ਉਹੀ ਹੈ ਜੋ ਕੰਪੋਜ਼ਿਟਰ ਸਾਰਾ ਦਿਨ ਕਰਦਾ ਹੈ — ਅਤੇ ਗਣਨਾ ਇੰਨੀ ਸਰਲ ਸਿਰਫ਼ ਇਸ ਲਈ ਰਹਿੰਦੀ ਹੈ ਕਿ ਰੰਗ ਕਿਵੇਂ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ, ਇੱਕ ਧਾਗਾ ਜੋ ਅਗਲਾ ਐਪੀਸੋਡ ਫੜਦਾ ਹੈ।',
    ],
    [
        'ਬਾਕੀ ਆਪਰੇਟਰ ਇੱਕ ਪਿਕਸਲ ਦੇ ਢੱਕਣ ਨੂੰ ਦੂਜੇ ਲਈ ਸਟੈਂਸਿਲ ਵਜੋਂ ਵਰਤਦੇ ਹਨ।',
        'In ਅੱਗੇ ਨੂੰ ਸਿਰਫ਼ ਉੱਥੇ ਰੱਖਦਾ ਹੈ ਜਿੱਥੇ ਪਿੱਛਾ ਢੱਕਦਾ ਹੈ: ਪਿਛੋਕੜ ਦੇ ਆਕਾਰ ਵਿੱਚ ਕੱਟਿਆ ਹੋਇਆ ਅਗਲਾ ਹਿੱਸਾ — ਕੂਕੀ ਕਟਰ ਦਾ ਐਲਫ਼ਾ ਬਰਾਬਰ — ਅਤੇ ਪਿੱਛੇ ਦਾ ਆਪਣਾ ਰੰਗ ਕਦੇ ਨਹੀਂ ਆਉਂਦਾ।',
        'Out ਸਟੈਂਸਿਲ ਦਾ ਉਲਟਾ ਹੈ: ਅੱਗਾ ਸਿਰਫ਼ ਉੱਥੇ ਰੱਖਿਆ ਜਿੱਥੇ ਪਿੱਛਾ ਗੈਰਹਾਜ਼ਰ ਹੈ।',
        'ਪਿਛੋਕੜ ਅਗਲੇ ਹਿੱਸੇ ਵਿੱਚ ਇੱਕ ਛੇਕ ਕਰਦਾ ਹੈ — ਇਸੇ ਲਈ ਇਸ ਦਾ ਪੂਰਾ ਨਾਂ held out by ਹੈ, ਫਿਲਮ ਦੇ ਹੋਲਡਆਊਟ ਮੈਟਾਂ ਤੋਂ।',
        'Atop ਅੱਗੇ ਨੂੰ ਪਿੱਛੇ ਦੇ ਉੱਪਰ ਰੱਖਦਾ ਹੈ, ਪਰ ਸਿਰਫ਼ ਪਿੱਛੇ ਦੇ ਢੱਕਣ ਦੇ ਅੰਦਰ: ਨਤੀਜਾ ਬਿਲਕੁਲ ਪਿੱਛੇ ਦਾ ਐਲਫ਼ਾ ਰੱਖਦਾ ਹੈ — ਇਸ ਦਾ ਸਿਲੂਏਟ — ਅੱਗੇ ਦੀ ਦਿੱਖ ਇਸ ਵਿੱਚ ਪਾਈ ਹੋਈ।',
        'ਕਿਸੇ ਆਕਾਰ ਨੂੰ ਉਸ ਦੇ ਕਿਨਾਰਿਆਂ ਨੂੰ ਛੂਹੇ ਬਿਨਾਂ ਮੁੜ ਰੰਗਣਾ atop ਹੈ।',
        "Xor ਹਰ ਪਿਕਸਲ ਨੂੰ ਸਿਰਫ਼ ਉੱਥੇ ਰੱਖਦਾ ਹੈ ਜਿੱਥੇ ਦੂਜਾ ਗੈਰਹਾਜ਼ਰ ਹੈ: ਜਿੱਥੇ ਉਹ ਚੜ੍ਹਦੇ ਹਨ, ਦੋਵੇਂ ਰੱਦ ਹੋ ਜਾਂਦੇ ਹਨ ਅਤੇ ਨਤੀਜਾ ਪਾਰਦਰਸ਼ੀ ਹੈ — ਢੱਕਣ 'ਤੇ ਇੱਕ ਐਕਸਕਲੂਸਿਵ-ਓਰ।",
        'In ਅਤੇ out ਮੈਟ ਕੱਟਦੇ ਹਨ; atop ਟੈਕਸਚਰ ਨੂੰ ਕਿਸੇ ਆਕਾਰ ਦੇ ਅੰਦਰ ਫਿੱਟ ਕਰਦਾ ਹੈ; ਸਾਰੇ over ਵਾਲੇ ਉਹੀ ਚਾਰ ਖੇਤਰਾਂ ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ।',
    ],
    [
        'ਪਰਿਵਾਰ ਦਾ ਇੱਕ ਮੈਂਬਰ ਆਪਣਾ ਨਮੂਨਾ ਤੋੜਦਾ ਹੈ।',
        'Plus ਪਿਕਸਲ ਨੂੰ ਅੱਗੇ ਅਤੇ ਪਿੱਛੇ ਵਿੱਚ ਨਹੀਂ ਵੰਡਦਾ: ਇਹ ਉਨ੍ਹਾਂ ਨੂੰ ਜੋੜਦਾ ਹੈ — ਰੰਗ ਨਾਲ ਰੰਗ, ਢੱਕਣ ਨਾਲ ਢੱਕਣ।',
        "ਜਿੱਥੇ over ਪੁੱਛਦਾ ਹੈ ਕਿ ਅੱਗੇ ਕੌਣ ਹੈ, plus ਪੁੱਛਦਾ ਹੈ ਕਿ ਜਦੋਂ ਦੋ ਰੋਸ਼ਨੀਆਂ ਇੱਕੋ ਪਿਕਸਲ 'ਤੇ ਕਬਜ਼ਾ ਕਰਦੀਆਂ ਹਨ ਤਾਂ ਕੀ ਹੁੰਦਾ ਹੈ।",
        'ਇਹ ਪਰਿਵਾਰ ਦਾ ਅਨੋਖਾ ਮੈਂਬਰ ਹੈ — ਅਤੇ ਇਹ ਦੋ ਐਪੀਸੋਡਾਂ ਬਾਅਦ ਆਪਣਾ ਪੂਰਾ ਇੱਕ ਐਪੀਸੋਡ ਬਣ ਕੇ ਵਾਪਸ ਆਉਂਦਾ ਹੈ, ਜਿੱਥੇ ਰੋਸ਼ਨੀ ਜੋੜਨਾ ਹੀ ਸਾਰਾ ਵਿਸ਼ਾ ਹੈ।',
        'ਪਿੱਛੇ ਹਟੋ: ਪੋਰਟਰ ਅਤੇ ਡਫ਼ ਨੇ ਪ੍ਰਭਾਵਾਂ ਦੀ ਸੂਚੀ ਪ੍ਰਕਾਸ਼ਿਤ ਨਹੀਂ ਕੀਤੀ।',
        'ਉਨ੍ਹਾਂ ਨੇ ਇੱਕ ਅਲਜਬਰਾ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ: ਆਪਰੇਟਰਾਂ ਦਾ ਇੱਕ ਛੋਟਾ ਸਮੂਹ, ਹਰ ਇੱਕ ਉਸੇ ਢੱਕਣ ਜਿਓਮੈਟਰੀ ਤੋਂ ਹਰ ਪਿਕਸਲ ਲਈ ਪਰਿਭਾਸ਼ਿਤ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਲੜੀ ਵਿੱਚ ਜੋੜ ਕੇ ਕੰਪੋਜ਼ਿਟਰ ਨੂੰ ਲੋੜੀਂਦੀ ਕੋਈ ਵੀ ਸਤਹੀ ਬਣਾਈ ਜਾ ਸਕਦੀ ਹੈ।',
        'ਜਦੋਂ ਕੋਈ ਫੋਟੋ ਸੰਪਾਦਕ ਆਪਣੀਆਂ ਪਰਤਾਂ ਸਤਹੀ ਕਰਦਾ ਹੈ, ਜਦੋਂ ਕੋਈ ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ ਇੱਕ ਖਿੜਕੀ ਦੂਜੀ ਦੇ ਉੱਪਰ ਬਣਾਉਂਦਾ ਹੈ, ਜਦੋਂ ਕੋਈ ਗੇਮ ਇੰਜਣ ਕਿਸੇ ਕਣ ਨੂੰ ਮਿਲਾਉਂਦਾ ਹੈ, ਤਾਂ ਹੇਠਾਂ ਦੀ ਗਣਨਾ ਇਸੇ ਪੇਪਰ ਦੀ ਹੈ।',
        'ਉਨੀ ਸੌ ਚੁਰਾਸੀ ਉਹ ਸਾਲ ਵੀ ਹੈ ਜਦੋਂ ਅਲਜਬਰੇ ਨੇ ਕੁਝ ਮੰਨ ਲਿਆ ਕਿ ਰੰਗ ਨੂੰ ਕਿਵੇਂ ਸੰਭਾਲਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ — ਪਹਿਲਾਂ ਤੋਂ ਆਪਣੇ ਐਲਫ਼ਾ ਨਾਲ ਗੁਣਾ ਕੀਤਾ ਹੋਇਆ।',
        'ਉਸ ਧਾਰਨਾ ਦਾ ਇੱਕ ਨਾਂ ਹੈ, ਅਤੇ ਇਹ ਅਗਲਾ ਐਪੀਸੋਡ ਹੈ: ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਐਲਫ਼ਾ।',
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
        with open(os.path.join(SUBS, f"porter-duff.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "porter-duff.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Two Pixels, Laid on Top of Each Other",
              2: "Over: The Painter, as Algebra",
              3: "In, Out, Atop, Xor: The Cookie Cutters",
              4: "Plus, and the Shape of the Whole Family"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Porter-Duff? ({NAMES[lang]})",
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
