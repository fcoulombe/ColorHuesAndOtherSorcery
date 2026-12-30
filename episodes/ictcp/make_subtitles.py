"""Subtitles for the ICtCp episode — What is ICtCp? (Ep126)

Authored Dec 30, 2026. Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian, Brazilian
Portuguese, European Portuguese, Chinese and Punjabi (one label per
language, Portuguese split as the sole exception — the series
pattern). Translations are machine drafts (see the script.<lang>.md
headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus TAIL_PAD —
exactly the way build_umbrella derives them. Sentence windows come
from panels.sentence_windows (ASR word onsets). English chunks are
timed by the measured onset of the first word of each chunk
(panels.chunk_bounds), so the English SRT cues are identical to the
burned portrait .ass cues; other languages split each sentence
window by word share (character share for Chinese).

Outputs: subtitles/ictcp.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/ictcp.en.studio.srt
(English, pre-shifted by the card, for YouTube Studio upload), and
the translated script files script.<lang>.md.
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






FR = [['Depuis des décennies, la vidéo voyage sous forme de YCbCr : un signal de luminosité, appelé luma, plus deux différences de couleur.',
  'Ce compromis a été conçu pour la dynamique standard, où le luma est fabriqué à partir du rouge, du vert et du bleu encodés en gamma.',
  'À la luminosité HDR, dans le large gamut BT.2020, le compromis fuit : ne changez que la couleur d’un pixel, et son luma bouge aussi.',
  'Alors, quand un codec sous-échantillonne ou compresse la couleur, les erreurs de luminosité suivent — les contours scintillent, et les couleurs saturées s’assombrissent ou s’embrasent.',
  'Dolby Laboratories a reconstruit le partage pour la télévision HDR, en partant d’un espace conçu autour de l’œil.',
  'Le résultat, adopté dans BT.2100 en 2016, est ICtCp.'],
 ['La transformation commence là où la vision commence : le RGB linéaire, aux primaires BT.2020, passe par une matrice vers LMS — des signaux modélisés sur les trois types de cônes.',
  'Cette matrice y mélange une diaphonie délibérée de quatre pour cent, réglée pour garder les lignes de teinte constante plus droites.',
  'Ensuite, PQ — SMPTE ST 2084 — ou HLG est appliqué à chaque signal de cône, et non à R, G et B.',
  'Une seconde matrice les fait pivoter vers I, pour l’intensité ; CT, l’axe tritan bleu-jaune ; et CP, l’axe protan rouge-vert.',
  'I vaut exactement une moitié de L′ plus une moitié de M′.',
  'I va de zéro à un ; CT et CP vont de moins un demi à plus un demi — les plages que les codecs attendent déjà.'],
 ['Parce que l’intensité est construite à partir des signaux de cônes, elle détient presque toute la luminosité : changez une couleur en gardant I fixe, et la luminosité bouge à peine.',
  'C’est la luminance quasi constante — la propriété que le luma n’a jamais eue, parce que le luma est une somme pondérée prise après l’encodage gamma.',
  'Le bénéfice apparaît là où la vidéo est comprimée : sous-échantillonnez CT et CP jusqu’au 4:2:0, et la structure de luminosité survit pendant que seule la couleur s’adoucit.',
  'La compression reçoit la même aide, parce que les bits dépensés sur l’intensité achètent du vrai détail au lieu de réparer de la couleur qui a fui dans la luminosité.',
  'Et la forme est familière : comme YCbCr, il prend en charge l’échantillonnage 4:4:4, 4:2:2 et 4:2:0, donc la machinerie de codec existante peut le transporter.'],
 ['La même séparation fabrique une règle : Delta E ITP, tiré de BT.2124.',
  'Réduisez CT de moitié — l’espace ainsi mis à l’échelle est ITP — prenez la distance en ligne droite, et multipliez par sept cent vingt.',
  'Sur cette échelle, une valeur autour de un vaut environ une différence juste perceptible.',
  'En pratique, vous le rencontrerez rarement comme format de diffusion : il n’a pas remplacé YCbCr sur les ondes.',
  'Il vit à l’intérieur des pipelines et de la mesure — et en famille : Dolby Vision Profile 5 transporte un de ses parents, IPTPQc2.',
  'Aucun hasard : ICtCp est IPT reconstruit pour la télévision HDR — le prochain épisode retourne à l’original.']]


ES = [['Durante décadas, el video ha viajado como YCbCr: una señal de brillo, llamada luma, más dos diferencias de color.',
  'Ese pacto fue construido para el rango dinámico estándar, donde el luma se fabrica a partir del rojo, el verde y el azul codificados en gamma.',
  'Con el brillo HDR, en la amplia gama BT.2020, el pacto se filtra: cambia solo el color de un píxel, y su luma también se mueve.',
  'Así, cuando un códec submuestrea o comprime el color, los errores de brillo vienen con él: los bordes tiemblan, y los colores saturados se apagan o se encienden.',
  'Dolby Laboratories reconstruyó la división para la televisión HDR, partiendo de un espacio diseñado alrededor del ojo.',
  'El resultado, adoptado en BT.2100 en 2016, es ICtCp.'],
 ['La transformación empieza donde empieza la visión: el RGB lineal, con primarios BT.2020, pasa por una matriz hacia LMS, señales modeladas según los tres tipos de conos.',
  'Esa matriz mezcla una diafonía deliberada del cuatro por ciento, ajustada para mantener más rectas las líneas de tono constante.',
  'Luego PQ —SMPTE ST 2084— o HLG se aplica a cada señal de cono, no a R, G y B.',
  'Una segunda matriz las gira hacia I, para la intensidad; CT, el eje tritán azul-amarillo; y CP, el eje protán rojo-verde.',
  'I es exactamente una mitad de L′ más una mitad de M′.',
  'I va de cero a uno; CT y CP van de menos un medio a más un medio: los rangos que los códecs ya esperan.'],
 ['Como la intensidad se construye desde las señales de conos, conserva casi todo el brillo: cambia un color manteniendo I fijo, y el brillo apenas se mueve.',
  'Eso es luminancia casi constante, la propiedad que el luma nunca tuvo, porque el luma es una suma ponderada tomada después de la codificación gamma.',
  'El beneficio aparece donde el video se aprieta: submuestrea CT y CP hasta 4:2:0, y la estructura de brillo sobrevive mientras solo el color se suaviza.',
  'La compresión recibe la misma ayuda, porque los bits gastados en intensidad compran detalle real en vez de reparar color que se filtró al brillo.',
  'Y la forma es familiar: como YCbCr, admite muestreo 4:4:4, 4:2:2 y 4:2:0, así que la maquinaria de códecs existente puede transportarlo.'],
 ['La misma separación fabrica una regla: Delta E ITP, de BT.2124.',
  'Escala CT por un medio —el espacio escalado es ITP—, toma la distancia en línea recta y multiplica por setecientos veinte.',
  'En esa escala, un valor alrededor de uno es aproximadamente una diferencia apenas perceptible.',
  'En la práctica rara vez lo encontrarás como formato de emisión: no reemplazó a YCbCr en el aire.',
  'Vive dentro de los flujos de trabajo y de la medición, y en familia: Dolby Vision Profile 5 lleva un pariente suyo, IPTPQc2.',
  'No es casualidad: ICtCp es IPT reconstruido para la televisión HDR; el próximo episodio vuelve al original.']]


IT = [['Da decenni il video viaggia come YCbCr: un segnale di luminosità, chiamato luma, più due differenze di colore.',
  'Quel patto fu costruito per la gamma dinamica standard, dove il luma è ricavato da rosso, verde e blu codificati in gamma.',
  'Alla luminosità HDR, nell’ampio gamut BT.2020, il patto perde: cambia solo il colore di un pixel, e anche il suo luma si muove.',
  'Così, quando un codec sottocampiona o comprime il colore, gli errori di luminosità lo seguono — i bordi tremolano, e i colori saturi si spengono o si accendono.',
  'Dolby Laboratories ha ricostruito la divisione per la televisione HDR, partendo da uno spazio progettato intorno all’occhio.',
  'Il risultato, adottato in BT.2100 nel 2016, è ICtCp.'],
 ['La trasformazione inizia dove inizia la visione: l’RGB lineare, con primari BT.2020, passa attraverso una matrice in LMS — segnali modellati sui tre tipi di coni.',
  'Quella matrice mescola una diafonia deliberata del quattro per cento, regolata per mantenere più dritte le linee di tinta costante.',
  'Poi PQ — SMPTE ST 2084 — o HLG viene applicato a ogni segnale di cono, non a R, G e B.',
  'Una seconda matrice li ruota in I, per l’intensità; CT, l’asse tritano blu-giallo; e CP, l’asse protano rosso-verde.',
  'I è esattamente una metà di L′ più una metà di M′.',
  'I va da zero a uno; CT e CP vanno da meno un mezzo a più un mezzo — gli intervalli che i codec già si aspettano.'],
 ['Poiché l’intensità è costruita dai segnali dei coni, trattiene quasi tutta la luminosità: cambia un colore tenendo I fisso, e la luminosità si muove appena.',
  'È la luminanza quasi costante — la proprietà che il luma non ha mai avuto, perché il luma è una somma pesata presa dopo la codifica gamma.',
  'Il vantaggio appare dove il video viene schiacciato: sottocampiona CT e CP fino al 4:2:0, e la struttura di luminosità sopravvive mentre solo il colore si ammorbidisce.',
  'La compressione riceve lo stesso aiuto, perché i bit spesi sull’intensità comprano dettaglio vero invece di riparare colore filtrato nella luminosità.',
  'E la forma è familiare: come YCbCr, supporta il campionamento 4:4:4, 4:2:2 e 4:2:0, così i codec esistenti possono trasportarlo.'],
 ['La stessa separazione crea un righello: Delta E ITP, da BT.2124.',
  'Scala CT di un mezzo — lo spazio scalato è ITP — prendi la distanza in linea retta e moltiplica per settecentoventi.',
  'Su quella scala, un valore intorno a uno è circa una differenza appena percettibile.',
  'In pratica lo incontrerai raramente come formato di trasmissione: non ha sostituito YCbCr in onda.',
  'Vive dentro le pipeline e la misurazione — e in famiglia: Dolby Vision Profile 5 trasporta un suo parente, IPTPQc2.',
  'Non è un caso: ICtCp è IPT ricostruito per la televisione HDR — il prossimo episodio torna all’originale.']]


PT_BR = [['Há décadas, o vídeo viaja como YCbCr: um sinal de brilho, chamado luma, mais duas diferenças de cor.',
  'Esse acordo foi construído para a faixa dinâmica padrão, onde o luma é feito a partir do vermelho, do verde e do azul codificados em gama.',
  'No brilho HDR, na ampla gama BT.2020, o acordo vaza: mude apenas a cor de um pixel, e o luma dele também se move.',
  'Então, quando um codec subamostra ou comprime a cor, os erros de brilho vão junto — as bordas tremem, e as cores saturadas apagam ou estouram.',
  'A Dolby Laboratories reconstruiu a divisão para a televisão HDR, partindo de um espaço projetado em torno do olho.',
  'O resultado, adotado no BT.2100 em 2016, é o ICtCp.'],
 ['A transformação começa onde a visão começa: o RGB linear, com primárias BT.2020, passa por uma matriz para LMS — sinais modelados nos três tipos de cones.',
  'Essa matriz mistura uma diafonia deliberada de quatro por cento, ajustada para manter as linhas de matiz constante mais retas.',
  'Depois, PQ — SMPTE ST 2084 — ou HLG é aplicado a cada sinal de cone, não a R, G e B.',
  'Uma segunda matriz os gira para I, de intensidade; CT, o eixo tritã azul-amarelo; e CP, o eixo protã vermelho-verde.',
  'I é exatamente uma metade de L′ mais uma metade de M′.',
  'I vai de zero a um; CT e CP vão de menos meio a mais meio — as faixas que os codecs já esperam.'],
 ['Como a intensidade é construída a partir dos sinais dos cones, ela guarda quase todo o brilho: mude uma cor mantendo I fixo, e o brilho mal se move.',
  'Isso é luminância quase constante — a propriedade que o luma nunca teve, porque o luma é uma soma ponderada feita depois da codificação gama.',
  'O retorno aparece onde o vídeo é apertado: subamostre CT e CP até 4:2:0, e a estrutura de brilho sobrevive enquanto só a cor suaviza.',
  'A compressão recebe a mesma ajuda, porque os bits gastos em intensidade compram detalhe real em vez de consertar cor que vazou para o brilho.',
  'E o formato é familiar: como o YCbCr, ele suporta amostragem 4:4:4, 4:2:2 e 4:2:0, então a maquinaria de codecs existente pode carregá-lo.'],
 ['A mesma separação cria uma régua: Delta E ITP, do BT.2124.',
  'Escale CT por meio — o espaço escalado é o ITP — pegue a distância em linha reta e multiplique por setecentos e vinte.',
  'Nessa escala, um valor em torno de um é aproximadamente uma diferença apenas perceptível.',
  'Na prática, você raramente vai encontrá-lo como formato de transmissão: ele não substituiu o YCbCr no ar.',
  'Ele vive dentro de pipelines e de medição — e em família: o Dolby Vision Profile 5 carrega um parente dele, o IPTPQc2.',
  'Não é acidente: o ICtCp é o IPT reconstruído para a televisão HDR — o próximo episódio volta ao original.']]


PT_PT = [['Há décadas que o vídeo viaja como YCbCr: um sinal de brilho, chamado luma, mais duas diferenças de cor.',
  'Esse compromisso foi construído para a gama dinâmica padrão, onde o luma é feito a partir do vermelho, do verde e do azul codificados em gama.',
  'No brilho HDR, na ampla gama BT.2020, o compromisso tem fugas: altere apenas a cor de um píxel, e o seu luma também se move.',
  'Assim, quando um codec subamostra ou comprime a cor, os erros de brilho seguem com ela — os contornos tremem, e as cores saturadas escurecem ou inflamam.',
  'A Dolby Laboratories reconstruiu a divisão para a televisão HDR, a partir de um espaço concebido em torno do olho.',
  'O resultado, adotado no BT.2100 em 2016, é o ICtCp.'],
 ['A transformação começa onde a visão começa: o RGB linear, com primárias BT.2020, passa por uma matriz para LMS — sinais modelados nos três tipos de cones.',
  'Essa matriz mistura uma diafonia deliberada de quatro por cento, afinada para manter as linhas de matiz constante mais direitas.',
  'Depois, PQ — SMPTE ST 2084 — ou HLG é aplicado a cada sinal de cone, e não a R, G e B.',
  'Uma segunda matriz roda-os para I, de intensidade; CT, o eixo tritão azul-amarelo; e CP, o eixo protão vermelho-verde.',
  'I é exatamente uma metade de L′ mais uma metade de M′.',
  'I vai de zero a um; CT e CP vão de menos meio a mais meio — os intervalos que os codecs já esperam.'],
 ['Como a intensidade é construída a partir dos sinais dos cones, guarda quase todo o brilho: altere uma cor mantendo I fixo, e o brilho mal se move.',
  'Isso é luminância quase constante — a propriedade que o luma nunca teve, porque o luma é uma soma ponderada feita depois da codificação gama.',
  'O retorno aparece onde o vídeo é apertado: subamostre CT e CP até 4:2:0, e a estrutura de brilho sobrevive enquanto só a cor suaviza.',
  'A compressão recebe a mesma ajuda, porque os bits gastos em intensidade compram detalhe real em vez de reparar cor que fugiu para o brilho.',
  'E a forma é familiar: tal como o YCbCr, suporta amostragem 4:4:4, 4:2:2 e 4:2:0, logo a maquinaria de codecs existente pode transportá-lo.'],
 ['A mesma separação cria uma régua: Delta E ITP, do BT.2124.',
  'Escale CT por meio — o espaço escalado é o ITP — tome a distância em linha reta e multiplique por setecentos e vinte.',
  'Nessa escala, um valor à volta de um é aproximadamente uma diferença apenas perceptível.',
  'Na prática, raramente o encontrará como formato de emissão: não substituiu o YCbCr no ar.',
  'Vive dentro de pipelines e da medição — e em família: o Dolby Vision Profile 5 transporta um parente seu, o IPTPQc2.',
  'Não é acidente: o ICtCp é o IPT reconstruído para a televisão HDR — o próximo episódio regressa ao original.']]


ZH = [['几十年来,视频一直以YCbCr的形式传输:一个称为luma的亮度信号,加上两个色差信号。',
  '这套办法是为标准动态范围设计的,其中的luma由经过伽马编码的红、绿、蓝制成。',
  '在HDR亮度下,在宽广的BT.2020色域中,这套办法会泄漏:只改变一个像素的颜色,它的luma也会跟着动。',
  '所以当编解码器对颜色进行子采样或压缩时,亮度误差会随之而来——边缘闪烁,饱和的颜色变暗或爆亮。',
  'Dolby实验室从一个围绕眼睛设计的空间出发,为HDR电视重建了这种分离。',
  '其结果在2016年被纳入BT.2100,就是ICtCp。'],
 ['变换从视觉开始的地方开始:采用BT.2020原色的线性RGB,通过一个矩阵进入LMS——按三种视锥细胞类型建模的信号。',
  '该矩阵混入了刻意的百分之四串扰,经调校以使恒定色调线更直。',
  '然后把PQ——SMPTE ST 2084——或HLG应用于每个视锥信号,而不是应用于R、G和B。',
  '第二个矩阵把它们旋转成三个新信号:I,表示强度;CT,表示蓝黄tritan轴;CP,表示红绿protan轴。',
  'I恰好等于L′的一半加上M′的一半。',
  'I的范围从零到一;CT和CP的范围从负二分之一到正二分之一——正是编解码器已经预期的范围。'],
 ['由于强度由视锥信号构成,它几乎承载了全部亮度:固定I而改变一种颜色,亮度几乎不动。',
  '这就是近恒定亮度——luma从未具备的特性,因为luma是伽马编码之后取的加权和。',
  '回报出现在视频被挤压的地方:把CT和CP子采样到4:2:0,亮度结构得以保留,只有颜色变柔和。',
  '压缩也得到同样的帮助,因为花在强度上的比特买到的是真实细节,而不是修复泄漏进亮度的颜色。',
  '而且它的形状很熟悉:和YCbCr一样,它支持4:4:4、4:2:2和4:2:0采样,所以现有的编解码器机制可以承载它。'],
 ['同样的分离也造出一把尺子:Delta E ITP,出自BT.2124。',
  '先把CT缩放一半——缩放后的空间就是ITP——再取直线距离,乘以七百二十。',
  '在这个尺度上,一左右的数值大约等于一个恰可察觉的差异。',
  '在实践中,你很少会把它作为广播格式遇到:它并没有在广播中取代YCbCr。',
  '它生活在流水线和质量测量之中——也在家族之中:Dolby Vision Profile 5携带它的一个亲戚,IPTPQc2。',
  '这并非偶然:ICtCp是为HDR电视重建的IPT——下一集将回到它的源头。']]


PA = [['ਦਹਾਕਿਆਂ ਤੋਂ, ਵੀਡੀਓ YCbCr ਵਜੋਂ ਸਫ਼ਰ ਕਰਦਾ ਆਇਆ ਹੈ: ਇੱਕ ਚਮਕ ਸਿਗਨਲ, ਜਿਸ ਨੂੰ luma ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਦੋ ਰੰਗ ਫ਼ਰਕ।',
  'ਇਹ ਸੌਦਾ ਮਿਆਰੀ ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਲਈ ਬਣਾਇਆ ਗਿਆ ਸੀ, ਜਿੱਥੇ luma ਗਾਮਾ-ਏਨਕੋਡ ਕੀਤੇ ਲਾਲ, ਹਰੇ ਅਤੇ ਨੀਲੇ ਤੋਂ ਬਣਦਾ ਹੈ।',
  "HDR ਚਮਕ 'ਤੇ, ਵਿਸ਼ਾਲ BT.2020 ਗੈਮਟ ਵਿੱਚ, ਇਹ ਸੌਦਾ ਲੀਕ ਕਰਦਾ ਹੈ: ਸਿਰਫ਼ ਇੱਕ ਪਿਕਸਲ ਦਾ ਰੰਗ ਬਦਲੋ, ਅਤੇ ਉਸ ਦਾ luma ਵੀ ਹਿੱਲਦਾ ਹੈ।",
  'ਇਸ ਲਈ ਜਦੋਂ ਕੋਈ ਕੋਡੈਕ ਰੰਗ ਨੂੰ ਸਬਸੈਂਪਲ ਜਾਂ ਕੰਪ੍ਰੈਸ ਕਰਦਾ ਹੈ, ਤਾਂ ਚਮਕ ਦੀਆਂ ਗਲਤੀਆਂ ਨਾਲ ਆ ਜਾਂਦੀਆਂ ਹਨ — ਕਿਨਾਰੇ ਝਿਲਮਿਲਾਉਂਦੇ ਹਨ, ਅਤੇ ਸੰਤ੍ਰਿਪਤ ਰੰਗ ਮੱਧਮ ਪੈਂਦੇ ਜਾਂ ਭੜਕ ਉੱਠਦੇ ਹਨ।',
  'Dolby Laboratories ਨੇ HDR ਟੈਲੀਵਿਜ਼ਨ ਲਈ ਇਸ ਵੰਡ ਨੂੰ ਮੁੜ ਬਣਾਇਆ, ਇੱਕ ਅਜਿਹੇ ਸਪੇਸ ਤੋਂ ਸ਼ੁਰੂ ਕਰਕੇ ਜੋ ਅੱਖ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਡਿਜ਼ਾਈਨ ਕੀਤਾ ਗਿਆ ਸੀ।',
  'ਨਤੀਜਾ, ਜੋ 2016 ਵਿੱਚ BT.2100 ਵਿੱਚ ਅਪਣਾਇਆ ਗਿਆ, ICtCp ਹੈ।'],
 ["ਇਹ ਤਬਦੀਲੀ ਉੱਥੋਂ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ ਜਿੱਥੋਂ ਦ੍ਰਿਸ਼ਟੀ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ: BT.2020 ਪ੍ਰਾਇਮਰੀਆਂ ਵਾਲਾ ਲੀਨੀਅਰ RGB ਇੱਕ ਮੈਟ੍ਰਿਕਸ ਰਾਹੀਂ LMS ਵਿੱਚ ਜਾਂਦਾ ਹੈ — ਤਿੰਨ ਕੋਨ ਕਿਸਮਾਂ 'ਤੇ ਮਾਡਲ ਕੀਤੇ ਸਿਗਨਲ।",
  'ਉਹ ਮੈਟ੍ਰਿਕਸ ਜਾਣਬੁੱਝ ਕੇ ਚਾਰ ਪ੍ਰਤੀਸ਼ਤ ਕ੍ਰਾਸਟਾਕ ਮਿਲਾਉਂਦਾ ਹੈ, ਜੋ ਸਥਿਰ ਰੰਗਤ ਵਾਲੀਆਂ ਲਕੀਰਾਂ ਨੂੰ ਸਿੱਧਾ ਰੱਖਣ ਲਈ ਟਿਊਨ ਕੀਤਾ ਗਿਆ ਹੈ।',
  "ਫਿਰ PQ — SMPTE ST 2084 — ਜਾਂ HLG ਹਰ ਕੋਨ ਸਿਗਨਲ 'ਤੇ ਲਾਗੂ ਹੁੰਦਾ ਹੈ, R, G ਅਤੇ B 'ਤੇ ਨਹੀਂ।",
  'ਦੂਜਾ ਮੈਟ੍ਰਿਕਸ ਉਨ੍ਹਾਂ ਨੂੰ ਤਿੰਨ ਨਵੇਂ ਸਿਗਨਲਾਂ ਵਿੱਚ ਘੁੰਮਾਉਂਦਾ ਹੈ: I, ਤੀਬਰਤਾ ਲਈ; CT, ਨੀਲਾ-ਪੀਲਾ ਟ੍ਰਾਈਟਨ ਧੁਰਾ; ਅਤੇ CP, ਲਾਲ-ਹਰਾ ਪ੍ਰੋਟਨ ਧੁਰਾ।',
  'I ਬਿਲਕੁਲ L′ ਦੇ ਅੱਧੇ ਅਤੇ M′ ਦੇ ਅੱਧੇ ਦੇ ਬਰਾਬਰ ਹੈ।',
  'I ਜ਼ੀਰੋ ਤੋਂ ਇੱਕ ਤੱਕ ਜਾਂਦਾ ਹੈ; CT ਅਤੇ CP ਘਟਾਓ ਅੱਧੇ ਤੋਂ ਜੋੜ ਅੱਧੇ ਤੱਕ ਜਾਂਦੇ ਹਨ — ਉਹੀ ਰੇਂਜਾਂ ਜਿਨ੍ਹਾਂ ਦੀ ਕੋਡੈਕ ਪਹਿਲਾਂ ਤੋਂ ਉਮੀਦ ਕਰਦੇ ਹਨ।'],
 ['ਕਿਉਂਕਿ ਤੀਬਰਤਾ ਕੋਨ ਸਿਗਨਲਾਂ ਤੋਂ ਬਣੀ ਹੈ, ਇਹ ਲਗਭਗ ਸਾਰੀ ਚਮਕ ਸਾਂਭਦੀ ਹੈ: I ਨੂੰ ਸਥਿਰ ਰੱਖ ਕੇ ਰੰਗ ਬਦਲੋ, ਅਤੇ ਚਮਕ ਮੁਸ਼ਕਿਲ ਨਾਲ ਹਿੱਲਦੀ ਹੈ।',
  'ਇਹ ਨੇੜੇ-ਸਥਿਰ ਲੂਮੀਨੈਂਸ ਹੈ — ਉਹ ਗੁਣ ਜੋ luma ਕੋਲ ਕਦੇ ਨਹੀਂ ਸੀ, ਕਿਉਂਕਿ luma ਗਾਮਾ ਏਨਕੋਡਿੰਗ ਤੋਂ ਬਾਅਦ ਲਿਆ ਗਿਆ ਇੱਕ ਭਾਰਤ ਜੋੜ ਹੈ।',
  'ਫਾਇਦਾ ਉੱਥੇ ਦਿਖਦਾ ਹੈ ਜਿੱਥੇ ਵੀਡੀਓ ਨਿਚੋੜਿਆ ਜਾਂਦਾ ਹੈ: CT ਅਤੇ CP ਨੂੰ 4:2:0 ਤੱਕ ਸਬਸੈਂਪਲ ਕਰੋ, ਅਤੇ ਚਮਕ ਦਾ ਢਾਂਚਾ ਬਚਿਆ ਰਹਿੰਦਾ ਹੈ ਜਦੋਂ ਕਿ ਸਿਰਫ਼ ਰੰਗ ਨਰਮ ਹੁੰਦਾ ਹੈ।',
  "ਕੰਪ੍ਰੈਸ਼ਨ ਨੂੰ ਵੀ ਉਹੀ ਮਦਦ ਮਿਲਦੀ ਹੈ, ਕਿਉਂਕਿ ਤੀਬਰਤਾ 'ਤੇ ਖਰਚੇ ਬਿੱਟ ਅਸਲ ਵੇਰਵਾ ਖਰੀਦਦੇ ਹਨ, ਚਮਕ ਵਿੱਚ ਲੀਕ ਹੋਏ ਰੰਗ ਦੀ ਮੁਰੰਮਤ ਨਹੀਂ।",
  'ਅਤੇ ਆਕਾਰ ਜਾਣਿਆ-ਪਛਾਣਿਆ ਹੈ: YCbCr ਵਾਂਗ, ਇਹ 4:4:4, 4:2:2 ਅਤੇ 4:2:0 ਸੈਂਪਲਿੰਗ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਮੌਜੂਦਾ ਕੋਡੈਕ ਮਸ਼ੀਨਰੀ ਇਸ ਨੂੰ ਲੈ ਜਾ ਸਕਦੀ ਹੈ।'],
 ['ਉਹੀ ਵੰਡ ਇੱਕ ਪੈਮਾਨਾ ਬਣਾਉਂਦੀ ਹੈ: Delta E ITP, BT.2124 ਤੋਂ।',
  'CT ਨੂੰ ਅੱਧੇ ਨਾਲ ਸਕੇਲ ਕਰੋ — ਸਕੇਲ ਕੀਤਾ ਸਪੇਸ ITP ਹੈ — ਸਿੱਧੀ-ਲਕੀਰ ਦੂਰੀ ਲਓ, ਅਤੇ ਸੱਤ ਸੌ ਵੀਹ ਨਾਲ ਗੁਣਾ ਕਰੋ।',
  "ਉਸ ਪੈਮਾਨੇ 'ਤੇ, ਇੱਕ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਦਾ ਮੁੱਲ ਲਗਭਗ ਇੱਕ ਮੁਸ਼ਕਿਲ ਨਾਲ ਦਿਖਣਯੋਗ ਫ਼ਰਕ ਹੈ।",
  "ਅਮਲ ਵਿੱਚ ਤੁਸੀਂ ਇਸ ਨੂੰ ਪ੍ਰਸਾਰਣ ਫਾਰਮੈਟ ਵਜੋਂ ਘੱਟ ਹੀ ਮਿਲੋਗੇ: ਇਸ ਨੇ ਹਵਾ 'ਤੇ YCbCr ਦੀ ਥਾਂ ਨਹੀਂ ਲਈ।",
  'ਇਹ ਪਾਈਪਲਾਈਨਾਂ ਅਤੇ ਮਾਪ ਅੰਦਰ ਰਹਿੰਦਾ ਹੈ — ਅਤੇ ਪਰਿਵਾਰ ਵਿੱਚ: Dolby Vision Profile 5 ਇਸ ਦਾ ਇੱਕ ਰਿਸ਼ਤੇਦਾਰ, IPTPQc2, ਲੈ ਕੇ ਚੱਲਦਾ ਹੈ।',
  'ਕੋਈ ਇਤਫ਼ਾਕ ਨਹੀਂ: ICtCp HDR ਟੈਲੀਵਿਜ਼ਨ ਲਈ ਮੁੜ ਬਣਾਇਆ IPT ਹੈ — ਅਗਲਾ ਐਪੀਸੋਡ ਮੂਲ ਵੱਲ ਵਾਪਸ ਜਾਂਦਾ ਹੈ।']]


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
        with open(os.path.join(SUBS, f"ictcp.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "ictcp.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'When HDR Broke YCbCr', 2: 'Cones First, Then the Curve', 3: 'Intensity That Stays Put', 4: 'A Ruler Built In'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is ICtCp? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 21, 2026) — native-speaker review recommended before publishing.",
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
