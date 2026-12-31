"""Subtitles for the Hue episode — What is Hue?

Created Dec 30, 2026, with the episode (Ep150 of the 172-episode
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

Outputs: subtitles/hue.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/hue.en.studio.srt (English, pre-shifted by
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


# Hue (Ep150) subtitle translations — sentence-aligned
# to the English beats (5/5/5/6). Machine drafts for owner review.
FR = [['Divide travaillait encore canal par canal — un rapport pris dans le rouge, dans le vert, dans le bleu, chacun occupé à ses propres affaires.', 'Hue met fin à cet arrangement.', "À partir d'ici, les modes de cette étagère lisent la couleur entière d'un coup, parce que ce qu'ils déplacent — la teinte, la saturation, la luminosité — sont des propriétés d'une couleur dans son ensemble, jamais d'un seul canal.", "Hue prend sa teinte et sa saturation dans le calque supérieur, et sa luminosité dans l'arrière-plan.", "L'image garde son propre motif de lumière et d'ombre, et porte à la place le caractère coloré du calque supérieur."], ['La spécification du W 3 C construit le mode à partir de deux aides, et ce sont les aides qui font la chirurgie.', "La luminosité est une somme pondérée des trois canaux — les anciens poids Rec. six oh un — et la saturation est l'écart entre le canal le plus fort et le canal le plus faible d'une couleur.", "Définir la saturation reconstruit une couleur pour que son écart devienne la valeur qu'on lui remet, en étirant ou en comprimant ses canaux tout en gardant leurs proportions.", "Définir la luminosité décale ensuite la couleur reconstruite jusqu'à ce que sa somme pondérée égale la cible, et une étape d'écrêtage ramène à l'intérieur tout canal qui s'est échappé de la plage.", "Assemblé, Hue est exactement cela : définir la saturation de la couleur du dessus à la saturation de l'arrière-plan, puis définir la luminosité du résultat à la luminosité de l'arrière-plan."], ["Demandez à ce mode une couleur neutre, et il répond honnêtement : il n'y en a aucune — aucune couleur unique, en tout cas.", "Un calque supérieur gris n'a aucune saturation à donner, donc Hue dépose la luminosité de l'arrière-plan en gris uni, et toute trace de la couleur propre de l'image a disparu.", "Passez-le plutôt sur un arrière-plan gris, et Hue ne fait rien du tout : la couleur du dessus, recevant une saturation de zéro, s'effondre en gris à la luminosité de l'arrière-plan, et l'arrière-plan transparaît inchangé.", "Donc Hue n'assombrit ni n'éclaircit en aucun sens simple — la luminosité ne bouge jamais ; seul le caractère coloré est transplanté.", "C'est son travail quotidien : recolorer un objet ombré, ou déplacer la palette d'une photographie, pendant que chaque ombre et chaque lumière reste exactement où l'arrière-plan l'a mise."], ["Photoshop classe Hue avec les autres modes à composantes, et le web le contient aussi — Hue est écrit dans la spécification de fusion du W 3 C, et dans l'ensemble de fusion P D F.", 'Photoshop propose aussi Hue dans son mode trente-deux bits, sur la même courte liste que Saturation, Color et Luminosity.', "Les poids de luminosité ne changent jamais — ce sont les poids de luminance Rec. six oh un, appliqués aux canaux que l'espace de travail fournit — mais les sommes qu'ils produisent, si, donc les deux mêmes calques peuvent prendre une luminosité différente dans un éditeur encodé en gamma que dans un pipeline linéaire.", "Dans les données H D R, l'étape d'écrêtage gagne son pain : les canaux poussés au-dessus de un sont exactement ce pour quoi sa borne supérieure a été écrite, donc les couleurs dépassées sont ramenées vers la luminosité de l'arrière-plan au lieu de s'échapper.", "Deux aides, trois canaux décidés ensemble, chaque pixel — c'est le marché non séparable.", 'Saturation.']]
ES = [['Divide todavía trabajaba canal por canal — una razón tomada en el rojo, en el verde, en el azul, cada uno ocupado en lo suyo.', 'Hue pone fin a ese arreglo.', 'De aquí en adelante, los modos de este estante leen el color entero de una vez, porque lo que mueven — el tono, la saturación, la luminosidad — son propiedades de un color como un todo, nunca de un solo canal.', 'Hue toma su tono y su saturación de la capa superior, y su luminosidad del fondo.', 'La imagen conserva su propio patrón de luz y oscuridad, y viste en su lugar el carácter de color de la capa superior.'], ['La especificación del W 3 C construye el modo a partir de dos ayudantes, y los ayudantes hacen la cirugía.', 'La luminosidad es una suma ponderada de los tres canales — los viejos pesos Rec. seis cero uno — y la saturación es la diferencia entre el canal más fuerte y el más débil de un color.', 'Fijar la saturación reconstruye un color para que su diferencia se vuelva el valor que se le entrega, estirando o apretando sus canales mientras conserva sus proporciones.', 'Fijar la luminosidad luego desplaza el color reconstruido hasta que su suma ponderada coincide con el objetivo, y un paso de recorte devuelve al interior cualquier canal que escapó del rango.', 'Ensamblado, Hue es exactamente eso: fijar la saturación del color superior a la saturación del fondo, y luego fijar la luminosidad del resultado a la luminosidad del fondo.'], ['Pídele a este modo un color neutro, y responde con honestidad: no hay ninguno — ningún color único, en todo caso.', 'Una capa superior gris no tiene saturación que dar, así que Hue deposita la luminosidad del fondo como gris plano, y todo rastro del color propio de la imagen desaparece.', 'Pásalo en cambio sobre un fondo gris, y Hue no hace nada en absoluto: el color superior, al recibir una saturación de cero, colapsa a gris en la luminosidad del fondo, y el fondo se muestra sin cambios.', 'Así que Hue ni oscurece ni aclara en ningún sentido simple — la luminosidad nunca se mueve; solo el carácter de color es trasplantado.', 'Ese es su trabajo cotidiano: recolorear un objeto sombreado, o desplazar la paleta de una fotografía, mientras cada sombra y cada luz alta permanece exactamente donde el fondo la puso.'], ['Photoshop archiva Hue con los otros modos de componentes, y la web también lo contiene — Hue está escrito en la especificación de fusión del W 3 C, y en el conjunto de fusión P D F.', 'Photoshop también ofrece Hue en su modo de treinta y dos bits, en la misma lista corta que Saturation, Color y Luminosity.', 'Los pesos de luminosidad nunca cambian — son los pesos de luminancia Rec. seis cero uno, aplicados a los canales que entregue el espacio de trabajo — pero las sumas que producen sí, así que las dos mismas capas pueden tomar una luminosidad diferente en un editor codificado en gamma que en un pipeline lineal.', 'En los datos H D R el paso de recorte se gana su lugar: los canales empujados por encima de uno son exactamente aquello para lo que se escribió su tope superior, así que los colores excedidos son devueltos hacia la luminosidad del fondo en lugar de escapar.', 'Dos ayudantes, tres canales decididos juntos, cada píxel — ese es el trato no separable.', 'Saturation.']]
IT = [['Divide lavorava ancora canale per canale — un rapporto preso nel rosso, nel verde, nel blu, ciascuno intento ai propri affari.', "Hue pone fine a quell'accordo.", "Da qui in avanti, i modi su questo scaffale leggono l'intero colore in una volta, perché ciò che muovono — tinta, saturazione, luminosità — sono proprietà di un colore nel suo insieme, mai di un solo canale.", 'Hue prende la sua tinta e la sua saturazione dal livello superiore, e la sua luminosità dallo sfondo.', "L'immagine conserva il suo motivo di luce e buio, e indossa invece il carattere cromatico del livello superiore."], ['La specifica del W 3 C costruisce il modo a partire da due aiutanti, e gli aiutanti fanno la chirurgia.', 'La luminosità è una somma ponderata dei tre canali — i vecchi pesi Rec. sei zero uno — e la saturazione è lo scarto tra il canale più forte e quello più debole di un colore.', 'Impostare la saturazione ricostruisce un colore in modo che il suo scarto diventi il valore che gli viene consegnato, allungando o stringendo i suoi canali mantenendone le proporzioni.', "Impostare la luminosità sposta poi il colore ricostruito finché la sua somma ponderata non eguaglia l'obiettivo, e un passaggio di ritaglio riporta dentro qualsiasi canale sfuggito all'intervallo.", 'Assemblato, Hue è esattamente questo: impostare la saturazione del colore superiore alla saturazione dello sfondo, poi impostare la luminosità del risultato alla luminosità dello sfondo.'], ["Chiedi a questo modo un colore neutro, e risponde onestamente: non ce n'è nessuno — nessun singolo colore, in ogni caso.", "Un livello superiore grigio non ha saturazione da dare, quindi Hue depone la luminosità dello sfondo come grigio piatto, e ogni traccia del colore proprio dell'immagine è sparita.", 'Passalo invece su uno sfondo grigio, e Hue non fa nulla del tutto: il colore superiore, ricevendo una saturazione di zero, collassa in grigio alla luminosità dello sfondo, e lo sfondo traspare immutato.', 'Quindi Hue non scurisce né schiarisce in alcun senso semplice — la luminosità non si muove mai; solo il carattere cromatico viene trapiantato.', "È il suo lavoro quotidiano: ricolorare un oggetto in ombra, o spostare la tavolozza di una fotografia, mentre ogni ombra e ogni luce resta esattamente dove lo sfondo l'ha messa."], ["Photoshop archivia Hue con gli altri modi a componenti, e anche il web lo contiene — Hue è scritto nella specifica di fusione del W 3 C, e nell'insieme di fusione P D F.", 'Photoshop offre Hue anche nella sua modalità a trentadue bit, nella stessa breve lista di Saturation, Color e Luminosity.', 'I pesi di luminosità non cambiano mai — sono i pesi di luminanza Rec. sei zero uno, applicati ai canali che lo spazio di lavoro consegna — ma le somme che producono sì, quindi gli stessi due livelli possono prendere una luminosità diversa in un editor codificato in gamma che in una pipeline lineare.', 'Nei dati H D R il passaggio di ritaglio si guadagna il suo posto: i canali spinti sopra uno sono esattamente ciò per cui è stato scritto il suo limite superiore, quindi i colori eccedenti vengono riportati verso la luminosità dello sfondo invece di sfuggire.', 'Due aiutanti, tre canali decisi insieme, ogni pixel — è questo il patto non separabile.', 'Saturation.']]
PT_BR = [['Divide ainda trabalhava canal por canal — uma razão tomada no vermelho, no verde, no azul, cada um cuidando da própria vida.', 'Hue encerra esse arranjo.', 'Daqui em diante, os modos desta prateleira leem a cor inteira de uma vez, porque o que eles movem — tom, saturação, luminosidade — são propriedades de uma cor como um todo, nunca de um único canal.', 'Hue pega seu tom e sua saturação da camada superior, e sua luminosidade do fundo.', 'A imagem mantém seu próprio padrão de luz e sombra, e veste em seu lugar o caráter de cor da camada superior.'], ['A especificação do W 3 C constrói o modo a partir de dois ajudantes, e os ajudantes fazem a cirurgia.', 'A luminosidade é uma soma ponderada dos três canais — os antigos pesos Rec. seis zero um — e a saturação é a diferença entre o canal mais forte e o mais fraco de uma cor.', 'Definir a saturação reconstrói uma cor para que sua diferença se torne o valor que lhe é entregue, esticando ou apertando seus canais enquanto mantém suas proporções.', 'Definir a luminosidade então desloca a cor reconstruída até que sua soma ponderada combine com o alvo, e uma etapa de corte traz de volta para dentro qualquer canal que escapou da faixa.', 'Montado, Hue é exatamente isso: definir a saturação da cor superior para a saturação do fundo, e depois definir a luminosidade do resultado para a luminosidade do fundo.'], ['Peça a este modo uma cor neutra, e ele responde com honestidade: não há nenhuma — nenhuma cor única, pelo menos.', 'Uma camada superior cinza não tem saturação para dar, então Hue deposita a luminosidade do fundo como cinza puro, e todo vestígio da cor própria da imagem some.', 'Passe-o, em vez disso, sobre um fundo cinza, e Hue não faz nada: a cor superior, ao receber uma saturação de zero, colapsa para cinza na luminosidade do fundo, e o fundo aparece inalterado.', 'Então Hue nem escurece nem clareia em nenhum sentido simples — a luminosidade nunca se move; apenas o caráter de cor é transplantado.', 'Esse é seu trabalho cotidiano: recolorir um objeto sombreado, ou deslocar a paleta de uma fotografia, enquanto cada sombra e cada realce permanece exatamente onde o fundo o colocou.'], ['O Photoshop arquiva Hue com os outros modos de componentes, e a web também o contém — Hue está escrito na especificação de mesclagem do W 3 C, e no conjunto de mesclagem P D F.', 'O Photoshop também oferece Hue em seu modo de trinta e dois bits, na mesma lista curta que Saturation, Color e Luminosity.', 'Os pesos de luminosidade nunca mudam — são os pesos de luminância Rec. seis zero um, aplicados aos canais que o espaço de trabalho entregar — mas as somas que eles produzem mudam, então as duas mesmas camadas podem assumir uma luminosidade diferente em um editor codificado em gama do que em um pipeline linear.', 'Nos dados H D R a etapa de corte ganha seu sustento: canais empurrados acima de um são exatamente aquilo para que seu limite superior foi escrito, então as cores excedidas são puxadas de volta em direção à luminosidade do fundo em vez de escapar.', 'Dois ajudantes, três canais decididos juntos, cada pixel — esse é o acordo não separável.', 'Saturation.']]
PT_PT = [['Divide ainda trabalhava canal a canal — uma razão tomada no vermelho, no verde, no azul, cada um a tratar da sua vida.', 'Hue põe fim a esse arranjo.', 'Daqui para a frente, os modos desta prateleira lêem a cor inteira de uma só vez, porque aquilo que movem — a tonalidade, a saturação, a luminosidade — são propriedades de uma cor no seu todo, nunca de um único canal.', 'Hue vai buscar a sua tonalidade e a sua saturação à camada de cima, e a sua luminosidade ao fundo.', 'A imagem fica com o seu próprio padrão de luz e sombra, e veste, em vez disso, o carácter de cor da camada de cima.'], ['A especificação do W 3 C constrói o modo a partir de dois ajudantes, e são os ajudantes que fazem a cirurgia.', 'A luminosidade é uma soma ponderada dos três canais — os antigos pesos Rec. seis zero um — e a saturação é o desvio entre o canal mais forte e o mais fraco de uma cor.', 'Definir a saturação reconstrói uma cor de modo a que o seu desvio passe a ser o valor que lhe é entregue, a esticar ou a apertar os seus canais mantendo as suas proporções.', 'Definir a luminosidade desloca depois a cor reconstruída até a sua soma ponderada bater certo com o alvo, e um passo de corte traz para dentro qualquer canal que tenha escapado da gama.', 'Montado, Hue é exactamente isto: definir a saturação da cor de cima para a saturação do fundo, e depois definir a luminosidade do resultado para a luminosidade do fundo.'], ['Peça-se a este modo uma cor neutra, e ele responde com honestidade: não há nenhuma — nenhuma cor única, pelo menos.', 'Uma camada de cima cinzenta não tem saturação para dar, por isso Hue deposita a luminosidade do fundo como cinzento liso, e todo o vestígio da cor própria da imagem desaparece.', 'Passe-se antes sobre um fundo cinzento, e Hue não faz nada: a cor de cima, ao receber uma saturação de zero, colapsa para cinzento na luminosidade do fundo, e o fundo mostra-se inalterado.', 'Portanto Hue nem escurece nem clareia em sentido simples nenhum — a luminosidade nunca se move; só o carácter de cor é transplantado.', 'É o seu trabalho de todos os dias: voltar a colorir um objecto sombreado, ou deslocar a paleta de uma fotografia, enquanto cada sombra e cada brilho fica exactamente onde o fundo o pôs.'], ['O Photoshop arquiva Hue com os outros modos de componentes, e a web também o contém — Hue está escrito na especificação de mistura do W 3 C, e no conjunto de mistura P D F.', 'O Photoshop também oferece Hue no seu modo de trinta e dois bits, na mesma lista curta que Saturation, Color e Luminosity.', 'Os pesos de luminosidade nunca mudam — são os pesos de luminância Rec. seis zero um, aplicados aos canais que o espaço de trabalho entregar — mas as somas que produzem mudam, por isso as duas mesmas camadas podem ficar com uma luminosidade diferente num editor codificado em gama do que numa conduta linear.', 'Nos dados H D R o passo de corte ganha o seu lugar: os canais empurrados acima de um são exactamente aquilo para que o seu limite superior foi escrito, por isso as cores excedidas são puxadas de volta em direcção à luminosidade do fundo em vez de escaparem.', 'Dois ajudantes, três canais decididos em conjunto, cada píxel — é esse o pacto não separável.', 'Saturation.']]
ZH = [['除法仍然逐个通道地工作——在红色、绿色、蓝色中各取一个比值,各管各的事。', '色调结束了这种安排。', '从这里开始,这个货架上的模式一次读取整个颜色,因为它们移动的东西——色调、饱和度、明度——是颜色作为整体的属性,从来不是任何单个通道的属性。', '色调从顶层取得它的色调和饱和度,从背景取得它的明度。', '画面保留它自己的明暗图案,转而穿上顶层的颜色性格。'], ['W 3 C 规范用两个小助手构建这个模式,而手术由助手来做。', '明度是三个通道的加权和——古老的 Rec. 六零一权重——而饱和度是一种颜色最强通道与最弱通道之间的差值。', '设置饱和度会重建一种颜色,使它的差值变成交给它的数值,在保持通道比例的同时拉伸或压缩它们。', '设置明度随后移动重建后的颜色,直到它的加权和与目标相符,而一个裁剪步骤会把任何逃出范围的通道拉回来。', '组装起来,色调正是如此:把顶层颜色的饱和度设为背景的饱和度,再把结果的明度设为背景的明度。'], ['向这个模式索要一种中性色,它会诚实地回答:没有——至少没有单一的颜色。', '灰色的顶层没有饱和度可给,所以色调把背景的明度铺成纯灰色,画面自身颜色的每一丝痕迹都消失了。', '改为在灰色背景上运行它,色调什么也不做:顶层颜色被交给零饱和度后,在背景的明度上塌缩成灰色,背景原样透出。', '所以色调在任何简单的意义上既不变暗也不变亮——明度从不移动;被移植的只有颜色性格。', '这就是它的日常工作:给一个带阴影的物体重新着色,或者移动一张照片的调色板,而每一处阴影和高光都恰好留在背景放置它们的位置。'], ['Photoshop 把色调与其它分量模式归在一起,网络也包含它——色调写进了 W 3 C 混合规范,也写进了 P D F 混合集合。', 'Photoshop 还在它的三十二位模式中提供色调,与饱和度、颜色和明度同在那份短名单上。', '明度权重从不改变——它们是 Rec. 六零一亮度权重,应用于工作空间交出的任何通道——但它们产生的和会改变,所以同样的两个图层在伽马编码的编辑器中与在线性流程中可以取得不同的明度。', '在 H D R 数据中,裁剪步骤物有所值:被推到一以上的通道正是它的上限针对的对象,所以超出的颜色被拉回背景的明度,而不是逃逸出去。', '两个助手,三个通道一起决定,每一个像素——这就是不可分离的约定。', '饱和度。']]
PA = [['ਡਿਵਾਈਡ ਅਜੇ ਵੀ ਚੈਨਲ ਦਰ ਚੈਨਲ ਕੰਮ ਕਰਦਾ ਸੀ — ਲਾਲ ਵਿੱਚ, ਹਰੇ ਵਿੱਚ, ਨੀਲੇ ਵਿੱਚ ਲਿਆ ਇੱਕ ਅਨੁਪਾਤ, ਹਰ ਇੱਕ ਆਪਣੇ ਕੰਮ ਵਿੱਚ ਮਗਨ।', 'ਹਿਊ ਇਸ ਪ੍ਰਬੰਧ ਨੂੰ ਖਤਮ ਕਰਦਾ ਹੈ।', 'ਇੱਥੋਂ ਅੱਗੇ, ਇਸ ਸ਼ੈਲਫ ਉੱਤੇ ਮੋਡ ਪੂਰੇ ਰੰਗ ਨੂੰ ਇੱਕੋ ਵਾਰ ਪੜ੍ਹਦੇ ਹਨ, ਕਿਉਂਕਿ ਜੋ ਚੀਜ਼ਾਂ ਉਹ ਹਿਲਾਉਂਦੇ ਹਨ — ਰੰਗਤ, ਸੰਤ੍ਰਿਪਤਾ, ਚਮਕ — ਇੱਕ ਰੰਗ ਦੀਆਂ ਸਮੁੱਚੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਹਨ, ਕਦੇ ਕਿਸੇ ਇੱਕ ਚੈਨਲ ਦੀਆਂ ਨਹੀਂ।', 'ਹਿਊ ਆਪਣੀ ਰੰਗਤ ਅਤੇ ਆਪਣੀ ਸੰਤ੍ਰਿਪਤਾ ਉੱਪਰਲੀ ਪਰਤ ਤੋਂ ਲੈਂਦਾ ਹੈ, ਅਤੇ ਆਪਣੀ ਚਮਕ ਬੈਕਡ੍ਰੌਪ ਤੋਂ।', 'ਤਸਵੀਰ ਆਪਣਾ ਰੌਸ਼ਨੀ ਅਤੇ ਹਨੇਰੇ ਦਾ ਪੈਟਰਨ ਰੱਖਦੀ ਹੈ, ਅਤੇ ਇਸ ਦੀ ਥਾਂ ਉੱਪਰਲੀ ਪਰਤ ਦਾ ਰੰਗ ਸੁਭਾਅ ਪਹਿਨਦੀ ਹੈ।'], ['W 3 C ਸਪੈੱਕ ਮੋਡ ਨੂੰ ਦੋ ਸਹਾਇਕਾਂ ਤੋਂ ਬਣਾਉਂਦਾ ਹੈ, ਅਤੇ ਸਰਜਰੀ ਸਹਾਇਕ ਹੀ ਕਰਦੇ ਹਨ।', 'ਚਮਕ ਤਿੰਨਾਂ ਚੈਨਲਾਂ ਦਾ ਭਾਰਿਤ ਜੋੜ ਹੈ — ਪੁਰਾਣੇ Rec. ਛੇ ਸਿਫ਼ਰ ਇੱਕ ਭਾਰ — ਅਤੇ ਸੰਤ੍ਰਿਪਤਾ ਇੱਕ ਰੰਗ ਦੇ ਸਭ ਤੋਂ ਤਾਕਤਵਰ ਅਤੇ ਸਭ ਤੋਂ ਕਮਜ਼ੋਰ ਚੈਨਲ ਵਿਚਕਾਰ ਫੈਲਾਅ ਹੈ।', 'ਸੰਤ੍ਰਿਪਤਾ ਸੈੱਟ ਕਰਨਾ ਇੱਕ ਰੰਗ ਨੂੰ ਮੁੜ ਬਣਾਉਂਦਾ ਹੈ ਤਾਂ ਜੋ ਇਸ ਦਾ ਫੈਲਾਅ ਉਹ ਮੁੱਲ ਬਣ ਜਾਵੇ ਜੋ ਇਸ ਨੂੰ ਸੌਂਪਿਆ ਜਾਂਦਾ ਹੈ, ਇਸ ਦੇ ਚੈਨਲਾਂ ਨੂੰ ਉਨ੍ਹਾਂ ਦੇ ਅਨੁਪਾਤ ਰੱਖਦਿਆਂ ਖਿੱਚਦਿਆਂ ਜਾਂ ਸੁੰਗਾੜਦਿਆਂ।', 'ਚਮਕ ਸੈੱਟ ਕਰਨਾ ਫਿਰ ਮੁੜ ਬਣੇ ਰੰਗ ਨੂੰ ਤਦ ਤੱਕ ਹਿਲਾਉਂਦਾ ਹੈ ਜਦ ਤੱਕ ਇਸ ਦਾ ਭਾਰਿਤ ਜੋੜ ਨਿਸ਼ਾਨੇ ਨਾਲ ਨਹੀਂ ਮਿਲਦਾ, ਅਤੇ ਇੱਕ ਕਲਿੱਪਿੰਗ ਕਦਮ ਕਿਸੇ ਵੀ ਚੈਨਲ ਨੂੰ ਜੋ ਰੇਂਜ ਤੋਂ ਬਾਹਰ ਨਿਕਲ ਗਿਆ ਹੋਵੇ ਵਾਪਸ ਅੰਦਰ ਖਿੱਚਦਾ ਹੈ।', 'ਜੋੜਿਆ ਜਾਵੇ ਤਾਂ ਹਿਊ ਬਿਲਕੁਲ ਇਹੀ ਹੈ: ਉੱਪਰਲੇ ਰੰਗ ਦੀ ਸੰਤ੍ਰਿਪਤਾ ਨੂੰ ਬੈਕਡ੍ਰੌਪ ਦੀ ਸੰਤ੍ਰਿਪਤਾ ਉੱਤੇ ਸੈੱਟ ਕਰੋ, ਫਿਰ ਨਤੀਜੇ ਦੀ ਚਮਕ ਨੂੰ ਬੈਕਡ੍ਰੌਪ ਦੀ ਚਮਕ ਉੱਤੇ ਸੈੱਟ ਕਰੋ।'], ['ਇਸ ਮੋਡ ਤੋਂ ਇੱਕ ਨਿਰਪੱਖ ਰੰਗ ਮੰਗੋ, ਅਤੇ ਇਹ ਇਮਾਨਦਾਰੀ ਨਾਲ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: ਕੋਈ ਨਹੀਂ ਹੈ — ਕੋਈ ਇੱਕਲਾ ਰੰਗ ਨਹੀਂ, ਘੱਟੋ-ਘੱਟ।', 'ਇੱਕ ਸਲੇਟੀ ਉੱਪਰਲੀ ਪਰਤ ਕੋਲ ਦੇਣ ਲਈ ਕੋਈ ਸੰਤ੍ਰਿਪਤਾ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਹਿਊ ਬੈਕਡ੍ਰੌਪ ਦੀ ਚਮਕ ਨੂੰ ਸਾਦੇ ਸਲੇਟੀ ਵਜੋਂ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਤਸਵੀਰ ਦੇ ਆਪਣੇ ਰੰਗ ਦਾ ਹਰ ਨਿਸ਼ਾਨ ਖਤਮ ਹੋ ਜਾਂਦਾ ਹੈ।', 'ਇਸ ਦੀ ਥਾਂ ਇਸ ਨੂੰ ਇੱਕ ਸਲੇਟੀ ਬੈਕਡ੍ਰੌਪ ਉੱਤੇ ਚਲਾਓ, ਅਤੇ ਹਿਊ ਕੁਝ ਵੀ ਨਹੀਂ ਕਰਦਾ: ਉੱਪਰਲਾ ਰੰਗ, ਜ਼ੀਰੋ ਦੀ ਸੰਤ੍ਰਿਪਤਾ ਸੌਂਪੇ ਜਾਣ ਉੱਤੇ, ਬੈਕਡ੍ਰੌਪ ਦੀ ਚਮਕ ਉੱਤੇ ਸਲੇਟੀ ਵਿੱਚ ਢਹਿ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਬਿਨਾਂ ਬਦਲੇ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ।', 'ਇਸ ਲਈ ਹਿਊ ਕਿਸੇ ਸਧਾਰਨ ਅਰਥ ਵਿੱਚ ਨਾ ਗੂੜ੍ਹਾ ਕਰਦਾ ਹੈ ਨਾ ਹਲਕਾ — ਚਮਕ ਕਦੇ ਨਹੀਂ ਹਿਲਦੀ; ਸਿਰਫ਼ ਰੰਗ ਸੁਭਾਅ ਟ੍ਰਾਂਸਪਲਾਂਟ ਹੁੰਦਾ ਹੈ।', 'ਇਹੀ ਇਸ ਦਾ ਰੋਜ਼ਾਨਾ ਕੰਮ ਹੈ: ਇੱਕ ਛਾਂ ਵਾਲੀ ਵਸਤੂ ਨੂੰ ਮੁੜ ਰੰਗਣਾ, ਜਾਂ ਇੱਕ ਫੋਟੋਗ੍ਰਾਫ਼ ਦੀ ਪੈਲੇਟ ਨੂੰ ਹਿਲਾਉਣਾ, ਜਦਕਿ ਹਰ ਛਾਂ ਅਤੇ ਹਰ ਹਾਈਲਾਈਟ ਬਿਲਕੁਲ ਉੱਥੇ ਰਹਿੰਦੀ ਹੈ ਜਿੱਥੇ ਬੈਕਡ੍ਰੌਪ ਨੇ ਉਨ੍ਹਾਂ ਨੂੰ ਰੱਖਿਆ ਸੀ।'], ['ਫੋਟੋਸ਼ਾਪ ਹਿਊ ਨੂੰ ਦੂਜੇ ਕੰਪੋਨੈਂਟ ਮੋਡਾਂ ਨਾਲ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਵੈੱਬ ਵੀ ਇਸ ਨੂੰ ਰੱਖਦਾ ਹੈ — ਹਿਊ W 3 C ਬਲੈਂਡਿੰਗ ਸਪੈੱਕ ਵਿੱਚ, ਅਤੇ P D F ਬਲੈਂਡ ਸੈੱਟ ਵਿੱਚ ਲਿਖਿਆ ਗਿਆ ਹੈ।', 'ਫੋਟੋਸ਼ਾਪ ਹਿਊ ਨੂੰ ਆਪਣੇ ਬੱਤੀ-ਬਿਟ ਮੋਡ ਵਿੱਚ ਵੀ ਪੇਸ਼ ਕਰਦਾ ਹੈ, ਉਸੇ ਛੋਟੀ ਸੂਚੀ ਉੱਤੇ ਜਿਸ ਉੱਤੇ ਸੰਤ੍ਰਿਪਤਾ, ਰੰਗ ਅਤੇ ਚਮਕ ਹਨ।', 'ਚਮਕ ਦੇ ਭਾਰ ਕਦੇ ਨਹੀਂ ਬਦਲਦੇ — ਉਹ Rec. ਛੇ ਸਿਫ਼ਰ ਇੱਕ ਲੂਮਾ ਭਾਰ ਹਨ, ਜੋ ਵੀ ਚੈਨਲ ਵਰਕਿੰਗ ਸਪੇਸ ਸੌਂਪੇ ਉਨ੍ਹਾਂ ਉੱਤੇ ਲਾਗੂ — ਪਰ ਜੋ ਜੋੜ ਉਹ ਬਣਾਉਂਦੇ ਹਨ ਉਹ ਬਦਲਦੇ ਹਨ, ਇਸ ਲਈ ਉਹੀ ਦੋ ਪਰਤਾਂ ਇੱਕ ਗਾਮਾ-ਏਨਕੋਡ ਕੀਤੇ ਸੰਪਾਦਕ ਵਿੱਚ ਇੱਕ ਲੀਨੀਅਰ ਪਾਈਪਲਾਈਨ ਨਾਲੋਂ ਵੱਖਰੀ ਚਮਕ ਲੈ ਸਕਦੀਆਂ ਹਨ।', 'H D R ਡਾਟਾ ਵਿੱਚ ਕਲਿੱਪਿੰਗ ਕਦਮ ਆਪਣੀ ਕੀਮਤ ਵਸੂਲਦਾ ਹੈ: ਇੱਕ ਤੋਂ ਉੱਪਰ ਧੱਕੇ ਗਏ ਚੈਨਲ ਬਿਲਕੁਲ ਉਹੀ ਹਨ ਜਿਨ੍ਹਾਂ ਲਈ ਇਸ ਦੀ ਉੱਪਰਲੀ ਪਿੰਨ ਲਿਖੀ ਗਈ ਸੀ, ਇਸ ਲਈ ਵੱਧ ਗਏ ਰੰਗ ਬੈਕਡ੍ਰੌਪ ਦੀ ਚਮਕ ਵੱਲ ਵਾਪਸ ਖਿੱਚੇ ਜਾਂਦੇ ਹਨ, ਬਚ ਨਿਕਲਣ ਦੀ ਥਾਂ।', 'ਦੋ ਸਹਾਇਕ, ਤਿੰਨ ਚੈਨਲ ਇਕੱਠੇ ਤੈਅ, ਹਰ ਪਿਕਸਲ — ਇਹੀ ਗੈਰ-ਵੱਖਰਾ ਸੌਦਾ ਹੈ।', 'ਸੈਚੁਰੇਸ਼ਨ।']]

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
        with open(os.path.join(SUBS, f"hue.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "hue.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Where Channels Stop Working Alone', 2: 'Two Helpers Do the Surgery', 3: 'The Neutral That Is Not a Color', 4: 'The Space Decides the Sums'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Hue? ({NAMES[lang]})",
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
