"""Subtitles for the Bilateral Filter episode — What is a Bilateral Filter? (Ep108, series finale)

Created Dec 21, 2026, with the episode (Ep108 of the 108-episode
order, series finale). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/bilateral-filter.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/bilateral-filter.en.studio.srt (English, pre-shifted by the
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
    [
        "Chaque flou de cette section a le même défaut intégré : un noyau fixe ne peut pas distinguer un mur plat et bruité du bord d'une porte.",
        "Il fait la moyenne de tout ce qui se trouve sous la grille — alors nettoyer le bruit d'une région plate signifie étaler chaque bord qu'elle traverse, et garder les bords nets signifie garder le bruit.",
        'Le filtre bilatéral, publié par Carlo Tomasi et Roberto Manduchi en 1998, brise ce compromis en brisant la règle fondatrice de la section.',
        'La grille est toujours là, et la moyenne pondérée aussi.',
        'Mais les poids ne sont plus des nombres fixes imprimés dans un tableau.',
        "Ils sont calculés, à chaque pixel, à partir de l'image elle-même — à partir de deux questions sur chaque voisin.",
        'À quelle distance est-il ?',
        'Et à quel point est-il différent ?',
        'Un voisin gagne sa voix en étant proche, et en étant semblable.',
        "Au bord de la porte, les pixels de l'autre côté de la frontière sont proches mais très différents — alors leurs votes sont réduits à rien, la moyenne est prise du côté proche seulement, et le bord traverse intact.",
    ],
    [
        'La mécanique, ce sont deux gaussiennes multipliées.',
        "La première est la gaussienne spatiale de l'épisode sur le flou.",
        'La seconde est nouvelle : une gaussienne sur la différence elle-même.',
        'Elle compare la luminosité du voisin — ou sa couleur — avec celle du pixel central, et son poids chute à mesure que la différence grandit.',
        "Le poids final d'un voisin est le produit des deux.",
        'Proche et semblable : poids plein.',
        'Proche mais différent : étranglé par le terme de différence.',
        'Loin mais identique : atténué par le terme de distance.',
        'Sur une image en couleur, la différence est mesurée sur les trois canaux à la fois — un voisin qui correspond en luminosité mais jure en teinte est réduit lui aussi.',
        'Ensuite la moyenne est prise.',
        "Les poids d'un noyau fixe sont normalisés d'avance, pour totaliser un par construction.",
        'Les poids du filtre bilatéral sont différents à chaque pixel, alors ils sont re-normalisés à chaque pixel : chaque sortie est la somme pondérée, divisée par la somme des poids propres à ce pixel.',
        "C'est aussi pourquoi ce n'est pas, à strictement parler, une convolution du tout.",
        "Il n'y a pas un seul noyau à faire glisser.",
    ],
    [
        'Deux cadrans le pilotent, un pour chaque gaussienne.',
        "Le sigma spatial règle la taille du voisinage lissé ; montez-le, et des traits plus grands s'aplanissent.",
        "Le sigma d'étendue règle ce qui compte comme un bord : les différences plus petites que lui sont moyennées comme du bruit ; les différences plus grandes sont préservées comme de la structure.",
        "Glissez le sigma d'étendue vers l'infini et le terme de différence cesse de discriminer — chaque voisin compte par la distance seule, et le filtre bilatéral devient le flou gaussien d'il y a trois épisodes.",
        'Le cas particulier était en lui depuis le début.',
        'Les coûts sont réels.',
        'Sous sa forme directe, le filtre est lent : pas de noyau fixe signifie pas de raccourci de séparabilité, alors les approximations rapides sont devenues une industrie de recherche.',
        'Un produit célèbre, datant de 2002, divise une photographie à grande plage dynamique en une couche de base lisse et une couche de détail, pour que la base puisse être compressée pour le mappage tonal et que le détail suive intact.',
        "Et poussé fort, le filtre laisse des artefacts : des plateaux plats, comme des dessins animés — l'effet d'escalier — et, à l'occasion, de faux bords là où les dégradés s'inversent.",
    ],
    [
        "La famille ne s'est pas arrêtée là : les filtres guidés, les transformées de domaine et d'autres lisseurs conscients des bords ont suivi, et la même idée vit maintenant dans les caméras de téléphone et les moteurs de rendu, partout où le bruit doit mourir et les bords doivent vivre.",
        "Mais le filtre bilatéral est là où l'histoire de cette section tourne.",
        "La section sur la convolution a commencé avec la machine la plus humble du traitement d'image : une petite grille de nombres fixes, glissée sur une image, demandant à chaque voisinage de voter.",
        "Elle a flouté ; elle a accentué ; elle a appris à signaler les bords qu'elle étalait autrefois.",
        "Et elle se termine avec un filtre qui regarde l'image avant de décider ce que ses poids devraient être — le noyau qui s'écrit lui-même, un pixel à la fois.",
    ],
]

ES = [
    [
        'Cada desenfoque de esta sección tiene el mismo defecto integrado: un núcleo fijo no puede distinguir una pared plana con ruido del borde de una puerta.',
        'Promedia lo que haya bajo la rejilla, así que limpiar el ruido de una región plana significa emborronar cada borde que cruza, y mantener los bordes nítidos significa mantener el ruido.',
        'El filtro bilateral, publicado por Carlo Tomasi y Roberto Manduchi en 1998, rompe ese trato rompiendo la regla fundadora de la sección.',
        'La rejilla sigue ahí, y el promedio ponderado también.',
        'Pero los pesos ya no son números fijos impresos en una tabla.',
        'Se calculan, en cada píxel, a partir de la propia imagen: a partir de dos preguntas sobre cada vecino.',
        '¿A qué distancia está?',
        '¿Y qué tan diferente es?',
        'Un vecino se gana su voto siendo cercano, y siendo similar.',
        'En el borde de la puerta, los píxeles del otro lado del límite están cerca pero son muy diferentes, así que sus votos se descuentan hasta nada, el promedio se toma solo del lado cercano, y el borde atraviesa intacto.',
    ],
    [
        'La maquinaria son dos gaussianas multiplicadas.',
        'La primera es la gaussiana espacial del episodio del desenfoque.',
        'La segunda es nueva: una gaussiana sobre la diferencia misma.',
        'Compara el brillo del vecino —o su color— con el del píxel central, y su peso cae a medida que crece la diferencia.',
        'El peso final de un vecino es el producto de las dos.',
        'Cercano y similar: peso completo.',
        'Cercano pero diferente: estrangulado por el término de diferencia.',
        'Lejano pero idéntico: atenuado por el término de distancia.',
        'En una imagen en color, la diferencia se mide en los tres canales a la vez — un vecino que coincide en brillo pero choca en tono también se descuenta.',
        'Luego se toma el promedio.',
        'Los pesos de un núcleo fijo se normalizan por adelantado, para sumar uno por construcción.',
        'Los pesos del filtro bilateral son distintos en cada píxel, así que se renormalizan en cada píxel: cada salida es la suma ponderada, dividida por la suma de los pesos propios de ese píxel.',
        'Esa es también la razón por la que esto no es, estrictamente, una convolución en absoluto.',
        'No hay un único núcleo que deslizar.',
    ],
    [
        'Dos diales lo dirigen, uno para cada gaussiana.',
        'El sigma espacial fija el tamaño del vecindario suavizado; súbelo, y los rasgos más grandes se aplanan.',
        'El sigma de rango fija qué cuenta como borde: las diferencias menores que él se promedian como ruido; las diferencias mayores se conservan como estructura.',
        'Desliza el sigma de rango hacia el infinito y el término de diferencia deja de discriminar: cada vecino cuenta solo por la distancia, y el filtro bilateral se convierte en el desenfoque gaussiano de hace tres episodios.',
        'El caso especial estuvo dentro de él todo el tiempo.',
        'Los costos son reales.',
        'En su forma directa, el filtro es lento: sin núcleo fijo no hay atajo de separabilidad, así que las aproximaciones rápidas se volvieron una industria de investigación.',
        'Un producto famoso, de 2002, divide una fotografía de alto rango dinámico en una capa base suave y una capa de detalle, para que la base pueda comprimirse para el mapeo tonal y el detalle sigue intacto.',
        'Y forzado al máximo, el filtro deja artefactos: mesetas planas, como de dibujos animados —el efecto escalera— y, ocasionalmente, bordes falsos donde los degradados se invierten.',
    ],
    [
        'La familia no se detuvo ahí: siguieron los filtros guiados, las transformadas de dominio y otros suavizadores conscientes de los bordes, y la misma idea vive ahora dentro de las cámaras de los teléfonos y los motores de renderizado, donde sea que el ruido deba morir y los bordes deban vivir.',
        'Pero el filtro bilateral es donde gira la historia de esta sección.',
        'La sección de convolución empezó con la máquina más humilde del procesamiento de imágenes: una pequeña rejilla de números fijos, deslizada sobre una imagen, pidiendo a cada vecindario que vote.',
        'Desenfocó; enfocó; aprendió a señalar los bordes que antes emborronaba.',
        'Y termina con un filtro que mira la imagen antes de decidir cuáles deberían ser sus pesos: el núcleo que se escribe a sí mismo, un píxel a la vez.',
    ],
]

IT = [
    [
        'Ogni sfocatura in questa sezione ha lo stesso difetto incorporato: un kernel fisso non può distinguere un muro piatto e rumoroso dal bordo di una porta.',
        'Fa la media di tutto ciò che sta sotto la griglia — così pulire il rumore da una regione piatta significa spalmare ogni bordo che attraversa, e mantenere i bordi nitidi significa mantenere il rumore.',
        'Il filtro bilaterale, pubblicato da Carlo Tomasi e Roberto Manduchi nel 1998, rompe il compromesso rompendo la regola fondante della sezione.',
        'La griglia è ancora lì, e così la media ponderata.',
        'Ma i pesi non sono più numeri fissi stampati in una tabella.',
        "Sono calcolati, a ogni pixel, dall'immagine stessa — da due domande su ogni vicino.",
        'Quanto è lontano?',
        'E quanto è diverso?',
        'Un vicino si guadagna la parola essendo vicino, ed essendo simile.',
        'Sul bordo della porta, i pixel oltre il confine sono vicini ma molto diversi — così i loro voti vengono scontati a zero, la media viene presa solo dal lato vicino, e il bordo attraversa intatto.',
    ],
    [
        'Il meccanismo sono due gaussiane moltiplicate.',
        "La prima è la gaussiana spaziale dell'episodio sulla sfocatura.",
        'La seconda è nuova: una gaussiana sulla differenza stessa.',
        'Confronta la luminosità del vicino — o il suo colore — con quella del pixel centrale, e il suo peso cade man mano che la differenza cresce.',
        'Il peso finale di un vicino è il prodotto delle due.',
        'Vicino e simile: peso pieno.',
        'Vicino ma diverso: strangolato dal termine di differenza.',
        'Lontano ma identico: sbiadito dal termine di distanza.',
        "Su un'immagine a colori la differenza è misurata su tutti e tre i canali insieme — un vicino che combacia in luminosità ma stride in tinta viene scontato anch'esso.",
        'Poi viene presa la media.',
        'I pesi di un kernel fisso sono normalizzati in anticipo, a sommare a uno per costruzione.',
        'I pesi del filtro bilaterale sono diversi a ogni pixel, così vengono rinormalizzati a ogni pixel: ogni uscita è la somma ponderata, divisa per la somma dei pesi propri di quel pixel.',
        'È anche per questo che questa non è, rigorosamente, una convoluzione affatto.',
        "Non c'è un singolo kernel da far scorrere.",
    ],
    [
        'Due manopole lo guidano, una per ciascuna gaussiana.',
        'Il sigma spaziale imposta la dimensione del vicinato levigato; alzalo, e i tratti più grandi si appiattiscono.',
        'Il sigma di intervallo imposta ciò che conta come bordo: le differenze più piccole di lui sono mediate via come rumore; le differenze più grandi sono preservate come struttura.',
        "Fai scorrere il sigma di intervallo verso l'infinito e il termine di differenza smette di discriminare — ogni vicino conta solo per la distanza, e il filtro bilaterale diventa la sfocatura gaussiana di tre episodi fa.",
        'Il caso speciale era dentro di lui da sempre.',
        'I costi sono reali.',
        "Nella sua forma diretta il filtro è lento: nessun kernel fisso significa nessuna scorciatoia di separabilità, così le approssimazioni rapide sono diventate un'industria di ricerca.",
        'Un prodotto famoso, del 2002, divide una fotografia ad alta gamma dinamica in uno strato base liscio e uno strato di dettaglio, così la base può essere compressa per la mappatura dei toni e il dettaglio la segue intatto.',
        "E spinto forte, il filtro lascia artefatti: altipiani piatti, da cartone animato — l'effetto scala — e, occasionalmente, falsi bordi dove i gradienti si invertono.",
    ],
    [
        'La famiglia non si è fermata lì: sono seguiti i filtri guidati, le trasformate di dominio e altri levigatori consapevoli dei bordi, e la stessa idea vive ora dentro le fotocamere dei telefoni e i renderer, ovunque il rumore debba morire e i bordi debbano vivere.',
        'Ma il filtro bilaterale è dove la storia di questa sezione svolta.',
        "La sezione sulla convoluzione è iniziata con la macchina più umile dell'elaborazione delle immagini: una piccola griglia di numeri fissi, fatta scorrere su un'immagine, chiedendo a ogni vicinato di votare.",
        'Ha sfocato; ha aumentato la nitidezza; ha imparato a segnalare i bordi che un tempo spalmava.',
        "E finisce con un filtro che guarda l'immagine prima di decidere quali dovrebbero essere i suoi pesi — il kernel che si scrive da sé, un pixel alla volta.",
    ],
]

PT_BR = [
    [
        'Todo desfoque nesta seção tem o mesmo defeito embutido: um kernel fixo não consegue distinguir uma parede plana e ruidosa da borda de uma porta.',
        'Ele faz a média de tudo o que estiver sob a grade — então limpar o ruído de uma região plana significa borrar cada borda que cruza, e manter as bordas nítidas significa manter o ruído.',
        'O filtro bilateral, publicado por Carlo Tomasi e Roberto Manduchi em 1998, quebra esse compromisso quebrando a regra fundadora da seção.',
        'A grade continua lá, e a média ponderada também.',
        'Mas os pesos não são mais números fixos impressos numa tabela.',
        'Eles são calculados, em cada pixel, a partir da própria imagem — a partir de duas perguntas sobre cada vizinho.',
        'A que distância ele está?',
        'E quão diferente ele é?',
        'Um vizinho ganha sua voz sendo próximo, e sendo semelhante.',
        'Na borda da porta, os pixels do outro lado da fronteira estão próximos, mas são muito diferentes — então seus votos são descontados até nada, a média é feita só do lado próximo, e a borda atravessa intacta.',
    ],
    [
        'O mecanismo são duas gaussianas multiplicadas.',
        'A primeira é a gaussiana espacial do episódio do desfoque.',
        'A segunda é nova: uma gaussiana sobre a própria diferença.',
        'Ela compara o brilho do vizinho — ou a sua cor — com o do pixel central, e seu peso cai conforme a diferença cresce.',
        'O peso final de um vizinho é o produto das duas.',
        'Próximo e semelhante: peso total.',
        'Próximo, mas diferente: estrangulado pelo termo da diferença.',
        'Distante, mas idêntico: enfraquecido pelo termo da distância.',
        'Numa imagem colorida, a diferença é medida nos três canais juntos — um vizinho que combina no brilho, mas destoa no matiz, também é descontado.',
        'Depois, a média é feita.',
        'Os pesos de um kernel fixo são normalizados de antemão, para somar um por construção.',
        'Os pesos do filtro bilateral são diferentes em cada pixel, então são renormalizados em cada pixel: cada saída é a soma ponderada, dividida pela soma dos pesos daquele pixel.',
        'É também por isso que isto não é, estritamente, uma convolução.',
        'Não há um único kernel para deslizar.',
    ],
    [
        'Dois botões o controlam, um para cada gaussiana.',
        'O sigma espacial define o tamanho da vizinhança suavizada; aumente-o, e traços maiores se achatam.',
        'O sigma de faixa define o que conta como borda: diferenças menores que ele são eliminadas pela média como ruído; diferenças maiores são preservadas como estrutura.',
        'Deslize o sigma de faixa em direção ao infinito e o termo da diferença para de discriminar — cada vizinho conta só pela distância, e o filtro bilateral vira o desfoque gaussiano de três episódios atrás.',
        'O caso especial esteve dentro dele o tempo todo.',
        'Os custos são reais.',
        'Na sua forma direta, o filtro é lento: sem kernel fixo, não há atalho de separabilidade, então as aproximações rápidas viraram uma indústria de pesquisa.',
        'Um produto famoso, de 2002, divide uma fotografia de alta faixa dinâmica em uma camada base suave e uma camada de detalhe, para que a base possa ser comprimida para o mapeamento de tons e o detalhe segue intacto.',
        'E forçado ao extremo, o filtro deixa artefatos: platôs planos, com cara de desenho animado — o efeito escada — e, ocasionalmente, bordas falsas onde os gradientes se invertem.',
    ],
    [
        'A família não parou aí: vieram os filtros guiados, as transformadas de domínio e outros suavizadores conscientes de bordas, e a mesma ideia hoje mora dentro das câmeras de celular e dos renderizadores, onde quer que o ruído precise morrer e as bordas precisem viver.',
        'Mas o filtro bilateral é onde a história desta seção vira.',
        'A seção de convolução começou com a máquina mais humilde do processamento de imagens: uma pequena grade de números fixos, deslizada sobre uma imagem, pedindo a cada vizinhança que vote.',
        'Ela desfocou; ela aguçou; ela aprendeu a apontar as bordas que costumava borrar.',
        'E termina com um filtro que olha para a imagem antes de decidir quais devem ser seus pesos — o kernel que se escreve sozinho, um pixel de cada vez.',
    ],
]

PT_PT = [
    [
        'Cada desfoque nesta secção tem o mesmo defeito embutido: um kernel fixo não consegue distinguir uma parede plana e ruidosa do bordo de uma porta.',
        'Ele faz a média de tudo o que estiver sob a grelha — então limpar o ruído de uma região plana significa borrar cada bordo que cruza, e manter os bordos nítidos significa manter o ruído.',
        'O filtro bilateral, publicado por Carlo Tomasi e Roberto Manduchi em 1998, quebra esse compromisso quebrando a regra fundadora da secção.',
        'A grelha continua lá, e a média ponderada também.',
        'Mas os pesos já não são números fixos impressos numa tabela.',
        'São calculados, em cada pixel, a partir da própria imagem — a partir de duas perguntas sobre cada vizinho.',
        'A que distância ele está?',
        'E quão diferente ele é?',
        'Um vizinho ganha a sua voz sendo próximo, e sendo semelhante.',
        'No bordo da porta, os pixels do outro lado da fronteira estão próximos, mas são muito diferentes — então os seus votos são descontados até nada, a média é feita só do lado próximo, e o bordo atravessa intacto.',
    ],
    [
        'O mecanismo são duas gaussianas multiplicadas.',
        'A primeira é a gaussiana espacial do episódio do desfoque.',
        'A segunda é nova: uma gaussiana sobre a própria diferença.',
        'Ela compara o brilho do vizinho — ou a sua cor — com o do pixel central, e o seu peso cai conforme a diferença cresce.',
        'O peso final de um vizinho é o produto das duas.',
        'Próximo e semelhante: peso total.',
        'Próximo, mas diferente: estrangulado pelo termo da diferença.',
        'Distante, mas idêntico: enfraquecido pelo termo da distância.',
        'Numa imagem colorida, a diferença é medida nos três canais juntos — um vizinho que combina no brilho, mas destoa no matiz, também é descontado.',
        'Depois, a média é feita.',
        'Os pesos de um kernel fixo são normalizados de antemão, para somar um por construção.',
        'Os pesos do filtro bilateral são diferentes em cada pixel, logo são renormalizados em cada pixel: cada saída é a soma ponderada, dividida pela soma dos pesos daquele pixel.',
        'É também por isso que isto não é, estritamente, uma convolução.',
        'Não há um único kernel para deslizar.',
    ],
    [
        'Dois botões o controlam, um para cada gaussiana.',
        'O sigma espacial define o tamanho da vizinhança suavizada; aumente-o, e traços maiores achatam-se.',
        'O sigma de faixa define o que conta como bordo: diferenças menores do que ele são eliminadas pela média como ruído; diferenças maiores são preservadas como estrutura.',
        'Deslize o sigma de faixa em direção ao infinito e o termo da diferença deixa de discriminar — cada vizinho conta só pela distância, e o filtro bilateral torna-se o desfoque gaussiano de há três episódios.',
        'O caso especial esteve dentro dele o tempo todo.',
        'Os custos são reais.',
        'Na sua forma direta, o filtro é lento: sem kernel fixo, não há atalho de separabilidade, logo as aproximações rápidas tornaram-se uma indústria de investigação.',
        'Um produto famoso, de 2002, divide uma fotografia de alta gama dinâmica numa camada base suave e numa camada de detalhe, para que a base possa ser comprimida para o mapeamento de tons e o detalhe segue intacto.',
        'E forçado ao extremo, o filtro deixa artefactos: planaltos planos, com ar de desenho animado — o efeito escada — e, ocasionalmente, bordos falsos onde os gradientes se invertem.',
    ],
    [
        'A família não parou aí: vieram os filtros guiados, as transformadas de domínio e outros suavizadores conscientes dos bordos, e a mesma ideia vive hoje dentro das câmaras dos telemóveis e dos renderizadores, onde quer que o ruído tenha de morrer e os bordos tenham de viver.',
        'Mas o filtro bilateral é onde a história desta secção vira.',
        'A secção de convolução começou com a máquina mais humilde do processamento de imagem: uma pequena grelha de números fixos, deslizada sobre uma imagem, a pedir a cada vizinhança que vote.',
        'Ela desfocou; ela aguçou; ela aprendeu a apontar os bordos que costumava borrar.',
        'E termina com um filtro que olha para a imagem antes de decidir quais devem ser os seus pesos — o kernel que se escreve a si mesmo, um pixel de cada vez.',
    ],
]

ZH = [
    [
        '本节中的每一种模糊都有同一个内建缺陷：固定的卷积核分不清一面带噪声的平墙和一道门的边缘。',
        '它对网格之下的任何东西一律取平均——所以，把平坦区域里的噪声清理干净，就意味着抹糊它跨过的每一条边缘；而保住边缘的锐利，就意味着保住噪声。',
        '双边滤波器由卡洛·托马西和罗伯托·曼杜基在一九九八年发表，它通过打破本节的奠基规则来打破这种取舍。',
        '网格还在，加权平均也还在。',
        '但权重不再是印在表格里的固定数字。',
        '它们是在每一个像素处、从图像本身计算出来的——来自对每个邻居的两个问题。',
        '它离得有多远？',
        '它有多不同？',
        '一个邻居靠离得近、靠长得像，来赢得它的话语权。',
        '在门的边缘处，边界另一侧的像素离得很近却非常不同——于是它们的票被打折到零，平均只取近侧的值，边缘完好无损。',
    ],
    [
        '它的机制是两个高斯相乘。',
        '第一个是模糊那一集里的空间高斯。',
        '第二个是新的：一个建立在差异本身之上的高斯。',
        '它把邻居的亮度——或者它的颜色——与中心像素作比较，它的权重随着差异变大而下降。',
        '一个邻居的最终权重是两者的乘积。',
        '又近又像：全额权重。',
        '近但不同：被差异项扼住。',
        '远但相同：被距离项冲淡。',
        '在一张彩色图片上，差异是同时跨三个通道测量的——一个亮度吻合但色调冲突的邻居同样会被打折。',
        '然后取平均。',
        '固定核的权重是预先归一化的，天生总和为一。',
        '双边滤波器的权重在每个像素处都不同，所以要在每个像素处重新归一化：每个输出都是加权和，再除以那个像素自己的权重之和。',
        '这也是为什么它严格来说根本不是卷积。',
        '没有一个单一的核可以滑动。',
    ],
    [
        '两个旋钮掌控它，每个高斯一个。',
        '空间西格玛设定被平滑的邻域大小；把它调大，更大的特征就会被抹平。',
        '范围西格玛设定什么才算边缘：比它小的差异被当作噪声平均掉；比它大的差异被当作结构保留下来。',
        '把范围西格玛滑向无穷大，差异项就不再分辨——每个邻居只按距离计算，双边滤波器就变回三集之前那个高斯模糊。',
        '那个特殊情形一直就藏在它里面。',
        '代价是真实的。',
        '以直接形式，这个滤波器很慢：没有固定核，就没有可分离性的捷径，于是快速近似成了一个研究产业。',
        '一个著名成果，来自二零零二年，把一张高动态范围照片拆成一个平滑的基础层和一个细节层，这样基础层可以为色调映射而被压缩，细节层则完好无损地随行。',
        '而用力过猛时，滤波器会留下伪影：平坦的、卡通般的平台——阶梯效应——以及偶尔在梯度反转处出现的假边缘。',
    ],
    [
        '这个家族并未止步于此：引导滤波器、域变换和其他边缘感知平滑器相继出现，同样的想法如今栖身于手机相机和渲染器之中，在一切噪声必须消亡、边缘必须存活的地方。',
        '但双边滤波器正是本节故事转弯的地方。',
        '卷积这一节始于图像处理中最不起眼的机器：一小格固定数字，滑过一幅图片，让每个邻域投票。',
        '它模糊过；它锐化过；它学会了报告它曾经抹糊的边缘。',
        '而它结束于一个在决定权重之前先看图片的滤波器——那个自我书写的核，一次一个像素。',
    ],
]

PA = [
    [
        'ਇਸ ਭਾਗ ਵਿੱਚ ਹਰ ਧੁੰਦਲਾਹਟ ਵਿੱਚ ਇੱਕੋ ਬਿਲਟ-ਇਨ ਨੁਕਸ ਹੈ: ਇੱਕ ਸਥਿਰ ਕਰਨਲ ਇੱਕ ਸ਼ੋਰ ਵਾਲੀ ਸਮਤਲ ਕੰਧ ਨੂੰ ਦਰਵਾਜ਼ੇ ਦੇ ਕਿਨਾਰੇ ਤੋਂ ਵੱਖ ਨਹੀਂ ਦੱਸ ਸਕਦਾ।',
        'ਇਹ ਗਰਿੱਡ ਦੇ ਹੇਠਾਂ ਜੋ ਕੁਝ ਵੀ ਬੈਠਾ ਹੈ, ਉਸ ਦਾ ਔਸਤ ਕੱਢਦਾ ਹੈ — ਇਸ ਲਈ ਕਿਸੇ ਸਮਤਲ ਖੇਤਰ ਵਿੱਚੋਂ ਸ਼ੋਰ ਸਾਫ਼ ਕਰਨ ਦਾ ਮਤਲਬ ਹੈ ਹਰ ਉਸ ਕਿਨਾਰੇ ਨੂੰ ਧੁੰਦਲਾ ਕਰਨਾ ਜਿਸ ਨੂੰ ਇਹ ਪਾਰ ਕਰਦਾ ਹੈ, ਅਤੇ ਕਿਨਾਰਿਆਂ ਨੂੰ ਤਿੱਖਾ ਰੱਖਣ ਦਾ ਮਤਲਬ ਹੈ ਸ਼ੋਰ ਨੂੰ ਰੱਖਣਾ।',
        'ਬਾਇਲੈਟਰਲ ਫਿਲਟਰ, ਜੋ ਕਾਰਲੋ ਟੋਮਾਸੀ ਅਤੇ ਰੋਬਰਟੋ ਮਾਂਡੂਚੀ ਨੇ 1998 ਵਿੱਚ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ, ਇਸ ਸੌਦੇ ਨੂੰ ਭਾਗ ਦੇ ਬੁਨਿਆਦੀ ਨਿਯਮ ਨੂੰ ਤੋੜ ਕੇ ਤੋੜਦਾ ਹੈ।',
        'ਗਰਿੱਡ ਅਜੇ ਵੀ ਉੱਥੇ ਹੈ, ਅਤੇ ਭਾਰਤ ਔਸਤ ਵੀ।',
        'ਪਰ ਭਾਰ ਹੁਣ ਕਿਸੇ ਸਾਰਣੀ ਵਿੱਚ ਛਪੇ ਸਥਿਰ ਅੰਕ ਨਹੀਂ ਹਨ।',
        "ਉਹ ਹਰ ਪਿਕਸਲ 'ਤੇ, ਖੁਦ ਤਸਵੀਰ ਤੋਂ, ਗਿਣੇ ਜਾਂਦੇ ਹਨ — ਹਰ ਗੁਆਂਢੀ ਬਾਰੇ ਦੋ ਸਵਾਲਾਂ ਤੋਂ।",
        'ਇਹ ਕਿੰਨੀ ਦੂਰ ਹੈ?',
        'ਅਤੇ ਇਹ ਕਿੰਨਾ ਵੱਖਰਾ ਹੈ?',
        'ਇੱਕ ਗੁਆਂਢੀ ਨੇੜੇ ਹੋਣ ਕਰਕੇ, ਅਤੇ ਮਿਲਦਾ-ਜੁਲਦਾ ਹੋਣ ਕਰਕੇ, ਆਪਣੀ ਗੱਲ ਕਹਿਣ ਦਾ ਹੱਕ ਕਮਾਉਂਦਾ ਹੈ।',
        "ਦਰਵਾਜ਼ੇ ਦੇ ਕਿਨਾਰੇ 'ਤੇ, ਸੀਮਾ ਦੇ ਪਾਰ ਵਾਲੇ ਪਿਕਸਲ ਨੇੜੇ ਹਨ ਪਰ ਬਹੁਤ ਵੱਖਰੇ ਹਨ — ਇਸ ਲਈ ਉਨ੍ਹਾਂ ਦੀਆਂ ਵੋਟਾਂ ਸਿਫ਼ਰ ਤੱਕ ਘਟਾ ਦਿੱਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਔਸਤ ਸਿਰਫ਼ ਨੇੜਲੇ ਪਾਸੇ ਤੋਂ ਲਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਕਿਨਾਰਾ ਅਛੂਤਾ ਲੰਘਦਾ ਹੈ।",
    ],
    [
        'ਮਸ਼ੀਨਰੀ ਦੋ ਗੌਸੀਅਨਾਂ ਦਾ ਗੁਣਨਫਲ ਹੈ।',
        'ਪਹਿਲਾ ਧੁੰਦਲਾਹਟ ਵਾਲੇ ਐਪੀਸੋਡ ਤੋਂ ਸਥਾਨਿਕ ਗੌਸੀਅਨ ਹੈ।',
        'ਦੂਜਾ ਨਵਾਂ ਹੈ: ਖੁਦ ਫ਼ਰਕ ਉੱਤੇ ਇੱਕ ਗੌਸੀਅਨ।',
        'ਇਹ ਗੁਆਂਢੀ ਦੀ ਚਮਕ — ਜਾਂ ਉਸ ਦੇ ਰੰਗ — ਦੀ ਤੁਲਨਾ ਕੇਂਦਰੀ ਪਿਕਸਲ ਨਾਲ ਕਰਦਾ ਹੈ, ਅਤੇ ਜਿਵੇਂ-ਜਿਵੇਂ ਫ਼ਰਕ ਵਧਦਾ ਹੈ, ਇਸ ਦਾ ਭਾਰ ਘਟਦਾ ਹੈ।',
        'ਕਿਸੇ ਗੁਆਂਢੀ ਦਾ ਅੰਤਿਮ ਭਾਰ ਦੋਵਾਂ ਦਾ ਗੁਣਨਫਲ ਹੁੰਦਾ ਹੈ।',
        'ਨੇੜੇ ਅਤੇ ਮਿਲਦਾ-ਜੁਲਦਾ: ਪੂਰਾ ਭਾਰ।',
        'ਨੇੜੇ ਪਰ ਵੱਖਰਾ: ਫ਼ਰਕ ਵਾਲੇ ਪਦ ਦੁਆਰਾ ਗਲਾ ਘੁੱਟਿਆ ਹੋਇਆ।',
        'ਦੂਰ ਪਰ ਇੱਕੋ ਜਿਹਾ: ਦੂਰੀ ਵਾਲੇ ਪਦ ਦੁਆਰਾ ਫਿੱਕਾ ਪਿਆ ਹੋਇਆ।',
        "ਕਿਸੇ ਰੰਗੀਨ ਤਸਵੀਰ 'ਤੇ ਫ਼ਰਕ ਤਿੰਨਾਂ ਚੈਨਲਾਂ ਵਿੱਚ ਇਕੱਠਾ ਮਾਪਿਆ ਜਾਂਦਾ ਹੈ — ਜਿਹੜਾ ਗੁਆਂਢੀ ਚਮਕ ਵਿੱਚ ਮਿਲਦਾ ਹੈ ਪਰ ਰੰਗਤ ਵਿੱਚ ਟਕਰਾਉਂਦਾ ਹੈ, ਉਸ ਨੂੰ ਵੀ ਛੋਟ ਮਿਲਦੀ ਹੈ।",
        'ਫਿਰ ਔਸਤ ਲਿਆ ਜਾਂਦਾ ਹੈ।',
        'ਕਿਸੇ ਸਥਿਰ ਕਰਨਲ ਦੇ ਭਾਰ ਪਹਿਲਾਂ ਤੋਂ ਸਧਾਰਨ ਕੀਤੇ ਹੁੰਦੇ ਹਨ, ਬਣਤਰ ਦੁਆਰਾ ਇੱਕ ਤੱਕ ਜੁੜਨ ਲਈ।',
        "ਬਾਇਲੈਟਰਲ ਫਿਲਟਰ ਦੇ ਭਾਰ ਹਰ ਪਿਕਸਲ 'ਤੇ ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ, ਇਸ ਲਈ ਉਹ ਹਰ ਪਿਕਸਲ 'ਤੇ ਮੁੜ-ਸਧਾਰਨ ਕੀਤੇ ਜਾਂਦੇ ਹਨ: ਹਰ ਆਉਟਪੁੱਟ ਭਾਰਤ ਜੋੜ ਹੁੰਦਾ ਹੈ, ਉਸ ਪਿਕਸਲ ਦੇ ਆਪਣੇ ਭਾਰਾਂ ਦੇ ਜੋੜ ਨਾਲ ਭਾਗ ਕੀਤਾ ਹੋਇਆ।",
        'ਇਹੀ ਕਾਰਨ ਹੈ ਕਿ ਇਹ, ਸਖ਼ਤੀ ਨਾਲ, ਕੋਈ ਕਨਵੋਲਿਊਸ਼ਨ ਹੀ ਨਹੀਂ ਹੈ।',
        'ਖਿਸਕਾਉਣ ਲਈ ਕੋਈ ਇੱਕਲਾ ਕਰਨਲ ਨਹੀਂ ਹੈ।',
    ],
    [
        'ਦੋ ਡਾਇਲ ਇਸ ਨੂੰ ਚਲਾਉਂਦੇ ਹਨ, ਹਰ ਗੌਸੀਅਨ ਲਈ ਇੱਕ।',
        'ਸਥਾਨਿਕ ਸਿਗਮਾ ਉਸ ਗੁਆਂਢ ਦਾ ਆਕਾਰ ਤੈਅ ਕਰਦਾ ਹੈ ਜੋ ਸਮੂਥ ਹੁੰਦਾ ਹੈ; ਇਸ ਨੂੰ ਵਧਾਓ, ਅਤੇ ਵੱਡੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਸਮਤਲ ਹੋ ਜਾਂਦੀਆਂ ਹਨ।',
        'ਰੇਂਜ ਸਿਗਮਾ ਤੈਅ ਕਰਦਾ ਹੈ ਕਿ ਕਿਨਾਰਾ ਕਿਸ ਨੂੰ ਮੰਨਿਆ ਜਾਵੇ: ਇਸ ਤੋਂ ਛੋਟੇ ਫ਼ਰਕਾਂ ਨੂੰ ਸ਼ੋਰ ਮੰਨ ਕੇ ਔਸਤ ਕਰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ; ਵੱਡੇ ਫ਼ਰਕਾਂ ਨੂੰ ਬਣਤਰ ਮੰਨ ਕੇ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ।',
        'ਰੇਂਜ ਸਿਗਮਾ ਨੂੰ ਅਨੰਤ ਵੱਲ ਖਿਸਕਾਓ ਅਤੇ ਫ਼ਰਕ ਵਾਲਾ ਪਦ ਵਿਤਕਰਾ ਕਰਨਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ — ਹਰ ਗੁਆਂਢੀ ਸਿਰਫ਼ ਦੂਰੀ ਕਰਕੇ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਬਾਇਲੈਟਰਲ ਫਿਲਟਰ ਤਿੰਨ ਐਪੀਸੋਡ ਪਹਿਲਾਂ ਵਾਲਾ ਗੌਸੀਅਨ ਬਲਰ ਬਣ ਜਾਂਦਾ ਹੈ।',
        'ਵਿਸ਼ੇਸ਼ ਮਾਮਲਾ ਸਾਰਾ ਸਮਾਂ ਇਸ ਦੇ ਅੰਦਰ ਹੀ ਸੀ।',
        'ਲਾਗਤਾਂ ਅਸਲੀ ਹਨ।',
        'ਆਪਣੇ ਸਿੱਧੇ ਰੂਪ ਵਿੱਚ ਫਿਲਟਰ ਸੁਸਤ ਹੈ: ਕੋਈ ਸਥਿਰ ਕਰਨਲ ਨਾ ਹੋਣ ਦਾ ਮਤਲਬ ਹੈ ਕੋਈ ਵੱਖਰੇਪਣ ਵਾਲਾ ਸ਼ਾਰਟਕੱਟ ਨਹੀਂ, ਇਸ ਲਈ ਤੇਜ਼ ਅੰਦਾਜ਼ੇ ਇੱਕ ਖੋਜ ਉਦਯੋਗ ਬਣ ਗਏ।',
        'ਇੱਕ ਮਸ਼ਹੂਰ ਉਤਪਾਦ, 2002 ਤੋਂ, ਇੱਕ ਉੱਚ-ਗਤੀਸ਼ੀਲ-ਰੇਂਜ ਵਾਲੀ ਤਸਵੀਰ ਨੂੰ ਇੱਕ ਸਮੂਥ ਅਧਾਰ ਪਰਤ ਅਤੇ ਇੱਕ ਵੇਰਵਾ ਪਰਤ ਵਿੱਚ ਵੰਡਦਾ ਹੈ, ਤਾਂ ਜੋ ਅਧਾਰ ਨੂੰ ਟੋਨ ਮੈਪਿੰਗ ਲਈ ਸੰਕੁਚਿਤ ਕੀਤਾ ਜਾ ਸਕੇ ਜਦੋਂ ਕਿ ਵੇਰਵਾ ਅਛੂਤਾ ਨਾਲ ਚੱਲਦਾ ਹੈ।',
        'ਅਤੇ ਜ਼ੋਰ ਨਾਲ ਧੱਕਿਆ ਜਾਵੇ, ਤਾਂ ਫਿਲਟਰ ਨੁਕਸ ਛੱਡਦਾ ਹੈ: ਸਮਤਲ, ਕਾਰਟੂਨ-ਵਰਗੇ ਪਠਾਰ — ਪੌੜੀ ਪ੍ਰਭਾਵ — ਅਤੇ, ਕਦੇ-ਕਦੇ, ਜਿੱਥੇ ਗਰੇਡੀਐਂਟ ਉਲਟਦੇ ਹਨ, ਉੱਥੇ ਝੂਠੇ ਕਿਨਾਰੇ।',
    ],
    [
        'ਪਰਿਵਾਰ ਉੱਥੇ ਨਹੀਂ ਰੁਕਿਆ: ਗਾਈਡਡ ਫਿਲਟਰ, ਡੋਮੇਨ ਟ੍ਰਾਂਸਫਾਰਮ ਅਤੇ ਹੋਰ ਕਿਨਾਰਾ-ਜਾਗਰੂਕ ਸਮੂਥਰ ਆਏ, ਅਤੇ ਉਹੀ ਵਿਚਾਰ ਹੁਣ ਫ਼ੋਨ ਕੈਮਰਿਆਂ ਅਤੇ ਰੈਂਡਰਰਾਂ ਦੇ ਅੰਦਰ ਬੈਠਾ ਹੈ, ਜਿੱਥੇ ਵੀ ਸ਼ੋਰ ਨੂੰ ਮਰਨਾ ਪਵੇ ਅਤੇ ਕਿਨਾਰਿਆਂ ਨੂੰ ਜਿਉਣਾ ਪਵੇ।',
        'ਪਰ ਬਾਇਲੈਟਰਲ ਫਿਲਟਰ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਇਸ ਭਾਗ ਦੀ ਕਹਾਣੀ ਮੁੜਦੀ ਹੈ।',
        'ਕਨਵੋਲਿਊਸ਼ਨ ਭਾਗ ਤਸਵੀਰ ਪ੍ਰੋਸੈਸਿੰਗ ਦੀ ਸਭ ਤੋਂ ਨਿਮਰ ਮਸ਼ੀਨ ਨਾਲ ਸ਼ੁਰੂ ਹੋਇਆ: ਸਥਿਰ ਅੰਕਾਂ ਦਾ ਇੱਕ ਛੋਟਾ ਜਿਹਾ ਗਰਿੱਡ, ਇੱਕ ਤਸਵੀਰ ਉੱਤੇ ਖਿਸਕਾਇਆ ਗਿਆ, ਹਰ ਗੁਆਂਢ ਨੂੰ ਵੋਟ ਪਾਉਣ ਲਈ ਕਹਿੰਦਾ ਹੋਇਆ।',
        'ਇਸ ਨੇ ਧੁੰਦਲਾ ਕੀਤਾ; ਇਸ ਨੇ ਤਿੱਖਾ ਕੀਤਾ; ਇਸ ਨੇ ਉਨ੍ਹਾਂ ਕਿਨਾਰਿਆਂ ਦੀ ਰਿਪੋਰਟ ਕਰਨੀ ਸਿੱਖ ਲਈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਇਹ ਪਹਿਲਾਂ ਧੁੰਦਲਾ ਕਰਦਾ ਸੀ।',
        'ਅਤੇ ਇਹ ਇੱਕ ਅਜਿਹੇ ਫਿਲਟਰ ਨਾਲ ਖ਼ਤਮ ਹੁੰਦਾ ਹੈ ਜੋ ਆਪਣੇ ਭਾਰ ਕੀ ਹੋਣੇ ਚਾਹੀਦੇ ਹਨ, ਇਹ ਤੈਅ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਤਸਵੀਰ ਵੱਲ ਵੇਖਦਾ ਹੈ — ਉਹ ਕਰਨਲ ਜੋ ਆਪਣੇ ਆਪ ਨੂੰ ਲਿਖਦਾ ਹੈ, ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਪਿਕਸਲ।',
    ],
]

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
        with open(os.path.join(SUBS, f"bilateral-filter.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "bilateral-filter.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Blur That Stops at Edges', 2: 'Two Gaussians, One Weight', 3: 'Two Sigmas, and the Price', 4: 'The End of the Kernel'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Bilateral Filter? ({NAMES[lang]})",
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
