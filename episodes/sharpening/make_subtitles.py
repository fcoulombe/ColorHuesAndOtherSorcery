"""Subtitles for the Sharpening episode — What is Sharpening?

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

Outputs: subtitles/sharpening.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/sharpening.en.studio.srt (English, pre-shifted by the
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
        "L'accentuation porte un nom à rebours, et ce nom est un fossile.",
        "La technique s'appelle le masque flou, de la chambre noire : un photographe copiait un négatif par contact en un positif flou — non net — puis prenait les deux en sandwich et tirait à travers l'empilement.",
        "Le positif flou annule l'information large et lente du négatif et laisse le détail fin debout, si bien que le tirage en sort plus croustillant.",
        "Aucun détail n'est créé.",
        "Ce qu'elle fait, c'est exagérer les différences déjà présentes, là où la luminosité change — les bords — jusqu'à ce que l'image paraisse plus nette à un œil qui juge la netteté exactement là.",
        "La version numérique garde la recette de la chambre noire et abandonne les plaques de verre : flouez une copie de l'image, comparez-la à l'original, et laissez la différence faire le travail.",
        "La comparaison est de l'arithmétique, et elle tient en une ligne.",
    ],
    [
        'Voici tout le calcul.',
        "Prenez l'original, et soustrayez son jumeau flou.",
        "Ce qui reste est une couche de détail : zéro partout où l'image est plate — et grande là où l'original détient une structure fine que le flou a retirée.",
        'Multipliez la différence par une force, et rajoutez-la.',
        'Accentué égale original, plus original moins flou, fois la quantité.',
        "À cheval sur un bord, la recette dépasse volontairement : le côté clair poussé plus clair, le côté sombre plus sombre, et le pas entre eux raidi — ce qui est précisément ce que l'œil lit comme de la netteté.",
        "Vu à travers la lentille de cette section, le masque flou reste un noyau : la recette s'effondre en une seule grille — l'identité, renforcée, moins une gaussienne.",
        "La grille d'accentuation en conserve de l'épisode des noyaux — cinq au centre, des moins un autour — est exactement cette recette, avec un flou en forme de croix et la force pliée dedans.",
        "Et le flou à l'intérieur est la gaussienne de l'épisode précédent, dont la largeur compte autant.",
        "C'est à cela que servent les cadrans.",
    ],
    [
        'Chaque outil de masque flou offre les mêmes trois cadrans, et chacun garde contre un échec différent.',
        "La quantité est la force du dépassement — à quel point les deux côtés d'un bord sont écartés l'un de l'autre.",
        "La quantité change la taille de l'effet, pas sa largeur.",
        "Le rayon est la largeur : il fixe l'échelle du flou, qui décide de la largeur des rebords clair et sombre à côté d'un bord.",
        'Un demi-pixel à deux pixels convient au détail fin.',
        'Poussez le rayon vers le haut et les rebords grossissent en halos — le contour lumineux qui trahit les photographies sur-accentuées.',
        'Le seuil est le gardien : la différence de luminosité minimale qui sera accentuée du tout.',
        'Réglez-le au-dessus de zéro et les variations douces — peau, ciel — sont laissées tranquilles, tandis que les vrais bords restent admissibles.',
        'Le seuil existe parce que la recette ne sait pas distinguer le détail du bruit, et sans porte elle accentue les deux, joyeusement.',
    ],
    [
        "Le dépassement est l'effet et l'artefact en un seul.",
        "Fort, il trace un rebord clair le long d'un côté de chaque bord et un rebord sombre le long de l'autre — des halos — et il amplifie le bruit, mouchetant cieux et ombres.",
        "Les défenses sont les cadrans, plus deux raffinements : n'accentuer que le canal de luminosité, pour que les bords ne poussent pas de franges colorées ; ou n'accentuer que là où un passage de détection de bords trouve de vrais bords — l'accentuation intelligente, le sujet entier du prochain épisode.",
        "Un contraste vaut la peine d'être tracé.",
        "Le masque flou accentue à l'aveugle : il ne suppose rien sur le flou.",
        "La déconvolution essaie d'inverser un flou connu — une fonction d'étalement du point mesurée — et peut véritablement récupérer du détail, à un prix bien plus élevé — l'approche qui a réparé les premières images défectueuses de Hubble.",
        "Et la recette s'étire : tournez le rayon vers le haut et baissez la quantité, et la même arithmétique devient du contraste local — une large séparation tonale au lieu du détail fin.",
        'Ensuite, les noyaux cessent de polir les bords et commencent à les signaler.',
    ],
]

ES = [
    [
        'El enfoque tiene un nombre al revés, y el nombre es un fósil.',
        'La técnica se llama máscara de enfoque, del cuarto oscuro: un fotógrafo copiaba por contacto un negativo en un positivo borroso —sin enfocar—, luego juntaba los dos y copiaba a través del sándwich.',
        'El positivo borroso cancela la información amplia y lenta del negativo y deja el detalle fino en pie, así que la copia sale más nítida.',
        'No se crea ningún detalle.',
        'Lo que hace es exagerar las diferencias que ya están ahí, donde cambia el brillo —los bordes— hasta que la imagen se lee como más nítida para un ojo que juzga la nitidez exactamente ahí.',
        'La versión digital mantiene la receta del cuarto oscuro y deja las placas de vidrio: desenfoca una copia de la imagen, compárala con el original y deja que la diferencia haga el trabajo.',
        'La comparación es aritmética, y cabe en una línea.',
    ],
    [
        'Aquí está todo el cálculo.',
        'Toma el original y réstale su gemelo borroso.',
        'Lo que queda es una capa de detalle: cero donde la imagen es plana — y grande donde el original guarda estructura fina que el desenfoque eliminó.',
        'Multiplica la diferencia por una fuerza y súmala de nuevo.',
        'Enfocado es igual a original, más original menos borroso, por cantidad.',
        'A caballo sobre un borde, la receta se pasa a propósito: el lado brillante empujado más brillante, el lado oscuro más oscuro, y el paso entre ellos más empinado, que es precisamente lo que el ojo lee como nitidez.',
        'Visto a través de la lente de esta sección, la máscara de enfoque sigue siendo un núcleo: la receta se colapsa en una sola cuadrícula — la identidad, reforzada, menos una gaussiana.',
        'La cuadrícula de enfoque enlatada del episodio de los núcleos —cinco en el centro, menos unos alrededor— es exactamente esta receta, con un desenfoque en forma de cruz y la fuerza plegada.',
        'Y el desenfoque dentro es la gaussiana del episodio anterior, cuyo ancho importa tanto.',
        'Para eso están los diales.',
    ],
    [
        'Toda herramienta de máscara de enfoque ofrece los mismos tres diales, y cada uno protege contra un fallo diferente.',
        'La cantidad es la fuerza del exceso: qué tan lejos se separan los dos lados de un borde.',
        'La cantidad cambia el tamaño del efecto, no su ancho.',
        'El radio es el ancho: fija la escala del desenfoque, que decide qué tan anchos se vuelven los bordes brillantes y oscuros junto a un borde.',
        'De medio píxel a dos píxeles va bien para el detalle fino.',
        'Sube el radio y los bordes se engordan hasta volverse halos: el contorno brillante que delata a las fotografías sobreenfocadas.',
        'El umbral es el guardián: la diferencia mínima de brillo que se enfocará en absoluto.',
        'Ponlo por encima de cero y las variaciones suaves —piel, cielo— quedan en paz, mientras que los bordes reales todavía califican.',
        'El umbral existe porque la receta no sabe distinguir el detalle del ruido, y sin una puerta los enfoca a ambos, felizmente.',
    ],
    [
        'El exceso es el efecto y el artefacto en uno.',
        'Fuerte, dibuja un borde claro por un lado de cada borde y un borde oscuro por el otro —halos— y amplifica el ruido, moteando cielos y sombras.',
        'Las defensas son los propios diales, más dos refinamientos: enfocar solo el canal de brillo, para que los bordes no hagan crecer franjas de color; o enfocar solo donde una pasada de detección de bordes encuentra bordes reales: el enfoque inteligente, y el tema entero del próximo episodio.',
        'Vale la pena trazar un contraste.',
        'La máscara de enfoque enfoca a ciegas: no supone nada sobre el desenfoque.',
        'La deconvolución intenta invertir un desenfoque conocido —una función de dispersión de punto medida— y puede recuperar detalle de verdad, a un precio mucho más alto: el enfoque que reparó las primeras imágenes defectuosas de Hubble.',
        'Y la receta se estira: gira el radio hacia arriba y baja la cantidad, y la misma aritmética se convierte en contraste local: separación tonal amplia en lugar de detalle fino.',
        'A continuación, los núcleos dejan de pulir bordes y empiezan a reportarlos.',
    ],
]

IT = [
    [
        "L'aumento della nitidezza ha un nome al contrario, e il nome è un fossile.",
        'La tecnica si chiama maschera di contrasto, dalla camera oscura: un fotografo copiava a contatto un negativo in un positivo sfocato — non nitido — poi metteva i due a sandwich e stampava attraverso la pila.',
        "Il positivo sfocato cancella l'informazione ampia e lenta del negativo e lascia in piedi il dettaglio fine, così la stampa esce più croccante.",
        'Non viene creato alcun dettaglio.',
        "Ciò che fa è esagerare le differenze che ci sono già, dove la luminosità cambia — i bordi — finché l'immagine non si legge come più nitida per un occhio che giudica la nitidezza esattamente lì.",
        "La versione digitale mantiene la ricetta della camera oscura e abbandona le lastre di vetro: sfoca una copia dell'immagine, confrontalo con l'originale e lascia che la differenza faccia il lavoro.",
        'Il confronto è aritmetica, e sta in una riga.',
    ],
    [
        "Ecco l'intero calcolo.",
        "Prendi l'originale e sottrai il suo gemello sfocato.",
        "Ciò che resta è uno strato di dettaglio: zero dove l'immagine è piatta — e grande dove l'originale custodisce struttura fine che la sfocatura ha rimosso.",
        'Moltiplica la differenza per una forza e sommala di nuovo.',
        'Nitido uguale originale, più originale meno sfocato, per quantità.',
        "A cavallo di un bordo, la ricetta esagera di proposito: il lato chiaro spinto più chiaro, il lato scuro più scuro, e il gradino tra loro più ripido — che è precisamente ciò che l'occhio legge come nitidezza.",
        "Vista attraverso la lente di questa sezione, la maschera di contrasto è ancora un kernel: la ricetta collassa in una sola griglia — l'identità, potenziata, meno una gaussiana.",
        "La griglia di nitidezza in scatola dell'episodio dei kernel — cinque al centro, meno uno intorno — è esattamente questa ricetta, con una sfocatura a forma di croce e la forza piegata dentro.",
        "E la sfocatura dentro è la gaussiana dell'episodio scorso, la cui larghezza conta altrettanto.",
        'È a questo che servono le manopole.',
    ],
    [
        'Ogni strumento di maschera di contrasto offre le stesse tre manopole, e ciascuna protegge da un fallimento diverso.',
        "La quantità è la forza dell'esagerazione — quanto i due lati di un bordo vengono spinti lontani l'uno dall'altro.",
        "La quantità cambia la dimensione dell'effetto, non la sua larghezza.",
        'Il raggio è la larghezza: imposta la scala della sfocatura, che decide quanto larghi diventano gli orli chiari e scuri accanto a un bordo.',
        'Da mezzo pixel a due pixel va bene per il dettaglio fine.',
        'Spingi il raggio in alto e gli orli si ingrossano in aloni — il contorno luminoso che tradisce le fotografie troppo accentuate.',
        'La soglia è il guardiano: la differenza minima di luminosità che verrà accentuata del tutto.',
        'Impostala sopra lo zero e le variazioni gentili — pelle, cielo — vengono lasciate in pace, mentre i bordi veri si qualificano ancora.',
        'La soglia esiste perché la ricetta non sa distinguere il dettaglio dal rumore, e senza un cancello accentua entrambi, allegramente.',
    ],
    [
        "L'esagerazione è l'effetto e l'artefatto in uno.",
        "Forte, disegna un orlo chiaro lungo un lato di ogni bordo e un orlo scuro lungo l'altro — aloni — e amplifica il rumore, macchiando cieli e ombre.",
        "Le difese sono le manopole, più due raffinatezze: accentua solo il canale di luminosità, così i bordi non fanno crescere frange colorate; oppure accentua solo dove un passaggio di rilevamento dei bordi trova bordi veri — la nitidezza intelligente, e l'intero argomento del prossimo episodio.",
        'Vale la pena tracciare un contrasto.',
        'La maschera di contrasto accentua alla cieca: non suppone nulla sulla sfocatura.',
        "La deconvoluzione cerca di invertire una sfocatura nota — una funzione di diffusione del punto misurata — e può recuperare dettaglio davvero, a un prezzo molto più alto — l'approccio che ha riparato le prime immagini difettose di Hubble.",
        'E la ricetta si allunga: gira il raggio in alto e abbassa la quantità, e la stessa aritmetica diventa contrasto locale — ampia separazione tonale invece di dettaglio fine.',
        'Poi, i kernel smettono di lucidare i bordi e cominciano a segnalarli.',
    ],
]

PT_BR = [
    [
        'A nitidez tem um nome ao contrário, e o nome é um fóssil.',
        'A técnica se chama máscara de nitidez, da câmara escura: um fotógrafo copiava por contato um negativo em um positivo borrado — sem nitidez —, depois juntava os dois e imprimia através da pilha.',
        'O positivo borrado cancela a informação ampla e lenta do negativo e deixa o detalhe fino de pé, então a cópia sai mais crocante.',
        'Nenhum detalhe é criado.',
        'O que ela faz é exagerar as diferenças que já estão lá, onde o brilho muda — as bordas — até que a imagem seja lida como mais nítida por um olho que julga a nitidez exatamente ali.',
        'A versão digital mantém a receita da câmara escura e dispensa as placas de vidro: borre uma cópia da imagem, compare-a com o original e deixe a diferença fazer o trabalho.',
        'A comparação é aritmética, e cabe em uma linha.',
    ],
    [
        'Aqui está todo o cálculo.',
        'Pegue o original e subtraia seu gêmeo borrado.',
        'O que resta é uma camada de detalhe: zero onde a imagem é plana — e grande onde o original guarda estrutura fina que o desfoque removeu.',
        'Multiplique a diferença por uma força e some-a de volta.',
        'Nítido é igual a original, mais original menos borrado, vezes quantidade.',
        'Montada sobre uma borda, a receita exagera de propósito: o lado claro empurrado mais claro, o lado escuro mais escuro, e o degrau entre eles mais íngreme — que é precisamente o que o olho lê como nitidez.',
        'Vista através da lente desta seção, a máscara de nitidez ainda é um kernel: a receita colapsa em uma única grade — a identidade, reforçada, menos uma gaussiana.',
        'A grade de nitidez enlatada do episódio dos kernels — cinco no centro, menos uns ao redor — é exatamente essa receita, com um desfoque em forma de cruz e a força dobrada.',
        'E o desfoque dentro é a gaussiana do episódio passado, cuja largura importa tanto.',
        'É para isso que servem os botões.',
    ],
    [
        'Toda ferramenta de máscara de nitidez oferece os mesmos três botões, e cada um guarda contra uma falha diferente.',
        'Quantidade é a força do exagero — o quanto os dois lados de uma borda são empurrados para longe um do outro.',
        'A quantidade muda o tamanho do efeito, não sua largura.',
        'O raio é a largura: ele define a escala do desfoque, que decide quão largas ficam as margens claras e escuras ao lado de uma borda.',
        'Meio pixel a dois pixels serve para o detalhe fino.',
        'Empurre o raio para cima e as margens engordam em halos — o contorno brilhante que entrega as fotografias com nitidez demais.',
        'O limiar é o porteiro: a diferença mínima de brilho que será acentuada.',
        'Defina-o acima de zero e as variações gentis — pele, céu — são deixadas em paz, enquanto as bordas reais ainda se qualificam.',
        'O limiar existe porque a receita não sabe distinguir detalhe de ruído, e sem um portão ela acentua os dois, alegremente.',
    ],
    [
        'O exagero é o efeito e o artefato em um só.',
        'Forte, ele desenha uma margem clara ao longo de um lado de cada borda e uma margem escura ao longo do outro — halos — e amplifica o ruído, salpicando céus e sombras.',
        'As defesas são os próprios botões, mais dois refinamentos: acentue apenas o canal de brilho, para que as bordas não façam crescer franjas coloridas; ou acentue apenas onde uma passada de detecção de bordas encontra bordas reais — a nitidez inteligente, e o assunto inteiro do próximo episódio.',
        'Vale a pena traçar um contraste.',
        'A máscara de nitidez acentua às cegas: ela não supõe nada sobre o desfoque.',
        'A deconvolução tenta inverter um desfoque conhecido — uma função de espalhamento de ponto medida — e pode recuperar detalhe de verdade, a um preço muito mais alto — a abordagem que reparou as primeiras imagens defeituosas do Hubble.',
        'E a receita se estica: gire o raio para cima e abaixe a quantidade, e a mesma aritmética vira contraste local — separação tonal ampla em vez de detalhe fino.',
        'A seguir, os kernels param de polir bordas e começam a relatá-las.',
    ],
]

PT_PT = [
    [
        'A nitidez tem um nome ao contrário, e o nome é um fóssil.',
        'A técnica chama-se máscara de nitidez, da câmara escura: um fotógrafo copiava por contacto um negativo para um positivo borrado — sem nitidez —, depois juntava os dois e imprimia através da pilha.',
        'O positivo borrado cancela a informação ampla e lenta do negativo e deixa o detalhe fino de pé, então a cópia sai mais crocante.',
        'Nenhum detalhe é criado.',
        'O que ela faz é exagerar as diferenças que já lá estão, onde o brilho muda — as bordas — até que a imagem seja lida como mais nítida por um olho que julga a nitidez exactamente ali.',
        'A versão digital mantém a receita da câmara escura e dispensa as placas de vidro: borre uma cópia da imagem, compare-a com o original e deixe a diferença fazer o trabalho.',
        'A comparação é aritmética, e cabe numa linha.',
    ],
    [
        'Aqui está todo o cálculo.',
        'Pegue no original e subtraia o seu gémeo borrado.',
        'O que resta é uma camada de detalhe: zero onde a imagem é plana — e grande onde o original guarda estrutura fina que o desfoque removeu.',
        'Multiplique a diferença por uma força e some-a de volta.',
        'Nítido é igual a original, mais original menos borrado, vezes quantidade.',
        'Montada sobre uma borda, a receita exagera de propósito: o lado claro empurrado mais claro, o lado escuro mais escuro, e o degrau entre eles mais íngreme — que é precisamente o que o olho lê como nitidez.',
        'Vista através da lente desta secção, a máscara de nitidez ainda é um kernel: a receita colapsa numa única grelha — a identidade, reforçada, menos uma gaussiana.',
        'A grelha de nitidez enlatada do episódio dos kernels — cinco no centro, menos uns ao redor — é exactamente essa receita, com um desfoque em forma de cruz e a força dobrada.',
        'E o desfoque dentro é a gaussiana do episódio passado, cuja largura importa tanto.',
        'É para isso que servem os controlos.',
    ],
    [
        'Toda a ferramenta de máscara de nitidez oferece os mesmos três controlos, e cada um guarda contra uma falha diferente.',
        'Quantidade é a força do exagero — o quanto os dois lados de uma borda são empurrados para longe um do outro.',
        'A quantidade muda o tamanho do efeito, não a sua largura.',
        'O raio é a largura: ele define a escala do desfoque, que decide quão largas ficam as margens claras e escuras ao lado de uma borda.',
        'Meio pixel a dois pixels serve para o detalhe fino.',
        'Empurre o raio para cima e as margens engordam em halos — o contorno brilhante que entrega as fotografias com nitidez a mais.',
        'O limiar é o porteiro: a diferença mínima de brilho que será acentuada.',
        'Defina-o acima de zero e as variações gentis — pele, céu — são deixadas em paz, enquanto as bordas reais ainda se qualificam.',
        'O limiar existe porque a receita não sabe distinguir detalhe de ruído, e sem um portão ela acentua os dois, alegremente.',
    ],
    [
        'O exagero é o efeito e o artefacto num só.',
        'Forte, ele desenha uma margem clara ao longo de um lado de cada borda e uma margem escura ao longo do outro — halos — e amplifica o ruído, salpicando céus e sombras.',
        'As defesas são os próprios controlos, mais dois refinamentos: acentue apenas o canal de brilho, para que as bordas não façam crescer franjas coloridas; ou acentue apenas onde uma passagem de detecção de bordas encontra bordas reais — a nitidez inteligente, e o assunto inteiro do próximo episódio.',
        'Vale a pena traçar um contraste.',
        'A máscara de nitidez acentua às cegas: ela não supõe nada sobre o desfoque.',
        'A deconvolução tenta inverter um desfoque conhecido — uma função de espalhamento de ponto medida — e pode recuperar detalhe de verdade, a um preço muito mais alto — a abordagem que reparou as primeiras imagens defeituosas do Hubble.',
        'E a receita estica-se: rode o raio para cima e baixe a quantidade, e a mesma aritmética torna-se contraste local — separação tonal ampla em vez de detalhe fino.',
        'A seguir, os kernels param de polir bordas e começam a relatá-las.',
    ],
]

ZH = [
    [
        '锐化有一个倒着来的名字，而这个名字是一块化石。',
        '这项技术叫做钝化蒙版，源自暗房：摄影师把一张负片接触拷贝成一张模糊的——不锐利的——正片，然后把两者夹在一起，透过这叠片子印相。',
        '模糊的正片抵消了负片宽广而缓慢的信息，让精细的细节站立出来，于是照片印出来更脆。',
        '没有细节被创造出来。',
        '它所做的，是夸大已经存在的差异，在亮度发生变化的地方——边缘——直到图像被一只恰好在那里判断锐度的眼睛读作更锐利。',
        '数字版本保留了暗房的配方，去掉了玻璃板：模糊图像的一份拷贝，把它与原图比较，让差异来完成工作。',
        '这种比较是算术，而且它能装进一行。',
    ],
    [
        '这就是全部的计算。',
        '取原图，减去它模糊的孪生兄弟。',
        '剩下的就是一个细节层：在图像平坦的地方为零——并且在原图保存了被模糊移除的精细结构的地方数值很大。',
        '把差异乘以一个强度，再把它加回去。',
        '锐化后等于原图，加上原图减去模糊图，再乘以数量。',
        '跨在一个边缘上时，这个配方故意过冲：亮的一侧被推得更亮，暗的一侧更暗，它们之间的台阶变陡——这正是眼睛读作锐度的东西。',
        '通过本节的镜头来看，钝化蒙版仍然是一个核：这个配方塌缩成一个单一的网格——被增强的单位核，减去一个高斯。',
        '核那一集里的罐头锐化网格——中心是五，周围是负一——正是这个配方，带有一个十字形模糊，强度被折了进去。',
        '而内部的模糊是上一集的高斯，它的宽度同样重要。',
        '这就是那些旋钮的用途。',
    ],
    [
        '每一个钝化蒙版工具都提供同样的三个旋钮，每一个都防范一种不同的失败。',
        '数量是过冲的强度——一个边缘的两侧被推开多远。',
        '数量改变效果的大小，而不是它的宽度。',
        '半径是宽度：它设定模糊的尺度，决定边缘旁边的亮边和暗边会变得多宽。',
        '半个像素到两个像素适合精细细节。',
        '把半径推高，边缘就会胖成光晕——那道发光轮廓会暴露过度锐化的照片。',
        '阈值是守门人：会被锐化的最小亮度差异。',
        '把它设在零以上，温和的变化——皮肤、天空——会被放过，而真实的边缘仍然符合资格。',
        '阈值的存在是因为这个配方分不清细节和噪声，没有一道门，它会高高兴兴地把两者都锐化。',
    ],
    [
        '过冲既是效果，也是伪影，二者合而为一。',
        '强烈时，它沿着每个边缘的一侧画出一道亮边，另一侧画出一道暗边——光晕——并且放大噪声，让天空和阴影布满斑点。',
        '防御就是这些旋钮，外加两个改进：只锐化亮度通道，这样边缘就不会长出彩色条纹；或者只在一次边缘检测找到真实边缘的地方锐化——智能锐化，也是下一集的整个主题。',
        '有一个对比值得画出来。',
        '钝化蒙版盲目地锐化：它对模糊什么都不假设。',
        '反卷积试图反演一个已知的模糊——一个测量的点扩散函数——并且能真正恢复细节，代价高得多——正是这种方法修复了哈勃早期的缺陷图像。',
        '而配方也会伸展：把半径调高，把数量调低，同样的算术就变成局部对比——宽广的色调分离，而不是精细的细节。',
        '接下来，核不再打磨边缘，而是开始报告它们。',
    ],
]

PA = [
    [
        'ਸ਼ਾਰਪਨਿੰਗ ਦਾ ਨਾਂ ਉਲਟਾ ਹੈ, ਅਤੇ ਇਹ ਨਾਂ ਇੱਕ ਜੀਵਾਸ਼ਮ ਹੈ।',
        'ਇਸ ਤਕਨੀਕ ਨੂੰ ਅਨਸ਼ਾਰਪ ਮਾਸਕਿੰਗ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਹਨੇਰੇ ਕਮਰੇ ਤੋਂ: ਇੱਕ ਫੋਟੋਗ੍ਰਾਫ਼ਰ ਨੇ ਇੱਕ ਨੈਗੇਟਿਵ ਨੂੰ ਸੰਪਰਕ-ਕਾਪੀ ਕਰਕੇ ਇੱਕ ਧੁੰਦਲਾ — ਅਨਸ਼ਾਰਪ — ਪਾਜ਼ਿਟਿਵ ਬਣਾਇਆ, ਫਿਰ ਦੋਵਾਂ ਨੂੰ ਸੈਂਡਵਿਚ ਕੀਤਾ ਅਤੇ ਸਟੈਕ ਵਿੱਚੋਂ ਛਾਪਿਆ।',
        'ਧੁੰਦਲਾ ਪਾਜ਼ਿਟਿਵ ਨੈਗੇਟਿਵ ਦੀ ਚੌੜੀ, ਹੌਲੀ ਜਾਣਕਾਰੀ ਨੂੰ ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ ਅਤੇ ਬਾਰੀਕ ਵੇਰਵੇ ਨੂੰ ਖੜ੍ਹਾ ਛੱਡ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਪ੍ਰਿੰਟ ਵੱਧ ਕਰਿਸਪ ਨਿਕਲਦਾ ਹੈ।',
        'ਕੋਈ ਵੇਰਵਾ ਬਣਾਇਆ ਨਹੀਂ ਜਾਂਦਾ।',
        "ਇਹ ਜੋ ਕਰਦੀ ਹੈ ਉਹ ਹੈ ਪਹਿਲਾਂ ਤੋਂ ਮੌਜੂਦ ਫ਼ਰਕਾਂ ਨੂੰ ਵਧਾ-ਚੜ੍ਹਾ ਕੇ ਦਿਖਾਉਣਾ, ਉਨ੍ਹਾਂ ਥਾਵਾਂ 'ਤੇ ਜਿੱਥੇ ਚਮਕ ਬਦਲਦੀ ਹੈ — ਕਿਨਾਰਿਆਂ 'ਤੇ — ਜਦੋਂ ਤੱਕ ਤਸਵੀਰ ਉਸ ਅੱਖ ਨੂੰ ਵੱਧ ਤਿੱਖੀ ਨਾ ਪੜ੍ਹੀ ਜਾਵੇ ਜੋ ਤਿੱਖਾਪਨ ਠੀਕ ਉੱਥੇ ਹੀ ਪਰਖਦੀ ਹੈ।",
        'ਡਿਜੀਟਲ ਸੰਸਕਰਣ ਹਨੇਰੇ ਕਮਰੇ ਦੀ ਵਿਧੀ ਰੱਖਦਾ ਹੈ ਅਤੇ ਕੱਚ ਦੀਆਂ ਪਲੇਟਾਂ ਛੱਡ ਦਿੰਦਾ ਹੈ: ਤਸਵੀਰ ਦੀ ਇੱਕ ਕਾਪੀ ਧੁੰਦਲੀ ਕਰੋ, ਇਸ ਦੀ ਤੁਲਨਾ ਮੂਲ ਨਾਲ ਕਰੋ, ਅਤੇ ਫ਼ਰਕ ਨੂੰ ਕੰਮ ਕਰਨ ਦਿਓ।',
        'ਤੁਲਨਾ ਹਿਸਾਬ ਹੈ, ਅਤੇ ਇਹ ਇੱਕ ਲਾਈਨ ਵਿੱਚ ਸਮਾ ਜਾਂਦੀ ਹੈ।',
    ],
    [
        'ਇਹ ਰਹੀ ਸਾਰੀ ਗਣਨਾ।',
        'ਮੂਲ ਲਓ, ਅਤੇ ਇਸ ਦੇ ਧੁੰਦਲੇ ਜੁੜਵਾਂ ਨੂੰ ਘਟਾਓ।',
        'ਜੋ ਬਚਦਾ ਹੈ ਉਹ ਇੱਕ ਵੇਰਵਾ ਪਰਤ ਹੈ: ਜਿੱਥੇ ਤਸਵੀਰ ਸਮਤਲ ਹੈ ਉੱਥੇ ਜ਼ੀਰੋ — ਅਤੇ ਉੱਥੇ ਵੱਡੀ ਜਿੱਥੇ ਮੂਲ ਵਿੱਚ ਬਾਰੀਕ ਬਣਤਰ ਹੈ ਜੋ ਧੁੰਦਲੇਪਣ ਨੇ ਹਟਾ ਦਿੱਤੀ ਸੀ।',
        'ਫ਼ਰਕ ਨੂੰ ਇੱਕ ਤਾਕਤ ਨਾਲ ਗੁਣਾ ਕਰੋ, ਅਤੇ ਇਸ ਨੂੰ ਵਾਪਸ ਜੋੜ ਦਿਓ।',
        'ਸ਼ਾਰਪ ਕੀਤਾ ਬਰਾਬਰ ਮੂਲ, ਪਲੱਸ ਮੂਲ ਮਾਈਨਸ ਧੁੰਦਲਾ, ਗੁਣਾ ਮਾਤਰਾ।',
        'ਇੱਕ ਕਿਨਾਰੇ ਦੇ ਦੋਵੇਂ ਪਾਸੇ ਫੈਲ ਕੇ, ਵਿਧੀ ਜਾਣ-ਬੁੱਝ ਕੇ ਓਵਰਸ਼ੂਟ ਕਰਦੀ ਹੈ: ਚਮਕਦਾਰ ਪਾਸਾ ਵੱਧ ਚਮਕਦਾਰ ਧੱਕਿਆ ਜਾਂਦਾ ਹੈ, ਹਨੇਰਾ ਪਾਸਾ ਵੱਧ ਹਨੇਰਾ, ਅਤੇ ਉਨ੍ਹਾਂ ਵਿਚਕਾਰਲਾ ਕਦਮ ਵੱਧ ਖੜ੍ਹਾ ਹੋ ਜਾਂਦਾ ਹੈ — ਜੋ ਠੀਕ ਉਹੀ ਹੈ ਜੋ ਅੱਖ ਤਿੱਖੇਪਣ ਵਜੋਂ ਪੜ੍ਹਦੀ ਹੈ।',
        'ਇਸ ਸੈਕਸ਼ਨ ਦੇ ਲੈਂਜ਼ ਰਾਹੀਂ ਵੇਖਿਆ ਜਾਵੇ ਤਾਂ ਅਨਸ਼ਾਰਪ ਮਾਸਕਿੰਗ ਅਜੇ ਵੀ ਇੱਕ ਕਰਨਲ ਹੈ: ਵਿਧੀ ਇੱਕੋ ਗਰਿੱਡ ਵਿੱਚ ਸਮੇਟ ਜਾਂਦੀ ਹੈ — ਆਈਡੈਂਟਿਟੀ, ਵਧਾਈ ਹੋਈ, ਮਾਈਨਸ ਇੱਕ ਗਾਉਸੀਅਨ।',
        'ਕਰਨਲ ਐਪੀਸੋਡ ਦੀ ਡੱਬਾਬੰਦ ਸ਼ਾਰਪਨ ਗਰਿੱਡ — ਕੇਂਦਰ ਵਿੱਚ ਪੰਜ, ਇਸ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਮਾਈਨਸ ਇੱਕ — ਠੀਕ ਇਹੀ ਵਿਧੀ ਹੈ, ਇੱਕ ਸਲੀਬ-ਆਕਾਰ ਦੇ ਧੁੰਦਲੇਪਣ ਅਤੇ ਤਾਕਤ ਨੂੰ ਅੰਦਰ ਸਮੇਟਿਆ ਹੋਇਆ।',
        'ਅਤੇ ਅੰਦਰਲਾ ਧੁੰਦਲਾਪਣ ਪਿਛਲੇ ਐਪੀਸੋਡ ਦਾ ਗਾਉਸੀਅਨ ਹੈ, ਜਿਸ ਦੀ ਚੌੜਾਈ ਓਨੀ ਹੀ ਮਹੱਤਵਪੂਰਨ ਹੈ।',
        'ਡਾਇਲ ਇਸੇ ਲਈ ਹਨ।',
    ],
    [
        'ਹਰ ਅਨਸ਼ਾਰਪ ਮਾਸਕ ਟੂਲ ਉਹੀ ਤਿੰਨ ਡਾਇਲ ਪੇਸ਼ ਕਰਦਾ ਹੈ, ਅਤੇ ਹਰ ਇੱਕ ਵੱਖਰੀ ਅਸਫਲਤਾ ਤੋਂ ਬਚਾਉਂਦਾ ਹੈ।',
        'ਮਾਤਰਾ ਓਵਰਸ਼ੂਟ ਦੀ ਤਾਕਤ ਹੈ — ਕਿਨਾਰੇ ਦੇ ਦੋ ਪਾਸੇ ਕਿੰਨੇ ਦੂਰ ਧੱਕੇ ਜਾਂਦੇ ਹਨ।',
        'ਮਾਤਰਾ ਪ੍ਰਭਾਵ ਦਾ ਆਕਾਰ ਬਦਲਦੀ ਹੈ, ਇਸ ਦੀ ਚੌੜਾਈ ਨਹੀਂ।',
        'ਰੇਡੀਅਸ ਚੌੜਾਈ ਹੈ: ਇਹ ਧੁੰਦਲੇਪਣ ਦਾ ਪੈਮਾਨਾ ਤੈਅ ਕਰਦਾ ਹੈ, ਜੋ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ ਕਿਨਾਰੇ ਦੇ ਨਾਲ ਚਮਕਦਾਰ ਅਤੇ ਹਨੇਰੇ ਕਿਨਾਰੇ ਕਿੰਨੇ ਚੌੜੇ ਬਣਦੇ ਹਨ।',
        'ਅੱਧੇ ਪਿਕਸਲ ਤੋਂ ਦੋ ਪਿਕਸਲ ਬਾਰੀਕ ਵੇਰਵੇ ਲਈ ਢੁਕਵੇਂ ਹਨ।',
        'ਰੇਡੀਅਸ ਨੂੰ ਉੱਪਰ ਧੱਕੋ ਅਤੇ ਕਿਨਾਰੇ ਹੈਲੋਜ਼ ਵਿੱਚ ਮੋਟੇ ਹੋ ਜਾਂਦੇ ਹਨ — ਉਹ ਚਮਕਦੀ ਰੂਪਰੇਖਾ ਜੋ ਵੱਧ-ਸ਼ਾਰਪ ਕੀਤੀਆਂ ਫੋਟੋਆਂ ਨੂੰ ਜ਼ਾਹਰ ਕਰ ਦਿੰਦੀ ਹੈ।',
        'ਥ੍ਰੈਸ਼ਹੋਲਡ ਦਰਬਾਨ ਹੈ: ਚਮਕ ਦਾ ਉਹ ਘੱਟੋ-ਘੱਟ ਫ਼ਰਕ ਜੋ ਬਿਲਕੁਲ ਸ਼ਾਰਪ ਕੀਤਾ ਜਾਵੇਗਾ।',
        'ਇਸ ਨੂੰ ਜ਼ੀਰੋ ਤੋਂ ਉੱਪਰ ਰੱਖੋ ਅਤੇ ਕੋਮਲ ਬਦਲਾਅ — ਚਮੜੀ, ਅਸਮਾਨ — ਇਕੱਲੇ ਛੱਡ ਦਿੱਤੇ ਜਾਂਦੇ ਹਨ, ਜਦੋਂ ਕਿ ਅਸਲੀ ਕਿਨਾਰੇ ਅਜੇ ਵੀ ਯੋਗ ਹੁੰਦੇ ਹਨ।',
        'ਥ੍ਰੈਸ਼ਹੋਲਡ ਇਸ ਲਈ ਹੈ ਕਿਉਂਕਿ ਵਿਧੀ ਵੇਰਵੇ ਅਤੇ ਸ਼ੋਰ ਵਿੱਚ ਫ਼ਰਕ ਨਹੀਂ ਦੱਸ ਸਕਦੀ, ਅਤੇ ਬਿਨਾਂ ਦਰਵਾਜ਼ੇ ਦੇ ਇਹ ਦੋਵਾਂ ਨੂੰ ਖੁਸ਼ੀ-ਖੁਸ਼ੀ ਸ਼ਾਰਪ ਕਰਦੀ ਹੈ।',
    ],
    [
        'ਓਵਰਸ਼ੂਟ ਇੱਕੋ ਵਿੱਚ ਪ੍ਰਭਾਵ ਅਤੇ ਆਰਟੀਫੈਕਟ ਹੈ।',
        "ਤੇਜ਼, ਇਹ ਹਰ ਕਿਨਾਰੇ ਦੇ ਇੱਕ ਪਾਸੇ ਹਲਕਾ ਕਿਨਾਰਾ ਅਤੇ ਦੂਜੇ ਪਾਸੇ ਹਨੇਰਾ ਕਿਨਾਰਾ ਖਿੱਚਦਾ ਹੈ — ਹੈਲੋਜ਼ — ਅਤੇ ਸ਼ੋਰ ਨੂੰ ਵਧਾਉਂਦਾ ਹੈ, ਅਸਮਾਨਾਂ ਅਤੇ ਪਰਛਾਵਿਆਂ 'ਤੇ ਧੱਬੇ ਪਾਉਂਦਾ ਹੈ।",
        "ਬਚਾਅ ਡਾਇਲ ਹਨ, ਪਲੱਸ ਦੋ ਸੁਧਾਰ: ਸਿਰਫ਼ ਚਮਕ ਚੈਨਲ ਨੂੰ ਸ਼ਾਰਪ ਕਰੋ, ਤਾਂ ਜੋ ਕਿਨਾਰਿਆਂ 'ਤੇ ਰੰਗੀਨ ਫਰਿੰਜ ਨਾ ਉੱਗਣ; ਜਾਂ ਸਿਰਫ਼ ਉੱਥੇ ਸ਼ਾਰਪ ਕਰੋ ਜਿੱਥੇ ਕਿਨਾਰਾ-ਖੋਜ ਪਾਸ ਅਸਲੀ ਕਿਨਾਰੇ ਲੱਭਦਾ ਹੈ — ਸਮਾਰਟ ਸ਼ਾਰਪਨਿੰਗ, ਅਤੇ ਅਗਲੇ ਐਪੀਸੋਡ ਦਾ ਸਾਰਾ ਵਿਸ਼ਾ।",
        'ਇੱਕ ਤੁਲਨਾ ਖਿੱਚਣ ਦੇ ਯੋਗ ਹੈ।',
        'ਅਨਸ਼ਾਰਪ ਮਾਸਕਿੰਗ ਅੰਨ੍ਹੇਵਾਹ ਸ਼ਾਰਪ ਕਰਦੀ ਹੈ: ਇਹ ਧੁੰਦਲੇਪਣ ਬਾਰੇ ਕੁਝ ਨਹੀਂ ਮੰਨਦੀ।',
        "ਡੀਕਨਵੋਲਿਊਸ਼ਨ ਇੱਕ ਜਾਣੇ-ਪਛਾਣੇ ਧੁੰਦਲੇਪਣ ਨੂੰ ਉਲਟਾਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰਦੀ ਹੈ — ਇੱਕ ਮਾਪੀ ਪੁਆਇੰਟ ਸਪ੍ਰੈਡ ਫੰਕਸ਼ਨ — ਅਤੇ ਸੱਚਮੁੱਚ ਵੇਰਵਾ ਵਾਪਸ ਲਿਆ ਸਕਦੀ ਹੈ, ਬਹੁਤ ਵੱਧ ਕੀਮਤ 'ਤੇ — ਉਹੀ ਪਹੁੰਚ ਜਿਸ ਨੇ ਹਬਲ ਦੀਆਂ ਨੁਕਸਦਾਰ ਸ਼ੁਰੂਆਤੀ ਤਸਵੀਰਾਂ ਦੀ ਮੁਰੰਮਤ ਕੀਤੀ।",
        'ਅਤੇ ਵਿਧੀ ਖਿੱਚੀ ਜਾਂਦੀ ਹੈ: ਰੇਡੀਅਸ ਨੂੰ ਉੱਪਰ ਕਰੋ ਅਤੇ ਮਾਤਰਾ ਨੂੰ ਨੀਵਾਂ ਕਰੋ, ਅਤੇ ਉਹੀ ਹਿਸਾਬ ਸਥਾਨਕ ਕੰਟ੍ਰਾਸਟ ਬਣ ਜਾਂਦਾ ਹੈ — ਬਾਰੀਕ ਵੇਰਵੇ ਦੀ ਬਜਾਏ ਚੌੜਾ ਟੋਨਲ ਵੱਖਰਾਪਣ।',
        'ਅੱਗੇ, ਕਰਨਲ ਕਿਨਾਰਿਆਂ ਨੂੰ ਪਾਲਿਸ਼ ਕਰਨਾ ਬੰਦ ਕਰ ਦਿੰਦੇ ਹਨ ਅਤੇ ਉਨ੍ਹਾਂ ਦੀ ਰਿਪੋਰਟ ਕਰਨਾ ਸ਼ੁਰੂ ਕਰ ਦਿੰਦੇ ਹਨ।',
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
        with open(os.path.join(SUBS, f"sharpening.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "sharpening.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Unsharp Idea",
              2: "The Recipe",
              3: "Three Dials",
              4: "The Cost, and the Same Tool at Another Scale"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Sharpening? ({NAMES[lang]})",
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
