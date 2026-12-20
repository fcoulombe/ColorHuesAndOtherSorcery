#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 2 — What is a Color Model?, 8 languages.

English sentences and chapter titles are embedded below, copied from
panels.py (NARR, with the display cleanup "R G B" -> "RGB", and TITLES):
unlike the other episodes, this panels.py cannot be imported — it draws
frames to /tmp/pn and opens the cover image by an absolute VM path on
import. Translations are sentence-aligned 1:1 (same sentences/order/
chapters), recovered from the episode's existing translated script texts
(script.<lang>.md / subtitles pass 1). Timing: word-share within each
chapter (character count for zh), chapter offsets cumulative. Segment
durations are measured from the Rueful Umbrella narration in
audio-umbrella/ exactly as build_umbrella.py computes them
(raw duration / ATEMPO). Outputs: script.<lang>.md (fr/es/it/pt-br/pt-pt/zh/pa) and
subtitles/color-model.<lang>.srt for all 8 languages.
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import caption_sys  # noqa: E402  (shared sentence-aware cue chunker)
SUBS = os.path.join(HERE, "subtitles")
os.makedirs(SUBS, exist_ok=True)
ATEMPO = 0.92
NB = 6
PREFIX = "color-model"

TITLES = ['A color model is math', 'RGB Color Model', 'Many kinds of models', 'Color Depth', 'Quantization: the staircase', 'Banding: when steps show']

EN = [
 ['A color model is a mathematical way to write a color down.',
  'Instead of pointing at a color, you describe it with a short list of numbers, called a tuple: three numbers, or sometimes four.',
  'That is all a model is.',
  'A recipe for turning a color into numbers, and numbers back into a color.',
  'And the model alone is not absolute.',
  'Those numbers do not name one exact real color until a color space maps them to one.'],
 ['The model behind every screen is RGB: red, green, and blue, the three additive primaries of light.',
  'Every color is just a mix: how much red, how much green, how much blue.',
  'All zero is black.',
  'All maximum is white.',
  'Red is the long wavelength primary, green sits in the middle of the spectrum, and blue is the short wavelength end.',
  'Three numbers, millions of colors.'],
 ['There are lots of different color models.',
  'HSV: hue, saturation, and value.',
  'YCbCr splits brightness from color, for video.',
  'LMS copies your eyes: one number per cone type.',
  'Some are additive: start from black, add light.',
  'RGB is one.',
  'Others are subtractive: start from white, and each layer of ink, dye, or paint takes light away.',
  "That is CMYK: cyan, magenta, yellow, and black, the printer's inks.",
  'Real paint is messier than the model, which is why blue and yellow paint make green, not grey.'],
 ['But which numbers are allowed?',
  'In a computer, each component is an integer with a limited set of values.',
  'That limit is the color depth.',
  'One bit per component gives two values: zero or one.',
  'Eight bits give two hundred fifty six values, zero to two hundred fifty five.',
  'Sixteen bits give over sixty five thousand.',
  'Add all three components, and eight bits each is the famous twenty four bit color: about sixteen point seven million possible colors.'],
 ['Limiting the values like this is called quantization.',
  'The real world is continuous: a sunset changes smoothly, with no steps.',
  'Quantization forces that smooth change onto a staircase.',
  'Every in-between color is rounded to the nearest allowed step.',
  'Bit depth is the size of that staircase.',
  'More bits, finer steps.',
  'Fewer bits, coarser steps.'],
 ['And you can see it.',
  'At eight bits per channel, a sky gradient has two hundred fifty six steps, and it looks smooth.',
  'Drop to seven bits, then six, then five, then four — just sixteen steps — and the smooth sky slowly breaks into visible bands.',
  'That is banding, or posterization.',
  'So remember: a color model writes color as numbers.',
  'Bit depth quantizes those numbers.',
  'And that quantization is what decides how smooth your colors can be.'],
]
FR = [
 ["Un modèle de couleur est une façon mathématique d'écrire une couleur.",
  'Au lieu de montrer une couleur du doigt, vous la décrivez avec une courte liste de nombres, appelée un tuple : trois nombres, ou parfois quatre.',
  "C'est tout ce qu'est un modèle.",
  'Une recette pour transformer une couleur en nombres, et des nombres en une couleur.',
  "Et le modèle seul n'est pas absolu.",
  "Ces nombres ne désignent pas une couleur réelle exacte tant qu'un espace de couleur ne les associe pas à une."],
 ['Le modèle derrière chaque écran est RGB : rouge, vert et bleu, les trois couleurs primaires additives de la lumière.',
  'Chaque couleur est juste un mélange : combien de rouge, combien de vert, combien de bleu.',
  "Tout à zéro, c'est noir.",
  "Tout au maximum, c'est blanc.",
  "Le rouge est la primaire de grande longueur d'onde, le vert se situe au milieu du spectre, et le bleu est l'extrémité de courte longueur d'onde.",
  'Trois nombres, des millions de couleurs.'],
 ['Il existe plein de modèles de couleur différents.',
  'HSV : teinte, saturation et valeur.',
  'YCbCr sépare la luminosité de la couleur, pour la vidéo.',
  'LMS copie vos yeux : un nombre par type de cône.',
  'Certains sont additifs : on part du noir, on ajoute de la lumière.',
  "RGB en est un.",
  "D'autres sont soustractifs : on part du blanc, et chaque couche d'encre, de teinture ou de peinture retire de la lumière.",
  "C'est le CMYK : cyan, magenta, jaune et noir, les encres de l'imprimeur.",
  "La vraie peinture est plus désordonnée que le modèle, c'est pourquoi la peinture bleue et la peinture jaune donnent du vert, pas du gris."],
 ['Mais quels nombres sont permis ?',
  'Dans un ordinateur, chaque composante est un entier avec un ensemble limité de valeurs.',
  "Cette limite, c'est la profondeur de couleur.",
  'Un bit par composante donne deux valeurs : zéro ou un.',
  'Huit bits donnent deux cent cinquante-six valeurs, de zéro à deux cent cinquante-cinq.',
  'Seize bits en donnent plus de soixante-cinq mille.',
  'Additionnez les trois composantes, et huit bits chacune donnent la fameuse couleur vingt-quatre bits : environ seize virgule sept millions de couleurs possibles.'],
 ["Limiter les valeurs de cette façon s'appelle la quantification.",
  'Le monde réel est continu : un coucher de soleil change en douceur, sans paliers.',
  'La quantification force ce changement doux sur un escalier.',
  'Chaque couleur intermédiaire est arrondie au palier permis le plus proche.',
  'La profondeur de couleur est la taille de cet escalier.',
  'Plus de bits, des marches plus fines.',
  'Moins de bits, des marches plus grossières.'],
 ['Et ça se voit.',
  'À huit bits par canal, un dégradé de ciel compte deux cent cinquante-six marches, et il semble lisse.',
  "Descendez à sept bits, puis six, puis cinq, puis quatre — seulement seize marches — et le ciel lisse se brise lentement en bandes visibles.",
  "C'est le banding, ou postérisation.",
  'Alors retenez ceci : un modèle de couleur écrit la couleur en nombres.',
  'La profondeur de couleur quantifie ces nombres.',
  "Et c'est cette quantification qui décide à quel point vos couleurs peuvent être lisses."],
]
ES = [
 ['Un modelo de color es una forma matemática de escribir un color.',
  'En lugar de señalar un color, lo describes con una lista corta de números, llamada tupla: tres números, o a veces cuatro.',
  'Eso es todo lo que es un modelo.',
  'Una receta para convertir un color en números, y los números de nuevo en un color.',
  'Y el modelo por sí solo no es absoluto.',
  'Esos números no nombran un color real exacto hasta que un espacio de color los asigna a uno.'],
 ['El modelo detrás de cada pantalla es RGB: rojo, verde y azul, los tres colores primarios aditivos de la luz.',
  'Cada color es solo una mezcla: cuánto rojo, cuánto verde, cuánto azul.',
  'Todo cero es negro.',
  'Todo al máximo es blanco.',
  'El rojo es el primario de longitud de onda larga, el verde está en el medio del espectro y el azul es el extremo de longitud de onda corta.',
  'Tres números, millones de colores.'],
 ['Hay muchos modelos de color diferentes.',
  'HSV: tono, saturación y valor.',
  'YCbCr separa el brillo del color, para video.',
  'LMS copia tus ojos: un número por cada tipo de cono.',
  'Algunos son aditivos: partes del negro, sumas luz.',
  'RGB es uno.',
  'Otros son sustractivos: parten del blanco, y cada capa de tinta, tinte o pintura quita luz.',
  'Eso es CMYK: cian, magenta, amarillo y negro, las tintas de la imprenta.',
  'La pintura real es más desordenada que el modelo, por eso la pintura azul y la amarilla producen verde, no gris.'],
 ['Pero ¿qué números están permitidos?',
  'En una computadora, cada componente es un número entero con un conjunto limitado de valores.',
  'Ese límite es la profundidad de color.',
  'Un bit por componente da dos valores: cero o uno.',
  'Ocho bits dan doscientos cincuenta y seis valores, de cero a doscientos cincuenta y cinco.',
  'Dieciséis bits dan más de sesenta y cinco mil.',
  'Suma los tres componentes, y ocho bits cada uno es el famoso color de veinticuatro bits: unos dieciséis coma siete millones de colores posibles.'],
 ['Limitar los valores así se llama cuantización.',
  'El mundo real es continuo: una puesta de sol cambia suavemente, sin escalones.',
  'La cuantización fuerza ese cambio suave a una escalera.',
  'Cada color intermedio se redondea al escalón permitido más cercano.',
  'La profundidad de color es el tamaño de esa escalera.',
  'Más bits, escalones más finos.',
  'Menos bits, escalones más gruesos.'],
 ['Y se puede ver.',
  'Con ocho bits por canal, un degradado de cielo tiene doscientos cincuenta y seis escalones y se ve suave.',
  'Baja a siete bits, luego seis, luego cinco, luego cuatro — solo dieciséis escalones — y el cielo suave se rompe lentamente en bandas visibles.',
  'Eso es banding, o posterización.',
  'Así que recuerda: un modelo de color escribe el color como números.',
  'La profundidad de color cuantiza esos números.',
  'Y esa cuantización es lo que decide qué tan suaves pueden ser tus colores.'],
]
IT = [
 ['Un modello di colore è un modo matematico di scrivere un colore.',
  'Invece di indicare un colore, lo descrivi con una breve lista di numeri, chiamata tupla: tre numeri, o a volte quattro.',
  'Questo è tutto ciò che è un modello.',
  'Una ricetta per trasformare un colore in numeri, e i numeri di nuovo in un colore.',
  'E il modello da solo non è assoluto.',
  'Quei numeri non indicano un colore reale esatto finché uno spazio colore non li mappa su uno.'],
 ['Il modello dietro ogni schermo è RGB: rosso, verde e blu, i tre colori primari additivi della luce.',
  'Ogni colore è solo una miscela: quanto rosso, quanto verde, quanto blu.',
  'Tutto zero è nero.',
  'Tutto al massimo è bianco.',
  "Il rosso è il primario a lunghezza d'onda lunga, il verde si trova al centro dello spettro e il blu è l'estremità a lunghezza d'onda corta.",
  'Tre numeri, milioni di colori.'],
 ['Esistono tantissimi modelli di colore diversi.',
  'HSV: tonalità, saturazione e valore.',
  'YCbCr separa la luminosità dal colore, per il video.',
  'LMS copia i tuoi occhi: un numero per ogni tipo di cono.',
  'Alcuni sono additivi: parti dal nero, aggiungi luce.',
  'RGB è uno di questi.',
  'Altri sono sottrattivi: partono dal bianco, e ogni strato di inchiostro, colorante o vernice toglie luce.',
  "Questo è CMYK: ciano, magenta, giallo e nero, gli inchiostri dello stampatore.",
  'La vernice reale è più disordinata del modello, ed è per questo che la vernice blu e quella gialla producono il verde, non il grigio.'],
 ['Ma quali numeri sono consentiti?',
  'In un computer, ogni componente è un numero intero con un insieme limitato di valori.',
  'Quel limite è la profondità di colore.',
  'Un bit per componente dà due valori: zero o uno.',
  'Otto bit danno duecentocinquantasei valori, da zero a duecentocinquantacinque.',
  'Sedici bit ne danno oltre sessantacinquemila.',
  'Somma tutte e tre le componenti, e otto bit ciascuna danno il famoso colore a ventiquattro bit: circa sedici virgola sette milioni di colori possibili.'],
 ['Limitare i valori in questo modo si chiama quantizzazione.',
  'Il mondo reale è continuo: un tramonto cambia in modo graduale, senza gradini.',
  'La quantizzazione forza quel cambiamento graduale su una scala.',
  'Ogni colore intermedio viene arrotondato al gradino consentito più vicino.',
  'La profondità di colore è la dimensione di quella scala.',
  'Più bit, gradini più fini.',
  'Meno bit, gradini più grossolani.'],
 ['E si vede.',
  'A otto bit per canale, un gradiente del cielo ha duecentocinquantasei gradini e appare liscio.',
  'Scendi a sette bit, poi sei, poi cinque, poi quattro — appena sedici gradini — e il cielo liscio si spezza lentamente in bande visibili.',
  "Questo è il banding, o posterizzazione.",
  'Quindi ricorda: un modello di colore scrive il colore come numeri.',
  'La profondità di colore quantizza quei numeri.',
  'Ed è quella quantizzazione a decidere quanto possono essere lisci i tuoi colori.'],
]
PT_BR = [
 [
  "Um modelo de cor é uma maneira matemática de escrever uma cor.",
  "Em vez de apontar para uma cor, você a descreve com uma lista curta de números, chamada tupla: três números, ou às vezes quatro.",
  "Isso é tudo o que um modelo é.",
  "Uma receita para transformar uma cor em números, e números de volta em uma cor.",
  "E o modelo sozinho não é absoluto.",
  "Esses números não nomeiam uma cor real exata até que um espaço de cor os mapeie para uma."
 ],
 [
  "O modelo por trás de cada tela é o RGB: vermelho, verde e azul, as três cores primárias aditivas da luz.",
  "Cada cor é apenas uma mistura: quanto de vermelho, quanto de verde, quanto de azul.",
  "Tudo zero é preto.",
  "Tudo no máximo é branco.",
  "O vermelho é a primária de comprimento de onda longo, o verde fica no meio do espectro e o azul é a extremidade de comprimento de onda curto.",
  "Três números, milhões de cores."
 ],
 [
  "Existem muitos modelos de cor diferentes.",
  "HSV: matiz, saturação e valor.",
  "YCbCr separa o brilho da cor, para vídeo.",
  "LMS copia os seus olhos: um número para cada tipo de cone.",
  "Alguns são aditivos: comece do preto, adicione luz.",
  "O RGB é um deles.",
  "Outros são subtrativos: começam do branco, e cada camada de tinta, corante ou pintura retira luz.",
  "Isso é CMYK: ciano, magenta, amarelo e preto, as tintas da gráfica.",
  "A tinta real é mais bagunçada do que o modelo, e é por isso que tinta azul e tinta amarela produzem verde, não cinza."
 ],
 [
  "Mas quais números são permitidos?",
  "Em um computador, cada componente é um número inteiro com um conjunto limitado de valores.",
  "Esse limite é a profundidade de cor.",
  "Um bit por componente dá dois valores: zero ou um.",
  "Oito bits dão duzentos e cinquenta e seis valores, de zero a duzentos e cinquenta e cinco.",
  "Dezesseis bits dão mais de sessenta e cinco mil.",
  "Some os três componentes, e oito bits cada um é a famosa cor de vinte e quatro bits: cerca de dezesseis vírgula sete milhões de cores possíveis."
 ],
 [
  "Limitar os valores dessa forma se chama quantização.",
  "O mundo real é contínuo: um pôr do sol muda suavemente, sem degraus.",
  "A quantização força essa mudança suave para uma escada.",
  "Cada cor intermediária é arredondada para o degrau permitido mais próximo.",
  "A profundidade de cor é o tamanho dessa escada.",
  "Mais bits, degraus mais finos.",
  "Menos bits, degraus mais grosseiros."
 ],
 [
  "E dá para ver.",
  "Com oito bits por canal, um gradiente de céu tem duzentos e cinquenta e seis degraus e parece suave.",
  "Desça para sete bits, depois seis, depois cinco, depois quatro — apenas dezesseis degraus — e o céu suave se parte lentamente em faixas visíveis.",
  "Isso é banding, ou posterização.",
  "Então lembre-se: um modelo de cor escreve a cor como números.",
  "A profundidade de cor quantiza esses números.",
  "E é essa quantização que decide o quão suaves suas cores podem ser."
 ]
]

PT_PT = [
 [
  "Um modelo de cor é uma maneira matemática de escrever uma cor.",
  "Em vez de apontar para uma cor, descreve-se com uma lista curta de números, chamada tupla: três números, ou às vezes quatro.",
  "Isso é tudo o que um modelo é.",
  "Uma receita para transformar uma cor em números, e números de volta em uma cor.",
  "E o modelo sozinho não é absoluto.",
  "Esses números não nomeiam uma cor real exata até que um espaço de cor os mapeie para uma."
 ],
 [
  "O modelo por trás de cada ecrã é o RGB: vermelho, verde e azul, as três cores primárias aditivas da luz.",
  "Cada cor é apenas uma mistura: quanto de vermelho, quanto de verde, quanto de azul.",
  "Tudo zero é preto.",
  "Tudo no máximo é branco.",
  "O vermelho é a primária de comprimento de onda longo, o verde fica no meio do espectro e o azul é a extremidade de comprimento de onda curto.",
  "Três números, milhões de cores."
 ],
 [
  "Existem muitos modelos de cor diferentes.",
  "HSV: matiz, saturação e valor.",
  "YCbCr separa o brilho da cor, para vídeo.",
  "LMS copia os seus olhos: um número para cada tipo de cone.",
  "Alguns são aditivos: começar do preto, adicionar luz.",
  "O RGB é um deles.",
  "Outros são subtrativos: começam do branco, e cada camada de tinta, corante ou pintura retira luz.",
  "Isso é CMYK: ciano, magenta, amarelo e preto, as tintas da tipografia.",
  "A tinta real é mais desorganizada do que o modelo, e é por isso que tinta azul e tinta amarela produzem verde, não cinza."
 ],
 [
  "Mas quais números são permitidos?",
  "Num computador, cada componente é um número inteiro com um conjunto limitado de valores.",
  "Esse limite é a profundidade de cor.",
  "Um bit por componente dá dois valores: zero ou um.",
  "Oito bits dão duzentos e cinquenta e seis valores, de zero a duzentos e cinquenta e cinco.",
  "Dezasseis bits dão mais de sessenta e cinco mil.",
  "Some os três componentes, e oito bits cada um é a famosa cor de vinte e quatro bits: cerca de dezasseis vírgula sete milhões de cores possíveis."
 ],
 [
  "Limitar os valores dessa forma chama-se quantização.",
  "O mundo real é contínuo: um pôr do sol muda suavemente, sem degraus.",
  "A quantização força essa mudança suave para uma escada.",
  "Cada cor intermédia é arredondada para o degrau permitido mais próximo.",
  "A profundidade de cor é o tamanho dessa escada.",
  "Mais bits, degraus mais finos.",
  "Menos bits, degraus mais grosseiros."
 ],
 [
  "E vê-se.",
  "Com oito bits por canal, um gradiente de céu tem duzentos e cinquenta e seis degraus e parece suave.",
  "Desça para sete bits, depois seis, depois cinco, depois quatro — apenas dezasseis degraus — e o céu suave parte-se lentamente em faixas visíveis.",
  "Isso é banding, ou posterização.",
  "Então lembre-se: um modelo de cor escreve a cor como números.",
  "A profundidade de cor quantiza esses números.",
  "E é essa quantização que decide quão suaves as cores podem ser."
 ]
]
ZH = [
 ['颜色模型是一种用数学方式写下颜色的方法。',
  '你不用指着一种颜色，而是用一小列数字来描述它，这列数字叫做元组：三个数字，有时是四个。',
  '模型就是这么简单。',
  '一个把颜色变成数字、再把数字变回颜色的配方。',
  '而模型本身并不是绝对的。',
  '在色彩空间把这些数字映射到某个真实颜色之前，它们并不指明某一个确切的真实颜色。'],
 ['每个屏幕背后的模型是 RGB：红、绿、蓝，光的加色三原色。',
  '每种颜色都只是一种混合：多少红、多少绿、多少蓝。',
  '全为零就是黑色。',
  '全为最大值就是白色。',
  '红是长波长原色，绿位于光谱中间，蓝是短波长一端。',
  '三个数字，数百万种颜色。'],
 ['颜色模型有很多种。',
  'HSV：色相、饱和度和明度。',
  'YCbCr 把亮度和颜色分开，用于视频。',
  'LMS 模仿你的眼睛：每种视锥细胞一个数字。',
  '有些是加色模型：从黑色开始，添加光。',
  'RGB 就是一个。',
  '另一些是减色模型：从白色开始，每一层油墨、染料或颜料都带走光。',
  '这就是 CMYK：青、品红、黄和黑，印刷用的油墨。',
  '真实的颜料比模型更混乱，这就是为什么蓝色和黄色颜料混合出绿色，而不是灰色。'],
 ['但哪些数字是允许的？',
  '在计算机中，每个分量都是一个取值集合有限的整数。',
  '这个限制就是色深。',
  '每个分量一比特给出两个值：零或一。',
  '八比特给出二百五十六个值，从零到二百五十五。',
  '十六比特给出超过六万五千个值。',
  '把三个分量加起来，每个分量八比特就是著名的二十四位色：大约一千六百七十万种可能的颜色。'],
 ['像这样限制取值就叫做量化。',
  '真实世界是连续的：日落平滑地变化，没有台阶。',
  '量化把这种平滑变化强行套到一个阶梯上。',
  '每一个中间颜色都被四舍五入到最接近的允许台阶。',
  '色深就是那个阶梯的大小。',
  '比特越多，台阶越细。',
  '比特越少，台阶越粗。'],
 ['而且你能看得出来。',
  '在每个通道八比特下，天空渐变有二百五十六个台阶，看起来很平滑。',
  '降到七比特，然后六比特、五比特、四比特——只有十六个台阶——平滑的天空慢慢碎成可见的条带。',
  '这就是色带，或者说色调分离。',
  '所以记住：颜色模型把颜色写成数字。',
  '色深把这些数字量化。',
  '而正是这种量化决定了你的颜色能有多平滑。'],
]
PA = [
 ['ਰੰਗ ਮਾਡਲ ਇੱਕ ਰੰਗ ਨੂੰ ਲਿਖਣ ਦਾ ਇੱਕ ਗਣਿਤਿਕ ਤਰੀਕਾ ਹੈ।',
  'ਕਿਸੇ ਰੰਗ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਨ ਦੀ ਬਜਾਏ, ਤੁਸੀਂ ਇਸ ਨੂੰ ਨੰਬਰਾਂ ਦੀ ਇੱਕ ਛੋਟੀ ਸੂਚੀ ਨਾਲ ਦੱਸਦੇ ਹੋ, ਜਿਸ ਨੂੰ ਟਿਊਪਲ ਕਹਿੰਦੇ ਹਨ: ਤਿੰਨ ਨੰਬਰ, ਜਾਂ ਕਦੇ-ਕਦੇ ਚਾਰ।',
  'ਮਾਡਲ ਬਸ ਇੰਨਾ ਹੀ ਹੈ।',
  'ਇੱਕ ਰੰਗ ਨੂੰ ਨੰਬਰਾਂ ਵਿੱਚ ਬਦਲਣ, ਅਤੇ ਨੰਬਰਾਂ ਨੂੰ ਫਿਰ ਰੰਗ ਵਿੱਚ ਬਦਲਣ ਦੀ ਵਿਧੀ।',
  'ਅਤੇ ਮਾਡਲ ਇਕੱਲਾ ਪੂਰਨ ਨਹੀਂ ਹੈ।',
  'ਉਹ ਨੰਬਰ ਕਿਸੇ ਇੱਕ ਸਹੀ ਅਸਲੀ ਰੰਗ ਦਾ ਨਾਮ ਨਹੀਂ ਲੈਂਦੇ ਜਦੋਂ ਤੱਕ ਕੋਈ ਰੰਗ ਸਪੇਸ ਉਨ੍ਹਾਂ ਨੂੰ ਇੱਕ ਰੰਗ ਨਾਲ ਨਹੀਂ ਜੋੜਦਾ।'],
 ['ਹਰ ਸਕ੍ਰੀਨ ਦੇ ਪਿੱਛੇ ਵਾਲਾ ਮਾਡਲ RGB ਹੈ: ਲਾਲ, ਹਰਾ ਅਤੇ ਨੀਲਾ, ਰੋਸ਼ਨੀ ਦੇ ਤਿੰਨ ਜੋੜਵੇਂ ਮੁੱਢਲੇ ਰੰਗ।',
  'ਹਰ ਰੰਗ ਬਸ ਇੱਕ ਮਿਸ਼ਰਣ ਹੈ: ਕਿੰਨਾ ਲਾਲ, ਕਿੰਨਾ ਹਰਾ, ਕਿੰਨਾ ਨੀਲਾ।',
  'ਸਭ ਜ਼ੀਰੋ ਮਤਲਬ ਕਾਲਾ।',
  'ਸਭ ਵੱਧ ਤੋਂ ਵੱਧ ਮਤਲਬ ਚਿੱਟਾ।',
  'ਲਾਲ ਲੰਬੀ ਤਰੰਗ-ਲੰਬਾਈ ਵਾਲਾ ਮੁੱਢਲਾ ਰੰਗ ਹੈ, ਹਰਾ ਸਪੈਕਟ੍ਰਮ ਦੇ ਵਿਚਕਾਰ ਹੈ, ਅਤੇ ਨੀਲਾ ਛੋਟੀ ਤਰੰਗ-ਲੰਬਾਈ ਵਾਲਾ ਸਿਰਾ ਹੈ।',
  'ਤਿੰਨ ਨੰਬਰ, ਲੱਖਾਂ ਰੰਗ।'],
 ['ਰੰਗ ਮਾਡਲ ਬਹੁਤ ਸਾਰੀਆਂ ਕਿਸਮਾਂ ਦੇ ਹੁੰਦੇ ਹਨ।',
  'HSV: ਰੰਗਤ, ਸੰਤ੍ਰਿਪਤਾ ਅਤੇ ਮੁੱਲ।',
  'YCbCr ਚਮਕ ਨੂੰ ਰੰਗ ਤੋਂ ਵੱਖ ਕਰਦਾ ਹੈ, ਵੀਡੀਓ ਲਈ।',
  'LMS ਤੁਹਾਡੀਆਂ ਅੱਖਾਂ ਦੀ ਨਕਲ ਕਰਦਾ ਹੈ: ਹਰ ਕਿਸਮ ਦੇ ਕੋਨ ਲਈ ਇੱਕ ਨੰਬਰ।',
  'ਕੁਝ ਜੋੜਵੇਂ ਹੁੰਦੇ ਹਨ: ਕਾਲੇ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ, ਰੋਸ਼ਨੀ ਜੋੜੋ।',
  'RGB ਇੱਕ ਹੈ।',
  'ਦੂਜੇ ਘਟਾਉਵੇਂ ਹੁੰਦੇ ਹਨ: ਚਿੱਟੇ ਤੋਂ ਸ਼ੁਰੂ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਸਿਆਹੀ, ਰੰਗ ਜਾਂ ਪੇਂਟ ਦੀ ਹਰ ਪਰਤ ਰੋਸ਼ਨੀ ਨੂੰ ਦੂਰ ਲੈ ਜਾਂਦੀ ਹੈ।',
  'ਇਹ CMYK ਹੈ: ਸਿਆਨ, ਮੈਜੈਂਟਾ, ਪੀਲਾ ਅਤੇ ਕਾਲਾ, ਛਪਾਈ ਵਾਲੀਆਂ ਸਿਆਹੀਆਂ।',
  'ਅਸਲੀ ਪੇਂਟ ਮਾਡਲ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਗੜਬੜ ਵਾਲਾ ਹੁੰਦਾ ਹੈ, ਇਸੇ ਲਈ ਨੀਲਾ ਅਤੇ ਪੀਲਾ ਪੇਂਟ ਹਰਾ ਬਣਾਉਂਦੇ ਹਨ, ਸਲੇਟੀ ਨਹੀਂ।'],
 ['ਪਰ ਕਿਹੜੇ ਨੰਬਰਾਂ ਦੀ ਇਜਾਜ਼ਤ ਹੈ?',
  'ਕੰਪਿਊਟਰ ਵਿੱਚ, ਹਰ ਹਿੱਸਾ ਇੱਕ ਪੂਰਨ ਅੰਕ ਹੁੰਦਾ ਹੈ ਜਿਸ ਦੇ ਮੁੱਲਾਂ ਦਾ ਸੀਮਿਤ ਸਮੂਹ ਹੁੰਦਾ ਹੈ।',
  'ਉਹ ਸੀਮਾ ਹੀ ਬਿੱਟ ਡੂੰਘਾਈ ਹੈ।',
  'ਹਰ ਹਿੱਸੇ ਲਈ ਇੱਕ ਬਿੱਟ ਦੋ ਮੁੱਲ ਦਿੰਦਾ ਹੈ: ਜ਼ੀਰੋ ਜਾਂ ਇੱਕ।',
  'ਅੱਠ ਬਿੱਟ ਦੋ ਸੌ ਛਪੰਜਾ ਮੁੱਲ ਦਿੰਦੇ ਹਨ, ਜ਼ੀਰੋ ਤੋਂ ਦੋ ਸੌ ਪਚਵੰਜਾ ਤੱਕ।',
  'ਸੋਲਾਂ ਬਿੱਟ ਪੈਂਹਟ ਹਜ਼ਾਰ ਤੋਂ ਵੱਧ ਦਿੰਦੇ ਹਨ।',
  'ਤਿੰਨਾਂ ਹਿੱਸਿਆਂ ਨੂੰ ਜੋੜੋ, ਅਤੇ ਹਰ ਇੱਕ ਦੇ ਅੱਠ ਬਿੱਟ ਮਸ਼ਹੂਰ ਚੌਵੀ ਬਿੱਟ ਰੰਗ ਹੈ: ਲਗਭਗ ਸੋਲਾਂ ਦਸ਼ਮਲਵ ਸੱਤ ਮਿਲੀਅਨ ਸੰਭਵ ਰੰਗ।'],
 ['ਇਸ ਤਰ੍ਹਾਂ ਮੁੱਲਾਂ ਨੂੰ ਸੀਮਿਤ ਕਰਨ ਨੂੰ ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਕਹਿੰਦੇ ਹਨ।',
  'ਅਸਲੀ ਦੁਨੀਆ ਨਿਰੰਤਰ ਹੈ: ਸੂਰਜ ਡੁੱਬਣਾ ਸੁਚਾਰੂ ਢੰਗ ਨਾਲ ਬਦਲਦਾ ਹੈ, ਬਿਨਾਂ ਕਦਮਾਂ ਦੇ।',
  "ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਉਸ ਸੁਚਾਰੂ ਬਦਲਾਅ ਨੂੰ ਇੱਕ ਪੌੜੀ 'ਤੇ ਮਜਬੂਰ ਕਰਦੀ ਹੈ।",
  'ਹਰ ਵਿਚਕਾਰਲਾ ਰੰਗ ਸਭ ਤੋਂ ਨੇੜਲੇ ਇਜਾਜ਼ਤ ਵਾਲੇ ਕਦਮ ਤੱਕ ਗੋਲ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।',
  'ਬਿੱਟ ਡੂੰਘਾਈ ਉਸ ਪੌੜੀ ਦਾ ਆਕਾਰ ਹੈ।',
  'ਵੱਧ ਬਿੱਟ, ਬਾਰੀਕ ਕਦਮ।',
  'ਘੱਟ ਬਿੱਟ, ਮੋਟੇ ਕਦਮ।'],
 ['ਅਤੇ ਤੁਸੀਂ ਇਸ ਨੂੰ ਦੇਖ ਸਕਦੇ ਹੋ।',
  "ਹਰ ਚੈਨਲ ਲਈ ਅੱਠ ਬਿੱਟਾਂ \'ਤੇ, ਅਸਮਾਨ ਦੇ ਗਰੇਡੀਐਂਟ ਵਿੱਚ ਦੋ ਸੌ ਛਪੰਜਾ ਕਦਮ ਹੁੰਦੇ ਹਨ ਅਤੇ ਇਹ ਸੁਚਾਰੂ ਦਿਖਦਾ ਹੈ।",
  "ਸੱਤ ਬਿੱਟਾਂ \'ਤੇ ਆਓ, ਫਿਰ ਛੇ, ਫਿਰ ਪੰਜ, ਫਿਰ ਚਾਰ — ਸਿਰਫ਼ ਸੋਲਾਂ ਕਦਮ — ਅਤੇ ਸੁਚਾਰੂ ਅਸਮਾਨ ਹੌਲੀ ਹੌਲੀ ਦਿਖਾਈ ਦੇਣ ਵਾਲੀਆਂ ਪੱਟੀਆਂ ਵਿੱਚ ਟੁੱਟ ਜਾਂਦਾ ਹੈ।",
  "ਇਹੀ ਬੈਂਡਿੰਗ, ਜਾਂ ਪੋਸਟਰਾਈਜ਼ੇਸ਼ਨ ਹੈ।",
  'ਇਸ ਲਈ ਯਾਦ ਰੱਖੋ: ਇੱਕ ਰੰਗ ਮਾਡਲ ਰੰਗ ਨੂੰ ਨੰਬਰਾਂ ਵਜੋਂ ਲਿਖਦਾ ਹੈ।',
  'ਬਿੱਟ ਡੂੰਘਾਈ ਉਨ੍ਹਾਂ ਨੰਬਰਾਂ ਨੂੰ ਕੁਆਂਟਾਈਜ਼ ਕਰਦੀ ਹੈ।',
  'ਅਤੇ ਉਹੀ ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਤੈਅ ਕਰਦੀ ਹੈ ਕਿ ਤੁਹਾਡੇ ਰੰਗ ਕਿੰਨੇ ਸੁਚਾਰੂ ਹੋ ਸਕਦੇ ਹਨ।'],
]

LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt-br": PT_BR, "pt-pt": PT_PT, "zh": ZH, "pa": PA}
LANG_NAMES = {"fr": "Français", "es": "Español", "it": "Italiano", "pt-br": "Português (Brasil)", "pt-pt": "Português (Portugal)", "zh": "中文（简体）", "pa": "ਪੰਜਾਬੀ"}

def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def weight(s):
    return len(s.split()) if " " in s else len(s)


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def beat_chunks(beat, lang):
    """Cues for one beat: every sentence chunked by caption_sys.cue_chunks.
    English uses the PIL line measure too, so its cues are identical
    to the burned portrait .ass cues."""
    measure = (lambda t: len(caption_sys.cap_lines(t))) if lang == "en" else None
    return [c for s in beat for c in caption_sys.cue_chunks(s, lang, measure)]


def write_srt(lang, beats, ds):
    lines, n, offset = [], 0, 0.0
    for beat, d in zip(beats, ds):
        chunks = beat_chunks(beat, lang)
        total = sum(weight(c) for c in chunks)
        t = offset
        for s in chunks:
            sd = d * weight(s) / total
            n += 1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t + sd)}\n{s}\n")
            t += sd
        offset += d
    path = os.path.join(SUBS, f"{PREFIX}.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path, n


def seg_durs():
    return [dur(os.path.join(HERE, "audio-umbrella", f"ch{b}.mp3")) / ATEMPO
            for b in range(1, NB + 1)]


def write_script_md(lang, beats):
    out = [f"# Episode 2 — What is a Color Model? — script ({LANG_NAMES[lang]})\n",
           "Machine draft — native review recommended before publishing.\n",
           "Sentence-aligned 1:1 with script.md (English). Core technical terms",
           "follow files/i18n/glossary.md.\n"]
    for i, beat in enumerate(beats):
        out.append(f"## Chapter {i + 1} — {TITLES[i]}")
        out.append('"' + " ".join(beat) + '"\n')
    path = os.path.join(HERE, f"script.{lang}.md")
    with open(path, "w", encoding="utf-8") as f: f.write("\n".join(out))
    return path


def main():
    ds = seg_durs()
    print("segment durations:", [round(d, 2) for d in ds], "total", round(sum(ds), 2))
    counts = {}
    for lang, beats in LANGS.items():
        assert len(beats) == NB, lang
        for b, (tb, eb) in enumerate(zip(beats, EN)):
            assert len(tb) == len(eb), f"{lang} chapter {b + 1}: {len(tb)} != {len(eb)}"
        p, n = write_srt(lang, beats, ds); counts[lang] = n
        print("srt", p, n, "cues")
        if lang != "en": print("script", write_script_md(lang, beats))
    print("cue counts per language (differ by design):", counts)

if __name__ == "__main__":
    main()
