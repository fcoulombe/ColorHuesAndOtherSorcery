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

Outputs: subtitles/measurement.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/measurement.en.studio.srt (English, pre-shifted by the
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
        "Chaque nombre de couleur de cette série — chaque triplet XYZ, chaque affirmation de gamut — est sorti d'une mesure.",
        'On a pointé quelque chose vers la lumière ; un nombre est revenu.',
        "Mais « mesurer la couleur » est plus étrange que mesurer une longueur, parce que la couleur n'est pas une propriété dans l'objet.",
        "C'est la réponse qu'un œil donne à la lumière.",
        "Une mesure de couleur, c'est trois mesures sous un même manteau : la lumière qui arrive, la surface ou l'écran dont elle vient, et un modèle de l'œil qui reçoit.",
        "Changez l'un des trois — le nombre change pour la même pastille.",
        'Cet épisode le démonte.',
        "Trois familles d'instruments — et elles mesurent des choses différentes.",
        'Un observateur fictif se tient derrière chaque relevé.',
        "Et une liste de conditions — la lumière, l'angle, l'étalonnage — qu'un nombre suppose.",
        'Une mesure de couleur est une affirmation avec ses justificatifs.',
        'Voici les justificatifs.',
    ],
    [
        "L'instrument le plus simple est le colorimètre tristimulus.",
        "Il regarde la lumière à travers trois ou quatre filtres pour imiter les trois réponses de l'œil, et il rapporte trois nombres — X, Y et Z.",
        "Il est rapide, bon marché et bon à un seul travail : comparer la lumière à une cible qu'il connaît.",
        "Mais ses filtres approchent l'œil, alors avec un spectre en pics — une LED, un laser — l'approximation peut échouer, et le colorimètre se trompe avec assurance.",
        'Le spectrophotomètre pose une question plus lente.',
        "Au lieu de trois réponses, il mesure une surface longueur d'onde par longueur d'onde : combien de lumière rebondit à chaque pas du spectre.",
        "Cette courbe est l'empreinte digitale de la surface : à partir d'elle, plus une source de lumière, on peut calculer la couleur sous n'importe quelle lumière.",
        "Le troisième instrument, le spectroradiomètre, mesure la lumière de la même façon : le spectre d'une lampe ou d'un écran.",
        "Un instrument imite l'œil, un autre prend l'empreinte de l'objet, un autre enregistre la lumière.",
        'Même paillasse de laboratoire, trois questions différentes.',
    ],
    [
        "Derrière chaque nombre se tient une personne qui n'existe pas.",
        "Dans les années 1920, Wright à l'Imperial College et Guild au National Physical Laboratory ont fait apparier des couleurs à des volontaires dans des pièces sombres : une lumière sur une moitié d'un cercle, trois lampes sur l'autre moitié, ajustées jusqu'à ce qu'elles concordent.",
        'Dix-sept personnes, entre les deux laboratoires.',
        "En 1931, la CIE a fait la moyenne de leurs appariements pour créer l'observateur standard : trois courbes qui décrivent comment cet œil répond à chaque longueur d'onde.",
        'Chaque valeur de cet observateur est calculée à travers ces courbes.',
        "Le champ était minuscule — deux degrés, la largeur d'un ongle de pouce — alors 1964 a ajouté un second observateur pour les champs larges, à dix degrés, et les deux ne sont pas toujours d'accord.",
        "La vérité : l'œil à l'intérieur de chaque mesure fait la moyenne de dix-sept personnes des années 1920, choisies une fois et jamais remplacées.",
        'Les instruments, eux, sont réétalonnés.',
        "L'observateur est un artefact historique — et le système fonctionne, parce que tout le monde utilise le même.",
    ],
    [
        'Une mesure de couleur sérieuse voyage toujours avec ses conditions.',
        'Quelle lumière — D65, tungstène, la lumière de la pièce — parce que chaque lumière donne à la même surface des nombres différents.',
        'Quel observateur, deux degrés ou dix.',
        'Quelle géométrie : la lumière arrivant à quarante-cinq degrés et lue de face, ou diffusée de toutes les directions et lue sous un seul angle, parce que le brillant vit là.',
        "Et si l'instrument a été étalonné — réglé contre une tuile blanche connue, une lampe — avant de mesurer.",
        'Sans elles, deux laboratoires peuvent mesurer la même peinture, être en désaccord, et avoir tous les deux raison : des questions différentes.',
        "Gardez-les, et le nombre devient portable : n'importe qui, n'importe où, peut le reconstruire.",
        "C'est la norme à laquelle cette section tient ses métriques.",
        'Score de qualité, différence de couleur, pourcentage de gamut : chacun est une mesure portant un manteau plus court.',
        'Les prochains épisodes les ouvrent un à un — et la première question est celle de cet épisode.',
        "Qu'est-ce qui a été mesuré, exactement — et sous la lumière de qui, et l'œil de qui ?",
    ],
]

ES = [
    [
        'Cada número de color de esta serie — cada tripleta XYZ, cada afirmación de gama — salió de una medición.',
        'Algo se apuntó hacia la luz; volvió un número.',
        'Pero «medir el color» es más extraño que medir una longitud, porque el color no es una propiedad dentro del objeto.',
        'Es la respuesta que un ojo da a la luz.',
        'Una medición de color es tres mediciones con un mismo abrigo: la luz que llega, la superficie o pantalla de la que vino, y un modelo del ojo receptor.',
        'Cambia cualquiera de los tres — el número cambia para la misma muestra.',
        'Este episodio lo desarma.',
        'Tres familias de instrumentos — y miden cosas diferentes.',
        'Un observador ficticio está detrás de cada lectura.',
        'Y una lista de condiciones — la luz, el ángulo, la calibración — que un número supone.',
        'Una medición de color es una afirmación con su documentación.',
        'Aquí está la documentación.',
    ],
    [
        'El instrumento más simple es el colorímetro triestímulo.',
        'Mira la luz a través de tres o cuatro filtros para imitar las tres respuestas del ojo, e informa de tres números — X, Y y Z.',
        'Es rápido, barato y bueno en un solo trabajo: comparar la luz con un objetivo que conoce.',
        'Pero sus filtros aproximan el ojo, así que con un espectro con picos — un LED, un láser — la aproximación puede fallar, y el colorímetro se equivoca con total confianza.',
        'El espectrofotómetro plantea una pregunta más lenta.',
        'En lugar de tres respuestas, mide una superficie longitud de onda a longitud de onda: cuánta luz rebota en cada paso del espectro.',
        'Esa curva es la huella dactilar de la superficie: a partir de ella, más una fuente de luz, se puede calcular el color bajo cualquier luz.',
        'El tercer instrumento, el espectrorradiómetro, mide la luz de la misma manera: el espectro de una lámpara o una pantalla.',
        'Un instrumento imita el ojo, otro toma la huella del objeto, otro registra la luz.',
        'La misma mesa de laboratorio, tres preguntas diferentes.',
    ],
    [
        'Detrás de cada número hay una persona que no existe.',
        'En los años veinte, Wright en el Imperial College y Guild en el National Physical Laboratory hicieron igualar colores a voluntarios en cuartos oscuros: una luz en una mitad de un círculo, tres lámparas en la otra mitad, ajustadas hasta que coincidieran.',
        'Diecisiete personas, entre los dos laboratorios.',
        'En 1931, la CIE promedió sus igualaciones para crear el observador estándar: tres curvas que describen cómo responde este ojo a cada longitud de onda.',
        'Cada valor de ese observador se calcula a través de esas curvas.',
        'El campo era diminuto — dos grados, el ancho de una uña del pulgar — así que 1964 añadió un segundo observador para campos amplios, a diez grados, y los dos no siempre coinciden.',
        'La verdad: el ojo dentro de cada medición promedia a diecisiete personas de los años veinte, elegidas una vez y nunca reemplazadas.',
        'Los instrumentos se recalibran.',
        'El observador es un artefacto histórico — y el sistema funciona, porque todos usan el mismo.',
    ],
    [
        'Una medición de color seria siempre viaja con sus condiciones.',
        'Qué luz — D65, tungsteno, la luz de la habitación — porque cada luz da a la misma superficie números diferentes.',
        'Qué observador, dos grados o diez.',
        'Qué geometría: luz que llega a cuarenta y cinco grados y se lee de frente, o rociada desde todas direcciones y leída en un ángulo, porque el brillo vive ahí.',
        'Y si el propio instrumento fue calibrado — ajustado contra una baldosa blanca conocida, una lámpara — antes de medir.',
        'Sin ellas, dos laboratorios pueden medir la misma pintura, discrepar, y ambos tener razón: preguntas diferentes.',
        'Consérvalas, y el número se vuelve portable: cualquiera, en cualquier lugar, puede reconstruirlo.',
        'Ese es el estándar al que esta sección somete sus métricas.',
        'Puntuación de calidad, una diferencia de color, un porcentaje de gama: cada uno es una medición con un abrigo más corto.',
        'Los próximos episodios los abren uno a uno — y la primera pregunta es la de este episodio.',
        '¿Qué se midió, exactamente — y bajo la luz de quién, y el ojo de quién?',
    ],
]

IT = [
    [
        'Ogni numero di colore in questa serie — ogni terna XYZ, ogni affermazione di gamut — è uscito da una misurazione.',
        'Qualcosa è stato puntato verso la luce; è tornato un numero.',
        "Ma «misurare il colore» è più strano che misurare una lunghezza, perché il colore non è una proprietà dentro l'oggetto.",
        'È la risposta che un occhio dà alla luce.',
        "Una misurazione del colore è tre misurazioni sotto lo stesso cappotto: la luce che arriva, la superficie o lo schermo da cui proviene, e un modello dell'occhio ricevente.",
        'Cambia uno dei tre — il numero cambia per la stessa pastiglia.',
        'Questo episodio lo smonta.',
        'Tre famiglie di strumenti — e misurano cose diverse.',
        'Un osservatore fittizio sta dietro ogni lettura.',
        "E un elenco di condizioni — la luce, l'angolo, la calibrazione — che un numero presuppone.",
        "Una misurazione del colore è un'affermazione con le sue carte.",
        'Ecco le carte.',
    ],
    [
        'Lo strumento più semplice è il colorimetro tristimolo.',
        "Guarda la luce attraverso tre o quattro filtri per imitare le tre risposte dell'occhio, e riporta tre numeri — X, Y e Z.",
        'È veloce, economico e bravo in un solo compito: confrontare la luce con un bersaglio che conosce.',
        "Ma i suoi filtri approssimano l'occhio, così con uno spettro a picchi — un LED, un laser — l'approssimazione può fallire, e il colorimetro sbaglia con totale sicurezza.",
        'Lo spettrofotometro pone una domanda più lenta.',
        "Invece di tre risposte, misura una superficie lunghezza d'onda per lunghezza d'onda: quanta luce rimbalza a ogni passo dello spettro.",
        "Quella curva è l'impronta digitale della superficie: da essa, più una sorgente luminosa, si può calcolare il colore sotto qualsiasi luce.",
        'Il terzo strumento, lo spettroradiometro, misura la luce allo stesso modo: lo spettro di una lampada o di uno schermo.',
        "Uno strumento imita l'occhio, uno rileva l'impronta dell'oggetto, uno registra la luce.",
        'Lo stesso banco di laboratorio, tre domande diverse.',
    ],
    [
        "Dietro ogni numero c'è una persona che non esiste.",
        "Negli anni Venti, Wright all'Imperial College e Guild al National Physical Laboratory fecero eguagliare i colori a dei volontari in stanze buie: una luce su una metà di un cerchio, tre lampade sull'altra metà, regolate finché non coincidevano.",
        'Diciassette persone, tra i due laboratori.',
        "Nel 1931 la CIE fece la media dei loro eguagliamenti creando l'osservatore standard: tre curve che descrivono come questo occhio risponde a ogni lunghezza d'onda.",
        "Ogni valore di quell'osservatore viene calcolato attraverso quelle curve.",
        "Il campo era minuscolo — due gradi, la larghezza di un'unghia di pollice — così il 1964 aggiunse un secondo osservatore per i campi ampi, a dieci gradi, e i due non sono sempre d'accordo.",
        "La verità: l'occhio dentro ogni misurazione è la media di diciassette persone degli anni Venti, scelte una volta e mai sostituite.",
        'Gli strumenti vengono ricalibrati.',
        "L'osservatore è un artefatto storico — e il sistema funziona, perché tutti usano lo stesso.",
    ],
    [
        'Una misurazione del colore seria viaggia sempre con le sue condizioni.',
        'Quale luce — D65, tungsteno, la luce nella stanza — perché ogni luce dà alla stessa superficie numeri diversi.',
        'Quale osservatore, due gradi o dieci.',
        'Quale geometria: luce che arriva a quarantacinque gradi e viene letta di fronte, o spruzzata da ogni direzione e letta a un angolo, perché la lucentezza vive lì.',
        'E se lo strumento stesso è stato calibrato — regolato contro una piastrella bianca nota, una lampada — prima di misurare.',
        'Senza di esse, due laboratori possono misurare la stessa vernice, essere in disaccordo, e avere entrambi ragione: domande diverse.',
        'Conservale, e il numero diventa portatile: chiunque, ovunque, può ricostruirlo.',
        'È lo standard a cui questa sezione sottopone le sue metriche.',
        'Punteggio di qualità, una differenza di colore, una percentuale di gamut: ciascuno è una misurazione con un cappotto più corto.',
        'I prossimi episodi li aprono uno alla volta — e la prima domanda è quella di questo episodio.',
        "Che cosa è stato misurato, esattamente — e sotto la luce di chi, e l'occhio di chi?",
    ],
]

PT_BR = [
    [
        'Cada número de cor desta série — cada trio XYZ, cada alegação de gama — saiu de uma medição.',
        'Algo foi apontado para a luz; um número voltou.',
        'Mas “medir a cor” é mais estranho do que medir um comprimento, porque a cor não é uma propriedade dentro do objeto.',
        'É a resposta que um olho dá à luz.',
        'Uma medição de cor é três medições vestindo um único casaco: a luz que chega, a superfície ou tela de onde ela veio, e um modelo do olho receptor.',
        'Mude qualquer um dos três — o número muda para a mesma amostra.',
        'Este episódio o desmonta.',
        'Três famílias de instrumentos — e medem coisas diferentes.',
        'Um observador fictício está por trás de cada leitura.',
        'E uma lista de condições — a luz, o ângulo, a calibração — que um número pressupõe.',
        'Uma medição de cor é uma alegação com documentação.',
        'Aqui está a documentação.',
    ],
    [
        'O instrumento mais simples é o colorímetro triestímulo.',
        'Ele olha para a luz através de três ou quatro filtros para imitar as três respostas do olho, e informa três números — X, Y e Z.',
        'Ele é rápido, barato e bom em um único trabalho: comparar a luz com um alvo que ele conhece.',
        'Mas seus filtros aproximam o olho, então com um espectro com picos — um LED, um laser — a aproximação pode falhar, e o colorímetro está confiantemente errado.',
        'O espectrofotômetro faz uma pergunta mais lenta.',
        'Em vez de três respostas, ele mede uma superfície comprimento de onda por comprimento de onda: quanta luz rebate em cada passo do espectro.',
        'Essa curva é a impressão digital da superfície: a partir dela, mais uma fonte de luz, a cor sob qualquer luz pode ser calculada.',
        'O terceiro instrumento, o espectrorradiômetro, mede a luz da mesma maneira: o espectro de uma lâmpada ou de uma tela.',
        'Um instrumento imita o olho, outro tira a impressão digital do objeto, outro registra a luz.',
        'A mesma bancada de laboratório, três perguntas diferentes.',
    ],
    [
        'Atrás de cada número está uma pessoa que não existe.',
        'Nos anos 1920, Wright no Imperial College e Guild no National Physical Laboratory fizeram voluntários combinarem cores em salas escuras: uma luz em uma metade de um círculo, três lâmpadas na outra metade, ajustadas até concordarem.',
        'Dezessete pessoas, entre os dois laboratórios.',
        'Em 1931, a CIE fez a média de suas combinações e criou o observador padrão: três curvas que descrevem como esse olho responde a cada comprimento de onda.',
        'Cada valor desse observador é calculado através dessas curvas.',
        'O campo era minúsculo — dois graus, a largura de uma unha do polegar — então 1964 adicionou um segundo observador para campos amplos, a dez graus, e os dois nem sempre concordam.',
        'A verdade: o olho dentro de cada medição é a média de dezessete pessoas dos anos 1920, escolhidas uma vez e nunca substituídas.',
        'Os instrumentos são recalibrados.',
        'O observador é um artefato histórico — e o sistema funciona, porque todos usam o mesmo.',
    ],
    [
        'Uma medição de cor séria sempre viaja com suas condições.',
        'Qual luz — D65, tungstênio, a luz do ambiente — porque cada luz dá à mesma superfície números diferentes.',
        'Qual observador, dois graus ou dez.',
        'Qual geometria: luz chegando a quarenta e cinco graus e lida de frente, ou espalhada de todas as direções e lida em um ângulo, porque o brilho vive ali.',
        'E se o próprio instrumento foi calibrado — ajustado contra uma placa branca conhecida, uma lâmpada — antes de medir.',
        'Sem elas, dois laboratórios podem medir a mesma tinta, discordar, e ambos estarem certos: perguntas diferentes.',
        'Mantenha-as, e o número se torna portátil: qualquer pessoa, em qualquer lugar, pode reconstruí-lo.',
        'Esse é o padrão ao qual esta seção submete suas métricas.',
        'Uma pontuação de qualidade, uma diferença de cor, uma porcentagem de gama: cada uma é uma medição vestindo um casaco mais curto.',
        'Os próximos episódios os abrem um de cada vez — e a primeira pergunta é a deste episódio.',
        'O que, exatamente, foi medido — e sob a luz de quem, e o olho de quem?',
    ],
]

PT_PT = [
    [
        'Cada número de cor desta série — cada trio XYZ, cada alegação de gama — saiu de uma medição.',
        'Algo foi apontado para a luz; um número voltou.',
        'Mas “medir a cor” é mais estranho do que medir um comprimento, porque a cor não é uma propriedade dentro do objeto.',
        'É a resposta que um olho dá à luz.',
        'Uma medição de cor é três medições vestindo um único casaco: a luz que chega, a superfície ou o ecrã de onde ela veio, e um modelo do olho recetor.',
        'Mude qualquer um dos três — o número muda para a mesma amostra.',
        'Este episódio desmonta-o.',
        'Três famílias de instrumentos — e medem coisas diferentes.',
        'Um observador fictício está por trás de cada leitura.',
        'E uma lista de condições — a luz, o ângulo, a calibração — que um número pressupõe.',
        'Uma medição de cor é uma alegação com documentação.',
        'Aqui está a documentação.',
    ],
    [
        'O instrumento mais simples é o colorímetro triestímulo.',
        'Ele olha para a luz através de três ou quatro filtros para imitar as três respostas do olho, e informa três números — X, Y e Z.',
        'Ele é rápido, barato e bom num único trabalho: comparar a luz com um alvo que ele conhece.',
        'Mas os seus filtros aproximam o olho, então com um espectro com picos — um LED, um laser — a aproximação pode falhar, e o colorímetro está confiantemente errado.',
        'O espectrofotómetro faz uma pergunta mais lenta.',
        'Em vez de três respostas, ele mede uma superfície comprimento de onda a comprimento de onda: quanta luz reflete em cada passo do espectro.',
        'Essa curva é a impressão digital da superfície: a partir dela, mais uma fonte de luz, a cor sob qualquer luz pode ser calculada.',
        'O terceiro instrumento, o espectrorradiómetro, mede a luz da mesma maneira: o espectro de uma lâmpada ou de um ecrã.',
        'Um instrumento imita o olho, outro tira a impressão digital do objeto, outro regista a luz.',
        'A mesma bancada de laboratório, três perguntas diferentes.',
    ],
    [
        'Atrás de cada número está uma pessoa que não existe.',
        'Nos anos 1920, Wright no Imperial College e Guild no National Physical Laboratory fizeram voluntários combinarem cores em salas escuras: uma luz numa metade de um círculo, três lâmpadas na outra metade, ajustadas até concordarem.',
        'Dezassete pessoas, entre os dois laboratórios.',
        'Em 1931, a CIE fez a média das suas combinações e criou o observador padrão: três curvas que descrevem como esse olho responde a cada comprimento de onda.',
        'Cada valor desse observador é calculado através dessas curvas.',
        'O campo era minúsculo — dois graus, a largura de uma unha do polegar — então em 1964 foi adicionado um segundo observador para campos amplos, a dez graus, e os dois nem sempre concordam.',
        'A verdade: o olho dentro de cada medição é a média de dezassete pessoas dos anos 1920, escolhidas uma vez e nunca substituídas.',
        'Os instrumentos são recalibrados.',
        'O observador é um artefacto histórico — e o sistema funciona, porque todos usam o mesmo.',
    ],
    [
        'Uma medição de cor séria viaja sempre com as suas condições.',
        'Qual luz — D65, tungsténio, a luz da sala — porque cada luz dá à mesma superfície números diferentes.',
        'Qual observador, dois graus ou dez.',
        'Qual geometria: luz a chegar a quarenta e cinco graus e lida de frente, ou espalhada de todas as direções e lida num ângulo, porque o brilho vive ali.',
        'E se o próprio instrumento foi calibrado — ajustado contra uma placa branca conhecida, uma lâmpada — antes de medir.',
        'Sem elas, dois laboratórios podem medir a mesma tinta, discordar, e ambos estarem certos: perguntas diferentes.',
        'Mantenha-as, e o número torna-se portátil: qualquer pessoa, em qualquer lugar, pode reconstruí-lo.',
        'Esse é o padrão ao qual esta secção submete as suas métricas.',
        'Pontuação de qualidade, uma diferença de cor, uma percentagem de gama: cada uma é uma medição vestindo um casaco mais curto.',
        'Os próximos episódios abrem-nos um de cada vez — e a primeira pergunta é a deste episódio.',
        'O que, exatamente, foi medido — e sob a luz de quem, e o olho de quem?',
    ],
]

ZH = [
    [
        '本系列中的每一个颜色数字——每一个 XYZ 三刺激值、每一个色域宣称——都来自一次测量。',
        '有样东西对准了光；一个数字就回来了。',
        '但“测量颜色”比测量长度更奇怪，因为颜色不是物体内部的一种属性。',
        '它是眼睛对光给出的回答。',
        '一次颜色测量是三项测量穿着同一件外衣：到达的光、光来自的表面或屏幕，以及接收眼睛的模型。',
        '改变其中任何一项，数字就会改变——而色块还是同一块。',
        '这一集就来拆开它。',
        '仪器有三个家族——测量的各不相同。',
        '在它们给出的每一个读数背后，都站着一个虚构的观察者。',
        '还有一串条件——光线、角度、校准——是每个数字都假定成立的。',
        '一次颜色测量，是一项附带文书的宣称。',
        '这就是那套文书。',
    ],
    [
        '最简单的仪器是三刺激值色度计。',
        '它透过三个或四个滤光片看光，这些滤光片模仿眼睛的三种响应，它报告三个数字——X、Y 和 Z。',
        '它快速、便宜，而且擅长一件事：把光与它知道的目标作比较。',
        '但它的滤光片近似眼睛，所以光谱尖锐多峰时——比如 LED、激光——这种近似就可能失效，色度计会自信地给出错误答案。',
        '分光光度计问的是一个更慢的问题。',
        '它不给三个答案，而是逐个波长地测量一个表面：在光谱的每一步上，有多少光反射出去。',
        '这条曲线是表面的指纹：由它再加上一个光源，就可以计算出在任何光线下的颜色。',
        '第三种仪器是分光辐射计，它以同样的方式测量光：一盏灯或一块屏幕的光谱。',
        '一种仪器模仿眼睛，一种为物体留指纹，一种记录光。',
        '同一张实验室工作台，三个不同的问题。',
    ],
    [
        '在每一个数字背后，都站着一个并不存在的人。',
        '在 20 世纪 20 年代，帝国理工学院的 Wright 和国家物理实验室的 Guild 让志愿者在暗室里匹配颜色：圆圈的一半是光，另一半是三盏灯，调整直到两半一致。',
        '两个实验室加起来，一共十七个人。',
        '1931 年，CIE 将他们的匹配结果平均化，得到了标准观察者：三条曲线，描述这只眼睛如何响应每一个波长。',
        '该观察者的每一个值都是通过这三条曲线计算出来的。',
        '视场非常小——两度，大约一个拇指指甲的宽度——所以 1964 年为宽视场增加了第二个观察者，十度，而两者并不总是意见一致。',
        '真相是：每一次测量内部的那只眼睛，是 20 世纪 20 年代十七个人的平均，一次选定，从未被取代。',
        '仪器会被重新校准。',
        '观察者是一件历史文物——但系统运转，因为所有人用的都是同一个。',
    ],
    [
        '一次严肃的颜色测量，总是带着它的条件一起出行。',
        '用哪种光——D65、钨丝灯、房间里的光——因为每种光让同一表面给出不同的数字。',
        '用哪个观察者，两度还是十度。',
        '用哪种几何条件：光以四十五度入射、正面读取，还是从各个方向漫射、按一个角度读取，因为光泽就藏在那里。',
        '还有仪器本身是否经过校准——在测量前对照已知的白板、一盏灯校准过。',
        '没有这些条件，两个实验室可以测量同一种油漆、得出不同结果，而且两者都对：问题不同。',
        '保留这些条件，数字就变得可移植：任何人、在任何地方，都能重建它。',
        '这就是本节对其指标所坚持的标准。',
        '一个质量分数、一个色差、一个色域百分比：每一个都是穿着更短外衣的一次测量。',
        '接下来的几集会逐一打开它们——而第一个问题就是这一集的问题。',
        '到底测量了什么——在谁的光下、用谁的眼睛？',
    ],
]

PA = [
    [
        'ਇਸ ਲੜੀ ਦਾ ਹਰ ਰੰਗ ਨੰਬਰ — ਹਰ XYZ ਤਿੱਕੜੀ, ਹਰ ਗੈਮਟ ਦਾਅਵਾ — ਇੱਕ ਮਾਪ ਵਿੱਚੋਂ ਨਿਕਲਿਆ ਹੈ।',
        'ਕੁਝ ਰੋਸ਼ਨੀ ਵੱਲ ਕੀਤਾ ਗਿਆ; ਇੱਕ ਨੰਬਰ ਵਾਪਸ ਆਇਆ।',
        "ਪਰ 'ਰੰਗ ਮਾਪਣਾ' ਲੰਬਾਈ ਮਾਪਣ ਨਾਲੋਂ ਵਧੇਰੇ ਅਜੀਬ ਕੰਮ ਹੈ, ਕਿਉਂਕਿ ਰੰਗ ਵਸਤੂ ਦੇ ਅੰਦਰ ਕੋਈ ਵਿਸ਼ੇਸ਼ਤਾ ਨਹੀਂ ਹੈ।",
        'ਇਹ ਉਹ ਜਵਾਬ ਹੈ ਜੋ ਅੱਖ ਰੋਸ਼ਨੀ ਨੂੰ ਦਿੰਦੀ ਹੈ।',
        'ਇਸ ਲਈ ਰੰਗ ਦਾ ਮਾਪ ਇੱਕੋ ਕੋਟ ਪਹਿਨੀਆਂ ਤਿੰਨ ਮਾਪਾਂ ਹਨ: ਆਉਣ ਵਾਲੀ ਰੋਸ਼ਨੀ, ਉਹ ਸਤਹ ਜਾਂ ਸਕ੍ਰੀਨ ਜਿਸ ਤੋਂ ਇਹ ਆਈ, ਅਤੇ ਲੈਣ ਵਾਲੀ ਅੱਖ ਦਾ ਮਾਡਲ।',
        'ਤਿੰਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਇੱਕ ਬਦਲੋ — ਨੰਬਰ ਉਸੇ ਟੁਕੜੇ ਲਈ ਬਦਲ ਜਾਂਦਾ ਹੈ।',
        'ਇਹ ਐਪੀਸੋਡ ਇਸਨੂੰ ਖੋਲ੍ਹਦਾ ਹੈ।',
        'ਯੰਤਰਾਂ ਦੇ ਤਿੰਨ ਪਰਿਵਾਰ — ਵੱਖ-ਵੱਖ ਚੀਜ਼ਾਂ ਮਾਪਦੇ ਹਨ।',
        'ਉਹਨਾਂ ਦੀ ਹਰ ਰੀਡਿੰਗ ਦੇ ਪਿੱਛੇ ਇੱਕ ਕਾਲਪਨਿਕ ਨਿਰੀਖਕ ਖੜ੍ਹਾ ਹੈ।',
        'ਅਤੇ ਸ਼ਰਤਾਂ ਦੀ ਇੱਕ ਸੂਚੀ ਹੈ — ਰੋਸ਼ਨੀ, ਕੋਣ, ਕੈਲੀਬ੍ਰੇਸ਼ਨ — ਜੋ ਇੱਕ ਨੰਬਰ ਮੰਨ ਲੈਂਦਾ ਹੈ।',
        'ਰੰਗ ਦਾ ਮਾਪ ਕਾਗਜ਼ਾਤ ਵਾਲਾ ਦਾਅਵਾ ਹੈ।',
        'ਇਹ ਰਹੇ ਕਾਗਜ਼ਾਤ।',
    ],
    [
        'ਸਭ ਤੋਂ ਸਰਲ ਯੰਤਰ ਟ੍ਰਾਈਸਟਿਮੂਲਸ ਕਲਰੀਮੀਟਰ ਹੈ।',
        'ਇਹ ਤਿੰਨ ਜਾਂ ਚਾਰ ਫਿਲਟਰਾਂ ਵਿੱਚੋਂ ਰੋਸ਼ਨੀ ਨੂੰ ਦੇਖਦਾ ਹੈ ਜੋ ਅੱਖ ਦੀਆਂ ਤਿੰਨ ਪ੍ਰਤੀਕਿਰਿਆਵਾਂ ਦੀ ਨਕਲ ਕਰਦੇ ਹਨ, ਅਤੇ ਇਹ ਸਿੱਧੇ ਤਿੰਨ ਨੰਬਰ ਦਿੰਦਾ ਹੈ — X, Y ਅਤੇ Z।',
        'ਇਹ ਤੇਜ਼, ਸਸਤਾ ਅਤੇ ਇੱਕ ਕੰਮ ਵਿੱਚ ਚੰਗਾ ਹੈ: ਰੋਸ਼ਨੀ ਦੀ ਤੁਲਨਾ ਉਸ ਨਿਸ਼ਾਨੇ ਨਾਲ ਕਰਨਾ ਜੋ ਇਹ ਜਾਣਦਾ ਹੈ।',
        'ਪਰ ਇਸਦੇ ਫਿਲਟਰ ਅੱਖ ਦਾ ਅੰਦਾਜ਼ਾ ਲਾਉਂਦੇ ਹਨ, ਇਸ ਲਈ ਨੁਕੀਲੇ ਸਪੈਕਟ੍ਰਮ ਨਾਲ — ਇੱਕ LED, ਇੱਕ ਲੇਜ਼ਰ — ਅੰਦਾਜ਼ਾ ਫੇਲ੍ਹ ਹੋ ਸਕਦਾ ਹੈ, ਅਤੇ ਕਲਰੀਮੀਟਰ ਭਰੋਸੇ ਨਾਲ ਗਲਤ ਹੋ ਸਕਦਾ ਹੈ।',
        'ਸਪੈਕਟ੍ਰੋਫੋਟੋਮੀਟਰ ਇੱਕ ਹੌਲੀ ਸਵਾਲ ਪੁੱਛਦਾ ਹੈ।',
        "ਤਿੰਨ ਜਵਾਬਾਂ ਦੀ ਬਜਾਏ, ਇਹ ਇੱਕ ਸਤਹ ਨੂੰ ਤਰੰਗ-ਲੰਬਾਈ ਦਰ ਤਰੰਗ-ਲੰਬਾਈ ਮਾਪਦਾ ਹੈ: ਸਪੈਕਟ੍ਰਮ ਦੇ ਹਰ ਕਦਮ 'ਤੇ ਕਿੰਨੀ ਰੋਸ਼ਨੀ ਉਛਲਦੀ ਹੈ।",
        'ਉਹ ਵਕਰ ਸਤਹ ਦਾ ਅੰਗੂਠਾ-ਨਿਸ਼ਾਨ ਹੈ: ਇਸ ਤੋਂ, ਇੱਕ ਰੋਸ਼ਨੀ ਸਰੋਤ ਨਾਲ, ਕਿਸੇ ਵੀ ਰੋਸ਼ਨੀ ਹੇਠਾਂ ਰੰਗ ਗਿਣਿਆ ਜਾ ਸਕਦਾ ਹੈ।',
        'ਤੀਜਾ ਯੰਤਰ, ਸਪੈਕਟ੍ਰੋਰੇਡੀਓਮੀਟਰ, ਰੋਸ਼ਨੀ ਨੂੰ ਖੁਦ ਇਸੇ ਤਰ੍ਹਾਂ ਮਾਪਦਾ ਹੈ — ਲੈਂਪ ਜਾਂ ਸਕ੍ਰੀਨ ਦਾ ਸਪੈਕਟ੍ਰਮ।',
        'ਇੱਕ ਯੰਤਰ ਅੱਖ ਦੀ ਨਕਲ ਕਰਦਾ ਹੈ, ਇੱਕ ਵਸਤੂ ਦਾ ਅੰਗੂਠਾ-ਨਿਸ਼ਾਨ ਲੈਂਦਾ ਹੈ, ਇੱਕ ਰੋਸ਼ਨੀ ਨੂੰ ਰਿਕਾਰਡ ਕਰਦਾ ਹੈ।',
        'ਉਹੀ ਪ੍ਰਯੋਗਸ਼ਾਲਾ ਬੈਂਚ, ਤਿੰਨ ਵੱਖਰੇ ਸਵਾਲ।',
    ],
    [
        'ਹਰ ਨੰਬਰ ਦੇ ਪਿੱਛੇ ਇੱਕ ਅਜਿਹਾ ਵਿਅਕਤੀ ਖੜ੍ਹਾ ਹੈ ਜੋ ਮੌਜੂਦ ਹੀ ਨਹੀਂ ਹੈ।',
        "1920 ਦੇ ਦਹਾਕੇ ਵਿੱਚ, ਇੰਪੀਰੀਅਲ ਕਾਲਜ ਵਿਖੇ ਰਾਈਟ ਅਤੇ ਨੈਸ਼ਨਲ ਫਿਜ਼ੀਕਲ ਲੈਬੋਰੇਟਰੀ ਵਿਖੇ ਗਿਲਡ ਨੇ ਵਲੰਟੀਅਰਾਂ ਤੋਂ ਹਨੇਰੇ ਕਮਰਿਆਂ ਵਿੱਚ ਰੰਗ ਮਿਲਵਾਏ: ਇੱਕ ਚੱਕਰ ਦੇ ਇੱਕ ਅੱਧ 'ਤੇ ਰੋਸ਼ਨੀ, ਦੂਜੇ ਅੱਧ 'ਤੇ ਤਿੰਨ ਲੈਂਪ, ਜਦੋਂ ਤੱਕ ਮੇਲ ਨਾ ਖਾਂਦੇ, ਅਡਜਸਟ ਕੀਤੇ ਗਏ।",
        'ਦੋਵਾਂ ਲੈਬਾਂ ਵਿਚਕਾਰ, ਸਤਾਰਾਂ ਲੋਕ।',
        '1931 ਵਿੱਚ CIE ਨੇ ਉਹਨਾਂ ਦੇ ਮੇਲਾਂ ਦਾ ਔਸਤ ਕੱਢ ਕੇ ਮਿਆਰੀ ਨਿਰੀਖਕ ਬਣਾਇਆ: ਤਿੰਨ ਵਕਰ ਜੋ ਦੱਸਦੇ ਹਨ ਕਿ ਇਹ ਅੱਖ ਹਰ ਤਰੰਗ-ਲੰਬਾਈ ਨੂੰ ਕਿਵੇਂ ਜਵਾਬ ਦਿੰਦੀ ਹੈ।',
        'ਉਸ ਨਿਰੀਖਕ ਦਾ ਹਰ ਮੁੱਲ ਉਹਨਾਂ ਵਕਰਾਂ ਰਾਹੀਂ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ।',
        "ਖੇਤਰ ਛੋਟਾ ਸੀ — ਦੋ ਡਿਗਰੀ, ਅੰਗੂਠੇ ਦੇ ਨਹੁੰ ਦੀ ਚੌੜਾਈ — ਇਸ ਲਈ 1964 ਵਿੱਚ ਚੌੜੇ ਖੇਤਰਾਂ ਲਈ ਦੂਜਾ ਨਿਰੀਖਕ ਜੋੜਿਆ ਗਿਆ, ਦਸ ਡਿਗਰੀ 'ਤੇ, ਅਤੇ ਦੋਵੇਂ ਹਮੇਸ਼ਾ ਸਹਿਮਤ ਨਹੀਂ ਹੁੰਦੇ।",
        'ਸੱਚ ਇਹੀ ਹੈ: ਹਰ ਮਾਪ ਦੇ ਅੰਦਰਲੀ ਅੱਖ 1920 ਦੇ ਦਹਾਕੇ ਦੇ ਸਤਾਰਾਂ ਲੋਕਾਂ ਦਾ ਔਸਤ ਹੈ, ਇੱਕ ਵਾਰ ਚੁਣੀ ਗਈ ਅਤੇ ਕਦੇ ਬਦਲੀ ਨਹੀਂ ਗਈ।',
        'ਯੰਤਰ ਮੁੜ-ਕੈਲੀਬ੍ਰੇਟ ਹੋ ਜਾਂਦੇ ਹਨ।',
        'ਨਿਰੀਖਕ ਇੱਕ ਇਤਿਹਾਸਕ ਕਲਾਕ੍ਰਿਤੀ ਹੈ — ਅਤੇ ਸਿਸਟਮ ਕੰਮ ਕਰਦਾ ਹੈ, ਕਿਉਂਕਿ ਹਰ ਕੋਈ ਇੱਕੋ ਜਿਹਾ ਵਰਤਦਾ ਹੈ।',
    ],
    [
        'ਇੱਕ ਗੰਭੀਰ ਰੰਗ ਮਾਪ ਹਮੇਸ਼ਾ ਆਪਣੀਆਂ ਸ਼ਰਤਾਂ ਨਾਲ ਸਫ਼ਰ ਕਰਦਾ ਹੈ।',
        'ਕਿਹੜੀ ਰੋਸ਼ਨੀ — D65, ਟੰਗਸਟਨ, ਕਮਰੇ ਦੀ ਰੋਸ਼ਨੀ — ਕਿਉਂਕਿ ਹਰ ਰੋਸ਼ਨੀ ਇੱਕੋ ਸਤਹ ਨੂੰ ਵੱਖਰੇ ਨੰਬਰ ਦਿੰਦੀ ਹੈ।',
        'ਕਿਹੜਾ ਨਿਰੀਖਕ, ਦੋ ਡਿਗਰੀ ਜਾਂ ਦਸ।',
        "ਕਿਹੜੀ ਜਿਓਮੈਟਰੀ: ਰੋਸ਼ਨੀ ਪੈਂਤਾਲੀ ਡਿਗਰੀ 'ਤੇ ਆਵੇ ਅਤੇ ਸਿੱਧਾ ਪੜ੍ਹੀ ਜਾਵੇ, ਜਾਂ ਹਰ ਦਿਸ਼ਾ ਤੋਂ ਛਿੜਕੀ ਜਾਵੇ ਅਤੇ ਇੱਕ ਕੋਣ 'ਤੇ ਪੜ੍ਹੀ ਜਾਵੇ, ਕਿਉਂਕਿ ਚਮਕ ਉੱਥੇ ਰਹਿੰਦੀ ਹੈ।",
        'ਅਤੇ ਕੀ ਯੰਤਰ ਖੁਦ ਕੈਲੀਬ੍ਰੇਟ ਕੀਤਾ ਗਿਆ ਸੀ — ਇੱਕ ਜਾਣੀ ਚਿੱਟੀ ਟਾਈਲ, ਇੱਕ ਲੈਂਪ ਨਾਲ ਮਿਲਾ ਕੇ — ਮਾਪਣ ਤੋਂ ਪਹਿਲਾਂ।',
        'ਉਹਨਾਂ ਤੋਂ ਬਿਨਾਂ, ਦੋ ਪ੍ਰਯੋਗਸ਼ਾਲਾਵਾਂ ਇੱਕੋ ਰੰਗ ਮਾਪ ਸਕਦੀਆਂ ਹਨ, ਅਸਹਿਮਤ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਅਤੇ ਦੋਵੇਂ ਸਹੀ ਹੋ ਸਕਦੀਆਂ ਹਨ: ਵੱਖਰੇ ਸਵਾਲ।',
        'ਉਹਨਾਂ ਨੂੰ ਰੱਖੋ, ਅਤੇ ਨੰਬਰ ਪੋਰਟੇਬਲ ਬਣ ਜਾਂਦਾ ਹੈ: ਕੋਈ ਵੀ, ਕਿਤੇ ਵੀ, ਇਸਨੂੰ ਦੁਬਾਰਾ ਬਣਾ ਸਕਦਾ ਹੈ।',
        "ਇਹੀ ਉਹ ਮਿਆਰ ਹੈ ਜਿਸ 'ਤੇ ਇਸ ਭਾਗ ਆਪਣੇ ਮੈਟ੍ਰਿਕਸ ਨੂੰ ਰੱਖਦਾ ਹੈ।",
        'ਇੱਕ ਗੁਣਵੱਤਾ ਸਕੋਰ, ਇੱਕ ਰੰਗ ਫਰਕ, ਇੱਕ ਗੈਮਟ ਪ੍ਰਤੀਸ਼ਤ: ਹਰ ਇੱਕ ਛੋਟਾ ਕੋਟ ਪਹਿਨਿਆ ਮਾਪ ਹੈ।',
        'ਅਗਲੇ ਐਪੀਸੋਡ ਉਹਨਾਂ ਨੂੰ ਇੱਕ-ਇੱਕ ਕਰਕੇ ਖੋਲ੍ਹਦੇ ਹਨ — ਅਤੇ ਪਹਿਲਾ ਸਵਾਲ ਇਸ ਐਪੀਸੋਡ ਵਾਲਾ ਹੀ ਹੁੰਦਾ ਹੈ।',
        'ਅਸਲ ਵਿੱਚ ਕੀ ਮਾਪਿਆ ਗਿਆ — ਅਤੇ ਕਿਸਦੀ ਰੋਸ਼ਨੀ ਹੇਠਾਂ, ਅਤੇ ਕਿਸਦੀ ਅੱਖ ਨਾਲ?',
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
        with open(os.path.join(SUBS, f"measurement.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "measurement.en.studio.srt"), "w") as f:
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
        lines = [f"# What is Reflection? ({NAMES[lang]})",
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
