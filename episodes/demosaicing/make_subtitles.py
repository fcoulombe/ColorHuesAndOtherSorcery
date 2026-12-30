"""Subtitles for the Demosaicing episode — What is Demosaicing?

Created Dec 30, 2026, with the episode (Ep53 of the 172-episode
order, Cameras section). Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian,
Brazilian Portuguese, European Portuguese, Chinese and Punjabi
(one label per language, Portuguese split as the sole exception —
the series pattern). Translations are machine drafts (see the
script.<lang>.md headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/demosaicing.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/demosaicing.en.studio.srt (English, pre-shifted by the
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




FR = [["Ouvrez une capture brute avant tout traitement et il n'y a aucune photographie — seulement la mosaïque : chaque photosite ne retient que la luminosité d'une seule couleur, le rouge ici, le vert là, le bleu plus loin.",
  "Un pixel terminé a besoin des trois.",
  "Donc deux des trois valeurs de chaque pixel sont manquantes, et elles manquent selon un motif : un site rouge a des voisins verts sur quatre côtés et des bleus sur les diagonales.",
  "Le démosaïquage est la reconstruction — l'ensemble des algorithmes qui estime les deux couleurs absentes à chaque photosite, transformant un damier de mesures en l'image continue que l'œil attend."],
 ["L'estimation la plus simple est une moyenne.",
  "Pour trouver la valeur verte à un photosite rouge, faites la moyenne des quatre voisins verts autour de lui ; le bleu vient des quatre bleus diagonaux.",
  "C'est le démosaïquage bilinéaire, et il fonctionne parce que le monde est localement lisse — une surface change rarement de couleur entre un photosite et le suivant.",
  "Le vert est le canal facile : il a été échantillonné deux fois plus densément, donc sa reconstruction est presque une formalité, et avec elle le détail de l'image, puisque le détail repose sur la luminance nourrie par le vert.",
  "Le rouge et le bleu, échantillonnés à moitié de densité, reviennent plus doux — le premier indice que cette reconstruction a des modes d'échec."],
 ["La moyenne échoue exactement là où l'image devient intéressante : aux contours.",
  "Mélangez à travers une frontière nette et l'estimation invente des couleurs qui n'étaient jamais là — des franges de fausses couleurs le long des contours à fort contraste, et une fermeture éclair de teintes alternées rampant le long des lignes droites.",
  "Les meilleurs algorithmes refusent de moyenner aveuglément.",
  "Ils mesurent les gradients autour de chaque site et interpolent le long d'un contour, jamais à travers, de sorte que la frontière survit à la reconstruction.",
  "Le détail fin et répétitif défait même cela : photographiez un tissage de tissu près de la fréquence propre du motif et les deux grilles battent l'une contre l'autre en moiré — des ondulations arc-en-ciel qui n'appartiennent à aucun fil du tissu.",
  "C'est pourquoi beaucoup d'appareils photo posent un filtre passe-bas optique sur le capteur, un léger flou délibéré, échangeant un murmure de netteté contre le silence des artefacts."],
 ["Rien de tout cela n'est visible dans l'image terminée, et tout y est.",
  "Chaque JPEG qu'un appareil photo a jamais écrit est passé par un démosaïquage — dans le processeur de l'appareil si la prise a été enregistrée en JPEG, dans un convertisseur si elle a été enregistrée en brut — et la qualité de cette seule étape est inscrite dans les contours de tout ce que vous photographiez.",
  "Deux convertisseurs nourris du même fichier brut rendront des images visiblement différentes, parce que les mesures sont fixes mais que les estimations sont un choix.",
  "Le capteur propose ; le démosaïquage dispose.",
  "Et il existe un moyen de garder la proposition elle-même, intacte, et de faire les choix plus tard.",
  "Ensuite : le fichier qui garde la mosaïque — le raw de l'appareil."]]
ES = [["Abre una captura en bruto antes de cualquier procesamiento y no hay ninguna fotografía — solo el mosaico: cada fotositio guarda el brillo de un solo color, rojo aquí, verde allá, azul más lejos.",
  "Un píxel terminado necesita los tres.",
  "Así que dos de los tres valores de cada píxel faltan, y faltan siguiendo un patrón: un sitio rojo tiene vecinos verdes en cuatro lados y azules en las diagonales.",
  "El demosaicing es la reconstrucción — el conjunto de algoritmos que estima los dos colores ausentes en cada fotositio, convirtiendo un tablero de mediciones en la imagen continua que el ojo espera."],
 ["La estimación más simple es un promedio.",
  "Para hallar el valor verde en un fotositio rojo, promedia los cuatro vecinos verdes que lo rodean; el azul viene de los cuatro azules diagonales.",
  "Eso es el demosaicing bilineal, y funciona porque el mundo es localmente suave — una superficie rara vez cambia de color entre un fotositio y el siguiente.",
  "El verde es el canal fácil: fue muestreado con el doble de densidad, así que su reconstrucción es casi una formalidad, y con ella el detalle de la imagen, ya que el detalle cabalga sobre la luminancia alimentada por el verde.",
  "El rojo y el azul, muestreados a la mitad de densidad, vuelven más suaves — el primer indicio de que esta reconstrucción tiene modos de fallo."],
 ["Promediar falla exactamente donde la imagen se pone interesante: en los bordes.",
  "Mezcla a través de una frontera dura y la estimación inventa colores que nunca estuvieron allí — franjas de color falso a lo largo de bordes de alto contraste, y una cremallera de tintes alternos arrastrándose por las líneas rectas.",
  "Los mejores algoritmos se niegan a promediar a ciegas.",
  "Miden los gradientes alrededor de cada sitio e interpolan a lo largo de un borde, nunca a través de él, de modo que la frontera sobrevive a la reconstrucción.",
  "El detalle fino y repetitivo derrota incluso eso: fotografía el tejido de una tela cerca de la frecuencia propia del patrón y las dos rejillas baten entre sí en muaré — ondulaciones arcoíris que no pertenecen a ningún hilo de la tela.",
  "Por eso muchas cámaras colocan un filtro paso bajo óptico sobre el sensor, un ligero desenfoque deliberado, intercambiando un susurro de nitidez por el silencio de los artefactos."],
 ["Nada de esto es visible en la imagen terminada, y todo está ahí dentro.",
  "Cada JPEG que una cámara ha escrito alguna vez pasó por un demosaicing — en el procesador de la cámara si la toma se guardó como JPEG, en un convertidor si se guardó en bruto — y la calidad de ese único paso está escrita en los bordes de todo lo que fotografías.",
  "Dos convertidores alimentados con el mismo archivo bruto devolverán imágenes visiblemente diferentes, porque las mediciones son fijas pero las estimaciones son una elección.",
  "El sensor propone; el demosaicing dispone.",
  "Y hay una manera de conservar la propuesta misma, intacta, y hacer las elecciones después.",
  "A continuación: el archivo que guarda el mosaico — el raw de la cámara."]]
IT = [["Apri una cattura grezza prima di qualsiasi elaborazione e non c'è nessuna fotografia — solo il mosaico: ogni fotosito trattiene la luminosità di un solo colore, rosso qui, verde là, blu più in là.",
  "Un pixel finito ha bisogno di tutti e tre.",
  "Quindi due dei tre valori di ogni singolo pixel mancano, e mancano secondo uno schema: un sito rosso ha vicini verdi su quattro lati e blu sulle diagonali.",
  "Il demosaicing è la ricostruzione — l'insieme di algoritmi che stima i due colori assenti in ogni fotosito, trasformando una scacchiera di misure nell'immagine continua che l'occhio si aspetta."],
 ["La stima più semplice è una media.",
  "Per trovare il valore verde in un fotosito rosso, fai la media dei quattro vicini verdi intorno a lui; il blu viene dai quattro blu diagonali.",
  "Questo è il demosaicing bilineare, e funziona perché il mondo è localmente liscio — una superficie cambia raramente colore tra un fotosito e il successivo.",
  "Il verde è il canale facile: è stato campionato con densità doppia, quindi la sua ricostruzione è quasi una formalità, e con essa il dettaglio dell'immagine, dato che il dettaglio viaggia sulla luminanza alimentata dal verde.",
  "Il rosso e il blu, campionati a metà densità, tornano più morbidi — il primo indizio che questa ricostruzione ha modalità di fallimento."],
 ["La media fallisce esattamente dove l'immagine si fa interessante: ai bordi.",
  "Mescola attraverso un confine netto e la stima inventa colori che non c'erano mai stati — frange di falso colore lungo i bordi ad alto contrasto, e una cerniera di tinte alternate che striscia lungo le linee rette.",
  "Gli algoritmi migliori rifiutano di mediare alla cieca.",
  "Misurano i gradienti intorno a ogni sito e interpolano lungo un bordo, mai attraverso, così il confine sopravvive alla ricostruzione.",
  "Il dettaglio fine e ripetitivo sconfigge anche quello: fotografa la trama di un tessuto vicino alla frequenza propria del motivo e le due griglie battono l'una contro l'altra in moiré — increspature arcobaleno che non appartengono a nessun filo del tessuto.",
  "È per questo che molte fotocamere pongono un filtro passa-basso ottico sul sensore, una leggera sfocatura deliberata, scambiando un sussurro di nitidezza con il silenzio degli artefatti."],
 ["Niente di tutto questo è visibile nell'immagine finita, e tutto è lì dentro.",
  "Ogni JPEG che una fotocamera abbia mai scritto è passato attraverso un demosaicing — nel processore della fotocamera se lo scatto è stato salvato come JPEG, in un convertitore se è stato salvato in grezzo — e la qualità di quel singolo passaggio è scritta nei bordi di tutto ciò che fotografi.",
  "Due convertitori alimentati con lo stesso file grezzo restituiranno immagini visibilmente diverse, perché le misure sono fisse ma le stime sono una scelta.",
  "Il sensore propone; il demosaicing dispone.",
  "E c'è un modo per conservare la proposta stessa, intatta, e fare le scelte in seguito.",
  "A seguire: il file che conserva il mosaico — il raw della fotocamera."]]
PT_BR = [["Abra uma captura bruta antes de qualquer processamento e não há fotografia nenhuma — só o mosaico: cada fotossítio guarda o brilho de uma única cor, vermelho aqui, verde ali, azul mais adiante.",
  "Um pixel pronto precisa das três.",
  "Então dois dos três valores de cada pixel estão faltando, e estão faltando num padrão: um sítio vermelho tem vizinhos verdes nos quatro lados e azuis nas diagonais.",
  "A demosaicação é a reconstrução — o conjunto de algoritmos que estima as duas cores ausentes em cada fotossítio, transformando um tabuleiro de medições na imagem contínua que o olho espera."],
 ["A estimativa mais simples é uma média.",
  "Para achar o valor verde num fotossítio vermelho, tire a média dos quatro vizinhos verdes ao redor dele; o azul vem dos quatro azuis diagonais.",
  "Isso é a demosaicação bilinear, e funciona porque o mundo é localmente suave — uma superfície raramente muda de cor entre um fotossítio e o seguinte.",
  "O verde é o canal fácil: ele foi amostrado com o dobro da densidade, então a reconstrução dele é quase uma formalidade, e com ela o detalhe da imagem, já que o detalhe pega carona na luminância alimentada pelo verde.",
  "O vermelho e o azul, amostrados com metade da densidade, voltam mais suaves — o primeiro sinal de que essa reconstrução tem modos de falha."],
 ["Tirar a média falha exatamente onde a imagem fica interessante: nas bordas.",
  "Misture através de uma fronteira dura e a estimativa inventa cores que nunca estiveram lá — franjas de cor falsa ao longo de bordas de alto contraste, e um zíper de tons alternados rastejando pelas linhas retas.",
  "Algoritmos melhores se recusam a tirar médias cegamente.",
  "Eles medem os gradientes ao redor de cada sítio e interpolam ao longo de uma borda, nunca através dela, para que a fronteira sobreviva à reconstrução.",
  "O detalhe fino e repetitivo derrota até isso: fotografe a trama de um tecido perto da frequência do próprio padrão e as duas grades batem uma contra a outra em moiré — ondulações de arco-íris que não pertencem a nenhum fio do tecido.",
  "É por isso que muitas câmeras colocam um filtro passa-baixas óptico sobre o sensor, um leve desfoque deliberado, trocando um sussurro de nitidez pelo silêncio dos artefatos."],
 ["Nada disso é visível na imagem pronta, e tudo está lá dentro.",
  "Cada JPEG que uma câmera já escreveu passou por uma demosaicação — no processador da câmera se a foto foi salva como JPEG, num conversor se foi salva em bruto — e a qualidade dessa única etapa está escrita nas bordas de tudo o que você fotografa.",
  "Dois conversores alimentados com o mesmo arquivo bruto vão devolver imagens visivelmente diferentes, porque as medições são fixas, mas as estimativas são uma escolha.",
  "O sensor propõe; a demosaicação dispõe.",
  "E existe um jeito de guardar a proposta em si, intocada, e fazer as escolhas depois.",
  "A seguir: o arquivo que guarda o mosaico — o raw da câmera."]]
PT_PT = [["Abra uma captura em bruto antes de qualquer processamento e não há fotografia nenhuma — apenas o mosaico: cada fotossítio retém o brilho de uma só cor, vermelho aqui, verde ali, azul mais adiante.",
  "Um pixel acabado precisa das três.",
  "Logo, dois dos três valores de cada pixel estão em falta, e estão em falta segundo um padrão: um sítio vermelho tem vizinhos verdes nos quatro lados e azuis nas diagonais.",
  "A demosaicação é a reconstrução — o conjunto de algoritmos que estima as duas cores ausentes em cada fotossítio, transformando um tabuleiro de medições na imagem contínua que o olho espera."],
 ["A estimativa mais simples é uma média.",
  "Para encontrar o valor verde num fotossítio vermelho, calcule a média dos quatro vizinhos verdes em redor dele; o azul vem dos quatro azuis diagonais.",
  "Isto é a demosaicação bilinear, e funciona porque o mundo é localmente suave — uma superfície raramente muda de cor entre um fotossítio e o seguinte.",
  "O verde é o canal fácil: foi amostrado com o dobro da densidade, pelo que a sua reconstrução é quase uma formalidade, e com ela o detalhe da imagem, dado que o detalhe viaja na luminância alimentada pelo verde.",
  "O vermelho e o azul, amostrados com metade da densidade, regressam mais suaves — o primeiro indício de que esta reconstrução tem modos de falha."],
 ["A média falha exactamente onde a imagem se torna interessante: nas arestas.",
  "Misture através de uma fronteira dura e a estimativa inventa cores que nunca lá estiveram — franjas de cor falsa ao longo de arestas de alto contraste, e um fecho-éclair de tons alternados a rastejar pelas linhas rectas.",
  "Os algoritmos melhores recusam-se a fazer médias cegamente.",
  "Medem os gradientes em redor de cada sítio e interpolam ao longo de uma aresta, nunca através dela, para que a fronteira sobreviva à reconstrução.",
  "O detalhe fino e repetitivo derrota até isso: fotografe a trama de um tecido perto da frequência do próprio padrão e as duas grelhas batem uma contra a outra em moiré — ondulações arco-íris que não pertencem a nenhum fio do tecido.",
  "É por isso que muitas câmaras colocam um filtro passa-baixo óptico sobre o sensor, uma ligeira desfocagem deliberada, trocando um sussurro de nitidez pelo silêncio dos artefactos."],
 ["Nada disto é visível na imagem acabada, e tudo lá está dentro.",
  "Cada JPEG que uma câmara alguma vez escreveu passou por uma demosaicação — no processador da câmara se a fotografia foi guardada como JPEG, num conversor se foi guardada em bruto — e a qualidade dessa única etapa está escrita nas arestas de tudo o que fotografa.",
  "Dois conversores alimentados com o mesmo ficheiro em bruto devolverão imagens visivelmente diferentes, porque as medições são fixas mas as estimativas são uma escolha.",
  "O sensor propõe; a demosaicação dispõe.",
  "E há uma maneira de guardar a proposta em si, intocada, e fazer as escolhas mais tarde.",
  "A seguir: o ficheiro que guarda o mosaico — o raw da câmara."]]
ZH = [["在任何处理之前打开一份原始捕获，里面没有照片——只有马赛克：每个感光点只保存一种颜色的亮度，这里是红，那里是绿，更远处是蓝。",
  "一个完整的像素需要全部三种。",
  "所以每个像素的三个值中有两个缺失，而且缺失是有规律的：一个红色点在四边有绿色邻居，在对角线上有蓝色邻居。",
  "去马赛克就是重建——它是一组算法，估算每个感光点缺失的两种颜色，把一盘棋盘式的测量变成眼睛所期待的连续图像。"],
 ["最简单的估算就是取平均。",
  "要在一个红色感光点处求绿色值，就对它周围的四个绿色邻居取平均；蓝色则来自四个对角线上的蓝色。",
  "这就是双线性去马赛克，它之所以有效，是因为世界在局部是平滑的——一个表面很少在相邻两个感光点之间改变颜色。",
  "绿色是最容易的通道：它的采样密度是两倍，所以它的重建几乎只是例行公事，图像的细节也随之而来，因为细节承载于由绿色供给的亮度之上。",
  "红色和蓝色以一半的密度采样，重建回来更柔和——这是这套重建存在失效模式的第一个征兆。"],
 ["平均恰恰在画面变得有趣的地方失效：边缘处。",
  "跨越一条硬边界混合，估算就会发明出从未存在过的颜色——高对比边缘沿线的假色条纹，以及沿着直线爬行的交替色调拉链。",
  "更好的算法拒绝盲目地取平均。",
  "它们测量每个点周围的梯度，沿着边缘插值，绝不跨过边缘，于是边界在重建中得以保留。",
  "细密的重复细节连这也能击败：拍摄一块织物纹理，当它接近图案自身的频率时，两张网格彼此拍频，形成摩尔纹——不属于布中任何一根线的彩虹波纹。",
  "这就是为什么许多相机要在传感器上加一层光学低通滤镜，一种刻意的轻微模糊，用一丝锐度换取伪像的沉默。"],
 ["这一切在成品照片里都看不见，而这一切又都在里面。",
  "相机写出的每一张 JPEG 都经过了去马赛克——若以 JPEG 保存则在相机处理器中，若以原始格式保存则在转换器中——而这一步的质量写在你所拍一切事物的边缘里。",
  "两个转换器喂入同一份原始文件，会交回明显不同的照片，因为测量是固定的，而估算是选择。",
  "传感器提出提议；去马赛克作出决定。",
  "而且有一种办法可以把提议本身原封不动地保留下来，把选择留到以后。",
  "接下来：保存马赛克的文件——相机原始文件。"]]
PA = [["ਕਿਸੇ ਵੀ ਪ੍ਰੋਸੈਸਿੰਗ ਤੋਂ ਪਹਿਲਾਂ ਇੱਕ ਕੱਚੀ ਕੈਪਚਰ ਖੋਲ੍ਹੋ ਅਤੇ ਉੱਥੇ ਕੋਈ ਫੋਟੋਗ੍ਰਾਫ ਨਹੀਂ ਹੈ — ਸਿਰਫ਼ ਮੋਜ਼ੇਇਕ ਹੈ: ਹਰ ਫੋਟੋਸਾਈਟ ਇੱਕੋ ਰੰਗ ਦੀ ਚਮਕ ਰੱਖਦਾ ਹੈ, ਇੱਥੇ ਲਾਲ, ਉੱਥੇ ਹਰਾ, ਹੋਰ ਅੱਗੇ ਨੀਲਾ।",
  "ਇੱਕ ਮੁਕੰਮਲ ਪਿਕਸਲ ਨੂੰ ਤਿੰਨੋਂ ਚਾਹੀਦੇ ਹਨ।",
  "ਇਸ ਲਈ ਹਰ ਇੱਕ ਪਿਕਸਲ ਦੇ ਤਿੰਨ ਮੁੱਲਾਂ ਵਿੱਚੋਂ ਦੋ ਗਾਇਬ ਹਨ, ਅਤੇ ਉਹ ਇੱਕ ਪੈਟਰਨ ਵਿੱਚ ਗਾਇਬ ਹਨ: ਇੱਕ ਲਾਲ ਸਾਈਟ ਦੇ ਚਾਰ ਪਾਸੇ ਹਰੇ ਗੁਆਂਢੀ ਹਨ ਅਤੇ ਵਿਕਰਨਾਂ 'ਤੇ ਨੀਲੇ।",
  "ਡੀਮੋਜ਼ੇਇਕਿੰਗ ਪੁਨਰ-ਨਿਰਮਾਣ ਹੈ — ਐਲਗੋਰਿਦਮਾਂ ਦਾ ਉਹ ਸਮੂਹ ਜੋ ਹਰ ਫੋਟੋਸਾਈਟ 'ਤੇ ਦੋ ਗਾਇਬ ਰੰਗਾਂ ਦਾ ਅੰਦਾਜ਼ਾ ਲਾਉਂਦਾ ਹੈ, ਮਾਪਾਂ ਦੇ ਇੱਕ ਸ਼ਤਰੰਜ-ਬੋਰਡ ਨੂੰ ਉਸ ਨਿਰੰਤਰ ਤਸਵੀਰ ਵਿੱਚ ਬਦਲਦਾ ਹੈ ਜਿਸਦੀ ਅੱਖ ਉਮੀਦ ਕਰਦੀ ਹੈ।"],
 ["ਸਭ ਤੋਂ ਸਰਲ ਅੰਦਾਜ਼ਾ ਔਸਤ ਹੈ।",
  "ਇੱਕ ਲਾਲ ਫੋਟੋਸਾਈਟ 'ਤੇ ਹਰਾ ਮੁੱਲ ਲੱਭਣ ਲਈ, ਉਸਦੇ ਆਲੇ-ਦੁਆਲੇ ਦੇ ਚਾਰ ਹਰੇ ਗੁਆਂਢੀਆਂ ਦੀ ਔਸਤ ਲਓ; ਨੀਲਾ ਚਾਰ ਵਿਕਰਨ ਨੀਲਿਆਂ ਤੋਂ ਆਉਂਦਾ ਹੈ।",
  "ਇਹ ਦਵਿ-ਰੇਖੀ ਡੀਮੋਜ਼ੇਇਕਿੰਗ ਹੈ, ਅਤੇ ਇਹ ਇਸ ਲਈ ਕੰਮ ਕਰਦੀ ਹੈ ਕਿਉਂਕਿ ਸੰਸਾਰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਮੁਲਾਇਮ ਹੈ — ਇੱਕ ਸਤ੍ਹਾ ਇੱਕ ਫੋਟੋਸਾਈਟ ਅਤੇ ਅਗਲੇ ਵਿਚਕਾਰ ਬਹੁਤ ਘੱਟ ਹੀ ਆਪਣਾ ਰੰਗ ਬਦਲਦੀ ਹੈ।",
  "ਹਰਾ ਆਸਾਨ ਚੈਨਲ ਹੈ: ਇਹ ਦੁੱਗਣੀ ਘਣਤਾ 'ਤੇ ਨਮੂਨਾ ਲਿਆ ਗਿਆ ਸੀ, ਇਸ ਲਈ ਇਸਦਾ ਪੁਨਰ-ਨਿਰਮਾਣ ਲਗਭਗ ਇੱਕ ਰਸਮ ਹੈ, ਅਤੇ ਇਸਦੇ ਨਾਲ ਤਸਵੀਰ ਦਾ ਵੇਰਵਾ ਵੀ, ਕਿਉਂਕਿ ਵੇਰਵਾ ਹਰੇ-ਪੋਸ਼ਿਤ ਪ੍ਰਕਾਸ਼ 'ਤੇ ਸਵਾਰ ਹੁੰਦਾ ਹੈ।",
  "ਲਾਲ ਅਤੇ ਨੀਲਾ, ਅੱਧੀ ਘਣਤਾ 'ਤੇ ਨਮੂਨੇ ਲਏ ਗਏ, ਨਰਮ ਹੋ ਕੇ ਵਾਪਸ ਆਉਂਦੇ ਹਨ — ਪਹਿਲਾ ਸੰਕੇਤ ਕਿ ਇਸ ਪੁਨਰ-ਨਿਰਮਾਣ ਦੇ ਅਸਫਲਤਾ ਢੰਗ ਹਨ।"],
 ["ਔਸਤ ਠੀਕ ਉੱਥੇ ਅਸਫਲ ਹੁੰਦੀ ਹੈ ਜਿੱਥੇ ਤਸਵੀਰ ਦਿਲਚਸਪ ਬਣਦੀ ਹੈ: ਕਿਨਾਰਿਆਂ 'ਤੇ।",
  "ਇੱਕ ਸਖ਼ਤ ਸਰਹੱਦ ਦੇ ਪਾਰ ਮਿਲਾਓ ਅਤੇ ਅੰਦਾਜ਼ਾ ਉਹ ਰੰਗ ਘੜ ਲੈਂਦਾ ਹੈ ਜੋ ਕਦੇ ਉੱਥੇ ਸਨ ਹੀ ਨਹੀਂ — ਉੱਚ-ਵਿਪਰੀਤ ਕਿਨਾਰਿਆਂ ਦੇ ਨਾਲ ਝੂਠੇ ਰੰਗ ਦੀਆਂ ਝਾਲਰਾਂ, ਅਤੇ ਸਿੱਧੀਆਂ ਲਾਈਨਾਂ 'ਤੇ ਰੇਂਗਦੀ ਬਦਲਵੇਂ ਰੰਗਾਂ ਦੀ ਇੱਕ ਜ਼ਿੱਪਰ।",
  "ਬਿਹਤਰ ਐਲਗੋਰਿਦਮ ਅੰਨ੍ਹੇਵਾਹ ਔਸਤ ਕਰਨ ਤੋਂ ਇਨਕਾਰ ਕਰਦੇ ਹਨ।",
  "ਉਹ ਹਰ ਸਾਈਟ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਦੇ ਢਲਾਨ ਮਾਪਦੇ ਹਨ ਅਤੇ ਕਿਨਾਰੇ ਦੇ ਨਾਲ-ਨਾਲ ਇੰਟਰਪੋਲੇਟ ਕਰਦੇ ਹਨ, ਕਦੇ ਉਸਦੇ ਪਾਰ ਨਹੀਂ, ਤਾਂ ਜੋ ਸਰਹੱਦ ਪੁਨਰ-ਨਿਰਮਾਣ ਵਿੱਚ ਬਚ ਜਾਵੇ।",
  "ਬਾਰੀਕ ਦੁਹਰਾਉਂਦਾ ਵੇਰਵਾ ਇਸਨੂੰ ਵੀ ਹਰਾ ਦਿੰਦਾ ਹੈ: ਕਿਸੇ ਕੱਪੜੇ ਦੀ ਬੁਣਤੀ ਨੂੰ ਪੈਟਰਨ ਦੀ ਆਪਣੀ ਬਾਰੰਬਾਰਤਾ ਦੇ ਨੇੜੇ ਫੋਟੋ ਖਿੱਚੋ ਅਤੇ ਦੋਵੇਂ ਜਾਲੀਆਂ ਇੱਕ-ਦੂਜੇ ਨਾਲ ਟਕਰਾ ਕੇ ਮੋਆਰੇ ਬਣ ਜਾਂਦੀਆਂ ਹਨ — ਸਤਰੰਗੀ ਲਹਿਰਾਂ ਜੋ ਕੱਪੜੇ ਦੇ ਕਿਸੇ ਧਾਗੇ ਦੀਆਂ ਨਹੀਂ ਹਨ।",
  "ਇਸੇ ਲਈ ਬਹੁਤ ਸਾਰੇ ਕੈਮਰੇ ਸੈਂਸਰ 'ਤੇ ਇੱਕ ਆਪਟੀਕਲ ਲੋ-ਪਾਸ ਫਿਲਟਰ ਲਾਉਂਦੇ ਹਨ, ਇੱਕ ਜਾਣ-ਬੁੱਝ ਕੇ ਕੀਤਾ ਹਲਕਾ ਧੁੰਦਲਾਪਨ, ਤਿੱਖਾਪਨ ਦੀ ਇੱਕ ਫੁਸਫੁਸਾਹਟ ਨੂੰ ਕਲਾ-ਕ੍ਰਿਤੀਆਂ ਦੀ ਚੁੱਪ ਨਾਲ ਵਟਾਂਦਰਾ ਕਰਦੇ ਹੋਏ।"],
 ["ਇਸ ਵਿੱਚੋਂ ਕੁਝ ਵੀ ਮੁਕੰਮਲ ਤਸਵੀਰ ਵਿੱਚ ਦਿਖਾਈ ਨਹੀਂ ਦਿੰਦਾ, ਅਤੇ ਇਹ ਸਭ ਉਸਦੇ ਅੰਦਰ ਹੈ।",
  "ਕਿਸੇ ਕੈਮਰੇ ਦੁਆਰਾ ਲਿਖੀ ਹਰ JPEG ਕਦੇ ਨਾ ਕਦੇ ਡੀਮੋਜ਼ੇਇਕਿੰਗ ਵਿੱਚੋਂ ਲੰਘੀ ਹੈ — ਕੈਮਰੇ ਦੇ ਪ੍ਰੋਸੈਸਰ ਵਿੱਚ ਜੇ ਸ਼ਾਟ JPEG ਵਜੋਂ ਸੁਰੱਖਿਅਤ ਕੀਤਾ ਗਿਆ ਸੀ, ਇੱਕ ਕਨਵਰਟਰ ਵਿੱਚ ਜੇ ਇਹ ਕੱਚਾ ਸੁਰੱਖਿਅਤ ਕੀਤਾ ਗਿਆ ਸੀ — ਅਤੇ ਉਸ ਇੱਕ ਕਦਮ ਦੀ ਗੁਣਵੱਤਾ ਤੁਹਾਡੇ ਦੁਆਰਾ ਖਿੱਚੀ ਹਰ ਚੀਜ਼ ਦੇ ਕਿਨਾਰਿਆਂ ਵਿੱਚ ਲਿਖੀ ਹੋਈ ਹੈ।",
  "ਇੱਕੋ ਕੱਚੀ ਫਾਈਲ ਖੁਆਏ ਦੋ ਕਨਵਰਟਰ ਦਿਖਾਈ ਦੇਣ ਯੋਗ ਵੱਖਰੀਆਂ ਤਸਵੀਰਾਂ ਵਾਪਸ ਦੇਣਗੇ, ਕਿਉਂਕਿ ਮਾਪ ਸਥਿਰ ਹਨ ਪਰ ਅੰਦਾਜ਼ੇ ਇੱਕ ਚੋਣ ਹਨ।",
  "ਸੈਂਸਰ ਪ੍ਰਸਤਾਵ ਰੱਖਦਾ ਹੈ; ਡੀਮੋਜ਼ੇਇਕਿੰਗ ਫੈਸਲਾ ਕਰਦੀ ਹੈ।",
  "ਅਤੇ ਪ੍ਰਸਤਾਵ ਨੂੰ ਆਪਣੇ ਆਪ ਨੂੰ, ਅਛੂਤਾ, ਰੱਖਣ ਅਤੇ ਚੋਣਾਂ ਬਾਅਦ ਵਿੱਚ ਕਰਨ ਦਾ ਇੱਕ ਤਰੀਕਾ ਹੈ।",
  "ਅੱਗੇ: ਉਹ ਫਾਈਲ ਜੋ ਮੋਜ਼ੇਇਕ ਨੂੰ ਰੱਖਦੀ ਹੈ — ਕੈਮਰਾ ਰਾਅ।"]]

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
        with open(os.path.join(SUBS, f"demosaicing.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "demosaicing.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Two Missing Colors at Every Pixel',
              2: 'Borrowing from the Neighbors',
              3: 'Edges Are Where It Lies',
              4: 'The Invisible Half of Every Photograph'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Demosaicing? ({NAMES[lang]})",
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
