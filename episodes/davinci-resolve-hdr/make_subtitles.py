"""Subtitles for the HDR in DaVinci Resolve episode — What is HDR in DaVinci Resolve?

Created Dec 30, 2026, with the episode (Ep163 of the 172-episode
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

Outputs: subtitles/davinci-resolve-hdr.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/davinci-resolve-hdr.en.studio.srt (English, pre-shifted by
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


# HDR in DaVinci Resolve (Ep163) subtitle translations — sentence-aligned
# to the English beats (5/5/6/6). Machine drafts for owner review.
FR = [["L'épisode précédent a installé cette pièce pour un téléviseur ordinaire : Resolve Color Management activé, et trois menus décidant ce qui entre, où vit l'étalonnage, et vers quel écran le travail part.", "Rien ne change dans cette pièce, à présent — seul l'écran change.", 'Réglez le traitement des couleurs pour le HDR, et les mêmes trois menus — entrée, timeline, sortie — visent le même étalonnage vers une destination bien plus lumineuse.', "L'espace de la timeline reste le vaste, le spacieux, construit pour contenir plus que ce qu'un seul écran peut montrer.", "Ce que le menu de sortie offre désormais, c'est une autre classe de livrable : les formats de mastering que le manuel prend en charge pour la plage dynamique élevée — Dolby Vision, HDR10 bâti sur ST 2084, et HLG."], ["La page Color répond à l'écran plus lumineux avec un outil bien à elle : une palette HDR dédiée, installée à côté des roues familières.", "Ses roues sont divisées en zones tonales — des commandes distinctes pour l'extrémité sombre de l'image, les ombres, les tons plus clairs, et les hautes lumières tout en haut.", "La roue de chaque zone n'ajuste que sa propre bande de luminosité, si bien que l'étalonneur peut relever une haute lumière sans déranger les ombres étalonnées un instant plus tôt.", "En étalonnage ordinaire, une roue s'étend sur toute la plage tonale, et chaque geste est un compromis avec tout le reste.", "Ici, la plage est d'abord divisée, puis étalonnée morceau par morceau — l'outil admettant qu'en HDR, le sombre et le lumineux sont presque des images distinctes partageant un même cadre."], ["Un écran plus lumineux exige une règle plus lumineuse, et les scopes HDR de Resolve en fournissent une : leurs échelles se lisent en nits, l'unité de la lumière réelle, au lieu des pas relatifs d'un scope SDR.", "L'étalonneur regarde la forme d'onde gravir une échelle marquée en luminosité réelle, et voit quelle part de l'image vit près du sommet.", 'Puis les réglages de sortie dessinent le plafond.', 'Pour un master ST 2084, le manuel propose des pics fixes — trois cents, cinq cents, huit cents, mille, deux mille, trois mille, ou quatre mille nits.', "Le pic choisi n'est pas une suggestion : il impose un écrêtage dur, et le signal au-dessus est coupé net au plafond.", "Choisissez le pic que l'écran de mastering peut réellement atteindre, et l'écrêtage devient une décision, pas un accident."], ["Le gain est celui pour lequel cette pièce a été construite : l'étalonnage se fait une fois, dans la timeline, et chaque master en est dérivé.", 'Le master HDR part à son pic choisi, emportant toute la plage que la timeline contenait.', 'Une version Dolby Vision commence par une analyse de cet étalonnage, puis un ajustement — une retouche supervisée des mêmes décisions pour un autre écran, pas un second étalonnage.', 'Et un ajustement SDR sort de la même timeline de la même façon, pour le téléviseur ordinaire avec lequel cette pièce a commencé.', 'Un seul ensemble de décisions, plusieurs destinations, aucune réétalonnée depuis zéro.', 'Ensuite, les mêmes questions posées à un outil très différent — celui qui ne coûte rien du tout : Blender, en commençant par ses écrans ordinaires.']]

ES = [['El episodio anterior preparó esta sala para un televisor común: Resolve Color Management activado, y tres menús que deciden qué entra, dónde vive la corrección, y hacia qué pantalla sale el trabajo.', 'Nada de esa sala cambia ahora — solo cambia la pantalla.', 'Ajusta el procesamiento de color para HDR, y los mismos tres menús — entrada, línea de tiempo, salida — apuntan la misma corrección hacia un destino mucho más brillante.', 'El espacio de la línea de tiempo sigue siendo el amplio, el espacioso, construido para contener más de lo que cualquier pantalla sola puede mostrar.', 'Lo que el menú de salida ofrece ahora es otra clase de entregable: los formatos de masterización que el manual admite para alto rango dinámico — Dolby Vision, HDR10 construido sobre ST 2084, y HLG.'], ['La página Color responde a la pantalla más brillante con una herramienta propia: una paleta HDR dedicada, junto a las ruedas familiares.', 'Sus ruedas están divididas en zonas tonales — controles separados para el extremo oscuro de la imagen, las sombras, los tonos más claros, y las altas luces en lo más alto.', 'La rueda de cada zona ajusta solo su propia banda de brillo, así que el colorista puede levantar una alta luz sin tocar las sombras corregidas un momento antes.', 'En la corrección común una rueda abarca todo el rango tonal, y cada movimiento es un compromiso con todo lo demás.', 'Aquí el rango se divide primero, y se corrige pieza por pieza — la herramienta admite que en HDR, lo oscuro y lo brillante son casi imágenes separadas que comparten un mismo cuadro.'], ['Una pantalla más brillante necesita una regla más brillante, y los scopes HDR de Resolve proporcionan una: sus escalas se leen en nits, la unidad de la luz real, en vez de los pasos relativos de un scope SDR.', 'El colorista observa la forma de onda subir por una escala marcada en brillo real, y puede ver qué parte de la imagen vive cerca de la cima.', 'Luego los ajustes de salida dibujan el techo.', 'Para un máster ST 2084, el manual ofrece picos fijos — trescientos, quinientos, ochocientos, mil, dos mil, tres mil, o cuatro mil nits.', 'El pico elegido no es una sugerencia: impone un recorte duro, y la señal por encima se corta plana en el techo.', 'Elige el pico que la pantalla de masterización puede alcanzar de verdad, y el recorte se vuelve una decisión, no un accidente.'], ['La recompensa es aquella para la que se construyó esta sala: la corrección se hace una vez, en la línea de tiempo, y cada máster se deriva de ella.', 'El máster HDR sale en su pico elegido, llevando todo el rango que la línea de tiempo contenía.', 'Una versión Dolby Vision empieza con un análisis de esa corrección, luego un trim — un ajuste supervisado de las mismas decisiones para otra pantalla, no una segunda corrección.', 'Y un trim SDR sale de la misma línea de tiempo del mismo modo, para el televisor común con el que empezó esta sala.', 'Un solo conjunto de decisiones, varios destinos, ninguno rehecho desde cero.', 'A continuación, las mismas preguntas hechas a una herramienta muy distinta — la que no cuesta nada en absoluto: Blender, empezando por sus pantallas comunes.']]

IT = [["L'episodio precedente ha allestito questa stanza per un televisore ordinario: Resolve Color Management attivato, e tre menu a decidere che cosa entra, dove vive la correzione, e verso quale schermo il lavoro esce.", 'Ora in questa stanza non cambia nulla — cambia solo lo schermo.', "Imposta l'elaborazione del colore per l'HDR, e gli stessi tre menu — ingresso, timeline, uscita — puntano la stessa correzione verso una destinazione molto più luminosa.", 'Lo spazio della timeline resta quello ampio, spazioso, costruito per contenere più di quanto un singolo schermo possa mostrare.', "Ciò che il menu di uscita offre ora è un'altra classe di prodotto finale: i formati di mastering che il manuale supporta per l'alta gamma dinamica — Dolby Vision, HDR10 costruito su ST 2084, e HLG."], ['La pagina Color risponde allo schermo più luminoso con uno strumento tutto suo: una palette HDR dedicata, accanto alle ruote familiari.', "Le sue ruote sono divise in zone tonali — controlli separati per l'estremità scura dell'immagine, le ombre, i toni più chiari, e le alte luci in cima.", "La ruota di ogni zona regola solo la propria banda di luminosità, così il colorista può sollevare un'alta luce senza disturbare le ombre corrette un momento prima.", 'Nella correzione ordinaria una ruota si estende su tutta la gamma tonale, e ogni mossa è un compromesso con tutto il resto.', 'Qui la gamma viene prima divisa, e corretta pezzo per pezzo — lo strumento ammette che in HDR, scuro e luminoso sono quasi immagini separate che condividono un unico fotogramma.'], ["Uno schermo più luminoso ha bisogno di un righello più luminoso, e gli scope HDR di Resolve ne forniscono uno: le loro scale si leggono in nit, l'unità della luce reale, invece dei passi relativi di uno scope SDR.", "Il colorista guarda la forma d'onda salire una scala segnata in luminosità reale, e può vedere quanta parte dell'immagine vive vicino alla cima.", 'Poi le impostazioni di uscita disegnano il soffitto.', 'Per un master ST 2084, il manuale offre picchi fissi — trecento, cinquecento, ottocento, mille, duemila, tremila, o quattromila nit.', 'Il picco scelto non è un suggerimento: impone un taglio netto, e il segnale sopra di esso viene tagliato piatto al soffitto.', 'Scegli il picco che lo schermo di mastering può davvero raggiungere, e il taglio diventa una decisione, non un incidente.'], ['Il guadagno è quello per cui questa stanza è stata costruita: la correzione si fa una volta, nella timeline, e ogni master ne viene derivato.', 'Il master HDR esce al suo picco scelto, portando con sé tutta la gamma che la timeline conteneva.', "Una versione Dolby Vision inizia con un'analisi di quella correzione, poi un trim — un aggiustamento supervisionato delle stesse decisioni per uno schermo diverso, non una seconda correzione.", 'E un trim SDR esce dalla stessa timeline allo stesso modo, per il televisore ordinario con cui questa stanza ha iniziato.', 'Un solo insieme di decisioni, diverse destinazioni, nessuna rifatta da zero.', 'Poi, le stesse domande poste a uno strumento molto diverso — quello che non costa nulla affatto: Blender, a cominciare dai suoi schermi ordinari.']]

PT_BR = [['O episódio anterior montou esta sala para uma televisão comum: o Resolve Color Management ligado, e três menus decidindo o que entra, onde mora a correção, e para qual tela o trabalho sai.', 'Nada nesta sala muda agora — só a tela muda.', 'Ajuste o processamento de cor para HDR, e os mesmos três menus — entrada, linha do tempo, saída — apontam a mesma correção para um destino muito mais brilhante.', 'O espaço da linha do tempo continua sendo o amplo, o espaçoso, construído para caber mais do que qualquer tela sozinha consegue mostrar.', 'O que o menu de saída agora oferece é outra classe de entrega: os formatos de masterização que o manual suporta para alta faixa dinâmica — Dolby Vision, HDR10 construído sobre o ST 2084, e HLG.'], ['A página Color responde à tela mais brilhante com uma ferramenta própria: uma paleta HDR dedicada, ao lado das rodas familiares.', 'Suas rodas são divididas em zonas tonais — controles separados para a extremidade escura da imagem, as sombras, os tons mais claros, e as altas-luzes no topo.', 'A roda de cada zona ajusta apenas sua própria faixa de brilho, então o colorista pode levantar uma alta-luz sem mexer nas sombras corrigidas um momento antes.', 'Na correção comum, uma roda alcança toda a faixa tonal, e cada movimento é um compromisso com todo o resto.', 'Aqui a faixa é dividida primeiro, e corrigida pedaço por pedaço — a ferramenta admitindo que, em HDR, escuro e brilhante são quase imagens separadas dividindo o mesmo quadro.'], ['Uma tela mais brilhante precisa de uma régua mais brilhante, e os escopos HDR do Resolve fornecem uma: suas escalas leem em nits, a unidade da luz real, em vez dos passos relativos de um escopo SDR.', 'O colorista vê a forma de onda subir uma escala marcada em brilho real, e consegue ver quanto da imagem vive perto do topo.', 'Depois as configurações de saída desenham o teto.', 'Para um master ST 2084, o manual oferece picos fixos — trezentos, quinhentos, oitocentos, mil, dois mil, três mil, ou quatro mil nits.', 'O pico escolhido não é uma sugestão: ele impõe um corte duro, e o sinal acima dele é cortado reto no teto.', 'Escolha o pico que a tela de masterização realmente alcança, e o corte vira uma decisão, não um acidente.'], ['A recompensa é aquela para a qual esta sala foi construída: a correção é feita uma vez, na linha do tempo, e cada master é derivado dela.', 'O master HDR sai no seu pico escolhido, carregando toda a faixa que a linha do tempo guardava.', 'Uma versão Dolby Vision começa com uma análise dessa correção, depois um trim — um ajuste supervisionado das mesmas decisões para outra tela, não uma segunda correção.', 'E um trim SDR sai da mesma linha do tempo do mesmo jeito, para a televisão comum com a qual esta sala começou.', 'Um único conjunto de decisões, vários destinos, nenhum refeito do zero.', 'A seguir, as mesmas perguntas feitas a uma ferramenta bem diferente — aquela que não custa nada: o Blender, começando pelas suas telas comuns.']]

PT_PT = [['O episódio anterior montou esta sala para um televisor comum: o Resolve Color Management ligado, e três menus a decidir o que entra, onde vive a correcção, e para que ecrã o trabalho sai.', 'Nada nesta sala muda agora — só muda o ecrã.', 'Defina-se o processamento de cor para HDR, e os mesmos três menus — entrada, linha temporal, saída — apontam a mesma correcção para um destino muito mais brilhante.', 'O espaço da linha temporal continua a ser o amplo, o espaçoso, construído para conter mais do que qualquer ecrã sozinho consegue mostrar.', 'O que o menu de saída oferece agora é outra classe de entrega: os formatos de masterização que o manual suporta para gama dinâmica elevada — Dolby Vision, HDR10 construído sobre o ST 2084, e HLG.'], ['A página Color responde ao ecrã mais brilhante com uma ferramenta só sua: uma paleta HDR dedicada, ao lado das rodas familiares.', 'As suas rodas estão divididas em zonas tonais — controlos separados para a extremidade escura da imagem, as sombras, os tons mais claros, e as altas-luzes no topo.', 'A roda de cada zona ajusta apenas a sua própria banda de luminosidade, pelo que o colorista pode levantar uma alta-luz sem perturbar as sombras corrigidas um momento antes.', 'Na correcção comum, uma roda abrange toda a gama tonal, e cada movimento é um compromisso com tudo o resto.', 'Aqui a gama é dividida primeiro, e corrigida peça a peça — a ferramenta a admitir que, em HDR, escuro e brilhante são quase imagens distintas a partilhar o mesmo fotograma.'], ['Um ecrã mais brilhante precisa de uma régua mais brilhante, e os monitores de forma de onda HDR do Resolve fornecem uma: as suas escalas lêem-se em nits, a unidade da luz real, em vez dos passos relativos de um monitor SDR.', 'O colorista vê a forma de onda a subir uma escala marcada em luminosidade real, e consegue ver que parte da imagem vive perto do topo.', 'Depois, as definições de saída desenham o tecto.', 'Para um master ST 2084, o manual oferece picos fixos — trezentos, quinhentos, oitocentos, mil, dois mil, três mil, ou quatro mil nits.', 'O pico escolhido não é uma sugestão: impõe um corte duro, e o sinal acima dele é cortado a direito no tecto.', 'Escolha-se o pico que o ecrã de masterização consegue efectivamente atingir, e o corte torna-se uma decisão, não um acidente.'], ['A recompensa é aquela para a qual esta sala foi construída: a correcção faz-se uma vez, na linha temporal, e cada master é dela derivado.', 'O master HDR sai no pico escolhido, levando consigo toda a gama que a linha temporal continha.', 'Uma versão Dolby Vision começa com uma análise dessa correcção, depois um trim — um ajuste supervisionado das mesmas decisões para outro ecrã, não uma segunda correcção.', 'E um trim SDR sai da mesma linha temporal da mesma maneira, para o televisor comum com que esta sala começou.', 'Um único conjunto de decisões, vários destinos, nenhum refeito de raiz.', 'Seguem-se as mesmas perguntas feitas a uma ferramenta muito diferente — aquela que não custa rigorosamente nada: o Blender, a começar pelos seus ecrãs comuns.']]

ZH = [['上一集把这个房间为一台普通电视设置好了：开启 Resolve Color Management，三个菜单决定什么进来、调色在哪里进行、作品要送往哪块屏幕。', '现在这个房间什么都不变——变的只有屏幕。', '把颜色处理设为 HDR，同样的三个菜单——输入、时间线、输出——把同一套调色指向一个亮得多的目的地。', '时间线空间仍然是那个宽广、宽敞的空间，它的构建目的就是容纳比任何单一屏幕所能显示的更多的东西。', '输出菜单现在提供的是另一类交付物：手册为高动态范围支持的母版格式——Dolby Vision、建立在 ST 2084 之上的 HDR10，以及 HLG。'], ['Color 页面用一件自己的工具回应更亮的屏幕：一块专用的 HDR 调色板，就在熟悉的色轮旁边。', '它的色轮被分成若干色调区域——分别控制画面的暗端、阴影、较亮的色调，以及顶端的高光。', '每个区域的色轮只调整自己那一段亮度，所以调色师可以抬高一处高光，而不惊动片刻之前刚调好的阴影。', '在普通调色中，一个色轮横跨整个色调范围，每一次动作都要与其它一切妥协。', '在这里，范围先被划分，再逐段调色——这个工具承认，在 HDR 中，暗与亮几乎是共享同一个画面的两幅不同的图像。'], ['更亮的屏幕需要一把更亮的尺子，Resolve 的 HDR 示波器就提供了一把：它们的刻度以尼特读取，那是真实光的单位，而不是 SDR 示波器的相对步进。', '调色师看着波形沿着以实际亮度标定的刻度攀升，能看到画面中有多少部分生活在靠近顶部的地方。', '然后，输出设置画出天花板。', '对于 ST 2084 母版，手册提供固定的峰值——三百、五百、八百、一千、两千、三千，或四千尼特。', '选定的峰值不是建议：它施加硬性剪切，其上方的信号在天花板处被平直地切断。', '选择母版屏幕真正能达到的峰值，剪切就成了一个决定，而不是一次意外。'], ['回报正是这个房间被建造的目的：调色在时间线中只做一次，每个母版都从它派生。', 'HDR 母版以选定的峰值离开，携带着时间线所容纳的全部范围。', 'Dolby Vision 版本从对这套调色的分析开始，然后是一次修剪——针对另一块屏幕对同一批决定做一次受监督的调整，而不是第二次调色。', 'SDR 修剪也以同样的方式从同一条时间线产出，送往这个房间最初开始时的那台普通电视。', '一套决定，多个目的地，没有一个是从零重新调色的。', '接下来，把同样的问题提给一件非常不同的工具——那件完全免费的工具：Blender，从它的普通屏幕开始。']]

PA = [['ਪਿਛਲੇ ਐਪੀਸੋਡ ਨੇ ਇਸ ਕਮਰੇ ਨੂੰ ਇੱਕ ਸਾਧਾਰਨ ਟੈਲੀਵਿਜ਼ਨ ਲਈ ਤਿਆਰ ਕੀਤਾ ਸੀ: Resolve Color Management ਚਾਲੂ, ਅਤੇ ਤਿੰਨ ਮੈਨੂ ਤੈਅ ਕਰਦੇ ਹਨ ਕਿ ਕੀ ਅੰਦਰ ਆਉਂਦਾ ਹੈ, ਗਰੇਡ ਕਿੱਥੇ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਕੰਮ ਕਿਹੜੀ ਸਕ੍ਰੀਨ ਵੱਲ ਜਾਂਦਾ ਹੈ।', 'ਹੁਣ ਇਸ ਕਮਰੇ ਵਿੱਚ ਕੁਝ ਨਹੀਂ ਬਦਲਦਾ — ਸਿਰਫ਼ ਸਕ੍ਰੀਨ ਬਦਲਦੀ ਹੈ।', 'ਰੰਗ ਪ੍ਰੋਸੈਸਿੰਗ ਨੂੰ HDR ਲਈ ਸੈੱਟ ਕਰੋ, ਅਤੇ ਉਹੀ ਤਿੰਨ ਮੈਨੂ — ਇਨਪੁੱਟ, ਟਾਈਮਲਾਈਨ, ਆਉਟਪੁੱਟ — ਉਸੇ ਗਰੇਡ ਨੂੰ ਬਹੁਤ ਜ਼ਿਆਦਾ ਚਮਕਦਾਰ ਮੰਜ਼ਿਲ ਵੱਲ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦੇ ਹਨ।', 'ਟਾਈਮਲਾਈਨ ਸਪੇਸ ਉਹੀ ਵਿਸ਼ਾਲ, ਖੁੱਲ੍ਹੀ ਰਹਿੰਦੀ ਹੈ, ਜੋ ਕਿਸੇ ਇੱਕ ਸਕ੍ਰੀਨ ਦੇ ਦਿਖਾ ਸਕਣ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਸਮਾਉਣ ਲਈ ਬਣਾਈ ਗਈ ਹੈ।', "ਆਉਟਪੁੱਟ ਮੈਨੂ ਹੁਣ ਜੋ ਪੇਸ਼ ਕਰਦਾ ਹੈ ਉਹ ਡਿਲਿਵਰੇਬਲ ਦੀ ਇੱਕ ਵੱਖਰੀ ਸ਼੍ਰੇਣੀ ਹੈ: ਉੱਚ ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਲਈ ਮੈਨੂਅਲ ਜਿਨ੍ਹਾਂ ਮਾਸਟਰਿੰਗ ਫਾਰਮੈਟਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ — Dolby Vision, ST 2084 'ਤੇ ਬਣਿਆ HDR10, ਅਤੇ HLG।"], ['Color ਪੇਜ ਵੱਧ ਚਮਕਦਾਰ ਸਕ੍ਰੀਨ ਨੂੰ ਆਪਣੇ ਹੀ ਇੱਕ ਟੂਲ ਨਾਲ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: ਜਾਣੇ-ਪਛਾਣੇ ਪਹੀਆਂ ਦੇ ਨਾਲ ਇੱਕ ਸਮਰਪਿਤ HDR ਪੈਲੇਟ।', "ਇਸ ਦੇ ਪਹੀਏ ਟੋਨਲ ਜ਼ੋਨਾਂ ਵਿੱਚ ਵੰਡੇ ਹੋਏ ਹਨ — ਤਸਵੀਰ ਦੇ ਹਨੇਰੇ ਸਿਰੇ, ਪਰਛਾਵਿਆਂ, ਹਲਕੇ ਟੋਨਾਂ, ਅਤੇ ਸਿਖਰ 'ਤੇ ਹਾਈਲਾਈਟਾਂ ਲਈ ਵੱਖਰੇ ਨਿਯੰਤਰਣ।", 'ਹਰ ਜ਼ੋਨ ਦਾ ਪਹੀਆ ਸਿਰਫ਼ ਆਪਣੀ ਹੀ ਚਮਕ ਦੀ ਪੱਟੀ ਨੂੰ ਵਿਵਸਥਿਤ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਰੰਗਕਾਰ ਇੱਕ ਪਲ ਪਹਿਲਾਂ ਗਰੇਡ ਕੀਤੇ ਪਰਛਾਵਿਆਂ ਨੂੰ ਛੇੜੇ ਬਿਨਾਂ ਇੱਕ ਹਾਈਲਾਈਟ ਚੁੱਕ ਸਕਦਾ ਹੈ।', 'ਸਾਧਾਰਨ ਗਰੇਡਿੰਗ ਵਿੱਚ ਇੱਕ ਪਹੀਆ ਪੂਰੀ ਟੋਨਲ ਰੇਂਜ ਵਿੱਚ ਫੈਲਦਾ ਹੈ, ਅਤੇ ਹਰ ਹਰਕਤ ਬਾਕੀ ਸਭ ਨਾਲ ਸਮਝੌਤਾ ਹੁੰਦੀ ਹੈ।', 'ਇੱਥੇ ਰੇਂਜ ਪਹਿਲਾਂ ਵੰਡੀ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਟੁਕੜਾ-ਟੁਕੜਾ ਗਰੇਡ ਕੀਤੀ ਜਾਂਦੀ ਹੈ — ਇਹ ਟੂਲ ਮੰਨਦਾ ਹੈ ਕਿ HDR ਵਿੱਚ, ਹਨੇਰਾ ਅਤੇ ਚਮਕਦਾਰ ਲਗਭਗ ਵੱਖਰੀਆਂ ਤਸਵੀਰਾਂ ਹਨ ਜੋ ਇੱਕ ਫਰੇਮ ਸਾਂਝਾ ਕਰਦੀਆਂ ਹਨ।'], ['ਵੱਧ ਚਮਕਦਾਰ ਸਕ੍ਰੀਨ ਨੂੰ ਵੱਧ ਚਮਕਦਾਰ ਪੈਮਾਨਾ ਚਾਹੀਦਾ ਹੈ, ਅਤੇ Resolve ਦੇ HDR ਸਕੋਪ ਇੱਕ ਪ੍ਰਦਾਨ ਕਰਦੇ ਹਨ: ਉਨ੍ਹਾਂ ਦੇ ਪੈਮਾਨੇ ਨਿਟਸ ਵਿੱਚ ਪੜ੍ਹਦੇ ਹਨ, ਅਸਲ ਰੋਸ਼ਨੀ ਦੀ ਇਕਾਈ, SDR ਸਕੋਪ ਦੇ ਸਾਪੇਖਿਕ ਕਦਮਾਂ ਦੀ ਬਜਾਏ।', "ਰੰਗਕਾਰ ਵੇਵਫਾਰਮ ਨੂੰ ਅਸਲ ਚਮਕ ਵਿੱਚ ਨਿਸ਼ਾਨਬੱਧ ਪੈਮਾਨੇ 'ਤੇ ਚੜ੍ਹਦੇ ਦੇਖਦਾ ਹੈ, ਅਤੇ ਦੇਖ ਸਕਦਾ ਹੈ ਕਿ ਤਸਵੀਰ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਸਿਖਰ ਦੇ ਨੇੜੇ ਰਹਿੰਦਾ ਹੈ।", 'ਫਿਰ ਆਉਟਪੁੱਟ ਸੈਟਿੰਗਾਂ ਛੱਤ ਖਿੱਚਦੀਆਂ ਹਨ।', 'ST 2084 ਮਾਸਟਰ ਲਈ, ਮੈਨੂਅਲ ਸਥਿਰ ਸਿਖਰ ਪੇਸ਼ ਕਰਦਾ ਹੈ — ਤਿੰਨ ਸੌ, ਪੰਜ ਸੌ, ਅੱਠ ਸੌ, ਇੱਕ ਹਜ਼ਾਰ, ਦੋ ਹਜ਼ਾਰ, ਤਿੰਨ ਹਜ਼ਾਰ, ਜਾਂ ਚਾਰ ਹਜ਼ਾਰ ਨਿਟਸ।', "ਚੁਣਿਆ ਸਿਖਰ ਕੋਈ ਸੁਝਾਅ ਨਹੀਂ ਹੈ: ਇਹ ਇੱਕ ਸਖ਼ਤ ਕਲਿੱਪ ਲਗਾਉਂਦਾ ਹੈ, ਅਤੇ ਇਸ ਤੋਂ ਉੱਪਰ ਦਾ ਸਿਗਨਲ ਛੱਤ 'ਤੇ ਸਮਤਲ ਕੱਟਿਆ ਜਾਂਦਾ ਹੈ।", 'ਉਹ ਸਿਖਰ ਚੁਣੋ ਜਿੱਥੇ ਮਾਸਟਰਿੰਗ ਸਕ੍ਰੀਨ ਸੱਚਮੁੱਚ ਪਹੁੰਚ ਸਕਦੀ ਹੈ, ਅਤੇ ਕਲਿੱਪ ਇੱਕ ਫੈਸਲਾ ਬਣ ਜਾਂਦਾ ਹੈ, ਕੋਈ ਦੁਰਘਟਨਾ ਨਹੀਂ।'], ['ਇਨਾਮ ਉਹੀ ਹੈ ਜਿਸ ਲਈ ਇਹ ਕਮਰਾ ਬਣਾਇਆ ਗਿਆ ਸੀ: ਗਰੇਡ ਇੱਕ ਵਾਰ, ਟਾਈਮਲਾਈਨ ਵਿੱਚ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਹਰ ਮਾਸਟਰ ਇਸ ਤੋਂ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ।', "HDR ਮਾਸਟਰ ਆਪਣੇ ਚੁਣੇ ਸਿਖਰ 'ਤੇ ਨਿਕਲਦਾ ਹੈ, ਟਾਈਮਲਾਈਨ ਵਿੱਚ ਮੌਜੂਦ ਪੂਰੀ ਰੇਂਜ ਲੈ ਕੇ।", 'Dolby Vision ਸੰਸਕਰਣ ਉਸ ਗਰੇਡ ਦੇ ਵਿਸ਼ਲੇਸ਼ਣ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, ਫਿਰ ਇੱਕ ਟ੍ਰਿਮ — ਵੱਖਰੀ ਸਕ੍ਰੀਨ ਲਈ ਉਨ੍ਹਾਂ ਹੀ ਫੈਸਲਿਆਂ ਦੀ ਨਿਗਰਾਨੀ ਹੇਠ ਵਿਵਸਥਾ, ਨਾ ਕਿ ਦੂਜਾ ਗਰੇਡ।', 'ਅਤੇ ਇੱਕ SDR ਟ੍ਰਿਮ ਉਸੇ ਤਰੀਕੇ ਨਾਲ ਉਸੇ ਟਾਈਮਲਾਈਨ ਤੋਂ ਆਉਂਦਾ ਹੈ, ਉਸ ਸਾਧਾਰਨ ਟੈਲੀਵਿਜ਼ਨ ਲਈ ਜਿਸ ਨਾਲ ਇਹ ਕਮਰਾ ਸ਼ੁਰੂ ਹੋਇਆ ਸੀ।', 'ਫੈਸਲਿਆਂ ਦਾ ਇੱਕ ਸੈੱਟ, ਕਈ ਮੰਜ਼ਿਲਾਂ, ਕੋਈ ਵੀ ਸ਼ੁਰੂ ਤੋਂ ਦੁਬਾਰਾ ਗਰੇਡ ਨਹੀਂ ਕੀਤਾ ਗਿਆ।', 'ਅੱਗੇ, ਉਹੀ ਸਵਾਲ ਇੱਕ ਬਹੁਤ ਵੱਖਰੇ ਟੂਲ ਨੂੰ ਪੁੱਛੇ ਗਏ — ਉਹ ਜਿਸ ਦੀ ਕੋਈ ਕੀਮਤ ਨਹੀਂ: Blender, ਇਸ ਦੀਆਂ ਸਾਧਾਰਨ ਸਕ੍ਰੀਨਾਂ ਤੋਂ ਸ਼ੁਰੂ ਕਰਕੇ।']]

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
        with open(os.path.join(SUBS, f"davinci-resolve-hdr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "davinci-resolve-hdr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Same Room, a Brighter Screen', 2: 'Grading in Zones', 3: 'Scopes That Read in Nits', 4: 'One Grade, Every Master'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is HDR in DaVinci Resolve? ({NAMES[lang]})",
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
