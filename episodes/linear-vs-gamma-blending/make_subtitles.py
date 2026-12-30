"""Subtitles for the episode — What is Linear vs Gamma Blending?

Created Dec 21, 2026, with the episode (Ep63 of the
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

Outputs: subtitles/linear-vs-gamma-blending.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella
shifts them by the intro-card duration when embedding)
plus subtitles/linear-vs-gamma-blending.en.studio.srt (English, pre-shifted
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
        "L'épisode huit a terminé son passage sur la fusion par un avertissement : fondez dans les valeurs stockées, encodées, et les chevauchements translucides sortent trop sombres, avec une frange visible là où ils se rencontrent.",
        "Cet épisode retourne au bogue dans son autre demeure : la composition, où les calques sont empilés à la main et la fusion est pondérée par l'alpha.",
        'Les valeurs dans une image ordinaire ne sont pas de la lumière.',
        "Elles sont encodées en gamma — compressées par une courbe de puissance afin que peu de bits soient dépensés là où l'œil est le plus sensible, le marché que cette série a conclu dès les épisodes SDR.",
        "La composition n'est rien d'autre que de l'arithmétique : des moyennes pondérées par la couverture, pixel après pixel, calque après calque.",
        "Exécutez la moyenne sur les nombres encodés et chaque bord translucide, chaque ombre douce, chaque chevauchement hérite de l'erreur.",
    ],
    [
        'Prenez le code du milieu : zéro virgule cinq, cent vingt-huit sur un cadran huit bits — la valeur que tout le monde appelle gris à cinquante pour cent.',
        "Comme lumière, elle n'est rien de tel.",
        "Défaites l'encodage, avec l'exposant habituel d'environ deux virgule deux, et zéro virgule cinq devient environ zéro virgule deux deux : environ un cinquième de la lumière, pas la moitié.",
        "Une vraie moitié de la lumière s'encode à zéro virgule sept trois — cent quatre-vingt-six sur le cadran.",
        "La moitié de la lumière peut se construire à la main, sans aucune arithmétique : un fin damier, la moitié de ses cases pleinement allumées et l'autre moitié éteintes, envoie exactement la moitié de la lumière, par construction.",
        'Plissez les yeux devant lui.',
        'Plisser les yeux brouille les cases ensemble, et votre œil reçoit leur moyenne — un gris plat.',
        "Ce gris n'est pas le code du milieu.",
        "C'est la pastille la plus claire — celle à cent quatre-vingt-six.",
        'Maintenant exécutez la composition la plus simple qui soit : noir et blanc, à cinquante pour cent de couverture.',
        "En lumière linéaire, la réponse est la moitié de la lumière, qui se ré-encode pour l'affichage à cent quatre-vingt-six.",
        "Faites plutôt la moyenne des codes encodés et la réponse est cent vingt-huit — un mélange visiblement, mesurablement trop sombre, plus sombre que la physique qu'il prétend mélanger.",
        'Chaque dégradé, chaque bord anti-crénelé, chaque pixel semi-transparent dans chaque composition est cette moyenne, calculée quelque part.',
    ],
    [
        'La fusion opaque peut parfois cacher cette erreur.',
        "L'alpha ne le peut pas, parce que l'alpha la vise.",
        "Src-over pondère le premier plan par sa couverture et l'arrière-plan par ce que le premier plan laisse ouvert — et quand les deux couleurs sont encodées, les poids sont appliqués aux mauvaises quantités, d'une quantité qui change avec la couverture.",
        "À couverture pleine ou zéro, l'erreur s'évanouit.",
        "Entre les deux — exactement là où vivent les bords, la fumée, le verre et les ombres douces — elle culmine : le chevauchement sort trop sombre, et sa teinte se déplace, parce que l'erreur de chaque canal dépend des propres valeurs de ce canal.",
        'La frange est la signature : une couture sombre traçant chaque frontière translucide.',
        "La prémultiplication est entraînée aussi — multipliez la couleur par l'alpha dans l'espace gamma et la couleur stockée est fausse avant même que la fusion commence, et c'est pourquoi l'ordre correct est fixe : prémultiplier dans l'espace linéaire, puis encoder.",
        "Pourtant la composition dans l'espace gamma est partout, parce que pendant des décennies c'était l'option abordable : les pipelines huit bits ont été construits autour des valeurs stockées, et l'erreur est polie — elle assombrit et frange au lieu de briser l'image carrément.",
        "Beaucoup de logiciels livrés fondent encore dans l'espace gamma à ce jour, et leurs ombres douces portent la couture.",
    ],
    [
        "Décodez tout en lumière linéaire à l'entrée.",
        'Composez là, dans des valeurs proportionnelles à la lumière.',
        "Gardez les tampons de travail en virgule flottante, où rien n'écrête et rien n'est arrondi en plein vol.",
        "Encodez exactement une fois, à la fin, pour l'affichage.",
        "Un canal reste en dehors de l'encodage : l'alpha lui-même.",
        "L'alpha n'est pas une luminosité.",
        "C'est une fraction de couverture — une quantité géométrique — et il est transporté linéairement dans les deux mondes, parce que l'encoder corromprait les poids que le pipeline existe pour protéger.",
        "C'est pourquoi le monde moderne du rendu, qui vit en virgule flottante linéaire par rapport à la scène de la première lumière à la cartographie tonale finale, réussit la composition presque par accident — et pourquoi l'éditeur huit bits, composant dans l'espace gamma, doit être éduqué.",
        "Il y a six épisodes, l'alpha n'était que le nombre qui mélange.",
        "Il s'avère être là où la couleur, la couverture et la lumière se rencontrent toutes.",
        "Ce qui fait tourner ce pipeline pour gagner sa vie, c'est là où la série va ensuite : Color in Software — les outils gérés en couleur du métier, en commençant par l'espace de couleur de travail.",
    ]
]

ES = [
    [
        'El episodio ocho terminó su parte de mezcla con una advertencia: mezcla en los valores almacenados, codificados, y las superposiciones translúcidas salen demasiado oscuras, con una franja visible donde se encuentran.',
        'Este episodio vuelve al error en su otro hogar: la composición, donde las capas se apilan a mano y la mezcla está ponderada por el alfa.',
        'Los valores en una imagen ordinaria no son luz.',
        'Están codificados en gamma: comprimidos por una curva de potencia para que pocos bits se gasten donde el ojo es más sensible, el trato que esta serie hizo en los episodios SDR.',
        'La composición no es más que aritmética: promedios ponderados por la cobertura, píxel tras píxel, capa tras capa.',
        'Ejecuta el promedio sobre los números codificados y cada borde translúcido, cada sombra suave, cada superposición hereda el error.',
    ],
    [
        'Toma el código del medio: punto cinco, uno veintiocho en un dial de ocho bits: el valor que todos llaman gris al cincuenta por ciento.',
        'Como luz, no es nada de eso.',
        'Deshaz la codificación, con el exponente habitual de unos dos punto dos, y punto cinco se convierte en aproximadamente punto dos dos: cerca de un quinto de la luz, no la mitad.',
        'Una verdadera mitad de la luz se codifica en punto siete tres: uno ochenta y seis en el dial.',
        'La mitad de la luz se puede construir a mano, sin aritmética alguna: un fino tablero de damas, con la mitad de sus casillas totalmente encendidas y la otra mitad apagadas, envía exactamente la mitad de la luz, por construcción.',
        'Entrecierra los ojos ante él.',
        'Entrecerrar los ojos difumina las casillas juntas, y tu ojo recibe su promedio: un gris plano.',
        'Ese gris no es el código del medio.',
        'Es la muestra más brillante: la de uno ochenta y seis.',
        'Ahora ejecuta la composición más simple que hay: blanco y negro, al cincuenta por ciento de cobertura.',
        'En luz lineal la respuesta es la mitad de la luz, que se recodifica para mostrar como uno ochenta y seis.',
        'Promedia en cambio los códigos codificados y la respuesta es uno veintiocho: una mezcla visible y mediblemente demasiado oscura, más oscura que la física que dice mezclar.',
        'Cada degradado, cada borde suavizado, cada píxel semitransparente en cada composición es este promedio, calculado en alguna parte.',
    ],
    [
        'La mezcla opaca a veces puede esconder este error.',
        'El alfa no puede, porque el alfa lo apunta.',
        'Src-over pondera el primer plano por su cobertura y el fondo por lo que el primer plano deja abierto, y cuando ambos colores están codificados, los pesos se aplican a las cantidades equivocadas, en una cantidad que cambia con la cobertura.',
        'A cobertura plena o cero el error se desvanece.',
        'En el medio —exactamente donde viven los bordes, el humo, el cristal y las sombras suaves— alcanza su pico: la superposición sale demasiado oscura, y su tono se desplaza, porque el error de cada canal depende de los propios valores de ese canal.',
        'La franja es la firma: una costura oscura que traza cada frontera translúcida.',
        'La premultiplicación también es arrastrada: multiplica color por alfa en el espacio gamma y el color almacenado ya está mal antes de que la mezcla siquiera empiece, y por eso el orden correcto es fijo: premultiplicar en el espacio lineal, luego codificar.',
        'Aun así, la composición en el espacio gamma está en todas partes, porque durante décadas fue la opción asequible: las tuberías de ocho bits se construyeron alrededor de los valores almacenados, y el error es educado: oscurece y crea franjas en lugar de romper la imagen por completo.',
        'Mucho software distribuido mezcla en el espacio gamma hasta el día de hoy, y sus sombras suaves llevan la costura.',
    ],
    [
        'Decodifica todo a luz lineal a la entrada.',
        'Compon ahí, en valores proporcionales a la luz.',
        'Mantén los búferes de trabajo en flotante, donde nada se recorta y nada se redondea en pleno vuelo.',
        'Codifica exactamente una vez, al final, para la pantalla.',
        'Un canal se queda fuera de la codificación: el propio alfa.',
        'El alfa no es un brillo.',
        'Es una fracción de cobertura —una cantidad geométrica— y se transporta linealmente en ambos mundos, porque codificarlo corrompería los pesos que la tubería existe para proteger.',
        'Por eso el mundo moderno del renderizado, que vive en flotante lineal de escena desde la primera luz hasta el mapa tonal final, acierta la composición casi por accidente, y por eso el editor de ocho bits, componiendo en el espacio gamma, tiene que ser enseñado.',
        'Hace seis episodios, el alfa era solo el número que mezcla.',
        'Resulta ser donde el color, la cobertura y la luz se encuentran todos.',
        'Lo que hace funcionar esta tubería para ganarse la vida es adonde va la serie a continuación: Color in Software —las herramientas con gestión de color del oficio, empezando por el espacio de color de trabajo.',
    ]
]

IT = [
    [
        "L'episodio otto ha chiuso il suo passaggio sulla fusione con un avvertimento: fondete nei valori memorizzati, codificati, e le sovrapposizioni traslucide escono troppo scure, con una frangia visibile dove si incontrano.",
        "Questo episodio ritorna al bug nella sua altra casa: la composizione, dove i livelli sono impilati a mano e la fusione è pesata dall'alfa.",
        "I valori in un'immagine ordinaria non sono luce.",
        "Sono codificati in gamma — compressi da una curva di potenza così che pochi bit siano spesi dove l'occhio è più sensibile, il patto che questa serie ha stretto fin dagli episodi SDR.",
        "La composizione non è altro che aritmetica: medie ponderate per la copertura, pixel dopo pixel, livello dopo livello.",
        "Eseguite la media sui numeri codificati e ogni bordo traslucido, ogni ombra morbida, ogni sovrapposizione eredita l'errore.",
    ],
    [
        'Prendete il codice di mezzo: zero virgola cinque, centoventotto su un quadrante a otto bit — il valore che tutti chiamano grigio al cinquanta per cento.',
        'Come luce, non è niente del genere.',
        'Annullate la codifica, con il solito esponente di circa due virgola due, e zero virgola cinque diventa circa zero virgola due due: circa un quinto della luce, non la metà.',
        'Una vera metà della luce si codifica a zero virgola sette tre — centottantasei sul quadrante.',
        'Metà della luce si può costruire a mano, senza alcuna aritmetica: una fine scacchiera, con metà delle sue caselle completamente accese e metà spente, emette esattamente metà della luce, per costruzione.',
        'Strizzate gli occhi davanti a essa.',
        'Strizzare gli occhi sfuma le caselle insieme, e il vostro occhio riceve la loro media — un grigio piatto.',
        'Quel grigio non è il codice di mezzo.',
        'È la pastiglia più chiara — quella a centottantasei.',
        'Ora eseguite la composizione più semplice che esista: nero e bianco, al cinquanta per cento di copertura.',
        'In luce lineare la risposta è metà della luce, che si ri-codifica per la visualizzazione come centottantasei.',
        'Fate invece la media dei codici codificati e la risposta è centoventotto — una fusione visibilmente, misurabilmente troppo scura, più scura della fisica che pretende di mescolare.',
        'Ogni gradiente, ogni bordo anti-alias, ogni pixel semitrasparente in ogni composizione è questa media, calcolata da qualche parte.',
    ],
    [
        'La fusione opaca a volte può nascondere questo errore.',
        "L'alfa non può, perché l'alfa lo mira.",
        'Src-over pesa il primo piano per la sua copertura e lo sfondo per ciò che il primo piano lascia aperto — e quando entrambi i colori sono codificati, i pesi sono applicati alle quantità sbagliate, di una quantità che cambia con la copertura.',
        "A copertura piena o zero, l'errore svanisce.",
        "Nel mezzo — esattamente dove vivono bordi, fumo, vetro e ombre morbide — raggiunge il picco: la sovrapposizione esce troppo scura, e la sua tonalità si sposta, perché l'errore di ogni canale dipende dai valori propri di quel canale.",
        'La frangia è la firma: una cucitura scura che traccia ogni confine traslucido.',
        "Anche la premoltiplicazione è trascinata dentro — moltiplicate il colore per l'alfa nello spazio gamma e il colore memorizzato è sbagliato prima ancora che la fusione cominci, ed è per questo che l'ordine corretto è fisso: premoltiplicare nello spazio lineare, poi codificare.",
        "Eppure la composizione nello spazio gamma è ovunque, perché per decenni è stata l'opzione abbordabile: le pipeline a otto bit sono state costruite intorno ai valori memorizzati, e l'errore è educato — scurisce e sfrangia invece di rompere l'immagine del tutto.",
        'Molto software distribuito fonde ancora oggi nello spazio gamma, e le sue ombre morbide portano la cucitura.',
    ],
    [
        "Decodificate tutto in luce lineare all'ingresso.",
        'Componete lì, in valori proporzionali alla luce.',
        'Tenete i buffer di lavoro in virgola mobile, dove niente viene tagliato e niente viene arrotondato in volo.',
        'Codificate esattamente una volta, alla fine, per il display.',
        "Un canale resta fuori dalla codifica: l'alfa stesso.",
        "L'alfa non è una luminosità.",
        'È una frazione di copertura — una quantità geometrica — ed è trasportato linearmente in entrambi i mondi, perché codificarlo corromperebbe i pesi che la pipeline esiste per proteggere.',
        "Ecco perché il mondo moderno del rendering, che vive in virgola mobile lineare di scena dalla prima luce alla mappatura tonale finale, azzecca la composizione quasi per caso — e perché l'editor a otto bit, componendo nello spazio gamma, deve essere educato.",
        "Sei episodi fa, l'alfa era solo il numero che fonde.",
        'Si scopre che è il punto dove colore, copertura e luce si incontrano tutti.',
        'Ciò che fa funzionare questa pipeline per mestiere è dove la serie va ora: Color in Software — gli strumenti a colori gestiti del settore, a cominciare dallo spazio colore di lavoro.',
    ]
]

PT_BR = [
    [
        'O episódio oito terminou sua parte de mistura com um aviso: misture nos valores armazenados, codificados, e as sobreposições translúcidas saem escuras demais, com uma franja visível onde elas se encontram.',
        'Este episódio retorna ao bug em sua outra casa: a composição, onde as camadas são empilhadas à mão e a mistura é ponderada pelo alfa.',
        'Os valores em uma imagem comum não são luz.',
        'Eles são codificados em gama — comprimidos por uma curva de potência para que poucos bits sejam gastos onde o olho é mais sensível, o acordo que esta série fez lá nos episódios SDR.',
        'A composição não é nada além de aritmética: médias ponderadas pela cobertura, pixel após pixel, camada após camada.',
        'Rode a média sobre os números codificados e cada borda translúcida, cada sombra suave, cada sobreposição herda o erro.',
    ],
    [
        'Pegue o código do meio: ponto cinco, um dois oito em um mostrador de oito bits — o valor que todo mundo chama de cinza de cinquenta por cento.',
        'Como luz, ele não é nada disso.',
        'Desfaça a codificação, com o expoente usual de cerca de dois ponto dois, e ponto cinco vira aproximadamente ponto dois dois: cerca de um quinto da luz, não metade.',
        'Uma verdadeira metade da luz codifica em ponto sete três — um oito seis no mostrador.',
        'Metade da luz pode ser construída à mão, sem aritmética nenhuma: um fino tabuleiro de xadrez, com metade dos seus quadrados totalmente acesos e metade apagados, envia exatamente metade da luz, por construção.',
        'Aperte os olhos para ele.',
        'Apertar os olhos borra os quadrados juntos, e seu olho recebe a média deles — um cinza plano.',
        'Esse cinza não é o código do meio.',
        'É a amostra mais clara — a de um oito seis.',
        'Agora rode a composição mais simples que existe: preto e branco, com cinquenta por cento de cobertura.',
        'Em luz linear, a resposta é metade da luz, que recodifica para exibição como um oito seis.',
        'Tire a média dos códigos codificados, em vez disso, e a resposta é um dois oito — uma mistura visível e mensuravelmente escura demais, mais escura que a física que ela afirma misturar.',
        'Cada gradiente, cada borda suavizada, cada pixel semitransparente em cada composição é essa média, calculada em algum lugar.',
    ],
    [
        'A mistura opaca às vezes consegue esconder esse erro.',
        'O alfa não consegue, porque o alfa o mira.',
        'Src-over pondera o primeiro plano pela sua cobertura e o fundo pelo que o primeiro plano deixa aberto — e quando as duas cores estão codificadas, os pesos são aplicados às quantidades erradas, por uma quantidade que muda com a cobertura.',
        'Com cobertura total ou zero, o erro desaparece.',
        'No meio — exatamente onde vivem bordas, fumaça, vidro e sombras suaves — ele atinge o pico: a sobreposição sai escura demais, e seu tom muda, porque o erro de cada canal depende dos valores do próprio canal.',
        'A franja é a assinatura: uma costura escura traçando cada fronteira translúcida.',
        'A pré-multiplicação também é arrastada — multiplique cor por alfa no espaço gama e a cor armazenada está errada antes mesmo de a mistura começar, e é por isso que a ordem correta é fixa: pré-multiplicar no espaço linear, depois codificar.',
        'Ainda assim, a composição em espaço gama está em todo lugar, porque por décadas foi a opção acessível: pipelines de oito bits foram construídos em torno dos valores armazenados, e o erro é educado — ele escurece e cria franjas em vez de quebrar a imagem de uma vez.',
        'Muito software lançado mistura em espaço gama até hoje, e suas sombras suaves carregam a costura.',
    ],
    [
        'Decodifique tudo para luz linear na entrada.',
        'Componha lá, em valores proporcionais à luz.',
        'Mantenha os buffers de trabalho em ponto flutuante, onde nada corta e nada é arredondado em pleno voo.',
        'Codifique exatamente uma vez, no final, para a exibição.',
        'Um canal fica fora da codificação: o próprio alfa.',
        'O alfa não é um brilho.',
        'Ele é uma fração de cobertura — uma quantidade geométrica — e é carregado linearmente nos dois mundos, porque codificá-lo corromperia os pesos que o pipeline existe para proteger.',
        'É por isso que o mundo moderno da renderização, que vive em ponto flutuante linear de cena da primeira luz ao mapa de tom final, acerta a composição quase por acidente — e por isso o editor de oito bits, compondo em espaço gama, precisa ser ensinado.',
        'Seis episódios atrás, o alfa era só o número que mescla.',
        'Ele acaba sendo onde cor, cobertura e luz se encontram.',
        'O que roda esse pipeline para viver é para onde a série vai a seguir: Color in Software — as ferramentas com gerenciamento de cor do ofício, começando pelo espaço de cor de trabalho.',
    ]
]

PT_PT = [
    [
        'O episódio oito terminou a sua parte de mistura com um aviso: misture nos valores guardados, codificados, e as sobreposições translúcidas saem demasiado escuras, com uma franja visível onde se encontram.',
        'Este episódio regressa ao bug na sua outra casa: a composição, onde as camadas são empilhadas à mão e a mistura é ponderada pelo alfa.',
        'Os valores numa imagem comum não são luz.',
        'São codificados em gama — comprimidos por uma curva de potência para que poucos bits sejam gastos onde o olho é mais sensível, o acordo que esta série fez lá nos episódios SDR.',
        'A composição não passa de aritmética: médias ponderadas pela cobertura, pixel após pixel, camada após camada.',
        'Corra a média sobre os números codificados e cada contorno translúcido, cada sombra suave, cada sobreposição herda o erro.',
    ],
    [
        'Pegue no código do meio: ponto cinco, um dois oito num mostrador de oito bits — o valor a que toda a gente chama cinzento de cinquenta por cento.',
        'Como luz, ele não é nada disso.',
        'Desfaça a codificação, com o expoente habitual de cerca de dois ponto dois, e ponto cinco torna-se aproximadamente ponto dois dois: cerca de um quinto da luz, não metade.',
        'Uma verdadeira metade da luz codifica em ponto sete três — um oito seis no mostrador.',
        'Metade da luz pode ser construída à mão, sem aritmética nenhuma: um fino tabuleiro de xadrez, com metade dos seus quadrados totalmente acesos e metade apagados, envia exatamente metade da luz, por construção.',
        'Semicerre os olhos para ele.',
        'Semicerrar os olhos borra os quadrados juntos, e o seu olho recebe a média deles — um cinzento plano.',
        'Esse cinzento não é o código do meio.',
        'É a amostra mais clara — a de um oito seis.',
        'Agora corra a composição mais simples que existe: preto e branco, com cinquenta por cento de cobertura.',
        'Em luz linear, a resposta é metade da luz, que recodifica para exibição como um oito seis.',
        'Faça antes a média dos códigos codificados e a resposta é um dois oito — uma mistura visível e mensuravelmente demasiado escura, mais escura do que a física que afirma misturar.',
        'Cada gradiente, cada contorno suavizado, cada pixel semitransparente em cada composição é esta média, calculada algures.',
    ],
    [
        'A mistura opaca por vezes consegue esconder este erro.',
        'O alfa não consegue, porque o alfa aponta-o.',
        'Src-over pondera o primeiro plano pela sua cobertura e o fundo por aquilo que o primeiro plano deixa aberto — e quando ambas as cores estão codificadas, os pesos são aplicados às quantidades erradas, numa quantidade que muda com a cobertura.',
        'Com cobertura total ou zero, o erro desaparece.',
        'No meio — exatamente onde vivem contornos, fumo, vidro e sombras suaves — ele atinge o pico: a sobreposição sai demasiado escura, e a sua tonalidade desloca-se, porque o erro de cada canal depende dos valores do próprio canal.',
        'A franja é a assinatura: uma costura escura a traçar cada fronteira translúcida.',
        'A pré-multiplicação também é arrastada — multiplique cor por alfa no espaço gama e a cor guardada está errada antes de a mistura sequer começar, e é por isso que a ordem correta é fixa: pré-multiplicar no espaço linear, depois codificar.',
        'Ainda assim, a composição em espaço gama está por todo o lado, porque durante décadas foi a opção acessível: pipelines de oito bits foram construídos em torno dos valores guardados, e o erro é educado — escurece e cria franjas em vez de partir a imagem de uma vez.',
        'Muito software distribuído mistura em espaço gama até hoje, e as suas sombras suaves carregam a costura.',
    ],
    [
        'Descodifique tudo para luz linear à entrada.',
        'Componha lá, em valores proporcionais à luz.',
        'Mantenha os buffers de trabalho em vírgula flutuante, onde nada corta e nada é arredondado em pleno voo.',
        'Codifique exatamente uma vez, no final, para o ecrã.',
        'Um canal fica fora da codificação: o próprio alfa.',
        'O alfa não é um brilho.',
        'É uma fração de cobertura — uma quantidade geométrica — e é transportado linearmente em ambos os mundos, porque codificá-lo corromperia os pesos que o pipeline existe para proteger.',
        'É por isso que o mundo moderno da renderização, que vive em vírgula flutuante linear de cena da primeira luz ao mapa de tom final, acerta a composição quase por acidente — e por isso o editor de oito bits, a compor em espaço gama, tem de ser ensinado.',
        'Há seis episódios, o alfa era apenas o número que mistura.',
        'Afinal, é onde cor, cobertura e luz se encontram todas.',
        'O que executa este pipeline para viver é para onde a série vai a seguir: Color in Software — as ferramentas com gestão de cor do ofício, começando pelo espaço de cor de trabalho.',
    ]
]

ZH = [
    [
        '第八集在讲混合的那一段结尾给了一个警告：在存下来的编码值里混合，半透明的重叠处会出来得太暗，在它们相遇的地方有一条看得见的条纹。',
        '这一集回到那个 bug 在另一个家里的样子：合成，在那里图层是手工堆叠的，混合由阿尔法加权。',
        '一幅普通图像里的值不是光。',
        '它们是伽马编码的——被一条幂曲线压缩，好让少量的比特花在眼睛最敏感的地方，这是本系列在 SDR 各集里做成的交易。',
        '合成无非就是算术：按覆盖率加权的平均，一个像素接一个像素，一个图层接一个图层。',
        '在编码数字上做这个平均，每一个半透明边缘、每一片柔和阴影、每一处重叠都会继承这个错误。',
    ],
    [
        '取中间的那个码：零点五，在八位刻度盘上是一二八——人人都称之为百分之五十灰的那个值。',
        '作为光，它根本不是那么回事。',
        '把编码解开，用通常的约二点二的指数，零点五变成大约零点二二：大约是五分之一的光，不是二分之一。',
        '真正的二分之一的光，编码出来是零点七三——刻度盘上的一八六。',
        '一半的光可以用手搭出来，完全不用算术：一块细密的棋盘格，一半格子全开、一半全关，按构造就恰好送出一半的光。',
        '眯起眼睛看它。',
        '眯起眼睛会把格子糊在一起，你的眼睛接收到的是它们的平均——一片平坦的灰。',
        '那片灰不是中间的那个码。',
        '它是更亮的那一块——一八六的那一块。',
        '现在运行最简单的合成：黑与白，百分之五十的覆盖率。',
        '在线性光里，答案是二分之一的光，重新编码用于显示是一八六。',
        '改为对编码的码求平均，答案是一二八——一种看得见、量得出的太暗的混合，比它声称要混合的物理还要暗。',
        '每一个渐变、每一条抗锯齿边缘、每一幅合成里的每一个半透明像素，都是这个平均，在某处被计算出来。',
    ],
    [
        '不透明的混合有时能藏住这个错误。',
        '阿尔法藏不住，因为阿尔法瞄准了它。',
        'Src-over 按前景的覆盖率给前景加权，按前景留下的空缺给背景加权——而当两种颜色都被编码时，权重被施加到了错误的量上，错误量随覆盖率变化。',
        '在全覆盖或零覆盖时，错误消失。',
        '在中间——正是边缘、烟雾、玻璃和柔和阴影所在的地方——它达到峰值：重叠处出来得太暗，色调也偏移，因为每个通道的错误取决于那个通道自己的值。',
        '条纹就是签名：一条深色的接缝，描出每一条半透明边界。',
        '预乘也被拖了进来——在伽马空间里把颜色乘以阿尔法，存下的颜色在混合开始之前就已经错了，这就是为什么正确的顺序是固定的：在线性空间里预乘，然后编码。',
        '然而伽马空间合成无处不在，因为几十年来它是负担得起的选项：八位管线是围绕存下的值建起来的，而这个错误很有礼貌——它只是变暗和起条纹，而不是把画面彻底弄坏。',
        '许多已经发布的软件直到今天仍在伽马空间里混合，它们的柔和阴影带着那条接缝。',
    ],
    [
        '在入口处把一切解码为线性光。',
        '在那里合成，在与光成正比的值里。',
        '把工作缓冲区保持在浮点里，在那里什么都不削顶，什么都不会在半途被舍入。',
        '只在最后、为显示编码恰好一次。',
        '有一个通道留在编码之外：阿尔法本身。',
        '阿尔法不是一种亮度。',
        '它是一个覆盖率的分数——一个几何量——它在两个世界里都被线性地携带，因为给它编码会腐蚀这条管线存在就是为了保护的那些权重。',
        '这就是为什么现代渲染世界——从第一束光到最终的色调映射都活在场景线性的浮点里——几乎是偶然地把合成做对了，也是为什么八位编辑器、在伽马空间里合成，必须被教导。',
        '六集之前，阿尔法只是那个负责混合的数字。',
        '它原来是颜色、覆盖率和光全都相遇的地方。',
        '靠运行这条管线谋生的东西，正是本系列接下来要去的地方：Color in Software——这个行业里管理颜色的工具，从工作色彩空间开始。',
    ]
]

PA = [
    [
        'ਐਪੀਸੋਡ ਅੱਠ ਨੇ ਆਪਣੇ ਮਿਸ਼ਰਣ ਵਾਲੇ ਹਿੱਸੇ ਦਾ ਅੰਤ ਇੱਕ ਚੇਤਾਵਨੀ ਨਾਲ ਕੀਤਾ: ਸੰਭਾਲੇ ਹੋਏ, ਏਨਕੋਡ ਕੀਤੇ ਮੁੱਲਾਂ ਵਿੱਚ ਮਿਲਾਓ, ਅਤੇ ਪਾਰਭਾਸੀ ਓਵਰਲੈਪ ਬਹੁਤ ਹਨੇਰੇ ਨਿਕਲਦੇ ਹਨ, ਇੱਕ ਦਿੱਖਣ ਵਾਲੀ ਫਰਿੰਜ ਨਾਲ ਜਿੱਥੇ ਉਹ ਮਿਲਦੇ ਹਨ।',
        'ਇਹ ਐਪੀਸੋਡ ਬੱਗ ਕੋਲ ਇਸ ਦੇ ਦੂਜੇ ਘਰ ਵਿੱਚ ਵਾਪਸ ਆਉਂਦਾ ਹੈ: ਕੰਪੋਜ਼ਿਟਿੰਗ, ਜਿੱਥੇ ਪਰਤਾਂ ਹੱਥ ਨਾਲ ਢੇਰ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ ਅਤੇ ਮਿਸ਼ਰਣ ਐਲਫ਼ਾ ਦੁਆਰਾ ਭਾਰਿਆ ਜਾਂਦਾ ਹੈ।',
        'ਇੱਕ ਆਮ ਤਸਵੀਰ ਵਿੱਚ ਮੁੱਲ ਰੋਸ਼ਨੀ ਨਹੀਂ ਹਨ।',
        'ਉਹ ਗਾਮਾ-ਏਨਕੋਡ ਕੀਤੇ ਹਨ — ਇੱਕ ਪਾਵਰ ਵਕਰ ਦੁਆਰਾ ਸੰਕੁਚਿਤ ਕੀਤੇ ਤਾਂ ਜੋ ਥੋੜ੍ਹੇ ਜਿਹੇ ਬਿੱਟ ਉੱਥੇ ਖਰਚ ਹੋਣ ਜਿੱਥੇ ਅੱਖ ਸਭ ਤੋਂ ਸੰਵੇਦਨਸ਼ੀਲ ਹੈ, ਉਹ ਸੌਦਾ ਜੋ ਇਸ ਲੜੀ ਨੇ SDR ਐਪੀਸੋਡਾਂ ਵਿੱਚ ਕੀਤਾ ਸੀ।',
        "ਕੰਪੋਜ਼ਿਟਿੰਗ ਹਿਸਾਬ ਤੋਂ ਇਲਾਵਾ ਕੁਝ ਨਹੀਂ ਹੈ: ਢੱਕਣ ਨਾਲ ਭਾਰੇ ਔਸਤ, ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ, ਪਰਤ ਦਰ ਪਰਤ।",
        "ਔਸਤ ਨੂੰ ਏਨਕੋਡ ਕੀਤੀਆਂ ਸੰਖਿਆਵਾਂ 'ਤੇ ਚਲਾਓ ਅਤੇ ਹਰ ਪਾਰਭਾਸੀ ਕਿਨਾਰਾ, ਹਰ ਨਰਮ ਪਰਛਾਵਾਂ, ਹਰ ਓਵਰਲੈਪ ਗਲਤੀ ਨੂੰ ਵਿਰਾਸਤ ਵਿੱਚ ਲੈਂਦਾ ਹੈ।",
    ],
    [
        "ਵਿਚਕਾਰਲਾ ਕੋਡ ਲਓ: ਬਿੰਦੂ ਪੰਜ, ਅੱਠ-ਬਿੱਟ ਡਾਇਲ 'ਤੇ ਇੱਕ ਦੋ ਅੱਠ — ਉਹ ਮੁੱਲ ਜਿਸ ਨੂੰ ਹਰ ਕੋਈ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਕਹਿੰਦਾ ਹੈ।",
        'ਰੋਸ਼ਨੀ ਵਜੋਂ, ਇਹ ਕੁਝ ਵੀ ਨਹੀਂ ਹੈ।',
        'ਏਨਕੋਡਿੰਗ ਨੂੰ ਖੋਲ੍ਹੋ, ਲਗਭਗ ਦੋ ਬਿੰਦੂ ਦੋ ਦੇ ਆਮ ਘਾਤ ਨਾਲ, ਅਤੇ ਬਿੰਦੂ ਪੰਜ ਲਗਭਗ ਬਿੰਦੂ ਦੋ ਦੋ ਬਣ ਜਾਂਦਾ ਹੈ: ਰੋਸ਼ਨੀ ਦਾ ਲਗਭਗ ਪੰਜਵਾਂ ਹਿੱਸਾ, ਅੱਧਾ ਨਹੀਂ।',
        "ਰੋਸ਼ਨੀ ਦਾ ਸੱਚਾ ਅੱਧ ਬਿੰਦੂ ਸੱਤ ਤਿੰਨ 'ਤੇ ਏਨਕੋਡ ਹੁੰਦਾ ਹੈ — ਡਾਇਲ 'ਤੇ ਇੱਕ ਅੱਠ ਛੇ।",
        'ਰੋਸ਼ਨੀ ਦਾ ਅੱਧ ਹੱਥ ਨਾਲ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ, ਬਿਨਾਂ ਕਿਸੇ ਹਿਸਾਬ ਦੇ: ਇੱਕ ਬਾਰੀਕ ਸ਼ਤਰੰਜ-ਬੋਰਡ, ਜਿਸ ਦੇ ਅੱਧੇ ਖਾਨੇ ਪੂਰੀ ਤਰ੍ਹਾਂ ਚਾਲੂ ਅਤੇ ਅੱਧੇ ਬੰਦ ਹਨ, ਉਸਾਰੀ ਨਾਲ ਹੀ ਠੀਕ ਅੱਧੀ ਰੋਸ਼ਨੀ ਭੇਜਦਾ ਹੈ।',
        'ਇਸ ਵੱਲ ਅੱਖਾਂ ਸੁੰਗੇੜ ਕੇ ਵੇਖੋ।',
        'ਅੱਖਾਂ ਸੁੰਗੇੜਨ ਨਾਲ ਖਾਨੇ ਇਕੱਠੇ ਧੁੰਦਲੇ ਹੋ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਤੁਹਾਡੀ ਅੱਖ ਉਨ੍ਹਾਂ ਦਾ ਔਸਤ ਪ੍ਰਾਪਤ ਕਰਦੀ ਹੈ — ਇੱਕ ਸਮਤਲ ਸਲੇਟੀ।',
        'ਉਹ ਸਲੇਟੀ ਵਿਚਕਾਰਲਾ ਕੋਡ ਨਹੀਂ ਹੈ।',
        'ਇਹ ਵਧੇਰੇ ਚਮਕਦਾਰ ਟੁਕੜਾ ਹੈ — ਇੱਕ ਅੱਠ ਛੇ ਵਾਲਾ।',
        "ਹੁਣ ਸਭ ਤੋਂ ਸਾਦਾ ਕੰਪੋਜ਼ਿਟ ਚਲਾਓ: ਕਾਲਾ ਅਤੇ ਚਿੱਟਾ, ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਢੱਕਣ 'ਤੇ।",
        'ਲੀਨੀਅਰ ਰੋਸ਼ਨੀ ਵਿੱਚ ਜਵਾਬ ਰੋਸ਼ਨੀ ਦਾ ਅੱਧ ਹੈ, ਜੋ ਵਿਖਾਉਣ ਲਈ ਇੱਕ ਅੱਠ ਛੇ ਵਜੋਂ ਮੁੜ-ਏਨਕੋਡ ਹੁੰਦਾ ਹੈ।',
        "ਇਸ ਦੀ ਬਜਾਏ ਏਨਕੋਡ ਕੀਤੇ ਕੋਡਾਂ ਦਾ ਔਸਤ ਕਰੋ ਅਤੇ ਜਵਾਬ ਇੱਕ ਦੋ ਅੱਠ ਹੈ — ਇੱਕ ਦਿੱਖਣਯੋਗ, ਮਾਪਣਯੋਗ ਤੌਰ 'ਤੇ ਬਹੁਤ ਹਨੇਰਾ ਮਿਸ਼ਰਣ, ਉਸ ਭੌਤਿਕੀ ਨਾਲੋਂ ਹਨੇਰਾ ਜਿਸ ਨੂੰ ਮਿਲਾਉਣ ਦਾ ਇਹ ਦਾਅਵਾ ਕਰਦਾ ਹੈ।",
        'ਹਰ ਗਰੇਡੀਐਂਟ, ਹਰ ਐਂਟੀ-ਅਲਾਇਸਡ ਕਿਨਾਰਾ, ਹਰ ਕੰਪੋਜ਼ਿਟ ਵਿੱਚ ਹਰ ਅਰਧ-ਪਾਰਦਰਸ਼ੀ ਪਿਕਸਲ ਇਹੀ ਔਸਤ ਹੈ, ਕਿਤੇ ਗਿਣਿਆ ਹੋਇਆ।',
    ],
    [
        'ਅਪਾਰਦਰਸ਼ੀ ਮਿਸ਼ਰਣ ਕਦੇ-ਕਦੇ ਇਸ ਗਲਤੀ ਨੂੰ ਲੁਕਾ ਸਕਦਾ ਹੈ।',
        'ਐਲਫ਼ਾ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਕਿਉਂਕਿ ਐਲਫ਼ਾ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ।',
        "Src-over ਅਗਲੇ ਹਿੱਸੇ ਨੂੰ ਇਸ ਦੇ ਢੱਕਣ ਨਾਲ ਅਤੇ ਪਿਛੋਕੜ ਨੂੰ ਉਸ ਨਾਲ ਭਾਰਦਾ ਹੈ ਜੋ ਅਗਲਾ ਹਿੱਸਾ ਖੁੱਲ੍ਹਾ ਛੱਡਦਾ ਹੈ — ਅਤੇ ਜਦੋਂ ਦੋਵੇਂ ਰੰਗ ਏਨਕੋਡ ਕੀਤੇ ਹੁੰਦੇ ਹਨ, ਭਾਰ ਗਲਤ ਮਾਤਰਾਵਾਂ 'ਤੇ ਲਾਗੂ ਹੁੰਦੇ ਹਨ, ਇੱਕ ਮਾਤਰਾ ਨਾਲ ਜੋ ਢੱਕਣ ਨਾਲ ਬਦਲਦੀ ਹੈ।",
        "ਪੂਰੇ ਜਾਂ ਜ਼ੀਰੋ ਢੱਕਣ 'ਤੇ ਗਲਤੀ ਗਾਇਬ ਹੋ ਜਾਂਦੀ ਹੈ।",
        "ਵਿਚਕਾਰ — ਬਿਲਕੁਲ ਜਿੱਥੇ ਕਿਨਾਰੇ, ਧੂੰਆਂ, ਸ਼ੀਸ਼ਾ ਅਤੇ ਨਰਮ ਪਰਛਾਵੇਂ ਰਹਿੰਦੇ ਹਨ — ਇਹ ਸਿਖਰ 'ਤੇ ਹੁੰਦੀ ਹੈ: ਓਵਰਲੈਪ ਬਹੁਤ ਹਨੇਰਾ ਨਿਕਲਦਾ ਹੈ, ਅਤੇ ਇਸ ਦੀ ਰੰਗਤ ਬਦਲ ਜਾਂਦੀ ਹੈ, ਕਿਉਂਕਿ ਹਰ ਚੈਨਲ ਦੀ ਗਲਤੀ ਉਸ ਚੈਨਲ ਦੇ ਆਪਣੇ ਮੁੱਲਾਂ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ।",
        'ਫਰਿੰਜ ਹਸਤਾਖ਼ਰ ਹੈ: ਇੱਕ ਹਨੇਰੀ ਸਿਲਾਈ ਹਰ ਪਾਰਭਾਸੀ ਸਰਹੱਦ ਨੂੰ ਟਰੇਸ ਕਰਦੀ ਹੋਈ।',
        'ਪ੍ਰੀਮਲਟੀਪਲੀਕੇਸ਼ਨ ਵੀ ਖਿੱਚੀ ਜਾਂਦੀ ਹੈ — ਗਾਮਾ ਸਪੇਸ ਵਿੱਚ ਰੰਗ ਨੂੰ ਐਲਫ਼ਾ ਨਾਲ ਗੁਣਾ ਕਰੋ ਅਤੇ ਸੰਭਾਲਿਆ ਰੰਗ ਮਿਸ਼ਰਣ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਗਲਤ ਹੁੰਦਾ ਹੈ, ਇਸੇ ਲਈ ਸਹੀ ਕ੍ਰਮ ਪੱਕਾ ਹੈ: ਲੀਨੀਅਰ ਸਪੇਸ ਵਿੱਚ ਪ੍ਰੀਮਲਟੀਪਲਾਈ ਕਰੋ, ਫਿਰ ਏਨਕੋਡ ਕਰੋ।',
        'ਫਿਰ ਵੀ ਗਾਮਾ-ਸਪੇਸ ਕੰਪੋਜ਼ਿਟਿੰਗ ਹਰ ਥਾਂ ਹੈ, ਕਿਉਂਕਿ ਦਹਾਕਿਆਂ ਤੱਕ ਇਹ ਕਿਫਾਇਤੀ ਵਿਕਲਪ ਸੀ: ਅੱਠ-ਬਿੱਟ ਪਾਈਪਲਾਈਨਾਂ ਸੰਭਾਲੇ ਮੁੱਲਾਂ ਆਲੇ-ਦੁਆਲੇ ਬਣੀਆਂ ਸਨ, ਅਤੇ ਗਲਤੀ ਸਲੀਕੇ ਵਾਲੀ ਹੈ — ਇਹ ਤਸਵੀਰ ਨੂੰ ਸਿੱਧਾ ਤੋੜਨ ਦੀ ਬਜਾਏ ਹਨੇਰਾ ਕਰਦੀ ਹੈ ਅਤੇ ਫਰਿੰਜ ਬਣਾਉਂਦੀ ਹੈ।',
        'ਬਹੁਤ ਸਾਰਾ ਭੇਜਿਆ ਗਿਆ ਸਾਫਟਵੇਅਰ ਅੱਜ ਤੱਕ ਗਾਮਾ ਸਪੇਸ ਵਿੱਚ ਮਿਲਾਉਂਦਾ ਹੈ, ਅਤੇ ਇਸ ਦੇ ਨਰਮ ਪਰਛਾਵੇਂ ਸਿਲਾਈ ਚੁੱਕਦੇ ਹਨ।',
    ],
    [
        "ਆਉਣ 'ਤੇ ਸਭ ਕੁਝ ਲੀਨੀਅਰ ਰੋਸ਼ਨੀ ਵਿੱਚ ਡੀਕੋਡ ਕਰੋ।",
        'ਉੱਥੇ ਕੰਪੋਜ਼ ਕਰੋ, ਰੋਸ਼ਨੀ ਦੇ ਅਨੁਪਾਤੀ ਮੁੱਲਾਂ ਵਿੱਚ।',
        'ਕੰਮ ਵਾਲੇ ਬਫ਼ਰਾਂ ਨੂੰ ਫਲੋਟ ਵਿੱਚ ਰੱਖੋ, ਜਿੱਥੇ ਕੁਝ ਕੱਟਦਾ ਨਹੀਂ ਅਤੇ ਕੁਝ ਵੀ ਮੱਧ-ਉਡਾਣ ਵਿੱਚ ਗੋਲ ਨਹੀਂ ਹੁੰਦਾ।',
        'ਬਿਲਕੁਲ ਇੱਕ ਵਾਰ ਏਨਕੋਡ ਕਰੋ, ਅੰਤ ਵਿੱਚ, ਵਿਖਾਉਣ ਲਈ।',
        'ਇੱਕ ਚੈਨਲ ਏਨਕੋਡਿੰਗ ਤੋਂ ਬਾਹਰ ਰਹਿੰਦਾ ਹੈ: ਖੁਦ ਐਲਫ਼ਾ।',
        'ਐਲਫ਼ਾ ਕੋਈ ਚਮਕ ਨਹੀਂ ਹੈ।',
        "ਇਹ ਢੱਕਣ ਦਾ ਇੱਕ ਹਿੱਸਾ ਹੈ — ਇੱਕ ਜਿਓਮੈਟ੍ਰਿਕ ਮਾਤਰਾ — ਅਤੇ ਇਹ ਦੋਵਾਂ ਸੰਸਾਰਾਂ ਵਿੱਚ ਲੀਨੀਅਰ ਤੌਰ 'ਤੇ ਚੁੱਕਿਆ ਜਾਂਦਾ ਹੈ, ਕਿਉਂਕਿ ਇਸ ਨੂੰ ਏਨਕੋਡ ਕਰਨਾ ਉਨ੍ਹਾਂ ਭਾਰਾਂ ਨੂੰ ਖਰਾਬ ਕਰ ਦੇਵੇਗਾ ਜਿਨ੍ਹਾਂ ਦੀ ਰੱਖਿਆ ਲਈ ਪਾਈਪਲਾਈਨ ਮੌਜੂਦ ਹੈ।",
        'ਇਸੇ ਲਈ ਆਧੁਨਿਕ ਰੈਂਡਰਿੰਗ ਸੰਸਾਰ, ਜੋ ਪਹਿਲੀ ਰੋਸ਼ਨੀ ਤੋਂ ਆਖ਼ਰੀ ਟੋਨ ਮੈਪ ਤੱਕ ਸੀਨ-ਲੀਨੀਅਰ ਫਲੋਟ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ, ਕੰਪੋਜ਼ਿਟਿੰਗ ਨੂੰ ਲਗਭਗ ਦੁਰਘਟਨਾ ਨਾਲ ਸਹੀ ਕਰ ਲੈਂਦਾ ਹੈ — ਅਤੇ ਇਸੇ ਲਈ ਅੱਠ-ਬਿੱਟ ਸੰਪਾਦਕ, ਗਾਮਾ ਸਪੇਸ ਵਿੱਚ ਕੰਪੋਜ਼ ਕਰਦਾ ਹੋਇਆ, ਸਿਖਾਇਆ ਜਾਣਾ ਪੈਂਦਾ ਹੈ।',
        'ਛੇ ਐਪੀਸੋਡ ਪਹਿਲਾਂ, ਐਲਫ਼ਾ ਸਿਰਫ਼ ਉਹ ਨੰਬਰ ਸੀ ਜੋ ਮਿਲਾਉਂਦਾ ਹੈ।',
        'ਇਹ ਨਿਕਲਦਾ ਹੈ ਕਿ ਇਹ ਉੱਥੇ ਹੈ ਜਿੱਥੇ ਰੰਗ, ਢੱਕਣ ਅਤੇ ਰੋਸ਼ਨੀ ਸਭ ਮਿਲਦੇ ਹਨ।',
        'ਜੋ ਇਸ ਪਾਈਪਲਾਈਨ ਨੂੰ ਰੋਜ਼ੀ-ਰੋਟੀ ਲਈ ਚਲਾਉਂਦਾ ਹੈ, ਉਹੀ ਹੈ ਜਿੱਥੇ ਇਹ ਲੜੀ ਅੱਗੇ ਜਾਂਦੀ ਹੈ: Color in Software — ਪੇਸ਼ੇ ਦੇ ਰੰਗ-ਪ੍ਰਬੰਧਿਤ ਔਜ਼ਾਰ, ਕੰਮ ਵਾਲੀ ਰੰਗ ਸਪੇਸ ਤੋਂ ਸ਼ੁਰੂ ਕਰਕੇ।',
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
        with open(os.path.join(SUBS, f"linear-vs-gamma-blending.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "linear-vs-gamma-blending.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "A Bug This Series Has Met Before",
              2: "Half the Code, a Fifth of the Light",
              3: "Why Alpha Aims the Error",
              4: "The Linear Pipeline"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Linear vs Gamma Blending? ({NAMES[lang]})",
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
