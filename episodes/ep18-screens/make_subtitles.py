#!/usr/bin/env python3
# Translations in this file are an AI-assisted, file-in/file-out step:
# sentence-aligned text produced with an LLM (manual paste in/out by
# default; optional endpoint config in build-tools/llm_config.py).
"""Sentence-level subtitles for Episode 18 — Screens Technology, 7 languages.
English from panels.DISPLAY; translations sentence-aligned 1:1 (7/6/5/5/7/7
sentences per beat = 37 cues). Timing: word-share within each beat, beat
offsets from out/seg durations. Glossary terms per files/i18n/glossary.md
(display/screen = écran / pantalla / schermo / tela / 显示器 / ਸਕ੍ਰੀਨ).

Cue splitting is sentence-first (panels.split_sentences / panels.
cue_chunks — shared with the burned portrait .ass in panels.py, so both
caption forms carry identical cue texts): a cue never crosses a
sentence boundary, and a sentence too long for one cue (~84 chars /
2 lines; 36 chars for zh) breaks only at a clause boundary — comma,
semicolon, colon, em dash, conjunction as fallback — never mid-phrase.
Cue counts therefore differ per language (sentence lengths differ);
the 1:1 alignment that matters is at sentence level, asserted below.
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import panels
SUBS = os.path.join(HERE, "subtitles"); os.makedirs(SUBS, exist_ok=True)
ATEMPO = 0.92


EN = [panels.split_sentences(t) for t in panels.DISPLAY]
FR = [
["Tout écran moderne est une grille de pixels, chacun divisé en sous-pixels rouge, vert et bleu.", "Mais l'étiquette sur la boîte peut vous tromper.", "Un téléviseur LED n'est pas une seule technologie.", "C'est un nom de famille, qui couvre des écrans qui produisent la lumière de façons très différentes.", "D'un côté, les écrans à cristaux liquides font passer un rétroéclairage à travers des obturateurs.", "De l'autre, les pixels auto-émissifs produisent leur propre lumière.", "Cette division explique presque tout."],
["Commençons par le LCD classique, vendu comme un téléviseur LED.", "Un rétroéclairage brille constamment derrière.", "Devant lui, les cristaux liquides se tordent avec la tension, s'ouvrant et se fermant comme de minuscules obturateurs.", "Des filtres rouge, vert et bleu donnent à chaque sous-pixel sa couleur.", "Le hic : les cristaux ne bloquent jamais complètement la lumière, donc le noir est en réalité un gris foncé, et le contraste reste limité.", "Les LCD sont bon marché, lumineux pour leur prix, et ne souffrent jamais de marquage."],
["Le Mini LED garde le même panneau LCD, et améliore le rétroéclairage.", "Au lieu de quelques grosses lampes, des milliers de minuscules LED siègent dans des centaines de zones de gradation locale.", "Chaque zone s'éclaire ou s'assombrit pour suivre l'image, donc une lune brillante peut luire pendant que le ciel autour reste sombre.", "Le contraste et les hauts lumières HDR dépassent largement un LCD ordinaire.", "Le défaut, c'est le blooming : la lumière déborde autour des objets brillants sur fond noir, dessinant un doux halo."],
["Le QLED reste un LCD en dessous, avec une couche astucieuse ajoutée.", "Un film de points quantiques, des nanocristaux si petits que leur taille fixe leur couleur, se trouve dans le trajet de la lumière.", "Les points absorbent le rétroéclairage bleu et le réémettent en rouge et vert extrêmement purs.", "Des couleurs pures signifient un large gamut : le QLED atteint facilement le DCI-P3, devient très lumineux et saturé, sans marquage.", "Mais le niveau de noir est toujours fixé par ce rétroéclairage, donc le contraste garde les limites habituelles du LCD."],
["L'OLED jette le rétroéclairage.", "Chaque sous-pixel est sa propre minuscule lumière, commutée pixel par pixel.", "Éteint veut dire vraiment éteint, donc les noirs sont parfaits et le contraste est infini, avec une réponse instantanée.", "Les compromis sont la luminosité et l'usure.", "Un limiteur, appelé ABL, assombrit l'image quand une grande partie de l'écran est lumineuse, donc le blanc plein écran reste sous le Mini LED.", "Les images statiques peuvent se marquer.", "Et dans le WOLED, un sous-pixel blanc augmente la luminosité mais délave les couleurs saturées à haute luminosité, ce que le QD-OLED corrige exactement."],
["Le MicroLED est le meilleur des deux mondes promis.", "Chaque sous-pixel est sa propre LED inorganique : les noirs parfaits et le contrôle par pixel de l'OLED, avec la luminosité du LCD, sans marquage, et un large gamut.", "Pour l'instant, il est extrêmement cher, et construit seulement en très grand format.", "Avant tout cela venait le plasma : des cellules de gaz luisant par pixel, avec d'excellents noirs et mouvements pour leur époque — lourds, chauds et gourmands en énergie, et abandonnés vers 2014 à 2016.", "Et dans la famille LCD, des variantes de panneau comme IPS et VA existent aussi.", "Des obturateurs différents, des points différents, des lumières différentes.", "La même grille de pixels."]]
ES = [
["Toda pantalla moderna es una rejilla de píxeles, cada uno dividido en subpíxeles rojo, verde y azul.", "Pero la etiqueta de la caja puede engañarte.", "Un televisor LED no es una sola tecnología.", "Es un nombre de familia, que cubre pantallas que producen luz de formas muy diferentes.", "Por un lado, las pantallas de cristal líquido hacen pasar una retroiluminación a través de obturadores.", "Por el otro, los píxeles autoemisivos producen su propia luz.", "Esa división lo explica casi todo."],
["Empecemos con el LCD clásico, vendido como un televisor LED.", "Una retroiluminación brilla constantemente detrás.", "Delante de ella, los cristales líquidos se tuercen con el voltaje, abriéndose y cerrándose como diminutos obturadores.", "Filtros rojo, verde y azul dan a cada subpíxel su color.", "El problema: los cristales nunca bloquean la luz por completo, así que el negro es en realidad un gris oscuro, y el contraste sigue limitado.", "Los LCD son baratos, brillantes por su precio, y nunca sufren quemado."],
["El Mini LED mantiene el mismo panel LCD, y mejora la retroiluminación.", "En lugar de unas pocas lámparas grandes, miles de diminutos LED se ubican en cientos de zonas de atenuación local.", "Cada zona se aclara u oscurece para seguir la imagen, así una luna brillante puede resplandecer mientras el cielo alrededor permanece oscuro.", "El contraste y los brillos HDR superan ampliamente a un LCD normal.", "El defecto es el blooming: la luz se derrama alrededor de los objetos brillantes sobre negro, dibujando un suave halo."],
["El QLED sigue siendo un LCD por debajo, con una capa ingeniosa añadida.", "Una película de puntos cuánticos, nanocristales tan pequeños que su tamaño fija su color, se sitúa en el camino de la luz.", "Los puntos absorben la retroiluminación azul y la reemiten como rojo y verde extremadamente puros.", "Colores puros significan un gamut amplio: el QLED alcanza el DCI-P3 fácilmente, se vuelve muy brillante y saturado, sin quemado.", "Pero el nivel de negro sigue fijado por esa retroiluminación, así que el contraste mantiene los límites habituales del LCD."],
["El OLED tira la retroiluminación.", "Cada subpíxel es su propia diminuta luz, conmutada píxel a píxel.", "Apagado significa realmente apagado, así que los negros son perfectos y el contraste es infinito, con respuesta instantánea.", "Los compromisos son el brillo y el desgaste.", "Un limitador, llamado ABL, oscurece la imagen cuando gran parte de la pantalla es brillante, así que el blanco a pantalla completa queda por debajo del Mini LED.", "Las imágenes estáticas pueden quemarse.", "Y en el WOLED, un subpíxel blanco aumenta el brillo pero lava los colores saturados a alto brillo, que es exactamente lo que el QD-OLED corrige."],
["El MicroLED es lo mejor de ambos mundos prometido.", "Cada subpíxel es su propio LED inorgánico: los negros perfectos y el control por píxel del OLED, con el brillo del LCD, sin quemado, y un gamut amplio.", "Por ahora es extremadamente caro, y se construye solo en tamaños muy grandes.", "Antes de todo eso vino el plasma: celdas de gas que brillaban por píxel, con grandes negros y movimiento para su época — pesadas, calientes y hambrientas de energía, y discontinuadas hacia 2014 a 2016.", "Y dentro de la familia LCD, variantes de panel como IPS y VA también existen.", "Obturadores diferentes, puntos diferentes, luces diferentes.", "La misma rejilla de píxeles."]]
IT = [
["Ogni schermo moderno è una griglia di pixel, ciascuno diviso in sottopixel rosso, verde e blu.", "Ma l'etichetta sulla scatola può ingannarti.", "Un TV LED non è una sola tecnologia.", "È un nome di famiglia, che copre schermi che producono luce in modi molto diversi.", "Da un lato, i display a cristalli liquidi fanno passare una retroilluminazione attraverso otturatori.", "Dall'altro, i pixel autoemissivi producono la propria luce.", "Quella divisione spiega quasi tutto."],
["Partiamo dal classico LCD, venduto come un TV LED.", "Una retroilluminazione brilla costantemente dietro.", "Davanti a essa, i cristalli liquidi si torcono con la tensione, aprendosi e chiudendosi come minuscoli otturatori.", "Filtri rosso, verde e blu danno a ogni sottopixel il suo colore.", "Il problema: i cristalli non bloccano mai del tutto la luce, quindi il nero è in realtà un grigio scuro, e il contrasto resta limitato.", "Gli LCD sono economici, luminosi per il loro prezzo, e non soffrono mai di burn-in."],
["Il Mini LED mantiene lo stesso pannello LCD, e migliora la retroilluminazione.", "Invece di poche grandi lampade, migliaia di minuscoli LED siedono in centinaia di zone di dimming locale.", "Ogni zona si schiarisce o si oscura per seguire l'immagine, così una luna brillante può splendere mentre il cielo intorno resta scuro.", "Contrasto e luci HDR superano di gran lunga un LCD normale.", "Il difetto è il blooming: la luce trabocca intorno agli oggetti brillanti sul nero, disegnando un morbido alone."],
["Il QLED è ancora un LCD sotto, con uno strato intelligente aggiunto.", "Un film di punti quantici, nanocristalli così piccoli che la loro dimensione fissa il loro colore, si trova nel percorso della luce.", "I punti assorbono la retroilluminazione blu e la riemettono come rosso e verde estremamente puri.", "Colori puri significano un gamut ampio: il QLED raggiunge facilmente il DCI-P3, diventa molto luminoso e saturo, senza burn-in.", "Ma il livello del nero è ancora fissato da quella retroilluminazione, quindi il contrasto mantiene i soliti limiti dell'LCD."],
["L'OLED butta via la retroilluminazione.", "Ogni sottopixel è la sua minuscola luce, commutata pixel per pixel.", "Spento significa davvero spento, quindi i neri sono perfetti e il contrasto è infinito, con risposta istantanea.", "I compromessi sono luminosità e usura.", "Un limitatore, chiamato ABL, oscura l'immagine quando gran parte dello schermo è luminosa, quindi il bianco a schermo intero resta sotto il Mini LED.", "Le immagini statiche possono stampare.", "E nel WOLED, un sottopixel bianco aumenta la luminosità ma lava i colori saturi ad alta luminosità, che è esattamente ciò che il QD-OLED corregge."],
["Il MicroLED è il meglio dei due mondi promesso.", "Ogni sottopixel è il suo LED inorganico: i neri perfetti e il controllo per pixel dell'OLED, con la luminosità dell'LCD, senza burn-in, e un gamut ampio.", "Per ora è estremamente costoso, e costruito solo in dimensioni molto grandi.", "Prima di tutto questo veniva il plasma: celle di gas che brillavano per pixel, con grandi neri e movimento per la loro epoca — pesanti, calde e affamate di energia, e dismesse verso il 2014-2016.", "E dentro la famiglia LCD, esistono anche varianti di pannello come IPS e VA.", "Otturatori diversi, punti diversi, luci diverse.", "La stessa griglia di pixel."]]
PT = [
["Toda tela moderna é uma grade de pixels, cada um dividido em subpixels vermelho, verde e azul.", "Mas o rótulo na caixa pode enganar você.", "Uma TV LED não é uma única tecnologia.", "É um nome de família, que cobre telas que produzem luz de formas muito diferentes.", "De um lado, os displays de cristal líquido fazem passar uma retroiluminação através de obturadores.", "Do outro, pixels autoemissivos produzem sua própria luz.", "Essa divisão explica quase tudo."],
["Comece com o LCD clássico, vendido como uma TV LED.", "Uma retroiluminação brilha constantemente atrás.", "Na frente dela, os cristais líquidos se torcem com a voltagem, abrindo e fechando como minúsculos obturadores.", "Filtros vermelho, verde e azul dão a cada subpixel sua cor.", "O problema: os cristais nunca bloqueiam a luz completamente, então o preto é na verdade um cinza escuro, e o contraste continua limitado.", "Os LCDs são baratos, brilhantes pelo preço, e nunca sofrem burn-in."],
["O Mini LED mantém o mesmo painel LCD, e melhora a retroiluminação.", "Em vez de algumas lâmpadas grandes, milhares de minúsculos LEDs ficam em centenas de zonas de escurecimento local.", "Cada zona clareia ou escurece para acompanhar a imagem, então uma lua brilhante pode brilhar enquanto o céu ao redor permanece escuro.", "O contraste e os destaques HDR saltam muito além de um LCD comum.", "A falha é o blooming: a luz vaza ao redor de objetos brilhantes sobre o preto, desenhando um halo suave."],
["O QLED ainda é um LCD por baixo, com uma camada inteligente adicionada.", "Um filme de pontos quânticos, nanocristais tão pequenos que seu tamanho define sua cor, fica no caminho da luz.", "Os pontos absorvem a retroiluminação azul e a reemitem como vermelho e verde extremamente puros.", "Cores puras significam um gamut amplo: o QLED alcança o DCI-P3 facilmente, fica muito brilhante e saturado, sem burn-in.", "Mas o nível de preto ainda é definido por essa retroiluminação, então o contraste mantém os limites habituais do LCD."],
["O OLED joga fora a retroiluminação.", "Cada subpixel é sua própria luz minúscula, comutada pixel a pixel.", "Desligado significa realmente desligado, então os pretos são perfeitos e o contraste é infinito, com resposta instantânea.", "Os compromissos são brilho e desgaste.", "Um limitador, chamado ABL, escurece a imagem quando grande parte da tela está brilhante, então o branco em tela cheia fica abaixo do Mini LED.", "Imagens estáticas podem marcar.", "E no WOLED, um subpixel branco aumenta o brilho mas lava as cores saturadas em alto brilho, que é exatamente o que o QD-OLED corrige."],
["O MicroLED é o melhor dos dois mundos prometido.", "Cada subpixel é seu próprio LED inorgânico: os pretos perfeitos e o controle por pixel do OLED, com o brilho do LCD, sem burn-in, e um gamut amplo.", "Por enquanto ele é extremamente caro, e construído apenas em tamanhos muito grandes.", "Antes de tudo isso veio o plasma: células de gás que brilhavam por pixel, com ótimos pretos e movimento para sua época — pesadas, quentes e famintas por energia, e descontinuadas por volta de 2014 a 2016.", "E dentro da família LCD, variantes de painel como IPS e VA também existem.", "Obturadores diferentes, pontos diferentes, luzes diferentes.", "A mesma grade de pixels."]]
ZH = [
["每一块现代屏幕都是一格一格的像素网格，每个像素都分成红、绿、蓝三个子像素。", "但包装盒上的标签可能会误导你。", "LED 电视并不是单一的一种技术。", "它是一个家族名称，涵盖了以非常不同的方式发光的屏幕。", "一边是液晶显示器，让背光透过快门。", "另一边是自发光像素，自己产生光。", "这种划分几乎解释了一切。"],
["先从经典的 LCD 开始，它以 LED 电视的名义出售。", "背光在后面持续发亮。", "在它前面，液晶随着电压扭转，像微小的快门一样打开和关闭。", "红、绿、蓝滤光片给每个子像素赋予颜色。", "问题在于：液晶永远无法完全挡住光，所以黑色实际上是深灰色，对比度也一直有限。", "LCD 便宜，按价格算很亮，而且永远不会烧屏。"],
["Mini LED 保留了同一块 LCD 面板，并升级了背光。", "不再是几盏大灯，而是成千上万个微小的 LED 分布在数百个局域调光分区中。", "每个分区都会随着画面变亮或变暗，所以明亮的月亮可以发光，而周围的天空保持黑暗。", "对比度和 HDR 高光远远超过普通 LCD。", "缺点是光晕：光会溢出到黑色背景上的明亮物体周围，画出一圈柔和的光晕。"],
["QLED 底层仍然是 LCD，只是增加了一层巧妙的薄膜。", "一层量子点薄膜，纳米晶体小到其尺寸决定其颜色，位于光路中。", "量子点吸收蓝色背光，并将其重新发射为极其纯净的红色和绿色。", "纯净的颜色意味着宽广的色域：QLED 轻松达到 DCI-P3，非常明亮和饱和，而且不会烧屏。", "但黑电平仍然由那层背光决定，所以对比度保持了 LCD 通常的限制。"],
["OLED 抛弃了背光。", "每个子像素都是自己的微小光源，逐像素开关。", "关闭就是真正关闭，所以黑色完美，对比度无限，响应瞬间完成。", "代价是亮度和磨损。", "一个称为 ABL 的限制器会在屏幕大部分区域明亮时调暗画面，所以全屏白色仍然低于 Mini LED。", "静态图像可能会烧屏。", "而在 WOLED 中，一个白色子像素提升了亮度，却会在高亮度下冲淡饱和色彩，这正是 QD-OLED 要修复的问题。"],
["MicroLED 是承诺中的两全其美。", "每个子像素都是自己的无机 LED：OLED 的完美黑色和逐像素控制，加上 LCD 级别的亮度，不会烧屏，还有宽广的色域。", "目前它极其昂贵，而且只以非常大的尺寸制造。", "在这一切之前是等离子：气体单元逐像素发光，在其时代拥有出色的黑色和运动表现——沉重、发热、耗电，并在 2014 年至 2016 年左右停产。", "而在 LCD 家族内部，像 IPS 和 VA 这样的面板变体也存在。", "不同的快门，不同的点，不同的光。", "同一格像素网格。"]]
PA = [
["ਹਰ ਆਧੁਨਿਕ ਸਕ੍ਰੀਨ ਪਿਕਸਲਾਂ ਦੀ ਇੱਕ ਗਰਿੱਡ ਹੈ, ਹਰ ਪਿਕਸਲ ਲਾਲ, ਹਰੇ ਅਤੇ ਨੀਲੇ ਉਪ-ਪਿਕਸਲਾਂ ਵਿੱਚ ਵੰਡਿਆ ਹੋਇਆ।", "ਪਰ ਡੱਬੇ 'ਤੇ ਲੱਗਾ ਲੇਬਲ ਤੁਹਾਨੂੰ ਗੁੰਮਰਾਹ ਕਰ ਸਕਦਾ ਹੈ।", "ਇੱਕ LED TV ਇੱਕੋ ਤਕਨਾਲੋਜੀ ਨਹੀਂ ਹੈ।", "ਇਹ ਇੱਕ ਪਰਿਵਾਰ ਦਾ ਨਾਂ ਹੈ, ਜਿਸ ਵਿੱਚ ਉਹ ਸਕ੍ਰੀਨਾਂ ਸ਼ਾਮਲ ਹਨ ਜੋ ਬਹੁਤ ਵੱਖ-ਵੱਖ ਤਰੀਕਿਆਂ ਨਾਲ ਰੌਸ਼ਨੀ ਬਣਾਉਂਦੀਆਂ ਹਨ।", "ਇੱਕ ਪਾਸੇ, ਲਿਕਵਿਡ ਕ੍ਰਿਸਟਲ ਡਿਸਪਲੇ ਸ਼ਟਰਾਂ ਰਾਹੀਂ ਬੈਕਲਾਈਟ ਚਮਕਾਉਂਦੇ ਹਨ।", "ਦੂਜੇ ਪਾਸੇ, ਸਵੈ-ਨਿਕਾਸੀ ਪਿਕਸਲ ਆਪਣੀ ਰੌਸ਼ਨੀ ਖੁਦ ਬਣਾਉਂਦੇ ਹਨ।", "ਇਹ ਵੰਡ ਲਗਭਗ ਸਭ ਕੁਝ ਸਮਝਾਉਂਦੀ ਹੈ।"],
["ਕਲਾਸਿਕ LCD ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ, ਜੋ LED TV ਵਜੋਂ ਵੇਚਿਆ ਜਾਂਦਾ ਹੈ।", "ਇੱਕ ਬੈਕਲਾਈਟ ਪਿੱਛੇ ਤੋਂ ਲਗਾਤਾਰ ਚਮਕਦੀ ਹੈ।", "ਇਸਦੇ ਸਾਹਮਣੇ, ਲਿਕਵਿਡ ਕ੍ਰਿਸਟਲ ਵੋਲਟੇਜ ਨਾਲ ਮੁੜਦੇ ਹਨ, ਛੋਟੇ ਸ਼ਟਰਾਂ ਵਾਂਗ ਖੁੱਲ੍ਹਦੇ ਅਤੇ ਬੰਦ ਹੁੰਦੇ ਹਨ।", "ਲਾਲ, ਹਰੇ ਅਤੇ ਨੀਲੇ ਫਿਲਟਰ ਹਰ ਉਪ-ਪਿਕਸਲ ਨੂੰ ਇਸਦਾ ਰੰਗ ਦਿੰਦੇ ਹਨ।", "ਮੁਸ਼ਕਲ ਇਹ ਹੈ: ਕ੍ਰਿਸਟਲ ਰੌਸ਼ਨੀ ਨੂੰ ਕਦੇ ਪੂਰੀ ਤਰ੍ਹਾਂ ਨਹੀਂ ਰੋਕਦੇ, ਇਸ ਲਈ ਕਾਲਾ ਅਸਲ ਵਿੱਚ ਗੂੜ੍ਹਾ ਸਲੇਟੀ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਕੰਟ੍ਰਾਸਟ ਸੀਮਤ ਰਹਿੰਦਾ ਹੈ।", "LCD ਸਸਤੇ ਹਨ, ਕੀਮਤ ਦੇ ਹਿਸਾਬ ਨਾਲ ਚਮਕਦਾਰ ਹਨ, ਅਤੇ ਕਦੇ ਬਰਨ-ਇਨ ਨਹੀਂ ਹੁੰਦੇ।"],
["Mini LED ਉਹੀ LCD ਪੈਨਲ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਬੈਕਲਾਈਟ ਨੂੰ ਅਪਗ੍ਰੇਡ ਕਰਦਾ ਹੈ।", "ਕੁਝ ਵੱਡੇ ਲੈਂਪਾਂ ਦੀ ਬਜਾਏ, ਹਜ਼ਾਰਾਂ ਛੋਟੇ LED ਸੈਂਕੜੇ ਸਥਾਨਕ ਡਿਮਿੰਗ ਜ਼ੋਨਾਂ ਵਿੱਚ ਬੈਠਦੇ ਹਨ।", "ਹਰ ਜ਼ੋਨ ਤਸਵੀਰ ਦੇ ਅਨੁਸਾਰ ਚਮਕਦਾ ਜਾਂ ਮੱਧਮ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਚਮਕਦਾਰ ਚੰਦ ਚਮਕ ਸਕਦਾ ਹੈ ਜਦੋਂ ਕਿ ਇਸਦੇ ਆਲੇ-ਦੁਆਲੇ ਦਾ ਅਸਮਾਨ ਹਨੇਰਾ ਰਹਿੰਦਾ ਹੈ।", "ਕੰਟ੍ਰਾਸਟ ਅਤੇ HDR ਹਾਈਲਾਈਟਸ ਆਮ LCD ਤੋਂ ਕਿਤੇ ਅੱਗੇ ਛਾਲ ਮਾਰਦੇ ਹਨ।", "ਕਮਜ਼ੋਰੀ ਹੈ ਬਲੂਮਿੰਗ: ਰੌਸ਼ਨੀ ਕਾਲੇ 'ਤੇ ਚਮਕਦਾਰ ਚੀਜ਼ਾਂ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਫੈਲਦੀ ਹੈ, ਇੱਕ ਨਰਮ ਹਾਲੋ ਬਣਾਉਂਦੀ ਹੈ।"],
["QLED ਹੇਠਾਂ ਅਜੇ ਵੀ ਇੱਕ LCD ਹੈ, ਇੱਕ ਚਲਾਕ ਪਰਤ ਜੋੜੀ ਗਈ ਹੈ।", "ਕੁਆਂਟਮ ਡੌਟਸ ਦੀ ਇੱਕ ਫਿਲਮ, ਨੈਨੋਕ੍ਰਿਸਟਲ ਇੰਨੇ ਛੋਟੇ ਕਿ ਉਹਨਾਂ ਦਾ ਆਕਾਰ ਉਹਨਾਂ ਦਾ ਰੰਗ ਤੈਅ ਕਰਦਾ ਹੈ, ਰੌਸ਼ਨੀ ਦੇ ਰਸਤੇ ਵਿੱਚ ਬੈਠਦੀ ਹੈ।", "ਡੌਟਸ ਨੀਲੀ ਬੈਕਲਾਈਟ ਨੂੰ ਸੋਖਦੇ ਹਨ ਅਤੇ ਇਸਨੂੰ ਬਹੁਤ ਸ਼ੁੱਧ ਲਾਲ ਅਤੇ ਹਰੇ ਵਜੋਂ ਦੁਬਾਰਾ ਕੱਢਦੇ ਹਨ।", "ਸ਼ੁੱਧ ਰੰਗਾਂ ਦਾ ਮਤਲਬ ਹੈ ਇੱਕ ਵਿਸ਼ਾਲ ਗੈਮਟ: QLED ਆਸਾਨੀ ਨਾਲ DCI-P3 ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ, ਬਹੁਤ ਚਮਕਦਾਰ ਅਤੇ ਸੰਤ੍ਰਿਪਤ ਹੁੰਦਾ ਹੈ, ਬਿਨਾਂ ਬਰਨ-ਇਨ ਦੇ।", "ਪਰ ਕਾਲੇ ਦਾ ਪੱਧਰ ਅਜੇ ਵੀ ਉਸ ਬੈਕਲਾਈਟ ਦੁਆਰਾ ਤੈਅ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਕੰਟ੍ਰਾਸਟ LCD ਦੀਆਂ ਆਮ ਸੀਮਾਵਾਂ ਰੱਖਦਾ ਹੈ।"],
["OLED ਬੈਕਲਾਈਟ ਨੂੰ ਸੁੱਟ ਦਿੰਦਾ ਹੈ।", "ਹਰ ਉਪ-ਪਿਕਸਲ ਆਪਣੀ ਛੋਟੀ ਰੌਸ਼ਨੀ ਹੈ, ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ ਬਦਲੀ ਜਾਂਦੀ ਹੈ।", "ਬੰਦ ਦਾ ਮਤਲਬ ਸੱਚਮੁੱਚ ਬੰਦ ਹੈ, ਇਸ ਲਈ ਕਾਲੇ ਸੰਪੂਰਨ ਹਨ ਅਤੇ ਕੰਟ੍ਰਾਸਟ ਅਨੰਤ ਹੈ, ਤੁਰੰਤ ਜਵਾਬ ਦੇ ਨਾਲ।", "ਸਮਝੌਤੇ ਹਨ ਚਮਕ ਅਤੇ ਘਿਸਾਵਟ।", "ਇੱਕ ਸੀਮਕ, ਜਿਸਨੂੰ ABL ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਜਦੋਂ ਸਕ੍ਰੀਨ ਦਾ ਬਹੁਤਾ ਹਿੱਸਾ ਚਮਕਦਾਰ ਹੁੰਦਾ ਹੈ ਤਾਂ ਤਸਵੀਰ ਨੂੰ ਮੱਧਮ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਪੂਰੀ-ਸਕ੍ਰੀਨ ਚਿੱਟਾ Mini LED ਤੋਂ ਹੇਠਾਂ ਰਹਿੰਦਾ ਹੈ।", "ਸਥਿਰ ਤਸਵੀਰਾਂ ਬਰਨ-ਇਨ ਹੋ ਸਕਦੀਆਂ ਹਨ।", "ਅਤੇ WOLED ਵਿੱਚ, ਇੱਕ ਚਿੱਟਾ ਉਪ-ਪਿਕਸਲ ਚਮਕ ਵਧਾਉਂਦਾ ਹੈ ਪਰ ਉੱਚ ਚਮਕ 'ਤੇ ਸੰਤ੍ਰਿਪਤ ਰੰਗਾਂ ਨੂੰ ਧੋ ਦਿੰਦਾ ਹੈ, ਜੋ ਬਿਲਕੁਲ ਉਹੀ ਹੈ ਜੋ QD-OLED ਠੀਕ ਕਰਦਾ ਹੈ।"],
["MicroLED ਦੋਵਾਂ ਦਾ ਸਭ ਤੋਂ ਵਧੀਆ ਵਾਅਦਾ ਹੈ।", "ਹਰ ਉਪ-ਪਿਕਸਲ ਆਪਣਾ ਅਕਾਰਬਨਿਕ LED ਹੈ: OLED ਦੇ ਸੰਪੂਰਨ ਕਾਲੇ ਅਤੇ ਪ੍ਰਤੀ-ਪਿਕਸਲ ਨਿਯੰਤਰਣ, LCD-ਪੱਧਰ ਦੀ ਚਮਕ ਨਾਲ, ਕੋਈ ਬਰਨ-ਇਨ ਨਹੀਂ, ਅਤੇ ਇੱਕ ਵਿਸ਼ਾਲ ਗੈਮਟ।", "ਹੁਣ ਲਈ ਇਹ ਬਹੁਤ ਮਹਿੰਗਾ ਹੈ, ਅਤੇ ਸਿਰਫ਼ ਬਹੁਤ ਵੱਡਾ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ।", "ਇਹ ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਪਲਾਜ਼ਮਾ ਆਇਆ: ਗੈਸ ਸੈੱਲ ਪ੍ਰਤੀ ਪਿਕਸਲ ਚਮਕਦੇ ਸਨ, ਆਪਣੇ ਸਮੇਂ ਲਈ ਸ਼ਾਨਦਾਰ ਕਾਲੇ ਅਤੇ ਗਤੀ ਨਾਲ — ਭਾਰੀ, ਗਰਮ, ਅਤੇ ਬਿਜਲੀ ਦੇ ਭੁੱਖੇ, ਅਤੇ ਲਗਭਗ 2014 ਤੋਂ 2016 ਵਿੱਚ ਬੰਦ ਹੋ ਗਏ।", "ਅਤੇ LCD ਪਰਿਵਾਰ ਦੇ ਅੰਦਰ, IPS ਅਤੇ VA ਵਰਗੇ ਪੈਨਲ ਰੂਪ ਵੀ ਮੌਜੂਦ ਹਨ।", "ਵੱਖ-ਵੱਖ ਸ਼ਟਰ, ਵੱਖ-ਵੱਖ ਡੌਟਸ, ਵੱਖ-ਵੱਖ ਰੌਸ਼ਨੀਆਂ।", "ਉਹੀ ਪਿਕਸਲਾਂ ਦੀ ਗਰਿੱਡ।"]]
LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt": PT, "zh": ZH, "pa": PA}
NAMES = {"fr": "Français", "es": "Español", "it": "Italiano", "pt": "Português", "zh": "中文（简体）", "pa": "ਪੰਜਾਬੀ"}

def dur(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", p], capture_output=True, text=True)
    return float(json.loads(o.stdout)["format"]["duration"])

def seg_durs():
    ds = []
    for b in range(1, 7):
        seg = os.path.join(HERE, "out", "seg", f"seg{b}.mp4")
        ds.append(dur(seg) if os.path.exists(seg) else dur(os.path.join(HERE, "audio", f"beat{b}.mp3")) / ATEMPO)
    return ds

def weight(s):
    return len(s.split()) if " " in s else len(s)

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
        for c in chunks:
            sd = d * weight(c) / total; n += 1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t + sd)}\n{c}\n"); t += sd
        offset += d
    p = os.path.join(SUBS, f"ep18-screens.{lang}.srt")
    open(p, "w", encoding="utf-8").write("\n".join(lines)); return p, n

def write_md(lang, beats):
    out = [f"# Episode 18 — Screens Technology — script ({NAMES[lang]})\n",
           "Machine draft — native review recommended before publishing.\n",
           "Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.\n"]
    for i, beat in enumerate(beats):
        out.append(f"## Beat {i + 1} — {panels.TITLES[i]}")
        out.append('"' + " ".join(beat) + '"\n')
    p = os.path.join(HERE, f"script.{lang}.md")
    open(p, "w", encoding="utf-8").write("\n".join(out)); return p

def main():
    ds = seg_durs(); print("segs", [round(d, 2) for d in ds], "total", round(sum(ds), 2))
    counts = {}
    for lang, beats in LANGS.items():
        assert len(beats) == 6
        for b, (tb, eb) in enumerate(zip(beats, EN)):
            assert len(tb) == len(eb), f"{lang} beat{b + 1} {len(tb)}!={len(eb)}"
        p, n = write_srt(lang, beats, ds); counts[lang] = n; print("srt", p, n)
        if lang != "en":
            print("script", write_md(lang, beats))
    print("cue counts per language (differ by design — clause splitting "
          "depends on each language's sentence lengths):", counts)

if __name__ == "__main__":
    main()
