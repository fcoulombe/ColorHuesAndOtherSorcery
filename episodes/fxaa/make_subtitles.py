"""Subtitles for the What is FXAA episode — What is FXAA?

Created Dec 21, 2026, with the episode (Ep102 of the
108-episode order). Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian,
Brazilian Portuguese, European Portuguese, Chinese and
Punjabi (one label per language, Portuguese split as the sole
exception — the series pattern). Translations are machine
drafts (see the script.<lang>.md headers).

Timing model (identical to the neighbours): segment durations
are computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them.
Sentence windows come from panels.sentence_windows (ASR word
onsets). English chunks are timed by the measured onset of the
first word of each chunk (panels.chunk_bounds), so the English
SRT cues are identical to the burned portrait .ass cues; other
languages split each sentence window by word share (character
share for Chinese).

Outputs: subtitles/fxaa.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/fxaa.en.studio.srt (English, pre-shifted by the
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




FR = [["Chaque méthode jusqu'ici est intervenue pendant que l'image était dessinée.", "L'anti-crénelage approximatif rapide — FXAA — attend qu'elle soit terminée.", "C'est une technique d'espace écran : une seule passe de shader sur l'image achevée, écrite par Timothy Lottes chez Nvidia et publiée pour que quiconque puisse l'utiliser.", 'Il ne voit jamais un triangle, une texture, ni un tampon de profondeur.', "Il voit une grille de pixels colorés, et il traite l'anti-crénelage comme un problème de lecture : quelque part dans cette grille se trouvent des bords dentelés, laissés là par un moteur de rendu déjà rentré chez lui.", 'Trouvez-les, et adoucissez-les.', "Parce qu'il ne demande rien au moteur de rendu, il fonctionne sur tout — n'importe quel moteur, n'importe quel matériel — pour environ le coût d'un filtre d'image.", "Il est arrivé comme un shader qu'un développeur pouvait glisser dans un moteur terminé, publié ouvertement par Lottes, alors rien ne l'a empêché de se répandre."], ['Comment trouve-t-on un bord dans une image terminée ?', 'Par la luminosité.', "FXAA travaille à partir de la luminance de l'image — la luminosité de chaque pixel, transportée dans l'image ou estimée depuis son canal vert.", 'Il chasse le fxaae élevé : un pixel dont la luminosité saute contre ses voisins est probablement sur un bord, et les pixels à faible fxaae sont laissés strictement tranquilles.', "Pour chaque pixel suspect, il demande dans quel sens le bord court — horizontal, ou vertical — parce que l'adoucissement doit mélanger à travers le bord, jamais le long.", 'Ensuite il part en promenade.', "Il cherche le long du bord pour trouver où il se termine, afin qu'un long escalier diagonal soit mélangé comme un seul élément au lieu d'une rangée de devinettes séparées.", "Le facteur de mélange vient du fxaae local et de cette recherche — quelle part du voisin de l'autre côté du bord mélanger.", "La même logique de fxaae monte la garde pour l'artefact le plus solitaire : le pixel unique qui clignote bien plus fort que tout ce qui l'entoure, une étincelle sans bord attaché.", "Il n'y a rien à mélanger en travers, mais un pixel crie hors de proportion, et FXAA le ramène vers ses voisins.", "Son seul cadran est l'effort : cherchez plus loin et les mélanges deviennent plus justes pendant que la passe ralentit ; cherchez moins, et elle est presque gratuite."], ["Le gain est réel, et c'est exactement l'angle mort de MSAA.", "Un bord est un bord pour FXAA, quoi qu'il l'ait fait.", "Le bord coupé scintillant à l'intérieur d'une texture mélangée en alpha, la ligne dure qu'un shader a dessinée à l'intérieur d'un triangle, le miroitement d'un artefact spéculaire — aucun n'existe comme géométrie, mais tous existent comme fxaae dans l'image, alors tous sont adoucis.", "Donnez-lui une photographie, ou une cinématique pré-rendue, et elle les traitera aussi — elle ne peut pas faire la différence, parce que pour la grille terminée, il n'y en a aucune.", 'Mais la même cécité est le prix.', "Un bord à fort fxaae à l'intérieur d'une texture — les lignes de mortier dans un mur de briques, les lettres sur un panneau — ressemble exactement à un bord de géométrie pour un lecteur qui ne voit que la luminosité.", 'Alors FXAA les adoucit aussi.', "Les textures sortent un peu floues, le détail fin étalé, et l'image entière prend une douceur que les méthodes d'échantillonnage n'ont jamais imposée.", 'Il ne lisse pas la scène.', 'Il lisse tout ce qui ressemble à un escalier.'], ["Deux limites de plus, toutes deux conséquences d'arriver tard.", "Premièrement : ce qui n'est pas dans l'image ne peut pas être récupéré.", "La balustrade mince tombée entre les centres des pixels ne se cache pas dans l'image — elle est partie, et aucun post-traitement ne peut la ressusciter.", "Deuxièmement : la passe doit s'exécuter avant que l'affichage tête haute soit dessiné.", "Le texte, les réticules, les menus — pour FXAA ce sont juste d'autres bords à fort fxaae, et il adoucira votre interface en bouillie.", "Alors les moteurs dessinent l'interface utilisateur après, par-dessus l'image traitée.", "Et parce que chaque image est jugée seule, un bord peut être mélangé d'une façon dans cette image et d'une autre dans la suivante — un léger scintillement le long des bords quand les choses bougent.", 'La méthode suivante prend cette faiblesse comme point de départ.', "Et si la passe pouvait se souvenir de l'image précédente ?", "C'est TAA."]]
ES = [['Cada método hasta ahora ha intervenido mientras la imagen se estaba dibujando.', 'El antialiasing aproximado rápido — FXAA — espera hasta que está terminada.', 'Es una técnica de espacio de pantalla: una sola pasada de shader sobre el fotograma completado, escrita por Timothy Lottes en Nvidia y publicada para que cualquiera la use.', 'Nunca ve un triángulo, una textura ni un búfer de profundidad.', 'Ve una cuadrícula de píxeles de colores, y trata el antialiasing como un problema de lectura: en algún lugar de esta cuadrícula hay bordes dentados, dejados allí por un renderizador que ya se fue a casa.', 'Encuéntralos, y suavízalos.', 'Como no pide nada al renderizador, funciona en cualquier cosa — cualquier motor, cualquier hardware — por aproximadamente el costo de un filtro de imagen.', 'Llegó como un shader que un desarrollador podía soltar en un motor terminado, publicado abiertamente por Lottes, así que nada impidió que se extendiera.'], ['¿Cómo encuentras un borde en una imagen terminada?', 'Por el brillo.', 'FXAA trabaja desde la luminancia del fotograma — el brillo en cada píxel, llevado en la imagen o estimado desde su canal verde.', 'Caza el fxaae alto: un píxel cuyo brillo salta contra sus vecinos probablemente está sobre un borde, y los píxeles de bajo fxaae se dejan estrictamente en paz.', 'Para cada píxel sospechoso pregunta en qué dirección corre el borde — horizontal, o vertical — porque el suavizado debe mezclar a través del borde, nunca a lo largo de él.', 'Luego se va a caminar.', 'Busca a lo largo del borde para encontrar dónde termina, de modo que una larga escalera diagonal se mezcla como un solo elemento en lugar de una fila de conjeturas separadas.', 'El factor de mezcla viene del fxaae local y de esa búsqueda — cuánto del vecino al otro lado del borde hay que mezclar.', 'La misma lógica de fxaae vigila el artefacto más solitario: el píxel único que destella mucho más brillante que todo lo que lo rodea, una chispa sin borde adjunto.', 'No hay nada a través de lo que mezclar, pero un píxel está gritando fuera de proporción, y FXAA lo refrena hacia sus vecinos.', 'Su único dial es el esfuerzo: busca más lejos y las mezclas se vuelven más verdaderas mientras la pasada se vuelve más lenta; busca menos, y es casi gratis.'], ['La ganancia es real, y es exactamente el punto ciego de MSAA.', 'Un borde es un borde para FXAA, sea lo que sea que lo hizo.', 'El borde cortado titilante dentro de una textura mezclada con alfa, la línea dura que un shader dibujó dentro de un triángulo, el brillo de un artefacto especular — ninguno existe como geometría, pero todos existen como fxaae en el fotograma, así que todos se suavizan.', 'Aliméntala con una fotografía, o una cinemática prerenderizada, y también las tratará — no puede notar la diferencia, porque en lo que respecta a la cuadrícula terminada, no hay ninguna.', 'Pero la misma ceguera es el precio.', 'Un borde de alto fxaae dentro de una textura — las líneas de mortero en una pared de ladrillos, las letras en un letrero — se ve exactamente como un borde de geometría para un lector que solo ve brillo.', 'Así que FXAA los suaviza también.', 'Las texturas salen un poco borrosas, el detalle fino embarrado, y toda la imagen adquiere una suavidad que los métodos de muestreo nunca impusieron.', 'No está suavizando la escena.', 'Está suavizando cualquier cosa que se parezca a una escalera.'], ['Dos límites más, ambos consecuencias de llegar tarde.', 'Primero: lo que no está en el fotograma no puede recuperarse.', 'La barandilla delgada que cayó entre los centros de los píxeles no se está escondiendo en la imagen — se ha ido, y ningún posproceso puede resucitarla.', 'Segundo: la pasada debe ejecutarse antes de que se dibuje la pantalla de visualización frontal.', 'Texto, miras, menús — para FXAA son solo más bordes de alto fxaae, y suavizará tu interfaz hasta hacerla papilla.', 'Así que los motores dibujan la interfaz de usuario después, encima del fotograma tratado.', 'Y como cada fotograma se juzga por sí solo, un borde puede mezclarse de una manera en este fotograma y de otra en el siguiente — un leve parpadeo a lo largo de los bordes cuando las cosas se mueven.', 'El siguiente método toma esa debilidad como su punto de partida.', '¿Y si la pasada pudiera recordar el fotograma anterior?', 'Eso es TAA.']]
IT = [["Ogni metodo finora è intervenuto mentre l'immagine veniva disegnata.", "L'anti-aliasing approssimato veloce — FXAA — aspetta che sia finita.", 'È una tecnica in spazio schermo: una singola passata di shader sul fotogramma completato, scritta da Timothy Lottes in Nvidia e rilasciata perché chiunque la usi.', 'Non vede mai un triangolo, una texture o un buffer di profondità.', "Vede una griglia di pixel colorati, e tratta l'anti-aliasing come un problema di lettura: da qualche parte in questa griglia ci sono bordi frastagliati, lasciati lì da un renderer che è già andato a casa.", 'Trovali, e ammorbidiscili.', "Poiché non chiede nulla al renderer, funziona su qualsiasi cosa — qualsiasi motore, qualsiasi hardware — per circa il costo di un filtro d'immagine.", 'È arrivato come uno shader che uno sviluppatore poteva inserire in un motore finito, pubblicato apertamente da Lottes, così niente gli ha impedito di diffondersi.'], ["Come si trova un bordo in un'immagine finita?", 'Dalla luminosità.', "FXAA lavora dalla luminanza del fotogramma — la luminosità a ogni pixel, trasportata nell'immagine o stimata dal suo canale verde.", 'Caccia il fxaao alto: un pixel la cui luminosità salta contro i suoi vicini è probabilmente su un bordo, e i pixel a basso fxaao vengono lasciati rigorosamente in pace.', "Per ogni pixel sospetto chiede in che direzione corre il bordo — orizzontale, o verticale — perché l'ammorbidimento deve mescolare attraverso il bordo, mai lungo di esso.", 'Poi va a passeggio.', 'Cerca lungo il bordo per trovare dove finisce, così una lunga scala diagonale viene mescolata come un unico elemento invece di una fila di congetture separate.', "Il fattore di mescolanza viene dal fxaao locale e da quella ricerca — quanto del vicino dall'altra parte del bordo mescolare.", "La stessa logica di fxaao fa la guardia per l'artefatto più solitario: il singolo pixel che lampeggia molto più luminoso di tutto ciò che lo circonda, una scintilla senza bordo attaccato.", "Non c'è niente attraverso cui mescolare, ma un pixel urla fuori proporzione, e FXAA lo frena verso i suoi vicini.", 'Il suo unico quadrante è lo sforzo: cerca più lontano e le mescolanze diventano più vere mentre la passata diventa più lenta; cerca meno, ed è quasi gratuita.'], ['Il guadagno è reale, ed è esattamente il punto cieco di MSAA.', 'Un bordo è un bordo per FXAA, qualunque cosa lo abbia fatto.', 'Il bordo tagliato scintillante dentro una texture mescolata in alfa, la linea dura che uno shader ha disegnato dentro un triangolo, il luccichio di un artefatto speculare — nessuno esiste come geometria, ma tutti esistono come fxaao nel fotogramma, così tutti vengono ammorbiditi.', "Dagli una fotografia, o una scena prerenderizzata, e tratterà anche quelle — non può dire la differenza, perché per quanto riguarda la griglia finita, non ce n'è nessuna.", 'Ma la stessa cecità è il prezzo.', 'Un bordo ad alto fxaao dentro una texture — le linee di malta in un muro di mattoni, le lettere su un cartello — sembra esattamente un bordo di geometria a un lettore che vede solo luminosità.', 'Così FXAA ammorbidisce anche quelli.', "Le texture escono un po' sfocate, il dettaglio fine spalato, e l'intera immagine assume una morbidezza che i metodi di campionamento non hanno mai imposto.", 'Non sta lisciando la scena.', 'Sta lisciando qualsiasi cosa assomigli a una scala.'], ["Altri due limiti, entrambi conseguenze dell'arrivare tardi.", 'Primo: ciò che non è nel fotogramma non può essere recuperato.', "La ringhiera sottile caduta tra i centri dei pixel non si sta nascondendo nell'immagine — è andata, e nessun post-processo può resuscitarla.", 'Secondo: la passata deve essere eseguita prima che venga disegnato il display a testa alta.', 'Testo, mirini, menu — per FXAA sono solo altri bordi ad alto fxaao, e ammorbidirà la tua interfaccia in poltiglia.', "Così i motori disegnano l'interfaccia utente dopo, sopra il fotogramma trattato.", 'E poiché ogni fotogramma è giudicato da solo, un bordo può essere mescolato in un modo in questo fotogramma e in un altro nel successivo — un lieve sfarfallio lungo i bordi quando le cose si muovono.', 'Il metodo successivo prende quella debolezza come punto di partenza.', 'E se la passata potesse ricordare il fotogramma precedente?', 'Questo è TAA.']]
PT_BR = [['Cada método até agora interveio enquanto a imagem estava sendo desenhada.', 'A anti-aliasing aproximada rápida — FXAA — espera até que ela esteja terminada.', 'É uma técnica de espaço de tela: uma única passagem de shader sobre o quadro concluído, escrita por Timothy Lottes na Nvidia e lançada para qualquer um usar.', 'Ela nunca vê um triângulo, uma textura ou um buffer de profundidade.', 'Ela vê uma grade de pixels coloridos, e trata a anti-aliasing como um problema de leitura: em algum lugar nesta grade há bordas serrilhadas, deixadas ali por um renderizador que já foi para casa.', 'Encontre-as e suavize-as.', 'Como não pede nada ao renderizador, funciona em qualquer coisa — qualquer motor, qualquer hardware — por aproximadamente o custo de um filtro de imagem.', 'Chegou como um shader que um desenvolvedor podia largar em um motor terminado, publicado abertamente por Lottes, então nada o impediu de se espalhar.'], ['Como você encontra uma borda em uma imagem terminada?', 'Pelo brilho.', 'FXAA trabalha a partir da luminância do quadro — o brilho em cada pixel, carregado na imagem ou estimado a partir do seu canal verde.', 'Ele caça fxaae alto: um pixel cujo brilho salta contra seus vizinhos provavelmente está sobre uma borda, e pixels de baixo fxaae são deixados estritamente em paz.', 'Para cada pixel suspeito, ele pergunta para qual direção a borda corre — horizontal, ou vertical — porque a suavização deve misturar através da borda, nunca ao longo dela.', 'Então ele sai para caminhar.', 'Ele busca ao longo da borda para encontrar onde ela termina, de modo que uma longa escada diagonal seja misturada como um único elemento em vez de uma fileira de palpites separados.', 'O fator de mistura vem do fxaae local e dessa busca — quanto do vizinho do outro lado da borda misturar.', 'A mesma lógica de fxaae vigia o artefato mais solitário: o pixel único piscando muito mais brilhante que tudo ao seu redor, uma faísca sem borda anexada.', 'Não há nada através do que misturar, mas um pixel está gritando fora de proporção, e FXAA o refreia em direção aos seus vizinhos.', 'Seu único mostrador é o esforço: busque mais longe e as misturas ficam mais verdadeiras enquanto a passagem fica mais lenta; busque menos, e ela é quase grátis.'], ['O ganho é real, e é exatamente o ponto cego da MSAA.', 'Uma borda é uma borda para FXAA, o que quer que a tenha feito.', 'A borda cortada cintilante dentro de uma textura misturada com alfa, a linha dura que um shader desenhou dentro de um triângulo, o brilho de um artefato especular — nenhum existe como geometria, mas todos existem como fxaae no quadro, então todos são suavizados.', 'Alimente-a com uma fotografia, ou uma cena pré-renderizada, e ela tratará esses também — ela não consegue notar a diferença, porque, no que diz respeito à grade terminada, não há nenhuma.', 'Mas a mesma cegueira é o preço.', 'Uma borda de alto fxaae dentro de uma textura — as linhas de argamassa em uma parede de tijolos, as letras em uma placa — parece exatamente uma borda de geometria para um leitor que só vê brilho.', 'Então FXAA suaviza esses também.', 'As texturas saem um pouco borradas, o detalhe fino espalhado, e a imagem inteira assume uma suavidade que os métodos de amostragem nunca impuseram.', 'Ela não está suavizando a cena.', 'Ela está suavizando qualquer coisa que se pareça com uma escada.'], ['Mais dois limites, ambos consequências de chegar tarde.', 'Primeiro: o que não está no quadro não pode ser recuperado.', 'A grade fina que caiu entre os centros dos pixels não está se escondendo na imagem — ela se foi, e nenhum pós-processo pode ressuscitá-la.', 'Segundo: a passagem deve rodar antes que o display de cabeça erguida seja desenhado.', 'Texto, miras, menus — para FXAA eles são apenas mais bordas de alto fxaae, e ela suavizará sua interface até virar papa.', 'Então os motores desenham a interface do usuário depois, por cima do quadro tratado.', 'E como cada quadro é julgado por si só, uma borda pode ser misturada de um jeito neste quadro e de outro no próximo — um leve tremor ao longo das bordas quando as coisas se movem.', 'O próximo método toma essa fraqueza como seu ponto de partida.', 'E se a passagem pudesse lembrar o quadro anterior?', 'Isso é TAA.']]
PT_PT = PT_BR
ZH = [['到目前为止，每种方法都是在图像被绘制的过程中干预的。', '快速近似抗锯齿——FXAA——会等到它完成。', '它是一种屏幕空间技术：对已完成的帧进行一次着色器处理，由英伟达的蒂莫西·洛特斯编写，并发布供任何人使用。', '它从不见到三角形、纹理或深度缓冲区。', '它看到的是一个彩色像素网格，并把抗锯齿当作一个阅读它的问题来处理：在这个网格的某个地方有锯齿状的边缘，是一个已经回家的渲染器留下的。', '找到它们，并柔化它们。', '因为它对渲染器没有任何要求，它可以在任何东西上工作——任何引擎、任何硬件——成本大约是一个图像滤波器的成本。', '它作为一个开发者可以放入已完成引擎的着色器而来，由洛特斯公开发布，所以没有什么能阻止它传播。'], ['你如何在一幅完成的图像中找到一条边？', '靠亮度。', 'FXAA从帧的亮度开始工作——每个像素的亮度，携带在图像中，或从其绿色通道估计。', '它猎寻高对比度：一个亮度相对其邻居跳跃的像素可能正位于一条边上，而低对比度的像素被严格地置之不理。', '对于每个可疑像素，它会问边缘朝哪个方向延伸——水平，还是垂直——因为柔化必须横穿边缘混合，绝不能沿着边缘。', '然后它出发去行走。', '它沿着边缘搜索，以找到它结束的地方，这样一条长的对角楼梯就被作为一个单一特征混合，而不是一排分开的猜测。', '混合因子来自局部对比度和那次搜索——要混入多少边缘另一侧的邻居。', '同样的对比度逻辑为最孤独的伪影站岗：那个比周围一切都亮得多的单个像素，一个没有附着边缘的闪光。', '没有什么可以横穿混合的，但一个像素不成比例地喊叫，FXAA把它拉向它的邻居。', '它唯一的旋钮是努力程度：搜索得更远，混合就更真实，而处理就更慢；搜索得更少，它就几乎免费。'], ['收益是真实的，而它正是MSAA的盲点。', '对FXAA来说，边就是边，不管是什么造就了它。', '阿尔法混合纹理内部闪烁的切割边缘、着色器在三角形内部画的硬线、镜面伪影的闪光——这些都不以几何形式存在，但都以对比度的形式存在于帧中，所以都被柔化了。', '给它喂一张照片，或者一段预渲染的过场动画，它也会处理它们——它分不出区别，因为就完成的网格而言，根本没有区别。', '但同样的盲目就是代价。', '纹理内部的一条高对比度边——砖墙中的灰浆线、招牌上的字母——对于一个只看亮度的读者来说，看起来正像一条几何边。', '所以FXAA也柔化那些。', '纹理出来有点模糊，精细的细节被抹开，整个图像呈现出一种采样方法从未施加过的柔和。', '它不是在平滑场景。', '它在平滑任何看起来像楼梯的东西。'], ['还有两个限制，都是迟到的后果。', '第一：不在帧中的东西无法恢复。', '那条落在像素中心之间的细栏杆并没有藏在图像中——它已经消失了，任何后期处理都无法使它复活。', '第二：该处理必须在抬头显示被绘制之前运行。', '文字、准星、菜单——对FXAA来说，它们只是更多的高对比度边，它会把你的界面柔化成糊状。', '所以引擎在处理过的帧之上、之后再绘制用户界面。', '而且因为每一帧都是独立判断的，一条边在这一帧可以以一种方式混合，在下一帧以另一种方式混合——当物体移动时，边缘会有一丝闪烁。', '下一种方法将这一弱点作为它的出发点。', '如果这个处理能记住上一帧呢？', '那就是TAA。']]
PA = [['ਹੁਣ ਤੱਕ ਹਰ ਢੰਗ ਨੇ ਉਸ ਵੇਲੇ ਦਖਲ ਦਿੱਤਾ ਜਦੋਂ ਤਸਵੀਰ ਬਣਾਈ ਜਾ ਰਹੀ ਸੀ।', 'ਤੇਜ਼ ਅਨੁਮਾਨਿਤ ਐਂਟੀ-ਏਲੀਅਸਿੰਗ — FXAA — ਉਦੋਂ ਤੱਕ ਉਡੀਕਦਾ ਹੈ ਜਦੋਂ ਤੱਕ ਇਹ ਖਤਮ ਨਹੀਂ ਹੋ ਜਾਂਦੀ।', 'ਇਹ ਇੱਕ ਸਕ੍ਰੀਨ-ਸਪੇਸ ਤਕਨੀਕ ਹੈ: ਮੁਕੰਮਲ ਫਰੇਮ ਉੱਤੇ ਇੱਕ ਸ਼ੇਡਰ ਪਾਸ, ਟਿਮੋਥੀ ਲੋਟਸ ਦੁਆਰਾ Nvidia ਵਿਖੇ ਲਿਖਿਆ ਗਿਆ ਅਤੇ ਕਿਸੇ ਦੇ ਵੀ ਵਰਤਣ ਲਈ ਜਾਰੀ ਕੀਤਾ ਗਿਆ।', 'ਇਹ ਕਦੇ ਕੋਈ ਤਿਕੋਣ, ਟੈਕਸਚਰ, ਜਾਂ ਡੂੰਘਾਈ ਬਫਰ ਨਹੀਂ ਵੇਖਦਾ।', 'ਇਹ ਰੰਗੀਨ ਪਿਕਸਲਾਂ ਦਾ ਇੱਕ ਗਰਿੱਡ ਵੇਖਦਾ ਹੈ, ਅਤੇ ਇਹ ਐਂਟੀ-ਏਲੀਅਸਿੰਗ ਨੂੰ ਇਸਨੂੰ ਪੜ੍ਹਨ ਦੀ ਸਮੱਸਿਆ ਵਜੋਂ ਲੈਂਦਾ ਹੈ: ਇਸ ਗਰਿੱਡ ਵਿੱਚ ਕਿਤੇ ਨੁਕੀਲੇ ਕਿਨਾਰੇ ਹਨ, ਇੱਕ ਰੈਂਡਰਰ ਦੁਆਰਾ ਉੱਥੇ ਛੱਡੇ ਗਏ ਜੋ ਪਹਿਲਾਂ ਹੀ ਘਰ ਜਾ ਚੁੱਕਾ ਹੈ।', 'ਉਹਨਾਂ ਨੂੰ ਲੱਭੋ, ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਨਰਮ ਕਰੋ।', "ਕਿਉਂਕਿ ਇਹ ਰੈਂਡਰਰ ਤੋਂ ਕੁਝ ਨਹੀਂ ਮੰਗਦਾ, ਇਹ ਕਿਸੇ ਵੀ ਚੀਜ਼ 'ਤੇ ਕੰਮ ਕਰਦਾ ਹੈ — ਕੋਈ ਵੀ ਇੰਜਣ, ਕੋਈ ਵੀ ਹਾਰਡਵੇਅਰ — ਲਗਭਗ ਇੱਕ ਤਸਵੀਰ ਫਿਲਟਰ ਦੀ ਲਾਗਤ 'ਤੇ।", "ਇਹ ਇੱਕ ਸ਼ੇਡਰ ਵਜੋਂ ਆਇਆ ਜੋ ਇੱਕ ਡਿਵੈਲਪਰ ਇੱਕ ਮੁਕੰਮਲ ਇੰਜਣ ਵਿੱਚ ਪਾ ਸਕਦਾ ਸੀ, ਲੋਟਸ ਦੁਆਰਾ ਖੁੱਲ੍ਹੇ ਤੌਰ 'ਤੇ ਪ੍ਰਕਾਸ਼ਿਤ, ਇਸ ਲਈ ਕੁਝ ਵੀ ਇਸਨੂੰ ਫੈਲਣ ਤੋਂ ਨਹੀਂ ਰੋਕ ਸਕਿਆ।"], ['ਤੁਸੀਂ ਇੱਕ ਮੁਕੰਮਲ ਤਸਵੀਰ ਵਿੱਚ ਕਿਨਾਰਾ ਕਿਵੇਂ ਲੱਭਦੇ ਹੋ?', 'ਚਮਕ ਦੁਆਰਾ।', "FXAA ਫਰੇਮ ਦੀ ਚਮਕ ਤੋਂ ਕੰਮ ਕਰਦਾ ਹੈ — ਹਰ ਪਿਕਸਲ 'ਤੇ ਚਮਕ, ਤਸਵੀਰ ਵਿੱਚ ਲਈ ਗਈ ਜਾਂ ਇਸਦੇ ਹਰੇ ਚੈਨਲ ਤੋਂ ਅਨੁਮਾਨਿਤ।", "ਇਹ ਉੱਚ ਕੰਟ੍ਰਾਸਟ ਦਾ ਸ਼ਿਕਾਰ ਕਰਦਾ ਹੈ: ਇੱਕ ਪਿਕਸਲ ਜਿਸਦੀ ਚਮਕ ਇਸਦੇ ਗੁਆਂਢੀਆਂ ਦੇ ਵਿਰੁੱਧ ਛਾਲ ਮਾਰਦੀ ਹੈ ਸ਼ਾਇਦ ਇੱਕ ਕਿਨਾਰੇ 'ਤੇ ਹੈ, ਅਤੇ ਘੱਟ-ਕੰਟ੍ਰਾਸਟ ਵਾਲੇ ਪਿਕਸਲ ਸਖਤੀ ਨਾਲ ਇਕੱਲੇ ਛੱਡ ਦਿੱਤੇ ਜਾਂਦੇ ਹਨ।", 'ਹਰ ਸ਼ੱਕੀ ਪਿਕਸਲ ਲਈ ਇਹ ਪੁੱਛਦਾ ਹੈ ਕਿ ਕਿਨਾਰਾ ਕਿਸ ਪਾਸੇ ਚੱਲਦਾ ਹੈ — ਖਿਤਿਜੀ, ਜਾਂ ਲੰਬਕਾਰੀ — ਕਿਉਂਕਿ ਨਰਮਾਈ ਨੂੰ ਕਿਨਾਰੇ ਦੇ ਪਾਰ ਮਿਲਾਉਣਾ ਚਾਹੀਦਾ ਹੈ, ਕਦੇ ਇਸਦੇ ਨਾਲ-ਨਾਲ ਨਹੀਂ।', 'ਫਿਰ ਇਹ ਤੁਰਨ ਜਾਂਦਾ ਹੈ।', 'ਇਹ ਕਿਨਾਰੇ ਨਾਲ ਖੋਜ ਕਰਦਾ ਹੈ ਕਿ ਇਹ ਕਿੱਥੇ ਖਤਮ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਜੋ ਇੱਕ ਲੰਬੀ ਤਿਰਛੀ ਪੌੜੀ ਵੱਖਰੇ ਅੰਦਾਜ਼ਿਆਂ ਦੀ ਇੱਕ ਕਤਾਰ ਦੀ ਬਜਾਏ ਇੱਕ ਵਿਸ਼ੇਸ਼ਤਾ ਵਜੋਂ ਮਿਲਾਈ ਜਾਵੇ।', 'ਮਿਸ਼ਰਣ ਕਾਰਕ ਸਥਾਨਕ ਕੰਟ੍ਰਾਸਟ ਅਤੇ ਉਸ ਖੋਜ ਤੋਂ ਆਉਂਦਾ ਹੈ — ਕਿਨਾਰੇ ਦੇ ਪਾਰ ਗੁਆਂਢੀ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਮਿਲਾਉਣਾ ਹੈ।', 'ਉਹੀ ਕੰਟ੍ਰਾਸਟ ਤਰਕ ਸਭ ਤੋਂ ਇਕੱਲੀ ਕਲਾਕ੍ਰਿਤੀ ਲਈ ਪਹਿਰਾ ਦਿੰਦਾ ਹੈ: ਇੱਕ ਇਕੱਲਾ ਪਿਕਸਲ ਆਪਣੇ ਆਲੇ-ਦੁਆਲੇ ਦੀ ਹਰ ਚੀਜ਼ ਨਾਲੋਂ ਕਿਤੇ ਚਮਕਦਾਰ ਚਮਕਦਾ ਹੋਇਆ, ਬਿਨਾਂ ਕਿਨਾਰੇ ਜੁੜੀ ਇੱਕ ਚਮਕ।', 'ਪਾਰ ਮਿਲਾਉਣ ਲਈ ਕੁਝ ਨਹੀਂ ਹੈ, ਪਰ ਇੱਕ ਪਿਕਸਲ ਅਨੁਪਾਤ ਤੋਂ ਬਾਹਰ ਚੀਕ ਰਿਹਾ ਹੈ, ਅਤੇ FXAA ਇਸਨੂੰ ਇਸਦੇ ਗੁਆਂਢੀਆਂ ਵੱਲ ਲਗਾਮ ਦਿੰਦਾ ਹੈ।', 'ਇਸਦਾ ਇੱਕੋ ਡਾਇਲ ਮਿਹਨਤ ਹੈ: ਹੋਰ ਦੂਰ ਖੋਜੋ ਅਤੇ ਮਿਸ਼ਰਣ ਸੱਚੇ ਹੁੰਦੇ ਜਾਂਦੇ ਹਨ ਜਦੋਂ ਕਿ ਪਾਸ ਹੌਲੀ ਹੁੰਦਾ ਜਾਂਦਾ ਹੈ; ਘੱਟ ਖੋਜੋ, ਅਤੇ ਇਹ ਲਗਭਗ ਮੁਫ਼ਤ ਹੈ।'], ['ਲਾਭ ਅਸਲੀ ਹੈ, ਅਤੇ ਇਹ ਬਿਲਕੁਲ MSAA ਦਾ ਅੰਨ੍ਹਾ ਧੱਬਾ ਹੈ।', 'FXAA ਲਈ ਇੱਕ ਕਿਨਾਰਾ ਇੱਕ ਕਿਨਾਰਾ ਹੈ, ਭਾਵੇਂ ਕਿਸੇ ਨੇ ਵੀ ਇਸਨੂੰ ਬਣਾਇਆ ਹੋਵੇ।', 'ਇੱਕ ਅਲਫ਼ਾ-ਮਿਸ਼ਰਿਤ ਟੈਕਸਚਰ ਦੇ ਅੰਦਰ ਚਮਕਦਾ ਕੱਟਿਆ ਕਿਨਾਰਾ, ਇੱਕ ਸ਼ੇਡਰ ਦੁਆਰਾ ਇੱਕ ਤਿਕੋਣ ਦੇ ਅੰਦਰ ਖਿੱਚੀ ਸਖ਼ਤ ਲਕੀਰ, ਇੱਕ ਸਪੈਕੂਲਰ ਕਲਾਕ੍ਰਿਤੀ ਦੀ ਚਮਕ — ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਜਿਓਮੈਟਰੀ ਵਜੋਂ ਮੌਜੂਦ ਨਹੀਂ ਹੈ, ਪਰ ਸਾਰੇ ਫਰੇਮ ਵਿੱਚ ਕੰਟ੍ਰਾਸਟ ਵਜੋਂ ਮੌਜੂਦ ਹਨ, ਇਸ ਲਈ ਸਾਰੇ ਨਰਮ ਹੋ ਜਾਂਦੇ ਹਨ।', 'ਇਸਨੂੰ ਇੱਕ ਫੋਟੋਗ੍ਰਾਫ, ਜਾਂ ਇੱਕ ਪਹਿਲਾਂ ਤੋਂ ਰੈਂਡਰ ਕੀਤਾ ਕਟਸੀਨ ਖੁਆਓ, ਅਤੇ ਇਹ ਉਹਨਾਂ ਨਾਲ ਵੀ ਉਸੇ ਤਰ੍ਹਾਂ ਵਿਹਾਰ ਕਰੇਗਾ — ਇਹ ਫਰਕ ਨਹੀਂ ਦੱਸ ਸਕਦਾ, ਕਿਉਂਕਿ ਜਿੱਥੋਂ ਤੱਕ ਮੁਕੰਮਲ ਗਰਿੱਡ ਦਾ ਸਵਾਲ ਹੈ, ਕੋਈ ਫਰਕ ਹੈ ਹੀ ਨਹੀਂ।', 'ਪਰ ਉਹੀ ਅੰਨ੍ਹਾਪਣ ਕੀਮਤ ਹੈ।', "ਇੱਕ ਟੈਕਸਚਰ ਦੇ ਅੰਦਰ ਇੱਕ ਉੱਚ-ਕੰਟ੍ਰਾਸਟ ਕਿਨਾਰਾ — ਇੱਟਾਂ ਵਾਲੀ ਕੰਧ ਵਿੱਚ ਮਸਾਲੇ ਦੀਆਂ ਲਕੀਰਾਂ, ਇੱਕ ਸਾਈਨ 'ਤੇ ਅੱਖਰ — ਇੱਕ ਪਾਠਕ ਲਈ ਜੋ ਸਿਰਫ਼ ਚਮਕ ਵੇਖਦਾ ਹੈ, ਬਿਲਕੁਲ ਇੱਕ ਜਿਓਮੈਟਰੀ ਕਿਨਾਰੇ ਵਰਗਾ ਲੱਗਦਾ ਹੈ।", 'ਇਸ ਲਈ FXAA ਉਹਨਾਂ ਨੂੰ ਵੀ ਨਰਮ ਕਰਦਾ ਹੈ।', 'ਟੈਕਸਚਰ ਥੋੜ੍ਹੇ ਧੁੰਦਲੇ ਨਿਕਲਦੇ ਹਨ, ਬਾਰੀਕ ਵੇਰਵਾ ਸਮੀਅਰ ਹੋਇਆ, ਅਤੇ ਸਾਰੀ ਤਸਵੀਰ ਇੱਕ ਨਰਮਾਈ ਲੈਂਦੀ ਹੈ ਜੋ ਨਮੂਨਾ ਢੰਗਾਂ ਨੇ ਕਦੇ ਨਹੀਂ ਥੋਪੀ।', 'ਇਹ ਸੀਨ ਨੂੰ ਮੁਲਾਇਮ ਨਹੀਂ ਕਰ ਰਿਹਾ।', 'ਇਹ ਹਰ ਉਸ ਚੀਜ਼ ਨੂੰ ਮੁਲਾਇਮ ਕਰ ਰਿਹਾ ਹੈ ਜੋ ਇੱਕ ਪੌੜੀ ਵਰਗੀ ਲੱਗਦੀ ਹੈ।'], ['ਦੋ ਹੋਰ ਸੀਮਾਵਾਂ, ਦੋਵੇਂ ਦੇਰ ਨਾਲ ਆਉਣ ਦੇ ਨਤੀਜੇ।', 'ਪਹਿਲਾ: ਜੋ ਫਰੇਮ ਵਿੱਚ ਨਹੀਂ ਹੈ ਉਸਨੂੰ ਮੁੜ ਪ੍ਰਾਪਤ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ।', 'ਪਤਲੀ ਰੇਲਿੰਗ ਜੋ ਪਿਕਸਲ ਕੇਂਦਰਾਂ ਦੇ ਵਿਚਕਾਰ ਡਿੱਗ ਗਈ, ਤਸਵੀਰ ਵਿੱਚ ਲੁਕੀ ਨਹੀਂ ਹੈ — ਇਹ ਚਲੀ ਗਈ ਹੈ, ਅਤੇ ਕੋਈ ਪੋਸਟ-ਪ੍ਰੋਸੈਸ ਇਸਨੂੰ ਮੁੜ ਜੀਵਿਤ ਨਹੀਂ ਕਰ ਸਕਦਾ।', 'ਦੂਜਾ: ਪਾਸ ਨੂੰ ਹੈੱਡਸ-ਅੱਪ ਡਿਸਪਲੇਅ ਬਣਾਏ ਜਾਣ ਤੋਂ ਪਹਿਲਾਂ ਚੱਲਣਾ ਚਾਹੀਦਾ ਹੈ।', 'ਟੈਕਸਟ, ਕਰਾਸਹੇਅਰ, ਮੇਨੂ — FXAA ਲਈ ਇਹ ਸਿਰਫ਼ ਹੋਰ ਉੱਚ-ਕੰਟ੍ਰਾਸਟ ਕਿਨਾਰੇ ਹਨ, ਅਤੇ ਇਹ ਤੁਹਾਡੇ ਇੰਟਰਫੇਸ ਨੂੰ ਮੈਸ਼ ਵਿੱਚ ਨਰਮ ਕਰ ਦੇਵੇਗਾ।', 'ਇਸ ਲਈ ਇੰਜਣ ਉਪਭੋਗਤਾ ਇੰਟਰਫੇਸ ਨੂੰ ਬਾਅਦ ਵਿੱਚ, ਇਲਾਜ ਕੀਤੇ ਫਰੇਮ ਦੇ ਉੱਪਰ ਬਣਾਉਂਦੇ ਹਨ।', "ਅਤੇ ਕਿਉਂਕਿ ਹਰ ਫਰੇਮ ਨੂੰ ਆਪਣੇ ਆਪ 'ਤੇ ਨਿਰਣਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਇੱਕ ਕਿਨਾਰਾ ਇਸ ਫਰੇਮ ਵਿੱਚ ਇੱਕ ਤਰ੍ਹਾਂ ਅਤੇ ਅਗਲੇ ਵਿੱਚ ਦੂਜੀ ਤਰ੍ਹਾਂ ਮਿਲਾਇਆ ਜਾ ਸਕਦਾ ਹੈ — ਜਦੋਂ ਚੀਜ਼ਾਂ ਹਿੱਲਦੀਆਂ ਹਨ ਤਾਂ ਕਿਨਾਰਿਆਂ ਨਾਲ ਇੱਕ ਹਲਕੀ ਝਪਕ।", 'ਅਗਲਾ ਢੰਗ ਉਸ ਕਮਜ਼ੋਰੀ ਨੂੰ ਆਪਣਾ ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ ਲੈਂਦਾ ਹੈ।', 'ਕੀ ਹੋਵੇਗਾ ਜੇ ਪਾਸ ਪਿਛਲੇ ਫਰੇਮ ਨੂੰ ਯਾਦ ਰੱਖ ਸਕਦਾ?', 'ਇਹ TAA ਹੈ।']]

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
        with open(os.path.join(SUBS, f"fxaa.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "fxaa.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Fix It in Post', 2: 'Reading the Picture', 3: 'It Catches What MSAA Cannot', 4: 'The Fine Print'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is FXAA ({NAMES[lang]})",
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
