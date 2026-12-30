"""Subtitles for the Why Does Paint Use Yellow Instead of Green? episode — Why Does Paint Use Yellow Instead of Green?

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

Outputs: subtitles/yellow-vs-green.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/yellow-vs-green.en.studio.srt (English, pre-shifted by the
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
        'Voici une question à laquelle la section peinture a discrètement supposé une réponse.',
        'Les primaires soustractives sont le cyan, le magenta et le jaune.',
        "Le cyan et le magenta ont au moins l'air de couleurs sérieuses.",
        'Mais le jaune ?',
        "Si vous remplissiez une boîte de peintre à partir de zéro, le vert semble être le troisième membre évident — c'est une couleur majeure du monde, il se tient entre le bleu et le jaune sur chaque roue, et les peintres y recourent constamment.",
        "Alors pourquoi le système choisit-il le jaune, et traite-t-il le vert comme quelque chose que l'on fabrique en chemin ?",
        'La réponse ne porte pas sur quelles couleurs sont importantes.',
        'Elle porte sur le contrôle.',
        'Pensez à la lumière blanche comme trois canaux liés ensemble : un canal rouge, un canal vert, un canal bleu.',
        "Une primaire gagne sa place en étant un bouton pour exactement l'un d'eux — un filtre qui baisse un canal tout en laissant les deux autres tranquilles.",
        'Jugez chaque candidat à cette norme, et le choix cesse de sembler arbitraire.',
    ],
    [
        'Faites passer les trois primaires au test.',
        'Le cyan est le complémentaire du rouge : posez du cyan et il absorbe la lumière rouge, en proportion de la quantité posée, pendant que le vert et le bleu le traversent intacts.',
        "Le magenta est le complémentaire du vert — c'est le bouton du canal vert, et seulement du canal vert.",
        'Le jaune est le complémentaire du bleu : il absorbe le bleu, laissant passer le rouge et le vert ensemble.',
        'Trois boutons, trois canaux, aucun chevauchement.',
        'Cette indépendance est tout le prix.',
        "Parce que chaque primaire s'occupe de son propre canal, les trois quantités peuvent être choisies, et leurs combinaisons atteignent une large gamme de couleurs — chaque chevauchement deux à deux donne une secondaire propre.",
        "Un ensemble de primaires n'est pas une liste de couleurs favorites.",
        "C'est un panneau de contrôle — le plus petit panneau qui commande tout le tableau.",
        "Rien de tout cela ne signifie que la nature a gravé le panneau dans la pierre : les primaires sont choisies — pour la gamme qu'elles achètent, et pour le coût, la stabilité et la disponibilité.",
        'Le cyan, le magenta et le jaune sont simplement ce que le choix a acheté, une fois la physique comprise.',
    ],
    [
        'Mettez du vert sur le panneau et regardez-le échouer au test.',
        "Un pigment vert a l'air vert pour une raison : il absorbe la lumière rouge, et le bleu.",
        "Ce qu'il réfléchit, c'est le canal du milieu, seul.",
        'Voilà deux boutons soudés ensemble.',
        'Chaque fois que vous ajoutez du vert, vous baissez le rouge et le bleu dans une proportion fixe que vous ne pouvez pas ajuster — deux absorptions dans un même matériau.',
        'Vous voulez retirer un peu de rouge et pas de bleu ?',
        'Le vert ne peut pas le faire.',
        "La soudure vous suit partout : toute cible qui demande un flanc bas et l'autre haut — un rouge chaud et propre, disons — est une cible qu'un vert vous fait combattre pour atteindre, entraînant le mauvais canal avec le bon.",
        'Et remarquez ce que le vert est réellement : ce qui survit quand le cyan et le jaune se chevauchent — le cyan prend le rouge, le jaune prend le bleu, et la bande que les deux épargnent est verte.',
        "L'épisode d'ouverture a montré ce mélange en train de faire du vert sur la palette.",
        "Le vert n'est pas un contrôle que le système a oublié d'inclure.",
        'Le vert est une des choses pour lesquelles les contrôles existent.',
    ],
    [
        "Rien de tout cela n'empêche le magasin de vous vendre un tube de vert, et vous devriez l'acheter — comme une commodité, pas comme un fondement.",
        'Un tube de vert est un prémélange : soit un seul pigment vert, soit du cyan et du jaune déjà combinés par le fabricant, acheté pour vous épargner le mélange.',
        "Les couleurs de commodité sont une bonne chose ; elles ne sont simplement pas des primaires, parce qu'une primaire se définit par le travail, pas par le tube.",
        "Le commerce de la peinture lui-même est discrètement d'accord.",
        "Les fournisseurs d'art stockent maintenant le vrai panneau de contrôle : les bleus de phtalocyanine arrivés dans les années trente remplissent le rôle du cyan, le magenta de quinacridone, offert pour la première fois dans les années cinquante, remplit celui du magenta, et avec le jaune ils mélangent des verts et des violets plus saturés que le rouge et le bleu traditionnels n'ont jamais réussi.",
        "Relisez cela : la façon d'obtenir de meilleurs verts s'est avérée être de meilleures primaires — et aucune d'elles n'est verte.",
        "Le jaune n'est pas le compromis du système.",
        "Le jaune est l'unique bouton propre du canal bleu, et un système qui l'échangerait contre du vert échangerait un contrôle contre un de ses propres résultats.",
    ],
]

ES = [
    [
        'Aquí hay una pregunta a la que la sección de pintura ha estado asumiendo discretamente una respuesta.',
        'Las primarias sustractivas son el cian, el magenta y el amarillo.',
        'El cian y el magenta al menos parecen colores serios.',
        '¿Pero el amarillo?',
        'Si estuvieras llenando una caja de pintor desde cero, el verde se siente como el tercer miembro obvio: es un color mayor del mundo, se sienta entre el azul y el amarillo en cada rueda, y los pintores recurren a él constantemente.',
        'Entonces, ¿por qué el sistema elige el amarillo, y trata el verde como algo que se fabrica en el camino?',
        'La respuesta no trata de qué colores son importantes.',
        'Trata del control.',
        'Piensa en la luz blanca como tres canales atados juntos: un canal rojo, un canal verde, un canal azul.',
        'Una primaria gana su lugar siendo una perilla para exactamente uno de ellos —un filtro que baja un canal dejando a los otros dos en paz.',
        'Juzga a cada candidato con ese estándar, y la elección deja de parecer arbitraria.',
    ],
    [
        'Pasa las tres primarias por la prueba.',
        'El cian es el complemento del rojo: aplica cian y absorbe la luz roja, en proporción a cuánto aplicas, mientras el verde y el azul lo atraviesan intactos.',
        'El magenta es el complemento del verde —es la perilla del canal verde, y solo del canal verde.',
        'El amarillo es el complemento del azul: absorbe el azul, dejando pasar el rojo y el verde juntos.',
        'Tres perillas, tres canales, ningún solapamiento.',
        'Esa independencia es todo el premio.',
        'Porque cada primaria se ocupa de su propio canal, las tres cantidades pueden elegirse, y sus combinaciones alcanzan una amplia gama de colores —cada solapamiento por pares da una secundaria limpia.',
        'Un conjunto de primarias no es una lista de colores favoritos.',
        'Es un panel de control —el panel más pequeño que maneja todo el tablero.',
        'Nada de esto significa que la naturaleza talló el panel en piedra: las primarias se eligen —por la gama que compran, y por el costo, la estabilidad y la disponibilidad.',
        'El cian, el magenta y el amarillo son simplemente lo que la elección compró, una vez entendida la física.',
    ],
    [
        'Pon verde en el panel y míralo fracasar en la prueba.',
        'Un pigmento verde se ve verde por una razón: absorbe la luz roja, y el azul.',
        'Lo que refleja es el canal del medio, solo.',
        'Eso son dos perillas soldadas juntas.',
        'Cada vez que añades verde, bajas el rojo y el azul en una proporción fija que no puedes ajustar —dos absorciones en un mismo material.',
        '¿Quieres quitar un poco de rojo y nada de azul?',
        'El verde no puede hacerlo.',
        'La soldadura te sigue a todas partes: cualquier objetivo que necesite un flanco bajo y el otro alto —un rojo cálido y limpio, digamos— es un objetivo que un verde te hace pelear para alcanzar, arrastrando el canal equivocado junto con el correcto.',
        'Y fíjate en lo que el verde es realmente: lo que sobrevive cuando el cian y el amarillo se solapan —el cian toma el rojo, el amarillo toma el azul, y la banda que ambos perdonan es verde.',
        'El episodio inicial mostró esa mezcla haciendo verde en la paleta.',
        'El verde no es un control que el sistema olvidó incluir.',
        'El verde es una de las cosas para las que existen los controles.',
    ],
    [
        'Nada de esto impide que la tienda te venda un tubo de verde, y deberías comprarlo —como una conveniencia, no como un fundamento.',
        'Un tubo de verde es una premezcla: o un solo pigmento verde, o cian y amarillo ya combinados por el fabricante, comprado para ahorrarte la mezcla.',
        'Los colores de conveniencia son algo bueno; simplemente no son primarias, porque una primaria se define por el trabajo, no por el tubo.',
        'El propio comercio de la pintura está discretamente de acuerdo.',
        'Los proveedores de arte ahora almacenan el verdadero panel de control: los azules de ftalocianina que llegaron en los años treinta llenan el papel del cian, el magenta de quinacridona, ofrecido por primera vez en los años cincuenta, llena el del magenta, y junto con el amarillo mezclan verdes y violetas más saturados de lo que el rojo y el azul tradicionales jamás lograron.',
        'Lee eso de nuevo: la manera de obtener mejores verdes resultó ser mejores primarias —y ninguna de ellas es verde.',
        'El amarillo no es el compromiso del sistema.',
        'El amarillo es la única perilla limpia del canal azul, y un sistema que lo cambiara por verde estaría cambiando un control por uno de sus propios resultados.',
    ],
]

IT = [
    [
        'Ecco una domanda alla quale la sezione sulla pittura ha discretamente presupposto una risposta.',
        'I primari sottrattivi sono il ciano, il magenta e il giallo.',
        'Il ciano e il magenta sembrano almeno colori seri.',
        'Ma il giallo?',
        'Se doveste riempire una cassetta da pittore da zero, il verde sembra il terzo membro ovvio — è un colore maggiore del mondo, sta tra il blu e il giallo su ogni ruota, e i pittori lo raggiungono costantemente.',
        'Allora perché il sistema sceglie il giallo, e tratta il verde come qualcosa che si fabbrica strada facendo?',
        'La risposta non riguarda quali colori sono importanti.',
        'Riguarda il controllo.',
        'Pensate alla luce bianca come a tre canali legati insieme: un canale rosso, un canale verde, un canale blu.',
        'Un primario si guadagna il suo posto essendo una manopola per esattamente uno di essi — un filtro che abbassa un canale lasciando in pace gli altri due.',
        'Giudicate ogni candidato con quel criterio, e la scelta smette di sembrare arbitraria.',
    ],
    [
        'Fate passare i tre primari al test.',
        'Il ciano è il complementare del rosso: stendi il ciano e assorbe la luce rossa, in proporzione a quanto ne stendi, mentre il verde e il blu lo attraversano intatti.',
        'Il magenta è il complementare del verde — è la manopola del canale verde, e solo del canale verde.',
        'Il giallo è il complementare del blu: assorbe il blu, lasciando passare il rosso e il verde insieme.',
        'Tre manopole, tre canali, nessuna sovrapposizione.',
        "Quell'indipendenza è l'intero premio.",
        'Perché ogni primario bada al proprio canale, le tre quantità possono essere scelte, e le loro combinazioni raggiungono una vasta gamma di colori — ogni sovrapposizione a coppie dà un secondario pulito.',
        'Un insieme di primari non è una lista di colori preferiti.',
        "È un pannello di controllo — il pannello più piccolo che comanda l'intera tavola.",
        'Niente di tutto ciò significa che la natura abbia scolpito il pannello nella pietra: i primari sono scelti — per la gamma che comprano, e per costo, stabilità e disponibilità.',
        'Il ciano, il magenta e il giallo sono semplicemente ciò che la scelta ha comprato, una volta capita la fisica.',
    ],
    [
        'Metti il verde sul pannello e guardalo fallire il test.',
        'Un pigmento verde sembra verde per una ragione: assorbe la luce rossa, e il blu.',
        'Ciò che riflette è il canale di mezzo, da solo.',
        'Sono due manopole saldate insieme.',
        'Ogni volta che aggiungi verde, abbassi il rosso e il blu in una proporzione fissa che non puoi regolare — due assorbimenti in un unico materiale.',
        "Volete togliere un po' di rosso e niente blu?",
        'Il verde non può farlo.',
        "La saldatura ti segue ovunque: qualsiasi bersaglio che richieda un fianco basso e l'altro alto — un rosso caldo e pulito, diciamo — è un bersaglio che un verde ti fa combattere per raggiungere, trascinando il canale sbagliato con quello giusto.",
        "E nota che cos'è realmente il verde: ciò che sopravvive quando ciano e giallo si sovrappongono — il ciano prende il rosso, il giallo prende il blu, e la banda che entrambi risparmiano è verde.",
        "L'episodio di apertura ha mostrato quella miscela fare il verde sulla tavolozza.",
        'Il verde non è un controllo che il sistema ha dimenticato di includere.',
        'Il verde è una delle cose per cui i controlli esistono.',
    ],
    [
        'Niente di tutto ciò impedisce al negozio di vendervi un tubetto di verde, e dovreste comprarlo — come una comodità, non come un fondamento.',
        'Un tubetto di verde è una premiscela: o un singolo pigmento verde, o ciano e giallo già combinati dal produttore, comprato per risparmiarvi la miscelazione.',
        'I colori di comodità sono una buona cosa; semplicemente non sono primari, perché un primario si definisce dal lavoro, non dal tubetto.',
        "Il commercio della pittura stesso è discretamente d'accordo.",
        "I fornitori d'arte ora tengono il vero pannello di controllo: i blu di ftalocianina arrivati negli anni trenta riempiono il ruolo del ciano, il magenta di chinacridone, offerto per la prima volta negli anni cinquanta, riempie quello del magenta, e insieme al giallo mescolano verdi e violetti più saturi di quanto il rosso e il blu tradizionali abbiano mai gestito.",
        'Rileggete: il modo per ottenere verdi migliori si è rivelato essere primari migliori — e nessuno di essi è verde.',
        'Il giallo non è il compromesso del sistema.',
        "Il giallo è l'unica manopola pulita del canale blu, e un sistema che lo scambiasse con il verde scambierebbe un controllo con uno dei suoi stessi risultati.",
    ],
]

PT_BR = [
    [
        'Aqui está uma pergunta para a qual a seção de pintura vem discretamente presumindo uma resposta.',
        'Os primários subtrativos são o ciano, o magenta e o amarelo.',
        'O ciano e o magenta pelo menos parecem cores sérias.',
        'Mas o amarelo?',
        'Se você estivesse montando uma caixa de pintor do zero, o verde parece o terceiro membro óbvio — é uma cor maior do mundo, fica entre o azul e o amarelo em toda roda, e os pintores recorrem a ele constantemente.',
        'Então por que o sistema escolhe o amarelo, e trata o verde como algo que se faz pelo caminho?',
        'A resposta não é sobre quais cores são importantes.',
        'É sobre controle.',
        'Pense na luz branca como três canais amarrados juntos: um canal vermelho, um canal verde, um canal azul.',
        'Um primário ganha o seu lugar sendo um botão para exatamente um deles — um filtro que abaixa um canal deixando os outros dois em paz.',
        'Julgue cada candidato por esse padrão, e a escolha para de parecer arbitrária.',
    ],
    [
        'Passe os três primários pelo teste.',
        'O ciano é o complementar do vermelho: aplique ciano e ele absorve a luz vermelha, em proporção à quantidade aplicada, enquanto o verde e o azul o atravessam intactos.',
        'O magenta é o complementar do verde — é o botão do canal verde, e só do canal verde.',
        'O amarelo é o complementar do azul: ele absorve o azul, deixando o vermelho e o verde passarem juntos.',
        'Três botões, três canais, nenhuma sobreposição.',
        'Essa independência é todo o prêmio.',
        'Porque cada primária cuida do seu próprio canal, as três quantidades podem ser escolhidas, e as suas combinações alcançam uma ampla gama de cores — cada sobreposição em pares rende uma secundária limpa.',
        'Um conjunto de primários não é uma lista de cores favoritas.',
        'É um painel de controle — o menor painel que comanda todo o quadro.',
        'Nada disso significa que a natureza gravou o painel em pedra: as primárias são escolhidas — pela gama que compram, e pelo custo, estabilidade e disponibilidade.',
        'Ciano, magenta e amarelo são simplesmente o que a escolha comprou, uma vez entendida a física.',
    ],
    [
        'Coloque verde no painel e veja-o falhar no teste.',
        'Um pigmento verde parece verde por um motivo: ele absorve a luz vermelha, e o azul.',
        'O que ele reflete é o canal do meio, sozinho.',
        'Isso são dois botões soldados juntos.',
        'Toda vez que você adiciona verde, você abaixa o vermelho e o azul numa proporção fixa que não pode ajustar — duas absorções num mesmo material.',
        'Quer remover um pouco de vermelho e nada de azul?',
        'O verde não consegue fazer isso.',
        'A solda segue você por toda parte: qualquer alvo que precise de um flanco baixo e o outro alto — um vermelho quente e limpo, digamos — é um alvo que um verde faz você lutar para alcançar, arrastando o canal errado junto com o certo.',
        'E repare no que o verde realmente é: o que sobrevive quando ciano e amarelo se sobrepõem — o ciano toma o vermelho, o amarelo toma o azul, e a faixa que ambos poupam é verde.',
        'O episódio de abertura mostrou essa mistura fazendo verde na paleta.',
        'O verde não é um controle que o sistema esqueceu de incluir.',
        'O verde é uma das coisas para as quais os controles existem.',
    ],
    [
        'Nada disso impede a loja de lhe vender um tubo de verde, e você deveria comprá-lo — como uma conveniência, não como um fundamento.',
        'Um tubo de verde é uma pré-mistura: ou um único pigmento verde, ou ciano e amarelo já combinados pelo fabricante, comprado para poupar-lhe a mistura.',
        'Cores de conveniência são uma coisa boa; elas simplesmente não são primários, porque um primário se define pelo trabalho, não pelo tubo.',
        'O próprio comércio de tintas concorda discretamente.',
        'Fornecedores de arte agora estocam o verdadeiro painel de controle: os azuis de ftalocianina que chegaram nos anos trinta preenchem o papel do ciano, o magenta de quinacridona, oferecido pela primeira vez nos anos cinquenta, preenche o do magenta, e junto com o amarelo eles misturam verdes e violetas mais saturados do que o vermelho e o azul tradicionais jamais conseguiram.',
        'Leia isso de novo: o jeito de obter verdes melhores acabou sendo primários melhores — e nenhum deles é verde.',
        'O amarelo não é o compromisso do sistema.',
        'O amarelo é o único botão limpo do canal azul, e um sistema que o trocasse por verde estaria trocando um controle por um dos seus próprios resultados.',
    ],
]

PT_PT = [
    [
        'Aqui está uma pergunta para a qual a secção de pintura tem discretamente presumido uma resposta.',
        'Os primários subtrativos são o ciano, o magenta e o amarelo.',
        'O ciano e o magenta pelo menos parecem cores sérias.',
        'Mas o amarelo?',
        'Se estivesse a montar uma caixa de pintor do zero, o verde parece o terceiro membro óbvio — é uma cor maior do mundo, fica entre o azul e o amarelo em cada roda, e os pintores recorrem a ele constantemente.',
        'Então porque é que o sistema escolhe o amarelo, e trata o verde como algo que se faz pelo caminho?',
        'A resposta não é sobre quais cores são importantes.',
        'É sobre controlo.',
        'Pense na luz branca como três canais atados juntos: um canal vermelho, um canal verde, um canal azul.',
        'Um primário ganha o seu lugar sendo um botão para exatamente um deles — um filtro que baixa um canal deixando os outros dois em paz.',
        'Julgue cada candidato por esse padrão, e a escolha deixa de parecer arbitrária.',
    ],
    [
        'Passe os três primários pelo teste.',
        'O ciano é o complementar do vermelho: aplique ciano e ele absorve a luz vermelha, em proporção à quantidade aplicada, enquanto o verde e o azul o atravessam intactos.',
        'O magenta é o complementar do verde — é o botão do canal verde, e só do canal verde.',
        'O amarelo é o complementar do azul: absorve o azul, deixando o vermelho e o verde passarem juntos.',
        'Três botões, três canais, nenhuma sobreposição.',
        'Essa independência é todo o prémio.',
        'Porque cada primária cuida do seu próprio canal, as três quantidades podem ser escolhidas, e as suas combinações alcançam uma ampla gama de cores — cada sobreposição em pares produz uma secundária limpa.',
        'Um conjunto de primários não é uma lista de cores favoritas.',
        'É um painel de controlo — o menor painel que comanda todo o quadro.',
        'Nada disto significa que a natureza gravou o painel em pedra: as primárias são escolhidas — pela gama que compram, e pelo custo, estabilidade e disponibilidade.',
        'Ciano, magenta e amarelo são simplesmente o que a escolha comprou, uma vez compreendida a física.',
    ],
    [
        'Ponha verde no painel e veja-o falhar o teste.',
        'Um pigmento verde parece verde por um motivo: absorve a luz vermelha, e o azul.',
        'O que reflete é o canal do meio, sozinho.',
        'Isso são dois botões soldados juntos.',
        'Sempre que adiciona verde, baixa o vermelho e o azul numa proporção fixa que não pode ajustar — duas absorções num mesmo material.',
        'Quer remover um pouco de vermelho e nada de azul?',
        'O verde não consegue fazê-lo.',
        'A soldadura segue-o para todo o lado: qualquer alvo que precise de um flanco baixo e o outro alto — um vermelho quente e limpo, digamos — é um alvo que um verde o faz lutar para alcançar, arrastando o canal errado com o certo.',
        'E repare no que o verde realmente é: o que sobrevive quando ciano e amarelo se sobrepõem — o ciano toma o vermelho, o amarelo toma o azul, e a faixa que ambos poupam é verde.',
        'O episódio de abertura mostrou essa mistura a fazer verde na paleta.',
        'O verde não é um controlo que o sistema se esqueceu de incluir.',
        'O verde é uma das coisas para as quais os controlos existem.',
    ],
    [
        'Nada disto impede a loja de lhe vender um tubo de verde, e deve comprá-lo — como uma conveniência, não como um fundamento.',
        'Um tubo de verde é uma pré-mistura: ou um único pigmento verde, ou ciano e amarelo já combinados pelo fabricante, comprado para lhe poupar a mistura.',
        'As cores de conveniência são uma coisa boa; simplesmente não são primários, porque um primário se define pelo trabalho, não pelo tubo.',
        'O próprio comércio de tintas concorda discretamente.',
        'Os fornecedores de arte agora têm em stock o verdadeiro painel de controlo: os azuis de ftalocianina que chegaram nos anos trinta preenchem o papel do ciano, o magenta de quinacridona, oferecido pela primeira vez nos anos cinquenta, preenche o do magenta, e junto com o amarelo misturam verdes e violetas mais saturados do que o vermelho e o azul tradicionais alguma vez conseguiram.',
        'Leia isso outra vez: a maneira de obter verdes melhores acabou por ser primários melhores — e nenhum deles é verde.',
        'O amarelo não é o compromisso do sistema.',
        'O amarelo é o único botão limpo do canal azul, e um sistema que o trocasse por verde estaria a trocar um controlo por um dos seus próprios resultados.',
    ],
]

ZH = [
    [
        '这里有一个问题，绘画这一节一直在悄悄地预设它的答案。',
        '减色三原色是青、品红和黄。',
        '青和品红至少看起来像正经的颜色。',
        '可黄色呢？',
        '如果你从零开始给画家装一盒颜料，绿色感觉上是理所当然的第三个成员——它是这个世界的主要颜色之一，在每一张色轮上它都坐在蓝色和黄色之间，画家们也总是不停地伸手去拿它。',
        '那么为什么这个系统选择黄色，而把绿色当作途中顺手做出来的东西？',
        '答案与哪些颜色重要无关。',
        '它关乎控制。',
        '把白光想象成捆在一起的三个通道：一个红色通道、一个绿色通道、一个蓝色通道。',
        '一种原色要赢得它的位置，靠的是成为恰好其中一个通道的旋钮——一个只调低一个通道、而让另外两个安然无恙的滤光片。',
        '用这个标准评判每一个候选者，这个选择就不再显得随意了。',
    ],
    [
        '让三种原色逐一过一遍这个测试。',
        '青是红色的互补色：铺上青，它就吸收红光，吸收的比例与你铺的量成正比，而绿光和蓝光原封不动地穿过它。',
        '品红是绿色的互补色——它是绿色通道的旋钮，而且只是绿色通道的旋钮。',
        '黄是蓝色的互补色：它吸收蓝光，让红光和绿光一起通过。',
        '三个旋钮，三个通道，互不重叠。',
        '这种独立性就是全部的奖赏。',
        '因为每种原色只管自己的通道，三个量可以分别选取，它们的组合能抵达一片广阔的颜色范围——每一次两两重叠都产出一种干净的二次色。',
        '一组原色不是一张最爱颜色的清单。',
        '它是一块控制面板——能操控整块板面的最小面板。',
        '这一切都不意味着大自然把面板刻在了石头上：原色是被选出来的——为了它们买到的色域，也为了成本、稳定性和可获得性。',
        '青、品红和黄，不过是物理被理解之后，那次选择所买到的东西。',
    ],
    [
        '把绿色放上面板，看着它通不过测试。',
        '绿色颜料看起来是绿色，是有原因的：它吸收红光，也吸收蓝光。',
        '它反射的，是中间那个通道，独自一个。',
        '那是两个焊在一起的旋钮。',
        '每当你加入绿色，你都是在一个无法调整的固定比例下同时调低红和蓝——两种吸收住在同一种材料里。',
        '想去掉一点红、一点蓝都不去？',
        '绿色做不到。',
        '这道焊缝会跟着你到任何地方：任何需要一侧低、另一侧高的目标——比如一种温暖干净的红——都是绿色会跟你作对、让你费力才抵达的目标，把错误的通道连同正确的那个一起拖下来。',
        '再注意绿色到底是什么：它是青和黄重叠时存活下来的东西——青拿走红，黄拿走蓝，两者都放过的波段就是绿。',
        '开篇那集展示过这种混合在调色板上做出绿色。',
        '绿色不是系统忘了装上的一个控制。',
        '绿色是这些控制存在的目的之一。',
    ],
    [
        '这一切都不妨碍商店卖给你一管绿色，你也应该买——把它当便利品，而不是地基。',
        '一管绿色是预先混合好的：要么是单一的绿色颜料，要么是制造商已经把青和黄合在一起，买它是为了省去你自己混合。',
        '便利色是好东西；它们只是不是原色，因为原色由工作定义，不由管子定义。',
        '涂料行业自己也悄悄同意这一点。',
        '美术用品商现在备着真正的控制面板：二十世纪三十年代到来的酞菁蓝填补了青的位置，五十年代首次推出的喹吖啶酮品红填补了品红的位置，它们与黄一起，能调出比传统红和蓝所能做到的更饱和的绿和紫。',
        '再读一遍这句话：得到更好的绿色的办法，最终是更好的原色——而它们没有一个是绿的。',
        '黄不是这个系统的妥协。',
        '黄是蓝色通道唯一干净的旋钮，一个把黄换成绿的系统，是在拿一个控制去换它自己的一个结果。',
    ],
]

PA = [
    [
        'ਇੱਥੇ ਇੱਕ ਸਵਾਲ ਹੈ ਜਿਸ ਦਾ ਜਵਾਬ ਪੇਂਟ ਹਿੱਸਾ ਚੁੱਪ-ਚਾਪ ਮੰਨਦਾ ਆਇਆ ਹੈ।',
        'ਘਟਾਊ ਪ੍ਰਾਇਮਰੀ ਸਿਆਨ, ਮੈਜੈਂਟਾ ਅਤੇ ਪੀਲਾ ਹਨ।',
        'ਸਿਆਨ ਅਤੇ ਮੈਜੈਂਟਾ ਘੱਟੋ-ਘੱਟ ਗੰਭੀਰ ਰੰਗ ਲੱਗਦੇ ਹਨ।',
        'ਪਰ ਪੀਲਾ?',
        'ਜੇ ਤੁਸੀਂ ਇੱਕ ਪੇਂਟਰ ਦਾ ਡੱਬਾ ਸ਼ੁਰੂ ਤੋਂ ਭਰ ਰਹੇ ਹੋ, ਤਾਂ ਹਰਾ ਸਪੱਸ਼ਟ ਤੀਜਾ ਮੈਂਬਰ ਲੱਗਦਾ ਹੈ — ਇਹ ਦੁਨੀਆ ਦਾ ਇੱਕ ਵੱਡਾ ਰੰਗ ਹੈ, ਇਹ ਹਰ ਚੱਕਰ ਉੱਤੇ ਨੀਲੇ ਅਤੇ ਪੀਲੇ ਦੇ ਵਿਚਕਾਰ ਬੈਠਦਾ ਹੈ, ਅਤੇ ਪੇਂਟਰ ਲਗਾਤਾਰ ਇਸ ਵੱਲ ਹੱਥ ਵਧਾਉਂਦੇ ਹਨ।',
        'ਤਾਂ ਪ੍ਰਣਾਲੀ ਪੀਲੇ ਨੂੰ ਕਿਉਂ ਚੁਣਦੀ ਹੈ, ਅਤੇ ਹਰੇ ਨੂੰ ਰਾਹ ਵਿੱਚ ਬਣਾਈ ਜਾਣ ਵਾਲੀ ਚੀਜ਼ ਵਜੋਂ ਕਿਉਂ ਵੇਖਦੀ ਹੈ?',
        'ਜਵਾਬ ਇਸ ਬਾਰੇ ਨਹੀਂ ਹੈ ਕਿ ਕਿਹੜੇ ਰੰਗ ਮਹੱਤਵਪੂਰਨ ਹਨ।',
        'ਇਹ ਨਿਯੰਤਰਣ ਬਾਰੇ ਹੈ।',
        'ਚਿੱਟੀ ਰੌਸ਼ਨੀ ਨੂੰ ਤਿੰਨ ਚੈਨਲਾਂ ਦੇ ਬੰਨ੍ਹੇ ਗੱਠ ਵਜੋਂ ਸੋਚੋ: ਇੱਕ ਲਾਲ ਚੈਨਲ, ਇੱਕ ਹਰਾ ਚੈਨਲ, ਇੱਕ ਨੀਲਾ ਚੈਨਲ।',
        'ਇੱਕ ਪ੍ਰਾਇਮਰੀ ਆਪਣੀ ਥਾਂ ਉਹਨਾਂ ਵਿੱਚੋਂ ਬਿਲਕੁਲ ਇੱਕ ਲਈ ਇੱਕ ਨੌਬ ਬਣ ਕੇ ਕਮਾਉਂਦੀ ਹੈ — ਇੱਕ ਫਿਲਟਰ ਜੋ ਇੱਕ ਚੈਨਲ ਨੂੰ ਹੇਠਾਂ ਕਰਦਾ ਹੈ ਜਦੋਂ ਕਿ ਬਾਕੀ ਦੋਹਾਂ ਨੂੰ ਇਕੱਲੇ ਛੱਡਦਾ ਹੈ।',
        'ਹਰ ਉਮੀਦਵਾਰ ਨੂੰ ਉਸ ਮਿਆਰ ਨਾਲ ਪਰਖੋ, ਅਤੇ ਚੋਣ ਮਨਮਾਨੀ ਲੱਗਣੀ ਬੰਦ ਹੋ ਜਾਂਦੀ ਹੈ।',
    ],
    [
        'ਤਿੰਨਾਂ ਪ੍ਰਾਇਮਰੀਆਂ ਨੂੰ ਪਰੀਖਿਆ ਵਿੱਚੋਂ ਲੰਘਾਓ।',
        'ਸਿਆਨ ਲਾਲ ਦਾ ਪੂਰਕ ਹੈ: ਸਿਆਨ ਲਾਓ ਅਤੇ ਇਹ ਲਾਲ ਰੌਸ਼ਨੀ ਸੋਖਦਾ ਹੈ, ਉਸ ਮਾਤਰਾ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਜਿੰਨੀ ਤੁਸੀਂ ਲਾਉਂਦੇ ਹੋ, ਜਦੋਂ ਕਿ ਹਰਾ ਅਤੇ ਨੀਲਾ ਇਸ ਵਿੱਚੋਂ ਅਛੂਤੇ ਲੰਘ ਜਾਂਦੇ ਹਨ।',
        'ਮੈਜੈਂਟਾ ਹਰੇ ਦਾ ਪੂਰਕ ਹੈ — ਇਹ ਹਰੇ ਚੈਨਲ ਦਾ ਨੋਬ ਹੈ, ਅਤੇ ਸਿਰਫ਼ ਹਰੇ ਚੈਨਲ ਦਾ।',
        'ਪੀਲਾ ਨੀਲੇ ਦਾ ਪੂਰਕ ਹੈ: ਇਹ ਨੀਲਾ ਸੋਖਦਾ ਹੈ, ਲਾਲ ਅਤੇ ਹਰੇ ਨੂੰ ਇਕੱਠੇ ਲੰਘਣ ਦਿੰਦਾ ਹੈ।',
        'ਤਿੰਨ ਨੌਬਾਂ, ਤਿੰਨ ਚੈਨਲ, ਕੋਈ ਓਵਰਲੈਪ ਨਹੀਂ।',
        'ਉਹ ਸੁਤੰਤਰਤਾ ਹੀ ਸਾਰਾ ਇਨਾਮ ਹੈ।',
        'ਕਿਉਂਕਿ ਹਰ ਪ੍ਰਾਇਮਰੀ ਆਪਣੇ ਚੈਨਲ ਦਾ ਧਿਆਨ ਰੱਖਦੀ ਹੈ, ਤਿੰਨਾਂ ਮਾਤਰਾਵਾਂ ਨੂੰ ਚੁਣਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਉਹਨਾਂ ਦੇ ਸੰਜੋਗ ਰੰਗਾਂ ਦੀ ਇੱਕ ਵਿਸ਼ਾਲ ਸ਼੍ਰੇਣੀ ਤੱਕ ਪਹੁੰਚਦੇ ਹਨ — ਹਰ ਜੋੜਾ ਓਵਰਲੈਪ ਇੱਕ ਸਾਫ਼ ਸੈਕੰਡਰੀ ਦਿੰਦਾ ਹੈ।',
        'ਪ੍ਰਾਇਮਰੀਆਂ ਦਾ ਇੱਕ ਸਮੂਹ ਮਨਪਸੰਦ ਰੰਗਾਂ ਦੀ ਸੂਚੀ ਨਹੀਂ ਹੈ।',
        'ਇਹ ਇੱਕ ਕੰਟਰੋਲ ਪੈਨਲ ਹੈ — ਸਭ ਤੋਂ ਛੋਟਾ ਪੈਨਲ ਜੋ ਸਾਰਾ ਬੋਰਡ ਚਲਾਉਂਦਾ ਹੈ।',
        'ਇਸ ਸਭ ਦਾ ਮਤਲਬ ਇਹ ਨਹੀਂ ਕਿ ਕੁਦਰਤ ਨੇ ਪੈਨਲ ਨੂੰ ਪੱਥਰ ਵਿੱਚ ਉੱਕਰਿਆ ਹੈ: ਪ੍ਰਾਇਮਰੀਆਂ ਚੁਣੀਆਂ ਜਾਂਦੀਆਂ ਹਨ — ਉਸ ਗੈਮਟ ਲਈ ਜੋ ਉਹ ਖਰੀਦਦੀਆਂ ਹਨ, ਅਤੇ ਲਾਗਤ, ਸਥਿਰਤਾ ਅਤੇ ਉਪਲਬਧਤਾ ਲਈ।',
        'ਸਿਆਨ, ਮੈਜੈਂਟਾ ਅਤੇ ਪੀਲਾ ਬੱਸ ਉਹ ਹਨ ਜੋ ਚੋਣ ਨੇ ਖਰੀਦਿਆ, ਇੱਕ ਵਾਰ ਭੌਤਿਕ ਵਿਗਿਆਨ ਸਮਝ ਆਉਣ ਤੋਂ ਬਾਅਦ।',
    ],
    [
        'ਹਰੇ ਨੂੰ ਪੈਨਲ ਉੱਤੇ ਰੱਖੋ ਅਤੇ ਇਸ ਨੂੰ ਟੈਸਟ ਵਿੱਚ ਫੇਲ੍ਹ ਹੁੰਦਾ ਦੇਖੋ।',
        'ਇੱਕ ਹਰਾ ਪਿਗਮੈਂਟ ਇੱਕ ਕਾਰਨ ਕਰਕੇ ਹਰਾ ਦਿਖਦਾ ਹੈ: ਇਹ ਲਾਲ ਰੌਸ਼ਨੀ ਸੋਖਦਾ ਹੈ, ਅਤੇ ਨੀਲੀ।',
        'ਜੋ ਇਹ ਪਰਤਦਾ ਹੈ ਉਹ ਵਿਚਕਾਰਲਾ ਚੈਨਲ ਹੈ, ਇਕੱਲਾ।',
        'ਇਹ ਦੋ ਨੌਬਾਂ ਇਕੱਠੀਆਂ ਵੇਲਡ ਕੀਤੀਆਂ ਹਨ।',
        'ਹਰ ਵਾਰ ਜਦੋਂ ਤੁਸੀਂ ਹਰਾ ਪਾਉਂਦੇ ਹੋ, ਤੁਸੀਂ ਲਾਲ ਅਤੇ ਨੀਲੇ ਨੂੰ ਇੱਕ ਨਿਸ਼ਚਿਤ ਅਨੁਪਾਤ ਵਿੱਚ ਥੱਲੇ ਕਰਦੇ ਹੋ ਜਿਸ ਨੂੰ ਤੁਸੀਂ ਬਦਲ ਨਹੀਂ ਸਕਦੇ — ਇੱਕੋ ਸਮੱਗਰੀ ਵਿੱਚ ਦੋ ਸੋਖਾਂ।',
        'ਥੋੜ੍ਹਾ ਲਾਲ ਹਟਾਉਣਾ ਚਾਹੁੰਦੇ ਹੋ ਅਤੇ ਨੀਲਾ ਬਿਲਕੁਲ ਨਹੀਂ?',
        'ਹਰਾ ਇਹ ਨਹੀਂ ਕਰ ਸਕਦਾ।',
        'ਵੈਲਡ ਹਰ ਥਾਂ ਤੁਹਾਡੇ ਪਿੱਛੇ ਆਉਂਦੀ ਹੈ: ਕੋਈ ਵੀ ਨਿਸ਼ਾਨਾ ਜਿਸ ਨੂੰ ਇੱਕ ਪਾਸਾ ਨੀਵਾਂ ਅਤੇ ਦੂਜਾ ਉੱਚਾ ਚਾਹੀਦਾ ਹੈ — ਇੱਕ ਗਰਮ, ਸਾਫ਼ ਲਾਲ, ਮੰਨ ਲਓ — ਉਹ ਨਿਸ਼ਾਨਾ ਹੈ ਜਿਸ ਤੱਕ ਪਹੁੰਚਣ ਲਈ ਇੱਕ ਹਰਾ ਤੁਹਾਨੂੰ ਲੜਾਉਂਦਾ ਹੈ, ਗਲਤ ਚੈਨਲ ਨੂੰ ਸਹੀ ਵਾਲੇ ਨਾਲ ਘਸੀਟਦਾ ਹੋਇਆ।',
        'ਅਤੇ ਧਿਆਨ ਦਿਓ ਕਿ ਹਰਾ ਅਸਲ ਵਿੱਚ ਕੀ ਹੈ: ਉਹ ਜੋ ਬਚਦਾ ਹੈ ਜਦੋਂ ਸਿਆਨ ਅਤੇ ਪੀਲਾ ਓਵਰਲੈਪ ਹੁੰਦੇ ਹਨ — ਸਿਆਨ ਲਾਲ ਲੈਂਦਾ ਹੈ, ਪੀਲਾ ਨੀਲਾ ਲੈਂਦਾ ਹੈ, ਅਤੇ ਜੋ ਬੈਂਡ ਦੋਵੇਂ ਬਚਾਉਂਦੇ ਹਨ ਉਹ ਹਰਾ ਹੈ।',
        'ਪਹਿਲੇ ਐਪੀਸੋਡ ਨੇ ਉਹ ਮਿਸ਼ਰਣ ਪੈਲੇਟ ਉੱਤੇ ਹਰਾ ਬਣਾਉਂਦਾ ਦਿਖਾਇਆ ਸੀ।',
        'ਹਰਾ ਇੱਕ ਕੰਟਰੋਲ ਨਹੀਂ ਹੈ ਜੋ ਪ੍ਰਣਾਲੀ ਸ਼ਾਮਲ ਕਰਨਾ ਭੁੱਲ ਗਈ।',
        'ਹਰਾ ਉਹਨਾਂ ਚੀਜ਼ਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ ਜਿਨ੍ਹਾਂ ਲਈ ਕੰਟਰੋਲ ਹਨ।',
    ],
    [
        'ਇਸ ਵਿੱਚੋਂ ਕੁਝ ਵੀ ਸਟੋਰ ਨੂੰ ਤੁਹਾਨੂੰ ਹਰੇ ਦੀ ਇੱਕ ਟਿਊਬ ਵੇਚਣ ਤੋਂ ਨਹੀਂ ਰੋਕਦਾ, ਅਤੇ ਤੁਹਾਨੂੰ ਇਸ ਨੂੰ ਖਰੀਦਣਾ ਚਾਹੀਦਾ ਹੈ — ਇੱਕ ਸਹੂਲਤ ਵਜੋਂ, ਨੀਂਹ ਵਜੋਂ ਨਹੀਂ।',
        'ਹਰੇ ਦੀ ਇੱਕ ਟਿਊਬ ਇੱਕ ਪ੍ਰੀਮਿਕਸ ਹੈ: ਜਾਂ ਇੱਕ ਇਕੱਲਾ ਹਰਾ ਪਿਗਮੈਂਟ, ਜਾਂ ਨਿਰਮਾਤਾ ਦੁਆਰਾ ਪਹਿਲਾਂ ਹੀ ਮਿਲਾਏ ਸਿਆਨ ਅਤੇ ਪੀਲਾ, ਤੁਹਾਨੂੰ ਮਿਕਸਿੰਗ ਤੋਂ ਬਚਾਉਣ ਲਈ ਖਰੀਦੀ ਗਈ।',
        'ਸਹੂਲਤ ਵਾਲੇ ਰੰਗ ਇੱਕ ਚੰਗੀ ਚੀਜ਼ ਹਨ; ਉਹ ਬੱਸ ਪ੍ਰਾਇਮਰੀ ਨਹੀਂ ਹਨ, ਕਿਉਂਕਿ ਇੱਕ ਪ੍ਰਾਇਮਰੀ ਕੰਮ ਨਾਲ ਪਰਿਭਾਸ਼ਿਤ ਹੁੰਦੀ ਹੈ, ਟਿਊਬ ਨਾਲ ਨਹੀਂ।',
        'ਪੇਂਟ ਵਪਾਰ ਆਪ ਵੀ ਚੁੱਪ-ਚਾਪ ਸਹਿਮਤ ਹੈ।',
        'ਕਲਾ ਸਪਲਾਇਰ ਹੁਣ ਅਸਲੀ ਕੰਟਰੋਲ ਪੈਨਲ ਰੱਖਦੇ ਹਨ: ਉਨੀ ਸੌ ਤੀਹ ਦੇ ਦਹਾਕੇ ਵਿੱਚ ਆਏ ਫਥੈਲੋਸਿਆਨਾਈਨ ਨੀਲੇ ਸਿਆਨ ਦੀ ਭੂਮਿਕਾ ਭਰਦੇ ਹਨ, ਉਨੀ ਸੌ ਪੰਜਾਹ ਦੇ ਦਹਾਕੇ ਵਿੱਚ ਪਹਿਲੀ ਵਾਰ ਪੇਸ਼ ਕੀਤਾ ਕੁਇਨਾਕ੍ਰਿਡੋਨ ਮੈਜੈਂਟਾ ਮੈਜੈਂਟਾ ਦੀ ਭੂਮਿਕਾ ਭਰਦਾ ਹੈ, ਅਤੇ ਪੀਲੇ ਨਾਲ ਮਿਲ ਕੇ ਉਹ ਰਵਾਇਤੀ ਲਾਲ ਅਤੇ ਨੀਲੇ ਨਾਲੋਂ ਵੱਧ ਸੰਤ੍ਰਿਪਤ ਹਰੇ ਅਤੇ ਬੈਂਗਣੀ ਮਿਲਾਉਂਦੇ ਹਨ।',
        'ਇਸ ਨੂੰ ਫਿਰ ਪੜ੍ਹੋ: ਵਧੀਆ ਹਰੇ ਪ੍ਰਾਪਤ ਕਰਨ ਦਾ ਤਰੀਕਾ ਵਧੀਆ ਪ੍ਰਾਇਮਰੀ ਨਿਕਲਿਆ — ਅਤੇ ਉਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਹਰਾ ਨਹੀਂ ਹੈ।',
        'ਪੀਲਾ ਪ੍ਰਣਾਲੀ ਦਾ ਸਮਝੌਤਾ ਨਹੀਂ ਹੈ।',
        'ਪੀਲਾ ਨੀਲੇ ਚੈਨਲ ਦੀ ਇੱਕ ਸਾਫ਼ ਨੌਬ ਹੈ, ਅਤੇ ਇੱਕ ਪ੍ਰਣਾਲੀ ਜੋ ਇਸ ਨੂੰ ਹਰੇ ਨਾਲ ਬਦਲਦੀ, ਇੱਕ ਕੰਟਰੋਲ ਨੂੰ ਇਸ ਦੇ ਆਪਣੇ ਨਤੀਜਿਆਂ ਵਿੱਚੋਂ ਇੱਕ ਨਾਲ ਬਦਲ ਰਹੀ ਹੋਵੇਗੀ।',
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
        with open(os.path.join(SUBS, f"yellow-vs-green.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "yellow-vs-green.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Three Channels, Three Knobs',
              2: 'One Knob per Channel',
              3: 'Green Grabs Two Knobs at Once',
              4: 'But the Store Sells Green'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Why Does Paint Use Yellow Instead of Green? ({NAMES[lang]})",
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
