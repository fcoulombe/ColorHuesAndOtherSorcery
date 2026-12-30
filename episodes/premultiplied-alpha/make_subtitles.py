"""Subtitles for the episode — What is Premultiplied Alpha?

Created Dec 21, 2026, with the episode (Ep61 of the
108-episode order). Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian,
Brazilian Portuguese, European Portuguese, Chinese and
Punjabi (one label per language, Portuguese split as the
sole exception — the series pattern). Translations are
machine drafts (see the script.<lang>.md headers).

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

Outputs: subtitles/premultiplied-alpha.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella
shifts them by the intro-card duration when embedding)
plus subtitles/premultiplied-alpha.en.studio.srt (English, pre-shifted
by the card, for YouTube Studio upload), and the translated
script files script.<lang>.md.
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
        'Chaque opération over dépense une multiplication.',
        "Avant qu'un pixel de devant puisse se fondre, sa couleur est pondérée par son alpha — un vert à moitié couvert contribue la moitié de son vert.",
        "L'article de Porter et Duff a demandé pourquoi cette multiplication devrait se répéter à chaque étape de chaque composition, alors qu'elle pouvait être faite une fois, à l'avance.",
        "C'est cela, l'alpha prémultiplié.",
        "En alpha direct, les canaux de couleur contiennent la couleur de la surface à pleine force, l'alpha gardé séparé.",
        'Prenez un pixel qui est vert à soixante-dix pour cent avec une couverture de cinquante pour cent.',
        "L'alpha direct stocke vert zéro virgule sept, alpha zéro virgule cinq.",
        'Le prémultiplié stocke le produit : vert zéro virgule trois cinq, alpha zéro virgule cinq — la couleur déjà multipliée par sa couverture.',
        "C'est la quantité de lumière que ce pixel contribue réellement — son émission — et l'alpha est ce qu'il bloque : son occlusion.",
        "La formule de over s'effondre : front over back devient la couleur stockée du devant, plus la couleur stockée du derrière fois un moins l'alpha du devant.",
        "La prémultiplication n'est pas une optimisation posée par-dessus l'algèbre ; c'est la forme dans laquelle l'algèbre a été écrite.",
    ],
    [
        "Le gain apparaît dès qu'une image est redimensionnée, floutée ou filtrée.",
        'Le filtrage fait la moyenne des pixels voisins — et les voisins incluent les transparents.',
        "En alpha direct, un pixel entièrement transparent porte encore une couleur à pleine force — le rouge autour du bord d'un sprite.",
        'Cette couleur est censée être invisible, mais la moyenne ne le sait pas.',
        "Réduisez l'image et les couleurs invisibles saignent dans les visibles : le sprite se fait pousser un halo.",
        'Les pixels semi-transparents sont mal pondérés aussi : leur couleur compte comme si elle était entièrement là, au-dessus de sa couverture.',
        "L'alpha prémultiplié rend la moyenne honnête.",
        "La couleur stockée d'un pixel transparent est déjà zéro — réduite à rien par son alpha — alors il ne contribue à rien dans aucune moyenne.",
        "L'épisode huit a imputé les franges à la fusion dans l'espace gamma ; les franges poussent aussi partout où des images en alpha direct se font filtrer.",
        'Même symptôme, cause différente — le dernier épisode de cette section les sépare.',
    ],
    [
        "Le stockage prémultiplié peut dire quelque chose que l'alpha direct ne peut pas dire du tout.",
        'Considérez un pixel contenant une vraie couleur avec un alpha de zéro.',
        'En alpha direct, ce pixel est une contradiction — entièrement transparent, et pourtant coloré — et les outils rejettent sa couleur.',
        'En termes prémultipliés, il est précis : quelque chose qui émet de la lumière mais ne bloque rien.',
        'Une flamme de bougie.',
        "Un reflet d'objectif.",
        'Une lueur.',
        "OpenEXR est construit exactement sur cette lecture : chaque canal de couleur est stocké prémultiplié par l'alpha, et un pixel avec de la couleur mais un alpha de zéro y est légal.",
        "Dans les tampons en virgule flottante, il cesse d'être une préférence.",
        "Les pixels en demi-flottant peuvent contenir des valeurs dans les milliers, et un alpha de zéro sur des valeurs pareilles est une fuite chargée : filtrez l'image, et les milliers invisibles se moyennent dans leurs voisins visibles.",
        'En virgule flottante, le prémultiplié est presque obligatoire.',
    ],
    [
        "La prémultiplication n'est pas gratuite.",
        "Presser la couleur à travers un petit alpha coûte de la précision : la couleur stockée est un petit nombre, et si l'image est plus tard éclaircie ou son alpha retiré, la grossièreté se montre.",
        "Récupérer la couleur directe signifie diviser par l'alpha — à alpha zéro la division échoue, et la couleur d'origine est partie.",
        "Rien de tout cela n'a d'importance tant que les données restent en virgule flottante.",
        "Dans les fichiers huit bits, les formats se divisent : PNG stocke l'alpha direct, OpenEXR stocke le prémultiplié, et aucun des deux fichiers n'annonce lequel.",
        'Confonds les deux et la même image se compose deux fois multipliée et trop sombre, ou jamais multipliée et délavée.',
        "Et le pixel prémultiplié le plus étrange — de la couleur sans aucune occlusion — s'avère être une porte.",
        "C'est exactement ainsi que les effets additifs, les lueurs et les flammes, sont stockés dans la même image que la fusion ordinaire.",
        "C'est l'épisode suivant.",
    ]
]

ES = [
    [
        'Toda operación over gasta una multiplicación.',
        'Antes de que un píxel frontal pueda mezclarse, su color se pondera por su alfa: un verde cubierto a la mitad aporta la mitad de su verde.',
        'El artículo de Porter y Duff preguntó por qué esa multiplicación debía repetirse en cada paso de cada composición, cuando podía hacerse una vez, por adelantado.',
        'Eso es el alfa premultiplicado.',
        'En alfa directo, los canales de color guardan el color de la superficie a plena intensidad, con el alfa mantenido aparte.',
        'Toma un píxel que es setenta por ciento verde con un cincuenta por ciento de cobertura.',
        'El alfa directo almacena verde punto siete, alfa punto cinco.',
        'El premultiplicado almacena el producto: verde punto tres cinco, alfa punto cinco: el color ya escalado por su cobertura.',
        'Es la cantidad de luz que este píxel realmente aporta —su emisión— y el alfa es lo que bloquea: su oclusión.',
        'La fórmula de over se colapsa: front over back se convierte en el color almacenado del frontal, más el color almacenado del trasero por uno menos el alfa del frontal.',
        'La premultiplicación no es una optimización colocada encima del álgebra; es la forma en la que el álgebra fue escrita.',
    ],
    [
        'La ganancia aparece en el momento en que una imagen se redimensiona, se desenfoca o se filtra.',
        'Filtrar promedia los píxeles vecinos, y los vecinos incluyen los transparentes.',
        'En alfa directo, un píxel totalmente transparente aún lleva un color a plena intensidad: el rojo alrededor del borde de un sprite.',
        'Se supone que ese color es invisible, pero el promedio no lo sabe.',
        'Encoge la imagen y los colores invisibles sangran hacia los visibles: al sprite le crece un halo.',
        'Los píxeles semitransparentes también se ponderan mal: su color cuenta como si estuviera por completo, por encima de su cobertura.',
        'El alfa premultiplicado hace el promedio honesto.',
        'El color almacenado de un píxel transparente ya es cero —escalado hasta desaparecer por su alfa— así que no aporta nada a ningún promedio.',
        'El episodio ocho culpó a las franjas de mezclar en el espacio gamma; las franjas también crecen dondequiera que se filtren imágenes con alfa directo.',
        'Mismo síntoma, causa diferente: el último episodio de esta sección los separa.',
    ],
    [
        'El almacenamiento premultiplicado puede decir algo que el alfa directo no puede decir en absoluto.',
        'Considera un píxel que guarda color real con un alfa de cero.',
        'En alfa directo ese píxel es una contradicción —totalmente transparente y, sin embargo, coloreado— y las herramientas descartan su color.',
        'En términos premultiplicados es preciso: algo que emite luz pero no bloquea nada.',
        'La llama de una vela.',
        'Un destello de lente.',
        'Un resplandor.',
        'OpenEXR está construido exactamente sobre esta lectura: cada canal de color se almacena premultiplicado por el alfa, y un píxel con color pero alfa cero es legal ahí.',
        'En los búferes flotantes, deja de ser una preferencia.',
        'Los píxeles de media precisión flotante pueden guardar valores en los miles, y un alfa de cero sobre valores así es una fuga cargada: filtra la imagen y los miles invisibles se promedian en sus vecinos visibles.',
        'En flotante, el premultiplicado es casi obligatorio.',
    ],
    [
        'La premultiplicación no es gratuita.',
        'Exprimir el color a través de un alfa pequeño cuesta precisión: el color almacenado es un número pequeño, y si la imagen se aclara después o se le quita el alfa, la tosquedad se nota.',
        'Recuperar el color directo significa dividir por el alfa — con alfa cero la división falla, y el color original se ha ido.',
        'Nada de esto importa mientras los datos se queden en flotante.',
        'En archivos de ocho bits los formatos se dividen: PNG almacena directo, OpenEXR almacena premultiplicado, y ninguno de los dos archivos anuncia cuál.',
        'Confunde los dos y la misma imagen se compone dos veces multiplicada y demasiado oscura, o nunca multiplicada y deslavada.',
        'Y el píxel premultiplicado más extraño —color sin oclusión alguna— resulta ser una puerta.',
        'Es exactamente como los efectos aditivos, los resplandores y las llamas se almacenan dentro de la misma imagen que la mezcla ordinaria.',
        'Ese es el siguiente episodio.',
    ]
]

IT = [
    [
        'Ogni operazione over spende una moltiplicazione.',
        'Prima che un pixel frontale possa fondersi, il suo colore viene pesato per il suo alfa — un verde coperto a metà contribuisce con metà del suo verde.',
        "L'articolo di Porter e Duff chiese perché quella moltiplicazione dovesse ripetersi a ogni passo di ogni composizione, quando poteva essere fatta una volta, in anticipo.",
        "Questo è l'alfa premoltiplicato.",
        "Nell'alfa diretto, i canali di colore contengono il colore della superficie a piena forza, con l'alfa tenuto separato.",
        'Prendete un pixel che è verde al settanta per cento con una copertura del cinquanta per cento.',
        "L'alfa diretto memorizza verde zero virgola sette, alfa zero virgola cinque.",
        'Il premoltiplicato memorizza il prodotto: verde zero virgola tre cinque, alfa zero virgola cinque — il colore già scalato per la sua copertura.',
        "È la quantità di luce che questo pixel contribuisce davvero — la sua emissione — e l'alfa è ciò che esso blocca: la sua occlusione.",
        "La formula di over collassa: front over back diventa il colore memorizzato del frontale, più il colore memorizzato del posteriore per uno meno l'alfa del frontale.",
        "La premoltiplicazione non è un'ottimizzazione posata sopra l'algebra; è la forma in cui l'algebra è stata scritta.",
    ],
    [
        "Il guadagno appare nel momento in cui un'immagine viene ridimensionata, sfocata o filtrata.",
        'Il filtraggio fa la media dei pixel vicini — e i vicini includono quelli trasparenti.',
        "Nell'alfa diretto, un pixel completamente trasparente porta ancora un colore a piena forza — il rosso intorno al bordo di uno sprite.",
        'Quel colore dovrebbe essere invisibile, ma la media non lo sa.',
        "Restringete l'immagine e i colori invisibili sanguinano in quelli visibili: allo sprite cresce un alone.",
        'Anche i pixel semitrasparenti sono pesati male: il loro colore conta come se fosse interamente presente, al di sopra della sua copertura.',
        "L'alfa premoltiplicato rende la media onesta.",
        'Il colore memorizzato di un pixel trasparente è già zero — scalato via dal suo alfa — così non contribuisce a nulla in nessuna media.',
        "L'episodio otto ha dato la colpa delle frange alla fusione nello spazio gamma; le frange crescono anche ovunque le immagini in alfa diretto vengano filtrate.",
        "Stesso sintomo, causa diversa — l'ultimo episodio di questa sezione li separa.",
    ],
    [
        "La memorizzazione premoltiplicata può dire qualcosa che l'alfa diretto non può dire affatto.",
        'Considerate un pixel che contiene colore vero con un alfa di zero.',
        "Nell'alfa diretto quel pixel è una contraddizione — completamente trasparente, eppure colorato — e gli strumenti scartano il suo colore.",
        'In termini premoltiplicati è preciso: qualcosa che emette luce ma non blocca nulla.',
        'Una fiamma di candela.',
        'Un riflesso di lente.',
        'Un bagliore.',
        "OpenEXR è costruito esattamente su questa lettura: ogni canale di colore è memorizzato premoltiplicato per l'alfa, e un pixel con colore ma alfa zero è legale lì.",
        'Nei buffer in virgola mobile, smette di essere una preferenza.',
        "I pixel in mezza precisione possono contenere valori nelle migliaia, e un alfa di zero su valori simili è una perdita carica: filtrate l'immagine, e le migliaia invisibili si mediano nei loro vicini visibili.",
        'In virgola mobile, il premoltiplicato è quasi obbligatorio.',
    ],
    [
        'La premoltiplicazione non è gratuita.',
        "Spremere il colore attraverso un alfa piccolo costa precisione: il colore memorizzato è un numero piccolo, e se l'immagine viene poi schiarita o il suo alfa rimosso, la grossolanità si mostra.",
        "Riottenere il colore diretto significa dividere per l'alfa — ad alfa zero la divisione fallisce, e il colore originale è andato.",
        'Niente di tutto questo conta finché i dati restano in virgola mobile.',
        "Nei file a otto bit i formati si dividono: PNG memorizza l'alfa diretto, OpenEXR memorizza il premoltiplicato, e nessuno dei due file annuncia quale.",
        'Confondete i due e la stessa immagine si compone due volte moltiplicata e troppo scura, o mai moltiplicata e slavata.',
        'E il pixel premoltiplicato più strano — colore senza alcuna occlusione — si rivela una porta.',
        'È esattamente il modo in cui gli effetti additivi, i bagliori e le fiamme, sono memorizzati dentro la stessa immagine della fusione ordinaria.',
        "Questo è l'episodio successivo.",
    ]
]

PT_BR = [
    [
        'Toda operação over gasta uma multiplicação.',
        'Antes que um pixel da frente possa se misturar, sua cor é ponderada pelo seu alfa — um verde coberto pela metade contribui com metade do seu verde.',
        'O artigo de Porter e Duff perguntou por que essa multiplicação deveria se repetir em cada passo de cada composição, quando ela podia ser feita uma vez, antecipadamente.',
        'Isso é o alfa pré-multiplicado.',
        'No alfa direto, os canais de cor guardam a cor da superfície com força total, o alfa mantido separado.',
        'Pegue um pixel que é setenta por cento verde com cinquenta por cento de cobertura.',
        'O alfa direto armazena verde ponto sete, alfa ponto cinco.',
        'O pré-multiplicado armazena o produto: verde ponto três cinco, alfa ponto cinco — a cor já escalada pela sua cobertura.',
        'É a quantidade de luz que este pixel realmente contribui — sua emissão — e o alfa é o que ele bloqueia: sua oclusão.',
        'A fórmula do over desmorona: front over back se torna a cor armazenada da frente, mais a cor armazenada do fundo vezes um menos o alfa da frente.',
        'A pré-multiplicação não é uma otimização colocada por cima da álgebra; é a forma em que a álgebra foi escrita.',
    ],
    [
        'O ganho aparece no momento em que uma imagem é redimensionada, desfocada ou filtrada.',
        'A filtragem tira a média dos pixels vizinhos — e os vizinhos incluem os transparentes.',
        'No alfa direto, um pixel totalmente transparente ainda carrega uma cor com força total — o vermelho ao redor da borda de um sprite.',
        'Essa cor deveria ser invisível, mas a média não sabe disso.',
        'Encolha a imagem e as cores invisíveis sangram para dentro das visíveis: o sprite ganha um halo.',
        'Pixels semitransparentes também são ponderados errado: a cor deles conta como se estivesse totalmente ali, acima da sua cobertura.',
        'O alfa pré-multiplicado torna a média honesta.',
        'A cor armazenada de um pixel transparente já é zero — escalada para longe pelo seu alfa — então ele não contribui com nada para qualquer média.',
        'O episódio oito culpou as franjas pela mistura no espaço gama; franjas também crescem onde quer que imagens com alfa direto sejam filtradas.',
        'Mesmo sintoma, causa diferente — o último episódio desta seção os separa.',
    ],
    [
        'O armazenamento pré-multiplicado pode dizer algo que o alfa direto não pode dizer de jeito nenhum.',
        'Considere um pixel guardando cor de verdade com um alfa de zero.',
        'No alfa direto, esse pixel é uma contradição — totalmente transparente, mas colorido — e as ferramentas descartam sua cor.',
        'Em termos pré-multiplicados, ele é preciso: algo que emite luz, mas não bloqueia nada.',
        'A chama de uma vela.',
        'Um reflexo de lente.',
        'Um brilho.',
        'O OpenEXR é construído exatamente sobre essa leitura: cada canal de cor é armazenado pré-multiplicado pelo alfa, e um pixel com cor, mas alfa zero, é legal ali.',
        'Nos buffers de ponto flutuante, ele deixa de ser uma preferência.',
        'Pixels de meia precisão podem guardar valores na casa dos milhares, e um alfa de zero sobre valores assim é um vazamento carregado: filtre a imagem e os milhares invisíveis entram na média dos seus vizinhos visíveis.',
        'Em ponto flutuante, o pré-multiplicado é quase obrigatório.',
    ],
    [
        'A pré-multiplicação não é gratuita.',
        'Espremer cor através de um alfa pequeno custa precisão: a cor armazenada é um número pequeno, e se a imagem for clareada depois ou seu alfa removido, a grosseria aparece.',
        'Recuperar a cor direta significa dividir pelo alfa — com alfa zero a divisão falha, e a cor original se foi.',
        'Nada disso importa enquanto os dados ficam em ponto flutuante.',
        'Em arquivos de oito bits, os formatos se dividem: o PNG armazena direto, o OpenEXR armazena pré-multiplicado, e nenhum dos dois arquivos anuncia qual.',
        'Confunda os dois e a mesma imagem se compõe duas vezes multiplicada e escura demais, ou nunca multiplicada e lavada.',
        'E o pixel pré-multiplicado mais estranho — cor sem oclusão nenhuma — acaba sendo uma porta.',
        'É exatamente assim que efeitos aditivos, brilhos e chamas são armazenados dentro da mesma imagem da mistura comum.',
        'Esse é o próximo episódio.',
    ]
]

PT_PT = [
    [
        'Cada operação over gasta uma multiplicação.',
        'Antes de um pixel da frente poder misturar-se, a sua cor é ponderada pelo seu alfa — um verde coberto a metade contribui com metade do seu verde.',
        'O artigo de Porter e Duff perguntou por que razão essa multiplicação havia de repetir-se em cada passo de cada composição, quando podia ser feita uma vez, antecipadamente.',
        'Isso é o alfa pré-multiplicado.',
        'No alfa direto, os canais de cor guardam a cor da superfície com força total, o alfa mantido separado.',
        'Pegue num pixel que é setenta por cento verde com cinquenta por cento de cobertura.',
        'O alfa direto armazena verde ponto sete, alfa ponto cinco.',
        'O pré-multiplicado armazena o produto: verde ponto três cinco, alfa ponto cinco — a cor já escalada pela sua cobertura.',
        'É a quantidade de luz que este pixel realmente contribui — a sua emissão — e o alfa é aquilo que ele bloqueia: a sua oclusão.',
        'A fórmula do over colapsa: front over back torna-se a cor armazenada da frente, mais a cor armazenada do fundo vezes um menos o alfa da frente.',
        'A pré-multiplicação não é uma otimização colocada por cima da álgebra; é a forma em que a álgebra foi escrita.',
    ],
    [
        'O ganho aparece no momento em que uma imagem é redimensionada, desfocada ou filtrada.',
        'A filtragem faz a média dos pixels vizinhos — e os vizinhos incluem os transparentes.',
        'No alfa direto, um pixel totalmente transparente ainda carrega uma cor com força total — o vermelho em redor da borda de um sprite.',
        'Essa cor devia ser invisível, mas a média não sabe disso.',
        'Encolha a imagem e as cores invisíveis sangram para dentro das visíveis: o sprite ganha um halo.',
        'Pixels semitransparentes também são mal ponderados: a cor deles conta como se estivesse totalmente ali, acima da sua cobertura.',
        'O alfa pré-multiplicado torna a média honesta.',
        'A cor armazenada de um pixel transparente já é zero — escalada para longe pelo seu alfa — por isso ele não contribui com nada para qualquer média.',
        'O episódio oito culpou as franjas pela mistura no espaço gama; as franjas também crescem onde quer que imagens com alfa direto sejam filtradas.',
        'Mesmo sintoma, causa diferente — o último episódio desta seção separa-os.',
    ],
    [
        'O armazenamento pré-multiplicado pode dizer algo que o alfa direto não pode dizer de todo.',
        'Considere um pixel a guardar cor verdadeira com um alfa de zero.',
        'No alfa direto, esse pixel é uma contradição — totalmente transparente, mas colorido — e as ferramentas descartam a sua cor.',
        'Em termos pré-multiplicados, ele é preciso: algo que emite luz, mas não bloqueia nada.',
        'A chama de uma vela.',
        'Um reflexo de lente.',
        'Um brilho.',
        'O OpenEXR é construído exatamente sobre esta leitura: cada canal de cor é armazenado pré-multiplicado pelo alfa, e um pixel com cor, mas alfa zero, é legal ali.',
        'Nos buffers de vírgula flutuante, ele deixa de ser uma preferência.',
        'Pixels de meia precisão podem guardar valores na casa dos milhares, e um alfa de zero sobre valores assim é um vazamento carregado: filtre a imagem e os milhares invisíveis entram na média dos seus vizinhos visíveis.',
        'Em vírgula flutuante, o pré-multiplicado é quase obrigatório.',
    ],
    [
        'A pré-multiplicação não é gratuita.',
        'Espremer cor através de um alfa pequeno custa precisão: a cor armazenada é um número pequeno, e se a imagem for clareada depois ou o seu alfa removido, a grosseria mostra-se.',
        'Recuperar a cor direta significa dividir pelo alfa — com alfa zero a divisão falha, e a cor original foi-se.',
        'Nada disto importa enquanto os dados ficam em vírgula flutuante.',
        'Em ficheiros de oito bits, os formatos dividem-se: o PNG armazena direto, o OpenEXR armazena pré-multiplicado, e nenhum dos dois ficheiros anuncia qual.',
        'Confunda os dois e a mesma imagem compõe-se duas vezes multiplicada e escura demais, ou nunca multiplicada e lavada.',
        'E o pixel pré-multiplicado mais estranho — cor sem oclusão nenhuma — acaba por ser uma porta.',
        'É exatamente assim que efeitos aditivos, brilhos e chamas são armazenados dentro da mesma imagem da mistura comum.',
        'Esse é o episódio seguinte.',
    ]
]

ZH = [
    [
        '每一次 over 运算都要花一次乘法。',
        '在前面像素能够混合之前，它的颜色要先乘上它的阿尔法——一个覆盖了一半的绿色贡献出它一半的绿。',
        '波特和达夫的论文问道：为什么这一步乘法要在每次合成的每一步重复，而它本可以提前做一次？',
        '这就是预乘阿尔法。',
        '在直通阿尔法中，颜色通道以全强度保存表面的颜色，阿尔法单独保存。',
        '取一个像素：百分之七十的绿色，百分之五十的覆盖率。',
        '直通阿尔法存的是：绿零点七，阿尔法零点五。',
        '预乘存的是乘积：绿零点三五，阿尔法零点五——颜色已经乘上了它的覆盖率。',
        '它是这个像素实际贡献的光量——它的发射——而阿尔法是它挡住的东西：它的遮挡。',
        'over 公式坍缩了：front over back 变成前面存下的颜色，加上后面存下的颜色乘以一减前面的阿尔法。',
        '预乘不是叠在这套代数之上的一层优化；它就是这套代数被写出的形式。',
    ],
    [
        '回报在一幅图像被缩放、模糊或过滤的那一刻出现。',
        '过滤把相邻像素平均——而邻居包括透明的那些。',
        '在直通阿尔法中，一个完全透明的像素仍然带着全强度的颜色——精灵图边缘周围的红色。',
        '那个颜色本应是看不见的，但平均值不知道这一点。',
        '缩小图像，看不见的颜色就会渗进看得见的颜色里：精灵图长出一圈光晕。',
        '半透明像素的权重也被算错：它们的颜色被当作完全在场，超过了它们的覆盖率。',
        '预乘阿尔法让平均值诚实起来。',
        '透明像素存下的颜色已经是零——被它的阿尔法乘没了——所以它对任何平均值都不贡献任何东西。',
        '第八集把条纹归咎于在伽马空间中混合；条纹同样生长在直通阿尔法图像被过滤的任何地方。',
        '同样的症状，不同的原因——本节的最后一集会把它们分开。',
    ],
    [
        '预乘存储能说出直通阿尔法根本说不出的东西。',
        '考虑一个像素：带着真实的颜色，阿尔法为零。',
        '在直通阿尔法中，那个像素就是自相矛盾——完全透明，却有颜色——工具会把它的颜色丢弃。',
        '用预乘的说法，它很精确：某种发出光却什么都不挡的东西。',
        '一支蜡烛的火焰。',
        '一个镜头光晕。',
        '一团辉光。',
        'OpenEXR 正是建立在这种读法之上：每个颜色通道都以预乘阿尔法的方式存储，而一个有颜色但阿尔法为零的像素在那里是合法的。',
        '在浮点缓冲区里，它不再只是一种偏好。',
        '半精度浮点像素可以保存数以千计的值，而一个阿尔法为零坐在这样的值上面，就是一个装满的泄漏口：过滤图像，那些看不见的数千就会平均进它们看得见的邻居里。',
        '在浮点里，预乘近乎强制。',
    ],
    [
        '预乘不是免费的。',
        '把颜色挤过一个小小的阿尔法要付出精度代价：存下的颜色是一个小数字，如果图像后来被提亮，或者它的阿尔法被剥掉，粗糙就会显现。',
        '把直通颜色拿回来意味着除以阿尔法——在阿尔法为零时，这次除法失败，原来的颜色就没了。',
        '只要数据留在浮点里，这一切都不重要。',
        '在八位文件里，格式分裂了：PNG 存直通，OpenEXR 存预乘，而两个文件都不会宣布自己是哪一种。',
        '把两者弄混，同一幅画面就会合成得乘了两次、太暗，或者从没乘过、发白发淡。',
        '而最奇怪的预乘像素——有颜色却完全没有遮挡——原来是一扇门。',
        '它正是加法效果、辉光和火焰与普通混合存放在同一幅图像里的方式。',
        '这就是下一集。',
    ]
]

PA = [
    [
        'ਹਰ over ਕਾਰਵਾਈ ਇੱਕ ਗੁਣਾ ਖਰਚਦੀ ਹੈ।',
        'ਅਗਲਾ ਪਿਕਸਲ ਮਿਲਣ ਤੋਂ ਪਹਿਲਾਂ, ਇਸ ਦੇ ਰੰਗ ਨੂੰ ਇਸ ਦੇ ਐਲਫ਼ਾ ਨਾਲ ਭਾਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ — ਅੱਧਾ ਢੱਕਿਆ ਹਰਾ ਆਪਣੇ ਹਰੇ ਦਾ ਅੱਧ ਦਿੰਦਾ ਹੈ।',
        "ਪੋਰਟਰ ਅਤੇ ਡਫ਼ ਦੇ ਪੇਪਰ ਨੇ ਪੁੱਛਿਆ ਕਿ ਉਹ ਗੁਣਾ ਹਰ ਕੰਪੋਜ਼ਿਟ ਦੇ ਹਰ ਕਦਮ 'ਤੇ ਦੁਹਰਾਇਆ ਕਿਉਂ ਜਾਵੇ, ਜਦੋਂ ਇਹ ਇੱਕ ਵਾਰ, ਪਹਿਲਾਂ ਤੋਂ, ਕੀਤਾ ਜਾ ਸਕਦਾ ਸੀ।",
        'ਇਹੀ ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਐਲਫ਼ਾ ਹੈ।',
        "ਸਟ੍ਰੇਟ ਐਲਫ਼ਾ ਵਿੱਚ, ਰੰਗ ਚੈਨਲ ਸਤਹ ਦਾ ਰੰਗ ਪੂਰੀ ਤਾਕਤ 'ਤੇ ਰੱਖਦੇ ਹਨ, ਐਲਫ਼ਾ ਵੱਖਰਾ ਰੱਖਿਆ ਹੋਇਆ।",
        "ਇੱਕ ਪਿਕਸਲ ਲਓ ਜੋ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਢੱਕਣ 'ਤੇ ਸੱਤਰ ਪ੍ਰਤੀਸ਼ਤ ਹਰਾ ਹੈ।",
        'ਸਟ੍ਰੇਟ ਐਲਫ਼ਾ ਸੰਭਾਲਦਾ ਹੈ: ਹਰਾ ਬਿੰਦੂ ਸੱਤ, ਐਲਫ਼ਾ ਬਿੰਦੂ ਪੰਜ।',
        'ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਗੁਣਨਫਲ ਸੰਭਾਲਦਾ ਹੈ: ਹਰਾ ਬਿੰਦੂ ਤਿੰਨ ਪੰਜ, ਐਲਫ਼ਾ ਬਿੰਦੂ ਪੰਜ — ਰੰਗ ਪਹਿਲਾਂ ਹੀ ਆਪਣੇ ਢੱਕਣ ਨਾਲ ਗੁਣਾ ਕੀਤਾ ਹੋਇਆ।',
        'ਇਹ ਉਹ ਰੋਸ਼ਨੀ ਦੀ ਮਾਤਰਾ ਹੈ ਜੋ ਇਹ ਪਿਕਸਲ ਅਸਲ ਵਿੱਚ ਦਿੰਦਾ ਹੈ — ਇਸ ਦਾ ਨਿਕਾਸ — ਅਤੇ ਐਲਫ਼ਾ ਉਹ ਹੈ ਜੋ ਇਹ ਰੋਕਦਾ ਹੈ: ਇਸ ਦੀ ਰੁਕਾਵਟ।',
        'over ਫਾਰਮੂਲਾ ਢਹਿ ਜਾਂਦਾ ਹੈ: front over back ਅੱਗੇ ਦਾ ਸੰਭਾਲਿਆ ਰੰਗ ਬਣ ਜਾਂਦਾ ਹੈ, ਜੋੜ ਪਿੱਛੇ ਦਾ ਸੰਭਾਲਿਆ ਰੰਗ ਗੁਣਾ ਇੱਕ ਘਟਾਓ ਅੱਗੇ ਦਾ ਐਲਫ਼ਾ।',
        'ਪ੍ਰੀਮਲਟੀਪਲੀਕੇਸ਼ਨ ਅਲਜਬਰੇ ਦੇ ਉੱਪਰ ਪਾਈ ਗਈ ਕੋਈ ਅਨੁਕੂਲਤਾ ਨਹੀਂ ਹੈ; ਇਹ ਉਹ ਰੂਪ ਹੈ ਜਿਸ ਵਿੱਚ ਅਲਜਬਰਾ ਲਿਖਿਆ ਗਿਆ ਸੀ।',
    ],
    [
        'ਫਾਇਦਾ ਉਸ ਪਲ ਆਉਂਦਾ ਹੈ ਜਦੋਂ ਕੋਈ ਤਸਵੀਰ ਮੁੜ-ਆਕਾਰ, ਧੁੰਦਲੀ ਜਾਂ ਫਿਲਟਰ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।',
        'ਫਿਲਟਰਿੰਗ ਗੁਆਂਢੀ ਪਿਕਸਲਾਂ ਨੂੰ ਔਸਤ ਕਰਦੀ ਹੈ — ਅਤੇ ਗੁਆਂਢੀਆਂ ਵਿੱਚ ਪਾਰਦਰਸ਼ੀ ਵਾਲੇ ਵੀ ਸ਼ਾਮਲ ਹਨ।',
        'ਸਟ੍ਰੇਟ ਐਲਫ਼ਾ ਵਿੱਚ, ਇੱਕ ਪੂਰੀ ਤਰ੍ਹਾਂ ਪਾਰਦਰਸ਼ੀ ਪਿਕਸਲ ਅਜੇ ਵੀ ਪੂਰੀ-ਤਾਕਤ ਵਾਲਾ ਰੰਗ ਰੱਖਦਾ ਹੈ — ਸਪ੍ਰਾਈਟ ਦੇ ਕਿਨਾਰੇ ਆਲੇ-ਦੁਆਲੇ ਦਾ ਲਾਲ।',
        'ਉਹ ਰੰਗ ਅਦਿੱਖ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਪਰ ਔਸਤ ਨੂੰ ਇਹ ਨਹੀਂ ਪਤਾ।',
        'ਤਸਵੀਰ ਨੂੰ ਸੁੰਗਾੜੋ ਅਤੇ ਅਦਿੱਖ ਰੰਗ ਦਿੱਖਣ ਵਾਲਿਆਂ ਵਿੱਚ ਰਿਸ ਜਾਂਦੇ ਹਨ: ਸਪ੍ਰਾਈਟ ਨੂੰ ਚਮਕ-ਘੇਰਾ ਉੱਗ ਆਉਂਦਾ ਹੈ।',
        'ਅਰਧ-ਪਾਰਦਰਸ਼ੀ ਪਿਕਸਲ ਵੀ ਗਲਤ ਭਾਰੇ ਜਾਂਦੇ ਹਨ: ਉਨ੍ਹਾਂ ਦਾ ਰੰਗ ਇਸ ਤਰ੍ਹਾਂ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ ਜਿਵੇਂ ਪੂਰੀ ਤਰ੍ਹਾਂ ਮੌਜੂਦ ਹੋਵੇ, ਆਪਣੇ ਢੱਕਣ ਤੋਂ ਉੱਪਰ।',
        'ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਐਲਫ਼ਾ ਔਸਤ ਨੂੰ ਇਮਾਨਦਾਰ ਬਣਾਉਂਦਾ ਹੈ।',
        'ਪਾਰਦਰਸ਼ੀ ਪਿਕਸਲ ਦਾ ਸੰਭਾਲਿਆ ਰੰਗ ਪਹਿਲਾਂ ਹੀ ਜ਼ੀਰੋ ਹੈ — ਆਪਣੇ ਐਲਫ਼ਾ ਦੁਆਰਾ ਗੁਣਾ ਕਰਕੇ ਖਤਮ ਕੀਤਾ ਹੋਇਆ — ਇਸ ਲਈ ਇਹ ਕਿਸੇ ਵੀ ਔਸਤ ਵਿੱਚ ਕੁਝ ਨਹੀਂ ਦਿੰਦਾ।',
        "ਐਪੀਸੋਡ ਅੱਠ ਨੇ ਫਰਿੰਜਾਂ ਦਾ ਦੋਸ਼ ਗਾਮਾ ਥਾਂ ਵਿੱਚ ਮਿਸ਼ਰਣ 'ਤੇ ਲਾਇਆ; ਫਰਿੰਜਾਂ ਉੱਥੇ ਵੀ ਉੱਗਦੀਆਂ ਹਨ ਜਿੱਥੇ ਸਟ੍ਰੇਟ-ਐਲਫ਼ਾ ਤਸਵੀਰਾਂ ਫਿਲਟਰ ਹੁੰਦੀਆਂ ਹਨ।",
        'ਉਹੀ ਲੱਛਣ, ਵੱਖਰਾ ਕਾਰਨ — ਇਸ ਭਾਗ ਦਾ ਆਖ਼ਰੀ ਐਪੀਸੋਡ ਉਨ੍ਹਾਂ ਨੂੰ ਵੱਖ ਕਰਦਾ ਹੈ।',
    ],
    [
        'ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਸੰਭਾਲ ਕੁਝ ਅਜਿਹਾ ਕਹਿ ਸਕਦੀ ਹੈ ਜੋ ਸਟ੍ਰੇਟ ਐਲਫ਼ਾ ਬਿਲਕੁਲ ਨਹੀਂ ਕਹਿ ਸਕਦਾ।',
        "ਇੱਕ ਪਿਕਸਲ 'ਤੇ ਵਿਚਾਰ ਕਰੋ ਜੋ ਜ਼ੀਰੋ ਐਲਫ਼ਾ ਨਾਲ ਅਸਲ ਰੰਗ ਰੱਖਦਾ ਹੈ।",
        'ਸਟ੍ਰੇਟ ਐਲਫ਼ਾ ਵਿੱਚ ਉਹ ਪਿਕਸਲ ਇੱਕ ਵਿਰੋਧਾਭਾਸ ਹੈ — ਪੂਰੀ ਤਰ੍ਹਾਂ ਪਾਰਦਰਸ਼ੀ, ਫਿਰ ਵੀ ਰੰਗੀਨ — ਅਤੇ ਔਜ਼ਾਰ ਇਸ ਦੇ ਰੰਗ ਨੂੰ ਰੱਦ ਕਰ ਦਿੰਦੇ ਹਨ।',
        'ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਸ਼ਬਦਾਂ ਵਿੱਚ ਇਹ ਸਹੀ ਹੈ: ਕੁਝ ਅਜਿਹਾ ਜੋ ਰੋਸ਼ਨੀ ਕੱਢਦਾ ਹੈ ਪਰ ਕੁਝ ਨਹੀਂ ਰੋਕਦਾ।',
        'ਮੋਮਬੱਤੀ ਦੀ ਲਾਟ।',
        'ਲੈਂਜ਼ ਫਲੇਅਰ।',
        'ਇੱਕ ਚਮਕ।',
        "OpenEXR ਬਿਲਕੁਲ ਇਸੇ ਪੜ੍ਹਤ 'ਤੇ ਬਣਿਆ ਹੈ: ਹਰ ਰੰਗ ਚੈਨਲ ਐਲਫ਼ਾ ਦੁਆਰਾ ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਰੰਗ ਵਾਲਾ ਪਰ ਜ਼ੀਰੋ ਐਲਫ਼ਾ ਵਾਲਾ ਪਿਕਸਲ ਉੱਥੇ ਜਾਇਜ਼ ਹੈ।",
        'ਫਲੋਟ ਬਫ਼ਰਾਂ ਵਿੱਚ, ਇਹ ਪਸੰਦ ਹੋਣਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ।',
        "ਅੱਧ-ਫਲੋਟ ਪਿਕਸਲ ਹਜ਼ਾਰਾਂ ਵਿੱਚ ਮੁੱਲ ਰੱਖ ਸਕਦੇ ਹਨ, ਅਤੇ ਅਜਿਹੇ ਮੁੱਲਾਂ 'ਤੇ ਬੈਠਾ ਜ਼ੀਰੋ ਐਲਫ਼ਾ ਇੱਕ ਭਰਿਆ ਹੋਇਆ ਲੀਕ ਹੈ: ਤਸਵੀਰ ਨੂੰ ਫਿਲਟਰ ਕਰੋ, ਅਤੇ ਅਦਿੱਖ ਹਜ਼ਾਰਾਂ ਆਪਣੇ ਦਿੱਖਣ ਵਾਲੇ ਗੁਆਂਢੀਆਂ ਵਿੱਚ ਔਸਤ ਹੋ ਜਾਂਦੇ ਹਨ।",
        'ਫਲੋਟ ਵਿੱਚ, ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਲਗਭਗ ਲਾਜ਼ਮੀ ਹੈ।',
    ],
    [
        'ਪ੍ਰੀਮਲਟੀਪਲੀਕੇਸ਼ਨ ਮੁਫ਼ਤ ਨਹੀਂ ਹੈ।',
        'ਰੰਗ ਨੂੰ ਛੋਟੇ ਐਲਫ਼ਾ ਵਿੱਚੋਂ ਨਿਚੋੜਨਾ ਸ਼ੁੱਧਤਾ ਦੀ ਕੀਮਤ ਲੈਂਦਾ ਹੈ: ਸੰਭਾਲਿਆ ਰੰਗ ਇੱਕ ਛੋਟੀ ਸੰਖਿਆ ਹੈ, ਅਤੇ ਜੇ ਤਸਵੀਰ ਬਾਅਦ ਵਿੱਚ ਚਮਕਾਈ ਜਾਵੇ ਜਾਂ ਇਸ ਦਾ ਐਲਫ਼ਾ ਲਾਹਿਆ ਜਾਵੇ, ਤਾਂ ਮੋਟਾਪਾ ਵਿਖਾਈ ਦਿੰਦਾ ਹੈ।',
        "ਸਟ੍ਰੇਟ ਰੰਗ ਵਾਪਸ ਲੈਣ ਦਾ ਮਤਲਬ ਹੈ ਐਲਫ਼ਾ ਨਾਲ ਭਾਗ ਕਰਨਾ — ਜ਼ੀਰੋ ਐਲਫ਼ਾ 'ਤੇ ਭਾਗ ਅਸਫਲ ਹੋ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਮੂਲ ਰੰਗ ਚਲਾ ਗਿਆ।",
        'ਜਦੋਂ ਤੱਕ ਡਾਟਾ ਫਲੋਟ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕੁਝ ਮਾਇਨੇ ਨਹੀਂ ਰੱਖਦਾ।',
        'ਅੱਠ-ਬਿੱਟ ਫਾਈਲਾਂ ਵਿੱਚ ਫਾਰਮੈਟ ਵੰਡੇ ਜਾਂਦੇ ਹਨ: PNG ਸਟ੍ਰੇਟ ਸੰਭਾਲਦਾ ਹੈ, OpenEXR ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਸੰਭਾਲਦਾ ਹੈ, ਅਤੇ ਕੋਈ ਵੀ ਫਾਈਲ ਨਹੀਂ ਦੱਸਦੀ ਕਿ ਉਹ ਕਿਹੜੀ ਹੈ।',
        'ਦੋਵਾਂ ਨੂੰ ਰਲਾਓ ਅਤੇ ਉਹੀ ਤਸਵੀਰ ਦੋ ਵਾਰ ਗੁਣਾ ਹੋਈ ਅਤੇ ਬਹੁਤ ਹਨੇਰੀ ਬਣਦੀ ਹੈ, ਜਾਂ ਕਦੇ ਗੁਣਾ ਨਾ ਹੋਈ ਅਤੇ ਧੋਤੀ ਹੋਈ।',
        'ਅਤੇ ਸਭ ਤੋਂ ਅਜੀਬ ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਪਿਕਸਲ — ਰੰਗ ਬਿਨਾਂ ਕਿਸੇ ਰੁਕਾਵਟ ਦੇ — ਇੱਕ ਦਰਵਾਜ਼ਾ ਨਿਕਲਦਾ ਹੈ।',
        'ਇਹ ਬਿਲਕੁਲ ਉਹੀ ਤਰੀਕਾ ਹੈ ਜਿਸ ਨਾਲ ਜੋੜਨ ਵਾਲੇ ਪ੍ਰਭਾਵ, ਚਮਕਾਂ ਅਤੇ ਲਾਟਾਂ ਆਮ ਮਿਸ਼ਰਣ ਵਾਲੀ ਉਹੀ ਤਸਵੀਰ ਦੇ ਅੰਦਰ ਸੰਭਾਲੇ ਜਾਂਦੇ ਹਨ।',
        'ਇਹ ਅਗਲਾ ਐਪੀਸੋਡ ਹੈ।',
    ]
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
        with open(os.path.join(SUBS, f"premultiplied-alpha.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "premultiplied-alpha.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Multiply Done Early",
              2: "Filtering Is Where It Pays",
              3: "Light That Occludes Nothing",
              4: "The Price, and the Label That Matters"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Premultiplied Alpha? ({NAMES[lang]})",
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
