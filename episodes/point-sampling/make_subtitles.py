"""Subtitles for the What is Point Sampling? episode — What is Point Sampling?

Created Dec 21, 2026, with the episode (Ep94 of the 108-episode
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

Outputs: subtitles/point-sampling.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/point-sampling.en.studio.srt (English, pre-shifted by the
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




FR = [["Chaque texture finit au même endroit : un shader demande, pour un pixel de l'écran, quelle couleur la texture a-t-elle juste ici ?", "Une texture est une grille d'échantillons stockés — des texels — chacun d'une seule couleur.", "Un pixel sur une surface 3D atterrit là où la perspective le place : entre les texels, couvrant un morceau qui n'est presque jamais un carré d'un texel.", 'Alors chaque consultation doit répondre à une question : quels texels représentent ce pixel, et dans quelle proportion ?', 'La question se présente sous deux formes.', "C'est le grossissement, et le problème est le manque de données : un texel doit peindre toute une région.", "C'est la réduction, et le problème est l'excès : des dizaines de texels doivent devenir une seule couleur.", "Même à taille égale, les grilles n'ont pas à coïncider : déplacez la surface d'un demi-texel, ou tournez-la, et un pixel couvre des parties de jusqu'à quatre texels.", "La première réponse est la plus simple qu'on puisse imaginer."], ["L'échantillonnage ponctuel ne demande rien.", "Trouvez le texel dont le centre est le plus proche du point d'atterrissage, prenez sa couleur, et arrêtez.", "L'autre nom de la méthode la trahit : le plus proche voisin.", "Le résultat est une image faite de cellules plates : partout à l'intérieur du territoire d'un texel, la couleur est celle de ce texel, sans mélange — et au bord, elle saute, d'un coup, à celle du texel suivant.", 'Les mathématiciens appellent cette forme constante par morceaux, et le territoire de chaque texel est exactement sa cellule dans un diagramme de Voronoï : chaque point de la cellule est plus proche de son texel que de tout autre.', "C'est la réponse que chaque API graphique garde au menu sous le nom de plus proche — un filtre qu'on choisit exprès, pas une solution de repli qu'on subit.", "Et de près comme de loin, pour des raisons opposées, c'est une réponse visiblement fausse."], ["Grossissez une texture avec l'échantillonnage ponctuel et chaque texel devient un rectangle de couleur plate.", 'Les bords deviennent des escaliers.', "Le détail peint dans la texture disparaît dans les blocs, parce qu'aucune couleur intermédiaire n'est jamais calculée.", "Et pourtant, c'est parfois exactement ce qu'il faut.", "Le pixel art est dessiné texel par texel ; étalez-le et vous avez détruit l'œuvre, alors les jeux au style rétro échantillonnent au plus proche et gardent chaque pixel dur et honnête.", "Les graphiques, les cartes et les interfaces s'y appuient aussi : une bordure dessinée large d'un texel reste large d'un texel, exactement où elle a été dessinée.", 'Les données ont le même besoin.', "Une texture qui stocke des étiquettes — ce texel est l'objet sept, celui-là est l'objet neuf — ne peut pas être moyennée : sept et neuf ne se moyennent pas en un objet huit.", "C'est la seule qui n'invente jamais."], ["La réduction est là où l'échantillonnage ponctuel s'effondre.", "Un sol lointain, une clôture, une page de texte : un pixel de l'écran peut couvrir dix texels, une centaine — et la couleur honnête est une moyenne de tout ce qu'il couvre.", "L'échantillonnage ponctuel en choisit un, celui dont le centre tombe le plus près, et pendant que la caméra dérive, le gagnant change de pixel en pixel et d'image en image.", 'Le détail fin rampe.', "Les motifs réguliers souffrent le plus : un damier, un tissu rayé, s'effondre en ondes fausses qui n'appartiennent à aucune texture — seulement à l'échantillonnage.", "L'image n'est pas floue ; elle ment, différemment à chaque image.", 'Alors la réponse la plus simple échoue aux deux extrémités — des blocs de près, un scintillement de loin.', "L'épisode suivant répare d'abord l'extrémité proche : il adoucit la consultation elle-même."]]

ES = [['Cada textura termina en el mismo lugar: un shader pregunta, para un píxel de la pantalla, qué color tiene la textura justo aquí.', 'Una textura es una cuadrícula de muestras almacenadas —texels—, cada una de un solo color.', 'Un píxel sobre una superficie 3D aterriza donde la perspectiva lo pone: entre texels, cubriendo un trozo que casi nunca es un cuadrado de un texel.', 'Así que cada consulta tiene que responder una pregunta: ¿qué texels representan a este píxel, y en qué proporción?', 'La pregunta viene en dos formas.', 'Eso es magnificación, y el problema es que hay muy pocos datos: un texel debe pintar toda una región.', 'Eso es minificación, y el problema es el exceso: decenas de texels deben convertirse en un solo color.', 'Incluso con el tamaño igualado, las cuadrículas no tienen por qué coincidir: desplaza la superficie medio texel, o gírala, y un píxel cubre partes de hasta cuatro texels.', 'La primera respuesta es la más simple imaginable.'], ['El muestreo puntual no pregunta nada.', 'Encuentra el texel cuyo centro está más cerca del punto de aterrizaje, toma su color, y detente.', 'El otro nombre del método lo delata: vecino más cercano.', 'El resultado es una imagen construida con celdas planas: en todo el interior del territorio de un texel, el color es el de ese texel, sin mezclar — y en el borde salta, de golpe, al del texel siguiente.', 'Los matemáticos llaman a esa forma constante a trozos, y el territorio de cada texel es exactamente su celda en un diagrama de Voronoi: cada punto de la celda está más cerca de su texel que de cualquier otro.', 'Es la respuesta que cada API de gráficos mantiene en el menú con el nombre de más cercano — un filtro que eliges a propósito, no un recurso que sufres.', 'Y de cerca y de lejos, por razones opuestas, es una respuesta visiblemente equivocada.'], ['Magnifica una textura con muestreo puntual y cada texel se convierte en un rectángulo de color plano.', 'Los bordes se escalonan.', 'El detalle pintado dentro de la textura se desvanece en bloques, porque nunca se calcula ningún color intermedio.', 'Y aun así, a veces es exactamente lo correcto.', 'El pixel art se dibuja texel a texel; emborronarlo es destruir la obra, así que los juegos de estilo retro muestrean con el más cercano y mantienen cada píxel duro y honesto.', 'Los gráficos, los mapas y las interfaces también se apoyan en él: un borde dibujado de un texel de ancho sigue de un texel de ancho, exactamente donde se dibujó.', 'Los datos tienen la misma necesidad.', 'Una textura que almacena etiquetas —este texel es el objeto siete, ese es el objeto nueve— no se puede promediar: siete y nueve no se promedian en un objeto ocho.', 'Es la única que nunca inventa.'], ['La minificación es donde el muestreo puntual se desmorona.', 'Un suelo lejano, una valla, una página de texto: un píxel de la pantalla puede cubrir diez texels, cien — y el color honesto es algún promedio de todo lo que cubre.', 'El muestreo puntual elige uno, aquel cuyo centro caiga más cerca, y mientras la cámara deriva, el ganador cambia de píxel en píxel y de fotograma en fotograma.', 'El detalle fino se arrastra.', 'Los patrones regulares son los que peor lo pasan: un tablero de ajedrez, una tela de rayas, se desploma en ondas falsas que no pertenecen a ninguna textura — solo al muestreo.', 'La imagen no está borrosa; está mintiendo, de forma distinta en cada fotograma.', 'Así que la respuesta más simple falla en los dos extremos — bloques de cerca, centelleo de lejos.', 'El próximo episodio arregla primero el extremo cercano: suaviza la propia consulta.']]

IT = [['Ogni texture finisce nello stesso posto: uno shader chiede, per un pixel dello schermo, che colore ha la texture proprio qui.', 'Una texture è una griglia di campioni memorizzati — texel — ciascuno di un unico colore.', 'Un pixel su una superficie 3D atterra dove la prospettiva lo mette: tra i texel, coprendo un pezzo che non è quasi mai un quadrato di un texel.', 'Quindi ogni consultazione deve rispondere a una domanda: quali texel rappresentano questo pixel, e in quale proporzione?', 'La domanda si presenta in due forme.', "Questa è la magnificazione, e il problema sono i dati troppo pochi: un texel deve dipingere un'intera regione.", 'Questa è la minificazione, e il problema è il troppo: decine di texel devono diventare un solo colore.', 'Anche a dimensione corrispondente le griglie non devono per forza accordarsi: sposta la superficie di mezzo texel, o ruotala, e un pixel copre parti di fino a quattro texel.', 'La prima risposta è la più semplice immaginabile.'], ['Il campionamento puntuale non chiede nulla.', 'Trova il texel il cui centro è più vicino al punto di atterraggio, prendi il suo colore, e fermati.', "L'altro nome del metodo lo tradisce: vicino più prossimo.", "Il risultato è un'immagine costruita da celle piatte: ovunque dentro il territorio di un texel, il colore è quello di quel texel, non mescolato — e al bordo salta, tutto in una volta, a quello del texel successivo.", 'I matematici chiamano quella forma costante a tratti, e il territorio di ogni texel è esattamente la sua cella in un diagramma di Voronoi: ogni punto della cella è più vicino al suo texel che a qualsiasi altro.', 'È la risposta che ogni API grafica tiene nel menu con il nome di più vicino — un filtro che scegli di proposito, non un ripiego che subisci.', 'E da vicino e da lontano, per ragioni opposte, è una risposta visibilmente sbagliata.'], ['Ingrandisci una texture con il campionamento puntuale e ogni texel diventa un rettangolo di colore piatto.', 'I bordi si fanno a scalini.', 'Il dettaglio dipinto dentro la texture svanisce in blocchi, perché nessun colore intermedio viene mai calcolato.', 'Eppure a volte è esattamente la cosa giusta.', "La pixel art è disegnata texel per texel; spalmarla significa distruggere l'opera, così i giochi in stile retrò campionano con il più vicino e mantengono ogni pixel duro e onesto.", 'Anche grafici, mappe e interfacce ci si appoggiano: un bordo disegnato largo un texel resta largo un texel, esattamente dove è stato disegnato.', 'I dati hanno lo stesso bisogno.', "Una texture che memorizza etichette — questo texel è l'oggetto sette, quello è l'oggetto nove — non può essere mediata: sette e nove non si mediano in un oggetto otto.", "È l'unica che non inventa mai."], ['La minificazione è dove il campionamento puntuale crolla.', 'Un pavimento lontano, una recinzione, una pagina di testo: un pixel dello schermo può coprire dieci texel, cento — e il colore onesto è una media di tutto ciò che copre.', 'Il campionamento puntuale ne sceglie uno, quello il cui centro cade più vicino, e mentre la camera deriva, il vincitore cambia da pixel a pixel e da fotogramma a fotogramma.', 'Il dettaglio fine striscia.', 'I motivi regolari soffrono più di tutti: una scacchiera, un tessuto a righe, collassa in onde false che non appartengono a nessuna texture — solo al campionamento.', "L'immagine non è sfocata; sta mentendo, in modo diverso a ogni fotogramma.", 'Così la risposta più semplice fallisce a entrambe le estremità — blocchi da vicino, scintillio da lontano.', "L'episodio successivo sistema prima l'estremità vicina: ammorbidisce la consultazione stessa."]]

PT_BR = [['Toda textura termina no mesmo lugar: um shader pergunta, para um pixel da tela, que cor a textura tem bem aqui.', 'Uma textura é uma grade de amostras armazenadas — texels —, cada uma de uma única cor.', 'Um pixel sobre uma superfície 3D pousa onde a perspectiva o coloca: entre texels, cobrindo um pedaço que quase nunca é um quadrado de um texel.', 'Então toda consulta precisa responder a uma pergunta: quais texels representam este pixel, e em que proporção?', 'A pergunta vem em dois formatos.', 'Isso é magnificação, e o problema é dado de menos: um texel precisa pintar uma região inteira.', 'Isso é minificação, e o problema é excesso: dezenas de texels precisam virar uma única cor.', 'Mesmo no tamanho igual, as grades não precisam concordar: desloque a superfície meio texel, ou gire-a, e um pixel cobre partes de até quatro texels.', 'A primeira resposta é a mais simples imaginável.'], ['A amostragem pontual não pergunta nada.', 'Encontre o texel cujo centro está mais perto do ponto de pouso, pegue a cor dele, e pare.', 'O outro nome do método o entrega: vizinho mais próximo.', 'O resultado é uma imagem construída de células planas: em todo o interior do território de um texel, a cor é a daquele texel, sem mistura — e na borda ela salta, de uma vez, para a do texel seguinte.', 'Os matemáticos chamam essa forma de constante por partes, e o território de cada texel é exatamente a sua célula em um diagrama de Voronoi: cada ponto da célula está mais perto do seu texel do que de qualquer outro.', 'É a resposta que toda API de gráficos mantém no menu com o nome de mais próximo — um filtro que você escolhe de propósito, não um improviso que você sofre.', 'E de perto e de longe, por razões opostas, é uma resposta visivelmente errada.'], ['Magnifique uma textura com amostragem pontual e cada texel vira um retângulo de cor plana.', 'As bordas viram escadas.', 'O detalhe pintado dentro da textura some em blocos, porque nenhuma cor intermediária é jamais calculada.', 'E mesmo assim, às vezes é exatamente o certo.', 'A pixel art é desenhada texel por texel; borrar isso é destruir a obra, então jogos de estilo retrô amostram com o mais próximo e mantêm cada pixel duro e honesto.', 'Gráficos, mapas e interfaces também se apoiam nisso: uma borda desenhada com um texel de largura continua com um texel de largura, exatamente onde foi desenhada.', 'Os dados têm a mesma necessidade.', 'Uma textura que guarda rótulos — este texel é o objeto sete, aquele é o objeto nove — não pode ser mediada: sete e nove não se mediam em um objeto oito.', 'É a única que nunca inventa.'], ['A minificação é onde a amostragem pontual desmorona.', 'Um piso distante, uma cerca, uma página de texto: um pixel da tela pode cobrir dez texels, cem — e a cor honesta é alguma média de tudo o que ele cobre.', 'A amostragem pontual escolhe um, aquele cujo centro cair mais perto, e conforme a câmera deriva, o vencedor muda de pixel em pixel e de quadro em quadro.', 'O detalhe fino rasteja.', 'Os padrões regulares sofrem mais que todos: um tabuleiro de xadrez, um tecido listrado, desaba em ondas falsas que não pertencem a nenhuma textura — só à amostragem.', 'A imagem não está borrada; ela está mentindo, de forma diferente a cada quadro.', 'Então a resposta mais simples falha nas duas pontas — blocos de perto, cintilação de longe.', 'O próximo episódio conserta primeiro a ponta próxima: ele suaviza a própria consulta.']]

PT_PT = [['Toda a textura termina no mesmo lugar: um shader pergunta, para um pixel do ecrã, que cor tem a textura bem aqui.', 'Uma textura é uma grelha de amostras armazenadas — texels —, cada uma de uma única cor.', 'Um pixel sobre uma superfície 3D pousa onde a perspetiva o coloca: entre texels, cobrindo um pedaço que quase nunca é um quadrado de um texel.', 'Então cada consulta tem de responder a uma pergunta: quais os texels que representam este pixel, e em que proporção?', 'A pergunta apresenta-se em dois formatos.', 'Isso é magnificação, e o problema é dado a menos: um texel tem de pintar uma região inteira.', 'Isso é minificação, e o problema é o excesso: dezenas de texels têm de se tornar uma única cor.', 'Mesmo com o tamanho igual, as grelhas não têm de concordar: desloque a superfície meio texel, ou rode-a, e um pixel cobre partes de até quatro texels.', 'A primeira resposta é a mais simples imaginável.'], ['A amostragem pontual não pergunta nada.', 'Encontre o texel cujo centro está mais perto do ponto de pouso, fique com a cor dele, e pare.', 'O outro nome do método entrega-o: vizinho mais próximo.', 'O resultado é uma imagem construída de células planas: em todo o interior do território de um texel, a cor é a desse texel, sem mistura — e na borda salta, de uma vez, para a do texel seguinte.', 'Os matemáticos chamam a essa forma constante por troços, e o território de cada texel é exatamente a sua célula num diagrama de Voronoi: cada ponto da célula está mais perto do seu texel do que de qualquer outro.', 'É a resposta que cada API de gráficos mantém no menu com o nome de mais próximo — um filtro que se escolhe de propósito, não um recurso que se sofre.', 'E de perto e de longe, por razões opostas, é uma resposta visivelmente errada.'], ['Magnifique uma textura com amostragem pontual e cada texel torna-se um retângulo de cor plana.', 'As bordas tornam-se escadas.', 'O detalhe pintado dentro da textura desaparece em blocos, porque nenhuma cor intermédia é alguma vez calculada.', 'E, mesmo assim, às vezes é exatamente o certo.', 'A pixel art é desenhada texel a texel; esborratá-la é destruir a obra, por isso os jogos de estilo retro amostram com o mais próximo e mantêm cada pixel duro e honesto.', 'Gráficos, mapas e interfaces também se apoiam nisto: uma borda desenhada com um texel de largura continua com um texel de largura, exatamente onde foi desenhada.', 'Os dados têm a mesma necessidade.', 'Uma textura que guarda rótulos — este texel é o objeto sete, aquele é o objeto nove — não pode ser mediada: sete e nove não se mediam num objeto oito.', 'É a única que nunca inventa.'], ['A minificação é onde a amostragem pontual se desmorona.', 'Um piso distante, uma cerca, uma página de texto: um pixel do ecrã pode cobrir dez texels, cem — e a cor honesta é uma média de tudo o que cobre.', 'A amostragem pontual escolhe um, aquele cujo centro cair mais perto, e, à medida que a câmara deriva, o vencedor muda de pixel em pixel e de fotograma em fotograma.', 'O detalhe fino rasteja.', 'Os padrões regulares sofrem mais do que todos: um tabuleiro de xadrez, um tecido às riscas, desaba em ondas falsas que não pertencem a nenhuma textura — só à amostragem.', 'A imagem não está desfocada; está a mentir, de forma diferente em cada fotograma.', 'Então a resposta mais simples falha nas duas pontas — blocos de perto, cintilação de longe.', 'O episódio seguinte corrige primeiro a ponta próxima: suaviza a própria consulta.']]

ZH = [['每一种纹理最终都会来到同一个地方：一个着色器为一个屏幕像素发问，纹理在这里是什么颜色？', '纹理是一张由存储样本组成的网格——纹素——每一个都只有一种颜色。', '三维表面上的一个像素会落在透视把它放到的任何地方：在纹素之间，覆盖一块几乎从来不是一个纹素正方形的区域。', '所以每一次查询都必须回答一个问题：哪些纹素代表这个像素，各占多少比例？', '这个问题有两种形态。', '这就是放大，问题在于数据太少：一个纹素必须涂满整个区域。', '这就是缩小，问题在于数据太多：几十个纹素必须变成一种颜色。', '即使尺寸相等，两张网格也不必对齐：把表面移动半个纹素，或者转一下，一个像素就会覆盖多达四个纹素的局部。', '第一个回答是能想象到的最简单的回答。'], ['点采样什么都不问。', '找到中心离落点最近的纹素，取它的颜色，然后停下。', '这个方法的另一个名字暴露了它：最近邻。', '结果是一幅由扁平单元构成的图画：在一个纹素领地的内部任何地方，颜色都是那个纹素的颜色，不掺杂——而在边缘，它会一下子跳到下一个纹素的颜色。', '数学家把这种形态称为分段常数，而每个纹素的领地恰好是它在沃罗诺伊图中的单元：单元中的每个点离它的纹素都比离任何其他纹素更近。', '它是每一个图形 API 都以"最近"之名保留在菜单上的回答——一个你有意选择的过滤器，而不是你被迫忍受的权宜之计。', '而无论近看还是远看，出于相反的原因，它都是一个明显错误的回答。'], ['用点采样放大纹理，每个纹素都会变成一个扁平颜色的矩形。', '边缘变成阶梯。', '纹理内部绘制的细节消失在块中，因为从来不计算任何中间颜色。', '然而这有时恰恰是正确的。', '像素艺术是一个纹素一个纹素地画出来的；把它涂抹开就毁掉了作品，所以复古风格的游戏用最近邻采样，让每个像素保持坚硬而诚实。', '图表、地图和界面也依赖它：一条画成一个纹素宽的边框就保持一个纹素宽，恰好在它被画下的地方。', '数据有着同样的需要。', '一张存储标签的纹理——这个纹素是对象七，那个是对象九——不能被平均：七和九平均不出一个对象八。', '它是唯一从不凭空捏造的回答。'], ['缩小是点采样土崩瓦解的地方。', '远处的地板、栅栏、一页文字：一个屏幕像素可以覆盖十个纹素、一百个——而诚实的颜色是它所覆盖一切的某种平均。', '点采样挑选一个，哪个纹素的中心落得最近就选哪个，而随着相机漂移，胜出者在像素之间、帧与帧之间不断更换。', '精细的细节爬行。', '规则的图案受害最深：棋盘格、条纹织物，会坍缩成虚假波纹，那些波纹不属于任何纹理——只属于采样。', '画面不是模糊了；它在说谎，而且每一帧谎话都不同。', '所以最简单的回答在两端都失败了——近处是块，远处是闪烁。', '下一集先修复近的一端：它让查询本身变得平滑。']]

PA = [['ਹਰ ਟੈਕਸਚਰ ਅੰਤ ਵਿੱਚ ਉਸੇ ਥਾਂ ਪਹੁੰਚਦੀ ਹੈ: ਇੱਕ ਸ਼ੇਡਰ ਇੱਕ ਸਕ੍ਰੀਨ ਪਿਕਸਲ ਲਈ ਪੁੱਛਦਾ ਹੈ, ਟੈਕਸਚਰ ਦਾ ਇੱਥੇ ਕੀ ਰੰਗ ਹੈ?', 'ਟੈਕਸਚਰ ਸਟੋਰ ਕੀਤੇ ਨਮੂਨਿਆਂ ਦਾ ਇੱਕ ਜਾਲ ਹੈ — ਟੈਕਸਲ — ਹਰ ਇੱਕ ਇੱਕੋ ਰੰਗ ਦਾ।', "ਤਿੰਨ-ਅਯਾਮੀ ਸਤਹ 'ਤੇ ਇੱਕ ਪਿਕਸਲ ਉੱਥੇ ਉਤਰਦਾ ਹੈ ਜਿੱਥੇ ਪਰਸਪੈਕਟਿਵ ਇਸ ਨੂੰ ਰੱਖਦਾ ਹੈ: ਟੈਕਸਲਾਂ ਦੇ ਵਿਚਕਾਰ, ਇੱਕ ਟੁਕੜੇ ਨੂੰ ਢੱਕਦਾ ਹੋਇਆ ਜੋ ਲਗਭਗ ਕਦੇ ਇੱਕ ਟੈਕਸਲ ਦਾ ਵਰਗ ਨਹੀਂ ਹੁੰਦਾ।", 'ਇਸ ਲਈ ਹਰ ਖੋਜ ਨੂੰ ਇੱਕ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦੇਣਾ ਪੈਂਦਾ ਹੈ: ਕਿਹੜੇ ਟੈਕਸਲ ਇਸ ਪਿਕਸਲ ਦੀ ਥਾਂ ਖੜ੍ਹਦੇ ਹਨ, ਅਤੇ ਕਿਸ ਅਨੁਪਾਤ ਵਿੱਚ?', 'ਸਵਾਲ ਦੋ ਆਕਾਰਾਂ ਵਿੱਚ ਆਉਂਦਾ ਹੈ।', 'ਇਹ ਵੱਡਾ ਕਰਨਾ ਹੈ, ਅਤੇ ਸਮੱਸਿਆ ਬਹੁਤ ਘੱਟ ਡੇਟਾ ਹੈ: ਇੱਕ ਟੈਕਸਲ ਨੂੰ ਪੂਰਾ ਖੇਤਰ ਰੰਗਣਾ ਪੈਂਦਾ ਹੈ।', 'ਇਹ ਛੋਟਾ ਕਰਨਾ ਹੈ, ਅਤੇ ਸਮੱਸਿਆ ਬਹੁਤ ਜ਼ਿਆਦਾ ਹੈ: ਦਰਜਨਾਂ ਟੈਕਸਲਾਂ ਨੂੰ ਇੱਕ ਰੰਗ ਬਣਨਾ ਪੈਂਦਾ ਹੈ।', "ਬਰਾਬਰ ਆਕਾਰ 'ਤੇ ਵੀ ਜਾਲਾਂ ਦਾ ਸਹਿਮਤ ਹੋਣਾ ਜ਼ਰੂਰੀ ਨਹੀਂ: ਸਤਹ ਨੂੰ ਅੱਧਾ ਟੈਕਸਲ ਹਿਲਾਓ, ਜਾਂ ਇਸ ਨੂੰ ਘੁਮਾਓ, ਅਤੇ ਇੱਕ ਪਿਕਸਲ ਚਾਰ ਟੈਕਸਲਾਂ ਤੱਕ ਦੇ ਹਿੱਸਿਆਂ ਨੂੰ ਢੱਕ ਲੈਂਦਾ ਹੈ।", 'ਪਹਿਲਾ ਜਵਾਬ ਸਭ ਤੋਂ ਸਰਲ ਹੈ ਜਿਸ ਦੀ ਕਲਪਨਾ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ।'], ['ਪੁਆਇੰਟ ਸੈਂਪਲਿੰਗ ਕੁਝ ਨਹੀਂ ਪੁੱਛਦੀ।', 'ਉਹ ਟੈਕਸਲ ਲੱਭੋ ਜਿਸ ਦਾ ਕੇਂਦਰ ਉਤਰਨ ਵਾਲੇ ਬਿੰਦੂ ਦੇ ਸਭ ਤੋਂ ਨੇੜੇ ਹੈ, ਇਸ ਦਾ ਰੰਗ ਲਓ, ਅਤੇ ਰੁਕ ਜਾਓ।', 'ਇਸ ਵਿਧੀ ਦਾ ਦੂਜਾ ਨਾਂ ਇਸ ਨੂੰ ਉਜਾਗਰ ਕਰ ਦਿੰਦਾ ਹੈ: ਸਭ ਤੋਂ ਨੇੜਲਾ ਗੁਆਂਢੀ।', "ਨਤੀਜਾ ਸਮਤਲ ਸੈੱਲਾਂ ਨਾਲ ਬਣੀ ਤਸਵੀਰ ਹੈ: ਇੱਕ ਟੈਕਸਲ ਦੇ ਇਲਾਕੇ ਦੇ ਅੰਦਰ ਹਰ ਥਾਂ, ਰੰਗ ਉਸ ਟੈਕਸਲ ਦਾ ਰੰਗ ਹੈ, ਬਿਨਾਂ ਮਿਲਾਏ — ਅਤੇ ਕਿਨਾਰੇ 'ਤੇ ਇਹ ਇੱਕੋ ਵਾਰ ਅਗਲੇ ਟੈਕਸਲ ਦੇ ਰੰਗ 'ਤੇ ਛਾਲ ਮਾਰਦਾ ਹੈ।", 'ਗਣਿਤ-ਸ਼ਾਸਤਰੀ ਇਸ ਆਕਾਰ ਨੂੰ ਟੁਕੜੇ-ਟੁਕੜੇ ਸਥਿਰ ਕਹਿੰਦੇ ਹਨ, ਅਤੇ ਹਰ ਟੈਕਸਲ ਦਾ ਇਲਾਕਾ ਵੋਰੋਨੋਈ ਚਿੱਤਰ ਵਿੱਚ ਇਸ ਦਾ ਸੈੱਲ ਹੀ ਹੈ: ਸੈੱਲ ਦਾ ਹਰ ਬਿੰਦੂ ਕਿਸੇ ਹੋਰ ਟੈਕਸਲ ਨਾਲੋਂ ਆਪਣੇ ਟੈਕਸਲ ਦੇ ਨੇੜੇ ਹੈ।', 'ਇਹ ਉਹ ਜਵਾਬ ਹੈ ਜੋ ਹਰ ਗ੍ਰਾਫਿਕਸ API ਮੀਨੂ ਵਿੱਚ ਨੇੜਲੇ ਨਾਂ ਹੇਠ ਰੱਖਦਾ ਹੈ — ਇੱਕ ਫਿਲਟਰ ਜੋ ਤੁਸੀਂ ਮਕਸਦ ਨਾਲ ਚੁਣਦੇ ਹੋ, ਕੋਈ ਬਦਲ ਨਹੀਂ ਜੋ ਤੁਸੀਂ ਝੱਲਦੇ ਹੋ।', 'ਅਤੇ ਨੇੜੇ ਅਤੇ ਦੂਰ, ਉਲਟ ਕਾਰਨਾਂ ਕਰਕੇ, ਇਹ ਦਿਖਾਈ ਦੇਣ ਵਾਲੀ ਤਰ੍ਹਾਂ ਗਲਤ ਹੈ।'], ['ਪੁਆਇੰਟ ਸੈਂਪਲਿੰਗ ਨਾਲ ਟੈਕਸਚਰ ਨੂੰ ਵੱਡਾ ਕਰੋ ਅਤੇ ਹਰ ਟੈਕਸਲ ਸਮਤਲ ਰੰਗ ਦਾ ਇੱਕ ਆਇਤ ਬਣ ਜਾਂਦਾ ਹੈ।', 'ਕਿਨਾਰੇ ਪੌੜੀਆਂ ਬਣ ਜਾਂਦੇ ਹਨ।', 'ਟੈਕਸਚਰ ਦੇ ਅੰਦਰ ਬਣਾਇਆ ਵੇਰਵਾ ਬਲਾਕਾਂ ਵਿੱਚ ਗਾਇਬ ਹੋ ਜਾਂਦਾ ਹੈ, ਕਿਉਂਕਿ ਕੋਈ ਵਿਚਕਾਰਲਾ ਰੰਗ ਕਦੇ ਗਿਣਿਆ ਹੀ ਨਹੀਂ ਜਾਂਦਾ।', 'ਅਤੇ ਫਿਰ ਵੀ ਇਹ ਕਦੇ-ਕਦੇ ਠੀਕ ਸਹੀ ਹੁੰਦਾ ਹੈ।', 'ਪਿਕਸਲ ਆਰਟ ਟੈਕਸਲ ਦਰ ਟੈਕਸਲ ਬਣਾਈ ਜਾਂਦੀ ਹੈ; ਇਸ ਨੂੰ ਫੈਲਾਓ ਅਤੇ ਤੁਸੀਂ ਕਲਾਕ੍ਰਿਤੀ ਨੂੰ ਤਬਾਹ ਕਰ ਦਿੱਤਾ ਹੈ, ਇਸ ਲਈ ਰੈਟਰੋ-ਸ਼ੈਲੀ ਦੀਆਂ ਖੇਡਾਂ ਨੇੜਲੇ ਨਾਲ ਸੈਂਪਲ ਕਰਦੀਆਂ ਹਨ ਅਤੇ ਹਰ ਪਿਕਸਲ ਨੂੰ ਸਖਤ ਅਤੇ ਇਮਾਨਦਾਰ ਰੱਖਦੀਆਂ ਹਨ।', "ਚਾਰਟ, ਨਕਸ਼ੇ ਅਤੇ ਇੰਟਰਫੇਸ ਵੀ ਇਸ 'ਤੇ ਨਿਰਭਰ ਕਰਦੇ ਹਨ: ਇੱਕ ਟੈਕਸਲ ਚੌੜੀ ਬਣਾਈ ਸਰਹੱਦ ਇੱਕ ਟੈਕਸਲ ਚੌੜੀ ਹੀ ਰਹਿੰਦੀ ਹੈ, ਠੀਕ ਉੱਥੇ ਜਿੱਥੇ ਇਹ ਬਣਾਈ ਗਈ ਸੀ।", 'ਡੇਟਾ ਦੀ ਵੀ ਉਹੀ ਲੋੜ ਹੈ।', 'ਲੇਬਲ ਸਟੋਰ ਕਰਨ ਵਾਲੀ ਟੈਕਸਚਰ — ਇਹ ਟੈਕਸਲ ਵਸਤੂ ਸੱਤ ਹੈ, ਉਹ ਵਸਤੂ ਨੌਂ ਹੈ — ਔਸਤ ਨਹੀਂ ਕੀਤੀ ਜਾ ਸਕਦੀ: ਸੱਤ ਅਤੇ ਨੌਂ ਔਸਤ ਹੋ ਕੇ ਕੋਈ ਵਸਤੂ ਅੱਠ ਨਹੀਂ ਬਣਦੇ।', 'ਇਹ ਇੱਕੋ ਇੱਕ ਹੈ ਜੋ ਕਦੇ ਕਾਢ ਨਹੀਂ ਕੱਢਦਾ।'], ['ਛੋਟਾ ਕਰਨਾ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਪੁਆਇੰਟ ਸੈਂਪਲਿੰਗ ਢਹਿ ਪੈਂਦੀ ਹੈ।', 'ਦੂਰ ਦਾ ਫਰਸ਼, ਵਾੜ, ਲਿਖਤ ਦਾ ਪੰਨਾ: ਇੱਕ ਸਕ੍ਰੀਨ ਪਿਕਸਲ ਦਸ ਟੈਕਸਲ, ਸੌ ਨੂੰ ਢੱਕ ਸਕਦਾ ਹੈ — ਅਤੇ ਇਮਾਨਦਾਰ ਰੰਗ ਇਸ ਸਭ ਕਾਸੇ ਦਾ ਕੋਈ ਔਸਤ ਹੈ ਜੋ ਇਹ ਢੱਕਦਾ ਹੈ।', 'ਪੁਆਇੰਟ ਸੈਂਪਲਿੰਗ ਇੱਕ ਚੁਣਦੀ ਹੈ, ਜਿਸ ਟੈਕਸਲ ਦਾ ਕੇਂਦਰ ਸਭ ਤੋਂ ਨੇੜੇ ਪੈਂਦਾ ਹੈ, ਅਤੇ ਜਿਵੇਂ ਕੈਮਰਾ ਖਿਸਕਦਾ ਹੈ ਜੇਤੂ ਪਿਕਸਲ ਤੋਂ ਪਿਕਸਲ ਅਤੇ ਫਰੇਮ ਤੋਂ ਫਰੇਮ ਬਦਲਦਾ ਹੈ।', 'ਬਾਰੀਕ ਵੇਰਵਾ ਰੇਂਗਦਾ ਹੈ।', 'ਨਿਯਮਤ ਨਮੂਨੇ ਸਭ ਤੋਂ ਵੱਧ ਝੱਲਦੇ ਹਨ: ਸ਼ਤਰੰਜ-ਬੋਰਡ, ਧਾਰੀਦਾਰ ਕੱਪੜਾ, ਝੂਠੀਆਂ ਲਹਿਰਾਂ ਵਿੱਚ ਢਹਿ ਜਾਂਦਾ ਹੈ ਜੋ ਕਿਸੇ ਟੈਕਸਚਰ ਦੀਆਂ ਨਹੀਂ — ਸਿਰਫ ਸੈਂਪਲਿੰਗ ਦੀਆਂ ਹਨ।', 'ਤਸਵੀਰ ਧੁੰਦਲੀ ਨਹੀਂ ਹੈ; ਇਹ ਝੂਠ ਬੋਲ ਰਹੀ ਹੈ, ਹਰ ਫਰੇਮ ਵੱਖਰੇ ਤਰੀਕੇ ਨਾਲ।', "ਇਸ ਲਈ ਸਭ ਤੋਂ ਸਰਲ ਜਵਾਬ ਦੋਵਾਂ ਸਿਰਿਆਂ 'ਤੇ ਅਸਫਲ ਹੁੰਦਾ ਹੈ — ਨੇੜੇ ਬਲਾਕ, ਦੂਰ ਚਮਕ।", 'ਅਗਲਾ ਐਪੀਸੋਡ ਪਹਿਲਾਂ ਨੇੜਲੇ ਸਿਰੇ ਨੂੰ ਠੀਕ ਕਰਦਾ ਹੈ: ਇਹ ਖੋਜ ਨੂੰ ਖੁਦ ਮੁਲਾਇਮ ਕਰਦਾ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"point-sampling.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "point-sampling.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Question Every Lookup Answers', 2: 'One Texel, No Questions Asked', 3: 'Up Close: Honest Blocks', 4: 'Far Away: The Shimmer'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Point Sampling? ({NAMES[lang]})",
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
