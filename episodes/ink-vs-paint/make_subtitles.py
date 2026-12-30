"""Subtitles for the What is the Difference Between Ink and Paint? episode — What is the Difference Between Ink and Paint?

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

Outputs: subtitles/ink-vs-paint.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/ink-vs-paint.en.studio.srt (English, pre-shifted by the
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
        "Entrez dans un magasin de beaux-arts et l'encre et la peinture se tiennent sur des étagères voisines, toutes deux des liquides colorés dans de petits contenants.",
        "La ressemblance s'arrête à peu près là.",
        "L'encre est un liquide coloré — un gel, une solution, une pâte — dont tout le travail est de marquer une surface : laisser une image, une ligne de texte, un dessin.",
        'La peinture est un liquide coloré avec un second travail.',
        "Appliquée sur une surface et laissée à sécher, elle cesse d'être un liquide et devient une couche : un film qui couvre ce qui se trouve en dessous et continue de le protéger.",
        "C'est la différence à laquelle tout le reste de cet épisode tient.",
        "L'encre est un système de livraison pour le colorant, conçu pour arriver et en avoir fini.",
        'La peinture est un système de livraison pour un revêtement.',
        "L'une laisse une tache avec une forme.",
        "L'autre laisse une peau.",
        "La distinction n'est pas non plus un raffinement moderne.",
        "L'encre est parmi les plus anciens matériaux manufacturés qui soient — suie et colle, broyées, séchées et reliquéfiées, servaient à écrire il y a des milliers d'années — et elle est née, dès le premier bâton, comme un outil de marquage.",
    ],
    [
        "Toutes deux commencent par un colorant, et c'est là qu'apparaît la première fourche.",
        "Un colorant peut être une teinture : une substance qui se dissout dans son liquide comme le sucre se dissout dans le thé, jusqu'à la molécule unique.",
        "Ou ce peut être un pigment : un solide qui ne se dissout jamais du tout, broyé en particules et maintenu en suspension, comme le sable tient dans l'eau secouée.",
        "L'encre vit des deux côtés de cette fourche.",
        "Les encres à base de teinture sont fortes — plus de couleur par gramme que le pigment ne peut en fournir — mais une teinture dissoute voyage avec son solvant, s'infiltrant dans le papier, bavant aux bords d'un trait, et s'estompant plus vite à la lumière.",
        "Les encres pigmentaires garent leurs particules sur la surface à la place : plus résistantes à la décoloration, au prix d'une gamme plus étroite et d'une facture plus élevée.",
        'La peinture hésite à peine à la fourche.',
        "Un revêtement qui doit cacher ce qui se trouve sous lui a besoin de particules — des solides qui absorbent certaines longueurs d'onde et renvoient le reste en le diffusant — alors la peinture est le terrain de jeu du pigment, les teintures n'y apparaissant que dans les lasures et les glacis, où cacher est exactement ce que l'on ne veut pas.",
    ],
    [
        "Ce que la peinture a, et que l'encre n'a pour l'essentiel pas, c'est un formeur de film.",
        "La recette de la peinture est pigment plus un véhicule construit autour d'un liant — une résine ou une huile construite pour devenir le film.",
        "Un diluant peut être du voyage pour le faire couler, mais le diluant est un invité : il s'évapore, et seuls liant et pigment restent, fondus en une peau continue.",
        "Peinture de maison, vernis, le revêtement d'une voiture — des liants différents, le même tour.",
        "Une peinture latex pour la maison forme son film différemment : son liant arrive en particules de polymère dispersées dans l'eau, et à mesure que l'eau s'en va, elles se serrent les unes contre les autres et fusionnent.",
        "Le véhicule de l'encre a le plus humble travail d'un transporteur.",
        "Il déplace le colorant vers le papier, puis sèche ou s'enfonce — une couche si mince que le papier reste le corps visible.",
        "L'encre d'imprimerie est le cas intermédiaire : une pâte, huileuse depuis Gutenberg, parce que les encres aqueuses des scribes ne voulaient pas coller aux caractères métalliques.",
    ],
    [
        'Le colorant répond à des maîtres différents dans les deux matériaux.',
        "La couleur d'une encre est un partenariat avec son substrat.",
        'Le blanc du papier fait partie de chaque couleur imprimée — tout le système du dernier épisode repose dessus — et changez le papier, la couleur bouge.',
        "Les papiers jet d'encre sont couchés pour arbitrer ce partenariat — des couchages qui attrapent la teinture et la tiennent à la surface.",
        "L'encre peut même disparaître dans sa surface et y réagir, se liant à la cellulose pour une marque permanente.",
        "La couleur d'une peinture répond à son film.",
        "Ce qui compte, c'est une couche assez épaisse, et assez chargée, pour cacher ce qui est en dessous — parce que la surface n'est pas invitée au résultat.",
        "C'est pourquoi la peinture se vend au pouvoir couvrant et pas l'encre ; pourquoi un peintre apprête un mur, et un imprimeur choisit le papier comme un ingrédient.",
        "L'encre colore une surface.",
        'La peinture la remplace.',
        "C'est toute la différence : tout le reste — la chimie, le coût, le métier — ce sont ces deux phrases qui se déploient.",
    ],
]

ES = [
    [
        'Entra en una tienda de arte y la tinta y la pintura están en estantes vecinos, ambas líquidos de color en recipientes pequeños.',
        'El parecido termina más o menos ahí.',
        'La tinta es un líquido de color —un gel, una solución, una pasta— cuyo único trabajo es marcar una superficie: dejar una imagen, una línea de texto, un diseño.',
        'La pintura es un líquido de color con un segundo trabajo.',
        'Aplicada a una superficie y dejada secar, deja de ser un líquido y se convierte en una capa: una película que cubre lo que hay debajo y sigue protegiéndolo.',
        'Esa es la diferencia de la que cuelga todo lo demás en este episodio.',
        'La tinta es un sistema de entrega de colorante, diseñado para llegar y terminar.',
        'La pintura es un sistema de entrega de un recubrimiento.',
        'Una deja una mancha con una forma.',
        'La otra deja una piel.',
        'La distinción tampoco es un refinamiento moderno.',
        'La tinta está entre los materiales manufacturados más antiguos que existen —hollín y cola, molidos, secados y relicuados, se usaban para escribir hace miles de años— y nació, desde la primera barra, como una herramienta de marcado.',
    ],
    [
        'Ambas empiezan con un colorante, y aquí aparece la primera bifurcación.',
        'Un colorante puede ser un tinte: una sustancia que se disuelve en su líquido como el azúcar se disuelve en el té, hasta la molécula individual.',
        'O puede ser un pigmento: un sólido que nunca se disuelve, molido en partículas y mantenido en suspensión, como la arena se sostiene en el agua agitada.',
        'La tinta vive a ambos lados de esa bifurcación.',
        'Las tintas basadas en tintes son fuertes —más color por gramo del que el pigmento puede lograr— pero un tinte disuelto viaja con su solvente, empapando el papel, sangrando en los bordes de una línea y desvaneciéndose más rápido a la luz.',
        'Las tintas de pigmento aparcan sus partículas en la superficie en su lugar: más resistentes al color, al precio de una gama más estrecha y una factura más alta.',
        'La pintura apenas duda en la bifurcación.',
        'Un recubrimiento que debe ocultar lo que hay bajo él necesita partículas —sólidos que absorben algunas longitudes de onda y dispersan el resto de vuelta— así que la pintura es el territorio del pigmento, con tintes que aparecen solo en tintes para madera y veladuras, donde ocultar es exactamente lo que no quieres.',
    ],
    [
        'Lo que la pintura tiene, y la tinta en su mayoría no, es un formador de película.',
        'La receta de la pintura es pigmento más un vehículo construido alrededor de un aglutinante —una resina o un aceite construido para convertirse en la película.',
        'Un diluyente puede acompañar para hacerlo fluir, pero el diluyente es un invitado: se evapora, y solo quedan el aglutinante y el pigmento, fundidos en una piel continua.',
        'Pintura de casa, barniz, el recubrimiento de un coche —aglutinantes diferentes, el mismo truco.',
        'Una pintura de látex para casas forma su película de otra manera: su aglutinante llega como partículas de polímero dispersas en agua, y a medida que el agua se va, se juntan y se funden.',
        'El vehículo de la tinta tiene el trabajo más humilde de un transportador.',
        'Mueve el colorante al papel, luego se seca o se hunde —una capa tan fina que el papel sigue siendo el cuerpo visible.',
        'La tinta de imprenta es el caso intermedio: una pasta, aceitosa desde Gutenberg, porque las tintas acuosas de los escribas no se pegaban al tipo metálico.',
    ],
    [
        'El colorante responde a amos diferentes en los dos materiales.',
        'El color de una tinta es una sociedad con su sustrato.',
        'El blanco del papel es parte de cada color impreso —todo el sistema del último episodio descansa en él— y cambia el papel, el color se mueve.',
        'Los papeles de inyección de tinta están recubiertos para arbitrar esa sociedad —recubrimientos que atrapan el tinte y lo sostienen en la superficie.',
        'La tinta puede incluso desaparecer dentro de su superficie y reaccionar allí, enlazándose con la celulosa para una marca permanente.',
        'El color de una pintura responde a su película.',
        'Lo que importa es una capa lo bastante gruesa, y lo bastante cargada, para ocultar lo que hay debajo —porque la superficie no está invitada al resultado.',
        'Por eso la pintura se vende por cobertura y la tinta no; por eso un pintor imprima una pared, y un impresor elige el papel como un ingrediente.',
        'La tinta colorea una superficie.',
        'La pintura la reemplaza.',
        'Esa es toda la diferencia: todo lo demás —la química, el costo, el oficio— son esas dos frases desplegándose.',
    ],
]

IT = [
    [
        'Entrate in un negozio di belle arti e inchiostro e pittura stanno su scaffali vicini, entrambi liquidi colorati in piccoli contenitori.',
        'La somiglianza finisce più o meno lì.',
        "L'inchiostro è un liquido colorato — un gel, una soluzione, una pasta — il cui unico lavoro è segnare una superficie: lasciare un'immagine, una riga di testo, un disegno.",
        'La pittura è un liquido colorato con un secondo lavoro.',
        'Applicata a una superficie e lasciata asciugare, smette di essere un liquido e diventa uno strato: un film che copre ciò che sta sotto e continua a proteggerlo.',
        'È la differenza da cui dipende tutto il resto di questo episodio.',
        "L'inchiostro è un sistema di consegna per il colorante, progettato per arrivare e aver finito.",
        'La pittura è un sistema di consegna per un rivestimento.',
        'Uno lascia una macchia con una forma.',
        "L'altra lascia una pelle.",
        'La distinzione non è nemmeno un raffinamento moderno.',
        "L'inchiostro è tra i materiali manufatti più antichi che esistano — fuliggine e colla, macinate, essiccate e riliquefatte, si usavano per scrivere migliaia di anni fa — ed è nato, fin dal primo bastoncino, come uno strumento per marcare.",
    ],
    [
        'Entrambi iniziano con un colorante, ed è qui che appare la prima biforcazione.',
        'Un colorante può essere un colorante solubile: una sostanza che si dissolve nel suo liquido come lo zucchero si dissolve nel tè, fino alla singola molecola.',
        "O può essere un pigmento: un solido che non si dissolve mai del tutto, macinato in particelle e tenuto in sospensione, come la sabbia sta nell'acqua agitata.",
        "L'inchiostro vive su entrambi i lati di quella biforcazione.",
        'Gli inchiostri a base di colorante solubile sono forti — più colore per grammo di quanto il pigmento possa gestire — ma un colorante dissolto viaggia con il suo solvente, inzuppando la carta, sbavando ai bordi di una linea e sbiadendo più in fretta alla luce.',
        'Gli inchiostri a pigmento parcheggiano invece le loro particelle sulla superficie: più resistenti allo sbiadimento, al prezzo di una gamma più ristretta e di un conto più alto.',
        'La pittura esita appena alla biforcazione.',
        "Un rivestimento che deve nascondere ciò che sta sotto ha bisogno di particelle — solidi che assorbono alcune lunghezze d'onda e disperdono il resto all'indietro — così la pittura è il terreno di casa del pigmento, con i coloranti solubili che appaiono solo in mordenti e velature, dove nascondere è esattamente ciò che non si vuole.",
    ],
    [
        "Ciò che la pittura ha, e l'inchiostro per lo più non ha, è un formatore di film.",
        'La ricetta della pittura è pigmento più un veicolo costruito attorno a un legante — una resina o un olio costruito per diventare il film.',
        'Un diluente può accompagnare per farlo scorrere, ma il diluente è un ospite: evapora, e restano solo legante e pigmento, fusi in una pelle continua.',
        "Pittura per la casa, vernice, il rivestimento di un'auto — leganti diversi, lo stesso trucco.",
        "Una pittura al lattice per la casa forma il suo film in un altro modo: il suo legante arriva come particelle di polimero disperse in acqua, e man mano che l'acqua se ne va, si stringono insieme e si fondono.",
        "Il veicolo dell'inchiostro ha il più umile lavoro di un trasportatore.",
        'Sposta il colorante sulla carta, poi asciuga o affonda — uno strato così sottile che la carta resta il corpo visibile.',
        "L'inchiostro da stampa è il caso intermedio: una pasta, oleosa dai tempi di Gutenberg, perché gli inchiostri acquosi degli scribi non volevano attaccarsi ai caratteri metallici.",
    ],
    [
        'Il colorante risponde a padroni diversi nei due materiali.',
        'Il colore di un inchiostro è una società con il suo substrato.',
        "Il bianco della carta è parte di ogni colore stampato — l'intero sistema dell'ultimo episodio poggia su di esso — e cambiate la carta, il colore si muove.",
        "Le carte per getto d'inchiostro sono patinate per arbitrare quella società — patine che catturano il colorante e lo tengono in superficie.",
        "L'inchiostro può persino sparire dentro la sua superficie e reagire lì, legandosi alla cellulosa per un segno permanente.",
        'Il colore di una pittura risponde al suo film.',
        'Ciò che conta è uno strato abbastanza spesso, e abbastanza carico, da nascondere ciò che sta sotto — perché la superficie non è invitata al risultato.',
        "Ecco perché la pittura si vende per copertura e l'inchiostro no; perché un imbianchino prepara un muro con il fondo, e uno stampatore sceglie la carta come un ingrediente.",
        "L'inchiostro colora una superficie.",
        'La pittura la sostituisce.',
        'È tutta la differenza: tutto il resto — la chimica, il costo, il mestiere — sono quelle due frasi che si dispiegano.',
    ],
]

PT_BR = [
    [
        'Entre em uma loja de materiais artísticos e a tinta de escrever e a tinta de pintar ficam em prateleiras vizinhas, ambas líquidos coloridos em pequenos recipientes.',
        'A semelhança praticamente termina aí.',
        'A tinta de escrever é um líquido colorido — um gel, uma solução, uma pasta — cujo trabalho inteiro é marcar uma superfície: deixar uma imagem, uma linha de texto, um desenho.',
        'A tinta de pintar é um líquido colorido com um segundo trabalho.',
        'Aplicada a uma superfície e deixada secar, ela para de ser um líquido e se torna uma camada: um filme que cobre o que está por baixo e continua protegendo-o.',
        'Essa é a diferença da qual tudo o mais neste episódio depende.',
        'A tinta de escrever é um sistema de entrega de corante, projetado para chegar e terminar.',
        'A tinta de pintar é um sistema de entrega de um revestimento.',
        'Uma deixa uma mancha com uma forma.',
        'A outra deixa uma pele.',
        'A distinção também não é um refinamento moderno.',
        'A tinta de escrever está entre os materiais manufaturados mais antigos que existem — fuligem e cola, moídas, secas e reliquefeitas, já eram usadas para escrever há milhares de anos — e ela nasceu, desde o primeiro bastão, como uma ferramenta de marcação.',
    ],
    [
        'Ambas começam com um corante, e aqui aparece a primeira bifurcação.',
        'Um corante pode ser um corante solúvel: uma substância que se dissolve no seu líquido como o açúcar se dissolve no chá, até a molécula individual.',
        'Ou pode ser um pigmento: um sólido que nunca se dissolve, moído em partículas e mantido em suspensão, como a areia fica na água agitada.',
        'A tinta de escrever vive nos dois lados dessa bifurcação.',
        'Tintas à base de corante solúvel são fortes — mais cor por grama do que o pigmento consegue — mas um corante dissolvido viaja com o seu solvente, encharcando o papel, sangrando nas bordas de uma linha e desbotando mais rápido na luz.',
        'Tintas pigmentadas estacionam suas partículas na superfície: mais resistentes à cor, ao preço de uma gama mais estreita e uma conta mais alta.',
        'A tinta de pintar mal hesita na bifurcação.',
        'Um revestimento que precisa esconder o que está sob ele precisa de partículas — sólidos que absorvem alguns comprimentos de onda e espalham o resto de volta — então a tinta de pintar é o território do pigmento, com corantes solúveis aparecendo apenas em vernizes tingidos e veladuras, onde esconder é exatamente o que você não quer.',
    ],
    [
        'O que a tinta de pintar tem, e a de escrever em geral não, é um formador de filme.',
        'A receita da tinta de pintar é pigmento mais um veículo construído em torno de um ligante — uma resina ou um óleo construído para se tornar o filme.',
        'Um diluente pode acompanhar para fazê-la fluir, mas o diluente é um convidado: ele evapora, e só o ligante e o pigmento permanecem, fundidos em uma pele contínua.',
        'Tinta de casa, verniz, o revestimento de um carro — ligantes diferentes, o mesmo truque.',
        'Uma tinta látex de casa forma o seu filme de outro jeito: o seu ligante chega como partículas de polímero dispersas em água, e à medida que a água sai elas se juntam e se fundem.',
        'O veículo da tinta de escrever tem o trabalho mais humilde de um transportador.',
        'Ele move o corante para o papel, depois seca ou afunda — uma camada tão fina que o papel continua sendo o corpo visível.',
        'A tinta de impressão é o caso intermediário: uma pasta, oleosa desde Gutenberg, porque as tintas aguadas dos escribas não grudavam no tipo metálico.',
    ],
    [
        'O corante responde a senhores diferentes nos dois materiais.',
        'A cor de uma tinta de escrever é uma parceria com o seu substrato.',
        'O branco do papel faz parte de cada cor impressa — todo o sistema do último episódio repousa nele — e troque o papel, a cor se move.',
        'Papéis para jato de tinta são revestidos para arbitrar essa parceria — revestimentos que capturam o corante e o mantêm na superfície.',
        'A tinta pode até desaparecer dentro da sua superfície e reagir ali, ligando-se à celulose para uma marca permanente.',
        'A cor de uma tinta de pintar responde ao seu filme.',
        'O que importa é uma camada espessa o bastante, e carregada o bastante, para esconder o que está embaixo — porque a superfície não é convidada para o resultado.',
        'É por isso que tinta de pintar se vende por cobertura e a de escrever não; por isso um pintor prepara uma parede com fundo, e um impressor escolhe o papel como um ingrediente.',
        'A tinta de escrever colore uma superfície.',
        'A tinta de pintar a substitui.',
        'Essa é toda a diferença: todo o resto — a química, o custo, o ofício — são essas duas frases se desdobrando.',
    ],
]

PT_PT = [
    [
        'Entre numa loja de belas-artes e a tinta de escrever e a tinta de pintar ficam em prateleiras vizinhas, ambas líquidos coloridos em pequenos recipientes.',
        'A semelhança praticamente acaba aí.',
        'A tinta de escrever é um líquido colorido — um gel, uma solução, uma pasta — cujo trabalho inteiro é marcar uma superfície: deixar uma imagem, uma linha de texto, um desenho.',
        'A tinta de pintar é um líquido colorido com um segundo trabalho.',
        'Aplicada a uma superfície e deixada a secar, deixa de ser um líquido e torna-se uma camada: um filme que cobre o que está por baixo e continua a protegê-lo.',
        'Essa é a diferença da qual tudo o resto neste episódio depende.',
        'A tinta de escrever é um sistema de entrega de corante, concebido para chegar e terminar.',
        'A tinta de pintar é um sistema de entrega de um revestimento.',
        'Uma deixa uma mancha com uma forma.',
        'A outra deixa uma pele.',
        'A distinção também não é um refinamento moderno.',
        'A tinta de escrever está entre os materiais manufaturados mais antigos que existem — fuligem e cola, moídas, secas e voltadas a liquefazer, já serviam para escrever há milhares de anos — e nasceu, desde o primeiro bastão, como uma ferramenta de marcação.',
    ],
    [
        'Ambas começam com um corante, e aqui aparece a primeira bifurcação.',
        'Um corante pode ser um corante solúvel: uma substância que se dissolve no seu líquido como o açúcar se dissolve no chá, até à molécula individual.',
        'Ou pode ser um pigmento: um sólido que nunca se dissolve, moído em partículas e mantido em suspensão, como a areia fica na água agitada.',
        'A tinta de escrever vive nos dois lados dessa bifurcação.',
        'As tintas à base de corante solúvel são fortes — mais cor por grama do que o pigmento consegue — mas um corante dissolvido viaja com o seu solvente, ensopando o papel, sangrando nos bordos de uma linha e desbotando mais depressa à luz.',
        'As tintas pigmentadas estacionam as suas partículas na superfície: mais resistentes à cor, ao preço de uma gama mais estreita e de uma conta mais alta.',
        'A tinta de pintar mal hesita na bifurcação.',
        'Um revestimento que tem de esconder o que está sob ele precisa de partículas — sólidos que absorvem alguns comprimentos de onda e espalham o resto de volta — por isso a tinta de pintar é o território do pigmento, com corantes solúveis a aparecerem apenas em velaturas e vernizes tingidos, onde esconder é exatamente o que não se quer.',
    ],
    [
        'O que a tinta de pintar tem, e a de escrever em geral não, é um formador de filme.',
        'A receita da tinta de pintar é pigmento mais um veículo construído em torno de um ligante — uma resina ou um óleo construído para se tornar o filme.',
        'Um diluente pode acompanhar para fazê-la fluir, mas o diluente é um convidado: evapora, e só o ligante e o pigmento permanecem, fundidos numa pele contínua.',
        'Tinta de casa, verniz, o revestimento de um carro — ligantes diferentes, o mesmo truque.',
        'Uma tinta de látex de casa forma o seu filme de outra maneira: o seu ligante chega como partículas de polímero dispersas em água, e à medida que a água sai elas juntam-se e fundem-se.',
        'O veículo da tinta de escrever tem o trabalho mais humilde de um transportador.',
        'Move o corante para o papel, depois seca ou afunda-se — uma camada tão fina que o papel continua a ser o corpo visível.',
        'A tinta de impressão é o caso intermédio: uma pasta, oleosa desde Gutenberg, porque as tintas aguadas dos escribas não se colavam ao tipo metálico.',
    ],
    [
        'O corante responde a senhores diferentes nos dois materiais.',
        'A cor de uma tinta de escrever é uma parceria com o seu substrato.',
        'O branco do papel faz parte de cada cor impressa — todo o sistema do último episódio assenta nele — e mude o papel, a cor move-se.',
        'Os papéis para jato de tinta são revestidos para arbitrar essa parceria — revestimentos que apanham o corante e o mantêm à superfície.',
        'A tinta pode até desaparecer dentro da sua superfície e reagir ali, ligando-se à celulose para uma marca permanente.',
        'A cor de uma tinta de pintar responde ao seu filme.',
        'O que importa é uma camada espessa o bastante, e carregada o bastante, para esconder o que está por baixo — porque a superfície não é convidada para o resultado.',
        'É por isso que a tinta de pintar se vende por cobertura e a de escrever não; por isso um pintor aplica primário numa parede, e um impressor escolhe o papel como um ingrediente.',
        'A tinta de escrever colore uma superfície.',
        'A tinta de pintar substitui-a.',
        'Essa é toda a diferença: tudo o resto — a química, o custo, o ofício — são essas duas frases a desdobrarem-se.',
    ],
]

ZH = [
    [
        '走进一家美术用品店，墨水和涂料就摆在相邻的货架上，两者都是装在小容器里的彩色液体。',
        '它们的相似之处基本就到此为止了。',
        '墨水是一种彩色液体——凝胶、溶液、糊剂——它的全部工作就是在表面上留下标记：留下一幅图像、一行文字、一个设计。',
        '涂料是一种带着第二份工作的彩色液体。',
        '涂到表面上并晾干之后，它就不再是液体，而变成一层膜：一层覆盖住下面东西、并持续保护它的薄膜。',
        '这就是本集其余一切内容所系的那条区别。',
        '墨水是色料的递送系统，生来就是为了抵达、然后完事。',
        '涂料是涂层的递送系统。',
        '一个留下一块有形状的污迹。',
        '另一个留下一层皮肤。',
        '这条区别也不是什么现代才有的精细划分。',
        '墨水是现存最古老的人造材料之一——烟灰加胶，磨碎、晾干、再重新液化，几千年前就被用来书写——它从第一根墨条起，就是作为标记工具诞生的。',
    ],
    [
        '两者都始于一种色料，而第一条岔路就在这里出现。',
        '色料可以是染料：一种像糖溶于茶那样溶进自身液体的物质，一直溶到单个分子。',
        '或者它可以是颜料：一种永不溶解的固体，被磨成颗粒悬浮在液体里，就像沙子悬在摇晃过的水里。',
        '墨水生活在岔路的两边。',
        '染料型墨水很强劲——每克能给出的颜色比颜料更多——但溶解了的染料会跟着溶剂走，渗进纸里，在线条边缘洇开，并且在光下褪色更快。',
        '颜料型墨水则把颗粒停泊在表面上：更耐褪色，代价是色域更窄、账单更高。',
        '涂料在岔路前几乎不犹豫。',
        '一层必须遮住下面东西的涂层需要颗粒——能吸收某些波长、把其余波长散射回去的固体——所以涂料是颜料的主场，染料只出现在染色剂和罩染里，而在那里，遮盖恰恰是你不想要的东西。',
    ],
    [
        '涂料有、而墨水大体没有的，是成膜剂。',
        '涂料的配方是颜料加一个围绕粘合剂构建的载体——一种树脂或油，生来就是要变成那层膜。',
        '稀释剂可以随行，让它能流动，但稀释剂只是个客人：它蒸发掉，最后只剩下粘合剂和颜料，熔合成一层连续的皮肤。',
        '墙面漆、清漆、汽车上的涂层——不同的粘合剂，同一个把戏。',
        '乳胶墙面漆形成膜的方式不一样：它的粘合剂以分散在水中的聚合物颗粒的形式到来，随着水离开，颗粒挤到一起并融合。',
        '墨水的载体承担的是一份更卑微的运载工作。',
        '它把色料搬到纸上，然后变干或沉下去——薄薄的一层，薄到纸仍然是看得见的主体。',
        '印刷油墨是中间情形：一种糊剂，从古腾堡起就是油性的，因为抄写员的水性墨水不肯粘在金属活字上。',
    ],
    [
        '色料在两种材料里听命于不同的主人。',
        '墨水的颜色是与它的基底之间的一场合伙关系。',
        '纸的白色是每一种印刷颜色的一部分——上一集的系统就建立在它之上——换掉纸，颜色就跟着变。',
        '喷墨纸之所以要涂层，正是为了仲裁这场合伙关系——涂层抓住染料，把它固定在表面。',
        '墨水甚至可以消失进自己的表面并在那里发生反应，与纤维素结合，形成永久的标记。',
        '涂料的颜色听命于它的膜。',
        '重要的是一层足够厚、装载足够多的膜，能把下面的东西遮住——因为表面没有被邀请参与结果。',
        '这就是为什么涂料按遮盖力出售而墨水不按；为什么油漆工要给墙上底漆，而印刷工挑选纸张就像挑一种食材。',
        '墨水给表面上色。',
        '涂料替换掉表面。',
        '这就是全部区别：其余的一切——化学、成本、手艺——都是这两句话在各自展开自己。',
    ],
]

PA = [
    [
        'ਇੱਕ ਕਲਾ ਸਟੋਰ ਵਿੱਚ ਜਾਓ ਅਤੇ ਸਿਆਹੀ ਅਤੇ ਪੇਂਟ ਨਾਲ-ਨਾਲ ਦੀਆਂ ਸ਼ੈਲਫ਼ਾਂ ਉੱਤੇ ਬੈਠੇ ਹਨ, ਦੋਵੇਂ ਛੋਟੇ ਡੱਬਿਆਂ ਵਿੱਚ ਰੰਗਦਾਰ ਤਰਲ।',
        'ਮਿਲਦੀ-ਜੁਲਦੀ ਗੱਲ ਉੱਥੇ ਹੀ ਮੁੱਕ ਜਾਂਦੀ ਹੈ।',
        'ਸਿਆਹੀ ਇੱਕ ਰੰਗਦਾਰ ਤਰਲ ਹੈ — ਇੱਕ ਜੈੱਲ, ਇੱਕ ਘੋਲ, ਇੱਕ ਪੇਸਟ — ਜਿਸ ਦਾ ਸਾਰਾ ਕੰਮ ਇੱਕ ਸਤਹ ਨੂੰ ਨਿਸ਼ਾਨ ਲਾਉਣਾ ਹੈ: ਇੱਕ ਤਸਵੀਰ, ਪਾਠ ਦੀ ਇੱਕ ਲਾਈਨ, ਇੱਕ ਡਿਜ਼ਾਈਨ ਛੱਡਣਾ।',
        'ਪੇਂਟ ਇੱਕ ਦੂਜਾ ਕੰਮ ਰੱਖਣ ਵਾਲਾ ਰੰਗਦਾਰ ਤਰਲ ਹੈ।',
        'ਇੱਕ ਸਤਹ ਉੱਤੇ ਲਾਇਆ ਜਾ ਕੇ ਸੁੱਕਣ ਦਿੱਤਾ ਜਾਵੇ, ਤਾਂ ਇਹ ਤਰਲ ਹੋਣਾ ਬੰਦ ਕਰ ਕੇ ਇੱਕ ਪਰਤ ਬਣ ਜਾਂਦਾ ਹੈ: ਇੱਕ ਫਿਲਮ ਜੋ ਹੇਠਾਂ ਵਾਲੀ ਚੀਜ਼ ਨੂੰ ਢੱਕਦੀ ਹੈ ਅਤੇ ਉਸ ਦੀ ਰੱਖਿਆ ਕਰਦੀ ਰਹਿੰਦੀ ਹੈ।',
        'ਇਹੀ ਉਹ ਫਰਕ ਹੈ ਜਿਸ ਉੱਤੇ ਇਸ ਐਪੀਸੋਡ ਵਿੱਚ ਬਾਕੀ ਸਭ ਕੁਝ ਟਿਕਿਆ ਹੈ।',
        'ਸਿਆਹੀ ਰੰਗਦਾਰ ਪਦਾਰਥ ਲਈ ਇੱਕ ਪਹੁੰਚ ਪ੍ਰਣਾਲੀ ਹੈ, ਪਹੁੰਚਣ ਅਤੇ ਮੁੱਕ ਜਾਣ ਲਈ ਬਣਾਈ ਗਈ।',
        'ਪੇਂਟ ਇੱਕ ਪਰਤ ਲਈ ਪਹੁੰਚ ਪ੍ਰਣਾਲੀ ਹੈ।',
        'ਇੱਕ ਆਕਾਰ ਵਾਲਾ ਧੱਬਾ ਛੱਡਦੀ ਹੈ।',
        'ਦੂਜੀ ਇੱਕ ਚਮੜੀ ਛੱਡਦੀ ਹੈ।',
        'ਇਹ ਭੇਦ ਕੋਈ ਆਧੁਨਿਕ ਸੁਧਾਰ ਵੀ ਨਹੀਂ ਹੈ।',
        'ਸਿਆਹੀ ਸਭ ਤੋਂ ਪੁਰਾਣੀਆਂ ਬਣਾਈਆਂ ਗਈਆਂ ਸਮੱਗਰੀਆਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ — ਕਾਲਖ ਅਤੇ ਗੂੰਦ, ਪੀਸੇ, ਸੁਕਾਏ ਅਤੇ ਮੁੜ ਤਰਲ ਕੀਤੇ, ਹਜ਼ਾਰਾਂ ਸਾਲ ਪਹਿਲਾਂ ਲਿਖਣ ਲਈ ਵਰਤੇ ਜਾਂਦੇ ਸਨ — ਅਤੇ ਇਹ ਪਹਿਲੀ ਸੋਟੀ ਤੋਂ ਹੀ ਨਿਸ਼ਾਨ ਲਾਉਣ ਦੇ ਸਾਧਨ ਵਜੋਂ ਜਨਮੀ ਸੀ।',
    ],
    [
        'ਦੋਵੇਂ ਇੱਕ ਰੰਗਦਾਰ ਪਦਾਰਥ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਇੱਥੇ ਪਹਿਲਾ ਕਾਂਟਾ ਆਉਂਦਾ ਹੈ।',
        'ਇੱਕ ਰੰਗਦਾਰ ਪਦਾਰਥ ਇੱਕ ਰੰਗ (ਡਾਈ) ਹੋ ਸਕਦਾ ਹੈ: ਇੱਕ ਪਦਾਰਥ ਜੋ ਆਪਣੇ ਤਰਲ ਵਿੱਚ ਇਸ ਤਰ੍ਹਾਂ ਘੁਲ ਜਾਂਦਾ ਹੈ ਜਿਵੇਂ ਚੀਨੀ ਚਾਹ ਵਿੱਚ ਘੁਲਦੀ ਹੈ, ਇਕੱਲੇ ਅਣੂਆਂ ਤੱਕ।',
        'ਜਾਂ ਇਹ ਇੱਕ ਪਿਗਮੈਂਟ ਹੋ ਸਕਦਾ ਹੈ: ਇੱਕ ਠੋਸ ਜੋ ਕਦੇ ਘੁਲਦਾ ਹੀ ਨਹੀਂ, ਕਣਾਂ ਵਿੱਚ ਪੀਸਿਆ ਅਤੇ ਲਟਕਾਵੇਂ ਵਿੱਚ ਰੱਖਿਆ, ਜਿਵੇਂ ਰੇਤ ਹਿਲਾਏ ਪਾਣੀ ਵਿੱਚ ਟਿਕੀ ਰਹਿੰਦੀ ਹੈ।',
        'ਸਿਆਹੀ ਉਸ ਕਾਂਟੇ ਦੇ ਦੋਵੇਂ ਪਾਸੇ ਰਹਿੰਦੀ ਹੈ।',
        'ਡਾਈ-ਆਧਾਰਿਤ ਸਿਆਹੀਆਂ ਮਜ਼ਬੂਤ ਹਨ — ਪਿਗਮੈਂਟ ਨਾਲੋਂ ਪ੍ਰਤੀ ਗ੍ਰਾਮ ਵੱਧ ਰੰਗ — ਪਰ ਇੱਕ ਘੁਲੀ ਹੋਈ ਡਾਈ ਆਪਣੇ ਘੋਲਕ ਨਾਲ ਸਫ਼ਰ ਕਰਦੀ ਹੈ, ਕਾਗਜ਼ ਵਿੱਚ ਭਿੱਜਦੀ ਹੈ, ਲਾਈਨ ਦੇ ਕਿਨਾਰਿਆਂ ਉੱਤੇ ਫੈਲਦੀ ਹੈ, ਅਤੇ ਰੌਸ਼ਨੀ ਵਿੱਚ ਤੇਜ਼ੀ ਨਾਲ ਫਿੱਕੀ ਪੈਂਦੀ ਹੈ।',
        'ਪਿਗਮੈਂਟ ਸਿਆਹੀਆਂ ਇਸ ਦੀ ਬਜਾਏ ਆਪਣੇ ਕਣ ਸਤਹ ਉੱਤੇ ਖੜ੍ਹੇ ਕਰਦੀਆਂ ਹਨ: ਵੱਧ ਰੰਗ-ਪੱਕੀਆਂ, ਇੱਕ ਤੰਗ ਰੇਂਜ ਅਤੇ ਵੱਧ ਬਿੱਲ ਦੀ ਕੀਮਤ ਉੱਤੇ।',
        'ਪੇਂਟ ਕਾਂਟੇ ਕੋਲ ਮੁਸ਼ਕਿਲ ਨਾਲ ਝਿਜਕਦਾ ਹੈ।',
        'ਇੱਕ ਪਰਤ ਜਿਸ ਨੂੰ ਆਪਣੇ ਹੇਠਾਂ ਵਾਲੀ ਚੀਜ਼ ਲੁਕਾਉਣੀ ਹੈ, ਉਸ ਨੂੰ ਕਣ ਚਾਹੀਦੇ ਹਨ — ਠੋਸ ਜੋ ਕੁਝ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਸੋਖਦੇ ਹਨ ਅਤੇ ਬਾਕੀ ਵਾਪਸ ਖਿਲਾਰਦੇ ਹਨ — ਇਸ ਲਈ ਪੇਂਟ ਪਿਗਮੈਂਟ ਦਾ ਘਰ ਹੈ, ਡਾਈਆਂ ਸਿਰਫ਼ ਸਟੇਨਾਂ ਅਤੇ ਗਲੇਜ਼ਾਂ ਵਿੱਚ ਦਿਖਾਈ ਦਿੰਦੀਆਂ ਹਨ, ਜਿੱਥੇ ਲੁਕਾਉਣਾ ਬਿਲਕੁਲ ਉਹ ਹੈ ਜੋ ਤੁਸੀਂ ਨਹੀਂ ਚਾਹੁੰਦੇ।',
    ],
    [
        'ਜੋ ਪੇਂਟ ਕੋਲ ਹੈ, ਅਤੇ ਸਿਆਹੀ ਕੋਲ ਜ਼ਿਆਦਾਤਰ ਨਹੀਂ, ਉਹ ਇੱਕ ਫਿਲਮ ਬਣਾਉਣ ਵਾਲਾ ਹੈ।',
        'ਪੇਂਟ ਦੀ ਵਿਧੀ ਪਿਗਮੈਂਟ ਅਤੇ ਇੱਕ ਵਾਹਨ ਹੈ ਜੋ ਇੱਕ ਬਾਈਂਡਰ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਬਣਿਆ ਹੈ — ਇੱਕ ਰਾਲ ਜਾਂ ਤੇਲ ਜੋ ਫਿਲਮ ਬਣਨ ਲਈ ਬਣਿਆ ਹੈ।',
        'ਇੱਕ ਪਤਲਾ ਕਰਨ ਵਾਲਾ ਇਸ ਨੂੰ ਵਹਿਣ ਲਈ ਨਾਲ ਆ ਸਕਦਾ ਹੈ, ਪਰ ਪਤਲਾ ਕਰਨ ਵਾਲਾ ਇੱਕ ਮਹਿਮਾਨ ਹੈ: ਇਹ ਉੱਡ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਸਿਰਫ਼ ਬਾਈਂਡਰ ਅਤੇ ਪਿਗਮੈਂਟ ਰਹਿ ਜਾਂਦੇ ਹਨ, ਇੱਕ ਨਿਰੰਤਰ ਚਮੜੀ ਵਿੱਚ ਰਲੇ ਹੋਏ।',
        'ਘਰ ਦਾ ਪੇਂਟ, ਵਾਰਨਿਸ਼, ਇੱਕ ਕਾਰ ਉੱਤੇ ਪਰਤ — ਵੱਖ-ਵੱਖ ਬਾਈਂਡਰ, ਇੱਕੋ ਚਾਲ।',
        'ਇੱਕ ਲੇਟੈਕਸ ਘਰੇਲੂ ਪੇਂਟ ਆਪਣੀ ਫਿਲਮ ਵੱਖਰੇ ਢੰਗ ਨਾਲ ਬਣਾਉਂਦਾ ਹੈ: ਇਸ ਦਾ ਬਾਈਂਡਰ ਪਾਣੀ ਵਿੱਚ ਖਿਲਰੇ ਪੋਲੀਮਰ ਕਣਾਂ ਵਜੋਂ ਆਉਂਦਾ ਹੈ, ਅਤੇ ਜਿਵੇਂ ਪਾਣੀ ਜਾਂਦਾ ਹੈ ਉਹ ਇਕੱਠੇ ਪੈਕ ਹੋ ਕੇ ਰਲ ਜਾਂਦੇ ਹਨ।',
        'ਸਿਆਹੀ ਦੇ ਵਾਹਨ ਕੋਲ ਇੱਕ ਵਾਹਕ ਦਾ ਨਿਮਰ ਕੰਮ ਹੈ।',
        'ਇਹ ਰੰਗਦਾਰ ਪਦਾਰਥ ਨੂੰ ਕਾਗਜ਼ ਤੱਕ ਲੈ ਜਾਂਦਾ ਹੈ, ਫਿਰ ਸੁੱਕਦਾ ਹੈ ਜਾਂ ਡੁੱਬਦਾ ਹੈ — ਇੰਨੀ ਪਤਲੀ ਪਰਤ ਕਿ ਕਾਗਜ਼ ਹੀ ਦਿਖਾਈ ਦੇਣ ਵਾਲਾ ਸਰੀਰ ਬਣਿਆ ਰਹਿੰਦਾ ਹੈ।',
        'ਛਪਾਈ ਦੀ ਸਿਆਹੀ ਵਿਚਕਾਰਲਾ ਮਾਮਲਾ ਹੈ: ਇੱਕ ਪੇਸਟ, ਗੁਟਨਬਰਗ ਤੋਂ ਤੇਲ ਵਾਲੀ, ਕਿਉਂਕਿ ਲਿਖਾਰੀਆਂ ਦੀਆਂ ਪਾਣੀ ਵਾਲੀਆਂ ਸਿਆਹੀਆਂ ਧਾਤ ਦੇ ਟਾਈਪ ਨਾਲ ਨਹੀਂ ਚਿਪਕਦੀਆਂ ਸਨ।',
    ],
    [
        'ਰੰਗਦਾਰ ਪਦਾਰਥ ਦੋ ਸਮੱਗਰੀਆਂ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਮਾਲਕਾਂ ਨੂੰ ਜਵਾਬ ਦਿੰਦਾ ਹੈ।',
        'ਇੱਕ ਸਿਆਹੀ ਦਾ ਰੰਗ ਇਸ ਦੇ ਸਬਸਟਰੇਟ ਨਾਲ ਇੱਕ ਸਾਂਝੇਦਾਰੀ ਹੈ।',
        'ਕਾਗਜ਼ ਦਾ ਚਿੱਟਾ ਹਰ ਛਪੇ ਰੰਗ ਦਾ ਹਿੱਸਾ ਹੈ — ਪਿਛਲੇ ਐਪੀਸੋਡ ਦੀ ਪ੍ਰਣਾਲੀ ਇਸ ਉੱਤੇ ਟਿਕੀ ਹੈ — ਅਤੇ ਕਾਗਜ਼ ਬਦਲੋ ਤਾਂ ਰੰਗ ਹਿੱਲਦਾ ਹੈ।',
        'ਇੰਕਜੈੱਟ ਕਾਗਜ਼ ਉਸ ਸਾਂਝੇਦਾਰੀ ਦਾ ਨਿਆਂ ਕਰਨ ਲਈ ਪਰਤੇ ਜਾਂਦੇ ਹਨ — ਪਰਤਾਂ ਜੋ ਡਾਈ ਨੂੰ ਫੜ ਕੇ ਸਤਹ ਉੱਤੇ ਰੱਖਦੀਆਂ ਹਨ।',
        'ਸਿਆਹੀ ਆਪਣੀ ਸਤਹ ਵਿੱਚ ਗਾਇਬ ਹੋ ਕੇ ਉੱਥੇ ਪ੍ਰਤੀਕਿਰਿਆ ਵੀ ਕਰ ਸਕਦੀ ਹੈ, ਇੱਕ ਪੱਕੇ ਨਿਸ਼ਾਨ ਲਈ ਸੈਲੂਲੋਜ਼ ਨਾਲ ਜੁੜ ਕੇ।',
        'ਇੱਕ ਪੇਂਟ ਦਾ ਰੰਗ ਇਸ ਦੀ ਫਿਲਮ ਨੂੰ ਜਵਾਬ ਦਿੰਦਾ ਹੈ।',
        'ਜੋ ਮਾਇਨੇ ਰੱਖਦਾ ਹੈ ਉਹ ਇੱਕ ਪਰਤ ਹੈ ਜੋ ਇੰਨੀ ਮੋਟੀ ਹੈ, ਅਤੇ ਇੰਨੀ ਭਰੀ ਹੈ, ਕਿ ਹੇਠਾਂ ਵਾਲੀ ਚੀਜ਼ ਨੂੰ ਲੁਕਾ ਸਕੇ — ਕਿਉਂਕਿ ਸਤਹ ਨੂੰ ਨਤੀਜੇ ਵਿੱਚ ਸੱਦਾ ਨਹੀਂ ਹੈ।',
        'ਇਸੇ ਲਈ ਪੇਂਟ ਕਵਰੇਜ ਨਾਲ ਵਿਕਦਾ ਹੈ ਅਤੇ ਸਿਆਹੀ ਨਹੀਂ; ਇਸੇ ਲਈ ਇੱਕ ਪੇਂਟਰ ਕੰਧ ਨੂੰ ਪ੍ਰਾਈਮ ਕਰਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਛਾਪਣ ਵਾਲਾ ਕਾਗਜ਼ ਇੱਕ ਸਮੱਗਰੀ ਵਾਂਗ ਚੁਣਦਾ ਹੈ।',
        'ਸਿਆਹੀ ਇੱਕ ਸਤਹ ਨੂੰ ਰੰਗਦੀ ਹੈ।',
        'ਪੇਂਟ ਇਸ ਨੂੰ ਬਦਲ ਦਿੰਦਾ ਹੈ।',
        'ਅਤੇ ਇਹੀ ਸਾਰਾ ਫਰਕ ਹੈ: ਬਾਕੀ ਸਭ ਕੁਝ — ਰਸਾਇਣ, ਲਾਗਤ, ਸ਼ਿਲਪ — ਉਹ ਦੋ ਵਾਕ ਹਨ ਜੋ ਆਪਣੇ ਆਪ ਨੂੰ ਖੋਲ੍ਹ ਰਹੇ ਹਨ।',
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
        with open(os.path.join(SUBS, f"ink-vs-paint.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "ink-vs-paint.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Two Ways to Put Color on a Surface',
              2: 'Dissolved or Suspended',
              3: 'The Film Is the Difference',
              4: 'Why the Same Color Misbehaves'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is the Difference Between Ink and Paint? ({NAMES[lang]})",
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
