"""Subtitles for the What is Mipmapping? episode — What is Mipmapping?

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

Outputs: subtitles/mipmapping.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/mipmapping.en.studio.srt (English, pre-shifted by the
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




FR = [["En mille neuf cent quatre-vingt-trois, un chercheur nommé Lance Williams a publié un article intitulé Pyramidal Parametrics, et a donné au filtrage de texture la structure qu'il utilise encore.", 'Son idée : ne rangez pas une seule texture.', 'Rangez une pyramide.', "Les niveaux s'appellent des mips, du latin multum in parvo — beaucoup en peu.", 'Le niveau zéro est la texture elle-même, en pleine taille.', "Le niveau un est la même image à moitié de largeur et moitié de hauteur, chacun de ses texels étant la moyenne d'un bloc de deux par deux du niveau supérieur.", "Le niveau deux la réduit encore de moitié, et ainsi de suite : une texture de deux cent cinquante-six texels passe par deux cent cinquante-six, cent vingt-huit, soixante-quatre, trente-deux, seize, huit, quatre, deux — et se termine par un seul texel contenant la moyenne de l'image entière.", 'Chaque niveau est préfiltré : la moyenne est faite une fois, quand la texture est créée, et non par pixel à chaque image.', "Le résumé de l'article lui-même le qualifie de géométrie de préfiltrage et d'échantillonnage — une façon de régler la question de la texture à chaque échelle à l'avance, avant même que la première image soit dessinée.", "La promesse de Williams pour la pyramide était précisément l'échec que nous avons laissé derrière : préfiltrez la texture, et une surface lointaine a quelque chose d'honnête à échantillonner."],
    ["Un deuxième jeu d'images semble coûteux, et l'arithmétique est plus douce qu'elle n'en a l'air.", 'Chaque niveau contient le quart des texels du niveau supérieur — la moitié dans chaque direction.', "Additionnez tout l'escalier : un quart, plus un seizième, plus un soixante-quatrième, rétrécissant à jamais, et la somme se fixe à exactement un tiers.", 'Une texture mipmapée coûte un tiers de mémoire de plus que la texture nue — trente-trois pour cent, le chiffre cité partout où la technique est enseignée — et en échange, chaque taille à laquelle la texture sera jamais dessinée existe déjà, pré-moyennée.', "Sur l'exemple des deux cent cinquante-six, huit copies plus petites accompagnent l'original, et ensemble elles ne coûtent toujours que ce tiers supplémentaire.", 'Les niveaux sont habituellement générés automatiquement quand une texture est téléversée, par moyennes successives, bien que des générateurs plus sophistiqués existent, et la différence compte pour les contenus exigeants.', "Et le texel unique au sommet n'est pas une entrée de plaisanterie : une texture vue d'assez loin est, correctement, sa propre couleur moyenne, et la pyramide garde simplement cette couleur prête."],
    ["Au moment de l'échantillonnage, le matériel choisit le niveau où un texel vaut environ un pixel — le niveau dont la taille de texel correspond à l'empreinte que ce pixel couvre sur la surface.", "Il peut le savoir, parce qu'il surveille les coordonnées de texture : la vitesse à laquelle elles changent d'un pixel d'écran au suivant est exactement la quantité de texture que chaque pixel enjambe.", "Un changement rapide signifie une réduction profonde et un petit niveau ; un changement lent garde l'échantillon près du niveau zéro.", "Mettons des chiffres : une texture de deux cent cinquante-six texels dessinée dans un morceau d'écran de quarante par quarante est servie par le niveau trente-deux par trente-deux, légèrement grossi — ou par un mélange des niveaux soixante-quatre et trente-deux, un raffinement qui aura le prochain épisode.", "De toute façon, les texels qu'un pixel touche restent peu nombreux et fixes, là où une réduction sans aide aurait pu en exiger soixante-cinq mille.", 'Le choix est fait par pixel, silencieusement, des millions de fois par image : deux pixels côte à côte sur un sol incliné peuvent légitimement lire des niveaux différents, et ils le font.', 'Le deuxième gain est plus discret : les pixels voisins vont désormais chercher des texels voisins dans un seul petit niveau, donc le cache fonctionne comme les caches aiment fonctionner.', "La pyramide est autant une organisation de la mémoire qu'une astuce d'image."],
    ['Avec les mipmaps, le sol lointain cesse de scintiller : chaque pixel lit une texture pré-moyennée à sa propre échelle, donc la couleur reste immobile quand la caméra bouge.', 'Mais la pyramide échange le vieil artefact contre un plus subtil.', 'Les niveaux sont discrets — un escalier, pas une rampe — tandis que la distance est continue.', "Marchez vers un sol texturé et la surface traverse, l'une après l'autre, les profondeurs où le matériel passe d'un niveau au suivant.", "À chaque passage, la netteté saute d'un cran : la texture est soudain un cran plus douce, partout le long d'une ligne traversant le sol, à la même distance de vous.", "Échantillonnez dans chaque niveau selon les façons construites jusqu'ici dans cette section — le plus proche, ou bilinéaire — et ces sauts apparaissent comme des bandes visibles, une par niveau, défilant dans la scène quand vous bougez.", "C'est pire exactement là où la pyramide devrait briller : le long sol, la route, le mur qui fuit en perspective — les surfaces qui traversent chaque niveau dans une seule vue portent une bande par niveau, comme les courbes de niveau d'une carte.", 'Le scintillement a disparu.', 'À sa place se tient une couture avec une adresse régulière.', 'Estomper cette couture demande une interpolation de plus — cette fois, entre les niveaux eux-mêmes.']]

ES = [['En mil novecientos ochenta y tres, un investigador llamado Lance Williams publicó un artículo titulado Pyramidal Parametrics, y dio al filtrado de texturas la estructura que aún usa.', 'Su idea: no guardes una sola textura.', 'Guarda una pirámide.', 'Los niveles se llaman mips, del latín multum in parvo: mucho en poco.', 'El nivel cero es la textura misma, a tamaño completo.', 'El nivel uno es la misma imagen a mitad de ancho y mitad de alto, y cada uno de sus téxeles es el promedio de un bloque de dos por dos del nivel superior.', 'El nivel dos lo reduce a la mitad otra vez, y así sucesivamente: una textura de doscientos cincuenta y seis téxeles pasa por doscientos cincuenta y seis, ciento veintiocho, sesenta y cuatro, treinta y dos, dieciséis, ocho, cuatro, dos, y termina en un solo téxel que contiene el promedio de la imagen entera.', 'Cada nivel está prefiltrado: el promedio se hace una vez, cuando se crea la textura, no por píxel en cada fotograma.', 'El propio resumen del artículo lo llama una geometría de prefiltrado y muestreo: una forma de resolver la cuestión de la textura en cada escala por adelantado, antes de que se dibuje el primer fotograma.', 'La promesa de Williams para la pirámide era precisamente el fracaso que dejamos atrás: prefiltra la textura, y una superficie distante tendrá algo honesto que muestrear.'],
    ['Un segundo conjunto de imágenes suena caro, y la aritmética es más amable de lo que suena.', 'Cada nivel contiene una cuarta parte de los téxeles del nivel superior: la mitad en cada dirección.', 'Suma toda la escalera: un cuarto, más un dieciseisavo, más un sesentaicuatroavo, encogiendo para siempre, y la suma se asienta en exactamente un tercio.', 'Una textura con mipmaps cuesta un tercio más de memoria que la textura desnuda —treinta y tres por ciento, la cifra citada dondequiera que se enseña la técnica— y a cambio, cada tamaño al que la textura se dibujará ya existe, prepromediado.', 'En el ejemplo de doscientos cincuenta y seis, ocho copias más pequeñas acompañan al original, y juntas siguen costando solo ese tercio extra.', 'Los niveles suelen generarse automáticamente cuando se sube una textura, por promedios sucesivos, aunque existen generadores más sofisticados, y la diferencia importa para el contenido exigente.', 'Y el único téxel de la cima no es una entrada de broma: una textura vista desde suficientemente lejos es, correctamente, su propio color promedio, y la pirámide simplemente mantiene ese color listo.'],
    ['En el momento del muestreo, el hardware elige el nivel donde un téxel es aproximadamente un píxel: el nivel cuyo tamaño de téxel coincide con la huella que este píxel cubre sobre la superficie.', 'Puede saberlo porque vigila las coordenadas de textura: la rapidez con la que cambian de un píxel de pantalla al siguiente es exactamente cuánta textura abarca cada píxel.', 'Un cambio rápido significa minificación profunda y un nivel pequeño; un cambio lento mantiene la muestra cerca del nivel cero.', 'Ponle números: una textura de doscientos cincuenta y seis téxeles dibujada en un parche de pantalla de cuarenta por cuarenta la sirve el nivel de treinta y dos por treinta y dos, ligeramente magnificado, o una mezcla de los niveles sesenta y cuatro y treinta y dos, un refinamiento que tendrá el próximo episodio.', 'De cualquier modo, los téxeles que toca un píxel se mantienen pocos y fijos, donde la minificación sin ayuda podría haber necesitado los sesenta y cinco mil.', 'La elección se hace por píxel, en silencio, millones de veces por fotograma: dos píxeles lado a lado en un suelo inclinado pueden leer legítimamente niveles diferentes, y lo hacen.', 'La segunda ventaja es más silenciosa: los píxeles vecinos ahora leen téxeles vecinos de un solo nivel pequeño, así que la caché funciona como a las cachés les gusta funcionar.', 'La pirámide es tanto una disposición de memoria como un truco de imagen.'],
    ['Con mipmaps, el suelo distante deja de brillar: cada píxel lee una textura prepromediada a su propia escala, así que el color se mantiene quieto cuando la cámara se mueve.', 'Pero la pirámide cambia el viejo artefacto por uno más sutil.', 'Los niveles son discretos —una escalera, no una rampa— mientras que la distancia es continua.', 'Camina hacia un suelo texturizado y la superficie cruza, una tras otra, las profundidades donde el hardware entrega de un nivel al siguiente.', 'En cada entrega, la nitidez da un paso: la textura es de repente un peldaño más suave, en todas partes a lo largo de una línea que cruza el suelo, a la misma distancia de ti.', 'Muestrea dentro de cada nivel de las maneras construidas hasta ahora en esta sección —el más cercano, o bilineal— y esos pasos se muestran como bandas visibles, una por nivel, marchando por la escena cuando te mueves.', 'Es peor exactamente donde la pirámide debería brillar: el suelo largo, la carretera, la pared que retrocede en perspectiva; las superficies que cruzan cada nivel en una sola vista llevan una banda por nivel, como curvas de nivel en un mapa.', 'El brillo se ha ido.', 'En su lugar hay una costura con una dirección regular.', 'Difuminar esa costura requiere una interpolación más: esta vez, entre los propios niveles.']]

IT = [['Nel mille novecento ottantatré, un ricercatore di nome Lance Williams pubblicò un articolo intitolato Pyramidal Parametrics, e diede al filtraggio delle texture la struttura che usa ancora.', 'La sua idea: non conservare una sola texture.', 'Conserva una piramide.', 'I livelli si chiamano mip, dal latino multum in parvo — molto in poco.', 'Il livello zero è la texture stessa, a dimensione intera.', 'Il livello uno è la stessa immagine a metà larghezza e metà altezza, e ciascuno dei suoi texel è la media di un blocco due per due del livello superiore.', "Il livello due la dimezza ancora, e così via: una texture da duecentocinquantasei texel passa per duecentocinquantasei, centoventotto, sessantaquattro, trentadue, sedici, otto, quattro, due — e finisce in un singolo texel che contiene la media dell'intera immagine.", 'Ogni livello è prefiltrato: la media viene fatta una volta, quando la texture viene creata, non per pixel a ogni fotogramma.', "Il riassunto dell'articolo stesso la chiama una geometria di prefiltraggio e campionamento — un modo di risolvere la questione della texture a ogni scala in anticipo, prima che il primo fotogramma venga mai disegnato.", 'La promessa di Williams per la piramide era precisamente il fallimento che ci siamo lasciati alle spalle: prefiltra la texture, e una superficie distante avrà qualcosa di onesto da campionare.'],
    ["Un secondo insieme di immagini sembra costoso, e l'aritmetica è più gentile di quanto sembri.", 'Ogni livello contiene un quarto dei texel di quello sopra — la metà in ogni direzione.', "Somma l'intera scala: un quarto, più un sedicesimo, più un sessantaquattresimo, restringendosi per sempre, e la somma si assesta a esattamente un terzo.", 'Una texture con mip costa un terzo di memoria in più della texture nuda — trentatré per cento, la cifra citata ovunque la tecnica venga insegnata — e in cambio, ogni dimensione a cui la texture sarà mai disegnata esiste già, pre-mediata.', "Sull'esempio dei duecentocinquantasei, otto copie più piccole accompagnano l'originale, e insieme costano ancora solo quel terzo in più.", 'I livelli sono di solito generati automaticamente quando una texture viene caricata, per medie successive, anche se esistono generatori più sofisticati, e la differenza conta per i contenuti esigenti.', 'E il singolo texel in cima non è una voce da scherzo: una texture vista da abbastanza lontano è, correttamente, il suo stesso colore medio, e la piramide tiene semplicemente quel colore pronto.'],
    ["Al momento del campionamento, l'hardware sceglie il livello in cui un texel vale circa un pixel — il livello la cui dimensione di texel corrisponde all'impronta che questo pixel copre sulla superficie.", 'Può saperlo, perché osserva le coordinate della texture: la velocità con cui cambiano da un pixel dello schermo al successivo è esattamente quanta texture ogni pixel attraversa.', 'Un cambiamento rapido significa riduzione profonda e un livello piccolo; un cambiamento lento mantiene il campione vicino al livello zero.', 'Mettiamoci i numeri: una texture da duecentocinquantasei texel disegnata in una zona di schermo di quaranta per quaranta è servita dal livello trentadue per trentadue, leggermente ingrandito — o da una miscela dei livelli sessantaquattro e trentadue, un raffinamento che avrà il prossimo episodio.', 'In ogni caso, i texel che un pixel tocca restano pochi e fissi, dove la riduzione senza aiuto avrebbe potuto richiederli tutti e sessantacinquemila.', 'La scelta viene fatta per pixel, in silenzio, milioni di volte per fotogramma: due pixel affiancati su un pavimento inclinato possono legittimamente leggere livelli diversi, e lo fanno.', 'Il secondo vantaggio è più silenzioso: i pixel vicini ora leggono texel vicini da un unico piccolo livello, così la cache funziona come le cache amano funzionare.', "La piramide è tanto una disposizione della memoria quanto un trucco d'immagine."],
    ['Con le mip, il pavimento distante smette di scintillare: ogni pixel legge una texture pre-mediata alla sua scala, così il colore resta fermo quando la camera si muove.', 'Ma la piramide scambia il vecchio artefatto con uno più sottile.', 'I livelli sono discreti — una scala, non una rampa — mentre la distanza è continua.', "Cammina verso un pavimento texturizzato e la superficie attraversa, una dopo l'altra, le profondità in cui l'hardware passa da un livello al successivo.", 'A ogni passaggio, la nitidezza fa un passo: la texture è improvvisamente un gradino più morbida, ovunque lungo una linea che attraversa il pavimento, alla stessa distanza da te.', 'Campiona dentro ogni livello nei modi costruiti finora in questa sezione — il più vicino, o bilineare — e quei passi si mostrano come bande visibili, una per livello, che marciano nella scena quando ti muovi.', 'È peggio esattamente dove la piramide dovrebbe brillare: il lungo pavimento, la strada, il muro che arretra in prospettiva — le superfici che attraversano ogni livello in una sola vista portano una banda per livello, come le curve di livello di una mappa.', 'Lo scintillio è sparito.', 'Al suo posto sta una cucitura con un indirizzo regolare.', "Sfumare quella cucitura richiede un'interpolazione in più — questa volta, tra i livelli stessi."]]

PT_BR = [['Em mil novecentos e oitenta e três, um pesquisador chamado Lance Williams publicou um artigo chamado Pyramidal Parametrics, e deu à filtragem de texturas a estrutura que ela ainda usa.', 'A ideia dele: não guarde uma única textura.', 'Guarde uma pirâmide.', 'Os níveis se chamam mips, do latim multum in parvo — muito em pouco.', 'O nível zero é a própria textura, em tamanho total.', 'O nível um é a mesma imagem com metade da largura e metade da altura, e cada um dos seus texels é a média de um bloco de dois por dois do nível acima.', 'O nível dois reduz pela metade de novo, e assim por diante: uma textura de duzentos e cinquenta e seis texels passa por duzentos e cinquenta e seis, cento e vinte e oito, sessenta e quatro, trinta e dois, dezesseis, oito, quatro, dois — e termina num único texel com a média da imagem inteira.', 'Cada nível é pré-filtrado: a média é feita uma vez, quando a textura é criada, não por pixel a cada quadro.', 'O próprio resumo do artigo chama isso de geometria de pré-filtragem e amostragem — um jeito de resolver a questão da textura em cada escala com antecedência, antes de o primeiro quadro ser desenhado.', 'A promessa de Williams para a pirâmide era precisamente a falha que deixamos para trás: pré-filtre a textura, e uma superfície distante terá algo honesto para amostrar.'],
    ['Um segundo conjunto de imagens soa caro, e a aritmética é mais gentil do que soa.', 'Cada nível guarda um quarto dos texels do nível acima — metade em cada direção.', 'Some a escada inteira: um quarto, mais um dezesseis avos, mais um sessenta e quatro avos, encolhendo para sempre, e a soma se fixa em exatamente um terço.', 'Uma textura com mipmaps custa um terço a mais de memória do que a textura pura — trinta e três por cento, o número citado onde quer que a técnica seja ensinada — e, em troca, cada tamanho em que a textura será desenhada já existe, pré-mediado.', 'No exemplo dos duzentos e cinquenta e seis, oito cópias menores acompanham o original, e juntas elas ainda custam apenas aquele terço extra.', 'Os níveis costumam ser gerados automaticamente quando uma textura é enviada, por médias sucessivas, embora existam geradores mais sofisticados, e a diferença importa para conteúdo exigente.', 'E o único texel no topo não é uma entrada de brincadeira: uma textura vista de longe o bastante é, corretamente, a sua própria cor média, e a pirâmide simplesmente mantém essa cor pronta.'],
    ['Na hora da amostragem, o hardware escolhe o nível em que um texel é mais ou menos um pixel — o nível cujo tamanho de texel combina com a pegada que este pixel cobre na superfície.', 'Ele consegue saber porque observa as coordenadas de textura: a rapidez com que elas mudam de um pixel da tela para o próximo é exatamente quanta textura cada pixel atravessa.', 'Mudança rápida significa redução profunda e um nível pequeno; mudança lenta mantém a amostra perto do nível zero.', 'Coloque números: uma textura de duzentos e cinquenta e seis texels desenhada num pedaço de tela de quarenta por quarenta é servida pelo nível de trinta e dois por trinta e dois, levemente ampliado — ou por uma mistura dos níveis sessenta e quatro e trinta e dois, um refinamento que ganha o próximo episódio.', 'De qualquer forma, os texels que um pixel toca continuam poucos e fixos, onde a redução sem ajuda poderia ter precisado de todos os sessenta e cinco mil.', 'A escolha é feita por pixel, silenciosamente, milhões de vezes por quadro: dois pixels lado a lado num piso inclinado podem legitimamente ler níveis diferentes, e leem.', 'O segundo ganho é mais silencioso: pixels vizinhos agora buscam texels vizinhos de um único nível pequeno, então o cache funciona do jeito que caches gostam de funcionar.', 'A pirâmide é tanto um arranjo de memória quanto um truque de imagem.'],
    ['Com mipmaps, o piso distante para de cintilar: cada pixel lê uma textura pré-mediada na sua própria escala, então a cor fica parada quando a câmera se move.', 'Mas a pirâmide troca o artefato antigo por um mais sutil.', 'Os níveis são discretos — uma escada, não uma rampa — enquanto a distância é contínua.', 'Caminhe em direção a um piso texturizado e a superfície cruza, uma após a outra, as profundidades em que o hardware passa de um nível para o próximo.', 'A cada passagem, a nitidez dá um passo: a textura fica de repente um degrau mais suave, em toda parte ao longo de uma linha que cruza o piso, à mesma distância de você.', 'Amostre dentro de cada nível dos jeitos construídos até aqui nesta seção — o mais próximo, ou bilinear — e esses passos aparecem como faixas visíveis, uma por nível, marchando pela cena quando você se move.', 'É pior exatamente onde a pirâmide deveria brilhar: o piso longo, a estrada, a parede recuando em perspectiva — as superfícies que cruzam cada nível numa única vista carregam uma faixa por nível, como curvas de nível num mapa.', 'O cintilamento sumiu.', 'No lugar dele está uma costura com um endereço regular.', 'Desfazer essa costura com uma mistura exige mais uma interpolação — desta vez, entre os próprios níveis.']]

PT_PT = [['Em mil novecentos e oitenta e três, um investigador chamado Lance Williams publicou um artigo chamado Pyramidal Parametrics, e deu à filtragem de texturas a estrutura que ela ainda usa.', 'A ideia dele: não guarde uma única textura.', 'Guarde uma pirâmide.', 'Os níveis chamam-se mips, do latim multum in parvo — muito em pouco.', 'O nível zero é a própria textura, em tamanho total.', 'O nível um é a mesma imagem com metade da largura e metade da altura, e cada um dos seus texels é a média de um bloco de dois por dois do nível acima.', 'O nível dois reduz para metade outra vez, e assim sucessivamente: uma textura de duzentos e cinquenta e seis texels passa por duzentos e cinquenta e seis, cento e vinte e oito, sessenta e quatro, trinta e dois, dezasseis, oito, quatro, dois — e termina num único texel com a média da imagem inteira.', 'Cada nível é pré-filtrado: a média é feita uma vez, quando a textura é criada, não por píxel em cada fotograma.', 'O próprio resumo do artigo chama-lhe uma geometria de pré-filtragem e amostragem — uma forma de resolver a questão da textura em cada escala antecipadamente, antes de o primeiro fotograma ser desenhado.', 'A promessa de Williams para a pirâmide era precisamente a falha que deixámos para trás: pré-filtre a textura, e uma superfície distante terá algo honesto para amostrar.'],
    ['Um segundo conjunto de imagens soa caro, e a aritmética é mais gentil do que soa.', 'Cada nível guarda um quarto dos texels do nível acima — metade em cada direção.', 'Some a escada inteira: um quarto, mais um dezasseis avos, mais um sessenta e quatro avos, a encolher para sempre, e a soma fixa-se em exatamente um terço.', 'Uma textura com mipmaps custa um terço mais de memória do que a textura nua — trinta e três por cento, o valor citado onde quer que a técnica seja ensinada — e, em troca, cada tamanho em que a textura será desenhada já existe, pré-mediado.', 'No exemplo dos duzentos e cinquenta e seis, oito cópias mais pequenas acompanham o original, e juntas ainda custam apenas aquele terço extra.', 'Os níveis são habitualmente gerados automaticamente quando uma textura é carregada, por médias sucessivas, embora existam geradores mais sofisticados, e a diferença importa para conteúdo exigente.', 'E o único texel no topo não é uma entrada de brincadeira: uma textura vista de suficientemente longe é, corretamente, a sua própria cor média, e a pirâmide simplesmente mantém essa cor pronta.'],
    ['Na altura da amostragem, o hardware escolhe o nível em que um texel é cerca de um píxel — o nível cujo tamanho de texel corresponde à pegada que este píxel cobre na superfície.', 'Ele consegue saber porque observa as coordenadas de textura: a rapidez com que mudam de um píxel do ecrã para o seguinte é exatamente quanta textura cada píxel atravessa.', 'Mudança rápida significa redução profunda e um nível pequeno; mudança lenta mantém a amostra perto do nível zero.', 'Ponha números: uma textura de duzentos e cinquenta e seis texels desenhada num pedaço de ecrã de quarenta por quarenta é servida pelo nível de trinta e dois por trinta e dois, ligeiramente ampliado — ou por uma mistura dos níveis sessenta e quatro e trinta e dois, um refinamento que ganha o próximo episódio.', 'De qualquer forma, os texels que um píxel toca mantêm-se poucos e fixos, onde a redução sem ajuda poderia ter precisado de todos os sessenta e cinco mil.', 'A escolha é feita por píxel, silenciosamente, milhões de vezes por fotograma: dois píxeles lado a lado num pavimento inclinado podem legitimamente ler níveis diferentes, e leem.', 'O segundo ganho é mais silencioso: os píxeles vizinhos agora vão buscar texels vizinhos de um único nível pequeno, pelo que a cache funciona como as caches gostam de funcionar.', 'A pirâmide é tanto uma disposição de memória como um truque de imagem.'],
    ['Com mipmaps, o pavimento distante deixa de cintilar: cada píxel lê uma textura pré-mediada na sua própria escala, pelo que a cor fica parada quando a câmara se move.', 'Mas a pirâmide troca o artefacto antigo por um mais subtil.', 'Os níveis são discretos — uma escada, não uma rampa — enquanto a distância é contínua.', 'Caminhe em direção a um pavimento texturizado e a superfície cruza, uma após outra, as profundidades em que o hardware passa de um nível para o próximo.', 'A cada passagem, a nitidez dá um passo: a textura fica de repente um degrau mais suave, em toda a parte ao longo de uma linha que cruza o pavimento, à mesma distância de si.', 'Amostre dentro de cada nível das formas construídas até aqui nesta secção — o mais próximo, ou bilinear — e esses passos mostram-se como faixas visíveis, uma por nível, a marchar pela cena quando se move.', 'É pior exatamente onde a pirâmide deveria brilhar: o pavimento longo, a estrada, a parede a recuar em perspetiva — as superfícies que cruzam cada nível numa única vista carregam uma faixa por nível, como curvas de nível num mapa.', 'O cintilamento desapareceu.', 'No seu lugar está uma costura com um endereço regular.', 'Esbater essa costura exige mais uma interpolação — desta vez, entre os próprios níveis.']]

ZH = [['一九八三年，一位名叫兰斯·威廉姆斯的研究者发表了一篇名为《金字塔参数化》的论文，为纹理过滤给出了它沿用至今的结构。', '他的想法是：不要只存一张纹理。', '存一座金字塔。', '这些层级叫做 mip，来自拉丁语 multum in parvo——以小容多。', '第零层就是纹理本身，全尺寸。', '第一层是同一张图，宽度和高度各减半，它的每个纹素都是上一层一个二乘二块的平均。', '第二层再减半，如此下去：一张二百五十六纹素的纹理依次经过二百五十六、一百二十八、六十四、三十二、十六、八、四、二——最后归于一个纹素，装着整张图的平均。', '每一层都是预过滤的：平均在纹理制作时做一次，而不是每像素每帧地做。', '论文自己的摘要称之为一种预过滤与采样的几何——一种在第一帧被画出之前，就预先在每个尺度上解决纹理问题的方法。', '威廉姆斯对金字塔的承诺，恰恰是我们留在身后的那个失败：预过滤纹理，遥远的表面就有诚实的东西可采样。'],
    ['第二套图听起来很贵，而算术比听起来仁慈。', '每一层的纹素数是上一层的四分之一——每个方向各减半。', '把整个楼梯加起来：四分之一，加十六分之一，加六十四分之一，永远缩小下去，总和恰好稳定在三分之一。', '一张带 mip 的纹理比裸纹理多花三分之一的内存——百分之三十三，这个数字在教授这项技术的任何地方都被引用——作为交换，纹理将被画出的每个尺寸都已存在，都已预先平均好。', '在二百五十六的例子里，八个较小的副本陪伴着原件，而它们合起来仍然只多花那三分之一。', '这些层级通常在纹理上传时通过连续平均自动生成，尽管存在更精细的生成器，而差异对挑剔的内容很重要。', '顶上那个单独的纹素也不是玩笑条目：从足够远处看，一张纹理正确的样子就是它自己的平均颜色，而金字塔只是把那个颜色备好。'],
    ['采样时，硬件选择纹素约等于一个像素的层级——其纹素大小与这个像素在表面上覆盖的足迹相匹配的层级。', '它能知道，是因为它监视着纹理坐标：它们从一个屏幕像素到下一个像素变化的速度，恰恰是每个像素跨越多少纹理。', '变化快意味着深度缩小和一个小层级；变化慢使样本保持在第零层附近。', '给出数字：一张二百五十六纹素的纹理被画进一块四十乘四十的屏幕区域，由三十二乘三十二层级提供服务，略微放大——或者由六十四和三十二层级的混合提供，这个精化将在下一集出现。', '无论如何，一个像素触及的纹素保持少而固定，而无助的缩小本可能需要全部六万五千个。', '这个选择按像素、静默地、每帧数百万次地做出：在倾斜地板上并排的两个像素可以合理地读取不同的层级，而且它们确实这样做。', '第二个收益更安静：相邻像素现在从一个小层级中取相邻纹素，所以缓存以缓存喜欢的方式工作。', '金字塔既是一种内存布局，也是一种图像技巧。'],
    ['有了 mip，遥远的地板不再闪烁：每个像素以自己的尺度读取一张预先平均好的纹理，所以当相机移动时颜色保持静止。', '但金字塔把旧伪影换成了一个更微妙的。', '层级是离散的——是楼梯，不是斜坡——而距离是连续的。', '朝一张有纹理的地板走去，表面依次穿过硬件从一个层级交接到下一个层级的那些深度。', '在每次交接处，锐度跳一档：纹理突然柔和了一档，在穿过地板的一条线上的每一处，离你的距离都相同。', '按本节迄今构建的方式在每层内采样——最近的，或双线性的——这些台阶就显示为可见的条带，每层一条，当你移动时穿过场景行进。', '最糟糕的恰恰是金字塔本应闪耀之处：长长的地板、道路、在透视中退去的墙——在单一视图中穿过每个层级的表面，每层带一条条带，像地图上的等高线。', '闪烁消失了。', '取而代之的是一条有固定地址的接缝。', '把那条接缝混合掉需要再做一次插值——这一次，在层级之间。']]

PA = [['ਉਨੀ ਸੌ ਤਿਰਾਸੀ ਵਿੱਚ, ਲਾਂਸ ਵਿਲੀਅਮਜ਼ ਨਾਂ ਦੇ ਇੱਕ ਖੋਜਕਰਤਾ ਨੇ ਪਿਰਾਮਿਡਲ ਪੈਰਾਮੈਟ੍ਰਿਕਸ ਨਾਂ ਦਾ ਇੱਕ ਪੇਪਰ ਪ੍ਰਕਾਸ਼ਤ ਕੀਤਾ, ਅਤੇ ਟੈਕਸਚਰ ਫਿਲਟਰਿੰਗ ਨੂੰ ਉਹ ਢਾਂਚਾ ਦਿੱਤਾ ਜੋ ਇਹ ਅਜੇ ਵੀ ਵਰਤਦੀ ਹੈ।', 'ਉਸਦਾ ਵਿਚਾਰ: ਇੱਕ ਟੈਕਸਚਰ ਨਾ ਰੱਖੋ।', 'ਇੱਕ ਪਿਰਾਮਿਡ ਰੱਖੋ।', 'ਪੱਧਰਾਂ ਨੂੰ ਮਿਪ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਲਾਤੀਨੀ ਮੁਲਟਮ ਇਨ ਪਾਰਵੋ ਤੋਂ — ਥੋੜ੍ਹੇ ਵਿੱਚ ਬਹੁਤ।', 'ਪੱਧਰ ਜ਼ੀਰੋ ਟੈਕਸਚਰ ਆਪ ਹੈ, ਪੂਰੇ ਆਕਾਰ ਵਿੱਚ।', "ਪੱਧਰ ਇੱਕ ਉਹੀ ਤਸਵੀਰ ਹੈ ਅੱਧੀ ਚੌੜਾਈ ਅਤੇ ਅੱਧੀ ਉਚਾਈ 'ਤੇ, ਅਤੇ ਉਸਦਾ ਹਰ ਟੈਕਸਲ ਉੱਪਰਲੇ ਪੱਧਰ ਦੇ ਦੋ-ਗੁਣਾ-ਦੋ ਬਲਾਕ ਦਾ ਔਸਤ ਹੈ।", "ਪੱਧਰ ਦੋ ਇਸਨੂੰ ਫਿਰ ਅੱਧਾ ਕਰ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਇਸੇ ਤਰ੍ਹਾਂ ਅੱਗੇ: ਦੋ ਸੌ ਛਪੰਜਾ ਟੈਕਸਲਾਂ ਵਾਲਾ ਟੈਕਸਚਰ ਦੋ ਸੌ ਛਪੰਜਾ, ਇੱਕ ਸੌ ਅਠਾਈ, ਚੌਂਹਠ, ਬੱਤੀ, ਸੋਲਾਂ, ਅੱਠ, ਚਾਰ, ਦੋ ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ — ਅਤੇ ਇੱਕੋ ਟੈਕਸਲ 'ਤੇ ਖ਼ਤਮ ਹੁੰਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਪੂਰੀ ਤਸਵੀਰ ਦਾ ਔਸਤ ਹੈ।", 'ਹਰ ਪੱਧਰ ਪਹਿਲਾਂ-ਤੋਂ-ਫਿਲਟਰ ਕੀਤਾ ਹੁੰਦਾ ਹੈ: ਔਸਤ ਇੱਕ ਵਾਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਜਦੋਂ ਟੈਕਸਚਰ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ, ਨਾ ਕਿ ਹਰ ਪਿਕਸਲ ਹਰ ਫਰੇਮ ਵਿੱਚ।', "ਪੇਪਰ ਦਾ ਆਪਣਾ ਸਾਰ ਇਸਨੂੰ ਇੱਕ ਪ੍ਰੀਫਿਲਟਰਿੰਗ ਅਤੇ ਸੈਂਪਲਿੰਗ ਜਿਓਮੈਟਰੀ ਕਹਿੰਦਾ ਹੈ — ਪਹਿਲਾ ਫਰੇਮ ਕਦੇ ਖਿੱਚੇ ਜਾਣ ਤੋਂ ਪਹਿਲਾਂ, ਹਰ ਪੈਮਾਨੇ 'ਤੇ ਟੈਕਸਚਰ ਸਵਾਲ ਨੂੰ ਪਹਿਲਾਂ ਤੋਂ ਸੁਲਝਾਉਣ ਦਾ ਇੱਕ ਤਰੀਕਾ।", 'ਪਿਰਾਮਿਡ ਲਈ ਵਿਲੀਅਮਜ਼ ਦਾ ਵਾਅਦਾ ਬਿਲਕੁਲ ਉਹੀ ਅਸਫਲਤਾ ਸੀ ਜੋ ਅਸੀਂ ਪਿੱਛੇ ਛੱਡੀ: ਟੈਕਸਚਰ ਨੂੰ ਪ੍ਰੀਫਿਲਟਰ ਕਰੋ, ਅਤੇ ਦੂਰ ਦੀ ਸਤ੍ਹਾ ਕੋਲ ਸੈਂਪਲ ਕਰਨ ਲਈ ਕੁਝ ਇਮਾਨਦਾਰ ਹੋਵੇਗਾ।'],
    ['ਤਸਵੀਰਾਂ ਦਾ ਦੂਜਾ ਸੈੱਟ ਮਹਿੰਗਾ ਲੱਗਦਾ ਹੈ, ਅਤੇ ਹਿਸਾਬ ਸੁਣਨ ਨਾਲੋਂ ਦਿਆਲੂ ਹੈ।', 'ਹਰ ਪੱਧਰ ਉੱਪਰਲੇ ਪੱਧਰ ਦੇ ਟੈਕਸਲਾਂ ਦਾ ਇੱਕ ਚੌਥਾਈ ਰੱਖਦਾ ਹੈ — ਹਰ ਦਿਸ਼ਾ ਵਿੱਚ ਅੱਧਾ।', "ਪੂਰੀ ਪੌੜੀ ਨੂੰ ਜੋੜੋ: ਇੱਕ ਚੌਥਾਈ, ਜੋੜ ਇੱਕ ਸੋਲਵਾਂ, ਜੋੜ ਇੱਕ ਚੌਂਹਠਵਾਂ, ਹਮੇਸ਼ਾ ਸੁੰਗੜਦਾ ਹੋਇਆ, ਅਤੇ ਜੋੜ ਬਿਲਕੁਲ ਇੱਕ ਤਿਹਾਈ 'ਤੇ ਟਿਕ ਜਾਂਦਾ ਹੈ।", "ਮਿਪਮੈਪ ਕੀਤਾ ਟੈਕਸਚਰ ਨੰਗੇ ਟੈਕਸਚਰ ਨਾਲੋਂ ਇੱਕ ਤਿਹਾਈ ਵੱਧ ਮੈਮੋਰੀ ਖਰਚਦਾ ਹੈ — ਤੇਤੀ ਫੀਸਦੀ, ਉਹ ਅੰਕੜਾ ਜੋ ਹਰ ਥਾਂ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ ਜਿੱਥੇ ਇਹ ਤਕਨੀਕ ਸਿਖਾਈ ਜਾਂਦੀ ਹੈ — ਅਤੇ ਬਦਲੇ ਵਿੱਚ, ਹਰ ਆਕਾਰ ਜਿਸ 'ਤੇ ਟੈਕਸਚਰ ਕਦੇ ਖਿੱਚਿਆ ਜਾਵੇਗਾ, ਪਹਿਲਾਂ ਹੀ ਮੌਜੂਦ ਹੈ, ਪਹਿਲਾਂ-ਤੋਂ-ਔਸਤ ਕੀਤਾ ਹੋਇਆ।", "ਦੋ ਸੌ ਛਪੰਜਾ ਵਾਲੀ ਉਦਾਹਰਨ 'ਤੇ, ਅੱਠ ਛੋਟੀਆਂ ਕਾਪੀਆਂ ਮੂਲ ਦੇ ਨਾਲ ਚਲਦੀਆਂ ਹਨ, ਅਤੇ ਇਕੱਠੀਆਂ ਉਹ ਅਜੇ ਵੀ ਸਿਰਫ਼ ਉਹ ਵਾਧੂ ਤਿਹਾਈ ਹੀ ਖਰਚਦੀਆਂ ਹਨ।", "ਪੱਧਰ ਆਮ ਤੌਰ 'ਤੇ ਆਪਣੇ ਆਪ ਬਣ ਜਾਂਦੇ ਹਨ ਜਦੋਂ ਕੋਈ ਟੈਕਸਚਰ ਅਪਲੋਡ ਹੁੰਦਾ ਹੈ, ਲਗਾਤਾਰ ਔਸਤਾਂ ਰਾਹੀਂ, ਹਾਲਾਂਕਿ ਵਧੇਰੇ ਸੂਝਵਾਨ ਜਨਰੇਟਰ ਮੌਜੂਦ ਹਨ, ਅਤੇ ਇਹ ਫਰਕ ਚੁਣਵੀਂ ਸਮੱਗਰੀ ਲਈ ਮਹੱਤਵਪੂਰਨ ਹੈ।", "ਅਤੇ ਸਿਖਰ 'ਤੇ ਇੱਕੋ ਟੈਕਸਲ ਕੋਈ ਮਜ਼ਾਕ ਵਾਲੀ ਐਂਟਰੀ ਨਹੀਂ ਹੈ: ਕਾਫ਼ੀ ਦੂਰੋਂ ਵੇਖਿਆ ਟੈਕਸਚਰ, ਸਹੀ ਤੌਰ 'ਤੇ, ਆਪਣਾ ਔਸਤ ਰੰਗ ਹੀ ਹੈ, ਅਤੇ ਪਿਰਾਮਿਡ ਬਸ ਉਸ ਰੰਗ ਨੂੰ ਤਿਆਰ ਰੱਖਦੀ ਹੈ।"],
    ["ਸੈਂਪਲਿੰਗ ਸਮੇਂ ਹਾਰਡਵੇਅਰ ਉਹ ਪੱਧਰ ਚੁਣਦਾ ਹੈ ਜਿੱਥੇ ਇੱਕ ਟੈਕਸਲ ਲਗਭਗ ਇੱਕ ਪਿਕਸਲ ਹੈ — ਉਹ ਪੱਧਰ ਜਿਸਦਾ ਟੈਕਸਲ ਆਕਾਰ ਉਸ ਪੈਰਾਂ ਦੇ ਨਿਸ਼ਾਨ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਹੈ ਜੋ ਇਹ ਪਿਕਸਲ ਸਤ੍ਹਾ 'ਤੇ ਢੱਕਦਾ ਹੈ।", 'ਇਹ ਦੱਸ ਸਕਦਾ ਹੈ, ਕਿਉਂਕਿ ਇਹ ਟੈਕਸਚਰ ਕੋਆਰਡੀਨੇਟਾਂ ਨੂੰ ਵੇਖਦਾ ਹੈ: ਉਹ ਇੱਕ ਸਕ੍ਰੀਨ ਪਿਕਸਲ ਤੋਂ ਅਗਲੇ ਤੱਕ ਕਿੰਨੀ ਤੇਜ਼ੀ ਨਾਲ ਬਦਲਦੇ ਹਨ, ਬਿਲਕੁਲ ਓਨਾ ਹੀ ਹੈ ਜਿੰਨਾ ਟੈਕਸਚਰ ਹਰ ਪਿਕਸਲ ਪਾਰ ਕਰਦਾ ਹੈ।', 'ਤੇਜ਼ ਬਦਲਾਅ ਦਾ ਮਤਲਬ ਹੈ ਡੂੰਘਾ ਸੁੰਗਾੜਨਾ ਅਤੇ ਇੱਕ ਛੋਟਾ ਪੱਧਰ; ਹੌਲੀ ਬਦਲਾਅ ਸੈਂਪਲ ਨੂੰ ਪੱਧਰ ਜ਼ੀਰੋ ਦੇ ਨੇੜੇ ਰੱਖਦਾ ਹੈ।', "ਇਸ 'ਤੇ ਅੰਕੜੇ ਪਾਓ: ਚਾਲੀ-ਗੁਣਾ-ਚਾਲੀ ਸਕ੍ਰੀਨ ਖੇਤਰ ਵਿੱਚ ਖਿੱਚਿਆ ਦੋ ਸੌ ਛਪੰਜਾ ਟੈਕਸਲਾਂ ਵਾਲਾ ਟੈਕਸਚਰ ਬੱਤੀ-ਗੁਣਾ-ਬੱਤੀ ਪੱਧਰ ਦੁਆਰਾ ਸੇਵਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਥੋੜ੍ਹਾ ਵੱਡਾ ਕੀਤਾ ਹੋਇਆ — ਜਾਂ ਚੌਂਹਠ ਅਤੇ ਬੱਤੀ ਪੱਧਰਾਂ ਦੇ ਮਿਸ਼ਰਣ ਦੁਆਰਾ, ਇੱਕ ਸੁਧਾਰ ਜਿਸਨੂੰ ਅਗਲਾ ਐਪੀਸੋਡ ਮਿਲਦਾ ਹੈ।", 'ਕਿਸੇ ਵੀ ਤਰ੍ਹਾਂ, ਜਿਨ੍ਹਾਂ ਟੈਕਸਲਾਂ ਨੂੰ ਇੱਕ ਪਿਕਸਲ ਛੂਹਦਾ ਹੈ ਉਹ ਥੋੜ੍ਹੇ ਅਤੇ ਨਿਸ਼ਚਿਤ ਰਹਿੰਦੇ ਹਨ, ਜਿੱਥੇ ਬਿਨਾਂ ਸਹਾਇਤਾ ਵਾਲੇ ਸੁੰਗਾੜਨ ਨੂੰ ਸਾਰੇ ਪੈਂਹਠ ਹਜ਼ਾਰਾਂ ਦੀ ਲੋੜ ਪੈ ਸਕਦੀ ਸੀ।', "ਚੋਣ ਪ੍ਰਤੀ ਪਿਕਸਲ, ਚੁੱਪਚਾਪ, ਇੱਕ ਫਰੇਮ ਵਿੱਚ ਲੱਖਾਂ ਵਾਰ ਕੀਤੀ ਜਾਂਦੀ ਹੈ: ਢਲਵੀਂ ਫਰਸ਼ 'ਤੇ ਨਾਲ-ਨਾਲ ਦੋ ਪਿਕਸਲ ਜਾਇਜ਼ ਤੌਰ 'ਤੇ ਵੱਖਰੇ ਪੱਧਰ ਪੜ੍ਹ ਸਕਦੇ ਹਨ, ਅਤੇ ਪੜ੍ਹਦੇ ਹਨ।", 'ਦੂਜਾ ਲਾਭ ਸ਼ਾਂਤ ਹੈ: ਗੁਆਂਢੀ ਪਿਕਸਲ ਹੁਣ ਇੱਕੋ ਛੋਟੇ ਪੱਧਰ ਵਿੱਚੋਂ ਗੁਆਂਢੀ ਟੈਕਸਲ ਲੈਂਦੇ ਹਨ, ਇਸ ਲਈ ਕੈਸ਼ ਉਸ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦਾ ਹੈ ਜਿਵੇਂ ਕੈਸ਼ ਕੰਮ ਕਰਨਾ ਪਸੰਦ ਕਰਦੇ ਹਨ।', 'ਪਿਰਾਮਿਡ ਓਨੀ ਹੀ ਮੈਮੋਰੀ ਵਿਵਸਥਾ ਹੈ ਜਿੰਨੀ ਇੱਕ ਤਸਵੀਰ ਤਰਕੀਬ।'],
    ["ਮਿਪਮੈਪਾਂ ਨਾਲ, ਦੂਰ ਦੀ ਫਰਸ਼ ਝਿਲਮਿਲਾਉਣਾ ਬੰਦ ਕਰ ਦਿੰਦੀ ਹੈ: ਹਰ ਪਿਕਸਲ ਆਪਣੇ ਪੈਮਾਨੇ 'ਤੇ ਪਹਿਲਾਂ-ਤੋਂ-ਔਸਤ ਕੀਤਾ ਟੈਕਸਚਰ ਪੜ੍ਹਦਾ ਹੈ, ਇਸ ਲਈ ਜਦੋਂ ਕੈਮਰਾ ਹਿੱਲਦਾ ਹੈ ਤਾਂ ਰੰਗ ਸਥਿਰ ਰਹਿੰਦਾ ਹੈ।", 'ਪਰ ਪਿਰਾਮਿਡ ਪੁਰਾਣੀ ਕਲਾਕ੍ਰਿਤੀ ਨੂੰ ਇੱਕ ਸੂਖਮ ਨਾਲ ਬਦਲ ਦਿੰਦੀ ਹੈ।', 'ਪੱਧਰ ਅਲੱਗ-ਅਲੱਗ ਹਨ — ਇੱਕ ਪੌੜੀ, ਢਲਾਨ ਨਹੀਂ — ਜਦੋਂ ਕਿ ਦੂਰੀ ਲਗਾਤਾਰ ਹੈ।', 'ਟੈਕਸਚਰ ਵਾਲੀ ਫਰਸ਼ ਵੱਲ ਤੁਰੋ ਅਤੇ ਸਤ੍ਹਾ ਇੱਕ-ਇੱਕ ਕਰਕੇ ਉਹਨਾਂ ਡੂੰਘਾਈਆਂ ਨੂੰ ਪਾਰ ਕਰਦੀ ਹੈ ਜਿੱਥੇ ਹਾਰਡਵੇਅਰ ਇੱਕ ਪੱਧਰ ਤੋਂ ਅਗਲੇ ਨੂੰ ਸੌਂਪਦਾ ਹੈ।', "ਹਰ ਸੌਂਪਣ 'ਤੇ ਤਿੱਖਾਪਨ ਇੱਕ ਕਦਮ ਚੁੱਕਦਾ ਹੈ: ਟੈਕਸਚਰ ਅਚਾਨਕ ਇੱਕ ਦਰਜਾ ਨਰਮ ਹੋ ਜਾਂਦਾ ਹੈ, ਫਰਸ਼ ਨੂੰ ਪਾਰ ਕਰਦੀ ਇੱਕ ਲਕੀਰ ਦੇ ਨਾਲ ਹਰ ਥਾਂ, ਤੁਹਾਡੇ ਤੋਂ ਇੱਕੋ ਦੂਰੀ 'ਤੇ।", 'ਹਰ ਪੱਧਰ ਦੇ ਅੰਦਰ ਇਸ ਸੈਕਸ਼ਨ ਵਿੱਚ ਹੁਣ ਤੱਕ ਬਣਾਏ ਤਰੀਕਿਆਂ ਨਾਲ ਸੈਂਪਲ ਕਰੋ — ਸਭ ਤੋਂ ਨੇੜਲਾ, ਜਾਂ ਬਾਈਲੀਨੀਅਰ — ਅਤੇ ਉਹ ਕਦਮ ਦਿਖਾਈ ਦੇਣ ਵਾਲੀਆਂ ਪੱਟੀਆਂ ਵਜੋਂ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ, ਹਰ ਪੱਧਰ ਲਈ ਇੱਕ, ਜਦੋਂ ਤੁਸੀਂ ਹਿੱਲਦੇ ਹੋ ਤਾਂ ਸੀਨ ਵਿੱਚੋਂ ਲੰਘਦੀਆਂ ਹੋਈਆਂ।', "ਇਹ ਬਿਲਕੁਲ ਉੱਥੇ ਸਭ ਤੋਂ ਮਾੜਾ ਹੈ ਜਿੱਥੇ ਪਿਰਾਮਿਡ ਨੂੰ ਚਮਕਣਾ ਚਾਹੀਦਾ ਹੈ: ਲੰਮੀ ਫਰਸ਼, ਸੜਕ, ਪਰਸਪੈਕਟਿਵ ਵਿੱਚ ਪਿੱਛੇ ਹਟਦੀ ਕੰਧ — ਉਹ ਸਤ੍ਹਾਵਾਂ ਜੋ ਇੱਕੋ ਦ੍ਰਿਸ਼ ਵਿੱਚ ਹਰ ਪੱਧਰ ਨੂੰ ਪਾਰ ਕਰਦੀਆਂ ਹਨ, ਹਰ ਪੱਧਰ ਲਈ ਇੱਕ ਪੱਟੀ ਪਾਉਂਦੀਆਂ ਹਨ, ਨਕਸ਼ੇ 'ਤੇ ਕੰਟੂਰ ਲਕੀਰਾਂ ਵਾਂਗ।", 'ਝਿਲਮਿਲ ਗਾਇਬ ਹੋ ਗਈ ਹੈ।', "ਉਸਦੀ ਥਾਂ 'ਤੇ ਇੱਕ ਨਿਯਮਤ ਪਤੇ ਵਾਲੀ ਸੀਮ ਖੜ੍ਹੀ ਹੈ।", 'ਉਸ ਸੀਮ ਨੂੰ ਮਿਟਾਉਣ ਲਈ ਇੱਕ ਹੋਰ ਇੰਟਰਪੋਲੇਸ਼ਨ ਚਾਹੀਦੀ ਹੈ — ਇਸ ਵਾਰ, ਪੱਧਰਾਂ ਦੇ ਵਿਚਕਾਰ ਆਪ।']]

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
        with open(os.path.join(SUBS, f"mipmapping.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "mipmapping.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Bounce, and Its One Law",
              2: "The Untidy Bounce That Shows Us Everything",
              3: "Fresnel: How Much Bounces at All",
              4: "Why Metal Shines Colored and Plastic Shines White"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Mipmapping? ({NAMES[lang]})",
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
