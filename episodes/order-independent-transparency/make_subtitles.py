"""Subtitles for the episode — What is Order-Independent
Transparency? (Ep26, Alpha Compositing section).

Created Dec 24, 2026, with the episode. Eight languages: the
English track plus sentence-aligned translations in French,
Spanish, Italian, Brazilian Portuguese, European Portuguese,
Chinese and Punjabi (one label per language, Portuguese
split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers).

Terminology, matched to the section's existing tables
(premultiplied-alpha): "over" stays "over"; premultiplied
follows the sibling's forms; Porter-Duff follows the
sibling's per-language renderings. "Revealage" is McGuire &
Bavoil's own coinage (JCGT 2013) and is kept untranslated in
every language, the way the section keeps OpenEXR. Depth
peeling keeps its English name in fr/es/it/pt, is 深度剥离
in Chinese and a transliteration in Punjabi.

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

Outputs: subtitles/order-independent-transparency.<lang>.srt
for the eight languages (timed against the PLAIN cut;
join_umbrella shifts them by the intro-card duration when
embedding) plus
subtitles/order-independent-transparency.en.studio.srt
(English, pre-shifted by the card, for YouTube Studio
upload), and the translated script files script.<lang>.md.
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
        "Il y a trois épisodes, l'algorithme du peintre a donné sa règle à la transparence : dessiner d'arrière en avant, et l'opérateur over fait le reste.",
        "Un moteur de rendu trie les objets — une profondeur par objet, son centre — alors que l'ordre correct est par pixel, et les deux cessent de s'accorder dès que des surfaces se croisent.",
        "Deux vitres qui se croisent échangent leurs places le long de la couture : chacune est devant l'autre, quelque part.",
        "Ajoutez-en une troisième et l'ordre peut boucler — cette vitre sur celle-là, celle-là sur la troisième, la troisième sur la première — une boucle sans commencement.",
        "Les particules à l'intérieur d'un volume de verre s'entrelacent avec ses faces de la même façon.",
        "Pour ces pixels, tout ordre est faux — différemment à chaque ordre de dessin.",
        "La famille qui répond quand même : la transparence indépendante de l'ordre.",
    ],
    [
        "Les réponses exactes existent ; elles facturent à la couche.",
        "Le depth peeling re-rend la scène, passe après passe : chaque passe garde la surface la plus proche non encore réclamée — la passe un épluche la couche avant, la passe deux la suivante — jusqu'à ce que chaque couche se tienne en rang, à composer d'arrière en avant.",
        "Le prix : une passe complète sur la scène pour chaque couche.",
        "Les listes chaînées par pixel prennent l'autre route : une passe stocke chaque fragment — couleur, alpha, profondeur — sur une liste pour son pixel ; une seconde passe trie chaque liste et la compose.",
        "Exact encore, et la mémoire grandit avec le nombre de fragments : dimensionnez le réservoir pour la pire image et il reste vide ; dimensionnez-le pour la moyenne et une image chargée déborde et perd des fragments.",
        "Le correct n'est pas le problème.",
        "Le correct, à soixante images par seconde, l'est.",
    ],
    [
        "Ce qui est livré est une approximation avec une belle propriété.",
        "En deux mille treize, McGuire et Bavoil ont publié la transparence à mélange pondéré.",
        "Dessinez-les dans n'importe quel ordre.",
        "Chaque fragment ajoute sa couleur prémultipliée, pondérée par un poids qui rétrécit avec la profondeur, à un tampon d'accumulation — son alpha pondéré avec elle.",
        "Un second tampon commence à un et multiplie par un moins alpha pour chaque fragment, pour finir avec la part survivante de l'arrière-plan, la seule partie exacte de la réponse.",
        "McGuire et Bavoil ont nommé cette part le revealage.",
        "Une passe finale les divise et pose le résultat sur l'arrière-plan selon le revealage.",
        "Les sommes et les produits se moquent de l'ordre d'arrivée, alors l'image ne peut pas en dépendre.",
        "L'honnêteté : une moyenne qui porte la profondeur comme un indice, pas une vraie occlusion.",
        "Une couche lointaine et faible peut saigner à travers une couche proche presque opaque : rien ne l'a multipliée par un moins l'alpha proche.",
    ],
    [
        "C'est la transparence qui est livrée.",
        "Les systèmes de particules — fumée, étincelles, embruns — sont dessinés ainsi dans les vrais moteurs, parce que les particules se croisent constamment, et les trier fait des sauts.",
        "Le verre et les cartes de cheveux s'appuient sur la même famille d'astuces : une géométrie qui se croise elle-même ne peut pas être triée, alors elle est accumulée.",
        "Une idée, trois costumes : l'épluchage achète le vrai ordre couche par couche, les listes l'achètent fragment par fragment, et le mélange pondéré le décline, l'approchant à partir de sommes.",
        "Les trois poursuivent le composite que Porter et Duff ont écrit dans l'épisode vingt-quatre — l'opérateur over — sans jamais produire l'ordre que over exige.",
        "Et une famille de mélanges n'a jamais eu besoin de l'ordre du tout : l'addition commute — échangez les couches et la somme est la somme.",
        "C'est l'épisode suivant.",
    ]
]

ES = [
    [
        "Hace tres episodios, el algoritmo del pintor le dio su regla a la transparencia: dibujar de atrás hacia adelante, y el operador over hace el resto.",
        "Un renderizador ordena objetos —una profundidad por objeto, su centro— mientras que el orden correcto es por píxel, y ambos dejan de coincidir en el momento en que las superficies se cruzan.",
        "Dos láminas de vidrio que se cruzan intercambian sus lugares a lo largo de la costura: cada una está delante de la otra, en alguna parte.",
        "Añade una tercera y el orden puede ciclar: esta lámina sobre aquella, aquella sobre la tercera, la tercera sobre la primera: un bucle sin principio.",
        "Las partículas dentro de un volumen de vidrio se entrelazan con sus caras de la misma manera.",
        "Para estos píxeles, todo orden es incorrecto, de forma distinta con cada orden de dibujo.",
        "La familia que responde de todos modos: la transparencia independiente del orden.",
    ],
    [
        "Las respuestas exactas existen; cobran por capa.",
        "El depth peeling vuelve a renderizar la escena, pasada tras pasada: cada pasada se queda con la superficie más cercana aún sin reclamar —la primera pasada pela la capa frontal, la segunda la siguiente— hasta que cada capa está en fila, para componerse de atrás hacia adelante.",
        "El precio: una pasada completa sobre la escena por cada capa.",
        "Las listas enlazadas por píxel toman el otro camino: una pasada almacena cada fragmento —color, alfa, profundidad— en una lista para su píxel; una segunda pasada ordena cada lista y la compone.",
        "Exacto otra vez, y la memoria crece con el número de fragmentos: dimensiona el fondo común para el peor fotograma y queda vacío; dimensíonalo para el promedio y un fotograma cargado se desborda y pierde fragmentos.",
        "Lo correcto no es el problema.",
        "Lo correcto, a sesenta fotogramas por segundo, sí lo es.",
    ],
    [
        "Lo que se entrega es una aproximación con una propiedad hermosa.",
        "En dos mil trece, McGuire y Bavoil publicaron la transparencia de mezcla ponderada.",
        "Dibújalos en cualquier orden.",
        "Cada fragmento suma su color premultiplicado, escalado por un peso que se reduce con la profundidad, a un búfer de acumulación, con su alfa ponderado junto a él.",
        "Un segundo búfer empieza en uno y multiplica uno menos alfa por cada fragmento, terminando con la parte superviviente del fondo, la única parte exacta de la respuesta.",
        "McGuire y Bavoil llamaron a esa parte el revealage.",
        "Una pasada final los divide y coloca el resultado sobre el fondo según el revealage.",
        "Las sumas y los productos no se preocupan por el orden de llegada, así que la imagen no puede depender de él.",
        "La honestidad: un promedio que lleva la profundidad como pista, no una oclusión verdadera.",
        "Una capa lejana y tenue puede sangrar a través de una cercana casi opaca: nada la multiplicó por uno menos el alfa cercano.",
    ],
    [
        "Esta es la transparencia que se entrega.",
        "Los sistemas de partículas —humo, chispas, rocío— se dibujan así en los motores reales, porque las partículas se cruzan constantemente, y ordenarlas produce saltos.",
        "El vidrio y las tarjetas de cabello se apoyan en la misma familia de trucos: la geometría que se cruza a sí misma no puede ordenarse, así que se acumula.",
        "Una idea, tres disfraces: el pelado compra el orden verdadero capa por capa, las listas lo compran fragmento a fragmento, y la mezcla ponderada lo declina, aproximándolo desde sumas.",
        "Los tres persiguen el compuesto que Porter y Duff escribieron en el episodio veinticuatro —el operador over— sin producir nunca el orden que over exige.",
        "Y una familia de mezclas nunca necesitó el orden en absoluto: la suma conmuta —intercambia las capas y la suma es la suma.",
        "Ese es el siguiente episodio.",
    ]
]

IT = [
    [
        "Tre episodi fa, l'algoritmo del pittore ha dato alla trasparenza la sua regola: disegnare dal fondo verso il fronte, e l'operatore over fa il resto.",
        "Un renderer ordina gli oggetti — una profondità per oggetto, il suo centro — mentre l'ordine corretto è per pixel, e i due smettono di accordarsi nel momento in cui le superfici si intersecano.",
        "Due lastre di vetro che si incrociano si scambiano di posto lungo la giunzione: ciascuna è davanti all'altra, da qualche parte.",
        "Aggiungetene una terza e l'ordine può ciclare — questa lastra sopra quella, quella sopra la terza, la terza sopra la prima — un ciclo senza inizio.",
        "Le particelle dentro un volume di vetro si intrecciano con le sue facce allo stesso modo.",
        "Per questi pixel ogni ordine è sbagliato — diversamente a ogni ordine di disegno.",
        "La famiglia che risponde comunque: la trasparenza indipendente dall'ordine.",
    ],
    [
        "Le risposte esatte esistono; fatturano a strato.",
        "Il depth peeling ri-renderizza la scena, passaggio dopo passaggio: ogni passaggio trattiene la superficie più vicina non ancora reclamata — il passaggio uno sfoglia lo strato frontale, il passaggio due il successivo — finché ogni strato sta in fila, da comporre dal fondo verso il fronte.",
        "Il prezzo: un passaggio completo sulla scena per ogni strato.",
        "Le liste concatenate per pixel prendono l'altra strada: un passaggio memorizza ogni frammento — colore, alfa, profondità — in una lista per il suo pixel; un secondo passaggio ordina ogni lista e la compone.",
        "Esatto di nuovo, e la memoria cresce con il numero di frammenti: dimensionate il serbatoio per il fotogramma peggiore e resta vuoto; dimensionatelo per la media e un fotogramma carico trabocca e perde frammenti.",
        "Il corretto non è il problema.",
        "Il corretto, a sessanta fotogrammi al secondo, lo è.",
    ],
    [
        "Ciò che viene consegnato è un'approssimazione con una bella proprietà.",
        "Nel duemilatredici, McGuire e Bavoil hanno pubblicato la trasparenza a fusione ponderata.",
        "Disegnateli in qualsiasi ordine.",
        "Ogni frammento aggiunge il suo colore premoltiplicato, scalato da un peso che si restringe con la profondità, a un buffer di accumulazione — il suo alfa ponderato insieme a esso.",
        "Un secondo buffer parte da uno e moltiplica uno meno alfa per ogni frammento, finendo con la quota sopravvissuta dello sfondo, l'unica parte esatta della risposta.",
        "McGuire e Bavoil hanno chiamato quella quota il revealage.",
        "Un passaggio finale li divide e stende il risultato sullo sfondo secondo il revealage.",
        "Somme e prodotti non si curano dell'ordine di arrivo, quindi l'immagine non può dipenderne.",
        "L'onestà: una media che indossa la profondità come un indizio, non una vera occlusione.",
        "Uno strato lontano e debole può sanguinare attraverso uno vicino quasi opaco: niente lo ha moltiplicato per uno meno l'alfa vicino.",
    ],
    [
        "Questa è la trasparenza che viene consegnata.",
        "I sistemi di particelle — fumo, scintille, spruzzi — sono disegnati così nei motori reali, perché le particelle si intersecano costantemente, e ordinarle produce scatti.",
        "Il vetro e le card dei capelli si appoggiano alla stessa famiglia di trucchi: la geometria che incrocia sé stessa non può essere ordinata, quindi viene accumulata.",
        "Un'idea, tre costumi: lo sfogliamento compra il vero ordine strato per strato, le liste lo comprano frammento per frammento, e la fusione ponderata lo declina, approssimandolo dalle somme.",
        "Tutti e tre inseguono il composito che Porter e Duff hanno scritto nell'episodio ventiquattro — l'operatore over — senza mai produrre l'ordine che over richiede.",
        "E una famiglia di fusioni non ha mai avuto bisogno dell'ordine affatto: l'addizione commuta — scambiate gli strati e la somma è la somma.",
        "Questo è l'episodio successivo.",
    ]
]

PT_BR = [
    [
        "Há três episódios, o algoritmo do pintor deu à transparência a sua regra: desenhar de trás para frente, e o operador over faz o resto.",
        "Um renderizador ordena objetos — uma profundidade por objeto, o seu centro — enquanto a ordem correta é por pixel, e os dois discordam no momento em que as superfícies se cruzam.",
        "Duas lâminas de vidro que se cruzam trocam de lugar ao longo da emenda: cada uma está na frente da outra, em algum lugar.",
        "Adicione uma terceira e a ordem pode ciclar — esta lâmina sobre aquela, aquela sobre a terceira, a terceira sobre a primeira — um ciclo sem começo.",
        "Partículas dentro de um volume de vidro se entrelaçam com as suas faces do mesmo jeito.",
        "Para esses pixels, toda ordem está errada — de forma diferente a cada ordem de desenho.",
        "A família que responde mesmo assim: a transparência independente da ordem.",
    ],
    [
        "As respostas exatas existem; elas cobram por camada.",
        "O depth peeling renderiza a cena de novo, passada após passada: cada passada fica com a superfície mais próxima ainda não reivindicada — a passada um descasca a camada da frente, a passada dois a próxima — até que cada camada esteja enfileirada, para compor de trás para frente.",
        "O preço: uma passada completa sobre a cena para cada camada.",
        "As listas ligadas por pixel tomam o outro caminho: uma passada armazena cada fragmento — cor, alfa, profundidade — numa lista para o seu pixel; uma segunda passada ordena cada lista e a compõe.",
        "Exato de novo, e a memória cresce com o número de fragmentos: dimensione o reservatório para o pior quadro e ele fica vazio; dimensione para a média e um quadro cheio transborda e perde fragmentos.",
        "O correto não é o problema.",
        "O correto, a sessenta quadros por segundo, é.",
    ],
    [
        "O que é entregue é uma aproximação com uma bela propriedade.",
        "Em dois mil e treze, McGuire e Bavoil publicaram a transparência de mistura ponderada.",
        "Desenhe-os em qualquer ordem.",
        "Cada fragmento soma sua cor pré-multiplicada, escalada por um peso que encolhe com a profundidade, a um buffer de acumulação — seu alfa ponderado junto com ela.",
        "Um segundo buffer começa em um e multiplica um menos alfa para cada fragmento, terminando com a parcela sobrevivente do fundo, a única parte exata da resposta.",
        "McGuire e Bavoil chamaram essa parcela de revealage.",
        "Uma passada final os divide e coloca o resultado sobre o fundo de acordo com o revealage.",
        "Somas e produtos não se importam com a ordem de chegada, então a imagem não pode depender dela.",
        "A honestidade: uma média vestindo a profundidade como uma dica, não uma oclusão verdadeira.",
        "Uma camada distante e fraca pode sangrar através de uma próxima quase opaca: nada a multiplicou por um menos o alfa próximo.",
    ],
    [
        "Esta é a transparência que é entregue.",
        "Sistemas de partículas — fumaça, faíscas, spray — são desenhados assim em motores reais, porque as partículas se cruzam constantemente, e ordená-las produz saltos.",
        "Vidro e cartões de cabelo se apoiam na mesma família de truques: geometria que cruza a si mesma não pode ser ordenada, então é acumulada.",
        "Uma ideia, três fantasias: o descascamento compra a ordem verdadeira camada por camada, as listas a compram fragmento por fragmento, e a mistura ponderada a recusa, aproximando-a a partir de somas.",
        "Os três perseguem o composto que Porter e Duff escreveram no episódio vinte e quatro — o operador over — sem nunca produzir a ordem que over exige.",
        "E uma família de misturas nunca precisou da ordem: a adição comuta — troque as camadas e a soma é a soma.",
        "Esse é o próximo episódio.",
    ]
]

PT_PT = [
    [
        "Há três episódios, o algoritmo do pintor deu à transparência a sua regra: desenhar de trás para a frente, e o operador over faz o resto.",
        "Um renderizador ordena objetos — uma profundidade por objeto, o seu centro — enquanto a ordem correta é por pixel, e os dois discordam no momento em que as superfícies se cruzam.",
        "Duas lâminas de vidro que se cruzam trocam de lugar ao longo da emenda: cada uma está à frente da outra, em algum lugar.",
        "Adicione uma terceira e a ordem pode ciclar — esta lâmina sobre aquela, aquela sobre a terceira, a terceira sobre a primeira — um ciclo sem começo.",
        "Partículas dentro de um volume de vidro entrelaçam-se com as suas faces da mesma forma.",
        "Para estes pixels, toda a ordem está errada — de forma diferente a cada ordem de desenho.",
        "A família que responde mesmo assim: a transparência independente da ordem.",
    ],
    [
        "As respostas exatas existem; elas cobram por camada.",
        "O depth peeling volta a renderizar a cena, passagem após passagem: cada passagem fica com a superfície mais próxima ainda não reclamada — a passagem um descasca a camada da frente, a passagem dois a seguinte — até que cada camada esteja enfileirada, para compor de trás para a frente.",
        "O preço: uma passagem completa sobre a cena para cada camada.",
        "As listas ligadas por pixel tomam o outro caminho: uma passagem armazena cada fragmento — cor, alfa, profundidade — numa lista para o seu pixel; uma segunda passagem ordena cada lista e compõe-na.",
        "Exato de novo, e a memória cresce com o número de fragmentos: dimensione o reservatório para o pior fotograma e ele fica vazio; dimensione-o para a média e um fotograma cheio transborda e perde fragmentos.",
        "O correto não é o problema.",
        "O correto, a sessenta fotogramas por segundo, é.",
    ],
    [
        "O que é entregue é uma aproximação com uma bela propriedade.",
        "Em dois mil e treze, McGuire e Bavoil publicaram a transparência de mistura ponderada.",
        "Desenhe-os em qualquer ordem.",
        "Cada fragmento soma a sua cor pré-multiplicada, escalada por um peso que encolhe com a profundidade, a um buffer de acumulação — o seu alfa ponderado junto com ela.",
        "Um segundo buffer começa em um e multiplica um menos alfa para cada fragmento, terminando com a parcela sobrevivente do fundo, a única parte exata da resposta.",
        "McGuire e Bavoil chamaram a essa parcela o revealage.",
        "Uma passagem final divide-os e coloca o resultado sobre o fundo de acordo com o revealage.",
        "Somas e produtos não se importam com a ordem de chegada, por isso a imagem não pode depender dela.",
        "A honestidade: uma média a vestir a profundidade como uma pista, não uma oclusão verdadeira.",
        "Uma camada distante e fraca pode sangrar através de uma próxima quase opaca: nada a multiplicou por um menos o alfa próximo.",
    ],
    [
        "Esta é a transparência que é entregue.",
        "Sistemas de partículas — fumo, faíscas, spray — são desenhados assim em motores reais, porque as partículas se cruzam constantemente, e ordená-las produz saltos.",
        "Vidro e cartões de cabelo apoiam-se na mesma família de truques: geometria que se cruza a si própria não pode ser ordenada, por isso é acumulada.",
        "Uma ideia, três fatos: o descascamento compra a ordem verdadeira camada por camada, as listas compram-na fragmento por fragmento, e a mistura ponderada recusa-a, aproximando-a a partir de somas.",
        "Os três perseguem o composto que Porter e Duff escreveram no episódio vinte e quatro — o operador over — sem nunca produzir a ordem que over exige.",
        "E uma família de misturas nunca precisou da ordem: a adição comuta — troque as camadas e a soma é a soma.",
        "Esse é o episódio seguinte.",
    ]
]

ZH = [
    [
        "三集之前，画家算法给了透明度它的规则：从后往前画，剩下的交给 over 算子。",
        "渲染器按物体排序——每个物体一个深度，取它的中心——而正确的顺序是逐像素的，两者在表面相交的那一刻就不一致了。",
        "两块互相交叉的玻璃沿着接缝交换位置：每一块在某个地方都位于另一块的前面。",
        "再加上第三块，顺序就能成环——这块压在那块上面，那块压在第三块上面，第三块又压回第一块上面——一个没有起点的循环。",
        "玻璃体积内部的粒子以同样的方式与它的各个面交错。",
        "对这些像素来说，每一种顺序都是错的——而且每换一种绘制顺序，错法都不同。",
        "仍然给出答案的那一族方法：顺序无关的透明度。",
    ],
    [
        "精确的答案是存在的；它们按层收费。",
        "深度剥离一遍又一遍地重渲染场景：每一遍都取走尚未被取走的最近表面——第一遍剥下最前面的层，第二遍剥下下一层——直到每一层都排成一行，再从后往前合成。",
        "代价是：每一层都要对整个场景做一遍完整的渲染。",
        "逐像素链表走的是另一条路：一遍渲染把每个片元——颜色、阿尔法、深度——存进它所属像素的一条链表；第二遍把每条链表排序并合成。",
        "同样精确，而内存随片元数量增长：按最坏的帧来开池子，它就空在那里；按平均帧来开，一个繁忙的帧就会溢出并丢掉片元。",
        "正确不是问题。",
        "正确，在每秒六十帧之下，才是问题。",
    ],
    [
        "最终交付的是一种近似，但它有一个美丽的性质。",
        "二零一三年，McGuire 和 Bavoil 发表了加权混合透明度。",
        "以任何顺序绘制它们都可以。",
        "每个片元把自己预乘后的颜色，按一个随深度缩小的权重缩放，加进一个累积缓冲区——它加权的阿尔法也一起加进去。",
        "第二个缓冲区从一开始，为每个片元乘上一个一减阿尔法，最后得到背景存活下来的份额，这是答案中唯一精确的部分。",
        "McGuire 和 Bavoil 把那一份额命名为 revealage。",
        "最后一遍渲染把它们相除，并按 revealage 把结果铺到背景之上。",
        "求和与乘积不在乎到达的顺序，所以图像不可能依赖于顺序。",
        "诚实地说：这是一个把深度当作提示的平均值，不是真正的遮挡。",
        "一层微弱而遥远的层可以透过一层近乎不透明的近层渗出来：没有任何东西把它乘上过一减近层的阿尔法。",
    ],
    [
        "这就是最终交付的透明度。",
        "粒子系统——烟雾、火花、喷雾——在真实引擎中就是这样绘制的，因为粒子不断地互相交叉，而给它们排序会产生跳变。",
        "玻璃和头发卡片依赖同一族技巧：与自身交叉的几何体无法排序，所以它被累积起来。",
        "一个想法，三种装扮：剥离按层买下真实的顺序，链表按片元买下它，而加权混合拒绝它，用求和来近似它。",
        "三者都在追逐波特和达夫在第二十四集中写下的合成——over 算子——却从不产生 over 所要求的那种顺序。",
        "而有一族混合从来就不需要顺序：加法满足交换律——交换图层，和还是那个和。",
        "这就是下一集。",
    ]
]

PA = [
    [
        "ਤਿੰਨ ਐਪੀਸੋਡ ਪਹਿਲਾਂ, ਪੇਂਟਰ ਐਲਗੋਰਿਦਮ ਨੇ ਪਾਰਦਰਸ਼ਤਾ ਨੂੰ ਇਸ ਦਾ ਨਿਯਮ ਦਿੱਤਾ: ਪਿੱਛੇ ਤੋਂ ਅੱਗੇ ਵੱਲ ਖਿੱਚੋ, ਅਤੇ over ਓਪਰੇਟਰ ਬਾਕੀ ਕਰਦਾ ਹੈ।",
        "ਰੈਂਡਰਰ ਵਸਤੂਆਂ ਨੂੰ ਛਾਂਟਦਾ ਹੈ — ਹਰ ਵਸਤੂ ਲਈ ਇੱਕ ਡੂੰਘਾਈ, ਇਸ ਦਾ ਕੇਂਦਰ — ਜਦੋਂ ਕਿ ਸਹੀ ਕ੍ਰਮ ਪ੍ਰਤੀ-ਪਿਕਸਲ ਹੈ, ਅਤੇ ਜਿਸ ਪਲ ਸਤਹਾਂ ਇੱਕ ਦੂਜੇ ਨੂੰ ਕੱਟਦੀਆਂ ਹਨ, ਦੋਵੇਂ ਅਸਹਿਮਤ ਹੋ ਜਾਂਦੇ ਹਨ।",
        "ਸ਼ੀਸ਼ੇ ਦੀਆਂ ਦੋ ਪਰਤਾਂ ਜੋ ਇੱਕ ਦੂਜੇ ਨੂੰ ਕੱਟਦੀਆਂ ਹਨ, ਸੀਮ ਦੇ ਨਾਲ ਥਾਂ ਬਦਲ ਲੈਂਦੀਆਂ ਹਨ: ਹਰ ਇੱਕ, ਕਿਤੇ ਨਾ ਕਿਤੇ, ਦੂਜੀ ਦੇ ਅੱਗੇ ਹੈ।",
        "ਤੀਜੀ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ ਕ੍ਰਮ ਚੱਕਰ ਬਣਾ ਸਕਦਾ ਹੈ — ਇਹ ਪਰਤ ਉਸ ਉੱਤੇ, ਉਹ ਤੀਜੀ ਉੱਤੇ, ਤੀਜੀ ਪਹਿਲੀ ਉੱਤੇ — ਇੱਕ ਲੂਪ ਜਿਸ ਦੀ ਕੋਈ ਸ਼ੁਰੂਆਤ ਨਹੀਂ।",
        "ਸ਼ੀਸ਼ੇ ਦੇ ਆਇਤਨ ਅੰਦਰਲੇ ਕਣ ਇਸ ਦੀਆਂ ਸਤਹਾਂ ਨਾਲ ਉਸੇ ਤਰ੍ਹਾਂ ਉਲਝਦੇ ਹਨ।",
        "ਇਨ੍ਹਾਂ ਪਿਕਸਲਾਂ ਲਈ ਹਰ ਕ੍ਰਮ ਗਲਤ ਹੈ — ਹਰ ਡਰਾਅ ਕ੍ਰਮ ਨਾਲ ਵੱਖਰੇ ਤਰੀਕੇ ਨਾਲ।",
        "ਉਹ ਪਰਿਵਾਰ ਜੋ ਫਿਰ ਵੀ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: ਕ੍ਰਮ-ਸੁਤੰਤਰ ਪਾਰਦਰਸ਼ਤਾ।",
    ],
    [
        "ਸਹੀ ਜਵਾਬ ਮੌਜੂਦ ਹਨ; ਉਹ ਪਰਤ ਦੇ ਹਿਸਾਬ ਨਾਲ ਚਾਰਜ ਕਰਦੇ ਹਨ।",
        "ਡੈਪਥ ਪੀਲਿੰਗ ਸੀਨ ਨੂੰ ਮੁੜ-ਰੈਂਡਰ ਕਰਦੀ ਹੈ, ਪਾਸ ਦਰ ਪਾਸ: ਹਰ ਪਾਸ ਸਭ ਤੋਂ ਨੇੜਲੀ ਸਤਹ ਰੱਖਦਾ ਹੈ ਜੋ ਅਜੇ ਦਾਅਵਾ ਨਹੀਂ ਕੀਤੀ ਗਈ — ਪਾਸ ਇੱਕ ਅਗਲੀ ਪਰਤ ਨੂੰ ਛਿੱਲਦਾ ਹੈ, ਪਾਸ ਦੋ ਅਗਲੀ ਨੂੰ — ਜਦੋਂ ਤੱਕ ਹਰ ਪਰਤ ਇੱਕ ਕਤਾਰ ਵਿੱਚ ਖੜ੍ਹੀ ਨਾ ਹੋ ਜਾਵੇ, ਪਿੱਛੇ ਤੋਂ ਅੱਗੇ ਕੰਪੋਜ਼ਿਟ ਕਰਨ ਲਈ।",
        "ਕੀਮਤ: ਹਰ ਪਰਤ ਲਈ ਸੀਨ ਉੱਤੇ ਇੱਕ ਪੂਰਾ ਪਾਸ।",
        "ਪ੍ਰਤੀ-ਪਿਕਸਲ ਲਿੰਕਡ ਲਿਸਟਾਂ ਦੂਜਾ ਰਾਹ ਲੈਂਦੀਆਂ ਹਨ: ਇੱਕ ਪਾਸ ਹਰ ਫਰੈਗਮੈਂਟ — ਰੰਗ, ਐਲਫ਼ਾ, ਡੂੰਘਾਈ — ਨੂੰ ਇਸ ਦੇ ਪਿਕਸਲ ਲਈ ਇੱਕ ਲਿਸਟ 'ਤੇ ਸੰਭਾਲਦਾ ਹੈ; ਦੂਜਾ ਪਾਸ ਹਰ ਲਿਸਟ ਨੂੰ ਛਾਂਟਦਾ ਹੈ ਅਤੇ ਇਸ ਨੂੰ ਕੰਪੋਜ਼ਿਟ ਕਰਦਾ ਹੈ।",
        "ਫਿਰ ਸਹੀ, ਅਤੇ ਯਾਦਦਾਸ਼ਤ ਫਰੈਗਮੈਂਟਾਂ ਦੀ ਗਿਣਤੀ ਨਾਲ ਵਧਦੀ ਹੈ: ਪੂਲ ਨੂੰ ਸਭ ਤੋਂ ਮਾੜੇ ਫਰੇਮ ਲਈ ਆਕਾਰ ਦਿਓ ਅਤੇ ਇਹ ਖਾਲੀ ਬੈਠਾ ਰਹਿੰਦਾ ਹੈ; ਇਸ ਨੂੰ ਔਸਤ ਲਈ ਆਕਾਰ ਦਿਓ ਅਤੇ ਇੱਕ ਵਿਅਸਤ ਫਰੇਮ ਓਵਰਫਲੋ ਹੋ ਕੇ ਫਰੈਗਮੈਂਟ ਸੁੱਟ ਦਿੰਦਾ ਹੈ।",
        "ਸਹੀ ਹੋਣਾ ਸਮੱਸਿਆ ਨਹੀਂ ਹੈ।",
        "ਸਹੀ ਹੋਣਾ, ਸੱਠ ਫਰੇਮ ਪ੍ਰਤੀ ਸਕਿੰਟ 'ਤੇ, ਹੈ।",
    ],
    [
        "ਜੋ ਸਪੁਰਦ ਹੁੰਦਾ ਹੈ ਉਹ ਇੱਕ ਅਨੁਮਾਨ ਹੈ ਜਿਸ ਦੀ ਇੱਕ ਸੋਹਣੀ ਖਾਸੀਅਤ ਹੈ।",
        "ਦੋ ਹਜ਼ਾਰ ਤੇਰਾਂ ਵਿੱਚ, McGuire ਅਤੇ Bavoil ਨੇ ਭਾਰ-ਅਧਾਰਿਤ ਮਿਸ਼ਰਤ ਪਾਰਦਰਸ਼ਤਾ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤੀ।",
        "ਉਨ੍ਹਾਂ ਨੂੰ ਕਿਸੇ ਵੀ ਕ੍ਰਮ ਵਿੱਚ ਖਿੱਚੋ।",
        "ਹਰ ਫਰੈਗਮੈਂਟ ਆਪਣਾ ਪ੍ਰੀਮਲਟੀਪਲਾਈਡ ਰੰਗ, ਡੂੰਘਾਈ ਨਾਲ ਸੁੰਗੜਦੇ ਭਾਰ ਨਾਲ ਸਕੇਲ ਕੀਤਾ ਹੋਇਆ, ਇੱਕ ਇਕੱਠ ਬਫ਼ਰ ਵਿੱਚ ਜੋੜਦਾ ਹੈ — ਇਸ ਦਾ ਭਾਰਿਆ ਐਲਫ਼ਾ ਇਸ ਦੇ ਨਾਲ।",
        "ਦੂਜਾ ਬਫ਼ਰ ਇੱਕ ਤੋਂ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ ਅਤੇ ਹਰ ਫਰੈਗਮੈਂਟ ਲਈ ਇੱਕ ਘਟਾਓ ਐਲਫ਼ਾ ਗੁਣਾ ਕਰਦਾ ਹੈ, ਪਿਛੋਕੜ ਦੇ ਬਚੇ ਹੋਏ ਹਿੱਸੇ ਨਾਲ ਖਤਮ ਹੁੰਦਾ ਹੈ, ਜਵਾਬ ਦਾ ਇੱਕੋ-ਇੱਕ ਸਹੀ ਹਿੱਸਾ।",
        "McGuire ਅਤੇ Bavoil ਨੇ ਉਸ ਹਿੱਸੇ ਦਾ ਨਾਂ revealage ਰੱਖਿਆ।",
        "ਇੱਕ ਆਖਰੀ ਪਾਸ ਉਨ੍ਹਾਂ ਨੂੰ ਵੰਡਦਾ ਹੈ ਅਤੇ ਨਤੀਜੇ ਨੂੰ revealage ਦੁਆਰਾ ਪਿਛੋਕੜ ਉੱਤੇ ਰੱਖਦਾ ਹੈ।",
        "ਜੋੜ ਅਤੇ ਗੁਣਨਫਲ ਪਹੁੰਚਣ ਦੇ ਕ੍ਰਮ ਦੀ ਪਰਵਾਹ ਨਹੀਂ ਕਰਦੇ, ਇਸ ਲਈ ਤਸਵੀਰ ਇਸ ਉੱਤੇ ਨਿਰਭਰ ਨਹੀਂ ਕਰ ਸਕਦੀ।",
        "ਇਮਾਨਦਾਰੀ: ਇੱਕ ਔਸਤ ਜੋ ਡੂੰਘਾਈ ਨੂੰ ਇੱਕ ਸੰਕੇਤ ਵਜੋਂ ਪਹਿਨਦਾ ਹੈ, ਅਸਲ ਰੁਕਾਵਟ ਨਹੀਂ।",
        "ਇੱਕ ਹਲਕੀ ਦੂਰ ਦੀ ਪਰਤ ਇੱਕ ਲਗਭਗ ਅਪਾਰਦਰਸ਼ੀ ਨੇੜਲੀ ਪਰਤ ਵਿੱਚੋਂ ਰਿਸ ਸਕਦੀ ਹੈ: ਕਿਸੇ ਚੀਜ਼ ਨੇ ਇਸ ਨੂੰ ਇੱਕ ਘਟਾਓ ਨੇੜਲੇ ਐਲਫ਼ਾ ਨਾਲ ਗੁਣਾ ਨਹੀਂ ਕੀਤਾ।",
    ],
    [
        "ਇਹੀ ਉਹ ਪਾਰਦਰਸ਼ਤਾ ਹੈ ਜੋ ਸਪੁਰਦ ਹੁੰਦੀ ਹੈ।",
        "ਕਣ ਪ੍ਰਣਾਲੀਆਂ — ਧੂੰਆਂ, ਚਿੰਗਾਰੀਆਂ, ਫੁਹਾਰ — ਅਸਲ ਇੰਜਣਾਂ ਵਿੱਚ ਇਸੇ ਤਰ੍ਹਾਂ ਖਿੱਚੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਕਿਉਂਕਿ ਕਣ ਲਗਾਤਾਰ ਇੱਕ ਦੂਜੇ ਨੂੰ ਕੱਟਦੇ ਹਨ, ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਛਾਂਟਣਾ ਝਟਕੇ ਪੈਦਾ ਕਰਦਾ ਹੈ।",
        "ਸ਼ੀਸ਼ਾ ਅਤੇ ਵਾਲ ਕਾਰਡ ਚਾਲਾਂ ਦੇ ਉਸੇ ਪਰਿਵਾਰ 'ਤੇ ਟਿਕਦੇ ਹਨ: ਜਿਓਮੈਟਰੀ ਜੋ ਆਪਣੇ ਆਪ ਨੂੰ ਕੱਟਦੀ ਹੈ, ਛਾਂਟੀ ਨਹੀਂ ਜਾ ਸਕਦੀ, ਇਸ ਲਈ ਇਹ ਇਕੱਠੀ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।",
        "ਇੱਕ ਵਿਚਾਰ, ਤਿੰਨ ਪਹਿਰਾਵੇ: ਛਿੱਲਣਾ ਸੱਚਾ ਕ੍ਰਮ ਪਰਤ ਦਰ ਪਰਤ ਖਰੀਦਦਾ ਹੈ, ਲਿਸਟਾਂ ਇਸ ਨੂੰ ਫਰੈਗਮੈਂਟ ਦਰ ਫਰੈਗਮੈਂਟ ਖਰੀਦਦੀਆਂ ਹਨ, ਅਤੇ ਭਾਰ-ਅਧਾਰਿਤ ਮਿਸ਼ਰਣ ਇਸ ਨੂੰ ਇਨਕਾਰ ਕਰਦਾ ਹੈ, ਜੋੜਾਂ ਤੋਂ ਇਸ ਦਾ ਅਨੁਮਾਨ ਲਗਾਉਂਦਾ ਹੈ।",
        "ਤਿੰਨੇ ਉਸ ਕੰਪੋਜ਼ਿਟ ਦਾ ਪਿੱਛਾ ਕਰਦੇ ਹਨ ਜੋ ਪੋਰਟਰ ਅਤੇ ਡਫ਼ ਨੇ ਐਪੀਸੋਡ ਚੌਵੀ ਵਿੱਚ ਲਿਖਿਆ ਸੀ — over ਓਪਰੇਟਰ — over ਦੁਆਰਾ ਮੰਗਿਆ ਕ੍ਰਮ ਕਦੇ ਪੈਦਾ ਕੀਤੇ ਬਿਨਾਂ।",
        "ਅਤੇ ਮਿਸ਼ਰਣਾਂ ਦੇ ਇੱਕ ਪਰਿਵਾਰ ਨੂੰ ਕ੍ਰਮ ਦੀ ਕਦੇ ਲੋੜ ਹੀ ਨਹੀਂ ਪਈ: ਜੋੜ ਵਟਾਂਦਰਾ ਕਰਦਾ ਹੈ — ਪਰਤਾਂ ਬਦਲੋ ਅਤੇ ਜੋੜ ਉਹੀ ਜੋੜ ਹੈ।",
        "ਇਹ ਅਗਲਾ ਐਪੀਸੋਡ ਹੈ।",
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
        with open(os.path.join(SUBS, f"order-independent-transparency.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "order-independent-transparency.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Order That Does Not Exist",
              2: "Exact, and Expensive",
              3: "The Approximation Everyone Ships",
              4: "Where It Lives"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Order-Independent Transparency? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 24, 2026) — native-speaker review recommended before publishing.",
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
