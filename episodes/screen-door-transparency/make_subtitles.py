"""Subtitles for the episode — What is Screen-Door
Transparency? (Ep28, Alpha Compositing section).

Created Dec 24, 2026, with the episode. Eight languages: the
English track plus sentence-aligned translations in French,
Spanish, Italian, Brazilian Portuguese, European Portuguese,
Chinese and Punjabi (one label per language, Portuguese
split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers).

Terminology, matched to the section's existing tables
(premultiplied-alpha): "over" stays "over"; premultiplied
follows the sibling's forms; Porter-Duff follows the
sibling's per-language renderings. "Revealage" is McGuire &
Bavoil's own coinage (JCGT 2013) and is kept untranslated in
every language, the way the section keeps OpenEXR. Depth
peeling keeps its English name in fr/es/it/pt, is 深度剥离
in Chinese and a transliteration in Punjabi.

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

Outputs: subtitles/screen-door-transparency.<lang>.srt
for the eight languages (timed against the PLAIN cut;
join_umbrella shifts them by the intro-card duration when
embedding) plus
subtitles/screen-door-transparency.en.studio.srt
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
["La transparence indépendante de l'ordre peut acheter la bonne réponse avec des passes, des listes ou des sommes pondérées.",
"La transparence en trame prend le marché plus ancien : ne pas mélanger la surface du tout.",
"Donnez à chaque pixel un seuil tiré d'un motif qui se répète.",
"Si l'alpha de la surface dépasse le seuil de ce pixel, dessinez le fragment comme entièrement opaque ; sinon, rejetez-le.",
"Sur l'ensemble du motif, la fraction qui survit correspond à l'alpha : un quart des pixels pour un alpha d'un quart, la moitié pour un demi, les trois quarts pour trois quarts.",
"Les fragments conservés écrivent la profondeur comme une géométrie opaque ordinaire.",
"Des surfaces qui se chevauchent peuvent donc arriver dans le mauvais ordre et se résoudre quand même par la profondeur : le fragment conservé le plus proche gagne, tandis qu'une surface plus lointaine n'apparaît qu'à travers les trous.",
"Il n'y a ni passe de tri ni équation de mélange.",
"La transparence n'est dans aucun pixel.",
"Elle est dans le recensement des pixels."],
["L'astuce est ancienne.",
"Dès mille neuf cent quatre-vingt-cinq, la transparence en trame remplaçait une surface transparente par des pixels entièrement allumés ou entièrement éteints.",
"Le motif de polygone d'OpenGL en a fait un masque d'écran : un motif de trente-deux par trente-deux décidait quels fragments survivaient.",
"Un shader peut exécuter le même test avec une matrice de Bayer ou avec un hachage.",
"Le test d'alpha haché de Wyman et McGuire rend le seuil procédural et stable, de sorte que le motif peut s'accrocher à une surface au lieu de bouillir sous le mouvement.",
"La transparence stochastique pousse l'idée sous le pixel : des masques d'échantillons aléatoires font couvrir à chaque fragment une part des échantillons du pixel proportionnelle à l'alpha, correcte en moyenne, en une seule passe, sans tri.",
"La vieille porte ne cesse de recevoir de nouvelles charnières."],
["La facture est visible.",
"Un pixel donné est la surface ou ne l'est pas, alors le motif lui-même devient texture : des points, des grilles et des trous durs là où devrait se trouver un dégradé doux.",
"Un petit motif rationne aussi l'alpha.",
"Un motif de Bayer de huit par huit compte soixante-quatre seuils, alors la couverture avance par pas grossiers, et un détail d'alpha fin peut disparaître quand son alpha filtré tombe sous le seuil local.",
"Randomisez le masque à chaque image et la surface scintille ; ancrez-le à l'écran et la géométrie en mouvement rampe à travers lui.",
"Pour les formes stochastiques, le remède est l'accumulation.",
"Plus d'échantillons dans un pixel, ou plus d'images moyennées par l'anticrénelage temporel, poussent le recensement vers la réponse mélangée — mais le mouvement et les surfaces nouvellement exposées ne cessent de retirer des échantillons.",
"La trame achète l'indépendance de l'ordre en dépensant de la certitude, un pixel à la fois."],
["C'est pourquoi ses descendants vivent là où la profondeur compte plus que la douceur.",
"Les jeux testent l'alpha du feuillage, des clôtures et des décalcomanies parce que les fragments survivants sont opaques : ils écrivent un tampon de profondeur cohérent, résolvent la visibilité par la profondeur et peuvent traverser l'étape de géométrie d'un moteur de rendu différé avec la scène opaque.",
"Les fondus en trame empruntent le même recensement pour les objets qui apparaissent, disparaissent ou changent de niveau de détail.",
"Une verrière peut même porter le motif ouvertement, pourvu que ses couches utilisent des masques décorrélés afin que les trous d'une surface ne répètent pas simplement ceux d'une autre.",
"La trame n'est pas la réponse exacte, et ce n'est pas la réponse douce.",
"C'est la réponse qui tient dans une instruction de rejet.",
"Ensuite, le mélange additif : la lumière qui n'a besoin d'aucun trou."],
]

ES = [
["La transparencia independiente del orden puede comprar la respuesta correcta con pasadas, listas o sumas ponderadas.",
"La transparencia de trama toma el trato más antiguo: no mezclar la superficie en absoluto.",
"Asigna a cada píxel un umbral de un patrón que se repite.",
"Si el alfa de la superficie supera el umbral de ese píxel, dibuja el fragmento como totalmente opaco; si no, descártalo.",
"En todo el patrón, la fracción que sobrevive coincide con el alfa: una cuarta parte de los píxeles para un alfa de un cuarto, la mitad para un medio, tres cuartas partes para tres cuartos.",
"Los fragmentos conservados escriben profundidad como la geometría opaca ordinaria.",
"Así, las superficies que se solapan pueden llegar en el orden equivocado y resolverse igualmente por profundidad: gana el fragmento conservado más cercano, mientras que una superficie más lejana solo se ve a través de los agujeros.",
"No hay pasada de ordenación ni ecuación de mezcla.",
"La transparencia no está en ningún píxel.",
"Está en el censo de píxeles."],
["El truco es antiguo.",
"Ya en mil novecientos ochenta y cinco, la transparencia de trama reemplazaba una superficie transparente con píxeles totalmente encendidos o totalmente apagados.",
"El patrón de polígono de OpenGL la convirtió en una máscara de pantalla: un patrón de treinta y dos por treinta y dos decidía qué fragmentos sobrevivían.",
"Un shader puede ejecutar la misma prueba con una matriz de Bayer o con un hash.",
"La prueba de alfa con hash de Wyman y McGuire hace el umbral procedimental y estable, de modo que el patrón puede aferrarse a una superficie en lugar de hervir con el movimiento.",
"La transparencia estocástica lleva la idea por debajo del píxel: máscaras de muestras aleatorias hacen que cada fragmento cubra una parte de las muestras del píxel proporcional al alfa, correcta en promedio, en una sola pasada, sin ordenación.",
"La vieja puerta sigue ganando bisagras nuevas."],
["La factura es visible.",
"Un píxel dado es la superficie o no lo es, así que el propio patrón se convierte en textura: puntos, rejillas y agujeros duros donde debería haber un degradado suave.",
"Un patrón pequeño también raciona el alfa.",
"Un patrón de Bayer de ocho por ocho tiene sesenta y cuatro umbrales, así que la cobertura avanza en pasos gruesos, y un detalle fino de alfa puede desaparecer cuando su alfa filtrado cae por debajo del umbral local.",
"Aleatoriza la máscara en cada fotograma y la superficie titila; ánclala a la pantalla y la geometría en movimiento se arrastra a través de ella.",
"Para las formas estocásticas, la cura es la acumulación.",
"Más muestras en un píxel, o más fotogramas promediados por el antialiasing temporal, empujan el censo hacia la respuesta mezclada, pero el movimiento y las superficies recién expuestas no dejan de quitar muestras.",
"La trama compra la independencia del orden gastando certeza, un píxel a la vez."],
["Por eso sus descendientes viven donde la profundidad importa más que la suavidad.",
"Los juegos someten a prueba de alfa el follaje, las cercas y las calcomanías porque los fragmentos que sobreviven son opacos: escriben un búfer de profundidad coherente, resuelven la visibilidad por profundidad y pueden pasar por la etapa de geometría de un renderizador diferido junto con la escena opaca.",
"Los desvanecimientos tramados toman prestado el mismo censo para objetos que aparecen, desaparecen o cambian de nivel de detalle.",
"Un dosel de vidrio puede incluso llevar el patrón abiertamente, siempre que sus capas usen máscaras descorrelacionadas para que los agujeros de una superficie no repitan simplemente los de otra.",
"La trama no es la respuesta exacta, y no es la respuesta suave.",
"Es la respuesta que cabe en una instrucción de descarte.",
"A continuación, la mezcla aditiva: la luz que no necesita ningún agujero."],
]

IT = [
["La trasparenza indipendente dall'ordine può comprare la risposta giusta con passaggi, elenchi o somme ponderate.",
"La trasparenza a retino sceglie il patto più antico: non fondere affatto la superficie.",
"Assegna a ogni pixel una soglia tratta da un motivo che si ripete.",
"Se l'alfa della superficie supera la soglia di quel pixel, disegna il frammento come completamente opaco; altrimenti, scartalo.",
"Su tutto il motivo, la frazione che sopravvive corrisponde all'alfa: un quarto dei pixel per un alfa di un quarto, metà per un mezzo, tre quarti per tre quarti.",
"I frammenti conservati scrivono la profondità come la normale geometria opaca.",
"Così le superfici sovrapposte possono arrivare nell'ordine sbagliato e risolversi comunque in base alla profondità: vince il frammento conservato più vicino, mentre una superficie più lontana si vede solo attraverso i buchi.",
"Non c'è alcun passaggio di ordinamento né equazione di fusione.",
"La trasparenza non è in nessun pixel.",
"È nel censimento dei pixel."],
["Il trucco è vecchio.",
"Già nel mille novecentottantacinque, la trasparenza a retino sostituiva una superficie trasparente con pixel completamente accesi o completamente spenti.",
"Il motivo poligonale di OpenGL l'ha trasformata in una maschera a schermo: un motivo da trentadue per trentadue decideva quali frammenti sopravvivevano.",
"Uno shader può eseguire lo stesso test con una matrice di Bayer o con un hash.",
"Il test alfa con hash di Wyman e McGuire rende la soglia procedurale e stabile, così il motivo può aggrapparsi a una superficie invece di bollire con il movimento.",
"La trasparenza stocastica spinge l'idea sotto il pixel: maschere di campioni casuali fanno coprire a ogni frammento una quota dei campioni del pixel proporzionale all'alfa, corretta in media, in un solo passaggio, senza ordinamento.",
"La vecchia porta continua ad acquisire nuove cerniere."],
["Il conto è visibile.",
"Un singolo pixel è la superficie oppure non lo è, così il motivo stesso diventa texture: punti, griglie e buchi netti dove dovrebbe esserci una sfumatura morbida.",
"Un motivo piccolo raziona anche l'alfa.",
"Un motivo di Bayer otto per otto ha sessantaquattro soglie, così la copertura avanza a passi grossolani, e un dettaglio alfa sottile può sparire quando il suo alfa filtrato scende sotto la soglia locale.",
"Rendi casuale la maschera a ogni fotogramma e la superficie scintilla; ancorala allo schermo e la geometria in movimento vi striscia attraverso.",
"Per le forme stocastiche, la cura è l'accumulo.",
"Più campioni in un pixel, o più fotogrammi mediati dall'antialiasing temporale, spingono il censimento verso la risposta fusa, ma il movimento e le superfici appena esposte continuano a sottrarre campioni.",
"Il retino compra l'indipendenza dall'ordine spendendo certezza, un pixel alla volta."],
["Ecco perché i suoi discendenti vivono dove la profondità conta più della morbidezza.",
"I giochi sottopongono ad alfa test fogliame, recinzioni e decalcomanie perché i frammenti superstiti sono opachi: scrivono un buffer di profondità coerente, risolvono la visibilità in base alla profondità e possono attraversare la fase geometrica di un renderer differito insieme alla scena opaca.",
"Le dissolvenze a retino prendono in prestito lo stesso censimento per gli oggetti che appaiono, scompaiono o cambiano livello di dettaglio.",
"Una pensilina di vetro può persino indossare il motivo apertamente, purché i suoi strati usino maschere decorrelate, così i buchi di una superficie non ripetono semplicemente quelli di un'altra.",
"Il retino non è la risposta esatta, e non è quella morbida.",
"È la risposta che sta in un'istruzione di scarto.",
"Ora, la fusione additiva: la luce che non ha bisogno di alcun buco."],
]

PT_BR = [
["A transparência independente da ordem pode comprar a resposta certa com passadas, listas ou somas ponderadas.",
"A transparência de porta de tela faz a barganha mais antiga: não misturar a superfície de jeito nenhum.",
"Dê a cada pixel um limiar vindo de um padrão que se repete.",
"Se o alfa da superfície estiver acima do limiar daquele pixel, desenhe o fragmento como totalmente opaco; se não, descarte-o.",
"Em todo o padrão, a fração que sobrevive corresponde ao alfa: um quarto dos pixels para um alfa de um quarto, metade para um meio, três quartos para três quartos.",
"Os fragmentos mantidos gravam profundidade como a geometria opaca comum.",
"Assim, superfícies sobrepostas podem chegar na ordem errada e ainda se resolver pela profundidade: o fragmento mantido mais próximo vence, enquanto uma superfície mais distante só aparece pelos furos.",
"Não há passada de ordenação nem equação de mistura.",
"A transparência não está em nenhum pixel.",
"Ela está no censo dos pixels."],
["O truque é antigo.",
"Em mil novecentos e oitenta e cinco, a transparência de porta de tela já substituía uma superfície transparente por pixels totalmente ligados ou totalmente desligados.",
"O padrão de polígono do OpenGL a transformou em uma máscara de tela: um padrão de trinta e dois por trinta e dois decidia quais fragmentos sobreviviam.",
"Um shader pode executar o mesmo teste com uma matriz de Bayer ou com um hash.",
"O teste de alfa com hash de Wyman e McGuire torna o limiar procedural e estável, de modo que o padrão pode se agarrar a uma superfície em vez de ferver com o movimento.",
"A transparência estocástica leva a ideia para baixo do pixel: máscaras de amostras aleatórias fazem cada fragmento cobrir uma parte das amostras do pixel proporcional ao alfa, correta em média, em uma única passada, sem ordenação.",
"A velha porta continua ganhando dobradiças novas."],
["A conta é visível.",
"Um pixel qualquer ou é a superfície ou não é, então o próprio padrão vira textura: pontos, grades e furos duros onde deveria haver um gradiente suave.",
"Um padrão pequeno também raciona o alfa.",
"Um padrão de Bayer de oito por oito tem sessenta e quatro limiares, então a cobertura avança em passos grosseiros, e um detalhe fino de alfa pode desaparecer quando o seu alfa filtrado cai abaixo do limiar local.",
"Randomize a máscara a cada quadro e a superfície cintila; ancore-a na tela e a geometria em movimento rasteja por ela.",
"Para as formas estocásticas, a cura é a acumulação.",
"Mais amostras em um pixel, ou mais quadros calculados em média pela antisserrilhamento temporal, empurram o censo em direção à resposta misturada, mas o movimento e as superfícies recém-expostas continuam retirando amostras.",
"A porta de tela compra a independência da ordem gastando certeza, um pixel de cada vez."],
["É por isso que os seus descendentes vivem onde a profundidade importa mais do que a suavidade.",
"Os jogos aplicam teste de alfa em folhagem, cercas e decalques porque os fragmentos que sobrevivem são opacos: eles gravam um buffer de profundidade consistente, resolvem a visibilidade pela profundidade e podem passar pelo estágio de geometria de um renderizador diferido junto com a cena opaca.",
"Os esmaecimentos pontilhados tomam emprestado o mesmo censo para objetos que aparecem, desaparecem ou mudam de nível de detalhe.",
"Uma marquise de vidro pode até usar o padrão abertamente, desde que as suas camadas usem máscaras descorrelacionadas, para que os furos de uma superfície não repitam simplesmente os de outra.",
"A porta de tela não é a resposta exata, e não é a resposta suave.",
"É a resposta que cabe em uma instrução de descarte.",
"A seguir, a mistura aditiva: a luz que não precisa de furo nenhum."],
]

PT_PT = [
["A transparência independente da ordem pode comprar a resposta certa com passagens, listas ou somas ponderadas.",
"A transparência de porta de ecrã faz a troca mais antiga: não misturar a superfície de todo.",
"Dê a cada pixel um limiar vindo de um padrão que se repete.",
"Se o alfa da superfície estiver acima do limiar daquele pixel, desenhe o fragmento como totalmente opaco; se não, descarte-o.",
"Em todo o padrão, a fração que sobrevive corresponde ao alfa: um quarto dos píxeis para um alfa de um quarto, metade para um meio, três quartos para três quartos.",
"Os fragmentos mantidos gravam profundidade como a geometria opaca comum.",
"Assim, superfícies sobrepostas podem chegar na ordem errada e ainda resolver-se pela profundidade: o fragmento mantido mais próximo vence, enquanto uma superfície mais distante só aparece pelos furos.",
"Não há passagem de ordenação nem equação de mistura.",
"A transparência não está em nenhum pixel.",
"Está no recenseamento dos píxeis."],
["O truque é antigo.",
"Em mil novecentos e oitenta e cinco, a transparência de porta de ecrã já substituía uma superfície transparente por píxeis totalmente ligados ou totalmente desligados.",
"O padrão de polígono do OpenGL transformou-a numa máscara de ecrã: um padrão de trinta e dois por trinta e dois decidia que fragmentos sobreviviam.",
"Um shader pode executar o mesmo teste com uma matriz de Bayer ou com um hash.",
"O teste de alfa com hash de Wyman e McGuire torna o limiar procedural e estável, de modo que o padrão pode agarrar-se a uma superfície em vez de ferver com o movimento.",
"A transparência estocástica leva a ideia para baixo do pixel: máscaras de amostras aleatórias fazem cada fragmento cobrir uma parte das amostras do pixel proporcional ao alfa, correta em média, numa única passagem, sem ordenação.",
"A velha porta continua a ganhar dobradiças novas."],
["A conta é visível.",
"Um pixel qualquer ou é a superfície ou não é, logo o próprio padrão torna-se textura: pontos, grelhas e furos duros onde deveria haver um gradiente suave.",
"Um padrão pequeno também raciona o alfa.",
"Um padrão de Bayer de oito por oito tem sessenta e quatro limiares, logo a cobertura avança em passos grosseiros, e um detalhe fino de alfa pode desaparecer quando o seu alfa filtrado cai abaixo do limiar local.",
"Randomize a máscara a cada fotograma e a superfície cintila; fixe-a ao ecrã e a geometria em movimento rasteja através dela.",
"Para as formas estocásticas, a cura é a acumulação.",
"Mais amostras num pixel, ou mais fotogramas calculados em média pela suavização temporal, empurram o recenseamento em direção à resposta misturada, mas o movimento e as superfícies recém-expostas continuam a retirar amostras.",
"A porta de ecrã compra a independência da ordem gastando certeza, um pixel de cada vez."],
["É por isso que os seus descendentes vivem onde a profundidade importa mais do que a suavidade.",
"Os jogos aplicam teste de alfa em folhagem, cercas e decalques porque os fragmentos que sobrevivem são opacos: gravam uma memória de profundidade consistente, resolvem a visibilidade pela profundidade e podem passar pela etapa de geometria de um renderizador diferido junto com a cena opaca.",
"Os esbatimentos pontilhados tomam emprestado o mesmo recenseamento para objetos que aparecem, desaparecem ou mudam de nível de detalhe.",
"Uma cobertura de vidro pode até usar o padrão abertamente, desde que as suas camadas usem máscaras descorrelacionadas, para que os furos de uma superfície não repitam simplesmente os de outra.",
"A porta de ecrã não é a resposta exata, e não é a resposta suave.",
"É a resposta que cabe numa instrução de descarte.",
"A seguir, a mistura aditiva: a luz que não precisa de furo nenhum."],
]

ZH = [
["与顺序无关的透明可以用多遍绘制、列表或加权求和买到正确答案。",
"屏门透明选择了更古老的交易:根本不混合表面。",
"给每个像素一个来自重复图案的阈值。",
"如果表面的阿尔法值高于该像素的阈值,就把该片段画成完全不透明;否则,就把它丢弃。",
"在整个图案上,存活下来的比例与阿尔法值相符:阿尔法为四分之一时是四分之一的像素,为二分之一时是一半,为四分之三时是四分之三。",
"保留下来的片段像普通的不透明几何体一样写入深度。",
"因此,重叠的表面即使以错误的顺序到达,也能靠深度来解决:最近的保留片段获胜,而较远的表面只能透过孔洞显现。",
"没有排序遍,也没有混合方程。",
"透明不在任何一个像素里。",
"它在像素的普查里。"],
["这个把戏很古老。",
"到一九八五年,屏门透明已经在用完全开启或完全关闭的像素来替代透明表面。",
"OpenGL 的多边形点画图案把它变成了一块屏幕空间掩模:一个三十二乘三十二的图案决定哪些片段存活。",
"着色器可以用拜耳矩阵或哈希来运行同样的测试。",
"Wyman 和 McGuire 的哈希阿尔法测试让阈值变得程序化且稳定,于是图案可以附着在表面上,而不是在运动中沸腾。",
"随机透明把这个想法推进到像素以下:随机采样掩模让每个片段覆盖与阿尔法值成比例的一部分像素采样,平均而言正确,一遍完成,无需排序。",
"这扇老门不断装上新铰链。"],
["代价是看得见的。",
"单个像素要么是表面,要么不是,于是图案本身变成了纹理:本该是平滑渐变的地方,出现了点、网格和生硬的孔洞。",
"小图案还会定量配给阿尔法值。",
"一个八乘八的拜耳图案有六十四个阈值,所以覆盖率只能以粗糙的步长前进,而当一个精细的阿尔法细节经过滤波后的阿尔法值落到局部阈值以下时,它就会消失。",
"每一帧都随机化掩模,表面就会闪烁;把掩模固定在屏幕上,运动的几何体就会在其中爬行。",
"对于随机形式,解药是累积。",
"一个像素内更多的采样,或者由时间抗锯齿平均的更多帧,都会把普查推向混合后的答案,但运动和新暴露的表面不断夺走采样。",
"屏门以消耗确定性为代价买到与顺序无关,一次一个像素。"],
["这就是为什么它的后代生活在深度比平滑更重要的地方。",
"游戏会对树叶、栅栏和贴花做阿尔法测试,因为存活的片段是不透明的:它们写入一致的深度缓冲区,按深度解决可见性,并且可以随不透明场景一起通过延迟渲染器的几何阶段。",
"抖动淡化借用同样的普查,用于出现、消失或改变细节层级的物体。",
"玻璃顶棚甚至可以公开地穿着这个图案,只要它的各层使用去相关的掩模,让一个表面的孔洞不会简单地重复另一个表面的孔洞。",
"屏门不是精确的答案,也不是平滑的答案。",
"它是能装进一条丢弃指令的答案。",
"接下来,加法混合:那种不需要任何孔洞的光。"],
]

PA = [
["ਕ੍ਰਮ-ਸੁਤੰਤਰ ਪਾਰਦਰਸ਼ਤਾ ਸਹੀ ਜਵਾਬ ਪਾਸਾਂ, ਸੂਚੀਆਂ ਜਾਂ ਭਾਰ ਵਾਲੀਆਂ ਜੋੜਾਂ ਨਾਲ ਖਰੀਦ ਸਕਦੀ ਹੈ।",
"ਸਕ੍ਰੀਨ-ਡੋਰ ਪਾਰਦਰਸ਼ਤਾ ਪੁਰਾਣਾ ਸੌਦਾ ਕਰਦੀ ਹੈ: ਸਤ੍ਹਾ ਨੂੰ ਬਿਲਕੁਲ ਵੀ ਨਾ ਮਿਲਾਓ।",
"ਹਰ ਪਿਕਸਲ ਨੂੰ ਦੁਹਰਾਉਂਦੇ ਪੈਟਰਨ ਤੋਂ ਇੱਕ ਥ੍ਰੈਸ਼ਹੋਲਡ ਦਿਓ।",
"ਜੇ ਸਤ੍ਹਾ ਦਾ ਅਲਫ਼ਾ ਉਸ ਪਿਕਸਲ ਦੇ ਥ੍ਰੈਸ਼ਹੋਲਡ ਤੋਂ ਉੱਪਰ ਹੈ, ਤਾਂ ਟੁਕੜੇ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਪਾਰਦਰਸ਼ੀ ਵਜੋਂ ਬਣਾਓ; ਜੇ ਨਹੀਂ, ਤਾਂ ਉਸਨੂੰ ਸੁੱਟ ਦਿਓ।",
"ਸਾਰੇ ਪੈਟਰਨ ਵਿੱਚ, ਬਚਣ ਵਾਲਾ ਹਿੱਸਾ ਅਲਫ਼ਾ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ: ਅਲਫ਼ਾ ਇੱਕ ਚੌਥਾਈ ਲਈ ਪਿਕਸਲਾਂ ਦਾ ਇੱਕ ਚੌਥਾਈ, ਅੱਧੇ ਲਈ ਅੱਧਾ, ਤਿੰਨ ਚੌਥਾਈ ਲਈ ਤਿੰਨ ਚੌਥਾਈ।",
"ਰੱਖੇ ਗਏ ਟੁਕੜੇ ਆਮ ਅਪਾਰਦਰਸ਼ੀ ਜਿਓਮੈਟਰੀ ਵਾਂਗ ਡੂੰਘਾਈ ਲਿਖਦੇ ਹਨ।",
"ਇਸ ਲਈ ਓਵਰਲੈਪ ਕਰਦੀਆਂ ਸਤ੍ਹਾਵਾਂ ਗਲਤ ਕ੍ਰਮ ਵਿੱਚ ਆ ਸਕਦੀਆਂ ਹਨ ਅਤੇ ਫਿਰ ਵੀ ਡੂੰਘਾਈ ਨਾਲ ਹੱਲ ਹੋ ਸਕਦੀਆਂ ਹਨ: ਸਭ ਤੋਂ ਨੇੜੇ ਰੱਖਿਆ ਟੁਕੜਾ ਜਿੱਤਦਾ ਹੈ, ਜਦੋਂ ਕਿ ਦੂਰ ਵਾਲੀ ਸਤ੍ਹਾ ਸਿਰਫ਼ ਛੇਕਾਂ ਵਿੱਚੋਂ ਦਿਸਦੀ ਹੈ।",
"ਕੋਈ ਛਾਂਟੀ ਪਾਸ ਨਹੀਂ ਅਤੇ ਕੋਈ ਮਿਸ਼ਰਣ ਸਮੀਕਰਨ ਨਹੀਂ।",
"ਪਾਰਦਰਸ਼ਤਾ ਕਿਸੇ ਵੀ ਪਿਕਸਲ ਵਿੱਚ ਨਹੀਂ ਹੈ।",
"ਇਹ ਪਿਕਸਲਾਂ ਦੀ ਗਿਣਤੀ ਵਿੱਚ ਹੈ।"],
["ਇਹ ਚਾਲ ਪੁਰਾਣੀ ਹੈ।",
"ਉਨੀ ਸੌ ਪਚਾਸੀ ਤੱਕ, ਸਕ੍ਰੀਨ-ਡੋਰ ਪਾਰਦਰਸ਼ਤਾ ਇੱਕ ਪਾਰਦਰਸ਼ੀ ਸਤ੍ਹਾ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਚਾਲੂ ਜਾਂ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬੰਦ ਪਿਕਸਲਾਂ ਨਾਲ ਬਦਲ ਰਹੀ ਸੀ।",
"OpenGL ਦੇ ਬਹੁਭੁਜ ਸਟਿੱਪਲ ਨੇ ਇਸਨੂੰ ਇੱਕ ਸਕ੍ਰੀਨ-ਸਪੇਸ ਮਾਸਕ ਵਿੱਚ ਬਦਲ ਦਿੱਤਾ: ਇੱਕ ਬੱਤੀ ਗੁਣਾ ਬੱਤੀ ਪੈਟਰਨ ਨੇ ਫੈਸਲਾ ਕੀਤਾ ਕਿ ਕਿਹੜੇ ਟੁਕੜੇ ਬਚਣਗੇ।",
"ਇੱਕ ਸ਼ੇਡਰ ਇਹੀ ਟੈਸਟ ਬੇਅਰ ਮੈਟਰਿਕਸ ਨਾਲ ਜਾਂ ਹੈਸ਼ ਨਾਲ ਚਲਾ ਸਕਦਾ ਹੈ।",
"Wyman ਅਤੇ McGuire ਦੀ ਹੈਸ਼ਡ ਅਲਫ਼ਾ ਟੈਸਟਿੰਗ ਥ੍ਰੈਸ਼ਹੋਲਡ ਨੂੰ ਪ੍ਰਕਿਰਿਆਤਮਕ ਅਤੇ ਸਥਿਰ ਬਣਾਉਂਦੀ ਹੈ, ਤਾਂ ਜੋ ਪੈਟਰਨ ਗਤੀ ਵਿੱਚ ਉਬਲਣ ਦੀ ਬਜਾਏ ਸਤ੍ਹਾ ਨਾਲ ਚਿਪਕ ਸਕੇ।",
"ਸਟੋਕੈਸਟਿਕ ਪਾਰਦਰਸ਼ਤਾ ਇਸ ਵਿਚਾਰ ਨੂੰ ਪਿਕਸਲ ਤੋਂ ਹੇਠਾਂ ਲੈ ਜਾਂਦੀ ਹੈ: ਬੇਤਰਤੀਬ ਨਮੂਨਾ ਮਾਸਕ ਹਰ ਟੁਕੜੇ ਨੂੰ ਅਲਫ਼ਾ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਪਿਕਸਲ ਦੇ ਨਮੂਨਿਆਂ ਦਾ ਹਿੱਸਾ ਢੱਕਣ ਦਿੰਦੇ ਹਨ, ਔਸਤਨ ਸਹੀ, ਇੱਕ ਪਾਸ ਵਿੱਚ, ਬਿਨਾਂ ਛਾਂਟੀ ਦੇ।",
"ਪੁਰਾਣਾ ਦਰਵਾਜ਼ਾ ਨਵੇਂ ਕਬਜ਼ੇ ਹਾਸਲ ਕਰਦਾ ਰਹਿੰਦਾ ਹੈ।"],
["ਬਿੱਲ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ।",
"ਇੱਕ ਇਕੱਲਾ ਪਿਕਸਲ ਜਾਂ ਸਤ੍ਹਾ ਹੈ ਜਾਂ ਨਹੀਂ, ਇਸ ਲਈ ਪੈਟਰਨ ਖੁਦ ਟੈਕਸਚਰ ਬਣ ਜਾਂਦਾ ਹੈ: ਜਿੱਥੇ ਇੱਕ ਨਿਰਵਿਘਨ ਗਰੇਡੀਐਂਟ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਉੱਥੇ ਬਿੰਦੀਆਂ, ਜਾਲੀਆਂ ਅਤੇ ਸਖ਼ਤ ਛੇਕ।",
"ਇੱਕ ਛੋਟਾ ਪੈਟਰਨ ਅਲਫ਼ਾ ਨੂੰ ਵੀ ਰਾਸ਼ਨ ਕਰਦਾ ਹੈ।",
"ਇੱਕ ਅੱਠ ਗੁਣਾ ਅੱਠ ਬੇਅਰ ਪੈਟਰਨ ਵਿੱਚ ਚੌਂਹਠ ਥ੍ਰੈਸ਼ਹੋਲਡ ਹੁੰਦੇ ਹਨ, ਇਸ ਲਈ ਕਵਰੇਜ ਮੋਟੇ ਕਦਮਾਂ ਵਿੱਚ ਵਧਦੀ ਹੈ, ਅਤੇ ਇੱਕ ਬਾਰੀਕ ਅਲਫ਼ਾ ਵੇਰਵਾ ਗਾਇਬ ਹੋ ਸਕਦਾ ਹੈ ਜਦੋਂ ਉਸਦਾ ਫਿਲਟਰ ਕੀਤਾ ਅਲਫ਼ਾ ਸਥਾਨਕ ਥ੍ਰੈਸ਼ਹੋਲਡ ਤੋਂ ਹੇਠਾਂ ਡਿੱਗ ਜਾਂਦਾ ਹੈ।",
"ਹਰ ਫਰੇਮ ਵਿੱਚ ਮਾਸਕ ਨੂੰ ਬੇਤਰਤੀਬ ਕਰੋ ਤਾਂ ਸਤ੍ਹਾ ਟਿਮਟਿਮਾਉਂਦੀ ਹੈ; ਉਸਨੂੰ ਸਕ੍ਰੀਨ ਨਾਲ ਬੰਨ੍ਹੋ ਤਾਂ ਹਿੱਲਦੀ ਜਿਓਮੈਟਰੀ ਉਸ ਵਿੱਚੋਂ ਰੀਂਗਦੀ ਹੈ।",
"ਸਟੋਕੈਸਟਿਕ ਰੂਪਾਂ ਲਈ, ਇਲਾਜ ਇਕੱਠਾ ਕਰਨਾ ਹੈ।",
"ਇੱਕ ਪਿਕਸਲ ਵਿੱਚ ਵਧੇਰੇ ਨਮੂਨੇ, ਜਾਂ ਟੈਂਪੋਰਲ ਐਂਟੀਏਲੀਅਸਿੰਗ ਦੁਆਰਾ ਔਸਤ ਕੀਤੇ ਵਧੇਰੇ ਫਰੇਮ, ਗਿਣਤੀ ਨੂੰ ਮਿਸ਼ਰਤ ਜਵਾਬ ਵੱਲ ਧੱਕਦੇ ਹਨ, ਪਰ ਗਤੀ ਅਤੇ ਨਵੀਆਂ ਖੁੱਲ੍ਹੀਆਂ ਸਤ੍ਹਾਵਾਂ ਨਮੂਨੇ ਖੋਹਦੀਆਂ ਰਹਿੰਦੀਆਂ ਹਨ।",
"ਸਕ੍ਰੀਨ-ਡੋਰ ਨਿਸ਼ਚਿਤਤਾ ਖਰਚ ਕੇ ਕ੍ਰਮ-ਸੁਤੰਤਰਤਾ ਖਰੀਦਦਾ ਹੈ, ਇੱਕ ਸਮੇਂ ਵਿੱਚ ਇੱਕ ਪਿਕਸਲ।"],
["ਇਸੇ ਲਈ ਇਸਦੇ ਵੰਸ਼ਜ ਉੱਥੇ ਰਹਿੰਦੇ ਹਨ ਜਿੱਥੇ ਡੂੰਘਾਈ ਨਿਰਵਿਘਨਤਾ ਤੋਂ ਵੱਧ ਮਾਇਨੇ ਰੱਖਦੀ ਹੈ।",
"ਖੇਡਾਂ ਪੱਤਿਆਂ, ਵਾੜਾਂ ਅਤੇ ਡੀਕਲਾਂ ਦੀ ਅਲਫ਼ਾ ਜਾਂਚ ਕਰਦੀਆਂ ਹਨ ਕਿਉਂਕਿ ਬਚੇ ਹੋਏ ਟੁਕੜੇ ਅਪਾਰਦਰਸ਼ੀ ਹੁੰਦੇ ਹਨ: ਉਹ ਇੱਕ ਇਕਸਾਰ ਡੂੰਘਾਈ ਬਫ਼ਰ ਲਿਖਦੇ ਹਨ, ਡੂੰਘਾਈ ਨਾਲ ਦ੍ਰਿਸ਼ਟੀਗਤਤਾ ਹੱਲ ਕਰਦੇ ਹਨ, ਅਤੇ ਅਪਾਰਦਰਸ਼ੀ ਸੀਨ ਨਾਲ ਇੱਕ ਡੈਫਰਡ ਰੈਂਡਰਰ ਦੇ ਜਿਓਮੈਟਰੀ ਪੜਾਅ ਵਿੱਚੋਂ ਲੰਘ ਸਕਦੇ ਹਨ।",
"ਡਿਥਰਡ ਫੇਡ ਉਸੇ ਗਿਣਤੀ ਨੂੰ ਦਿਖਾਈ ਦੇਣ, ਗਾਇਬ ਹੋਣ ਜਾਂ ਵੇਰਵੇ ਦਾ ਪੱਧਰ ਬਦਲਣ ਵਾਲੀਆਂ ਚੀਜ਼ਾਂ ਲਈ ਉਧਾਰ ਲੈਂਦੇ ਹਨ।",
"ਇੱਕ ਕੱਚ ਦੀ ਛਤਰੀ ਪੈਟਰਨ ਨੂੰ ਖੁੱਲ੍ਹੇਆਮ ਵੀ ਪਹਿਨ ਸਕਦੀ ਹੈ, ਬਸ਼ਰਤੇ ਉਸਦੀਆਂ ਪਰਤਾਂ ਡੀਕੋਰੀਲੇਟਡ ਮਾਸਕ ਵਰਤਣ ਤਾਂ ਜੋ ਇੱਕ ਸਤ੍ਹਾ ਦੇ ਛੇਕ ਦੂਜੀ ਦੇ ਛੇਕਾਂ ਨੂੰ ਸਿਰਫ਼ ਦੁਹਰਾਉਣ ਨਾ।",
"ਸਕ੍ਰੀਨ-ਡੋਰ ਸਹੀ ਜਵਾਬ ਨਹੀਂ ਹੈ, ਅਤੇ ਇਹ ਨਿਰਵਿਘਨ ਜਵਾਬ ਵੀ ਨਹੀਂ ਹੈ।",
"ਇਹ ਉਹ ਜਵਾਬ ਹੈ ਜੋ ਇੱਕ ਸੁੱਟਣ ਵਾਲੀ ਹਦਾਇਤ ਵਿੱਚ ਸਮਾ ਜਾਂਦਾ ਹੈ।",
"ਅੱਗੇ, ਜੋੜ ਮਿਸ਼ਰਣ: ਉਹ ਰੌਸ਼ਨੀ ਜਿਸਨੂੰ ਕਿਸੇ ਛੇਕ ਦੀ ਲੋੜ ਨਹੀਂ।"],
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
        with open(os.path.join(SUBS, f"screen-door-transparency.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "screen-door-transparency.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Keep or Discard",
              2: "From Stipple to Hash",
              3: "The Price Is Noise",
              4: "Where It Lives"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Screen-Door Transparency? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 25, 2026) — native-speaker review recommended before publishing.",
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
