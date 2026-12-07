#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 21 — What is BC6H?, in 8 languages.

English sentences come from panels.DISPLAY. Translations below are
sentence-aligned 1:1 with the English (same sentences, same order, same beat
structure), keeping BC6H / BC7 / BPTC / RGBM / HDR as standard terms. Timing: sentence windows come from panels.sentence_windows() —
ASR-anchored onsets from timings.json (make_timings.py) when it exists,
else word share over the beat's SPEECH duration (segment minus
TAIL_PAD). English chunks start at their first word's measured onset;
other languages share their sentence's window by word count (character
count for zh), since the audio is the English take in every track. Beat
offsets are cumulative segment durations from the plain episode build.
The Studio SRT (subtitles/bc6h.en.studio.srt) is the English
track shifted by the intro card's duration, regenerated here so it can
never go stale against the embedded track.

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa (machine-draft
header) and subtitles/ep22-bc6h.<lang>.srt for all 8 languages
(en included). Run AFTER build_umbrella.py (segment durations are read
from out/seg/).

Cue splitting is sentence-first (panels.split_sentences /
panels.cue_chunks — shared with the burned portrait .ass in panels.py,
so both caption forms carry identical cue texts): a cue never crosses
a sentence boundary, and a sentence too long for one cue (~84 chars /
2 lines; 36 chars for zh) breaks only at a clause boundary. Cue counts
therefore differ per language; the 1:1 alignment that matters is at
sentence level, asserted below.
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

FR = [['Quand les données HDR méritent mieux qu’une astuce, elles obtiennent un format bien à elles.', 'BC6H est une compression par blocs conçue pour le HDR, issue de la même famille BPTC que BC7.', 'Comme tout format par blocs, il ne stocke pas les pixels un par un.', 'Il stocke la texture en blocs de quatre par quatre, et chaque bloc coûte cent vingt-huit bits — huit bits par pixel, exactement ce que coûte une texture ordinaire de huit bits.', 'La différence, c’est ce que ces bits signifient.', 'BC6H stocke des valeurs linéaires sur toute la plage des demi-flottants : de la vraie lumière, de zéro jusqu’au sommet du demi-flottant, sans courbe de transfert, sans astuce d’encodage.', 'Il existe en deux modes.', 'Le demi-flottant non signé, pour la lumière et la couleur, qui ne descendent jamais sous zéro.', 'Et le demi-flottant signé, pour les données qui le peuvent.', 'Dans les deux cas, ce qui sort de l’échantillonneur, c’est de la lumière, prête pour le pipeline.'], ['Comment faire tenir seize pixels HDR dans cent vingt-huit bits ?', 'Le bloc ne stocke pas les pixels.', 'Il stocke une recette pour les reconstruire.', 'Chaque bloc transporte des points d’extrémité — une paire de couleurs en demi-flottant qui ancrent un petit dégradé — et, pour chaque pixel, un petit indice indiquant où il se situe le long de ce dégradé.', 'Lisez un pixel, et le matériel mélange les points d’extrémité selon le poids de ce pixel.', 'Un seul dégradé ne suffit pas toujours, alors les blocs peuvent se diviser en partitions : deux régions dans le même bloc, chacune avec ses propres points d’extrémité, pour qu’un bord dur qui traverse le bloc reste dur au lieu de se fondre dans le dégradé.', 'C’est avec perte — seize pixels arbitraires ne survivront pas exactement au voyage — mais les points d’extrémité sont des demi-flottants, alors la recette est précise, et en pratique la qualité est élevée.', 'Et le décodage ne vous coûte rien : comme pour tout format par blocs, il se fait dans l’unité de texture, à l’échantillonnage, gratuitement.', 'Ce que le filtre moyenne ensuite, c’est de la lumière décodée et linéaire — alors le filtrage est juste, lui aussi.'], ['C’est le domicile compressé standard des données HDR sur ordinateur de bureau et sur console.', 'Les cartes d’environnement sont l’usage vedette : un ciel capturé ou un environnement rendu, avec tous ses reflets et ses disques solaires, stockés à un octet par pixel au lieu des huit octets par pixel qu’une texture demi-flottante non compressée coûterait — et échantillonnés constamment, depuis chaque surface réfléchissante, alors l’économie de bande passante compte autant que la mémoire.', 'Les cartes de lumière HDR vivent ici aussi, et les textures sources HDR en général : tout ce qui est créé en lumière linéaire et doit être livré dans un jeu ou une application.', 'Une absence à connaître : il n’y a pas de canal alpha.', 'BC6H, c’est la couleur seulement.', 'L’alpha appartient à BC7, le membre LDR de la famille, et les données HDR qui ont vraiment besoin d’un canal alpha vont ailleurs — habituellement en demi-flottant ordinaire.', 'Dans son travail, pourtant, rien dans BC6H n’est un compromis à gérer.', 'Vous compressez, vous échantillonnez, vous obtenez de la lumière.'], ['Ce qui nous amène à la comparaison dont il est vraiment question dans cette paire d’épisodes.', 'BC6H et RGBM règlent le même problème — des données HDR, des bits limités — par des extrémités opposées.', 'BC6H est un vrai format : le matériel le connaît, le décompresse à l’échantillonnage, filtre correctement la lumière décodée, et ne demande rien à votre shader.', 'Ses valeurs sont de la lumière linéaire dès le départ ; il n’y a aucun réglage à ajuster et aucun décodage à écrire.', 'RGBM est ce vers quoi vous vous tournez quand rien de tout cela n’est offert — quand le matériel vous donne une texture ordinaire de huit bits et un canal alpha et vous souhaite bonne chance.', 'L’un est de la compression.', 'L’autre est une astuce.', 'Si votre plateforme a BC6H, et sur ordinateur de bureau et sur console elle l’a, l’astuce prend sa retraite : vos textures HDR vivent dans un format qui les traite comme de la lumière du début à la fin.']]

ES = [['Cuando los datos HDR merecen algo mejor que un truco, obtienen un formato propio.', 'BC6H es compresión por bloques construida para HDR, de la misma familia BPTC que BC7.', 'Como todo formato por bloques, no almacena los píxeles uno por uno.', 'Almacena la textura en bloques de cuatro por cuatro, y cada bloque cuesta ciento veintiocho bits: ocho bits por píxel, exactamente lo que cuesta una textura ordinaria de ocho bits.', 'La diferencia es lo que significan esos bits.', 'BC6H almacena valores lineales en todo el rango de media precisión flotante: luz real, desde cero hasta el tope de la media precisión, sin curva de transferencia, sin truco de codificación.', 'Viene en dos modos.', 'Media precisión sin signo, para la luz y el color, que nunca bajan de cero.', 'Y media precisión con signo, para los datos que sí pueden.', 'En ambos casos, lo que sale del muestreador es luz, lista para el pipeline.'], ['¿Cómo metes dieciséis píxeles HDR en ciento veintiocho bits?', 'El bloque no almacena los píxeles.', 'Almacena una receta para reconstruirlos.', 'Cada bloque lleva extremos — un par de colores en media precisión flotante que anclan un pequeño degradado — y, para cada píxel, un pequeño índice que dice dónde se sitúa a lo largo de ese degradado.', 'Lees un píxel, y el hardware mezcla los extremos según el peso de ese píxel.', 'Un solo degradado no siempre basta, así que los bloques pueden dividirse en particiones: dos regiones dentro del mismo bloque, cada una con sus propios extremos, para que un borde duro que cruza el bloque se mantenga duro en lugar de difuminarse en el degradado.', 'Tiene pérdidas — dieciséis píxeles arbitrarios no sobrevivirán el viaje con exactitud — pero los extremos son valores de media precisión, así que la receta es precisa, y en la práctica la calidad es alta.', 'Y la decodificación no te cuesta nada: como en todo formato por bloques, ocurre en la unidad de texturas, al muestrear, gratis.', 'Lo que el filtro promedia después es luz decodificada y lineal — así que el filtrado también es correcto.'], ['Este es el hogar comprimido estándar para los datos HDR en escritorio y consola.', 'Los mapas de entorno son el uso estrella: un cielo capturado o un entorno renderizado, con todos sus brillos y discos solares, almacenado a un byte por píxel en lugar de los ocho bytes por píxel que costaría una textura de media precisión sin comprimir — y muestreado constantemente, desde cada superficie reflectante, así que el ahorro de ancho de banda importa tanto como la memoria.', 'Los mapas de luz HDR también viven aquí, y las texturas fuente HDR en general: cualquier cosa creada en luz lineal que tenga que viajar en un juego o una aplicación.', 'Una ausencia que debes conocer: no hay canal alfa.', 'BC6H es solo color.', 'El alfa pertenece a BC7, el miembro LDR de la familia, y los datos HDR que de verdad necesitan un canal alfa van a otra parte — normalmente, media precisión sin comprimir.', 'Dentro de su trabajo, sin embargo, nada en BC6H es un compromiso que debas gestionar.', 'Comprime, muestrea y obtienes luz.'], ['Lo que nos lleva a la comparación de la que realmente trata este par de episodios.', 'BC6H y RGBM resuelven el mismo problema — datos HDR, bits limitados — desde extremos opuestos.', 'BC6H es un formato real: el hardware lo conoce, lo descomprime al muestrear, filtra correctamente la luz decodificada y no le pide nada a tu shader.', 'Sus valores son luz lineal desde el principio; no hay ningún dial que ajustar ni ninguna decodificación que escribir.', 'RGBM es a lo que recurres cuando nada de eso está disponible — cuando el hardware te da una textura ordinaria de ocho bits y un canal alfa y te desea suerte.', 'Uno es compresión.', 'El otro es un truco.', 'Si tu plataforma tiene BC6H, y en escritorio y consola lo tiene, el truco se retira: tus texturas HDR viven en un formato que las trata como luz de principio a fin.']]

IT = [['Quando i dati HDR meritano qualcosa di meglio di un trucco, ottengono un formato tutto loro.', 'BC6H è una compressione a blocchi costruita per l’HDR, della stessa famiglia BPTC di BC7.', 'Come ogni formato a blocchi, non memorizza i pixel uno per uno.', 'Memorizza la texture in blocchi di quattro per quattro, e ogni blocco costa centoventotto bit — otto bit per pixel, esattamente quanto costa una normale texture a otto bit.', 'La differenza è cosa significano quei bit.', 'BC6H memorizza valori lineari in tutto l’intervallo dei half float: luce vera, da zero fino al massimo del half float, nessuna curva di trasferimento, nessun trucco di codifica.', 'Esiste in due modalità.', 'Half non firmato, per luce e colore, che non scendono mai sotto zero.', 'E half firmato, per i dati che possono farlo.', 'In entrambi i casi, ciò che esce dal campionatore è luce, pronta per la pipeline.'], ['Come fai entrare sedici pixel HDR in centoventotto bit?', 'Il blocco non memorizza i pixel.', 'Memorizza una ricetta per ricostruirli.', 'Ogni blocco porta degli endpoint — una coppia di colori half float che ancorano un piccolo gradiente — e, per ogni pixel, un piccolo indice che dice dove si trova lungo quel gradiente.', 'Leggi un pixel, e l’hardware miscela gli endpoint in base al peso di quel pixel.', 'Un solo gradiente non basta sempre, così i blocchi possono dividersi in partizioni: due regioni dentro lo stesso blocco, ciascuna con i propri endpoint, così un bordo netto che attraversa il blocco resta netto invece di smarrirsi nel gradiente.', 'È con perdita — sedici pixel arbitrari non sopravvivranno esattamente al viaggio — ma gli endpoint sono half float, quindi la ricetta è precisa, e in pratica la qualità è alta.', 'E la decodifica non ti costa nulla: come ogni formato a blocchi, avviene nell’unità texture, al campionamento, gratis.', 'Ciò che il filtro media dopo è luce decodificata e lineare — così anche il filtraggio è corretto.'], ['Questa è la casa compressa standard per i dati HDR su desktop e console.', 'Le mappe di ambiente sono l’uso di punta: un cielo catturato o un ambiente renderizzato, con tutti i riflessi e i dischi solari, memorizzato a un byte per pixel invece degli otto byte per pixel che costerebbe una texture half float non compressa — e campionato costantemente, da ogni superficie riflettente, così il risparmio di banda conta quanto la memoria.', 'Anche le lightmap HDR vivono qui, e le texture sorgente HDR in generale: qualsiasi cosa creata in luce lineare che debba viaggiare in un gioco o in un’applicazione.', 'Un’assenza da conoscere: non c’è un canale alfa.', 'BC6H è solo colore.', 'L’alfa appartiene a BC7, il membro LDR della famiglia, e i dati HDR che hanno davvero bisogno di un canale alfa vanno altrove — di solito half float semplice.', 'Nel suo lavoro, però, nulla in BC6H è un compromesso da gestire.', 'Comprimi, campioni, ottieni luce.'], ['Il che ci porta al confronto di cui parla davvero questa coppia di episodi.', 'BC6H e RGBM risolvono lo stesso problema — dati HDR, bit limitati — da estremi opposti.', 'BC6H è un formato vero: l’hardware lo conosce, lo decomprime al campionamento, filtra correttamente la luce decodificata e non chiede nulla al tuo shader.', 'I suoi valori sono luce lineare fin dall’inizio; non c’è nessuna manopola da regolare e nessuna decodifica da scrivere.', 'RGBM è ciò a cui ricorri quando nulla di tutto questo è disponibile — quando l’hardware ti dà una normale texture a otto bit e un canale alfa e ti augura buona fortuna.', 'Uno è compressione.', 'L’altro è un trucco.', 'Se la tua piattaforma ha BC6H, e su desktop e console ce l’ha, il trucco va in pensione: le tue texture HDR vivono in un formato che le tratta come luce dall’inizio alla fine.']]

PT_BR = [['Quando os dados HDR merecem algo melhor que um truque, eles ganham um formato próprio.', 'O BC6H é uma compressão em blocos feita para HDR, da mesma família BPTC do BC7.', 'Como todo formato em blocos, ele não armazena os pixels um por um.', 'Ele armazena a textura em blocos de quatro por quatro, e cada bloco custa cento e vinte e oito bits — oito bits por pixel, exatamente o que custa uma textura comum de oito bits.', 'A diferença é o que esses bits significam.', 'O BC6H armazena valores lineares em toda a faixa do half float: luz de verdade, de zero até o topo do half float, sem curva de transferência, sem truque de codificação.', 'Ele vem em dois modos.', 'Half sem sinal, para luz e cor, que nunca ficam abaixo de zero.', 'E half com sinal, para os dados que podem ficar.', 'De qualquer forma, o que sai do sampler é luz, pronta para o pipeline.'], ['Como você coloca dezesseis pixels HDR em cento e vinte e oito bits?', 'O bloco não armazena os pixels.', 'Ele armazena uma receita para reconstruí-los.', 'Cada bloco carrega endpoints — um par de cores em half float que ancoram um pequeno gradiente — e, para cada pixel, um pequeno índice dizendo onde ele fica ao longo desse gradiente.', 'Você lê um pixel, e o hardware mistura os endpoints pelo peso daquele pixel.', 'Um gradiente nem sempre basta, então os blocos podem se dividir em partições: duas regiões dentro do mesmo bloco, cada uma com os seus próprios endpoints, para que uma borda dura que atravessa o bloco continue dura em vez de se borrar no gradiente.', 'É com perdas — dezesseis pixels arbitrários não vão sobreviver exatamente à viagem — mas os endpoints são half floats, então a receita é precisa, e na prática a qualidade é alta.', 'E a decodificação não custa nada para você: como todo formato em blocos, ela acontece na unidade de textura, na amostragem, de graça.', 'O que o filtro tira a média depois é luz decodificada e linear — então a filtragem também está certa.'], ['Esta é a casa comprimida padrão para dados HDR no desktop e no console.', 'Os mapas de ambiente são o uso principal: um céu capturado ou um ambiente renderizado, com todos os brilhos e discos de sol, armazenado a um byte por pixel em vez dos oito bytes por pixel que uma textura half float sem compressão custaria — e amostrado constantemente, de cada superfície reflexiva, então a economia de banda importa tanto quanto a memória.', 'Os lightmaps HDR também moram aqui, e as texturas-fonte HDR em geral: qualquer coisa criada em luz linear que precise ser entregue em um jogo ou aplicativo.', 'Uma ausência para você conhecer: não há canal alfa.', 'O BC6H é só cor.', 'O alfa pertence ao BC7, o membro LDR da família, e os dados HDR que realmente precisam de um canal alfa vão para outro lugar — normalmente half float puro.', 'Dentro do trabalho dele, porém, nada no BC6H é um compromisso que você precise gerenciar.', 'Você comprime, você amostra, você obtém luz.'], ['O que nos leva à comparação que este par de episódios realmente discute.', 'BC6H e RGBM resolvem o mesmo problema — dados HDR, bits limitados — a partir de extremos opostos.', 'O BC6H é um formato de verdade: o hardware o conhece, o descomprime na amostragem, filtra a luz decodificada corretamente e não pede nada ao seu shader.', 'Os valores dele são luz linear desde o começo; não há nenhum botão para ajustar e nenhuma decodificação para escrever.', 'O RGBM é aquilo a que você recorre quando nada disso está disponível — quando o hardware lhe dá uma textura comum de oito bits e um canal alfa e deseja boa sorte.', 'Um é compressão.', 'O outro é um truque.', 'Se a sua plataforma tem BC6H, e no desktop e no console ela tem, o truque se aposenta: as suas texturas HDR vivem em um formato que as trata como luz do começo ao fim.']]

PT_PT = [['Quando os dados HDR merecem algo melhor do que um truque, ganham um formato só seu.', 'O BC6H é uma compressão em blocos feita para HDR, da mesma família BPTC do BC7.', 'Como todos os formatos em blocos, não armazena os píxeis um a um.', 'Armazena a textura em blocos de quatro por quatro, e cada bloco custa cento e vinte e oito bits — oito bits por píxel, exatamente o que custa uma textura comum de oito bits.', 'A diferença está no que esses bits significam.', 'O BC6H armazena valores lineares em toda a gama do half float: luz a sério, de zero até ao topo do half float, sem curva de transferência, sem truque de codificação.', 'Existe em dois modos.', 'Half sem sinal, para a luz e a cor, que nunca descem abaixo de zero.', 'E half com sinal, para os dados que podem descer.', 'Seja como for, o que sai do sampler é luz, pronta para o pipeline.'], ['Como é que se colocam dezasseis píxeis HDR em cento e vinte e oito bits?', 'O bloco não armazena os píxeis.', 'Armazena uma receita para os reconstruir.', 'Cada bloco transporta endpoints — um par de cores em half float que ancoram um pequeno gradiente — e, para cada píxel, um pequeno índice que diz onde ele se situa ao longo desse gradiente.', 'Lê-se um píxel, e o hardware mistura os endpoints pelo peso desse píxel.', 'Um gradiente nem sempre chega, por isso os blocos podem dividir-se em partições: duas regiões dentro do mesmo bloco, cada uma com os seus próprios endpoints, para que uma aresta dura que atravessa o bloco se mantenha dura em vez de se esbater no gradiente.', 'Tem perdas — dezasseis píxeis arbitrários não sobrevivem exatamente à viagem — mas os endpoints são half floats, logo a receita é precisa, e na prática a qualidade é elevada.', 'E a descodificação não custa nada: como em todos os formatos em blocos, acontece na unidade de textura, na amostragem, gratuitamente.', 'Aquilo de que o filtro faz a média a seguir é luz descodificada e linear — por isso a filtragem também está certa.'], ['Esta é a casa comprimida padrão para os dados HDR no computador e na consola.', 'Os mapas de ambiente são a utilização principal: um céu capturado ou um ambiente renderizado, com todos os brilhos e discos solares, armazenado a um byte por píxel em vez dos oito bytes por píxel que custaria uma textura half float sem compressão — e amostrado constantemente, a partir de cada superfície refletora, por isso a poupança de largura de banda importa tanto como a memória.', 'Os lightmaps HDR também vivem aqui, e as texturas de origem HDR em geral: tudo o que é criado em luz linear e tem de ser entregue num jogo ou numa aplicação.', 'Uma ausência a conhecer: não existe canal alfa.', 'O BC6H é só cor.', 'O alfa pertence ao BC7, o membro LDR da família, e os dados HDR que precisam mesmo de um canal alfa vão para outro lado — normalmente half float simples.', 'Dentro da sua função, porém, nada no BC6H é um compromisso que seja preciso gerir.', 'Comprime-se, amostra-se, obtém-se luz.'], ['O que nos traz à comparação de que este par de episódios realmente trata.', 'O BC6H e o RGBM resolvem o mesmo problema — dados HDR, bits limitados — a partir de extremos opostos.', 'O BC6H é um formato a sério: o hardware conhece-o, descomprime-o na amostragem, filtra a luz descodificada corretamente e não pede nada ao shader.', 'Os seus valores são luz linear desde o início; não há nenhum botão para afinar nem nenhuma descodificação para escrever.', 'O RGBM é aquilo a que se recorre quando nada disso está disponível — quando o hardware dá uma textura comum de oito bits e um canal alfa e deseja boa sorte.', 'Um é compressão.', 'O outro é um truque.', 'Se a plataforma tem BC6H, e no computador e na consola tem, o truque reforma-se: as texturas HDR vivem num formato que as trata como luz do princípio ao fim.']]

ZH = [['当 HDR 数据值得比一个小把戏更好的待遇时,它就会得到一个专属的格式。', 'BC6H 是为 HDR 而建的块压缩,来自与 BC7 相同的 BPTC 家族。', '和所有块格式一样,它并不逐个存储像素。', '它把纹理存放在四乘四的块中,每个块花费一百二十八比特——每像素八比特,正好是一款普通的八比特纹理的成本。', '区别在于这些比特意味着什么。', 'BC6H 在整个半浮点范围内存储线性值:真实的光,从零一直到半浮点的顶部,没有传递曲线,没有编码把戏。', '它有两种模式。', '无符号半浮点,用于光和颜色,它们永远不会低于零。', '还有有符号半浮点,用于可以低于零的数据。', '无论哪种,从采样器里出来的都是光,已经为管线准备就绪。'], ['你怎么把十六个 HDR 像素塞进一百二十八比特里?', '这个块并不存储像素本身。', '它存储的是一份重建像素的配方。', '每个块都带有端点——一对半浮点颜色,锚定出一个小小的渐变——并且为每个像素带有一个小小的索引,说明它位于这个渐变的什么位置。', '读取一个像素,硬件就按那个像素的权重把两个端点混合起来。', '一个渐变并不总是够用,所以块可以拆分成多个分区:同一个块内的两个区域,各自拥有自己的端点,这样一条穿过块的硬边缘就会保持锐利,而不是糊进渐变里。', '它是有损的——十六个任意像素无法原封不动地完成这趟旅程——但端点是半浮点数,所以这份配方很精确,实际质量也很高。', '而且解码不花你任何代价:和所有块格式一样,它发生在纹理单元里,在采样时,免费完成。', '过滤器之后求平均的,是已经解码的线性光——所以过滤也是正确的。'], ['这是桌面和主机平台上 HDR 数据标准的压缩之家。', '环境贴图是最主要的用途:一片被捕捉的天空或一个渲染出的环境,带着所有的高光和太阳圆盘,以每像素一个字节存储,而不是未压缩的半浮点纹理所需的每像素八个字节——而且它被不断地采样,来自每一个反射表面,所以带宽的节省和内存一样重要。', 'HDR 光照贴图也住在这里,HDR 源纹理一般也是:任何以线性光创作、必须随游戏或应用交付的东西。', '有一个缺失需要知道:没有 alpha 通道。', 'BC6H 只有颜色。', 'Alpha 属于 BC7,这个家族的 LDR 成员,而真正需要 alpha 通道的 HDR 数据会去别处——通常是普通的半浮点。', '不过在它的本职工作之内,BC6H 没有任何需要你去管理的妥协。', '你压缩,你采样,你得到光。'], ['这就引出了这一对剧集真正要谈的比较。', 'BC6H 和 RGBM 从相反的两端解决同一个问题——HDR 数据,有限的比特。', 'BC6H 是一个真正的格式:硬件认识它,在采样时解压它,正确地过滤解码后的光,并且对你的着色器没有任何要求。', '它的值从一开始就是线性光;没有需要调节的旋钮,也没有需要编写的解码。', 'RGBM 是当这一切都不可得时你才会求助的东西——当硬件只给你一张普通的八比特纹理和一个 alpha 通道,并祝你好运的时候。', '一个是压缩。', '另一个是把戏。', '如果你的平台有 BC6H,而在桌面和主机上它确实有,那么这个把戏就可以退休了:你的 HDR 纹理生活在一个从头到尾都把它们当作光来对待的格式里。']]

PA = [['ਜਦੋਂ HDR ਡਾਟਾ ਇੱਕ ਚਾਲ ਤੋਂ ਵਧੀਆ ਚੀਜ਼ ਦਾ ਹੱਕਦਾਰ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਉਸਨੂੰ ਆਪਣਾ ਇੱਕ ਫਾਰਮੈਟ ਮਿਲਦਾ ਹੈ।', 'BC6H HDR ਲਈ ਬਣਾਈ ਗਈ ਬਲਾਕ ਕੰਪਰੈਸ਼ਨ ਹੈ, BC7 ਵਾਲੇ ਉਸੇ BPTC ਪਰਿਵਾਰ ਵਿੱਚੋਂ।', 'ਹਰ ਬਲਾਕ ਫਾਰਮੈਟ ਵਾਂਗ, ਇਹ ਪਿਕਸਲਾਂ ਨੂੰ ਇੱਕ-ਇੱਕ ਕਰਕੇ ਸਟੋਰ ਨਹੀਂ ਕਰਦਾ।', 'ਇਹ ਟੈਕਸਚਰ ਨੂੰ ਚਾਰ-ਬਾਈ-ਚਾਰ ਬਲਾਕਾਂ ਵਿੱਚ ਸਟੋਰ ਕਰਦਾ ਹੈ, ਅਤੇ ਹਰ ਬਲਾਕ ਦੀ ਕੀਮਤ ਇੱਕ ਸੌ ਅਠਾਈ ਬਿੱਟ ਹੈ — ਅੱਠ ਬਿੱਟ ਪ੍ਰਤੀ ਪਿਕਸਲ, ਬਿਲਕੁਲ ਉਹੀ ਜੋ ਇੱਕ ਆਮ ਅੱਠ-ਬਿੱਟ ਟੈਕਸਚਰ ਦੀ ਕੀਮਤ ਹੈ।', 'ਫਰਕ ਇਹ ਹੈ ਕਿ ਉਹਨਾਂ ਬਿੱਟਾਂ ਦਾ ਮਤਲਬ ਕੀ ਹੈ।', 'BC6H ਅੱਧ-ਫਲੋਟ ਸੀਮਾ ਵਿੱਚ ਲੀਨੀਅਰ ਮੁੱਲ ਸਟੋਰ ਕਰਦਾ ਹੈ: ਅਸਲ ਰੋਸ਼ਨੀ, ਜ਼ੀਰੋ ਤੋਂ ਲੈ ਕੇ ਅੱਧ-ਫਲੋਟ ਦੇ ਸਿਖਰ ਤੱਕ, ਕੋਈ ਟ੍ਰਾਂਸਫਰ ਵਕਰ ਨਹੀਂ, ਕੋਈ ਏਨਕੋਡਿੰਗ ਚਾਲ ਨਹੀਂ।', 'ਇਹ ਦੋ ਮੋਡਾਂ ਵਿੱਚ ਆਉਂਦਾ ਹੈ।', 'ਅਣਸਾਈਨਡ ਅੱਧ, ਰੋਸ਼ਨੀ ਅਤੇ ਰੰਗ ਲਈ, ਜੋ ਕਦੇ ਜ਼ੀਰੋ ਤੋਂ ਹੇਠਾਂ ਨਹੀਂ ਜਾਂਦੇ।', 'ਅਤੇ ਸਾਈਨਡ ਅੱਧ, ਉਸ ਡਾਟੇ ਲਈ ਜੋ ਜਾ ਸਕਦਾ ਹੈ।', 'ਕਿਸੇ ਵੀ ਤਰ੍ਹਾਂ, ਸੈਂਪਲਰ ਵਿੱਚੋਂ ਜੋ ਬਾਹਰ ਆਉਂਦਾ ਹੈ ਉਹ ਰੋਸ਼ਨੀ ਹੈ, ਪਾਈਪਲਾਈਨ ਲਈ ਤਿਆਰ।'], ['ਤੁਸੀਂ ਸੋਲਾਂ HDR ਪਿਕਸਲਾਂ ਨੂੰ ਇੱਕ ਸੌ ਅਠਾਈ ਬਿੱਟਾਂ ਵਿੱਚ ਕਿਵੇਂ ਫਿੱਟ ਕਰਦੇ ਹੋ?', 'ਬਲਾਕ ਪਿਕਸਲਾਂ ਨੂੰ ਸਟੋਰ ਨਹੀਂ ਕਰਦਾ।', 'ਇਹ ਉਹਨਾਂ ਨੂੰ ਮੁੜ ਬਣਾਉਣ ਦੀ ਇੱਕ ਵਿਧੀ ਸਟੋਰ ਕਰਦਾ ਹੈ।', 'ਹਰ ਬਲਾਕ ਵਿੱਚ ਐਂਡਪੁਆਇੰਟ ਹੁੰਦੇ ਹਨ — ਅੱਧ-ਫਲੋਟ ਰੰਗਾਂ ਦੀ ਇੱਕ ਜੋੜੀ ਜੋ ਇੱਕ ਛੋਟੇ ਗ੍ਰੇਡੀਐਂਟ ਨੂੰ ਸਥਿਰ ਕਰਦੀ ਹੈ — ਅਤੇ ਹਰ ਪਿਕਸਲ ਲਈ, ਇੱਕ ਛੋਟਾ ਸੂਚਕਾਂਕ ਜੋ ਦੱਸਦਾ ਹੈ ਕਿ ਉਹ ਉਸ ਗ੍ਰੇਡੀਐਂਟ ਦੇ ਨਾਲ ਕਿੱਥੇ ਬੈਠਦਾ ਹੈ।', 'ਇੱਕ ਪਿਕਸਲ ਪੜ੍ਹੋ, ਅਤੇ ਹਾਰਡਵੇਅਰ ਉਸ ਪਿਕਸਲ ਦੇ ਭਾਰ ਨਾਲ ਐਂਡਪੁਆਇੰਟਾਂ ਨੂੰ ਮਿਲਾ ਦਿੰਦਾ ਹੈ।', 'ਇੱਕ ਗ੍ਰੇਡੀਐਂਟ ਹਮੇਸ਼ਾ ਕਾਫੀ ਨਹੀਂ ਹੁੰਦਾ, ਇਸ ਲਈ ਬਲਾਕ ਭਾਗਾਂ ਵਿੱਚ ਵੰਡੇ ਜਾ ਸਕਦੇ ਹਨ: ਇੱਕੋ ਬਲਾਕ ਦੇ ਅੰਦਰ ਦੋ ਖੇਤਰ, ਹਰ ਇੱਕ ਦੇ ਆਪਣੇ ਐਂਡਪੁਆਇੰਟ, ਤਾਂ ਜੋ ਬਲਾਕ ਵਿੱਚੋਂ ਲੰਘਦਾ ਇੱਕ ਸਖਤ ਕਿਨਾਰਾ ਗ੍ਰੇਡੀਐਂਟ ਵਿੱਚ ਘੁਲਣ ਦੀ ਬਜਾਏ ਸਖਤ ਰਹੇ।', 'ਇਹ ਨੁਕਸਾਨ ਵਾਲਾ ਹੈ — ਸੋਲਾਂ ਮਨਮਰਜ਼ੀ ਦੇ ਪਿਕਸਲ ਸਫਰ ਤੋਂ ਬਿਲਕੁਲ ਉਵੇਂ ਨਹੀਂ ਬਚਣਗੇ — ਪਰ ਐਂਡਪੁਆਇੰਟ ਅੱਧ-ਫਲੋਟ ਹਨ, ਇਸ ਲਈ ਵਿਧੀ ਇੱਕ ਸਟੀਕ ਵਿਧੀ ਹੈ, ਅਤੇ ਅਮਲ ਵਿੱਚ ਗੁਣਵੱਤਾ ਉੱਚੀ ਹੈ।', 'ਅਤੇ ਡੀਕੋਡ ਦੀ ਤੁਹਾਨੂੰ ਕੋਈ ਕੀਮਤ ਨਹੀਂ ਚੁਕਾਉਣੀ ਪੈਂਦੀ: ਹਰ ਬਲਾਕ ਫਾਰਮੈਟ ਵਾਂਗ, ਇਹ ਟੈਕਸਚਰ ਯੂਨਿਟ ਵਿੱਚ, ਸੈਂਪਲਿੰਗ ਵੇਲੇ, ਮੁਫਤ ਹੁੰਦਾ ਹੈ।', 'ਫਿਲਟਰ ਜਿਸ ਚੀਜ਼ ਦੀ ਔਸਤ ਕੱਢਦਾ ਹੈ ਉਹ ਡੀਕੋਡ ਕੀਤੀ, ਲੀਨੀਅਰ ਰੋਸ਼ਨੀ ਹੈ — ਇਸ ਲਈ ਫਿਲਟਰਿੰਗ ਵੀ ਸਹੀ ਹੈ।'], ['ਇਹ ਡੈਸਕਟਾਪ ਅਤੇ ਕੰਸੋਲ ਉੱਤੇ HDR ਡਾਟੇ ਲਈ ਮਿਆਰੀ ਕੰਪਰੈੱਸਡ ਘਰ ਹੈ।', 'ਇਨਵਾਇਰਨਮੈਂਟ ਮੈਪ ਸਭ ਤੋਂ ਵੱਡੀ ਵਰਤੋਂ ਹਨ: ਇੱਕ ਕੈਪਚਰ ਕੀਤਾ ਅਸਮਾਨ ਜਾਂ ਇੱਕ ਰੈਂਡਰ ਕੀਤਾ ਆਲਾ-ਦੁਆਲਾ, ਸਾਰੀਆਂ ਹਾਈਲਾਈਟਾਂ ਅਤੇ ਸੂਰਜ ਦੀਆਂ ਡਿਸਕਾਂ ਸਮੇਤ, ਅੱਠ ਬਾਈਟ ਪ੍ਰਤੀ ਪਿਕਸਲ ਦੀ ਬਜਾਏ ਇੱਕ ਬਾਈਟ ਪ੍ਰਤੀ ਪਿਕਸਲ ਉੱਤੇ ਸਟੋਰ ਕੀਤਾ ਗਿਆ ਜੋ ਇੱਕ ਅਣਕੰਪਰੈੱਸਡ ਅੱਧ-ਫਲੋਟ ਟੈਕਸਚਰ ਦੀ ਕੀਮਤ ਹੁੰਦੀ — ਅਤੇ ਹਰ ਪ੍ਰਤੀਬਿੰਬਤ ਸਤਹ ਤੋਂ ਲਗਾਤਾਰ ਸੈਂਪਲ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਇਸ ਲਈ ਬੈਂਡਵਿਡਥ ਦੀ ਬਚਤ ਮੈਮੋਰੀ ਜਿੰਨੀ ਹੀ ਮਹੱਤਵਪੂਰਨ ਹੈ।', 'HDR ਲਾਈਟਮੈਪ ਵੀ ਇੱਥੇ ਰਹਿੰਦੇ ਹਨ, ਅਤੇ ਆਮ ਤੌਰ ਉੱਤੇ HDR ਸਰੋਤ ਟੈਕਸਚਰ ਵੀ: ਲੀਨੀਅਰ ਰੋਸ਼ਨੀ ਵਿੱਚ ਬਣਾਈ ਗਈ ਕੋਈ ਵੀ ਚੀਜ਼ ਜੋ ਕਿਸੇ ਖੇਡ ਜਾਂ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਜਾਣੀ ਹੋਵੇ।', 'ਇੱਕ ਗੈਰ-ਹਾਜ਼ਰੀ ਜਾਣਨ ਵਾਲੀ ਹੈ: ਕੋਈ ਅਲਫਾ ਚੈਨਲ ਨਹੀਂ ਹੈ।', 'BC6H ਸਿਰਫ ਰੰਗ ਹੈ।', 'ਅਲਫਾ BC7 ਦਾ ਹੈ, ਪਰਿਵਾਰ ਦਾ LDR ਮੈਂਬਰ, ਅਤੇ HDR ਡਾਟਾ ਜਿਸਨੂੰ ਸੱਚਮੁੱਚ ਇੱਕ ਅਲਫਾ ਚੈਨਲ ਚਾਹੀਦਾ ਹੈ ਉਹ ਕਿਤੇ ਹੋਰ ਜਾਂਦਾ ਹੈ — ਆਮ ਤੌਰ ਉੱਤੇ ਸਾਦਾ ਅੱਧ-ਫਲੋਟ।', 'ਆਪਣੇ ਕੰਮ ਦੇ ਅੰਦਰ, ਹਾਲਾਂਕਿ, BC6H ਬਾਰੇ ਕੁਝ ਵੀ ਅਜਿਹਾ ਸਮਝੌਤਾ ਨਹੀਂ ਹੈ ਜਿਸਦਾ ਤੁਸੀਂ ਪ੍ਰਬੰਧ ਕਰੋ।', 'ਤੁਸੀਂ ਕੰਪਰੈੱਸ ਕਰਦੇ ਹੋ, ਤੁਸੀਂ ਸੈਂਪਲ ਕਰਦੇ ਹੋ, ਤੁਹਾਨੂੰ ਰੋਸ਼ਨੀ ਮਿਲਦੀ ਹੈ।'], ['ਜੋ ਸਾਨੂੰ ਉਸ ਤੁਲਨਾ ਵੱਲ ਲਿਆਉਂਦਾ ਹੈ ਜਿਸ ਬਾਰੇ ਐਪੀਸੋਡਾਂ ਦੀ ਇਹ ਜੋੜੀ ਅਸਲ ਵਿੱਚ ਹੈ।', 'BC6H ਅਤੇ RGBM ਇੱਕੋ ਸਮੱਸਿਆ ਨੂੰ — HDR ਡਾਟਾ, ਸੀਮਤ ਬਿੱਟ — ਉਲਟ ਸਿਰਿਆਂ ਤੋਂ ਹੱਲ ਕਰਦੇ ਹਨ।', 'BC6H ਇੱਕ ਅਸਲ ਫਾਰਮੈਟ ਹੈ: ਹਾਰਡਵੇਅਰ ਇਸਨੂੰ ਜਾਣਦਾ ਹੈ, ਸੈਂਪਲਿੰਗ ਵੇਲੇ ਇਸਨੂੰ ਡੀਕੰਪਰੈੱਸ ਕਰਦਾ ਹੈ, ਡੀਕੋਡ ਕੀਤੀ ਰੋਸ਼ਨੀ ਨੂੰ ਸਹੀ ਢੰਗ ਨਾਲ ਫਿਲਟਰ ਕਰਦਾ ਹੈ, ਅਤੇ ਤੁਹਾਡੇ ਸ਼ੇਡਰ ਤੋਂ ਕੁਝ ਨਹੀਂ ਮੰਗਦਾ।', 'ਇਸਦੇ ਮੁੱਲ ਸ਼ੁਰੂ ਤੋਂ ਹੀ ਲੀਨੀਅਰ ਰੋਸ਼ਨੀ ਹਨ; ਕੋਈ ਡਾਇਲ ਠੀਕ ਕਰਨ ਵਾਲਾ ਨਹੀਂ ਅਤੇ ਕੋਈ ਡੀਕੋਡ ਲਿਖਣ ਵਾਲਾ ਨਹੀਂ।', 'RGBM ਉਹ ਹੈ ਜਿਸ ਵੱਲ ਤੁਸੀਂ ਉਦੋਂ ਜਾਂਦੇ ਹੋ ਜਦੋਂ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੁਝ ਵੀ ਪੇਸ਼ਕਸ਼ ਉੱਤੇ ਨਹੀਂ ਹੁੰਦਾ — ਜਦੋਂ ਹਾਰਡਵੇਅਰ ਤੁਹਾਨੂੰ ਇੱਕ ਆਮ ਅੱਠ-ਬਿੱਟ ਟੈਕਸਚਰ ਅਤੇ ਇੱਕ ਅਲਫਾ ਚੈਨਲ ਦਿੰਦਾ ਹੈ ਅਤੇ ਤੁਹਾਨੂੰ ਕਿਸਮਤ ਦੀ ਕਾਮਨਾ ਕਰਦਾ ਹੈ।', 'ਇੱਕ ਕੰਪਰੈਸ਼ਨ ਹੈ।', 'ਦੂਜਾ ਇੱਕ ਚਾਲ ਹੈ।', 'ਜੇ ਤੁਹਾਡੇ ਪਲੇਟਫਾਰਮ ਕੋਲ BC6H ਹੈ, ਅਤੇ ਡੈਸਕਟਾਪ ਅਤੇ ਕੰਸੋਲ ਉੱਤੇ ਹੈ, ਤਾਂ ਚਾਲ ਸੇਵਾਮੁਕਤ ਹੋ ਜਾਂਦੀ ਹੈ: ਤੁਹਾਡੇ HDR ਟੈਕਸਚਰ ਇੱਕ ਅਜਿਹੇ ਫਾਰਮੈਟ ਵਿੱਚ ਰਹਿੰਦੇ ਹਨ ਜੋ ਉਹਨਾਂ ਨੂੰ ਸਾਰੇ ਰਸਤੇ ਰੋਸ਼ਨੀ ਵਾਂਗ ਮੰਨਦਾ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"ep22-bc6h.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "bc6h.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "A format built for HDR",
              2: "How the block works",
              3: "Where BC6H lives",
              4: "Compression, or a trick"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Episode 21 — What is BC6H? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 4, 2026) — native-speaker review recommended before publishing.",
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
