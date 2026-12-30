"""Subtitles for the What is a Concave Lens? episode — What is a Concave Lens?

Created Dec 21, 2026, with the episode (Ep46 of the 108-episode order). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/concave-lens.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/concave-lens.en.studio.srt (English, pre-shifted by the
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
        "Creusez le verre plutôt : mince au milieu, épais au bord — les deux faces creusées, ou l'une creusée, l'autre plate.",
        "C'est une lentille concave : là où la convexe rassemble, la concave disperse.",
        "Un faisceau parallèle sort du verre plus étalé qu'il n'y est entré, en divergeant, comme s'il défocalisait le monde.",
        'Encore une fois, deux noms pour une même chose : concave pour la forme, divergente pour le comportement.',
        "Les deux déviations ont toujours lieu, une à chaque surface, la réfraction assurant le guidage comme avant ; mais les surfaces penchent maintenant dans l'autre sens, si bien que chaque déviation projette son rayon vers l'extérieur.",
        'Une lentille concave seule ne peut jamais ramener la lumière en un point.',
        'Elle ne peut pas focaliser un rayon de soleil, enflammer du papier, ni projeter une image sur un écran.',
        "Ce qu'elle produit à la place est plus subtil — cela commence par un point qui n'existe pas.",
    ],
    [
        'Suivez un rayon parallèle à sa sortie du verre.',
        "Il en sort incliné loin de l'axe, et ses semblables ne se croisent jamais — de l'autre côté, ils ne font que s'étaler.",
        "Mais prolongez les rayons sortants vers l'arrière, dans l'œil de l'esprit, et ils convergent après tout : chacun remonte à un point unique du côté proche.",
        "Ce point est le foyer de la lentille concave — un foyer virtuel : l'endroit d'où la lumière se comporte comme si elle venait, bien qu'aucun rayon ne l'ait traversé.",
        "La comptabilité le marque : la distance focale d'une lentille convergente s'écrit positive, celle d'une divergente négative.",
        "Le signe moins est le reçu d'une rencontre qui n'a jamais lieu.",
        "Imaginaire, mais précis : étalez un faisceau à travers la lentille sur un écran et la tache s'élargit à un rythme fixé par cette distance — remonter cet élargissement à rebours est la façon dont un opticien mesure une lentille qui ne forme aucune image.",
        "Ce que cette mesure fait à un appareil photo — et pourquoi c'est elle qui décide de l'angle de l'image — est tout le sujet du prochain épisode.",
    ],
    [
        "Parce que les rayons ne se rencontrent jamais, une lentille concave ne forme qu'un seul type d'image.",
        "Quoi qui se tienne devant elle, près ou loin, son image est virtuelle : droite, plus petite, du même côté du verre que l'objet, visible seulement à travers la lentille elle-même.",
        'Une vue du monde en permanence rétrécie et largement étalée.',
        "L'image virtuelle se situe entre la lentille et son foyer, tout contre le verre, droite où que se tienne l'objet — les images convexes basculent à mesure que l'objet bouge ; la concave ne change jamais son histoire.",
        "Et c'est une qualité, pas un défaut.",
        "Le judas d'une porte commence par un verre divergent : depuis l'intérieur, une lentille montre tout le couloir comme une miniature droite qu'aucun écran ne pourrait capter.",
        'Regardez cette page à travers une lentille concave : les lettres rétrécissent, nettes et diminuées, comme si la page avait reculé.',
        'Une lentille qui ne fait que des images fictives semble être une bien piètre lentille.',
        "C'est, au contraire, une spécialiste — avec deux grands travaux qui l'attendent.",
        'Le premier consiste à corriger un œil qui focalise trop bien.',
    ],
    [
        "L'œil myope — la myopie — rassemble trop fort, ou est trop long d'avant en arrière : les scènes lointaines se focalisent devant la rétine et s'étalent de nouveau avant d'y arriver, si bien que le monde arrive flou.",
        "Placez une lentille concave devant cet œil et le calcul se répare — l'ordonnance s'écrit avec un signe moins pour exactement cette raison.",
        'Les lunettes étalent un peu les rayons entrants ; le cristallin les rassemble à partir de ce départ plus large ; et le foyer glisse en arrière sur la rétine, là où il devait être.',
        'Les premiers télescopes réfracteurs réalisaient le même appariement par accident : un objectif convexe pour rassembler, un oculaire concave à travers lequel regarder.',
        "À l'intérieur de chaque objectif sérieux d'appareil photo, les éléments négatifs travaillent à côté des positifs, chacun défaisant les excès de l'autre, aucun ne pouvant faire le travail seul.",
        'Pourquoi un concepteur marierait les deux formes — quelle erreur ce mariage annule — est une histoire que cette section vous doit, racontée dans trois épisodes.',
    ],
]


ES = [
    [
        'Ahueca el vidrio en su lugar: fino en el centro, grueso en el borde — ambas caras ahuecadas, o una ahuecada y la otra plana.',
        'Esto es una lente cóncava: donde la convexa reúne, la cóncava dispersa.',
        'Un haz paralelo sale del vidrio más extendido de lo que llegó, divergiendo, como si desenfocara el mundo.',
        'Una vez más, dos nombres para una misma cosa: cóncava por la forma, divergente por el comportamiento.',
        'Las dos desviaciones siguen ocurriendo, una en cada superficie, con la refracción haciendo la dirección como antes; pero las superficies ahora se inclinan hacia el otro lado, así que cada desviación lanza su rayo hacia afuera.',
        'Una lente cóncava por sí sola nunca puede llevar la luz a un punto.',
        'No puede enfocar un rayo de sol, encender papel, ni proyectar una imagen sobre una pantalla.',
        'Lo que produce en cambio es más sutil — comienza con un punto que no existe.',
    ],
    [
        'Sigue un rayo paralelo al salir del vidrio.',
        'Sale inclinado lejos del eje, y sus compañeros nunca se cruzan — al otro lado, solo se extienden.',
        'Pero extiende los rayos que salen hacia atrás, en el ojo de la mente, y convergen después de todo: cada uno se remonta a un único punto en el lado cercano.',
        'Ese punto es el punto focal de la lente cóncava — un punto focal virtual: el lugar desde el que la luz se comporta como si hubiera venido, aunque ningún rayo haya pasado por él.',
        'Las cuentas lo marcan: la distancia focal de una lente convergente se escribe positiva, la de una divergente negativa.',
        'El signo menos es el recibo de un encuentro que nunca ocurre.',
        'Imaginario, pero definido: extiende un haz a través de la lente sobre una pantalla y la mancha se ensancha a un ritmo fijado por esa distancia — trazar ese ensanchamiento hacia atrás es como un óptico mide una lente que no forma imagen alguna.',
        'Lo que esa medida le hace a una cámara — y por qué es ella la que decide el ángulo de la imagen — es todo el tema del próximo episodio.',
    ],
    [
        'Como los rayos nunca se encuentran, una lente cóncava forma un solo tipo de imagen.',
        'Sea lo que sea que esté frente a ella, cerca o lejos, su imagen es virtual: derecha, más pequeña, en el propio lado del objeto respecto del vidrio, vista solo a través de la lente misma.',
        'Una vista del mundo permanentemente encogida y ampliamente extendida.',
        'La imagen virtual se sitúa entre la lente y su punto focal, pegada al vidrio, derecha dondequiera que esté el objeto — las imágenes convexas se vuelcan a medida que el objeto se mueve; la cóncava nunca cambia su historia.',
        'Y eso es una virtud, no un fracaso.',
        'La mirilla de una puerta empieza con vidrio divergente: desde dentro, una lente muestra todo el pasillo como una miniatura derecha que ninguna pantalla podría captar.',
        'Mira esta página a través de una lente cóncava: las letras se encogen, nítidas y disminuidas, como si la página hubiera retrocedido.',
        'Una lente que solo hace imágenes de mentira suena como una lente pobre.',
        'Es, en cambio, una especialista — con dos grandes trabajos esperándola.',
        'El primero es corregir un ojo que enfoca demasiado bien.',
    ],
    [
        'El ojo miope — la miopía — reúne con demasiada fuerza, o es demasiado largo de adelante hacia atrás: las escenas lejanas se enfocan delante de la retina y se extienden de nuevo antes de aterrizar, así que el mundo llega borroso.',
        'Pon una lente cóncava frente a ese ojo y la aritmética se cura — la receta se escribe con un signo menos por exactamente esta razón.',
        'Las gafas extienden un poco los rayos entrantes; el cristalino los reúne desde ese comienzo más amplio; y el foco se desliza hacia atrás hasta la retina, donde pertenecía.',
        'Los primeros telescopios refractores hicieron el mismo emparejamiento por accidente: un objetivo convexo para reunir, un ocular cóncavo para mirar a través de él.',
        'Dentro de cada objetivo serio de cámara, los elementos negativos trabajan junto a los positivos, cada uno deshaciendo los excesos del otro, sin que ninguno pueda hacer el trabajo solo.',
        'Por qué un diseñador casaría las dos formas — qué error cancela ese matrimonio — es una historia que esta sección te debe, contada dentro de tres episodios.',
    ],
]


IT = [
    [
        "Incava il vetro, invece: sottile al centro, spesso al bordo — entrambe le facce incavate, o una incavata e l'altra piatta.",
        'Questa è una lente concava: dove la convessa raccoglie, la concava disperde.',
        'Un fascio parallelo esce dal vetro più allargato di come è arrivato, divergendo, come se sfocasse il mondo.',
        'Ancora una volta, due nomi per una stessa cosa: concava per la forma, divergente per il comportamento.',
        "Le due deviazioni avvengono ancora, una a ciascuna superficie, con la rifrazione che fa da guida come prima; ma le superfici ora pendono dall'altra parte, così ogni deviazione lancia il suo raggio verso l'esterno.",
        'Una lente concava da sola non può mai portare la luce in un punto.',
        "Non può mettere a fuoco un raggio di sole, incendiare la carta, né proiettare un'immagine su uno schermo.",
        'Ciò che produce invece è più sottile — inizia con un punto che non esiste.',
    ],
    [
        'Segui un raggio parallelo mentre esce dal vetro.',
        "Esce inclinato lontano dall'asse, e i suoi compagni non si incrociano mai — dall'altra parte, si allargano soltanto.",
        "Ma estendi i raggi in uscita all'indietro, nell'occhio della mente, e convergono dopotutto: ognuno risale a un unico punto sul lato vicino.",
        'Quel punto è il punto focale della lente concava — un punto focale virtuale: il luogo da cui la luce si comporta come se fosse venuta, anche se nessun raggio lo ha attraversato.',
        'La contabilità lo segna: la lunghezza focale di una lente convergente si scrive positiva, quella di una divergente negativa.',
        'Il segno meno è la ricevuta di un incontro che non avviene mai.',
        "Immaginario, ma definito: allarga un fascio attraverso la lente su uno schermo e la macchia si allarga a un ritmo fissato da quella distanza — ripercorrere quell'allargamento all'indietro è il modo in cui un ottico misura una lente che non forma alcuna immagine.",
        "Che cosa faccia quella misura a una fotocamera — e perché sia essa a decidere l'angolo dell'immagine — è l'intero argomento del prossimo episodio.",
    ],
    [
        'Poiché i raggi non si incontrano mai, una lente concava forma un solo tipo di immagine.',
        "Qualunque cosa stia davanti a essa, vicino o lontano, la sua immagine è virtuale: diritta, più piccola, sullo stesso lato del vetro dell'oggetto, vista solo attraverso la lente stessa.",
        'Una veduta del mondo permanentemente rimpicciolita e ampiamente allargata.',
        "L'immagine virtuale si trova tra la lente e il suo punto focale, vicina contro il vetro, diritta ovunque si trovi l'oggetto — le immagini convesse si capovolgono mentre l'oggetto si muove; la concava non cambia mai la sua storia.",
        'E questa è una caratteristica, non un fallimento.',
        "Lo spioncino di una porta inizia con un vetro divergente: dall'interno, una lente mostra l'intero corridoio come una miniatura diritta che nessuno schermo potrebbe catturare.",
        'Guarda questa pagina attraverso una lente concava: le lettere si rimpiccioliscono, nitide e diminuite, come se la pagina fosse indietreggiata.',
        'Una lente che fa solo immagini finte sembra una lente ben povera.',
        "È, invece, una specialista — con due grandi lavori che l'aspettano.",
        'Il primo è correggere un occhio che mette a fuoco troppo bene.',
    ],
    [
        "L'occhio miope — la miopia — raccoglie troppo forte, o è troppo lungo da davanti a dietro: le scene lontane si focalizzano davanti alla retina e si allargano di nuovo prima di arrivarci, così il mondo arriva sfocato.",
        "Metti una lente concava davanti a quell'occhio e l'aritmetica guarisce — la prescrizione si scrive con un segno meno per esattamente questo motivo.",
        "Gli occhiali allargano un poco i raggi in arrivo; il cristallino li raccoglie da quell'inizio più ampio; e il fuoco scivola indietro fino alla retina, dove doveva stare.",
        'I primi telescopi rifrattori fecero lo stesso accoppiamento per caso: un obiettivo convesso per raccogliere, un oculare concavo attraverso cui guardare.',
        "Dentro ogni serio obiettivo fotografico, gli elementi negativi lavorano accanto a quelli positivi, ognuno annullando gli eccessi dell'altro, nessuno capace di fare il lavoro da solo.",
        'Perché un progettista sposerebbe le due forme — quale errore quel matrimonio annulli — è una storia che questa sezione ti deve, raccontata tra tre episodi.',
    ],
]


PT_BR = [
    [
        'Escave o vidro, em vez disso: fino no meio, grosso na borda — as duas faces escavadas, ou uma escavada e a outra plana.',
        'Esta é uma lente côncava: onde a convexa reúne, a côncava espalha.',
        'Um feixe paralelo sai do vidro mais espalhado do que chegou, divergindo, como se desfocasse o mundo.',
        'Mais uma vez, dois nomes para uma mesma coisa: côncava pela forma, divergente pelo comportamento.',
        'As duas curvas ainda acontecem, uma em cada superfície, com a refração fazendo a direção como antes; mas as superfícies agora se inclinam para o outro lado, então cada curva joga seu raio para fora.',
        'Uma lente côncava sozinha nunca pode levar a luz a um ponto.',
        'Ela não pode focalizar um raio de sol, incendiar papel, nem projetar uma imagem em uma tela.',
        'O que ela faz em vez disso é mais sutil — começa com um ponto que não existe.',
    ],
    [
        'Siga um raio paralelo saindo do vidro.',
        'Ele sai inclinado para longe do eixo, e seus companheiros nunca se cruzam — do outro lado, eles apenas se espalham.',
        'Mas estenda os raios que saem para trás, no olho da mente, e eles convergem afinal: cada um remonta a um único ponto no lado próximo.',
        'Esse ponto é o ponto focal da lente côncava — um ponto focal virtual: o lugar de onde a luz se comporta como se tivesse vindo, embora nenhum raio tenha passado por ele.',
        'A contabilidade marca isso: a distância focal de uma lente convergente é escrita como positiva, a de uma divergente como negativa.',
        'O sinal de menos é o recibo de um encontro que nunca acontece.',
        'Imaginário, mas definido: espalhe um feixe através da lente sobre uma tela e a mancha se alarga em um ritmo definido por essa distância — traçar esse alargamento para trás é como um óptico mede uma lente que não forma imagem alguma.',
        'O que essa medida faz com uma câmera — e por que é ela que decide o ângulo da imagem — é todo o assunto do próximo episódio.',
    ],
    [
        'Como os raios nunca se encontram, uma lente côncava forma apenas um tipo de imagem.',
        'O que quer que esteja na frente dela, perto ou longe, sua imagem é virtual: direita, menor, no próprio lado do objeto em relação ao vidro, vista apenas através da própria lente.',
        'Uma visão do mundo permanentemente encolhida e amplamente espalhada.',
        'A imagem virtual fica entre a lente e seu ponto focal, encostada no vidro, direita onde quer que o objeto esteja — as imagens convexas viram conforme o objeto se move; a côncava nunca muda sua história.',
        'E isso é uma vantagem, não uma falha.',
        'O olho mágico de uma porta começa com vidro divergente: de dentro, uma lente mostra todo o corredor como uma miniatura direita que nenhuma tela poderia captar.',
        'Olhe para esta página através de uma lente côncava: as letras encolhem, nítidas e diminuídas, como se a página tivesse recuado.',
        'Uma lente que só faz imagens de faz de conta parece um tipo bem pobre de lente.',
        'Ela é, em vez disso, uma especialista — com dois grandes trabalhos esperando por ela.',
        'O primeiro é corrigir um olho que focaliza bem demais.',
    ],
    [
        'O olho míope — a miopia — reúne com força demais, ou é longo demais da frente para trás: as cenas distantes se focalizam na frente da retina e se espalham de novo antes de chegar, então o mundo chega borrado.',
        'Coloque uma lente côncava na frente desse olho e a aritmética se cura — a receita é escrita com um sinal de menos por exatamente esse motivo.',
        'Os óculos espalham um pouco os raios que chegam; o cristalino os reúne a partir desse começo mais amplo; e o foco desliza para trás até a retina, onde devia estar.',
        'Os primeiros telescópios refratores fizeram a mesma combinação por acidente: uma objetiva convexa para reunir, uma ocular côncava para olhar através dela.',
        'Dentro de cada objetiva séria de câmera, os elementos negativos trabalham ao lado dos positivos, cada um desfazendo os excessos do outro, nenhum capaz de fazer o trabalho sozinho.',
        'Por que um projetista casaria as duas formas — que erro esse casamento cancela — é uma história que esta seção deve a você, contada daqui a três episódios.',
    ],
]


PT_PT = [
    [
        'Escave o vidro, em vez disso: fino no meio, grosso no rebordo — as duas faces escavadas, ou uma escavada e a outra plana.',
        'Esta é uma lente côncava: onde a convexa reúne, a côncava espalha.',
        'Um feixe paralelo sai do vidro mais espalhado do que chegou, a divergir, como se estivesse a desfocar o mundo.',
        'Mais uma vez, dois nomes para a mesma coisa: côncava pela forma, divergente pelo comportamento.',
        'As duas curvas continuam a acontecer, uma em cada superfície, com a refração a fazer a direção como antes; mas as superfícies inclinam-se agora para o outro lado, por isso cada curva atira o seu raio para fora.',
        'Uma lente côncava sozinha nunca pode levar a luz a um ponto.',
        'Não pode focar um raio de sol, incendiar papel, nem projetar uma imagem num ecrã.',
        'O que ela faz em vez disso é mais subtil — começa com um ponto que não existe.',
    ],
    [
        'Siga um raio paralelo a sair do vidro.',
        'Ele sai inclinado para longe do eixo, e os seus companheiros nunca se cruzam — do outro lado, apenas se espalham.',
        'Mas estenda os raios que saem para trás, no olho da mente, e eles convergem afinal: cada um remonta a um único ponto no lado próximo.',
        'Esse ponto é o ponto focal da lente côncava — um ponto focal virtual: o lugar de onde a luz se comporta como se tivesse vindo, embora nenhum raio tenha passado por ele.',
        'A contabilidade marca-o: a distância focal de uma lente convergente escreve-se positiva, a de uma divergente negativa.',
        'O sinal de menos é o recibo de um encontro que nunca acontece.',
        'Imaginário, mas definido: espalhe um feixe através da lente sobre um ecrã e a mancha alarga-se a um ritmo definido por essa distância — traçar esse alargamento para trás é a forma como um ótico mede uma lente que não forma imagem alguma.',
        'O que essa medida faz a uma câmara — e por que é ela que decide o ângulo da imagem — é todo o tema do próximo episódio.',
    ],
    [
        'Como os raios nunca se encontram, uma lente côncava forma apenas um tipo de imagem.',
        'O que quer que esteja à frente dela, perto ou longe, a sua imagem é virtual: direita, mais pequena, no próprio lado do objeto em relação ao vidro, vista apenas através da própria lente.',
        'Uma visão do mundo permanentemente encolhida e amplamente espalhada.',
        'A imagem virtual fica entre a lente e o seu ponto focal, encostada ao vidro, direita independentemente de onde o objeto esteja — as imagens convexas viram-se à medida que o objeto se move; a côncava nunca muda a sua história.',
        'E isso é uma vantagem, não uma falha.',
        'O olho mágico de uma porta começa com vidro divergente: a partir de dentro, uma lente mostra todo o corredor como uma miniatura direita que nenhum ecrã poderia captar.',
        'Olhe para esta página através de uma lente côncava: as letras encolhem, nítidas e diminuídas, como se a página tivesse recuado.',
        'Uma lente que só faz imagens a fingir parece um tipo bem pobre de lente.',
        'É, em vez disso, uma especialista — com dois grandes trabalhos à sua espera.',
        'O primeiro é corrigir um olho que foca bem demais.',
    ],
    [
        'O olho míope — a miopia — reúne com força a mais, ou é comprido a mais da frente para trás: as cenas distantes focam-se à frente da retina e espalham-se outra vez antes de lá chegarem, por isso o mundo chega desfocado.',
        'Coloque uma lente côncava à frente desse olho e a aritmética cura-se — a receita escreve-se com um sinal de menos por exatamente esse motivo.',
        'Os óculos espalham um pouco os raios que chegam; o cristalino reúne-os a partir desse começo mais amplo; e o foco desliza para trás até à retina, onde devia estar.',
        'Os primeiros telescópios refratores fizeram o mesmo emparelhamento por acidente: uma objetiva convexa para reunir, uma ocular côncava para olhar através dela.',
        'Dentro de cada objetiva séria de câmara, os elementos negativos trabalham ao lado dos positivos, cada um a desfazer os excessos do outro, nenhum capaz de fazer o trabalho sozinho.',
        'Porque casaria um projetista as duas formas — que erro esse casamento cancela — é uma história que esta secção ainda lhe deve, contada daqui a três episódios.',
    ],
]


ZH = [
    [
        '改为把玻璃向内挖：中间薄，边缘厚——两个面都挖空，或者一个挖空，一个保持平坦。',
        '这就是凹透镜：凸透镜会聚光线，凹透镜则发散光线。',
        '一束平行光线穿过玻璃后，会比来时散得更开，呈发散状，就好像在让世界失去焦点一样。',
        '再一次，一个事物有两个名字：凹是形状，发散是行为。',
        '两次折弯仍然会发生，每一个表面一次，折射像之前一样引导；但表面现在朝另一个方向倾斜，所以每一次折弯都把光线抛向外侧。',
        '单靠一块凹透镜，永远无法把光汇聚到一个点上。',
        '它不能聚焦一束阳光，不能点燃纸张，不能把图像投射到屏幕上。',
        '它所产生的东西反而更微妙——它始于一个并不存在的点。',
    ],
    [
        '跟随一条平行光线穿出玻璃。',
        '它斜着远离光轴射出，它的同伴永远不会相交——在另一侧，它们只会散开。',
        '但把射出的光线向后延长，在脑海中想象，它们终究还是会汇聚：每一条都追溯到近侧的一个点。',
        '那个点就是凹透镜的焦点——一个虚焦点：光的行为就好像它是从那里发出的，尽管没有任何光线穿过它。',
        '记账上标明了这一点：会聚透镜的焦距写成正数，发散透镜的写成负数。',
        '这个负号，就是一场从未发生的会面的收据。',
        '它是虚构的，但并不含糊：让一束光穿过透镜照到屏幕上，光斑会以由那个距离决定的速率变宽——把这种变宽向后追溯，正是验光师测量一块不形成任何图像的透镜的方法。',
        '这个量度对相机会做什么——以及为什么是它决定了画面的角度——是下一集的全部主题。',
    ],
    [
        '因为光线永远不会相遇，凹透镜只形成一种图像。',
        '无论什么东西站在它前面，近也好远也好，它的图像都是虚像：正立的，更小，位于玻璃的物体同一侧，只有透过透镜本身才能看到。',
        '一种永久缩小、广泛展开的世界景象。',
        '虚像位于透镜和它的焦点之间，紧贴着玻璃，无论物体站在哪里都保持正立——凸透镜的图像会随着物体的移动而翻转；凹透镜从不改变它的说法。',
        '而这是一个特点，而不是一个失败。',
        '门上的猫眼以发散玻璃开始：从里面看，一块透镜就能把整个走廊呈现为一个正立的微缩图景，任何屏幕都无法捕捉。',
        '透过凹透镜看这一页：字母会缩小，清晰而变小，就好像这一页向后退了一样。',
        '一块只能制造假装图像的透镜，听起来像是一种很差劲的透镜。',
        '恰恰相反，它是一个专家——有两个伟大的工作在等待着它。',
        '第一个工作是修复一只聚焦能力太强的眼睛。',
    ],
    [
        '近视的眼睛——近视眼——汇聚能力太强，或者前后太长：远处的景象在视网膜前方聚焦，落下之前又已经散开，所以世界到达时是模糊的。',
        '在那只眼睛前面放一块凹透镜，算术就痊愈了——处方用负号书写，正是出于这个原因。',
        '眼镜让射入的光线稍微散开；晶状体从那个更宽的起点汇聚它们；焦点就向后滑动，落到视网膜上，也就是它本该在的地方。',
        '最早的折射望远镜偶然地做出了同样的配对：一个凸物镜来汇聚，一个凹目镜供人透过它观看。',
        '在每一个严肃的相机镜头内部，负透镜元件在正透镜元件旁边工作，每一个都消除另一个的过度之处，没有一个能独自完成工作。',
        '为什么设计师会把这两种形状结合在一起——这种结合抵消了什么误差——是这一节欠你的一个故事，它将在三集之后讲述。',
    ],
]


PA = [
    [
        "ਇਸ ਦੀ ਬਜਾਏ ਸ਼ੀਸ਼ੇ ਨੂੰ ਅੰਦਰ ਵੱਲ ਖੋਦੋ: ਵਿਚਕਾਰ ਪਤਲਾ, ਕਿਨਾਰੇ 'ਤੇ ਮੋਟਾ — ਦੋਵੇਂ ਸਤਹਾਂ ਖੋਦੀਆਂ ਹੋਈਆਂ, ਜਾਂ ਇੱਕ ਖੋਦੀ ਹੋਈ, ਦੂਜੀ ਸਮਤਲ।",
        'ਇਹ ਇੱਕ ਅਵਤਲ ਲੈਂਸ ਹੈ: ਜਿੱਥੇ ਉਤਲ ਇਕੱਠਾ ਕਰਦਾ ਹੈ, ਉੱਥੇ ਅਵਤਲ ਖਿੰਡਾਉਂਦਾ ਹੈ।',
        'ਇੱਕ ਸਮਾਨਾਂਤਰ ਗੁੱਛਾ ਸ਼ੀਸ਼ੇ ਵਿੱਚੋਂ ਆਪਣੇ ਆਉਣ ਨਾਲੋਂ ਵਧੇਰੇ ਫੈਲਿਆ ਹੋਇਆ ਨਿਕਲਦਾ ਹੈ, ਅਪਸਾਰੀ ਹੁੰਦਾ ਹੋਇਆ, ਜਿਵੇਂ ਦੁਨੀਆ ਨੂੰ ਅਣ-ਫੋਕਸ ਕਰ ਰਿਹਾ ਹੋਵੇ।',
        'ਇੱਕ ਵਾਰ ਫਿਰ, ਇੱਕ ਚੀਜ਼ ਦੇ ਦੋ ਨਾਮ: ਆਕਾਰ ਲਈ ਅਵਤਲ, ਵਿਵਹਾਰ ਲਈ ਅਪਸਾਰੀ।',
        "ਦੋਵੇਂ ਮੋੜ ਅਜੇ ਵੀ ਵਾਪਰਦੇ ਹਨ, ਹਰ ਸਤਹ 'ਤੇ ਇੱਕ, ਅਪਵਰਤਨ ਪਹਿਲਾਂ ਵਾਂਗ ਸਟੀਅਰਿੰਗ ਕਰਦਾ ਹੋਇਆ; ਪਰ ਸਤਹਾਂ ਹੁਣ ਦੂਜੇ ਪਾਸੇ ਝੁਕਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਹਰ ਮੋੜ ਆਪਣੀ ਕਿਰਨ ਨੂੰ ਬਾਹਰ ਵੱਲ ਸੁੱਟਦਾ ਹੈ।",
        "ਇੱਕ ਅਵਤਲ ਲੈਂਸ ਇਕੱਲਾ ਕਦੇ ਵੀ ਰੋਸ਼ਨੀ ਨੂੰ ਇੱਕ ਬਿੰਦੂ 'ਤੇ ਨਹੀਂ ਲਿਆ ਸਕਦਾ।",
        "ਇਹ ਸੂਰਜ ਦੀ ਕਿਰਨ ਨੂੰ ਫੋਕਸ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਕਾਗਜ਼ ਨੂੰ ਅੱਗ ਨਹੀਂ ਲਗਾ ਸਕਦਾ, ਕਿਸੇ ਸਕ੍ਰੀਨ 'ਤੇ ਤਸਵੀਰ ਨਹੀਂ ਸੁੱਟ ਸਕਦਾ।",
        'ਇਸਦੀ ਬਜਾਏ ਇਹ ਜੋ ਬਣਾਉਂਦਾ ਹੈ ਉਹ ਵਧੇਰੇ ਸੂਖਮ ਹੈ — ਇਹ ਇੱਕ ਅਜਿਹੇ ਬਿੰਦੂ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ ਜੋ ਮੌਜੂਦ ਨਹੀਂ ਹੈ।',
    ],
    [
        'ਸ਼ੀਸ਼ੇ ਵਿੱਚੋਂ ਨਿਕਲਦੀ ਇੱਕ ਸਮਾਨਾਂਤਰ ਕਿਰਨ ਦਾ ਪਿੱਛਾ ਕਰੋ।',
        'ਇਹ ਧੁਰੇ ਤੋਂ ਦੂਰ ਝੁਕਦੀ ਹੋਈ ਨਿਕਲਦੀ ਹੈ, ਅਤੇ ਇਸਦੇ ਸਾਥੀ ਕਦੇ ਪਾਰ ਨਹੀਂ ਹੁੰਦੇ — ਦੂਜੇ ਪਾਸੇ, ਉਹ ਸਿਰਫ ਫੈਲਦੇ ਹਨ।',
        'ਪਰ ਨਿਕਲਦੀਆਂ ਕਿਰਨਾਂ ਨੂੰ ਪਿੱਛੇ ਵੱਲ ਵਧਾਓ, ਮਨ ਦੀ ਅੱਖ ਵਿੱਚ, ਅਤੇ ਉਹ ਆਖਰਕਾਰ ਇਕੱਠੀਆਂ ਹੋ ਜਾਂਦੀਆਂ ਹਨ: ਹਰ ਇੱਕ ਨੇੜਲੇ ਪਾਸੇ ਇੱਕੋ ਬਿੰਦੂ ਤੱਕ ਵਾਪਸ ਜਾਂਦੀ ਹੈ।',
        'ਉਹ ਬਿੰਦੂ ਅਵਤਲ ਲੈਂਸ ਦਾ ਫੋਕਲ ਬਿੰਦੂ ਹੈ — ਇੱਕ ਆਭਾਸੀ ਫੋਕਲ ਬਿੰਦੂ: ਉਹ ਥਾਂ ਜਿੱਥੋਂ ਰੋਸ਼ਨੀ ਇਸ ਤਰ੍ਹਾਂ ਵਿਵਹਾਰ ਕਰਦੀ ਹੈ ਜਿਵੇਂ ਇਹ ਉੱਥੋਂ ਆਈ ਹੋਵੇ, ਹਾਲਾਂਕਿ ਕੋਈ ਵੀ ਕਿਰਨ ਇਸ ਵਿੱਚੋਂ ਨਹੀਂ ਲੰਘੀ।',
        'ਹਿਸਾਬ-ਕਿਤਾਬ ਇਸਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ: ਇੱਕ ਅਭਿਸਾਰੀ ਲੈਂਸ ਦੀ ਫੋਕਲ ਲੰਬਾਈ ਸਕਾਰਾਤਮਕ ਲਿਖੀ ਜਾਂਦੀ ਹੈ, ਇੱਕ ਅਪਸਾਰੀ ਲੈਂਸ ਦੀ ਨਕਾਰਾਤਮਕ।',
        'ਘਟਾਓ ਦਾ ਚਿੰਨ੍ਹ ਇੱਕ ਅਜਿਹੀ ਮੁਲਾਕਾਤ ਦੀ ਰਸੀਦ ਹੈ ਜੋ ਕਦੇ ਨਹੀਂ ਹੁੰਦੀ।',
        "ਕਾਲਪਨਿਕ, ਪਰ ਨਿਸ਼ਚਿਤ: ਲੈਂਸ ਰਾਹੀਂ ਇੱਕ ਸਕ੍ਰੀਨ 'ਤੇ ਇੱਕ ਕਿਰਨ ਫੈਲਾਓ ਅਤੇ ਧੱਬਾ ਉਸ ਦੂਰੀ ਦੁਆਰਾ ਨਿਰਧਾਰਤ ਦਰ 'ਤੇ ਚੌੜਾ ਹੁੰਦਾ ਹੈ — ਉਸ ਚੌੜਾ ਹੋਣ ਨੂੰ ਪਿੱਛੇ ਵੱਲ ਖੋਜਣਾ ਹੀ ਉਹ ਤਰੀਕਾ ਹੈ ਜਿਸ ਨਾਲ ਇੱਕ ਆਪਟੀਸ਼ੀਅਨ ਇੱਕ ਅਜਿਹੇ ਲੈਂਸ ਨੂੰ ਮਾਪਦਾ ਹੈ ਜੋ ਕੋਈ ਤਸਵੀਰ ਨਹੀਂ ਬਣਾਉਂਦਾ।",
        'ਉਹ ਮਾਪ ਇੱਕ ਕੈਮਰੇ ਨਾਲ ਕੀ ਕਰਦਾ ਹੈ — ਅਤੇ ਕਿਉਂ ਇਹ ਤਸਵੀਰ ਦੇ ਕੋਣ ਦਾ ਫੈਸਲਾ ਕਰਦਾ ਹੈ — ਅਗਲੇ ਐਪੀਸੋਡ ਦਾ ਪੂਰਾ ਵਿਸ਼ਾ ਹੈ।',
    ],
    [
        'ਕਿਉਂਕਿ ਕਿਰਨਾਂ ਕਦੇ ਨਹੀਂ ਮਿਲਦੀਆਂ, ਇੱਕ ਅਵਤਲ ਲੈਂਸ ਸਿਰਫ ਇੱਕ ਕਿਸਮ ਦੀ ਤਸਵੀਰ ਬਣਾਉਂਦਾ ਹੈ।',
        'ਜੋ ਵੀ ਇਸਦੇ ਸਾਹਮਣੇ ਖੜ੍ਹਾ ਹੈ, ਨੇੜੇ ਜਾਂ ਦੂਰ, ਇਸਦੀ ਤਸਵੀਰ ਆਭਾਸੀ ਹੈ: ਸਿੱਧੀ, ਛੋਟੀ, ਸ਼ੀਸ਼ੇ ਦੇ ਵਸਤੂ ਵਾਲੇ ਪਾਸੇ ਹੀ, ਸਿਰਫ ਲੈਂਸ ਰਾਹੀਂ ਹੀ ਵੇਖੀ ਜਾਂਦੀ ਹੈ।',
        "ਦੁਨੀਆ ਦਾ ਇੱਕ ਸਥਾਈ ਤੌਰ 'ਤੇ ਸੁੰਗੜਿਆ ਹੋਇਆ, ਵਿਆਪਕ ਤੌਰ 'ਤੇ ਫੈਲਿਆ ਹੋਇਆ ਦ੍ਰਿਸ਼।",
        'ਆਭਾਸੀ ਤਸਵੀਰ ਲੈਂਸ ਅਤੇ ਇਸਦੇ ਫੋਕਲ ਬਿੰਦੂ ਦੇ ਵਿਚਕਾਰ, ਸ਼ੀਸ਼ੇ ਦੇ ਬਿਲਕੁਲ ਨੇੜੇ ਬੈਠਦੀ ਹੈ, ਸਿੱਧੀ ਭਾਵੇਂ ਵਸਤੂ ਕਿਤੇ ਵੀ ਖੜ੍ਹੀ ਹੋਵੇ — ਉਤਲ ਤਸਵੀਰਾਂ ਵਸਤੂ ਦੇ ਹਿੱਲਣ ਨਾਲ ਉਲਟਦੀਆਂ ਹਨ; ਅਵਤਲ ਕਦੇ ਆਪਣੀ ਕਹਾਣੀ ਨਹੀਂ ਬਦਲਦਾ।',
        'ਅਤੇ ਇਹ ਇੱਕ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ, ਅਸਫਲਤਾ ਨਹੀਂ।',
        'ਦਰਵਾਜ਼ੇ ਦਾ ਪੀਪਹੋਲ ਅਪਸਾਰੀ ਸ਼ੀਸ਼ੇ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ: ਅੰਦਰੋਂ, ਇੱਕ ਲੈਂਸ ਪੂਰੇ ਹਾਲਵੇਅ ਨੂੰ ਇੱਕ ਸਿੱਧੇ ਛੋਟੇ ਰੂਪ ਵਜੋਂ ਦਿਖਾਉਂਦਾ ਹੈ ਜਿਸਨੂੰ ਕੋਈ ਸਕ੍ਰੀਨ ਨਹੀਂ ਫੜ ਸਕਦੀ।',
        'ਇੱਕ ਅਵਤਲ ਲੈਂਸ ਰਾਹੀਂ ਇਸ ਪੰਨੇ ਨੂੰ ਵੇਖੋ: ਅੱਖਰ ਸੁੰਗੜ ਜਾਂਦੇ ਹਨ, ਸਪੱਸ਼ਟ ਅਤੇ ਘਟੇ ਹੋਏ, ਜਿਵੇਂ ਪੰਨਾ ਪਿੱਛੇ ਹਟ ਗਿਆ ਹੋਵੇ।',
        'ਇੱਕ ਲੈਂਸ ਜੋ ਸਿਰਫ ਦਿਖਾਵੇ ਦੀਆਂ ਤਸਵੀਰਾਂ ਬਣਾਉਂਦਾ ਹੈ, ਇੱਕ ਮਾੜੀ ਕਿਸਮ ਦਾ ਲੈਂਸ ਲੱਗਦਾ ਹੈ।',
        'ਇਹ, ਇਸਦੀ ਬਜਾਏ, ਇੱਕ ਮਾਹਰ ਹੈ — ਇਸਦੀ ਉਡੀਕ ਵਿੱਚ ਦੋ ਵੱਡੇ ਕੰਮ ਹਨ।',
        'ਪਹਿਲਾ ਕੰਮ ਇੱਕ ਅਜਿਹੀ ਅੱਖ ਨੂੰ ਠੀਕ ਕਰਨਾ ਹੈ ਜੋ ਬਹੁਤ ਚੰਗੀ ਤਰ੍ਹਾਂ ਫੋਕਸ ਕਰਦੀ ਹੈ।',
    ],
    [
        'ਨਿਕਟ-ਦ੍ਰਿਸ਼ਟੀ ਵਾਲੀ ਅੱਖ — ਮਾਇਓਪੀਆ — ਬਹੁਤ ਜ਼ੋਰ ਨਾਲ ਇਕੱਠਾ ਕਰਦੀ ਹੈ, ਜਾਂ ਅੱਗੇ ਤੋਂ ਪਿੱਛੇ ਤੱਕ ਬਹੁਤ ਲੰਬੀ ਚੱਲਦੀ ਹੈ: ਦੂਰ ਦੇ ਦ੍ਰਿਸ਼ ਰੈਟਿਨਾ ਦੇ ਸਾਹਮਣੇ ਫੋਕਸ ਹੋ ਜਾਂਦੇ ਹਨ ਅਤੇ ਉਤਰਨ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਫਿਰ ਫੈਲ ਜਾਂਦੇ ਹਨ, ਇਸ ਲਈ ਦੁਨੀਆ ਧੁੰਦਲੀ ਪਹੁੰਚਦੀ ਹੈ।',
        'ਉਸ ਅੱਖ ਦੇ ਸਾਹਮਣੇ ਇੱਕ ਅਵਤਲ ਲੈਂਸ ਰੱਖੋ ਅਤੇ ਹਿਸਾਬ ਠੀਕ ਹੋ ਜਾਂਦਾ ਹੈ — ਤਜਵੀਜ਼ ਘਟਾਓ ਦੇ ਚਿੰਨ੍ਹ ਨਾਲ ਠੀਕ ਇਸੇ ਕਾਰਨ ਲਿਖੀ ਜਾਂਦੀ ਹੈ।',
        "ਐਨਕਾਂ ਆਉਣ ਵਾਲੀਆਂ ਕਿਰਨਾਂ ਨੂੰ ਥੋੜ੍ਹਾ ਫੈਲਾਉਂਦੀਆਂ ਹਨ; ਅੱਖ ਦਾ ਲੈਂਸ ਉਹਨਾਂ ਨੂੰ ਉਸ ਵਧੇਰੇ ਚੌੜੀ ਸ਼ੁਰੂਆਤ ਤੋਂ ਇਕੱਠਾ ਕਰਦਾ ਹੈ; ਅਤੇ ਫੋਕਸ ਪਿੱਛੇ ਵੱਲ ਖਿਸਕ ਕੇ ਰੈਟਿਨਾ 'ਤੇ ਆ ਜਾਂਦਾ ਹੈ, ਜਿੱਥੇ ਇਹ ਹੋਣਾ ਚਾਹੀਦਾ ਸੀ।",
        'ਪਹਿਲੀਆਂ ਅਪਵਰਤਕ ਦੂਰਬੀਨਾਂ ਨੇ ਇਤਫਾਕ ਨਾਲ ਉਹੀ ਜੋੜਾ ਬਣਾਇਆ: ਇਕੱਠਾ ਕਰਨ ਲਈ ਇੱਕ ਉਤਲ ਆਬਜੈਕਟਿਵ, ਵੇਖਣ ਲਈ ਇੱਕ ਅਵਤਲ ਆਈਪੀਸ।',
        'ਹਰ ਗੰਭੀਰ ਕੈਮਰਾ ਲੈਂਸ ਦੇ ਅੰਦਰ, ਨਕਾਰਾਤਮਕ ਤੱਤ ਸਕਾਰਾਤਮਕ ਤੱਤਾਂ ਦੇ ਨਾਲ ਕੰਮ ਕਰਦੇ ਹਨ, ਹਰ ਇੱਕ ਦੂਜੇ ਦੀਆਂ ਵਧੀਕੀਆਂ ਨੂੰ ਖਤਮ ਕਰਦਾ ਹੋਇਆ, ਕੋਈ ਵੀ ਇਕੱਲਾ ਕੰਮ ਕਰਨ ਦੇ ਯੋਗ ਨਹੀਂ।',
        'ਇੱਕ ਡਿਜ਼ਾਈਨਰ ਦੋ ਆਕਾਰਾਂ ਦਾ ਵਿਆਹ ਕਿਉਂ ਕਰੇਗਾ — ਉਹ ਵਿਆਹ ਕਿਹੜੀ ਗਲਤੀ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ — ਇਹ ਇੱਕ ਕਹਾਣੀ ਹੈ ਜੋ ਇਹ ਭਾਗ ਤੁਹਾਡਾ ਕਰਜ਼ਦਾਰ ਹੈ, ਹੁਣ ਤੋਂ ਤਿੰਨ ਐਪੀਸੋਡਾਂ ਬਾਅਦ ਦੱਸੀ ਜਾਂਦੀ ਹੈ।',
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
        with open(os.path.join(SUBS, f"concave-lens.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "concave-lens.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Thin in the Middle', 2: 'The Point the Light Never Visits', 3: 'Only Virtual Images', 4: 'Fixing the Eye, and Teaming Up'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Concave Lens? ({NAMES[lang]})",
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
