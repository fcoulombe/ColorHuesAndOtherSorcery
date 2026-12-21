"""Subtitles for the OpenEXR episode — What is OpenEXR?

Created Dec 20, 2026, with the episode (Episode B of the Ep21
split). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/openexr.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/openexr.en.studio.srt (English, pre-shifted by the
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
        "Le demi-flottant avait besoin d'un foyer sur disque : un fichier qui stocke la lumière telle qu'un moteur de rendu la produit — linéaire, sans écrêtage, avec des stops en réserve.",
        "Sur disque, le demi-flottant a un foyer qui a été conçu autour de lui : OpenEXR.",
        "Industrial Light and Magic a créé le format pour la production cinématographique, et l'a publié en open source en deux mille trois.",
        "Le travail avait commencé en mille neuf cent quatre-vingt-dix-neuf, au sein du studio, pour ses propres films — et le studio y a recours sur chaque production depuis.",
        "Ils l'ont donné sous licence libre, et l'industrie s'en est emparée : il est devenu le format de fichier HDR standard du cinéma et des effets visuels, ses créateurs ont reçu un Academy Award pour une réussite technique, et aujourd'hui le format est entretenu au grand jour, par l'Academy Software Foundation.",
        "Pourquoi le format maison d'un studio de cinéma a-t-il gagné ?",
        "Parce que le cinéma avait besoin des deux extrémités à la fois : la plage du film scanné et de la lumière rendue, avec des pas fins là où l'œil les cherche.",
    ],
    [
        "Le demi-flottant est un type de pixel natif dans le format, à côté du flottant de trente-deux bits pour les canaux qui en demandent plus, comme la profondeur.",
        "Et un fichier ne se limite pas à quatre canaux : il transporte autant de canaux nommés que le travail en exige — profondeur, vecteurs de mouvement, mattes — avec une compression le plus souvent sans perte.",
        "Chaque canal choisit son propre type : demi-flottant pour la couleur, flottant de trente-deux bits pour la profondeur, nombres entiers simples pour les étiquettes comme les identifiants d'objets, où une valeur nomme une chose au lieu de la mesurer.",
        "Les canaux se regroupent en couches par nom — le passe beauté ici, la contribution d'une lumière là — et un compositeur peut intervenir et rééquilibrer une seule couche sans rien re-rendre.",
        "Un seul fichier peut même contenir deux vues à la fois, œil gauche et œil droit, pour le travail stéréo.",
        "Et l'en-tête est un carnet autant qu'une étiquette : il peut transporter la position de la caméra, l'étalonnage du jour, et même une note disant exactement ce que signifient ses primaires rouge, verte et bleue.",
        "Omettez cette note, et les lecteurs présument Rec.709.",
    ],
    [
        "Les pixels eux-mêmes peuvent être disposés de deux façons.",
        "En lignes de balayage : rangée après rangée, de haut en bas, comme une image se lit.",
        "Ou en tuiles : une grille de petits rectangles, pour qu'un programme puisse sauter directement au seul morceau de l'image dont il a besoin.",
        "Un fichier en tuiles peut aussi transporter ses propres copies plus petites — toute la chaîne de mipmaps, dans le même fichier — prête pour qu'un moteur de rendu l'utilise comme texture.",
        "Et depuis deux mille treize, un seul fichier peut contenir plusieurs images complètes à la fois : des couches séparées, des vues séparées, chacune avec ses propres canaux et sa propre compression.",
        "Certains pixels refusent de ne contenir qu'une seule valeur.",
        "Un pixel profond transporte une liste d'échantillons, chacun à sa propre profondeur : autant de fumée devant, l'acteur derrière elle, le décor derrière lui.",
        "Compositez des images profondes, et les couches se rangent d'elles-mêmes en ordre de profondeur — pas de mattes dessinés à la main, pas de franges là où les choses transparentes se chevauchent.",
        "C'est la différence entre une photographie de la scène et une petite base de données de celle-ci.",
    ],
    [
        "Des fichiers aussi riches seraient inutilisables s'ils étaient aussi énormes, alors le format compresse — avec soin.",
        "La plus grande part de sa compression est sans perte : décodez, et chaque nombre revient exact.",
        "Sur les scans de film granuleux, le meilleur est un schéma en ondelettes appelé Piz, qui peut ramener une image photographique entre trente-cinq et cinquante-cinq pour cent de sa taille brute.",
        "La compression zip fonctionne seize lignes de balayage à la fois ; l'encodage par plages simple sert les images plates.",
        "L'étagère avec perte est plus petite, et honnête sur son compromis.",
        "B44 emballe les données en demi-flottants à un quarante-quatre pour cent fixe de leur taille — la même taille pour chaque image, ce qui le rend assez rapide pour être lu en temps réel.",
        "PXR24 réduit les canaux en flottant de trente-deux bits à vingt-quatre bits, et laisse les canaux en demi-flottants intacts.",
        "Et DreamWorks a plus tard contribué DWA, un schéma avec perte doté d'un réglage de qualité.",
        "Au-dessus du format siège le standard de travail lui-même : ACES conserve ses images de production en demi-flottants dans des fichiers EXR — le conteneur ACES est ce format, avec une étiquette de nom.",
        "L'instinct derrière le prochain épisode est plus ancien que tout cela.",
        "Des années avant OpenEXR, le format d'image Radiance partageait déjà un seul exposant entre trois canaux de couleur.",
        "Retenez cette forme.",
        "Elle revient — rétrécie dans une texture GPU.",
        "Là où tout ce que le matériel vous donne est une texture ordinaire de huit bits et un canal alpha, vous faites passer la plage en contrebande dans cette forme à la place.",
        "Et c'est là qu'intervient RGBM.",
    ],
]

ES = [
    [
        "El medio flotante necesitaba un hogar en disco: un archivo que almacena la luz tal como la produce un renderizador — lineal, sin recortes, con pasos de sobra.",
        "En disco, el medio flotante tiene un hogar que fue diseñado en torno a él: OpenEXR.",
        "Industrial Light and Magic creó el formato para la producción cinematográfica y lo publicó como código abierto en dos mil tres.",
        "El trabajo había empezado en mil novecientos noventa y nueve, dentro del estudio, para sus propias películas, y el estudio lo ha usado en cada producción desde entonces.",
        "Lo regalaron bajo una licencia libre, y la industria lo adoptó: se convirtió en el formato de archivo HDR estándar del cine y los efectos visuales, sus creadores recogieron un Premio de la Academia por un logro técnico, y hoy el formato se mantiene en abierto, a cargo de la Academy Software Foundation.",
        "¿Por qué ganó el formato casero de un estudio de cine?",
        "Porque el cine necesitaba ambos extremos a la vez: el rango de la película escaneada y de la luz renderizada, con pasos finos donde el ojo los busca.",
    ],
    [
        "El medio flotante es un tipo de píxel nativo en el formato, junto al flotante de treinta y dos bits para los canales que necesitan más, como la profundidad.",
        "Y un archivo no se limita a cuatro canales: lleva tantos canales con nombre como necesite el trabajo —profundidad, vectores de movimiento, mattes— con una compresión que es en su mayor parte sin pérdidas.",
        "Cada canal elige su propio tipo: medio flotante para el color, flotante de treinta y dos bits para la profundidad, enteros simples para etiquetas como los identificadores de objetos, donde un valor nombra una cosa en lugar de medirla.",
        "Los canales se agrupan en capas por nombre —el pase de belleza aquí, la contribución de una luz allá— y un compositor puede intervenir y reequilibrar una sola capa sin renderizar nada de nuevo.",
        "Un archivo puede incluso contener dos vistas a la vez, ojo izquierdo y ojo derecho, para trabajo estéreo.",
        "Y la cabecera es un cuaderno además de una etiqueta: puede llevar la posición de la cámara, el etalonaje del día, incluso una nota que diga exactamente qué significan sus primarios rojo, verde y azul.",
        "Deja esa nota fuera, y los lectores asumen Rec.709.",
    ],
    [
        "Los píxeles en sí pueden disponerse de dos maneras.",
        "Como líneas de barrido: fila tras fila, de arriba abajo, tal como se lee un fotograma.",
        "O como mosaicos: una rejilla de rectángulos pequeños, para que un programa pueda saltar directamente al único parche de la imagen que necesita.",
        "Un archivo en mosaicos también puede llevar sus propias copias más pequeñas —toda la cadena mip, en el mismo archivo— listas para que un renderizador las use como textura.",
        "Y desde dos mil trece, un archivo puede contener varias imágenes completas a la vez: capas separadas, vistas separadas, cada una con sus propios canales y su propia compresión.",
        "Algunos píxeles se niegan a contener un único valor.",
        "Un píxel profundo lleva una lista de muestras, cada una a su propia profundidad: esta cantidad de humo delante, el actor detrás de él, el decorado detrás de él.",
        "Compón imágenes profundas, y las capas se asientan en orden de profundidad por sí solas: sin mattes dibujados a mano, sin franjas donde las cosas transparentes se solapan.",
        "Es la diferencia entre una fotografía de la escena y una pequeña base de datos de ella.",
    ],
    [
        "Unos archivos tan ricos serían inutilizables si también fueran enormes, así que el formato comprime — con cuidado.",
        "La mayor parte de su compresión es sin pérdidas: decodifica, y cada número vuelve exacto.",
        "En escaneos de película con grano, el mejor es un esquema de ondículas llamado Piz, que puede reducir un fotograma fotográfico a entre el treinta y cinco y el cincuenta y cinco por ciento de su tamaño bruto.",
        "La compresión zip funciona de dieciséis en dieciséis líneas de barrido; la codificación por rachas simple sirve para las ilustraciones planas.",
        "El estante con pérdidas es más pequeño, y honesto sobre su trueque.",
        "B44 empaqueta los datos medios a un cuarenta y cuatro por ciento fijo de su tamaño —el mismo tamaño para cada fotograma, lo que lo hace lo bastante rápido para reproducirse en tiempo real.",
        "PXR24 recorta los canales flotantes de treinta y dos bits a veinticuatro bits, y deja intactos los canales medios.",
        "Y DreamWorks aportó más tarde DWA, un esquema con pérdidas y un dial de calidad.",
        "Encima del formato se sienta el propio estándar de trabajo: ACES guarda sus imágenes de producción como medios flotantes en archivos EXR — el contenedor ACES es este formato, con una etiqueta de nombre.",
        "El instinto detrás del próximo episodio es más antiguo que todo esto.",
        "Años antes de OpenEXR, el formato de imagen Radiance ya compartía un solo exponente entre tres canales de color.",
        "Recuerda esa forma.",
        "Vuelve — encogida dentro de una textura de GPU.",
        "Donde todo lo que el hardware te da es una textura ordinaria de ocho bits y un canal alfa, pasas el rango de contrabando en esa forma.",
        "Y ahí es donde entra RGBM.",
    ],
]

IT = [
    [
        "Il mezzo float aveva bisogno di una casa su disco: un file che memorizza la luce così come la produce un renderer — lineare, senza tagli, con stop in abbondanza.",
        "Su disco, il mezzo float ha una casa progettata intorno a esso: OpenEXR.",
        "Industrial Light and Magic ha creato il formato per la produzione cinematografica e lo ha rilasciato come open source nel duemilatre.",
        "Il lavoro era iniziato nel millenovecentonovantanove, all'interno dello studio, per i suoi stessi film — e lo studio lo ha usato in ogni produzione da allora.",
        "Lo hanno dato via con una licenza libera, e l'industria lo ha accolto: è diventato il formato di file HDR standard del cinema e degli effetti visivi, i suoi creatori hanno ricevuto un Academy Award per un risultato tecnico, e oggi il formato è curato in aperto, dall'Academy Software Foundation.",
        "Perché il formato casalingo di uno studio cinematografico ha vinto?",
        "Perché il cinema aveva bisogno di entrambe le estremità allo stesso tempo: l'intervallo della pellicola scansionata e della luce renderizzata, con passi fini dove l'occhio li cerca.",
    ],
    [
        "Il mezzo float è un tipo di pixel nativo nel formato, accanto al float a trentadue bit per i canali che ne richiedono di più, come la profondità.",
        "E un file non è limitato a quattro canali: trasporta tanti canali nominati quanti ne servono al lavoro — profondità, vettori di movimento, matte — con una compressione per lo più senza perdite.",
        "Ogni canale sceglie il proprio tipo: mezzo float per il colore, float a trentadue bit per la profondità, interi semplici per etichette come gli identificatori di oggetto, dove un valore nomina una cosa invece di misurarla.",
        "I canali si raggruppano in livelli per nome — il beauty pass qui, il contributo di una luce là — e un compositor può intervenire e ribilanciare un singolo livello senza renderizzare di nuovo niente.",
        "Un file può persino contenere due viste insieme, occhio sinistro e occhio destro, per il lavoro stereo.",
        "E l'intestazione è un taccuino oltre che un'etichetta: può trasportare la posizione della camera, la correzione colore del giorno, persino una nota che dice esattamente che cosa significano i suoi primari rosso, verde e blu.",
        "Lascia fuori quella nota, e i lettori presumono Rec.709.",
    ],
    [
        "I pixel stessi possono essere disposti in due modi.",
        "Come linee di scansione: riga dopo riga, dall'alto in basso, come si legge un fotogramma.",
        "O come tasselli: una griglia di piccoli rettangoli, così un programma può saltare dritto all'unica porzione dell'immagine di cui ha bisogno.",
        "Un file a tasselli può anche trasportare le sue copie più piccole — l'intera catena mip, nello stesso file — pronte perché un renderer le usi come texture.",
        "E dal duemilatredici, un file può contenere diverse immagini complete insieme: livelli separati, viste separate, ognuna con i propri canali e la propria compressione.",
        "Alcuni pixel si rifiutano di contenere un singolo valore.",
        "Un pixel profondo trasporta una lista di campioni, ognuno alla propria profondità: questa quantità di fumo davanti, l'attore dietro di esso, il set dietro di lui.",
        "Componi immagini profonde, e i livelli si dispongono in ordine di profondità da soli — niente matte disegnati a mano, niente frange dove le cose trasparenti si sovrappongono.",
        "È la differenza tra una fotografia della scena e un piccolo database di essa.",
    ],
    [
        "File così ricchi sarebbero inutilizzabili se fossero anche enormi, così il formato comprime — con cura.",
        "La maggior parte della sua compressione è senza perdite: decodifica, e ogni numero torna esatto.",
        "Sulle scansioni di pellicola granulosa il migliore è uno schema a wavelet chiamato Piz, che può portare un fotogramma fotografico tra il trentacinque e il cinquantacinque per cento della sua dimensione grezza.",
        "La compressione zip lavora sedici linee di scansione alla volta; la semplice codifica run-length serve per le illustrazioni piatte.",
        "Lo scaffale con perdite è più piccolo, e onesto sul suo compromesso.",
        "B44 impacchetta i dati mezzi a un fisso quarantaquattro per cento della loro dimensione — la stessa dimensione per ogni fotogramma, il che lo rende abbastanza veloce da essere riprodotto in tempo reale.",
        "PXR24 riduce i canali float a trentadue bit a ventiquattro bit, e lascia intatti i canali mezzi.",
        "E DreamWorks ha poi contribuito DWA, uno schema con perdite dotato di una manopola di qualità.",
        "Sopra il formato siede lo standard di lavoro stesso: ACES conserva le sue immagini di produzione come mezzi float in file EXR — il contenitore ACES è questo formato, con un'etichetta con il nome.",
        "L'istinto dietro il prossimo episodio è più vecchio di tutto questo.",
        "Anni prima di OpenEXR, il formato immagine Radiance condivideva già un unico esponente tra tre canali di colore.",
        "Ricorda quella forma.",
        "Ritorna — ristretta dentro una texture GPU.",
        "Dove tutto ciò che l'hardware ti dà è una normale texture a otto bit e un canale alfa, fai passare l'intervallo di contrabbando in quella forma.",
        "Ed è lì che entra in scena RGBM.",
    ],
]

PT_BR = [
    [
        "O meio flutuante precisava de um lar em disco: um arquivo que armazena a luz do jeito que um renderizador a produz — linear, sem cortes, com pontos de sobra.",
        "Em disco, o meio flutuante tem um lar que foi projetado em torno dele: OpenEXR.",
        "A Industrial Light and Magic criou o formato para a produção de cinema e o lançou como código aberto em dois mil e três.",
        "O trabalho tinha começado em mil novecentos e noventa e nove, dentro do estúdio, para os seus próprios filmes — e o estúdio o tem usado em todas as produções desde então.",
        "Eles o entregaram sob uma licença livre, e a indústria o adotou: ele se tornou o formato de arquivo HDR padrão do cinema e dos efeitos visuais, seus criadores receberam um Prêmio da Academia por realização técnica, e hoje o formato é mantido abertamente, pela Academy Software Foundation.",
        "Por que o formato caseiro de um estúdio de cinema venceu?",
        "Porque o cinema precisava das duas pontas ao mesmo tempo: a faixa do filme escaneado e da luz renderizada, com passos finos onde o olho procura por eles.",
    ],
    [
        "O meio flutuante é um tipo de pixel nativo no formato, ao lado do flutuante de trinta e dois bits para os canais que precisam de mais, como a profundidade.",
        "E um arquivo não fica limitado a quatro canais: ele carrega quantos canais nomeados o trabalho precisar — profundidade, vetores de movimento, mattes — com uma compressão que é na maior parte sem perdas.",
        "Cada canal escolhe o seu próprio tipo: meio flutuante para a cor, flutuante de trinta e dois bits para a profundidade, inteiros simples para rótulos como identificadores de objeto, onde um valor nomeia uma coisa em vez de medi-la.",
        "Os canais se agrupam em camadas pelo nome — o passe de beleza aqui, a contribuição de uma luz ali — e um compositor pode intervir e rebalancear uma única camada sem renderizar nada de novo.",
        "Um arquivo pode até guardar duas vistas de uma vez, olho esquerdo e olho direito, para trabalho estéreo.",
        "E o cabeçalho é um caderno além de um rótulo: ele pode carregar a posição da câmera, a gradação de cor do dia, até uma nota dizendo exatamente o que significam os seus primários vermelho, verde e azul.",
        "Deixe essa nota de fora, e os leitores presumem Rec.709.",
    ],
    [
        "Os próprios pixels podem ser dispostos de duas maneiras.",
        "Como linhas de varredura: fileira após fileira, de cima para baixo, do jeito que um quadro é lido.",
        "Ou como blocos: uma grade de pequenos retângulos, para que um programa possa pular direto para o único pedaço da imagem de que ele precisa.",
        "Um arquivo em blocos também pode carregar as suas próprias cópias menores — toda a cadeia mip, no mesmo arquivo — prontas para um renderizador usá-las como textura.",
        "E desde dois mil e treze, um arquivo pode guardar várias imagens completas de uma vez: camadas separadas, vistas separadas, cada uma com os seus próprios canais e a sua própria compressão.",
        "Alguns pixels se recusam a guardar um único valor.",
        "Um pixel profundo carrega uma lista de amostras, cada uma na sua própria profundidade: esta quantidade de fumaça na frente, o ator atrás dela, o cenário atrás dele.",
        "Componha imagens profundas, e as camadas se acomodam em ordem de profundidade sozinhas — sem mattes desenhados à mão, sem franjas onde as coisas transparentes se sobrepõem.",
        "É a diferença entre uma fotografia da cena e um pequeno banco de dados dela.",
    ],
    [
        "Arquivos tão ricos seriam inutilizáveis se também fossem enormes, então o formato comprime — com cuidado.",
        "A maior parte da sua compressão é sem perdas: decodifique, e cada número volta exato.",
        "Em escaneamentos de filme com grão, o melhor deles é um esquema de wavelet chamado Piz, que pode reduzir um quadro fotográfico a entre trinta e cinco e cinquenta e cinco por cento do seu tamanho bruto.",
        "A compressão zip funciona dezesseis linhas de varredura por vez; a codificação simples por sequências serve para arte plana.",
        "A prateleira com perdas é menor, e honesta sobre a sua troca.",
        "O B44 empacota os dados meios a um fixo quarenta e quatro por cento do seu tamanho — o mesmo tamanho para cada quadro, o que o torna rápido o bastante para tocar em tempo real.",
        "O PXR24 corta os canais flutuantes de trinta e dois bits para vinte e quatro bits, e deixa os canais meios intocados.",
        "E a DreamWorks depois contribuiu com o DWA, um esquema com perdas e um botão de qualidade.",
        "Por cima do formato fica o próprio padrão de trabalho: o ACES guarda as suas imagens de produção como meios flutuantes em arquivos EXR — o contêiner ACES é este formato, usando uma etiqueta de nome.",
        "O instinto por trás do próximo episódio é mais velho do que tudo isso.",
        "Anos antes do OpenEXR, o formato de imagem Radiance já compartilhava um único expoente entre três canais de cor.",
        "Guarde essa forma.",
        "Ela volta — encolhida dentro de uma textura de GPU.",
        "Onde tudo que o hardware oferece é uma textura comum de oito bits e um canal alfa, você contrabandeia a faixa nessa forma.",
        "E é aí que entra o RGBM.",
    ],
]

PT_PT = [
    [
        "O meio flutuante precisava de uma casa em disco: um ficheiro que armazena a luz tal como um renderizador a produz — linear, sem cortes, com stops de sobra.",
        "Em disco, o meio flutuante tem uma casa que foi desenhada à volta dele: OpenEXR.",
        "A Industrial Light and Magic criou o formato para a produção cinematográfica e lançou-o como código aberto em dois mil e três.",
        "O trabalho tinha começado em mil novecentos e noventa e nove, dentro do estúdio, para os seus próprios filmes — e o estúdio tem-no usado em todas as produções desde então.",
        "Deram-no sob uma licença livre, e a indústria adotou-o: tornou-se o formato de ficheiro HDR padrão do cinema e dos efeitos visuais, os seus criadores receberam um Óscar por realização técnica, e hoje o formato é mantido abertamente, pela Academy Software Foundation.",
        "Por que razão venceu o formato caseiro de um estúdio de cinema?",
        "Porque o cinema precisava das duas extremidades ao mesmo tempo: a gama do filme digitalizado e da luz renderizada, com passos finos onde o olho os procura.",
    ],
    [
        "O meio flutuante é um tipo de píxel nativo no formato, ao lado do flutuante de trinta e dois bits para os canais que precisam de mais, como a profundidade.",
        "E um ficheiro não se limita a quatro canais: transporta tantos canais nomeados quantos o trabalho exigir — profundidade, vetores de movimento, mattes — com uma compressão que é, na sua maior parte, sem perdas.",
        "Cada canal escolhe o seu próprio tipo: meio flutuante para a cor, flutuante de trinta e dois bits para a profundidade, inteiros simples para rótulos como identificadores de objeto, onde um valor nomeia uma coisa em vez de a medir.",
        "Os canais agrupam-se em camadas pelo nome — o passe de beleza aqui, a contribuição de uma luz ali — e um compositor pode intervir e reequilibrar uma única camada sem voltar a renderizar nada.",
        "Um ficheiro pode até guardar duas vistas de uma vez, olho esquerdo e olho direito, para trabalho estéreo.",
        "E o cabeçalho é um caderno além de um rótulo: pode carregar a posição da câmara, a gradação de cor do dia, até uma nota a dizer exatamente o que significam os seus primários vermelho, verde e azul.",
        "Deixa essa nota de fora, e os leitores presumem Rec.709.",
    ],
    [
        "Os próprios píxeis podem ser dispostos de duas maneiras.",
        "Como linhas de varrimento: fila após fila, de cima para baixo, tal como um fotograma é lido.",
        "Ou como ladrilhos: uma grelha de pequenos retângulos, para que um programa possa saltar diretamente para o único pedaço da imagem de que precisa.",
        "Um ficheiro em ladrilhos também pode carregar as suas próprias cópias mais pequenas — toda a cadeia mip, no mesmo ficheiro — prontas para um renderizador as usar como textura.",
        "E desde dois mil e treze, um ficheiro pode guardar várias imagens completas de uma vez: camadas separadas, vistas separadas, cada uma com os seus próprios canais e a sua própria compressão.",
        "Alguns píxeis recusam-se a guardar um único valor.",
        "Um píxel profundo carrega uma lista de amostras, cada uma à sua própria profundidade: esta quantidade de fumo à frente, o ator atrás dele, o cenário atrás dele.",
        "Compõe imagens profundas, e as camadas acomodam-se em ordem de profundidade sozinhas — sem mattes desenhados à mão, sem franjas onde as coisas transparentes se sobrepõem.",
        "É a diferença entre uma fotografia da cena e uma pequena base de dados dela.",
    ],
    [
        "Ficheiros tão ricos seriam inutilizáveis se também fossem enormes, por isso o formato comprime — com cuidado.",
        "A maior parte da sua compressão é sem perdas: descodifica, e cada número volta exato.",
        "Em digitalizações de filme com grão, o melhor deles é um esquema de wavelet chamado Piz, que pode reduzir um fotograma fotográfico a entre trinta e cinco e cinquenta e cinco por cento do seu tamanho bruto.",
        "A compressão zip funciona dezasseis linhas de varrimento de cada vez; a codificação simples por sequências serve para arte plana.",
        "A prateleira com perdas é mais pequena, e honesta quanto à sua troca.",
        "O B44 empacota os dados meios a uns fixos quarenta e quatro por cento do seu tamanho — o mesmo tamanho para cada fotograma, o que o torna rápido o suficiente para tocar em tempo real.",
        "O PXR24 corta os canais flutuantes de trinta e dois bits para vinte e quatro bits, e deixa os canais meios intactos.",
        "E a DreamWorks contribuiu mais tarde com o DWA, um esquema com perdas e um botão de qualidade.",
        "Por cima do formato fica o próprio padrão de trabalho: o ACES guarda as suas imagens de produção como meios flutuantes em ficheiros EXR — o contentor ACES é este formato, com uma etiqueta de nome.",
        "O instinto por trás do próximo episódio é mais antigo do que tudo isto.",
        "Anos antes do OpenEXR, o formato de imagem Radiance já partilhava um único expoente entre três canais de cor.",
        "Lembra-te desta forma.",
        "Ela volta — encolhida dentro de uma textura de GPU.",
        "Onde tudo o que o hardware te dá é uma textura comum de oito bits e um canal alfa, fazes passar a gama de contrabando nessa forma.",
        "E é aí que entra o RGBM.",
    ],
]

ZH = [
    [
        "半精度浮点数在磁盘上需要一个家：一个按照渲染器产出光的方式来存储光的文件——线性、不截断、档位充裕。",
        "在磁盘上，半精度浮点数有一个围绕它设计而成的家：OpenEXR。",
        "Industrial Light and Magic为电影制作创建了这个格式，并在2003年将其作为开源发布。",
        "这项工作始于1999年，在工作室内部，为它自己的影片而做——从那以后，工作室在每一部作品中都会用到它。",
        "他们以自由许可证把它送了出去，整个行业接受了它：它成为了电影和视觉效果的标准HDR文件格式，它的创造者获得了一项学院奖技术成就奖，而今天这个格式由Academy Software Foundation公开维护。",
        "为什么一家电影工作室的自家格式会胜出？",
        "因为电影需要同时拥有两端：扫描胶片和渲染光线的范围，以及在眼睛会寻找它们的地方有精细的台阶。",
    ],
    [
        "半精度是这个格式中的原生像素类型，旁边还有三十二位浮点，用于需要更多精度的通道，比如深度。",
        "而且一个文件并不限于四个通道：它携带工作所需的任意多个命名通道——深度、运动矢量、遮罩——压缩方式大多是无损的。",
        "每个通道挑选自己的类型：颜色用半精度，深度用三十二位浮点，标签用普通整数，比如物体标识符，在那里一个值是命名一样东西，而不是测量它。",
        "通道按名称分组成层——这里是美颜通道，那里是一盏灯的贡献——合成师可以伸手进去重新平衡单独一层，而不必重新渲染任何东西。",
        "一个文件甚至可以同时装下两个视图，左眼和右眼，用于立体工作。",
        "而文件头既是标签，也是笔记本：它可以携带相机的位置、当天的调色，甚至一条说明，确切地讲明它的红、绿、蓝基色意味着什么。",
        "省掉那条说明，读取者就会假定Rec.709。",
    ],
    [
        "像素本身可以用两种方式排布。",
        "作为扫描线：一行接一行，从上到下，就像一帧被读出的方式。",
        "或者作为图块：一格一格的小矩形网格，这样程序可以直接跳到它需要的那一小块画面。",
        "图块文件还可以携带自己的更小的副本——整条mip链，在同一个文件里——随时供渲染器用作纹理。",
        "而从2013年起，一个文件可以同时装下几张完整的图像：分开的层、分开的视图，每一张有自己的通道和自己的压缩。",
        "有些像素拒绝只保存一个值。",
        "一个深度像素携带一串样本，每个样本在自己的深度上：前面有这么多烟，它后面的演员，他后面的布景。",
        "合成深度图像时，各个层会自己按深度顺序落位——不用手绘遮罩，透明物体重叠的地方也没有镶边。",
        "这就是场景的一张照片和它的一个小数据库之间的区别。",
    ],
    [
        "这么丰富的文件如果还巨大无比，就会没法使用，所以这个格式会压缩——小心翼翼地压缩。",
        "它的压缩大多是无损的：解码之后，每一个数字都精确地回来。",
        "在颗粒感强的胶片扫描上，其中最好的是一个叫Piz的小波方案，它可以把一张照片帧压到其原始大小的百分之三十五到百分之五十五之间。",
        "Zip压缩一次处理十六条扫描线；简单的游程编码服务于平面图稿。",
        "有损的那一层架子更小，并且对自己的取舍很诚实。",
        "B44把半精度数据打包到其大小的固定百分之四十四——每一帧都是同样的大小，这使它快得足以实时播放。",
        "PXR24把三十二位浮点通道修剪到二十四位，而半精度通道原封不动。",
        "而DreamWorks后来贡献了DWA，一个带质量旋钮的有损方案。",
        "在这个格式之上，是工作标准本身：ACES把它的制作图像以半精度浮点数的形式存在EXR文件中——ACES容器就是这个格式，戴着一块名牌。",
        "下一集背后的直觉，比这一切都更古老。",
        "在OpenEXR多年前，Radiance图像格式就已经在三个颜色通道之间共享一个指数了。",
        "记住这个形状。",
        "它还会回来——缩小进一张GPU纹理里。",
        "在硬件只给你一张普通八位纹理和一个阿尔法通道的地方，你就改为把范围以那个形状偷运过去。",
        "而这正是RGBM登场的地方。",
    ],
]

PA = [
    [
        "ਹਾਫ ਫਲੋਟ ਨੂੰ ਡਿਸਕ ਉੱਤੇ ਇੱਕ ਘਰ ਦੀ ਲੋੜ ਸੀ: ਇੱਕ ਫਾਈਲ ਜੋ ਰੋਸ਼ਨੀ ਨੂੰ ਉਸੇ ਤਰ੍ਹਾਂ ਸਟੋਰ ਕਰਦੀ ਹੈ ਜਿਵੇਂ ਇੱਕ ਰੈਂਡਰਰ ਇਸ ਨੂੰ ਬਣਾਉਂਦਾ ਹੈ — ਲੀਨੀਅਰ, ਬਿਨਾਂ ਕੱਟੇ, ਫਾਲਤੂ ਸਟਾਪਾਂ ਦੇ ਨਾਲ।",
        "ਡਿਸਕ ਉੱਤੇ, ਹਾਫ ਫਲੋਟ ਦਾ ਇੱਕ ਘਰ ਹੈ ਜੋ ਇਸ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਡਿਜ਼ਾਈਨ ਕੀਤਾ ਗਿਆ ਸੀ: OpenEXR।",
        "Industrial Light and Magic ਨੇ ਫਾਰਮੈਟ ਨੂੰ ਫਿਲਮ ਨਿਰਮਾਣ ਲਈ ਬਣਾਇਆ, ਅਤੇ ਇਸਨੂੰ ਦੋ ਹਜ਼ਾਰ ਤਿੰਨ ਵਿੱਚ ਓਪਨ ਸੋਰਸ ਵਜੋਂ ਜਾਰੀ ਕੀਤਾ।",
        "ਕੰਮ ਹਜ਼ਾਰ ਨੌਂ ਸੌ ਨਿੜਾਨਵੇਂ ਵਿੱਚ ਸ਼ੁਰੂ ਹੋਇਆ ਸੀ, ਸਟੂਡੀਓ ਦੇ ਅੰਦਰ, ਇਸ ਦੀਆਂ ਆਪਣੀਆਂ ਤਸਵੀਰਾਂ ਲਈ — ਅਤੇ ਸਟੂਡੀਓ ਨੇ ਉਦੋਂ ਤੋਂ ਹਰ ਨਿਰਮਾਣ ਵਿੱਚ ਇਸ ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਹੈ।",
        "ਉਨ੍ਹਾਂ ਨੇ ਇਸਨੂੰ ਇੱਕ ਮੁਫ਼ਤ ਲਾਇਸੈਂਸ ਹੇਠ ਦੇ ਦਿੱਤਾ, ਅਤੇ ਉਦਯੋਗ ਨੇ ਇਸਨੂੰ ਅਪਣਾ ਲਿਆ: ਇਹ ਫਿਲਮ ਅਤੇ ਵਿਜ਼ੂਅਲ ਇਫੈਕਟਸ ਦੀ ਸਟੈਂਡਰਡ HDR ਫਾਈਲ ਬਣ ਗਈ, ਇਸ ਦੇ ਬਣਾਉਣ ਵਾਲਿਆਂ ਨੇ ਤਕਨੀਕੀ ਪ੍ਰਾਪਤੀ ਲਈ ਇੱਕ ਅਕੈਡਮੀ ਅਵਾਰਡ ਹਾਸਲ ਕੀਤਾ, ਅਤੇ ਅੱਜ ਫਾਰਮੈਟ ਦੀ ਦੇਖਭਾਲ ਖੁੱਲ੍ਹੇ ਤੌਰ ਉੱਤੇ Academy Software Foundation ਵੱਲੋਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।",
        "ਇੱਕ ਫਿਲਮ ਸਟੂਡੀਓ ਦਾ ਘਰੇਲੂ ਫਾਰਮੈਟ ਕਿਉਂ ਜਿੱਤਿਆ?",
        "ਕਿਉਂਕਿ ਫਿਲਮ ਨੂੰ ਦੋਵੇਂ ਸਿਰੇ ਇੱਕੋ ਵੇਲੇ ਚਾਹੀਦੇ ਸਨ: ਸਕੈਨ ਕੀਤੀ ਫਿਲਮ ਅਤੇ ਰੈਂਡਰ ਕੀਤੀ ਰੋਸ਼ਨੀ ਦੀ ਸੀਮਾ, ਬਰੀਕ ਕਦਮਾਂ ਦੇ ਨਾਲ ਜਿੱਥੇ ਅੱਖ ਉਨ੍ਹਾਂ ਨੂੰ ਲੱਭਦੀ ਹੈ।",
    ],
    [
        "ਹਾਫ ਫਾਰਮੈਟ ਵਿੱਚ ਇੱਕ ਮੂਲ ਪਿਕਸਲ ਕਿਸਮ ਹੈ, ਬੱਤੀ-ਬਿੱਟ ਫਲੋਟ ਦੇ ਨਾਲ ਉਨ੍ਹਾਂ ਚੈਨਲਾਂ ਲਈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਹੋਰ ਚਾਹੀਦਾ ਹੈ, ਜਿਵੇਂ ਡੂੰਘਾਈ।",
        "ਅਤੇ ਇੱਕ ਫਾਈਲ ਚਾਰ ਚੈਨਲਾਂ ਤੱਕ ਸੀਮਤ ਨਹੀਂ ਹੈ: ਇਹ ਓਨੇ ਨਾਮ ਵਾਲੇ ਚੈਨਲ ਚੁੱਕਦੀ ਹੈ ਜਿੰਨੇ ਕੰਮ ਨੂੰ ਚਾਹੀਦੇ ਹਨ — ਡੂੰਘਾਈ, ਮੋਸ਼ਨ ਵੈਕਟਰ, ਮੈਟਸ — ਜਿਸ ਵਿੱਚ ਕੰਪਰੈਸ਼ਨ ਜ਼ਿਆਦਾਤਰ ਨੁਕਸਾਨ ਰਹਿਤ ਹੁੰਦਾ ਹੈ।",
        "ਹਰ ਚੈਨਲ ਆਪਣੀ ਕਿਸਮ ਆਪ ਚੁਣਦਾ ਹੈ: ਰੰਗ ਲਈ ਹਾਫ, ਡੂੰਘਾਈ ਲਈ ਬੱਤੀ-ਬਿੱਟ ਫਲੋਟ, ਲੇਬਲਾਂ ਲਈ ਸਾਦੇ ਪੂਰਨ ਅੰਕ ਜਿਵੇਂ ਵਸਤੂ ਪਛਾਣਕਰਤਾ, ਜਿੱਥੇ ਇੱਕ ਮੁੱਲ ਕਿਸੇ ਚੀਜ਼ ਨੂੰ ਮਾਪਣ ਦੀ ਬਜਾਏ ਉਸ ਦਾ ਨਾਮ ਰੱਖਦਾ ਹੈ।",
        "ਚੈਨਲ ਨਾਮ ਅਨੁਸਾਰ ਪਰਤਾਂ ਵਿੱਚ ਜੁੜਦੇ ਹਨ — ਇੱਥੇ ਸੁੰਦਰਤਾ ਪਾਸ, ਉੱਥੇ ਇੱਕ ਰੋਸ਼ਨੀ ਦਾ ਯੋਗਦਾਨ — ਅਤੇ ਇੱਕ ਕੰਪੋਜ਼ੀਟਰ ਅੰਦਰ ਪਹੁੰਚ ਕੇ ਇੱਕੋ ਪਰਤ ਨੂੰ ਮੁੜ ਸੰਤੁਲਿਤ ਕਰ ਸਕਦਾ ਹੈ, ਬਿਨਾਂ ਕੁਝ ਵੀ ਮੁੜ ਰੈਂਡਰ ਕੀਤੇ।",
        "ਇੱਕ ਫਾਈਲ ਇੱਕੋ ਵੇਲੇ ਦੋ ਦ੍ਰਿਸ਼ ਵੀ ਰੱਖ ਸਕਦੀ ਹੈ, ਖੱਬੀ ਅੱਖ ਅਤੇ ਸੱਜੀ ਅੱਖ, ਸਟੀਰੀਓ ਕੰਮ ਲਈ।",
        "ਅਤੇ ਹੈਡਰ ਇੱਕ ਲੇਬਲ ਦੇ ਨਾਲ-ਨਾਲ ਇੱਕ ਨੋਟਬੁੱਕ ਵੀ ਹੈ: ਇਹ ਕੈਮਰੇ ਦੀ ਸਥਿਤੀ, ਦਿਨ ਦੀ ਰੰਗ ਟਾਈਮਿੰਗ, ਇੱਥੋਂ ਤੱਕ ਕਿ ਇੱਕ ਨੋਟ ਵੀ ਚੁੱਕ ਸਕਦਾ ਹੈ ਜੋ ਠੀਕ-ਠੀਕ ਦੱਸਦਾ ਹੈ ਕਿ ਇਸ ਦੇ ਲਾਲ, ਹਰੇ ਅਤੇ ਨੀਲੇ ਪ੍ਰਾਇਮਰੀਆਂ ਦਾ ਕੀ ਅਰਥ ਹੈ।",
        "ਉਹ ਨੋਟ ਛੱਡ ਦਿਓ, ਅਤੇ ਪਾਠਕ Rec.709 ਮੰਨ ਲੈਂਦੇ ਹਨ।",
    ],
    [
        "ਪਿਕਸਲ ਖੁਦ ਦੋ ਤਰੀਕਿਆਂ ਨਾਲ ਰੱਖੇ ਜਾ ਸਕਦੇ ਹਨ।",
        "ਸਕੈਨ ਲਾਈਨਾਂ ਵਜੋਂ: ਕਤਾਰ ਦੇ ਬਾਅਦ ਕਤਾਰ, ਉੱਪਰ ਤੋਂ ਹੇਠਾਂ, ਜਿਸ ਤਰ੍ਹਾਂ ਇੱਕ ਫਰੇਮ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ।",
        "ਜਾਂ ਟਾਇਲਾਂ ਵਜੋਂ: ਛੋਟੇ ਆਇਤਾਂ ਦੀ ਇੱਕ ਜਾਲੀ, ਤਾਂ ਜੋ ਇੱਕ ਪ੍ਰੋਗਰਾਮ ਸਿੱਧਾ ਤਸਵੀਰ ਦੇ ਉਸ ਇੱਕ ਟੁਕੜੇ ਉੱਤੇ ਜਾ ਸਕੇ ਜਿਸ ਦੀ ਇਸ ਨੂੰ ਲੋੜ ਹੈ।",
        "ਇੱਕ ਟਾਇਲ ਵਾਲੀ ਫਾਈਲ ਆਪਣੀਆਂ ਛੋਟੀਆਂ ਕਾਪੀਆਂ ਵੀ ਚੁੱਕ ਸਕਦੀ ਹੈ — ਸਾਰੀ ਮਿਪ ਚੇਨ, ਉਸੇ ਫਾਈਲ ਵਿੱਚ — ਤਿਆਰ, ਤਾਂ ਜੋ ਇੱਕ ਰੈਂਡਰਰ ਇਸਨੂੰ ਇੱਕ ਟੈਕਸਚਰ ਵਜੋਂ ਵਰਤ ਸਕੇ।",
        "ਅਤੇ ਦੋ ਹਜ਼ਾਰ ਤੇਰਾਂ ਤੋਂ, ਇੱਕ ਫਾਈਲ ਇੱਕੋ ਵੇਲੇ ਕਈ ਪੂਰੀਆਂ ਤਸਵੀਰਾਂ ਰੱਖ ਸਕਦੀ ਹੈ: ਵੱਖਰੀਆਂ ਪਰਤਾਂ, ਵੱਖਰੇ ਦ੍ਰਿਸ਼, ਹਰ ਇੱਕ ਦੇ ਆਪਣੇ ਚੈਨਲ ਅਤੇ ਆਪਣਾ ਕੰਪਰੈਸ਼ਨ।",
        "ਕੁਝ ਪਿਕਸਲ ਇੱਕੋ ਮੁੱਲ ਰੱਖਣ ਤੋਂ ਇਨਕਾਰ ਕਰਦੇ ਹਨ।",
        "ਇੱਕ ਡੂੰਘਾ ਪਿਕਸਲ ਨਮੂਨਿਆਂ ਦੀ ਇੱਕ ਸੂਚੀ ਚੁੱਕਦਾ ਹੈ, ਹਰ ਇੱਕ ਆਪਣੀ ਡੂੰਘਾਈ ਉੱਤੇ: ਸਾਹਮਣੇ ਇੰਨਾ ਧੂੰਆਂ, ਇਸ ਦੇ ਪਿੱਛੇ ਅਦਾਕਾਰ, ਉਸ ਦੇ ਪਿੱਛੇ ਸੈੱਟ।",
        "ਡੂੰਘੀਆਂ ਤਸਵੀਰਾਂ ਨੂੰ ਕੰਪੋਜ਼ਿਟ ਕਰੋ, ਅਤੇ ਪਰਤਾਂ ਆਪਣੇ ਆਪ ਡੂੰਘਾਈ ਦੇ ਕ੍ਰਮ ਵਿੱਚ ਬੈਠ ਜਾਂਦੀਆਂ ਹਨ — ਕੋਈ ਹੱਥ ਨਾਲ ਬਣਾਏ ਮੈਟ ਨਹੀਂ, ਕੋਈ ਕਿਨਾਰੇ ਨਹੀਂ ਜਿੱਥੇ ਪਾਰਦਰਸ਼ੀ ਚੀਜ਼ਾਂ ਓਵਰਲੈਪ ਕਰਦੀਆਂ ਹਨ।",
        "ਇਹ ਦ੍ਰਿਸ਼ ਦੀ ਇੱਕ ਤਸਵੀਰ ਅਤੇ ਇਸ ਦੇ ਇੱਕ ਛੋਟੇ ਡਾਟਾਬੇਸ ਵਿਚਕਾਰ ਫਰਕ ਹੈ।",
    ],
    [
        "ਇੰਨੀਆਂ ਅਮੀਰ ਫਾਈਲਾਂ ਜੇ ਇੰਨੀਆਂ ਵੱਡੀਆਂ ਵੀ ਹੁੰਦੀਆਂ ਤਾਂ ਬੇਕਾਰ ਹੋ ਜਾਂਦੀਆਂ, ਇਸ ਲਈ ਫਾਰਮੈਟ ਸੰਗੋੜਦਾ ਹੈ — ਸਾਵਧਾਨੀ ਨਾਲ।",
        "ਇਸ ਦਾ ਜ਼ਿਆਦਾਤਰ ਕੰਪਰੈਸ਼ਨ ਨੁਕਸਾਨ ਰਹਿਤ ਹੈ: ਡੀਕੋਡ ਕਰੋ, ਅਤੇ ਹਰ ਸੰਖਿਆ ਠੀਕ-ਠੀਕ ਵਾਪਸ ਆਉਂਦੀ ਹੈ।",
        "ਦਾਣੇਦਾਰ ਫਿਲਮ ਸਕੈਨਾਂ ਉੱਤੇ ਇਸ ਦਾ ਸਭ ਤੋਂ ਵਧੀਆ ਇੱਕ ਵੇਵਲੈੱਟ ਸਕੀਮ ਹੈ ਜਿਸਨੂੰ Piz ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਜੋ ਇੱਕ ਫੋਟੋਗ੍ਰਾਫਿਕ ਫਰੇਮ ਨੂੰ ਇਸ ਦੇ ਕੱਚੇ ਆਕਾਰ ਦੇ ਪੈਂਤੀ ਅਤੇ ਪਚਵੰਜਾ ਪ੍ਰਤੀਸ਼ਤ ਦੇ ਵਿਚਕਾਰ ਲਿਆ ਸਕਦੀ ਹੈ।",
        "Zip ਕੰਪਰੈਸ਼ਨ ਇੱਕੋ ਵੇਲੇ ਸੋਲਾਂ ਸਕੈਨ ਲਾਈਨਾਂ ਉੱਤੇ ਕੰਮ ਕਰਦਾ ਹੈ; ਸਾਦਾ ਰਨ-ਲੈਂਥ ਏਨਕੋਡਿੰਗ ਸਮਤਲ ਕਲਾ ਲਈ ਕੰਮ ਆਉਂਦਾ ਹੈ।",
        "ਨੁਕਸਾਨ ਵਾਲੀ ਸ਼ੈਲਫ ਛੋਟੀ ਹੈ, ਅਤੇ ਆਪਣੇ ਸੌਦੇ ਬਾਰੇ ਇਮਾਨਦਾਰ ਹੈ।",
        "B44 ਹਾਫ ਡਾਟੇ ਨੂੰ ਇਸ ਦੇ ਆਕਾਰ ਦੇ ਇੱਕ ਨਿਸ਼ਚਿਤ ਚੁਤਾਲੀ ਪ੍ਰਤੀਸ਼ਤ ਉੱਤੇ ਪੈਕ ਕਰਦਾ ਹੈ — ਹਰ ਫਰੇਮ ਲਈ ਉਹੀ ਆਕਾਰ, ਜੋ ਇਸਨੂੰ ਅਸਲ ਸਮੇਂ ਵਿੱਚ ਚਲਾਉਣ ਲਈ ਕਾਫ਼ੀ ਤੇਜ਼ ਬਣਾਉਂਦਾ ਹੈ।",
        "PXR24 ਬੱਤੀ-ਬਿੱਟ ਫਲੋਟ ਚੈਨਲਾਂ ਨੂੰ ਚੌਵੀ ਬਿੱਟਾਂ ਤੱਕ ਕੱਟਦਾ ਹੈ, ਅਤੇ ਹਾਫ ਚੈਨਲਾਂ ਨੂੰ ਅਛੂਤਾ ਛੱਡ ਦਿੰਦਾ ਹੈ।",
        "ਅਤੇ DreamWorks ਨੇ ਬਾਅਦ ਵਿੱਚ DWA ਦਾ ਯੋਗਦਾਨ ਦਿੱਤਾ, ਇੱਕ ਨੁਕਸਾਨ ਵਾਲੀ ਸਕੀਮ ਜਿਸ ਵਿੱਚ ਇੱਕ ਗੁਣਵੱਤਾ ਡਾਇਲ ਹੈ।",
        "ਫਾਰਮੈਟ ਦੇ ਉੱਪਰ ਖੁਦ ਕਾਰਜ ਮਿਆਰ ਬੈਠਾ ਹੈ: ACES ਆਪਣੀਆਂ ਨਿਰਮਾਣ ਤਸਵੀਰਾਂ ਨੂੰ EXR ਫਾਈਲਾਂ ਵਿੱਚ ਹਾਫ ਫਲੋਟ ਵਜੋਂ ਰੱਖਦਾ ਹੈ — ACES ਕੰਟੇਨਰ ਇਹੀ ਫਾਰਮੈਟ ਹੈ, ਇੱਕ ਨਾਮ ਟੈਗ ਪਾਇਆ ਹੋਇਆ।",
        "ਅਗਲੇ ਐਪੀਸੋਡ ਦੇ ਪਿੱਛੇ ਦੀ ਸਹਿਜ ਬੁੱਧੀ ਇਸ ਸਭ ਤੋਂ ਪੁਰਾਣੀ ਹੈ।",
        "OpenEXR ਤੋਂ ਸਾਲਾਂ ਪਹਿਲਾਂ, Radiance ਤਸਵੀਰ ਫਾਰਮੈਟ ਪਹਿਲਾਂ ਹੀ ਤਿੰਨ ਰੰਗ ਚੈਨਲਾਂ ਵਿੱਚ ਇੱਕੋ ਘਾਤ ਅੰਕ ਸਾਂਝਾ ਕਰ ਰਿਹਾ ਸੀ।",
        "ਉਸ ਆਕਾਰ ਨੂੰ ਯਾਦ ਰੱਖੋ।",
        "ਇਹ ਵਾਪਸ ਆਉਂਦਾ ਹੈ — ਇੱਕ GPU ਟੈਕਸਚਰ ਵਿੱਚ ਸੰਗੜਿਆ ਹੋਇਆ।",
        "ਜਿੱਥੇ ਹਾਰਡਵੇਅਰ ਤੁਹਾਨੂੰ ਸਿਰਫ ਇੱਕ ਸਾਧਾਰਨ ਅੱਠ-ਬਿੱਟ ਟੈਕਸਚਰ ਅਤੇ ਇੱਕ ਅਲਫ਼ਾ ਚੈਨਲ ਦਿੰਦਾ ਹੈ, ਤੁਸੀਂ ਇਸ ਦੀ ਬਜਾਏ ਸੀਮਾ ਨੂੰ ਉਸ ਆਕਾਰ ਵਿੱਚ ਲੁਕ-ਛਿਪ ਕੇ ਪਾਰ ਕਰਦੇ ਹੋ।",
        "ਅਤੇ ਇਹ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ RGBM ਆਉਂਦਾ ਹੈ।",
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
        with open(os.path.join(SUBS, f"openexr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "openexr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "A Format from a Film Studio",
              2: "As Many Channels as the Work Needs",
              3: "Scan Lines, Tiles, and Deep Pixels",
              4: "Squeezed Without Loss, and the Shape That Comes Back"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is OpenEXR? ({NAMES[lang]})",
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
