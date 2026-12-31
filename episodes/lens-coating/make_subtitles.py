"""Subtitles for the What is a Lens Coating? episode — What is a Lens Coating?

Created Dec 21, 2026, with the episode (Ep49 of the 108-episode order). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/lens-coating.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/lens-coating.en.studio.srt (English, pre-shifted by the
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
        "Chaque surface de chaque objectif de cette section a discrètement taxé la lumière — il est temps de présenter l'addition.",
        "Reflection, un épisode plus tôt dans cette série, met la physique sur la table : la lumière qui arrive de face sur du verre nu renvoie environ quatre pour cent d'elle-même.",
        "Quatre pour cent, cela semble n'être rien, jusqu'à ce qu'on compte les surfaces.",
        "Un zoom moderne présente une douzaine de surfaces verre-air ou plus, et la taxe frappe chacune d'elles.",
        'Enchaînez dix surfaces à la suite, et à peine deux tiers de la lumière arrivent.',
        "Pire, la lumière volée ne s'en va pas.",
        "Elle rebondit entre les surfaces, une partie atterrissant sur le capteur depuis de mauvaises directions : un voile qui relève les ombres et aplatit l'image — le flare — et parfois des copies de l'ouverture enfilées à travers le cadre — les images fantômes.",
        "Un objectif sans revêtement n'est pas seulement plus sombre.",
        "Il est hanté par ses propres reflets — pointez-en un vers le soleil et l'image devient laiteuse et pâle.",
    ],
    [
        'Le remède consiste à donner une peau à la surface.',
        "Un revêtement d'objectif est un film transparent déposé sur le verre, plus fin que la lumière qu'il gère — environ cent nanomètres, un quart de longueur d'onde.",
        "Une fois le film en place, la surface réfléchit deux fois — sur l'avant du film, et sur le verre en dessous — et l'épaisseur et le matériau du film sont choisis pour que les deux réflexions s'annulent.",
        "Le mécanisme a un nom — l'interférence en couche mince — avec son propre épisode plus tôt dans cette série ; ici, il suffit de retenir le résultat.",
        "Le matériau est le fluorure de magnésium, dur et durable — il le faut, puisqu'il vit sur une surface essuyée et nettoyée pendant des décennies — et proche de l'idéal : une couche fait passer la réflexion d'une surface de quatre pour cent à environ un pour cent.",
        "La lumière n'est pas absorbée en échange de ce service.",
        "Privée de sa réflexion, elle traverse — l'objectif est plus lumineux parce que ses surfaces refusent le rebond.",
    ],
    [
        'Une seule couche a une faiblesse : son annulation est exacte pour une couleur, sous un angle, et simplement bonne pour le reste.',
        "Le spectre est large, la lumière arrive sous tous les angles — l'industrie a appris à empiler.",
        "Un revêtement multicouche, ce sont plusieurs films alternés, réglés pour que les annulations se recouvrent et couvrent la bande visible ; une bonne surface multicouche ne réfléchit pas un pour cent, mais quelques dixièmes, sous presque n'importe quel angle.",
        'Presque.',
        "L'annulation n'est jamais parfaite partout, et le reste n'est pas incolore : ce sont les couleurs que l'empilement a le moins bien traitées.",
        "C'est ce reflet que vous voyez quand vous inclinez un objectif sous une lampe — la floraison violette, verte et ambrée sur l'élément avant.",
        "Ce n'est pas une teinte dans le verre, ni un défaut de votre exemplaire.",
        "C'est le reçu visible de la physique : la petite part de lumière que le revêtement n'a pas pu persuader de traverser.",
        "Et comme l'empilement de chaque fabricant est une recette différente, les restes diffèrent — les objectifs d'une marque fleurissent en violet, ceux d'une autre en vert, d'une autre en ambre : une signature qu'on peut apprendre à lire.",
    ],
    [
        "Additionnez le tout : les revêtements sont la raison silencieuse pour laquelle les objectifs modernes ont le rendu qu'ils ont.",
        "Les négociations de l'épisode 48 se règlent en ajoutant des éléments — plus de verre, plus de surfaces, plus d'occasions de courber la lumière en douceur.",
        "Sans revêtements, chaque élément ajouté taxe l'image deux fois — lumière perdue et flare — et le zoom qui clôt cette section, avec ses nombreux éléments, photographierait comme une lampe de poche dans le brouillard.",
        'Les mêmes films gagnent aussi leur place loin des appareils photo — sur les lunettes, et sur les cellules solaires qui boivent la lumière du soleil.',
        'Avec eux, une surface coûte quelques dixièmes de pour cent ; les concepteurs dépensent les surfaces librement.',
        "Les revêtements les plus récents laissent le film derrière eux et copient l'œil d'un papillon de nuit : une forêt de bosses plus petites qu'une longueur d'onde, qui adoucit l'idée même d'une surface jusqu'à ce qu'il ne reste presque plus rien à réfléchir.",
        'Mais le principe est inchangé depuis les premiers objectifs traités : ne luttez pas contre la réflexion.',
        "Faites en sorte qu'elle s'annule elle-même.",
    ],
]


ES = [
    [
        'Cada superficie de cada objetivo de esta sección ha estado gravando discretamente la luz — es hora de cobrar la factura.',
        'Reflection, un episodio anterior de esta serie, pone la física sobre la mesa: la luz que llega de frente al vidrio desnudo devuelve alrededor del cuatro por ciento de sí misma.',
        'El cuatro por ciento suena a nada hasta que cuentas las superficies.',
        'Un zoom moderno presenta una docena o más de superficies vidrio-aire, y el impuesto cae sobre cada una.',
        'Encadena diez superficies seguidas y apenas llegan dos tercios de la luz.',
        'Peor aún, la luz robada no se va.',
        'Rebota entre las superficies, y parte de ella llega al sensor desde direcciones equivocadas: un velo que levanta las sombras y aplana la imagen — el flare — y a veces copias de la apertura ensartadas a través del encuadre — las imágenes fantasma.',
        'Un objetivo sin recubrimiento no es solo más oscuro.',
        'Está embrujado por sus propios reflejos — apunta uno hacia el sol y la imagen se vuelve lechosa y pálida.',
    ],
    [
        'La cura es darle una piel a la superficie.',
        'Un recubrimiento de objetivo es una película transparente depositada sobre el vidrio, más delgada que la luz que gestiona — unos cien nanómetros, un cuarto de longitud de onda.',
        'Con la película en su lugar, la superficie refleja dos veces — desde el frente de la película y desde el vidrio que hay debajo — y el grosor y el material de la película se eligen para que los dos reflejos se cancelen.',
        'El mecanismo tiene un nombre — interferencia de película delgada — con su propio episodio antes en esta serie; aquí basta con quedarse con el resultado.',
        'El material es el fluoruro de magnesio, duro y duradero — tiene que serlo, viviendo en una superficie que se limpiará durante décadas — y cercano al ideal: una capa reduce la reflexión de una superficie del cuatro por ciento a alrededor del uno por ciento.',
        'La luz no es absorbida a cambio del favor.',
        'Al negársele su reflexión, atraviesa — el objetivo es más luminoso porque sus superficies rechazan el rebote.',
    ],
    [
        'Una capa tiene una debilidad: su cancelación es exacta para un color, en un ángulo, y meramente buena para el resto.',
        'El espectro es amplio, la luz llega en todos los ángulos — la industria aprendió a apilar.',
        'Un recubrimiento múltiple son varias películas alternas, ajustadas para que las cancelaciones se solapen y cubran la banda visible; una buena superficie con recubrimiento múltiple no refleja el uno por ciento, sino unas décimas, en casi cualquier ángulo.',
        'Casi.',
        'La cancelación nunca es perfecta en todas partes, y el resto no es incoloro: son los colores que el apilamiento trató peor.',
        'Ese es el brillo que ves cuando inclinas un objetivo bajo una lámpara — la floración púrpura, verde y ámbar en el elemento frontal.',
        'No es un tinte en el vidrio, ni un defecto de tu ejemplar.',
        'Es el recibo visible de la física: la pequeña parte de luz que el recubrimiento no pudo persuadir de atravesar.',
        'Y como el apilamiento de cada fabricante es una receta diferente, los restos difieren — los objetivos de una marca florecen en púrpura, los de otra en verde, los de otra en ámbar: una firma que puedes aprender a leer.',
    ],
    [
        'Súmalo todo: los recubrimientos son la razón silenciosa por la que los objetivos modernos se ven como se ven.',
        'Las negociaciones del episodio 48 se resuelven añadiendo elementos — más vidrio, más superficies, más oportunidades de curvar la luz suavemente.',
        'Sin recubrimientos, cada elemento añadido grava la imagen por partida doble — luz perdida y flare — y el zoom que cierra esta sección, con sus muchos elementos, fotografiaría como una linterna en la niebla.',
        'Las mismas películas también se ganan su lugar lejos de las cámaras — en las gafas, y en las células solares que beben la luz del sol.',
        'Con ellas, una superficie cuesta unas décimas de por ciento; los diseñadores gastan superficies libremente.',
        'Los recubrimientos más nuevos dejan atrás la película y copian el ojo de una polilla: un bosque de protuberancias más pequeñas que una longitud de onda, que suaviza la propia idea de una superficie hasta que casi no queda nada desde donde reflejar.',
        'Pero el principio no ha cambiado desde los primeros objetivos recubiertos: no luches contra la reflexión.',
        'Haz que se cancele a sí misma.',
    ],
]


IT = [
    [
        'Ogni superficie di ogni obiettivo in questa sezione ha tassato in silenzio la luce — è ora di presentare il conto.',
        'Reflection, un episodio precedente di questa serie, mette la fisica sul tavolo: la luce che arriva frontalmente sul vetro nudo rimanda indietro circa il quattro per cento di sé.',
        'Il quattro per cento sembra niente finché non conti le superfici.',
        'Un moderno zoom presenta una dozzina o più di superfici vetro-aria, e la tassa cade su ognuna di esse.',
        'Metti dieci superfici in fila e arriva appena i due terzi della luce.',
        'Peggio, la luce rubata non se ne va.',
        "Rimbalza tra le superfici, e parte di essa atterra sul sensore da direzioni sbagliate: un velo che solleva le ombre e appiattisce l'immagine — il flare — e a volte copie della stessa apertura, infilate attraverso l'inquadratura — le immagini fantasma.",
        'Un obiettivo senza rivestimento non è solo più scuro.',
        "È infestato dai suoi stessi riflessi — puntane uno verso il sole e l'immagine diventa lattiginosa e pallida.",
    ],
    [
        'La cura è dare una pelle alla superficie.',
        "Un rivestimento per obiettivi è una pellicola trasparente depositata sul vetro, più sottile della luce che gestisce — circa cento nanometri, un quarto di lunghezza d'onda.",
        'Con la pellicola al suo posto, la superficie riflette due volte — dalla parte anteriore della pellicola, e dal vetro sottostante — e lo spessore e il materiale della pellicola sono scelti in modo che i due riflessi si cancellino.',
        'Il meccanismo ha un nome — interferenza a film sottile — con un suo episodio prima in questa serie; qui basta trattenere il risultato.',
        "Il materiale è il fluoruro di magnesio, duro, durevole — deve esserlo, vivendo su una superficie che verrà pulita per decenni — e vicino all'ideale: un singolo strato riduce il riflesso di una superficie dal quattro per cento a circa l'uno per cento.",
        'La luce non viene assorbita in cambio del favore.',
        "Negatole il suo riflesso, passa attraverso — l'obiettivo è più luminoso perché le sue superfici rifiutano il rimbalzo.",
    ],
    [
        'Uno strato ha una debolezza: la sua cancellazione è esatta per un colore, a un angolo, e semplicemente buona per il resto.',
        "Lo spettro è ampio, la luce arriva a ogni angolo — l'industria ha imparato a impilare.",
        "Un rivestimento multiplo è composto da diverse pellicole alternate, accordate in modo che le cancellazioni si sovrappongano e coprano la banda visibile; una buona superficie con rivestimento multiplo riflette non l'uno per cento ma pochi decimi, a quasi qualsiasi angolo.",
        'Quasi.',
        "La cancellazione non è mai perfetta ovunque, e il resto non è incolore: sono i colori che l'impilamento ha gestito peggio.",
        "Quello è il luccichio che vedi quando inclini un obiettivo sotto una lampada — la fioritura viola, verde e ambrata sull'elemento anteriore.",
        'Non è una tinta nel vetro, né un difetto del tuo esemplare.',
        'È la ricevuta visibile della fisica: la piccola quota di luce che il rivestimento non è riuscito a persuadere a passare.',
        "E poiché l'impilamento di ogni produttore è una ricetta diversa, i resti differiscono — gli obiettivi di una marca fioriscono in viola, quelli di un'altra in verde, quelli di un'altra in ambra: una firma che puoi imparare a leggere.",
    ],
    [
        'Somma tutto: i rivestimenti sono la ragione silenziosa per cui gli obiettivi moderni appaiono come appaiono.',
        "Le negoziazioni dell'episodio 48 si risolvono aggiungendo elementi — più vetro, più superfici, più occasioni per piegare la luce dolcemente.",
        "Senza rivestimenti, ogni elemento aggiunto tasserebbe l'immagine due volte — luce perduta e flare — e lo zoom che chiude questa sezione, con i suoi molti elementi, fotograferebbe come una torcia nella nebbia.",
        'Le stesse pellicole si guadagnano il loro posto anche lontano dalle fotocamere — sugli occhiali, e sulle celle solari che bevono la luce del sole.',
        'Con esse, una superficie costa pochi decimi di per cento; i progettisti spendono le superfici liberamente.',
        "I rivestimenti più nuovi lasciano alle spalle la pellicola e copiano l'occhio di una falena: una foresta di protuberanze più piccole di una lunghezza d'onda, che ammorbidisce l'idea stessa di una superficie finché non resta quasi più nulla da cui riflettere.",
        'Ma il principio è immutato fin dai primi obiettivi rivestiti: non combattere il riflesso.',
        'Fai in modo che si cancelli da sé.',
    ],
]


PT_BR = [
    [
        'Cada superfície de cada objetiva nesta seção vem taxando silenciosamente a luz — é hora de cobrar a conta.',
        'Reflection, um episódio anterior nesta série, coloca a física na mesa: a luz que chega de frente ao vidro nu devolve cerca de quatro por cento de si mesma.',
        'Quatro por cento parece nada até você contar as superfícies.',
        'Uma zoom moderna apresenta uma dúzia ou mais de superfícies vidro-ar, e o imposto cai sobre cada uma delas.',
        'Passe por dez superfícies em sequência e mal chegam dois terços da luz.',
        'Pior, a luz roubada não vai embora.',
        'Ela ricocheteia entre as superfícies, parte dela pousando no sensor vinda de direções erradas: uma lavagem que levanta as sombras e achata a imagem — o flare — e às vezes cópias da própria abertura, enfileiradas pelo quadro — as imagens fantasmas.',
        'Uma objetiva sem revestimento não é apenas mais escura.',
        'Ela é assombrada pelos próprios reflexos — aponte uma para o sol e a imagem fica leitosa e pálida.',
    ],
    [
        'A cura é dar uma pele à superfície.',
        'Um revestimento de lente é um filme transparente depositado sobre o vidro, mais fino do que a luz que ele gerencia — cerca de cem nanômetros, um quarto de comprimento de onda.',
        'Com o filme no lugar, a superfície reflete duas vezes — na frente do filme, e no vidro abaixo dele — e a espessura e o material do filme são escolhidos para que os dois reflexos se cancelem.',
        'O mecanismo tem um nome — interferência de filme fino — com um episódio próprio antes nesta série; aqui basta guardar o resultado.',
        'O material é o fluoreto de magnésio, duro, durável — precisa ser, vivendo em uma superfície que será limpa por décadas — e próximo do ideal: uma única camada reduz o reflexo de uma superfície de quatro por cento para cerca de um por cento.',
        'A luz não é absorvida em troca do favor.',
        'Negado o seu reflexo, ela atravessa — a objetiva fica mais luminosa porque suas superfícies recusam o ricochete.',
    ],
    [
        'Uma camada tem uma fraqueza: seu cancelamento é exato para uma cor, em um ângulo, e apenas bom para o resto.',
        'O espectro é amplo, a luz chega em todos os ângulos — a indústria aprendeu a empilhar.',
        'Um revestimento múltiplo consiste em vários filmes alternados, ajustados para que os cancelamentos se sobreponham e cubram a faixa visível; uma boa superfície com revestimento múltiplo reflete não um por cento, mas alguns décimos, em quase qualquer ângulo.',
        'Quase.',
        'O cancelamento nunca é perfeito em todos os lugares, e o que sobra não é incolor: são as cores que o empilhamento tratou pior.',
        'Esse é o brilho que você vê quando inclina uma objetiva sob uma lâmpada — o florescimento roxo, verde e âmbar no elemento frontal.',
        'Não é um tom no vidro, nem um defeito do seu exemplar.',
        'É o recibo visível da física: a pequena parcela de luz que o revestimento não conseguiu persuadir a atravessar.',
        'E como o empilhamento de cada fabricante é uma receita diferente, as sobras diferem — as objetivas de uma marca florescem em roxo, as de outra em verde, as de outra em âmbar: uma assinatura que você pode aprender a ler.',
    ],
    [
        'Some tudo: os revestimentos são a razão silenciosa pela qual as objetivas modernas têm a aparência que têm.',
        'As negociações do episódio 48 são resolvidas adicionando elementos — mais vidro, mais superfícies, mais chances de curvar a luz suavemente.',
        'Sem revestimentos, cada elemento adicionado taxaria a imagem em dobro — luz perdida e flare — e o zoom que encerra esta seção, com seus muitos elementos, fotografaria como uma lanterna na névoa.',
        'Os mesmos filmes também ganham seu lugar longe das câmeras — nos óculos, e nas células solares que bebem a luz do sol.',
        'Com eles, uma superfície custa alguns décimos de por cento; os projetistas gastam superfícies livremente.',
        'Os revestimentos mais novos deixam o filme para trás e copiam o olho de uma mariposa: uma floresta de saliências menores do que um comprimento de onda, que suaviza a própria ideia de uma superfície até quase não restar nada de onde refletir.',
        'Mas o princípio é inalterado desde as primeiras objetivas revestidas: não lute contra o reflexo.',
        'Faça com que ele se cancele sozinho.',
    ],
]


PT_PT = [
    [
        'Cada superfície de cada objectiva nesta secção tem estado silenciosamente a taxar a luz — está na hora de cobrar a conta.',
        'Reflection, um episódio anterior nesta série, põe a física em cima da mesa: a luz que chega de frente ao vidro nu devolve cerca de quatro por cento de si mesma.',
        'Quatro por cento parece nada até contares as superfícies.',
        'Uma zoom moderna apresenta uma dúzia ou mais de superfícies vidro-ar, e o imposto cai sobre cada uma delas.',
        'Passa por dez superfícies seguidas e chegam apenas dois terços da luz.',
        'Pior, a luz roubada não se vai embora.',
        'Ela ressalta entre as superfícies, parte dela a aterrar no sensor vinda de direcções erradas: uma lavagem que levanta as sombras e achata a imagem — o flare — e às vezes cópias directas da própria abertura, enfiadas através do enquadramento — as imagens fantasmas.',
        'Uma objectiva sem revestimento não é apenas mais escura.',
        'É assombrada pelos seus próprios reflexos — aponta uma para o sol e a imagem fica leitosa e pálida.',
    ],
    [
        'A cura é dar uma pele à superfície.',
        'Um revestimento de objectiva é uma película transparente depositada sobre o vidro, mais fina do que a luz que gere — cerca de cem nanómetros, um quarto de comprimento de onda.',
        'Com a película no lugar, a superfície reflecte duas vezes — na frente da película, e no vidro por baixo dela — e a espessura e o material da película são escolhidos para que os dois reflexos se cancelem.',
        'O mecanismo tem um nome — interferência de película fina — com um episódio próprio antes nesta série; aqui basta reter o resultado.',
        'O material é o fluoreto de magnésio, duro, durável — tem de ser, a viver numa superfície que será limpa durante décadas — e próximo do ideal: uma única camada reduz o reflexo de uma superfície de quatro por cento para cerca de um por cento.',
        'A luz não é absorvida em troca do favor.',
        'Negado o seu reflexo, ela atravessa — a objectiva fica mais luminosa porque as suas superfícies recusam o ressalto.',
    ],
    [
        'Uma camada tem uma fraqueza: o seu cancelamento é exacto para uma cor, a um ângulo, e meramente bom para o resto.',
        'O espectro é amplo, a luz chega a todos os ângulos — a indústria aprendeu a empilhar.',
        'Um revestimento múltiplo consiste em várias películas alternadas, com as espessuras afinadas para que os cancelamentos se sobreponham e cubram a banda visível; uma boa superfície com revestimento múltiplo reflecte não um por cento, mas alguns décimos de por cento, em quase qualquer ângulo.',
        'Quase.',
        'O cancelamento nunca é perfeito em todo o lado, e o que sobra não é incolor: são as cores que o empilhamento tratou pior.',
        'Esse é o brilho que vês quando inclinas uma objectiva sob uma lâmpada — o florescimento púrpura, verde e âmbar no elemento frontal.',
        'Não é uma tonalidade no vidro, nem um defeito do teu exemplar.',
        'É o recibo visível da física: a pequena parcela de luz que o revestimento não conseguiu persuadir a atravessar.',
        'E como o empilhamento de cada fabricante é uma receita diferente, as sobras diferem — as objectivas de uma marca florescem em púrpura, as de outra em verde, as de outra em âmbar: uma assinatura que podes aprender a ler.',
    ],
    [
        'Soma tudo: os revestimentos são a razão silenciosa pela qual as objectivas modernas têm o aspecto que têm.',
        'As negociações do episódio 48 resolvem-se adicionando elementos — mais vidro, mais superfícies, mais oportunidades de curvar a luz suavemente.',
        'Sem revestimentos, cada elemento adicionado taxaria a imagem a dobrar — luz perdida e flare — e o zoom que encerra esta secção, com os seus muitos elementos, fotografaria como uma lanterna no nevoeiro.',
        'As mesmas películas também ganham o seu lugar longe das câmaras — nos óculos, e nas células solares que bebem a luz do sol.',
        'Com elas, uma superfície custa alguns décimos de por cento; os projectistas gastam superfícies livremente.',
        'Os revestimentos mais recentes deixam a película para trás e copiam o olho de uma borboleta nocturna: uma floresta de saliências mais pequenas do que um comprimento de onda de luz, que suaviza a própria ideia de uma superfície até quase não restar nada de onde reflectir.',
        'Mas o princípio é inalterado desde as primeiras objectivas revestidas: não lutes contra o reflexo.',
        'Faz com que ele se cancele a si próprio.',
    ],
]


ZH = [
    [
        '本节中的每一个镜头、每一个表面，都一直在悄悄地向光线收税——现在是时候来结账了。',
        'Reflection——本系列早先的一集——把物理原理摆上了台面：光线正面抵达裸玻璃时，会把自身约百分之四反射回去。',
        '百分之四听起来微不足道，直到你开始数表面。',
        '一支现代变焦镜头有一打或更多玻璃与空气相接的表面，而每一个表面都要挨一次税。',
        '连续经过十个表面后，勉强只有三分之二的光能最终到达。',
        '更糟的是，被偷走的光并不会离开。',
        '它在各个表面之间来回反弹，其中一部分从错误的方向落到传感器上：一种冲刷感，抬高阴影、压平画面——这就是眩光——有时还会出现光圈的复制品，串联在画面之中——这就是鬼影。',
        '没有镀膜的镜头不只是更暗。',
        '它还被自己的反射所困扰——把一支这样的镜头对准太阳，画面就会变得乳白而苍白。',
    ],
    [
        '补救办法是给这个表面披上一层皮肤。',
        '镜头镀膜是敷在玻璃上的一层透明薄膜，比它所管理的光还要薄——大约一百纳米，四分之一个波长。',
        '有了这层薄膜，表面会反射两次——一次在薄膜的前表面，一次在它下面的玻璃上——而薄膜的厚度和材料经过选择，使这两次反射相互抵消。',
        '这个机制有一个名字——薄膜干涉——它在本系列早先就有过自己的一集；在这里，我们只需要记住结果。',
        '这种材料是氟化镁，坚硬、耐用——它必须如此，因为它要生活在一个会被清洁几十年的表面上——而且接近理想值：单单一层就能把一个表面的反射从百分之四降到大约百分之一。',
        '光线并不会作为回报被吸收掉。',
        '当它的反射被拒绝后，它便穿了过去——镜头之所以更明亮，是因为它的表面拒绝反弹。',
    ],
    [
        '一层镀膜有一个弱点：它的抵消作用对一种颜色、在一个角度上是精确的，对其余的则只是不错而已。',
        '光谱很宽，光又以各种角度到来——业界学会了叠加。',
        '多层镀膜由几层交替的薄膜组成，经过调谐，使各个抵消作用相互重叠，覆盖可见光波段；一个好的多层镀膜表面反射的不是百分之一，而是百分之零点几，而且几乎无论以什么角度都是如此。',
        '几乎。',
        '这种抵消永远无法在所有地方都完美，而剩下的部分并不是无色的：它正是叠层处理得最差的那些颜色。',
        '这就是当你在一盏灯下倾斜一支镜头时看到的光泽——紫色、绿色和琥珀色的光晕在前镜片上绽放。',
        '它不是玻璃中的色调，也不是你这支镜头的缺陷。',
        '它是物理原理留下的可见收据：那一小部分镀膜无法说服其穿过去的光。',
        '而且因为每个制造商的叠层都是不同的配方，剩余的部分也各不相同——一个品牌的镜头泛紫色，另一个泛绿色，再一个泛琥珀色：这是一种你可以学会解读的标志。',
    ],
    [
        '总而言之，镀膜正是现代镜头成像呈现如今样子的默默原因。',
        '第48集里的种种权衡，是靠增加镜片来解决的——更多的玻璃，更多的表面，更多让光线温和弯曲的机会。',
        '如果没有镀膜，每增加一片镜片都会在丢失的光线和眩光两方面对画面双倍收税，而本节收尾的那支变焦镜头，带着它的许多镜片，拍出来会像雾中的手电筒。',
        '同样的薄膜在远离相机的地方也同样物有所值——在眼镜上，在汲取阳光的太阳能电池上。',
        '有了它们，一个表面的代价只有百分之零点几；设计师们可以自由地使用表面。',
        '最新的镀膜则抛弃了薄膜，转而模仿飞蛾的眼睛：一片由比波长还小的凸起组成的森林，它让表面这个概念本身变得柔和，直到几乎不剩下任何可供反射的东西。',
        '但原理自第一批镀膜镜头以来从未改变：不要与反射对抗。',
        '让它自行抵消。',
    ],
]


PA = [
    [
        'ਇਸ ਭਾਗ ਵਿੱਚ ਹਰ ਲੈਂਸ ਦੀ ਹਰ ਸਤ੍ਹਾ ਚੁੱਪ-ਚਾਪ ਰੌਸ਼ਨੀ ਉੱਤੇ ਟੈਕਸ ਲਗਾ ਰਹੀ ਹੈ — ਹੁਣ ਬਿੱਲ ਵਸੂਲਣ ਦਾ ਸਮਾਂ ਹੈ।',
        'Reflection — ਇਸ ਲੜੀ ਦਾ ਇੱਕ ਪਹਿਲਾ ਐਪੀਸੋਡ — ਭੌਤਿਕ ਵਿਗਿਆਨ ਨੂੰ ਮੇਜ਼ ਉੱਤੇ ਰੱਖਦਾ ਹੈ: ਨੰਗੇ ਕੱਚ ਉੱਤੇ ਸਿੱਧੀ ਆਉਂਦੀ ਰੌਸ਼ਨੀ ਆਪਣੇ ਆਪ ਦਾ ਲਗਭਗ ਚਾਰ ਪ੍ਰਤੀਸ਼ਤ ਵਾਪਸ ਸੁੱਟ ਦਿੰਦੀ ਹੈ।',
        'ਚਾਰ ਪ੍ਰਤੀਸ਼ਤ ਕੁਝ ਵੀ ਨਹੀਂ ਲੱਗਦਾ, ਜਦ ਤੱਕ ਤੁਸੀਂ ਸਤ੍ਹਾਵਾਂ ਨਾ ਗਿਣੋ।',
        'ਇੱਕ ਆਧੁਨਿਕ ਜ਼ੂਮ ਵਿੱਚ ਇੱਕ ਦਰਜਨ ਜਾਂ ਵੱਧ ਕੱਚ-ਹਵਾ ਸਤ੍ਹਾਵਾਂ ਹੁੰਦੀਆਂ ਹਨ, ਅਤੇ ਹਰ ਇੱਕ ਉੱਤੇ ਟੈਕਸ ਪੈਂਦਾ ਹੈ।',
        'ਦਸ ਸਤ੍ਹਾਵਾਂ ਨੂੰ ਇੱਕ ਕਤਾਰ ਵਿੱਚ ਲੰਘਾਓ ਅਤੇ ਮੁਸ਼ਕਲ ਨਾਲ ਦੋ-ਤਿਹਾਈ ਰੌਸ਼ਨੀ ਹੀ ਪਹੁੰਚਦੀ ਹੈ।',
        'ਇਸ ਤੋਂ ਵੀ ਮਾੜੀ ਗੱਲ, ਚੋਰੀ ਹੋਈ ਰੌਸ਼ਨੀ ਚਲੀ ਨਹੀਂ ਜਾਂਦੀ।',
        'ਇਹ ਸਤ੍ਹਾਵਾਂ ਵਿਚਕਾਰ ਉਛਲਦੀ ਰਹਿੰਦੀ ਹੈ, ਇਸ ਦਾ ਕੁਝ ਹਿੱਸਾ ਸੈਂਸਰ ਉੱਤੇ ਗਲਤ ਦਿਸ਼ਾਵਾਂ ਤੋਂ ਆ ਪੈਂਦਾ ਹੈ: ਇੱਕ ਧੋਵਾਂ ਜੋ ਪਰਛਾਵਿਆਂ ਨੂੰ ਚੁੱਕਦਾ ਹੈ ਅਤੇ ਤਸਵੀਰ ਨੂੰ ਸਪਾਟ ਕਰ ਦਿੰਦਾ ਹੈ — ਫਲੇਅਰ — ਅਤੇ ਕਈ ਵਾਰ ਅਪਰਚਰ ਦੀਆਂ ਨਕਲਾਂ, ਫਰੇਮ ਵਿੱਚ ਲੜੀ ਵਾਂਗ ਪਰੋਈਆਂ ਹੋਈਆਂ — ਭੂਤ-ਤਸਵੀਰਾਂ।',
        'ਬਿਨਾਂ ਕੋਟਿੰਗ ਵਾਲਾ ਲੈਂਸ ਸਿਰਫ਼ ਵੱਧ ਹਨੇਰਾ ਨਹੀਂ ਹੁੰਦਾ।',
        'ਇਸ ਨੂੰ ਇਸ ਦੇ ਆਪਣੇ ਪ੍ਰਤੀਬਿੰਬ ਸਤਾਉਂਦੇ ਹਨ — ਇੱਕ ਨੂੰ ਸੂਰਜ ਵੱਲ ਕਰੋ ਅਤੇ ਤਸਵੀਰ ਦੁੱਧੀਆ ਅਤੇ ਫਿੱਕੀ ਹੋ ਜਾਂਦੀ ਹੈ।',
    ],
    [
        'ਇਲਾਜ ਇਹ ਹੈ ਕਿ ਸਤ੍ਹਾ ਨੂੰ ਇੱਕ ਚਮੜੀ ਦਿੱਤੀ ਜਾਵੇ।',
        'ਲੈਂਸ ਕੋਟਿੰਗ ਕੱਚ ਉੱਤੇ ਲਾਈ ਗਈ ਇੱਕ ਪਾਰਦਰਸ਼ੀ ਫਿਲਮ ਹੁੰਦੀ ਹੈ, ਜੋ ਉਸ ਰੌਸ਼ਨੀ ਤੋਂ ਵੀ ਪਤਲੀ ਹੁੰਦੀ ਹੈ ਜਿਸ ਨੂੰ ਇਹ ਸੰਭਾਲਦੀ ਹੈ — ਲਗਭਗ ਇੱਕ ਸੌ ਨੈਨੋਮੀਟਰ, ਇੱਕ ਚੌਥਾਈ ਤਰੰਗ-ਲੰਬਾਈ।',
        'ਫਿਲਮ ਦੇ ਥਾਂ ਉੱਤੇ ਹੋਣ ਨਾਲ, ਸਤ੍ਹਾ ਦੋ ਵਾਰ ਪ੍ਰਤੀਬਿੰਬਤ ਕਰਦੀ ਹੈ — ਫਿਲਮ ਦੇ ਅਗਲੇ ਪਾਸੇ ਤੋਂ, ਅਤੇ ਇਸ ਦੇ ਹੇਠਾਂ ਵਾਲੇ ਕੱਚ ਤੋਂ — ਅਤੇ ਫਿਲਮ ਦੀ ਮੋਟਾਈ ਅਤੇ ਸਮੱਗਰੀ ਇਸ ਤਰ੍ਹਾਂ ਚੁਣੀ ਜਾਂਦੀ ਹੈ ਕਿ ਉਹ ਦੋਵੇਂ ਪ੍ਰਤੀਬਿੰਬ ਰੱਦ ਹੋ ਜਾਣ।',
        'ਇਸ ਤੰਤਰ ਦਾ ਇੱਕ ਨਾਮ ਹੈ — ਥਿਨ-ਫਿਲਮ ਇੰਟਰਫੀਅਰੈਂਸ — ਇਸ ਲੜੀ ਵਿੱਚ ਪਹਿਲਾਂ ਇਸ ਦਾ ਆਪਣਾ ਇੱਕ ਐਪੀਸੋਡ ਹੈ; ਇੱਥੇ ਸਿਰਫ਼ ਨਤੀਜਾ ਯਾਦ ਰੱਖਣਾ ਕਾਫ਼ੀ ਹੈ।',
        'ਇਹ ਸਮੱਗਰੀ ਮੈਗਨੀਸ਼ੀਅਮ ਫਲੋਰਾਈਡ ਹੈ, ਸਖ਼ਤ, ਟਿਕਾਊ — ਇਸ ਨੂੰ ਹੋਣਾ ਹੀ ਪੈਂਦਾ ਹੈ, ਇੱਕ ਅਜਿਹੀ ਸਤ੍ਹਾ ਉੱਤੇ ਰਹਿੰਦਿਆਂ ਜਿਸ ਨੂੰ ਦਹਾਕਿਆਂ ਤੱਕ ਸਾਫ਼ ਕੀਤਾ ਜਾਵੇਗਾ — ਅਤੇ ਆਦਰਸ਼ ਦੇ ਨੇੜੇ: ਇਸ ਦੀ ਇੱਕ ਪਰਤ ਕਿਸੇ ਸਤ੍ਹਾ ਦੇ ਪ੍ਰਤੀਬਿੰਬ ਨੂੰ ਚਾਰ ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਘਟਾ ਕੇ ਲਗਭਗ ਇੱਕ ਪ੍ਰਤੀਸ਼ਤ ਕਰ ਦਿੰਦੀ ਹੈ।',
        'ਰੌਸ਼ਨੀ ਇਸ ਮਿਹਰਬਾਨੀ ਬਦਲੇ ਸੋਖੀ ਨਹੀਂ ਜਾਂਦੀ।',
        'ਆਪਣੇ ਪ੍ਰਤੀਬਿੰਬ ਤੋਂ ਇਨਕਾਰ ਕੀਤੇ ਜਾਣ ਉੱਤੇ, ਇਹ ਅੰਦਰ ਲੰਘ ਜਾਂਦੀ ਹੈ — ਲੈਂਸ ਵੱਧ ਚਮਕਦਾਰ ਹੁੰਦਾ ਹੈ ਕਿਉਂਕਿ ਇਸ ਦੀਆਂ ਸਤ੍ਹਾਵਾਂ ਉਛਾਲ ਨੂੰ ਇਨਕਾਰ ਕਰਦੀਆਂ ਹਨ।',
    ],
    [
        'ਇੱਕ ਪਰਤ ਦੀ ਇੱਕ ਕਮਜ਼ੋਰੀ ਹੈ: ਇਸ ਦਾ ਰੱਦੀਕਰਨ ਇੱਕ ਰੰਗ ਲਈ, ਇੱਕ ਕੋਣ ਉੱਤੇ, ਬਿਲਕੁਲ ਸਹੀ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਬਾਕੀ ਲਈ ਸਿਰਫ਼ ਚੰਗਾ।',
        'ਸਪੈਕਟ੍ਰਮ ਚੌੜਾ ਹੈ, ਰੌਸ਼ਨੀ ਹਰ ਕੋਣ ਉੱਤੇ ਆਉਂਦੀ ਹੈ — ਉਦਯੋਗ ਨੇ ਤਹਿਆਂ ਲਗਾਉਣਾ ਸਿੱਖ ਲਿਆ।',
        'ਇੱਕ ਮਲਟੀਕੋਟਿੰਗ ਕਈ ਬਦਲਵੀਆਂ ਫਿਲਮਾਂ ਹੁੰਦੀ ਹੈ, ਇਸ ਤਰ੍ਹਾਂ ਟਿਊਨ ਕੀਤੀਆਂ ਹੋਈਆਂ ਕਿ ਰੱਦੀਕਰਨ ਇੱਕ-ਦੂਜੇ ਨੂੰ ਢੱਕ ਲੈਣ ਅਤੇ ਦ੍ਰਿਸ਼ਟੀਗੋਚਰ ਪੱਟੀ ਨੂੰ ਕਵਰ ਕਰਨ; ਇੱਕ ਚੰਗੀ ਮਲਟੀਕੋਟ ਕੀਤੀ ਸਤ੍ਹਾ ਇੱਕ ਪ੍ਰਤੀਸ਼ਤ ਨਹੀਂ, ਸਗੋਂ ਕੁਝ ਦਸਵੇਂ ਹਿੱਸੇ ਪ੍ਰਤੀਬਿੰਬਤ ਕਰਦੀ ਹੈ, ਲਗਭਗ ਕਿਸੇ ਵੀ ਕੋਣ ਉੱਤੇ।',
        'ਲਗਭਗ।',
        'ਰੱਦੀਕਰਨ ਹਰ ਥਾਂ ਸੰਪੂਰਨ ਕਦੇ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਬਚਿਆ ਹੋਇਆ ਹਿੱਸਾ ਰੰਗਹੀਣ ਨਹੀਂ ਹੁੰਦਾ: ਇਹ ਉਹੀ ਰੰਗ ਹੁੰਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਨੂੰ ਢੇਰ ਨੇ ਸਭ ਤੋਂ ਮਾੜੀ ਤਰ੍ਹਾਂ ਸੰਭਾਲਿਆ।',
        'ਇਹ ਉਹ ਚਮਕ ਹੈ ਜੋ ਤੁਸੀਂ ਦੇਖਦੇ ਹੋ ਜਦੋਂ ਤੁਸੀਂ ਇੱਕ ਲੈਂਸ ਨੂੰ ਇੱਕ ਲੈਂਪ ਹੇਠਾਂ ਝੁਕਾਉਂਦੇ ਹੋ — ਜਾਮਨੀ, ਹਰਾ ਅਤੇ ਅੰਬਰ ਰੰਗ ਦਾ ਖਿੜਾਅ ਸਾਹਮਣੇ ਵਾਲੇ ਤੱਤ ਉੱਤੇ।',
        'ਇਹ ਕੱਚ ਵਿੱਚ ਕੋਈ ਰੰਗਤ ਨਹੀਂ ਹੈ, ਨਾ ਹੀ ਤੁਹਾਡੇ ਨਮੂਨੇ ਦਾ ਕੋਈ ਨੁਕਸ ਹੈ।',
        'ਇਹ ਭੌਤਿਕ ਵਿਗਿਆਨ ਦੀ ਦ੍ਰਿਸ਼ਟੀਗੋਚਰ ਰਸੀਦ ਹੈ: ਰੌਸ਼ਨੀ ਦਾ ਉਹ ਛੋਟਾ ਹਿੱਸਾ ਜਿਸ ਨੂੰ ਕੋਟਿੰਗ ਅੰਦਰ ਲੰਘਣ ਲਈ ਮਨਾ ਨਹੀਂ ਸਕੀ।',
        'ਅਤੇ ਕਿਉਂਕਿ ਹਰ ਨਿਰਮਾਤਾ ਦਾ ਢੇਰ ਇੱਕ ਵੱਖਰੀ ਵਿਧੀ ਹੁੰਦਾ ਹੈ, ਬਚੇ ਹੋਏ ਹਿੱਸੇ ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ — ਇੱਕ ਬ੍ਰਾਂਡ ਦੇ ਲੈਂਸ ਜਾਮਨੀ ਖਿੜਦੇ ਹਨ, ਦੂਜੇ ਦੇ ਹਰੇ, ਦੂਜੇ ਦੇ ਅੰਬਰੀ: ਇੱਕ ਪਛਾਣ ਜੋ ਤੁਸੀਂ ਪੜ੍ਹਨਾ ਸਿੱਖ ਸਕਦੇ ਹੋ।',
    ],
    [
        'ਸਭ ਕੁਝ ਜੋੜ ਕੇ ਦੇਖੋ: ਕੋਟਿੰਗਾਂ ਹੀ ਉਹ ਚੁੱਪ ਕਾਰਨ ਹਨ ਜਿਨ੍ਹਾਂ ਕਰਕੇ ਆਧੁਨਿਕ ਲੈਂਸ ਅਜਿਹੇ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ ਜਿਹੋ ਜਿਹੇ ਉਹ ਹਨ।',
        'ਐਪੀਸੋਡ 48 ਦੀਆਂ ਗੱਲਬਾਤਾਂ ਤੱਤ ਜੋੜ ਕੇ ਨਿਪਟਦੀਆਂ ਹਨ — ਵੱਧ ਕੱਚ, ਵੱਧ ਸਤ੍ਹਾਵਾਂ, ਨਰਮੀ ਨਾਲ ਮੁੜਨ ਦੇ ਵੱਧ ਮੌਕੇ।',
        'ਕੋਟਿੰਗਾਂ ਤੋਂ ਬਿਨਾਂ, ਹਰ ਜੋੜਿਆ ਗਿਆ ਤੱਤ ਤਸਵੀਰ ਉੱਤੇ ਦੁੱਗਣਾ ਟੈਕਸ ਲਗਾਉਂਦਾ — ਗੁਆਚੀ ਰੌਸ਼ਨੀ ਅਤੇ ਫਲੇਅਰ — ਅਤੇ ਇਸ ਭਾਗ ਨੂੰ ਸਮਾਪਤ ਕਰਨ ਵਾਲਾ ਜ਼ੂਮ, ਆਪਣੇ ਕਈ ਤੱਤਾਂ ਨਾਲ, ਧੁੰਦ ਵਿੱਚ ਇੱਕ ਟਾਰਚ ਵਾਂਗ ਫੋਟੋ ਖਿੱਚਦਾ।',
        'ਉਹੀ ਫਿਲਮਾਂ ਕੈਮਰਿਆਂ ਤੋਂ ਦੂਰ ਵੀ ਆਪਣਾ ਮੁੱਲ ਵਸੂਲਦੀਆਂ ਹਨ — ਐਨਕਾਂ ਉੱਤੇ, ਅਤੇ ਸੂਰਜ ਦੀ ਰੌਸ਼ਨੀ ਪੀਂਦੇ ਸੂਰਜੀ ਸੈੱਲਾਂ ਉੱਤੇ।',
        'ਉਨ੍ਹਾਂ ਨਾਲ, ਇੱਕ ਸਤ੍ਹਾ ਦੀ ਕੀਮਤ ਇੱਕ ਪ੍ਰਤੀਸ਼ਤ ਦੇ ਕੁਝ ਦਸਵੇਂ ਹਿੱਸੇ ਹੁੰਦੀ ਹੈ; ਡਿਜ਼ਾਈਨਰ ਸਤ੍ਹਾਵਾਂ ਨੂੰ ਖੁੱਲ੍ਹ ਕੇ ਖਰਚਦੇ ਹਨ।',
        'ਸਭ ਤੋਂ ਨਵੀਆਂ ਕੋਟਿੰਗਾਂ ਫਿਲਮ ਨੂੰ ਪਿੱਛੇ ਛੱਡ ਦਿੰਦੀਆਂ ਹਨ ਅਤੇ ਇੱਕ ਪਤੰਗੇ ਦੀ ਅੱਖ ਦੀ ਨਕਲ ਕਰਦੀਆਂ ਹਨ: ਇੱਕ ਤਰੰਗ-ਲੰਬਾਈ ਤੋਂ ਛੋਟੇ ਉਭਾਰਾਂ ਦਾ ਇੱਕ ਜੰਗਲ, ਜੋ ਸਤ੍ਹਾ ਦੇ ਵਿਚਾਰ ਨੂੰ ਹੀ ਇੰਨਾ ਨਰਮ ਕਰ ਦਿੰਦਾ ਹੈ ਕਿ ਪ੍ਰਤੀਬਿੰਬਤ ਹੋਣ ਲਈ ਲਗਭਗ ਕੁਝ ਵੀ ਬਚਦਾ ਨਹੀਂ।',
        'ਪਰ ਸਿਧਾਂਤ ਪਹਿਲੇ ਕੋਟ ਕੀਤੇ ਲੈਂਸਾਂ ਤੋਂ ਬਾਅਦ ਅਣਬਦਲਿਆ ਹੈ: ਪ੍ਰਤੀਬਿੰਬ ਨਾਲ ਨਾ ਲੜੋ।',
        'ਇਸ ਦਾ ਪ੍ਰਬੰਧ ਕਰੋ ਕਿ ਇਹ ਆਪਣੇ ਆਪ ਨੂੰ ਰੱਦ ਕਰ ਦੇ।',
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
        with open(os.path.join(SUBS, f"lens-coating.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "lens-coating.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Four Percent, Multiplied', 2: 'A Film a Quarter-Wave Thick', 3: 'Layers Upon Layers', 4: 'What the Saved Light Buys'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Lens Coating? ({NAMES[lang]})",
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
