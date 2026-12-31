"""Subtitles for the What is a Zoom Lens? episode — What is a Zoom Lens?

Created Dec 21, 2026, with the episode (Ep51 of the 108-episode order). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/zoom-lens.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/zoom-lens.en.studio.srt (English, pre-shifted by the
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
        "L'épisode 46 a donné à l'objectif une identité fixe : une seule distance focale, gravée sur le barillet.",
        "L'objectif zoom est le refus de cette identité.",
        "À l'intérieur du barillet se trouvent des groupes d'éléments — les pièces positives et négatives des épisodes précédents — et faire glisser ces groupes le long de l'axe, en les rapprochant et en les éloignant l'un de l'autre, modifie la distance focale de l'ensemble.",
        "Tournez la bague et l'objectif voyage de vingt-quatre millimètres à soixante-dix sans interruption, ou de soixante-dix à deux cents — l'angle de champ s'élargissant et se rétrécissant comme l'exige son association avec le capteur, selon l'épisode 47.",
        "Rien n'est échangé, rien n'est retaillé ; le même verre prend de nouvelles positions et devient une étagère d'objectifs partageant un seul barillet.",
        "C'est aussi pourquoi le zoom est lourd de verre : dix, quinze, vingt éléments, c'est ordinaire, là où un objectif à focale fixe pourrait n'en porter que cinq.",
        "La chose la plus compliquée de cette section commence par un problème que l'objectif à focale fixe n'a jamais : quand les groupes bougent, la mise au point veut bouger aussi.",
    ],
    [
        "Un objectif dont la distance focale change, c'est facile.",
        "Celui qui change de longueur pendant que l'image reste nette, c'est un zoom.",
        "Dans un vrai zoom, un deuxième groupe — le compensateur — voyage avec le premier, son mouvement chorégraphié par des cames taillées avec précision, annulant le décalage de mise au point qu'il crée.",
        "Le plan image ne bouge jamais ; l'objectif est parfocal, conservant sa mise au point à chaque distance.",
        'Une chorégraphie plus ancienne et moins chère verrouille les groupes ensemble et laisse la mise au point errer, corrigeant la moyenne et acceptant le reste — la compensation optique : assez bonne pour un instantané, pas pour un plan de suivi.',
        'Le cinéma et la vidéo ne peuvent pas vivre sans cela : un plan qui zoome ne doit pas respirer en entrant et en sortant de la mise au point.',
        'De nombreux objectifs vendus aux photographes trichent discrètement.',
        "Ce sont des objectifs varifocaux — changez la distance focale et la mise au point se décale, et vous devez refaire la mise au point — mais l'autofocus répare ce décalage instantanément, si bien que la tricherie reste invisible jusqu'à ce que l'on demande à l'objectif d'enregistrer une vidéo.",
        "La distinction tient même quand l'appareil photo la cache : parfocal est une propriété du verre et de ses cames ; varifocal, du pardon de l'électronique.",
    ],
    [
        'Les zooms se vendent par un rapport : la plus longue distance focale divisée par la plus courte.',
        "De vingt-quatre à soixante-dix, c'est un zoom trois fois.",
        'De dix-huit à cinquante-cinq aussi.',
        "Le rapport décrit la taille de la plage, rien d'autre — pas où se situe la plage.",
        'Poussez le rapport : un vingt-quatre à deux cent quarante est un superzoom dix fois, les zooms de diffusion vont bien au-delà — mais chaque pas de plage se paie.',
        "La facture se lit le plus facilement sur l'ouverture.",
        "Le nombre F est la distance focale divisée par le diamètre de la pupille — et à mesure que le zoom s'étire, la pupille ne peut pas toujours grandir en proportion.",
        'Alors le zoom de kit honnête porte gravé F trois point cinq à cinq point six : lumineux à son extrémité grand-angle, un diaphragme et un tiers plus sombre à son extrémité longue.',
        "Un zoom à ouverture constante maintient F deux point huit d'un bout à l'autre, et paie en verre — des éléments plus nombreux, plus grands, plus de poids, plus d'argent.",
        "Le deuxième nombre sur le barillet est l'aveu du zoom sur ce que sa plage a coûté.",
    ],
    [
        "Placez le zoom à côté de l'objectif à focale fixe — une seule distance focale, fixe.",
        "Un objectif à focale fixe consacre son budget de correction à une seule distance focale : moins d'éléments, chacun avec un seul travail — plus net, plus rapide, plus petit et moins cher pour sa luminosité que tout zoom.",
        "Un zoom dépense sur toute une plage : plus d'éléments, chacun taxé par la réflexion jusqu'à ce que les revêtements de l'épisode 49 rendent les surfaces bon marché, chacun ajoutant ses aberrations à la négociation de l'épisode 48 — et au-delà d'environ trois pour un, égaler un bon objectif à focale fixe est hors de portée.",
        "Ce que le zoom achète, c'est le cadre : le bon angle de champ, trouvé en tournant une bague au lieu de bouger vos pieds ou de changer d'objectif pendant que le moment s'en va.",
        'Aucun des deux objectifs ne gagne.',
        'Ce sont des réponses différentes à ce à quoi sert un objectif.',
        "Vous savez maintenant ce qu'est l'objectif — ses formes, sa mesure, ses erreurs, sa peau, ses mouvements.",
        "La section suivante demande ce que vous en faites, et elle s'ouvre là où la lumière atterrit : sur le capteur lui-même.",
    ],
]


ES = [
    [
        'El episodio 46 le dio al objetivo una identidad fija: una sola distancia focal, grabada en el barrilete.',
        'El objetivo zoom es el rechazo de esa identidad.',
        'Dentro del barrilete se encuentran grupos de elementos — las piezas positivas y negativas de los episodios anteriores — y deslizar esos grupos a lo largo del eje, acercándolos y alejándolos entre sí, cambia la distancia focal del conjunto.',
        'Gira el anillo y el objetivo viaja de veinticuatro milímetros a setenta sin interrupción, o de setenta a doscientos — con el ángulo de visión ensanchándose y estrechándose como lo exige su asociación con el sensor, según el episodio 47.',
        'No se intercambia nada, no se vuelve a pulir nada; el mismo cristal ocupa nuevas posiciones y se convierte en un estante de objetivos que comparten un solo barrilete.',
        'También es por eso que el zoom pesa tanto en cristal: diez, quince, veinte elementos es ordinario, donde un objetivo de focal fija podría llevar cinco.',
        'Lo más complicado de esta sección comienza con un problema que el objetivo de focal fija nunca tiene: cuando los grupos se mueven, el enfoque quiere moverse también.',
    ],
    [
        'Un objetivo cuya distancia focal cambia es fácil.',
        'Uno que cambia de longitud mientras la imagen permanece enfocada es un zoom.',
        'En un zoom verdadero, un segundo grupo — el compensador — viaja con el primero, con su movimiento coreografiado por levas cortadas con precisión, cancelando el desplazamiento de enfoque que crea.',
        'El plano de la imagen nunca se mueve; el objetivo es parfocal, manteniendo su enfoque en cada distancia.',
        'Una coreografía más antigua y más barata bloquea los grupos juntos y deja que el enfoque divague, corrigiendo el promedio y aceptando el resto — compensación óptica: suficientemente buena para una instantánea, no para un plano de seguimiento.',
        'El cine y el vídeo no pueden vivir sin esto: un plano que hace zoom no debe respirar entrando y saliendo de foco.',
        'Muchos objetivos vendidos a fotógrafos de fotografía fija hacen trampa en silencio.',
        'Son varifocales — cambia la distancia y el enfoque se desplaza, y debes volver a enfocar — pero el enfoque automático repara el desplazamiento al instante, así que la trampa permanece invisible hasta que se le pide al objetivo que grabe vídeo.',
        'La distinción se mantiene incluso cuando la cámara la oculta: parfocal es una propiedad del cristal y de sus levas; varifocal, del perdón de la electrónica.',
    ],
    [
        'Los zooms se venden por una relación: la distancia focal más larga dividida por la más corta.',
        'De veinticuatro a setenta es un zoom de tres veces.',
        'También lo es de dieciocho a cincuenta y cinco.',
        'La relación describe el tamaño del rango, nada más — no dónde se sitúa el rango.',
        'Fuerza la relación: un veinticuatro a doscientos cuarenta es un superzoom de diez veces, los zooms de transmisión llegan mucho más allá — pero cada paso del rango se paga.',
        'La factura se lee más fácilmente en la apertura.',
        'El número F es la distancia focal dividida por el diámetro de la pupila — y a medida que un zoom se estira, la pupila no siempre puede crecer en proporción.',
        'Así que el honesto zoom de kit lleva grabado F tres punto cinco a cinco punto seis: luminoso en su extremo ancho, un paso y un tercio más oscuro en su extremo largo.',
        'Un zoom de apertura constante mantiene F dos punto ocho de extremo a extremo, y paga en cristal — elementos más numerosos, más grandes, más peso, más dinero.',
        'El segundo número del barrilete es la confesión del zoom sobre lo que costó su rango.',
    ],
    [
        'Coloca el zoom junto al objetivo de focal fija — una sola distancia focal, fija.',
        'Un objetivo de focal fija gasta su presupuesto de corrección en una sola distancia: menos elementos, cada uno con un solo trabajo — más nítido, más rápido, más pequeño y más barato para su luminosidad que cualquier zoom.',
        'Un zoom gasta a lo largo de un rango: más elementos, cada uno gravado por la reflexión hasta que los recubrimientos del episodio 49 abarataron las superficies, cada uno añadiendo sus aberraciones a la negociación del episodio 48 — y más allá de aproximadamente tres a uno, igualar a un buen objetivo de focal fija está fuera de alcance.',
        'Lo que el zoom compra es el encuadre: el ángulo de visión correcto, encontrado girando un anillo en lugar de mover los pies o cambiar de objetivo mientras el momento se escapa.',
        'Ningún objetivo gana.',
        'Son respuestas diferentes a para qué sirve un objetivo.',
        'Ahora sabes qué es el objetivo — sus formas, su medida, sus errores, su piel, sus movimientos.',
        'La siguiente sección pregunta qué haces con él, y se abre donde la luz aterriza: en el propio sensor.',
    ],
]


IT = [
    [
        "L'episodio 46 ha dato all'obiettivo un'identità fissa: una sola lunghezza focale, incisa sul barilotto.",
        "L'obiettivo zoom è il rifiuto di quell'identità.",
        "All'interno del barilotto si trovano gruppi di elementi — i pezzi positivi e negativi degli episodi precedenti — e far scorrere quei gruppi lungo l'asse, avvicinandoli e allontanandoli l'uno dall'altro, cambia la lunghezza focale dell'insieme.",
        "Ruota l'anello e l'obiettivo viaggia da ventiquattro millimetri a settanta senza interruzione, o da settanta a duecento — con l'angolo di campo che si allarga e si restringe come deve, secondo l'episodio 47, la sua associazione con il sensore.",
        'Non viene scambiato nulla, non viene rimolato nulla; lo stesso vetro assume nuove posizioni e diventa uno scaffale di obiettivi diversi che condividono un solo barilotto.',
        'È anche il motivo per cui lo zoom è pesante di vetro: dieci, quindici, venti elementi sono ordinari, dove un obiettivo a focale fissa potrebbe portarne cinque.',
        "La cosa più complicata di questa sezione inizia con un problema che l'obiettivo a focale fissa non ha mai: quando i gruppi si muovono, la messa a fuoco vuole muoversi anche lei.",
    ],
    [
        'Un obiettivo la cui lunghezza focale cambia è facile.',
        "Uno che cambia lunghezza mentre l'immagine resta a fuoco è uno zoom.",
        'In un vero zoom, un secondo gruppo — il compensatore — viaggia con il primo, con il suo movimento coreografato da camme tagliate con precisione, annullando lo spostamento della messa a fuoco che crea.',
        "Il piano dell'immagine non si muove mai; l'obiettivo è parfocale, mantenendo la sua messa a fuoco a ogni lunghezza.",
        "Una coreografia più vecchia e più economica blocca i gruppi insieme e lascia che la messa a fuoco vaghi, correggendo la media e accettando il resto — compensazione ottica: abbastanza buona per un'istantanea, non per una ripresa in movimento.",
        'Il cinema e il video non possono vivere senza questo: una ripresa che zooma non deve respirare dentro e fuori fuoco.',
        'Molti obiettivi venduti ai fotografi di fotografia fissa barano in silenzio.',
        "Sono varifocali — cambi la lunghezza e la messa a fuoco si sposta, e devi rimettere a fuoco — ma l'autofocus ripara lo spostamento all'istante, così l'inganno resta invisibile fino a quando all'obiettivo viene chiesto di registrare un video.",
        "La distinzione resta anche quando la fotocamera la nasconde: parfocale è una proprietà del vetro e delle sue camme; varifocale, del perdono dell'elettronica.",
    ],
    [
        'Gli zoom si vendono per un rapporto: la lunghezza focale più lunga divisa per la più corta.',
        'Da ventiquattro a settanta è uno zoom tre volte.',
        'Lo è anche da diciotto a cinquantacinque.',
        "Il rapporto descrive la dimensione dell'intervallo, nient'altro — non dove si trova l'intervallo.",
        "Spingi il rapporto: un ventiquattro a duecentoquaranta è un superzoom dieci volte, gli zoom da trasmissione arrivano ben oltre — ma ogni passo dell'intervallo si paga.",
        "Il conto si legge più facilmente sull'apertura.",
        'Il numero F è la lunghezza focale divisa per il diametro della pupilla — e man mano che uno zoom si allunga, la pupilla non può sempre crescere in proporzione.',
        "Così l'onesto zoom da kit porta inciso F tre punto cinque a cinque punto sei: luminoso alla sua estremità larga, uno stop e un terzo più scuro a quella lunga.",
        "Uno zoom ad apertura costante mantiene F due punto otto da un'estremità all'altra, e paga in vetro — elementi più numerosi, più grandi, più peso, più denaro.",
        'Il secondo numero sul barilotto è la confessione dello zoom su quanto è costato il suo intervallo.',
    ],
    [
        "Metti lo zoom accanto all'obiettivo a focale fissa — una sola lunghezza focale, fissa.",
        'Un obiettivo a focale fissa spende tutto il suo budget di correzione su una sola lunghezza: meno elementi, ciascuno con un solo compito — più nitido, più veloce, più piccolo e più economico per la sua luminosità di qualsiasi zoom.',
        "Uno zoom spende su un intervallo: più elementi, ciascuno tassato dalla riflessione finché i rivestimenti dell'episodio 49 non hanno reso economiche le superfici, ciascuno aggiungendo le sue aberrazioni alla negoziazione dell'episodio 48 — e oltre circa tre a uno, eguagliare un buon obiettivo a focale fissa è fuori portata.",
        "Ciò che lo zoom compra è l'inquadratura: l'angolo di campo giusto, trovato ruotando un anello invece di muovere i piedi o cambiare obiettivo mentre il momento se ne va.",
        'Nessun obiettivo vince.',
        'Sono risposte diverse alla domanda su a cosa serve un obiettivo.',
        "Ora sai cos'è l'obiettivo — le sue forme, la sua misura, i suoi errori, la sua pelle, i suoi movimenti.",
        "La sezione successiva chiede cosa ne fai, e si apre dove la luce atterra: sul sensore stesso.",
    ],
]


PT_BR = [
    [
        'O episódio 46 deu à lente uma identidade fixa: uma única distância focal, gravada no barril.',
        'A lente zoom é a recusa dessa identidade.',
        'Dentro do barril ficam grupos de elementos — as peças positivas e negativas dos episódios anteriores — e deslizar esses grupos ao longo do eixo, aproximando-os e afastando-os um do outro, muda a distância focal de todo o conjunto.',
        'Gire o anel e a lente viaja de vinte e quatro milímetros a setenta sem interrupção, ou de setenta a duzentos — com o ângulo de visão se alargando e se estreitando exatamente como deve, segundo o episódio 47, sua parceria com o sensor.',
        'Nada é trocado, nada é repolido; o mesmo vidro assume novas posições e se torna uma prateleira de lentes compartilhando um único barril.',
        'É também por isso que a zoom é pesada em vidro: dez, quinze, vinte elementos é comum, enquanto uma lente prime pode carregar cinco.',
        'É a coisa mais complicada desta seção, e começa com um problema que a lente prime nunca tem: quando os grupos se movem, o foco quer se mover também.',
    ],
    [
        'Uma lente cuja distância focal muda é fácil.',
        'Uma que muda de distância enquanto a imagem permanece em foco é uma zoom.',
        'Em uma zoom verdadeira, um segundo grupo — o compensador — viaja com o primeiro, com seu movimento coreografado por cames cortados com precisão no barril, cancelando o deslocamento de foco que ele cria.',
        'O plano da imagem nunca se move; a lente é parfocal, mantendo seu foco em cada distância.',
        'Uma coreografia mais antiga e mais barata trava os grupos juntos e deixa o foco vagar, corrigindo a média e aceitando o resto — compensação óptica: boa o suficiente para uma foto instantânea, não para um plano de acompanhamento.',
        'O cinema e o vídeo não podem viver sem isso: um plano que faz zoom não deve respirar para dentro e para fora do foco.',
        'Muitas lentes vendidas a fotógrafos de fotografia fixa trapaceiam em silêncio.',
        'Elas são varifocais — mude a distância e o foco se desloca, e você precisa refocar — mas o foco automático repara o deslocamento instantaneamente, então a trapaça permanece invisível até pedirem à lente para gravar vídeo.',
        'A distinção permanece mesmo quando a câmera a esconde: parfocal é uma propriedade do vidro e dos seus cames; varifocal, do perdão da eletrônica.',
    ],
    [
        'As zooms são vendidas por uma razão: a maior distância focal dividida pela menor.',
        'De vinte e quatro a setenta é uma zoom de três vezes.',
        'De dezoito a cinquenta e cinco também é.',
        'A razão descreve o tamanho da faixa, nada mais — não onde a faixa fica.',
        'Force a razão: uma vinte e quatro a duzentos e quarenta é uma superzoom de dez vezes, e as zooms de transmissão vão muito além — mas cada passo da faixa é pago.',
        'A conta é mais fácil de ler na abertura.',
        'O número F é a distância focal dividida pelo diâmetro da pupila — e, à medida que uma zoom se estica, a pupila nem sempre pode crescer em proporção.',
        'Então a honesta zoom de kit traz gravado F três ponto cinco a cinco ponto seis: clara na sua extremidade larga, um ponto e um terço mais escura na sua extremidade longa.',
        'Uma zoom de abertura constante mantém F dois ponto oito de ponta a ponta, e paga em vidro — elementos mais numerosos, maiores, mais peso, mais dinheiro.',
        'O segundo número no barril é a confissão da zoom sobre o que sua faixa custou.',
    ],
    [
        'Coloque a zoom ao lado da prime — uma única distância focal, fixa.',
        'Uma prime gasta todo o seu orçamento de correção em uma única distância: menos elementos, cada um com um único trabalho — mais nítida, mais rápida, menor e mais barata pela sua luminosidade do que qualquer zoom.',
        'Uma zoom gasta ao longo de uma faixa: mais elementos — cada um taxado pela reflexão até que os revestimentos do episódio 49 tornaram as superfícies baratas, cada um adicionando suas aberrações à negociação do episódio 48 — e além de aproximadamente três para um, igualar uma boa prime está fora de alcance.',
        'O que a zoom compra é o enquadramento: o ângulo de visão certo, encontrado girando um anel em vez de mover os pés ou trocar de lente enquanto o momento vai embora.',
        'Nenhuma lente vence.',
        'São respostas diferentes à pergunta sobre para que serve uma lente.',
        'Agora você sabe o que a lente é — suas formas, sua medida, seus erros, sua pele, seus movimentos.',
        'A próxima seção pergunta o que você faz com ela, e abre onde a luz pousa: no próprio sensor.',
    ],
]


PT_PT = [
    [
        'O episódio 46 deu à objetiva uma identidade fixa: uma única distância focal, gravada no corpo.',
        'A objetiva zoom é a recusa dessa identidade.',
        'Dentro do corpo encontram-se grupos de elementos — as peças positivas e negativas dos episódios anteriores — e deslizar esses grupos ao longo do eixo, aproximando-os e afastando-os um do outro, muda continuamente a distância focal de todo o conjunto.',
        'Rode o anel e a objetiva viaja de vinte e quatro milímetros a setenta sem interrupção, ou de setenta a duzentos, com o ângulo de visão a alargar e a estreitar exatamente como deve, segundo o episódio 47, a sua parceria com o sensor.',
        'Nada é trocado, nada é repolido; o mesmo vidro assume novas posições e torna-se uma prateleira de objetivas a partilhar um único corpo.',
        'É também por isso que a zoom é pesada em vidro: dez, quinze, vinte elementos é um recenseamento comum, enquanto uma objetiva de focal fixa pode carregar cinco.',
        'É a coisa mais complicada desta secção, e começa com um problema que a objetiva de focal fixa nunca tem: quando os grupos se movem, a focagem quer mover-se também.',
    ],
    [
        'Uma objetiva cuja distância focal muda é fácil.',
        'Uma que muda de distância enquanto a imagem permanece focada é uma zoom.',
        'Numa zoom verdadeira, um segundo grupo móvel — o compensador — viaja com o primeiro, com o seu movimento coreografado por cames cortados com precisão no corpo, cancelando o desvio de focagem que ele cria.',
        'O plano da imagem nunca se move; a objetiva é parfocal, mantendo a sua focagem em cada distância.',
        'Uma coreografia mais antiga e mais barata bloqueia os grupos juntos e deixa a focagem vaguear, corrigindo a média e aceitando o resto — compensação ótica, suficientemente boa para um instantâneo, não para um plano de acompanhamento.',
        'O cinema e o vídeo não podem viver sem isto: um plano que faz zoom não deve respirar para dentro e para fora do foco enquanto avança.',
        'Muitas objetivas vendidas a fotógrafos de fotografia fixa fazem batota em silêncio.',
        'A rigor, são varifocais — mude a distância e a focagem desvia-se, e tem de voltar a focar — mas a focagem automática repara o desvio instantaneamente, por isso a batota permanece invisível até ao dia em que pedem à objetiva para gravar vídeo.',
        'A distinção permanece mesmo quando a câmara a esconde: parfocal é uma propriedade do vidro e dos seus cames; varifocal, do perdão da eletrónica.',
    ],
    [
        'As zooms vendem-se por um rácio: a maior distância focal dividida pela menor.',
        'De vinte e quatro a setenta é uma zoom de três vezes.',
        'De dezoito a cinquenta e cinco também é.',
        'O rácio descreve o tamanho da gama, nada mais — não diz onde a gama se situa.',
        'Force o rácio e o projeto sofre: uma vinte e quatro a duzentos e quarenta é uma superzoom de dez vezes, e as zooms de transmissão vão muito além disso, mas cada passo da gama é pago em algum lugar.',
        'A fatura lê-se mais facilmente na abertura.',
        'O número F é a distância focal dividida pelo diâmetro da pupila — e, à medida que uma zoom se estica em direção à sua extremidade longa, a pupila nem sempre pode crescer em proporção.',
        'Então a honesta zoom de kit traz gravado F três ponto cinco a cinco ponto seis: respeitavelmente luminosa na sua extremidade larga, um ponto e um terço mais escura na sua extremidade longa.',
        'Uma zoom de abertura constante mantém F dois ponto oito de ponta a ponta, e paga a promessa em vidro — elementos maiores, mais deles, mais peso, mais dinheiro.',
        'O segundo número no corpo é a confissão da zoom sobre o que a sua gama custou.',
    ],
    [
        'Coloque a zoom ao lado da objetiva que ela substituiu — a de focal fixa, uma única distância focal, fixa.',
        'Uma objetiva de focal fixa gasta todo o seu orçamento de correção numa única distância: menos elementos, cada um com um único trabalho, e o resultado é tipicamente mais nítido, mais rápido, mais pequeno e mais barato pela sua luminosidade do que qualquer zoom que cubra o mesmo ponto.',
        'Uma zoom gasta o seu orçamento ao longo de uma gama, carregando mais elementos — cada um taxado pela reflexão até que os revestimentos do episódio 49 tornaram as superfícies baratas, cada um acrescentando as suas aberrações à negociação do episódio 48 — e os compromissos aprofundam-se à medida que o rácio se estica; para lá de aproximadamente três para um, igualar uma boa objetiva de focal fixa está geralmente fora de alcance.',
        'O que a zoom compra com tudo isto é o próprio enquadramento: o ângulo de visão certo, encontrado rodando um anel em vez de mover os pés ou trocar de objetiva enquanto o momento se vai embora.',
        'Nenhuma objetiva vence.',
        'São respostas diferentes à pergunta sobre para que serve uma objetiva.',
        'Agora sabe o que a objetiva é — as suas formas, a sua medida, os seus erros, a sua pele, os seus movimentos.',
        'A secção seguinte pergunta o que faz com ela, e abre onde a luz pousa: no próprio sensor.',
    ],
]


ZH = [
    [
        '第46集给了镜头一个固定的身份：一个焦距，刻在镜筒上。',
        '变焦镜头就是对那个身份的拒绝。',
        '在它的镜筒内部，坐落着一组组镜片——之前几集里的正片和负片——沿着轴线滑动这些组，让它们彼此靠近和远离，就会改变整个组件的焦距。',
        '转动对焦环，镜头便从二十四毫米到七十毫米无间断地旅行，或者从七十毫米到二百毫米，视角变宽和变窄，完全按照第47集所说的它与传感器的伙伴关系所必须的那样。',
        '什么都不交换，什么都不重新研磨；同一块玻璃只是占据新的位置，并变成了一架共用一个镜筒的镜头。',
        '这也是变焦镜头玻璃沉重的原因：十片、十五片、二十片是普通的数目，而一支定焦镜头可能只携带五片。',
        '这是本节中最复杂的东西，它始于一个定焦镜头从未有过的问题：当镜片组移动时，焦点也想随之移动。',
    ],
    [
        '一支焦距会改变的镜头很容易做到。',
        '一支焦距改变而画面保持合焦的镜头，才是变焦镜头。',
        '在真正的变焦镜头中，第二个移动组——补偿组——与第一个组一起旅行，它的运动由精确切割的凸轮编排，抵消它所造成的焦点偏移。',
        '像平面从不移动；这支镜头是齐焦的，在每一个焦距上都保持焦点。',
        '一种更古老、更便宜的编排把各组锁定在一起，让焦点稍微游移，校正平均值并接受其余部分——光学补偿，对快照来说足够好，对跟踪镜头来说不够好。',
        '电影和视频离不开这一点：一个变焦的镜头绝不能一会儿合焦一会儿失焦地呼吸。',
        '许多卖给静态摄影师的镜头都在悄悄作弊。',
        '它们是变焦距镜头——改变焦距，焦点就会偏移，你必须重新对焦——但自动对焦瞬间就修复了偏移，所以这种作弊一直看不见，直到这支镜头被要求录制视频。',
        '即使相机掩盖它，这种区别依然成立：齐焦是玻璃及其凸轮的特性；变焦距，则是电子设备的宽容。',
    ],
    [
        '变焦镜头按一个比率出售：最长焦距除以最短焦距。',
        '二十四到七十是一个三倍变焦。',
        '十八到五十五也是。',
        '这个比率描述了范围的大小，仅此而已——它不告诉你范围位于何处。',
        '推高这个比率：一个二十四到二百四十是一个十倍超级变焦，而广播变焦镜头远远超过这一点，但范围的每一步都要付出代价。',
        '账单最容易从光圈上读出来。',
        'F数是焦距除以光瞳的直径——而当变焦镜头伸展时，光瞳并不总能按比例增长。',
        '所以诚实的套装变焦镜头刻着F三点五到五点六：在其广角端明亮，在其长端暗了一档又三分之一。',
        '一支恒定光圈变焦镜头从头到尾保持F二点八，并用玻璃来支付——更多的、更大的镜片，更多的重量，更多的钱。',
        '镜筒上的第二个数字是变焦镜头对它的范围所付出代价的自白。',
    ],
    [
        '把变焦镜头放在定焦镜头旁边——一个焦距，固定不变。',
        '一支定焦镜头把它的校正预算花在一个焦距上：更少的镜片，每片只有一个工作——比任何变焦镜头都更锐利、更快、更小，并且就其速度而言更便宜。',
        '一支变焦镜头把预算花在一个范围上：更多的镜片——每片都被反射征税，直到第49集的镀膜让表面变得廉价，每片都把它的像差加入第48集的谈判中——而且超过大约三比一，匹敌一支好的定焦镜头是遥不可及的。',
        '变焦镜头买来的是画面本身：正确的视角，通过转动一个环来找到，而不是在瞬间离去时移动你的脚或更换镜头。',
        '没有哪支镜头获胜。',
        '它们是对镜头是用来做什么的这个问题给出的不同答案。',
        '你现在知道镜头是什么了——它的形状、它的量度、它的误差、它的皮肤、它的运动。',
        '下一节问你用它做什么，它开启于光落下的地方：传感器本身。',
    ],
]


PA = [
    [
        'ਐਪੀਸੋਡ 46 ਨੇ ਲੈਂਜ਼ ਨੂੰ ਇੱਕ ਸਥਿਰ ਪਛਾਣ ਦਿੱਤੀ: ਇੱਕ ਫੋਕਲ ਲੰਬਾਈ, ਬੈਰਲ ਉੱਤੇ ਉੱਕਰੀ ਹੋਈ।',
        'ਜ਼ੂਮ ਲੈਂਜ਼ ਉਸ ਪਛਾਣ ਤੋਂ ਇਨਕਾਰ ਹੈ।',
        'ਇਸ ਦੇ ਬੈਰਲ ਦੇ ਅੰਦਰ ਤੱਤਾਂ ਦੇ ਸਮੂਹ ਬੈਠੇ ਹਨ — ਪਿਛਲੇ ਐਪੀਸੋਡਾਂ ਦੇ ਸਕਾਰਾਤਮਕ ਅਤੇ ਨਕਾਰਾਤਮਕ ਟੁਕੜੇ — ਅਤੇ ਉਨ੍ਹਾਂ ਸਮੂਹਾਂ ਨੂੰ ਧੁਰੇ ਦੇ ਨਾਲ-ਨਾਲ ਖਿਸਕਾਉਣ ਨਾਲ, ਉਨ੍ਹਾਂ ਨੂੰ ਇੱਕ ਦੂਜੇ ਦੇ ਨੇੜੇ ਅਤੇ ਦੂਰ ਲਿਜਾਣ ਨਾਲ, ਪੂਰੀ ਬਣਤਰ ਦੀ ਫੋਕਲ ਲੰਬਾਈ ਬਦਲ ਜਾਂਦੀ ਹੈ।',
        'ਰਿੰਗ ਘੁਮਾਓ ਅਤੇ ਲੈਂਜ਼ ਚੌਵੀ ਮਿਲੀਮੀਟਰ ਤੋਂ ਸੱਤਰ ਤੱਕ ਬਿਨਾਂ ਕਿਸੇ ਖੱਪੇ ਦੇ ਸਫ਼ਰ ਕਰਦਾ ਹੈ, ਜਾਂ ਸੱਤਰ ਤੋਂ ਦੋ ਸੌ ਤੱਕ, ਦ੍ਰਿਸ਼ ਦਾ ਕੋਣ ਬਿਲਕੁਲ ਉਸੇ ਤਰ੍ਹਾਂ ਚੌੜਾ ਅਤੇ ਤੰਗ ਹੁੰਦਾ ਹੈ ਜਿਵੇਂ ਐਪੀਸੋਡ 47 ਦੀ ਸੈਂਸਰ ਨਾਲ ਸਾਂਝੇਦਾਰੀ ਕਹਿੰਦੀ ਹੈ ਕਿ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।',
        'ਕੁਝ ਵੀ ਬਦਲਿਆ ਨਹੀਂ ਜਾਂਦਾ, ਕੁਝ ਵੀ ਦੁਬਾਰਾ ਘਿਸਿਆ ਨਹੀਂ ਜਾਂਦਾ; ਉਹੀ ਕੱਚ ਸਿਰਫ਼ ਨਵੀਆਂ ਥਾਵਾਂ ਲੈ ਲੈਂਦਾ ਹੈ ਅਤੇ ਇੱਕ ਬੈਰਲ ਸਾਂਝਾ ਕਰਨ ਵਾਲੇ ਲੈਂਜ਼ਾਂ ਦੀ ਇੱਕ ਸ਼ੈਲਫ ਬਣ ਜਾਂਦਾ ਹੈ।',
        'ਇਹੀ ਕਾਰਨ ਹੈ ਕਿ ਜ਼ੂਮ ਕੱਚ ਨਾਲ ਭਾਰਾ ਹੁੰਦਾ ਹੈ: ਦਸ, ਪੰਦਰਾਂ, ਵੀਹ ਤੱਤ ਇੱਕ ਆਮ ਗਿਣਤੀ ਹੈ, ਜਿੱਥੇ ਇੱਕ ਪ੍ਰਾਈਮ ਲੈਂਜ਼ ਪੰਜ ਲੈ ਕੇ ਚੱਲ ਸਕਦਾ ਹੈ।',
        'ਇਹ ਇਸ ਭਾਗ ਦੀ ਸਭ ਤੋਂ ਗੁੰਝਲਦਾਰ ਚੀਜ਼ ਹੈ, ਅਤੇ ਇਹ ਇੱਕ ਸਮੱਸਿਆ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ ਜੋ ਪ੍ਰਾਈਮ ਲੈਂਜ਼ ਨੂੰ ਕਦੇ ਨਹੀਂ ਹੁੰਦੀ: ਜਦੋਂ ਸਮੂਹ ਹਿੱਲਦੇ ਹਨ, ਫੋਕਸ ਉਨ੍ਹਾਂ ਦੇ ਨਾਲ ਹਿੱਲਣਾ ਚਾਹੁੰਦਾ ਹੈ।',
    ],
    [
        'ਇੱਕ ਲੈਂਜ਼ ਜਿਸ ਦੀ ਫੋਕਲ ਲੰਬਾਈ ਬਦਲਦੀ ਹੈ, ਸੌਖਾ ਹੈ।',
        'ਇੱਕ ਲੈਂਜ਼ ਜਿਸ ਦੀ ਫੋਕਲ ਲੰਬਾਈ ਬਦਲਦੀ ਹੈ ਜਦੋਂ ਕਿ ਤਸਵੀਰ ਫੋਕਸ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ, ਇੱਕ ਜ਼ੂਮ ਹੈ।',
        'ਇੱਕ ਸੱਚੇ ਜ਼ੂਮ ਵਿੱਚ, ਇੱਕ ਦੂਜਾ ਸਮੂਹ — ਕੰਪਨਸੇਟਰ — ਪਹਿਲੇ ਦੇ ਨਾਲ ਸਫ਼ਰ ਕਰਦਾ ਹੈ, ਇਸ ਦੀ ਗਤੀ ਸ਼ੁੱਧਤਾ ਨਾਲ ਕੱਟੇ ਕੈਮਾਂ ਦੁਆਰਾ ਤਾਲਮੇਲ ਕੀਤੀ ਜਾਂਦੀ ਹੈ, ਇਸ ਦੁਆਰਾ ਪੈਦਾ ਕੀਤੀ ਫੋਕਸ ਤਬਦੀਲੀ ਨੂੰ ਰੱਦ ਕਰਦੀ ਹੈ।',
        'ਤਸਵੀਰ ਦਾ ਤਲ ਕਦੇ ਨਹੀਂ ਹਿੱਲਦਾ; ਲੈਂਜ਼ ਪਾਰਫੋਕਲ ਹੈ, ਹਰ ਲੰਬਾਈ ਉੱਤੇ ਆਪਣਾ ਫੋਕਸ ਬਣਾਈ ਰੱਖਦਾ ਹੈ।',
        'ਇੱਕ ਪੁਰਾਣਾ, ਸਸਤਾ ਤਾਲਮੇਲ ਸਮੂਹਾਂ ਨੂੰ ਇਕੱਠੇ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ ਅਤੇ ਫੋਕਸ ਨੂੰ ਭਟਕਣ ਦਿੰਦਾ ਹੈ, ਔਸਤ ਨੂੰ ਠੀਕ ਕਰਦਾ ਹੈ ਅਤੇ ਬਾਕੀ ਨੂੰ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ — ਆਪਟੀਕਲ ਕੰਪਨਸੇਸ਼ਨ, ਇੱਕ ਸਨੈਪਸ਼ਾਟ ਲਈ ਕਾਫ਼ੀ ਚੰਗਾ, ਇੱਕ ਟਰੈਕਿੰਗ ਸ਼ਾਟ ਲਈ ਕਾਫ਼ੀ ਚੰਗਾ ਨਹੀਂ।',
        'ਸਿਨੇਮਾ ਅਤੇ ਵੀਡੀਓ ਇਸ ਤੋਂ ਬਿਨਾਂ ਨਹੀਂ ਰਹਿ ਸਕਦੇ: ਇੱਕ ਸ਼ਾਟ ਜੋ ਜ਼ੂਮ ਕਰਦਾ ਹੈ, ਉਸ ਨੂੰ ਫੋਕਸ ਦੇ ਅੰਦਰ ਅਤੇ ਬਾਹਰ ਸਾਹ ਨਹੀਂ ਲੈਣਾ ਚਾਹੀਦਾ।',
        'ਸਟਿਲ ਫੋਟੋਗ੍ਰਾਫ਼ਰਾਂ ਨੂੰ ਵੇਚੇ ਗਏ ਬਹੁਤ ਸਾਰੇ ਲੈਂਜ਼ ਚੁੱਪ-ਚਾਪ ਧੋਖਾ ਦਿੰਦੇ ਹਨ।',
        'ਉਹ ਵੈਰੀਫੋਕਲ ਹਨ — ਲੰਬਾਈ ਬਦਲੋ ਅਤੇ ਫੋਕਸ ਖਿਸਕ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਤੁਹਾਨੂੰ ਦੁਬਾਰਾ ਫੋਕਸ ਕਰਨਾ ਪੈਂਦਾ ਹੈ — ਪਰ ਆਟੋਫੋਕਸ ਉਸ ਖਿਸਕਾਅ ਨੂੰ ਤੁਰੰਤ ਠੀਕ ਕਰ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਧੋਖਾ ਉਸ ਦਿਨ ਤੱਕ ਅਦਿੱਖ ਰਹਿੰਦਾ ਹੈ ਜਦੋਂ ਲੈਂਜ਼ ਨੂੰ ਵੀਡੀਓ ਰਿਕਾਰਡ ਕਰਨ ਲਈ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।',
        'ਇਹ ਫ਼ਰਕ ਖੜ੍ਹਾ ਰਹਿੰਦਾ ਹੈ ਭਾਵੇਂ ਕੈਮਰਾ ਇਸ ਨੂੰ ਲੁਕਾਏ: ਪਾਰਫੋਕਲ ਕੱਚ ਅਤੇ ਇਸ ਦੇ ਕੈਮਾਂ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ; ਵੈਰੀਫੋਕਲ, ਇਲੈਕਟ੍ਰਾਨਿਕਸ ਦੀ ਮਾਫ਼ੀ ਦੀ।',
    ],
    [
        'ਜ਼ੂਮ ਇੱਕ ਅਨੁਪਾਤ ਦੁਆਰਾ ਵੇਚੇ ਜਾਂਦੇ ਹਨ: ਸਭ ਤੋਂ ਲੰਬੀ ਫੋਕਲ ਲੰਬਾਈ ਨੂੰ ਸਭ ਤੋਂ ਛੋਟੀ ਨਾਲ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ।',
        'ਚੌਵੀ ਤੋਂ ਸੱਤਰ ਇੱਕ ਤਿੰਨ ਗੁਣਾ ਜ਼ੂਮ ਹੈ।',
        'ਅਠਾਰਾਂ ਤੋਂ ਪਚਵੰਜਾ ਵੀ ਅਜਿਹਾ ਹੀ ਹੈ।',
        'ਅਨੁਪਾਤ ਰੇਂਜ ਦੇ ਆਕਾਰ ਦਾ ਵਰਣਨ ਕਰਦਾ ਹੈ ਅਤੇ ਹੋਰ ਕੁਝ ਨਹੀਂ — ਇਹ ਤੁਹਾਨੂੰ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਰੇਂਜ ਕਿੱਥੇ ਸਥਿਤ ਹੈ।',
        'ਅਨੁਪਾਤ ਨੂੰ ਧੱਕੋ: ਇੱਕ ਚੌਵੀ ਤੋਂ ਦੋ ਸੌ ਚਾਲੀ ਇੱਕ ਦਸ ਗੁਣਾ ਸੁਪਰਜ਼ੂਮ ਹੈ, ਅਤੇ ਪ੍ਰਸਾਰਣ ਜ਼ੂਮ ਇਸ ਤੋਂ ਕਿਤੇ ਅੱਗੇ ਜਾਂਦੇ ਹਨ, ਪਰ ਰੇਂਜ ਦਾ ਹਰ ਕਦਮ ਅਦਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।',
        'ਬਿੱਲ ਅਪਰਚਰ ਉੱਤੇ ਸਭ ਤੋਂ ਸੌਖਾ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ।',
        'F ਨੰਬਰ ਫੋਕਲ ਲੰਬਾਈ ਹੈ ਜਿਸ ਨੂੰ ਪਿਊਪਲ ਦੇ ਵਿਆਸ ਨਾਲ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ — ਅਤੇ ਜਿਵੇਂ ਹੀ ਇੱਕ ਜ਼ੂਮ ਖਿੱਚਦਾ ਹੈ, ਪਿਊਪਲ ਹਮੇਸ਼ਾ ਅਨੁਪਾਤ ਵਿੱਚ ਨਹੀਂ ਵਧ ਸਕਦਾ।',
        'ਇਸ ਲਈ ਇਮਾਨਦਾਰ ਕਿੱਟ ਜ਼ੂਮ ਉੱਤੇ F ਤਿੰਨ ਪੁਆਇੰਟ ਪੰਜ ਤੋਂ ਪੰਜ ਪੁਆਇੰਟ ਛੇ ਉੱਕਰਿਆ ਹੁੰਦਾ ਹੈ: ਇਸ ਦੇ ਚੌੜੇ ਸਿਰੇ ਉੱਤੇ ਚਮਕਦਾਰ, ਇਸ ਦੇ ਲੰਬੇ ਸਿਰੇ ਉੱਤੇ ਇੱਕ ਸਟਾਪ ਤੇ ਇੱਕ ਤਿਹਾਈ ਮੱਧਮ।',
        'ਇੱਕ ਸਥਿਰ-ਅਪਰਚਰ ਜ਼ੂਮ ਸਿਰੇ ਤੋਂ ਸਿਰੇ ਤੱਕ F ਦੋ ਪੁਆਇੰਟ ਅੱਠ ਬਣਾਈ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਵਾਅਦੇ ਦੀ ਕੀਮਤ ਕੱਚ ਵਿੱਚ ਅਦਾ ਕਰਦਾ ਹੈ — ਵੱਡੇ ਤੱਤ, ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਵੱਧ, ਵੱਧ ਭਾਰ, ਵੱਧ ਪੈਸਾ।',
        'ਬੈਰਲ ਦਾ ਦੂਜਾ ਨੰਬਰ ਜ਼ੂਮ ਦਾ ਇਕਬਾਲ ਹੈ ਕਿ ਇਸ ਦੀ ਰੇਂਜ ਦੀ ਕੀ ਕੀਮਤ ਪਈ।',
    ],
    [
        'ਜ਼ੂਮ ਨੂੰ ਪ੍ਰਾਈਮ ਦੇ ਕੋਲ ਰੱਖੋ — ਇੱਕ ਫੋਕਲ ਲੰਬਾਈ, ਸਥਿਰ।',
        'ਇੱਕ ਪ੍ਰਾਈਮ ਆਪਣਾ ਸਾਰਾ ਸੁਧਾਰ ਬਜਟ ਇੱਕੋ ਲੰਬਾਈ ਉੱਤੇ ਖਰਚ ਕਰਦਾ ਹੈ: ਘੱਟ ਤੱਤ, ਹਰ ਇੱਕ ਕੋਲ ਇੱਕ ਕੰਮ — ਕਿਸੇ ਵੀ ਜ਼ੂਮ ਨਾਲੋਂ ਤਿੱਖਾ, ਤੇਜ਼, ਛੋਟਾ ਅਤੇ ਇਸ ਦੀ ਗਤੀ ਲਈ ਸਸਤਾ।',
        'ਇੱਕ ਜ਼ੂਮ ਇੱਕ ਰੇਂਜ ਵਿੱਚ ਖਰਚ ਕਰਦਾ ਹੈ: ਵੱਧ ਤੱਤ, ਹਰ ਇੱਕ ਉੱਤੇ ਪ੍ਰਤੀਬਿੰਬ ਦਾ ਟੈਕਸ ਲੱਗਦਾ ਹੈ ਜਦੋਂ ਤੱਕ ਐਪੀਸੋਡ 49 ਦੀਆਂ ਪਰਤਾਂ ਨੇ ਸਤਹਾਂ ਨੂੰ ਸਸਤਾ ਨਹੀਂ ਬਣਾ ਦਿੱਤਾ, ਹਰ ਇੱਕ ਆਪਣੀਆਂ ਵਿਗਾੜਾਂ ਨੂੰ ਐਪੀਸੋਡ 48 ਦੀ ਗੱਲਬਾਤ ਵਿੱਚ ਜੋੜਦਾ ਹੈ — ਅਤੇ ਲਗਭਗ ਤਿੰਨ ਤੋਂ ਇੱਕ ਤੋਂ ਅੱਗੇ, ਇੱਕ ਚੰਗੇ ਪ੍ਰਾਈਮ ਨਾਲ ਮੇਲ ਖਾਣਾ ਪਹੁੰਚ ਤੋਂ ਬਾਹਰ ਹੁੰਦਾ ਹੈ।',
        'ਜ਼ੂਮ ਜੋ ਖਰੀਦਦਾ ਹੈ ਉਹ ਫਰੇਮ ਹੈ: ਦ੍ਰਿਸ਼ ਦਾ ਸਹੀ ਕੋਣ, ਆਪਣੇ ਪੈਰ ਹਿਲਾਉਣ ਜਾਂ ਪਲ ਦੇ ਚਲੇ ਜਾਣ ਵੇਲੇ ਲੈਂਜ਼ ਬਦਲਣ ਦੀ ਬਜਾਏ ਇੱਕ ਰਿੰਗ ਘੁਮਾ ਕੇ ਲੱਭਿਆ ਗਿਆ।',
        'ਕੋਈ ਵੀ ਲੈਂਜ਼ ਨਹੀਂ ਜਿੱਤਦਾ।',
        'ਉਹ ਇਸ ਸਵਾਲ ਦੇ ਵੱਖ-ਵੱਖ ਜਵਾਬ ਹਨ ਕਿ ਲੈਂਜ਼ ਕਿਸ ਲਈ ਹੁੰਦਾ ਹੈ।',
        'ਤੁਸੀਂ ਹੁਣ ਜਾਣਦੇ ਹੋ ਕਿ ਲੈਂਜ਼ ਕੀ ਹੈ — ਇਸ ਦੇ ਆਕਾਰ, ਇਸ ਦਾ ਮਾਪ, ਇਸ ਦੀਆਂ ਗਲਤੀਆਂ, ਇਸ ਦੀ ਚਮੜੀ, ਇਸ ਦੀਆਂ ਹਰਕਤਾਂ।',
        'ਅਗਲਾ ਭਾਗ ਪੁੱਛਦਾ ਹੈ ਕਿ ਤੁਸੀਂ ਇਸ ਨਾਲ ਕੀ ਕਰਦੇ ਹੋ, ਅਤੇ ਇਹ ਰੌਸ਼ਨੀ ਨਾਲ ਖੁਦ ਖੁੱਲ੍ਹਦਾ ਹੈ: ਐਕਸਪੋਜ਼ਰ।',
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
        with open(os.path.join(SUBS, f"zoom-lens.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "zoom-lens.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Focal Length, Unfixed', 2: 'Keeping Focus While the Length Changes', 3: 'The Ratio and the Aperture Bargain', 4: 'Prime Versus Zoom: The Honest Ledger'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Zoom Lens? ({NAMES[lang]})",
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
