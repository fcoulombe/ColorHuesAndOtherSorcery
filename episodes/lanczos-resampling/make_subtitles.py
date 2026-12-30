"""Subtitles for the episode — What is Mitchell Filtering?
(Ep102, Filtering section).

Created Dec 26, 2026, with the episode. Eight languages: the
English track plus sentence-aligned translations in French,
Spanish, Italian, Brazilian Portuguese, European Portuguese,
Chinese and Punjabi (one label per language, Portuguese
split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers).

Terminology: the filter names (Mitchell, Catmull-Rom,
B-spline) and the parameters B and C stay untranslated in
every language; "texture unit", "weighted sum" and "ringing"
follow the Filtering section's existing tables' renderings.
pt-BR and pt-PT are genuinely different texts (Brazilian vs
European vocabulary and verb forms throughout), never aliased.

Timing model (identical to the neighbours): segment
durations are computed ANALYTICALLY from the fitted
Umbrella takes plus TAIL_PAD — exactly the way
build_umbrella derives them. Sentence windows come from
panels.sentence_windows (ASR word onsets). English chunks
are timed by the measured onset of the first word of each
chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages
split each sentence window by word share (character share
for Chinese).

Outputs: subtitles/lanczos-resampling.<lang>.srt
for the eight languages (timed against the PLAIN cut;
join_umbrella shifts them by the intro-card duration when
embedding) plus
subtitles/lanczos-resampling.en.studio.srt
(English, pre-shifted by the card, for YouTube Studio
upload), and the translated script files script.<lang>.md.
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



FR = [['Il existe un filtre de reconstruction parfait.', "Si les échantillons ont gardé tout ce qui est plus lent que la moitié de la fréquence d'échantillonnage, une courbe reconstruit le signal exactement : le sinc — sinus de pi x sur pi x — une ondulation sans fin de lobes qui rétrécissent.", "Posez une copie sur chaque échantillon, mise à l'échelle de sa valeur, additionnez-les, et le signal d'origine réapparaît entre les échantillons.", 'Toute cette section a dépensé cette perfection : la tente, les cubiques — chaque filtre un substitut moins cher du sinc.', 'Le sinc lui-même est inutilisable pour une raison : il ne finit jamais.', "Ses lobes décroissent si lentement que chaque pixel de sortie exigerait chaque échantillon de l'image, à chaque fois.", "La perfection a besoin d'une fenêtre."], ['La fenêtre est un second sinc.', "Multipliez le sinc par un autre sinc, étiré — positif au centre, passant par zéro exactement a échantillons plus loin — et le produit garde la forme du vrai sinc à l'intérieur, et vaut exactement zéro à l'extérieur.", "L'étirement, a, est le seul choix, et c'est un petit entier.", "A égal à deux garde le lobe central et un lobe négatif de chaque côté : une courbe large de quatre échantillons, seize échantillons sous chaque pixel d'une image.", 'A égal à trois garde un lobe de plus de chaque côté : six échantillons de large, trente-six sous un pixel.', "Les deux portent le nom de Cornelius Lanczos, dont c'est la fenêtre — et les deux traversent les échantillons sans les toucher, car le noyau vaut zéro à chaque échantillon entier sauf au centre : une sortie qui tombe sur une entrée la copie."], ['Les lobes négatifs sont le produit et le prix.', 'Ce sont eux qui permettent à Lanczos de garder le détail que les cubiques dissolvent : réduit au tiers, le mur de lierre garde quatre cinquièmes de son détail fin sous deux lobes — et tout, et même davantage, sous trois.', "Mais un poids négatif peut pousser une valeur reconstruite sous l'échantillon le plus sombre à côté, ou au-dessus du plus clair : sur ce bord de toit, trois lobes plongent de trois et demi pour cent sous l'échantillon le plus sombre lu.", "C'est le ringing, et les vrais outils le ramènent dans l'intervalle.", "Réduire coûte plus cher aussi : réduisez par trois, et le noyau s'étire trois fois — l'empreinte à deux lobes sous chaque pixel de sortie passe de seize échantillons à cent quarante-quatre.", 'En mille neuf cent quatre-vingt-dix, les tables de Turkowski ont trouvé Lanczos gardant plus de la bande passante que tout sauf le filtre boîte, et coupant plus de la bande arrêtée que tout sauf un gaussien — trois lobes au plus près de la forme idéale.'], ["Le domaine l'a gardé.", "Des expériences chez Ampex en mille neuf cent soixante-dix-neuf, rapportées par Turkowski, avaient trouvé le sinc fenêtré de Lanczos le meilleur compromis d'aliasing, de netteté et de ringing minimal parmi les filtres essayés.", 'Réduisez une photographie dans ImageMagick sans choisir de filtre, et Lanczos est le choix par défaut.', 'Le scaler de FFmpeg le propose par son nom, sa largeur un paramètre réglé à trois par défaut.', "Sur la carte graphique, il tourne comme un shader : mpv l'utilise pour scaler — et quand AMD a bâti l'upscaler de FidelityFX Super Resolution, son noyau a commencé comme une approximation du Lanczos à deux lobes, clampé à l'intervalle du voisinage contre le ringing.", "L'unité de texture ne peut toujours pas se le permettre.", 'Tout ce qui a un budget le peut.', "Ce que l'échantillonnage a jeté avant tout filtre a un nom — et il ouvre le prochain épisode : l'aliasing."]]

ES = [['Existe un filtro de reconstrucción perfecto.', 'Si las muestras guardaron todo lo más lento que la mitad de la frecuencia de muestreo, una curva reconstruye la señal exactamente: el sinc — seno de pi x sobre pi x — una ondulación infinita de lóbulos que se encogen.', 'Coloca una copia en cada muestra, escalada por su valor, súmalas todas, y la señal original reaparece entre las muestras.', 'Toda esta sección ha ido gastando esa perfección: la tienda, las cúbicas — cada filtro un sustituto más barato del sinc.', 'El sinc en sí es inutilizable por una razón: nunca termina.', 'Sus lóbulos decaen tan despacio que cada píxel de salida necesitaría cada muestra de la imagen, cada vez.', 'La perfección necesita una ventana.'], ['La ventana es un segundo sinc.', 'Multiplica el sinc por otro sinc, estirado — positivo en el centro, cruzando cero exactamente a muestras de distancia — y el producto conserva la forma del sinc verdadero dentro, y es exactamente cero fuera.', 'El estiramiento, a, es la única elección, y es un entero pequeño.', 'A igual a dos conserva el lóbulo central y un lóbulo negativo a cada lado: una curva de cuatro muestras de ancho, dieciséis muestras bajo cada píxel de una imagen.', 'A igual a tres conserva un lóbulo más a cada lado: seis muestras de ancho, treinta y seis bajo un píxel.', 'Ambos llevan el nombre de Cornelius Lanczos, cuya ventana es esta — y ambos atraviesan las muestras sin tocarlas, porque el kernel es cero en cada muestra entera salvo el centro: una salida que cae sobre una entrada la copia.'], ['Los lóbulos negativos son el producto y el precio.', 'Son lo que permite a Lanczos conservar el detalle que las cúbicas disuelven: reducida a un tercio, la pared de hiedra conserva cuatro quintos de su detalle fino bajo dos lóbulos — y todo, y algo más, bajo tres.', 'Pero un peso negativo puede empujar un valor reconstruido por debajo de la muestra más oscura a su lado, o por encima de la más brillante: en este borde de tejado, tres lóbulos caen un tres y medio por ciento bajo la muestra más oscura leída.', 'Eso es ringing, y las herramientas reales lo limitan de vuelta al rango.', 'Reducir también cuesta más: reduce por tres, y el kernel se estira el triple — la huella de dos lóbulos bajo cada píxel de salida crece de dieciséis muestras a ciento cuarenta y cuatro.', 'En mil novecientos noventa, las tablas de Turkowski encontraron a Lanczos conservando más de la banda pasante que todo salvo el filtro caja, y cortando más de la banda rechazada que todo salvo una gaussiana — tres lóbulos lo más cerca de la forma ideal.'], ['El campo lo conservó.', 'Experimentos en Ampex en mil novecientos setenta y nueve, reportados por Turkowski, ya habían encontrado el sinc con ventana de Lanczos el mejor compromiso de aliasing, nitidez y ringing mínimo de los filtros probados.', 'Reduce una fotografía en ImageMagick sin elegir un filtro, y Lanczos es el predeterminado al que recurre.', 'El scaler de FFmpeg lo ofrece por su nombre, su ancho un parámetro con valor tres por defecto.', 'En la tarjeta gráfica corre como un shader: mpv escala con él — y cuando AMD construyó el upscaler de FidelityFX Super Resolution, su kernel empezó como una aproximación al Lanczos de dos lóbulos, limitado al rango del propio vecindario contra el ringing.', 'La unidad de texturas todavía no puede permitírselo.', 'Todo lo que tiene presupuesto puede.', 'Lo que el muestreo descartó antes de que corriera cualquier filtro tiene un nombre — y abre el próximo episodio: el aliasing.']]

IT = [['Esiste un filtro di ricostruzione perfetto.', "Se i campioni hanno conservato tutto ciò che è più lento di metà della frequenza di campionamento, una curva ricostruisce il segnale esattamente: il sinc — seno di pi x su pi x — un'increspatura infinita di lobi che si restringono.", 'Posa una copia su ogni campione, scalata dal suo valore, sommale tutte, e il segnale originale riappare tra i campioni.', 'Tutta questa sezione ha speso quella perfezione: la tenda, le cubiche — ogni filtro un sostituto più economico del sinc.', 'Il sinc stesso è inutilizzabile per una ragione: non finisce mai.', "I suoi lobi decadono così lentamente che ogni pixel di uscita richiederebbe ogni campione dell'immagine, ogni volta.", 'La perfezione ha bisogno di una finestra.'], ['La finestra è un secondo sinc.', 'Moltiplica il sinc per un altro sinc, allungato — positivo al centro, zero esattamente a campioni di distanza — e il prodotto mantiene la forma del vero sinc dentro, ed è esattamente zero fuori.', "L'allungamento, a, è l'unica scelta, ed è un piccolo intero.", "A uguale a due mantiene il lobo centrale e un lobo negativo per lato: una curva larga quattro campioni, sedici campioni sotto ogni pixel di un'immagine.", 'A uguale a tre mantiene un lobo in più per lato: larga sei campioni, trentasei sotto un pixel.', "Entrambi portano il nome di Cornelius Lanczos, di cui è la finestra — ed entrambi attraversano i campioni intatti, perché il kernel è zero a ogni campione intero tranne il centro: un'uscita che cade su un ingresso lo copia."], ['I lobi negativi sono il prodotto e il prezzo.', "Sono ciò che permette a Lanczos di conservare il dettaglio che le cubiche dissolvono: ridotto a un terzo, il muro d'edera conserva quattro quinti del suo dettaglio fine sotto due lobi — e tutto, e anche di più, sotto tre.", 'Ma un peso negativo può spingere un valore ricostruito sotto il campione più scuro accanto, o sopra il più chiaro: su questo bordo del tetto, tre lobi scendono del tre e mezzo per cento sotto il campione più scuro letto.', "È il ringing, e gli strumenti reali lo riportano nell'intervallo.", "Ridurre costa di più, anche: riduci di tre, e il kernel si allunga del triplo — l'impronta a due lobi sotto ogni pixel di uscita cresce da sedici campioni a centoquarantaquattro.", 'Nel mille novecento novanta, le tabelle di Turkowski trovarono Lanczos conservare più banda passante di tutto tranne il filtro box, e tagliare più banda arrestata di tutto tranne una gaussiana — tre lobi i più vicini alla forma ideale.'], ['Il campo lo ha tenuto.', 'Esperimenti alla Ampex nel mille novecento settantanove, riportati da Turkowski, avevano trovato il sinc finestrato di Lanczos il miglior compromesso di aliasing, nitidezza e ringing minimo tra i filtri provati.', 'Riduci una fotografia in ImageMagick senza scegliere un filtro, e Lanczos è il predefinito a cui ricorre.', 'Lo scaler di FFmpeg lo offre per nome, la sua larghezza un parametro con tre come predefinito.', "Sulla scheda grafica gira come uno shader: mpv scala con lui — e quando AMD ha costruito l'upscaler di FidelityFX Super Resolution, il suo kernel è nato come un'approssimazione del Lanczos a due lobi, limitato all'intervallo del vicinato contro il ringing.", "L'unità texture non può ancora permetterselo.", 'Tutto ciò che ha un budget può.', "Ciò che il campionamento ha buttato via prima di qualsiasi filtro ha un nome — e apre il prossimo episodio: l'aliasing."]]

PT_BR = [['Existe um filtro de reconstrução perfeito.', 'Se as amostras guardaram tudo o que é mais lento que a metade da taxa de amostragem, uma curva reconstrói o sinal exatamente: o sinc — seno de pi x sobre pi x — uma ondulação infinita de lóbulos que encolhem.', 'Coloque uma cópia em cada amostra, escalada pelo seu valor, some tudo, e o sinal original reaparece entre as amostras.', 'Esta seção inteira vem gastando essa perfeição: a tenda, as cúbicas — cada filtro um substituto mais barato do sinc.', 'O sinc em si é inutilizável por um motivo: ele nunca termina.', 'Seus lóbulos decaem tão devagar que cada pixel de saída precisaria de cada amostra da imagem, toda vez.', 'A perfeição precisa de uma janela.'], ['A janela é um segundo sinc.', 'Multiplique o sinc por outro sinc, esticado — positivo no centro, cruzando zero exatamente a amostras de distância — e o produto mantém a forma do sinc verdadeiro por dentro, e é exatamente zero por fora.', 'O esticamento, a, é a única escolha, e é um inteiro pequeno.', 'A igual a dois mantém o lóbulo central e um lóbulo negativo de cada lado: uma curva de quatro amostras de largura, dezesseis amostras sob cada pixel de uma imagem.', 'A igual a três mantém um lóbulo a mais de cada lado: seis amostras de largura, trinta e seis sob um pixel.', 'Ambos levam o nome de Cornelius Lanczos, cuja janela é esta — e ambos passam pelas amostras intocados, porque o kernel é zero em cada amostra inteira exceto o centro: uma saída que cai sobre uma entrada a copia.'], ['Os lóbulos negativos são o produto e o preço.', 'São eles que permitem ao Lanczos guardar o detalhe que as cúbicas dissolvem: reduzida a um terço, a parede de hera guarda quatro quintos do seu detalhe fino sob dois lóbulos — e tudo, e ainda mais, sob três.', 'Mas um peso negativo pode empurrar um valor reconstruído para abaixo da amostra mais escura ao lado, ou acima da mais clara: nesta borda de telhado, três lóbulos mergulham três e meio por cento abaixo da amostra mais escura lida.', 'Isso é ringing, e as ferramentas de verdade o prendem de volta ao intervalo.', 'Reduzir custa mais também: reduza por três, e o kernel estica o triplo — a pegada de dois lóbulos sob cada pixel de saída cresce de dezesseis amostras para cento e quarenta e quatro.', 'Em mil novecentos e noventa, as tabelas de Turkowski acharam o Lanczos guardando mais da banda passante do que tudo exceto o filtro caixa, e cortando mais da banda rejeitada do que tudo exceto uma gaussiana — três lóbulos os mais próximos da forma ideal.'], ['O campo o manteve.', 'Experimentos na Ampex em mil novecentos e setenta e nove, relatados por Turkowski, já tinham achado o sinc janelado de Lanczos o melhor compromisso de aliasing, nitidez e ringing mínimo dos filtros testados.', 'Reduza uma fotografia no ImageMagick sem escolher um filtro, e o Lanczos é o padrão que ele usa.', 'O scaler do FFmpeg o oferece pelo nome, sua largura um parâmetro com três como padrão.', 'Na placa de vídeo ele roda como um shader: o mpv escala com ele — e quando a AMD construiu o upscaler do FidelityFX Super Resolution, seu kernel começou como uma aproximação do Lanczos de dois lóbulos, preso ao intervalo da própria vizinhança contra o ringing.', 'A unidade de textura ainda não pode pagar por ele.', 'Tudo o que tem orçamento pode.', 'O que a amostragem jogou fora antes de qualquer filtro rodar tem um nome — e ele abre o próximo episódio: o aliasing.']]

PT_PT = [['Há um filtro de reconstrução perfeito.', 'Se as amostras conservaram tudo o que é mais lento do que metade da frequência de amostragem, uma só curva reconstrói o sinal com exatidão: o sinc — seno de pi x sobre pi x — uma ondulação sem fim de lóbulos cada vez mais pequenos.', 'Ponha uma cópia em cada amostra, escalada pelo respetivo valor, some-as todas, e o sinal original reaparece entre as amostras.', 'Esta secção tem vindo a gastar essa perfeição: a tenda, as cúbicas — cada filtro um substituto mais barato do sinc.', 'O sinc, só por si, é inutilizável por uma razão: nunca termina.', 'Os seus lóbulos decaem tão lentamente que cada pixel de saída exigiria cada amostra da imagem, sempre.', 'A perfeição precisa de uma janela.'], ['A janela é um segundo sinc.', 'Multiplique o sinc por outro sinc, esticado — positivo no centro, a anular-se exatamente a a amostras de distância — e o produto conserva, por dentro, a forma do sinc verdadeiro, sendo exatamente zero por fora.', 'O esticamento, a, é um inteiro pequeno, e é a única escolha.', 'A igual a dois conserva o lóbulo central e um lóbulo negativo de cada lado: uma curva com quatro amostras de largura, dezasseis amostras sob cada pixel de uma imagem.', 'A igual a três conserva mais um lóbulo de cada lado: seis amostras de largura, trinta e seis sob um pixel.', 'Ambos têm o nome de Cornelius Lanczos, cuja janela é esta — e ambos atravessam as amostras sem as alterar, porque o núcleo é zero em cada amostra inteira exceto no centro: uma saída que coincida com uma entrada copia-a.'], ['Os lóbulos negativos são o produto e o preço.', 'São eles que permitem ao Lanczos conservar o detalhe que as cúbicas dissolvem: reduzida a um terço, a parede de hera conserva quatro quintos do seu detalhe fino sob dois lóbulos — e tudo, e ainda mais, sob três.', 'Mas um peso negativo pode empurrar um valor reconstruído para baixo da amostra mais escura ao lado, ou para cima da mais clara: nesta aresta do telhado, três lóbulos descem três e meio por cento abaixo da amostra mais escura lida.', 'Isso é ringing, e as ferramentas reais fixam-no de volta ao intervalo.', 'Reduzir também custa mais: reduza por três, e o núcleo estica o triplo — a pegada de dois lóbulos sob cada pixel de saída cresce de dezasseis amostras para cento e quarenta e quatro.', 'Em mil novecentos e noventa, as tabelas de Turkowski concluíram que o Lanczos conserva mais da banda passante do que tudo exceto o filtro caixa, e corta mais da banda de rejeição do que tudo exceto uma gaussiana — três lóbulos os mais próximos da forma ideal.'], ['O campo manteve-o.', 'Experiências na Ampex em mil novecentos e setenta e nove, relatadas por Turkowski, já tinham considerado o sinc com janela de Lanczos o melhor compromisso de aliasing, nitidez e ringing mínimo entre os filtros testados.', 'Reduza uma fotografia no ImageMagick sem escolher filtro, e o Lanczos é a predefinição a que ele recorre.', 'O scaler do FFmpeg oferece-o pelo nome, com a largura como parâmetro predefinido em três.', 'Na placa gráfica corre como um shader: o mpv escala com ele — e quando a AMD construiu o upscaler do FidelityFX Super Resolution, o seu núcleo começou como uma aproximação ao Lanczos de dois lóbulos, fixado ao intervalo da própria vizinhança contra o ringing.', 'A unidade de textura continua sem poder pagá-lo.', 'Tudo o que dispõe de orçamento pode.', 'Aquilo que a amostragem deitou fora antes de qualquer filtro tem um nome — e abre o episódio seguinte: o aliasing.']]

ZH = [['存在一个完美的重建滤波器。', '如果采样保留了所有慢于一半采样率的内容,一条曲线就能精确重建信号:sinc——pi x 的正弦除以 pi x——一圈圈不断缩小的波瓣,无穷无尽。', '在每个采样点上放一份它的拷贝,按该点的值缩放,再全部相加,原始信号就在采样点之间重新出现。', '整个这一节都在花掉这份完美:帐篷、立方——每个滤波器都是 sinc 的廉价替身。', 'sinc 本身不可用,只有一个原因:它永不结束。', '它的波瓣衰减得太慢,以至于每个输出像素都需要图像中的每一个采样,每一次都是如此。', '完美需要一扇窗。'], ['这扇窗是第二个 sinc。', '把 sinc 乘以另一个被拉伸的 sinc——中心为正,恰好在 a 个采样处穿过零——乘积在窗内保持真 sinc 的形状,在窗外恰好为零。', '拉伸量 a 是唯一的选择,而且是一个小整数。', 'a 等于二保留中央波瓣和每侧一个负波瓣:一条四采样宽的曲线,图像每个像素下有十六个采样。', 'a 等于三每侧多保留一个波瓣:六采样宽,一个像素下三十六个。', '两者都以 Cornelius Lanczos 命名,这正是他的窗——而且两者都原封不动地穿过采样点,因为核在除中心外的每个整数采样处都为零:落在输入上的输出会直接复制它。'], ['负波瓣既是产品,也是代价。', '正是它们让 Lanczos 保住立方滤波器溶解掉的细节:缩小到三分之一后,常春藤墙在双波瓣下保住五分之四的精细细节——在三波瓣下则全部保住,还有多余。', '但负权重能把重建值推到旁边最暗采样之下,或最亮采样之上:在这条屋顶边缘上,三波瓣比它读到的最暗采样还低百分之三点五。', '这就是振铃,真实工具会把它钳回范围内。', '缩小也更贵:缩小三倍,核也拉伸三倍——每个输出像素下的双波瓣覆盖从十六个采样涨到一百四十四个。', '在一九九零年,Turkowski 的表格发现 Lanczos 保住的通带比除盒式外的一切都多,切掉的阻带比除一个高斯外的一切都多——三波瓣最接近理想形状。'], ['这个领域留住了它。', 'Turkowski 报道的 Ampex 在一九七九年的实验,早已发现加窗 sinc 的 Lanczos 是所试滤波器中混叠、锐度与最小振铃的最佳折中。', '在 ImageMagick 里缩小一张照片而不选滤波器,Lanczos 就是它默认使用的。', 'FFmpeg 的缩放器按名提供它,其宽度是一个默认值为三的参数。', '在显卡上它以着色器运行:mpv 用它缩放——而当 AMD 构建 FidelityFX Super Resolution 的放大器时,其核起初是双波瓣 Lanczos 的近似,并被钳在邻域自身的范围内以对抗振铃。', '纹理单元仍然负担不起它。', '有预算的一切都可以。', '采样在任何滤波器运行之前丢掉的东西有一个名字——它开启下一集:混叠。']]

PA = [['ਇੱਕ ਸੰਪੂਰਨ ਪੁਨਰ-ਨਿਰਮਾਣ ਫਿਲਟਰ ਮੌਜੂਦ ਹੈ।', 'ਜੇ ਨਮੂਨਿਆਂ ਨੇ ਸੈਂਪਲਿੰਗ ਦਰ ਦੇ ਅੱਧ ਤੋਂ ਹੌਲੀ ਸਭ ਕੁਝ ਰੱਖਿਆ ਹੋਵੇ, ਤਾਂ ਇੱਕ ਵਕਰ ਸਿਗਨਲ ਨੂੰ ਬਿਲਕੁਲ ਮੁੜ ਬਣਾਉਂਦਾ ਹੈ: sinc — pi x ਦਾ ਸਾਈਨ pi x ਉੱਤੇ — ਸੁੰਗੜਦੇ ਲੋਬਾਂ ਦੀ ਇੱਕ ਬੇਅੰਤ ਲਹਿਰ।', 'ਹਰ ਨਮੂਨੇ ਉੱਤੇ ਇਸ ਦੀ ਇੱਕ ਕਾਪੀ ਰੱਖੋ, ਉਸ ਦੇ ਮੁੱਲ ਨਾਲ ਸਕੇਲ ਕਰਕੇ, ਸਭ ਨੂੰ ਜੋੜ ਦਿਓ, ਅਤੇ ਅਸਲ ਸਿਗਨਲ ਨਮੂਨਿਆਂ ਵਿਚਕਾਰ ਮੁੜ ਪ੍ਰਗਟ ਹੋ ਜਾਂਦਾ ਹੈ।', 'ਇਹ ਸਾਰਾ ਭਾਗ ਉਸ ਸੰਪੂਰਨਤਾ ਨੂੰ ਖਰਚਦਾ ਆ ਰਿਹਾ ਹੈ: ਟੈਂਟ, ਕਿਊਬਿਕ — ਹਰ ਫਿਲਟਰ sinc ਦਾ ਇੱਕ ਸਸਤਾ ਬਦਲ।', 'sinc ਆਪ ਇੱਕ ਕਾਰਨ ਕਰਕੇ ਵਰਤੋਂਯੋਗ ਨਹੀਂ: ਇਹ ਕਦੇ ਖਤਮ ਨਹੀਂ ਹੁੰਦਾ।', 'ਇਸ ਦੇ ਲੋਬ ਇੰਨੀ ਹੌਲੀ ਘਟਦੇ ਹਨ ਕਿ ਹਰ ਆਉਟਪੁੱਟ ਪਿਕਸਲ ਨੂੰ ਤਸਵੀਰ ਦਾ ਹਰ ਨਮੂਨਾ ਚਾਹੀਦਾ ਹੋਵੇਗਾ, ਹਰ ਵਾਰ।', 'ਸੰਪੂਰਨਤਾ ਨੂੰ ਇੱਕ ਵਿੰਡੋ ਚਾਹੀਦੀ ਹੈ।'], ['ਵਿੰਡੋ ਇੱਕ ਦੂਜਾ sinc ਹੈ।', 'sinc ਨੂੰ ਇੱਕ ਹੋਰ sinc ਨਾਲ ਗੁਣਾ ਕਰੋ, ਖਿੱਚਿਆ ਹੋਇਆ — ਕੇਂਦਰ ਵਿੱਚ ਧਨਾਤਮਕ, ਠੀਕ a ਨਮੂਨੇ ਦੂਰ ਜ਼ੀਰੋ ਨੂੰ ਪਾਰ ਕਰਦਾ — ਅਤੇ ਗੁਣਨਫਲ ਅੰਦਰ ਸੱਚੇ sinc ਦੀ ਸ਼ਕਲ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਬਾਹਰ ਬਿਲਕੁਲ ਜ਼ੀਰੋ ਹੈ।', 'ਖਿੱਚ, a, ਇੱਕੋ ਇੱਕ ਚੋਣ ਹੈ, ਅਤੇ ਇਹ ਇੱਕ ਛੋਟਾ ਪੂਰਨ ਅੰਕ ਹੈ।', 'a ਬਰਾਬਰ ਦੋ ਕੇਂਦਰੀ ਲੋਬ ਅਤੇ ਹਰ ਪਾਸੇ ਇੱਕ ਰਿਣਾਤਮਕ ਲੋਬ ਰੱਖਦਾ ਹੈ: ਚਾਰ ਨਮੂਨੇ ਚੌੜਾ ਇੱਕ ਵਕਰ, ਤਸਵੀਰ ਦੇ ਹਰ ਪਿਕਸਲ ਹੇਠ ਸੋਲਾਂ ਨਮੂਨੇ।', 'a ਬਰਾਬਰ ਤਿੰਨ ਹਰ ਪਾਸੇ ਇੱਕ ਲੋਬ ਹੋਰ ਰੱਖਦਾ ਹੈ: ਛੇ ਨਮੂਨੇ ਚੌੜਾ, ਇੱਕ ਪਿਕਸਲ ਹੇਠ ਛੱਤੀ।', 'ਦੋਵੇਂ Cornelius Lanczos ਦੇ ਨਾਮ ਉੱਤੇ ਹਨ, ਜਿਸ ਦੀ ਇਹ ਵਿੰਡੋ ਹੈ — ਅਤੇ ਦੋਵੇਂ ਨਮੂਨਿਆਂ ਨੂੰ ਅਛੂਤ ਪਾਰ ਕਰਦੇ ਹਨ, ਕਿਉਂਕਿ ਕਰਨਲ ਕੇਂਦਰ ਤੋਂ ਇਲਾਵਾ ਹਰ ਪੂਰਨ ਨਮੂਨੇ ਉੱਤੇ ਜ਼ੀਰੋ ਹੈ: ਜੋ ਆਉਟਪੁੱਟ ਕਿਸੇ ਇਨਪੁੱਟ ਉੱਤੇ ਡਿੱਗੇ, ਉਹ ਉਸ ਦੀ ਕਾਪੀ ਕਰਦਾ ਹੈ।'], ['ਰਿਣਾਤਮਕ ਲੋਬ ਹੀ ਉਤਪਾਦ ਹਨ ਅਤੇ ਕੀਮਤ ਵੀ।', 'ਇਹੀ Lanczos ਨੂੰ ਉਹ ਵੇਰਵਾ ਰੱਖਣ ਦਿੰਦੇ ਹਨ ਜੋ ਕਿਊਬਿਕ ਘੋਲ ਦਿੰਦੇ ਹਨ: ਤੀਜੇ ਹਿੱਸੇ ਤੱਕ ਸੁੰਗੜੀ ਆਈਵੀ ਕੰਧ ਦੋ ਲੋਬਾਂ ਹੇਠ ਆਪਣੇ ਬਾਰੀਕ ਵੇਰਵੇ ਦਾ ਪੰਜ ਵਿੱਚੋਂ ਚਾਰ ਹਿੱਸਾ ਰੱਖਦੀ ਹੈ — ਅਤੇ ਤਿੰਨ ਹੇਠ ਸਭ ਕੁਝ, ਅਤੇ ਕੁਝ ਹੋਰ ਵੀ।', 'ਪਰ ਇੱਕ ਰਿਣਾਤਮਕ ਭਾਰ ਮੁੜ ਬਣਾਏ ਮੁੱਲ ਨੂੰ ਨਾਲ ਦੇ ਸਭ ਤੋਂ ਗੂੜ੍ਹੇ ਨਮੂਨੇ ਤੋਂ ਹੇਠਾਂ, ਜਾਂ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਤੋਂ ਉੱਪਰ ਧੱਕ ਸਕਦਾ ਹੈ: ਇਸ ਛੱਤ ਦੇ ਕਿਨਾਰੇ ਉੱਤੇ, ਤਿੰਨ ਲੋਬ ਪੜ੍ਹੇ ਗਏ ਸਭ ਤੋਂ ਗੂੜ੍ਹੇ ਨਮੂਨੇ ਤੋਂ ਸਾਢੇ ਤਿੰਨ ਫੀਸਦੀ ਹੇਠਾਂ ਡੁੱਬਦੇ ਹਨ।', 'ਇਹ ਰਿੰਗਿੰਗ ਹੈ, ਅਤੇ ਅਸਲ ਟੂਲ ਇਸ ਨੂੰ ਮੁੜ ਸੀਮਾ ਵਿੱਚ ਕਲੈਂਪ ਕਰ ਦਿੰਦੇ ਹਨ।', 'ਸੁੰਗੜਾਉਣਾ ਵੀ ਮਹਿੰਗਾ ਹੈ: ਤਿੰਨ ਗੁਣਾ ਘਟਾਓ, ਅਤੇ ਕਰਨਲ ਤਿੰਨ ਗੁਣਾ ਖਿੱਚਿਆ ਜਾਂਦਾ ਹੈ — ਹਰ ਆਉਟਪੁੱਟ ਪਿਕਸਲ ਹੇਠ ਦੋ-ਲੋਬ ਛਾਪ ਸੋਲਾਂ ਨਮੂਨਿਆਂ ਤੋਂ ਵਧ ਕੇ ਇੱਕ ਸੌ ਚੁਤਾਲੀ ਹੋ ਜਾਂਦੀ ਹੈ।', 'ਉੱਨੀ ਸੌ ਨੱਬੇ ਵਿੱਚ, Turkowski ਦੀਆਂ ਸਾਰਣੀਆਂ ਨੇ ਪਾਇਆ ਕਿ Lanczos ਬਾਕਸ ਨੂੰ ਛੱਡ ਕੇ ਸਭ ਤੋਂ ਵੱਧ ਪਾਸਬੈਂਡ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਇੱਕ Gaussian ਨੂੰ ਛੱਡ ਕੇ ਸਭ ਤੋਂ ਵੱਧ ਸਟਾਪਬੈਂਡ ਕੱਟਦਾ ਹੈ — ਤਿੰਨ ਲੋਬ ਆਦਰਸ਼ ਸ਼ਕਲ ਦੇ ਸਭ ਤੋਂ ਨੇੜੇ।'], ['ਖੇਤਰ ਨੇ ਇਸ ਨੂੰ ਰੱਖ ਲਿਆ।', 'Turkowski ਵੱਲੋਂ ਰਿਪੋਰਟ ਕੀਤੇ, ਉੱਨੀ ਸੌ ਉਨਾਸੀ ਵਿੱਚ Ampex ਦੇ ਪ੍ਰਯੋਗਾਂ ਨੇ ਪਹਿਲਾਂ ਹੀ Lanczos-ਵਿੰਡੋ ਵਾਲੇ sinc ਨੂੰ ਅਜ਼ਮਾਏ ਗਏ ਫਿਲਟਰਾਂ ਵਿੱਚ ਏਲੀਅਸਿੰਗ, ਤਿੱਖਾਪਨ ਅਤੇ ਘੱਟੋ-ਘੱਟ ਰਿੰਗਿੰਗ ਦਾ ਸਭ ਤੋਂ ਵਧੀਆ ਸਮਝੌਤਾ ਪਾਇਆ ਸੀ।', 'ImageMagick ਵਿੱਚ ਬਿਨਾਂ ਫਿਲਟਰ ਚੁਣੇ ਇੱਕ ਤਸਵੀਰ ਸੁੰਗੜਾਓ, ਅਤੇ Lanczos ਹੀ ਉਹ ਡਿਫਾਲਟ ਹੈ ਜਿਸ ਵੱਲ ਇਹ ਜਾਂਦਾ ਹੈ।', 'FFmpeg ਦਾ ਸਕੇਲਰ ਇਸ ਨੂੰ ਨਾਮ ਨਾਲ ਪੇਸ਼ ਕਰਦਾ ਹੈ, ਇਸ ਦੀ ਚੌੜਾਈ ਇੱਕ ਪੈਰਾਮੀਟਰ ਹੈ ਜੋ ਤਿੰਨ ਉੱਤੇ ਡਿਫਾਲਟ ਹੁੰਦਾ ਹੈ।', 'ਗ੍ਰਾਫਿਕਸ ਕਾਰਡ ਉੱਤੇ ਇਹ ਇੱਕ ਸ਼ੇਡਰ ਵਜੋਂ ਚੱਲਦਾ ਹੈ: mpv ਇਸ ਨਾਲ ਸਕੇਲ ਕਰਦਾ ਹੈ — ਅਤੇ ਜਦੋਂ AMD ਨੇ FidelityFX Super Resolution ਦਾ ਅਪਸਕੇਲਰ ਬਣਾਇਆ, ਇਸ ਦਾ ਕਰਨਲ ਦੋ-ਲੋਬ Lanczos ਦੇ ਇੱਕ ਅਨੁਮਾਨ ਵਜੋਂ ਸ਼ੁਰੂ ਹੋਇਆ, ਰਿੰਗਿੰਗ ਦੇ ਵਿਰੁੱਧ ਗੁਆਂਢ ਦੀ ਆਪਣੀ ਸੀਮਾ ਵਿੱਚ ਕਲੈਂਪ ਕੀਤਾ ਗਿਆ।', 'ਟੈਕਸਚਰ ਯੂਨਿਟ ਅਜੇ ਵੀ ਇਸ ਦੀ ਸਮਰੱਥਾ ਨਹੀਂ ਰੱਖਦਾ।', 'ਜਿਸ ਕੋਲ ਬਜਟ ਹੈ, ਉਹ ਸਭ ਕਰ ਸਕਦਾ ਹੈ।', 'ਕਿਸੇ ਫਿਲਟਰ ਦੇ ਚੱਲਣ ਤੋਂ ਪਹਿਲਾਂ ਸੈਂਪਲਿੰਗ ਨੇ ਜੋ ਸੁੱਟ ਦਿੱਤਾ, ਉਸ ਦਾ ਇੱਕ ਨਾਮ ਹੈ — ਅਤੇ ਇਹ ਅਗਲਾ ਐਪੀਸੋਡ ਖੋਲ੍ਹਦਾ ਹੈ: ਏਲੀਅਸਿੰਗ।']]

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
        with open(os.path.join(SUBS, f"lanczos-resampling.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "lanczos-resampling.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Rebuilding the Picture",
              2: "Two Knobs",
              3: "Blur or Ring",
              4: "Where It Lives"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Mitchell Filtering? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 26, 2026) — native-speaker review recommended before publishing.",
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
