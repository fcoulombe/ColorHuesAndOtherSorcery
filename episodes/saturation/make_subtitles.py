"""Subtitles for the Saturation episode — What is Saturation?

Created Dec 30, 2026, with the episode (Ep151 of the 172-episode
order). Eight languages: the English track plus sentence-aligned
translations in French, Spanish, Italian, Brazilian Portuguese,
European Portuguese, Chinese and Punjabi (one label per language,
Portuguese split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers). The European Portuguese table is written independently
(European constructions and vocabulary), not derived from the
Brazilian one.

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/saturation.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/saturation.en.studio.srt (English, pre-shifted by
the card, for YouTube Studio upload), and the translated script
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


# Saturation (Ep151) subtitle translations — sentence-aligned
# to the English beats (5/5/5/6). Machine drafts for owner review.
FR = [["Hue déplaçait l'identité entière d'une couleur d'un coup ; Saturation est le frère prudent, et il ne déplace qu'une seule chose.", "L'arrière-plan garde sa propre teinte et sa propre luminosité, exactement comme elles étaient.", "Ce qui change, c'est la quantité de couleur qu'il porte : sa saturation est redéfinie, pixel par pixel, à la saturation du calque supérieur.", 'Une photographie terne sous une affiche vive en ressort vive ; la même photographie sous un voile gris en ressort drainée.', "Rien d'autre n'est négocié — les formes de l'image, son ombrage et ses teintes survivent ; seule leur intensité est réassignée."], ['La machinerie est celle que Hue a introduite : les mêmes aides du W 3 C, exécutées dans la direction opposée.', "La saturation, dans la spécification, est l'écart d'une couleur — son canal le plus fort moins son canal le plus faible.", "Définir la saturation reconstruit la couleur de l'arrière-plan pour que son écart égale l'écart du calque supérieur, en étirant ou en comprimant ses canaux tout en gardant leurs proportions.", "Définir la luminosité restaure ensuite la luminosité propre de l'arrière-plan, pour que la couleur reconstruite se tienne à exactement la clarté de départ.", "Assemblé, Saturation est ceci : définir la saturation de l'arrière-plan à la saturation du calque supérieur, puis définir la luminosité du résultat à celle propre de l'arrière-plan."], ["Il n'y a pas de couleur neutre ici non plus — la neutralité est une relation, pas une peinture.", "Un calque supérieur ne change rien seulement lorsque sa saturation égale déjà celle de l'arrière-plan, pixel pour pixel ; un calque supérieur portant la carte de saturation propre de l'image est l'identité, et rien de plus simple ne l'est.", "Les extrêmes sont les démonstrations signatures : un calque supérieur gris, sa saturation à zéro, draine l'arrière-plan en niveaux de gris à sa propre luminosité.", "Un dessus entièrement saturé fait l'inverse, poussant chaque couleur de l'arrière-plan à pleine saturation pendant que sa luminosité tient.", "Un avertissement honnête : lorsque cette poussée force un canal hors de la plage, l'étape d'écrêtage de la spécification plie légèrement la teinte pour le ramener — la pleine saturation s'achète avec de petits décalages de teinte aux bords."], ['Photoshop classe Saturation à côté de Hue dans le groupe des composantes, et le web et P D F le contiennent à partir de la même spécification du W 3 C.', 'Photoshop le propose aussi en mode trente-deux bits — Saturation figure sur la même liste trente-deux bits que Hue, Color et Luminosity.', "Sa mesure de saturation est un écart pur, le canal le plus fort moins le plus faible, pris sur les valeurs que l'espace de travail fournit — donc un calque peut compter comme plus saturé dans un éditeur encodé en gamma que le même calque mesuré en lumière linéaire.", "Dans les données H D R, cet écart peut dépasser un entièrement, et l'étape d'écrêtage travaille constamment, ramenant les canaux dépassés tout en tenant la luminosité là où l'arrière-plan l'a mise.", 'Une composante déplacée, tout le reste défendu — cette retenue est tout le caractère du mode.', 'Color.']]
ES = [['Hue movía la identidad entera de un color de una vez; Saturation es el hermano cuidadoso, y mueve solo una cosa.', 'El fondo conserva su propio tono y su propia luminosidad, exactamente como estaban.', 'Lo que cambia es cuánto color lleva: su saturación se redefine, píxel por píxel, a la saturación de la capa superior.', 'Una fotografía apagada bajo un póster vívido sale vívida; la misma fotografía bajo un velo gris sale drenada.', 'Nada más se negocia — las formas de la imagen, su sombreado y sus tonos sobreviven; solo su intensidad es reasignada.'], ['La maquinaria es la que Hue introdujo: los mismos ayudantes del W 3 C, ejecutados en la dirección opuesta.', 'La saturación, en la especificación, es la diferencia de un color — su canal más fuerte menos su canal más débil.', 'Fijar la saturación reconstruye el color del fondo para que su diferencia iguale la diferencia de la capa superior, estirando o apretando sus canales mientras conserva sus proporciones.', 'Fijar la luminosidad luego restaura la luminosidad propia del fondo, para que el color reconstruido quede en exactamente el brillo con el que empezó.', 'Ensamblado, Saturation es esto: fijar la saturación del fondo a la saturación de la capa superior, y luego fijar la luminosidad del resultado a la propia del fondo.'], ['Tampoco hay un color neutro aquí — la neutralidad es una relación, no una pintura.', 'Una capa superior no cambia nada solo cuando su saturación ya coincide con la del fondo, píxel por píxel; una capa superior que lleva el propio mapa de saturación de la imagen es la identidad, y nada más simple lo es.', 'Los extremos son las demostraciones insignia: una capa superior gris, con su saturación en cero, drena el fondo a escala de grises plana en su propia luminosidad.', 'Una parte superior totalmente saturada hace lo inverso, empujando cada color del fondo a saturación plena mientras su luminosidad se mantiene.', 'Una advertencia honesta: cuando ese empuje fuerza un canal fuera del rango, el paso de recorte de la especificación dobla ligeramente el tono para traerlo de vuelta — la saturación plena se compra con pequeños desplazamientos de tono en los bordes.'], ['Photoshop archiva Saturation junto a Hue en el grupo de componentes, y la web y P D F lo contienen desde la misma especificación del W 3 C.', 'Photoshop lo ofrece también en modo de treinta y dos bits — Saturation está en la misma lista de treinta y dos bits que Hue, Color y Luminosity.', 'Su medida de saturación es una diferencia pura, el canal más fuerte menos el más débil, tomada sobre los valores que proporcione el espacio de trabajo — así que una capa puede contar como más saturada en un editor codificado en gamma que la misma capa medida en luz lineal.', 'En los datos H D R esa diferencia puede superar uno por completo, y el paso de recorte trabaja constantemente, devolviendo los canales excedidos mientras mantiene la luminosidad donde el fondo la puso.', 'Un componente movido, todo lo demás defendido — esa contención es todo el carácter del modo.', 'Color.']]
IT = [["Hue muoveva l'intera identità di un colore in una volta; Saturation è il fratello attento, e muove una sola cosa.", "Lo sfondo conserva la sua tinta e la sua luminosità, esattamente com'erano.", 'Ciò che cambia è quanto colore porta: la sua saturazione viene reimpostata, pixel per pixel, alla saturazione del livello superiore.', 'Una fotografia spenta sotto un poster vivido ne esce vivida; la stessa fotografia sotto un velo grigio ne esce prosciugata.', "Nient'altro viene negoziato — le forme dell'immagine, la sua ombreggiatura e le sue tinte sopravvivono; solo la loro intensità viene riassegnata."], ['La macchina è quella introdotta da Hue: gli stessi aiutanti del W 3 C, eseguiti nella direzione opposta.', 'La saturazione, nella specifica, è lo scarto di un colore — il suo canale più forte meno il suo canale più debole.', 'Impostare la saturazione ricostruisce il colore dello sfondo in modo che il suo scarto eguagli lo scarto del livello superiore, allungando o stringendo i suoi canali mantenendone le proporzioni.', 'Impostare la luminosità ripristina poi la luminosità propria dello sfondo, in modo che il colore ricostruito sieda esattamente alla luminosità da cui è partito.', 'Assemblato, Saturation è questo: impostare la saturazione dello sfondo alla saturazione del livello superiore, poi impostare la luminosità del risultato a quella propria dello sfondo.'], ["Non c'è un colore neutro nemmeno qui — la neutralità è una relazione, non una vernice.", "Un livello superiore non cambia nulla solo quando la sua saturazione eguaglia già quella dello sfondo, pixel per pixel; un livello superiore che porta la mappa di saturazione propria dell'immagine è l'identità, e niente di più semplice lo è.", 'Gli estremi sono le dimostrazioni firma: un livello superiore grigio, con la sua saturazione a zero, prosciuga lo sfondo in scala di grigi piatta alla sua stessa luminosità.', "Un livello superiore completamente saturo fa l'inverso, spingendo ogni colore dello sfondo a piena saturazione mentre la sua luminosità tiene.", "Un avvertimento onesto: quando quella spinta forza un canale fuori dall'intervallo, il passaggio di ritaglio della specifica piega leggermente la tinta per riportarlo indietro — la piena saturazione si compra con piccoli spostamenti di tinta ai bordi."], ['Photoshop archivia Saturation accanto a Hue nel gruppo dei componenti, e il web e P D F lo contengono dalla stessa specifica del W 3 C.', 'Photoshop lo offre anche in modalità a trentadue bit — Saturation sta nella stessa lista a trentadue bit di Hue, Color e Luminosity.', 'La sua misura di saturazione è uno scarto puro, il canale più forte meno il più debole, preso sui valori che lo spazio di lavoro fornisce — quindi un livello può contare come più saturo in un editor codificato in gamma che lo stesso livello misurato in luce lineare.', "Nei dati H D R quello scarto può superare uno del tutto, e il passaggio di ritaglio lavora costantemente, riportando indietro i canali eccedenti mentre tiene la luminosità dove lo sfondo l'ha messa.", 'Un componente mosso, tutto il resto difeso — quella misura è tutto il carattere del modo.', 'Color.']]
PT_BR = [['Hue movia a identidade inteira de uma cor de uma vez; Saturation é o irmão cuidadoso, e move apenas uma coisa.', 'O fundo mantém seu próprio tom e sua própria luminosidade, exatamente como estavam.', 'O que muda é quanta cor ele carrega: sua saturação é redefinida, pixel por pixel, para a saturação da camada superior.', 'Uma fotografia apagada sob um pôster vívido sai vívida; a mesma fotografia sob um véu cinza sai drenada.', 'Nada mais é negociado — as formas da imagem, seu sombreamento e seus tons sobrevivem; apenas sua intensidade é reatribuída.'], ['A maquinaria é a que Hue introduziu: os mesmos ajudantes do W 3 C, executados na direção oposta.', 'A saturação, na especificação, é a diferença de uma cor — seu canal mais forte menos seu canal mais fraco.', 'Definir a saturação reconstrói a cor do fundo para que sua diferença iguale a diferença da camada superior, esticando ou apertando seus canais enquanto mantém suas proporções.', 'Definir a luminosidade então restaura a luminosidade própria do fundo, para que a cor reconstruída fique exatamente no brilho com que começou.', 'Montado, Saturation é isto: definir a saturação do fundo para a saturação da camada superior, e depois definir a luminosidade do resultado para a própria do fundo.'], ['Também não há uma cor neutra aqui — a neutralidade é uma relação, não uma tinta.', 'Uma camada superior não muda nada apenas quando sua saturação já combina com a do fundo, pixel por pixel; uma camada superior carregando o próprio mapa de saturação da imagem é a identidade, e nada mais simples é.', 'Os extremos são as demonstrações de assinatura: uma camada superior cinza, com sua saturação em zero, drena o fundo para uma escala de cinza plana em sua própria luminosidade.', 'Um topo totalmente saturado faz o inverso, empurrando cada cor do fundo para a saturação plena enquanto sua luminosidade se mantém.', 'Um aviso honesto: quando esse empurrão força um canal para fora da faixa, a etapa de corte da especificação dobra levemente o tom para trazê-lo de volta — a saturação plena é comprada com pequenos deslocamentos de tom nas bordas.'], ['O Photoshop arquiva Saturation ao lado de Hue no grupo de componentes, e a web e P D F o contêm a partir da mesma especificação do W 3 C.', 'O Photoshop o oferece também no modo de trinta e dois bits — Saturation está na mesma lista de trinta e dois bits que Hue, Color e Luminosity.', 'Sua medida de saturação é uma diferença pura, o canal mais forte menos o mais fraco, tomada sobre os valores que o espaço de trabalho fornecer — então uma camada pode contar como mais saturada em um editor codificado em gama do que a mesma camada medida em luz linear.', 'Nos dados H D R essa diferença pode ultrapassar um por completo, e a etapa de corte trabalha constantemente, puxando os canais excedidos de volta enquanto mantém a luminosidade onde o fundo a colocou.', 'Um componente movido, todo o resto defendido — essa contenção é todo o caráter do modo.', 'Color.']]
PT_PT = [['Hue movia a identidade inteira de uma cor de uma só vez; Saturation é o irmão cuidadoso, e move apenas uma coisa.', 'O fundo fica com a sua própria tonalidade e a sua própria luminosidade, exactamente como estavam.', 'O que muda é quanta cor ele traz: a sua saturação é redefinida, píxel a píxel, para a saturação da camada de cima.', 'Uma fotografia baça debaixo de um cartaz vivo sai viva; a mesma fotografia debaixo de um véu cinzento sai drenada.', 'Nada mais é negociado — as formas da imagem, o seu sombreado e as suas tonalidades sobrevivem; só a sua intensidade é reatribuída.'], ['A maquinaria é a que Hue introduziu: os mesmos ajudantes do W 3 C, executados na direcção oposta.', 'A saturação, na especificação, é o desvio de uma cor — o seu canal mais forte menos o seu canal mais fraco.', 'Definir a saturação reconstrói a cor do fundo de modo a que o seu desvio iguale o desvio da camada de cima, a esticar ou a apertar os seus canais mantendo as suas proporções.', 'Definir a luminosidade repõe depois a luminosidade própria do fundo, de modo a que a cor reconstruída fique exactamente no brilho com que começou.', 'Montado, Saturation é isto: definir a saturação do fundo para a saturação da camada de cima, e depois definir a luminosidade do resultado para a própria do fundo.'], ['Também não há aqui uma cor neutra — a neutralidade é uma relação, não uma tinta.', 'Uma camada de cima não muda nada só quando a sua saturação já bate certo com a do fundo, píxel a píxel; uma camada de cima que traga o mapa de saturação próprio da imagem é a identidade, e nada mais simples o é.', 'Os extremos são as demonstrações de assinatura: uma camada de cima cinzenta, com a sua saturação a zero, drena o fundo para uma escala de cinzentos lisa na sua própria luminosidade.', 'Um topo totalmente saturado faz o inverso, a empurrar cada cor do fundo para a saturação plena enquanto a sua luminosidade se mantém.', 'Um aviso honesto: quando esse empurrão força um canal para fora da gama, o passo de corte da especificação dobra ligeiramente a tonalidade para o trazer de volta — a saturação plena compra-se com pequenos desvios de tonalidade nas bordas.'], ['O Photoshop arquiva Saturation ao lado de Hue no grupo de componentes, e a web e P D F contêm-no a partir da mesma especificação do W 3 C.', 'O Photoshop também o oferece no modo de trinta e dois bits — Saturation está na mesma lista de trinta e dois bits que Hue, Color e Luminosity.', 'A sua medida de saturação é um desvio puro, o canal mais forte menos o mais fraco, tomado sobre os valores que o espaço de trabalho fornecer — por isso uma camada pode contar como mais saturada num editor codificado em gama do que a mesma camada medida em luz linear.', 'Nos dados H D R esse desvio pode ultrapassar um por completo, e o passo de corte trabalha constantemente, a puxar os canais excedidos de volta enquanto mantém a luminosidade onde o fundo a pôs.', 'Um componente movido, tudo o resto defendido — essa contenção é todo o carácter do modo.', 'Color.']]
ZH = [['色调一次移动了一种颜色的整个身份;饱和度是谨慎的兄弟,它只移动一样东西。', '背景保留它自己的色调和它自己的明度,和原来一模一样。', '改变的是它携带多少颜色:它的饱和度被逐像素地重新设为顶层的饱和度。', '一张暗淡的照片放在一张鲜艳的海报下面会变得鲜艳;同一张照片放在一层灰色面纱下面会被抽干。', '其它什么都不商量——画面的形状、阴影和色调都存活下来;只有它们的强度被重新分配。'], ['这套机器是色调引入的那一套:同样的 W 3 C 助手,以相反的方向运行。', '饱和度,在规范中,是一种颜色的差值——它最强的通道减去它最弱的通道。', '设置饱和度会重建背景颜色,使它的差值等于顶层的差值,在保持通道比例的同时拉伸或压缩它们。', '设置明度随后恢复背景自己的明度,使重建后的颜色恰好停在它开始时的亮度。', '组装起来,饱和度是这样:把背景的饱和度设为顶层的饱和度,再把结果的明度设为背景自己的明度。'], ['这里也没有中性色——中性是一种关系,不是一种颜料。', '顶层只有当它的饱和度已经逐像素地与背景相符时才什么都不改变;一层携带画面自身饱和度图的顶层就是恒等变换,没有更简单的了。', '极端情形是标志性的演示:灰色的顶层,饱和度为零,把背景抽干成在其自身明度上的纯灰度。', '完全饱和的顶层做相反的事,把每一种背景颜色推向完全饱和,同时保持它的明度。', '一个诚实的提醒:当这种推动把某个通道逼出范围时,规范的裁剪步骤会轻微弯曲色调把它带回来——完全饱和是用边缘处的小幅色调偏移买来的。'], ['Photoshop 把饱和度归在色调旁边的分量组中,网络和 P D F 从同一份 W 3 C 规范中包含它。', 'Photoshop 还在三十二位模式中提供它——饱和度与色调、颜色和明度同在那份三十二位名单上。', '它的饱和度度量是纯粹的差值,最强通道减去最弱通道,取自工作空间提供的任何数值——所以一个图层在伽马编码的编辑器中可以算作比在线性光中测量的同一图层更饱和。', '在 H D R 数据中,这个差值可以完全超过一,裁剪步骤会持续工作,把超出的通道拉回来,同时把明度保持在背景放置它的位置。', '一个分量被移动,其它一切都被守住——这种克制就是这个模式的全部性格。', '颜色。']]
PA = [['ਹਿਊ ਨੇ ਇੱਕ ਰੰਗ ਦੀ ਪੂਰੀ ਪਛਾਣ ਇੱਕੋ ਵਾਰ ਹਿਲਾਈ; ਸੰਤ੍ਰਿਪਤਾ ਸਾਵਧਾਨ ਭਰਾ ਹੈ, ਅਤੇ ਇਹ ਸਿਰਫ਼ ਇੱਕ ਚੀਜ਼ ਹਿਲਾਉਂਦਾ ਹੈ।', 'ਬੈਕਡ੍ਰੌਪ ਆਪਣੀ ਰੰਗਤ ਅਤੇ ਆਪਣੀ ਚਮਕ ਰੱਖਦਾ ਹੈ, ਬਿਲਕੁਲ ਜਿਵੇਂ ਉਹ ਸਨ।', 'ਜੋ ਬਦਲਦਾ ਹੈ ਉਹ ਇਹ ਹੈ ਕਿ ਇਹ ਕਿੰਨਾ ਰੰਗ ਲੈ ਕੇ ਚੱਲਦਾ ਹੈ: ਇਸ ਦੀ ਸੰਤ੍ਰਿਪਤਾ, ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ, ਉੱਪਰਲੀ ਪਰਤ ਦੀ ਸੰਤ੍ਰਿਪਤਾ ਉੱਤੇ ਮੁੜ ਸੈੱਟ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।', 'ਇੱਕ ਫਿੱਕੀ ਫੋਟੋਗ੍ਰਾਫ਼ ਇੱਕ ਚਮਕਦਾਰ ਪੋਸਟਰ ਹੇਠ ਚਮਕਦਾਰ ਨਿਕਲਦੀ ਹੈ; ਉਹੀ ਫੋਟੋਗ੍ਰਾਫ਼ ਇੱਕ ਸਲੇਟੀ ਪਰਦੇ ਹੇਠ ਨਿਚੋੜੀ ਹੋਈ ਨਿਕਲਦੀ ਹੈ।', 'ਹੋਰ ਕੁਝ ਵੀ ਤੈਅ ਨਹੀਂ ਹੁੰਦਾ — ਤਸਵੀਰ ਦੀਆਂ ਸ਼ਕਲਾਂ, ਇਸ ਦੀ ਛਾਂ ਅਤੇ ਇਸ ਦੀਆਂ ਰੰਗਤਾਂ ਬਚਦੀਆਂ ਹਨ; ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਦੀ ਤੀਬਰਤਾ ਮੁੜ ਸੌਂਪੀ ਜਾਂਦੀ ਹੈ।'], ['ਮਸ਼ੀਨਰੀ ਉਹੀ ਹੈ ਜੋ ਹਿਊ ਨੇ ਪੇਸ਼ ਕੀਤੀ ਸੀ: ਉਹੀ W 3 C ਸਹਾਇਕ, ਉਲਟੀ ਦਿਸ਼ਾ ਵਿੱਚ ਚਲਾਏ ਗਏ।', 'ਸੰਤ੍ਰਿਪਤਾ, ਸਪੈੱਕ ਵਿੱਚ, ਇੱਕ ਰੰਗ ਦਾ ਫੈਲਾਅ ਹੈ — ਇਸ ਦਾ ਸਭ ਤੋਂ ਤਾਕਤਵਰ ਚੈਨਲ ਘਟਾਓ ਇਸ ਦਾ ਸਭ ਤੋਂ ਕਮਜ਼ੋਰ।', 'ਸੰਤ੍ਰਿਪਤਾ ਸੈੱਟ ਕਰਨਾ ਬੈਕਡ੍ਰੌਪ ਰੰਗ ਨੂੰ ਮੁੜ ਬਣਾਉਂਦਾ ਹੈ ਤਾਂ ਜੋ ਇਸ ਦਾ ਫੈਲਾਅ ਉੱਪਰਲੀ ਪਰਤ ਦੇ ਫੈਲਾਅ ਬਰਾਬਰ ਹੋ ਜਾਵੇ, ਇਸ ਦੇ ਚੈਨਲਾਂ ਨੂੰ ਉਨ੍ਹਾਂ ਦੇ ਅਨੁਪਾਤ ਰੱਖਦਿਆਂ ਖਿੱਚਦਿਆਂ ਜਾਂ ਸੁੰਗਾੜਦਿਆਂ।', 'ਚਮਕ ਸੈੱਟ ਕਰਨਾ ਫਿਰ ਬੈਕਡ੍ਰੌਪ ਦੀ ਆਪਣੀ ਚਮਕ ਬਹਾਲ ਕਰਦਾ ਹੈ, ਤਾਂ ਜੋ ਮੁੜ ਬਣਿਆ ਰੰਗ ਬਿਲਕੁਲ ਉਸੇ ਚਮਕ ਉੱਤੇ ਬੈਠੇ ਜਿਸ ਨਾਲ ਇਹ ਸ਼ੁਰੂ ਹੋਇਆ ਸੀ।', 'ਜੋੜਿਆ ਜਾਵੇ ਤਾਂ ਸੰਤ੍ਰਿਪਤਾ ਇਹ ਹੈ: ਬੈਕਡ੍ਰੌਪ ਦੀ ਸੰਤ੍ਰਿਪਤਾ ਨੂੰ ਉੱਪਰਲੀ ਪਰਤ ਦੀ ਸੰਤ੍ਰਿਪਤਾ ਉੱਤੇ ਸੈੱਟ ਕਰੋ, ਫਿਰ ਨਤੀਜੇ ਦੀ ਚਮਕ ਨੂੰ ਬੈਕਡ੍ਰੌਪ ਦੀ ਆਪਣੀ ਚਮਕ ਉੱਤੇ ਸੈੱਟ ਕਰੋ।'], ['ਇੱਥੇ ਵੀ ਕੋਈ ਨਿਰਪੱਖ ਰੰਗ ਨਹੀਂ ਹੈ — ਨਿਰਪੱਖਤਾ ਇੱਕ ਸੰਬੰਧ ਹੈ, ਰੰਗ ਨਹੀਂ।', 'ਇੱਕ ਉੱਪਰਲੀ ਪਰਤ ਤਦ ਹੀ ਕੁਝ ਨਹੀਂ ਬਦਲਦੀ ਜਦ ਇਸ ਦੀ ਸੰਤ੍ਰਿਪਤਾ ਪਹਿਲਾਂ ਹੀ ਬੈਕਡ੍ਰੌਪ ਨਾਲ, ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ, ਮਿਲਦੀ ਹੋਵੇ; ਤਸਵੀਰ ਦਾ ਆਪਣਾ ਸੰਤ੍ਰਿਪਤਾ ਨਕਸ਼ਾ ਲੈ ਕੇ ਚੱਲਣ ਵਾਲੀ ਉੱਪਰਲੀ ਪਰਤ ਹੀ ਪਛਾਣ ਹੈ, ਅਤੇ ਇਸ ਤੋਂ ਸੌਖਾ ਕੁਝ ਨਹੀਂ।', 'ਸਿਰੇ ਹੀ ਦਸਤਖਤ ਡੈਮੋ ਹਨ: ਇੱਕ ਸਲੇਟੀ ਉੱਪਰਲੀ ਪਰਤ, ਇਸ ਦੀ ਸੰਤ੍ਰਿਪਤਾ ਜ਼ੀਰੋ, ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਇਸ ਦੀ ਆਪਣੀ ਚਮਕ ਉੱਤੇ ਸਾਦੇ ਸਲੇਟੀ-ਪੈਮਾਨੇ ਵਿੱਚ ਨਿਚੋੜ ਦਿੰਦੀ ਹੈ।', 'ਇੱਕ ਪੂਰੀ ਤਰ੍ਹਾਂ ਸੰਤ੍ਰਿਪਤ ਸਿਖਰ ਇਸ ਦਾ ਉਲਟ ਕਰਦਾ ਹੈ, ਹਰ ਬੈਕਡ੍ਰੌਪ ਰੰਗ ਨੂੰ ਪੂਰੀ ਸੰਤ੍ਰਿਪਤਾ ਵੱਲ ਧੱਕਦਿਆਂ ਜਦਕਿ ਇਸ ਦੀ ਚਮਕ ਟਿਕੀ ਰਹਿੰਦੀ ਹੈ।', 'ਇੱਕ ਇਮਾਨਦਾਰ ਚੇਤਾਵਨੀ: ਜਦ ਉਹ ਧੱਕਾ ਕਿਸੇ ਚੈਨਲ ਨੂੰ ਰੇਂਜ ਤੋਂ ਬਾਹਰ ਮਜਬੂਰ ਕਰਦਾ ਹੈ, ਤਾਂ ਸਪੈੱਕ ਦਾ ਕਲਿੱਪਿੰਗ ਕਦਮ ਇਸ ਨੂੰ ਵਾਪਸ ਲਿਆਉਣ ਲਈ ਰੰਗਤ ਨੂੰ ਥੋੜ੍ਹਾ ਮੋੜਦਾ ਹੈ — ਪੂਰੀ ਸੰਤ੍ਰਿਪਤਾ ਕਿਨਾਰਿਆਂ ਉੱਤੇ ਛੋਟੇ ਰੰਗਤ ਬਦਲਾਵਾਂ ਨਾਲ ਖਰੀਦੀ ਜਾਂਦੀ ਹੈ।'], ['ਫੋਟੋਸ਼ਾਪ ਸੰਤ੍ਰਿਪਤਾ ਨੂੰ ਕੰਪੋਨੈਂਟ ਸਮੂਹ ਵਿੱਚ ਹਿਊ ਦੇ ਕੋਲ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਵੈੱਬ ਅਤੇ P D F ਇਸ ਨੂੰ ਉਸੇ W 3 C ਸਪੈੱਕ ਤੋਂ ਰੱਖਦੇ ਹਨ।', 'ਫੋਟੋਸ਼ਾਪ ਇਸ ਨੂੰ ਬੱਤੀ-ਬਿਟ ਮੋਡ ਵਿੱਚ ਵੀ ਪੇਸ਼ ਕਰਦਾ ਹੈ — ਸੰਤ੍ਰਿਪਤਾ ਉਸੇ ਬੱਤੀ-ਬਿਟ ਸੂਚੀ ਉੱਤੇ ਹੈ ਜਿਸ ਉੱਤੇ ਹਿਊ, ਰੰਗ ਅਤੇ ਚਮਕ ਹਨ।', 'ਇਸ ਦਾ ਸੰਤ੍ਰਿਪਤਾ ਮਾਪ ਇੱਕ ਸ਼ੁੱਧ ਫੈਲਾਅ ਹੈ, ਸਭ ਤੋਂ ਤਾਕਤਵਰ ਚੈਨਲ ਘਟਾਓ ਸਭ ਤੋਂ ਕਮਜ਼ੋਰ, ਜੋ ਵੀ ਮੁੱਲ ਵਰਕਿੰਗ ਸਪੇਸ ਦਿੰਦੀ ਹੈ ਉਨ੍ਹਾਂ ਉੱਤੇ ਲਿਆ ਗਿਆ — ਇਸ ਲਈ ਇੱਕ ਪਰਤ ਇੱਕ ਗਾਮਾ-ਏਨਕੋਡ ਕੀਤੇ ਸੰਪਾਦਕ ਵਿੱਚ ਉਸੇ ਪਰਤ ਨਾਲੋਂ ਵੱਧ ਸੰਤ੍ਰਿਪਤ ਗਿਣੀ ਜਾ ਸਕਦੀ ਹੈ ਜੋ ਲੀਨੀਅਰ ਰੌਸ਼ਨੀ ਵਿੱਚ ਮਾਪੀ ਗਈ ਹੋਵੇ।', 'H D R ਡਾਟਾ ਵਿੱਚ ਉਹ ਫੈਲਾਅ ਇੱਕ ਤੋਂ ਪੂਰੀ ਤਰ੍ਹਾਂ ਵੱਧ ਸਕਦਾ ਹੈ, ਅਤੇ ਕਲਿੱਪਿੰਗ ਕਦਮ ਲਗਾਤਾਰ ਕੰਮ ਕਰਦਾ ਹੈ, ਵੱਧ ਗਏ ਚੈਨਲਾਂ ਨੂੰ ਵਾਪਸ ਖਿੱਚਦਿਆਂ ਜਦਕਿ ਚਮਕ ਨੂੰ ਉੱਥੇ ਰੱਖਦਾ ਹੈ ਜਿੱਥੇ ਬੈਕਡ੍ਰੌਪ ਨੇ ਇਸ ਨੂੰ ਰੱਖਿਆ ਸੀ।', 'ਇੱਕ ਕੰਪੋਨੈਂਟ ਹਿਲਾਇਆ, ਬਾਕੀ ਸਭ ਬਚਾਇਆ — ਇਹੀ ਸੰਜਮ ਮੋਡ ਦਾ ਪੂਰਾ ਸੁਭਾਅ ਹੈ।', 'ਰੰਗ।']]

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
        with open(os.path.join(SUBS, f"saturation.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "saturation.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Only One Thing Moves', 2: 'The Same Helpers, Run Backwards', 3: 'No Neutral, Only a Match', 4: 'A Spread the Space Can Stretch'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Saturation? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 30, 2026) — native-speaker review recommended before publishing.",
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
