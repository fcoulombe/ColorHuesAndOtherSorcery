"""Subtitles for the What is Lens Aberration? episode — What is Lens Aberration?

Created Dec 21, 2026, with the episode (Ep48 of the 108-episode order). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/lens-aberration.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/lens-aberration.en.studio.srt (English, pre-shifted by the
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
        'Les trois derniers épisodes parlaient de rayons qui se rencontrent en un point, comme si une lentille réelle pouvait y arriver.',
        'Elle ne le peut pas — pas exactement, pas pour tous — et ses ratés sont appelés aberrations.',
        "Commencez par le raté qui vit sur l'axe lui-même.",
        'Une surface sphérique est la courbe la plus facile à polir, mais pas la courbe qui focalise parfaitement.',
        "Les rayons du bord se dévient trop fortement et croisent l'axe plus près du verre ; les rayons du centre le croisent plus loin.",
        "Il n'existe aucun foyer unique — seulement un étirement de presque-foyer, et un point dessiné comme un disque avec un cœur brillant.",
        "C'est l'aberration sphérique, et c'est pourquoi les lentilles bien ordonnées des trois derniers épisodes étaient une fiction polie.",
        "Il existe un plan de moindre embarras, où le disque est le plus petit — mais le plus petit n'est pas un point.",
        "Il rétrécit quand vous fermez le diaphragme, parce que l'ouverture refuse les rayons du bord — pourquoi les lentilles deviennent plus nettes quand vous les fermez.",
    ],
    [
        'Le deuxième raté est celui que cette série existe pour remarquer : la lentille dévie ses couleurs de façon inégale.',
        "Le verre réfracte le bleu plus fortement que le rouge — la dispersion, la propriété qui permet à un prisme d'étaler la lumière blanche en un spectre.",
        'Une lentille est un empilement de lentilles, une par couleur, chacune avec sa distance focale : le bleu se focalise le plus près du verre, le rouge le plus loin.',
        "Faites la mise au point pour le vert, et les copies rouge et bleue s'étalent autour de lui.",
        "C'est l'aberration chromatique longitudinale, l'erreur de couleur le long de l'axe : la frange violette et verte sur une branche rétroéclairée.",
        'Elle a un jumeau latéral.',
        "La taille de l'image diffère selon la couleur, alors vers les coins, les copies d'un bord glissent et se séparent en franges : l'aberration chromatique latérale.",
        "Les deux échouent aussi différemment selon l'ouverture.",
        'Fermer le diaphragme peut enterrer le type longitudinal dans la profondeur de foyer.',
        'Le type latéral, il ne peut pas y toucher du tout.',
    ],
    [
        "Hors de l'axe, trois autres ratés arrivent, puis un sixième qui joue selon des règles différentes.",
        "La coma d'abord : un point hors axe devient une comète, pas un disque — tête brillante, éventail de lumière — parce que les anneaux de la lentille le grossissent différemment et empilent leurs copies de travers.",
        "L'astigmatisme ensuite : les lignes dans un sens se focalisent à une distance différente des lignes dans l'autre, alors une roue à rayons peut avoir ses rayons nets, ou son bord — jamais les deux.",
        "Puis la courbure de champ : l'image nette se courbe comme l'intérieur d'un bol peu profond, alors que votre capteur est un plan — faites la mise au point au centre et les coins se noient.",
        "Et la distorsion, l'intruse, ne floute rien.",
        "Le grossissement change à travers le cadre, alors les lignes droites se courbent — vers l'extérieur en distorsion en barillet, vers l'intérieur en coussinet.",
        "L'image reste nette.",
        "Elle ment simplement sur l'endroit où se trouvent les choses.",
        'Remarquez le motif : des maladies des bords.',
        "Sur l'axe, seules l'erreur sphérique et l'erreur chromatique vous atteignent ; hors axe, les trois grandissent à mesure que le sujet quitte le centre — une lentille honnête au milieu du cadre, menteuse à ses frontières.",
    ],
    [
        "Aucune lentille n'échappe à la liste.",
        'Les bonnes lentilles négocient — la négociation est le vrai art de la conception de lentilles.',
        'Fermer le diaphragme achète un soulagement des ratés géométriques, payé en lumière.',
        'Diviser un élément fort en plusieurs plus faibles répartit la déviation, alors chaque surface se trompe moins.',
        "Surtout, les éléments sont combinés pour que leurs erreurs s'annulent — la réponse promise à l'épisode 45.",
        "Associez un élément positif en crown avec un négatif plus faible en flint — la dispersion féroce du flint défait l'erreur de couleur du crown tout en ne cédant qu'une partie de son pouvoir de collecte : deux couleurs arrivent à un foyer.",
        "C'est le doublet achromatique, qui a rendu possibles les télescopes — et les objectifs d'appareil photo.",
        'Même le doublet laisse un résidu : les couleurs entre les deux choisies se focalisent un cheveu à côté — le spectre secondaire.',
        "Exigez plus — trois couleurs à un foyer — et il vous faut du verre à faible dispersion, plus d'éléments : l'apochromat, à des prix d'apochromat.",
        'Chaque lentille que vous posséderez jamais est un traité entre ces erreurs, signé dans le verre.',
    ],
]


ES = [
    [
        'Los últimos tres episodios hablaron de rayos que se encuentran en un punto como si una lente real pudiera lograrlo.',
        'No puede — no exactamente, no todos — y sus fallos se llaman aberraciones.',
        'Empieza con el fallo que vive en el propio eje.',
        'Una superficie esférica es la curva más fácil de pulir, pero no la curva que enfoca perfectamente.',
        'Los rayos del borde se desvían demasiado fuerte y cruzan el eje más cerca del cristal; los rayos del centro lo cruzan más lejos.',
        'No existe un único foco — solo un tramo de casi-foco, y un punto dibujado como un disco con un corazón brillante.',
        'Eso es la aberración esférica, y es por eso que las lentes ordenadas de los últimos tres episodios eran una ficción cortés.',
        'Existe un plano de menor vergüenza, donde el disco es más pequeño — pero lo más pequeño no es un punto.',
        'Se encoge cuando cierras el diafragma, porque la apertura rechaza los rayos del borde — por qué las lentes se vuelven más nítidas cuando las cierras.',
    ],
    [
        'El segundo fallo es el que esta serie existe para notar: la lente desvía sus colores de forma desigual.',
        'El cristal refracta el azul más fuerte que el rojo — dispersión, la propiedad que permite a un prisma desplegar la luz blanca en un espectro.',
        'Una lente es una pila de lentes, una por color, cada una con su distancia focal: el azul se enfoca más cerca del cristal, el rojo más lejos.',
        'Enfoca para el verde, y las copias roja y azul se emborronan a su alrededor.',
        'Eso es la aberración cromática longitudinal, error de color a lo largo del eje: la franja púrpura y verde en una rama a contraluz.',
        'Tiene un gemelo lateral.',
        'El tamaño de la imagen difiere según el color, así que hacia las esquinas, las copias de un borde se separan en franjas: aberración cromática lateral.',
        'Las dos también fallan de forma diferente con la apertura.',
        'Cerrar el diafragma puede enterrar la de tipo longitudinal dentro de la profundidad de foco.',
        'A la de tipo lateral no puede tocarla en absoluto.',
    ],
    [
        'Fuera del eje, llegan tres fallos más, luego un sexto que juega con reglas diferentes.',
        'Coma primero: un punto fuera del eje se convierte en un cometa, no en un disco — cabeza brillante, abanico de luz — porque diferentes anillos de la lente lo amplían de forma diferente y apilan sus copias torcidas.',
        'Astigmatismo después: las líneas en una dirección se enfocan a una distancia diferente de las líneas en la otra, así que una rueda de radios puede tener sus radios nítidos, o su borde — nunca ambos.',
        'Luego curvatura de campo: la imagen nítida se curva como el interior de un cuenco poco profundo, mientras tu sensor es un plano — enfoca el centro y las esquinas nadan.',
        'Y la distorsión, la extraña, no emborrona nada.',
        'La ampliación cambia a través del encuadre, así que las líneas rectas se curvan — hacia fuera en distorsión de barril, hacia dentro en distorsión de cojín.',
        'La imagen se mantiene nítida.',
        'Simplemente miente sobre dónde están las cosas.',
        'Fíjate en el patrón: enfermedades de los bordes.',
        'En el eje, solo el error esférico y el cromático te alcanzan; fuera del eje, los tres crecen a medida que el sujeto abandona el centro — una lente honesta en el medio de su encuadre, mentirosa en sus bordes.',
    ],
    [
        'Ninguna lente escapa de la lista.',
        'Las buenas lentes negocian — la negociación es el verdadero oficio del diseño de lentes.',
        'Cerrar el diafragma compra alivio de los fallos geométricos, pagado en luz.',
        'Dividir un elemento fuerte en varios más débiles reparte la desviación, así que cada superficie se equivoca menos.',
        'Sobre todo, los elementos se combinan para que sus errores se cancelen — la respuesta prometida en el episodio 45.',
        'Une un elemento positivo de crown con un negativo más débil de flint — la dispersión feroz del flint deshace el error de color del crown cediendo solo parte de su poder de captación: dos colores llegan a un foco.',
        'Eso es el doblete acromático, que hizo posibles los telescopios — y los objetivos de cámara.',
        'Incluso el doblete deja un residuo: los colores entre los dos elegidos se enfocan un pelo fuera — el espectro secundario.',
        'Exige más — tres colores en un foco — y necesitas cristal de baja dispersión, más elementos: el apocromato, a precios de apocromato.',
        'Cada lente que alguna vez tendrás es un tratado entre estos errores, firmado en cristal.',
    ],
]


IT = [
    [
        'Gli ultimi tre episodi parlavano di raggi che si incontrano in un punto come se una lente reale potesse riuscirci.',
        'Non può — non esattamente, non tutti — e i suoi errori sono chiamati aberrazioni.',
        "Inizia con l'errore che vive sull'asse stesso.",
        'Una superficie sferica è la curva più facile da molare, ma non la curva che mette a fuoco perfettamente.',
        "I raggi del bordo sono piegati troppo fortemente e incrociano l'asse più vicino al vetro; i raggi del centro lo incrociano più lontano.",
        'Non esiste un unico fuoco — solo un tratto di quasi-fuoco, e un punto disegnato come un disco con un cuore luminoso.',
        "Quella è l'aberrazione sferica, ed è per questo che le lenti ordinate degli ultimi tre episodi erano una finzione cortese.",
        'Esiste un piano di minor imbarazzo, dove il disco è più piccolo — ma più piccolo non è un punto.',
        "Si restringe quando chiudi il diaframma, perché l'apertura rifiuta i raggi del bordo — perché le lenti diventano più nitide quando le chiudi.",
    ],
    [
        'Il secondo errore è quello che questa serie esiste per notare: la lente piega i suoi colori in modo diseguale.',
        'Il vetro rifrange il blu più fortemente del rosso — dispersione, la proprietà che permette a un prisma di aprire la luce bianca in uno spettro.',
        'Una lente è una pila di lenti, una per colore, ognuna con la sua lunghezza focale: il blu arriva a fuoco più vicino al vetro, il rosso più lontano.',
        'Metti a fuoco per il verde, e le copie rossa e blu si spalmano intorno a esso.',
        "Quella è l'aberrazione cromatica longitudinale, errore di colore lungo l'asse: la frangia viola e verde su un ramo in controluce.",
        'Ha un gemello laterale.',
        "La dimensione dell'immagine differisce per colore, così verso gli angoli, le copie di un bordo si separano in frange: aberrazione cromatica laterale.",
        "Le due falliscono anche in modo diverso con l'apertura.",
        'Chiudere il diaframma può seppellire il tipo longitudinale dentro la profondità di fuoco.',
        'Il tipo laterale non può toccarlo affatto.',
    ],
    [
        "Fuori dall'asse, arrivano altri tre errori, poi un sesto che gioca con regole diverse.",
        'Coma per prima: un punto fuori asse diventa una cometa, non un disco — testa luminosa, ventaglio di luce — perché anelli diversi della lente lo ingrandiscono in modo diverso e impilano le copie storte.',
        "Astigmatismo dopo: le linee in una direzione si focalizzano a una distanza diversa dalle linee nell'altra, così una ruota a raggi può avere i suoi raggi nitidi, o il suo bordo — mai entrambi.",
        "Poi curvatura di campo: l'immagine nitida si curva come l'interno di una ciotola poco profonda, mentre il tuo sensore è un piano — metti a fuoco il centro e gli angoli nuotano.",
        'E la distorsione, la strana, non sfoca nulla.',
        "L'ingrandimento cambia attraverso l'inquadratura, così le linee dritte si incurvano — verso l'esterno nella distorsione a barilotto, verso l'interno nella distorsione a cuscino.",
        "L'immagine resta nitida.",
        'Sta semplicemente mentendo su dove sono le cose.',
        'Nota lo schema: malattie dei bordi.',
        "Sull'asse, solo l'errore sferico e cromatico ti raggiungono; fuori asse, i tre crescono man mano che il soggetto lascia il centro — una lente onesta nel mezzo della sua inquadratura, bugiarda ai suoi confini.",
    ],
    [
        'Nessuna lente sfugge alla lista.',
        'Le buone lenti negoziano — la negoziazione è il vero mestiere della progettazione delle lenti.',
        'Chiudere il diaframma compra sollievo dagli errori geometrici, pagato in luce.',
        'Dividere un elemento forte in diversi più deboli distribuisce la piegatura, così ogni superficie sbaglia meno.',
        "Soprattutto, gli elementi sono combinati in modo che i loro errori si cancellino — la risposta promessa nell'episodio 45.",
        "Accoppia un elemento positivo di crown con un negativo più debole di flint — la dispersione feroce del flint annulla l'errore di colore del crown cedendo solo parte del suo potere di raccolta: due colori arrivano a un fuoco.",
        'Quello è il doppietto acromatico, che ha reso possibili i telescopi — e gli obiettivi fotografici.',
        'Anche il doppietto lascia un residuo: i colori tra i due scelti mettono a fuoco un pelo fuori — lo spettro secondario.',
        "Pretendi di più — tre colori a un fuoco — e hai bisogno di vetro a bassa dispersione, più elementi: l'apocromato, a prezzi da apocromato.",
        'Ogni lente che possiederai mai è un trattato tra questi errori, firmato nel vetro.',
    ],
]


PT_BR = [
    [
        'Os últimos três episódios falaram de raios que se encontram em um ponto como se uma lente real pudesse conseguir isso.',
        'Ela não pode — não exatamente, não todos — e seus erros são chamados de aberrações.',
        'Comece com o erro que vive no próprio eixo.',
        'Uma superfície esférica é a curva mais fácil do mundo de polir, mas não é a curva que focaliza perfeitamente.',
        'Os raios da borda são desviados com força demais e cruzam o eixo mais perto do vidro; os raios do centro o cruzam mais longe.',
        'Não existe um foco único — apenas um trecho de quase-foco, e um ponto desenhado como um disco com um coração brilhante.',
        'Isso é a aberração esférica, e é por isso que as lentes arrumadas dos últimos três episódios eram uma ficção educada.',
        'Existe um plano de menor constrangimento, onde o disco é menor — mas menor não é um ponto.',
        'Ele encolhe quando você fecha o diafragma, porque a abertura recusa os raios da borda — por que as lentes ficam mais nítidas quando você as fecha.',
    ],
    [
        'O segundo erro é aquele que esta série existe para notar: a lente desvia suas cores de forma desigual.',
        'O vidro refrata o azul mais fortemente do que o vermelho — dispersão, a propriedade que permite a um prisma abrir a luz branca em um espectro.',
        'Uma lente é uma pilha de lentes, uma por cor, cada uma com sua distância focal: o azul entra em foco mais perto do vidro, o vermelho mais longe.',
        'Focalize para o verde, e as cópias vermelha e azul se borram ao redor dele.',
        'Isso é a aberração cromática longitudinal, erro de cor ao longo do eixo: a franja roxa e verde em um galho contraluz.',
        'Ela tem um gêmeo lateral.',
        'O tamanho da imagem difere por cor, então em direção aos cantos, as cópias de uma borda se afastam em franjas: aberração cromática lateral.',
        'As duas também falham de forma diferente com a abertura.',
        'Fechar o diafragma pode enterrar o tipo longitudinal dentro da profundidade de foco.',
        'O tipo lateral ele não pode tocar de jeito nenhum.',
    ],
    [
        'Para fora do eixo, chegam mais três erros, depois um sexto que joga com regras diferentes.',
        'Coma primeiro: um ponto fora do eixo se torna um cometa, não um disco — cabeça brilhante, leque de luz — porque anéis diferentes da lente o ampliam de forma diferente e empilham cópias tortas.',
        'Astigmatismo em seguida: linhas em uma direção focalizam a uma distância diferente das linhas na outra, então uma roda com raios pode ter seus raios nítidos, ou sua borda — nunca os dois.',
        'Depois curvatura de campo: a imagem nítida se curva como o interior de uma tigela rasa, enquanto seu sensor é um plano — focalize o centro e os cantos nadam.',
        'E a distorção, a estranha, não borra nada.',
        'A ampliação muda através do quadro, então linhas retas se curvam — para fora na distorção de barril, para dentro na distorção de almofada.',
        'A imagem continua nítida.',
        'Ela está simplesmente mentindo sobre onde as coisas estão.',
        'Note o padrão: doenças das bordas.',
        'No eixo, apenas o erro esférico e o cromático alcançam você; fora do eixo, os três crescem à medida que o assunto sai do centro — uma lente honesta no meio do seu quadro, mentirosa nas suas bordas.',
    ],
    [
        'Nenhuma lente escapa da lista.',
        'Lentes boas negociam — a negociação é o verdadeiro ofício do projeto de lentes.',
        'Fechar o diafragma compra alívio dos erros geométricos, pago em luz.',
        'Dividir um elemento forte em vários mais fracos espalha o desvio, então cada superfície erra menos.',
        'Acima de tudo, os elementos são combinados para que seus erros se cancelem — a resposta prometida no episódio 45.',
        'Combine um elemento positivo de crown com um negativo mais fraco de flint — a dispersão feroz do flint desfaz o erro de cor do crown cedendo apenas parte do seu poder de captação: duas cores chegam a um foco.',
        'Isso é o dubleto acromático, que tornou possíveis os telescópios — e as objetivas de câmera.',
        'Mesmo o dubleto deixa um resíduo: as cores entre as duas escolhidas focalizam um fio fora — o espectro secundário.',
        'Exija mais — três cores em um foco — e você precisa de vidro de baixa dispersão, mais elementos: o apocromato, a preços de apocromato.',
        'Cada lente que você algum dia terá é um tratado entre esses erros, assinado em vidro.',
    ],
]


PT_PT = [
    [
        'Os últimos três episódios falaram de raios que se encontram num ponto, como se uma lente real pudesse fazê-lo.',
        'Não pode — não exactamente, nem todos — e os seus erros chamam-se aberrações.',
        'Começa pelo erro que vive no próprio eixo.',
        'Uma superfície esférica é a curva mais fácil do mundo de desbastar, mas não é a curva que foca na perfeição.',
        'Os raios da margem são dobrados com força a mais e cruzam o eixo mais perto do vidro; os raios do centro cruzam-no mais adiante.',
        'Não existe um foco único — apenas um trecho de quase-foco, e um ponto desenhado como um disco com um coração brilhante.',
        'Isso é a aberração esférica, e é por isso que as lentes arrumadinhas dos últimos três episódios eram uma ficção polida.',
        'Há um plano de menor embaraço, onde o disco é mais pequeno — mas mais pequeno não é um ponto.',
        'Ele encolhe quando fechas o diafragma, porque a abertura recusa os raios da margem — porque as lentes ficam mais nítidas quando as fechas.',
    ],
    [
        'O segundo erro é aquele que esta série existe para reparar: a lente dobra as suas cores de forma desigual.',
        'O vidro refracta o azul mais fortemente do que o vermelho — dispersão, a propriedade que permite a um prisma espalhar a luz branca num espectro.',
        'Uma lente é uma pilha de lentes, uma por cor, cada uma com a sua distância focal: o azul foca mais perto do vidro, o vermelho mais longe.',
        'Foca para o verde, e as cópias vermelha e azul esborratam-se à volta dele.',
        'Isso é a aberração cromática longitudinal, erro de cor ao longo do eixo: a franja roxa e verde num ramo em contraluz.',
        'Tem um gémeo lateral.',
        'O tamanho da imagem difere por cor, por isso, em direcção aos cantos, as cópias de uma aresta afastam-se em franjas: aberração cromática lateral.',
        'As duas também falham de forma diferente perante a abertura.',
        'Fechar o diafragma pode enterrar o tipo longitudinal dentro da profundidade de foco.',
        'Ao tipo lateral, não lhe pode tocar de todo.',
    ],
    [
        'Para fora do eixo, chegam mais três erros, depois um sexto que joga com regras diferentes.',
        'Coma, primeiro: um ponto fora do eixo torna-se um cometa, não um disco — cabeça brilhante, leque de luz — porque anéis diferentes da lente o ampliam de forma diferente e empilham cópias tortas.',
        'Astigmatismo, a seguir: linhas numa direcção focam a uma distância diferente das linhas na outra, por isso uma roda de raios pode ter os raios nítidos, ou o aro — nunca ambos.',
        'Depois, curvatura de campo: a imagem nítida curva-se como o interior de uma taça rasa, enquanto o teu sensor é um plano — foca o centro e os cantos nadam.',
        'E a distorção, a estranha, não desfoca nada.',
        'A ampliação muda ao longo do enquadramento, por isso as linhas rectas arqueiam — para fora na distorção em barril, para dentro na distorção em almofada.',
        'A imagem mantém-se nítida.',
        'Está simplesmente a mentir sobre onde estão as coisas.',
        'Repara no padrão: doenças das margens.',
        'No eixo, só o erro esférico e o cromático te atingem; fora do eixo, os três crescem à medida que o motivo sai do centro — uma lente honesta no meio do seu enquadramento, mentirosa nas suas margens.',
    ],
    [
        'Nenhuma lente escapa à lista.',
        'As boas lentes negoceiam — a negociação é o verdadeiro ofício da concepção de lentes.',
        'Fechar o diafragma compra alívio dos erros geométricos, pago em luz.',
        'Dividir um elemento forte em vários mais fracos espalha a dobra, por isso cada superfície erra menos.',
        'Acima de tudo, os elementos são combinados para que os seus erros se cancelem — a resposta prometida no episódio 45.',
        'Junta um elemento positivo de crown a um negativo mais fraco de flint — a dispersão feroz do flint desfaz o erro de cor do crown, cedendo apenas parte do seu poder de recolha: duas cores chegam a um foco.',
        'Esse é o dubleto acromático, que tornou possíveis os telescópios — e as objectivas de câmara.',
        'Mesmo o dubleto deixa um resíduo: as cores entre as duas escolhidas focam um fio ao lado — o espectro secundário.',
        'Exige mais — três cores num foco — e precisas de vidro de baixa dispersão, de mais elementos: o apocromato, a preços de apocromato.',
        'Cada lente que alguma vez terás é um tratado entre estes erros, assinado em vidro.',
    ],
]


ZH = [
    [
        '前三集谈到了光线汇聚于一点，就好像真实的镜头能做到那样。',
        '它做不到——不是精确地，不是全部——而它的错失就叫像差。',
        '先从存在于轴本身上的错失说起。',
        '球面是世界上最容易磨制的曲线，但它不是能完美聚焦的曲线。',
        '边缘的光线被弯折得太强，在离玻璃更近处穿过光轴；中心的光线则在更远处穿过。',
        '不存在单一的焦点——只有一段近似焦点，以及一个被画成带有明亮核心的圆盘的点。',
        '那就是球面像差，这也是为什么前三集里那些整齐的镜头是一种礼貌的虚构。',
        '有一个最不尴尬的平面，在那里圆盘最小——但最小并不是一个点。',
        '当你缩小光圈时它会变小，因为光圈拒绝边缘光线——这也是镜头在缩小时变得更锐利的原因。',
    ],
    [
        '第二个错失正是这个系列存在的意义所要留意的：镜头对它的颜色弯折得不相等。',
        '玻璃对蓝光的折射比红光更强——色散，这正是棱镜能把白光展开成光谱的性质。',
        '单个镜头是一叠镜头，每个颜色一个，每个都有自己的焦距：蓝色在离玻璃最近处聚焦，红色在最远处。',
        '为绿色对焦，红色和蓝色的副本就会在它周围模糊开来。',
        '那就是纵向色像差，沿着轴的颜色误差：逆光树枝上的紫色和绿色边纹。',
        '它有一个横向的孪生兄弟。',
        '图像的大小因颜色而不同，所以朝着画面的角落，一条边缘的副本会滑开成边纹：横向色像差。',
        '这两种在光圈下也以不同的方式失效。',
        '缩小光圈可以把纵向的那种埋进焦深里。',
        '横向的那种它完全碰不到。',
    ],
    [
        '离开轴线，又会出现三个错失，然后是第六个，它遵循不同的规则。',
        '先是彗形像差：一个离轴点变成彗星，而不是圆盘——明亮的头部，一扇光——因为镜头的不同环带以不同的方式放大它，并把副本歪斜地叠在一起。',
        '接下来是像散：沿一个方向的线条在一个距离聚焦，沿另一个方向的线条在另一个距离聚焦，所以一个辐条轮可以辐条锐利，或者轮缘——永远不能同时两者。',
        '然后是场曲：锐利的图像像一个浅碗的内侧一样弯曲，而你的传感器是一个平面——对焦中心，角落就会游移模糊。',
        '而畸变，这个异类，什么都不模糊。',
        '放大率在整个画面中变化，所以直线会弯曲——在桶形畸变中向外，在枕形畸变中向内。',
        '画面依然锐利。',
        '它只是在撒谎，谎报东西在哪里。',
        '注意这个规律：边缘的疾病。',
        '在轴上，只有球面误差和色误差能影响到你；离轴的那三个随着主体离开中心而增长——一个在画面中间诚实的镜头，在边缘撒谎。',
    ],
    [
        '没有镜头能逃过这个清单。',
        '好镜头会协商——协商正是镜头设计的真正技艺。',
        '缩小光圈以光线为代价，换来几何错失的缓解。',
        '把一个强元件拆成几个较弱的元件，可以把弯折分散开来，所以每个表面出错更少。',
        '最重要的是，元件被组合起来，使它们的误差相互抵消——这就是第 45 集承诺的答案。',
        '将一个冕玻璃正元件与一个较弱的火石玻璃负元件配对——火石玻璃强烈的色散消除冕玻璃的颜色误差，同时只放弃它聚光能力的一部分：两种颜色被带到一个焦点。',
        '这就是消色差双合透镜，它使望远镜成为可能——以及相机镜头。',
        '即使是双合透镜也会留下残余：所选两种颜色之间的颜色会偏离一点点聚焦——二级光谱。',
        '要求更多——三种颜色在一个焦点——你就需要低色散玻璃，更多元件：复消色差透镜，以复消色差透镜的价格出售。',
        '你将来拥有的每一个镜头，都是这些误差之间的一份条约，用玻璃签署。',
    ],
]


PA = [
    [
        "ਪਿਛਲੇ ਤਿੰਨ ਐਪੀਸੋਡਾਂ ਨੇ ਕਿਰਨਾਂ ਦੇ ਇੱਕ ਬਿੰਦੂ 'ਤੇ ਮਿਲਣ ਦੀ ਗੱਲ ਕੀਤੀ, ਜਿਵੇਂ ਕੋਈ ਅਸਲੀ ਲੈਂਜ਼ ਇਹ ਕਰ ਸਕਦਾ ਹੋਵੇ।",
        'ਇਹ ਨਹੀਂ ਕਰ ਸਕਦਾ — ਬਿਲਕੁਲ ਠੀਕ ਨਹੀਂ, ਸਾਰੀਆਂ ਨਹੀਂ — ਅਤੇ ਇਸ ਦੀਆਂ ਖੁੰਝਾਂ ਨੂੰ ਵਿਗਾੜ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।',
        "ਉਸ ਖੁੰਝ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ ਜੋ ਧੁਰੇ 'ਤੇ ਹੀ ਰਹਿੰਦੀ ਹੈ।",
        "ਗੋਲਾਕਾਰ ਸਤ੍ਹਾ ਦੁਨੀਆ ਵਿੱਚ ਪੀਸਣ ਲਈ ਸਭ ਤੋਂ ਸੌਖੀ ਵਕਰ ਹੈ, ਪਰ ਇਹ ਉਹ ਵਕਰ ਨਹੀਂ ਹੈ ਜੋ ਸੰਪੂਰਨ ਤੌਰ 'ਤੇ ਫੋਕਸ ਕਰਦੀ ਹੈ।",
        'ਕਿਨਾਰੇ ਵਾਲੀਆਂ ਕਿਰਨਾਂ ਬਹੁਤ ਜ਼ਿਆਦਾ ਮੋੜੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਅਤੇ ਧੁਰੇ ਨੂੰ ਸ਼ੀਸ਼ੇ ਦੇ ਨੇੜੇ ਪਾਰ ਕਰਦੀਆਂ ਹਨ; ਕੇਂਦਰ ਵਾਲੀਆਂ ਕਿਰਨਾਂ ਇਸ ਨੂੰ ਹੋਰ ਦੂਰ ਪਾਰ ਕਰਦੀਆਂ ਹਨ।',
        'ਕੋਈ ਇਕੱਲਾ ਫੋਕਸ ਮੌਜੂਦ ਨਹੀਂ ਹੈ — ਸਿਰਫ਼ ਲਗਭਗ-ਫੋਕਸ ਦਾ ਇੱਕ ਫੈਲਾਅ ਹੈ, ਅਤੇ ਰੋਸ਼ਨੀ ਦਾ ਇੱਕ ਬਿੰਦੂ ਇੱਕ ਚਮਕਦਾਰ ਦਿਲ ਵਾਲੀ ਡਿਸਕ ਵਜੋਂ ਖਿੱਚਿਆ ਗਿਆ ਹੈ।',
        'ਇਹ ਸਫੀਰੀਕਲ ਅਬੈਰੇਸ਼ਨ ਹੈ, ਅਤੇ ਇਸੇ ਲਈ ਪਿਛਲੇ ਤਿੰਨ ਐਪੀਸੋਡਾਂ ਦੇ ਸਾਫ਼-ਸੁਥਰੇ ਲੈਂਜ਼ ਇੱਕ ਸਲੀਕੇਦਾਰ ਕਲਪਨਾ ਸਨ।',
        'ਇੱਕ ਘੱਟ ਤੋਂ ਘੱਟ ਸ਼ਰਮਿੰਦਗੀ ਵਾਲਾ ਤਲ ਮੌਜੂਦ ਹੈ, ਜਿੱਥੇ ਡਿਸਕ ਸਭ ਤੋਂ ਛੋਟੀ ਹੈ — ਪਰ ਸਭ ਤੋਂ ਛੋਟੀ ਇੱਕ ਬਿੰਦੂ ਨਹੀਂ ਹੈ।',
        "ਇਹ ਸੁੰਗੜਦੀ ਹੈ ਜਦੋਂ ਤੁਸੀਂ ਅਪਰਚਰ ਬੰਦ ਕਰਦੇ ਹੋ, ਕਿਉਂਕਿ ਅਪਰਚਰ ਕਿਨਾਰੇ ਵਾਲੀਆਂ ਕਿਰਨਾਂ ਨੂੰ ਇਨਕਾਰ ਕਰਦਾ ਹੈ — ਕਿਉਂ ਲੈਂਜ਼ ਬੰਦ ਕਰਨ 'ਤੇ ਤਿੱਖੇ ਹੋ ਜਾਂਦੇ ਹਨ।",
    ],
    [
        "ਦੂਜੀ ਖੁੰਝ ਉਹ ਹੈ ਜਿਸ ਨੂੰ ਦੇਖਣ ਲਈ ਇਹ ਲੜੀ ਮੌਜੂਦ ਹੈ: ਲੈਂਜ਼ ਆਪਣੇ ਰੰਗਾਂ ਨੂੰ ਅਸਮਾਨ ਤੌਰ 'ਤੇ ਮੋੜਦਾ ਹੈ।",
        'ਸ਼ੀਸ਼ਾ ਨੀਲੀ ਰੋਸ਼ਨੀ ਨੂੰ ਲਾਲ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਮਜ਼ਬੂਤੀ ਨਾਲ ਮੋੜਦਾ ਹੈ — ਡਿਸਪਰਸ਼ਨ, ਉਹੀ ਗੁਣ ਜੋ ਪ੍ਰਿਜ਼ਮ ਨੂੰ ਚਿੱਟੀ ਰੋਸ਼ਨੀ ਨੂੰ ਇੱਕ ਸਪੈਕਟ੍ਰਮ ਵਿੱਚ ਫੈਲਾਉਣ ਦਿੰਦਾ ਹੈ।',
        "ਇੱਕ ਇਕੱਲਾ ਲੈਂਜ਼ ਲੈਂਜ਼ਾਂ ਦਾ ਇੱਕ ਢੇਰ ਹੈ, ਹਰ ਰੰਗ ਲਈ ਇੱਕ, ਹਰ ਇੱਕ ਦੀ ਆਪਣੀ ਫੋਕਲ ਲੰਬਾਈ ਹੈ: ਨੀਲਾ ਸ਼ੀਸ਼ੇ ਦੇ ਸਭ ਤੋਂ ਨੇੜੇ ਫੋਕਸ 'ਤੇ ਆਉਂਦਾ ਹੈ, ਲਾਲ ਸਭ ਤੋਂ ਦੂਰ।",
        'ਹਰੇ ਲਈ ਫੋਕਸ ਕਰੋ, ਅਤੇ ਲਾਲ ਅਤੇ ਨੀਲੀਆਂ ਕਾਪੀਆਂ ਇਸ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਧੁੰਦਲੀਆਂ ਹੋ ਜਾਂਦੀਆਂ ਹਨ।',
        "ਇਹ ਲੌਂਗੀਟਿਊਡੀਨਲ ਕ੍ਰੋਮੈਟਿਕ ਅਬੈਰੇਸ਼ਨ ਹੈ, ਧੁਰੇ ਦੇ ਨਾਲ ਰੰਗ ਦੀ ਗਲਤੀ: ਪਿੱਛੇ ਤੋਂ ਰੋਸ਼ਨੀ ਵਾਲੀ ਟਾਹਣੀ 'ਤੇ ਜਾਮਨੀ ਅਤੇ ਹਰੀ ਝਾਲਰ।",
        'ਇਸ ਦਾ ਇੱਕ ਪਾਸੇ ਵਾਲਾ ਜੁੜਵਾਂ ਹੈ।',
        'ਤਸਵੀਰ ਦਾ ਆਕਾਰ ਰੰਗ ਦੇ ਹਿਸਾਬ ਨਾਲ ਵੱਖਰਾ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਕੋਨਿਆਂ ਵੱਲ ਇੱਕ ਕਿਨਾਰੇ ਦੀਆਂ ਕਾਪੀਆਂ ਝਾਲਰਾਂ ਵਿੱਚ ਵੱਖ ਹੋ ਜਾਂਦੀਆਂ ਹਨ: ਲੈਟਰਲ ਕ੍ਰੋਮੈਟਿਕ ਅਬੈਰੇਸ਼ਨ।',
        'ਦੋਵੇਂ ਅਪਰਚਰ ਹੇਠ ਵੀ ਵੱਖਰੇ ਤਰੀਕੇ ਨਾਲ ਅਸਫਲ ਹੁੰਦੀਆਂ ਹਨ।',
        'ਅਪਰਚਰ ਬੰਦ ਕਰਨਾ ਲੌਂਗੀਟਿਊਡੀਨਲ ਕਿਸਮ ਨੂੰ ਫੋਕਸ ਦੀ ਡੂੰਘਾਈ ਅੰਦਰ ਦੱਬ ਸਕਦਾ ਹੈ।',
        'ਲੈਟਰਲ ਕਿਸਮ ਨੂੰ ਇਹ ਬਿਲਕੁਲ ਛੂਹ ਨਹੀਂ ਸਕਦਾ।',
    ],
    [
        'ਧੁਰੇ ਤੋਂ ਬਾਹਰ, ਤਿੰਨ ਹੋਰ ਖੁੰਝਾਂ ਆਉਂਦੀਆਂ ਹਨ, ਫਿਰ ਇੱਕ ਛੇਵੀਂ ਜੋ ਵੱਖਰੇ ਨਿਯਮਾਂ ਨਾਲ ਖੇਡਦੀ ਹੈ।',
        'ਪਹਿਲਾਂ ਕੋਮਾ: ਇੱਕ ਧੁਰੇ ਤੋਂ ਬਾਹਰਲਾ ਬਿੰਦੂ ਇੱਕ ਧੂਮਕੇਤੂ ਬਣ ਜਾਂਦਾ ਹੈ, ਡਿਸਕ ਨਹੀਂ — ਚਮਕਦਾਰ ਸਿਰ, ਰੋਸ਼ਨੀ ਦਾ ਪੱਖਾ — ਕਿਉਂਕਿ ਲੈਂਜ਼ ਦੇ ਵੱਖ-ਵੱਖ ਛੱਲੇ ਇਸਨੂੰ ਵੱਖਰੇ ਤਰੀਕੇ ਨਾਲ ਵੱਡਾ ਕਰਦੇ ਹਨ ਅਤੇ ਕਾਪੀਆਂ ਨੂੰ ਟੇਢਾ ਢੇਰ ਕਰਦੇ ਹਨ।',
        "ਅਗਲਾ ਅਸਟਿਗਮੈਟਿਜ਼ਮ: ਇੱਕ ਦਿਸ਼ਾ ਵਿੱਚ ਲਾਈਨਾਂ ਦੂਜੀ ਦਿਸ਼ਾ ਵਿੱਚ ਲਾਈਨਾਂ ਤੋਂ ਵੱਖਰੀ ਦੂਰੀ 'ਤੇ ਫੋਕਸ ਹੁੰਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਇੱਕ ਤੀਲੀਆਂ ਵਾਲਾ ਪਹੀਆ ਆਪਣੀਆਂ ਤੀਲੀਆਂ ਤਿੱਖੀਆਂ ਰੱਖ ਸਕਦਾ ਹੈ, ਜਾਂ ਆਪਣਾ ਕਿਨਾਰਾ — ਕਦੇ ਵੀ ਦੋਵੇਂ ਨਹੀਂ।",
        'ਫਿਰ ਫੀਲਡ ਕਰਵੇਚਰ: ਤਿੱਖੀ ਤਸਵੀਰ ਇੱਕ ਘੱਟ ਡੂੰਘੇ ਕਟੋਰੇ ਦੇ ਅੰਦਰ ਵਾਂਗ ਵਕਰੀ ਹੈ, ਜਦੋਂ ਕਿ ਤੁਹਾਡਾ ਸੈਂਸਰ ਇੱਕ ਤਲ ਹੈ — ਕੇਂਦਰ ਨੂੰ ਫੋਕਸ ਕਰੋ ਅਤੇ ਕੋਨੇ ਤੈਰਦੇ ਹਨ।',
        'ਅਤੇ ਡਿਸਟੌਰਸ਼ਨ, ਅਜੀਬ ਇੱਕ, ਕੁਝ ਵੀ ਧੁੰਦਲਾ ਨਹੀਂ ਕਰਦੀ।',
        'ਵੱਡਾਪਣ ਫਰੇਮ ਭਰ ਵਿੱਚ ਬਦਲਦਾ ਹੈ, ਇਸ ਲਈ ਸਿੱਧੀਆਂ ਲਾਈਨਾਂ ਝੁਕਦੀਆਂ ਹਨ — ਬੈਰਲ ਡਿਸਟੌਰਸ਼ਨ ਵਿੱਚ ਬਾਹਰ ਵੱਲ, ਪਿੰਨਕੁਸ਼ਨ ਵਿੱਚ ਅੰਦਰ ਵੱਲ।',
        'ਤਸਵੀਰ ਤਿੱਖੀ ਰਹਿੰਦੀ ਹੈ।',
        'ਇਹ ਸਿਰਫ਼ ਝੂਠ ਬੋਲ ਰਹੀ ਹੈ ਕਿ ਚੀਜ਼ਾਂ ਕਿੱਥੇ ਹਨ।',
        'ਪੈਟਰਨ ਵੱਲ ਧਿਆਨ ਦਿਓ: ਕਿਨਾਰਿਆਂ ਦੀਆਂ ਬਿਮਾਰੀਆਂ।',
        "ਧੁਰੇ 'ਤੇ, ਸਿਰਫ਼ ਸਫੀਰੀਕਲ ਅਤੇ ਕ੍ਰੋਮੈਟਿਕ ਗਲਤੀ ਤੁਹਾਡੇ ਤੱਕ ਪਹੁੰਚ ਸਕਦੀ ਹੈ; ਧੁਰੇ ਤੋਂ ਬਾਹਰਲੀਆਂ ਤਿੰਨ ਉਦੋਂ ਵਧਦੀਆਂ ਹਨ ਜਦੋਂ ਵਿਸ਼ਾ ਕੇਂਦਰ ਨੂੰ ਛੱਡਦਾ ਹੈ — ਇੱਕ ਲੈਂਜ਼ ਆਪਣੇ ਫਰੇਮ ਦੇ ਵਿਚਕਾਰ ਇਮਾਨਦਾਰ, ਆਪਣੀਆਂ ਹੱਦਾਂ 'ਤੇ ਝੂਠਾ।",
    ],
    [
        'ਕੋਈ ਵੀ ਲੈਂਜ਼ ਸੂਚੀ ਤੋਂ ਬਚ ਨਹੀਂ ਸਕਦਾ।',
        'ਚੰਗੇ ਲੈਂਜ਼ ਗੱਲਬਾਤ ਕਰਦੇ ਹਨ — ਗੱਲਬਾਤ ਹੀ ਲੈਂਜ਼ ਡਿਜ਼ਾਈਨ ਦੀ ਅਸਲੀ ਕਲਾ ਹੈ।',
        "ਅਪਰਚਰ ਬੰਦ ਕਰਨਾ ਰੋਸ਼ਨੀ ਦੀ ਕੀਮਤ 'ਤੇ ਜਿਓਮੈਟ੍ਰਿਕ ਖੁੰਝਾਂ ਤੋਂ ਰਾਹਤ ਖਰੀਦਦਾ ਹੈ।",
        'ਇੱਕ ਮਜ਼ਬੂਤ ਤੱਤ ਨੂੰ ਕਈ ਕਮਜ਼ੋਰ ਤੱਤਾਂ ਵਿੱਚ ਵੰਡਣਾ ਮੋੜ ਨੂੰ ਫੈਲਾ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਹਰ ਸਤ੍ਹਾ ਘੱਟ ਗਲਤੀ ਕਰਦੀ ਹੈ।',
        'ਅਤੇ ਸਭ ਤੋਂ ਵੱਧ, ਤੱਤਾਂ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਜੋੜਿਆ ਜਾਂਦਾ ਹੈ ਕਿ ਉਨ੍ਹਾਂ ਦੀਆਂ ਗਲਤੀਆਂ ਰੱਦ ਹੋ ਜਾਣ — ਜੋ ਉਹ ਜਵਾਬ ਹੈ ਜਿਸ ਦਾ ਵਾਅਦਾ ਐਪੀਸੋਡ 45 ਵਿੱਚ ਕੀਤਾ ਗਿਆ ਸੀ।',
        "ਕ੍ਰਾਊਨ ਗਲਾਸ ਦੇ ਇੱਕ ਸਕਾਰਾਤਮਕ ਤੱਤ ਨੂੰ ਫਲਿੰਟ ਦੇ ਇੱਕ ਕਮਜ਼ੋਰ ਨਕਾਰਾਤਮਕ ਤੱਤ ਨਾਲ ਜੋੜੋ — ਫਲਿੰਟ ਦੀ ਤੀਬਰ ਡਿਸਪਰਸ਼ਨ ਕ੍ਰਾਊਨ ਦੀ ਰੰਗ ਗਲਤੀ ਨੂੰ ਮਿਟਾ ਦਿੰਦੀ ਹੈ, ਜਦੋਂ ਕਿ ਆਪਣੀ ਇਕੱਠ ਕਰਨ ਦੀ ਸ਼ਕਤੀ ਦਾ ਸਿਰਫ਼ ਇੱਕ ਹਿੱਸਾ ਹੀ ਛੱਡਦਾ ਹੈ: ਦੋ ਰੰਗ ਇੱਕ ਸਾਂਝੇ ਫੋਕਸ 'ਤੇ ਲਿਆਂਦੇ ਜਾਂਦੇ ਹਨ।",
        'ਉਹ ਅਕ੍ਰੋਮੈਟਿਕ ਡਬਲੈਟ ਹੈ, ਜਿਸ ਨੇ ਟੈਲੀਸਕੋਪ ਸੰਭਵ ਬਣਾਏ — ਅਤੇ ਕੈਮਰਾ ਲੈਂਜ਼।',
        'ਡਬਲੈਟ ਵੀ ਇੱਕ ਰਹਿੰਦ-ਖੂੰਹਦ ਛੱਡਦਾ ਹੈ: ਚੁਣੇ ਗਏ ਦੋ ਰੰਗਾਂ ਦੇ ਵਿਚਕਾਰਲੇ ਰੰਗ ਇੱਕ ਵਾਲ ਜਿੰਨਾ ਫੋਕਸ ਤੋਂ ਬਾਹਰ ਰਹਿੰਦੇ ਹਨ — ਸੈਕੰਡਰੀ ਸਪੈਕਟ੍ਰਮ।',
        "ਹੋਰ ਮੰਗੋ — ਇੱਕ ਫੋਕਸ 'ਤੇ ਤਿੰਨ ਰੰਗ — ਅਤੇ ਤੁਹਾਨੂੰ ਘੱਟ-ਡਿਸਪਰਸ਼ਨ ਵਾਲੇ ਸ਼ੀਸ਼ੇ, ਹੋਰ ਤੱਤਾਂ ਦੀ ਲੋੜ ਹੈ: ਅਪੋਕ੍ਰੋਮੈਟ, ਅਪੋਕ੍ਰੋਮੈਟ ਦੀਆਂ ਕੀਮਤਾਂ 'ਤੇ ਵੇਚਿਆ ਜਾਂਦਾ ਹੈ।",
        'ਹਰ ਲੈਂਜ਼ ਜੋ ਤੁਸੀਂ ਕਦੇ ਵੀ ਰੱਖੋਗੇ, ਇਨ੍ਹਾਂ ਗਲਤੀਆਂ ਵਿਚਕਾਰ ਇੱਕ ਸੰਧੀ ਹੈ, ਸ਼ੀਸ਼ੇ ਵਿੱਚ ਦਸਤਖ਼ਤ ਕੀਤੀ ਹੋਈ।',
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
        with open(os.path.join(SUBS, f"lens-aberration.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "lens-aberration.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Rim Bends Too Hard', 2: 'Color Splits the Focus', 3: 'Off to the Side, Things Smear', 4: 'The Fix Is a Negotiation'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Lens Aberration? ({NAMES[lang]})",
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
