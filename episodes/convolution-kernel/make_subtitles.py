"""Subtitles for the Convolution Kernel episode — What is a Convolution Kernel?

Created Dec 21, 2026, with the episode (Ep104 of the 108-episode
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

Outputs: subtitles/convolution-kernel.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/convolution-kernel.en.studio.srt (English, pre-shifted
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




FR = [['Cette série a déjà utilisé le mot filtre, pour une autre machine, alors la différence est mise sur la table dès le départ.', "Les épisodes sur le filtrage parlaient d'échantillonnage : un signal existe entre ses échantillons, et un filtre reconstruit les valeurs intermédiaires.", 'Un noyau de convolution ne reconstruit rien.', "L'image est déjà entièrement là.", 'Un noyau est une petite grille de nombres — trois par trois est la taille courante — et il répond à une question plus étroite : que doit devenir ce pixel, étant donné les pixels autour de lui ?', 'Placez la grille sur un pixel, multipliez chaque voisin par son poids, et additionnez le tout.', 'Cette somme unique est le nouveau pixel.', "Puis la grille glisse d'un pixel et recommence — des millions de fois, une fois pour chaque pixel.", 'Même grille, mêmes poids, partout.', "C'est toute la machine : une somme pondérée d'un voisinage, répétée.", "La grille s'appelle aussi matrice de convolution, ou masque.", 'Et en choisissant les poids, vous choisissez ce que fait la machine — là où vit le reste de cette section.'], ['Regardez de plus près un arrêt du glissement.', "Le noyau a un centre, appelé son origine, qui se place sur le pixel en train d'être remplacé.", "Chaque poids de la grille repose maintenant sur un pixel d'entrée : le poids central sur le pixel lui-même, les poids des coins sur les voisins diagonaux.", "Multipliez chaque paire, additionnez les neuf produits, et la somme — qui peut être n'importe quel nombre, y compris un nombre négatif — devient la sortie.", 'Puis tout recommence au pixel suivant.', "Une note d'honnêteté, parce que le nom promet plus que ce que les outils livrent : en mathématiques strictes, la convolution retourne la grille avant la multiplication et l'addition.", "La plupart des logiciels d'image sautent discrètement le retournement, et calculent ce que les mathématiciens appellent une corrélation.", "Pour les grilles symétriques de cette section, les deux coïncident exactement ; là où ce n'est pas le cas — les détecteurs de contours, dans trois épisodes — la différence est un signe, pas une substance.", "L'arithmétique s'exécute une fois par canal de couleur : le rouge, le vert et le bleu font chacun leur propre passage, et les trois sommes se recombinent dans le pixel de sortie."], ['La façon la plus rapide de sentir la machine est de regarder quatre grilles travailler.', "Premièrement, l'identité : un seul un au centre, des zéros partout ailleurs.", 'Deuxièmement, le flou boîte : des uns dans les neuf cellules — la moyenne simple du voisinage, le flou le plus grossier qui soit.', "Troisièmement, l'accentuation : un cinq au centre, des moins un sur les quatre voisins directs, des zéros dans les coins.", "Le centre est amplifié, les voisins soustraits — alors les contours, là où un pixel n'est pas d'accord avec ses voisins, sont exagérés.", 'Quatrièmement, un noyau de contours : un quatre au centre, des moins un sur les voisins autour.', "Sur un terrain plat, la somme s'annule à zéro et la sortie est noire ; là où la luminosité change, le pixel s'allume.", 'Quatre grilles, quatre comportements — et la même table contient aussi le flou gaussien et le masque flou, assez importants pour avoir leurs propres épisodes.'], ["Deux règles d'entretien décident si un noyau se comporte bien.", 'La première est la somme des poids.', 'Divisez chaque poids par cette somme — une étape appelée normalisation — et le noyau préserve la luminosité moyenne : les neuf uns du flou boîte deviennent des neuvièmes.', 'La deuxième règle est le bord.', "Quand la grille se place sur un pixel de bord, certaines de ses cellules dépassent de l'image, au-dessus de pixels qui n'existent pas.", "Les logiciels répondent de quelques façons : étirer les pixels du bord vers l'extérieur, refléter l'image à son bord, boucler de l'autre côté, ou rogner la sortie à la région que la grille peut couvrir entièrement.", "Le dernier fait d'entretien est le coût.", 'Une grille de largeur M et de hauteur N coûte M fois N multiplications par pixel, et les grandes grilles deviennent vite coûteuses — à moins que la grille se sépare en deux passages unidimensionnels, ce qui coûte M plus N à la place.', "Un noyau qui se sépare ainsi s'appelle séparable.", "Le noyau le plus utile de tous est séparable — et c'est le prochain."]]


ES = [['Esta serie ya usó la palabra filtro, para una máquina distinta, así que la diferencia va sobre la mesa primero.', 'Los episodios de filtrado trataban del muestreo: una señal existe entre sus muestras, y un filtro reconstruye los valores intermedios.', 'Un núcleo de convolución no reconstruye nada.', 'La imagen ya está completa.', 'Un núcleo es una pequeña cuadrícula de números — tres por tres es el tamaño común — y responde una pregunta más estrecha: ¿qué debe ser este píxel, dados los píxeles que lo rodean?', 'Estaciona la cuadrícula sobre un píxel, multiplica cada vecino por su peso y súmalo todo.', 'Esa única suma es el píxel nuevo.', 'Luego la cuadrícula se desliza un píxel y lo hace otra vez — millones de veces, una por cada píxel.', 'La misma cuadrícula, los mismos pesos, en todas partes.', 'Esa es toda la máquina: una suma ponderada de un vecindario, repetida.', 'La cuadrícula también se llama matriz de convolución, o máscara.', 'Y al elegir los pesos, eliges lo que hace la máquina — donde vive el resto de esta sección.'], ['Mira más de cerca una parada del deslizamiento.', 'El núcleo tiene un centro, llamado su origen, que se estaciona sobre el píxel que se está reemplazando.', 'Cada peso de la cuadrícula queda ahora sobre un píxel de entrada: el peso central sobre el píxel mismo, los pesos de las esquinas sobre los vecinos diagonales.', 'Multiplica cada par, suma los nueve productos, y la suma — que puede ser cualquier número, incluido uno negativo — se convierte en la salida.', 'Luego todo se repite en el píxel siguiente.', 'Una nota de honestidad, porque el nombre promete más de lo que las herramientas entregan: en matemática estricta, la convolución voltea la cuadrícula antes de multiplicar y sumar.', 'La mayoría del software de imagen se salta el volteo en silencio, y calcula lo que los matemáticos llaman una correlación.', 'Para las cuadrículas simétricas de esta sección, ambas coinciden exactamente; donde no — los detectores de bordes, dentro de tres episodios — la diferencia es un signo, no una sustancia.', 'La aritmética se ejecuta una vez por canal de color: el rojo, el verde y el azul hacen cada uno su propio paso, y las tres sumas se recombinan en el píxel de salida.'], ['La manera más rápida de sentir la máquina es ver trabajar cuatro cuadrículas.', 'Primera, la identidad: un solo uno en el centro, ceros en todas las demás partes.', 'Segunda, el desenfoque de caja: unos en las nueve celdas — el promedio simple del vecindario, el desenfoque más burdo que existe.', 'Tercera, el enfoque: un cinco en el centro, menos unos en los cuatro vecinos directos, ceros en las esquinas.', 'El centro se amplifica, los vecinos se restan — así los bordes, donde un píxel no está de acuerdo con sus vecinos, se exageran.', 'Cuarta, un núcleo de bordes: un cuatro en el centro, menos unos en los vecinos que lo rodean.', 'En terreno plano la suma se cancela a cero y la salida es negra; donde cambia el brillo, el píxel se enciende.', 'Cuatro cuadrículas, cuatro comportamientos — y la misma tabla también contiene el desenfoque gaussiano y la máscara de enfoque, lo bastante importantes para tener sus propios episodios.'], ['Dos reglas de mantenimiento deciden si un núcleo se comporta.', 'La primera es la suma de los pesos.', 'Divide cada peso por esa suma — un paso llamado normalización — y el núcleo preserva el brillo promedio: los nueve unos del desenfoque de caja se vuelven novenos.', 'La segunda regla es el borde.', 'Cuando la cuadrícula se estaciona en un píxel del borde, algunas de sus celdas quedan fuera de la imagen, sobre píxeles que no existen.', 'El software responde de unas pocas maneras: estirar los píxeles del borde hacia afuera, reflejar la imagen en su borde, envolver al lado opuesto, o recortar la salida a la región que la cuadrícula puede cubrir por completo.', 'El último hecho de mantenimiento es el costo.', 'Una cuadrícula de ancho M y alto N cuesta M por N multiplicaciones por píxel, y las cuadrículas grandes se vuelven caras rápido — a menos que la cuadrícula se divida en dos pasadas unidimensionales, lo que cuesta M más N en su lugar.', 'Un núcleo que se divide así se llama separable.', 'El núcleo más útil de todos es separable — y es el siguiente.']]


IT = [['Questa serie ha già usato la parola filtro, per una macchina diversa, quindi la differenza va messa sul tavolo per prima.', 'Gli episodi sul filtraggio riguardavano il campionamento: un segnale esiste tra i suoi campioni, e un filtro ricostruisce i valori intermedi.', 'Un kernel di convoluzione non ricostruisce nulla.', "L'immagine è già tutta lì.", 'Un kernel è una piccola griglia di numeri — tre per tre è la dimensione comune — e risponde a una domanda più ristretta: cosa deve diventare questo pixel, dati i pixel intorno a lui?', 'Parcheggia la griglia su un pixel, moltiplica ogni vicino per il suo peso, e somma tutto.', 'Quella singola somma è il nuovo pixel.', 'Poi la griglia scorre di un pixel e lo fa di nuovo — milioni di volte, una per ogni pixel.', 'Stessa griglia, stessi pesi, ovunque.', 'È tutta la macchina: una somma pesata di un intorno, ripetuta.', 'La griglia è chiamata anche matrice di convoluzione, o maschera.', 'E scegliendo i pesi, scegli cosa fa la macchina — dove vive il resto di questa sezione.'], ['Guarda più da vicino una fermata dello scorrimento.', 'Il kernel ha un centro, chiamato la sua origine, che si parcheggia sul pixel in sostituzione.', 'Ogni peso della griglia ora sta sopra un pixel di ingresso: il peso centrale sul pixel stesso, i pesi degli angoli sui vicini diagonali.', "Moltiplica ogni coppia, somma i nove prodotti, e la somma — che può essere qualsiasi numero, anche negativo — diventa l'uscita.", 'Poi tutto si ripete al pixel successivo.', 'Una nota di onestà, perché il nome promette più di quanto gli strumenti mantengano: nella matematica rigorosa, la convoluzione capovolge la griglia prima di moltiplicare e sommare.', 'La maggior parte dei software di immagini salta il capovolgimento in silenzio, e calcola ciò che i matematici chiamano correlazione.', 'Per le griglie simmetriche di questa sezione le due coincidono esattamente; dove non coincidono — i rilevatori di bordi, tra tre episodi — la differenza è un segno, non una sostanza.', "L'aritmetica gira una volta per canale di colore: rosso, verde e blu fanno ciascuno il proprio passaggio, e le tre somme si ricombinano nel pixel di uscita."], ['Il modo più rapido per sentire la macchina è guardare quattro griglie al lavoro.', "Prima, l'identità: un solo uno al centro, zeri ovunque altrove.", "Seconda, la sfocatura box: uni in tutte e nove le celle — la media semplice dell'intorno, la sfocatura più grezza che esista.", 'Terza, la nitidezza: un cinque al centro, meno uno sui quattro vicini diretti, zeri agli angoli.', "Il centro viene amplificato, i vicini sottratti — così i bordi, dove un pixel non è d'accordo con i suoi vicini, vengono esagerati.", 'Quarta, un kernel di bordi: un quattro al centro, meno uno sui vicini intorno.', "Su terreno piatto la somma si cancella a zero e l'uscita è nera; dove la luminosità cambia, il pixel si accende.", 'Quattro griglie, quattro comportamenti — e la stessa tabella contiene anche la sfocatura gaussiana e la maschera di contrasto, abbastanza importanti da avere episodi propri.'], ['Due regole di manutenzione decidono se un kernel si comporta bene.', 'La prima è la somma dei pesi.', 'Dividi ogni peso per quella somma — un passo chiamato normalizzazione — e il kernel preserva la luminosità media: i nove uni della sfocatura box diventano noni.', 'La seconda regola è il bordo.', "Quando la griglia si parcheggia su un pixel di bordo, alcune delle sue celle sporgono fuori dall'immagine, sopra pixel che non esistono.", "Il software risponde in pochi modi: allungare i pixel del bordo verso l'esterno, specchiare l'immagine al suo bordo, avvolgere al lato opposto, o ritagliare l'uscita alla regione che la griglia può coprire per intero.", "L'ultimo fatto di manutenzione è il costo.", 'Una griglia di larghezza M e altezza N costa M per N moltiplicazioni per pixel, e le griglie grandi diventano costose in fretta — a meno che la griglia si divida in due passaggi unidimensionali, che costa M più N invece.', 'Un kernel che si divide così si chiama separabile.', 'Il kernel più utile di tutti è separabile — ed è il prossimo.']]


PT_BR = [['Esta série já usou a palavra filtro, para uma máquina diferente, então a diferença vai para a mesa primeiro.', 'Os episódios de filtragem eram sobre amostragem: um sinal existe entre suas amostras, e um filtro reconstrói os valores intermediários.', 'Um kernel de convolução não reconstrói nada.', 'A imagem já está toda lá.', 'Um kernel é uma pequena grade de números — três por três é o tamanho comum — e responde a uma pergunta mais estreita: o que este pixel deve se tornar, dados os pixels ao redor dele?', 'Estacione a grade sobre um pixel, multiplique cada vizinho pelo seu peso, e some tudo.', 'Essa única soma é o novo pixel.', 'Então a grade desliza um pixel e faz tudo de novo — milhões de vezes, uma para cada pixel.', 'A mesma grade, os mesmos pesos, em todo lugar.', 'Essa é a máquina inteira: uma soma ponderada de uma vizinhança, repetida.', 'A grade também é chamada de matriz de convolução, ou máscara.', 'E ao escolher os pesos, você escolhe o que a máquina faz — onde vive o resto desta seção.'], ['Olhe mais de perto uma parada do deslize.', 'O kernel tem um centro, chamado de sua origem, que estaciona sobre o pixel sendo substituído.', 'Cada peso da grade agora fica sobre um pixel de entrada: o peso central sobre o próprio pixel, os pesos dos cantos sobre os vizinhos diagonais.', 'Multiplique cada par, some os nove produtos, e a soma — que pode ser qualquer número, inclusive um negativo — se torna a saída.', 'Então tudo se repete no próximo pixel.', 'Uma nota de honestidade, porque o nome promete mais do que as ferramentas entregam: na matemática estrita, a convolução vira a grade antes de multiplicar e somar.', 'A maioria dos softwares de imagem pula a virada em silêncio, e calcula o que os matemáticos chamam de correlação.', 'Para as grades simétricas desta seção, os dois coincidem exatamente; onde não coincidem — os detectores de borda, daqui a três episódios — a diferença é um sinal, não uma substância.', 'A aritmética roda uma vez por canal de cor: vermelho, verde e azul fazem cada um sua própria passagem, e as três somas se recombinam no pixel de saída.'], ['A maneira mais rápida de sentir a máquina é ver quatro grades trabalhando.', 'Primeira, a identidade: um único um no centro, zeros em todo o resto.', 'Segunda, o desfoque de caixa: uns em todas as nove células — a média simples da vizinhança, o desfoque mais grosseiro que existe.', 'Terceira, a nitidez: um cinco no centro, menos uns nos quatro vizinhos diretos, zeros nos cantos.', 'O centro é amplificado, os vizinhos subtraídos — então as bordas, onde um pixel discorda de seus vizinhos, são exageradas.', 'Quarta, um kernel de borda: um quatro no centro, menos uns nos vizinhos ao redor.', 'Em terreno plano a soma cancela para zero e a saída é preta; onde o brilho muda, o pixel acende.', 'Quatro grades, quatro comportamentos — e a mesma tabela também guarda o desfoque gaussiano e a máscara de nitidez, importantes o bastante para terem seus próprios episódios.'], ['Duas regras de manutenção decidem se um kernel se comporta.', 'A primeira é a soma dos pesos.', 'Divida cada peso por essa soma — um passo chamado normalização — e o kernel preserva o brilho médio: os nove uns do desfoque de caixa viram nonos.', 'A segunda regra é a borda.', 'Quando a grade estaciona em um pixel da borda, algumas de suas células ficam penduradas para fora da imagem, sobre pixels que não existem.', 'O software responde de algumas maneiras: esticar os pixels da borda para fora, espelhar a imagem em sua borda, envolver para o lado oposto, ou recortar a saída para a região que a grade pode cobrir por completo.', 'O último fato de manutenção é o custo.', 'Uma grade de largura M e altura N custa M vezes N multiplicações por pixel, e grades grandes ficam caras rápido — a menos que a grade se divida em duas passagens unidimensionais, o que custa M mais N em vez disso.', 'Um kernel que se divide assim é chamado de separável.', 'O kernel mais útil de todos é separável — e ele é o próximo.']]


PT_PT = [['Esta série já usou a palavra filtro, para uma máquina diferente, por isso a diferença vai para a mesa primeiro.', 'Os episódios de filtragem eram sobre amostragem: um sinal existe entre as suas amostras, e um filtro reconstrói os valores intermédios.', 'Um kernel de convolução não reconstrói nada.', 'A imagem já está toda lá.', 'Um kernel é uma pequena grelha de números — três por três é o tamanho comum — e responde a uma pergunta mais estreita: o que deve este pixel tornar-se, dados os pixels à volta dele?', 'Coloque a grelha sobre um pixel, multiplique cada vizinho pelo seu peso, e some tudo.', 'Essa única soma é o novo pixel.', 'Então a grelha desliza um pixel e faz tudo outra vez — milhões de vezes, uma para cada pixel.', 'A mesma grelha, os mesmos pesos, em todo o lado.', 'Essa é a máquina inteira: uma soma ponderada de uma vizinhança, repetida.', 'A grelha também é chamada matriz de convolução, ou máscara.', 'E ao escolher os pesos, escolhe o que a máquina faz — onde vive o resto desta secção.'], ['Olhe mais de perto uma paragem do deslize.', 'O kernel tem um centro, chamado a sua origem, que pousa sobre o pixel a ser substituído.', 'Cada peso da grelha fica agora sobre um pixel de entrada: o peso central sobre o próprio pixel, os pesos dos cantos sobre os vizinhos diagonais.', 'Multiplique cada par, some os nove produtos, e a soma — que pode ser qualquer número, incluindo um negativo — torna-se a saída.', 'Então tudo se repete no pixel seguinte.', 'Uma nota de honestidade, porque o nome promete mais do que as ferramentas entregam: na matemática estrita, a convolução vira a grelha antes de multiplicar e somar.', 'A maioria do software de imagem salta a viragem em silêncio, e calcula o que os matemáticos chamam correlação.', 'Para as grelhas simétricas desta secção, os dois coincidem exactamente; onde não coincidem — os detectores de aresta, daqui a três episódios — a diferença é um sinal, não uma substância.', 'A aritmética corre uma vez por canal de cor: o vermelho, o verde e o azul fazem cada um a sua própria passagem, e as três somas recombinam-se no pixel de saída.'], ['A maneira mais rápida de sentir a máquina é ver quatro grelhas a trabalhar.', 'Primeira, a identidade: um único um no centro, zeros em todo o resto.', 'Segunda, a desfocagem de caixa: uns em todas as nove células — a média simples da vizinhança, a desfocagem mais grosseira que existe.', 'Terceira, a nitidez: um cinco no centro, menos uns nos quatro vizinhos directos, zeros nos cantos.', 'O centro é amplificado, os vizinhos subtraídos — por isso as arestas, onde um pixel discorda dos seus vizinhos, são exageradas.', 'Quarta, um kernel de aresta: um quatro no centro, menos uns nos vizinhos à volta.', 'Em terreno plano a soma cancela para zero e a saída é preta; onde o brilho muda, o pixel acende.', 'Quatro grelhas, quatro comportamentos — e a mesma tabela também guarda a desfocagem gaussiana e a máscara de nitidez, importantes o bastante para terem os seus próprios episódios.'], ['Duas regras de manutenção decidem se um kernel se comporta.', 'A primeira é a soma dos pesos.', 'Divida cada peso por essa soma — um passo chamado normalização — e o kernel preserva o brilho médio: os nove uns da desfocagem de caixa tornam-se nonos.', 'A segunda regra é a borda.', 'Quando a grelha pousa num pixel da borda, algumas das suas células ficam penduradas para fora da imagem, sobre pixels que não existem.', 'O software responde de algumas maneiras: esticar os pixels da borda para fora, espelhar a imagem na sua borda, envolver para o lado oposto, ou recortar a saída para a região que a grelha pode cobrir por completo.', 'O último facto de manutenção é o custo.', 'Uma grelha de largura M e altura N custa M vezes N multiplicações por pixel, e grelhas grandes ficam caras depressa — a menos que a grelha se divida em duas passagens unidimensionais, o que custa M mais N em vez disso.', 'Um kernel que se divide assim é chamado separável.', 'O kernel mais útil de todos é separável — e ele é o próximo.']]


ZH = [['本系列之前用过“滤波器”这个词，指的是一台不同的机器，所以先把区别摆到桌面上。', '滤波那几集讲的是采样：信号存在于采样点之间，滤波器重建中间的值。', '卷积核不做任何重建。', '图像已经完整地在那里了。', '核是一个小的数字网格——三乘三是常见的尺寸——它回答一个更窄的问题：给定周围的像素，这个像素应该变成什么？', '把网格停在一个像素上，将每个邻居乘以它的权重，然后全部加起来。', '这一个总和就是新像素。', '然后网格滑动一个像素，再做一遍——数百万次，每个像素一次。', '同样的网格，同样的权重，到处都一样。', '这就是整台机器：一个邻域的加权和，重复进行。', '这个网格也被称为卷积矩阵，或者掩模。', '而通过选择权重，你就选择了机器做什么——本节剩下的内容就住在那里。'], ['近距离看一次滑动的停靠。', '核有一个中心，称为它的原点，它停在正在被替换的像素上。', '网格中的每个权重现在都压在一个输入像素上：中心权重压在像素本身上，角上的权重压在对角邻居上。', '将每一对相乘，把九个乘积加起来，总和——可以是任何数字，包括负数——成为输出。', '然后在下一个像素处一切重复。', '一句实话，因为这个名字承诺的比工具交付的更多：在严格的数学中，卷积在乘加之前会翻转网格。', '大多数图像软件悄悄跳过翻转，计算数学家所称的相关。', '对于本节的对称网格，两者完全一致；在不一致的地方——三集之后的边缘检测器——差别是一个符号，而不是实质。', '运算对每个颜色通道各运行一次：红、绿、蓝各自走一遍，三个总和重新组合成输出像素。'], ['感受这台机器最快的方法，是看四个网格工作。', '第一，恒等核：中心只有一个一，其他地方全是零。', '第二，盒式模糊：九个格子全是一——邻域的简单平均，是最粗糙的模糊。', '第三，锐化：中心是五，四个直接邻居是负一，角上是零。', '中心被放大，邻居被减去——所以边缘，也就是像素与邻居不一致的地方，被夸大了。', '第四，边缘核：中心是四，周围邻居是负一。', '在平坦的地方，总和抵消为零，输出是黑色；亮度变化的地方，像素亮起来。', '四个网格，四种行为——而同一张表里还有高斯模糊和反锐化掩模，重要到值得有它们自己的剧集。'], ['两条维护规则决定一个核是否守规矩。', '第一条是权重的总和。', '将每个权重除以这个总和——这一步称为归一化——核就保持了平均亮度：盒式模糊的九个一变成九分之一。', '第二条规则是边界。', '当网格停在边缘像素上时，它的一些格子悬在图像之外，压在不存在的像素上。', '软件用几种方式回答：把边缘像素向外拉伸，沿图像边缘镜像，绕到对面，或者把输出裁剪到网格能完全覆盖的区域。', '最后一个维护事实是成本。', '宽度为 M、高度为 N 的网格，每个像素的成本是 M 乘以 N 次乘法，大网格很快变得昂贵——除非网格拆成两个一维通道，成本改为 M 加 N。', '能这样拆分的核称为可分离核。', '最有用的核就是可分离的——而它就是下一个。']]


PA = [["ਇਸ ਲੜੀ ਨੇ ਫਿਲਟਰ ਸ਼ਬਦ ਪਹਿਲਾਂ ਵੀ ਵਰਤਿਆ ਹੈ, ਇੱਕ ਵੱਖਰੀ ਮਸ਼ੀਨ ਲਈ, ਇਸ ਲਈ ਫਰਕ ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਮੇਜ਼ 'ਤੇ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ।", 'ਫਿਲਟਰਿੰਗ ਵਾਲੇ ਐਪੀਸੋਡ ਸੈਂਪਲਿੰਗ ਬਾਰੇ ਸਨ: ਇੱਕ ਸਿਗਨਲ ਆਪਣੇ ਸੈਂਪਲਾਂ ਦੇ ਵਿਚਕਾਰ ਮੌਜੂਦ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਫਿਲਟਰ ਵਿਚਕਾਰਲੀਆਂ ਕੀਮਤਾਂ ਨੂੰ ਦੁਬਾਰਾ ਬਣਾਉਂਦਾ ਹੈ।', 'ਇੱਕ ਕਨਵੋਲਿਊਸ਼ਨ ਕਰਨਲ ਕੁਝ ਵੀ ਦੁਬਾਰਾ ਨਹੀਂ ਬਣਾਉਂਦਾ।', 'ਤਸਵੀਰ ਪਹਿਲਾਂ ਹੀ ਪੂਰੀ ਉੱਥੇ ਹੈ।', 'ਇੱਕ ਕਰਨਲ ਨੰਬਰਾਂ ਦੀ ਇੱਕ ਛੋਟੀ ਜਿਹੀ ਗਰਿੱਡ ਹੈ — ਤਿੰਨ ਗੁਣਾ ਤਿੰਨ ਆਮ ਆਕਾਰ ਹੈ — ਅਤੇ ਇਹ ਇੱਕ ਸੰਕੁਚਿਤ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: ਆਲੇ-ਦੁਆਲੇ ਦੇ ਪਿਕਸਲਾਂ ਨੂੰ ਦੇਖਦੇ ਹੋਏ, ਇਹ ਪਿਕਸਲ ਕੀ ਬਣਨਾ ਚਾਹੀਦਾ ਹੈ?', 'ਗਰਿੱਡ ਨੂੰ ਇੱਕ ਪਿਕਸਲ ਉੱਤੇ ਰੱਖੋ, ਹਰ ਗੁਆਂਢੀ ਨੂੰ ਉਸਦੇ ਭਾਰ ਨਾਲ ਗੁਣਾ ਕਰੋ, ਅਤੇ ਸਭ ਕੁਝ ਜੋੜ ਦਿਓ।', 'ਉਹ ਇੱਕੋ ਜੋੜ ਨਵਾਂ ਪਿਕਸਲ ਹੈ।', 'ਫਿਰ ਗਰਿੱਡ ਇੱਕ ਪਿਕਸਲ ਖਿਸਕਦੀ ਹੈ ਅਤੇ ਫਿਰ ਉਹੀ ਕਰਦੀ ਹੈ — ਲੱਖਾਂ ਵਾਰ, ਹਰ ਪਿਕਸਲ ਲਈ ਇੱਕ ਵਾਰ।', 'ਉਹੀ ਗਰਿੱਡ, ਉਹੀ ਭਾਰ, ਹਰ ਥਾਂ।', 'ਇਹੀ ਪੂਰੀ ਮਸ਼ੀਨ ਹੈ: ਇੱਕ ਗੁਆਂਢ ਦਾ ਭਾਰ-ਅਧਾਰਿਤ ਜੋੜ, ਦੁਹਰਾਇਆ ਗਿਆ।', 'ਗਰਿੱਡ ਨੂੰ ਕਨਵੋਲਿਊਸ਼ਨ ਮੈਟਰਿਕਸ, ਜਾਂ ਮਾਸਕ ਵੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।', 'ਅਤੇ ਭਾਰ ਚੁਣ ਕੇ, ਤੁਸੀਂ ਚੁਣਦੇ ਹੋ ਕਿ ਮਸ਼ੀਨ ਕੀ ਕਰਦੀ ਹੈ — ਜਿੱਥੇ ਇਸ ਭਾਗ ਦਾ ਬਾਕੀ ਹਿੱਸਾ ਰਹਿੰਦਾ ਹੈ।'], ['ਖਿਸਕਣ ਦੇ ਇੱਕ ਸਟਾਪ ਨੂੰ ਹੋਰ ਨੇੜਿਓਂ ਦੇਖੋ।', 'ਕਰਨਲ ਦਾ ਇੱਕ ਕੇਂਦਰ ਹੁੰਦਾ ਹੈ, ਜਿਸਨੂੰ ਇਸਦਾ ਮੂਲ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਜੋ ਉਸ ਪਿਕਸਲ ਉੱਤੇ ਰੁਕਦਾ ਹੈ ਜਿਸਨੂੰ ਬਦਲਿਆ ਜਾ ਰਿਹਾ ਹੈ।', 'ਗਰਿੱਡ ਦਾ ਹਰ ਭਾਰ ਹੁਣ ਇੱਕ ਇਨਪੁਟ ਪਿਕਸਲ ਉੱਤੇ ਬੈਠਾ ਹੈ: ਕੇਂਦਰ ਵਾਲਾ ਭਾਰ ਪਿਕਸਲ ਉੱਤੇ ਹੀ, ਕੋਨਿਆਂ ਵਾਲੇ ਭਾਰ ਤਿਰਛੇ ਗੁਆਂਢੀਆਂ ਉੱਤੇ।', 'ਹਰ ਜੋੜੇ ਨੂੰ ਗੁਣਾ ਕਰੋ, ਨੌਂ ਗੁਣਨਫਲ ਜੋੜੋ, ਅਤੇ ਜੋੜ — ਜੋ ਕੋਈ ਵੀ ਨੰਬਰ ਹੋ ਸਕਦਾ ਹੈ, ਨਕਾਰਾਤਮਕ ਵੀ — ਆਉਟਪੁੱਟ ਬਣ ਜਾਂਦਾ ਹੈ।', "ਫਿਰ ਸਭ ਕੁਝ ਅਗਲੇ ਪਿਕਸਲ 'ਤੇ ਦੁਹਰਾਇਆ ਜਾਂਦਾ ਹੈ।", 'ਇੱਕ ਇਮਾਨਦਾਰੀ ਵਾਲੀ ਗੱਲ, ਕਿਉਂਕਿ ਨਾਮ ਉਸ ਤੋਂ ਵੱਧ ਵਾਅਦਾ ਕਰਦਾ ਹੈ ਜਿੰਨਾ ਸਾਧਨ ਦਿੰਦੇ ਹਨ: ਸਖ਼ਤ ਗਣਿਤ ਵਿੱਚ, ਕਨਵੋਲਿਊਸ਼ਨ ਗੁਣਾ-ਅਤੇ-ਜੋੜ ਤੋਂ ਪਹਿਲਾਂ ਗਰਿੱਡ ਨੂੰ ਉਲਟਾਉਂਦੀ ਹੈ।', 'ਜ਼ਿਆਦਾਤਰ ਇਮੇਜ ਸਾਫਟਵੇਅਰ ਚੁੱਪਚਾਪ ਉਲਟਾਉਣਾ ਛੱਡ ਦਿੰਦੇ ਹਨ, ਅਤੇ ਉਹ ਗਿਣਦੇ ਹਨ ਜਿਸਨੂੰ ਗਣਿਤ-ਸ਼ਾਸਤਰੀ ਸਹਿ-ਸਬੰਧ ਕਹਿੰਦੇ ਹਨ।', 'ਇਸ ਭਾਗ ਦੀਆਂ ਸਮਰੂਪ ਗਰਿੱਡਾਂ ਲਈ ਦੋਵੇਂ ਬਿਲਕੁਲ ਮੇਲ ਖਾਂਦੇ ਹਨ; ਜਿੱਥੇ ਨਹੀਂ ਖਾਂਦੇ — ਕਿਨਾਰਾ ਖੋਜਣ ਵਾਲੇ, ਇੱਥੋਂ ਤਿੰਨ ਐਪੀਸੋਡ ਬਾਅਦ — ਫਰਕ ਇੱਕ ਚਿੰਨ੍ਹ ਹੈ, ਸਾਰ ਨਹੀਂ।', 'ਅੰਕਗਣਿਤ ਹਰ ਰੰਗ ਚੈਨਲ ਲਈ ਇੱਕ ਵਾਰ ਚੱਲਦਾ ਹੈ: ਲਾਲ, ਹਰਾ ਅਤੇ ਨੀਲਾ ਹਰ ਇੱਕ ਆਪਣਾ ਵੱਖਰਾ ਦੌਰ ਕਰਦੇ ਹਨ, ਅਤੇ ਤਿੰਨੋਂ ਜੋੜ ਆਉਟਪੁੱਟ ਪਿਕਸਲ ਵਿੱਚ ਦੁਬਾਰਾ ਮਿਲ ਜਾਂਦੇ ਹਨ।'], ['ਮਸ਼ੀਨ ਨੂੰ ਮਹਿਸੂਸ ਕਰਨ ਦਾ ਸਭ ਤੋਂ ਤੇਜ਼ ਤਰੀਕਾ ਹੈ ਚਾਰ ਗਰਿੱਡਾਂ ਨੂੰ ਕੰਮ ਕਰਦੇ ਦੇਖਣਾ।', 'ਪਹਿਲੀ, ਪਛਾਣ: ਕੇਂਦਰ ਵਿੱਚ ਇੱਕੋ ਇੱਕ, ਬਾਕੀ ਹਰ ਥਾਂ ਸਿਫ਼ਰ।', 'ਦੂਜੀ, ਬਾਕਸ ਬਲਰ: ਨੌਂ ਸੈੱਲਾਂ ਵਿੱਚ ਇੱਕ — ਗੁਆਂਢ ਦੀ ਸਾਦੀ ਔਸਤ, ਅਤੇ ਸਭ ਤੋਂ ਮੋਟਾ ਬਲਰ।', 'ਤੀਜੀ, ਤਿੱਖਾਪਨ: ਕੇਂਦਰ ਵਿੱਚ ਪੰਜ, ਚਾਰ ਸਿੱਧੇ ਗੁਆਂਢੀਆਂ ਉੱਤੇ ਘਟਾਓ ਇੱਕ, ਕੋਨਿਆਂ ਵਿੱਚ ਸਿਫ਼ਰ।', 'ਕੇਂਦਰ ਵਧਾਇਆ ਜਾਂਦਾ ਹੈ, ਗੁਆਂਢੀ ਘਟਾਏ ਜਾਂਦੇ ਹਨ — ਇਸ ਲਈ ਕਿਨਾਰੇ, ਜਿੱਥੇ ਇੱਕ ਪਿਕਸਲ ਆਪਣੇ ਗੁਆਂਢੀਆਂ ਨਾਲ ਸਹਿਮਤ ਨਹੀਂ ਹੁੰਦਾ, ਵਧਾ-ਚੜ੍ਹਾ ਕੇ ਦਿਖਾਏ ਜਾਂਦੇ ਹਨ।', 'ਚੌਥੀ, ਇੱਕ ਕਿਨਾਰਾ ਕਰਨਲ: ਕੇਂਦਰ ਵਿੱਚ ਚਾਰ, ਆਲੇ-ਦੁਆਲੇ ਦੇ ਗੁਆਂਢੀਆਂ ਉੱਤੇ ਘਟਾਓ ਇੱਕ।', "ਸਮਤਲ ਜ਼ਮੀਨ 'ਤੇ ਜੋੜ ਸਿਫ਼ਰ 'ਤੇ ਰੱਦ ਹੋ ਜਾਂਦਾ ਹੈ ਅਤੇ ਆਉਟਪੁੱਟ ਕਾਲਾ ਹੁੰਦਾ ਹੈ; ਜਿੱਥੇ ਚਮਕ ਬਦਲਦੀ ਹੈ, ਪਿਕਸਲ ਜਗ ਪੈਂਦਾ ਹੈ।", 'ਚਾਰ ਗਰਿੱਡ, ਚਾਰ ਵਿਹਾਰ — ਅਤੇ ਉਸੇ ਮੇਜ਼ ਵਿੱਚ ਗਾਉਸੀ ਬਲਰ ਅਤੇ ਅਨਸ਼ਾਰਪ ਮਾਸਕ ਵੀ ਹਨ, ਜੋ ਆਪਣੇ ਵੱਖਰੇ ਐਪੀਸੋਡਾਂ ਦੇ ਹੱਕਦਾਰ ਹੋਣ ਲਈ ਕਾਫ਼ੀ ਮਹੱਤਵਪੂਰਨ ਹਨ।'], ['ਦੋ ਰੱਖ-ਰਖਾਅ ਨਿਯਮ ਫੈਸਲਾ ਕਰਦੇ ਹਨ ਕਿ ਕਰਨਲ ਠੀਕ ਵਿਹਾਰ ਕਰਦਾ ਹੈ ਜਾਂ ਨਹੀਂ।', 'ਪਹਿਲਾ ਹੈ ਭਾਰਾਂ ਦਾ ਜੋੜ।', 'ਹਰ ਭਾਰ ਨੂੰ ਉਸ ਜੋੜ ਨਾਲ ਵੰਡੋ — ਇੱਕ ਕਦਮ ਜਿਸਨੂੰ ਸਧਾਰਨੀਕਰਨ ਕਿਹਾ ਜਾਂਦਾ ਹੈ — ਅਤੇ ਕਰਨਲ ਔਸਤ ਚਮਕ ਬਚਾਉਂਦਾ ਹੈ: ਬਾਕਸ ਬਲਰ ਦੇ ਨੌਂ ਇੱਕ ਨੌਵੇਂ ਹਿੱਸੇ ਬਣ ਜਾਂਦੇ ਹਨ।', 'ਦੂਜਾ ਨਿਯਮ ਕਿਨਾਰਾ ਹੈ।', "ਜਦੋਂ ਗਰਿੱਡ ਕਿਸੇ ਕਿਨਾਰੇ ਵਾਲੇ ਪਿਕਸਲ 'ਤੇ ਰੁਕਦੀ ਹੈ, ਤਾਂ ਇਸਦੇ ਕੁਝ ਸੈੱਲ ਤਸਵੀਰ ਤੋਂ ਬਾਹਰ ਲਟਕਦੇ ਹਨ, ਉਨ੍ਹਾਂ ਪਿਕਸਲਾਂ ਉੱਤੇ ਜੋ ਮੌਜੂਦ ਹੀ ਨਹੀਂ ਹਨ।", "ਸਾਫਟਵੇਅਰ ਕੁਝ ਤਰੀਕਿਆਂ ਨਾਲ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: ਕਿਨਾਰੇ ਵਾਲੇ ਪਿਕਸਲਾਂ ਨੂੰ ਬਾਹਰ ਵੱਲ ਖਿੱਚੋ, ਤਸਵੀਰ ਨੂੰ ਇਸਦੇ ਕਿਨਾਰੇ 'ਤੇ ਸ਼ੀਸ਼ੇ ਵਾਂਗ ਦਿਖਾਓ, ਉਲਟੇ ਪਾਸੇ ਲਪੇਟੋ, ਜਾਂ ਆਉਟਪੁੱਟ ਨੂੰ ਉਸ ਖੇਤਰ ਤੱਕ ਕੱਟੋ ਜਿਸਨੂੰ ਗਰਿੱਡ ਪੂਰੀ ਤਰ੍ਹਾਂ ਢੱਕ ਸਕਦੀ ਹੈ।", 'ਆਖਰੀ ਰੱਖ-ਰਖਾਅ ਤੱਥ ਲਾਗਤ ਹੈ।', 'ਚੌੜਾਈ M ਅਤੇ ਉਚਾਈ N ਵਾਲੀ ਗਰਿੱਡ ਦੀ ਲਾਗਤ ਹਰ ਪਿਕਸਲ ਲਈ M ਗੁਣਾ N ਹੈ, ਅਤੇ ਵੱਡੀਆਂ ਗਰਿੱਡਾਂ ਤੇਜ਼ੀ ਨਾਲ ਮਹਿੰਗੀਆਂ ਹੋ ਜਾਂਦੀਆਂ ਹਨ — ਜਦੋਂ ਤੱਕ ਗਰਿੱਡ ਦੋ ਇੱਕ-ਅਯਾਮੀ ਦੌਰਾਂ ਵਿੱਚ ਨਾ ਵੰਡੀ ਜਾਵੇ, ਜਿਸਦੀ ਲਾਗਤ ਇਸਦੀ ਥਾਂ M ਜੋੜ N ਹੈ।', 'ਜੋ ਕਰਨਲ ਇਸ ਤਰ੍ਹਾਂ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ ਉਸਨੂੰ ਵੱਖਰਾ ਕਰਨ ਯੋਗ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।', 'ਸਭ ਤੋਂ ਲਾਭਦਾਇਕ ਕਰਨਲ ਵੱਖਰਾ ਕਰਨ ਯੋਗ ਹੈ — ਅਤੇ ਇਹ ਅਗਲਾ ਹੈ।']]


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
        with open(os.path.join(SUBS, f"convolution-kernel.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "convolution-kernel.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Two Machines Called Filter",
              2: "The Slide, Step by Step",
              3: "A Table of Small Grids",
              4: "Keeping the Brightness, Minding the Border"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Convolution Kernel? ({NAMES[lang]})",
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
