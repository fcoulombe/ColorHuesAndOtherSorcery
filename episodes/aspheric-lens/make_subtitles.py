"""Subtitles for the What is an Aspheric Lens? episode — What is an Aspheric Lens?

Created Dec 21, 2026, with the episode (Ep50 of the 108-episode order). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/aspheric-lens.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/aspheric-lens.en.studio.srt (English, pre-shifted by the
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
        "L'épisode 49 a laissé un défaut sans alibi.",
        "Une surface sphérique courbe trop fortement ses rayons du bord et trop faiblement ses rayons du centre, si bien que les rayons issus d'un point ne s'accordent jamais sur un seul foyer — l'aberration sphérique, intégrée à la forme.",
        'Et pourtant, pendant des siècles, presque toutes les surfaces de lentille jamais fabriquées étaient sphériques.',
        'La raison tient à la fabrication, pas à la préférence.',
        'Frottez du verre contre du verre avec un abrasif entre eux, dans toutes les directions, assez longtemps, et la courbe qui survit est une sphère — la seule forme qui coïncide avec elle-même sous tous les angles.',
        'Le meulage produit des sphères gratuitement ; toute autre courbe doit être forcée, mesurée et conquise de haute lutte.',
        'La bonne courbe était connue sur le papier des siècles avant de pouvoir être taillée — les mathématiques en attente de la fabrication.',
        "La lentille classique est un comité de surfaces sphériques, chacune corrigeant un peu l'erreur des autres, parce qu'aucune surface ne pouvait avoir la bonne forme.",
        "Cet épisode raconte ce qui s'est passé quand une surface a enfin pu avoir la bonne forme.",
    ],
    [
        "Une lentille asphérique est une lentille dont au moins une surface n'est pas une partie de sphère.",
        "Sa courbure n'est pas constante : une valeur au centre, une autre au bord, variant en douceur — une courbe que le concepteur calcule, et non un cercle sur lequel le polisseur tombe par hasard.",
        "Consacrez-la au défaut de l'épisode 49 : façonnez la surface pour que le bord courbe ses rayons un peu moins et le centre un peu plus, et les deux arrivent au même foyer — corrigée par la géométrie, à pleine ouverture, et non négociée par un comité.",
        'Un seul élément asphérique peut faire le travail de plusieurs éléments sphériques, si bien que les objectifs sont plus petits, plus légers et souvent plus lumineux.',
        "Elle peut aussi être consacrée à d'autres erreurs de la liste de l'épisode 49, et le concepteur choisit où la correction s'applique — quelle aberration, quelle partie de l'image, quelle ouverture.",
        'La sphère avait un seul nombre : son rayon.',
        "L'asphère a une formule, et la formule peut être ciblée.",
    ],
    [
        "Une forme que le meulage refuse de produire doit être produite autrement — l'industrie conserve quatre voies.",
        "La plus ancienne consiste à meuler et à polir l'asphère, avec des outils guidés par ordinateur qui mesurent pendant qu'ils taillent — superbe, lente, et tarifée en conséquence ; certaines sont tournées au diamant sur un tour de précision, pour des instruments.",
        "La deuxième moule le verre : chauffer une ébauche jusqu'à ce qu'elle ramollisse, la presser dans un moule asphérique, et la forme sort finie ; seuls les verres adaptés au moulage sont admissibles, les moules sont coûteux et limitent la taille — mais en volume les éléments sortent identiques et bon marché.",
        "La troisième voie abandonne le verre : le plastique moulé par injection prend une forme asphérique presque gratuitement, au prix d'un matériau plus mou.",
        "La quatrième triche avec élégance — l'hybride : une fine peau de polymère moulée selon la courbe asphérique sur un élément sphérique — la stabilité du verre portant la forme du plastique.",
        "Quatre voies, un même marché : l'asphère n'est jamais gratuite, alors on l'achète là où sa correction vaut le plus.",
    ],
    [
        'Les premières asphères que quiconque ait possédées étaient des grains de verre moulé dans des lecteurs de disques, collimatant des diodes laser — le moulage du verre a grandi sur ce travail.',
        'Mais nulle part elle ne vaut plus que dans un téléphone.',
        "Un téléphone n'autorise qu'un empilement de plastique de quelques millimètres de haut, et il exige un objectif grand-angle, lumineux et net jusque dans les coins.",
        "Aucun comité de sphères ne peut être comprimé dans cet espace et faire ce travail ; il n'y a pas de place pour le comité.",
        'Un objectif de téléphone empile donc cinq, six, sept petits éléments, et pratiquement chaque surface est asphérique, moulée en plastique par millions.',
        "À l'autre bout de l'échelle des prix, la même logique garde un objectif haut de gamme portable à la main : une ou deux asphères font le travail qui demandait autrefois un fût de verre de plus.",
        "La sphère a régné pendant des siècles : c'était la forme que la fabrication pouvait produire.",
        "L'asphère est ce que deviennent les lentilles une fois que la fabrication rattrape la géométrie — et le prochain épisode met ces éléments en mouvement.",
    ],
]


ES = [
    [
        'El episodio 49 dejó un defecto sin coartada.',
        'Una superficie esférica curva demasiado sus rayos del borde y demasiado poco sus rayos del centro, de modo que los rayos procedentes de un punto nunca se ponen de acuerdo en un solo foco: aberración esférica, integrada en la forma.',
        'Y, sin embargo, durante siglos, casi todas las superficies de lente jamás fabricadas fueron esféricas.',
        'La razón es la fabricación, no la preferencia.',
        'Frota vidrio contra vidrio con abrasivo entre ellos, en todas las direcciones, durante el tiempo suficiente, y la curva que sobrevive es una esfera: la única forma que coincide consigo misma desde cualquier ángulo.',
        'El esmerilado produce esferas gratis; cualquier otra curva tiene que ser forzada, medida y conquistada a pulso.',
        'La curva correcta se conocía sobre el papel siglos antes de poder tallarse: las matemáticas a la espera de la fabricación.',
        'La lente clásica es un comité de superficies esféricas, cada uno corrigiendo un poco el error de los demás, porque a ninguna superficie se le permitía tener la forma correcta.',
        'Este episodio trata de lo que ocurrió cuando por fin se permitió que una superficie tuviera la forma correcta.',
    ],
    [
        'Una lente asférica es una lente con al menos una superficie que no forma parte de una esfera.',
        'Su curvatura no es constante: un valor en el centro, otro en el borde, variando suavemente — una curva que el diseñador calcula, no un círculo con el que el pulidor tropieza.',
        'Dedícala al defecto del episodio 49: da forma a la superficie para que el borde curve sus rayos un poco menos y el centro un poco más, y ambos llegan al mismo foco: corregida por la geometría, a plena apertura, y no negociada por un comité.',
        'Un solo elemento asférico puede hacer el trabajo de varios elementos esféricos, de modo que los objetivos resultan más pequeños, más ligeros y a menudo más luminosos.',
        'También puede dedicarse a otros errores de la lista del episodio 49, y el diseñador elige dónde se aplica la corrección: qué aberración, qué parte del encuadre, qué apertura.',
        'La esfera tenía un solo número: su radio.',
        'La asférica tiene una fórmula, y la fórmula puede orientarse.',
    ],
    [
        'Una forma que el esmerilado se niega a producir tiene que producirse de otra manera — la industria mantiene cuatro vías.',
        'La más antigua es esmerilar y pulir la asférica, con herramientas guiadas por computadora que miden mientras cortan: excelente, lenta y con un precio acorde; algunas se tornean con diamante en un torno de precisión, para instrumentos.',
        'La segunda moldea el vidrio: calentar una pieza en bruto hasta que se ablande, prensarla en un molde asférico, y la forma sale terminada; solo califican los vidrios adecuados para el moldeo, los moldes son costosos y limitan el tamaño, pero en volumen los elementos salen idénticos y baratos.',
        'La tercera vía deja atrás el vidrio: el plástico moldeado por inyección adopta una forma asférica casi gratis, al precio de un material más blando.',
        'La cuarta hace trampa con elegancia: el híbrido, una fina piel de polímero moldeada con la curva asférica sobre un elemento esférico, la estabilidad del vidrio vistiendo la forma del plástico.',
        'Cuatro vías, un mismo trato: la asférica nunca es gratis, así que se compra donde su corrección vale más.',
    ],
    [
        'Las primeras asféricas que alguien tuvo fueron motas de vidrio moldeado en reproductores de discos, colimando diodos láser: el moldeo de vidrio creció con ese trabajo.',
        'Pero en ningún lugar vale más que en un teléfono.',
        'Un teléfono permite una pila de plástico de solo unos pocos milímetros de altura, y exige un objetivo que sea gran angular, luminoso y nítido hasta las esquinas.',
        'Ningún comité de esferas puede comprimirse en ese espacio y hacer ese trabajo; no hay sitio para el comité.',
        'Así, un objetivo de teléfono apila cinco, seis, siete elementos pequeños, y prácticamente todas las superficies son asféricas, moldeadas en plástico por millones.',
        'En el otro extremo de la escala de precios, la misma lógica mantiene un objetivo insignia llevable en la mano: una o dos asféricas hacen el trabajo que antes requería un barrilete más de vidrio.',
        'La esfera reinó durante siglos: era la forma que la fabricación podía producir.',
        'La asférica es lo que las lentes llegan a ser una vez que la fabricación alcanza a la geometría, y el próximo episodio pone estos elementos en movimiento.',
    ],
]


IT = [
    [
        "L'episodio 49 ha lasciato un difetto senza alibi.",
        'Una superficie sferica piega troppo i suoi raggi al bordo e troppo poco i suoi raggi al centro, così i raggi provenienti da un punto non concordano mai su un unico fuoco — aberrazione sferica, incorporata nella forma.',
        'Eppure, per secoli, quasi ogni superficie di lente mai realizzata era sferica.',
        'Il motivo è la produzione, non la preferenza.',
        "Sfrega vetro contro vetro con della graniglia in mezzo, in ogni direzione, abbastanza a lungo, e la curva che sopravvive è una sfera — l'unica forma che coincide con se stessa da ogni angolazione.",
        'La molatura produce sfere gratis; qualsiasi altra curva deve essere forzata, misurata e conquistata a fatica.',
        'La curva giusta era nota sulla carta secoli prima di poter essere tagliata — la matematica in attesa della produzione.',
        "La lente classica è un comitato di superfici sferiche, ciascuno a correggere un po' l'errore degli altri, perché a nessuna superficie era permesso di avere la forma giusta.",
        'Questo episodio racconta cosa è successo quando a una superficie è stato finalmente permesso di avere la forma giusta.',
    ],
    [
        'Una lente asferica è una lente con almeno una superficie che non è parte di una sfera.',
        'La sua curvatura non è costante: un valore al centro, un altro al bordo, variando in modo regolare — una curva che il progettista calcola, non un cerchio in cui il molatore inciampa.',
        "Spendila per il difetto dell'episodio 49: modella la superficie in modo che il bordo pieghi i suoi raggi un po' meno e il centro un po' di più, ed entrambi arrivano allo stesso fuoco — corretta dalla geometria, a piena apertura, e non negoziata da un comitato.",
        'Un solo elemento asferico può svolgere il lavoro di diversi elementi sferici, così gli obiettivi risultano più piccoli, più leggeri e spesso più luminosi.',
        "Può essere spesa anche contro altri errori dell'elenco dell'episodio 49, e il progettista sceglie dove applicare la correzione — quale aberrazione, quale parte dell'inquadratura, quale apertura.",
        'La sfera aveva un solo numero: il suo raggio.',
        "L'asferica ha una formula, e la formula può essere mirata.",
    ],
    [
        "Una forma che la molatura si rifiuta di produrre deve essere prodotta in un altro modo — l'industria mantiene quattro vie.",
        "La più antica è molare e lucidare l'asferica, con utensili guidati dal computer che misurano mentre tagliano — superba, lenta e con un prezzo di conseguenza; alcune sono tornite al diamante su un tornio di precisione, per strumenti.",
        'La seconda stampa il vetro: riscaldare un grezzo finché non si ammorbidisce, premerlo in uno stampo asferico, e la forma esce finita; solo i vetri adatti allo stampaggio sono ammessi, gli stampi sono costosi e limitano le dimensioni — ma in volume gli elementi escono identici ed economici.',
        'La terza via lascia il vetro alle spalle: la plastica stampata a iniezione assume una forma asferica quasi gratis, al prezzo di un materiale più morbido.',
        "La quarta bara con eleganza — l'ibrido, una sottile pelle di polimero stampata nella curva asferica sopra un elemento sferico, la stabilità del vetro che indossa la forma della plastica.",
        "Quattro vie, un unico patto: l'asferica non è mai gratuita, quindi viene comprata dove la sua correzione vale di più.",
    ],
    [
        'Le prime asferiche che chiunque abbia posseduto erano granelli di vetro stampato nei lettori di dischi, a collimare diodi laser — lo stampaggio del vetro è cresciuto con quel lavoro.',
        'Ma in nessun luogo vale più che in un telefono.',
        'Un telefono concede una pila di plastica alta solo pochi millimetri, ed esige un obiettivo grandangolare, luminoso e nitido fino agli angoli.',
        "Nessun comitato di sfere può essere compresso in quello spazio e svolgere quel lavoro; non c'è posto per il comitato.",
        'Così un obiettivo telefonico impila cinque, sei, sette piccoli elementi, e praticamente ogni superficie è asferica, stampata in plastica a milioni.',
        "All'altro estremo della scala dei prezzi, la stessa logica mantiene un obiettivo di punta trasportabile a mano: una o due asferiche svolgono il lavoro che un tempo richiedeva un barilotto di vetro in più.",
        'La sfera ha regnato per secoli: era la forma che la produzione poteva realizzare.',
        "L'asferica è ciò che le lenti diventano una volta che la produzione raggiunge la geometria — e il prossimo episodio mette questi elementi in movimento.",
    ],
]


PT_BR = [
    [
        'O episódio 49 deixou um defeito sem álibi.',
        'Uma superfície esférica curva demais os seus raios da borda e de menos os seus raios do centro, de modo que os raios vindos de um ponto nunca concordam em um único foco — aberração esférica, embutida na própria forma.',
        'E, no entanto, durante séculos, quase todas as superfícies de lente já feitas eram esféricas.',
        'O motivo é a fabricação, não a preferência.',
        'Esfregue vidro contra vidro com abrasivo entre eles, em todas as direções, por tempo suficiente, e a curva que sobrevive é uma esfera — a única forma que coincide consigo mesma de qualquer ângulo.',
        'A lapidação produz esferas de graça; qualquer outra curva precisa ser forçada, medida e conquistada com esforço.',
        'A curva certa era conhecida no papel séculos antes de poder ser cortada em vidro — a matemática esperando pela fabricação.',
        'Assim, a lente clássica é um comitê de superfícies esféricas, cada um corrigindo um pouco o erro dos outros, porque nenhuma superfície tinha permissão para ter a forma certa.',
        'Este episódio é sobre o que aconteceu quando uma superfície finalmente pôde ter a forma certa.',
    ],
    [
        'Uma lente asférica é uma lente com pelo menos uma superfície que não faz parte de uma esfera.',
        'Sua curvatura não é constante: um valor no centro, outro na borda, variando suavemente — uma curva que o projetista calcula, não um círculo em que o lapidador tropeça.',
        'Gaste-a no defeito do episódio 49: modele a superfície para que a borda curve seus raios um pouco menos e o centro um pouco mais, e ambos chegam ao mesmo foco — corrigida pela geometria, em abertura total, e não negociada por um comitê.',
        'Um único elemento asférico pode fazer o trabalho de vários elementos esféricos, de modo que as objetivas ficam menores, mais leves e, muitas vezes, mais rápidas.',
        'Ela também pode ser gasta contra outros erros da lista do episódio 49, e o projetista escolhe onde a correção vai atuar — qual aberração, qual parte do quadro, qual abertura.',
        'A esfera tinha um único número: o seu raio.',
        'A asférica tem uma fórmula, e a fórmula pode ser direcionada.',
    ],
    [
        'Uma forma que a lapidação se recusa a fazer precisa ser feita de outro jeito — a indústria mantém quatro rotas.',
        'A mais antiga é lapidar e polir a asférica, com ferramentas guiadas por computador que medem enquanto cortam — excelente, lenta e com preço à altura; algumas são torneadas em diamante em um torno de precisão, para instrumentos.',
        'A segunda molda o vidro: aquecer um bloco até ele amolecer, prensá-lo em um molde asférico, e a forma sai acabada; só se qualificam os vidros adequados à moldagem, os moldes são caros e limitam o tamanho, mas, em volume, os elementos saem idênticos e baratos.',
        'A terceira rota deixa o vidro para trás: o plástico moldado por injeção assume uma forma asférica quase de graça, ao preço de um material mais macio.',
        'E a quarta trapaceia com elegância — o híbrido, uma fina camada de polímero moldada na curva asférica sobre um elemento esférico, a estabilidade do vidro vestindo a forma do plástico.',
        'Quatro rotas, um mesmo acordo: a asférica nunca é de graça, então ela é comprada onde a sua correção vale mais.',
    ],
    [
        'As primeiras asféricas que qualquer pessoa teve foram pontinhos de vidro moldado em aparelhos de disco, colimando diodos de laser — a moldagem de vidro cresceu com esse trabalho.',
        'Mas em nenhum lugar ela vale mais do que em um celular.',
        'Um celular permite uma pilha de plástico com apenas alguns milímetros de altura, e exige uma lente que seja ampla, rápida e nítida até os cantos.',
        'Nenhum comitê de esferas pode ser espremido nesse espaço e fazer esse trabalho; não há lugar para o comitê.',
        'Assim, uma lente de celular empilha cinco, seis, sete elementos pequenos, e praticamente todas as superfícies são asféricas, moldadas em plástico aos milhões.',
        'Na outra ponta da escala de preços, a mesma lógica mantém uma objetiva topo de linha carregável na mão: uma ou duas asféricas fazem o trabalho que antes exigia um cilindro a mais de vidro.',
        'A esfera reinou por séculos: era a forma que a fabricação conseguia fazer.',
        'A asférica é o que as lentes se tornam quando a fabricação alcança a geometria — e o próximo episódio coloca esses elementos em movimento.',
    ],
]


PT_PT = [
    [
        'O episódio 49 deixou um defeito sem álibi.',
        'Uma superfície esférica curva demasiado os seus raios da borda e demasiado pouco os seus raios do centro, de modo que os raios vindos de um ponto nunca concordam num único foco — aberração esférica, incorporada na própria forma.',
        'E, no entanto, durante séculos, quase todas as superfícies de lente alguma vez feitas eram esféricas.',
        'O motivo é o fabrico, não a preferência.',
        'Esfrega vidro contra vidro com abrasivo entre eles, em todas as direções, durante tempo suficiente, e a curva que sobrevive é uma esfera — a única forma que coincide consigo mesma de qualquer ângulo.',
        'A retificação produz esferas de graça; qualquer outra curva tem de ser forçada, medida e conquistada com esforço.',
        'A curva certa era conhecida no papel séculos antes de poder ser cortada em vidro — a matemática à espera do fabrico.',
        'Assim, a lente clássica é um comité de superfícies esféricas, cada um a corrigir um pouco o erro dos outros, porque a nenhuma superfície era permitido ter a forma certa.',
        'Este episódio é sobre o que aconteceu quando uma superfície finalmente pôde ter a forma certa.',
    ],
    [
        'Uma lente asférica é uma lente com pelo menos uma superfície que não faz parte de uma esfera.',
        'A sua curvatura não é constante: um valor no centro, outro na borda, variando suavemente — uma curva que o projetista calcula, em vez de um círculo em que o retificador tropeça.',
        'Gasta-a no defeito do episódio 49: molda a superfície para que a borda curve os seus raios um pouco menos e o centro um pouco mais, e ambos chegam ao mesmo foco — corrigida pela geometria, em abertura total, e não negociada por um comité.',
        'Um único elemento asférico pode fazer o trabalho de vários elementos esféricos, de modo que as objetivas ficam mais pequenas, mais leves e, muitas vezes, mais rápidas.',
        'Ela também pode ser gasta contra outros erros da lista do episódio 49, e o projetista escolhe onde a correção vai atuar — qual aberração, qual parte do enquadramento, qual abertura.',
        'A esfera tinha um único número para a descrever — o seu raio.',
        'A asférica tem uma fórmula, e a fórmula pode ser direcionada.',
    ],
    [
        'Uma forma que a retificação se recusa a fazer tem de ser feita de outra maneira — a indústria mantém quatro rotas.',
        'A mais antiga é retificar e polir a asférica, com ferramentas guiadas por computador que medem enquanto cortam — soberba, lenta e com um preço à altura; algumas são torneadas em diamante num torno de precisão, para instrumentos.',
        'A segunda molda o vidro: aquecer um bloco até ele amolecer, prensá-lo num molde asférico, e a forma sai acabada; só se qualificam os vidros adequados à moldagem, os moldes são caros e limitam o tamanho, mas, em volume, os elementos saem idênticos e baratos.',
        'A terceira rota deixa o vidro para trás: o plástico moldado por injeção assume uma forma asférica quase de graça, ao preço de um material mais macio e menos resistente ao calor.',
        'E a quarta faz batota com elegância — o híbrido, uma fina pele de polímero moldada na curva asférica sobre um elemento comum esférico, a estabilidade do vidro a vestir a forma do plástico.',
        'Quatro rotas, um mesmo acordo: a asférica nunca é de graça, por isso é comprada onde a sua correção vale mais.',
    ],
    [
        'As primeiras asféricas que qualquer pessoa alguma vez teve foram pontinhos de vidro moldado em leitores de discos, a colimar díodos laser — a moldagem de vidro cresceu com esse trabalho.',
        'Mas em nenhum lugar ela vale mais do que num telemóvel.',
        'Um telemóvel permite uma pilha de plástico com apenas alguns milímetros de altura, e exige uma objetiva que seja ampla, rápida e nítida até aos cantos.',
        'Nenhum comité de esferas pode ser espremido nesse espaço e fazer esse trabalho; não há lugar para o comité.',
        'Assim, uma objetiva de telemóvel empilha cinco, seis, sete elementos pequenos, e praticamente todas as superfícies são asféricas, moldadas em plástico aos milhões.',
        'Na outra extremidade da escala de preços, a mesma lógica mantém uma objetiva de câmara topo de gama transportável à mão: uma ou duas asféricas moldadas ou retificadas fazem o trabalho que antes exigia um cilindro a mais de vidro.',
        'A esfera reinou durante séculos porque era a forma que o fabrico conseguia fazer.',
        'A asférica é o aspeto que as lentes têm quando o fabrico alcança a geometria — e o próximo episódio põe esses elementos em movimento.',
    ],
]


ZH = [
    [
        '第 49 集留下了一个无可辩解的缺陷。',
        '球面会把边缘光线弯折得太强，把中心光线弯折得太弱，因此来自一点的光线永远无法在同一个焦点上达成一致——这就是球面像差，它内建于形状本身。',
        '然而，几个世纪以来，几乎每一个制造出来的透镜表面都是球面的。',
        '原因在于制造，而不是偏好。',
        '把玻璃夹着磨料放在一起，朝各个方向互相摩擦，磨得足够久，最后存活下来的曲线就是球面——这是唯一一种从任何角度看都与自身完全吻合的形状。',
        '研磨可以免费得到球面；任何其他曲线都必须被强行做出、被测量，并经过奋力争取。',
        '正确的曲线在纸面上被知晓了几个世纪，之后才有可能被切出来——数学一直在等待制造跟上。',
        '因此，经典透镜是一个由球面组成的委员会，每一个都纠正一点其他元件的误差，因为没有任何一个表面被允许做成正确的形状。',
        '本集讲的就是当一个表面终于被允许做成正确形状时发生了什么。',
    ],
    [
        '非球面透镜是一种至少有一个表面不是球面一部分的透镜。',
        '它的曲率不是恒定的：中心是一个数值，边缘是另一个数值，一路平滑地变化下去——遵循的是设计者计算出来的曲线，而不是研磨者偶然碰到的圆。',
        '把这份自由用在第 49 集的缺陷上：把表面塑造成让边缘的光线弯折得稍微少一点、中心的光线弯折得稍微多一点，两者就会到达同一个焦点——像差由几何来纠正，在全开光圈下完成，而不是由一个委员会协商消除。',
        '一个非球面元件可以完成几个球面元件的工作，因此镜头更小、更轻，而且往往更快。',
        '它也可以用来对付第 49 集清单上的其他误差，设计者可以选择纠正落在哪里——哪一种像差、画面的哪一部分、哪一档光圈。',
        '球面只有一个数字：它的半径。',
        '非球面有一条公式，而且这条公式可以被瞄准。',
    ],
    [
        '研磨拒绝做出的形状，必须用其他方法来做——而这个行业保留着四条路线。',
        '最古老的一条是仍然去研磨和抛光非球面，用计算机引导的工具一边切割一边测量——出色、缓慢，而且价格与之相称；有些则由金刚石工具在精密车床上车削而成，用于仪器。',
        '第二条是模压玻璃：把一块毛坯加热到软化，再把它压入非球面模具，形状就已经完成；只有适合模压的玻璃才符合条件，模具昂贵、限制尺寸——但在批量生产时，元件会源源不断地产出，完全相同而且廉价。',
        '第三条路线抛开玻璃：注塑成型的塑料几乎可以免费获得非球面形状，代价是材料更软。',
        '第四条则优雅地作弊——混合元件，一层薄薄的聚合物被模压成非球面曲线，附在一个球面元件之上，让玻璃的稳定性穿上塑料的形状。',
        '四条路线，同一笔交易：非球面从来不是免费的，因此它被买在纠正价值最高的地方。',
    ],
    [
        '任何人最早拥有的非球面元件，是光盘播放器里的小块模压玻璃，用来准直激光二极管——玻璃模压就是在那类工作上成长起来的。',
        '但没有任何地方比在一部电话里更能体现它的价值。',
        '一部电话只允许一叠只有几毫米高的塑料，却要求它成为一支广角、快速、锐利到画面角落的镜头。',
        '没有任何由球面组成的委员会能被塞进那个空间并完成那项工作；那里没有委员会的容身之处。',
        '因此，一支电话镜头由五、六、七个小元件叠成，而几乎每一个表面都是非球面的，用塑料以百万计地模压出来。',
        '在价格尺度的另一端，同样的逻辑让一支旗舰镜头保持可以手提携带：一两个非球面元件完成了过去需要多一筒玻璃才能完成的工作。',
        '球面统治了几个世纪：它是制造能够做出的形状。',
        '非球面是当制造追上几何之后透镜的样子——而下一集将让这些元件动起来。',
    ],
]


PA = [
    [
        'ਐਪੀਸੋਡ 49 ਨੇ ਇੱਕ ਅਜਿਹਾ ਨੁਕਸ ਛੱਡਿਆ ਜਿਸਦਾ ਕੋਈ ਬਹਾਨਾ ਨਹੀਂ ਸੀ।',
        "ਇੱਕ ਗੋਲਾਕਾਰ ਸਤਹ ਆਪਣੀਆਂ ਕਿਨਾਰੇ ਵਾਲੀਆਂ ਕਿਰਨਾਂ ਨੂੰ ਬਹੁਤ ਜ਼ਿਆਦਾ ਮੋੜਦੀ ਹੈ ਅਤੇ ਆਪਣੀਆਂ ਕੇਂਦਰ ਵਾਲੀਆਂ ਕਿਰਨਾਂ ਨੂੰ ਬਹੁਤ ਘੱਟ, ਇਸ ਲਈ ਇੱਕ ਬਿੰਦੂ ਤੋਂ ਆਉਣ ਵਾਲੀਆਂ ਕਿਰਨਾਂ ਕਦੇ ਵੀ ਇੱਕੋ ਫੋਕਸ 'ਤੇ ਸਹਿਮਤ ਨਹੀਂ ਹੁੰਦੀਆਂ — ਗੋਲਾਕਾਰ ਵਿਪਥਨ, ਜੋ ਖ਼ੁਦ ਸ਼ਕਲ ਵਿੱਚ ਹੀ ਬਣਿਆ ਹੋਇਆ ਹੈ।",
        'ਅਤੇ ਫਿਰ ਵੀ, ਸਦੀਆਂ ਤੱਕ, ਬਣਾਈ ਗਈ ਲਗਭਗ ਹਰ ਲੈਂਸ ਸਤਹ ਗੋਲਾਕਾਰ ਸੀ।',
        'ਕਾਰਨ ਨਿਰਮਾਣ ਹੈ, ਪਸੰਦ ਨਹੀਂ।',
        'ਸ਼ੀਸ਼ੇ ਨੂੰ ਸ਼ੀਸ਼ੇ ਨਾਲ, ਵਿਚਕਾਰ ਰਗੜ ਪਦਾਰਥ ਰੱਖ ਕੇ, ਹਰ ਦਿਸ਼ਾ ਵਿੱਚ, ਕਾਫ਼ੀ ਦੇਰ ਤੱਕ ਰਗੜੋ, ਅਤੇ ਬਚਣ ਵਾਲੀ ਵਕਰ ਇੱਕ ਗੋਲਾ ਹੈ — ਇੱਕੋ-ਇੱਕ ਸ਼ਕਲ ਜੋ ਹਰ ਕੋਣ ਤੋਂ ਆਪਣੇ ਆਪ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ।',
        'ਘਿਸਾਈ ਗੋਲੇ ਮੁਫ਼ਤ ਵਿੱਚ ਬਣਾਉਂਦੀ ਹੈ; ਕੋਈ ਵੀ ਹੋਰ ਵਕਰ ਜ਼ਬਰਦਸਤੀ ਬਣਾਉਣੀ, ਮਾਪਣੀ ਅਤੇ ਉਸ ਲਈ ਲੜਨਾ ਪੈਂਦਾ ਹੈ।',
        "ਸਹੀ ਵਕਰ ਕਾਗਜ਼ 'ਤੇ ਸਦੀਆਂ ਤੋਂ ਜਾਣੀ ਜਾਂਦੀ ਸੀ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਉਸਨੂੰ ਕੱਟਿਆ ਜਾ ਸਕੇ — ਗਣਿਤ ਨਿਰਮਾਣ ਦੀ ਉਡੀਕ ਕਰ ਰਿਹਾ ਸੀ।",
        'ਇਸ ਲਈ ਕਲਾਸਿਕ ਲੈਂਸ ਗੋਲਾਕਾਰ ਸਤਹਾਂ ਦੀ ਇੱਕ ਕਮੇਟੀ ਹੈ, ਹਰ ਇੱਕ ਦੂਜਿਆਂ ਦੀ ਗਲਤੀ ਨੂੰ ਥੋੜ੍ਹਾ-ਥੋੜ੍ਹਾ ਠੀਕ ਕਰਦਾ ਹੋਇਆ, ਕਿਉਂਕਿ ਕਿਸੇ ਵੀ ਇੱਕ ਸਤਹ ਨੂੰ ਸਹੀ ਸ਼ਕਲ ਬਣਨ ਦੀ ਇਜਾਜ਼ਤ ਨਹੀਂ ਸੀ।',
        'ਇਹ ਐਪੀਸੋਡ ਇਸ ਬਾਰੇ ਹੈ ਕਿ ਜਦੋਂ ਇੱਕ ਸਤਹ ਨੂੰ ਆਖ਼ਰਕਾਰ ਸਹੀ ਸ਼ਕਲ ਦੀ ਇਜਾਜ਼ਤ ਮਿਲੀ ਤਾਂ ਕੀ ਹੋਇਆ।',
    ],
    [
        'ਇੱਕ ਅਸਫੈਰਿਕ ਲੈਂਸ ਉਹ ਲੈਂਸ ਹੈ ਜਿਸਦੀ ਘੱਟੋ-ਘੱਟ ਇੱਕ ਸਤਹ ਕਿਸੇ ਗੋਲੇ ਦਾ ਹਿੱਸਾ ਨਹੀਂ ਹੈ।',
        "ਇਸਦੀ ਵਕਰਤਾ ਸਥਿਰ ਨਹੀਂ ਹੈ: ਕੇਂਦਰ ਵਿੱਚ ਇੱਕ ਮੁੱਲ, ਕਿਨਾਰੇ 'ਤੇ ਇੱਕ ਹੋਰ, ਸੁਚਾਰੂ ਢੰਗ ਨਾਲ ਬਦਲਦੀ ਹੋਈ — ਇੱਕ ਅਜਿਹੀ ਵਕਰ ਜਿਸਦੀ ਗਣਨਾ ਡਿਜ਼ਾਈਨਰ ਕਰਦਾ ਹੈ, ਨਾ ਕਿ ਉਹ ਚੱਕਰ ਜਿਸ 'ਤੇ ਘਿਸਾਈ ਕਰਨ ਵਾਲਾ ਠੋਕਰ ਖਾਂਦਾ ਹੈ।",
        "ਉਸਨੂੰ ਐਪੀਸੋਡ 49 ਦੇ ਨੁਕਸ 'ਤੇ ਖਰਚ ਕਰੋ: ਸਤਹ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਬਣਾਓ ਕਿ ਕਿਨਾਰਾ ਆਪਣੀਆਂ ਕਿਰਨਾਂ ਨੂੰ ਥੋੜ੍ਹਾ ਘੱਟ ਮੋੜੇ ਅਤੇ ਕੇਂਦਰ ਥੋੜ੍ਹਾ ਜ਼ਿਆਦਾ, ਅਤੇ ਦੋਵੇਂ ਇੱਕੋ ਫੋਕਸ 'ਤੇ ਪਹੁੰਚ ਜਾਂਦੇ ਹਨ — ਵਿਪਥਨ ਨੂੰ ਜਿਓਮੈਟਰੀ ਦੁਆਰਾ ਠੀਕ ਕੀਤਾ ਗਿਆ, ਪੂਰੇ ਅਪਰਚਰ 'ਤੇ, ਕਮੇਟੀ ਦੁਆਰਾ ਗੱਲਬਾਤ ਕਰਕੇ ਹਟਾਏ ਜਾਣ ਦੀ ਬਜਾਏ।",
        'ਇੱਕ ਅਸਫੈਰਿਕ ਤੱਤ ਕਈ ਗੋਲਾਕਾਰ ਤੱਤਾਂ ਦਾ ਕੰਮ ਕਰ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਲੈਂਸ ਛੋਟੇ, ਹਲਕੇ ਅਤੇ ਅਕਸਰ ਤੇਜ਼ ਨਿਕਲਦੇ ਹਨ।',
        'ਇਹ ਐਪੀਸੋਡ 49 ਦੀ ਸੂਚੀ ਦੇ ਹੋਰ ਨੁਕਸਾਂ ਦੇ ਵਿਰੁੱਧ ਵੀ ਖਰਚ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ, ਅਤੇ ਡਿਜ਼ਾਈਨਰ ਚੁਣਦਾ ਹੈ ਕਿ ਸੁਧਾਰ ਕਿੱਥੇ ਲਾਗੂ ਹੋਵੇ — ਕਿਹੜਾ ਵਿਪਥਨ, ਫਰੇਮ ਦਾ ਕਿਹੜਾ ਹਿੱਸਾ, ਕਿਹੜਾ ਅਪਰਚਰ।',
        'ਗੋਲੇ ਕੋਲ ਇੱਕੋ ਨੰਬਰ ਸੀ: ਉਸਦਾ ਅਰਧ-ਵਿਆਸ।',
        'ਅਸਫੈਰਿਕ ਕੋਲ ਇੱਕ ਫਾਰਮੂਲਾ ਹੈ, ਅਤੇ ਫਾਰਮੂਲੇ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ।',
    ],
    [
        'ਜਿਸ ਸ਼ਕਲ ਨੂੰ ਘਿਸਾਈ ਬਣਾਉਣ ਤੋਂ ਇਨਕਾਰ ਕਰਦੀ ਹੈ, ਉਸਨੂੰ ਕਿਸੇ ਹੋਰ ਤਰੀਕੇ ਨਾਲ ਬਣਾਉਣਾ ਪੈਂਦਾ ਹੈ — ਅਤੇ ਉਦਯੋਗ ਚਾਰ ਰਸਤੇ ਰੱਖਦਾ ਹੈ।',
        "ਸਭ ਤੋਂ ਪੁਰਾਣਾ ਰਸਤਾ ਹੈ ਅਸਫੈਰਿਕ ਨੂੰ ਘਿਸਣਾ ਅਤੇ ਪਾਲਿਸ਼ ਕਰਨਾ, ਕੰਪਿਊਟਰ-ਨਿਰਦੇਸ਼ਿਤ ਸੰਦਾਂ ਨਾਲ ਜੋ ਕੱਟਦੇ ਹੋਏ ਮਾਪਦੇ ਹਨ — ਸ਼ਾਨਦਾਰ, ਹੌਲੀ, ਅਤੇ ਉਸੇ ਹਿਸਾਬ ਨਾਲ ਮਹਿੰਗਾ; ਕੁਝ ਸ਼ੁੱਧਤਾ ਖਰਾਦ 'ਤੇ ਹੀਰੇ ਨਾਲ ਤਰਾਸ਼ੇ ਜਾਂਦੇ ਹਨ, ਯੰਤਰਾਂ ਲਈ।",
        'ਦੂਜਾ ਰਸਤਾ ਸ਼ੀਸ਼ੇ ਨੂੰ ਢਾਲਦਾ ਹੈ: ਇੱਕ ਖਾਲੀ ਟੁਕੜੇ ਨੂੰ ਉਦੋਂ ਤੱਕ ਗਰਮ ਕਰੋ ਜਦੋਂ ਤੱਕ ਉਹ ਨਰਮ ਨਾ ਹੋ ਜਾਵੇ, ਉਸਨੂੰ ਇੱਕ ਅਸਫੈਰਿਕ ਸਾਂਚੇ ਵਿੱਚ ਦਬਾਓ, ਅਤੇ ਸ਼ਕਲ ਤਿਆਰ ਨਿਕਲਦੀ ਹੈ; ਸਿਰਫ਼ ਸਾਂਚੇ ਲਈ ਢੁਕਵੇਂ ਸ਼ੀਸ਼ੇ ਹੀ ਯੋਗ ਹੁੰਦੇ ਹਨ, ਸਾਂਚੇ ਮਹਿੰਗੇ ਹੁੰਦੇ ਹਨ ਅਤੇ ਆਕਾਰ ਨੂੰ ਸੀਮਤ ਕਰਦੇ ਹਨ — ਪਰ ਵੱਡੀ ਮਾਤਰਾ ਵਿੱਚ ਤੱਤ ਇੱਕੋ ਜਿਹੇ ਅਤੇ ਸਸਤੇ ਨਿਕਲਦੇ ਹਨ।',
        "ਤੀਜਾ ਰਸਤਾ ਸ਼ੀਸ਼ੇ ਨੂੰ ਪਿੱਛੇ ਛੱਡ ਦਿੰਦਾ ਹੈ: ਇੰਜੈਕਸ਼ਨ ਮੋਲਡਿੰਗ ਵਾਲਾ ਪਲਾਸਟਿਕ ਇੱਕ ਅਸਫੈਰਿਕ ਸ਼ਕਲ ਲਗਭਗ ਮੁਫ਼ਤ ਵਿੱਚ ਲੈ ਲੈਂਦਾ ਹੈ, ਇੱਕ ਨਰਮ ਸਮੱਗਰੀ ਦੀ ਕੀਮਤ 'ਤੇ।",
        'ਚੌਥਾ ਰਸਤਾ ਸ਼ਾਨ ਨਾਲ ਧੋਖਾ ਦਿੰਦਾ ਹੈ — ਹਾਈਬ੍ਰਿਡ ਤੱਤ, ਪੋਲੀਮਰ ਦੀ ਇੱਕ ਪਤਲੀ ਪਰਤ ਜੋ ਇੱਕ ਗੋਲਾਕਾਰ ਤੱਤ ਦੇ ਉੱਪਰ ਅਸਫੈਰਿਕ ਵਕਰ ਵਿੱਚ ਢਾਲੀ ਗਈ ਹੈ, ਸ਼ੀਸ਼ੇ ਦੀ ਸਥਿਰਤਾ ਪਲਾਸਟਿਕ ਦੀ ਸ਼ਕਲ ਪਹਿਨੇ ਹੋਏ।',
        'ਚਾਰ ਰਸਤੇ, ਇੱਕੋ ਸੌਦਾ: ਅਸਫੈਰਿਕ ਕਦੇ ਮੁਫ਼ਤ ਨਹੀਂ ਹੁੰਦਾ, ਇਸ ਲਈ ਉਸਨੂੰ ਉੱਥੇ ਖਰੀਦਿਆ ਜਾਂਦਾ ਹੈ ਜਿੱਥੇ ਉਸਦਾ ਸੁਧਾਰ ਸਭ ਤੋਂ ਵੱਧ ਮੁੱਲ ਰੱਖਦਾ ਹੈ।',
    ],
    [
        "ਪਹਿਲੇ ਅਸਫੈਰਿਕ ਤੱਤ ਜੋ ਕਿਸੇ ਕੋਲ ਸਨ, ਡਿਸਕ ਪਲੇਅਰਾਂ ਵਿੱਚ ਢਾਲੇ ਹੋਏ ਸ਼ੀਸ਼ੇ ਦੇ ਛੋਟੇ-ਛੋਟੇ ਟੁਕੜੇ ਸਨ, ਲੇਜ਼ਰ ਡਾਇਓਡਾਂ ਨੂੰ ਕੋਲੀਮੇਟ ਕਰਦੇ ਹੋਏ — ਸ਼ੀਸ਼ਾ ਮੋਲਡਿੰਗ ਉਸ ਕੰਮ 'ਤੇ ਹੀ ਵੱਡੀ ਹੋਈ।",
        'ਪਰ ਕਿਤੇ ਵੀ ਇਹ ਇੱਕ ਟੈਲੀਫ਼ੋਨ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਮੁੱਲ ਨਹੀਂ ਰੱਖਦੀ।',
        'ਇੱਕ ਫ਼ੋਨ ਸਿਰਫ਼ ਕੁਝ ਮਿਲੀਮੀਟਰ ਉੱਚੀ ਪਲਾਸਟਿਕ ਦੀ ਇੱਕ ਢੇਰੀ ਦੀ ਇਜਾਜ਼ਤ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਅਜਿਹੇ ਲੈਂਸ ਦੀ ਮੰਗ ਕਰਦਾ ਹੈ ਜੋ ਚੌੜਾ, ਤੇਜ਼ ਅਤੇ ਕੋਨਿਆਂ ਤੱਕ ਤਿੱਖਾ ਹੋਵੇ।',
        'ਗੋਲਿਆਂ ਦੀ ਕੋਈ ਵੀ ਕਮੇਟੀ ਉਸ ਥਾਂ ਵਿੱਚ ਨਹੀਂ ਨਿਚੋੜੀ ਜਾ ਸਕਦੀ ਅਤੇ ਉਹ ਕੰਮ ਨਹੀਂ ਕਰ ਸਕਦੀ; ਕਮੇਟੀ ਲਈ ਕੋਈ ਥਾਂ ਨਹੀਂ ਹੈ।',
        'ਇਸ ਲਈ ਇੱਕ ਫ਼ੋਨ ਲੈਂਸ ਪੰਜ, ਛੇ, ਸੱਤ ਛੋਟੇ ਤੱਤਾਂ ਨੂੰ ਢੇਰ ਕਰਦਾ ਹੈ, ਅਤੇ ਲਗਭਗ ਹਰ ਸਤਹ ਅਸਫੈਰਿਕ ਹੈ, ਪਲਾਸਟਿਕ ਵਿੱਚ ਲੱਖਾਂ ਦੀ ਗਿਣਤੀ ਵਿੱਚ ਢਾਲੀ ਹੋਈ।',
        "ਕੀਮਤ ਦੇ ਪੈਮਾਨੇ ਦੇ ਦੂਜੇ ਸਿਰੇ 'ਤੇ, ਇਹੀ ਤਰਕ ਇੱਕ ਫਲੈਗਸ਼ਿਪ ਲੈਂਸ ਨੂੰ ਹੱਥ ਵਿੱਚ ਚੁੱਕਣ ਯੋਗ ਰੱਖਦਾ ਹੈ: ਇੱਕ ਜਾਂ ਦੋ ਅਸਫੈਰਿਕ ਤੱਤ ਉਹ ਕੰਮ ਕਰਦੇ ਹਨ ਜਿਸ ਲਈ ਕਦੇ ਸ਼ੀਸ਼ੇ ਦਾ ਇੱਕ ਹੋਰ ਬੈਰਲ ਲੱਗਦਾ ਸੀ।",
        'ਗੋਲੇ ਨੇ ਸਦੀਆਂ ਤੱਕ ਰਾਜ ਕੀਤਾ: ਇਹ ਉਹ ਸ਼ਕਲ ਸੀ ਜੋ ਨਿਰਮਾਣ ਬਣਾ ਸਕਦਾ ਸੀ।',
        'ਅਸਫੈਰਿਕ ਉਹ ਹੈ ਜੋ ਲੈਂਸ ਉਦੋਂ ਬਣ ਜਾਂਦੇ ਹਨ ਜਦੋਂ ਨਿਰਮਾਣ ਜਿਓਮੈਟਰੀ ਦੇ ਬਰਾਬਰ ਆ ਜਾਂਦਾ ਹੈ — ਅਤੇ ਅਗਲਾ ਐਪੀਸੋਡ ਇਹਨਾਂ ਤੱਤਾਂ ਨੂੰ ਗਤੀ ਵਿੱਚ ਪਾਉਂਦਾ ਹੈ।',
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
        with open(os.path.join(SUBS, f"aspheric-lens.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "aspheric-lens.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Sphere's Built-In Error", 2: 'A Surface That Changes Its Mind', 3: 'Making the Unround', 4: 'The Phone in Your Pocket'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is an Aspheric Lens? ({NAMES[lang]})",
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
