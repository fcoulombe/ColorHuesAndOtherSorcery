"""Subtitles for the ISO episode — H.264

Created Dec 20, 2026, with the episode (Ep55 of the 88-episode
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

Outputs: subtitles/h264.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/h264.en.studio.srt (English, pre-shifted by the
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




FR = [
 ["H.264 porte plus de noms que n'importe quel codec de cette série.", "Pour le monde de la diffusion, c'est H.264, une recommandation de l'ITU, l'Union internationale des télécommunications.", "Pour le monde MPEG, c'est MPEG-4 AVC — Advanced Video Coding — la partie dix de la suite MPEG-4, la norme 14496-10, de l'ISO et de la CEI.", "Ce ne sont pas deux codecs similaires.", "C'est un seul texte avec deux couvertures, écrit par une seule équipe : la Joint Video Team, formée en 2001 lorsque les experts vidéo de l'ITU et MPEG se sont assis ensemble.", "Leur mandat était brutal — prendre le codage vidéo de l'époque, MPEG-2, et diviser par deux le débit dont il avait besoin pour la même qualité d'image.", "En mai 2003, après un an et demi, la première version de la norme était terminée.", "Ce qu'ils ont livré n'était pas un ajustement de MPEG-2.", "C'était un affûtage de chaque étape que l'épisode précédent a présentée : deviner l'image, envoyer la différence, emballer le résultat.", "H.264 devine mieux, à chaque étape."],
 ['Commencez par le mouvement.', "Les anciens codecs prédisaient le mouvement dans une seule taille de bloc fixe ; H.264 taille chaque bloc pour s'adapter à ce qui bouge — un grand bloc pour un lent panoramique sur un mur plat.", 'Un meilleur ajustement signifie un reste plus petit.', "Ensuite, la prédiction à l'intérieur de l'image elle-même.", "La prédiction intra-image d'avant était grossière — guère plus que la moyenne d'un bloc à partir du bloc précédent.", 'H.264 prédit chaque bloc à partir des pixels reconstruits au-dessus et à sa gauche, et code seulement alors ce que la prédiction a manqué.', "La prédiction entre images va plus loin : les images P de MPEG-2 regardaient une seule image antérieure ; H.264 garde plusieurs images décodées, et chaque bloc choisit celle qui lui correspond — même l'image d'avant une occlusion.", "Plus de candidats, des blocs plus fins, des prédictions de l'intérieur et de l'extérieur : chaque outil seul est modeste.", "Ensemble, ils rétrécissent le résidu d'abord."],
 ["Après la prédiction et la transformation, tout ce qui reste — vecteurs de mouvement, coefficients, décisions — doit encore être écrit en bits, et ici H.264 offre deux emballeurs.", "CAVLC, le codage à longueur variable adaptatif au contexte, attribue des mots de code à partir de tables qui s'adaptent à ce que les blocs voisins viennent de faire ; c'est le plus simple, le plus léger des deux.", "CABAC, le codage arithmétique binaire adaptatif au contexte, va plus loin : il transforme chaque symbole en un flux binaire et le comprime avec un codeur arithmétique dont les probabilités continuent d'apprendre du contexte.", "CABAC emballe plus serré ; il demande aussi plus au décodeur, et c'est pourquoi la norme ne l'impose pas à tout le monde.", "Au lieu de cela, la norme est découpée en profils — des sous-ensembles nommés de ses outils, pour qu'un décodeur n'ait à implémenter que ce dont son travail a besoin.", "Baseline, là dès la première version, est l'ensemble maigre pour la vidéo à faible coût et conversationnelle, et laisse CABAC de côté.", "Main ajoute les images bidirectionnelles et CABAC.", "Et High, ajouté par une extension précoce, a apporté l'ensemble d'outils le plus large des trois — le profil sur lequel la télévision diffusée et le Blu-ray se sont installés."],
 ['Est-ce que ça a marché ?', "Les rapports de l'équipe commune elle-même revendiquent des économies de cinquante pour cent ou plus contre MPEG-2 à qualité égale — la même image pour environ la moitié des bits.", 'Il est devenu un format obligatoire sur Blu-ray et le codec que les systèmes de diffusion ont adopté pour la télévision haute définition.', "Des codecs plus récents l'ont battu en efficacité, mais en décembre 2026 il reste ce que la vidéo a de plus proche d'une langue universelle.", 'Un fil reste pendant, pourtant.', "Un flux H.264 transporte aussi les étiquettes de couleur qui disent comment ces images doivent être lues — les étiquettes qu'un épisode ultérieur démonte sous le nom de CICP."],
]
ES = [
 ["H.264 tiene más nombres que cualquier códec de esta serie.", "Para el mundo de la radiodifusión es H.264, una recomendación de la ITU, la Unión Internacional de Telecomunicaciones.", "Para el mundo MPEG es MPEG-4 AVC — Advanced Video Coding — la parte diez del conjunto MPEG-4, la norma 14496-10, de ISO e IEC.", "No son dos códecs parecidos.", "Son un solo texto con dos portadas, escrito por un solo equipo: el Joint Video Team, formado en 2001 cuando los expertos de vídeo de la ITU y MPEG se sentaron juntos.", "Su encargo fue contundente: tomar la codificación de vídeo de la época, MPEG-2, y reducir a la mitad la tasa de bits que necesitaba para la misma calidad de imagen.", "En mayo de 2003, tras un año y medio, la primera versión de la norma estaba completa.", "Lo que entregaron no fue un retoque de MPEG-2.", "Fue un afilado de cada paso que presentó el episodio anterior: adivinar la imagen, enviar la diferencia, empaquetar el resultado.", "H.264 adivina mejor, en cada paso."],
 ['Empieza por el movimiento.', 'Los códecs antiguos predecían el movimiento en un único tamaño de bloque fijo; H.264 talla cada bloque para ajustarse a lo que se mueve: un bloque grande para una panorámica lenta sobre una pared plana.', 'Un mejor ajuste significa un resto más pequeño.', 'Luego, la predicción dentro del propio fotograma.', 'La predicción dentro del fotograma anterior era burda: poco más que el promedio de un bloque a partir del bloque anterior.', 'H.264 predice cada bloque a partir de los píxeles reconstruidos de arriba y de su izquierda, y solo entonces codifica lo que la predicción falló.', 'La predicción entre fotogramas llega más lejos: los fotogramas P de MPEG-2 miraban una sola imagen anterior; H.264 guarda varias imágenes decodificadas, y cada bloque elige la que coincide con él, incluso la imagen de antes de una oclusión.', 'Más candidatos, bloques más finos, predicciones desde dentro y fuera: cada herramienta por sí sola es modesta.', 'Juntas, encogen el residual primero.'],
 ["Tras la predicción y la transformación, todo lo que queda — vectores de movimiento, coeficientes, decisiones — aún tiene que escribirse en bits, y aquí H.264 ofrece dos empaquetadores.", "CAVLC, codificación de longitud variable adaptativa al contexto, asigna palabras de código desde tablas que se adaptan a lo que los bloques vecinos acaban de hacer; es el más simple y ligero de los dos.", "CABAC, codificación aritmética binaria adaptativa al contexto, va más lejos: convierte cada símbolo en un flujo binario y lo exprime con un codificador aritmético cuyas probabilidades siguen aprendiendo del contexto.", "CABAC empaqueta más apretado; también pide más al decodificador, por lo que la norma no lo impone a todos.", "En su lugar, la norma se corta en perfiles: subconjuntos con nombre de sus herramientas, para que un decodificador solo tenga que implementar lo que su trabajo necesita.", "Baseline, presente desde la primera versión, es el conjunto esbelto para vídeo de bajo coste y conversacional, y deja fuera CABAC.", "Main añade fotogramas bidireccionales y CABAC.", "Y High, añadido por una extensión temprana, trajo el conjunto de herramientas más amplio de los tres: el perfil en el que se instalaron la televisión abierta y el Blu-ray."],
 ['¿Funcionó?', 'Los propios informes del equipo conjunto afirman ahorros del cincuenta por ciento o más frente a MPEG-2 a igual calidad: la misma imagen por aproximadamente la mitad de los bits.', 'Se convirtió en un formato obligatorio en Blu-ray y en el códec que los sistemas de radiodifusión adoptaron para la televisión de alta definición.', 'Códecs más nuevos lo han superado en eficiencia, pero en diciembre de 2026 sigue siendo lo más parecido que el vídeo tiene a un idioma universal.', 'Sin embargo, queda un hilo colgando.', 'Un flujo H.264 también lleva las etiquetas de color que dicen cómo deben leerse esas imágenes — las etiquetas que un episodio posterior desmonta bajo el nombre de CICP.'],
]
IT = [
 ["H.264 ha più nomi di qualsiasi codec di questa serie.", "Per il mondo della radiodiffusione è H.264, una raccomandazione dell'ITU, l'Unione internazionale delle telecomunicazioni.", "Per il mondo MPEG è MPEG-4 AVC — Advanced Video Coding — la parte dieci della suite MPEG-4, la norma 14496-10, di ISO e IEC.", "Non sono due codec simili.", "Sono un unico testo con due copertine, scritto da un'unica squadra: il Joint Video Team, formato nel 2001 quando gli esperti video dell'ITU e MPEG si sono seduti insieme.", "Il loro incarico era brutale — prendere la codifica video dell'epoca, MPEG-2, e dimezzare il bit rate di cui aveva bisogno per la stessa qualità d'immagine.", "Nel maggio 2003, dopo un anno e mezzo, la prima versione della norma era completa.", "Ciò che hanno consegnato non era un ritocco di MPEG-2.", "Era un affilamento di ogni passo che l'episodio precedente ha presentato: indovinare l'immagine, inviare la differenza, impacchettare il risultato.", "H.264 indovina meglio, a ogni passo."],
 ['Iniziate dal movimento.', "I codec più vecchi predicevano il movimento in un'unica dimensione di blocco fissa; H.264 intaglia ogni blocco per adattarsi a ciò che si muove — un blocco grande per una lenta panoramica su un muro piatto.", 'Un adattamento migliore significa un resto più piccolo.', "Poi, la predizione all'interno del fotogramma stesso.", 'La predizione intra-fotogramma precedente era grossolana — poco più della media di un blocco dal blocco precedente.', 'H.264 predice ogni blocco dai pixel ricostruiti sopra e alla sua sinistra, e solo allora codifica ciò che la predizione ha mancato.', "La predizione tra fotogrammi arriva più lontano: i fotogrammi P di MPEG-2 guardavano una sola immagine precedente; H.264 conserva diverse immagini decodificate, e ogni blocco sceglie quella che gli corrisponde — persino l'immagine da prima di un'occlusione.", "Più candidati, blocchi più fini, predizioni dall'interno e dall'esterno: ogni strumento da solo è modesto.", 'Insieme, restringono il residuo per primo.'],
 ["Dopo predizione e trasformazione, tutto ciò che resta — vettori di movimento, coefficienti, decisioni — deve ancora essere scritto in bit, e qui H.264 offre due impacchettatori.", "CAVLC, codifica a lunghezza variabile adattiva al contesto, assegna parole di codice da tabelle che si adattano a ciò che i blocchi vicini hanno appena fatto; è il più semplice, il più leggero dei due.", "CABAC, codifica aritmetica binaria adattiva al contesto, va oltre: trasforma ogni simbolo in un flusso binario e lo comprime con un codificatore aritmetico le cui probabilità continuano a imparare dal contesto.", "CABAC impacchetta più stretto; chiede anche di più al decodificatore, ed è per questo che la norma non lo impone a tutti.", "Invece, la norma è tagliata in profili — sottoinsiemi nominati dei suoi strumenti, così che un decodificatore debba implementare solo ciò di cui il suo lavoro ha bisogno.", "Baseline, presente dalla prima versione, è l'insieme snello per il video a basso costo e conversazionale, e lascia fuori CABAC.", "Main aggiunge i fotogrammi bidirezionali e CABAC.", "E High, aggiunto da un'estensione precoce, ha portato l'insieme di strumenti più ampio dei tre — il profilo su cui si sono installati la televisione trasmessa e il Blu-ray."],
 ['Ha funzionato?', 'I rapporti della stessa squadra congiunta dichiarano risparmi del cinquanta per cento o più rispetto a MPEG-2 a parità di qualità — la stessa immagine per circa metà dei bit.', 'È diventato un formato obbligatorio su Blu-ray e il codec che i sistemi di trasmissione hanno adottato per la televisione ad alta definizione.', 'Codec più recenti lo hanno battuto in efficienza, ma a dicembre 2026 resta la cosa più vicina che il video abbia a una lingua universale.', 'Un filo resta però pendente.', 'Un flusso H.264 trasporta anche le etichette di colore che dicono come quelle immagini devono essere lette — le etichette che un episodio successivo smonta sotto il nome di CICP.'],
]
PT_BR = [
 ["O H.264 tem mais nomes do que qualquer codec desta série.", "Para o mundo da radiodifusão, ele é H.264, uma recomendação da ITU, a União Internacional de Telecomunicações.", "Para o mundo MPEG, ele é MPEG-4 AVC — Advanced Video Coding — a parte dez do conjunto MPEG-4, a norma 14496-10, da ISO e da IEC.", "Eles não são dois codecs semelhantes.", "São um único texto com duas capas, escrito por uma única equipe: o Joint Video Team, formado em 2001, quando os especialistas em vídeo da ITU e o MPEG se sentaram juntos.", "A missão deles era direta — pegar a codificação de vídeo da época, o MPEG-2, e reduzir pela metade a taxa de bits de que ele precisava para a mesma qualidade de imagem.", "Em maio de 2003, depois de um ano e meio, a primeira versão da norma estava completa.", "O que eles entregaram não foi um ajuste no MPEG-2.", "Foi um afiamento de cada passo que o episódio anterior apresentou: adivinhar a imagem, enviar a diferença, empacotar o resultado.", "O H.264 adivinha melhor, em cada passo."],
 ['Comece pelo movimento.', 'Codecs mais antigos prediziam o movimento num único tamanho de bloco fixo; o H.264 esculpe cada bloco para caber no que está se movendo — um bloco grande para uma panorâmica lenta sobre uma parede plana.', 'Um ajuste melhor significa uma sobra menor.', 'Depois, a predição dentro do próprio quadro.', 'A predição dentro do quadro anterior era grosseira — pouco mais do que a média de um bloco a partir do bloco anterior.', 'O H.264 prediz cada bloco a partir dos pixels reconstruídos acima e à esquerda dele, e só então codifica o que a predição errou.', 'A predição entre quadros alcança mais longe: os quadros P do MPEG-2 olhavam para uma única imagem anterior; o H.264 mantém vários quadros decodificados, e cada bloco escolhe aquele que combina com ele — até o quadro de antes de uma oclusão.', 'Mais candidatos, blocos mais finos, predições de dentro e de fora: cada ferramenta sozinha é modesta.', 'Juntas, elas encolhem o residual primeiro.'],
 ["Depois da predição e da transformação, tudo o que resta — vetores de movimento, coeficientes, decisões — ainda precisa ser escrito em bits, e aqui o H.264 oferece dois empacotadores.", "O CAVLC, codificação de comprimento variável adaptativa ao contexto, atribui palavras-código a partir de tabelas que se adaptam ao que os blocos vizinhos acabaram de fazer; é o mais simples, o mais leve dos dois.", "O CABAC, codificação aritmética binária adaptativa ao contexto, vai além: ele transforma cada símbolo num fluxo binário e o comprime com um codificador aritmético cujas probabilidades continuam aprendendo com o contexto.", "O CABAC empacota mais apertado; ele também exige mais do decodificador, e é por isso que a norma não o impõe a todos.", "Em vez disso, a norma é fatiada em perfis — subconjuntos nomeados de suas ferramentas, para que um decodificador só precise implementar o que seu trabalho precisa.", "O Baseline, presente desde a primeira versão, é o conjunto enxuto para vídeo de baixo custo e conversacional, e deixa o CABAC de fora.", "O Main adiciona quadros bidirecionais e CABAC.", "E o High, adicionado por uma extensão inicial, trouxe o conjunto de ferramentas mais amplo dos três — o perfil em que a televisão aberta e o Blu-ray se estabeleceram."],
 ['Funcionou?', 'Os próprios relatórios da equipe conjunta afirmam economias de cinquenta por cento ou mais contra o MPEG-2 na mesma qualidade — a mesma imagem por aproximadamente metade dos bits.', 'Ele se tornou um formato obrigatório no Blu-ray e o codec que os sistemas de radiodifusão adotaram para a televisão de alta definição.', 'Codecs mais novos o venceram em eficiência, mas em dezembro de 2026 ele continua sendo o mais próximo que o vídeo tem de uma língua universal.', 'Um fio fica pendurado, porém.', 'Um fluxo H.264 também carrega os rótulos de cor que dizem como essas imagens devem ser lidas — os rótulos que um episódio posterior desmonta sob o nome de CICP.'],
]
ZH = [
 ["H.264 的名字比本系列任何编解码器都多。", "对广播界来说,它是 H.264,国际电信联盟 ITU 的一项建议书。", "对 MPEG 界来说,它是 MPEG-4 AVC——高级视频编码——MPEG-4 套件的第十部分,ISO 和 IEC 的标准 14496-10。", "它们不是两个相似的编解码器。", "它们是同一份文本,两个封面,由一个团队编写:联合视频团队,成立于 2001 年,当时 ITU 的视频专家和 MPEG 坐到了一起。", "他们的任务很直白——拿当时的视频编码 MPEG-2,将其在相同图像质量下所需的比特率减半。", "2003 年 5 月,经过一年半,标准的第一版完成了。", "他们交付的不是对 MPEG-2 的微调。", "它是对上一集所列每个步骤的锐化:猜测图像、发送差异、打包结果。", "H.264 在每一步都猜得更好。"],
 ['从运动开始。', '较旧的编解码器以一种固定的块大小预测运动;H.264 将每个块雕刻成适合运动的形状——一个大块用于在平坦墙壁上的缓慢平移。', '更好的贴合意味着更小的剩余。', '然后是帧本身内部的预测。', '早期的帧内预测很粗糙——不过是从前一个块得到的块平均值多一点。', 'H.264 从每个块上方和左侧的重建像素预测每个块,然后才编码预测遗漏的内容。', '而帧之间的预测触及更远:MPEG-2 的 P 帧只回看一幅先前图像;H.264 保存几幅已解码的帧,让每个块选择与之匹配的那一幅——甚至遮挡之前的那一帧。', '更多的候选、更细的块、来自帧内和帧外的预测:每个工具单独来看都不起眼。', '它们共同首先缩小残差。'],
 ["在预测和变换之后,剩下的所有东西——运动矢量、系数、决策——仍然必须写成比特,而 H.264 在这里提供两种打包器。", "CAVLC,即上下文自适应可变长度编码,从适应相邻块刚刚做了什么的表中分配码字;它是两者中更简单、更轻的一个。", "CABAC,即上下文自适应二进制算术编码,更进一步:它将每个符号变成二进制流,并用一个概率不断从上下文学习的算术编码器来压缩它。", "CABAC 打包更紧;它也对解码器要求更多,这就是为什么标准不强迫所有人使用它。", "相反,标准被切成档次——其工具的命名子集,这样解码器只需要实现其工作需要的内容。", "Baseline,从第一版起就存在,是用于低成本和会话视频的精简集合,并将 CABAC 排除在外。", "Main 增加了双向帧和 CABAC。", "而 High,由早期扩展添加,带来了三者中最广泛的工具集——广播电视和蓝光所采用的档次。"],
 ['它成功了吗?', '联合团队自己的报告称,与 MPEG-2 相比,在相同质量下节省百分之五十或更多——相同的图像用大约一半的比特。', '它成为蓝光上的强制格式,也是广播系统为高清电视采用的编解码器。', '更新的编解码器在效率上击败了它,但截至 2026 年 12 月,它仍然是视频最接近通用语言的东西。', '不过,有一条线还悬着。', 'H.264 流还携带颜色标签,说明这些图像应该如何被读取——这些标签在后来的剧集中以 CICP 的名义被拆解。'],
]
PA = [
 ["H.264 ਦੇ ਇਸ ਸੀਰੀਜ਼ ਦੇ ਕਿਸੇ ਵੀ ਕੋਡੈਕ ਨਾਲੋਂ ਵੱਧ ਨਾਮ ਹਨ।", "ਪ੍ਰਸਾਰਣ ਸੰਸਾਰ ਲਈ ਇਹ H.264 ਹੈ, ITU, ਅੰਤਰਰਾਸ਼ਟਰੀ ਦੂਰਸੰਚਾਰ ਸੰਘ ਦੀ ਇੱਕ ਸਿਫਾਰਸ਼।", "MPEG ਸੰਸਾਰ ਲਈ ਇਹ MPEG-4 AVC ਹੈ — ਐਡਵਾਂਸਡ ਵੀਡੀਓ ਕੋਡਿੰਗ — MPEG-4 ਸੂਟ ਦਾ ਦਸਵਾਂ ਹਿੱਸਾ, ਮਿਆਰ 14496-10, ISO ਅਤੇ IEC ਤੋਂ।", "ਉਹ ਦੋ ਸਮਾਨ ਕੋਡੈਕ ਨਹੀਂ ਹਨ।", "ਉਹ ਦੋ ਕਵਰਾਂ ਵਾਲਾ ਇੱਕ ਪਾਠ ਹਨ, ਇੱਕ ਟੀਮ ਦੁਆਰਾ ਲਿਖਿਆ ਗਿਆ: ਸੰਯੁਕਤ ਵੀਡੀਓ ਟੀਮ, 2001 ਵਿੱਚ ਬਣਾਈ ਗਈ ਜਦੋਂ ITU ਦੇ ਵੀਡੀਓ ਮਾਹਰ ਅਤੇ MPEG ਇਕੱਠੇ ਬੈਠੇ।", "ਉਨ੍ਹਾਂ ਦਾ ਸੰਖੇਪ ਸਪੱਸ਼ਟ ਸੀ — ਉਸ ਸਮੇਂ ਦੀ ਵੀਡੀਓ ਕੋਡਿੰਗ, MPEG-2, ਲਓ, ਅਤੇ ਉਸੇ ਤਸਵੀਰ ਗੁਣਵੱਤਾ ਲਈ ਲੋੜੀਂਦੀ ਬਿਟ ਰੇਟ ਨੂੰ ਅੱਧਾ ਕਰੋ।", "ਮਈ 2003 ਵਿੱਚ, ਡੇਢ ਸਾਲ ਬਾਅਦ, ਮਿਆਰ ਦਾ ਪਹਿਲਾ ਸੰਸਕਰਣ ਪੂਰਾ ਹੋਇਆ।", "ਉਨ੍ਹਾਂ ਨੇ ਜੋ ਭੇਜਿਆ ਉਹ MPEG-2 ਵਿੱਚ ਕੋਈ ਸੁਧਾਰ ਨਹੀਂ ਸੀ।", "ਇਹ ਪਿਛਲੇ ਐਪੀਸੋਡ ਦੁਆਰਾ ਰੱਖੇ ਗਏ ਹਰ ਕਦਮ ਦੀ ਤਿੱਖਾਪਣ ਸੀ: ਤਸਵੀਰ ਦਾ ਅਨੁਮਾਨ ਲਗਾਓ, ਫਰਕ ਭੇਜੋ, ਨਤੀਜਾ ਪੈਕ ਕਰੋ।", "H.264 ਹਰ ਕਦਮ 'ਤੇ ਬਿਹਤਰ ਅਨੁਮਾਨ ਲਗਾਉਂਦਾ ਹੈ।"],
 ['ਮੋਸ਼ਨ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ।', "ਪੁਰਾਣੇ ਕੋਡੈਕ ਇੱਕ ਨਿਸ਼ਚਿਤ ਬਲਾਕ ਆਕਾਰ ਵਿੱਚ ਗਤੀ ਦੀ ਭਵਿੱਖਬਾਣੀ ਕਰਦੇ ਸਨ; H.264 ਹਰੇਕ ਬਲਾਕ ਨੂੰ ਉਸ ਅਨੁਸਾਰ ਘੜਦਾ ਹੈ ਜੋ ਹਿੱਲ ਰਿਹਾ ਹੈ — ਇੱਕ ਸਮਤਲ ਕੰਧ 'ਤੇ ਹੌਲੀ ਪੈਨ ਲਈ ਇੱਕ ਵੱਡਾ ਬਲਾਕ।", 'ਇੱਕ ਬਿਹਤਰ ਫਿੱਟ ਦਾ ਮਤਲਬ ਹੈ ਇੱਕ ਛੋਟਾ ਬਚਿਆ।', 'ਫਿਰ, ਫਰੇਮ ਦੇ ਅੰਦਰ ਹੀ ਭਵਿੱਖਬਾਣੀ।', 'ਪਹਿਲਾਂ ਦੀ ਫਰੇਮ-ਅੰਦਰ ਭਵਿੱਖਬਾਣੀ ਕੱਚੀ ਸੀ — ਪਿਛਲੇ ਬਲਾਕ ਤੋਂ ਇੱਕ ਬਲਾਕ ਦੀ ਔਸਤ ਤੋਂ ਥੋੜ੍ਹਾ ਵੱਧ।', 'H.264 ਹਰੇਕ ਬਲਾਕ ਦੀ ਭਵਿੱਖਬਾਣੀ ਇਸਦੇ ਉੱਪਰ ਅਤੇ ਖੱਬੇ ਪਾਸੇ ਦੇ ਦੁਬਾਰਾ ਬਣਾਏ ਪਿਕਸਲਾਂ ਤੋਂ ਕਰਦਾ ਹੈ, ਅਤੇ ਸਿਰਫ਼ ਤਦ ਹੀ ਉਸਨੂੰ ਕੋਡ ਕਰਦਾ ਹੈ ਜੋ ਭਵਿੱਖਬਾਣੀ ਖੁੰਝ ਗਈ।', 'ਅਤੇ ਫਰੇਮਾਂ ਵਿਚਕਾਰ ਭਵਿੱਖਬਾਣੀ ਹੋਰ ਅੱਗੇ ਪਹੁੰਚਦੀ ਹੈ: MPEG-2 ਦੇ P ਫਰੇਮ ਇੱਕੋ ਪਿਛਲੀ ਤਸਵੀਰ ਵੱਲ ਵਾਪਸ ਦੇਖਦੇ ਸਨ; H.264 ਕਈ ਡੀਕੋਡ ਕੀਤੇ ਫਰੇਮ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਹਰੇਕ ਬਲਾਕ ਉਹ ਚੁਣਦਾ ਹੈ ਜੋ ਇਸ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ — ਰੁਕਾਵਟ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਫਰੇਮ ਵੀ।', 'ਹੋਰ ਉਮੀਦਵਾਰ, ਬਾਰੀਕ ਬਲਾਕ, ਫਰੇਮ ਦੇ ਅੰਦਰੋਂ ਅਤੇ ਬਾਹਰੋਂ ਭਵਿੱਖਬਾਣੀਆਂ: ਹਰ ਸਾਧਨ ਇਕੱਲਾ ਮਾਮੂਲੀ ਹੈ।', 'ਇਕੱਠੇ, ਉਹ ਪਹਿਲਾਂ ਬਚੇ ਹੋਏ ਨੂੰ ਸੁੰਗੜਾਉਂਦੇ ਹਨ।'],
 ["ਭਵਿੱਖਬਾਣੀ ਅਤੇ ਤਬਦੀਲੀ ਤੋਂ ਬਾਅਦ, ਜੋ ਕੁਝ ਬਚਿਆ ਹੈ — ਮੋਸ਼ਨ ਵੈਕਟਰ, ਗੁਣਾਂਕ, ਫੈਸਲੇ — ਅਜੇ ਵੀ ਬਿਟਸ ਵਜੋਂ ਲਿਖਣਾ ਪੈਂਦਾ ਹੈ, ਅਤੇ ਇੱਥੇ H.264 ਦੋ ਪੈਕਰ ਪੇਸ਼ ਕਰਦਾ ਹੈ।", "CAVLC, ਪ੍ਰਸੰਗ-ਅਨੁਕੂਲ ਵੇਰੀਏਬਲ-ਲੰਬਾਈ ਕੋਡਿੰਗ, ਉਹਨਾਂ ਟੇਬਲਾਂ ਤੋਂ ਕੋਡ ਸ਼ਬਦ ਨਿਰਧਾਰਤ ਕਰਦੀ ਹੈ ਜੋ ਗੁਆਂਢੀ ਬਲਾਕਾਂ ਨੇ ਹੁਣੇ ਕੀ ਕੀਤਾ ਹੈ, ਉਸ ਅਨੁਸਾਰ ਢਲਦੀਆਂ ਹਨ; ਇਹ ਦੋਵਾਂ ਵਿੱਚੋਂ ਸਰਲ, ਹਲਕਾ ਹੈ।", "CABAC, ਪ੍ਰਸੰਗ-ਅਨੁਕੂਲ ਬਾਈਨਰੀ ਅੰਕਗਣਿਤ ਕੋਡਿੰਗ, ਹੋਰ ਅੱਗੇ ਜਾਂਦੀ ਹੈ: ਇਹ ਹਰੇਕ ਚਿੰਨ੍ਹ ਨੂੰ ਇੱਕ ਬਾਈਨਰੀ ਧਾਰਾ ਵਿੱਚ ਬਦਲਦੀ ਹੈ ਅਤੇ ਇਸਨੂੰ ਇੱਕ ਅੰਕਗਣਿਤ ਕੋਡਰ ਨਾਲ ਨਿਚੋੜਦੀ ਹੈ ਜਿਸਦੀਆਂ ਸੰਭਾਵਨਾਵਾਂ ਪ੍ਰਸੰਗ ਤੋਂ ਸਿੱਖਦੀਆਂ ਰਹਿੰਦੀਆਂ ਹਨ।", "CABAC ਵਧੇਰੇ ਕੱਸ ਕੇ ਪੈਕ ਕਰਦਾ ਹੈ; ਇਹ ਡੀਕੋਡਰ ਤੋਂ ਵੀ ਵੱਧ ਮੰਗਦਾ ਹੈ, ਇਸ ਲਈ ਮਿਆਰ ਇਸਨੂੰ ਹਰ ਕਿਸੇ 'ਤੇ ਮਜਬੂਰ ਨਹੀਂ ਕਰਦਾ।", "ਇਸ ਦੀ ਬਜਾਏ, ਮਿਆਰ ਨੂੰ ਪ੍ਰੋਫਾਈਲਾਂ ਵਿੱਚ ਕੱਟਿਆ ਗਿਆ ਹੈ — ਇਸਦੇ ਸਾਧਨਾਂ ਦੇ ਨਾਮ ਵਾਲੇ ਉਪ-ਸਮੂਹ, ਤਾਂ ਜੋ ਇੱਕ ਡੀਕੋਡਰ ਨੂੰ ਸਿਰਫ਼ ਉਸਨੂੰ ਲਾਗੂ ਕਰਨਾ ਪਵੇ ਜਿਸਦੀ ਇਸਦੇ ਕੰਮ ਨੂੰ ਲੋੜ ਹੈ।", "Baseline, ਪਹਿਲੇ ਸੰਸਕਰਣ ਤੋਂ ਉੱਥੇ, ਘੱਟ-ਲਾਗਤ ਅਤੇ ਗੱਲਬਾਤ ਵਾਲੇ ਵੀਡੀਓ ਲਈ ਪਤਲਾ ਸਮੂਹ ਹੈ, ਅਤੇ CABAC ਨੂੰ ਬਾਹਰ ਰੱਖਦਾ ਹੈ।", "Main ਦੋ-ਦਿਸ਼ਾਵੀ ਫਰੇਮ ਅਤੇ CABAC ਜੋੜਦਾ ਹੈ।", "ਅਤੇ High, ਇੱਕ ਸ਼ੁਰੂਆਤੀ ਐਕਸਟੈਂਸ਼ਨ ਦੁਆਰਾ ਜੋੜਿਆ ਗਿਆ, ਤਿੰਨਾਂ ਵਿੱਚੋਂ ਸਭ ਤੋਂ ਵਿਆਪਕ ਸਾਧਨ ਸਮੂਹ ਲਿਆਇਆ — ਉਹ ਪ੍ਰੋਫਾਈਲ ਜਿਸ 'ਤੇ ਪ੍ਰਸਾਰਣ ਟੈਲੀਵਿਜ਼ਨ ਅਤੇ Blu-ray ਸੈਟਲ ਹੋਏ।"],
 ['ਕੀ ਇਹ ਕੰਮ ਕੀਤਾ?', "ਸੰਯੁਕਤ ਟੀਮ ਦੀਆਂ ਆਪਣੀਆਂ ਰਿਪੋਰਟਾਂ ਉਸੇ ਗੁਣਵੱਤਾ 'ਤੇ MPEG-2 ਦੇ ਵਿਰੁੱਧ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਜਾਂ ਵੱਧ ਦੀ ਬੱਚਤ ਦਾ ਦਾਅਵਾ ਕਰਦੀਆਂ ਹਨ — ਲਗਭਗ ਅੱਧੇ ਬਿਟਸ ਲਈ ਉਹੀ ਤਸਵੀਰ।", "ਇਹ Blu-ray 'ਤੇ ਇੱਕ ਲਾਜ਼ਮੀ ਫਾਰਮੈਟ ਬਣ ਗਿਆ ਅਤੇ ਉਹ ਕੋਡੈਕ ਜੋ ਪ੍ਰਸਾਰਣ ਪ੍ਰਣਾਲੀਆਂ ਨੇ ਉੱਚ-ਪਰਿਭਾਸ਼ਾ ਟੈਲੀਵਿਜ਼ਨ ਲਈ ਅਪਣਾਇਆ।", "ਨਵੇਂ ਕੋਡੈਕ ਨੇ ਇਸਨੂੰ ਕੁਸ਼ਲਤਾ 'ਤੇ ਹਰਾਇਆ ਹੈ, ਪਰ ਦਸੰਬਰ 2026 ਤੱਕ ਇਹ ਵੀਡੀਓ ਕੋਲ ਇੱਕ ਵਿਸ਼ਵਵਿਆਪੀ ਭਾਸ਼ਾ ਦੇ ਸਭ ਤੋਂ ਨੇੜੇ ਦੀ ਚੀਜ਼ ਬਣੀ ਹੋਈ ਹੈ।", 'ਇੱਕ ਧਾਗਾ ਹਾਲਾਂਕਿ ਲਟਕਿਆ ਰਹਿੰਦਾ ਹੈ।', 'ਇੱਕ H.264 ਧਾਰਾ ਰੰਗ ਲੇਬਲ ਵੀ ਲੈ ਕੇ ਜਾਂਦੀ ਹੈ ਜੋ ਕਹਿੰਦੇ ਹਨ ਕਿ ਉਹ ਤਸਵੀਰਾਂ ਕਿਵੇਂ ਪੜ੍ਹੀਆਂ ਜਾਣੀਆਂ ਹਨ — ਉਹ ਲੇਬਲ ਜੋ ਬਾਅਦ ਵਾਲਾ ਐਪੀਸੋਡ CICP ਨਾਮ ਹੇਠ ਵੱਖ ਕਰਦਾ ਹੈ।'],
]
PT_PT = [[s.replace("elétrons", "eletrões").replace("eletrón", "eletrão").replace("fotômetro", "fotómetro") for s in beat] for beat in PT_BR]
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
        with open(os.path.join(SUBS, f"h264.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "h264.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'One Standard, Two Names', 2: 'Sharper Predictions Everywhere', 3: 'Two Entropy Coders, a Menu of Profiles', 4: 'Half the Bits, and Everywhere'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# H.264 ({NAMES[lang]})",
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
