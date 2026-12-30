"""Subtitles for the episode — What is Painter's Algorithm?

Created Dec 21, 2026, with the episode (Ep59 of the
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

Outputs: subtitles/painters-algorithm.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella
shifts them by the intro-card duration when embedding)
plus subtitles/painters-algorithm.en.studio.srt (English, pre-shifted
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
        "Demandez à un peintre comment poser un paysage sur une toile, et la méthode est plus vieille que la peinture à l'huile.",
        "Peignez d'abord le ciel et les montagnes lointaines.",
        'Puis les prairies devant elles.',
        'Puis les arbres devant celles-ci.',
        "Là où une chose plus proche a sa place, elle recouvre simplement ce qui est déjà là — le peintre n'a jamais à effacer.",
        'En mille neuf cent soixante-douze, Martin Newell, Richard Newell et Tom Sancha ont proposé la même méthode pour les ordinateurs, pour résoudre le problème des surfaces cachées.',
        "Leur algorithme trie la scène par profondeur et la dessine d'arrière en avant, le plus lointain d'abord, le plus proche en dernier.",
        "La méthode a pris le nom du peintre : l'algorithme du peintre.",
        "On l'appelle tri par profondeur, et il répond à la question posée par l'épisode précédent : étant donné des couches qui se chevauchent, dans quel ordre les dessine-t-on ?",
    ],
    [
        "Le tri a l'air d'exiger des distances exactes, et ce n'est pas le cas.",
        'Il pose une question plus simple, encore et encore : cet objet cache-t-il une partie de celui-là ?',
        "Si oui, l'objet qui cache doit être peint plus tard.",
        "L'ordre résultant s'appelle un ordre de profondeur, et il n'a qu'à respecter l'occlusion — montagnes avant prairies avant arbres fonctionne, parce qu'aucune prairie ne cache jamais un arbre.",
        "Aucune comptabilité par pixel, aucune profondeur stockée pour chaque point de l'écran — juste une liste triée et une toile.",
        'Le prix se paie en travail, à la place.',
        "L'algorithme peint chaque partie de chaque polygone, y compris les parties qui finiront enterrées.",
        'Dans une scène dense, la plupart de ce qui se dessine ne se dessine que pour être recouvert — de la peinture gaspillée.',
    ],
    [
        "L'ordre d'arrière en avant cache une hypothèse silencieuse : qu'un ordre valide existe.",
        "Parfois, il n'existe pas.",
        'Trois longs polygones peuvent se chevaucher en anneau — le premier couvre le deuxième, le deuxième couvre le troisième, et le troisième, bouclant la boucle, couvre le premier.',
        "Demandez lequel se peint en dernier et chaque réponse est fausse ; l'anneau n'a ni arrière ni avant.",
        "Deux polygones peuvent se transpercer, se croisant comme deux cartes enfoncées l'une dans l'autre, de sorte que chacun est devant sur une partie de leur chevauchement et derrière sur le reste.",
        "Aucun tri ne répare ni l'un ni l'autre cas, parce que le problème n'est pas l'ordre — ce sont les pièces.",
        "Le sauvetage standard consiste à couper : diviser les polygones fautifs le long de leurs intersections jusqu'à ce que chaque pièce ait une place sans ambiguïté.",
        "La version étendue de l'algorithme, celle de Newell lui-même, fait exactement cela, testant et coupant au fur et à mesure.",
    ],
    [
        'Alors, pourquoi un algorithme qui peut se briser survit-il ?',
        "Parce que dès que l'alpha entre en scène, l'ordre du peintre n'est pas une option parmi d'autres — c'est le seul ordre que l'arithmétique permette.",
        "Pour une surface opaque, la couleur la plus proche est toute la réponse, dans n'importe quel ordre — sans qu'aucune séquence soit requise.",
        "Une surface transparente n'a pas de réponse entière : sa couleur est un mélange, en partie la sienne et en partie ce qui transparaît — et un mélange ne peut pas se calculer avant que ses ingrédients existent.",
        "Imaginez un verre teinté devant l'intérieur d'une voiture : la couleur du pixel du verre est sa teinte fondue avec le siège et le tableau de bord derrière lui.",
        "La couleur de fond est une entrée de l'arithmétique, pas un décor.",
        "Peignez d'abord l'intérieur, le verre par-dessus, et le mélange a ce qu'il lui faut.",
        "Peignez le verre d'abord et il n'a rien avec quoi se fondre — peignez l'intérieur après, et la peinture opaque enterre le verre complètement.",
        "Over n'est pas commutative — échangez les couches et le résultat change, parce que la couverture avant se dépense en premier.",
        "Alors, partout où l'alpha est en jeu — verre, fumée, sprites — l'ordre est forcé : d'arrière en avant, puis fondre.",
        'Les moteurs de rendu règlent le monde opaque avec le tampon Z, pixel par pixel, puis font cela pour tout ce qui est transparent.',
        "L'algorithme de mille neuf cent soixante-douze survit partout où les images s'empilent au lieu de se sculpter.",
    ]
]

ES = [
    [
        'Pregúntale a un pintor cómo poner un paisaje en un lienzo y el método es más viejo que la pintura al óleo.',
        'Pinta primero el cielo y las montañas lejanas.',
        'Luego los prados frente a ellas.',
        'Luego los árboles frente a eso.',
        'Donde corresponde una cosa más cercana, simplemente cubre lo que ya está allí: el pintor nunca tiene que borrar.',
        'En mil novecientos setenta y dos, Martin Newell, Richard Newell y Tom Sancha propusieron el mismo método para las computadoras, para resolver el problema de las superficies ocultas.',
        'Su algoritmo ordena la escena por profundidad y luego la dibuja de atrás hacia adelante, lo más lejano primero, lo más cercano al final.',
        'El método tomó el nombre del pintor: el algoritmo del pintor.',
        'Se llama ordenación por profundidad, y responde a la pregunta que planteó el episodio anterior: dadas capas que se solapan, ¿en qué orden se dibujan?',
    ],
    [
        'La ordenación suena como si necesitara distancias exactas, y no las necesita.',
        'Hace una pregunta más simple, una y otra vez: ¿este objeto esconde parte de aquel?',
        'Si lo hace, el objeto que esconde debe pintarse después.',
        'El orden resultante se llama orden de profundidad, y solo tiene que respetar la oclusión: montañas antes que prados antes que árboles funciona, porque ningún prado esconde jamás un árbol.',
        'No hay contabilidad por píxel, ni profundidad almacenada para cada punto de la pantalla: solo una lista ordenada y un lienzo.',
        'El precio se paga en trabajo, en cambio.',
        'El algoritmo pinta cada parte de cada polígono, incluidas las partes que acabarán enterradas.',
        'En una escena densa, la mayor parte de lo que se dibuja se dibuja solo para ser cubierto: pintura desperdiciada.',
    ],
    [
        'El orden de atrás hacia adelante lleva dentro una suposición silenciosa: que existe un orden válido.',
        'A veces no existe.',
        'Tres polígonos largos pueden solaparse en un anillo: el primero cubre al segundo, el segundo cubre al tercero y el tercero, cerrando el círculo, cubre al primero.',
        'Pregunta cuál se pinta al final y toda respuesta es incorrecta; el anillo no tiene atrás ni adelante.',
        'Dos polígonos pueden atravesarse entre sí, cruzándose como dos cartas empujadas una a través de la otra, de modo que cada uno está delante en parte de su solapamiento y detrás en el resto.',
        'Ninguna ordenación arregla ninguno de los dos casos, porque el problema no es el orden: son las piezas.',
        'El rescate estándar es cortar: dividir los polígonos problemáticos a lo largo de sus intersecciones hasta que cada pieza tenga un lugar inequívoco.',
        'La propia versión extendida del algoritmo de Newell hace exactamente eso, probando y cortando sobre la marcha.',
    ],
    [
        '¿Por qué sobrevive entonces un algoritmo que puede romperse?',
        'Porque en cuanto el alfa entra en escena, el orden del pintor no es una opción entre varias: es el único orden que la aritmética permite.',
        'Para una superficie opaca, el color más cercano es toda la respuesta, en cualquier orden: sin necesidad de ninguna secuencia.',
        'Una superficie transparente no tiene una respuesta completa: su color es una mezcla, en parte suya y en parte lo que se ve a través de ella, y una mezcla no puede calcularse antes de que existan sus ingredientes.',
        'Imagina un vidrio tintado frente al interior de un automóvil: el color del píxel del vidrio es su tinte mezclado con el asiento y el tablero que tiene detrás.',
        'El color de fondo es un dato de entrada de la aritmética, no un telón de fondo.',
        'Pinta primero el interior, el vidrio encima, y la mezcla tendrá lo que necesita.',
        'Pinta el vidrio primero y no tendrá nada con qué mezclarse; pinta el interior después, y la pintura opaca entierra el vidrio por completo.',
        'Over no es conmutativa: intercambia las dos capas y el resultado cambia, porque la cobertura frontal se gasta primero.',
        'Así que dondequiera que el alfa esté involucrado —vidrio, humo, sprites— el orden es forzado: de atrás hacia adelante, y luego mezclar.',
        'Los renderizadores resuelven el mundo opaco con el búfer Z, píxel a píxel, y luego hacen esto para todo lo transparente.',
        'El algoritmo de mil novecientos setenta y dos sobrevive dondequiera que las imágenes se apilan en lugar de tallarse.',
    ]
]

IT = [
    [
        'Chiedete a un pittore come mettere un paesaggio su una tela e il metodo è più vecchio della pittura a olio.',
        'Dipingi prima il cielo e le montagne lontane.',
        'Poi i prati davanti a esse.',
        'Poi gli alberi davanti a quelli.',
        'Dove appartiene una cosa più vicina, essa copre semplicemente ciò che è già lì — il pittore non deve mai cancellare.',
        'Nel mille novecento settantadue, Martin Newell, Richard Newell e Tom Sancha proposero lo stesso metodo per i computer, per risolvere il problema delle superfici nascoste.',
        'Il loro algoritmo ordina la scena per profondità, poi la disegna dal fondo verso il primo piano, il più lontano prima, il più vicino per ultimo.',
        "Il metodo prese il nome del pittore: l'algoritmo del pittore.",
        "È chiamato ordinamento per profondità, e risponde alla domanda posta dall'episodio precedente: date delle layer che si sovrappongono, in che ordine le si disegna?",
    ],
    [
        "L'ordinamento sembra richiedere distanze esatte, e non ne ha bisogno.",
        'Fa una domanda più semplice, ancora e ancora: questo oggetto nasconde parte di quello?',
        "Se lo fa, l'oggetto che nasconde deve essere dipinto dopo.",
        "L'ordine risultante si chiama ordine di profondità, e deve solo rispettare l'occlusione — montagne prima dei prati prima degli alberi funziona, perché nessun prato nasconde mai un albero.",
        'Nessuna contabilità per pixel, nessuna profondità memorizzata per ogni punto dello schermo — solo una lista ordinata e una tela.',
        'Il prezzo si paga in lavoro, invece.',
        "L'algoritmo dipinge ogni parte di ogni poligono, comprese le parti che finiranno sepolte.",
        'In una scena densa, la maggior parte di ciò che viene disegnato viene disegnato solo per essere coperto — pittura sprecata.',
    ],
    [
        "L'ordine dal fondo al primo piano ha dentro un'ipotesi silenziosa: che un ordine valido esista.",
        'A volte non esiste.',
        'Tre poligoni lunghi possono sovrapporsi ad anello — il primo copre il secondo, il secondo copre il terzo, e il terzo, chiudendo il giro, copre il primo.',
        "Chiedete quale venga dipinto per ultimo e ogni risposta è sbagliata; l'anello non ha né fondo né primo piano.",
        "Due poligoni possono perforarsi a vicenda, incrociandosi come due carte spinte l'una attraverso l'altra, così che ciascuno è davanti lungo una parte della loro sovrapposizione e dietro lungo il resto.",
        "Nessun ordinamento risolve nessuno dei due casi, perché il problema non è l'ordine — sono i pezzi.",
        'Il salvataggio standard è tagliare: dividere i poligoni incriminati lungo le loro intersezioni finché ogni pezzo ha un posto inequivocabile.',
        "La versione estesa dell'algoritmo, quella dello stesso Newell, fa esattamente questo, testando e tagliando man mano.",
    ],
    [
        'Perché allora un algoritmo che si può rompere sopravvive?',
        "Perché appena l'alfa entra in scena, l'ordine del pittore non è un'opzione tra le altre — è l'unico ordine che l'aritmetica consente.",
        "Per una superficie opaca, il colore più vicino è l'intera risposta, in qualsiasi ordine — senza bisogno di alcuna sequenza.",
        'Una superficie trasparente non ha una risposta intera: il suo colore è una miscela, in parte sua e in parte ciò che si vede attraverso — e una miscela non può essere calcolata prima che i suoi ingredienti esistano.',
        "Immaginate un vetro colorato davanti all'interno di un'auto: il colore del pixel del vetro è la sua tinta fusa con il sedile e il cruscotto dietro di esso.",
        "Il colore di fondo è un dato in ingresso dell'aritmetica, non uno sfondo.",
        "Dipingi prima l'interno, il vetro sopra, e la fusione ha ciò che le serve.",
        "Dipingi il vetro per primo e non ha nulla con cui fondersi — dipingi l'interno dopo, e la pittura opaca seppellisce il vetro del tutto.",
        'Over non è commutativa — scambiate gli strati e il risultato cambia, perché la copertura frontale si spende per prima.',
        "Così, ovunque l'alfa sia coinvolto — vetro, fumo, sprite — l'ordine è forzato: dal fondo al primo piano, poi fondere.",
        'I renderer risolvono il mondo opaco con il buffer Z, pixel per pixel, poi fanno questo per tutto ciò che è trasparente.',
        "L'algoritmo del mille novecento settantadue sopravvive ovunque le immagini si impilino invece di scolpirsi.",
    ]
]

PT_BR = [
    [
        'Pergunte a um pintor como colocar uma paisagem na tela e o método é mais antigo que a tinta a óleo.',
        'Pinte primeiro o céu e as montanhas distantes.',
        'Depois os prados diante delas.',
        'Depois as árvores diante disso.',
        'Onde uma coisa mais próxima pertence, ela simplesmente cobre o que já está lá — o pintor nunca precisa apagar.',
        'Em mil novecentos e setenta e dois, Martin Newell, Richard Newell e Tom Sancha propuseram o mesmo método para computadores, para resolver o problema das superfícies ocultas.',
        'O algoritmo deles ordena a cena por profundidade e depois a desenha de trás para frente, o mais distante primeiro, o mais próximo por último.',
        'O método ganhou o nome do pintor: o algoritmo do pintor.',
        'Ele é chamado de ordenação por profundidade, e responde à pergunta que o episódio anterior levantou: dadas camadas que se sobrepõem, em que ordem você as desenha?',
    ],
    [
        'A ordenação soa como se precisasse de distâncias exatas, e não precisa.',
        'Ele faz uma pergunta mais simples, de novo e de novo: este objeto esconde parte daquele?',
        'Se esconde, o objeto que esconde precisa ser pintado depois.',
        'A ordem resultante é chamada de ordem de profundidade, e ela só precisa respeitar a oclusão — montanhas antes de prados antes de árvores funciona, porque nenhum prado jamais esconde uma árvore.',
        'Não há contabilidade por pixel, nenhuma profundidade guardada para cada ponto da tela — só uma lista ordenada e uma tela.',
        'O preço é pago em trabalho, em vez disso.',
        'O algoritmo pinta cada parte de cada polígono, incluindo as partes que vão acabar enterradas.',
        'Em uma cena densa, a maior parte do que é desenhado é desenhada só para ser coberta — tinta desperdiçada.',
    ],
    [
        'A ordem de trás para frente carrega uma suposição silenciosa: a de que existe uma ordem válida.',
        'Às vezes não existe.',
        'Três polígonos longos podem se sobrepor em um anel — o primeiro cobre o segundo, o segundo cobre o terceiro, e o terceiro, fechando a volta, cobre o primeiro.',
        'Pergunte qual deles é pintado por último e toda resposta está errada; o anel não tem trás nem frente.',
        'Dois polígonos podem perfurar um ao outro, cruzando-se como dois cartões empurrados um através do outro, de modo que cada um fica na frente ao longo de parte da sobreposição e atrás no resto.',
        'Nenhuma ordenação resolve nenhum dos dois casos, porque o problema não é a ordem — são as peças.',
        'O resgate padrão é cortar: dividir os polígonos problemáticos ao longo de suas interseções até que cada peça tenha um lugar inequívoco.',
        'A própria versão estendida do algoritmo, a de Newell, faz exatamente isso, testando e cortando pelo caminho.',
    ],
    [
        'Então por que um algoritmo quebrável sobrevive?',
        'Porque, assim que o alfa entra em cena, a ordem do pintor não é uma opção entre várias — é a única ordem que a aritmética permite.',
        'Para uma superfície opaca, a cor mais próxima é a resposta inteira, em qualquer ordem — sem exigir nenhuma sequência.',
        'Uma superfície transparente não tem uma resposta inteira: sua cor é uma mistura, parte dela mesma e parte o que aparece através dela — e uma mistura não pode ser calculada antes de seus ingredientes existirem.',
        'Imagine um vidro fumê diante do interior de um carro: a cor do pixel do vidro é a sua tonalidade misturada com o banco e o painel atrás dele.',
        'A cor de trás é um dado de entrada da aritmética, não um pano de fundo.',
        'Pinte o interior primeiro, o vidro por cima, e a mistura terá o que precisa.',
        'Pinte o vidro primeiro e ele não terá nada com que se misturar — pinte o interior depois, e a tinta opaca enterra o vidro de uma vez.',
        'Over não é comutativa — troque as camadas e o resultado muda, porque a cobertura da frente é gasta primeiro.',
        'Então, onde quer que o alfa esteja envolvido — vidro, fumaça, sprites — a ordem é forçada: de trás para frente, e depois misturar.',
        'Os renderizadores resolvem o mundo opaco com o buffer Z, pixel a pixel, e depois fazem isso para tudo que é transparente.',
        'O algoritmo de mil novecentos e setenta e dois sobrevive onde quer que imagens sejam empilhadas em vez de esculpidas.',
    ]
]

PT_PT = [
    [
        'Pergunte a um pintor como colocar uma paisagem na tela e o método é mais antigo do que a tinta a óleo.',
        'Pinte primeiro o céu e as montanhas distantes.',
        'Depois os prados diante delas.',
        'Depois as árvores diante disso.',
        'Onde pertence uma coisa mais próxima, ela simplesmente cobre o que já lá está — o pintor nunca precisa de apagar.',
        'Em mil novecentos e setenta e dois, Martin Newell, Richard Newell e Tom Sancha propuseram o mesmo método para computadores, para resolver o problema das superfícies ocultas.',
        'O algoritmo deles ordena a cena por profundidade e depois desenha-a de trás para a frente, o mais distante primeiro, o mais próximo por último.',
        'O método ganhou o nome do pintor: o algoritmo do pintor.',
        'É chamado ordenação por profundidade, e responde à pergunta que o episódio anterior colocou: dadas camadas que se sobrepõem, por que ordem as desenha?',
    ],
    [
        'A ordenação soa como se precisasse de distâncias exatas, e não precisa.',
        'Faz uma pergunta mais simples, uma e outra vez: este objeto esconde parte daquele?',
        'Se esconde, o objeto que esconde tem de ser pintado depois.',
        'A ordem resultante chama-se ordem de profundidade, e só tem de respeitar a oclusão — montanhas antes de prados antes de árvores funciona, porque nenhum prado esconde jamais uma árvore.',
        'Não há contabilidade por pixel, nenhuma profundidade guardada para cada ponto do ecrã — apenas uma lista ordenada e uma tela.',
        'O preço paga-se em trabalho, em vez disso.',
        'O algoritmo pinta cada parte de cada polígono, incluindo as partes que acabarão enterradas.',
        'Numa cena densa, a maior parte do que é desenhado é desenhada apenas para ser coberta — tinta desperdiçada.',
    ],
    [
        'A ordem de trás para a frente carrega uma suposição silenciosa: a de que existe uma ordem válida.',
        'Às vezes não existe.',
        'Três polígonos compridos podem sobrepor-se em anel — o primeiro cobre o segundo, o segundo cobre o terceiro, e o terceiro, fechando a volta, cobre o primeiro.',
        'Pergunte qual deles é pintado por último e todas as respostas estão erradas; o anel não tem trás nem frente.',
        'Dois polígonos podem perfurar-se um ao outro, cruzando-se como dois cartões empurrados um através do outro, de modo que cada um fica à frente ao longo de parte da sobreposição e atrás no resto.',
        'Nenhuma ordenação resolve qualquer dos casos, porque o problema não é a ordem — são as peças.',
        'O resgate padrão é cortar: dividir os polígonos problemáticos ao longo das suas interseções até cada peça ter um lugar inequívoco.',
        'A própria versão estendida do algoritmo, a de Newell, faz exatamente isso, a testar e a cortar pelo caminho.',
    ],
    [
        'Então porque é que um algoritmo quebrável sobrevive?',
        'Porque, assim que o alfa entra em cena, a ordem do pintor não é uma opção entre várias — é a única ordem que a aritmética permite.',
        'Para uma superfície opaca, a cor mais próxima é a resposta inteira, por qualquer ordem — sem exigir nenhuma sequência.',
        'Uma superfície transparente não tem uma resposta inteira: a sua cor é uma mistura, parte dela mesma e parte aquilo que se vê através dela — e uma mistura não pode ser calculada antes de os seus ingredientes existirem.',
        'Imagine um vidro fumado diante do interior de um carro: a cor do pixel do vidro é a sua tonalidade misturada com o banco e o painel atrás dele.',
        'A cor de trás é um dado de entrada da aritmética, não um pano de fundo.',
        'Pinte o interior primeiro, o vidro por cima, e a mistura terá aquilo de que precisa.',
        'Pinte o vidro primeiro e ele não terá nada com que se misturar — pinte o interior depois, e a tinta opaca enterra o vidro de uma vez.',
        'Over não é comutativa — troque as camadas e o resultado muda, porque a cobertura da frente é gasta primeiro.',
        'Então, onde quer que o alfa esteja envolvido — vidro, fumo, sprites — a ordem é forçada: de trás para a frente, e depois misturar.',
        'Os renderizadores resolvem o mundo opaco com o buffer Z, pixel a pixel, e depois fazem isto para tudo o que é transparente.',
        'O algoritmo de mil novecentos e setenta e dois sobrevive onde quer que as imagens sejam empilhadas em vez de esculpidas.',
    ]
]

ZH = [
    [
        '问一位画家如何把风景画到画布上，这套方法比油画颜料还要古老。',
        '先画天空和远山。',
        '再画它们前面的草地。',
        '再画更前面的树木。',
        '哪里该放更近的东西，它就直接盖住已经画好的部分——画家从来不需要擦除。',
        '一九七二年，马丁·纽厄尔、理查德·纽厄尔和汤姆·桑查为计算机提出了同样的方法，用来解决隐藏表面问题。',
        '他们的算法把场景按深度排序，然后从后往前绘制，最远的先画，最近的最后画。',
        '这套方法取了画家的名字：画家算法。',
        '它叫深度排序，是本系列对上一集提出的问题给出的第一个真正的答案：当图层相互重叠时，应该按什么顺序绘制它们？',
    ],
    [
        '听起来排序好像需要精确的距离，其实不需要。',
        '它一遍遍问一个更简单的问题：这个物体遮住了那个物体的一部分吗？',
        '如果遮住了，遮挡者必须后画。',
        '由此得到的顺序叫深度顺序，它只需要尊重遮挡关系——山在草地之前、草地在树之前之所以成立，是因为草地永远不会遮住树。',
        '没有逐像素的记账，没有为屏幕上每个点存储的深度——只有一张排好序的列表和一块画布。',
        '代价改由工作量来付。',
        '算法绘制每个多边形的每一部分，包括那些最终会被埋掉的部分。',
        '在密集的场景中，大部分被绘制的东西只是为了被覆盖而画——浪费的颜料。',
    ],
    [
        '从后往前的顺序里藏着一个安静的假设：有效的顺序存在。',
        '有时它并不存在。',
        '三个长多边形可以围成一圈重叠——第一个盖住第二个，第二个盖住第三个，第三个绕回来盖住第一个。',
        '问哪一个最后画，每个答案都是错的；这个圈既没有后面，也没有前面。',
        '两个多边形可以互相刺穿，像两张卡片彼此穿过一样交叉，于是每个多边形在重叠的一部分上在前，在其余部分上在后。',
        '任何排序都修不好这两种情况，因为问题不在顺序——在碎片本身。',
        '标准的救援办法是切割：沿交线把出问题的多边形切开，直到每一块都有毫不含糊的位置。',
        '纽厄尔自己的扩展版算法正是这样做的，一边测试一边切割。',
    ],
    [
        '那么，为什么一个会失效的算法能活下来？',
        '因为一旦阿尔法进入画面，画家的顺序就不是几个选项之一——它是算术唯一允许的顺序。',
        '对于不透明的表面，最近的颜色就是全部答案，按任何顺序都行——不需要任何次序。',
        '透明表面没有完整的答案：它的颜色是一种混合，一部分是它自己的，一部分是透过它看到的东西——而混合无法在它的成分存在之前被计算出来。',
        '想象一块有色玻璃挡在汽车内饰前面：玻璃像素的颜色，是它的色调与它后面的座椅和仪表盘混合而成的。',
        '后面的颜色是算术的一个输入，而不是背景。',
        '先画内饰，再把玻璃画在上面，混合就有了它需要的东西。',
        '先画玻璃，它就没有东西可以混合——之后再画内饰，不透明的颜料会把玻璃彻底埋掉。',
        'over 运算不满足交换律——交换两个图层，结果就会改变，因为前面的覆盖率先被花掉。',
        '所以只要涉及阿尔法——玻璃、烟雾、精灵图——顺序就是被迫的：从后往前，然后混合。',
        '渲染器用 Z 缓冲逐像素解决不透明的世界，然后对一切透明的东西做这件事。',
        '一九七二年的算法在图像靠堆叠而不是雕刻的地方活了下来。',
    ]
]

PA = [
    [
        "ਕਿਸੇ ਚਿੱਤਰਕਾਰ ਨੂੰ ਪੁੱਛੋ ਕਿ ਕੈਨਵਸ 'ਤੇ ਕੋਈ ਭੂ-ਦ੍ਰਿਸ਼ ਕਿਵੇਂ ਲਾਇਆ ਜਾਵੇ ਅਤੇ ਇਹ ਤਰੀਕਾ ਤੇਲ ਰੰਗਾਂ ਤੋਂ ਵੀ ਪੁਰਾਣਾ ਹੈ।",
        'ਪਹਿਲਾਂ ਅਸਮਾਨ ਅਤੇ ਦੂਰ ਦੇ ਪਹਾੜ ਰੰਗੋ।',
        'ਫਿਰ ਉਨ੍ਹਾਂ ਦੇ ਸਾਹਮਣੇ ਘਾਹ ਦੇ ਮੈਦਾਨ।',
        'ਫਿਰ ਉਸ ਤੋਂ ਸਾਹਮਣੇ ਰੁੱਖ।',
        'ਜਿੱਥੇ ਕੋਈ ਨੇੜਲੀ ਚੀਜ਼ ਆਉਂਦੀ ਹੈ, ਉਹ ਬਸ ਪਹਿਲਾਂ ਤੋਂ ਮੌਜੂਦ ਨੂੰ ਢੱਕ ਦਿੰਦੀ ਹੈ — ਚਿੱਤਰਕਾਰ ਨੂੰ ਕਦੇ ਮਿਟਾਉਣਾ ਨਹੀਂ ਪੈਂਦਾ।',
        'ਉਨੀ ਸੌ ਬਹੱਤਰ ਵਿੱਚ, ਮਾਰਟਿਨ ਨਿਊਐਲ, ਰਿਚਰਡ ਨਿਊਐਲ ਅਤੇ ਟੌਮ ਸਾਂਚਾ ਨੇ ਕੰਪਿਊਟਰਾਂ ਲਈ ਇਹੀ ਤਰੀਕਾ ਪ੍ਰਸਤਾਵਿਤ ਕੀਤਾ, ਲੁਕਵੀਂ-ਸਤਹ ਸਮੱਸਿਆ ਨੂੰ ਹੱਲ ਕਰਨ ਲਈ।',
        'ਉਨ੍ਹਾਂ ਦਾ ਐਲਗੋਰਿਦਮ ਦ੍ਰਿਸ਼ ਨੂੰ ਡੂੰਘਾਈ ਅਨੁਸਾਰ ਛਾਂਟਦਾ ਹੈ, ਫਿਰ ਇਸ ਨੂੰ ਪਿੱਛਿਓਂ ਅੱਗੇ ਵੱਲ ਬਣਾਉਂਦਾ ਹੈ, ਸਭ ਤੋਂ ਦੂਰ ਵਾਲਾ ਪਹਿਲਾਂ, ਸਭ ਤੋਂ ਨੇੜਲਾ ਆਖ਼ਿਰ ਵਿੱਚ।',
        'ਇਸ ਤਰੀਕੇ ਨੇ ਚਿੱਤਰਕਾਰ ਦਾ ਨਾਂ ਲਿਆ: ਚਿੱਤਰਕਾਰ ਦਾ ਐਲਗੋਰਿਦਮ।',
        "ਇਸ ਨੂੰ ਡੂੰਘਾਈ ਛਾਂਟੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਇਹ ਪਿਛਲੇ ਐਪੀਸੋਡ ਦੁਆਰਾ ਖੜ੍ਹੇ ਕੀਤੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: ਜਦੋਂ ਪਰਤਾਂ ਇੱਕ-ਦੂਜੇ 'ਤੇ ਚੜ੍ਹਦੀਆਂ ਹਨ, ਤਾਂ ਉਨ੍ਹਾਂ ਨੂੰ ਕਿਸ ਕ੍ਰਮ ਵਿੱਚ ਬਣਾਇਆ ਜਾਵੇ?",
    ],
    [
        'ਛਾਂਟੀ ਸੁਣਨ ਵਿੱਚ ਸਹੀ ਦੂਰੀਆਂ ਦੀ ਮੰਗ ਕਰਦੀ ਲੱਗਦੀ ਹੈ, ਪਰ ਕਰਦੀ ਨਹੀਂ।',
        'ਇਹ ਇੱਕ ਸੌਖਾ ਸਵਾਲ ਪੁੱਛਦਾ ਹੈ, ਵਾਰ-ਵਾਰ: ਕੀ ਇਹ ਵਸਤੂ ਉਸ ਦਾ ਕੁਝ ਹਿੱਸਾ ਲੁਕਾਉਂਦੀ ਹੈ?',
        'ਜੇ ਲੁਕਾਉਂਦੀ ਹੈ, ਤਾਂ ਲੁਕਾਉਣ ਵਾਲੀ ਵਸਤੂ ਨੂੰ ਬਾਅਦ ਵਿੱਚ ਰੰਗਣਾ ਚਾਹੀਦਾ ਹੈ।',
        'ਨਤੀਜੇ ਵਜੋਂ ਮਿਲਣ ਵਾਲੇ ਕ੍ਰਮ ਨੂੰ ਡੂੰਘਾਈ ਕ੍ਰਮ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਇਸ ਨੂੰ ਸਿਰਫ਼ ਰੋਕ ਦਾ ਸਤਕਾਰ ਕਰਨਾ ਹੁੰਦਾ ਹੈ — ਪਹਾੜ ਘਾਹ ਦੇ ਮੈਦਾਨਾਂ ਤੋਂ ਪਹਿਲਾਂ ਅਤੇ ਰੁੱਖਾਂ ਤੋਂ ਪਹਿਲਾਂ ਚੱਲਦਾ ਹੈ, ਕਿਉਂਕਿ ਕੋਈ ਮੈਦਾਨ ਕਦੇ ਰੁੱਖ ਨੂੰ ਨਹੀਂ ਲੁਕਾਉਂਦਾ।',
        'ਕੋਈ ਪ੍ਰਤੀ-ਪਿਕਸਲ ਹਿਸਾਬ-ਕਿਤਾਬ ਨਹੀਂ, ਸਕ੍ਰੀਨ ਦੇ ਹਰ ਬਿੰਦੂ ਲਈ ਕੋਈ ਡੂੰਘਾਈ ਸੰਭਾਲੀ ਨਹੀਂ — ਬਸ ਇੱਕ ਛਾਂਟੀ ਹੋਈ ਸੂਚੀ ਅਤੇ ਇੱਕ ਕੈਨਵਸ।',
        'ਕੀਮਤ ਇਸ ਦੀ ਬਜਾਏ ਕੰਮ ਵਿੱਚ ਅਦਾ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।',
        'ਐਲਗੋਰਿਦਮ ਹਰ ਬਹੁਭੁਜ ਦਾ ਹਰ ਹਿੱਸਾ ਰੰਗਦਾ ਹੈ, ਉਨ੍ਹਾਂ ਹਿੱਸਿਆਂ ਸਮੇਤ ਜੋ ਅੰਤ ਵਿੱਚ ਦੱਬੇ ਜਾਣਗੇ।',
        'ਸੰਘਣੇ ਦ੍ਰਿਸ਼ ਵਿੱਚ, ਜੋ ਕੁਝ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ ਉਸ ਦਾ ਜ਼ਿਆਦਾਤਰ ਹਿੱਸਾ ਸਿਰਫ਼ ਢੱਕੇ ਜਾਣ ਲਈ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ — ਬਰਬਾਦ ਰੰਗ।',
    ],
    [
        'ਪਿੱਛਿਓਂ-ਅੱਗੇ ਕ੍ਰਮ ਦੇ ਅੰਦਰ ਇੱਕ ਸ਼ਾਂਤ ਧਾਰਨਾ ਹੈ: ਕਿ ਇੱਕ ਜਾਇਜ਼ ਕ੍ਰਮ ਮੌਜੂਦ ਹੈ।',
        'ਕਦੇ-ਕਦੇ ਨਹੀਂ ਹੁੰਦਾ।',
        "ਤਿੰਨ ਲੰਬੇ ਬਹੁਭੁਜ ਇੱਕ ਘੇਰੇ ਵਿੱਚ ਇੱਕ-ਦੂਜੇ 'ਤੇ ਚੜ੍ਹ ਸਕਦੇ ਹਨ — ਪਹਿਲਾ ਦੂਜੇ ਨੂੰ ਢੱਕਦਾ ਹੈ, ਦੂਜਾ ਤੀਜੇ ਨੂੰ, ਅਤੇ ਤੀਜਾ, ਆਲੇ-ਦੁਆਲੇ ਪਹੁੰਚ ਕੇ, ਪਹਿਲੇ ਨੂੰ ਢੱਕਦਾ ਹੈ।",
        'ਪੁੱਛੋ ਕਿ ਕਿਹੜਾ ਸਭ ਤੋਂ ਆਖ਼ਿਰ ਵਿੱਚ ਰੰਗਿਆ ਜਾਵੇ ਅਤੇ ਹਰ ਜਵਾਬ ਗਲਤ ਹੈ; ਘੇਰੇ ਦਾ ਨਾ ਪਿੱਛਾ ਹੈ ਨਾ ਅੱਗਾ।',
        'ਦੋ ਬਹੁਭੁਜ ਇੱਕ-ਦੂਜੇ ਨੂੰ ਵਿੰਨ੍ਹ ਸਕਦੇ ਹਨ, ਦੋ ਕਾਰਡਾਂ ਵਾਂਗ ਇੱਕ-ਦੂਜੇ ਵਿੱਚ ਧੱਕੇ ਹੋਏ ਪਾਰ ਹੁੰਦੇ ਹੋਏ, ਇਸ ਤਰ੍ਹਾਂ ਕਿ ਹਰ ਇੱਕ ਆਪਣੇ ਓਵਰਲੈਪ ਦੇ ਕੁਝ ਹਿੱਸੇ ਨਾਲ ਅੱਗੇ ਹੈ ਅਤੇ ਬਾਕੀ ਨਾਲ ਪਿੱਛੇ।',
        'ਕੋਈ ਛਾਂਟੀ ਦੋਵਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਨੂੰ ਠੀਕ ਨਹੀਂ ਕਰਦੀ, ਕਿਉਂਕਿ ਸਮੱਸਿਆ ਕ੍ਰਮ ਨਹੀਂ ਹੈ — ਇਹ ਟੁਕੜੇ ਹਨ।',
        'ਮਿਆਰੀ ਬਚਾਅ ਕੱਟਣਾ ਹੈ: ਦੋਸ਼ੀ ਬਹੁਭੁਜਾਂ ਨੂੰ ਉਨ੍ਹਾਂ ਦੇ ਕੱਟ-ਬਿੰਦੂਆਂ ਨਾਲ ਵੰਡੋ ਜਦੋਂ ਤੱਕ ਹਰ ਟੁਕੜੇ ਦੀ ਇੱਕ ਸਪਸ਼ਟ ਜਗ੍ਹਾ ਨਾ ਹੋ ਜਾਵੇ।',
        'ਨਿਊਐਲ ਦਾ ਆਪਣਾ ਵਧਾਇਆ ਹੋਇਆ ਸੰਸਕਰਣ ਬਿਲਕੁਲ ਇਹੀ ਕਰਦਾ ਹੈ, ਜਾਂਚਦਾ ਅਤੇ ਕੱਟਦਾ ਹੋਇਆ ਅੱਗੇ ਵਧਦਾ ਹੈ।',
    ],
    [
        'ਤਾਂ ਫਿਰ ਇੱਕ ਟੁੱਟ ਸਕਣ ਵਾਲਾ ਐਲਗੋਰਿਦਮ ਕਿਵੇਂ ਬਚਿਆ ਰਹਿੰਦਾ ਹੈ?',
        'ਕਿਉਂਕਿ ਜਿਵੇਂ ਹੀ ਐਲਫ਼ਾ ਤਸਵੀਰ ਵਿੱਚ ਆਉਂਦਾ ਹੈ, ਚਿੱਤਰਕਾਰ ਦਾ ਕ੍ਰਮ ਕਈ ਵਿਕਲਪਾਂ ਵਿੱਚੋਂ ਇੱਕ ਨਹੀਂ ਰਹਿੰਦਾ — ਇਹ ਇੱਕੋ-ਇੱਕ ਕ੍ਰਮ ਹੈ ਜਿਸ ਦੀ ਗਣਿਤ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ।',
        'ਅਪਾਰਦਰਸ਼ੀ ਸਤਹ ਲਈ ਸਭ ਤੋਂ ਨੇੜਲਾ ਰੰਗ ਹੀ ਪੂਰਾ ਜਵਾਬ ਹੈ, ਕਿਸੇ ਵੀ ਕ੍ਰਮ ਵਿੱਚ — ਕਿਸੇ ਤਰਤੀਬ ਦੀ ਲੋੜ ਨਹੀਂ।',
        'ਪਾਰਦਰਸ਼ੀ ਸਤਹ ਦਾ ਕੋਈ ਪੂਰਾ ਜਵਾਬ ਨਹੀਂ ਹੁੰਦਾ: ਇਸ ਦਾ ਰੰਗ ਇੱਕ ਮਿਸ਼ਰਣ ਹੈ, ਕੁਝ ਹਿੱਸਾ ਇਸ ਦਾ ਆਪਣਾ ਅਤੇ ਕੁਝ ਹਿੱਸਾ ਜੋ ਇਸ ਵਿੱਚੋਂ ਦਿਸਦਾ ਹੈ — ਅਤੇ ਮਿਸ਼ਰਣ ਉਸ ਦੇ ਤੱਤਾਂ ਦੇ ਮੌਜੂਦ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਨਹੀਂ ਗਿਣਿਆ ਜਾ ਸਕਦਾ।',
        'ਕਾਰ ਦੇ ਅੰਦਰੂਨੀ ਹਿੱਸੇ ਦੇ ਸਾਹਮਣੇ ਰੰਗੀਨ ਸ਼ੀਸ਼ੇ ਦੀ ਕਲਪਨਾ ਕਰੋ: ਸ਼ੀਸ਼ੇ ਦੇ ਪਿਕਸਲ ਦਾ ਰੰਗ ਇਸ ਦੀ ਰੰਗਤ ਹੈ ਜੋ ਇਸ ਦੇ ਪਿੱਛੇ ਵਾਲੀ ਸੀਟ ਅਤੇ ਡੈਸ਼ਬੋਰਡ ਨਾਲ ਮਿਲੀ ਹੋਈ ਹੈ।',
        'ਪਿਛਲਾ ਰੰਗ ਗਣਿਤ ਦਾ ਇੱਕ ਇਨਪੁਟ ਹੈ, ਪਿਛੋਕੜ ਨਹੀਂ।',
        'ਪਹਿਲਾਂ ਅੰਦਰੂਨੀ ਹਿੱਸਾ ਰੰਗੋ, ਸ਼ੀਸ਼ਾ ਉਸ ਦੇ ਉੱਪਰ, ਅਤੇ ਮਿਸ਼ਰਣ ਕੋਲ ਉਹ ਸਭ ਹੋਵੇਗਾ ਜਿਸ ਦੀ ਇਸ ਨੂੰ ਲੋੜ ਹੈ।',
        'ਸ਼ੀਸ਼ਾ ਪਹਿਲਾਂ ਰੰਗੋ ਅਤੇ ਇਸ ਕੋਲ ਮਿਲਾਉਣ ਲਈ ਕੁਝ ਨਹੀਂ ਹੋਵੇਗਾ — ਅੰਦਰੂਨੀ ਹਿੱਸਾ ਬਾਅਦ ਵਿੱਚ ਰੰਗੋ, ਅਤੇ ਅਪਾਰਦਰਸ਼ੀ ਰੰਗ ਸ਼ੀਸ਼ੇ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਦੱਬ ਦੇਵੇਗਾ।',
        'Over ਵਟਾਂਦਰਾਯੋਗ ਨਹੀਂ ਹੈ — ਦੋਵੇਂ ਪਰਤਾਂ ਨੂੰ ਬਦਲੋ ਅਤੇ ਨਤੀਜਾ ਬਦਲ ਜਾਂਦਾ ਹੈ, ਕਿਉਂਕਿ ਸਾਹਮਣੀ ਢੱਕਣ ਪਹਿਲਾਂ ਖਰਚ ਹੁੰਦਾ ਹੈ।',
        'ਇਸ ਲਈ ਜਿੱਥੇ ਵੀ ਐਲਫ਼ਾ ਸ਼ਾਮਲ ਹੈ — ਸ਼ੀਸ਼ਾ, ਧੂੰਆਂ, ਸਪ੍ਰਾਈਟ — ਕ੍ਰਮ ਮਜਬੂਰ ਹੈ: ਪਿੱਛਿਓਂ ਅੱਗੇ, ਫਿਰ ਮਿਲਾਓ।',
        'ਰੈਂਡਰਰ ਅਪਾਰਦਰਸ਼ੀ ਸੰਸਾਰ ਨੂੰ Z ਬਫ਼ਰ ਨਾਲ, ਪਿਕਸਲ-ਦਰ-ਪਿਕਸਲ, ਨਿਪਟਾਉਂਦੇ ਹਨ, ਫਿਰ ਹਰ ਪਾਰਦਰਸ਼ੀ ਚੀਜ਼ ਲਈ ਇਹੀ ਕਰਦੇ ਹਨ।',
        'ਉਨੀ ਸੌ ਬਹੱਤਰ ਦਾ ਐਲਗੋਰਿਦਮ ਉੱਥੇ ਜਿਉਂਦਾ ਰਹਿੰਦਾ ਹੈ ਜਿੱਥੇ ਤਸਵੀਰਾਂ ਉੱਕਰੀਆਂ ਜਾਣ ਦੀ ਬਜਾਏ ਸਤਹੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।',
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
        with open(os.path.join(SUBS, f"painters-algorithm.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "painters-algorithm.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Paint the Far Things First",
              2: "An Order, Not a Measurement",
              3: "The Cycles That Break It",
              4: "Alpha Still Needs the Painter"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Painter's Algorithm? ({NAMES[lang]})",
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
