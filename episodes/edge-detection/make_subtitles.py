"""Subtitles for the Edge Detection episode — What is Edge Detection?

Created Dec 20, 2026, with the episode (Ep36 of the 101-episode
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

Outputs: subtitles/edge-detection.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/edge-detection.en.studio.srt (English, pre-shifted by the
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




FR = [["Cette section existe à cause d'une question légitime : Sobel est-il un filtre ?", 'Oui — et la réponse est la section en miniature.', "Sobel est un filtre au sens de la convolution : deux grilles de poids, glissées sur l'image, chaque sortie étant une somme pondérée d'un voisinage.", "Ce n'est pas un filtre au sens de l'échantillonnage des épisodes sur le filtrage : ceux-là reconstruisent un signal entre ses échantillons.", 'Sobel ne reconstruit rien.', 'Il mesure.', "Sa sortie n'est pas une meilleure image, mais un rapport : à quelle vitesse la luminosité change-t-elle ici, et dans quelle direction ?", "C'est de ce rapport qu'est faite la détection de contours.", 'Un contour est un endroit où la luminosité change brusquement — et les changements brusques sont rarement des accidents.', "Ils marquent la structure d'une scène : là où un objet se termine et un autre commence, un pli dans une surface, un changement de matériau.", "Trouvez les changements, et vous avez le squelette de l'image."], ["Mesurer le changement, c'est prendre une dérivée : le noyau le plus simple fait trois cellules : moins un, zéro, un — soustraire le voisin de gauche de celui de droite.", 'Un terrain plat donne zéro ; une rampe donne sa pente.', 'Mais une différence brute est un amplificateur de bruit : un seul pixel chaud, et la dérivée crie.', "Les opérateurs pratiques lissent pendant qu'ils dérivent — en moyennant en travers de la direction de mesure, et en différenciant le long d'elle.", 'Les différences centrales utilisent les trois cellules brutes.', "L'opérateur de Prewitt élargit le lissage à trois votes égaux.", "L'opérateur de Sobel donne au vote du milieu un poids double — un, deux, un — la même petite forme de cloche que la plus petite grille de l'épisode sur la gaussienne.", 'Cette pondération rend la réponse de Sobel plus stable, et sa direction plus équilibrée, que ses cousins plus simples.', 'Chaque opérateur fonctionne comme deux convolutions, une par axe : à quelle vitesse la luminosité change-t-elle de gauche à droite, et à quelle vitesse de haut en bas.', 'Deux nombres par pixel — assez pour décrire le changement complètement.'], ["L'opérateur de Sobel vient d'un exposé de mille neuf cent soixante-huit par Irwin Sobel et Gary Feldman, à Stanford — issu d'un article qui n'a jamais été formellement publié.", 'Ce sont deux grilles de trois par trois.', "La première, appelons-la G x, soustrait la colonne de gauche de la colonne de droite, avec la rangée du milieu comptée deux fois et la colonne centrale annulée : elle répond à quelle vitesse la luminosité change horizontalement — les contours verticaux s'allument.", "La seconde, G y, est la même grille tournée sur le côté, répondant pour le changement vertical — les contours horizontaux s'allument.", "Chaque grille se factorise — un lissage un-deux-un dans une direction, fois une différence moins-un-zéro-un dans l'autre — ce qui rend la paire séparable, et peu coûteuse : le truc en deux passes de l'épisode sur les noyaux.", 'La magnitude du gradient — la racine carrée de G x au carré plus G y au carré — est la force du changement, aveugle à la direction.', 'La direction du gradient dit dans quel sens la luminosité monte le plus vite — perpendiculairement au contour lui-même.'], ["Une magnitude à chaque pixel n'est pas encore une carte de contours ; deux décisions restent.", 'La première est un seuil : à quel point un changement doit-il être fort pour compter comme un contour ?', 'Réglez-le bas, et le bruit et la texture affluent comme de faux contours.', 'Réglez-le haut, et les vrais contours se brisent en fragments.', "Puis l'amincissement : un changement fort s'étend sur plusieurs pixels, alors les détecteurs ne gardent que le pic le long de la direction du gradient, réduisant les contours à des courbes d'un seul pixel.", 'Assemblez le pipeline — lissage gaussien, mesure du gradient, amincissement, et un seuil à deux niveaux qui laisse les contours forts se porter garants de leurs continuations faibles — et vous avez le détecteur de Canny, publié en mille neuf cent quatre-vingt-six.', "Une famille rivale travaille à partir de la dérivée seconde : les passages par zéro du laplacien, enroulés autour d'une gaussienne dans l'opérateur de Marr–Hildreth — aujourd'hui surtout d'intérêt historique.", "Chaque noyau jusqu'ici a été fixe — les mêmes poids à chaque pixel.", "Le dernier filtre de cette section calcule ses poids à neuf, à chaque pixel qu'il touche."]]

ES = [['Esta sección existe por una pregunta justa: ¿es Sobel un filtro?', 'Sí, y la respuesta es la sección en miniatura.', 'Sobel es un filtro en el sentido de la convolución: dos rejillas de pesos, deslizadas por la imagen, cada salida una suma ponderada de un vecindario.', 'No es un filtro en el sentido de muestreo de los episodios de filtrado: esos reconstruyen una señal entre sus muestras.', 'Sobel no reconstruye nada.', 'Mide.', 'Su salida no es una imagen mejor, sino un informe: ¿qué tan rápido cambia el brillo aquí, y en qué dirección?', 'De ese informe está hecha la detección de bordes.', 'Un borde es un lugar donde el brillo cambia bruscamente, y los cambios bruscos rara vez son accidentes.', 'Marcan la estructura de una escena: donde un objeto termina y otro empieza, un pliegue en una superficie, un cambio de material.', 'Encuentra los cambios, y tienes el esqueleto de la imagen.'], ['Medir el cambio significa tomar una derivada: el núcleo más simple tiene tres celdas: menos uno, cero, uno: restar el vecino izquierdo del derecho.', 'Un terreno plano da cero; una rampa da su pendiente.', 'Pero una diferencia desnuda es un amplificador de ruido: un píxel caliente, y la derivada grita.', 'Los operadores prácticos suavizan mientras derivan: promediando a través de la dirección de medición, diferenciando a lo largo de ella.', 'Las diferencias centrales usan las tres celdas desnudas.', 'El operador de Prewitt amplía el suavizado a tres votos iguales.', 'El operador de Sobel pondera el voto del medio el doble: uno, dos, uno: la misma pequeña forma de campana de la rejilla más pequeña del episodio gaussiano.', 'Esa ponderación hace que la respuesta de Sobel sea más estable, y su dirección más equilibrada, que la de sus primos más simples.', 'Cada operador funciona como dos convoluciones, una por eje: qué tan rápido cambia el brillo de izquierda a derecha, y qué tan rápido de arriba abajo.', 'Dos números por píxel — bastan para describir el cambio por completo.'], ['El operador de Sobel proviene de una charla de mil novecientos sesenta y ocho de Irwin Sobel y Gary Feldman, en Stanford: de un artículo que nunca se publicó formalmente.', 'Son dos rejillas de tres por tres.', 'La primera, llámala G x, resta la columna izquierda de la columna derecha, con la fila del medio contada dos veces y la columna central anulada: responde qué tan rápido cambia el brillo horizontalmente: se encienden los bordes verticales.', 'La segunda, G y, es la misma rejilla girada de lado, respondiendo por el cambio vertical: se encienden los bordes horizontales.', 'Cada rejilla se factoriza: un suavizado uno-dos-uno en una dirección, por una diferencia menos-uno-cero-uno en la otra, lo que hace que el par sea separable, y barato: el truco de dos pasadas del episodio del núcleo.', 'La magnitud del gradiente: la raíz cuadrada de G x al cuadrado más G y al cuadrado: es la fuerza del cambio, ciega a la dirección.', 'La dirección del gradiente dice hacia dónde sube el brillo más rápido: perpendicular al propio borde.'], ['Una magnitud en cada píxel aún no es un mapa de bordes; quedan dos decisiones.', 'La primera es un umbral: ¿qué tan fuerte debe ser un cambio para contar como borde?', 'Ponlo bajo, y el ruido y la textura inundan como falsos bordes.', 'Ponlo alto, y los bordes reales se rompen en fragmentos.', 'Luego el adelgazamiento: un cambio fuerte abarca varios píxeles, así que los detectores conservan solo el pico a lo largo de la dirección del gradiente, reduciendo los bordes a curvas de un solo píxel.', 'Ensambla el pipeline: suavizado gaussiano, medición del gradiente, adelgazamiento, y un umbral de dos niveles que permite que los bordes fuertes avalen sus continuaciones débiles, y tienes el detector de Canny, publicado en mil novecientos ochenta y seis.', 'Una familia rival trabaja desde la segunda derivada: los cruces por cero del laplaciano, envueltos alrededor de una gaussiana en el operador de Marr–Hildreth: hoy sobre todo de interés histórico.', 'Cada núcleo hasta ahora ha sido fijo: los mismos pesos en cada píxel.', 'El último filtro de esta sección calcula sus pesos de nuevo, en cada píxel que toca.']]

IT = [['Questa sezione esiste per una domanda legittima: Sobel è un filtro?', 'Sì — e la risposta è la sezione in miniatura.', "Sobel è un filtro nel senso della convoluzione: due griglie di pesi, fatte scorrere sull'immagine, ogni uscita una somma ponderata di un intorno.", 'Non è un filtro nel senso del campionamento degli episodi sul filtraggio: quelli ricostruiscono un segnale tra i suoi campioni.', 'Sobel non ricostruisce nulla.', 'Misura.', "La sua uscita non è un'immagine migliore, ma un rapporto: quanto velocemente cambia la luminosità qui, e in quale direzione?", 'È di quel rapporto che è fatta la rilevazione dei bordi.', 'Un bordo è un luogo dove la luminosità cambia bruscamente — e i cambiamenti bruschi sono raramente incidenti.', 'Marcano la struttura di una scena: dove un oggetto finisce e un altro inizia, una piega in una superficie, un cambio di materiale.', "Trova i cambiamenti, e hai lo scheletro dell'immagine."], ['Misurare il cambiamento significa prendere una derivata: il kernel più semplice è lungo tre celle: meno uno, zero, uno — sottrarre il vicino sinistro da quello destro.', 'Un terreno piatto dà zero; una rampa dà la sua pendenza.', 'Ma una differenza nuda è un amplificatore di rumore: un pixel caldo, e la derivata urla.', 'Gli operatori pratici levigano mentre derivano — mediando attraverso la direzione di misura, differenziando lungo di essa.', 'Le differenze centrali usano le tre celle nude.', "L'operatore di Prewitt allarga la levigatura a tre voti uguali.", "L'operatore di Sobel pesa il voto centrale il doppio — uno, due, uno — la stessa piccola forma a campana della griglia più piccola dell'episodio gaussiano.", 'Quella ponderazione rende la risposta di Sobel più stabile, e la sua direzione più equilibrata, dei suoi cugini più semplici.', "Ogni operatore funziona come due convoluzioni, una per asse: quanto velocemente cambia la luminosità da sinistra a destra, e quanto velocemente dall'alto in basso.", 'Due numeri per pixel — bastano per descrivere il cambiamento completamente.'], ["L'operatore di Sobel viene da un intervento del millenovecentosessantotto di Irwin Sobel e Gary Feldman, a Stanford — da un articolo mai pubblicato formalmente.", 'Sono due griglie tre per tre.', 'La prima, chiamala G x, sottrae la colonna sinistra dalla colonna destra, con la riga centrale contata due volte e la colonna centrale azzerata: risponde a quanto velocemente cambia la luminosità orizzontalmente — i bordi verticali si accendono.', 'La seconda, G y, è la stessa griglia girata su un lato, che risponde per il cambiamento verticale — i bordi orizzontali si accendono.', "Ogni griglia si fattorizza — una levigatura uno-due-uno in una direzione, per una differenza meno-uno-zero-uno nell'altra — il che rende la coppia separabile, ed economica: il trucco in due passaggi dell'episodio sul kernel.", 'La magnitudine del gradiente — la radice quadrata di G x al quadrato più G y al quadrato — è la forza del cambiamento, cieca alla direzione.', 'La direzione del gradiente dice in che verso la luminosità sale più velocemente — perpendicolare al bordo stesso.'], ['Una magnitudine a ogni pixel non è ancora una mappa di bordi; restano due decisioni.', 'La prima è una soglia: quanto forte deve essere un cambiamento per contare come bordo?', 'Impostala bassa, e rumore e texture inondano come falsi bordi.', 'Impostala alta, e i bordi reali si rompono in frammenti.', "Poi l'assottigliamento: un cambiamento forte copre diversi pixel, così i rilevatori mantengono solo il picco lungo la direzione del gradiente, riducendo i bordi a curve di un solo pixel.", "Assembla l'intera pipeline — levigatura gaussiana, misura del gradiente, assottigliamento, e una soglia a due livelli che lascia che i bordi forti garantiscano per le loro deboli continuazioni — e hai il rilevatore di Canny, pubblicato nel millenovecentottantasei.", "Una famiglia rivale lavora dalla derivata seconda: gli attraversamenti dello zero del laplaciano, avvolti intorno a una gaussiana nell'operatore di Marr–Hildreth — oggi soprattutto di interesse storico.", 'Ogni kernel finora è stato fisso — gli stessi pesi a ogni pixel.', "L'ultimo filtro di questa sezione calcola i suoi pesi da capo, a ogni pixel che tocca."]]

PT_BR = [['Esta seção existe por causa de uma pergunta justa: Sobel é um filtro?', 'Sim — e a resposta é a seção em miniatura.', 'Sobel é um filtro no sentido da convolução: duas grades de pesos, deslizadas pela imagem, cada saída uma soma ponderada de uma vizinhança.', 'Não é um filtro no sentido de amostragem dos episódios de filtragem: aqueles reconstroem um sinal entre suas amostras.', 'Sobel não reconstrói nada.', 'Ele mede.', 'Sua saída não é uma imagem melhor, mas um relatório: quão rápido o brilho está mudando aqui, e em que direção?', 'É desse relatório que a detecção de bordas é feita.', 'Uma borda é um lugar onde o brilho muda bruscamente — e mudanças bruscas raramente são acidentes.', 'Elas marcam a estrutura de uma cena: onde um objeto termina e outro começa, uma dobra em uma superfície, uma mudança de material.', 'Encontre as mudanças, e você tem o esqueleto da imagem.'], ['Medir a mudança significa tirar uma derivada: o kernel mais simples tem três células: menos um, zero, um — subtrair o vizinho esquerdo do direito.', 'Terreno plano dá zero; uma rampa dá sua inclinação.', 'Mas uma diferença nua é um amplificador de ruído: um pixel quente, e a derivada grita.', 'Operadores práticos suavizam enquanto derivam — tirando a média através da direção de medição, diferenciando ao longo dela.', 'As diferenças centrais usam as três células nuas.', 'O operador de Prewitt amplia a suavização para três votos iguais.', 'O operador de Sobel pesa o voto do meio em dobro — um, dois, um — a mesma pequena forma de sino da menor grade do episódio gaussiano.', 'Essa ponderação torna a resposta de Sobel mais estável, e sua direção mais equilibrada, do que a de seus primos mais simples.', 'Cada operador roda como duas convoluções, uma por eixo: quão rápido o brilho muda da esquerda para a direita, e quão rápido de cima para baixo.', 'Dois números por pixel — bastam para descrever a mudança completamente.'], ['O operador de Sobel vem de uma palestra de mil novecentos e sessenta e oito de Irwin Sobel e Gary Feldman, em Stanford — de um artigo que nunca foi formalmente publicado.', 'São duas grades de três por três.', 'A primeira, chame-a de G x, subtrai a coluna esquerda da coluna direita, com a fileira do meio contada duas vezes e a coluna central zerada: ela responde quão rápido o brilho muda horizontalmente — as bordas verticais acendem.', 'A segunda, G y, é a mesma grade virada de lado, respondendo pela mudança vertical — as bordas horizontais acendem.', 'Cada grade se fatora — uma suavização um-dois-um em uma direção, vezes uma diferença menos-um-zero-um na outra — o que torna o par separável, e barato: o truque de duas passadas do episódio do kernel.', 'A magnitude do gradiente — a raiz quadrada de G x ao quadrado mais G y ao quadrado — é a força da mudança, cega à direção.', 'A direção do gradiente diz para onde o brilho sobe mais rápido — perpendicular à própria borda.'], ['Uma magnitude em cada pixel ainda não é um mapa de bordas; restam duas decisões.', 'A primeira é um limiar: quão forte uma mudança precisa ser para contar como borda?', 'Ajuste-o baixo, e ruído e textura inundam como falsas bordas.', 'Ajuste-o alto, e bordas reais se quebram em fragmentos.', 'Depois o afinamento: uma mudança forte abrange vários pixels, então detectores mantêm apenas o pico ao longo da direção do gradiente, cortando as bordas até curvas de um único pixel.', 'Monte o pipeline — suavização gaussiana, medição do gradiente, afinamento, e um limiar de dois níveis que deixa bordas fortes abonarem suas continuações fracas — e você tem o detector de Canny, publicado em mil novecentos e oitenta e seis.', 'Uma família rival trabalha a partir da segunda derivada: os cruzamentos de zero do laplaciano, envoltos em torno de uma gaussiana no operador de Marr–Hildreth — hoje principalmente de interesse histórico.', 'Cada kernel até agora foi fixo — os mesmos pesos em cada pixel.', 'O último filtro desta seção calcula seus pesos do zero, em cada pixel que toca.']]

PT_PT = [['Esta secção existe por causa de uma pergunta justa: Sobel é um filtro?', 'Sim — e a resposta é a secção em miniatura.', 'Sobel é um filtro no sentido da convolução: duas grelhas de pesos, deslizadas sobre a imagem, cada saída uma soma ponderada de uma vizinhança.', 'Não é um filtro no sentido de amostragem dos episódios de filtragem: esses reconstroem um sinal entre as suas amostras.', 'Sobel não reconstrói nada.', 'Ele mede.', 'A sua saída não é uma imagem melhor, mas um relatório: quão depressa está o brilho a mudar aqui, e em que direção?', 'É desse relatório que é feita a deteção de arestas.', 'Uma aresta é um lugar onde o brilho muda bruscamente — e mudanças bruscas raramente são acidentes.', 'Marcam a estrutura de uma cena: onde um objeto termina e outro começa, uma dobra numa superfície, uma mudança de material.', 'Encontre as mudanças, e tem o esqueleto da imagem.'], ['Medir a mudança significa tirar uma derivada: o núcleo mais simples tem três células: menos um, zero, um — subtrair o vizinho esquerdo do direito.', 'Terreno plano dá zero; uma rampa dá a sua inclinação.', 'Mas uma diferença nua é um amplificador de ruído: um píxel quente, e a derivada grita.', 'Os operadores práticos suavizam enquanto derivam — fazendo a média através da direção de medição, diferenciando ao longo dela.', 'As diferenças centrais usam as três células nuas.', 'O operador de Prewitt alarga a suavização a três votos iguais.', 'O operador de Sobel pesa o voto do meio em dobro — um, dois, um — a mesma pequena forma de sino da grelha mais pequena do episódio gaussiano.', 'Essa ponderação torna a resposta de Sobel mais estável, e a sua direção mais equilibrada, do que a dos seus primos mais simples.', 'Cada operador corre como duas convoluções, uma por eixo: quão depressa muda o brilho da esquerda para a direita, e quão depressa de cima para baixo.', 'Dois números por píxel — chegam para descrever a mudança completamente.'], ['O operador de Sobel vem de uma palestra de mil novecentos e sessenta e oito de Irwin Sobel e Gary Feldman, em Stanford — de um artigo que nunca foi formalmente publicado.', 'São duas grelhas de três por três.', 'A primeira, chame-lhe G x, subtrai a coluna esquerda da coluna direita, com a fila do meio contada duas vezes e a coluna central anulada: responde a quão depressa muda o brilho horizontalmente — as arestas verticais acendem.', 'A segunda, G y, é a mesma grelha virada de lado, a responder pela mudança vertical — as arestas horizontais acendem.', 'Cada grelha se fatoriza — uma suavização um-dois-um numa direção, vezes uma diferença menos-um-zero-um na outra — o que torna o par separável, e barato: o truque de duas passagens do episódio do núcleo.', 'A magnitude do gradiente — a raiz quadrada de G x ao quadrado mais G y ao quadrado — é a força da mudança, cega à direção.', 'A direção do gradiente diz para onde o brilho sobe mais depressa — perpendicular à própria aresta.'], ['Uma magnitude em cada píxel ainda não é um mapa de arestas; restam duas decisões.', 'A primeira é um limiar: quão forte tem de ser uma mudança para contar como aresta?', 'Ponha-o baixo, e o ruído e a textura inundam como falsas arestas.', 'Ponha-o alto, e as arestas reais partem-se em fragmentos.', 'Depois o afinamento: uma mudança forte abrange vários píxeis, por isso os detetores mantêm apenas o pico ao longo da direção do gradiente, cortando as arestas até curvas de um único píxel.', 'Monte a pipeline — suavização gaussiana, medição do gradiente, afinamento, e um limiar de dois níveis que deixa as arestas fortes abonarem as suas continuações fracas — e tem o detetor de Canny, publicado em mil novecentos e oitenta e seis.', 'Uma família rival trabalha a partir da segunda derivada: as passagens por zero do laplaciano, envoltas em torno de uma gaussiana no operador de Marr–Hildreth — hoje sobretudo de interesse histórico.', 'Cada núcleo até agora foi fixo — os mesmos pesos em cada píxel.', 'O último filtro desta secção calcula os seus pesos de novo, em cada píxel que toca.']]

ZH = [['本节源于一个合理的问题：Sobel 是滤波器吗？', '是的——而答案就是本节的缩影。', 'Sobel 是卷积意义上的滤波器：两个权重网格，在图像上滑动，每个输出都是邻域的加权和。', '它不是滤波各集中采样意义上的滤波器：那些滤波器重建样本之间的信号。', 'Sobel 什么都不重建。', '它进行测量。', '它的输出不是一幅更好的图画，而是一份报告：这里的亮度变化有多快，朝哪个方向？', '边缘检测就是由这份报告构成的。', '边缘是亮度急剧变化的地方——而急剧变化很少是偶然的。', '它们标记着场景的结构：一个物体在哪里结束、另一个在哪里开始，表面的褶皱，材料的变化。', '找到这些变化，你就得到了图画的骨架。'], ['测量变化就是求导数：最简单的核有三个单元格：负一、零、一——用右邻居减去左邻居。', '平地给出零；斜坡给出它的斜率。', '但裸差分是噪声放大器：一个热像素，导数就会尖叫。', '实用的算子在求导的同时进行平滑——沿测量方向取平均，沿另一方向求差分。', '中心差分使用裸的三个单元格。', 'Prewitt 算子把平滑扩大到三个相等的票数。', 'Sobel 算子给中间一票双倍权重——一、二、一——与高斯那一集最小网格的小钟形相同。', '这种加权使 Sobel 的答案比它更朴素的表亲更稳定，方向也更均匀。', '每个算子都以两次卷积运行，每个轴一次：亮度从左到右变化有多快，从上到下变化有多快。', '每个像素两个数字——足以完整描述变化。'], ['Sobel 算子源于一九六八年 Irwin Sobel 与 Gary Feldman 在斯坦福的一次演讲——出自一篇从未正式发表的论文。', '它是两个三乘三的网格。', '第一个，称它为 G x，用右列减去左列，中间一行计两次，中心列清零：它回答亮度在水平方向变化有多快——垂直边缘发亮。', '第二个，G y，是同一个网格侧转过来，回答垂直方向的变化——水平边缘发亮。', '每个网格都可分解——一个方向上的一二一平滑，乘以另一个方向上的负一零一差分——这使这一对可分离，而且便宜：核那一集的两遍技巧。', '梯度幅值——G x 平方加 G y 平方之和的平方根——是变化的强度，与方向无关。', '梯度方向说明亮度朝哪个方向上升最快——与边缘本身垂直。'], ['每个像素都有幅值，还不是边缘图；还剩两个决定。', '第一个是阈值：变化必须有多强才算边缘？', '设得低，噪声和纹理就会作为假边缘涌入。', '设得高，真正的边缘就会断成碎片。', '然后是细化：强变化跨越多个像素，所以检测器只保留沿梯度方向的峰值，把边缘削成单像素曲线。', '把流水线组装起来——高斯平滑，梯度测量，细化，以及让强边缘为其微弱延续作保的双层阈值——你就得到了 Canny 检测器，发表于一九八六年。', '一个竞争家族从二阶导数出发：拉普拉斯算子的零交叉，在 Marr–Hildreth 算子中包裹着高斯——今天主要具有历史意义。', '迄今为止每个核都是固定的——每个像素用相同的权重。', '本节的最后一个滤波器会新鲜地计算它的权重，在它触及的每一个像素处。']]

PA = [['ਇਹ ਸੈਕਸ਼ਨ ਇੱਕ ਵਾਜਬ ਸਵਾਲ ਕਰਕੇ ਮੌਜੂਦ ਹੈ: ਕੀ Sobel ਇੱਕ ਫਿਲਟਰ ਹੈ?', 'ਹਾਂ — ਅਤੇ ਜਵਾਬ ਸੈਕਸ਼ਨ ਦਾ ਛੋਟਾ ਰੂਪ ਹੈ।', 'Sobel ਕਨਵੋਲਿਊਸ਼ਨ ਦੇ ਅਰਥਾਂ ਵਿੱਚ ਇੱਕ ਫਿਲਟਰ ਹੈ: ਭਾਰਾਂ ਦੇ ਦੋ ਗਰਿੱਡ, ਤਸਵੀਰ ਉੱਤੇ ਸਰਕਾਏ ਗਏ, ਹਰ ਆਉਟਪੁੱਟ ਇੱਕ ਗੁਆਂਢ ਦਾ ਭਾਰਿਤ ਜੋੜ।', 'ਇਹ ਫਿਲਟਰਿੰਗ ਐਪੀਸੋਡਾਂ ਦੇ ਸੈਂਪਲਿੰਗ ਅਰਥਾਂ ਵਿੱਚ ਫਿਲਟਰ ਨਹੀਂ ਹੈ: ਉਹ ਇੱਕ ਸਿਗਨਲ ਨੂੰ ਉਸਦੇ ਸੈਂਪਲਾਂ ਵਿਚਕਾਰ ਮੁੜ ਬਣਾਉਂਦੇ ਹਨ।', 'Sobel ਕੁਝ ਵੀ ਮੁੜ ਨਹੀਂ ਬਣਾਉਂਦਾ।', 'ਇਹ ਮਾਪਦਾ ਹੈ।', 'ਇਸਦਾ ਆਉਟਪੁੱਟ ਇੱਕ ਬਿਹਤਰ ਤਸਵੀਰ ਨਹੀਂ, ਸਗੋਂ ਇੱਕ ਰਿਪੋਰਟ ਹੈ: ਇੱਥੇ ਚਮਕ ਕਿੰਨੀ ਤੇਜ਼ੀ ਨਾਲ ਬਦਲ ਰਹੀ ਹੈ, ਅਤੇ ਕਿਸ ਦਿਸ਼ਾ ਵਿੱਚ?', 'ਉਸ ਰਿਪੋਰਟ ਤੋਂ ਹੀ ਕਿਨਾਰਾ ਖੋਜ ਬਣੀ ਹੈ।', 'ਇੱਕ ਕਿਨਾਰਾ ਇੱਕ ਅਜਿਹੀ ਥਾਂ ਹੈ ਜਿੱਥੇ ਚਮਕ ਤੇਜ਼ੀ ਨਾਲ ਬਦਲਦੀ ਹੈ — ਅਤੇ ਤੇਜ਼ ਬਦਲਾਅ ਘੱਟ ਹੀ ਹਾਦਸੇ ਹੁੰਦੇ ਹਨ।', 'ਉਹ ਇੱਕ ਦ੍ਰਿਸ਼ ਦੀ ਬਣਤਰ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹਨ: ਜਿੱਥੇ ਇੱਕ ਵਸਤੂ ਖਤਮ ਹੁੰਦੀ ਹੈ ਅਤੇ ਦੂਜੀ ਸ਼ੁਰੂ, ਸਤਹ ਵਿੱਚ ਇੱਕ ਮੋੜ, ਸਮੱਗਰੀ ਦੀ ਤਬਦੀਲੀ।', 'ਬਦਲਾਅ ਲੱਭੋ, ਅਤੇ ਤੁਹਾਡੇ ਕੋਲ ਤਸਵੀਰ ਦਾ ਪਿੰਜਰ ਹੈ।'], ['ਬਦਲਾਅ ਨੂੰ ਮਾਪਣ ਦਾ ਮਤਲਬ ਹੈ ਇੱਕ ਡੈਰੀਵੇਟਿਵ ਲੈਣਾ: ਸਭ ਤੋਂ ਸਰਲ ਕਰਨਲ ਤਿੰਨ ਸੈੱਲ ਲੰਮਾ ਹੈ: ਘਟਾਓ ਇੱਕ, ਜ਼ੀਰੋ, ਇੱਕ — ਖੱਬੇ ਗੁਆਂਢੀ ਨੂੰ ਸੱਜੇ ਵਿੱਚੋਂ ਘਟਾਓ।', 'ਸਮਤਲ ਜ਼ਮੀਨ ਜ਼ੀਰੋ ਦਿੰਦੀ ਹੈ; ਇੱਕ ਢਲਾਨ ਆਪਣੀ ਢਲਾਣ ਦਿੰਦੀ ਹੈ।', 'ਪਰ ਇੱਕ ਨੰਗਾ ਫਰਕ ਇੱਕ ਸ਼ੋਰ ਐਂਪਲੀਫਾਇਰ ਹੈ: ਇੱਕ ਗਰਮ ਪਿਕਸਲ, ਅਤੇ ਡੈਰੀਵੇਟਿਵ ਚੀਕਦਾ ਹੈ।', 'ਵਿਹਾਰਕ ਓਪਰੇਟਰ ਫਰਕ ਕਰਦੇ ਹੋਏ ਸਮੂਥ ਵੀ ਕਰਦੇ ਹਨ — ਮਾਪ ਦੀ ਦਿਸ਼ਾ ਦੇ ਆਰ-ਪਾਰ ਔਸਤ ਕਰਦੇ ਹੋਏ, ਉਸਦੇ ਨਾਲ-ਨਾਲ ਫਰਕ ਕਰਦੇ ਹੋਏ।', 'ਕੇਂਦਰੀ ਫਰਕ ਨੰਗੇ ਤਿੰਨ ਸੈੱਲ ਵਰਤਦੇ ਹਨ।', 'Prewitt ਓਪਰੇਟਰ ਸਮੂਥਿੰਗ ਨੂੰ ਤਿੰਨ ਬਰਾਬਰ ਵੋਟਾਂ ਤੱਕ ਚੌੜਾ ਕਰਦਾ ਹੈ।', 'Sobel ਓਪਰੇਟਰ ਵਿਚਕਾਰਲੀ ਵੋਟ ਨੂੰ ਦੁੱਗਣਾ ਭਾਰ ਦਿੰਦਾ ਹੈ — ਇੱਕ, ਦੋ, ਇੱਕ — ਗਾਉਸੀ ਐਪੀਸੋਡ ਦੇ ਸਭ ਤੋਂ ਛੋਟੇ ਗਰਿੱਡ ਵਾਲੀ ਉਹੀ ਛੋਟੀ ਘੰਟੀ-ਆਕਾਰ।', 'ਉਹ ਭਾਰ Sobel ਦੇ ਜਵਾਬ ਨੂੰ ਉਸਦੇ ਸਾਦੇ ਚਚੇਰੇ ਭਰਾਵਾਂ ਨਾਲੋਂ ਸਥਿਰ, ਅਤੇ ਉਸਦੀ ਦਿਸ਼ਾ ਨੂੰ ਵਧੇਰੇ ਬਰਾਬਰ ਬਣਾਉਂਦਾ ਹੈ।', 'ਹਰ ਓਪਰੇਟਰ ਦੋ ਕਨਵੋਲਿਊਸ਼ਨਾਂ ਵਜੋਂ ਚੱਲਦਾ ਹੈ, ਹਰ ਧੁਰੇ ਲਈ ਇੱਕ: ਚਮਕ ਖੱਬੇ ਤੋਂ ਸੱਜੇ ਕਿੰਨੀ ਤੇਜ਼ੀ ਨਾਲ ਬਦਲਦੀ ਹੈ, ਅਤੇ ਉੱਪਰ ਤੋਂ ਹੇਠਾਂ ਕਿੰਨੀ ਤੇਜ਼ੀ ਨਾਲ।', 'ਹਰ ਪਿਕਸਲ ਲਈ ਦੋ ਨੰਬਰ — ਬਦਲਾਅ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਵਰਣਨ ਕਰਨ ਲਈ ਕਾਫੀ ਹਨ।'], ['Sobel ਓਪਰੇਟਰ ਉਨੀ ਸੌ ਅਠਾਹਟ ਵਿੱਚ Irwin Sobel ਅਤੇ Gary Feldman ਦੀ Stanford ਵਿੱਚ ਇੱਕ ਗੱਲਬਾਤ ਤੋਂ ਆਇਆ ਹੈ — ਇੱਕ ਪੇਪਰ ਤੋਂ ਜੋ ਕਦੇ ਰਸਮੀ ਤੌਰ ਉੱਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਨਹੀਂ ਹੋਇਆ।', 'ਇਹ ਦੋ ਤਿੰਨ-ਗੁਣਾ-ਤਿੰਨ ਗਰਿੱਡ ਹਨ।', 'ਪਹਿਲਾ, ਇਸਨੂੰ G x ਕਹੋ, ਸੱਜੇ ਕਾਲਮ ਵਿੱਚੋਂ ਖੱਬੇ ਕਾਲਮ ਨੂੰ ਘਟਾਉਂਦਾ ਹੈ, ਵਿਚਕਾਰਲੀ ਕਤਾਰ ਦੋ ਵਾਰ ਗਿਣੀ ਗਈ ਅਤੇ ਕੇਂਦਰ ਕਾਲਮ ਜ਼ੀਰੋ ਕੀਤਾ ਗਿਆ: ਇਹ ਜਵਾਬ ਦਿੰਦਾ ਹੈ ਕਿ ਚਮਕ ਖਿਤਿਜੀ ਤੌਰ ਉੱਤੇ ਕਿੰਨੀ ਤੇਜ਼ੀ ਨਾਲ ਬਦਲਦੀ ਹੈ — ਲੰਬਕਾਰੀ ਕਿਨਾਰੇ ਚਮਕਦੇ ਹਨ।', 'ਦੂਜਾ, G y, ਉਹੀ ਗਰਿੱਡ ਹੈ ਜੋ ਆਪਣੇ ਪਾਸੇ ਉੱਤੇ ਮੋੜਿਆ ਗਿਆ ਹੈ, ਲੰਬਕਾਰੀ ਬਦਲਾਅ ਲਈ ਜਵਾਬ ਦਿੰਦਾ ਹੈ — ਖਿਤਿਜੀ ਕਿਨਾਰੇ ਚਮਕਦੇ ਹਨ।', 'ਹਰ ਗਰਿੱਡ ਫੈਕਟਰ ਹੁੰਦਾ ਹੈ — ਇੱਕ ਦਿਸ਼ਾ ਵਿੱਚ ਇੱਕ-ਦੋ-ਇੱਕ ਸਮੂਥਿੰਗ, ਦੂਜੀ ਵਿੱਚ ਘਟਾਓ-ਇੱਕ-ਜ਼ੀਰੋ-ਇੱਕ ਫਰਕ ਨਾਲ ਗੁਣਾ — ਜੋ ਜੋੜੀ ਨੂੰ ਵੱਖਰਾ ਕਰਨ ਯੋਗ, ਅਤੇ ਸਸਤਾ ਬਣਾਉਂਦਾ ਹੈ: ਕਰਨਲ ਐਪੀਸੋਡ ਦੀ ਦੋ-ਪਾਸ ਚਾਲ।', 'ਗਰੇਡੀਐਂਟ ਮੈਗਨੀਟਿਊਡ — G x ਵਰਗ ਅਤੇ G y ਵਰਗ ਦੇ ਜੋੜ ਦਾ ਵਰਗਮੂਲ — ਬਦਲਾਅ ਦੀ ਤਾਕਤ ਹੈ, ਦਿਸ਼ਾ ਤੋਂ ਅੰਨ੍ਹਾ।', 'ਗਰੇਡੀਐਂਟ ਦਿਸ਼ਾ ਦੱਸਦੀ ਹੈ ਕਿ ਚਮਕ ਕਿਸ ਪਾਸੇ ਸਭ ਤੋਂ ਤੇਜ਼ੀ ਨਾਲ ਚੜ੍ਹਦੀ ਹੈ — ਕਿਨਾਰੇ ਦੇ ਆਰ-ਪਾਰ।'], ['ਹਰ ਪਿਕਸਲ ਉੱਤੇ ਇੱਕ ਮੈਗਨੀਟਿਊਡ ਅਜੇ ਕਿਨਾਰਾ ਨਕਸ਼ਾ ਨਹੀਂ ਹੈ; ਦੋ ਫੈਸਲੇ ਬਾਕੀ ਹਨ।', 'ਪਹਿਲਾ ਇੱਕ ਥ੍ਰੈਸ਼ਹੋਲਡ ਹੈ: ਇੱਕ ਬਦਲਾਅ ਨੂੰ ਕਿਨਾਰਾ ਗਿਣੇ ਜਾਣ ਲਈ ਕਿੰਨਾ ਮਜ਼ਬੂਤ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ?', 'ਇਸਨੂੰ ਨੀਵਾਂ ਰੱਖੋ, ਅਤੇ ਸ਼ੋਰ ਅਤੇ ਟੈਕਸਚਰ ਝੂਠੇ ਕਿਨਾਰਿਆਂ ਵਜੋਂ ਹੜ੍ਹ ਆਉਂਦੇ ਹਨ।', 'ਇਸਨੂੰ ਉੱਚਾ ਰੱਖੋ, ਅਤੇ ਅਸਲ ਕਿਨਾਰੇ ਟੁਕੜਿਆਂ ਵਿੱਚ ਟੁੱਟ ਜਾਂਦੇ ਹਨ।', 'ਫਿਰ ਪਤਲਾ ਕਰਨਾ: ਇੱਕ ਮਜ਼ਬੂਤ ਬਦਲਾਅ ਕਈ ਪਿਕਸਲਾਂ ਵਿੱਚ ਫੈਲਦਾ ਹੈ, ਇਸ ਲਈ ਖੋਜਕਰਤਾ ਸਿਰਫ ਗਰੇਡੀਐਂਟ ਦੀ ਦਿਸ਼ਾ ਨਾਲ ਸਿਖਰ ਨੂੰ ਰੱਖਦੇ ਹਨ, ਕਿਨਾਰਿਆਂ ਨੂੰ ਇੱਕ-ਪਿਕਸਲ ਵਕਰਾਂ ਤੱਕ ਕੱਟਦੇ ਹੋਏ।', 'ਪਾਈਪਲਾਈਨ ਨੂੰ ਇਕੱਠਾ ਕਰੋ — ਗਾਉਸੀ ਸਮੂਥਿੰਗ, ਗਰੇਡੀਐਂਟ ਮਾਪ, ਪਤਲਾ ਕਰਨਾ, ਅਤੇ ਇੱਕ ਦੋ-ਪੱਧਰੀ ਥ੍ਰੈਸ਼ਹੋਲਡ ਜੋ ਮਜ਼ਬੂਤ ਕਿਨਾਰਿਆਂ ਨੂੰ ਉਹਨਾਂ ਦੇ ਮੱਧਮ ਜਾਰੀ ਰਹਿਣ ਦੀ ਜ਼ਮਾਨਤ ਦੇਣ ਦਿੰਦਾ ਹੈ — ਅਤੇ ਤੁਹਾਡੇ ਕੋਲ Canny ਖੋਜਕਰਤਾ ਹੈ, ਉਨੀ ਸੌ ਛਿਆਸੀ ਵਿੱਚ ਪ੍ਰਕਾਸ਼ਿਤ।', 'ਇੱਕ ਵਿਰੋਧੀ ਪਰਿਵਾਰ ਦੂਜੇ ਡੈਰੀਵੇਟਿਵ ਤੋਂ ਕੰਮ ਕਰਦਾ ਹੈ: Laplacian ਦੇ ਜ਼ੀਰੋ ਕਰਾਸਿੰਗ, Marr–Hildreth ਓਪਰੇਟਰ ਵਿੱਚ ਇੱਕ ਗਾਉਸੀ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਲਪੇਟੇ ਹੋਏ — ਅੱਜ ਜ਼ਿਆਦਾਤਰ ਇਤਿਹਾਸਕ ਦਿਲਚਸਪੀ ਦਾ ਹੈ।', 'ਹੁਣ ਤੱਕ ਹਰ ਕਰਨਲ ਸਥਿਰ ਰਿਹਾ ਹੈ — ਹਰ ਪਿਕਸਲ ਉੱਤੇ ਉਹੀ ਭਾਰ।', 'ਇਸ ਸੈਕਸ਼ਨ ਦਾ ਆਖਰੀ ਫਿਲਟਰ ਆਪਣੇ ਭਾਰ ਤਾਜ਼ਾ ਗਿਣਦਾ ਹੈ, ਹਰ ਪਿਕਸਲ ਉੱਤੇ ਜਿਸਨੂੰ ਇਹ ਛੂਹਦਾ ਹੈ।']]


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
        with open(os.path.join(SUBS, f"edge-detection.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "edge-detection.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Is Sobel a Filter?", 2: "Measuring Change", 3: "Sobel's Two Grids", 4: "From Numbers to Edges"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Edge Detection? ({NAMES[lang]})",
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
