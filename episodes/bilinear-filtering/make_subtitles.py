"""Subtitles for the What is Bilinear Filtering? episode — What is Bilinear Filtering?

Created Dec 20, 2026, with the episode (Ep36 of the 101-episode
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

Outputs: subtitles/bilinear-filtering.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/bilinear-filtering.en.studio.srt (English, pre-shifted by the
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




FR = [['Le filtrage bilinéaire répond à la question de la consultation par un comité de quatre.', "Prenez les quatre texels autour du point d'atterrissage et faites-en la moyenne, pondérée selon la proximité du point.", "Le poids d'un texel est l'aire du rectangle situé de l'autre côté du point : placez le point sur un texel et celui-ci prend presque tout le poids ; en plein centre, les quatre se partagent également.", "L'arithmétique tient en trois mélanges linéaires : la paire du haut le long d'un axe, la paire du bas, puis les deux résultats le long de l'autre.", 'Au quart de la largeur et à mi-hauteur, le texel le plus proche prend la plus grande part, le coin le plus éloigné la plus petite, et les quatre poids totalisent toujours un — la couleur est seulement redistribuée.', "En traitement d'image, cette opération s'appelle l'interpolation bilinéaire ; sur une texture, c'est le filtrage bilinéaire.", "Une propriété compte pour la couleur : comme l'épisode 8 l'a établi, les valeurs moyennées sont linéaires, décodées du sRGB avant le filtrage — les moyennes n'ont de sens qu'en lumière linéaire."], ["Là où l'échantillonnage ponctuel avance par sauts, le bilinéaire franchit la frontière graduellement : à mesure que le point d'atterrissage se déplace, les poids changent, et la couleur glisse vers celle de son voisin.", 'Les blocs se dissolvent en dégradés.', 'Les terrasses deviennent des pentes.', 'Une photographie agrandie redevient une photographie — douce, inévitablement, car aucun filtre ne peut inventer un détail que la texture ne contient pas.', "Ce qu'il ne peut pas faire, c'est accentuer : un bord net — une lettre imprimée, une ligne tracée — en ressort adouci, son contraste étalé sur la frontière.", "Le prix est de quatre texels lus au lieu d'un — le matériel le fait en fonction fixe, c'est donc simplement le réglage par défaut.", "Quand une API graphique demande un filtre de grossissement, la réponse sensée, hier comme aujourd'hui, est linéaire."], ['Mais le bilinéaire ne regarde jamais au-delà de son bloc de deux par deux — une seule copie de la texture, à pleine résolution.', "Rétrécissez la texture jusqu'à ce qu'un pixel couvre une centaine de texels, et les quatre échantillons que prend le bilinéaire sont quatre voix dans une foule de centaines, choisies selon l'endroit où le point atterrit.", "Le scintillement revient : le même bruit rampant et étincelant que donnait l'échantillonnage ponctuel, à peine adouci.", "Pour une réduction douce, l'histoire est plus clémente.", 'Une texture montrée aux trois quarts de sa taille : les quatre échantillons pondérés se comportent comme une petite moyenne pondérée du voisinage, un substitut bon marché de la vraie moyenne.', "La vraie moyenne visiterait chaque texel que le pixel couvre — quatre cents lectures pour un pixel — et aucun budget d'image ne survit à cette arithmétique.", "C'est que la moyenne est prise sur le mauvais ensemble — quatre texels, quand le pixel en couvre quatre cents."], ["Une machine célèbre montre à quel point l'habitude des quatre texels était ancrée : la Nintendo 64 filtrait avec seulement trois texels au lieu de quatre, un raccourci matériel dont les poids déséquilibrés inclinent visiblement la texture — une bizarrerie connue sous le nom de biais de triangulation.", 'Aucune consultation ne peut résumer des centaines de texels en en visitant quatre.', "Les API gardent les deux extrémités séparées — le grossissement et la réduction prennent des réglages de filtre différents, et rien n'oblige à donner la même réponse aux deux bouts.", "Si une surface doit être vue en petit, faites la moyenne de la texture à l'avance et gardez la copie plus petite à côté de l'original ; de loin, échantillonnez la copie.", 'Précalculez la moyenne, et payez-la une fois, en mémoire, au lieu de la payer toujours, en lectures.', 'Cette famille de copies pré-moyennées est la chaîne mip — et elle aura le prochain épisode pour elle seule.']]

ES = [['El filtrado bilineal responde a la pregunta de la consulta con un comité de cuatro.', 'Toma los cuatro téxeles alrededor del punto de aterrizaje y promédialos, ponderados según lo cerca que está el punto de cada uno.', 'El peso de un téxel es el área del rectángulo situado al otro lado del punto: siéntate encima de un téxel y se lleva casi todo el peso; justo en el centro, los cuatro comparten por igual.', 'La aritmética son tres mezclas lineales: el par superior a lo largo de un eje, el par inferior y luego los dos resultados a lo largo del otro.', 'A un cuarto del recorrido y a mitad de camino hacia abajo, el téxel cercano se lleva la mayor parte, la esquina lejana la menor, y los cuatro pesos siempre suman uno: el color solo se redistribuye.', 'En procesamiento de imágenes esta operación se llama interpolación bilineal; sobre una textura, es filtrado bilineal.', 'Una propiedad importa para el color: como estableció el Episodio 8, los valores promediados son lineales, decodificados de sRGB antes de filtrar — los promedios solo significan algo en luz lineal.'], ['Donde el muestreo puntual salta, el bilineal cruza la frontera gradualmente: a medida que el punto de aterrizaje se mueve, los pesos cambian, y el color se desliza hacia el de su vecino.', 'Los bloques se disuelven en gradientes.', 'Las terrazas se convierten en pendientes.', 'Una fotografía magnificada vuelve a parecer una fotografía: suave, inevitablemente, porque ningún filtro puede inventar detalle que la textura no contiene.', 'Lo que no puede hacer es enfocar: un borde nítido —una letra impresa, una línea trazada— sale suavizado, con su contraste extendido sobre la frontera.', 'El precio es leer cuatro téxeles en lugar de uno — el hardware lo hace en función fija, así que es simplemente el ajuste por defecto.', 'Cuando una API gráfica pide un filtro de magnificación, la respuesta sensata, entonces y ahora, es lineal.'], ['Pero el bilineal nunca mira más allá de su bloque de dos por dos — una sola copia de la textura, a plena resolución.', 'Encoge la textura hasta que un píxel cubra cien téxeles, y las cuatro muestras que toma el bilineal son cuatro voces de una multitud de cientos, elegidas por dónde cae el punto.', 'Vuelve el brillo: el mismo ruido reptante y centelleante que daba el muestreo puntual, apenas suavizado.', 'Para una minificación suave la historia es más amable.', 'Una textura mostrada a tres cuartos de tamaño: las cuatro muestras ponderadas se comportan como un pequeño promedio ponderado del vecindario, un sustituto barato del promedio verdadero.', 'El promedio verdadero visitaría cada téxel que el píxel cubre —cuatrocientas lecturas por un píxel— y ningún presupuesto de fotograma sobrevive a esa aritmética.', 'Es que el promedio se toma sobre el conjunto equivocado: cuatro téxeles, cuando el píxel cubre cuatrocientos.'], ['Una máquina famosa muestra lo profundo que caló el hábito de los cuatro téxeles: la Nintendo 64 filtraba con solo tres téxeles en lugar de cuatro, un atajo de hardware cuyos pesos desequilibrados sesgan visiblemente la textura, una rareza conocida como sesgo de triangulación.', 'Ninguna consulta puede resumir cientos de téxeles visitando cuatro de ellos.', 'Las API mantienen los dos extremos separados: magnificación y minificación toman ajustes de filtro diferentes, y nada obliga a dar la misma respuesta en ambos extremos.', 'Si una superficie se verá pequeña, promedia la textura por adelantado y guarda la copia más pequeña junto al original; de lejos, muestrea la copia.', 'Precalcula el promedio y págalo una vez, en memoria, en lugar de para siempre, en lecturas.', 'Esa familia de copias prepromediadas es la cadena mip, y tendrá el próximo episodio para ella sola.']]

IT = [['Il filtraggio bilineare risponde alla domanda della consultazione con un comitato di quattro.', 'Prendi i quattro texel intorno al punto di atterraggio e fanne la media, pesata in base a quanto il punto è vicino a ciascuno.', "Il peso di un texel è l'area del rettangolo sul lato opposto del punto: siediti sopra un texel e quello si prende quasi tutto il peso; esattamente al centro, i quattro condividono in parti uguali.", "L'aritmetica sono tre miscele lineari: la coppia superiore lungo un asse, la coppia inferiore, poi i due risultati lungo l'altro.", "A un quarto della larghezza e a metà dell'altezza, il texel vicino prende la quota maggiore, l'angolo lontano la minore, e i quattro pesi sommano sempre a uno — il colore viene solo ridistribuito.", 'In elaborazione delle immagini questa operazione si chiama interpolazione bilineare; su una texture, è filtraggio bilineare.', "Una proprietà conta per il colore: come ha stabilito l'Episodio 8, i valori mediati sono lineari, decodificati da sRGB prima del filtraggio — le medie hanno senso solo in luce lineare."], ['Dove il campionamento puntuale salta, il bilineare attraversa il confine gradualmente: man mano che il punto di atterraggio si muove, i pesi cambiano, e il colore scivola verso quello del suo vicino.', 'I blocchi si dissolvono in gradienti.', 'Le terrazze diventano pendii.', 'Una fotografia ingrandita sembra di nuovo una fotografia — morbida, inevitabilmente, perché nessun filtro può inventare dettagli che la texture non contiene.', 'Ciò che non può fare è rendere nitido: un bordo netto — una lettera stampata, una linea tracciata — ne esce ammorbidito, con il contrasto spalmato sul confine.', "Il prezzo sono quattro texel letti invece di uno — l'hardware lo fa in funzione fissa, quindi è semplicemente l'impostazione predefinita.", "Quando un'API grafica chiede un filtro di ingrandimento, la risposta sensata, allora come ora, è lineare."], ['Ma il bilineare non guarda mai oltre il suo blocco due per due — una sola copia della texture, a piena risoluzione.', 'Rimpicciolisci la texture finché un pixel copre cento texel, e i quattro campioni che il bilineare prende sono quattro voci in una folla di centinaia, scelte in base a dove il punto capita.', 'Lo scintillio ritorna: lo stesso rumore strisciante e scintillante che dava il campionamento puntuale, appena ammorbidito.', 'Per una riduzione dolce la storia è più gentile.', 'Una texture mostrata a tre quarti della dimensione: i quattro campioni pesati si comportano come una piccola media ponderata del vicinato, un sostituto economico della media vera.', "La media vera visiterebbe ogni texel che il pixel copre — quattrocento letture per un pixel — e nessun budget di fotogramma sopravvive a quell'aritmetica.", "È che la media viene presa sull'insieme sbagliato — quattro texel, quando il pixel ne copre quattrocento."], ["Una macchina famosa mostra quanto fosse radicata l'abitudine dei quattro texel: il Nintendo 64 filtrava con soli tre texel invece di quattro, una scorciatoia hardware i cui pesi sbilanciati inclinano visibilmente la texture — una stranezza nota come bias di triangolazione.", 'Nessuna consultazione può riassumere centinaia di texel visitandone quattro.', 'Le API tengono separate le due estremità — ingrandimento e riduzione prendono impostazioni di filtro diverse, e nulla obbliga a dare la stessa risposta ai due estremi.', "Se una superficie sarà vista piccola, fai la media della texture in anticipo e tieni la copia più piccola accanto all'originale; da lontano, campiona la copia.", 'Precalcola la media, e pagala una volta, in memoria, invece che per sempre, in letture.', 'Quella famiglia di copie pre-mediate è la catena mip — e avrà il prossimo episodio tutto per sé.']]

PT_BR = [['A filtragem bilinear responde à pergunta da consulta com um comitê de quatro.', 'Pegue os quatro texels ao redor do ponto de pouso e tire a média deles, ponderada conforme a proximidade do ponto a cada um.', 'O peso de um texel é a área do retângulo do outro lado do ponto: sente-se em cima de um texel e ele fica com quase todo o peso; bem no centro, os quatro dividem por igual.', 'A aritmética são três misturas lineares: o par de cima ao longo de um eixo, o par de baixo e depois os dois resultados ao longo do outro.', 'A um quarto do caminho e metade para baixo, o texel próximo fica com a maior parte, o canto distante com a menor, e os quatro pesos sempre somam um — a cor apenas se redistribui.', 'Em processamento de imagens, essa operação se chama interpolação bilinear; numa textura, é filtragem bilinear.', 'Uma propriedade importa para a cor: como o Episódio 8 estabeleceu, a média é tirada sobre valores lineares, decodificados de sRGB antes da filtragem — médias só significam algo em luz linear.'], ['Onde a amostragem pontual salta, o bilinear cruza a fronteira gradualmente: conforme o ponto de pouso se move, os pesos mudam, e a cor desliza para o do vizinho.', 'Os blocos se dissolvem em gradientes.', 'Terraços viram encostas.', 'Uma fotografia ampliada volta a parecer uma fotografia — suave, inevitavelmente, porque nenhum filtro pode inventar detalhes que a textura não tem.', 'O que ela não consegue fazer é deixar nítido: uma borda nítida — uma letra impressa, uma linha traçada — sai suavizada, com o contraste espalhado pela fronteira.', 'O preço é ler quatro texels em vez de um — o hardware faz isso em função fixa, então é simplesmente o padrão.', 'Quando uma API gráfica pede um filtro de ampliação, a resposta sensata, antes e agora, é linear.'], ['Mas o bilinear nunca olha além do seu bloco de dois por dois — uma única cópia da textura, em resolução total.', 'Encolha a textura até que um pixel cubra cem texels, e as quatro amostras que o bilinear pega são quatro vozes numa multidão de centenas, escolhidas conforme onde o ponto cai.', 'O cintilamento volta: o mesmo ruído rastejante e faiscante que a amostragem pontual dava, mal suavizado.', 'Para uma redução suave, a história é mais gentil.', 'Uma textura mostrada em três quartos do tamanho: as quatro amostras ponderadas se comportam como uma pequena média ponderada da vizinhança, um substituto barato da média verdadeira.', 'A média verdadeira visitaria cada texel que o pixel cobre — quatrocentas leituras por um pixel — e nenhum orçamento de quadro sobrevive a essa aritmética.', 'É que a média é tirada do conjunto errado — quatro texels, quando o pixel cobre quatrocentos.'], ['Uma máquina famosa mostra o quanto o hábito dos quatro texels era profundo: o Nintendo 64 filtrava com apenas três texels em vez de quatro, um atalho de hardware cujos pesos desequilibrados inclinam a textura visivelmente — uma esquisitice conhecida como viés de triangulação.', 'Nenhuma consulta pode resumir centenas de texels visitando quatro deles.', 'As APIs mantêm as duas pontas separadas — ampliação e redução recebem configurações de filtro diferentes, e nada obriga a mesma resposta nos dois extremos.', 'Se uma superfície vai ser vista pequena, tire a média da textura com antecedência e guarde a cópia menor ao lado do original; de longe, amostre a cópia.', 'Pré-calcule a média e pague por ela uma vez, em memória, em vez de para sempre, em leituras.', 'Essa família pré-mediada de cópias é a cadeia mip — e ela ganha o próximo episódio só para si.']]

PT_PT = [['A filtragem bilinear responde à pergunta da consulta com um comité de quatro.', 'Pegue nos quatro texels em redor do ponto de aterragem e faça a média deles, ponderada conforme a proximidade do ponto a cada um.', 'O peso de um texel é a área do retângulo do outro lado do ponto: sente-se em cima de um texel e ele fica com quase todo o peso; bem no centro, os quatro partilham por igual.', 'A aritmética são três misturas lineares: o par de cima ao longo de um eixo, o par de baixo e depois os dois resultados ao longo do outro.', 'A um quarto do caminho e metade para baixo, o texel próximo fica com a maior parte, o canto distante com a menor, e os quatro pesos somam sempre um — a cor apenas se redistribui.', 'Em processamento de imagem, esta operação chama-se interpolação bilinear; numa textura, é filtragem bilinear.', 'Uma propriedade importa para a cor: como o Episódio 8 estabeleceu, a média é tirada sobre valores lineares, descodificados de sRGB antes da filtragem — as médias só significam algo em luz linear.'], ['Onde a amostragem pontual salta, o bilinear cruza a fronteira gradualmente: à medida que o ponto de aterragem se move, os pesos mudam, e a cor desliza para o do vizinho.', 'Os blocos dissolvem-se em gradientes.', 'Os terraços tornam-se encostas.', 'Uma fotografia ampliada volta a parecer uma fotografia — suave, inevitavelmente, porque nenhum filtro pode inventar detalhe que a textura não tem.', 'O que ele não consegue fazer é tornar nítido: uma aresta nítida — uma letra impressa, uma linha traçada — sai suavizada, com o contraste espalhado pela fronteira.', 'O preço é ler quatro texels em vez de um — o hardware faz isso em função fixa, pelo que é simplesmente a predefinição.', 'Quando uma API gráfica pede um filtro de ampliação, a resposta sensata, antes e agora, é linear.'], ['Mas o bilinear nunca olha para além do seu bloco de dois por dois — uma única cópia da textura, em resolução total.', 'Encolha a textura até que um píxel cubra cem texels, e as quatro amostras que o bilinear recolhe são quatro vozes numa multidão de centenas, escolhidas conforme onde o ponto cai.', 'O cintilamento volta: o mesmo ruído rastejante e faiscante que a amostragem pontual dava, mal suavizado.', 'Para uma redução suave, a história é mais gentil.', 'Uma textura mostrada a três quartos do tamanho: as quatro amostras ponderadas comportam-se como uma pequena média ponderada da vizinhança, um substituto barato da média verdadeira.', 'A média verdadeira visitaria cada texel que o píxel cobre — quatrocentas leituras por um píxel — e nenhum orçamento de fotograma sobrevive a essa aritmética.', 'É que a média é tirada do conjunto errado — quatro texels, quando o píxel cobre quatrocentos.'], ['Uma máquina famosa mostra quão profundo era o hábito dos quatro texels: a Nintendo 64 filtrava com apenas três texels em vez de quatro, um atalho de hardware cujos pesos desequilibrados inclinam a textura visivelmente — uma excentricidade conhecida como viés de triangulação.', 'Nenhuma consulta pode resumir centenas de texels visitando quatro deles.', 'As APIs mantêm as duas extremidades separadas — ampliação e redução recebem definições de filtro diferentes, e nada obriga à mesma resposta nos dois extremos.', 'Se uma superfície vai ser vista pequena, faça a média da textura antecipadamente e guarde a cópia mais pequena ao lado do original; de longe, amostre a cópia.', 'Pré-calcule a média e pague por ela uma vez, em memória, em vez de para sempre, em leituras.', 'Essa família pré-mediada de cópias é a cadeia mip — e ganha o próximo episódio só para si.']]

ZH = [['双线性过滤用一个四人委员会来回答查找问题。', '取着陆点周围的四个纹素，对它们求加权平均，权重取决于点离每个纹素的远近。', '一个纹素的权重是点另一侧矩形的面积：坐在一个纹素上面，它就拿走几乎全部权重；正坐中心，四个纹素均等分享。', '算术是三次线性混合：沿一个轴混合上面一对，混合下面一对，再沿另一个轴混合这两个结果。', '在横向四分之一、纵向一半处，最近的纹素拿走最大份额，最远的角拿走最小份额，四个权重之和永远为一——颜色只是重新分配。', '在图像处理中，这个运算叫做双线性插值；用在纹理上，就是双线性过滤。', '还有一个对颜色重要的性质：正如第 8 集所确立的，被平均的是线性值，在过滤前从 sRGB 解码——平均只有在线性光中才有意义。'], ['点采样跳跃前进，双线性则逐渐跨越边界：随着着陆点移动，权重随之变化，颜色滑向邻居的值。', '块溶解成渐变。', '台阶变成斜坡。', '放大的照片重新像一张照片——柔和，不可避免，因为没有过滤器能发明纹理所没有的细节。', '它做不到的是变锐利：一条锐利边缘——一个印刷字母、一道标线——会变柔和，其对比度被摊到边界上。', '代价是读取四个纹素而不是一个——硬件用固定功能做这件事，所以它就是默认设置。', '当图形 API 要求一个放大过滤器时，理智的答案，无论过去还是现在，都是线性。'], ['但双线性从不看向它的二乘二块之外——只处理纹理的一个副本，全分辨率。', '把纹理缩到一个像素覆盖一百个纹素，双线性取的四个样本，是数百个中的四个声音，由点落在哪里决定。', '闪烁回来了：和点采样给出的同一种爬行、闪耀的噪声，几乎没有柔和。', '对于温和的缩小，故事更宽容。', '一张以四分之三尺寸显示的纹理：四个加权样本就像邻域的一个小型加权平均，是真实平均的廉价替身。', '真实平均会访问像素覆盖的每一个纹素——一个像素四百次读取——没有任何帧预算能在这样的算术下存活。', '而是平均取自错误的集合——四个纹素，而像素覆盖了四百个。'], ['一台著名的机器显示出四纹素习惯有多根深蒂固：任天堂 64 只用三个纹素而不是四个来过滤，这是一种硬件捷径，其失衡的权重明显地扭曲纹理——一种被称为三角化偏差的怪癖。', '任何查找都无法通过访问其中四个纹素来概括数百个纹素。', 'API 把两端分开——放大和缩小采用不同的过滤器设置，没有什么强迫两端给出相同的答案。', '如果一块表面将被看得很小，就提前对纹理求平均，并把较小的副本放在原件旁边；远处，采样那份副本。', '预先计算平均，用内存一次付清，而不是用读取永远支付。', '这个预先平均好的副本家族就是 mip 链——它将独享下一集。']]

PA = [['ਬਾਈਲੀਨੀਅਰ ਫਿਲਟਰਿੰਗ ਲੁੱਕਅੱਪ ਸਵਾਲ ਦਾ ਜਵਾਬ ਚਾਰਾਂ ਦੀ ਕਮੇਟੀ ਨਾਲ ਦਿੰਦੀ ਹੈ।', 'ਉਤਰਨ ਵਾਲੇ ਬਿੰਦੂ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਦੇ ਚਾਰ ਟੈਕਸਲ ਲਓ ਅਤੇ ਉਹਨਾਂ ਦਾ ਭਾਰ-ਅਧਾਰਿਤ ਔਸਤ ਕੱਢੋ, ਇਸ ਅਨੁਸਾਰ ਕਿ ਬਿੰਦੂ ਹਰ ਇੱਕ ਦੇ ਕਿੰਨਾ ਨੇੜੇ ਬੈਠਦਾ ਹੈ।', 'ਕਿਸੇ ਟੈਕਸਲ ਦਾ ਭਾਰ ਬਿੰਦੂ ਦੇ ਦੂਜੇ ਪਾਸੇ ਵਾਲੇ ਆਇਤ ਦਾ ਖੇਤਰਫਲ ਹੈ: ਕਿਸੇ ਟੈਕਸਲ ਦੇ ਉੱਪਰ ਬੈਠੋ ਅਤੇ ਉਹ ਲਗਭਗ ਸਾਰਾ ਭਾਰ ਲੈ ਲੈਂਦਾ ਹੈ; ਬਿਲਕੁਲ ਕੇਂਦਰ ਵਿੱਚ, ਚਾਰੇ ਬਰਾਬਰ ਵੰਡਦੇ ਹਨ।', 'ਹਿਸਾਬ ਤਿੰਨ ਲੀਨੀਅਰ ਮਿਸ਼ਰਣ ਹਨ: ਇੱਕ ਧੁਰੇ ਦੇ ਨਾਲ ਉੱਪਰਲਾ ਜੋੜਾ, ਹੇਠਲਾ ਜੋੜਾ, ਫਿਰ ਦੋਵੇਂ ਨਤੀਜੇ ਦੂਜੇ ਧੁਰੇ ਦੇ ਨਾਲ।', 'ਇੱਕ ਚੌਥਾਈ ਰਸਤੇ ਅਤੇ ਅੱਧਾ ਹੇਠਾਂ, ਨੇੜਲਾ ਟੈਕਸਲ ਸਭ ਤੋਂ ਵੱਡਾ ਹਿੱਸਾ ਲੈਂਦਾ ਹੈ, ਦੂਰ ਵਾਲਾ ਕੋਨਾ ਸਭ ਤੋਂ ਛੋਟਾ, ਅਤੇ ਚਾਰੇ ਭਾਰ ਹਮੇਸ਼ਾ ਇੱਕ ਤੱਕ ਜੁੜਦੇ ਹਨ — ਰੰਗ ਸਿਰਫ਼ ਮੁੜ-ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ।', "ਚਿੱਤਰ ਪ੍ਰੋਸੈਸਿੰਗ ਵਿੱਚ ਇਸ ਕਾਰਵਾਈ ਨੂੰ ਬਾਈਲੀਨੀਅਰ ਇੰਟਰਪੋਲੇਸ਼ਨ ਕਿਹਾ ਜਾਂਦਾ ਹੈ; ਟੈਕਸਚਰ 'ਤੇ, ਇਹ ਬਾਈਲੀਨੀਅਰ ਫਿਲਟਰਿੰਗ ਹੈ।", 'ਇੱਕ ਗੁਣ ਰੰਗ ਲਈ ਮਹੱਤਵਪੂਰਨ ਹੈ: ਜਿਵੇਂ ਐਪੀਸੋਡ 8 ਨੇ ਸਥਾਪਤ ਕੀਤਾ, ਔਸਤ ਕੀਤੇ ਮੁੱਲ ਲੀਨੀਅਰ ਹਨ, ਫਿਲਟਰ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ sRGB ਤੋਂ ਡੀਕੋਡ ਕੀਤੇ ਗਏ — ਔਸਤਾਂ ਦਾ ਅਰਥ ਸਿਰਫ਼ ਲੀਨੀਅਰ ਰੋਸ਼ਨੀ ਵਿੱਚ ਹੁੰਦਾ ਹੈ।'], ['ਜਿੱਥੇ ਪੁਆਇੰਟ ਸੈਂਪਲਿੰਗ ਕਦਮ ਚੁੱਕਦੀ ਹੈ, ਬਾਈਲੀਨੀਅਰ ਸਰਹੱਦ ਨੂੰ ਹੌਲੀ-ਹੌਲੀ ਪਾਰ ਕਰਦਾ ਹੈ: ਜਿਵੇਂ-ਜਿਵੇਂ ਉਤਰਨ ਵਾਲਾ ਬਿੰਦੂ ਹਿੱਲਦਾ ਹੈ, ਭਾਰ ਬਦਲਦੇ ਹਨ, ਅਤੇ ਰੰਗ ਗੁਆਂਢੀ ਦੇ ਮੁੱਲ ਵੱਲ ਸਰਕਦਾ ਹੈ।', 'ਬਲਾਕ ਗਰੇਡੀਐਂਟਾਂ ਵਿੱਚ ਘੁਲ ਜਾਂਦੇ ਹਨ।', 'ਛੱਤਾਂ ਢਲਾਨਾਂ ਬਣ ਜਾਂਦੀਆਂ ਹਨ।', "ਵੱਡੀ ਕੀਤੀ ਫੋਟੋ ਮੁੜ ਫੋਟੋ ਵਰਗੀ ਲੱਗਦੀ ਹੈ — ਨਰਮ, ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ, ਕਿਉਂਕਿ ਕੋਈ ਫਿਲਟਰ ਉਹ ਵੇਰਵਾ ਨਹੀਂ ਖੋਜ ਸਕਦਾ ਜੋ ਟੈਕਸਚਰ ਵਿੱਚ ਨਹੀਂ ਹੈ।", "ਜੋ ਇਹ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਉਹ ਹੈ ਤਿੱਖਾ ਕਰਨਾ: ਇੱਕ ਤਿੱਖਾ ਕਿਨਾਰਾ — ਇੱਕ ਛਪਿਆ ਅੱਖਰ, ਇੱਕ ਖਿੱਚੀ ਲਕੀਰ — ਨਰਮ ਹੋ ਕੇ ਨਿਕਲਦਾ ਹੈ, ਉਸਦਾ ਕੰਟ੍ਰਾਸਟ ਸਰਹੱਦ 'ਤੇ ਫੈਲ ਜਾਂਦਾ ਹੈ।", 'ਕੀਮਤ ਇੱਕ ਦੀ ਬਜਾਏ ਚਾਰ ਟੈਕਸਲ ਪੜ੍ਹਨਾ ਹੈ — ਹਾਰਡਵੇਅਰ ਇਹ ਫਿਕਸਡ ਫੰਕਸ਼ਨ ਵਿੱਚ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ ਬਸ ਡਿਫਾਲਟ ਹੈ।', 'ਜਦੋਂ ਕੋਈ ਗ੍ਰਾਫਿਕਸ API ਵੱਡਾਕਰਨ ਫਿਲਟਰ ਮੰਗਦਾ ਹੈ, ਤਾਂ ਸਮਝਦਾਰ ਜਵਾਬ, ਉਦੋਂ ਵੀ ਅਤੇ ਹੁਣ ਵੀ, ਲੀਨੀਅਰ ਹੈ।'], ["ਪਰ ਬਾਈਲੀਨੀਅਰ ਕਦੇ ਆਪਣੇ ਦੋ-ਗੁਣਾ-ਦੋ ਬਲਾਕ ਤੋਂ ਬਾਹਰ ਨਹੀਂ ਵੇਖਦਾ — ਟੈਕਸਚਰ ਦੀ ਇੱਕੋ ਕਾਪੀ, ਪੂਰੇ ਰੈਜ਼ੋਲਿਊਸ਼ਨ 'ਤੇ।", 'ਟੈਕਸਚਰ ਨੂੰ ਇੰਨਾ ਛੋਟਾ ਕਰੋ ਕਿ ਇੱਕ ਪਿਕਸਲ ਸੌ ਟੈਕਸਲ ਢੱਕੇ, ਅਤੇ ਬਾਈਲੀਨੀਅਰ ਜੋ ਚਾਰ ਨਮੂਨੇ ਲੈਂਦਾ ਹੈ ਉਹ ਸੈਂਕੜਿਆਂ ਦੀ ਭੀੜ ਵਿੱਚੋਂ ਚਾਰ ਆਵਾਜ਼ਾਂ ਹਨ, ਇਸ ਅਨੁਸਾਰ ਚੁਣੀਆਂ ਕਿ ਬਿੰਦੂ ਕਿੱਥੇ ਉਤਰਦਾ ਹੈ।', 'ਝਿਲਮਿਲ ਮੁੜ ਆਉਂਦੀ ਹੈ: ਉਹੀ ਰੇਂਗਣ ਵਾਲਾ, ਚਮਕਣ ਵਾਲਾ ਸ਼ੋਰ ਜੋ ਪੁਆਇੰਟ ਸੈਂਪਲਿੰਗ ਨੇ ਦਿੱਤਾ ਸੀ, ਮਸਾਂ ਨਰਮ ਹੋਇਆ।', 'ਨਰਮ ਸੁੰਗਾੜਨ ਲਈ ਕਹਾਣੀ ਦਿਆਲੂ ਹੈ।', "ਤਿੰਨ-ਚੌਥਾਈ ਆਕਾਰ 'ਤੇ ਦਿਖਾਇਆ ਟੈਕਸਚਰ: ਚਾਰ ਭਾਰਿਤ ਨਮੂਨੇ ਗੁਆਂਢ ਦੇ ਛੋਟੇ ਭਾਰਿਤ ਔਸਤ ਵਾਂਗ ਵਿਵਹਾਰ ਕਰਦੇ ਹਨ, ਸੱਚੇ ਔਸਤ ਦਾ ਸਸਤਾ ਬਦਲ।", 'ਸੱਚਾ ਔਸਤ ਉਸ ਹਰ ਟੈਕਸਲ ਨੂੰ ਵੇਖੇਗਾ ਜੋ ਪਿਕਸਲ ਢੱਕਦਾ ਹੈ — ਇੱਕ ਪਿਕਸਲ ਲਈ ਚਾਰ ਸੌ ਰੀਡ — ਅਤੇ ਕੋਈ ਫਰੇਮ ਬਜਟ ਅਜਿਹੇ ਹਿਸਾਬ ਤੋਂ ਨਹੀਂ ਬਚਦਾ।', 'ਇਹ ਹੈ ਕਿ ਔਸਤ ਗਲਤ ਸਮੂਹ ਉੱਤੇ ਲਿਆ ਜਾਂਦਾ ਹੈ — ਚਾਰ ਟੈਕਸਲ, ਜਦੋਂ ਪਿਕਸਲ ਚਾਰ ਸੌ ਢੱਕਦਾ ਹੈ।'], ["ਇੱਕ ਮਸ਼ਹੂਰ ਮਸ਼ੀਨ ਦਿਖਾਉਂਦੀ ਹੈ ਕਿ ਚਾਰ-ਟੈਕਸਲ ਆਦਤ ਕਿੰਨੀ ਡੂੰਘੀ ਸੀ: ਨਿਨਟੈਂਡੋ 64 ਨੇ ਚਾਰ ਦੀ ਬਜਾਏ ਸਿਰਫ਼ ਤਿੰਨ ਟੈਕਸਲਾਂ ਨਾਲ ਫਿਲਟਰ ਕੀਤਾ, ਇੱਕ ਹਾਰਡਵੇਅਰ ਸ਼ਾਰਟਕੱਟ ਜਿਸਦੇ ਅਸੰਤੁਲਿਤ ਭਾਰ ਟੈਕਸਚਰ ਨੂੰ ਦਿਖਾਈ ਦੇਣ ਯੋਗ ਤੌਰ 'ਤੇ ਟੇਢਾ ਕਰਦੇ ਹਨ — ਇੱਕ ਅਜੀਬ ਗੱਲ ਜੋ ਤਿਕੋਣੀਕਰਨ ਪੱਖਪਾਤ ਵਜੋਂ ਜਾਣੀ ਜਾਂਦੀ ਹੈ।", 'ਕੋਈ ਲੁੱਕਅੱਪ ਸੈਂਕੜੇ ਟੈਕਸਲਾਂ ਨੂੰ ਉਹਨਾਂ ਵਿੱਚੋਂ ਚਾਰ ਨੂੰ ਵੇਖ ਕੇ ਸਾਰ ਨਹੀਂ ਦੇ ਸਕਦੀ।', "API ਦੋਵੇਂ ਸਿਰੇ ਵੱਖ-ਵੱਖ ਰੱਖਦੀਆਂ ਹਨ — ਵੱਡਾਕਰਨ ਅਤੇ ਸੁੰਗਾੜਨ ਵੱਖਰੀਆਂ ਫਿਲਟਰ ਸੈਟਿੰਗਾਂ ਲੈਂਦੇ ਹਨ, ਅਤੇ ਕੋਈ ਚੀਜ਼ ਦੋਵੇਂ ਸਿਰਿਆਂ 'ਤੇ ਇੱਕੋ ਜਵਾਬ ਲਈ ਮਜਬੂਰ ਨਹੀਂ ਕਰਦੀ।", 'ਜੇ ਕੋਈ ਸਤ੍ਹਾ ਛੋਟੀ ਦਿਖਾਈ ਦੇਣੀ ਹੈ, ਤਾਂ ਟੈਕਸਚਰ ਦਾ ਔਸਤ ਪਹਿਲਾਂ ਤੋਂ ਕੱਢੋ ਅਤੇ ਛੋਟੀ ਕਾਪੀ ਨੂੰ ਮੂਲ ਦੇ ਨਾਲ ਰੱਖੋ; ਦੂਰੋਂ, ਕਾਪੀ ਨੂੰ ਸੈਂਪਲ ਕਰੋ।', 'ਔਸਤ ਨੂੰ ਪਹਿਲਾਂ ਤੋਂ ਗਿਣੋ, ਅਤੇ ਇਸਦੀ ਕੀਮਤ ਇੱਕ ਵਾਰ, ਮੈਮੋਰੀ ਵਿੱਚ, ਅਦਾ ਕਰੋ, ਹਮੇਸ਼ਾ, ਰੀਡਾਂ ਵਿੱਚ, ਦੀ ਬਜਾਏ।', 'ਪਹਿਲਾਂ-ਤੋਂ-ਔਸਤ ਕੀਤੀਆਂ ਕਾਪੀਆਂ ਦਾ ਉਹ ਪਰਿਵਾਰ ਮਿਪ ਚੇਨ ਹੈ — ਅਤੇ ਇਸਨੂੰ ਅਗਲਾ ਐਪੀਸੋਡ ਆਪਣੇ ਲਈ ਮਿਲਦਾ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"bilinear-filtering.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "bilinear-filtering.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Bounce, and Its One Law",
              2: "The Untidy Bounce That Shows Us Everything",
              3: "Fresnel: How Much Bounces at All",
              4: "Why Metal Shines Colored and Plastic Shines White"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Bilinear Filtering? ({NAMES[lang]})",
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
