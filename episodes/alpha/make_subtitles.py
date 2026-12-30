"""Subtitles for the episode — What is Alpha?

Created Dec 21, 2026, with the episode (Ep22 of the
108-episode order). Tables REWRITTEN Dec 23, 2026 for the
owner-approved restructure (doc-review/
ep22-restructure-proposal-2026-12-23.md): the episode now
opens with blending, the coverage beat is removed, sentence
counts are [12, 6, 7, 9]. Translations are sentence-aligned
to the new English text; sentences that survived the
restructure keep their Dec 21, 2026 translations verbatim,
new or reworded sentences are fresh machine drafts in the
same style. Eight languages: the English track plus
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

Outputs: subtitles/alpha.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella
shifts them by the intro-card duration when embedding)
plus subtitles/alpha.en.studio.srt (English, pre-shifted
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
        "Deux images doivent se partager un seul pixel.",
        "Du verre pend au-dessus d'un paysage.",
        "Une fenêtre flotte au-dessus du bureau.",
        "Aucune ne gagne complètement — le pixel finit en mélange des deux.",
        "Qu'est-ce qui fixe les proportions ?",
        "Un nombre voyage avec l'image de devant : l'alpha.",
        "L'alpha va de zéro à un.",
        "Zéro signifie que le pixel est entièrement transparent — rien de lui n'atteint l'image finale.",
        "Un signifie entièrement opaque — il couvre complètement ce qui est derrière lui.",
        "Et tout entre les deux est partiel : à moitié là, au quart là.",
        "RVB dit ce qu'un pixel est.",
        "L'alpha dit si, et combien, il se montre du tout.",
    ],
    [
        "L'alpha est plus qu'un cadran de transparence.",
        "Le verre, la fumée et l'ombre ne sont pas des formes aux bords durs, mais ils laissent quand même passer une partie de ce qui est derrière et ajoutent une partie d'eux-mêmes.",
        "Un seul nombre pilote tout cela.",
        "La couleur d'un pixel dit quelle lumière il transporte : tant de rouge, tant de vert, tant de bleu.",
        "L'alpha est un quatrième nombre, stocké à côté de la couleur, et il répond à une autre question : quelle part de ce pixel est réellement là ?",
        "Dans un fichier huit bits, cette échelle a deux cent cinquante-six pas, et les quatre canaux voyagent ensemble si couramment que le paquet a un nom propre : RVBA, le A chevauchant derrière la couleur.",
    ],
    [
        "Les compositeurs de film tenaient ce registre avant les ordinateurs : chaque élément tourné pour un composite portait un matte disant où l'élément était et n'était pas.",
        "L'alpha est ce matte, gardé pour chaque pixel.",
        "Le canal alpha a été introduit à la fin des années soixante-dix, au Laboratoire d'infographie du New York Institute of Technology, par Alvy Ray Smith et Ed Catmull.",
        "Smith a plus tard expliqué le nom : la formule d'interpolation classique écrit le mélange avec la lettre grecque alpha — alpha fois A, plus un moins alpha fois B.",
        "Composer une image par-dessus une autre est exactement cette interpolation, alors la valeur qui la contrôle, stockée par pixel, a pris le nom de la lettre.",
        "En mille neuf cent quatre-vingt-quatre, Thomas Porter et Tom Duff ont donné à l'idée son algèbre complète — le sujet de l'épisode vingt-quatre.",
        "Mais tout dans cette algèbre repose sur ce seul nombre : une réponse stockée, par pixel, à la question de savoir combien il y en a.",
    ],
    [
        "L'alpha semble simple, et le trouble commence avec un choix qu'il force.",
        "Quand un pixel n'est là qu'à moitié et que sa couleur est verte, que contiennent exactement les canaux de couleur ?",
        "Une réponse : la couleur elle-même, à pleine force, avec l'alpha gardé séparé — le vert que la surface aurait si vous la voyiez en entier.",
        "Cela s'appelle l'alpha direct, et c'est ainsi que PNG le stocke.",
        "L'autre réponse : la couleur déjà multipliée par son alpha — un vert à demi-force, parce que seule la moitié en sera jamais vue.",
        "C'est l'alpha prémultiplié, et des industries entières le stockent ainsi à la place.",
        "Les deux ont l'air identiques sur une étagère et se comportent différemment dans les mathématiques — l'épisode vingt-cinq est consacré à la différence.",
        "Si chaque pixel sait quelle part de lui est là, dans quel ordre empilez-vous les calques ?",
        "Les peintres ont répondu à cela des siècles avant les ordinateurs — et l'épisode suivant emprunte leur méthode.",
    ],
]

ES = [
    [
        "Dos imágenes tienen que compartir un solo píxel.",
        "Un cristal cuelga sobre un paisaje.",
        "Una ventana flota sobre el escritorio.",
        "Ninguna gana del todo: el píxel termina siendo una mezcla de ambas.",
        "¿Qué fija las proporciones?",
        "Un número viaja con la imagen del frente: el alfa.",
        "El alfa va de cero a uno.",
        "Cero significa que el píxel es totalmente transparente: nada de él llega a la imagen final.",
        "Uno significa totalmente opaco: cubre por completo lo que hay detrás de él.",
        "Y todo lo intermedio es parcial: mitad ahí, un cuarto ahí.",
        "RGB dice lo que un píxel es.",
        "El alfa dice si aparece, y cuánto, en absoluto.",
    ],
    [
        "El alfa es más que un dial de transparencia.",
        "El cristal, el humo y la sombra no son formas con bordes duros, pero aun así dejan pasar parte de lo que hay detrás y añaden parte de sí mismos.",
        "Un solo número lo gobierna todo.",
        "El color de un píxel dice qué luz lleva: tanto rojo, tanto verde, tanto azul.",
        "El alfa es un cuarto número, almacenado junto al color, y responde a una pregunta diferente: ¿cuánto de este píxel está realmente ahí?",
        "En un archivo de ocho bits esa escala tiene doscientos cincuenta y seis pasos, y los cuatro canales viajan juntos tan rutinariamente que el paquete tiene nombre propio: RGBA, la A montada detrás del color.",
    ],
    [
        "Los compositores de cine llevaban este registro antes que las computadoras: cada elemento rodado para un compuesto llevaba un matte que decía dónde estaba el elemento y dónde no.",
        "El alfa es ese matte, guardado para cada píxel.",
        "El canal alfa fue introducido a finales de los años setenta, en el Laboratorio de Gráficos por Computadora del Instituto de Tecnología de Nueva York, por Alvy Ray Smith y Ed Catmull.",
        "Smith explicó el nombre más tarde: la fórmula clásica de interpolación escribe la mezcla con la letra griega alfa: alfa por A, más uno menos alfa por B.",
        "Componer una imagen sobre otra es exactamente esa interpolación, así que el valor que la controla, almacenado por píxel, tomó el nombre de la letra.",
        "En mil novecientos ochenta y cuatro, Thomas Porter y Tom Duff le dieron a la idea su álgebra completa: el tema del episodio veinticuatro.",
        "Pero todo en esa álgebra se sostiene sobre este único número: una respuesta almacenada, por píxel, a la pregunta de cuánto hay ahí.",
    ],
    [
        "El alfa suena simple, y el problema empieza con una elección que impone.",
        "Cuando un píxel está solo a medias ahí y su color es verde, ¿qué guardan exactamente los canales de color?",
        "Una respuesta: el color en sí, a plena intensidad, con el alfa mantenido aparte: el verde que la superficie tendría si la vieras entera.",
        "Eso se llama alfa directo, y es como PNG lo almacena.",
        "La otra respuesta: el color ya escalado por su alfa: verde a media intensidad, porque solo la mitad de él será vista jamás.",
        "Eso es el alfa premultiplicado, y industrias enteras lo almacenan así en su lugar.",
        "Los dos se ven idénticos en un estante y se comportan de forma diferente en las matemáticas: el episodio veinticinco está dedicado a la diferencia.",
        "Si cada píxel sabe cuánto de él está ahí, ¿en qué orden apilas las capas?",
        "Los pintores respondieron eso siglos antes que las computadoras, y el siguiente episodio toma prestado su método.",
    ],
]

IT = [
    [
        "Due immagini devono condividere un solo pixel.",
        "Del vetro pende sopra un paesaggio.",
        "Una finestra galleggia sopra il desktop.",
        "Nessuna delle due vince del tutto — il pixel finisce per essere un misto di entrambe.",
        "Che cosa fissa le proporzioni?",
        "Un numero viaggia con l'immagine davanti: l'alfa.",
        "L'alfa va da zero a uno.",
        "Zero significa che il pixel è completamente trasparente — niente di esso raggiunge l'immagine finale.",
        "Uno significa completamente opaco — copre interamente ciò che c'è dietro.",
        "E tutto nel mezzo è parziale: metà lì, un quarto lì.",
        "RGB dice che cos'è un pixel.",
        "L'alfa dice se, e quanto, esso si presenta affatto.",
    ],
    [
        "L'alfa è più di un quadrante di trasparenza.",
        "Vetro, fumo e ombra non sono forme dai bordi duri, ma lasciano comunque passare parte di ciò che c'è dietro e aggiungono parte di se stessi.",
        "Un solo numero guida tutto questo.",
        "Il colore di un pixel dice quanta luce trasporta: tanto rosso, tanto verde, tanto blu.",
        "L'alfa è un quarto numero, memorizzato accanto al colore, e risponde a una domanda diversa: quanto di questo pixel è davvero lì?",
        "In un file a otto bit quella scala ha duecentocinquantasei passi, e i quattro canali viaggiano insieme così abitualmente che il pacchetto ha un nome proprio: RGBA, la A che viaggia dietro il colore.",
    ],
    [
        "I compositori cinematografici tenevano questo registro prima dei computer: ogni elemento girato per un composito portava un matte che diceva dove l'elemento era e non era.",
        "L'alfa è quel matte, tenuto per ogni pixel.",
        "Il canale alfa fu introdotto alla fine degli anni settanta, al Laboratorio di Grafica Computerizzata del New York Institute of Technology, da Alvy Ray Smith ed Ed Catmull.",
        "Smith spiegò il nome più tardi: la formula classica di interpolazione scrive la miscela con la lettera greca alfa — alfa per A, più uno meno alfa per B.",
        "Comporre un'immagine sopra un'altra è esattamente quell'interpolazione — così il valore che la controlla, memorizzato per pixel, prese il nome della lettera.",
        "Nel millenovecentottantaquattro, Thomas Porter e Tom Duff diedero all'idea la sua algebra completa — l'argomento dell'episodio ventiquattro.",
        "Ma tutto in quell'algebra poggia su questo unico numero: una risposta memorizzata, per pixel, alla domanda su quanto c'è.",
    ],
    [
        "L'alfa sembra semplice, e il guaio comincia con una scelta che esso impone.",
        "Quando un pixel è lì solo a metà e il suo colore è verde, che cosa contengono esattamente i canali di colore?",
        "Una risposta: il colore stesso, a piena forza, con l'alfa tenuto separato — il verde che la superficie avrebbe se la vedeste tutta.",
        "Questo si chiama alfa diretto, ed è così che PNG lo memorizza.",
        "L'altra risposta: il colore già scalato per il suo alfa — verde a metà forza, perché solo metà di esso sarà mai vista.",
        "Questo è l'alfa premoltiplicato, e intere industrie lo memorizzano così invece.",
        "I due sembrano identici su uno scaffale e si comportano diversamente nella matematica — l'episodio venticinque è dedicato alla differenza.",
        "Se ogni pixel sa quanto di sé è lì, in che ordine impilate i livelli?",
        "I pittori risposero secoli prima dei computer — e l'episodio successivo prende in prestito il loro metodo.",
    ],
]

PT_BR = [
    [
        "Duas imagens têm de compartilhar um único pixel.",
        "Um vidro pende sobre uma paisagem.",
        "Uma janela flutua sobre a área de trabalho.",
        "Nenhuma vence por completo — o pixel acaba sendo uma mistura das duas.",
        "O que fixa as proporções?",
        "Um número viaja com a imagem da frente: o alfa.",
        "O alfa vai de zero a um.",
        "Zero significa que o pixel é totalmente transparente — nada dele chega à imagem final.",
        "Um significa totalmente opaco — ele cobre completamente o que está atrás dele.",
        "E tudo no meio é parcial: metade ali, um quarto ali.",
        "RGB diz o que um pixel é.",
        "O alfa diz se, e quanto, ele aparece.",
    ],
    [
        "O alfa é mais do que um botão de transparência.",
        "Vidro, fumaça e sombra não são formas com bordas duras, mas ainda deixam passar parte do que está atrás e adicionam parte de si mesmos.",
        "Um único número comanda tudo isso.",
        "A cor de um pixel diz que luz ele carrega: tanto de vermelho, tanto de verde, tanto de azul.",
        "O alfa é um quarto número, guardado ao lado da cor, e responde a uma pergunta diferente: quanto deste pixel está realmente ali?",
        "Em um arquivo de oito bits, essa escala tem duzentos e cinquenta e seis passos, e os quatro canais viajam juntos tão rotineiramente que o pacote tem um nome próprio: RGBA, o A pegando carona atrás da cor.",
    ],
    [
        "Compositores de cinema mantinham esse registro antes dos computadores: cada elemento filmado para um composto carregava um matte dizendo onde o elemento estava e onde não estava.",
        "O alfa é esse matte, guardado para cada pixel.",
        "O canal alfa foi introduzido no final dos anos setenta, no Laboratório de Computação Gráfica do New York Institute of Technology, por Alvy Ray Smith e Ed Catmull.",
        "Smith explicou o nome mais tarde: a fórmula clássica de interpolação escreve a mistura com a letra grega alfa — alfa vezes A, mais um menos alfa vezes B.",
        "Compor uma imagem sobre outra é exatamente essa interpolação — então o valor que a controla, guardado por pixel, tomou o nome da letra.",
        "Em mil novecentos e oitenta e quatro, Thomas Porter e Tom Duff deram à ideia sua álgebra completa — o assunto do episódio vinte e quatro.",
        "Mas tudo nessa álgebra se apoia neste único número: uma resposta guardada, por pixel, à pergunta de quanto há ali.",
    ],
    [
        "O alfa parece simples, e o problema começa com uma escolha que ele força.",
        "Quando um pixel está só metade ali e sua cor é verde, o que exatamente os canais de cor guardam?",
        "Uma resposta: a própria cor, com força total, com o alfa mantido separado — o verde que a superfície teria se você a visse inteira.",
        "Isso se chama alfa direto, e é assim que o PNG o guarda.",
        "A outra resposta: a cor já escalada pelo seu alfa — verde com metade da força, porque só metade dele jamais será vista.",
        "Isso é o alfa pré-multiplicado, e indústrias inteiras o guardam assim.",
        "Os dois parecem idênticos em uma prateleira e se comportam de forma diferente na matemática — o episódio vinte e cinco é dedicado à diferença.",
        "Se cada pixel sabe quanto dele está ali, em que ordem você empilha as camadas?",
        "Pintores responderam isso séculos antes dos computadores — e o próximo episódio pega emprestado o método deles.",
    ],
]

PT_PT = [
    [
        "Duas imagens têm de partilhar um único pixel.",
        "Um vidro pende sobre uma paisagem.",
        "Uma janela flutua sobre o ambiente de trabalho.",
        "Nenhuma vence por completo — o pixel acaba por ser uma mistura das duas.",
        "O que fixa as proporções?",
        "Um número viaja com a imagem da frente: o alfa.",
        "O alfa vai de zero a um.",
        "Zero significa que o pixel é totalmente transparente — nada dele chega à imagem final.",
        "Um significa totalmente opaco — ele cobre completamente o que está atrás dele.",
        "E tudo no meio é parcial: metade ali, um quarto ali.",
        "RGB diz o que um pixel é.",
        "O alfa diz se, e quanto, ele aparece de todo.",
    ],
    [
        "O alfa é mais do que um botão de transparência.",
        "Vidro, fumo e sombra não são formas com contornos duros, mas ainda deixam passar parte do que está atrás e adicionam parte de si próprios.",
        "Um único número comanda tudo isto.",
        "A cor de um pixel diz que luz ele carrega: tanto de vermelho, tanto de verde, tanto de azul.",
        "O alfa é um quarto número, guardado ao lado da cor, e responde a uma pergunta diferente: quanto deste pixel está realmente ali?",
        "Num ficheiro de oito bits, essa escala tem duzentos e cinquenta e seis passos, e os quatro canais viajam juntos tão rotineiramente que o pacote tem um nome próprio: RGBA, o A a reboque atrás da cor.",
    ],
    [
        "Compositores de cinema mantinham esse registo antes dos computadores: cada elemento filmado para um composto carregava um matte a dizer onde o elemento estava e onde não estava.",
        "O alfa é esse matte, guardado para cada pixel.",
        "O canal alfa foi introduzido no final dos anos setenta, no Laboratório de Computação Gráfica do New York Institute of Technology, por Alvy Ray Smith e Ed Catmull.",
        "Smith explicou o nome mais tarde: a fórmula clássica de interpolação escreve a mistura com a letra grega alfa — alfa vezes A, mais um menos alfa vezes B.",
        "Compor uma imagem sobre outra é exatamente essa interpolação — por isso o valor que a controla, guardado por pixel, tomou o nome da letra.",
        "Em mil novecentos e oitenta e quatro, Thomas Porter e Tom Duff deram à ideia a sua álgebra completa — o assunto do episódio vinte e quatro.",
        "Mas tudo nessa álgebra apoia-se neste único número: uma resposta guardada, por pixel, à pergunta de quanto há ali.",
    ],
    [
        "O alfa parece simples, e o problema começa com uma escolha que ele força.",
        "Quando um pixel está só metade ali e a sua cor é verde, o que exatamente guardam os canais de cor?",
        "Uma resposta: a própria cor, com força total, com o alfa mantido separado — o verde que a superfície teria se a visse inteira.",
        "Isso chama-se alfa direto, e é assim que o PNG o guarda.",
        "A outra resposta: a cor já escalada pelo seu alfa — verde com metade da força, porque só metade dele alguma vez será vista.",
        "Isso é o alfa pré-multiplicado, e indústrias inteiras guardam-no assim.",
        "Os dois parecem idênticos numa prateleira e comportam-se de forma diferente na matemática — o episódio vinte e cinco é dedicado à diferença.",
        "Se cada pixel sabe quanto dele está ali, em que ordem empilha as camadas?",
        "Pintores responderam a isso séculos antes dos computadores — e o episódio seguinte pede emprestado o método deles.",
    ],
]

ZH = [
    [
        "两幅图像必须共享一个像素。",
        "玻璃悬在一个风景之上。",
        "一扇窗户漂浮在桌面之上。",
        "谁也没有完全胜出——那个像素最终是两者的混合。",
        "是什么决定了比例？",
        "一个数字随着前面的图像一起旅行：阿尔法。",
        "阿尔法从零到一。",
        "零意味着这个像素完全透明——它什么都到不了最终画面。",
        "一意味着完全不透明——它把身后的东西完全盖住。",
        "而中间的一切都是部分的：一半在那里，四分之一在那里。",
        "RGB 说的是一个像素是什么。",
        "阿尔法说的是它是否、以及多少，会出现。",
    ],
    [
        "阿尔法不只是一个透明度旋钮。",
        "玻璃、烟雾和阴影不是有硬边缘的形状，但它们仍然让身后的一部分透过来，并加上一些它们自己。",
        "一个数字驱动着这一切。",
        "一个像素的颜色说的是它携带什么光：多少红、多少绿、多少蓝。",
        "阿尔法是第四个数字，存放在颜色旁边，它回答一个不同的问题：这个像素到底有多少真的在那里？",
        "在一个八位文件里，这个尺度有二百五十六个台阶，四个通道如此例行地一起旅行，以至于这个捆绑包有自己的名字：RGBA，那个 A 跟在颜色后面搭车。",
    ],
    [
        "电影合成师在计算机之前就保存着这份记录：每一个为合成拍摄的元素都带着一个 matte，说着元素在哪里、不在哪里。",
        "阿尔法就是那个 matte，为每一个像素保存。",
        "阿尔法通道在二十世纪七十年代末被引入，地点是纽约理工学院的计算机图形实验室，引入者是阿尔维·雷·史密斯和埃德·卡特穆尔。",
        "史密斯后来解释了这个名字：经典的插值公式用希腊字母阿尔法来写这个混合——阿尔法乘 A，加上一减阿尔法乘 B。",
        "把一幅图像合成到另一幅之上，正是这种插值，所以控制它的那个值，按像素存储，就取了这个字母的名字。",
        "在一九八四年，托马斯·波特和汤姆·达夫给了这个想法它完整的代数——第二十四集的主题。",
        "但那套代数里的一切都站在这个数字上：一个存储的、逐像素的、对那里有多少这个问题给出的回答。",
    ],
    [
        "阿尔法听起来简单，麻烦从它强迫你做的一个选择开始。",
        "当一个像素只有一半在那里、它的颜色是绿色时，颜色通道里到底装的是什么？",
        "一个答案：颜色本身，全强度，阿尔法单独放在旁边——那个你若能看到它全部时表面会有的绿色。",
        "这叫直通阿尔法，PNG 就是这样存它的。",
        "另一个答案：颜色已经乘上了它自己的阿尔法——半强度的绿色，因为它只有一半会被看到。",
        "这叫预乘阿尔法，整个行业都改用这种方式存它。",
        "两者在架子上看起来一模一样，在数学里行为却不同——第二十五集专门讲这个差别。",
        "如果每个像素都知道自己有多少在那里，你按什么顺序堆叠图层？",
        "画家们在计算机之前几个世纪就回答了这个问题——而下一集借用了他们的方法。",
    ],
]

PA = [
    [
        "ਦੋ ਤਸਵੀਰਾਂ ਨੂੰ ਇੱਕੋ ਪਿਕਸਲ ਸਾਂਝਾ ਕਰਨਾ ਪੈਂਦਾ ਹੈ।",
        "ਸ਼ੀਸ਼ਾ ਇੱਕ ਲੈਂਡਸਕੇਪ ਉੱਤੇ ਲਟਕਦਾ ਹੈ।",
        "ਇੱਕ ਖਿੜਕੀ ਡੈਸਕਟਾਪ ਉੱਤੇ ਤੈਰਦੀ ਹੈ।",
        "ਕੋਈ ਵੀ ਪੂਰੀ ਤਰ੍ਹਾਂ ਨਹੀਂ ਜਿੱਤਦਾ — ਪਿਕਸਲ ਦੋਵਾਂ ਦਾ ਮਿਸ਼ਰਣ ਬਣ ਕੇ ਰਹਿ ਜਾਂਦਾ ਹੈ।",
        "ਅਨੁਪਾਤ ਕਿਹੜੀ ਚੀਜ਼ ਤੈਅ ਕਰਦੀ ਹੈ?",
        "ਇੱਕ ਸੰਖਿਆ ਸਾਹਮਣੇ ਵਾਲੀ ਤਸਵੀਰ ਨਾਲ ਸਫ਼ਰ ਕਰਦੀ ਹੈ: ਐਲਫ਼ਾ।",
        "ਐਲਫ਼ਾ ਜ਼ੀਰੋ ਤੋਂ ਇੱਕ ਤੱਕ ਚੱਲਦਾ ਹੈ।",
        "ਜ਼ੀਰੋ ਦਾ ਮਤਲਬ ਹੈ ਪਿਕਸਲ ਪੂਰੀ ਤਰ੍ਹਾਂ ਪਾਰਦਰਸ਼ੀ ਹੈ — ਇਸ ਦਾ ਕੁਝ ਵੀ ਅੰਤਿਮ ਤਸਵੀਰ ਤੱਕ ਨਹੀਂ ਪਹੁੰਚਦਾ।",
        "ਇੱਕ ਦਾ ਮਤਲਬ ਹੈ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਪਾਰਦਰਸ਼ੀ — ਇਹ ਆਪਣੇ ਪਿੱਛੇ ਵਾਲੀ ਚੀਜ਼ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਢੱਕਦਾ ਹੈ।",
        "ਅਤੇ ਵਿਚਕਾਰਲਾ ਸਭ ਕੁਝ ਅੰਸ਼ਿਕ ਹੈ: ਅੱਧਾ ਉੱਥੇ, ਚੌਥਾਈ ਉੱਥੇ।",
        "RGB ਦੱਸਦਾ ਹੈ ਕਿ ਪਿਕਸਲ ਕੀ ਹੈ।",
        "ਐਲਫ਼ਾ ਦੱਸਦਾ ਹੈ ਕਿ ਇਹ ਦਿਖਦਾ ਹੈ ਜਾਂ ਨਹੀਂ, ਅਤੇ ਕਿੰਨਾ।",
    ],
    [
        "ਐਲਫ਼ਾ ਇੱਕ ਪਾਰਦਰਸ਼ਤਾ ਡਾਇਲ ਤੋਂ ਵੱਧ ਹੈ।",
        "ਸ਼ੀਸ਼ਾ, ਧੂੰਆਂ ਅਤੇ ਪਰਛਾਵਾਂ ਸਖ਼ਤ ਕਿਨਾਰਿਆਂ ਵਾਲੀਆਂ ਸ਼ਕਲਾਂ ਨਹੀਂ ਹਨ, ਪਰ ਉਹ ਫਿਰ ਵੀ ਆਪਣੇ ਪਿੱਛੇ ਵਾਲੀ ਚੀਜ਼ ਦਾ ਕੁਝ ਹਿੱਸਾ ਲੰਘਣ ਦਿੰਦੇ ਹਨ ਅਤੇ ਆਪਣਾ ਕੁਝ ਹਿੱਸਾ ਜੋੜਦੇ ਹਨ।",
        "ਇੱਕੋ ਸੰਖਿਆ ਇਹ ਸਭ ਚਲਾਉਂਦੀ ਹੈ।",
        "ਪਿਕਸਲ ਦਾ ਰੰਗ ਦੱਸਦਾ ਹੈ ਕਿ ਇਹ ਕਿਹੜੀ ਰੋਸ਼ਨੀ ਚੁੱਕਦਾ ਹੈ: ਇੰਨਾ ਲਾਲ, ਇੰਨਾ ਹਰਾ, ਇੰਨਾ ਨੀਲਾ।",
        "ਐਲਫ਼ਾ ਇੱਕ ਚੌਥੀ ਸੰਖਿਆ ਹੈ, ਰੰਗ ਦੇ ਨਾਲ ਸੰਭਾਲੀ ਹੋਈ, ਅਤੇ ਇਹ ਇੱਕ ਵੱਖਰੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦਿੰਦੀ ਹੈ: ਇਸ ਪਿਕਸਲ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਅਸਲ ਵਿੱਚ ਉੱਥੇ ਹੈ?",
        "ਅੱਠ-ਬਿੱਟ ਫਾਈਲ ਵਿੱਚ ਉਸ ਪੈਮਾਨੇ ਦੇ ਦੋ ਸੌ ਛਪੰਜਾ ਕਦਮ ਹਨ, ਅਤੇ ਚਾਰੇ ਚੈਨਲ ਇੰਨੇ ਰੁਟੀਨ ਨਾਲ ਇਕੱਠੇ ਸਫ਼ਰ ਕਰਦੇ ਹਨ ਕਿ ਬੰਡਲ ਦਾ ਆਪਣਾ ਨਾਂ ਹੈ: RGBA, A ਰੰਗ ਦੇ ਪਿੱਛੇ ਸਵਾਰ।",
    ],
    [
        "ਫਿਲਮ ਕੰਪੋਜ਼ਿਟਰਾਂ ਨੇ ਇਹ ਰਿਕਾਰਡ ਕੰਪਿਊਟਰਾਂ ਤੋਂ ਪਹਿਲਾਂ ਰੱਖਿਆ ਸੀ: ਕੰਪੋਜ਼ਿਟ ਲਈ ਸ਼ੂਟ ਕੀਤਾ ਹਰ ਤੱਤ ਇੱਕ matte ਚੁੱਕਦਾ ਸੀ ਜੋ ਦੱਸਦਾ ਸੀ ਕਿ ਤੱਤ ਕਿੱਥੇ ਸੀ ਅਤੇ ਕਿੱਥੇ ਨਹੀਂ ਸੀ।",
        "ਐਲਫ਼ਾ ਉਹੀ matte ਹੈ, ਹਰ ਪਿਕਸਲ ਲਈ ਰੱਖਿਆ ਹੋਇਆ।",
        "ਐਲਫ਼ਾ ਚੈਨਲ ਉਨੀ ਸੱਤਰਵਿਆਂ ਦੇ ਅੰਤ ਵਿੱਚ, ਨਿਊ ਯਾਰਕ ਇੰਸਟੀਚਿਊਟ ਆਫ਼ ਟੈਕਨਾਲੋਜੀ ਦੀ ਕੰਪਿਊਟਰ ਗ੍ਰਾਫਿਕਸ ਲੈਬ ਵਿੱਚ, ਐਲਵੀ ਰੇ ਸਮਿਥ ਅਤੇ ਐਡ ਕੈਟਮਲ ਦੁਆਰਾ ਪੇਸ਼ ਕੀਤਾ ਗਿਆ ਸੀ।",
        "ਸਮਿਥ ਨੇ ਬਾਅਦ ਵਿੱਚ ਨਾਂ ਦੀ ਵਿਆਖਿਆ ਕੀਤੀ: ਕਲਾਸਿਕ ਇੰਟਰਪੋਲੇਸ਼ਨ ਫਾਰਮੂਲਾ ਮਿਸ਼ਰਣ ਨੂੰ ਯੂਨਾਨੀ ਅੱਖਰ ਐਲਫ਼ਾ ਨਾਲ ਲਿਖਦਾ ਹੈ — ਐਲਫ਼ਾ ਗੁਣਾ A, ਜੋੜ ਇੱਕ ਘਟਾਓ ਐਲਫ਼ਾ ਗੁਣਾ B।",
        "ਇੱਕ ਤਸਵੀਰ ਨੂੰ ਦੂਜੀ 'ਤੇ ਕੰਪੋਜ਼ ਕਰਨਾ ਬਿਲਕੁਲ ਉਹੀ ਇੰਟਰਪੋਲੇਸ਼ਨ ਹੈ — ਇਸ ਲਈ ਇਸ ਨੂੰ ਨਿਯੰਤਰਿਤ ਕਰਨ ਵਾਲਾ ਮੁੱਲ, ਪ੍ਰਤੀ ਪਿਕਸਲ ਸੰਭਾਲਿਆ, ਅੱਖਰ ਦਾ ਨਾਂ ਲੈ ਗਿਆ।",
        "ਉਨੀ ਚੁਰਾਸੀ ਵਿੱਚ, ਥਾਮਸ ਪੋਰਟਰ ਅਤੇ ਟੌਮ ਡਫ਼ ਨੇ ਵਿਚਾਰ ਨੂੰ ਇਸ ਦਾ ਪੂਰਾ ਅਲਜਬਰਾ ਦਿੱਤਾ — ਐਪੀਸੋਡ ਚੌਵੀ ਦਾ ਵਿਸ਼ਾ।",
        "ਪਰ ਉਸ ਅਲਜਬਰੇ ਵਿੱਚ ਸਭ ਕੁਝ ਇਸ ਇੱਕ ਸੰਖਿਆ 'ਤੇ ਖੜ੍ਹਾ ਹੈ: ਇੱਕ ਸੰਭਾਲਿਆ, ਪ੍ਰਤੀ-ਪਿਕਸਲ ਜਵਾਬ ਇਸ ਸਵਾਲ ਦਾ ਕਿ ਉੱਥੇ ਕਿੰਨਾ ਹੈ।",
    ],
    [
        "ਐਲਫ਼ਾ ਸਾਦਾ ਲੱਗਦਾ ਹੈ, ਅਤੇ ਮੁਸੀਬਤ ਇੱਕ ਚੋਣ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ ਜੋ ਇਹ ਤੁਹਾਨੂੰ ਕਰਨ ਲਈ ਮਜਬੂਰ ਕਰਦੀ ਹੈ।",
        "ਜਦੋਂ ਇੱਕ ਪਿਕਸਲ ਸਿਰਫ਼ ਅੱਧਾ ਉੱਥੇ ਹੁੰਦਾ ਹੈ ਅਤੇ ਇਸ ਦਾ ਰੰਗ ਹਰਾ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਰੰਗ ਚੈਨਲ ਬਿਲਕੁਲ ਕੀ ਰੱਖਦੇ ਹਨ?",
        "ਇੱਕ ਜਵਾਬ: ਖੁਦ ਰੰਗ, ਪੂਰੀ ਤਾਕਤ 'ਤੇ, ਐਲਫ਼ਾ ਵੱਖਰਾ ਰੱਖਿਆ ਹੋਇਆ — ਉਹ ਹਰਾ ਜੋ ਸਤਹ ਕੋਲ ਹੋਵੇਗਾ ਜੇ ਤੁਸੀਂ ਇਸ ਨੂੰ ਸਾਰਾ ਵੇਖ ਸਕੋ।",
        "ਇਸ ਨੂੰ ਸਟ੍ਰੇਟ ਐਲਫ਼ਾ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ PNG ਇਸ ਨੂੰ ਇਸੇ ਤਰ੍ਹਾਂ ਸੰਭਾਲਦਾ ਹੈ।",
        "ਦੂਜਾ ਜਵਾਬ: ਰੰਗ ਪਹਿਲਾਂ ਹੀ ਆਪਣੇ ਐਲਫ਼ਾ ਨਾਲ ਗੁਣਾ ਕੀਤਾ ਹੋਇਆ — ਅੱਧੀ-ਤਾਕਤ ਵਾਲਾ ਹਰਾ, ਕਿਉਂਕਿ ਇਸ ਦਾ ਸਿਰਫ਼ ਅੱਧ ਹੀ ਕਦੇ ਵੇਖਿਆ ਜਾਵੇਗਾ।",
        "ਇਹ ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਐਲਫ਼ਾ ਹੈ, ਅਤੇ ਪੂਰੇ ਉਦਯੋਗ ਇਸ ਦੀ ਬਜਾਏ ਇਸ ਤਰ੍ਹਾਂ ਸੰਭਾਲਦੇ ਹਨ।",
        "ਦੋਵੇਂ ਸ਼ੈਲਫ਼ 'ਤੇ ਇੱਕੋ ਜਿਹੇ ਦਿਖਦੇ ਹਨ ਅਤੇ ਹਿਸਾਬ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਵਿਹਾਰ ਕਰਦੇ ਹਨ — ਐਪੀਸੋਡ ਪੱਚੀ ਫਰਕ ਨੂੰ ਸਮਰਪਿਤ ਹੈ।",
        "ਜੇ ਹਰ ਪਿਕਸਲ ਜਾਣਦਾ ਹੈ ਕਿ ਇਸ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਉੱਥੇ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਪਰਤਾਂ ਨੂੰ ਕਿਸ ਕ੍ਰਮ ਵਿੱਚ ਢੇਰ ਕਰਦੇ ਹੋ?",
        "ਚਿੱਤਰਕਾਰਾਂ ਨੇ ਕੰਪਿਊਟਰਾਂ ਤੋਂ ਸਦੀਆਂ ਪਹਿਲਾਂ ਇਸ ਦਾ ਜਵਾਬ ਦਿੱਤਾ — ਅਤੇ ਅਗਲਾ ਐਪੀਸੋਡ ਉਨ੍ਹਾਂ ਦਾ ਤਰੀਕਾ ਉਧਾਰ ਲੈਂਦਾ ਹੈ।",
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
        with open(os.path.join(SUBS, f"alpha.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "alpha.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Blending: Two Pictures in One Pixel",
              2: "More Than a Transparency Dial",
              3: "A Name from an Interpolation",
              4: "One Number, Two Ways to Store It"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Alpha? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 20, 2026; tables refreshed Dec 23, 2026 for the restructure) — native-speaker review recommended before publishing.",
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
