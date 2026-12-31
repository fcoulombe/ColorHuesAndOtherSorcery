"""Subtitles for the Luminosity episode — What is Luminosity?

Created Dec 30, 2026, with the episode (Ep153 of the 172-episode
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

Outputs: subtitles/luminosity.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/luminosity.en.studio.srt (English, pre-shifted by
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


# Luminosity (Ep153) subtitle translations — sentence-aligned
# to the English beats (5/6/6/7). Machine drafts for owner review.
FR = [["Color habillait la lumière de l'arrière-plan de la teinte et de la saturation du calque supérieur.", 'Luminosity est son miroir exact.', "Cette fois, l'arrière-plan garde tout ce qui le fait lui-même — sa teinte et sa saturation restent exactement où elles étaient.", 'Seule sa luminosité est remplacée, prise entière du calque supérieur.', "La spécification du W 3 C le construit en un seul mouvement : prenez la couleur d'arrière-plan exactement telle qu'elle est, et réglez sa luminosité sur celle du calque supérieur."], ['Les mêmes aides font le travail : la luminosité pèse la couleur entière — le rouge compte trente, le vert cinquante-neuf, et le bleu onze, sur chaque centaine de parts.', "Régler la luminosité fait glisser la couleur d'arrière-plan vers le haut ou le bas de la différence entre les deux mesures.", "Puis l'étape de clippage ramène le résultat dans la gamme, en gardant sa teinte et sa saturation aussi stables que la gamme le permet.", "Il n'y a, encore une fois, pas de couleur neutre unique.", "Un calque supérieur ne change rien seulement là où sa luminosité égale déjà celle de l'arrière-plan, pixel par pixel.", "Et le cas spécial propre le prouve : un calque supérieur qui est la propre carte de luminosité de l'arrière-plan — sa luminosité, dessinée en gris — laisse l'image complètement inchangée."], ["À quoi sert le mode, c'est l'échange qui laisse la couleur tranquille.", "Posez la structure de luminosité d'une image sur une autre, et les ombres de la seconde s'approfondissent et ses lumières se soulèvent, tandis que chaque teinte reste dans sa propre famille.", "La luminosité est entièrement celle du calque supérieur; le caractère de couleur est entièrement celui de l'arrière-plan.", "C'est pourquoi les éditeurs l'atteignent quand un mouvement ne doit pas décaler la teinte : un calque de netteté ou de tonalité peut prêter son motif de lumière et d'ombre sans prêter ses couleurs.", "Comme Color, il n'assombrit ni n'éclaircit au sens simple — il transplante un composant, et garde les deux autres.", "Là où le calque supérieur est plus clair, le résultat s'éclaircit; là où il est plus sombre, le résultat s'assombrit — la carte décide, pixel par pixel."], ['Cela ne peut pas se faire un canal à la fois, pour la même raison que son miroir : la luminosité est une propriété de la couleur entière.', 'Luminosity ferme la famille de quatre : Hue, Saturation, Color et Luminosity découpent une couleur en teinte, saturation et luminosité, et se passent les pièces entre les calques.', 'Photoshop, la liste de fusion du web, et P D F portent tous le mode, et Photoshop le garde aussi dans sa liste trente-deux bits.', "Ces poids sont les poids de luminance classiques, définis sur les propres canaux de l'espace de travail, donc la transplantation est calculée sur l'encodage que le pipeline lui remet.", "Et l'étape de clippage suppose toujours un monde de zéro à un : sur les valeurs H D R, elle s'engage constamment, ramenant les couleurs rééclairées vers la luminosité qui leur a été réglée.", "La famille complète, l'atlas retourne à l'étagère des classiques — aux deux modes les plus anciens de tous.", 'Multiply.']]
ES = [['Color vestía la luz del fondo con el tono y la saturación de la capa superior.', 'Luminosity es su espejo exacto.', 'Esta vez el fondo conserva todo lo que lo hace él mismo — su tono y su saturación se quedan exactamente donde estaban.', 'Solo su luminosidad es reemplazada, tomada entera de la capa superior.', 'La especificación del W 3 C lo construye en un solo movimiento: toma el color del fondo exactamente como es, y ajusta su luminosidad a la de la capa superior.'], ['Los mismos auxiliares hacen el trabajo: la luminosidad pesa el color entero — el rojo cuenta treinta, el verde cincuenta y nueve, y el azul once, de cada cien partes.', 'Ajustar la luminosidad desliza el color del fondo hacia arriba o hacia abajo por la diferencia entre las dos mediciones.', 'Luego el paso de recorte trae el resultado de vuelta dentro del rango, manteniendo su tono y su saturación tan estables como el rango permite.', 'No hay, de nuevo, un solo color neutro.', 'Una capa superior no cambia nada solo donde su luminosidad ya iguala a la del fondo, píxel por píxel.', 'Y el caso especial limpio lo prueba: una capa superior que es el propio mapa de luminosidad del fondo — su brillo, dibujado como gris — deja la imagen completamente sin cambios.'], ['Para qué sirve el modo es el intercambio que deja el color en paz.', 'Pon la estructura de brillo de una imagen sobre otra, y las sombras de la segunda se profundizan y sus luces se levantan, mientras cada tono se queda en su propia familia.', 'El brillo es enteramente de la capa superior; el carácter de color es enteramente del fondo.', 'Por eso los editores lo alcanzan cuando un movimiento no debe desplazar el tono: una capa de enfoque o de tonificación puede prestar su patrón de luz y sombra sin prestar sus colores.', 'Como Color, ni oscurece ni aclara en el sentido simple — trasplanta un componente, y guarda los otros dos.', 'Donde la capa superior es más brillante, el resultado se aclara; donde es más oscura, el resultado se oscurece — el mapa decide, píxel por píxel.'], ['No puede hacerse un canal a la vez, por la misma razón que su espejo: la luminosidad es una propiedad del color entero.', 'Luminosity cierra la familia de cuatro: Hue, Saturation, Color y Luminosity tallan un color en tono, saturación y luminosidad, y se pasan las piezas entre capas.', 'Photoshop, la lista de fusión de la web, y P D F llevan todos el modo, y Photoshop lo mantiene también en su lista de treinta y dos bits.', 'Esos pesos son los pesos de luma clásicos, definidos sobre los propios canales del espacio de trabajo, así que el trasplante se calcula sobre la codificación que el pipeline le entregue.', 'Y el paso de recorte aún supone un mundo de cero a uno: sobre valores H D R se activa constantemente, trayendo los colores reiluminados de vuelta hacia la luminosidad a la que fueron ajustados.', 'Con la familia completa, el atlas vuelve al estante de los clásicos — a los dos modos más antiguos de todos.', 'Multiply.']]
IT = [['Color vestiva la luce dello sfondo con la tinta e la saturazione del livello superiore.', 'Luminosity è il suo specchio esatto.', 'Questa volta lo sfondo tiene tutto ciò che lo rende sé stesso — la sua tinta e la sua saturazione restano esattamente dove erano.', 'Solo la sua luminosità viene sostituita, presa intera dal livello superiore.', "La specifica del W 3 C lo costruisce in una sola mossa: prendi il colore dello sfondo esattamente com'è, e imposta la sua luminosità su quella del livello superiore."], ["Gli stessi ausiliari fanno il lavoro: la luminosità pesa l'intero colore — il rosso conta trenta, il verde cinquantanove, e il blu undici, su ogni cento parti.", 'Impostare la luminosità fa scorrere il colore dello sfondo su o giù della differenza tra le due misure.', "Poi il passo di ritaglio riporta il risultato dentro l'intervallo, tenendo la sua tinta e la sua saturazione stabili quanto l'intervallo consente.", 'Non esiste, di nuovo, un singolo colore neutro.', 'Un livello superiore non cambia nulla solo dove la sua luminosità eguaglia già quella dello sfondo, pixel per pixel.', "E il caso speciale pulito lo prova: un livello superiore che è la mappa di luminosità stessa dello sfondo — la sua luminosità, disegnata in grigio — lascia l'immagine completamente invariata."], ['A cosa serve il modo è lo scambio che lascia il colore in pace.', "Posa la struttura di luminosità di un'immagine su un'altra, e le ombre della seconda si approfondiscono e le sue luci si sollevano, mentre ogni tinta resta nella sua famiglia.", 'La luminosità è interamente del livello superiore; il carattere di colore è interamente dello sfondo.', 'Ecco perché gli editor lo raggiungono quando una mossa non deve spostare la tinta: un livello di nitidezza o di tonalità può prestare il suo motivo di luce e ombra senza prestare i suoi colori.', 'Come Color, non scurisce né schiarisce nel senso semplice — trapianta un componente, e custodisce gli altri due.', 'Dove il livello superiore è più chiaro, il risultato si schiarisce; dove è più scuro, il risultato si scurisce — la mappa decide, pixel per pixel.'], ["Non può essere fatto un canale alla volta, per la stessa ragione del suo specchio: la luminosità è una proprietà dell'intero colore.", 'Luminosity chiude la famiglia di quattro: Hue, Saturation, Color e Luminosity ritagliano un colore in tinta, saturazione e luminosità, e si passano i pezzi tra i livelli.', 'Photoshop, la lista di fusione del web, e P D F portano tutti il modo, e Photoshop lo mantiene anche nella sua lista a trentadue bit.', 'Quei pesi sono i classici pesi di luma, definiti sui canali propri dello spazio di lavoro, così il trapianto è calcolato su qualunque codifica il pipeline gli consegni.', 'E il passo di ritaglio suppone ancora un mondo da zero a uno: sui valori H D R si attiva costantemente, riportando i colori riaccesi verso la luminosità a cui erano stati impostati.', "Con la famiglia completa, l'atlante torna allo scaffale dei classici — ai due modi più antichi di tutti.", 'Multiply.']]
PT_BR = [['Color vestia a luz do fundo com o tom e a saturação da camada superior.', 'Luminosity é seu espelho exato.', 'Desta vez o fundo mantém tudo o que o torna ele mesmo — seu tom e sua saturação ficam exatamente onde estavam.', 'Apenas sua luminosidade é substituída, tomada inteira da camada superior.', 'A especificação do W 3 C o constrói em um único movimento: pegue a cor do fundo exatamente como ela é, e ajuste sua luminosidade para a da camada superior.'], ['Os mesmos auxiliares fazem o trabalho: a luminosidade pesa a cor inteira — o vermelho conta trinta, o verde cinquenta e nove, e o azul onze, de cada cem partes.', 'Ajustar a luminosidade desliza a cor do fundo para cima ou para baixo pela diferença entre as duas medidas.', 'Depois a etapa de recorte traz o resultado de volta para dentro da faixa, mantendo seu tom e sua saturação tão estáveis quanto a faixa permite.', 'Não há, novamente, uma única cor neutra.', 'Uma camada superior não muda nada apenas onde sua luminosidade já iguala a do fundo, pixel por pixel.', 'E o caso especial limpo o prova: uma camada superior que é o próprio mapa de luminosidade do fundo — seu brilho, desenhado como cinza — deixa a imagem completamente inalterada.'], ['Para que o modo serve é a troca que deixa a cor em paz.', 'Coloque a estrutura de brilho de uma imagem sobre outra, e as sombras da segunda se aprofundam e suas luzes se levantam, enquanto cada tom permanece em sua própria família.', 'O brilho é inteiramente da camada superior; o caráter de cor é inteiramente do fundo.', 'É por isso que os editores o alcançam quando um movimento não deve deslocar o tom: uma camada de nitidez ou de tonificação pode emprestar seu padrão de luz e sombra sem emprestar suas cores.', 'Como Color, ele nem escurece nem clareia no sentido simples — transplanta um componente, e guarda os outros dois.', 'Onde a camada superior é mais brilhante, o resultado clareia; onde é mais escura, o resultado escurece — o mapa decide, pixel por pixel.'], ['Não pode ser feito um canal de cada vez, pela mesma razão que seu espelho: a luminosidade é uma propriedade da cor inteira.', 'Luminosity fecha a família de quatro: Hue, Saturation, Color e Luminosity esculpem uma cor em tom, saturação e luminosidade, e passam as peças entre camadas.', 'Photoshop, a lista de mesclagem da web, e P D F carregam todos o modo, e o Photoshop o mantém também em sua lista de trinta e dois bits.', 'Esses pesos são os pesos clássicos de luma, definidos nos próprios canais do espaço de trabalho, então o transplante é calculado sobre qualquer codificação que o pipeline lhe entregue.', 'E a etapa de recorte ainda supõe um mundo de zero a um: em valores H D R ela se ativa constantemente, puxando cores reiluminadas de volta para a luminosidade para a qual foram ajustadas.', 'Com a família completa, o atlas volta à prateleira dos clássicos — aos dois modos mais antigos de todos.', 'Multiply.']]
PT_PT = [['Color vestia a luz do fundo com a tonalidade e a saturação da camada de cima.', 'Luminosity é o seu espelho exacto.', 'Desta vez o fundo mantém tudo o que o torna ele próprio — a sua tonalidade e a sua saturação ficam exactamente onde estavam.', 'Apenas a sua luminosidade é substituída, tomada inteira da camada de cima.', 'A especificação do W 3 C constrói-o num só movimento: tome-se a cor do fundo exactamente como ela é, e ajuste-se a sua luminosidade para a da camada de cima.'], ['Os mesmos auxiliares fazem o trabalho: a luminosidade pesa a cor inteira — o vermelho conta trinta, o verde cinquenta e nove, e o azul onze, em cada cem partes.', 'Ajustar a luminosidade faz deslizar a cor do fundo para cima ou para baixo pela diferença entre as duas medidas.', 'Depois o passo de recorte traz o resultado de volta para dentro da gama, mantendo a sua tonalidade e a sua saturação tão estáveis quanto a gama permite.', 'Não há, outra vez, uma única cor neutra.', 'Uma camada de cima não muda nada apenas onde a sua luminosidade já iguala a do fundo, píxel a píxel.', 'E o caso especial limpo prova-o: uma camada de cima que é o próprio mapa de luminosidade do fundo — o seu brilho, desenhado em cinzento — deixa a imagem completamente inalterada.'], ['Para que serve o modo é a troca que deixa a cor em paz.', 'Ponha-se a estrutura de brilho de uma imagem sobre outra, e as sombras da segunda aprofundam-se e as suas luzes levantam-se, enquanto cada tonalidade fica na sua própria família.', 'O brilho é inteiramente da camada de cima; o carácter de cor é inteiramente do fundo.', 'É por isso que os editores vão buscá-lo quando um movimento não deve deslocar a tonalidade: uma camada de nitidez ou de tonalidade pode emprestar o seu padrão de luz e sombra sem emprestar as suas cores.', 'Como Color, nem escurece nem aclara no sentido simples — transplanta um componente, e guarda os outros dois.', 'Onde a camada de cima é mais brilhante, o resultado aclara; onde é mais escura, o resultado escurece — o mapa decide, píxel a píxel.'], ['Não pode ser feito um canal de cada vez, pela mesma razão que o seu espelho: a luminosidade é uma propriedade da cor inteira.', 'Luminosity fecha a família de quatro: Hue, Saturation, Color e Luminosity esculpem uma cor em tonalidade, saturação e luminosidade, e passam as peças entre camadas.', 'O Photoshop, a lista de mistura da web, e P D F têm todos o modo, e o Photoshop mantém-no também na sua lista de trinta e dois bits.', 'Esses pesos são os pesos clássicos de luma, definidos nos canais próprios do espaço de trabalho, por isso o transplante é calculado sobre qualquer codificação que a conduta lhe entregue.', 'E o passo de recorte ainda supõe um mundo de zero a um: em valores H D R activa-se constantemente, puxando cores reiluminadas de volta para a luminosidade para que foram ajustadas.', 'Com a família completa, o atlas volta à prateleira dos clássicos — aos dois modos mais antigos de todos.', 'Multiply.']]
ZH = [['颜色把顶层的色相和饱和度穿在背景的光上。', '亮度是它精确的镜像。', '这一次背景保持使它成为它自己的一切——它的色相和饱和度恰好留在原处。', '只有它的亮度被替换,整个取自顶层。', 'W 3 C 规范用一步构建它:完全按原样取背景颜色,并把它的亮度设为顶层的亮度。'], ['同样的辅助函数完成这项工作:亮度称量整个颜色——红色计三十,绿色计五十九,蓝色计十一,以每一百份计。', '设置亮度把背景颜色按两次测量之间的差值上移或下移。', '然后裁剪步骤把结果拉回范围内,尽可能稳定地保持它的色相和饱和度。', '同样,没有单一的中性色。', '顶层只有在它的亮度已经等于背景的亮度的地方才什么都不改变,逐像素地。', '而那个干净的特殊情形证明了它:一个顶层是背景自己的亮度图——它的亮度,以灰色绘制——让画面完全不变。'], ['这个模式的用途是那场让颜色安然无恙的交换。', '把一张图片的亮度结构铺在另一张上,第二张图片的阴影加深、高光提升,而每一种色相都留在它自己的家族中。', '亮度完全是顶层的;色彩性格完全是背景的。', '这就是为什么编辑者在某个动作不能改变色相时选用它:一个锐化或调色图层可以借出它的明暗图案,而不借出它的颜色。', '和颜色一样,它在简单意义上既不变暗也不变亮——它移植一个分量,并守护另外两个。', '顶层较亮的地方,结果变亮;较暗的地方,结果变暗——由图决定,逐像素地。'], ['它不能一次一个通道地完成,原因和它的镜像相同:亮度是整个颜色的属性。', '亮度关闭了四口之家:色相、饱和度、颜色和亮度把一种颜色雕刻成色相、饱和度和亮度,并在图层之间传递这些碎片。', 'Photoshop、网络的混合列表和 P D F 都带有它,Photoshop 也把它保留在它的三十二位列表中。', '那些权重是经典的亮度权重,定义在工作空间自己的通道上,所以这场移植在流程交给它的任何编码上计算。', '而裁剪步骤仍然假设一个零到一的世界:在 H D R 数值上它不断启动,把重新照亮的颜色拉回它们被设定的亮度。', '家族完整之后,图集转回经典货架——回到所有模式中最古老的两个。', '乘法。']]
PA = [['ਕਲਰ ਨੇ ਬੈਕਡ੍ਰੌਪ ਦੀ ਰੌਸ਼ਨੀ ਨੂੰ ਉੱਪਰਲੀ ਪਰਤ ਦੀ ਰੰਗਤ ਅਤੇ ਸੰਤ੍ਰਿਪਤਾ ਪਹਿਨਾਈ।', 'ਲੂਮਿਨੋਸਿਟੀ ਇਸ ਦਾ ਸਹੀ ਸ਼ੀਸ਼ਾ ਹੈ।', 'ਇਸ ਵਾਰ ਬੈਕਡ੍ਰੌਪ ਉਹ ਸਭ ਰੱਖਦਾ ਹੈ ਜੋ ਇਸ ਨੂੰ ਇਹ ਬਣਾਉਂਦਾ ਹੈ — ਇਸ ਦੀ ਰੰਗਤ ਅਤੇ ਇਸ ਦੀ ਸੰਤ੍ਰਿਪਤਾ ਬਿਲਕੁਲ ਉੱਥੇ ਰਹਿੰਦੀ ਹੈ ਜਿੱਥੇ ਉਹ ਸਨ।', 'ਸਿਰਫ਼ ਇਸ ਦੀ ਚਮਕ ਬਦਲੀ ਜਾਂਦੀ ਹੈ, ਉੱਪਰਲੀ ਪਰਤ ਤੋਂ ਪੂਰੀ ਲਈ ਗਈ।', "ਡਬਲਯੂ 3 ਸੀ ਨਿਰਧਾਰਨ ਇਸ ਨੂੰ ਇੱਕ ਚਾਲ ਵਿੱਚ ਬਣਾਉਂਦਾ ਹੈ: ਬੈਕਡ੍ਰੌਪ ਰੰਗ ਨੂੰ ਬਿਲਕੁਲ ਜਿਵੇਂ ਹੈ ਲਓ, ਅਤੇ ਇਸ ਦੀ ਚਮਕ ਉੱਪਰਲੀ ਪਰਤ ਦੀ ਚਮਕ 'ਤੇ ਸੈੱਟ ਕਰੋ।"], ['ਉਹੀ ਸਹਾਇਕ ਕੰਮ ਕਰਦੇ ਹਨ: ਚਮਕ ਪੂਰੇ ਰੰਗ ਨੂੰ ਤੋਲਦੀ ਹੈ — ਲਾਲ ਤੀਹ ਗਿਣਦਾ ਹੈ, ਹਰਾ ਉਨਾਹਠ, ਅਤੇ ਨੀਲਾ ਗਿਆਰਾਂ, ਹਰ ਸੌ ਹਿੱਸਿਆਂ ਵਿੱਚੋਂ।', 'ਚਮਕ ਸੈੱਟ ਕਰਨਾ ਬੈਕਡ੍ਰੌਪ ਰੰਗ ਨੂੰ ਦੋ ਮਾਪਾਂ ਦੇ ਫਰਕ ਨਾਲ ਉੱਪਰ ਜਾਂ ਹੇਠਾਂ ਖਿਸਕਾਉਂਦਾ ਹੈ।', 'ਫਿਰ ਕਲਿੱਪਿੰਗ ਕਦਮ ਨਤੀਜੇ ਨੂੰ ਰੇਂਜ ਦੇ ਅੰਦਰ ਵਾਪਸ ਖਿੱਚਦਾ ਹੈ, ਇਸ ਦੀ ਰੰਗਤ ਅਤੇ ਸੰਤ੍ਰਿਪਤਾ ਨੂੰ ਓਨਾ ਸਥਿਰ ਰੱਖਦਿਆਂ ਜਿੰਨਾ ਰੇਂਜ ਆਗਿਆ ਦਿੰਦੀ ਹੈ।', 'ਦੁਬਾਰਾ, ਕੋਈ ਇੱਕ ਨਿਰਪੱਖ ਰੰਗ ਨਹੀਂ ਹੈ।', 'ਇੱਕ ਉੱਪਰਲੀ ਪਰਤ ਸਿਰਫ਼ ਉੱਥੇ ਕੁਝ ਨਹੀਂ ਬਦਲਦੀ ਜਿੱਥੇ ਇਸ ਦੀ ਚਮਕ ਪਹਿਲਾਂ ਹੀ ਬੈਕਡ੍ਰੌਪ ਦੀ ਚਮਕ ਦੇ ਬਰਾਬਰ ਹੈ, ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ।', 'ਅਤੇ ਸਾਫ਼ ਵਿਸ਼ੇਸ਼ ਮਾਮਲਾ ਇਸ ਨੂੰ ਸਾਬਤ ਕਰਦਾ ਹੈ: ਇੱਕ ਉੱਪਰਲੀ ਪਰਤ ਜੋ ਬੈਕਡ੍ਰੌਪ ਦਾ ਆਪਣਾ ਚਮਕ ਨਕਸ਼ਾ ਹੈ — ਇਸ ਦੀ ਚਮਕ, ਸਲੇਟੀ ਵਿੱਚ ਖਿੱਚੀ ਗਈ — ਤਸਵੀਰ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬਿਨਾਂ ਬਦਲੇ ਛੱਡ ਦਿੰਦੀ ਹੈ।'], ['ਮੋਡ ਕਿਸ ਲਈ ਹੈ, ਉਹ ਅਦਲਾ-ਬਦਲੀ ਹੈ ਜੋ ਰੰਗ ਨੂੰ ਇਕੱਲਾ ਛੱਡਦੀ ਹੈ।', "ਇੱਕ ਤਸਵੀਰ ਦੀ ਚਮਕ ਬਣਤਰ ਦੂਜੀ 'ਤੇ ਰੱਖੋ, ਅਤੇ ਦੂਜੀ ਤਸਵੀਰ ਦੇ ਪਰਛਾਵੇਂ ਗੂੜ੍ਹੇ ਹੁੰਦੇ ਹਨ ਅਤੇ ਇਸ ਦੀਆਂ ਹਾਈਲਾਈਟਾਂ ਉੱਠਦੀਆਂ ਹਨ, ਜਦੋਂ ਕਿ ਹਰ ਰੰਗਤ ਆਪਣੇ ਪਰਿਵਾਰ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ।", 'ਚਮਕ ਪੂਰੀ ਤਰ੍ਹਾਂ ਉੱਪਰਲੀ ਪਰਤ ਦੀ ਹੈ; ਰੰਗ ਚਰਿੱਤਰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬੈਕਡ੍ਰੌਪ ਦਾ ਹੈ।', 'ਇਸ ਲਈ ਸੰਪਾਦਕ ਇਸ ਤੱਕ ਪਹੁੰਚਦੇ ਹਨ ਜਦੋਂ ਇੱਕ ਚਾਲ ਨੇ ਰੰਗਤ ਨਹੀਂ ਬਦਲਣੀ: ਇੱਕ ਤਿੱਖਾ ਕਰਨ ਵਾਲੀ ਜਾਂ ਟੋਨਿੰਗ ਪਰਤ ਆਪਣਾ ਰੌਸ਼ਨੀ ਅਤੇ ਹਨੇਰਾ ਪੈਟਰਨ ਉਧਾਰ ਦੇ ਸਕਦੀ ਹੈ, ਆਪਣੇ ਰੰਗ ਉਧਾਰ ਦਿੱਤੇ ਬਿਨਾਂ।', 'ਕਲਰ ਵਾਂਗ, ਇਹ ਸਧਾਰਨ ਅਰਥਾਂ ਵਿੱਚ ਨਾ ਗੂੜ੍ਹਾ ਕਰਦਾ ਹੈ ਨਾ ਚਮਕਾਉਂਦਾ ਹੈ — ਇਹ ਇੱਕ ਹਿੱਸਾ ਟ੍ਰਾਂਸਪਲਾਂਟ ਕਰਦਾ ਹੈ, ਅਤੇ ਬਾਕੀ ਦੋ ਦੀ ਰਾਖੀ ਕਰਦਾ ਹੈ।', 'ਜਿੱਥੇ ਉੱਪਰਲੀ ਪਰਤ ਚਮਕਦਾਰ ਹੈ, ਨਤੀਜਾ ਚਮਕਦਾ ਹੈ; ਜਿੱਥੇ ਇਹ ਗੂੜ੍ਹੀ ਹੈ, ਨਤੀਜਾ ਗੂੜ੍ਹਾ ਹੁੰਦਾ ਹੈ — ਨਕਸ਼ਾ ਫੈਸਲਾ ਕਰਦਾ ਹੈ, ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ।'], ['ਇਹ ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਚੈਨਲ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ, ਉਸੇ ਕਾਰਨ ਕਰਕੇ ਜੋ ਇਸ ਦੇ ਸ਼ੀਸ਼ੇ ਦਾ ਹੈ: ਚਮਕ ਪੂਰੇ ਰੰਗ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ।', 'ਲੂਮਿਨੋਸਿਟੀ ਚਾਰਾਂ ਦੇ ਪਰਿਵਾਰ ਨੂੰ ਬੰਦ ਕਰਦੀ ਹੈ: ਹਿਊ, ਸੈਚੂਰੇਸ਼ਨ, ਕਲਰ ਅਤੇ ਲੂਮਿਨੋਸਿਟੀ ਇੱਕ ਰੰਗ ਨੂੰ ਰੰਗਤ, ਸੰਤ੍ਰਿਪਤਾ ਅਤੇ ਚਮਕ ਵਿੱਚ ਵੰਡਦੇ ਹਨ, ਅਤੇ ਟੁਕੜੇ ਪਰਤਾਂ ਵਿਚਕਾਰ ਸੌਂਪਦੇ ਹਨ।', 'ਫੋਟੋਸ਼ਾਪ, ਵੈੱਬ ਦੀ ਬਲੈਂਡ ਸੂਚੀ, ਅਤੇ ਪੀ ਡੀ ਐਫ਼ ਸਭ ਇਸ ਨੂੰ ਰੱਖਦੇ ਹਨ, ਅਤੇ ਫੋਟੋਸ਼ਾਪ ਇਸ ਨੂੰ ਆਪਣੀ ਬੱਤੀ-ਬਿੱਟ ਸੂਚੀ ਵਿੱਚ ਵੀ ਰੱਖਦਾ ਹੈ।', "ਉਹ ਭਾਰ ਕਲਾਸਿਕ ਲੂਮਾ ਭਾਰ ਹਨ, ਵਰਕਿੰਗ ਸਪੇਸ ਦੇ ਆਪਣੇ ਚੈਨਲਾਂ 'ਤੇ ਪਰਿਭਾਸ਼ਿਤ, ਇਸ ਲਈ ਟ੍ਰਾਂਸਪਲਾਂਟ ਉਸ ਏਨਕੋਡਿੰਗ 'ਤੇ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ ਜੋ ਪਾਈਪਲਾਈਨ ਇਸ ਨੂੰ ਸੌਂਪਦੀ ਹੈ।", "ਅਤੇ ਕਲਿੱਪਿੰਗ ਕਦਮ ਅਜੇ ਵੀ ਜ਼ੀਰੋ-ਤੋਂ-ਇੱਕ ਸੰਸਾਰ ਮੰਨਦਾ ਹੈ: ਐਚ ਡੀ ਆਰ ਮੁੱਲਾਂ 'ਤੇ ਇਹ ਲਗਾਤਾਰ ਲੱਗਦਾ ਹੈ, ਮੁੜ ਪ੍ਰਕਾਸ਼ਤ ਰੰਗਾਂ ਨੂੰ ਉਸ ਚਮਕ ਵੱਲ ਵਾਪਸ ਖਿੱਚਦਿਆਂ ਜਿਸ 'ਤੇ ਉਹ ਸੈੱਟ ਕੀਤੇ ਗਏ ਸਨ।", 'ਪਰਿਵਾਰ ਪੂਰਾ ਹੋਣ ਨਾਲ, ਐਟਲਸ ਕਲਾਸਿਕਸ ਸ਼ੈਲਫ ਵੱਲ ਮੁੜਦਾ ਹੈ — ਸਭ ਤੋਂ ਪੁਰਾਣੇ ਦੋ ਮੋਡਾਂ ਵੱਲ।', 'ਮਲਟੀਪਲਾਈ।']]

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
        with open(os.path.join(SUBS, f"luminosity.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "luminosity.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Backdrop's Color, the Top Layer's Light", 2: 'One Measurement Swapped, Nothing Else', 3: 'Brightness Borrowed, Color Kept', 4: 'The Family Complete'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Luminosity? ({NAMES[lang]})",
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
