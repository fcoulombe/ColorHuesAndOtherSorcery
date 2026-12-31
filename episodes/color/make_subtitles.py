"""Subtitles for the Color episode — What is Color?

Created Dec 30, 2026, with the episode (Ep152 of the 172-episode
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

Outputs: subtitles/color.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/color.en.studio.srt (English, pre-shifted by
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


# Color (Ep152) subtitle translations — sentence-aligned
# to the English beats (5/6/6/8). Machine drafts for owner review.
FR = [["Saturation cédait une mesure et gardait le reste avec l'arrière-plan.", 'Color en cède deux : la teinte du calque supérieur et sa saturation, ensemble — tout son caractère de couleur.', "Une seule chose reste derrière : la luminosité de l'arrière-plan, sa carte de luminosité, mesurée entière.", "La spécification du W 3 C le construit en un seul mouvement : prenez la couleur supérieure exactement telle qu'elle est, et réglez sa luminosité sur celle de l'arrière-plan.", "Rien n'est mélangé canal par canal — le résultat est la couleur du dessus, rééclairée par l'arrière-plan."], ['La luminosité ici est une aide, pas un canal : elle pèse la couleur entière — le rouge compte trente, le vert cinquante-neuf, et le bleu onze, sur chaque centaine de parts.', 'Régler la luminosité fait glisser la couleur entière vers le haut ou le bas de la différence, puis la reclippe dans la gamme, en gardant sa teinte et sa saturation aussi stables que la gamme le permet.', "Il n'y a pas de couleur neutre unique pour ce mode.", "Un calque supérieur ne change rien seulement là où sa propre teinte et sa saturation correspondent déjà à celles de l'arrière-plan, pixel par pixel.", "Mais un cas spécial est parfaitement propre : peignez le calque supérieur en gris plat, et le résultat est la propre luminosité de l'arrière-plan, dessinée en gris.", "L'image se vide dans sa propre carte de luminosité — toute trace de sa couleur d'origine disparue."], ["C'est pourquoi les éditeurs appellent Color le mode coloriser.", "Posez une couleur sur une photographie monochrome, et la lumière et l'ombre de la photographie survivent intactes, tandis que ses gris prennent la teinte et la saturation du calque supérieur.", 'Un visage garde son modelé, un ciel garde son dégradé — seul le caractère de couleur est nouveau.', "Comparez Hue : Hue gardait la saturation de l'arrière-plan et empruntait seulement la teinte du calque supérieur.", 'Color saute cette étape — la saturation du calque supérieur traverse avec sa teinte, à pleine force.', "Donc Color n'assombrit ni n'éclaircit au sens simple : la structure de luminosité du résultat est entièrement celle de l'arrière-plan, quelle que soit la clarté ou l'obscurité du calque supérieur."], ['Rien de tout cela ne peut se faire un canal à la fois.', 'La luminosité et la saturation sont des propriétés de la couleur entière — changez un seul canal, et vous avez changé les trois propriétés à la fois.', "C'est ce que signifie non séparable, et Color est construit d'aides de couleur entière du début à la fin.", 'Photoshop, la liste de fusion du web, et P D F portent tous le mode, et Photoshop le garde aussi dans sa liste trente-deux bits.', "Ces poids de luminosité sont les poids de luminance classiques, définis sur les propres canaux de l'espace de travail, donc la même paire de couleurs peut être rééclairée différemment dans un espace linéaire.", "Et l'étape de clippage a été écrite pour un monde de zéro à un : sur les valeurs H D R, elle s'engage constamment, ramenant les couleurs hors gamme vers la luminosité qui leur a été réglée.", "Un membre de la famille fait encore l'échange en sens inverse — l'arrière-plan gardant sa couleur, et empruntant seulement la lumière.", 'Luminosity.']]
ES = [['Saturation entregó una medición y mantuvo el resto con el fondo.', 'Color entrega dos: el tono de la capa superior y su saturación, juntos — todo su carácter de color.', 'Solo una cosa se queda atrás: la luminosidad del fondo, su mapa de brillo, medido entero.', 'La especificación del W 3 C lo construye en un solo movimiento: toma el color superior exactamente como es, y ajusta su luminosidad a la del fondo.', 'Nada se mezcla canal por canal — el resultado es el color superior, reiluminado por el fondo.'], ['La luminosidad aquí es un auxiliar, no un canal: pesa el color entero — el rojo cuenta treinta, el verde cincuenta y nueve, y el azul once, de cada cien partes.', 'Ajustar la luminosidad desliza el color entero hacia arriba o hacia abajo por la diferencia, luego lo recorta de vuelta dentro del rango, manteniendo su tono y su saturación tan estables como el rango permite.', 'No hay un solo color neutro para este modo.', 'Una capa superior no cambia nada solo donde su propio tono y saturación ya coinciden con los del fondo, píxel por píxel.', 'Pero un caso especial es perfectamente limpio: pinta la capa superior de gris plano, y el resultado es la propia luminosidad del fondo, dibujada como gris.', 'La imagen se drena a su propio mapa de brillo — todo rastro de su color original desaparecido.'], ['Por eso los editores llaman a Color el modo colorear.', 'Pon un color sobre una fotografía monocroma, y la luz y la sombra de la fotografía sobreviven intactas, mientras sus grises toman el tono y la saturación de la capa superior.', 'Un rostro conserva su modelado, un cielo conserva su degradado — solo el carácter de color es nuevo.', 'Compara Hue: Hue mantuvo la saturación del fondo y tomó prestado solo el tono de la capa superior.', 'Color se salta ese paso — la saturación de la capa superior cruza con su tono, a plena fuerza.', 'Así que Color ni oscurece ni aclara en el sentido simple: la estructura de brillo del resultado es enteramente del fondo, por brillante u oscura que fuera la capa superior.'], ['Nada de esto puede hacerse un canal a la vez.', 'La luminosidad y la saturación son propiedades del color entero — cambia un solo canal, y has cambiado las tres propiedades a la vez.', 'Eso es lo que significa no separable, y Color está construido con auxiliares de color entero de principio a fin.', 'Photoshop, la lista de fusión de la web, y P D F llevan el modo, y Photoshop lo mantiene también en su lista de treinta y dos bits.', 'Esos pesos de luminosidad son los pesos de luma clásicos, definidos sobre los propios canales del espacio de trabajo, así que el mismo par de colores puede reiluminarse de forma diferente en un espacio lineal.', 'Y el paso de recorte fue escrito para un mundo de cero a uno: sobre valores H D R se activa constantemente, trayendo los colores fuera de rango de vuelta hacia la luminosidad a la que fueron ajustados.', 'Un miembro de la familia aún hace el intercambio al revés — el fondo conservando su color, y tomando prestada solo la luz.', 'Luminosity.']]
IT = [['Saturation ha ceduto una misura e ha tenuto il resto con lo sfondo.', 'Color ne cede due: la tinta del livello superiore e la sua saturazione, insieme — tutto il suo carattere di colore.', 'Solo una cosa resta indietro: la luminosità dello sfondo, la sua mappa di luminosità, misurata intera.', "La specifica del W 3 C lo costruisce in una sola mossa: prendi il colore superiore esattamente com'è, e imposta la sua luminosità su quella dello sfondo.", 'Niente viene miscelato canale per canale — il risultato è il colore superiore, riacceso dallo sfondo.'], ["La luminosità qui è un ausiliario, non un canale: pesa l'intero colore — il rosso conta trenta, il verde cinquantanove, e il blu undici, su ogni cento parti.", "Impostare la luminosità fa scorrere l'intero colore su o giù della differenza, poi lo ritaglia dentro l'intervallo, tenendo la sua tinta e la sua saturazione stabili quanto l'intervallo consente.", 'Non esiste un singolo colore neutro per questo modo.', 'Un livello superiore non cambia nulla solo dove la sua tinta e la sua saturazione corrispondono già a quelle dello sfondo, pixel per pixel.', 'Ma un caso speciale è perfettamente pulito: dipingi il livello superiore di grigio piatto, e il risultato è la luminosità stessa dello sfondo, disegnata in grigio.', "L'immagine si svuota nella sua mappa di luminosità — ogni traccia del suo colore originale sparita."], ['Ecco perché gli editor chiamano Color il modo colorizza.', "Posa un colore su una fotografia monocroma, e la luce e l'ombra della fotografia sopravvivono intatte, mentre i suoi grigi prendono la tinta e la saturazione del livello superiore.", 'Un volto mantiene la sua modellazione, un cielo mantiene il suo gradiente — solo il carattere di colore è nuovo.', 'Confronta Hue: Hue teneva la saturazione dello sfondo e prendeva in prestito solo la tinta del livello superiore.', 'Color salta quel passo — la saturazione del livello superiore attraversa con la sua tinta, a piena forza.', 'Quindi Color non scurisce né schiarisce nel senso semplice: la struttura di luminosità del risultato è interamente dello sfondo, per quanto chiaro o scuro fosse il livello superiore.'], ['Niente di tutto questo può essere fatto un canale alla volta.', "Luminosità e saturazione sono proprietà dell'intero colore — cambia un solo canale, e hai cambiato tutte e tre le proprietà in una volta.", "È questo che significa non separabile, e Color è costruito con ausiliari di colore intero dall'inizio alla fine.", 'Photoshop, la lista di fusione del web, e P D F portano tutti il modo, e Photoshop lo mantiene anche nella sua lista a trentadue bit.', 'Quei pesi di luminosità sono i classici pesi di luma, definiti sui canali propri dello spazio di lavoro, così la stessa coppia di colori può essere riaccesa in modo diverso in uno spazio lineare.', 'E il passo di ritaglio è stato scritto per un mondo da zero a uno: sui valori H D R si attiva costantemente, riportando i colori fuori intervallo verso la luminosità a cui erano stati impostati.', 'Un membro della famiglia fa ancora lo scambio al contrario — lo sfondo che tiene il suo colore, e prende in prestito solo la luce.', 'Luminosity.']]
PT_BR = [['Saturation entregou uma medida e manteve o resto com o fundo.', 'Color entrega duas: o tom da camada superior e sua saturação, juntos — todo o seu caráter de cor.', 'Só uma coisa fica para trás: a luminosidade do fundo, seu mapa de brilho, medido inteiro.', 'A especificação do W 3 C o constrói em um único movimento: pegue a cor superior exatamente como ela é, e ajuste sua luminosidade para a do fundo.', 'Nada é misturado canal por canal — o resultado é a cor superior, reiluminada pelo fundo.'], ['A luminosidade aqui é um auxiliar, não um canal: ela pesa a cor inteira — o vermelho conta trinta, o verde cinquenta e nove, e o azul onze, de cada cem partes.', 'Ajustar a luminosidade desliza a cor inteira para cima ou para baixo pela diferença, depois a recorta de volta para dentro da faixa, mantendo seu tom e sua saturação tão estáveis quanto a faixa permite.', 'Não há uma única cor neutra para este modo.', 'Uma camada superior não muda nada apenas onde seu próprio tom e saturação já correspondem aos do fundo, pixel por pixel.', 'Mas um caso especial é perfeitamente limpo: pinte a camada superior de cinza plano, e o resultado é a própria luminosidade do fundo, desenhada como cinza.', 'A imagem drena para seu próprio mapa de brilho — todo traço de sua cor original desaparecido.'], ['É por isso que os editores chamam Color de modo colorir.', 'Coloque uma cor sobre uma fotografia monocromática, e a luz e a sombra da fotografia sobrevivem intactas, enquanto seus cinzas assumem o tom e a saturação da camada superior.', 'Um rosto mantém sua modelagem, um céu mantém seu gradiente — só o caráter de cor é novo.', 'Compare Hue: Hue manteve a saturação do fundo e pegou emprestado apenas o tom da camada superior.', 'Color pula essa etapa — a saturação da camada superior atravessa com seu tom, com força total.', 'Então Color nem escurece nem clareia no sentido simples: a estrutura de brilho do resultado é inteiramente do fundo, por mais brilhante ou escura que a camada superior fosse.'], ['Nada disso pode ser feito um canal de cada vez.', 'Luminosidade e saturação são propriedades da cor inteira — mude um único canal, e você mudou as três propriedades de uma vez.', 'É isso que não separável significa, e Color é construído com auxiliares de cor inteira do início ao fim.', 'Photoshop, a lista de mesclagem da web, e P D F carregam o modo, e o Photoshop o mantém também em sua lista de trinta e dois bits.', 'Esses pesos de luminosidade são os pesos clássicos de luma, definidos nos próprios canais do espaço de trabalho, então o mesmo par de cores pode ser reiluminado de forma diferente em um espaço linear.', 'E a etapa de recorte foi escrita para um mundo de zero a um: em valores H D R ela se ativa constantemente, puxando cores fora da faixa de volta para a luminosidade para a qual foram ajustadas.', 'Um membro da família ainda faz a troca ao contrário — o fundo mantendo sua cor, e pegando emprestada apenas a luz.', 'Luminosity.']]
PT_PT = [['Saturation cedeu uma medida e manteve o resto com o fundo.', 'Color cede duas: a tonalidade da camada de cima e a sua saturação, juntas — todo o seu carácter de cor.', 'Só uma coisa fica para trás: a luminosidade do fundo, o seu mapa de brilho, medido inteiro.', 'A especificação do W 3 C constrói-o num só movimento: tome-se a cor de cima exactamente como ela é, e ajuste-se a sua luminosidade para a do fundo.', 'Nada é misturado canal a canal — o resultado é a cor de cima, reiluminada pelo fundo.'], ['A luminosidade aqui é um auxiliar, não um canal: pesa a cor inteira — o vermelho conta trinta, o verde cinquenta e nove, e o azul onze, em cada cem partes.', 'Ajustar a luminosidade faz deslizar a cor inteira para cima ou para baixo pela diferença, depois recorta-a de volta para dentro da gama, mantendo a sua tonalidade e a sua saturação tão estáveis quanto a gama permite.', 'Não há uma única cor neutra para este modo.', 'Uma camada de cima não muda nada apenas onde a sua tonalidade e saturação já correspondem às do fundo, píxel a píxel.', 'Mas um caso especial é perfeitamente limpo: pinte-se a camada de cima de cinzento plano, e o resultado é a própria luminosidade do fundo, desenhada em cinzento.', 'A imagem esvazia-se para o seu próprio mapa de brilho — todo o vestígio da sua cor original desaparecido.'], ['É por isso que os editores chamam a Color o modo colorir.', 'Ponha-se uma cor sobre uma fotografia monocromática, e a luz e a sombra da fotografia sobrevivem intactas, enquanto os seus cinzentos assumem a tonalidade e a saturação da camada de cima.', 'Um rosto mantém a sua modelação, um céu mantém o seu gradiente — só o carácter de cor é novo.', 'Compare-se Hue: Hue manteve a saturação do fundo e foi buscar apenas a tonalidade da camada de cima.', 'Color salta esse passo — a saturação da camada de cima atravessa com a sua tonalidade, em força total.', 'Portanto Color nem escurece nem aclara no sentido simples: a estrutura de brilho do resultado é inteiramente do fundo, por mais brilhante ou escura que fosse a camada de cima.'], ['Nada disto pode ser feito um canal de cada vez.', 'Luminosidade e saturação são propriedades da cor inteira — mude-se um único canal, e mudaram-se as três propriedades de uma só vez.', 'É isso que não separável significa, e Color é construído com auxiliares de cor inteira do princípio ao fim.', 'O Photoshop, a lista de mistura da web, e P D F têm todos o modo, e o Photoshop mantém-no também na sua lista de trinta e dois bits.', 'Esses pesos de luminosidade são os pesos clássicos de luma, definidos nos canais próprios do espaço de trabalho, por isso o mesmo par de cores pode ser reiluminado de forma diferente num espaço linear.', 'E o passo de recorte foi escrito para um mundo de zero a um: em valores H D R activa-se constantemente, puxando cores fora da gama de volta para a luminosidade para que foram ajustadas.', 'Um membro da família ainda faz a troca ao contrário — o fundo a manter a sua cor, e a ir buscar apenas a luz.', 'Luminosity.']]
ZH = [['饱和度交出了一项测量,其余的都留给了背景。', '颜色交出两项:顶层的色相和它的饱和度,在一起——它的整个色彩性格。', '只有一样东西留下来:背景的亮度,它的亮度图,被整体测量。', 'W 3 C 规范用一步构建它:完全按原样取顶层颜色,并把它的亮度设为背景的亮度。', '没有任何东西被逐个通道地混合——结果是顶层的颜色,被背景重新照亮。'], ['这里的亮度是一个辅助函数,不是一个通道:它称量整个颜色——红色计三十,绿色计五十九,蓝色计十一,以每一百份计。', '设置亮度把整个颜色按差值上移或下移,然后把它裁剪回范围内,尽可能稳定地保持它的色相和饱和度。', '这个模式没有单一的中性色。', '顶层只有在它自己的色相和饱和度已经与背景逐像素匹配的地方才什么都不改变。', '但一个特殊情形非常干净:把顶层涂成平灰色,结果就是背景自己的亮度,以灰色绘制。', '画面排空为它自己的亮度图——原有颜色的每一丝痕迹都消失了。'], ['这就是为什么编辑者把颜色称为上色模式。', '把一种颜色铺在一张单色照片上,照片的光和影完好无损地保留下来,而它的灰色则带上顶层的色相和饱和度。', '一张脸保持它的立体感,一片天空保持它的渐变——只有色彩性格是新的。', '比较色相:色相保持背景的饱和度,只借用顶层的色相。', '颜色跳过了那一步——顶层的饱和度连同它的色相一起,以全强度穿越过来。', '所以颜色在简单意义上既不变暗也不变亮:结果的亮度结构完全是背景的,无论顶层有多亮或多暗。'], ['这一切都不能一次一个通道地完成。', '亮度和饱和度是整个颜色的属性——单独改变一个通道,你就同时改变了全部三个属性。', '这就是不可分离的含义,颜色从头到尾都由整体颜色的辅助函数构建。', 'Photoshop、网络的混合列表和 P D F 都带有这个模式,Photoshop 也把它保留在它的三十二位列表中。', '那些亮度权重是经典的亮度权重,定义在工作空间自己的通道上,所以同一对颜色可以在线性空间中被不同地重新照亮。', '而裁剪步骤是为零到一的世界写的:在 H D R 数值上它不断启动,把超出范围的颜色拉回它们被设定的亮度。', '这个家族还有一个成员反向进行这场交换——背景保持它的颜色,只借用光。', '亮度。']]
PA = [['ਸੈਚੂਰੇਸ਼ਨ ਨੇ ਇੱਕ ਮਾਪ ਸੌਂਪਿਆ ਅਤੇ ਬਾਕੀ ਬੈਕਡ੍ਰੌਪ ਕੋਲ ਰੱਖਿਆ।', 'ਕਲਰ ਦੋ ਸੌਂਪਦਾ ਹੈ: ਉੱਪਰਲੀ ਪਰਤ ਦੀ ਰੰਗਤ ਅਤੇ ਇਸ ਦੀ ਸੰਤ੍ਰਿਪਤਾ, ਇਕੱਠੇ — ਇਸ ਦਾ ਪੂਰਾ ਰੰਗ ਚਰਿੱਤਰ।', 'ਸਿਰਫ਼ ਇੱਕ ਚੀਜ਼ ਪਿੱਛੇ ਰਹਿੰਦੀ ਹੈ: ਬੈਕਡ੍ਰੌਪ ਦੀ ਚਮਕ, ਇਸ ਦਾ ਚਮਕ ਨਕਸ਼ਾ, ਪੂਰਾ ਮਾਪਿਆ ਗਿਆ।', "ਡਬਲਯੂ 3 ਸੀ ਨਿਰਧਾਰਨ ਇਸ ਨੂੰ ਇੱਕ ਚਾਲ ਵਿੱਚ ਬਣਾਉਂਦਾ ਹੈ: ਉੱਪਰਲੇ ਰੰਗ ਨੂੰ ਬਿਲਕੁਲ ਜਿਵੇਂ ਹੈ ਲਓ, ਅਤੇ ਇਸ ਦੀ ਚਮਕ ਬੈਕਡ੍ਰੌਪ ਦੀ ਚਮਕ 'ਤੇ ਸੈੱਟ ਕਰੋ।", 'ਕੁਝ ਵੀ ਚੈਨਲ ਦਰ ਚੈਨਲ ਨਹੀਂ ਮਿਲਾਇਆ ਜਾਂਦਾ — ਨਤੀਜਾ ਉੱਪਰਲਾ ਰੰਗ ਹੈ, ਬੈਕਡ੍ਰੌਪ ਦੁਆਰਾ ਮੁੜ ਪ੍ਰਕਾਸ਼ਤ।'], ['ਇੱਥੇ ਚਮਕ ਇੱਕ ਸਹਾਇਕ ਹੈ, ਚੈਨਲ ਨਹੀਂ: ਇਹ ਪੂਰੇ ਰੰਗ ਨੂੰ ਤੋਲਦੀ ਹੈ — ਲਾਲ ਤੀਹ ਗਿਣਦਾ ਹੈ, ਹਰਾ ਉਨਾਹਠ, ਅਤੇ ਨੀਲਾ ਗਿਆਰਾਂ, ਹਰ ਸੌ ਹਿੱਸਿਆਂ ਵਿੱਚੋਂ।', 'ਚਮਕ ਸੈੱਟ ਕਰਨਾ ਪੂਰੇ ਰੰਗ ਨੂੰ ਫਰਕ ਨਾਲ ਉੱਪਰ ਜਾਂ ਹੇਠਾਂ ਖਿਸਕਾਉਂਦਾ ਹੈ, ਫਿਰ ਇਸ ਨੂੰ ਰੇਂਜ ਦੇ ਅੰਦਰ ਵਾਪਸ ਕਲਿੱਪ ਕਰਦਾ ਹੈ, ਇਸ ਦੀ ਰੰਗਤ ਅਤੇ ਸੰਤ੍ਰਿਪਤਾ ਨੂੰ ਓਨਾ ਸਥਿਰ ਰੱਖਦਿਆਂ ਜਿੰਨਾ ਰੇਂਜ ਆਗਿਆ ਦਿੰਦੀ ਹੈ।', 'ਇਸ ਮੋਡ ਲਈ ਕੋਈ ਇੱਕ ਨਿਰਪੱਖ ਰੰਗ ਨਹੀਂ ਹੈ।', 'ਇੱਕ ਉੱਪਰਲੀ ਪਰਤ ਸਿਰਫ਼ ਉੱਥੇ ਕੁਝ ਨਹੀਂ ਬਦਲਦੀ ਜਿੱਥੇ ਇਸ ਦੀ ਆਪਣੀ ਰੰਗਤ ਅਤੇ ਸੰਤ੍ਰਿਪਤਾ ਪਹਿਲਾਂ ਹੀ ਬੈਕਡ੍ਰੌਪ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ, ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ।', 'ਪਰ ਇੱਕ ਵਿਸ਼ੇਸ਼ ਮਾਮਲਾ ਬਿਲਕੁਲ ਸਾਫ਼ ਹੈ: ਉੱਪਰਲੀ ਪਰਤ ਨੂੰ ਸਮਤਲ ਸਲੇਟੀ ਰੰਗੋ, ਅਤੇ ਨਤੀਜਾ ਬੈਕਡ੍ਰੌਪ ਦੀ ਆਪਣੀ ਚਮਕ ਹੈ, ਸਲੇਟੀ ਵਿੱਚ ਖਿੱਚੀ ਗਈ।', 'ਤਸਵੀਰ ਆਪਣੇ ਚਮਕ ਨਕਸ਼ੇ ਵਿੱਚ ਖਾਲੀ ਹੋ ਜਾਂਦੀ ਹੈ — ਇਸ ਦੇ ਮੂਲ ਰੰਗ ਦਾ ਹਰ ਨਿਸ਼ਾਨ ਖਤਮ।'], ['ਇਸ ਲਈ ਸੰਪਾਦਕ ਕਲਰ ਨੂੰ ਕਲਰਾਈਜ਼ ਮੋਡ ਕਹਿੰਦੇ ਹਨ।', 'ਇੱਕ ਮੋਨੋਕ੍ਰੋਮ ਫੋਟੋਗ੍ਰਾਫ਼ ਉੱਤੇ ਇੱਕ ਰੰਗ ਰੱਖੋ, ਅਤੇ ਫੋਟੋਗ੍ਰਾਫ਼ ਦੀ ਰੌਸ਼ਨੀ ਅਤੇ ਪਰਛਾਵਾਂ ਬਿਨਾਂ ਛੂਹੇ ਬਚਦੇ ਹਨ, ਜਦੋਂ ਕਿ ਇਸ ਦੇ ਸਲੇਟੀ ਉੱਪਰਲੀ ਪਰਤ ਦੀ ਰੰਗਤ ਅਤੇ ਸੰਤ੍ਰਿਪਤਾ ਲੈ ਲੈਂਦੇ ਹਨ।', 'ਇੱਕ ਚਿਹਰਾ ਆਪਣੀ ਮਾਡਲਿੰਗ ਰੱਖਦਾ ਹੈ, ਇੱਕ ਅਸਮਾਨ ਆਪਣਾ ਗ੍ਰੇਡੀਐਂਟ ਰੱਖਦਾ ਹੈ — ਸਿਰਫ਼ ਰੰਗ ਚਰਿੱਤਰ ਨਵਾਂ ਹੈ।', 'ਹਿਊ ਨਾਲ ਤੁਲਨਾ ਕਰੋ: ਹਿਊ ਨੇ ਬੈਕਡ੍ਰੌਪ ਦੀ ਸੰਤ੍ਰਿਪਤਾ ਰੱਖੀ ਅਤੇ ਸਿਰਫ਼ ਉੱਪਰਲੀ ਪਰਤ ਦੀ ਰੰਗਤ ਉਧਾਰ ਲਈ।', 'ਕਲਰ ਉਹ ਕਦਮ ਛੱਡ ਦਿੰਦਾ ਹੈ — ਉੱਪਰਲੀ ਪਰਤ ਦੀ ਸੰਤ੍ਰਿਪਤਾ ਇਸ ਦੀ ਰੰਗਤ ਨਾਲ, ਪੂਰੀ ਤਾਕਤ ਨਾਲ, ਪਾਰ ਆਉਂਦੀ ਹੈ।', 'ਇਸ ਲਈ ਕਲਰ ਸਧਾਰਨ ਅਰਥਾਂ ਵਿੱਚ ਨਾ ਗੂੜ੍ਹਾ ਕਰਦਾ ਹੈ ਨਾ ਚਮਕਾਉਂਦਾ ਹੈ: ਨਤੀਜੇ ਦੀ ਚਮਕ ਬਣਤਰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬੈਕਡ੍ਰੌਪ ਦੀ ਹੈ, ਭਾਵੇਂ ਉੱਪਰਲੀ ਪਰਤ ਕਿੰਨੀ ਵੀ ਚਮਕਦਾਰ ਜਾਂ ਗੂੜ੍ਹੀ ਸੀ।'], ['ਇਸ ਵਿੱਚੋਂ ਕੁਝ ਵੀ ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਚੈਨਲ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ।', 'ਚਮਕ ਅਤੇ ਸੰਤ੍ਰਿਪਤਾ ਪੂਰੇ ਰੰਗ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਹਨ — ਇੱਕ ਚੈਨਲ ਨੂੰ ਇਕੱਲਾ ਬਦਲੋ, ਅਤੇ ਤੁਸੀਂ ਤਿੰਨੇ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਇੱਕੋ ਵਾਰ ਬਦਲ ਦਿੱਤੀਆਂ ਹਨ।', 'ਇਹੀ ਗੈਰ-ਵੱਖਰੇਵੇਂ ਦਾ ਮਤਲਬ ਹੈ, ਅਤੇ ਕਲਰ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਪੂਰੇ-ਰੰਗ ਸਹਾਇਕਾਂ ਤੋਂ ਬਣਿਆ ਹੈ।', 'ਫੋਟੋਸ਼ਾਪ, ਵੈੱਬ ਦੀ ਬਲੈਂਡ ਸੂਚੀ, ਅਤੇ ਪੀ ਡੀ ਐਫ਼ ਸਭ ਮੋਡ ਨੂੰ ਰੱਖਦੇ ਹਨ, ਅਤੇ ਫੋਟੋਸ਼ਾਪ ਇਸ ਨੂੰ ਆਪਣੀ ਬੱਤੀ-ਬਿੱਟ ਸੂਚੀ ਵਿੱਚ ਵੀ ਰੱਖਦਾ ਹੈ।', "ਉਹ ਚਮਕ ਭਾਰ ਕਲਾਸਿਕ ਲੂਮਾ ਭਾਰ ਹਨ, ਵਰਕਿੰਗ ਸਪੇਸ ਦੇ ਆਪਣੇ ਚੈਨਲਾਂ 'ਤੇ ਪਰਿਭਾਸ਼ਿਤ, ਇਸ ਲਈ ਰੰਗਾਂ ਦੀ ਉਹੀ ਜੋੜੀ ਇੱਕ ਲੀਨੀਅਰ ਸਪੇਸ ਵਿੱਚ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਮੁੜ ਪ੍ਰਕਾਸ਼ਤ ਹੋ ਸਕਦੀ ਹੈ।", "ਅਤੇ ਕਲਿੱਪਿੰਗ ਕਦਮ ਜ਼ੀਰੋ-ਤੋਂ-ਇੱਕ ਸੰਸਾਰ ਲਈ ਲਿਖਿਆ ਗਿਆ ਸੀ: ਐਚ ਡੀ ਆਰ ਮੁੱਲਾਂ 'ਤੇ ਇਹ ਲਗਾਤਾਰ ਲੱਗਦਾ ਹੈ, ਰੇਂਜ ਤੋਂ ਬਾਹਰ ਰੰਗਾਂ ਨੂੰ ਉਸ ਚਮਕ ਵੱਲ ਵਾਪਸ ਖਿੱਚਦਿਆਂ ਜਿਸ 'ਤੇ ਉਹ ਸੈੱਟ ਕੀਤੇ ਗਏ ਸਨ।", 'ਪਰਿਵਾਰ ਦਾ ਇੱਕ ਮੈਂਬਰ ਅਜੇ ਵੀ ਵਪਾਰ ਨੂੰ ਉਲਟਾ ਚਲਾਉਂਦਾ ਹੈ — ਬੈਕਡ੍ਰੌਪ ਆਪਣਾ ਰੰਗ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਸਿਰਫ਼ ਰੌਸ਼ਨੀ ਉਧਾਰ ਲੈਂਦਾ ਹੈ।', 'ਲੂਮਿਨੋਸਿਟੀ।']]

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
        with open(os.path.join(SUBS, f"color.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "color.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Hue and Saturation, Wearing the Backdrop's Light", 2: 'One Helper, One Special Case', 3: 'The Colorize Mode', 4: 'Whole Colors Only, to the End of the Range'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Color? ({NAMES[lang]})",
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
