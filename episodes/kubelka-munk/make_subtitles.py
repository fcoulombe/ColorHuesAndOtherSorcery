"""Subtitles for the What is Kubelka-Munk? episode — What is Kubelka-Munk?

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

Outputs: subtitles/kubelka-munk.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/kubelka-munk.en.studio.srt (English, pre-shifted by the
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
        "L'épisode d'ouverture de cette section a terminé son histoire de mélange par un aveu : multipliez les spectres, comme le dit le modèle idéal, et la peinture réelle refuse d'être d'accord — le bleu et le jaune sortent gris sur le papier et verts sur le mur.",
        "En dix-neuf cent trente et un, Paul Kubelka et Franz Munk ont publié le modèle qui est d'accord.",
        'Ils ne posaient pas une question abstraite.',
        "Leur article pose une question de peintre en bâtiment : si je sais de quoi une peinture est faite et en quelle épaisseur je l'étale, quelle couleur la surface couverte montrera-t-elle — et quelle épaisseur la couche doit-elle avoir avant que ce qui se trouve en dessous cesse de transparaître ?",
        "Cette seconde moitié a un nom dans le métier : le pouvoir couvrant, la capacité de la peinture à masquer un fond de couleur contrastée, et l'article de dix-neuf cent trente et un le définit en chemin vers la réponse.",
        "Tout ce que l'ordinateur d'un magasin de peinture fait aujourd'hui, quand il promet d'assortir la couleur de votre tissu de rideau, c'est la question de cet article, répondue à une vitesse industrielle.",
    ],
    [
        "Le modèle idéal a échoué pour une raison physique : il traite une couche de peinture comme une pile de filtres, la lumière traversant chacun d'eux tout droit.",
        "À l'intérieur d'un vrai film de peinture, la lumière ne fait rien de tel.",
        "Le film est bondé de particules de pigment, et chaque particule est un parcours d'obstacles — la lumière est absorbée un peu, diffusée beaucoup, rebondie dans toutes les directions jusqu'à ce que le film luise de façon diffuse, comme un brouillard à midi.",
        "Kubelka et Munk ont modélisé ce brouillard avec l'image la moins chère qui puisse fonctionner : deux flux.",
        "Un courant diffus de lumière voyageant vers le bas à travers la couche, un voyageant vers le haut, chacun nourrissant l'autre — le courant descendant perd de la lumière par absorption et par rétrodiffusion, ce qui est exactement ce qui nourrit le courant montant.",
        "Et chaque pigment dans le film est résumé, longueur d'onde par longueur d'onde, par juste deux nombres : K, la force avec laquelle il absorbe, et S, la force avec laquelle il diffuse.",
        'Deux flux, deux constantes.',
        "C'est toute la machine — le reste de l'épisode est ce qui en découle.",
    ],
    [
        'Interrogez une couche assez épaisse pour cacher entièrement ce qui est en dessous — et la réponse se simplifie.',
        'La réflectance de cette couche opaque ne dépend pas de K et S séparément.',
        'Elle ne dépend que de leur rapport, K sur S.',
        'Il existe même une fonction nette de la réflectance mesurée — un moins R au carré sur deux R — qui vous rend le rapport : mesurez une couche, lisez son K sur S.',
        'Maintenant mélangez.',
        "Dans un mélange, les absorptions s'additionnent en proportion de la concentration, et les diffusions aussi — le K sur S du mélange est la somme des K pondérés sur la somme des S pondérés.",
        "Et dans le cas qui fait tourner l'industrie de la peinture — un peu de pigment dans une base blanche — le blanc fait presque toute la diffusion, alors le résultat est proportionnel au pigment ajouté.",
        "La prédiction, enfin : à partir de deux nombres par ingrédient, la couleur de n'importe quel mélange, avant qu'un pot s'ouvre.",
    ],
    [
        'Cette additivité est la raison pour laquelle le modèle est passé du papier au travail.',
        "Mesurez chaque pigment une fois — son K et son S à chaque longueur d'onde — et un ordinateur fait tourner l'arithmétique à l'envers : étant donné une couleur cible, résoudre pour les concentrations.",
        "C'est l'appariement de couleur par ordinateur — l'outil quotidien des industries de la peinture et du papier depuis des décennies.",
        "Les papeteries font tourner l'arithmétique à l'envers : connaissez les nombres de chaque pâte, charge et teinture dans la cuve, et la réflectance et l'opacité de la feuille sont prédites avant que le lot soit fabriqué.",
        "L'honnêteté exige les limites, et le modèle en a.",
        "C'est une approximation à deux flux d'un désordre tridimensionnel, ses constantes supposées indépendantes — et dans les matériaux fortement absorbants elles cessent de bien se comporter : la théorie y échoue, et une étagère d'extensions existe à cause de cela.",
        "Mais les extensions sont pour l'essentiel restées sur l'étagère.",
        'La simplicité, et une précision assez bonne, ont gardé le modèle à deux flux comme défaut pendant quatre-vingt-dix ans.',
        "Ce qui est la bonne note pour terminer : la peinture a commencé, il y a cinq épisodes, comme de la lumière que l'on retire.",
        "Elle se termine comme de la lumière dont on tient les comptes — deux nombres par pigment, et les comptes s'équilibrent.",
    ],
]

ES = [
    [
        'El episodio que abre esta sección terminó su historia de la mezcla con una confesión: multiplica los espectros, como dice el modelo ideal, y la pintura real se niega a estar de acuerdo —el azul y el amarillo salen grises en el papel y verdes en la pared.',
        'En mil novecientos treinta y uno, Paul Kubelka y Franz Munk publicaron el modelo que sí está de acuerdo.',
        'No estaban haciendo una pregunta abstracta.',
        'Su artículo hace una pregunta de pintor: si sé de qué está hecha una pintura y con qué grosor la extiendo, ¿qué color mostrará la superficie cubierta —y qué grosor debe tener la capa antes de que lo que está debajo deje de transparentarse?',
        'Esa segunda mitad tiene un nombre en el oficio: poder cubriente, la capacidad de la pintura de oscurecer un fondo de color contrastante, y el artículo de mil novecientos treinta y uno lo define de camino a la respuesta.',
        'Todo lo que la computadora de una tienda de pintura hace hoy, cuando promete igualar el color de tu tela de cortina, es la pregunta de ese artículo, respondida a velocidad industrial.',
    ],
    [
        'El modelo ideal fracasó por una razón física: trata una capa de pintura como una pila de filtros, con la luz pasando directamente a través de cada uno.',
        'Dentro de una película de pintura real, la luz no hace nada de eso.',
        'La película está llena de partículas de pigmento, y cada partícula es una carrera de obstáculos —la luz se absorbe un poco, se dispersa mucho, rebota en todas direcciones hasta que la película brilla difusamente, como niebla al mediodía.',
        'Kubelka y Munk modelaron esa niebla con la imagen más barata que podía funcionar: dos flujos.',
        'Una corriente difusa de luz viajando hacia abajo a través de la capa, una viajando hacia arriba, cada una alimentando a la otra —la corriente descendente pierde luz por absorción y por retrodispersión, que es exactamente lo que alimenta a la corriente ascendente.',
        'Y cada pigmento en la película se resume, longitud de onda por longitud de onda, en solo dos números: K, con qué fuerza absorbe, y S, con qué fuerza dispersa.',
        'Dos flujos, dos constantes.',
        'Esa es toda la máquina —el resto del episodio es lo que se deriva de ella.',
    ],
    [
        'Pregunta por una capa lo bastante gruesa para ocultar por completo lo que hay debajo —y la respuesta se simplifica.',
        'La reflectancia de esa capa opaca no depende de K y S por separado.',
        'Depende solo de su razón, K sobre S.',
        'Incluso hay una función ordenada de la reflectancia medida —uno menos R al cuadrado sobre dos R— que te devuelve la razón: mide una capa, lee su K sobre S.',
        'Ahora mezcla.',
        'En una mezcla, las absorciones se suman en proporción a la concentración, y las dispersiones también —el K sobre S de la mezcla es la suma de las K ponderadas sobre la suma de las S ponderadas.',
        'Y en el caso que mueve la industria de la pintura —un poco de pigmento en una base blanca— el blanco hace casi toda la dispersión, así que el resultado es proporcional al pigmento añadido.',
        'Predicción, por fin: desde dos números por ingrediente, el color de cualquier mezcla, antes de que se abra una lata.',
    ],
    [
        'Esa aditividad es por qué el modelo pasó del papel al trabajo.',
        'Mide cada pigmento una vez —su K y su S en cada longitud de onda— y una computadora ejecuta la aritmética al revés: dado un color objetivo, resolver las concentraciones.',
        'Eso es la igualación de color por computadora —la herramienta diaria de las industrias de la pintura y el papel durante décadas.',
        'Las papeleras ejecutan la aritmética al revés: conoce los números de cada pulpa, carga y tinte en la cuba, y la reflectancia y opacidad de la hoja se predicen antes de que el lote se fabrique.',
        'La honestidad exige los límites, y el modelo los tiene.',
        'Es una aproximación de dos flujos de un desorden tridimensional, sus constantes supuestas independientes —y en materiales fuertemente absorbentes dejan de portarse: la teoría fracasa ahí, y existe una estantería de extensiones por eso.',
        'Pero las extensiones en su mayoría se quedaron en la estantería.',
        'La simplicidad, y una precisión lo bastante buena, mantuvieron el modelo de dos flujos como el predeterminado durante noventa años.',
        'Que es la nota correcta para terminar: la pintura comenzó, hace cinco episodios, como luz que se quita.',
        'Termina como luz de la que se llevan las cuentas —dos números por pigmento, y las cuentas cuadran.',
    ],
]

IT = [
    [
        "L'episodio di apertura di questa sezione ha chiuso la sua storia della mescolanza con una confessione: moltiplicate gli spettri, come dice il modello ideale, e la pittura reale si rifiuta di essere d'accordo — il blu e il giallo escono grigi sulla carta e verdi sul muro.",
        "Nel millenovecentotrentuno, Paul Kubelka e Franz Munk pubblicarono il modello che è d'accordo.",
        'Non stavano ponendo una domanda astratta.',
        'Il loro articolo pone una domanda da imbianchino: se so di che cosa è fatta una pittura e con che spessore la stendo, che colore mostrerà la superficie coperta — e quanto spessa deve essere la mano prima che ciò che sta sotto smetta di trasparire?',
        "Quella seconda metà ha un nome nel mestiere: potere coprente, la capacità della pittura di oscurare un fondo di colore contrastante, e l'articolo del millenovecentotrentuno lo definisce in cammino verso la risposta.",
        "Tutto ciò che il computer di un negozio di vernici fa oggi, quando promette di eguagliare il colore del vostro tessuto per tende, è la domanda di quell'articolo, risposta a velocità industriale.",
    ],
    [
        'Il modello ideale è fallito per una ragione fisica: tratta uno strato di pittura come una pila di filtri, con la luce che passa dritta attraverso ciascuno.',
        'Dentro un vero film di pittura, la luce non fa niente del genere.',
        "Il film è affollato di particelle di pigmento, e ogni particella è un percorso a ostacoli — la luce viene assorbita un po', diffusa molto, rimbalzata in ogni direzione finché il film brilla diffusamente, come nebbia a mezzogiorno.",
        "Kubelka e Munk hanno modellato quella nebbia con l'immagine più economica che potesse funzionare: due flussi.",
        "Una corrente diffusa di luce che viaggia verso il basso attraverso lo strato, una che viaggia verso l'alto, ciascuna che nutre l'altra — la corrente discendente perde luce per assorbimento e per retrodiffusione, che è esattamente ciò che nutre la corrente ascendente.",
        "E ogni pigmento nel film è riassunto, lunghezza d'onda per lunghezza d'onda, in soli due numeri: K, con quanta forza assorbe, e S, con quanta forza diffonde.",
        'Due flussi, due costanti.',
        "È tutta la macchina — il resto dell'episodio è ciò che ne consegue.",
    ],
    [
        'Chiedi di uno strato abbastanza spesso da nascondere interamente ciò che sta sotto — e la risposta si semplifica.',
        'La riflettanza di quello strato opaco non dipende da K e S separatamente.',
        'Dipende solo dal loro rapporto, K su S.',
        'Esiste persino una funzione ordinata della riflettanza misurata — uno meno R al quadrato su due R — che ti restituisce il rapporto: misura uno strato, leggi il suo K su S.',
        'Ora mescolate.',
        'In una miscela, gli assorbimenti si sommano in proporzione alla concentrazione, e così le diffusioni — il K su S della miscela è la somma dei K ponderati sulla somma degli S ponderati.',
        "E nel caso che fa girare l'industria della pittura — un po' di pigmento in una base bianca — il bianco fa quasi tutta la diffusione, così il risultato è proporzionale al pigmento aggiunto.",
        'La predizione, finalmente: da due numeri per ingrediente, il colore di qualsiasi miscela, prima che un barattolo si apra.',
    ],
    [
        "Quell'additività è il motivo per cui il modello è passato dalla carta al lavoro.",
        "Misura ogni pigmento una volta — il suo K e il suo S a ogni lunghezza d'onda — e un computer fa girare l'aritmetica al contrario: dato un colore bersaglio, risolvere per le concentrazioni.",
        "È l'abbinamento del colore al computer — lo strumento quotidiano delle industrie della pittura e della carta da decenni.",
        "Le cartiere fanno girare l'aritmetica al contrario: conosci i numeri di ogni pasta, carica e colorante nella vasca, e la riflettanza e l'opacità del foglio sono predette prima che il lotto sia fabbricato.",
        "L'onestà richiede i limiti, e il modello li ha.",
        "È un'approssimazione a due flussi di un disordine tridimensionale, le sue costanti supposte indipendenti — e nei materiali fortemente assorbenti smettono di comportarsi bene: la teoria lì fallisce, e uno scaffale di estensioni esiste per questo.",
        'Ma le estensioni sono per lo più rimaste sullo scaffale.',
        "La semplicità, e un'accuratezza abbastanza buona, hanno mantenuto il modello a due flussi come predefinito per novant'anni.",
        'Che è la nota giusta per chiudere: la pittura è cominciata, cinque episodi fa, come luce che viene tolta.',
        'Finisce come luce di cui si tengono i conti — due numeri per pigmento, e i conti tornano.',
    ],
]

PT_BR = [
    [
        'O episódio de abertura desta seção terminou sua história da mistura com uma confissão: multiplique os espectros, como manda o modelo ideal, e a tinta real se recusa a concordar — azul e amarelo saem cinza no papel e verde na parede.',
        'Em mil novecentos e trinta e um, Paul Kubelka e Franz Munk publicaram o modelo que concorda.',
        'Eles não estavam fazendo uma pergunta abstrata.',
        'O artigo deles faz uma pergunta de pintor: se eu sei do que uma tinta é feita e com que espessura eu a espalho, que cor a superfície coberta vai mostrar — e quão espessa a demão precisa ser antes que o que está embaixo pare de aparecer através dela?',
        'Essa segunda metade tem um nome no ofício: poder de cobertura, a capacidade da tinta de obscurecer um fundo de cor contrastante, e o artigo de mil novecentos e trinta e um o define a caminho da resposta.',
        'Tudo o que o computador de uma loja de tintas faz hoje, quando promete igualar a cor do seu tecido de cortina, é a pergunta daquele artigo, respondida em velocidade industrial.',
    ],
    [
        'O modelo ideal falhou por uma razão física: ele trata uma camada de tinta como uma pilha de filtros, com a luz passando direto através de cada um.',
        'Dentro de um filme real de tinta, a luz não faz nada disso.',
        'O filme está lotado de partículas de pigmento, e cada partícula é uma pista de obstáculos — a luz é absorvida um pouco, espalhada muito, rebatida em todas as direções até o filme brilhar difusamente, como névoa ao meio-dia.',
        'Kubelka e Munk modelaram essa névoa com a imagem mais barata que podia funcionar: dois fluxos.',
        'Uma corrente difusa de luz viajando para baixo através da camada, uma viajando para cima, cada uma alimentando a outra — a corrente descendente perde luz para absorção e para retroespalhamento, que é exatamente o que alimenta a corrente ascendente.',
        'E cada pigmento no filme é resumido, comprimento de onda por comprimento de onda, em apenas dois números: K, quão fortemente ele absorve, e S, quão fortemente ele espalha.',
        'Dois fluxos, duas constantes.',
        'Essa é toda a máquina — o resto do episódio é o que decorre dela.',
    ],
    [
        'Pergunte por uma camada espessa o bastante para esconder inteiramente o que está embaixo — e a resposta se simplifica.',
        'A refletância dessa camada opaca não depende de K e S separadamente.',
        'Ela depende apenas da razão entre eles, K sobre S.',
        'Existe até uma função organizada da reflectância medida — um menos R ao quadrado sobre dois R — que devolve a razão: meça uma camada, leia o seu K sobre S.',
        'Agora misture.',
        'Numa mistura, as absorções somam-se em proporção à concentração, e as dispersões também — o K sobre S da mistura é a soma dos K ponderados sobre a soma dos S ponderados.',
        'E no caso que move a indústria de tintas — um pouco de pigmento numa base branca — o branco faz quase toda a dispersão, então o resultado é proporcional ao pigmento adicionado.',
        'Predição, enfim: a partir de dois números por ingrediente, a cor de qualquer mistura, antes que uma lata se abra.',
    ],
    [
        'Essa aditividade é o motivo pelo qual o modelo passou do papel ao trabalho.',
        'Meça cada pigmento uma vez — o seu K e o seu S em cada comprimento de onda — e um computador executa a aritmética ao contrário: dada uma cor-alvo, resolver as concentrações.',
        'Isso é a correspondência de cor por computador — a ferramenta diária das indústrias de tintas e papel há décadas.',
        'As fábricas de papel executam a aritmética ao contrário: conheça os números de cada polpa, carga e corante na cuba, e a reflectância e a opacidade da folha são previstas antes que o lote seja feito.',
        'A honestidade exige os limites, e o modelo os tem.',
        'É uma aproximação de dois fluxos de uma bagunça tridimensional, suas constantes supostas independentes — e em materiais fortemente absorventes elas param de se comportar: a teoria falha ali, e uma prateleira de extensões existe por causa disso.',
        'Mas as extensões em sua maioria ficaram na prateleira.',
        'A simplicidade, e uma precisão boa o bastante, mantiveram o modelo de dois fluxos como padrão por noventa anos.',
        'Que é a nota certa para terminar: a tinta começou, cinco episódios atrás, como luz sendo retirada.',
        'Ela termina como luz sendo contabilizada — dois números por pigmento, e as contas batem.',
    ],
]

PT_PT = [
    [
        'O episódio de abertura desta secção terminou a sua história da mistura com uma confissão: multiplique os espetros, como manda o modelo ideal, e a tinta real recusa-se a concordar — o azul e o amarelo saem cinzentos no papel e verdes na parede.',
        'Em mil novecentos e trinta e um, Paul Kubelka e Franz Munk publicaram o modelo que concorda.',
        'Não estavam a fazer uma pergunta abstrata.',
        'O artigo deles faz uma pergunta de pintor: se eu sei de que uma tinta é feita e com que espessura a espalho, que cor vai mostrar a superfície coberta — e quão espessa tem de ser a demão antes que o que está por baixo deixe de se ver através dela?',
        'Essa segunda metade tem um nome no ofício: poder de cobertura, a capacidade da tinta de obscurecer um fundo de cor contrastante, e o artigo de mil novecentos e trinta e um define-o a caminho da resposta.',
        'Tudo o que o computador de uma loja de tintas faz hoje, quando promete igualar a cor do seu tecido de cortina, é a pergunta daquele artigo, respondida a velocidade industrial.',
    ],
    [
        'O modelo ideal falhou por uma razão física: trata uma camada de tinta como uma pilha de filtros, com a luz a passar direita através de cada um.',
        'Dentro de um filme real de tinta, a luz não faz nada disso.',
        'O filme está cheio de partículas de pigmento, e cada partícula é uma pista de obstáculos — a luz é absorvida um pouco, espalhada muito, rebatida em todas as direções até o filme brilhar difusamente, como nevoeiro ao meio-dia.',
        'Kubelka e Munk modelaram esse nevoeiro com a imagem mais barata que podia funcionar: dois fluxos.',
        'Uma corrente difusa de luz a viajar para baixo através da camada, uma a viajar para cima, cada uma a alimentar a outra — a corrente descendente perde luz para a absorção e para a retrodispersão, que é exatamente o que alimenta a corrente ascendente.',
        'E cada pigmento no filme é resumido, comprimento de onda a comprimento de onda, em apenas dois números: K, quão fortemente absorve, e S, quão fortemente espalha.',
        'Dois fluxos, duas constantes.',
        'Essa é toda a máquina — o resto do episódio é o que dela decorre.',
    ],
    [
        'Pergunte por uma camada espessa o bastante para esconder inteiramente o que está por baixo — e a resposta simplifica-se.',
        'A refletância dessa camada opaca não depende de K e S separadamente.',
        'Depende apenas da razão entre eles, K sobre S.',
        'Existe até uma função organizada da refletância medida — um menos R ao quadrado sobre dois R — que devolve a razão: meça uma camada, leia o seu K sobre S.',
        'Agora misture.',
        'Numa mistura, as absorções somam-se em proporção à concentração, e as dispersões também — o K sobre S da mistura é a soma dos K ponderados sobre a soma dos S ponderados.',
        'E no caso que move a indústria de tintas — um pouco de pigmento numa base branca — o branco faz quase toda a dispersão, por isso o resultado é proporcional ao pigmento adicionado.',
        'Predição, enfim: a partir de dois números por ingrediente, a cor de qualquer mistura, antes que uma lata se abra.',
    ],
    [
        'Essa aditividade é o motivo pelo qual o modelo passou do papel ao trabalho.',
        'Meça cada pigmento uma vez — o seu K e o seu S em cada comprimento de onda — e um computador executa a aritmética ao contrário: dada uma cor-alvo, resolver as concentrações.',
        'Isso é a correspondência de cor por computador — a ferramenta diária das indústrias de tintas e papel há décadas.',
        'As fábricas de papel executam a aritmética ao contrário: conheça os números de cada pasta, carga e corante na cuba, e a refletância e a opacidade da folha são previstas antes que o lote seja feito.',
        'A honestidade exige os limites, e o modelo tem-nos.',
        'É uma aproximação de dois fluxos de uma desordem tridimensional, as suas constantes supostas independentes — e em materiais fortemente absorventes elas param de se comportar: a teoria falha ali, e uma prateleira de extensões existe por causa disso.',
        'Mas as extensões ficaram na sua maioria na prateleira.',
        'A simplicidade, e uma precisão suficientemente boa, mantiveram o modelo de dois fluxos como predefinição por noventa anos.',
        'Que é a nota certa para terminar: a tinta começou, cinco episódios atrás, como luz a ser retirada.',
        'Termina como luz a ser contabilizada — dois números por pigmento, e as contas batem certo.',
    ],
]

ZH = [
    [
        '本节的开篇用一句坦白结束了它的混合故事：按理想模型所说的把光谱相乘，真实的涂料拒绝同意——蓝色和黄色在纸上出来是灰色，在墙上出来是绿色。',
        '一九三一年，保罗·库贝尔卡和弗朗茨·蒙克发表了那个表示同意的模型。',
        '他们问的不是一个抽象问题。',
        '他们的论文问的是一个涂装工的问题：如果我知道一种涂料由什么构成、我把它涂多厚，被覆盖的表面会呈现什么颜色——以及涂层要多厚，下面的东西才不再透出来？',
        '后半个问题在行业里有个名字：遮盖力，即涂料遮住一个对比色背景的能力，一九三一年的论文在回答的路上给它下了定义。',
        '今天涂料店的电脑所做的一切——当它承诺匹配你窗帘布的颜色时——都是这篇论文的问题，以工业速度作答。',
    ],
    [
        '理想模型出于一个物理原因而失败：它把涂料层当作一摞滤光片，光笔直地穿过每一片。',
        '在真实的涂料膜内部，光根本不是这样做的。',
        '膜里挤满了颜料颗粒，每一个颗粒都是一条障碍赛道——光被吸收一点，被散射很多，被弹向各个方向，直到整层膜弥漫地发亮，像正午的雾。',
        '库贝尔卡和蒙克用能奏效的最便宜的图景给那团雾建了模：两股通量。',
        '一股漫射光流向下穿过涂层，一股向上，两者彼此喂养——向下的光流因吸收和背散射而损失光，而这正是喂养向上光流的东西。',
        '膜中的每一种颜料，都被逐个波长地概括为仅仅两个数字：K，它吸收得有多强；S，它散射得有多强。',
        '两股通量，两个常数。',
        '这就是整台机器——本集剩下的部分都是从它里面掉出来的东西。',
    ],
    [
        '询问一层厚到足以完全遮住下面东西的涂层——答案会简化。',
        '那层不透明涂层的反射率并不分别依赖于 K 和 S。',
        '它只依赖于两者的比值，K 比 S。',
        '甚至有一个由测得的反射率构成的整洁函数——一减 R 的平方除以二 R——能把比值交还给你：量一层涂层，读出它的 K 比 S。',
        '现在来混合。',
        '在混合物中，吸收按浓度比例相加，散射也是如此——混合物的 K 比 S 是加权 K 的总和除以加权 S 的总和。',
        '而在驱动涂料工业的那种情形下——少量颜料放进白色基料——白色承担了几乎全部的散射，所以结果与加入的颜料成正比。',
        '终于可以预测了：从每种成分的两个数字出发，任何混合物的颜色，在一罐涂料打开之前就能知道。',
    ],
    [
        '正是这种可加性让这个模型从论文走向工作。',
        '把每种颜料量一次——它在每个波长上的 K 和 S——计算机就能反向运行这套算术：给定一个目标颜色，解出浓度。',
        '这就是计算机配色——几十年来涂料和造纸工业的日常工具。',
        '造纸厂反向运行同一套算术：知道槽中每种纸浆、填料和染料的数字，成品纸的反射率和不透明度在那一批货做出来之前就已被预测。',
        '诚实要求说出局限，而这个模型确实有局限。',
        '它是对一个三维乱局的两通量近似，它的常数被假定为独立的——而在强吸收材料中它们就不再守规矩：理论在那里会失效，一整架的扩展正因此而存在。',
        '但那些扩展大多留在了架子上。',
        '简单，加上足够好的精度，让两通量模型做了九十年的默认选择。',
        '这正是收尾的正确音符：涂料在五集之前开始时，是光被带走。',
        '它结束时，是光被记账——每种颜料两个数字，而账目平衡了。',
    ],
]

PA = [
    [
        'ਇਸ ਹਿੱਸੇ ਦੇ ਪਹਿਲੇ ਐਪੀਸੋਡ ਨੇ ਆਪਣੀ ਮਿਕਸਿੰਗ ਕਹਾਣੀ ਇੱਕ ਕਬੂਲੀ ਨਾਲ ਖਤਮ ਕੀਤੀ: ਸਪੈਕਟਰਾ ਨੂੰ ਗੁਣਾ ਕਰੋ, ਜਿਵੇਂ ਆਦਰਸ਼ ਮਾਡਲ ਕਹਿੰਦਾ ਹੈ, ਅਤੇ ਅਸਲੀ ਪੇਂਟ ਸਹਿਮਤ ਹੋਣ ਤੋਂ ਇਨਕਾਰ ਕਰਦਾ ਹੈ — ਨੀਲਾ ਅਤੇ ਪੀਲਾ ਕਾਗਜ਼ ਉੱਤੇ ਸਲੇਟੀ ਅਤੇ ਕੰਧ ਉੱਤੇ ਹਰਾ ਨਿਕਲਦਾ ਹੈ।',
        'ਉਨੀ ਸੌ ਇਕੱਤੀ ਵਿੱਚ, ਪੌਲ ਕੁਬੇਲਕਾ ਅਤੇ ਫ੍ਰਾਂਜ਼ ਮੁੰਕ ਨੇ ਉਹ ਮਾਡਲ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ ਜੋ ਸਹਿਮਤ ਹੁੰਦਾ ਹੈ।',
        'ਉਹ ਕੋਈ ਅਮੂਰਤ ਸਵਾਲ ਨਹੀਂ ਪੁੱਛ ਰਹੇ ਸਨ।',
        'ਉਹਨਾਂ ਦਾ ਪੇਪਰ ਇੱਕ ਕੋਟਰ ਦਾ ਸਵਾਲ ਪੁੱਛਦਾ ਹੈ: ਜੇ ਮੈਨੂੰ ਪਤਾ ਹੈ ਕਿ ਇੱਕ ਪੇਂਟ ਕਿਸ ਤੋਂ ਬਣਿਆ ਹੈ ਅਤੇ ਮੈਂ ਇਸ ਨੂੰ ਕਿੰਨੀ ਮੋਟਾਈ ਵਿੱਚ ਫੈਲਾਉਂਦਾ ਹਾਂ, ਢੱਕੀ ਹੋਈ ਸਤਹ ਕਿਹੜਾ ਰੰਗ ਵਿਖਾਵੇਗੀ — ਅਤੇ ਕੋਟ ਕਿੰਨਾ ਮੋਟਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਹੇਠਾਂ ਵਾਲੀ ਚੀਜ਼ ਵਿਖਾਈ ਦੇਣੀ ਬੰਦ ਹੋ ਜਾਵੇ?',
        'ਉਸ ਦੂਜੇ ਅੱਧ ਦਾ ਵਪਾਰ ਵਿੱਚ ਇੱਕ ਨਾਂ ਹੈ: ਛੁਪਾਉਣ ਦੀ ਸ਼ਕਤੀ, ਪੇਂਟ ਦੀ ਇੱਕ ਵਿਪਰੀਤ ਰੰਗ ਦੇ ਪਿਛੋਕੜ ਨੂੰ ਧੁੰਦਲਾ ਕਰਨ ਦੀ ਯੋਗਤਾ, ਅਤੇ ਉਨੀ ਸੌ ਇਕੱਤੀ ਦਾ ਪੇਪਰ ਜਵਾਬ ਵੱਲ ਜਾਂਦੇ ਹੋਏ ਇਸ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ।',
        'ਅੱਜ ਇੱਕ ਪੇਂਟ ਸਟੋਰ ਦਾ ਕੰਪਿਊਟਰ ਜੋ ਕੁਝ ਕਰਦਾ ਹੈ, ਜਦੋਂ ਇਹ ਤੁਹਾਡੇ ਪਰਦੇ ਦੇ ਕੱਪੜੇ ਦਾ ਰੰਗ ਮਿਲਾਉਣ ਦਾ ਵਾਅਦਾ ਕਰਦਾ ਹੈ, ਉਹ ਉਸ ਪੇਪਰ ਦਾ ਸਵਾਲ ਹੈ, ਉਦਯੋਗਿਕ ਗਤੀ ਉੱਤੇ ਜਵਾਬ ਦਿੱਤਾ ਗਿਆ।',
    ],
    [
        'ਆਦਰਸ਼ ਮਾਡਲ ਇੱਕ ਭੌਤਿਕ ਕਾਰਨ ਕਰਕੇ ਅਸਫਲ ਹੋਇਆ: ਇਹ ਇੱਕ ਪੇਂਟ ਪਰਤ ਨੂੰ ਫਿਲਟਰਾਂ ਦੇ ਢੇਰ ਵਜੋਂ ਵੇਖਦਾ ਹੈ, ਰੌਸ਼ਨੀ ਹਰ ਇੱਕ ਵਿੱਚੋਂ ਸਿੱਧੀ ਲੰਘਦੀ ਹੈ।',
        'ਇੱਕ ਅਸਲੀ ਪੇਂਟ ਫਿਲਮ ਦੇ ਅੰਦਰ, ਰੌਸ਼ਨੀ ਅਜਿਹਾ ਕੁਝ ਨਹੀਂ ਕਰਦੀ।',
        'ਫਿਲਮ ਪਿਗਮੈਂਟ ਕਣਾਂ ਨਾਲ ਭਰੀ ਹੋਈ ਹੈ, ਅਤੇ ਹਰ ਕਣ ਇੱਕ ਰੁਕਾਵਟ ਦੌੜ ਹੈ — ਰੌਸ਼ਨੀ ਥੋੜ੍ਹੀ ਸੋਖੀ ਜਾਂਦੀ ਹੈ, ਬਹੁਤ ਖਿਲਾਰੀ ਜਾਂਦੀ ਹੈ, ਹਰ ਦਿਸ਼ਾ ਵਿੱਚ ਉਛਾਲੀ ਜਾਂਦੀ ਹੈ ਜਦੋਂ ਤੱਕ ਫਿਲਮ ਧੁੰਦ ਵਾਂਗ ਫੈਲ ਕੇ ਨਹੀਂ ਚਮਕਦੀ, ਦੁਪਹਿਰ ਦੀ ਧੁੰਦ ਵਾਂਗ।',
        'ਕੁਬੇਲਕਾ ਅਤੇ ਮੁੰਕ ਨੇ ਉਸ ਧੁੰਦ ਨੂੰ ਸਭ ਤੋਂ ਸਸਤੀ ਤਸਵੀਰ ਨਾਲ ਮਾਡਲ ਕੀਤਾ ਜੋ ਕੰਮ ਕਰ ਸਕਦੀ ਸੀ: ਦੋ ਪ੍ਰਵਾਹ।',
        'ਰੌਸ਼ਨੀ ਦੀ ਇੱਕ ਫੈਲੀ ਧਾਰਾ ਪਰਤ ਵਿੱਚੋਂ ਹੇਠਾਂ ਵੱਲ ਜਾਂਦੀ, ਇੱਕ ਉੱਪਰ ਵੱਲ ਜਾਂਦੀ, ਹਰ ਇੱਕ ਦੂਜੀ ਨੂੰ ਖੁਆਉਂਦੀ — ਹੇਠਾਂ ਵਾਲੀ ਧਾਰਾ ਸੋਖ ਅਤੇ ਪਿਛਲੇ-ਖਿਲਾਰ ਕਾਰਨ ਰੌਸ਼ਨੀ ਗੁਆਉਂਦੀ ਹੈ, ਜੋ ਬਿਲਕੁਲ ਉਹੀ ਹੈ ਜੋ ਉੱਪਰ ਵਾਲੀ ਧਾਰਾ ਨੂੰ ਖੁਆਉਂਦਾ ਹੈ।',
        'ਅਤੇ ਫਿਲਮ ਵਿੱਚ ਹਰ ਪਿਗਮੈਂਟ, ਤਰੰਗ-ਲੰਬਾਈ ਦਰ ਤਰੰਗ-ਲੰਬਾਈ, ਸਿਰਫ਼ ਦੋ ਅੰਕਾਂ ਵਿੱਚ ਸਾਰਿਆ ਜਾਂਦਾ ਹੈ: K, ਇਹ ਕਿੰਨੀ ਤਾਕਤ ਨਾਲ ਸੋਖਦਾ ਹੈ, ਅਤੇ S, ਇਹ ਕਿੰਨੀ ਤਾਕਤ ਨਾਲ ਖਿਲਾਰਦਾ ਹੈ।',
        'ਦੋ ਪ੍ਰਵਾਹ, ਦੋ ਸਥਿਰਾਂਕ।',
        'ਇਹੀ ਸਾਰੀ ਮਸ਼ੀਨ ਹੈ — ਐਪੀਸੋਡ ਦਾ ਬਾਕੀ ਹਿੱਸਾ ਉਹ ਹੈ ਜੋ ਇਸ ਵਿੱਚੋਂ ਨਿਕਲਦਾ ਹੈ।',
    ],
    [
        'ਇੱਕ ਪਰਤ ਬਾਰੇ ਪੁੱਛੋ ਜੋ ਹੇਠਾਂ ਵਾਲੀ ਚੀਜ਼ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਲੁਕਾਉਣ ਲਈ ਕਾਫ਼ੀ ਮੋਟੀ ਹੋਵੇ — ਅਤੇ ਜਵਾਬ ਸਰਲ ਹੋ ਜਾਂਦਾ ਹੈ।',
        'ਉਸ ਅਪਾਰਦਰਸ਼ੀ ਪਰਤ ਦੀ ਪਰਤੀਬਿੰਬਤਾ K ਅਤੇ S ਉੱਤੇ ਵੱਖ-ਵੱਖ ਨਿਰਭਰ ਨਹੀਂ ਕਰਦੀ।',
        'ਇਹ ਸਿਰਫ਼ ਉਹਨਾਂ ਦੇ ਅਨੁਪਾਤ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ, K ਬਟਾ S।',
        'ਮਾਪੀ ਹੋਈ ਪਰਾਵਰਤਨਤਾ ਦਾ ਇੱਕ ਸਾਫ਼ ਫੰਕਸ਼ਨ ਵੀ ਹੈ — ਇੱਕ ਘਟਾਓ R ਵਰਗ ਭਾਗ ਦੋ R — ਜੋ ਅਨੁਪਾਤ ਵਾਪਸ ਦਿੰਦਾ ਹੈ: ਇੱਕ ਪਰਤ ਮਾਪੋ, ਇਸ ਦਾ K ਬਟਾ S ਪੜ੍ਹੋ।',
        'ਹੁਣ ਮਿਲਾਓ।',
        'ਇੱਕ ਮਿਸ਼ਰਣ ਵਿੱਚ, ਸੋਖਾਂ ਇਕਾਗਰਤਾ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਜੁੜਦੀਆਂ ਹਨ, ਅਤੇ ਖਿਲਾਰ ਵੀ — ਮਿਸ਼ਰਣ ਦਾ K ਬਟਾ S ਭਾਰ ਵਾਲੇ K ਦੇ ਜੋੜ ਉੱਤੇ ਭਾਰ ਵਾਲੇ S ਦੇ ਜੋੜ ਹੈ।',
        'ਅਤੇ ਉਸ ਮਾਮਲੇ ਵਿੱਚ ਜੋ ਪੇਂਟ ਉਦਯੋਗ ਚਲਾਉਂਦਾ ਹੈ — ਇੱਕ ਚਿੱਟੇ ਆਧਾਰ ਵਿੱਚ ਥੋੜ੍ਹਾ ਪਿਗਮੈਂਟ — ਚਿੱਟਾ ਲਗਭਗ ਸਾਰਾ ਖਿਲਾਰ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਨਤੀਜਾ ਪਾਏ ਗਏ ਪਿਗਮੈਂਟ ਦੇ ਅਨੁਪਾਤੀ ਹੈ।',
        'ਅੰਤ ਵਿੱਚ ਭਵਿੱਖਬਾਣੀ: ਹਰ ਸਮੱਗਰੀ ਦੇ ਦੋ ਅੰਕੜਿਆਂ ਤੋਂ, ਕਿਸੇ ਵੀ ਮਿਸ਼ਰਣ ਦਾ ਰੰਗ, ਇੱਕ ਡੱਬਾ ਖੁੱਲ੍ਹਣ ਤੋਂ ਪਹਿਲਾਂ।',
    ],
    [
        'ਉਹ ਜੋੜਨ-ਯੋਗਤਾ ਹੀ ਕਾਰਨ ਹੈ ਕਿ ਮਾਡਲ ਕਾਗਜ਼ ਤੋਂ ਕੰਮ ਵੱਲ ਗਿਆ।',
        'ਹਰ ਪਿਗਮੈਂਟ ਨੂੰ ਇੱਕ ਵਾਰ ਮਾਪੋ — ਹਰ ਤਰੰਗ-ਲੰਬਾਈ ਉੱਤੇ ਇਸ ਦਾ K ਅਤੇ ਇਸ ਦਾ S — ਅਤੇ ਇੱਕ ਕੰਪਿਊਟਰ ਗਣਿਤ ਨੂੰ ਉਲਟਾ ਚਲਾਉਂਦਾ ਹੈ: ਇੱਕ ਨਿਸ਼ਾਨਾ ਰੰਗ ਦਿੱਤਾ ਹੋਵੇ, ਇਕਾਗਰਤਾਵਾਂ ਹੱਲ ਕਰੋ।',
        'ਇਹ ਕੰਪਿਊਟਰ ਰੰਗ ਮੇਲ ਹੈ — ਦਹਾਕਿਆਂ ਤੋਂ ਪੇਂਟ ਅਤੇ ਕਾਗਜ਼ ਉਦਯੋਗਾਂ ਦਾ ਰੋਜ਼ਾਨਾ ਸਾਧਨ।',
        'ਕਾਗਜ਼ ਮਿੱਲਾਂ ਗਣਿਤ ਨੂੰ ਉਲਟਾ ਚਲਾਉਂਦੀਆਂ ਹਨ: ਟੱਬ ਵਿੱਚ ਹਰ ਗੁੱਦੇ, ਭਰਾਈ ਅਤੇ ਰੰਗ ਦੇ ਅੰਕੜੇ ਜਾਣੋ, ਅਤੇ ਸ਼ੀਟ ਦੀ ਪਰਾਵਰਤਨਤਾ ਅਤੇ ਅਪਾਰਦਰਸ਼ਤਾ ਬੈਚ ਬਣਨ ਤੋਂ ਪਹਿਲਾਂ ਭਵਿੱਖਬਾਣੀ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।',
        'ਇਮਾਨਦਾਰੀ ਸੀਮਾਵਾਂ ਮੰਗਦੀ ਹੈ, ਅਤੇ ਮਾਡਲ ਕੋਲ ਉਹ ਹਨ।',
        'ਇਹ ਇੱਕ ਤਿੰਨ-ਆਯਾਮੀ ਗੜਬੜ ਦਾ ਦੋ-ਪ੍ਰਵਾਹ ਅਨੁਮਾਨ ਹੈ, ਇਸ ਦੇ ਸਥਿਰਾਂਕ ਸੁਤੰਤਰ ਮੰਨੇ ਗਏ ਹਨ — ਅਤੇ ਤੇਜ਼ ਸੋਖਣ ਵਾਲੀਆਂ ਸਮੱਗਰੀਆਂ ਵਿੱਚ ਉਹ ਵਿਵਹਾਰ ਕਰਨਾ ਬੰਦ ਕਰ ਦਿੰਦੇ ਹਨ: ਸਿਧਾਂਤ ਉੱਥੇ ਫੇਲ੍ਹ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਇਸ ਕਰਕੇ ਵਿਸਤਾਰਾਂ ਦੀ ਇੱਕ ਸ਼ੈਲਫ ਮੌਜੂਦ ਹੈ।',
        'ਪਰ ਵਿਸਤਾਰ ਜ਼ਿਆਦਾਤਰ ਸ਼ੈਲਫ ਉੱਤੇ ਹੀ ਰਹੇ।',
        'ਸਰਲਤਾ, ਅਤੇ ਕਾਫ਼ੀ ਚੰਗੀ ਸ਼ੁੱਧਤਾ, ਨੇ ਦੋ-ਪ੍ਰਵਾਹ ਮਾਡਲ ਨੂੰ ਨੱਬੇ ਸਾਲਾਂ ਤੱਕ ਮੂਲ ਰੂਪ ਰੱਖਿਆ।',
        'ਜੋ ਖਤਮ ਕਰਨ ਲਈ ਸਹੀ ਨੋਟ ਹੈ: ਪੇਂਟ ਪੰਜ ਐਪੀਸੋਡ ਪਹਿਲਾਂ ਸ਼ੁਰੂ ਹੋਇਆ ਸੀ, ਰੌਸ਼ਨੀ ਦੇ ਲੈ ਜਾਏ ਜਾਣ ਵਜੋਂ।',
        'ਇਹ ਰੌਸ਼ਨੀ ਦੇ ਹਿਸਾਬ ਰੱਖੇ ਜਾਣ ਵਜੋਂ ਖਤਮ ਹੁੰਦਾ ਹੈ — ਹਰ ਪਿਗਮੈਂਟ ਲਈ ਦੋ ਅੰਕ, ਅਤੇ ਹਿਸਾਬ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ।',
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
        with open(os.path.join(SUBS, f"kubelka-munk.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "kubelka-munk.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Question from 1931',
              2: 'Two Rivers of Light',
              3: 'One Ratio Runs the Film',
              4: 'The Computer at the Paint Counter'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Kubelka-Munk? ({NAMES[lang]})",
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
