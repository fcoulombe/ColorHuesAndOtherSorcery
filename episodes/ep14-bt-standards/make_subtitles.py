#!/usr/bin/env python3
# Translations in this file are an AI-assisted, file-in/file-out step:
# sentence-aligned text produced with an LLM (manual paste in/out by
# default; optional endpoint config in build-tools/llm_config.py).
"""Sentence-level subtitles for Episode 14 — BT Standards, 7 languages.
English from panels.DISPLAY; translations sentence-aligned 1:1, glossary
terms (color space / espace de couleur etc.) per files/i18n/glossary.md.
Timing: word-share within each beat (char count for zh), offsets from
final segment durations, plain-episode timing. Outputs script.<lang>.md
and subtitles/ep14-bt-standards.<lang>.srt (7 languages)."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import panels  # noqa: E402
SUBS = os.path.join(HERE, "subtitles"); os.makedirs(SUBS, exist_ok=True)
ATEMPO = 0.92
EN = [panels.split_sentences(t) for t in panels.DISPLAY]

FR = [
 ["Ces normes ont un auteur, et il vaut la peine de le rencontrer d'abord.",
  "L'ITU est l'Union internationale des télécommunications, l'agence des Nations Unies pour les technologies de la communication.",
  "Son secteur des radiocommunications, l'ITU-R, publie les Recommandations : des documents formels, chacun avec une série et un numéro, qui définissent comment la diffusion est censée fonctionner.",
  "La série BT est la série de la télévision.",
  "Rec.709, la Recommandation BT.709, est le document qui a fixé les couleurs de la HDTV.",
  "Rec.2020 est son successeur pour l'ultra haute définition, avec un gamut bien plus large.",
  "Un numéro BT n'est donc pas un espace de couleur en soi : c'est l'adresse du document qui en définit un.",
  "Et ces documents ne sont pas de vagues suggestions : ils fixent les chiffres sur lesquels tout le monde doit s'entendre, pour qu'un programme produit n'importe où se lise correctement partout."],
 ["Chaque norme ici peut se dessiner en une seule image.",
  "Prenez la carte de toutes les couleurs visibles : le diagramme de chromaticité.",
  "Une norme choisit trois primaires, un rouge, un vert et un bleu, et les relie en un triangle.",
  "Ce triangle, c'est le gamut : toutes les couleurs que le système peut reproduire vivent à l'intérieur.",
  "Et une chose ne change jamais : le point blanc, D65, le blanc de la lumière du jour, assis au milieu.",
  "Les normes diffèrent parce que leurs triangles diffèrent."],
 ["Mais une norme, c'est plus que son triangle : chaque document est un ensemble complet.",
  "Il fixe les primaires et le point blanc, mais aussi la résolution, les fréquences d'images, le balayage, la profondeur de bits, et la façon dont les couleurs deviennent des nombres.",
  "Rec.601, en 1982, a transformé la télévision analogique en vidéo numérique : 720 points par ligne, 486 ou 576 lignes, entrelacé, 25 images par seconde ou un peu moins de 30.",
  "Rec.709, dans les années 1990, l'a reconstruit pour la haute définition : 1920 par 1080, en 16:9, progressif, des fréquences d'images de 24 à 60.",
  "Son triangle grandit légèrement, sur le même D65.",
  "Et le rebondissement : sRGB utilise exactement les mêmes primaires et le même point blanc, alors les couleurs HD sont aussi les couleurs du web."],
 ["Rec.2020, en 2012, emmène l'ensemble vers l'ultra haute définition : des images 4K et 8K, progressif seulement, 10 ou 12 bits de profondeur, des fréquences d'images jusqu'à 120.",
  "Et le triangle fait un bond : ses trois primaires siègent sur le bord même de la carte visible, des longueurs d'onde uniques de couleur pure.",
  "Rec.2100, en 2016, garde ce large gamut et cette plage de fréquences, et change la seule chose qui restait : la façon dont la luminosité est encodée.",
  "Exit l'ancienne courbe gamma ; entrent PQ et HLG, deux fonctions de transfert conçues pour la grande plage dynamique.",
  "C'est cela, la télévision HDR, et le motif est l'essentiel : chaque génération garde la forme de l'ensemble, et élargit chaque chiffre qu'il contient."],
 ["Un élément que Rec.709 avait laissé ouvert : ce que l'écran lui-même fait du signal.",
  "BT.1886, en 2011, a comblé ce vide : c'est la courbe d'affichage de référence pour la plage dynamique standard.",
  "En gros, un gamma de 2,4, avec un petit décalage au niveau du noir : la réponse des anciens moniteurs studio à tube cathodique, écrite noir sur blanc pour que chaque écran vise la même cible.",
  "Elle ne dit rien de la couleur : purement comment la luminosité qui entre devient la luminosité qui sort."],
 ["Le dernier document n'est pas une façon de fabriquer des images : c'est le dictionnaire pour les étiqueter.",
  "H.273, connu sous le nom de CICP, donne un numéro à chaque choix de couleur : quelles primaires, quel transfert, quelle matrice.",
  "Ces trois numéros voyagent dans le flux et dans le fichier, en H.264, en H.265, et dans les codecs qui ont suivi.",
  "Alors un lecteur sait si les numéros veulent dire 601, 709 ou 2020, et montre l'image comme elle devait être vue."],
]
ES = [
 ["Estos estándares tienen un autor, y conviene conocerlo primero.",
  "La ITU es la Unión Internacional de Telecomunicaciones, la agencia de las Naciones Unidas para la tecnología de la comunicación.",
  "Su sector de radiocomunicaciones, el ITU-R, publica las Recomendaciones: documentos formales, cada uno con una serie y un número, que definen cómo se supone que debe funcionar la radiodifusión.",
  "La serie BT es la serie de la televisión.",
  "Rec.709, la Recomendación BT.709, es el documento que fijó los colores de la HDTV.",
  "Rec.2020 es su sucesor para la ultra alta definición, con una gama mucho más amplia.",
  "Así que un número BT no es un espacio de color por sí mismo: es la dirección del documento que define uno.",
  "Y estos documentos no son sugerencias vagas: fijan los números en los que todos deben ponerse de acuerdo, para que un programa hecho en cualquier lugar se reproduzca correctamente en todas partes."],
 ["Cada estándar aquí puede dibujarse como una sola imagen.",
  "Toma el mapa de todos los colores visibles: el diagrama de cromaticidad.",
  "Un estándar elige tres primarios, un rojo, un verde y un azul, y los une en un triángulo.",
  "Ese triángulo es la gama: todos los colores que el sistema puede reproducir viven dentro de él.",
  "Y una cosa nunca cambia: el punto blanco, D65, el blanco de la luz del día, situado en el centro.",
  "Los estándares difieren porque sus triángulos difieren."],
 ["Pero un estándar es más que su triángulo: cada documento es un paquete completo.",
  "Fija los primarios y el punto blanco, y también la resolución, las frecuencias de imagen, el barrido, la profundidad de bits y cómo los colores se convierten en números.",
  "Rec.601, de 1982, convirtió la televisión analógica en vídeo digital: 720 muestras por línea, 486 o 576 líneas, entrelazado, 25 fotogramas por segundo o algo menos de 30.",
  "Rec.709, en los años noventa, lo reconstruyó para la alta definición: 1920 por 1080, en 16:9, progresivo, frecuencias de imagen de 24 a 60.",
  "Su triángulo crece ligeramente, sobre el mismo D65.",
  "Y el giro: sRGB usa exactamente los mismos primarios y el mismo punto blanco, así que los colores HD son también los colores de la web."],
 ["Rec.2020, de 2012, lleva el paquete a la ultra alta definición: imágenes 4K y 8K, solo progresivo, 10 o 12 bits de profundidad, frecuencias de imagen de hasta 120.",
  "Y el triángulo da un salto: sus tres primarios se sientan en el borde mismo del mapa visible, longitudes de onda únicas de color puro.",
  "Rec.2100, de 2016, mantiene esa gama amplia y ese rango de frecuencias, y cambia lo único que quedaba: cómo se codifica el brillo.",
  "Fuera la vieja curva gamma; entran PQ y HLG, dos funciones de transferencia creadas para el alto rango dinámico.",
  "Eso es la televisión HDR, y el patrón es el punto: cada generación mantiene la forma del paquete y ensancha cada número que contiene."],
 ["Una pieza que Rec.709 dejó abierta: qué hace la pantalla misma con la señal.",
  "BT.1886, de 2011, llenó ese hueco: es la curva de pantalla de referencia para el rango dinámico estándar.",
  "Aproximadamente un gamma de 2,4, con un pequeño desplazamiento en el negro: la respuesta de los viejos monitores de estudio CRT, escrita para que cada pantalla apunte al mismo objetivo.",
  "No dice nada sobre el color: puramente cómo el brillo que entra se convierte en el brillo que sale."],
 ["El último documento no es una forma de hacer imágenes: es el diccionario para etiquetarlas.",
  "H.273, conocido como CICP, da un número a cada elección de color: qué primarios, qué transferencia, qué matriz.",
  "Esos tres números viajan dentro del flujo y del archivo, en H.264, en H.265 y en los códecs que siguieron.",
  "Así, un reproductor sabe si los números significan 601, 709 o 2020, y muestra la imagen como debía verse."],
]
IT = [
 ["Questi standard hanno un autore, e vale la pena conoscerlo per primo.",
  "L'ITU è l'Unione Internazionale delle Telecomunicazioni, l'agenzia delle Nazioni Unite per le tecnologie della comunicazione.",
  "Il suo settore delle radiocomunicazioni, l'ITU-R, pubblica le Raccomandazioni: documenti formali, ciascuno con una serie e un numero, che definiscono come la radiodiffusione dovrebbe funzionare.",
  "La serie BT è la serie della televisione.",
  "Rec.709, la Raccomandazione BT.709, è il documento che ha fissato i colori dell'HDTV.",
  "Rec.2020 è il suo successore per l'ultra alta definizione, con una gamma molto più ampia.",
  "Quindi un numero BT non è uno spazio colore di per sé: è l'indirizzo del documento che ne definisce uno.",
  "E questi documenti non sono suggerimenti vaghi: fissano i numeri su cui tutti devono concordare, così che un programma realizzato ovunque si riproduca correttamente ovunque."],
 ["Ogni standard qui può essere disegnato come un'unica immagine.",
  "Prendi la mappa di tutti i colori visibili: il diagramma di cromaticità.",
  "Uno standard sceglie tre primari, un rosso, un verde e un blu, e li unisce in un triangolo.",
  "Quel triangolo è la gamma: tutti i colori che il sistema può riprodurre vivono al suo interno.",
  "E una cosa non cambia mai: il punto bianco, D65, il bianco della luce del giorno, seduto nel mezzo.",
  "Gli standard differiscono perché i loro triangoli differiscono."],
 ["Ma uno standard è più del suo triangolo: ogni documento è un pacchetto completo.",
  "Fissa i primari e il punto di bianco, e anche la risoluzione, le frequenze dei fotogrammi, la scansione, la profondità di bit e il modo in cui i colori diventano numeri.",
  "Rec.601, del 1982, ha trasformato la televisione analogica in video digitale: 720 campioni per riga, 486 o 576 righe, interlacciato, 25 fotogrammi al secondo o poco meno di 30.",
  "Rec.709, negli anni Novanta, lo ha ricostruito per l'alta definizione: 1920 per 1080, in 16:9, progressivo, frequenze dei fotogrammi da 24 a 60.",
  "Il suo triangolo cresce leggermente, sullo stesso D65.",
  "E la svolta: sRGB usa esattamente gli stessi primari e lo stesso punto di bianco, quindi i colori HD sono anche i colori del web."],
 ["Rec.2020, del 2012, porta il pacchetto all'ultra alta definizione: immagini 4K e 8K, solo progressivo, 10 o 12 bit di profondità, frequenze dei fotogrammi fino a 120.",
  "E il triangolo fa un balzo: i suoi tre primari siedono sul bordo stesso della mappa visibile, singole lunghezze d'onda di colore puro.",
  "Rec.2100, del 2016, mantiene quella gamma ampia e quell'intervallo di frequenze, e cambia l'unica cosa rimasta: il modo in cui la luminosità viene codificata.",
  "Fuori la vecchia curva gamma; dentro PQ e HLG, due funzioni di trasferimento costruite per l'alta gamma dinamica.",
  "Questa è la televisione HDR, e lo schema è il punto: ogni generazione mantiene la forma del pacchetto e allarga ogni numero che contiene."],
 ["Un pezzo che Rec.709 aveva lasciato aperto: cosa fa il display stesso con il segnale.",
  "BT.1886, del 2011, ha colmato quel vuoto: è la curva di visualizzazione di riferimento per la gamma dinamica standard.",
  "All'incirca un gamma di 2,4, con un piccolo scostamento sul nero: la risposta dei vecchi monitor da studio CRT, messa per iscritto perché ogni schermo punti allo stesso obiettivo.",
  "Non dice nulla sul colore: puramente come la luminosità in entrata diventa luminosità in uscita."],
 ["L'ultimo documento non è un modo per creare immagini: è il dizionario per etichettarle.",
  "H.273, noto come CICP, assegna un numero a ogni scelta di colore: quali primari, quale trasferimento, quale matrice.",
  "Quei tre numeri viaggiano dentro il flusso e il file, in H.264, in H.265 e nei codec che sono seguiti.",
  "Così un lettore sa se i numeri significano 601, 709 o 2020, e mostra l'immagine come doveva apparire."],
]
PT = [
 ["Estes padrões têm um autor, e vale a pena conhecê-lo primeiro.",
  "A ITU é a União Internacional de Telecomunicações, a agência das Nações Unidas para a tecnologia da comunicação.",
  "O seu setor de radiocomunicações, o ITU-R, publica as Recomendações: documentos formais, cada um com uma série e um número, que definem como a difusão deve funcionar.",
  "A série BT é a série da televisão.",
  "Rec.709, a Recomendação BT.709, é o documento que fixou as cores da HDTV.",
  "Rec.2020 é o seu sucessor para a ultra alta definição, com uma gama muito mais ampla.",
  "Portanto, um número BT não é um espaço de cor por si só: é o endereço do documento que define um.",
  "E estes documentos não são sugestões vagas: fixam os números em que todos têm de concordar, para que um programa feito em qualquer lugar reproduza corretamente em todo o lado."],
 ["Cada padrão aqui pode ser desenhado como uma única imagem.",
  "Pegue o mapa de todas as cores visíveis: o diagrama de cromaticidade.",
  "Um padrão escolhe três primárias, um vermelho, um verde e um azul, e liga-as num triângulo.",
  "Esse triângulo é a gama: todas as cores que o sistema consegue reproduzir vivem dentro dele.",
  "E uma coisa nunca muda: o ponto branco, D65, o branco da luz do dia, sentado no meio.",
  "Os padrões diferem porque os seus triângulos diferem."],
 ["Mas um padrão é mais do que o seu triângulo: cada documento é um pacote completo.",
  "Ele fixa as primárias e o ponto branco, e também a resolução, as taxas de quadros, a varredura, a profundidade de bits e a forma como as cores se tornam números.",
  "Rec.601, de 1982, transformou a televisão analógica em vídeo digital: 720 amostras por linha, 486 ou 576 linhas, entrelaçado, 25 quadros por segundo ou um pouco menos de 30.",
  "Rec.709, nos anos 1990, reconstruiu-o para a alta definição: 1920 por 1080, em 16:9, progressivo, taxas de quadros de 24 a 60.",
  "O seu triângulo cresce ligeiramente, sobre o mesmo D65.",
  "E a reviravolta: o sRGB usa exatamente as mesmas primárias e o mesmo ponto branco, por isso as cores HD são também as cores da web."],
 ["Rec.2020, de 2012, leva o pacote para a ultra alta definição: imagens 4K e 8K, apenas progressivo, 10 ou 12 bits de profundidade, taxas de quadros até 120.",
  "E o triângulo dá um salto: as suas três primárias assentam na própria borda do mapa visível, comprimentos de onda únicos de cor pura.",
  "Rec.2100, de 2016, mantém essa gama ampla e esse intervalo de taxas, e muda a única coisa que restava: a forma como o brilho é codificado.",
  "Fora a velha curva gama; entram PQ e HLG, duas funções de transferência criadas para o alto alcance dinâmico.",
  "Isso é a televisão HDR, e o padrão é o ponto: cada geração mantém a forma do pacote e alarga cada número nele contido."],
 ["Uma peça que o Rec.709 deixou em aberto: o que o ecrã em si faz com o sinal.",
  "BT.1886, de 2011, preencheu essa lacuna: é a curva de exibição de referência para o alcance dinâmico padrão.",
  "Aproximadamente um gama de 2,4, com um pequeno desvio no preto: a resposta dos antigos monitores de estúdio CRT, escrita para que cada ecrã aponte para o mesmo alvo.",
  "Não diz nada sobre a cor: puramente como o brilho que entra se torna o brilho que sai."],
 ["O último documento não é uma forma de fazer imagens: é o dicionário para as rotular.",
  "H.273, conhecido como CICP, dá um número a cada escolha de cor: quais primárias, qual transferência, qual matriz.",
  "Esses três números viajam dentro do fluxo e do ficheiro, em H.264, em H.265 e nos codecs que se seguiram.",
  "Assim, um reprodutor sabe se os números significam 601, 709 ou 2020, e mostra a imagem como devia parecer."],
]
ZH = [
 ["这些标准有一位作者，先认识它一下很有帮助。",
  "ITU 是国际电信联盟，是联合国负责通信技术的机构。",
  "它的无线电通信部门 ITU-R 发布建议书：正式文件，每一份都有系列和编号，定义广播应该如何运作。",
  "BT 系列就是电视系列。",
  "Rec.709，即建议书 BT.709，是固定了 HDTV 色彩的文件。",
  "Rec.2020 是它面向超高清的继任者，拥有远为宽广的色域。",
  "所以，一个 BT 编号本身并不是一个色彩空间：它是定义色彩空间的那份文件的地址。",
  "而这些文件不是宽松的建议：它们固定了所有人必须达成一致的数字，这样在任何地方制作的节目都能在任何地方正确播放。"],
 ["这里的每一个标准都能画成一幅图。",
  "拿来所有可见颜色的地图：色度图。",
  "一个标准挑选三个三原色，一个红、一个绿和一个蓝，把它们连成一个三角形。",
  "这个三角形就是色域：这个系统能够再现的每一种颜色都住在它里面。",
  "而有一件事从不改变：白点，D65，坐在正中间的日光白。",
  "标准之所以不同，是因为它们的三角形不同。"],
 ["但一个标准不只是它的三角形：每一份文件都是一个完整的套餐。",
  "它固定三原色和白点，也固定分辨率、帧率、扫描方式、位深度，以及颜色如何变成数字。",
  "1982 年的 Rec.601 把模拟电视变成了数字视频：每行 720 个采样点，486 或 576 行，隔行扫描，每秒 25 帧或略低于 30 帧。",
  "Rec.709 在 20 世纪 90 年代为高清重建了这个套餐：1920 乘 1080，16:9，逐行扫描，帧率从 24 到 60。",
  "它的三角形在同一个 D65 上略微变大。",
  "而转折在于：sRGB 使用的正是完全相同的三原色和白点，所以高清的颜色也是网络的颜色。"],
 ["2012 年的 Rec.2020 把套餐带向超高清：4K 和 8K 画面，仅逐行扫描，10 或 12 位深度，帧率最高 120。",
  "而三角形实现飞跃：它的三个三原色就坐在可见地图本身的边缘上，是纯色的单一波长。",
  "2016 年的 Rec.2100 保留了那宽广的色域和那个帧率范围，并改变了唯一剩下的东西：亮度的编码方式。",
  "旧的伽马曲线退出；PQ 和 HLG 登场，这是两条为高动态范围而建的传递函数。",
  "这就是 HDR 电视，而规律正是重点：每一代都保持套餐的形状，并拓宽其中的每一个数字。"],
 ["Rec.709 留下了一个空白：显示器本身应该如何处理信号。",
  "2011 年的 BT.1886 填补了它：它是标准动态范围的参考显示曲线。",
  "大致是一条 2.4 的伽马曲线，在黑色处带一点小偏移：老式 CRT 演播室监视器的响应，被写下来让每一块屏幕都瞄准同一个目标。",
  "它完全不谈颜色：纯粹是输入的亮度如何变成输出的亮度。"],
 ["最后一份文件根本不是制作画面的方法：它是给画面贴标签的字典。",
  "H.273，也就是 CICP，给每一种颜色选择一个编号：哪组三原色、哪条传递函数、哪个矩阵。",
  "这三个数字就搭载在码流和文件里，在 H.264、H.265 以及随后到来的编解码器中。",
  "这样播放器就知道这些数字指的是 601、709 还是 2020，并按画面本来的样子显示它。"],
]
PA = [
 ["ਇਹਨਾਂ ਮਿਆਰਾਂ ਦਾ ਇੱਕ ਲੇਖਕ ਹੈ, ਅਤੇ ਪਹਿਲਾਂ ਉਸਨੂੰ ਮਿਲਣਾ ਲਾਭਦਾਇਕ ਹੈ।",
  "ITU ਅੰਤਰਰਾਸ਼ਟਰੀ ਦੂਰਸੰਚਾਰ ਯੂਨੀਅਨ ਹੈ, ਜੋ ਸੰਚਾਰ ਤਕਨਾਲੋਜੀ ਲਈ ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ ਦੀ ਏਜੰਸੀ ਹੈ।",
  "ਇਸਦਾ ਰੇਡੀਓ ਸੰਚਾਰ ਖੇਤਰ, ITU-R, ਸਿਫ਼ਾਰਸ਼ਾਂ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਦਾ ਹੈ: ਰਸਮੀ ਦਸਤਾਵੇਜ਼, ਹਰ ਇੱਕ ਦੀ ਇੱਕ ਲੜੀ ਅਤੇ ਇੱਕ ਨੰਬਰ ਨਾਲ, ਜੋ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੇ ਹਨ ਕਿ ਪ੍ਰਸਾਰਣ ਕਿਵੇਂ ਕੰਮ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ।",
  "BT ਲੜੀ ਟੈਲੀਵਿਜ਼ਨ ਦੀ ਲੜੀ ਹੈ।",
  "Rec.709, ਸਿਫ਼ਾਰਸ਼ BT.709, ਉਹ ਦਸਤਾਵੇਜ਼ ਹੈ ਜਿਸਨੇ HDTV ਦੇ ਰੰਗ ਤੈਅ ਕੀਤੇ।",
  "Rec.2020 ਅਲਟਰਾ ਹਾਈ ਡੈਫੀਨਿਸ਼ਨ ਲਈ ਇਸਦਾ ਉੱਤਰਾਧਿਕਾਰੀ ਹੈ, ਇੱਕ ਬਹੁਤ ਚੌੜੇ ਗੈਮਟ ਨਾਲ।",
  "ਇਸ ਲਈ ਇੱਕ BT ਨੰਬਰ ਆਪਣੇ ਆਪ ਵਿੱਚ ਕੋਈ ਰੰਗ ਸਪੇਸ ਨਹੀਂ ਹੈ: ਇਹ ਉਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਪਤਾ ਹੈ ਜੋ ਇੱਕ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ।",
  "ਅਤੇ ਇਹ ਦਸਤਾਵੇਜ਼ ਕੋਈ ਢਿੱਲੇ ਸੁਝਾਅ ਨਹੀਂ ਹਨ: ਇਹ ਉਹ ਨੰਬਰ ਤੈਅ ਕਰਦੇ ਹਨ ਜਿਨ੍ਹਾਂ 'ਤੇ ਸਭ ਨੂੰ ਸਹਿਮਤ ਹੋਣਾ ਪੈਂਦਾ ਹੈ, ਤਾਂ ਜੋ ਕਿਤੇ ਵੀ ਬਣਿਆ ਪ੍ਰੋਗਰਾਮ ਹਰ ਥਾਂ ਸਹੀ ਚੱਲੇ।"],
 ["ਇੱਥੇ ਹਰ ਮਿਆਰ ਨੂੰ ਇੱਕ ਤਸਵੀਰ ਵਜੋਂ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ।",
  "ਸਾਰੇ ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਰੰਗਾਂ ਦਾ ਨਕਸ਼ਾ ਲਓ: ਕ੍ਰੋਮੈਟਿਸਿਟੀ ਡਾਇਗ੍ਰਾਮ।",
  "ਇੱਕ ਮਿਆਰ ਤਿੰਨ ਪ੍ਰਾਇਮਰੀ ਚੁਣਦਾ ਹੈ, ਇੱਕ ਲਾਲ, ਇੱਕ ਹਰਾ ਅਤੇ ਇੱਕ ਨੀਲਾ, ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਇੱਕ ਤਿਕੋਣ ਵਿੱਚ ਜੋੜਦਾ ਹੈ।",
  "ਉਹ ਤਿਕੋਣ ਹੀ ਗੈਮਟ ਹੈ: ਹਰ ਰੰਗ ਜੋ ਸਿਸਟਮ ਦੁਬਾਰਾ ਪੈਦਾ ਕਰ ਸਕਦਾ ਹੈ, ਉਸਦੇ ਅੰਦਰ ਰਹਿੰਦਾ ਹੈ।",
  "ਅਤੇ ਇੱਕ ਚੀਜ਼ ਕਦੇ ਨਹੀਂ ਬਦਲਦੀ: ਚਿੱਟਾ ਬਿੰਦੂ, D65, ਵਿਚਕਾਰ ਬੈਠਾ ਦਿਨ ਦੀ ਰੌਸ਼ਨੀ ਵਾਲਾ ਚਿੱਟਾ।",
  "ਮਿਆਰ ਇਸ ਲਈ ਵੱਖਰੇ ਹਨ ਕਿਉਂਕਿ ਉਹਨਾਂ ਦੇ ਤਿਕੋਣ ਵੱਖਰੇ ਹਨ।"],
 ["ਪਰ ਇੱਕ ਮਿਆਰ ਸਿਰਫ਼ ਇਸਦੇ ਤਿਕੋਣ ਤੋਂ ਵੱਧ ਹੈ: ਹਰ ਦਸਤਾਵੇਜ਼ ਇੱਕ ਪੂਰਾ ਪੈਕੇਜ ਹੈ।",
  "ਇਹ ਪ੍ਰਾਇਮਰੀਆਂ ਅਤੇ ਚਿੱਟੇ ਬਿੰਦੂ ਨੂੰ ਤੈਅ ਕਰਦਾ ਹੈ, ਅਤੇ ਨਾਲ ਹੀ ਰੈਜ਼ੋਲਿਊਸ਼ਨ, ਫਰੇਮ ਰੇਟ, ਸਕੈਨਿੰਗ, ਬਿੱਟ ਡੂੰਘਾਈ, ਅਤੇ ਰੰਗ ਕਿਵੇਂ ਨੰਬਰ ਬਣਦੇ ਹਨ।",
  "Rec.601, 1982 ਤੋਂ, ਨੇ ਐਨਾਲਾਗ ਟੈਲੀਵਿਜ਼ਨ ਨੂੰ ਡਿਜੀਟਲ ਵੀਡੀਓ ਵਿੱਚ ਬਦਲਿਆ: ਹਰ ਲਾਈਨ ਵਿੱਚ 720 ਨਮੂਨੇ, 486 ਜਾਂ 576 ਲਾਈਨਾਂ, ਇੰਟਰਲੇਸਡ, 25 ਫਰੇਮ ਪ੍ਰਤੀ ਸਕਿੰਟ ਜਾਂ 30 ਤੋਂ ਥੋੜ੍ਹਾ ਘੱਟ।",
  "Rec.709, 1990 ਦੇ ਦਹਾਕੇ ਵਿੱਚ, ਨੇ ਇਸਨੂੰ ਹਾਈ ਡੈਫੀਨਿਸ਼ਨ ਲਈ ਦੁਬਾਰਾ ਬਣਾਇਆ: 1920 ਗੁਣਾ 1080, 16:9 ਵਿੱਚ, ਪ੍ਰੋਗਰੈਸਿਵ, ਫਰੇਮ ਰੇਟ 24 ਤੋਂ 60 ਤੱਕ।",
  "ਇਸਦਾ ਤਿਕੋਣ ਉਸੇ D65 'ਤੇ ਥੋੜ੍ਹਾ ਵੱਡਾ ਹੁੰਦਾ ਹੈ।",
  "ਅਤੇ ਮੋੜ ਇਹ ਹੈ: sRGB ਬਿਲਕੁਲ ਉਹੀ ਪ੍ਰਾਇਮਰੀਆਂ ਅਤੇ ਉਹੀ ਚਿੱਟਾ ਬਿੰਦੂ ਵਰਤਦਾ ਹੈ, ਇਸ ਲਈ HD ਰੰਗ ਵੈੱਬ ਦੇ ਰੰਗ ਵੀ ਹਨ।"],
 ["Rec.2020, 2012 ਤੋਂ, ਪੈਕੇਜ ਨੂੰ ਅਲਟਰਾ ਹਾਈ ਡੈਫੀਨਿਸ਼ਨ ਵੱਲ ਲੈ ਜਾਂਦਾ ਹੈ: 4K ਅਤੇ 8K ਤਸਵੀਰਾਂ, ਸਿਰਫ਼ ਪ੍ਰੋਗਰੈਸਿਵ, 10 ਜਾਂ 12 ਬਿੱਟ ਡੂੰਘੇ, ਫਰੇਮ ਰੇਟ 120 ਤੱਕ।",
  "ਅਤੇ ਤਿਕੋਣ ਛਾਲ ਮਾਰਦਾ ਹੈ: ਇਸਦੀਆਂ ਤਿੰਨ ਪ੍ਰਾਇਮਰੀਆਂ ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਨਕਸ਼ੇ ਦੇ ਕਿਨਾਰੇ 'ਤੇ ਹੀ ਬੈਠੀਆਂ ਹਨ, ਸ਼ੁੱਧ ਰੰਗ ਦੀਆਂ ਇੱਕੋ-ਇੱਕ ਤਰੰਗ-ਲੰਬਾਈਆਂ।",
  "Rec.2100, 2016 ਤੋਂ, ਉਹੀ ਚੌੜਾ ਗੈਮਟ ਅਤੇ ਉਹੀ ਫਰੇਮ-ਰੇਟ ਰੇਂਜ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਇੱਕੋ ਬਚੀ ਚੀਜ਼ ਬਦਲਦਾ ਹੈ: ਚਮਕ ਨੂੰ ਕਿਵੇਂ ਏਨਕੋਡ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।",
  "ਪੁਰਾਣੀ ਗਾਮਾ ਕਰਵ ਬਾਹਰ; ਅੰਦਰ ਆਉਂਦੇ ਹਨ PQ ਅਤੇ HLG, ਦੋ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ ਜੋ ਉੱਚ ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਲਈ ਬਣੇ ਹਨ।",
  "ਇਹ HDR ਟੈਲੀਵਿਜ਼ਨ ਹੈ, ਅਤੇ ਪੈਟਰਨ ਹੀ ਗੱਲ ਹੈ: ਹਰ ਪੀੜ੍ਹੀ ਪੈਕੇਜ ਦੀ ਸ਼ਕਲ ਰੱਖਦੀ ਹੈ, ਅਤੇ ਇਸਦੇ ਹਰ ਨੰਬਰ ਨੂੰ ਚੌੜਾ ਕਰਦੀ ਹੈ।"],
 ["ਇੱਕ ਹਿੱਸਾ ਜੋ Rec.709 ਨੇ ਖੁੱਲ੍ਹਾ ਛੱਡਿਆ: ਡਿਸਪਲੇ ਖੁਦ ਸਿਗਨਲ ਨਾਲ ਕੀ ਕਰਦਾ ਹੈ।",
  "BT.1886, 2011 ਤੋਂ, ਨੇ ਉਹ ਖਾਲੀ ਥਾਂ ਭਰੀ: ਇਹ ਸਟੈਂਡਰਡ ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਲਈ ਹਵਾਲਾ ਡਿਸਪਲੇ ਕਰਵ ਹੈ।",
  "ਲਗਭਗ 2.4 ਦਾ ਗਾਮਾ, ਕਾਲੇ 'ਤੇ ਇੱਕ ਛੋਟੇ ਜਿਹੇ ਔਫਸੈੱਟ ਨਾਲ: ਪੁਰਾਣੇ CRT ਸਟੂਡੀਓ ਮਾਨੀਟਰਾਂ ਦਾ ਜਵਾਬ, ਲਿਖਿਆ ਗਿਆ ਤਾਂ ਜੋ ਹਰ ਸਕ੍ਰੀਨ ਇੱਕੋ ਨਿਸ਼ਾਨੇ 'ਤੇ ਟਿਕੇ।",
  "ਇਹ ਰੰਗ ਬਾਰੇ ਕੁਝ ਨਹੀਂ ਕਹਿੰਦਾ: ਸਿਰਫ਼ ਇਹ ਕਿ ਅੰਦਰ ਆਉਂਦੀ ਚਮਕ ਬਾਹਰ ਜਾਂਦੀ ਚਮਕ ਕਿਵੇਂ ਬਣਦੀ ਹੈ।"],
 ["ਆਖਰੀ ਦਸਤਾਵੇਜ਼ ਤਸਵੀਰਾਂ ਬਣਾਉਣ ਦਾ ਤਰੀਕਾ ਬਿਲਕੁਲ ਨਹੀਂ ਹੈ: ਇਹ ਉਹਨਾਂ 'ਤੇ ਲੇਬਲ ਲਗਾਉਣ ਦਾ ਸ਼ਬਦਕੋਸ਼ ਹੈ।",
  "H.273, ਜਿਸਨੂੰ CICP ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਹਰ ਰੰਗ ਚੋਣ ਨੂੰ ਇੱਕ ਨੰਬਰ ਦਿੰਦਾ ਹੈ: ਕਿਹੜੀਆਂ ਪ੍ਰਾਇਮਰੀਆਂ, ਕਿਹੜਾ ਟ੍ਰਾਂਸਫਰ, ਕਿਹੜਾ ਮੈਟ੍ਰਿਕਸ।",
  "ਉਹ ਤਿੰਨ ਨੰਬਰ ਸਟ੍ਰੀਮ ਅਤੇ ਫਾਈਲ ਦੇ ਅੰਦਰ ਸਫ਼ਰ ਕਰਦੇ ਹਨ, H.264, H.265, ਅਤੇ ਉਸ ਤੋਂ ਬਾਅਦ ਆਏ ਕੋਡੈਕਾਂ ਵਿੱਚ।",
  "ਇਸ ਲਈ ਇੱਕ ਪਲੇਅਰ ਜਾਣਦਾ ਹੈ ਕਿ ਨੰਬਰਾਂ ਦਾ ਮਤਲਬ 601, 709 ਜਾਂ 2020 ਹੈ, ਅਤੇ ਤਸਵੀਰ ਨੂੰ ਉਸੇ ਤਰ੍ਹਾਂ ਵਿਖਾਉਂਦਾ ਹੈ ਜਿਵੇਂ ਉਹ ਦਿਖਣੀ ਚਾਹੀਦੀ ਸੀ।"],
]

LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt": PT, "zh": ZH, "pa": PA}
LANG_NAMES = {"fr": "Français", "es": "Español", "it": "Italiano", "pt": "Português", "zh": "中文（简体）", "pa": "ਪੰਜਾਬੀ"}
def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])
def seg_durs():
    ds = []
    for b in range(1, 7):
        seg = os.path.join(HERE, "out", "seg", f"seg{b}.mp4")
        ds.append(dur(seg) if os.path.exists(seg) else dur(os.path.join(HERE, "audio", f"beat{b}.mp3")) / ATEMPO)
    return ds
def weight(s): return len(s.split()) if " " in s else len(s)
def srt_time(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
def beat_chunks(beat, lang):
    """Cues for one beat: every sentence chunked by panels.cue_chunks.
    English uses the PIL line measure too, so its cues are identical
    to the burned portrait .ass cues."""
    measure = (lambda t: len(panels.cap_lines(t))) if lang == "en" else None
    return [c for s in beat for c in panels.cue_chunks(s, lang, measure)]


def write_srt(lang, beats, ds):
    lines, n, offset = [], 0, 0.0
    for beat, d in zip(beats, ds):
        chunks = beat_chunks(beat, lang)
        total = sum(weight(c) for c in chunks); t = offset
        for s in chunks:
            sd = d * weight(s) / total; n += 1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t+sd)}\n{s}\n"); t += sd
        offset += d
    path = os.path.join(SUBS, f"ep14-bt-standards.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f: f.write("\n".join(lines))
    return path, n
def write_script_md(lang, beats):
    out = [f"# Episode 14 — What is ITU Recommendations BT Standards? — script ({LANG_NAMES[lang]})\n",
           "Machine draft — native review recommended before publishing.\n",
           "Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.\n"]
    for i, beat in enumerate(beats):
        out.append(f"## Beat {i+1} — {panels.TITLES[i]}"); out.append('"' + " ".join(beat) + '"\n')
    path = os.path.join(HERE, f"script.{lang}.md")
    with open(path, "w", encoding="utf-8") as f: f.write("\n".join(out))
    return path
def main():
    ds = seg_durs(); print("segment durations:", [round(d, 2) for d in ds], "total", round(sum(ds), 2))
    counts = {}
    for lang, beats in LANGS.items():
        assert len(beats) == 6, lang
        for b, (tb, eb) in enumerate(zip(beats, EN)):
            assert len(tb) == len(eb), f"{lang} beat {b+1}: {len(tb)} != {len(eb)} sentences (EN {eb})"
        p, n = write_srt(lang, beats, ds); counts[lang] = n; print("srt", p, n, "cues")
        if lang != "en": print("script", write_script_md(lang, beats))
    print("cue counts per language (differ by design):", counts)
if __name__ == "__main__": main()
