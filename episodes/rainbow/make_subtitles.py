"""Subtitles for the Reflection episode — What is Reflection?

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

Outputs: subtitles/rainbow.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/rainbow.en.studio.srt (English, pre-shifted by the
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




# Machine-draft translations for What is a Rainbow? (Ep43) — sentence-aligned
# to panels.DISPLAY ([9,11,12,9]). Written Dec 21, 2026.
FR = [
["Il n'y a rien, là-haut dans le ciel, à toucher.",
"Un arc-en-ciel n'est pas un objet et n'a pas de place : c'est de la lumière du soleil qui a traversé la pluie et a été renvoyée vers vous selon un angle exact.",
"Deux observateurs côte à côte voient des arcs-en-ciel différents, construits par des gouttes différentes.",
"Éloignez-vous, et l'arc bouge avec vous ; vous ne pouvez ni l'atteindre, ni passer dessous, ni le voir de côté.",
"Le pot d'or est impossible pour une raison géométrique : l'arc n'a pas d'extrémité au sol, parce qu'il n'est pas au sol du tout.",
"Descartes a travaillé la forme de l'arc en seize cent trente-sept, en traçant des rayons à travers un flacon d'eau sphérique, et Newton a ajouté les couleurs ensuite.",
"Tout ce que fait l'arc entier est contenu dans le voyage d'un seul rayon à travers une seule goutte, alors prenons ce voyage lentement.",
"Chaque goutte sur le chemin renvoie la lumière selon le même angle, et c'est cet angle partagé — et non une chose dans le ciel — qui peint l'arc.",
"Et la lumière ne fait ce tour que lorsque le soleil est bas et derrière vous, et que la pluie tombe devant."],
["La lumière du soleil entre dans la goutte.",
"En passant de l'air à l'eau, elle se plie — réfractée, comme l'épisode sur la réfraction l'a montré — et le pli sépare les couleurs, parce que le bleu se plie un peu plus que le rouge.",
"Le rayon désormais déployé traverse la goutte jusqu'à sa paroi arrière, et une partie de lui rebondit à l'intérieur de la goutte : une réflexion interne.",
"Le reste s'échappe, perdu pour l'arc, ce qui est une des raisons pour lesquelles les arcs-en-ciel ne sont pas plus brillants qu'ils ne le sont.",
"Le rayon survivant atteint la paroi avant et sort, se pliant une seconde fois en quittant l'eau, et le second pli écarte encore les couleurs.",
"Deux réfractions et un rebond : c'est le voyage entier, et chaque goutte de pluie de l'averse l'offre.",
"Regardez l'angle entre la lumière du soleil entrante et le rayon qui sort vers votre œil.",
"Pour le rouge, il vaut environ quarante-deux degrés ; pour le violet, environ quarante.",
"La goutte ne peut pas renvoyer la lumière de l'arc primaire plus loin que cela, alors la lumière s'entasse juste à l'intérieur de cet angle limite et y fait une bande brillante.",
"L'angle dépend de la couleur, alors la bande est étalée en bandes : rouge sur le bord extérieur à quarante-deux degrés, violet sur le bord intérieur à quarante, et le reste ordonné entre les deux.",
"Les gouttes en dehors des angles justes renvoient leur lumière là où personne ne se tient."],
["Mettez-vous dos au soleil et regardez vers l'ombre de votre propre tête.",
"Ce point — le soleil, votre tête et lui parfaitement alignés — est le point antisolaire, et c'est le centre de tout.",
"L'arc est un cercle autour de ce point, dessiné à quarante-deux degrés de lui, parce que ce sont les gouttes assises sur ce cône qui renvoient la lumière du soleil dans vos yeux.",
"Depuis le sol, le sol lui-même coupe le cercle, et vous ne voyez que la partie au-dessus de l'horizon : un arc.",
"Depuis un avion, avec de la pluie en dessous et le soleil derrière, le cercle entier peut apparaître, un anneau complet de couleur sans aucune extrémité.",
"Plus le soleil est haut, plus le point antisolaire s'enfonce, et plus l'arc est petit ; une fois le soleil plus haut qu'environ quarante-deux degrés, l'arc primaire ne peut pas se former du tout pour un observateur au sol.",
"C'est pourquoi les arcs-en-ciel appartiennent au matin et à la fin d'après-midi, et pourquoi la pluie de midi en été en donne rarement.",
"L'arc garde toujours sa taille : quarante-deux degrés, peu importe la distance de la pluie, parce qu'il est fait d'angles et non de choses.",
"Votre arc-en-ciel et celui de votre ami sont littéralement faits de lumière différente, provenant de gouttes différentes.",
"Une caméra le voit aussi — ses gouttes sont les siennes — alors que rien n'est là, au sens où une montagne est là.",
"Ce que la caméra enregistre est réel : de la lumière, arrivant selon un motif que la géométrie garantit.",
"L'arc-en-ciel est un événement qui arrive à la lumière sur son chemin vers un œil, et il lui faut les trois : le soleil, la pluie, et quelqu'un debout au sommet du cône."],
["Certains rayons rebondissent deux fois à l'intérieur de la goutte avant de sortir.",
"Chaque rebond coûte de la lumière — une partie s'échappe à chaque fois — alors ce second voyage est plus faible, et le rayon sort selon un angle plus large : environ cinquante et un degrés pour le rouge, cinquante-quatre pour le violet.",
"C'est l'arc secondaire, qui se tient à l'extérieur du primaire avec ses couleurs inversées : le rouge sur le bord intérieur cette fois, parce que le second rebond retourne la bande.",
"Entre les deux arcs, le ciel est visiblement plus sombre — la bande sombre d'Alexandre, nommée d'après Alexandre d'Aphrodise, qui l'a remarquée il y a environ mille huit cents ans.",
"Presque aucune lumière de goutte de pluie n'est renvoyée dans cette zone, parce que les gouttes renvoient leur lumière dans les deux arcs et presque pas entre eux.",
"Parfois, de fines bandes pastel bordent le bord intérieur de l'arc primaire — les arcs surnuméraires, où la lumière qui voyage en ondes interfère avec elle-même, comme l'épisode sur l'interférence l'a montré, et qui ne sont nets que lorsque les gouttes sont petites et de taille régulière.",
"Et lorsque la source est la lune plutôt que le soleil, le même cône fait un arc lunaire, si faible que l'œil le lit habituellement en blanc, bien qu'une caméra à longue pose trouve les couleurs.",
"Donc l'arc-en-ciel n'a jamais été une chose dans le ciel.",
"Le suivant, le verre qui plie la lumière à dessein : la section Optique et Lentilles."]]
ES = [
["No hay nada ahí arriba en el cielo que tocar.",
"Un arcoíris no es un objeto y no tiene lugar: es luz del sol que ha atravesado la lluvia y ha sido devuelta hacia ti en un ángulo exacto.",
"Dos observadores lado a lado ven arcoíris diferentes, construidos por gotas diferentes.",
"Aléjate, y el arco se mueve contigo; no puedes alcanzarlo, ni pasar por debajo, ni verlo de lado.",
"La olla de oro es imposible por una razón geométrica: el arco no tiene extremo en el suelo, porque no está en el suelo en absoluto.",
"Descartes resolvió la forma del arco en mil seiscientos treinta y siete, trazando rayos a través de un frasco esférico de agua, y Newton añadió los colores después.",
"Todo lo que hace el arco entero está contenido en el viaje de un solo rayo a través de una sola gota, así que hagamos ese viaje despacio.",
"Cada gota en el camino devuelve la luz en el mismo ángulo, y es ese ángulo compartido —no una cosa en el cielo— lo que pinta el arco.",
"Y la luz solo hace el truco cuando el sol está bajo y detrás de ti, y la lluvia cae delante."],
["La luz del sol entra en la gota.",
"Al pasar del aire al agua se dobla —se refracta, como mostró el episodio de la refracción— y la curvatura separa los colores, porque el azul se dobla un poco más que el rojo.",
"El rayo ya desplegado cruza la gota hasta su pared trasera, y parte de él rebota dentro de la gota: una reflexión interna.",
"El resto se escapa, perdido para el arco, que es una de las razones por las que los arcoíris no son más brillantes de lo que son.",
"El rayo superviviente alcanza la pared frontal y sale, doblándose una segunda vez al dejar el agua, y la segunda curvatura separa los colores aún más.",
"Dos refracciones y un rebote: ese es todo el viaje, y cada gota de lluvia del chaparrón lo ofrece.",
"Mira el ángulo entre la luz del sol que entra y el rayo que sale hacia tu ojo.",
"Para el rojo es de unos cuarenta y dos grados; para el violeta, de unos cuarenta.",
"La gota no puede enviar la luz del arco primario más allá de eso, así que la luz se amontona justo dentro de ese ángulo límite y forma allí una banda brillante.",
"El ángulo depende del color, así que la banda se despliega en franjas: rojo en el borde exterior a cuarenta y dos grados, violeta en el borde interior a cuarenta, y el resto ordenado entre ambos.",
"Las gotas fuera de los ángulos adecuados envían su luz adonde no hay nadie parado."],
["Ponte de espaldas al sol y mira hacia la sombra de tu propia cabeza.",
"Ese punto —el sol, tu cabeza y él perfectamente alineados— es el punto antisolar, y es el centro de todo.",
"El arco es un círculo alrededor de ese punto, dibujado a cuarenta y dos grados de él, porque son las gotas asentadas en ese cono las que devuelven la luz del sol a tus ojos.",
"Desde el suelo, el propio suelo corta el círculo, y solo ves la parte sobre el horizonte: un arco.",
"Desde un avión, con lluvia debajo y el sol detrás, puede aparecer el círculo entero, un anillo completo de color sin extremos.",
"Cuanto más alto está el sol, más se hunde el punto antisolar, y más pequeño es el arco; una vez que el sol supera unos cuarenta y dos grados, el arco primario no puede formarse en absoluto para un observador en el suelo.",
"Por eso los arcoíris pertenecen a la mañana y al final de la tarde, y por eso la lluvia de mediodía en verano rara vez da uno.",
"El arco siempre conserva su tamaño: cuarenta y dos grados, sin importar cuán lejos esté la lluvia, porque está hecho de ángulos y no de cosas.",
"Tu arcoíris y el de tu amigo están hechos, literalmente, de luz diferente, procedente de gotas diferentes.",
"Una cámara también lo ve —sus gotas son suyas— aunque no hay nada ahí, en el sentido en que una montaña está ahí.",
"Lo que la cámara registra es real: luz, llegando en un patrón que la geometría garantiza.",
"El arcoíris es un evento que le sucede a la luz en su camino hacia un ojo, y necesita a los tres: el sol, la lluvia, y alguien parado en el vértice del cono."],
["Algunos rayos rebotan dos veces dentro de la gota antes de salir.",
"Cada rebote cuesta luz —una parte se escapa cada vez— así que el segundo viaje es más débil, y el rayo sale en un ángulo más amplio: unos cincuenta y un grados para el rojo, cincuenta y cuatro para el violeta.",
"Ese es el arco secundario, fuera del primario con sus colores invertidos: rojo en el borde interior esta vez, porque el segundo rebote voltea la banda.",
"Entre los dos arcos el cielo es notablemente más oscuro —la banda oscura de Alejandro, llamada así por Alejandro de Afrodisias, que la notó hace unos mil ochocientos años.",
"Casi ninguna luz de gota de lluvia se envía a esa zona, porque las gotas envían su luz a los dos arcos y casi nada en medio.",
"A veces, franjas pastel tenues bordean el borde interior del arco primario —los arcos supernumerarios, donde la luz que viaja como ondas interfiere consigo misma, como mostró el episodio de la interferencia, y que solo son nítidos cuando las gotas son pequeñas y de tamaño uniforme.",
"Y cuando la fuente es la luna en lugar del sol, el mismo cono hace un arco lunar, tan débil que el ojo suele leerlo como blanco, aunque una cámara con exposición larga encuentra los colores.",
"Así que el arcoíris nunca fue una cosa en el cielo.",
"El siguiente, el vidrio que dobla la luz a propósito: la sección de Óptica y Lentes."]]
IT = [
["Non c'è niente lassù nel cielo da toccare.",
"Un arcobaleno non è un oggetto e non ha un luogo: è luce del sole che è passata attraverso la pioggia ed è stata rimandata verso di te con un angolo esatto.",
"Due osservatori fianco a fianco vedono arcobaleni diversi, costruiti da gocce diverse.",
"Allontanati, e l'arco si muove con te; non puoi raggiungerlo, né passarci sotto, né vederlo di lato.",
"La pentola d'oro è impossibile per una ragione geometrica: l'arco non ha un'estremità al suolo, perché non è affatto al suolo.",
"Cartesio elaborò la forma dell'arco nel milleseicentotrentasette, tracciando raggi attraverso una fiala sferica d'acqua, e Newton aggiunse i colori dopo.",
"Tutto ciò che fa l'intero arco è contenuto nel viaggio di un singolo raggio attraverso una singola goccia, quindi facciamo quel viaggio lentamente.",
"Ogni goccia sul percorso rimanda la luce con lo stesso angolo, ed è quell'angolo condiviso — non una cosa nel cielo — a dipingere l'arco.",
"E la luce fa il trucco solo quando il sole è basso e dietro di te, e la pioggia cade davanti."],
["La luce del sole entra nella goccia.",
"Passando dall'aria all'acqua si piega — rifratta, come ha mostrato l'episodio sulla rifrazione — e la piega separa i colori, perché il blu si piega un po' più del rosso.",
"Il raggio ormai dispiegato attraversa la goccia fino alla sua parete posteriore, e parte di esso rimbalza dentro la goccia: una riflessione interna.",
"Il resto sfugge, perduto per l'arco, che è uno dei motivi per cui gli arcobaleni non sono più luminosi di quanto sono.",
"Il raggio sopravvissuto raggiunge la parete anteriore ed esce, piegandosi una seconda volta mentre lascia l'acqua, e la seconda piega allarga ulteriormente i colori.",
"Due rifrazioni e un rimbalzo: questo è l'intero viaggio, e ogni goccia di pioggia del rovescio lo offre.",
"Guarda l'angolo tra la luce del sole in arrivo e il raggio che esce verso il tuo occhio.",
"Per il rosso è di circa quarantadue gradi; per il violetto, circa quaranta.",
"La goccia non può mandare la luce dell'arco primario oltre, così la luce si accumula appena dentro quell'angolo limite e vi fa una banda luminosa.",
"L'angolo dipende dal colore, così la banda è dispiegata in bande: rosso sul bordo esterno a quarantadue gradi, violetto sul bordo interno a quaranta, e il resto ordinato in mezzo.",
"Le gocce fuori dagli angoli giusti mandano la loro luce dove non c'è nessuno."],
["Mettiti con le spalle al sole e guarda verso l'ombra della tua stessa testa.",
"Quel punto — il sole, la tua testa ed esso perfettamente allineati — è il punto antisolare, ed è il centro di tutto.",
"L'arco è un cerchio attorno a quel punto, disegnato a quarantadue gradi da esso, perché sono le gocce sedute su quel cono a rimandare la luce del sole nei tuoi occhi.",
"Da terra, il suolo stesso taglia il cerchio, e vedi solo la parte sopra l'orizzonte: un arco.",
"Da un aereo, con la pioggia sotto e il sole dietro, può apparire l'intero cerchio, un anello completo di colore senza estremità.",
"Più il sole è alto, più il punto antisolare affonda, e più piccolo è l'arco; una volta che il sole supera circa quarantadue gradi, l'arco primario non può formarsi affatto per un osservatore a terra.",
"Ecco perché gli arcobaleni appartengono alla mattina e al tardo pomeriggio, e perché la pioggia di mezzogiorno in estate ne dà raramente uno.",
"L'arco mantiene sempre la sua dimensione: quarantadue gradi, non importa quanto è lontana la pioggia, perché è fatto di angoli e non di cose.",
"Il tuo arcobaleno e quello del tuo amico sono letteralmente fatti di luce diversa, proveniente da gocce diverse.",
"Anche una fotocamera lo vede — le sue gocce sono le sue — sebbene non ci sia niente lì, nel senso in cui una montagna è lì.",
"Ciò che la fotocamera registra è reale: luce, che arriva in un motivo che la geometria garantisce.",
"L'arcobaleno è un evento che accade alla luce nel suo cammino verso un occhio, e ha bisogno di tutti e tre: il sole, la pioggia, e qualcuno in piedi al vertice del cono."],
["Alcuni raggi rimbalzano due volte dentro la goccia prima di uscire.",
"Ogni rimbalzo costa luce — una parte sfugge ogni volta — così il secondo viaggio è più debole, e il raggio esce con un angolo più ampio: circa cinquantuno gradi per il rosso, cinquantaquattro per il violetto.",
"Questo è l'arco secondario, che sta fuori dal primario con i suoi colori invertiti: rosso sul bordo interno questa volta, perché il secondo rimbalzo capovolge la banda.",
"Tra i due archi il cielo è visibilmente più scuro — la banda oscura di Alessandro, dal nome di Alessandro di Afrodisia, che la notò circa milleottocento anni fa.",
"Quasi nessuna luce di goccia di pioggia viene mandata in quella zona, perché le gocce mandano la loro luce nei due archi e quasi niente in mezzo.",
"A volte, tenui bande pastello bordano il bordo interno dell'arco primario — gli archi soprannumerari, dove la luce che viaggia come onde interferisce con se stessa, come ha mostrato l'episodio sull'interferenza, e che sono netti solo quando le gocce sono piccole e di dimensione uniforme.",
"E quando la sorgente è la luna invece del sole, lo stesso cono fa un arco lunare, così debole che l'occhio di solito lo legge come bianco, sebbene una fotocamera a lunga esposizione trovi i colori.",
"Quindi l'arcobaleno non è mai stato una cosa nel cielo.",
"Il prossimo, il vetro che piega la luce di proposito: la sezione Ottica e Lenti."]]
PT_BR = [
["Não há nada lá em cima no céu para tocar.",
"Um arco-íris não é um objeto e não tem lugar: é luz do sol que passou pela chuva e foi devolvida para você em um ângulo exato.",
"Dois observadores lado a lado veem arco-íris diferentes, construídos por gotas diferentes.",
"Afaste-se, e o arco se move com você; você não pode alcançá-lo, nem passar por baixo, nem vê-lo de lado.",
"O pote de ouro é impossível por uma razão geométrica: o arco não tem ponta no chão, porque ele não está no chão de jeito nenhum.",
"Descartes trabalhou a forma do arco em mil seiscentos e trinta e sete, traçando raios através de um frasco esférico de água, e Newton acrescentou as cores depois.",
"Tudo o que o arco inteiro faz está contido na viagem de um único raio através de uma única gota, então vamos fazer essa viagem devagar.",
"Cada gota no caminho devolve a luz no mesmo ângulo, e é esse ângulo compartilhado — não uma coisa no céu — que pinta o arco.",
"E a luz só faz o truque quando o sol está baixo e atrás de você, e a chuva cai na frente."],
["A luz do sol entra na gota.",
"Ao passar do ar para a água, ela se dobra — refratada, como o episódio sobre refração mostrou — e a dobra separa as cores, porque o azul se dobra um pouco mais que o vermelho.",
"O raio agora espalhado cruza a gota até sua parede traseira, e parte dele ricocheteia dentro da gota: uma reflexão interna.",
"O restante escapa, perdido para o arco, que é uma das razões pelas quais arco-íris não são mais brilhantes do que são.",
"O raio sobrevivente alcança a parede frontal e sai, dobrando-se uma segunda vez ao deixar a água, e a segunda dobra espalha as cores ainda mais.",
"Duas refrações e um ricochete: essa é a viagem inteira, e cada gota de chuva da pancada a oferece.",
"Veja o ângulo entre a luz do sol que chega e o raio que sai em direção ao seu olho.",
"Para o vermelho, é de cerca de quarenta e dois graus; para o violeta, cerca de quarenta.",
"A gota não pode enviar a luz do arco primário além disso, então a luz se amontoa logo dentro desse ângulo limite e forma ali uma faixa brilhante.",
"O ângulo depende da cor, então a faixa é espalhada em faixas: vermelho na borda externa a quarenta e dois graus, violeta na borda interna a quarenta, e o restante ordenado no meio.",
"Gotas fora dos ângulos certos enviam sua luz para onde ninguém está."],
["Fique de costas para o sol e olhe em direção à sombra da sua própria cabeça.",
"Esse ponto — o sol, sua cabeça e ele perfeitamente alinhados — é o ponto antissolar, e é o centro de tudo.",
"O arco é um círculo ao redor desse ponto, desenhado a quarenta e dois graus dele, porque são as gotas assentadas nesse cone que devolvem a luz do sol para os seus olhos.",
"Do chão, o próprio chão corta o círculo, e você vê apenas a parte acima do horizonte: um arco.",
"De um avião, com chuva abaixo e o sol atrás, o círculo inteiro pode aparecer, um anel completo de cor sem pontas.",
"Quanto mais alto o sol, mais o ponto antissolar afunda, e menor o arco; uma vez que o sol passe de cerca de quarenta e dois graus, o arco primário não pode se formar de jeito nenhum para um observador no chão.",
"É por isso que arco-íris pertencem à manhã e ao fim da tarde, e por que a chuva do meio-dia no verão raramente produz um.",
"O arco sempre mantém seu tamanho: quarenta e dois graus, não importa quão longe esteja a chuva, porque ele é feito de ângulos e não de coisas.",
"O seu arco-íris e o do seu amigo são literalmente feitos de luz diferente, vinda de gotas diferentes.",
"Uma câmera também o vê — as gotas dela são dela — embora não haja nada lá, no sentido em que uma montanha está lá.",
"O que a câmera registra é real: luz, chegando em um padrão que a geometria garante.",
"O arco-íris é um evento que acontece à luz no caminho para um olho, e ele precisa dos três: o sol, a chuva, e alguém em pé no vértice do cone."],
["Alguns raios ricocheteiam duas vezes dentro da gota antes de sair.",
"Cada ricochete custa luz — parte escapa a cada vez — então a segunda viagem é mais fraca, e o raio sai em um ângulo mais amplo: cerca de cinquenta e um graus para o vermelho, cinquenta e quatro para o violeta.",
"Esse é o arco secundário, fora do primário com suas cores invertidas: vermelho na borda interna desta vez, porque o segundo ricochete vira a faixa.",
"Entre os dois arcos o céu é visivelmente mais escuro — a faixa escura de Alexandre, em homenagem a Alexandre de Afrodisias, que a notou há cerca de mil e oitocentos anos.",
"Quase nenhuma luz de gota de chuva é enviada para essa zona, porque as gotas enviam sua luz para os dois arcos e quase nada no meio.",
"Às vezes, faixas pastel tênues bordejam a borda interna do arco primário — os arcos supernumerários, onde a luz viajando como ondas interfere consigo mesma, como o episódio sobre interferência mostrou, e que só são nítidos quando as gotas são pequenas e de tamanho uniforme.",
"E quando a fonte é a lua em vez do sol, o mesmo cone faz um arco lunar, tão fraco que o olho geralmente o lê como branco, embora uma câmera de longa exposição encontre as cores.",
"Então o arco-íris nunca foi uma coisa no céu.",
"O próximo, o vidro que dobra a luz de propósito: a seção Óptica e Lentes."]]
PT_PT = [
["Não há nada lá em cima no céu para tocar.",
"Um arco-íris não é um objeto e não tem lugar: é luz do sol que passou pela chuva e foi devolvida num ângulo exato.",
"Dois observadores lado a lado veem arco-íris diferentes, construídos por gotas diferentes.",
"Afaste-se, e o arco move-se consigo; não se pode alcançá-lo, nem passar por baixo, nem vê-lo de lado.",
"O pote de ouro é impossível por uma razão geométrica: o arco não tem ponta no chão, porque não está no chão de modo nenhum.",
"Descartes trabalhou a forma do arco em mil seiscentos e trinta e sete, traçando raios através de um frasco esférico de água, e Newton acrescentou as cores depois.",
"Tudo o que o arco inteiro faz está contido na viagem de um único raio através de uma única gota, pelo que vamos fazer essa viagem devagar.",
"Cada gota no caminho devolve a luz no mesmo ângulo, e é esse ângulo partilhado — não uma coisa no céu — que pinta o arco.",
"E a luz só faz o truque quando o sol está baixo, atrás de quem observa, e a chuva cai à frente."],
["A luz do sol entra na gota.",
"Ao passar do ar para a água, ela dobra-se — refratada, como o episódio sobre refração mostrou — e a dobra separa as cores, porque o azul se dobra um pouco mais do que o vermelho.",
"O raio agora espalhado cruza a gota até à sua parede traseira, e parte dele ricocheteia dentro da gota: uma reflexão interna.",
"O restante escapa, perdido para o arco, que é uma das razões pelas quais os arco-íris não são mais brilhantes do que são.",
"O raio sobrevivente alcança a parede frontal e sai, dobrando-se uma segunda vez ao deixar a água, e a segunda dobra espalha ainda mais as cores.",
"Duas refrações e um ricochete: essa é a viagem inteira, e cada gota de chuva da pancada a oferece.",
"Veja o ângulo entre a luz do sol que chega e o raio que sai em direção ao olho.",
"Para o vermelho, é de cerca de quarenta e dois graus; para o violeta, cerca de quarenta.",
"A gota não pode enviar a luz do arco primário além disso, pelo que a luz se amontoa logo dentro desse ângulo limite e forma ali uma faixa brilhante.",
"O ângulo depende da cor, pelo que a faixa se espalha em faixas: vermelho na borda externa a quarenta e dois graus, violeta na borda interna a quarenta, e o restante ordenado no meio.",
"As gotas fora dos ângulos certos enviam a sua luz para onde ninguém está."],
["Fique de costas para o sol e olhe em direção à sombra da sua própria cabeça.",
"Esse ponto — o sol, a sua cabeça e ele perfeitamente alinhados — é o ponto antissolar, e é o centro de tudo.",
"O arco é um círculo em torno desse ponto, desenhado a quarenta e dois graus dele, porque são as gotas assentes nesse cone que devolvem a luz do sol para os seus olhos.",
"Do chão, o próprio chão corta o círculo, e vê-se apenas a parte acima do horizonte: um arco.",
"De um avião, com chuva abaixo e o sol atrás, o círculo inteiro pode aparecer, um anel completo de cor sem pontas.",
"Quanto mais alto o sol, mais o ponto antissolar se afunda, e menor o arco; uma vez que o sol passe de cerca de quarenta e dois graus, o arco primário não se pode formar de modo nenhum para um observador no chão.",
"É por isso que os arco-íris pertencem à manhã e ao fim da tarde, e por que a chuva do meio-dia no verão raramente produz um.",
"O arco mantém sempre o seu tamanho: quarenta e dois graus, não importa quão longe esteja a chuva, porque ele é feito de ângulos e não de coisas.",
"O seu arco-íris e o do seu amigo são literalmente feitos de luz diferente, vinda de gotas diferentes.",
"Uma câmara também o vê — as gotas dela são dela — embora não haja nada lá, no sentido em que uma montanha está lá.",
"O que a câmara regista é real: luz, a chegar num padrão que a geometria garante.",
"O arco-íris é um evento que acontece à luz no caminho para um olho, e precisa dos três: o sol, a chuva, e alguém de pé no vértice do cone."],
["Alguns raios ricocheteiam duas vezes dentro da gota antes de sair.",
"Cada ricochete custa luz — parte escapa a cada vez — pelo que a segunda viagem é mais fraca, e o raio sai num ângulo mais amplo: cerca de cinquenta e um graus para o vermelho, cinquenta e quatro para o violeta.",
"Esse é o arco secundário, fora do primário com as suas cores invertidas: vermelho na borda interna desta vez, porque o segundo ricochete vira a faixa.",
"Entre os dois arcos o céu é visivelmente mais escuro — a faixa escura de Alexandre, em homenagem a Alexandre de Afrodisias, que a notou há cerca de mil e oitocentos anos.",
"Quase nenhuma luz de gota de chuva é enviada para essa zona, porque as gotas enviam a sua luz para os dois arcos e quase nada para o meio.",
"Às vezes, faixas pastel ténues bordejam a borda interna do arco primário — os arcos supernumerários, onde a luz, viajando como ondas, interfere consigo mesma, como o episódio sobre interferência mostrou, e que só são nítidos quando as gotas são pequenas e de tamanho uniforme.",
"E quando a fonte é a lua em vez do sol, o mesmo cone faz um arco lunar, tão fraco que o olho geralmente o lê como branco, embora uma câmara de longa exposição encontre as cores.",
"O arco-íris nunca foi, afinal, uma coisa no céu.",
"O próximo, o vidro que dobra a luz de propósito: a secção Óptica e Lentes."]]
ZH = [
["天空中没有什么东西可以触摸。",
"彩虹不是一个物体，也没有位置：它是阳光穿过雨水后，以一个精确的角度被送回你这里。",
"两个并肩站立的观察者看到的是不同的彩虹，由不同的水滴构成。",
"走开，彩虹会随你移动；你无法抵达它，无法从它下方穿过，也无法从侧面看它。",
"那罐金子在几何上是不可能的：彩虹在地面上没有终点，因为它根本不在地面上。",
"笛卡尔在一六三七年通过追踪光线穿过一个球形水瓶得出了彩虹的形状，牛顿随后加入了颜色。",
"整道彩虹所做的一切，都包含在一条光线穿过一颗水滴的旅程之中，所以让我们慢慢走完这趟旅程。",
"路径上的每一颗水滴都以相同的角度送回光，正是那个共同的角度——而不是天空中的某个东西——绘出了这道弧。",
"而光只有在太阳低悬、位于你身后、雨落在前方时，才会施展这个把戏。"],
["阳光进入水滴。",
"当它从空气进入水中时会弯折——折射，正如折射一集所展示的——而弯折将颜色分开，因为蓝光比红光多弯折一点。",
"如今已展开的光线穿过水滴到达其后壁，其中一部分在水滴内部反弹回来：一次内反射。",
"其余的光逸出，对彩虹来说就此失去，这也是彩虹并不比现在更亮的原因之一。",
"幸存的光线到达前壁并射出，在离开水时第二次弯折，第二次弯折将颜色进一步分开。",
"两次折射和一次反弹：这就是完整的旅程，每一场阵雨中的每一颗雨滴都提供这样一次旅程。",
"看进入的阳光与射向你眼睛的光线之间的角度。",
"对于红光，它约为四十二度；对于紫光，约为四十度。",
"水滴无法把主虹的光送得更远，所以光在那个极限角度的内侧堆积起来，在那里形成一条明亮的带。",
"角度取决于颜色，所以这条带被摊开成条带：红光在外缘的四十二度处，紫光在内缘的四十度处，其余颜色有序地排列在中间。",
"角度不对的水滴会把它们的光送到无人站立的地方。"],
["背对太阳站立，看向你自己头影的方向。",
"那个点——太阳、你的头和它完美地排成一线——就是对日点，它是一切的中心。",
"这道弧是以那个点为圆心、在距它四十二度处画出的一个圆，因为正是坐在那个圆锥上的水滴把阳光送回你的眼睛。",
"从地面看，地面本身切断了这个圆，你只能看到地平线以上的部分：一条弧。",
"从飞机上看，雨在下方，太阳在身后，整个圆可以出现，一个没有端点的完整彩色圆环。",
"太阳越高，对日点沉得越深，弧就越小；一旦太阳高于大约四十二度，主虹对地面观察者来说就完全无法形成。",
"这就是为什么彩虹属于清晨和傍晚，为什么夏日正午的雨很少带来彩虹。",
"这道弧始终保持它的大小：四十二度，无论雨有多远，因为它由角度构成，而不是由物体构成。",
"你和你朋友的彩虹在字面上由不同的光构成，来自不同的水滴。",
"相机也能看到它——它的水滴属于它自己——尽管那里什么都没有，不像山那样实在地存在于那里。",
"相机记录下的是真实的：光，以一种几何学所保证的图案到达。",
"彩虹是光在前往眼睛的途中发生的一个事件，它需要三者齐备：太阳、雨，以及一个站在圆锥顶点的人。"],
["有些光线在射出之前在水滴内部反弹两次。",
"每一次反弹都要付出光的代价——每次都有一部分逸出——所以第二次旅程更微弱，光线以更宽的角度射出：红光约为五十一度，紫光为五十四度。",
"那就是副虹，位于主虹之外，颜色顺序相反：这次红光在内缘，因为第二次反弹将色带翻转了过来。",
"在两道虹之间，天空明显更暗——亚历山大的暗带，得名于阿佛洛狄西亚的亚历山大，他在大约一千八百年前注意到了它。",
"几乎没有雨滴的光被送进那个区域，因为水滴把光送进两道虹，而中间几乎什么都不送。",
"有时，淡淡的粉彩条带会镶嵌在主虹的内缘——过虹，当光以波的形式传播并与自身发生干涉时形成，正如干涉一集所展示的，而且只有当水滴小且大小均匀时它们才清晰。",
"当光源是月亮而不是太阳时，同样的圆锥造出一道月虹，微弱到眼睛通常把它看成白色，尽管长曝光的相机能找到颜色。",
"所以彩虹从来都不是天空中的一个东西。",
"接下来，是故意弯折光的玻璃：光学与透镜一节。"]]
PA = [
["ਅਸਮਾਨ ਵਿੱਚ ਛੂਹਣ ਲਈ ਕੁਝ ਨਹੀਂ ਹੈ।",
"ਇੱਕ ਸਤਰੰਗੀ ਪੀਂਘ ਕੋਈ ਵਸਤੂ ਨਹੀਂ ਹੈ ਅਤੇ ਇਸ ਦੀ ਕੋਈ ਥਾਂ ਨਹੀਂ ਹੈ: ਇਹ ਸੂਰਜ ਦੀ ਰੋਸ਼ਨੀ ਹੈ ਜੋ ਮੀਂਹ ਵਿੱਚੋਂ ਲੰਘ ਕੇ ਇੱਕ ਸਹੀ ਕੋਣ 'ਤੇ ਤੁਹਾਡੇ ਵੱਲ ਵਾਪਸ ਭੇਜੀ ਗਈ ਹੈ।",
"ਦੋ ਨਿਰੀਖਕ ਨਾਲੋ-ਨਾਲ ਖੜ੍ਹੇ ਵੱਖ-ਵੱਖ ਸਤਰੰਗੀ ਪੀਂਘਾਂ ਦੇਖਦੇ ਹਨ, ਵੱਖ-ਵੱਖ ਬੂੰਦਾਂ ਨਾਲ ਬਣੀਆਂ।",
"ਦੂਰ ਚਲੇ ਜਾਓ, ਅਤੇ ਕਮਾਨ ਤੁਹਾਡੇ ਨਾਲ ਹਿੱਲਦੀ ਹੈ; ਤੁਸੀਂ ਇਸ ਤੱਕ ਪਹੁੰਚ ਨਹੀਂ ਸਕਦੇ, ਨਾ ਇਸ ਦੇ ਹੇਠੋਂ ਲੰਘ ਸਕਦੇ ਹੋ, ਨਾ ਹੀ ਇਸ ਨੂੰ ਪਾਸੇ ਤੋਂ ਦੇਖ ਸਕਦੇ ਹੋ।",
"ਸੋਨੇ ਦਾ ਘੜਾ ਇੱਕ ਜਿਓਮੈਟਰੀ ਕਾਰਨ ਕਰਕੇ ਅਸੰਭਵ ਹੈ: ਕਮਾਨ ਦਾ ਜ਼ਮੀਨ 'ਤੇ ਕੋਈ ਸਿਰਾ ਨਹੀਂ ਹੈ, ਕਿਉਂਕਿ ਇਹ ਜ਼ਮੀਨ 'ਤੇ ਹੈ ਹੀ ਨਹੀਂ।",
"ਡੇਕਾਰਤ ਨੇ ਸੋਲ੍ਹਾਂ ਸੌ ਸੈਂਤੀ ਵਿੱਚ ਇੱਕ ਗੋਲਾਕਾਰ ਪਾਣੀ ਦੇ ਫਲਾਸਕ ਵਿੱਚੋਂ ਕਿਰਨਾਂ ਦਾ ਪਿੱਛਾ ਕਰਕੇ ਕਮਾਨ ਦੀ ਸ਼ਕਲ ਤਿਆਰ ਕੀਤੀ, ਅਤੇ ਨਿਊਟਨ ਨੇ ਬਾਅਦ ਵਿੱਚ ਰੰਗ ਸ਼ਾਮਲ ਕੀਤੇ।",
"ਸਾਰੀ ਕਮਾਨ ਜੋ ਕੁਝ ਕਰਦੀ ਹੈ ਉਹ ਇੱਕ ਇਕੱਲੀ ਬੂੰਦ ਵਿੱਚੋਂ ਇੱਕ ਇਕੱਲੀ ਕਿਰਨ ਦੀ ਯਾਤਰਾ ਵਿੱਚ ਸ਼ਾਮਲ ਹੈ, ਇਸ ਲਈ ਆਓ ਉਹ ਯਾਤਰਾ ਹੌਲੀ-ਹੌਲੀ ਕਰੀਏ।",
"ਰਸਤੇ ਵਿੱਚ ਹਰ ਬੂੰਦ ਰੋਸ਼ਨੀ ਨੂੰ ਉਸੇ ਕੋਣ 'ਤੇ ਵਾਪਸ ਭੇਜਦੀ ਹੈ, ਅਤੇ ਇਹੀ ਸਾਂਝਾ ਕੋਣ — ਅਸਮਾਨ ਵਿੱਚ ਕੋਈ ਚੀਜ਼ ਨਹੀਂ — ਕਮਾਨ ਨੂੰ ਪੇਂਟ ਕਰਦਾ ਹੈ।",
"ਅਤੇ ਰੋਸ਼ਨੀ ਇਹ ਚਾਲ ਸਿਰਫ਼ ਉਦੋਂ ਕਰਦੀ ਹੈ ਜਦੋਂ ਸੂਰਜ ਨੀਵਾਂ ਅਤੇ ਤੁਹਾਡੇ ਪਿੱਛੇ ਹੋਵੇ, ਅਤੇ ਮੀਂਹ ਸਾਹਮਣੇ ਪੈ ਰਿਹਾ ਹੋਵੇ।"],
["ਸੂਰਜ ਦੀ ਰੋਸ਼ਨੀ ਬੂੰਦ ਵਿੱਚ ਦਾਖਲ ਹੁੰਦੀ ਹੈ।",
"ਜਿਵੇਂ ਹੀ ਇਹ ਹਵਾ ਤੋਂ ਪਾਣੀ ਵਿੱਚ ਜਾਂਦੀ ਹੈ ਇਹ ਮੁੜਦੀ ਹੈ — ਅਪਵਰਤਿਤ, ਜਿਵੇਂ ਅਪਵਰਤਨ ਵਾਲੇ ਐਪੀਸੋਡ ਨੇ ਦਿਖਾਇਆ ਸੀ — ਅਤੇ ਮੋੜ ਰੰਗਾਂ ਨੂੰ ਵੱਖ ਕਰ ਦਿੰਦਾ ਹੈ, ਕਿਉਂਕਿ ਨੀਲਾ ਲਾਲ ਨਾਲੋਂ ਥੋੜ੍ਹਾ ਵੱਧ ਮੁੜਦਾ ਹੈ।",
"ਹੁਣ ਫੈਲੀ ਹੋਈ ਕਿਰਨ ਬੂੰਦ ਨੂੰ ਪਾਰ ਕਰਕੇ ਇਸ ਦੀ ਪਿਛਲੀ ਕੰਧ ਤੱਕ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਇਸ ਦਾ ਕੁਝ ਹਿੱਸਾ ਬੂੰਦ ਦੇ ਅੰਦਰ ਵਾਪਸ ਉਛਲਦਾ ਹੈ: ਇੱਕ ਅੰਦਰੂਨੀ ਪ੍ਰਤੀਬਿੰਬ।",
"ਬਾਕੀ ਬਚ ਨਿਕਲਦਾ ਹੈ, ਕਮਾਨ ਲਈ ਗੁਆਚ ਜਾਂਦਾ ਹੈ, ਜੋ ਇੱਕ ਕਾਰਨ ਹੈ ਕਿ ਸਤਰੰਗੀ ਪੀਂਘਾਂ ਇਸ ਤੋਂ ਵੱਧ ਚਮਕਦਾਰ ਨਹੀਂ ਹੁੰਦੀਆਂ।",
"ਬਚੀ ਹੋਈ ਕਿਰਨ ਅਗਲੀ ਕੰਧ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ ਅਤੇ ਬਾਹਰ ਨਿਕਲਦੀ ਹੈ, ਪਾਣੀ ਛੱਡਦੇ ਸਮੇਂ ਦੂਜੀ ਵਾਰ ਮੁੜਦੀ ਹੈ, ਅਤੇ ਦੂਜਾ ਮੋੜ ਰੰਗਾਂ ਨੂੰ ਹੋਰ ਫੈਲਾ ਦਿੰਦਾ ਹੈ।",
"ਦੋ ਅਪਵਰਤਨ ਅਤੇ ਇੱਕ ਉਛਾਲ: ਇਹੀ ਪੂਰੀ ਯਾਤਰਾ ਹੈ, ਅਤੇ ਬਰਸਾਤ ਦੀ ਹਰ ਮੀਂਹ ਦੀ ਬੂੰਦ ਇਸ ਦੀ ਪੇਸ਼ਕਸ਼ ਕਰਦੀ ਹੈ।",
"ਆਉਣ ਵਾਲੀ ਸੂਰਜ ਦੀ ਰੋਸ਼ਨੀ ਅਤੇ ਤੁਹਾਡੀ ਅੱਖ ਵੱਲ ਬਾਹਰ ਨਿਕਲਣ ਵਾਲੀ ਕਿਰਨ ਵਿਚਕਾਰਲੇ ਕੋਣ ਨੂੰ ਦੇਖੋ।",
"ਲਾਲ ਲਈ ਇਹ ਲਗਭਗ ਬਤਾਲੀ ਡਿਗਰੀ ਹੈ; ਬੈਂਗਣੀ ਲਈ, ਲਗਭਗ ਚਾਲੀ।",
"ਬੂੰਦ ਪ੍ਰਾਇਮਰੀ ਕਮਾਨ ਦੀ ਰੋਸ਼ਨੀ ਨੂੰ ਇਸ ਤੋਂ ਅੱਗੇ ਨਹੀਂ ਭੇਜ ਸਕਦੀ, ਇਸ ਲਈ ਰੋਸ਼ਨੀ ਉਸ ਸੀਮਾ ਕੋਣ ਦੇ ਬਿਲਕੁਲ ਅੰਦਰ ਢੇਰ ਹੋ ਜਾਂਦੀ ਹੈ ਅਤੇ ਉੱਥੇ ਇੱਕ ਚਮਕਦਾਰ ਪੱਟੀ ਬਣਾਉਂਦੀ ਹੈ।",
"ਕੋਣ ਰੰਗ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਪੱਟੀ ਪੱਟੀਆਂ ਵਿੱਚ ਫੈਲ ਜਾਂਦੀ ਹੈ: ਬਤਾਲੀ ਡਿਗਰੀ 'ਤੇ ਬਾਹਰੀ ਕਿਨਾਰੇ 'ਤੇ ਲਾਲ, ਚਾਲੀ 'ਤੇ ਅੰਦਰੂਨੀ ਕਿਨਾਰੇ 'ਤੇ ਬੈਂਗਣੀ, ਅਤੇ ਬਾਕੀ ਵਿਚਕਾਰ ਕ੍ਰਮਬੱਧ।",
"ਸਹੀ ਕੋਣਾਂ ਤੋਂ ਬਾਹਰ ਦੀਆਂ ਬੂੰਦਾਂ ਆਪਣੀ ਰੋਸ਼ਨੀ ਉੱਥੇ ਭੇਜਦੀਆਂ ਹਨ ਜਿੱਥੇ ਕੋਈ ਖੜ੍ਹਾ ਨਹੀਂ ਹੁੰਦਾ।"],
["ਸੂਰਜ ਵੱਲ ਪਿੱਠ ਕਰਕੇ ਖੜ੍ਹੇ ਹੋਵੋ ਅਤੇ ਆਪਣੇ ਖੁਦ ਦੇ ਸਿਰ ਦੇ ਪਰਛਾਵੇਂ ਵੱਲ ਦੇਖੋ।",
"ਉਹ ਬਿੰਦੂ — ਸੂਰਜ, ਤੁਹਾਡਾ ਸਿਰ ਅਤੇ ਇਹ ਬਿਲਕੁਲ ਇੱਕ ਲਾਈਨ ਵਿੱਚ — ਵਿਰੋਧੀ-ਸੂਰਜੀ ਬਿੰਦੂ ਹੈ, ਅਤੇ ਇਹ ਹਰ ਚੀਜ਼ ਦਾ ਕੇਂਦਰ ਹੈ।",
"ਕਮਾਨ ਉਸ ਬਿੰਦੂ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਇੱਕ ਚੱਕਰ ਹੈ, ਇਸ ਤੋਂ ਬਤਾਲੀ ਡਿਗਰੀ 'ਤੇ ਖਿੱਚਿਆ ਗਿਆ, ਕਿਉਂਕਿ ਉਸ ਕੋਨ 'ਤੇ ਬੈਠੀਆਂ ਬੂੰਦਾਂ ਹੀ ਸੂਰਜ ਦੀ ਰੋਸ਼ਨੀ ਨੂੰ ਤੁਹਾਡੀਆਂ ਅੱਖਾਂ ਵਿੱਚ ਵਾਪਸ ਭੇਜਦੀਆਂ ਹਨ।",
"ਜ਼ਮੀਨ ਤੋਂ, ਜ਼ਮੀਨ ਖੁਦ ਚੱਕਰ ਨੂੰ ਕੱਟ ਦਿੰਦੀ ਹੈ, ਅਤੇ ਤੁਸੀਂ ਸਿਰਫ਼ ਹੋਰਾਈਜ਼ਨ ਤੋਂ ਉੱਪਰਲਾ ਹਿੱਸਾ ਦੇਖਦੇ ਹੋ: ਇੱਕ ਕਮਾਨ।",
"ਇੱਕ ਹਵਾਈ ਜਹਾਜ਼ ਤੋਂ, ਹੇਠਾਂ ਮੀਂਹ ਅਤੇ ਪਿੱਛੇ ਸੂਰਜ ਹੋਣ 'ਤੇ, ਪੂਰਾ ਚੱਕਰ ਦਿਖਾਈ ਦੇ ਸਕਦਾ ਹੈ, ਰੰਗ ਦਾ ਇੱਕ ਪੂਰਾ ਛੱਲਾ ਜਿਸ ਦਾ ਕੋਈ ਸਿਰਾ ਨਹੀਂ।",
"ਸੂਰਜ ਜਿੰਨਾ ਉੱਚਾ ਹੁੰਦਾ ਹੈ, ਵਿਰੋਧੀ-ਸੂਰਜੀ ਬਿੰਦੂ ਓਨਾ ਡੂੰਘਾ ਡੁੱਬਦਾ ਹੈ, ਅਤੇ ਕਮਾਨ ਓਨੀ ਛੋਟੀ ਹੁੰਦੀ ਹੈ; ਇੱਕ ਵਾਰ ਜਦੋਂ ਸੂਰਜ ਲਗਭਗ ਬਤਾਲੀ ਡਿਗਰੀ ਤੋਂ ਉੱਚਾ ਹੋ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਜ਼ਮੀਨ 'ਤੇ ਖੜ੍ਹੇ ਨਿਰੀਖਕ ਲਈ ਪ੍ਰਾਇਮਰੀ ਕਮਾਨ ਬਿਲਕੁਲ ਬਣ ਹੀ ਨਹੀਂ ਸਕਦੀ।",
"ਇਸੇ ਲਈ ਸਤਰੰਗੀ ਪੀਂਘਾਂ ਸਵੇਰ ਅਤੇ ਦੇਰ ਦੁਪਹਿਰ ਦੀਆਂ ਹੁੰਦੀਆਂ ਹਨ, ਅਤੇ ਇਸੇ ਲਈ ਗਰਮੀਆਂ ਵਿੱਚ ਦੁਪਹਿਰ ਦਾ ਮੀਂਹ ਘੱਟ ਹੀ ਇੱਕ ਦਿੰਦਾ ਹੈ।",
"ਕਮਾਨ ਹਮੇਸ਼ਾ ਆਪਣਾ ਆਕਾਰ ਬਰਕਰਾਰ ਰੱਖਦੀ ਹੈ: ਬਤਾਲੀ ਡਿਗਰੀ, ਇਸ ਗੱਲ ਦੀ ਪਰਵਾਹ ਕੀਤੇ ਬਿਨਾਂ ਕਿ ਮੀਂਹ ਕਿੰਨੀ ਦੂਰ ਹੈ, ਕਿਉਂਕਿ ਇਹ ਕੋਣਾਂ ਦੀ ਬਣੀ ਹੈ, ਚੀਜ਼ਾਂ ਦੀ ਨਹੀਂ।",
"ਤੁਹਾਡੀ ਸਤਰੰਗੀ ਪੀਂਘ ਅਤੇ ਤੁਹਾਡੇ ਦੋਸਤ ਦੀ ਸ਼ਾਬਦਿਕ ਤੌਰ 'ਤੇ ਵੱਖਰੀ ਰੋਸ਼ਨੀ ਦੀ ਬਣੀ ਹੈ, ਵੱਖ-ਵੱਖ ਬੂੰਦਾਂ ਤੋਂ ਆਈ।",
"ਇੱਕ ਕੈਮਰਾ ਵੀ ਇਸ ਨੂੰ ਦੇਖਦਾ ਹੈ — ਇਸ ਦੀਆਂ ਬੂੰਦਾਂ ਇਸ ਦੀਆਂ ਆਪਣੀਆਂ ਹਨ — ਹਾਲਾਂਕਿ ਉੱਥੇ ਕੁਝ ਨਹੀਂ ਹੈ, ਉਸ ਅਰਥ ਵਿੱਚ ਜਿਸ ਵਿੱਚ ਇੱਕ ਪਹਾੜ ਉੱਥੇ ਹੁੰਦਾ ਹੈ।",
"ਕੈਮਰਾ ਜੋ ਰਿਕਾਰਡ ਕਰਦਾ ਹੈ ਉਹ ਅਸਲੀ ਹੈ: ਰੋਸ਼ਨੀ, ਇੱਕ ਪੈਟਰਨ ਵਿੱਚ ਪਹੁੰਚਦੀ ਹੋਈ ਜਿਸ ਦੀ ਜਿਓਮੈਟਰੀ ਗਰੰਟੀ ਦਿੰਦੀ ਹੈ।",
"ਸਤਰੰਗੀ ਪੀਂਘ ਇੱਕ ਘਟਨਾ ਹੈ ਜੋ ਰੋਸ਼ਨੀ ਨਾਲ ਅੱਖ ਦੇ ਰਸਤੇ ਵਿੱਚ ਵਾਪਰਦੀ ਹੈ, ਅਤੇ ਇਸ ਨੂੰ ਤਿੰਨਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ: ਸੂਰਜ, ਮੀਂਹ, ਅਤੇ ਕੋਨ ਦੇ ਸਿਖਰ 'ਤੇ ਖੜ੍ਹਾ ਕੋਈ।"],
["ਕੁਝ ਕਿਰਨਾਂ ਬਾਹਰ ਨਿਕਲਣ ਤੋਂ ਪਹਿਲਾਂ ਬੂੰਦ ਦੇ ਅੰਦਰ ਦੋ ਵਾਰ ਉਛਲਦੀਆਂ ਹਨ।",
"ਹਰ ਉਛਾਲ ਰੋਸ਼ਨੀ ਦੀ ਕੀਮਤ ਲੈਂਦਾ ਹੈ — ਹਰ ਵਾਰ ਕੁਝ ਬਚ ਨਿਕਲਦੀ ਹੈ — ਇਸ ਲਈ ਦੂਜੀ ਯਾਤਰਾ ਕਮਜ਼ੋਰ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਕਿਰਨ ਇੱਕ ਵਿਸ਼ਾਲ ਕੋਣ 'ਤੇ ਬਾਹਰ ਨਿਕਲਦੀ ਹੈ: ਲਾਲ ਲਈ ਲਗਭਗ ਇਕਵੰਜਾ ਡਿਗਰੀ, ਬੈਂਗਣੀ ਲਈ ਚੁਵੰਜਾ।",
"ਇਹ ਸੈਕੰਡਰੀ ਕਮਾਨ ਹੈ, ਪ੍ਰਾਇਮਰੀ ਦੇ ਬਾਹਰ ਖੜ੍ਹੀ ਇਸ ਦੇ ਉਲਟੇ ਰੰਗਾਂ ਨਾਲ: ਇਸ ਵਾਰ ਅੰਦਰੂਨੀ ਕਿਨਾਰੇ 'ਤੇ ਲਾਲ, ਕਿਉਂਕਿ ਦੂਜਾ ਉਛਾਲ ਪੱਟੀ ਨੂੰ ਉਲਟਾ ਦਿੰਦਾ ਹੈ।",
"ਦੋਵਾਂ ਕਮਾਨਾਂ ਵਿਚਕਾਰ ਅਸਮਾਨ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ ਗੂੜ੍ਹਾ ਹੁੰਦਾ ਹੈ — ਅਲੈਗਜ਼ੈਂਡਰ ਦੀ ਹਨੇਰੀ ਪੱਟੀ, ਜਿਸ ਦਾ ਨਾਂ ਅਫ੍ਰੋਡੀਸੀਆਸ ਦੇ ਅਲੈਗਜ਼ੈਂਡਰ 'ਤੇ ਰੱਖਿਆ ਗਿਆ ਹੈ, ਜਿਸ ਨੇ ਲਗਭਗ ਅਠਾਰਾਂ ਸੌ ਸਾਲ ਪਹਿਲਾਂ ਇਸ ਨੂੰ ਦੇਖਿਆ ਸੀ।",
"ਮੀਂਹ ਦੀ ਬੂੰਦ ਦੀ ਲਗਭਗ ਕੋਈ ਰੋਸ਼ਨੀ ਉਸ ਜ਼ੋਨ ਵਿੱਚ ਨਹੀਂ ਭੇਜੀ ਜਾਂਦੀ, ਕਿਉਂਕਿ ਬੂੰਦਾਂ ਆਪਣੀ ਰੋਸ਼ਨੀ ਦੋਵਾਂ ਕਮਾਨਾਂ ਵਿੱਚ ਭੇਜਦੀਆਂ ਹਨ ਅਤੇ ਵਿਚਕਾਰ ਲਗਭਗ ਕੁਝ ਨਹੀਂ।",
"ਕਦੇ-ਕਦੇ, ਪਤਲੀਆਂ ਪੇਸਟਲ ਪੱਟੀਆਂ ਪ੍ਰਾਇਮਰੀ ਕਮਾਨ ਦੇ ਅੰਦਰੂਨੀ ਕਿਨਾਰੇ ਨੂੰ ਘੇਰਦੀਆਂ ਹਨ — ਸੁਪਰਨਿਊਮਰਰੀ ਕਮਾਨਾਂ, ਜਿੱਥੇ ਤਰੰਗਾਂ ਵਜੋਂ ਯਾਤਰਾ ਕਰਦੀ ਰੋਸ਼ਨੀ ਆਪਣੇ ਆਪ ਨਾਲ ਦਖਲ ਦਿੰਦੀ ਹੈ, ਜਿਵੇਂ ਦਖਲਅੰਦਾਜ਼ੀ ਵਾਲੇ ਐਪੀਸੋਡ ਨੇ ਦਿਖਾਇਆ ਸੀ, ਅਤੇ ਜੋ ਸਿਰਫ਼ ਉਦੋਂ ਤਿੱਖੀਆਂ ਹੁੰਦੀਆਂ ਹਨ ਜਦੋਂ ਬੂੰਦਾਂ ਛੋਟੀਆਂ ਅਤੇ ਇੱਕਸਾਰ ਆਕਾਰ ਦੀਆਂ ਹੋਣ।",
"ਅਤੇ ਜਦੋਂ ਸਰੋਤ ਸੂਰਜ ਦੀ ਬਜਾਏ ਚੰਦ ਹੁੰਦਾ ਹੈ, ਉਹੀ ਕੋਨ ਇੱਕ ਚੰਦ-ਕਮਾਨ ਬਣਾਉਂਦਾ ਹੈ, ਇੰਨੀ ਕਮਜ਼ੋਰ ਕਿ ਅੱਖ ਆਮ ਤੌਰ 'ਤੇ ਇਸ ਨੂੰ ਚਿੱਟਾ ਪੜ੍ਹਦੀ ਹੈ, ਹਾਲਾਂਕਿ ਲੰਬੀ-ਐਕਸਪੋਜ਼ਰ ਵਾਲਾ ਕੈਮਰਾ ਰੰਗ ਲੱਭ ਲੈਂਦਾ ਹੈ।",
"ਇਸ ਲਈ ਸਤਰੰਗੀ ਪੀਂਘ ਕਦੇ ਵੀ ਅਸਮਾਨ ਵਿੱਚ ਕੋਈ ਚੀਜ਼ ਨਹੀਂ ਸੀ।",
"ਅਗਲਾ, ਉਹ ਕੱਚ ਜੋ ਜਾਣ-ਬੁੱਝ ਕੇ ਰੋਸ਼ਨੀ ਨੂੰ ਮੋੜਦਾ ਹੈ: ਆਪਟਿਕਸ ਅਤੇ ਲੈਂਸ ਭਾਗ।"]]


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
        with open(os.path.join(SUBS, f"rainbow.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "rainbow.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "A Rainbow Is Not a Thing",
              2: "Inside One Raindrop",
              3: "The Forty-Two-Degree Cone",
              4: "The Second Bow"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Rainbow? ({NAMES[lang]})",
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
