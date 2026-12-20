"""Subtitles for Episode 21 — What is HDR Color Data?

Created Dec 20, 2026, with the episode. Eight languages: the
English track plus sentence-aligned translations in French,
Spanish, Italian, Brazilian Portuguese, European Portuguese,
Chinese and Punjabi (one label per language, Portuguese split as
the sole exception — the Ep16–23 pattern). Translations are
machine drafts (see the script.<lang>.md headers).

Timing model (identical to the Ep20–22 neighbours): segment
durations are computed ANALYTICALLY from the fitted Umbrella takes
plus TAIL_PAD — exactly the way build_umbrella derives them.
Sentence windows come from panels.sentence_windows (ASR word
onsets). English chunks are timed by the measured onset of the
first word of each chunk (panels.chunk_bounds), so the English
SRT cues are identical to the burned portrait .ass cues; other
languages split each sentence window by word share (character
share for Chinese).

Outputs: subtitles/hdr-color-data.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/hdr-color-data.en.studio.srt (English, pre-shifted by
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

FR = [
    [
        "Commencez par la texture ordinaire dans laquelle chaque image a vécu jusqu'ici.",
        "Huit bits par canal : deux cent cinquante-six pas, répartis uniformément entre zéro et un.",
        "Pour une image terminée, c'est largement suffisant.",
        "Pour la lumière elle-même, cela échoue aux deux extrémités.",
        "En haut, la lumière ne s'arrête pas à un.",
        "Dans un pipeline linéaire, un n'est que la luminosité que vous avez choisi d'appeler référence — un disque solaire peut se situer mille fois plus haut.",
        "Une texture en nombres entiers écrête tout cela à la même valeur plate.",
        "En bas, l'espacement uniforme s'épuise : dans les ombres, chaque pas représente une grande fraction de la lumière réellement présente, et les dégradés doux se brisent en bandes.",
        "Plus de bits entiers ne font que déplacer le mur : les pas restent uniformes, gaspillés sur les valeurs énormes et affamés sur les toutes petites.",
        "Ce qu'il faut à la lumière, c'est un pas qui grandit avec la valeur qu'il mesure : une précision qui flotte.",
    ],
    [
        "Prenez donc seize bits et dépensez-les autrement.",
        "Un bit contient le signe, cinq bits contiennent un exposant — une puissance de deux qui met tout le reste à l'échelle — et dix bits contiennent la mantisse, les chiffres de la valeur.",
        "C'est un demi-flottant : le membre à seize bits de la famille des flottants que vos shaders utilisent déjà à trente-deux bits.",
        "L'exposant achète la plage : de presque zéro jusqu'à soixante-cinq mille cinq cent quatre — environ trente stops de lumière.",
        "La mantisse fixe le prix : mille vingt-quatre pas à l'intérieur de chaque doublement, soit environ trois chiffres décimaux.",
        "Mais les pas ne sont pas uniformes — et c'est le bon compromis pour la lumière.",
        "Doublez la valeur et le pas double avec elle — l'écart entre voisins ne dépasse jamais environ un dixième de pour cent de la valeur elle-même.",
        "Des pas fins dans les ombres, là où votre œil compte chacun d'eux.",
        "Des pas grossiers dans les hautes lumières, là où un dixième de pour cent est invisible.",
        "La lumière se mesure en rapports — stops, doublements — et la précision de ce nombre fonctionne de la même façon.",
    ],
    [
        "Sur le GPU, c'est un format de texture de premier ordre — RGBA16F, quatre canaux en demi-flottants — échantillonné, filtré et mélangé nativement par le matériel.",
        "Rendez dedans, et la luminosité s'accumule bien au-delà de un, en attendant le tone mapping.",
        "C'est aussi le scRGB de l'épisode sur le swapchain : flottant, linéaire, en dessous de zéro et au-dessus de un.",
        "Sur disque, le demi-flottant a un foyer qui a été conçu autour de lui : OpenEXR.",
        "Industrial Light and Magic a créé le format pour la production cinématographique, et l'a publié en open source en deux mille trois.",
        "Le demi-flottant est un type de pixel natif dans le format, à côté du flottant de trente-deux bits pour les canaux qui en demandent plus, comme la profondeur.",
        "Et un fichier ne se limite pas à quatre canaux : il transporte autant de canaux nommés que le travail en exige — profondeur, vecteurs de mouvement, mattes — avec une compression le plus souvent sans perte.",
        "Pourquoi construire un format de fichier autour d'un flottant de seize bits ?",
        "Parce que le cinéma avait besoin des deux extrémités à la fois : la plage du film scanné et de la lumière rendue, avec des pas fins là où l'œil les cherche.",
        "Il est devenu le format de fichier HDR standard du cinéma et des effets visuels — et c'est là qu'ACES conserve ses images de production : des demi-flottants, dans des fichiers EXR.",
        "L'instinct est toutefois plus ancien que le demi-flottant : des années plus tôt, le format Radiance partageait déjà un seul exposant entre trois canaux de couleur.",
        "Retenez cette forme.",
        "Elle revient.",
    ],
    [
        "Rien de tout cela n'est gratuit.",
        "Quatre canaux à deux octets chacun font huit octets par pixel — le double de la texture ordinaire de huit bits, et une seule image 4K représente environ soixante-six mégaoctets avant les mipmaps.",
        "Pire, les textures ne sont pas seulement stockées ; elles sont échantillonnées, constamment, alors la facture de bande passante arrive à échéance à chaque image.",
        "Et le matériel n'a pas toujours été disposé à payer.",
        "Les GPU plus anciens et mobiles n'avaient tout simplement pas de textures en demi-flottants, ou les stockaient sans pouvoir les filtrer, ou facturaient tellement que le budget craquait quand même.",
        "C'est dans cet écart que vit le reste de cette famille.",
        "Là où le demi-flottant est proposé, c'est tout simplement la réponse — de la lumière, stockée comme de la lumière, rien à décoder.",
        "Là où il ne l'est pas — là où tout ce que le matériel vous donne est une texture ordinaire de huit bits et un canal alpha — vous faites passer la plage en contrebande à la place.",
        "Et c'est là qu'intervient RGBM.",
    ],
]

ES = [
    [
        "Empieza con la textura ordinaria en la que ha vivido cada imagen hasta ahora.",
        "Ocho bits por canal: doscientos cincuenta y seis pasos, repartidos de manera uniforme entre cero y uno.",
        "Para una imagen terminada, eso es más que suficiente.",
        "Para la luz en sí, falla en ambos extremos.",
        "En la parte alta, la luz no se detiene en uno.",
        "En un pipeline lineal, uno es solo el brillo que elegiste llamar referencia: un disco solar puede estar mil veces más alto.",
        "Una textura de enteros recorta todo eso al mismo valor plano.",
        "En la parte baja, el espaciado uniforme se agota: en las sombras, cada paso es una fracción grande de la luz que realmente hay, y los degradados suaves se rompen en bandas.",
        "Más bits enteros solo mueven la pared: los pasos siguen siendo uniformes, desperdiciados en los valores enormes y hambrientos en los diminutos.",
        "Lo que la luz necesita es un paso que crezca con el valor que mide: una precisión que flote.",
    ],
    [
        "Así que toma dieciséis bits y gástalos de otra manera.",
        "Un bit guarda el signo, cinco bits guardan un exponente —una potencia de dos que escala todo lo demás— y diez bits guardan la mantisa, los dígitos del valor.",
        "Eso es un medio flotante: el miembro de dieciséis bits de la familia de punto flotante que tus shaders ya usan con treinta y dos bits.",
        "El exponente compra el rango: desde casi cero hasta sesenta y cinco mil quinientos cuatro, unos treinta pasos de luz.",
        "La mantisa fija el precio: mil veinticuatro pasos dentro de cada duplicación, aproximadamente tres dígitos decimales.",
        "Pero los pasos no son uniformes, y ese es el intercambio correcto para la luz.",
        "Duplica el valor y el paso se duplica con él: la brecha entre vecinos nunca supera aproximadamente una décima parte de un por ciento del propio valor.",
        "Pasos finos en las sombras, donde tu ojo cuenta cada uno.",
        "Pasos gruesos en las luces altas, donde una décima parte de un por ciento es invisible.",
        "La luz se mide en proporciones —pasos, duplicaciones— y la precisión de este número funciona de la misma manera.",
    ],
    [
        "En la GPU, es un formato de textura de primera clase —RGBA16F, cuatro canales medios— muestreado, filtrado y mezclado de forma nativa por el hardware.",
        "Renderiza en él, y el brillo se acumula mucho más allá de uno, esperando el mapeo de tonos.",
        "También es el scRGB del episodio del swapchain: punto flotante, lineal, por debajo de cero y por encima de uno.",
        "En disco, el medio flotante tiene un hogar que fue diseñado en torno a él: OpenEXR.",
        "Industrial Light and Magic creó el formato para la producción cinematográfica y lo publicó como código abierto en dos mil tres.",
        "El medio flotante es un tipo de píxel nativo en el formato, junto al flotante de treinta y dos bits para los canales que necesitan más, como la profundidad.",
        "Y un archivo no se limita a cuatro canales: lleva tantos canales con nombre como necesite el trabajo —profundidad, vectores de movimiento, mattes— con una compresión que es en su mayor parte sin pérdidas.",
        "¿Por qué construir un formato de archivo en torno a un flotante de dieciséis bits?",
        "Porque el cine necesitaba ambos extremos a la vez: el rango de la película escaneada y de la luz renderizada, con pasos finos donde el ojo los busca.",
        "Se convirtió en el formato de archivo HDR estándar del cine y los efectos visuales, y es donde ACES guarda sus imágenes de producción: medios flotantes, en archivos EXR.",
        "El instinto es más antiguo que el medio flotante, sin embargo: años antes, el formato Radiance ya compartía un solo exponente entre tres canales de color.",
        "Recuerda esa forma.",
        "Vuelve.",
    ],
    [
        "Nada de eso es gratis.",
        "Cuatro canales de dos bytes cada uno son ocho bytes por píxel —el doble de la textura ordinaria de ocho bits, y un solo fotograma 4K ocupa unos sesenta y seis megabytes antes de los mipmaps.",
        "Peor aún, las texturas no solo se almacenan; se muestrean constantemente, así que la factura de ancho de banda vence en cada fotograma.",
        "Y el hardware no siempre ha estado dispuesto a pagar.",
        "Las GPU antiguas y móviles carecían por completo de texturas de medio flotante, o las almacenaban pero no las filtraban, o cobraban tanto que el presupuesto se rompía de todos modos.",
        "Ese hueco es donde vive el resto de esta familia.",
        "Donde se ofrece el medio flotante, es simplemente la respuesta: luz, almacenada como luz, sin nada que decodificar.",
        "Donde no se ofrece —donde todo lo que el hardware te da es una textura ordinaria de ocho bits y un canal alfa— pasas el rango de contrabando en su lugar.",
        "Y ahí es donde entra RGBM.",
    ],
]

IT = [
    [
        "Parti dalla texture ordinaria in cui ogni immagine è vissuta finora.",
        "Otto bit per canale: duecentocinquantasei passi, distribuiti in modo uniforme tra zero e uno.",
        "Per un'immagine finita, è più che sufficiente.",
        "Per la luce stessa, fallisce a entrambe le estremità.",
        "In alto, la luce non si ferma a uno.",
        "In una pipeline lineare, uno è solo la luminosità che hai scelto di chiamare riferimento — un disco solare può stare mille volte più in alto.",
        "Una texture a interi taglia tutto allo stesso valore piatto.",
        "In basso, la spaziatura uniforme si esaurisce: nelle ombre ogni passo è una frazione grande della luce realmente presente, e i gradienti morbidi si spezzano in bande.",
        "Più bit interi spostano solo il muro: i passi restano uniformi, sprecati sui valori enormi e affamati su quelli minuscoli.",
        "Ciò di cui la luce ha bisogno è un passo che cresca con il valore che misura: una precisione che galleggia.",
    ],
    [
        "Prendi quindi sedici bit e spendili in modo diverso.",
        "Un bit contiene il segno, cinque bit contengono un esponente — una potenza di due che scala tutto il resto — e dieci bit contengono la mantissa, le cifre del valore.",
        "Questo è un mezzo float: il membro a sedici bit della famiglia dei float che i tuoi shader usano già a trentadue bit.",
        "L'esponente compra l'intervallo: da quasi zero fino a sessantacinquemila cinquecentoquattro — circa trenta stop di luce.",
        "La mantissa stabilisce il prezzo: mille ventiquattro passi dentro ogni raddoppio, circa tre cifre decimali.",
        "Ma i passi non sono uniformi — ed è il giusto compromesso per la luce.",
        "Raddoppia il valore e il passo raddoppia con esso — la distanza tra vicini non è mai più di circa un decimo dell'uno per cento del valore stesso.",
        "Passi fini nelle ombre, dove il tuo occhio li conta uno per uno.",
        "Passi grossolani nelle alte luci, dove un decimo dell'uno per cento è invisibile.",
        "La luce si misura in rapporti — stop, raddoppi — e la precisione di questo numero funziona allo stesso modo.",
    ],
    [
        "Sulla GPU, è un formato di texture di prima classe — RGBA16F, quattro canali a mezzi float — campionato, filtrato e miscelato nativamente dall'hardware.",
        "Renderizza al suo interno, e la luminosità si accumula ben oltre uno, in attesa del tone mapping.",
        "È anche lo scRGB dell'episodio sulla swapchain: float, lineare, sotto zero e sopra uno.",
        "Su disco, il mezzo float ha una casa progettata intorno a esso: OpenEXR.",
        "Industrial Light and Magic ha creato il formato per la produzione cinematografica e lo ha rilasciato come open source nel duemilatre.",
        "Il mezzo float è un tipo di pixel nativo nel formato, accanto al float a trentadue bit per i canali che ne richiedono di più, come la profondità.",
        "E un file non è limitato a quattro canali: trasporta tanti canali nominati quanti ne servono al lavoro — profondità, vettori di movimento, matte — con una compressione per lo più senza perdite.",
        "Perché costruire un formato di file intorno a un float a sedici bit?",
        "Perché il cinema aveva bisogno di entrambe le estremità allo stesso tempo: l'intervallo della pellicola scansionata e della luce renderizzata, con passi fini dove l'occhio li cerca.",
        "È diventato il formato di file HDR standard del cinema e degli effetti visivi — ed è dove ACES conserva le sue immagini di produzione: mezzi float, in file EXR.",
        "L'istinto è più vecchio del mezzo float, però: anni prima, il formato Radiance condivideva già un unico esponente tra tre canali di colore.",
        "Ricorda quella forma.",
        "Ritorna.",
    ],
    [
        "Niente di tutto questo è gratuito.",
        "Quattro canali da due byte ciascuno fanno otto byte per pixel — il doppio della normale texture a otto bit, e un singolo fotogramma 4K occupa circa sessantasei megabyte prima delle mipmap.",
        "Peggio, le texture non vengono solo memorizzate; vengono campionate, costantemente, quindi il conto della larghezza di banda arriva a scadenza a ogni fotogramma.",
        "E l'hardware non è sempre stato disposto a pagare.",
        "Le GPU più vecchie e mobili non avevano affatto texture a mezzi float, oppure le memorizzavano ma non le filtravano, oppure le facevano pagare così tanto che il budget si rompeva comunque.",
        "È in quel vuoto che vive il resto di questa famiglia.",
        "Dove il mezzo float è offerto, è semplicemente la risposta — luce, memorizzata come luce, niente da decodificare.",
        "Dove non lo è — dove tutto ciò che l'hardware ti dà è una normale texture a otto bit e un canale alfa — fai passare l'intervallo di contrabbando al suo posto.",
        "Ed è lì che entra in scena RGBM.",
    ],
]

PT_BR = [
    [
        "Comece com a textura comum em que todas as imagens viveram até agora.",
        "Oito bits por canal: duzentos e cinquenta e seis passos, distribuídos de maneira uniforme entre zero e um.",
        "Para uma imagem finalizada, isso é mais do que suficiente.",
        "Para a própria luz, ela falha nas duas pontas.",
        "No topo, a luz não para em um.",
        "Em um pipeline linear, um é apenas o brilho que você escolheu chamar de referência — um disco solar pode ficar mil vezes mais alto.",
        "Uma textura de inteiros corta tudo isso para o mesmo valor plano.",
        "Na parte de baixo, o espaçamento uniforme se esgota: nas sombras, cada passo é uma fração grande da luz que realmente está ali, e os gradientes suaves se quebram em faixas.",
        "Mais bits inteiros só movem a parede: os passos continuam uniformes, desperdiçados nos valores enormes e famintos nos minúsculos.",
        "O que a luz precisa é de um passo que cresça junto com o valor que ele mede: uma precisão que flutua.",
    ],
    [
        "Então pegue dezesseis bits e gaste-os de um jeito diferente.",
        "Um bit guarda o sinal, cinco bits guardam um expoente — uma potência de dois que escala todo o resto — e dez bits guardam a mantissa, os dígitos do valor.",
        "Isso é um meio flutuante: o membro de dezesseis bits da família de ponto flutuante que seus shaders já usam em trinta e dois bits.",
        "O expoente compra a faixa: de quase zero até sessenta e cinco mil quinhentos e quatro — cerca de trinta pontos de luz.",
        "A mantissa define o preço: mil e vinte e quatro passos dentro de cada duplicação, aproximadamente três dígitos decimais.",
        "Mas os passos não são uniformes — e essa é a troca certa para a luz.",
        "Dobre o valor e o passo dobra junto com ele — a distância entre vizinhos nunca passa de cerca de um décimo de por cento do próprio valor.",
        "Passos finos nas sombras, onde seu olho conta cada um deles.",
        "Passos grossos nas altas luzes, onde um décimo de por cento é invisível.",
        "A luz é medida em proporções — pontos, duplicações — e a precisão desse número funciona do mesmo jeito.",
    ],
    [
        "Na GPU, ele é um formato de textura de primeira classe — RGBA16F, quatro canais de meio flutuante — amostrado, filtrado e misturado nativamente pelo hardware.",
        "Renderize nele, e o brilho se acumula muito além de um, esperando o mapeamento de tons.",
        "Ele também é o scRGB do episódio do swapchain: ponto flutuante, linear, abaixo de zero e acima de um.",
        "Em disco, o meio flutuante tem um lar que foi projetado em torno dele: OpenEXR.",
        "A Industrial Light and Magic criou o formato para a produção de cinema e o lançou como código aberto em dois mil e três.",
        "O meio flutuante é um tipo de pixel nativo no formato, ao lado do flutuante de trinta e dois bits para os canais que precisam de mais, como a profundidade.",
        "E um arquivo não fica limitado a quatro canais: ele carrega quantos canais nomeados o trabalho precisar — profundidade, vetores de movimento, mattes — com uma compressão que é na maior parte sem perdas.",
        "Por que criar um formato de arquivo em torno de um flutuante de dezesseis bits?",
        "Porque o cinema precisava das duas pontas ao mesmo tempo: a faixa do filme escaneado e da luz renderizada, com passos finos onde o olho procura por eles.",
        "Ele se tornou o formato de arquivo HDR padrão do cinema e dos efeitos visuais — e é onde ACES guarda suas imagens de produção: meios flutuantes, em arquivos EXR.",
        "O instinto é mais antigo que o meio flutuante, porém: anos antes, o formato Radiance já compartilhava um único expoente entre três canais de cor.",
        "Guarde essa forma.",
        "Ela volta.",
    ],
    [
        "Nada disso é de graça.",
        "Quatro canais com dois bytes cada um são oito bytes por pixel — o dobro da textura comum de oito bits, e um único quadro 4K ocupa cerca de sessenta e seis megabytes antes dos mipmaps.",
        "Pior: as texturas não são apenas armazenadas; elas são amostradas, constantemente, então a conta de largura de banda vence a cada quadro.",
        "E o hardware nem sempre esteve disposto a pagar.",
        "GPUs antigas e de dispositivos móveis não tinham texturas de meio flutuante de jeito nenhum, ou armazenavam mas não filtravam, ou cobravam tanto que o orçamento estourava mesmo assim.",
        "É nessa lacuna que vive o resto desta família.",
        "Onde o meio flutuante é oferecido, ele é simplesmente a resposta — luz, armazenada como luz, nada para decodificar.",
        "Onde ele não é — onde tudo que o hardware oferece é uma textura comum de oito bits e um canal alfa — você contrabandeia a faixa no lugar.",
        "E é aí que entra o RGBM.",
    ],
]

PT_PT = [
    [
        "Começa com a textura comum em que todas as imagens viveram até agora.",
        "Oito bits por canal: duzentos e cinquenta e seis passos, distribuídos de forma uniforme entre zero e um.",
        "Para uma imagem terminada, isso é mais do que suficiente.",
        "Para a própria luz, falha nas duas extremidades.",
        "No topo, a luz não para em um.",
        "Num pipeline linear, um é apenas o brilho que escolheste chamar referência — um disco solar pode ficar mil vezes mais alto.",
        "Uma textura de inteiros corta tudo isso para o mesmo valor plano.",
        "Na parte de baixo, o espaçamento uniforme está a esgotar-se: nas sombras, cada passo é uma fração grande da luz que realmente lá está, e os gradientes suaves quebram-se em bandas.",
        "Mais bits inteiros só deslocam a parede: os passos mantêm-se uniformes, desperdiçados nos valores enormes e esfomeados nos minúsculos.",
        "Aquilo de que a luz precisa é de um passo que cresça com o valor que está a medir: uma precisão que flutua.",
    ],
    [
        "Por isso, pega em dezasseis bits e gasta-os de outra forma.",
        "Um bit guarda o sinal, cinco bits guardam um expoente — uma potência de dois que escala tudo o resto — e dez bits guardam a mantissa, os dígitos do valor.",
        "Isso é um meio flutuante: o membro de dezasseis bits da família de vírgula flutuante que os teus shaders já usam com trinta e dois bits.",
        "O expoente compra a gama: de quase zero até sessenta e cinco mil quinhentos e quatro — cerca de trinta stops de luz.",
        "A mantissa define o preço: mil e vinte e quatro passos dentro de cada duplicação, aproximadamente três dígitos decimais.",
        "Mas os passos não são uniformes — e essa é a troca certa para a luz.",
        "Duplica o valor e o passo duplica com ele — a distância entre vizinhos nunca é superior a cerca de um décimo de um por cento do próprio valor.",
        "Passos finos nas sombras, onde o teu olho está a contar cada um deles.",
        "Passos grosseiros nas altas luzes, onde um décimo de um por cento é invisível.",
        "A luz mede-se em proporções — stops, duplicações — e a precisão deste número funciona da mesma forma.",
    ],
    [
        "Na GPU, é um formato de textura de primeira classe — RGBA16F, quatro canais de meio flutuante — amostrado, filtrado e misturado nativamente pelo hardware.",
        "Renderiza para ele, e o brilho está a acumular-se muito para além de um, à espera do mapeamento de tons.",
        "É também o scRGB do episódio do swapchain: vírgula flutuante, linear, abaixo de zero e acima de um.",
        "Em disco, o meio flutuante tem uma casa que foi desenhada à volta dele: OpenEXR.",
        "A Industrial Light and Magic criou o formato para a produção cinematográfica e lançou-o como código aberto em dois mil e três.",
        "O meio flutuante é um tipo de píxel nativo no formato, ao lado do flutuante de trinta e dois bits para os canais que precisam de mais, como a profundidade.",
        "E um ficheiro não se limita a quatro canais: transporta tantos canais nomeados quantos o trabalho exigir — profundidade, vetores de movimento, mattes — com uma compressão que é, na sua maior parte, sem perdas.",
        "Por que razão construir um formato de ficheiro em torno de um flutuante de dezasseis bits?",
        "Porque o cinema precisava das duas extremidades ao mesmo tempo: a gama do filme digitalizado e da luz renderizada, com passos finos onde o olho os procura.",
        "Tornou-se o formato de ficheiro HDR padrão do cinema e dos efeitos visuais — e é onde o ACES guarda as suas imagens de produção: meios flutuantes, em ficheiros EXR.",
        "O instinto é, contudo, mais antigo do que o meio flutuante: anos antes, o formato Radiance já estava a partilhar um único expoente entre três canais de cor.",
        "Lembra-te desta forma.",
        "Ela volta.",
    ],
    [
        "Nada disto é gratuito.",
        "Quatro canais com dois bytes cada um são oito bytes por píxel — o dobro da textura comum de oito bits, e um único fotograma 4K ocupa cerca de sessenta e seis megabytes antes dos mipmaps.",
        "Pior: as texturas não são apenas armazenadas; estão constantemente a ser amostradas, por isso a fatura da largura de banda vence a cada fotograma.",
        "E o hardware nem sempre esteve disposto a pagar.",
        "As GPU mais antigas e móveis não tinham texturas de meio flutuante de todo, ou armazenavam-nas mas não as filtravam, ou cobravam tanto que o orçamento rebentava na mesma.",
        "É nessa lacuna que vive o resto desta família.",
        "Onde o meio flutuante está disponível, é simplesmente a resposta — luz, armazenada como luz, nada para descodificar.",
        "Onde não está — onde tudo o que o hardware te dá é uma textura comum de oito bits e um canal alfa — fazes passar a gama de contrabando.",
        "E é aí que entra o RGBM.",
    ],
]

ZH = [
    [
        "先从到目前为止每一张图像都生活在其中的普通纹理开始。",
        "每个通道八位：二百五十六个台阶，均匀地分布在零和一之间。",
        "对于一张完成的图像来说，这已经绰绰有余。",
        "但对于光本身来说，它在两端都失效了。",
        "在高端，光并不会在一处停下。",
        "在线性管线中，一只是你选择称为参考的那个亮度——一个太阳圆盘可以高出一千倍。",
        "整数纹理会把这一切都截断到同一个平坦的值。",
        "在低端，均匀的间距会耗尽：在阴影中，每一个台阶都占了实际光线的一大部分，平滑的渐变会碎成条带。",
        "更多的整数位只是把墙往后推：台阶仍然是均匀的，在巨大的值上被浪费，在微小的值上又不够用。",
        "光所需要的，是一个随它所测量的值一起增长的台阶：一种会浮动的精度。",
    ],
    [
        "所以拿出十六位，用不同的方式来花它们。",
        "一位保存符号，五位保存指数——一个缩放其余一切的二的幂——十位保存尾数，也就是这个值的数字。",
        "这就是半精度浮点数：你的着色器已经在三十二位上使用的浮点家族中的十六位成员。",
        "指数买来的是范围：从接近零一直到六万五千五百零四——大约三十档光。",
        "尾数定下的是代价：每一次翻倍内部有一千零二十四个台阶，大约三位十进制数字。",
        "但这些台阶并不均匀——而这正是适合光的取舍。",
        "数值翻倍，台阶也随之翻倍——相邻台阶之间的差距永远不会超过数值本身的大约千分之一。",
        "在阴影中有精细的台阶，在那里你的眼睛会数清每一个。",
        "在高光中有粗糙的台阶，在那里千分之一是看不见的。",
        "光是用比率来测量的——档位、翻倍——而这个数字的精度也以同样的方式工作。",
    ],
    [
        "在GPU上，它是一等纹理格式——RGBA16F，四个半精度通道——由硬件原生地采样、过滤和混合。",
        "渲染到它里面，亮度会远远堆积超过一，等待色调映射。",
        "它也是交换链那一集里的scRGB：浮点、线性、低于零也高于一。",
        "在磁盘上，半精度浮点数有一个围绕它设计而成的家：OpenEXR。",
        "Industrial Light and Magic为电影制作创建了这个格式，并在2003年将其作为开源发布。",
        "半精度是这个格式中的原生像素类型，旁边还有三十二位浮点，用于需要更多精度的通道，比如深度。",
        "而且一个文件并不限于四个通道：它携带工作所需的任意多个命名通道——深度、运动矢量、遮罩——压缩方式大多是无损的。",
        "为什么要围绕一个十六位浮点数来构建一个文件格式？",
        "因为电影需要同时拥有两端：扫描胶片和渲染光线的范围，以及在眼睛会寻找它们的地方有精细的台阶。",
        "它成为了电影和视觉效果的标准HDR文件格式——也是ACES保存其制作图像的地方：半精度浮点数，存在EXR文件中。",
        "不过，这种直觉比半精度浮点数更古老：多年前，Radiance格式就已经在三个颜色通道之间共享一个指数了。",
        "记住这个形状。",
        "它还会回来。",
    ],
    [
        "这一切都不是免费的。",
        "四个通道，每个通道两个字节，就是每个像素八个字节——是普通八位纹理的两倍，而且一帧4K画面在mipmap之前大约有六十六兆字节。",
        "更糟的是，纹理不只是被存储；它们还被不断地采样，所以带宽的账单每一帧都要到期。",
        "而且硬件并不总是愿意买单。",
        "较旧的和移动端的GPU要么完全缺乏半精度浮点纹理，要么会存储它们却不会过滤它们，要么代价高得让预算无论如何都会崩掉。",
        "这个缺口正是这个家族其余成员生活的地方。",
        "在提供半精度浮点数的地方，它就是答案——光，以光的形式存储，没有什么需要解码的。",
        "在不提供的地方——在硬件只给你一张普通八位纹理和一个阿尔法通道的地方——你就改为把范围偷运过去。",
        "而这正是RGBM登场的地方。",
    ],
]

PA = [
    [
        "ਉਸ ਸਾਧਾਰਨ ਟੈਕਸਚਰ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ ਜਿਸ ਵਿੱਚ ਹੁਣ ਤੱਕ ਹਰ ਤਸਵੀਰ ਰਹੀ ਹੈ।",
        "ਪ੍ਰਤੀ ਚੈਨਲ ਅੱਠ ਬਿੱਟ: ਦੋ ਸੌ ਛਪੰਜਾ ਕਦਮ, ਜ਼ੀਰੋ ਅਤੇ ਇੱਕ ਦੇ ਵਿਚਕਾਰ ਬਰਾਬਰ ਫੈਲੇ ਹੋਏ।",
        "ਇੱਕ ਮੁਕੰਮਲ ਤਸਵੀਰ ਲਈ, ਇਹ ਕਾਫ਼ੀ ਤੋਂ ਵੱਧ ਹੈ।",
        "ਖੁਦ ਰੋਸ਼ਨੀ ਲਈ, ਇਹ ਦੋਵਾਂ ਸਿਰਿਆਂ ਉੱਤੇ ਫੇਲ੍ਹ ਹੋ ਜਾਂਦਾ ਹੈ।",
        "ਉੱਪਰਲੇ ਸਿਰੇ ਉੱਤੇ, ਰੋਸ਼ਨੀ ਇੱਕ ਉੱਤੇ ਨਹੀਂ ਰੁਕਦੀ।",
        "ਇੱਕ ਲੀਨੀਅਰ ਪਾਈਪਲਾਈਨ ਵਿੱਚ, ਇੱਕ ਸਿਰਫ ਉਹ ਚਮਕ ਹੈ ਜਿਸਨੂੰ ਤੁਸੀਂ ਹਵਾਲਾ ਕਹਿਣਾ ਚੁਣਿਆ ਹੈ — ਇੱਕ ਸੂਰਜ ਦੀ ਡਿਸਕ ਹਜ਼ਾਰ ਗੁਣਾ ਉੱਚੀ ਬੈਠ ਸਕਦੀ ਹੈ।",
        "ਇੱਕ ਇੰਟੀਜਰ ਟੈਕਸਚਰ ਇਸ ਸਭ ਨੂੰ ਉਸੇ ਸਮਤਲ ਮੁੱਲ ਉੱਤੇ ਕੱਟ ਦਿੰਦਾ ਹੈ।",
        "ਹੇਠਲੇ ਸਿਰੇ ਉੱਤੇ, ਬਰਾਬਰ ਵਿੱਥ ਖਤਮ ਹੋ ਜਾਂਦੀ ਹੈ: ਪਰਛਾਵਿਆਂ ਵਿੱਚ ਹਰ ਕਦਮ ਉੱਥੇ ਅਸਲ ਵਿੱਚ ਮੌਜੂਦ ਰੋਸ਼ਨੀ ਦਾ ਇੱਕ ਵੱਡਾ ਹਿੱਸਾ ਹੈ, ਅਤੇ ਨਰਮ ਗਰੇਡੀਐਂਟ ਪੱਟੀਆਂ ਵਿੱਚ ਟੁੱਟ ਜਾਂਦੇ ਹਨ।",
        "ਹੋਰ ਇੰਟੀਜਰ ਬਿੱਟ ਸਿਰਫ ਕੰਧ ਨੂੰ ਹਿਲਾਉਂਦੇ ਹਨ: ਕਦਮ ਬਰਾਬਰ ਹੀ ਰਹਿੰਦੇ ਹਨ, ਵੱਡੇ ਮੁੱਲਾਂ ਉੱਤੇ ਬਰਬਾਦ ਅਤੇ ਛੋਟੇ ਮੁੱਲਾਂ ਉੱਤੇ ਭੁੱਖੇ।",
        "ਰੋਸ਼ਨੀ ਨੂੰ ਜਿਸ ਚੀਜ਼ ਦੀ ਲੋੜ ਹੈ ਉਹ ਇੱਕ ਅਜਿਹਾ ਕਦਮ ਹੈ ਜੋ ਉਸ ਮੁੱਲ ਦੇ ਨਾਲ ਵਧਦਾ ਹੈ ਜਿਸਨੂੰ ਇਹ ਮਾਪਦਾ ਹੈ: ਇੱਕ ਸ਼ੁੱਧਤਾ ਜੋ ਤੈਰਦੀ ਹੈ।",
    ],
    [
        "ਤਾਂ ਸੋਲਾਂ ਬਿੱਟ ਲਓ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਵੱਖਰੇ ਤਰੀਕੇ ਨਾਲ ਖਰਚ ਕਰੋ।",
        "ਇੱਕ ਬਿੱਟ ਚਿੰਨ੍ਹ ਨੂੰ ਰੱਖਦਾ ਹੈ, ਪੰਜ ਬਿੱਟ ਇੱਕ ਘਾਤ ਅੰਕ ਨੂੰ ਰੱਖਦੇ ਹਨ — ਦੋ ਦੀ ਇੱਕ ਘਾਤ ਜੋ ਬਾਕੀ ਸਭ ਕੁਝ ਨੂੰ ਸਕੇਲ ਕਰਦੀ ਹੈ — ਅਤੇ ਦਸ ਬਿੱਟ ਮੈਂਟਿਸਾ ਨੂੰ ਰੱਖਦੇ ਹਨ, ਮੁੱਲ ਦੇ ਅੰਕ।",
        "ਇਹ ਇੱਕ ਹਾਫ ਫਲੋਟ ਹੈ: ਫਲੋਟਿੰਗ-ਪੁਆਇੰਟ ਪਰਿਵਾਰ ਦਾ ਸੋਲਾਂ-ਬਿੱਟ ਮੈਂਬਰ ਜਿਸਨੂੰ ਤੁਹਾਡੇ ਸ਼ੇਡਰ ਪਹਿਲਾਂ ਹੀ ਬੱਤੀ ਬਿੱਟਾਂ ਉੱਤੇ ਵਰਤਦੇ ਹਨ।",
        "ਘਾਤ ਅੰਕ ਸੀਮਾ ਖਰੀਦਦਾ ਹੈ: ਲਗਭਗ ਜ਼ੀਰੋ ਤੋਂ ਲੈ ਕੇ ਪੈਂਹਠ ਹਜ਼ਾਰ ਪੰਜ ਸੌ ਚਾਰ ਤੱਕ — ਰੋਸ਼ਨੀ ਦੇ ਲਗਭਗ ਤੀਹ ਸਟਾਪ।",
        "ਮੈਂਟਿਸਾ ਕੀਮਤ ਤੈਅ ਕਰਦਾ ਹੈ: ਹਰ ਦੁੱਗਣੇ ਹੋਣ ਦੇ ਅੰਦਰ ਇੱਕ ਹਜ਼ਾਰ ਚੌਵੀ ਕਦਮ, ਲਗਭਗ ਤਿੰਨ ਦਸ਼ਮਲਵ ਅੰਕ।",
        "ਪਰ ਕਦਮ ਬਰਾਬਰ ਨਹੀਂ ਹਨ — ਅਤੇ ਇਹ ਰੋਸ਼ਨੀ ਲਈ ਸਹੀ ਸੌਦਾ ਹੈ।",
        "ਮੁੱਲ ਨੂੰ ਦੁੱਗਣਾ ਕਰੋ ਅਤੇ ਕਦਮ ਇਸ ਦੇ ਨਾਲ ਦੁੱਗਣਾ ਹੋ ਜਾਂਦਾ ਹੈ — ਗੁਆਂਢੀਆਂ ਵਿਚਕਾਰ ਪਾੜਾ ਕਦੇ ਵੀ ਖੁਦ ਮੁੱਲ ਦੇ ਲਗਭਗ ਇੱਕ ਪ੍ਰਤੀਸ਼ਤ ਦੇ ਦਸਵੇਂ ਹਿੱਸੇ ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੁੰਦਾ।",
        "ਪਰਛਾਵਿਆਂ ਵਿੱਚ ਬਰੀਕ ਕਦਮ, ਜਿੱਥੇ ਤੁਹਾਡੀ ਅੱਖ ਹਰ ਇੱਕ ਨੂੰ ਗਿਣਦੀ ਹੈ।",
        "ਹਾਈਲਾਈਟਾਂ ਵਿੱਚ ਮੋਟੇ ਕਦਮ, ਜਿੱਥੇ ਇੱਕ ਪ੍ਰਤੀਸ਼ਤ ਦਾ ਦਸਵਾਂ ਹਿੱਸਾ ਅਦਿੱਖ ਹੁੰਦਾ ਹੈ।",
        "ਰੋਸ਼ਨੀ ਨੂੰ ਅਨੁਪਾਤਾਂ ਵਿੱਚ ਮਾਪਿਆ ਜਾਂਦਾ ਹੈ — ਸਟਾਪ, ਦੁੱਗਣੇ ਹੋਣ — ਅਤੇ ਇਸ ਸੰਖਿਆ ਦੀ ਸ਼ੁੱਧਤਾ ਉਸੇ ਤਰੀਕੇ ਨਾਲ ਕੰਮ ਕਰਦੀ ਹੈ।",
    ],
    [
        "GPU ਉੱਤੇ, ਇਹ ਇੱਕ ਪਹਿਲੇ ਦਰਜੇ ਦਾ ਟੈਕਸਚਰ ਫਾਰਮੈਟ ਹੈ — RGBA16F, ਚਾਰ ਹਾਫ ਚੈਨਲ — ਜੋ ਹਾਰਡਵੇਅਰ ਵੱਲੋਂ ਮੂਲ ਰੂਪ ਵਿੱਚ ਸੈਂਪਲ, ਫਿਲਟਰ ਅਤੇ ਮਿਲਾਇਆ ਜਾਂਦਾ ਹੈ।",
        "ਇਸ ਵਿੱਚ ਰੈਂਡਰ ਕਰੋ, ਅਤੇ ਚਮਕ ਇੱਕ ਤੋਂ ਕਿਤੇ ਪਾਰ ਇਕੱਠੀ ਹੋ ਜਾਂਦੀ ਹੈ, ਟੋਨ ਮੈਪਿੰਗ ਦੀ ਉਡੀਕ ਕਰਦੀ ਹੋਈ।",
        "ਇਹ ਸਵੈਪਚੇਨ ਐਪੀਸੋਡ ਦਾ scRGB ਵੀ ਹੈ: ਫਲੋਟਿੰਗ ਪੁਆਇੰਟ, ਲੀਨੀਅਰ, ਜ਼ੀਰੋ ਤੋਂ ਹੇਠਾਂ ਅਤੇ ਇੱਕ ਤੋਂ ਉੱਪਰ।",
        "ਡਿਸਕ ਉੱਤੇ, ਹਾਫ ਫਲੋਟ ਦਾ ਇੱਕ ਘਰ ਹੈ ਜੋ ਇਸ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਡਿਜ਼ਾਈਨ ਕੀਤਾ ਗਿਆ ਸੀ: OpenEXR।",
        "Industrial Light and Magic ਨੇ ਫਾਰਮੈਟ ਨੂੰ ਫਿਲਮ ਨਿਰਮਾਣ ਲਈ ਬਣਾਇਆ, ਅਤੇ ਇਸਨੂੰ ਦੋ ਹਜ਼ਾਰ ਤਿੰਨ ਵਿੱਚ ਓਪਨ ਸੋਰਸ ਵਜੋਂ ਜਾਰੀ ਕੀਤਾ।",
        "ਹਾਫ ਫਲੋਟ ਫਾਰਮੈਟ ਵਿੱਚ ਇੱਕ ਮੂਲ ਪਿਕਸਲ ਕਿਸਮ ਹੈ, ਬੱਤੀ-ਬਿੱਟ ਫਲੋਟ ਦੇ ਨਾਲ ਉਨ੍ਹਾਂ ਚੈਨਲਾਂ ਲਈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਹੋਰ ਚਾਹੀਦਾ ਹੈ, ਜਿਵੇਂ ਡੂੰਘਾਈ।",
        "ਅਤੇ ਇੱਕ ਫਾਈਲ ਚਾਰ ਚੈਨਲਾਂ ਤੱਕ ਸੀਮਤ ਨਹੀਂ ਹੈ: ਇਹ ਓਨੇ ਨਾਮ ਵਾਲੇ ਚੈਨਲ ਚੁੱਕਦੀ ਹੈ ਜਿੰਨੇ ਕੰਮ ਨੂੰ ਚਾਹੀਦੇ ਹਨ — ਡੂੰਘਾਈ, ਮੋਸ਼ਨ ਵੈਕਟਰ, ਮੈਟਸ — ਜਿਸ ਵਿੱਚ ਕੰਪਰੈਸ਼ਨ ਜ਼ਿਆਦਾਤਰ ਨੁਕਸਾਨ ਰਹਿਤ ਹੁੰਦਾ ਹੈ।",
        "ਇੱਕ ਫਾਈਲ ਫਾਰਮੈਟ ਨੂੰ ਸੋਲਾਂ-ਬਿੱਟ ਫਲੋਟ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਕਿਉਂ ਬਣਾਇਆ ਜਾਵੇ?",
        "ਕਿਉਂਕਿ ਫਿਲਮ ਨੂੰ ਦੋਵੇਂ ਸਿਰੇ ਇੱਕੋ ਵੇਲੇ ਚਾਹੀਦੇ ਸਨ: ਸਕੈਨ ਕੀਤੀ ਫਿਲਮ ਅਤੇ ਰੈਂਡਰ ਕੀਤੀ ਰੋਸ਼ਨੀ ਦੀ ਸੀਮਾ, ਬਰੀਕ ਕਦਮਾਂ ਦੇ ਨਾਲ ਜਿੱਥੇ ਅੱਖ ਉਨ੍ਹਾਂ ਨੂੰ ਲੱਭਦੀ ਹੈ।",
        "ਇਹ ਫਿਲਮ ਅਤੇ ਵਿਜ਼ੂਅਲ ਇਫੈਕਟਸ ਦੀ ਸਟੈਂਡਰਡ HDR ਫਾਈਲ ਬਣ ਗਈ — ਅਤੇ ਇਹ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ACES ਆਪਣੀਆਂ ਨਿਰਮਾਣ ਤਸਵੀਰਾਂ ਰੱਖਦਾ ਹੈ: ਹਾਫ ਫਲੋਟ, EXR ਫਾਈਲਾਂ ਵਿੱਚ।",
        "ਹਾਲਾਂਕਿ ਇਹ ਸਹਿਜ ਬੁੱਧੀ ਹਾਫ ਫਲੋਟ ਤੋਂ ਪੁਰਾਣੀ ਹੈ: ਸਾਲਾਂ ਪਹਿਲਾਂ, Radiance ਫਾਰਮੈਟ ਪਹਿਲਾਂ ਹੀ ਤਿੰਨ ਰੰਗ ਚੈਨਲਾਂ ਵਿੱਚ ਇੱਕੋ ਘਾਤ ਅੰਕ ਸਾਂਝਾ ਕਰ ਰਿਹਾ ਸੀ।",
        "ਉਸ ਆਕਾਰ ਨੂੰ ਯਾਦ ਰੱਖੋ।",
        "ਇਹ ਵਾਪਸ ਆਉਂਦਾ ਹੈ।",
    ],
    [
        "ਇਸ ਵਿੱਚੋਂ ਕੁਝ ਵੀ ਮੁਫ਼ਤ ਨਹੀਂ ਹੈ।",
        "ਚਾਰ ਚੈਨਲ, ਹਰ ਇੱਕ ਦੋ ਬਾਈਟ, ਪ੍ਰਤੀ ਪਿਕਸਲ ਅੱਠ ਬਾਈਟ ਬਣਦੇ ਹਨ — ਸਾਧਾਰਨ ਅੱਠ-ਬਿੱਟ ਟੈਕਸਚਰ ਦਾ ਦੁੱਗਣਾ, ਅਤੇ ਇੱਕ 4K ਫਰੇਮ ਮਿਪਮੈਪਸ ਤੋਂ ਪਹਿਲਾਂ ਲਗਭਗ ਛਿਆਠ ਮੈਗਾਬਾਈਟ ਚੱਲਦਾ ਹੈ।",
        "ਹੋਰ ਬਦਤਰ, ਟੈਕਸਚਰ ਸਿਰਫ ਸਟੋਰ ਨਹੀਂ ਕੀਤੇ ਜਾਂਦੇ; ਉਹ ਸੈਂਪਲ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਲਗਾਤਾਰ, ਇਸ ਲਈ ਬੈਂਡਵਿਡਥ ਦਾ ਬਿੱਲ ਹਰ ਫਰੇਮ ਵਿੱਚ ਦੇਣਾ ਪੈਂਦਾ ਹੈ।",
        "ਅਤੇ ਹਾਰਡਵੇਅਰ ਹਮੇਸ਼ਾ ਭੁਗਤਾਨ ਕਰਨ ਲਈ ਤਿਆਰ ਨਹੀਂ ਰਿਹਾ।",
        "ਪੁਰਾਣੇ ਅਤੇ ਮੋਬਾਈਲ GPU ਕੋਲ ਜਾਂ ਤਾਂ ਹਾਫ-ਫਲੋਟ ਟੈਕਸਚਰ ਬਿਲਕੁਲ ਨਹੀਂ ਸਨ, ਜਾਂ ਉਹ ਉਨ੍ਹਾਂ ਨੂੰ ਸਟੋਰ ਕਰਦੇ ਸਨ ਪਰ ਫਿਲਟਰ ਨਹੀਂ ਕਰਦੇ ਸਨ, ਜਾਂ ਏਨੀ ਜ਼ਿਆਦਾ ਕੀਮਤ ਵਸੂਲਦੇ ਸਨ ਕਿ ਬਜਟ ਫਿਰ ਵੀ ਟੁੱਟ ਜਾਂਦਾ ਸੀ।",
        "ਉਹ ਪਾੜਾ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਇਸ ਪਰਿਵਾਰ ਦਾ ਬਾਕੀ ਹਿੱਸਾ ਰਹਿੰਦਾ ਹੈ।",
        "ਜਿੱਥੇ ਹਾਫ ਫਲੋਟ ਉਪਲਬਧ ਹੈ, ਇਹ ਬਸ ਜਵਾਬ ਹੀ ਹੈ — ਰੋਸ਼ਨੀ, ਰੋਸ਼ਨੀ ਵਜੋਂ ਸਟੋਰ ਕੀਤੀ ਹੋਈ, ਡੀਕੋਡ ਕਰਨ ਲਈ ਕੁਝ ਵੀ ਨਹੀਂ।",
        "ਜਿੱਥੇ ਇਹ ਨਹੀਂ ਹੈ — ਜਿੱਥੇ ਹਾਰਡਵੇਅਰ ਤੁਹਾਨੂੰ ਸਿਰਫ ਇੱਕ ਸਾਧਾਰਨ ਅੱਠ-ਬਿੱਟ ਟੈਕਸਚਰ ਅਤੇ ਇੱਕ ਅਲਫ਼ਾ ਚੈਨਲ ਦਿੰਦਾ ਹੈ — ਤੁਸੀਂ ਇਸ ਦੀ ਬਜਾਏ ਸੀਮਾ ਨੂੰ ਲੁਕ-ਛਿਪ ਕੇ ਪਾਰ ਕਰਦੇ ਹੋ।",
        "ਅਤੇ ਇਹ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ RGBM ਆਉਂਦਾ ਹੈ।",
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
        with open(os.path.join(SUBS, f"hdr-color-data.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "hdr-color-data.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Wall at One",
              2: "Anatomy of a Half Float",
              3: "Where Half Float Lives",
              4: "Eight Bytes a Pixel"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Episode 21 — What is HDR Color Data? ({NAMES[lang]})",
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
