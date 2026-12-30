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

Outputs: subtitles/delta-e.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/delta-e.en.studio.srt (English, pre-shifted by the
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
        'Deux peintures quittent une usine.',
        "L'une est l'étalon ; l'autre devrait lui correspondre.",
        'Le client pose la plus vieille question de la fabrication des couleurs : à quel point sont-elles différentes ?',
        "Pas différentes en longueur d'onde, pas différentes en recette — différentes à regarder.",
        "Delta E est la réponse de la famille : un seul nombre censé être la taille d'une différence de couleur telle qu'une personne la voit.",
        "La lettre E vient de l'allemand Empfindung — sensation — et l'ambition est écrite dans le nom.",
        "Chaque formule de delta E est conçue autour d'un ancrage : une valeur de un devrait être une différence juste perceptible, le plus petit écart qu'un spectateur puisse saisir.",
        'En dessous de un, une correspondance.',
        'Quelques unités, un écart visible.',
        "Les formules ne s'entendent sur rien d'autre — et il y en a quatre dans cette histoire, chacune construite parce que la précédente mesurait mal certaines couleurs.",
        'Elles partagent toutes la même idée des espaces de couleur : construire un espace où des distances égales signifient des différences égales, puis mesurer la distance.',
        "Toute l'histoire du delta E est cet espace qui refuse de coopérer.",
    ],
    [
        'La première tentative est de la géométrie pure.',
        "CIE76, de 1976, prend les deux couleurs dans l'espace Lab — la clarté et les deux axes opposés — et mesure la distance en ligne droite entre elles.",
        'Trois différences, au carré, additionnées, racine carrée.',
        'On ne peut pas faire plus simple, et cela repose sur la promesse de Lab que ses distances sont régulières.',
        'Elles ne le sont pas.',
        "Lab étire certaines régions et en comprime d'autres : trois unités parmi des jaunes saturés peuvent être presque invisibles, les mêmes parmi des gris ternes crient, et les bleus sont les plus mal comptés de tous.",
        "Même l'ancrage a glissé.",
        "Conçues pour qu'une unité signifie juste perceptible.",
        "Quand Mahy et ses collègues l'ont remesurée contre des données de discrimination en 1994, sa différence juste perceptible est ressortie plus près de 2,3.",
        "L'industrie ne l'a pas abandonnée — elle l'a rapiécée.",
        'Deux fois.',
    ],
    [
        'CIE94 garde le même espace et la même distance, mais cesse de traiter les différences de la même façon.',
        "Il divise l'écart en clarté, chroma — à quel point c'est saturé — et teinte, et divise chacun par un poids qui grandit là où l'œil pardonne.",
        "Une différence de chroma entre deux couleurs vives compte pour moins que la même différence entre deux gris, parce que c'est ainsi que la discrimination se comporte.",
        'Il est livré avec deux jeux de poids : un pour les arts graphiques, un pour les textiles.',
        "Puis, en 2001, CIEDE2000 a reconstruit la formule avec cinq corrections : des poids séparés pour la clarté, le chroma et la teinte, un correctif qui ré-étire l'échelle pour les couleurs presque neutres, et un terme de rotation pour la région bleue, où les formules surestimaient le plus les différences.",
        "Ce n'est plus une distance dans aucun sens géométrique — c'est un instrument ajusté, une vingtaine d'étapes réglées jusqu'à ce que ses réponses correspondent à des milliers de jugements.",
        "Et ça a marché : c'est encore la formule de référence aujourd'hui.",
        "Son monde est les nuanciers et l'imprimé — des échantillons près de cent candelas par mètre carré, sous une lumière ordinaire.",
        'La série est allée quelque part de plus lumineux.',
    ],
    [
        "CIEDE2000 n'a jamais été vérifié en dessous d'une candela par mètre carré, ni au-dessus de cent — et pour le bleu primaire BT.709, il sous-estime l'erreur.",
        "La plage dynamique élevée vit à mille candelas et au-delà, dans les gamuts du HDR, alors en 2019 la télévision a construit le sien : Delta E ITP, la Recommandation BT.2124 de l'UIT.",
        'Il abandonne Lab entièrement.',
        "Les deux couleurs sont converties en ICtCp — l'espace HDR construit sur la courbe PQ — remises à l'échelle dans sa forme ITP.",
        "La distance y est prise, multipliée par 720 pour que un atterrisse sur une différence juste perceptible, dans les conditions de visionnage critiques que la norme définit.",
        'Chaque formule partage une hypothèse — que les deux couleurs ont été mesurées sous une seule lumière, pour un seul observateur.',
        'Ce qui arrive quand la lumière, ou les yeux, changent : quand deux couleurs se mesurent identiques, et ne sont pas les mêmes.',
    ],
]

ES = [
    [
        'Dos pinturas salen de una fábrica.',
        'Una es el estándar; la otra debería igualarla.',
        'El cliente hace la pregunta más antigua de la fabricación del color: ¿qué tan diferentes son?',
        'No diferentes en longitud de onda, no diferentes en receta — diferentes a la vista.',
        'Delta E es la respuesta de la familia: un solo número destinado a ser el tamaño de una diferencia de color tal como la ve una persona.',
        'La letra E viene del alemán Empfindung — sensación — y la ambición está escrita en el nombre.',
        'Cada fórmula de delta E está diseñada alrededor de un ancla: un valor de uno debería ser una diferencia apenas perceptible, la brecha más pequeña que un espectador puede captar.',
        'Por debajo de uno, una coincidencia.',
        'Unas pocas unidades, un fallo visible.',
        'Las fórmulas no se ponen de acuerdo en nada más — y hay cuatro en esta historia, cada una construida porque la anterior medía mal algunos colores.',
        'Todas comparten la misma idea de los espacios de color: construir un espacio donde distancias iguales signifiquen diferencias iguales, y luego medir la distancia.',
        'Toda la historia del delta E es ese espacio negándose a cooperar.',
    ],
    [
        'El primer intento es geometría pura.',
        'CIE76, de 1976, toma los dos colores en el espacio Lab — luminosidad y los dos ejes oponentes — y mide la distancia en línea recta entre ellos.',
        'Tres diferencias, al cuadrado, sumadas, raíz cuadrada.',
        'No podría ser más simple, y descansa en la promesa de Lab de que sus distancias son uniformes.',
        'No lo son.',
        'Lab estira algunas regiones y comprime otras: tres unidades entre amarillos saturados pueden ser casi invisibles, las mismas entre grises apagados gritan, y los azules son los peor contados de todos.',
        'Incluso el ancla se deslizó.',
        'Diseñadas para que una unidad significara apenas perceptible.',
        'Cuando Mahy y sus colegas la volvieron a medir contra datos de discriminación en 1994, su diferencia apenas perceptible salió más cerca de 2,3.',
        'La industria no la abandonó — la parcheó.',
        'Dos veces.',
    ],
    [
        'CIE94 mantiene el mismo espacio y la misma distancia, pero deja de tratar las diferencias por igual.',
        'Divide la brecha en luminosidad, croma — qué tan saturado — y tono, y divide cada una por un peso que crece donde el ojo perdona.',
        'Una diferencia de croma entre dos colores vivos cuenta menos que la misma diferencia entre dos grises, porque así se comporta la discriminación.',
        'Viene con dos conjuntos de pesos: uno para las artes gráficas, otro para los textiles.',
        'Luego, en 2001, CIEDE2000 reconstruyó la fórmula con cinco correcciones: pesos separados para luminosidad, croma y tono, una corrección que vuelve a estirar la escala para los colores casi neutros, y un término de rotación para la región azul, donde las fórmulas sobreestimaban más las diferencias.',
        'Ya no es una distancia en ningún sentido geométrico — es un instrumento ajustado, una veintena de pasos afinados hasta que sus respuestas coincidieron con miles de juicios.',
        'Y funcionó: sigue siendo la fórmula de referencia hoy.',
        'Su mundo es las muestras de pintura y la imprenta — muestras cerca de cien candelas por metro cuadrado, bajo luz ordinaria.',
        'La serie ha estado en algún lugar más brillante.',
    ],
    [
        'CIEDE2000 nunca fue verificado por debajo de una candela por metro cuadrado, ni por encima de cien — y para el azul primario BT.709, subestima el error.',
        'El alto rango dinámico vive a mil candelas y más allá, en las gamas del HDR, así que en 2019 la televisión construyó el suyo: Delta E ITP, Recomendación BT.2124 de la UIT.',
        'Abandona Lab por completo.',
        'Los dos colores se convierten a ICtCp — el espacio HDR construido sobre la curva PQ — reescalados a su forma ITP.',
        'La distancia se toma allí, multiplicada por 720 para que uno aterrice en una diferencia apenas perceptible, bajo el visionado crítico que el estándar define.',
        'Cada fórmula comparte una suposición — que los dos colores fueron medidos bajo una sola luz, para un solo observador.',
        'Lo que pasa cuando la luz, o los ojos, cambian: cuando dos colores miden idéntico, y no son lo mismo.',
    ],
]

IT = [
    [
        'Due vernici lasciano una fabbrica.',
        "Una è lo standard; l'altra deve corrisponderle.",
        'Il cliente pone la domanda più antica della produzione del colore: quanto sono diverse?',
        "Non diverse in lunghezza d'onda, non diverse in ricetta — diverse da guardare.",
        'Delta E è la risposta della famiglia: un solo numero che dovrebbe essere la dimensione di una differenza di colore come la vede una persona.',
        "La lettera E viene dal tedesco Empfindung — sensazione — e l'ambizione è scritta nel nome.",
        "Ogni formula delta E è progettata intorno a un'ancora: un valore di uno dovrebbe essere una differenza appena percepibile, il divario più piccolo che uno spettatore possa cogliere.",
        'Sotto uno, una corrispondenza.',
        'Poche unità, un errore visibile.',
        "Le formule non sono d'accordo su nient'altro — e ce ne sono quattro in questa storia, ognuna costruita perché quella prima misurava male alcuni colori.",
        'Condividono tutte la stessa idea degli spazi colore: costruire uno spazio dove distanze uguali significano differenze uguali, poi misurare la distanza.',
        'Tutta la storia del delta E è quello spazio che si rifiuta di collaborare.',
    ],
    [
        'Il primo tentativo è geometria pura.',
        'CIE76, del 1976, prende i due colori nello spazio Lab — la luminosità e i due assi opponenti — e misura la distanza in linea retta tra loro.',
        'Tre differenze, al quadrato, sommate, radice quadrata.',
        'Non potrebbe essere più semplice, e poggia sulla promessa di Lab che le sue distanze siano uniformi.',
        'Non lo sono.',
        'Lab allunga alcune regioni e ne comprime altre: tre unità tra gialli saturi possono essere quasi invisibili, le stesse tra grigi spenti urlano, e i blu sono i contati peggio di tutti.',
        "Perfino l'ancora è scivolata.",
        "Progettate perché un'unità significasse appena percepibile.",
        'Quando Mahy e colleghi la rimisurarono contro dati di discriminazione nel 1994, la sua differenza appena percepibile risultò più vicina a 2,3.',
        "L'industria non l'ha abbandonata — l'ha rattoppata.",
        'Due volte.',
    ],
    [
        'CIE94 mantiene lo stesso spazio e la stessa distanza, ma smette di trattare le differenze allo stesso modo.',
        "Divide il divario in luminosità, croma — quanto è saturo — e tinta, e divide ciascuno per un peso che cresce dove l'occhio perdona.",
        'Una differenza di croma tra due colori vividi conta meno della stessa differenza tra due grigi, perché è così che la discriminazione si comporta.',
        "Viene fornito con due serie di pesi: una per le arti grafiche, una per i tessili.",
        'Poi, nel 2001, CIEDE2000 ha ricostruito la formula con cinque correzioni: pesi separati per luminosità, croma e tinta, una correzione che riallunga la scala per i colori quasi neutri, e un termine di rotazione per la regione blu, dove le formule sovrastimavano le differenze nel modo peggiore.',
        'Non è più una distanza in alcun senso geometrico — è uno strumento tarato, una ventina di passaggi regolati finché le sue risposte non hanno corrisposto a migliaia di giudizi.',
        'E ha funzionato: è ancora la formula di riferimento oggi.',
        'Il suo mondo è i campioni di vernice e la stampa — campioni vicino a cento candele per metro quadrato, in luce ordinaria.',
        'La serie è stata da qualche parte più luminosa.',
    ],
    [
        "CIEDE2000 non è mai stato verificato sotto una candela per metro quadrato, né sopra cento — e per il blu primario BT.709, sottostima l'errore.",
        "L'alta gamma dinamica vive a mille candele e oltre, nelle gamme dell'HDR, così nel 2019 la televisione ha costruito il suo: Delta E ITP, Raccomandazione BT.2124 dell'ITU.",
        'Abbandona Lab del tutto.',
        'I due colori vengono convertiti in ICtCp — lo spazio HDR costruito sulla curva PQ — riscalati nella sua forma ITP.',
        'La distanza viene presa lì, moltiplicata per 720 in modo che uno atterri su una differenza appena percepibile, nelle condizioni di visione critiche che lo standard definisce.',
        "Ogni formula condivide un'assunzione — che i due colori siano stati misurati sotto una sola luce, per un solo osservatore.",
        'Cosa succede quando la luce, o gli occhi, cambiano: quando due colori misurano identici, e non sono gli stessi.',
    ],
]

PT_BR = [
    [
        'Duas tintas saem de uma fábrica.',
        'Uma é o padrão; a outra deve corresponder a ele.',
        'O cliente faz a pergunta mais antiga da fabricação de cores: quão diferentes elas são?',
        'Não diferentes em comprimento de onda, não diferentes em receita — diferentes de olhar.',
        'Delta E é a resposta da família: um único número destinado a ser o tamanho de uma diferença de cor como uma pessoa a vê.',
        'A letra E vem do alemão Empfindung — sensação — e a ambição está escrita no nome.',
        'Cada fórmula de delta E é projetada em torno de uma âncora: um valor de um deveria ser uma diferença apenas perceptível, a menor lacuna que um espectador pode captar.',
        'Abaixo de um, uma correspondência.',
        'Algumas unidades, um erro visível.',
        'As fórmulas discordam sobre todo o resto — e há quatro delas nesta história, cada uma construída porque a anterior media algumas cores errado.',
        'Todas compartilham a mesma ideia dos espaços de cor: construir um espaço onde distâncias iguais significam diferenças iguais, depois medir a distância.',
        'Toda a história do delta E é esse espaço se recusando a cooperar.',
    ],
    [
        'A primeira tentativa é geometria pura.',
        'CIE76, de 1976, pega as duas cores no espaço Lab — luminosidade e os dois eixos oponentes — e mede a distância em linha reta entre elas.',
        'Três diferenças, ao quadrado, somadas, raiz quadrada.',
        'Não poderia ser mais simples, e repousa sobre a promessa do Lab de que suas distâncias são uniformes.',
        'Elas não são.',
        'O Lab estica algumas regiões e comprime outras: três unidades entre amarelos saturados podem ser quase invisíveis, as mesmas entre cinzas apagados gritam, e os azuis são os piores contados de todos.',
        'Até a âncora escorregou.',
        'Projetadas para que uma unidade significasse apenas perceptível.',
        'Quando Mahy e colegas a remediram contra dados de discriminação em 1994, sua diferença apenas perceptível saiu mais perto de 2,3.',
        'A indústria não a abandonou — ela a remendou.',
        'Duas vezes.',
    ],
    [
        'CIE94 mantém o mesmo espaço e a mesma distância, mas para de tratar as diferenças da mesma forma.',
        'Ele divide a lacuna em luminosidade, croma — quão saturado — e matiz, e divide cada uma por um peso que cresce onde o olho perdoa.',
        'Uma diferença de croma entre duas cores vivas conta menos do que a mesma diferença entre dois cinzas, porque é assim que a discriminação se comporta.',
        'Ele vem com dois conjuntos de pesos: um para as artes gráficas, um para os têxteis.',
        'Depois, em 2001, o CIEDE2000 reconstruiu a fórmula com cinco correções: pesos separados para luminosidade, croma e matiz, uma correção que reestica a escala para cores quase neutras, e um termo de rotação para a região azul, onde as fórmulas superestimavam as diferenças da pior forma.',
        'Não é mais uma distância em nenhum sentido geométrico — é um instrumento ajustado, vinte e poucos passos afinados até suas respostas corresponderem a milhares de julgamentos.',
        'E funcionou: ainda é a fórmula de referência hoje.',
        'Seu mundo é as amostras de tinta e a impressão — amostras perto de cem candelas por metro quadrado, sob luz comum.',
        'A série esteve em algum lugar mais brilhante.',
    ],
    [
        'O CIEDE2000 nunca foi verificado abaixo de uma candela por metro quadrado, nem acima de cem — e para o azul primário BT.709, ele subestima o erro.',
        'A alta faixa dinâmica vive a mil candelas e além, nas gamas do HDR, então em 2019 a televisão construiu o seu: Delta E ITP, Recomendação BT.2124 da ITU.',
        'Ele abandona o Lab inteiramente.',
        'As duas cores são convertidas para ICtCp — o espaço HDR construído sobre a curva PQ — reescaladas para sua forma ITP.',
        'A distância é tomada lá, multiplicada por 720 para que um pouse sobre uma diferença apenas perceptível, sob a visualização crítica que o padrão define.',
        'Cada fórmula compartilha uma suposição — que as duas cores foram medidas sob uma única luz, para um único observador.',
        'O que acontece quando a luz, ou os olhos, mudam: quando duas cores medem idêntico, e não são as mesmas.',
    ],
]

PT_PT = [
    [
        'Duas tintas saem de uma fábrica.',
        'Uma é o padrão; a outra deve corresponder-lhe.',
        'O cliente faz a pergunta mais antiga do fabrico de cores: quão diferentes elas são?',
        'Não diferentes em comprimento de onda, não diferentes em receita — diferentes de olhar.',
        'Delta E é a resposta da família: um único número destinado a ser o tamanho de uma diferença de cor como uma pessoa a vê.',
        'A letra E vem do alemão Empfindung — sensação — e a ambição está escrita no nome.',
        'Cada fórmula de delta E é projetada em torno de uma âncora: um valor de um deveria ser uma diferença apenas percetível, a menor lacuna que um espectador pode captar.',
        'Abaixo de um, uma correspondência.',
        'Algumas unidades, um erro visível.',
        'As fórmulas discordam sobre todo o resto — e há quatro delas nesta história, cada uma construída porque a anterior media algumas cores errado.',
        'Todas partilham a mesma ideia dos espaços de cor: construir um espaço onde distâncias iguais significam diferenças iguais, depois medir a distância.',
        'Toda a história do delta E é esse espaço a recusar-se a cooperar.',
    ],
    [
        'A primeira tentativa é geometria pura.',
        'CIE76, de 1976, pega nas duas cores no espaço Lab — luminosidade e os dois eixos oponentes — e mede a distância em linha reta entre elas.',
        'Três diferenças, ao quadrado, somadas, raiz quadrada.',
        'Não poderia ser mais simples, e repousa sobre a promessa do Lab de que as suas distâncias são uniformes.',
        'Elas não são.',
        'O Lab estica algumas regiões e comprime outras: três unidades entre amarelos saturados podem ser quase invisíveis, as mesmas entre cinzentos apagados gritam, e os azuis são os piores contados de todos.',
        'Até a âncora escorregou.',
        'Projetadas para que uma unidade significasse apenas percetível.',
        'Quando Mahy e colegas a remediram contra dados de discriminação em 1994, a sua diferença apenas percetível saiu mais perto de 2,3.',
        'A indústria não a abandonou — remendou-a.',
        'Duas vezes.',
    ],
    [
        'CIE94 mantém o mesmo espaço e a mesma distância, mas para de tratar as diferenças da mesma forma.',
        'Ele divide a lacuna em luminosidade, croma — quão saturado — e matiz, e divide cada uma por um peso que cresce onde o olho perdoa.',
        'Uma diferença de croma entre duas cores vivas conta menos do que a mesma diferença entre dois cinzentos, porque é assim que a discriminação se comporta.',
        'Ele vem com dois conjuntos de pesos: um para as artes gráficas, um para os têxteis.',
        'Depois, em 2001, o CIEDE2000 reconstruiu a fórmula com cinco correções: pesos separados para luminosidade, croma e matiz, uma correção que reestica a escala para cores quase neutras, e um termo de rotação para a região azul, onde as fórmulas superestimavam as diferenças da pior forma.',
        'Não é mais uma distância em nenhum sentido geométrico honesto — é um instrumento ajustado, vinte e poucos passos afinados até as suas respostas corresponderem a milhares de julgamentos.',
        'E funcionou: ainda é a fórmula de referência hoje.',
        'O seu mundo é as amostras de tinta e a impressão — amostras perto de cem candelas por metro quadrado, sob luz comum.',
        'A série esteve em algum lugar mais brilhante.',
    ],
    [
        'O CIEDE2000 nunca foi verificado abaixo de uma candela por metro quadrado, nem acima de cem — e para o azul primário BT.709, ele subestima o erro.',
        'A alta faixa dinâmica vive a mil candelas e além, nas amplas gamas do HDR, então em 2019 a televisão construiu o seu: Delta E ITP, Recomendação BT.2124 da ITU.',
        'Ele abandona o Lab inteiramente.',
        'As duas cores são convertidas para ICtCp — o espaço HDR construído sobre a curva PQ — reescaladas para a sua forma ITP.',
        'A distância é tomada lá, multiplicada por 720 para que um pouse sobre uma diferença apenas percetível, sob a visualização crítica que o padrão define.',
        'Cada fórmula partilha uma suposição — que as duas cores foram medidas sob uma única luz, para um único observador.',
        'O que acontece quando a luz, ou os olhos, mudam: quando duas cores medem idêntico, e não são as mesmas.',
    ],
]

ZH = [
    [
        '两罐油漆离开一家工厂。',
        '一罐是标准；另一罐理应与之匹配。',
        '客户提出了颜色制造中最古老的问题：它们有多不同？',
        '不是波长上的不同，不是配方上的不同——而是看起来不同。',
        'Delta E 是这一家族的答案：一个数字，意在表示一个人所看到的颜色差异的大小。',
        '字母 E 来自德语 Empfindung——感觉——而这份雄心就写在名字里。',
        '每个 delta E 公式都围绕一个锚点设计：数值一应该是恰可察觉差异，即观察者能捕捉到的最小差距。',
        '低于一，就是匹配。',
        '几个单位，就是看得见的偏差。',
        '这些公式在其他一切问题上都意见不一——这个故事里有四个公式，每一个都是因为前一个把某些颜色测错了才被建立起来的。',
        '它们都共享颜色空间的同一个想法：建立一个等距离意味着等差异的空间，然后测量距离。',
        'Delta E 的整个历史，就是那个空间拒绝合作。',
    ],
    [
        '第一次尝试是纯粹的几何。',
        '1976 年的 CIE76 取 Lab 空间中的两个颜色——明度，以及两个对立轴——并测量它们之间的直线距离。',
        '三个差值，平方，相加，开平方根。',
        '再简单不过了，而它依赖于 Lab 的承诺：它的距离是均匀的。',
        '它们不是。',
        'Lab 拉伸某些区域、压缩另一些区域：饱和黄色之间三单位可能几乎看不见，暗灰色之间的同样距离却非常醒目，蓝色被数得最差。',
        '连锚点都滑动了。',
        '设计本意是一个单位意味着恰可察觉。',
        '当 Mahy 及其同事在 1994 年用辨别数据重新测量它时，它的恰可察觉差异得出的结果更接近 2.3。',
        '业界没有抛弃它——而是给它打补丁。',
        '打了两次。',
    ],
    [
        'CIE94 保留了同一个空间和相同的距离，但不再同等对待差异。',
        '它把差距分成明度、彩度——有多饱和——和色调，并把每一项除以一个权重，这个权重在眼睛宽容的地方增大。',
        '两个鲜艳颜色之间的彩度差异，比灰色之间的同样差异算得更轻，因为辨别就是这样运作的。',
        '它附带两套权重：一套给平面艺术，一套给纺织品。',
        '然后，在 2001 年，CIEDE2000 用五项修正重建了公式：明度、彩度和色调的独立权重、一项为近中性色重新拉伸尺度的修正，以及一项针对蓝色区域的旋转项——在那个区域，公式把差异高估得最严重。',
        '它在任何几何意义上都不再是一个距离——它是一件拟合出来的仪器，二十多步不断调校，直到它的答案与成千上万次判断相符。',
        '而且它奏效了：它至今仍是参考公式。',
        '它的世界是油漆样片和印刷——在普通光线下、每平方米约一百坎德拉的样本。',
        '本系列去过更明亮的地方。',
    ],
    [
        'CIEDE2000 从未在每平方米一坎德拉以下得到验证，也没有在一百以上得到验证——而且对于 BT.709 蓝色基色，它低估了误差。',
        '高动态范围生活在一千坎德拉及以上的世界里，在 HDR 的色域中，所以 2019 年电视建立了自己的标准：Delta E ITP，ITU 的 BT.2124 建议书。',
        '它彻底抛弃了 Lab。',
        '两个颜色被转换到 ICtCp——建立在 PQ 曲线上的 HDR 空间——重新缩放为它的 ITP 形式。',
        '距离在那里测得，再乘以 720，使得一落在恰可察觉差异上，在标准所定义的苛刻观看条件下。',
        '每个公式都共享一个假设——两个颜色是在一种光下、为一个观察者测量的。',
        '当光、或眼睛改变时会发生什么：当两个颜色测量起来完全相同，却不是同一种颜色。',
    ],
]

PA = [
    [
        'ਦੋ ਰੰਗ ਇੱਕ ਫੈਕਟਰੀ ਤੋਂ ਨਿਕਲਦੇ ਹਨ।',
        'ਇੱਕ ਮਿਆਰ ਹੈ; ਦੂਜਾ ਉਸ ਨਾਲ ਮੇਲ ਖਾਣਾ ਚਾਹੀਦਾ ਹੈ।',
        'ਗਾਹਕ ਰੰਗ ਨਿਰਮਾਣ ਦਾ ਸਭ ਤੋਂ ਪੁਰਾਣਾ ਸਵਾਲ ਪੁੱਛਦਾ ਹੈ: ਉਹ ਕਿੰਨੇ ਵੱਖਰੇ ਹਨ?',
        'ਤਰੰਗ-ਲੰਬਾਈ ਵਿੱਚ ਵੱਖਰੇ ਨਹੀਂ, ਵਿਅੰਜਨ ਵਿੱਚ ਵੱਖਰੇ ਨਹੀਂ — ਦੇਖਣ ਵਿੱਚ ਵੱਖਰੇ।',
        'ਡੈਲਟਾ E ਪਰਿਵਾਰ ਦਾ ਜਵਾਬ ਹੈ: ਇੱਕੋ ਨੰਬਰ ਜੋ ਰੰਗ ਦੇ ਫਰਕ ਦਾ ਆਕਾਰ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ ਜਿਵੇਂ ਇੱਕ ਵਿਅਕਤੀ ਇਸਨੂੰ ਦੇਖਦਾ ਹੈ।',
        'ਅੱਖਰ E ਜਰਮਨ Empfindung ਤੋਂ ਹੈ — ਸੰਵੇਦਨਾ — ਅਤੇ ਮਹੱਤਵਾਕਾਂਖਾ ਨਾਮ ਵਿੱਚ ਲਿਖੀ ਹੈ।',
        'ਹਰ ਡੈਲਟਾ E ਫਾਰਮੂਲਾ ਇੱਕ ਐਂਕਰ ਦੁਆਲੇ ਡਿਜ਼ਾਈਨ ਕੀਤਾ ਗਿਆ ਹੈ: ਇੱਕ ਦਾ ਮੁੱਲ ਇੱਕ ਸਿਰਫ਼-ਧਿਆਨਯੋਗ ਫਰਕ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਸਭ ਤੋਂ ਛੋਟਾ ਪਾੜਾ ਜੋ ਇੱਕ ਦਰਸ਼ਕ ਫੜ ਸਕਦਾ ਹੈ।',
        'ਇੱਕ ਤੋਂ ਹੇਠਾਂ, ਇੱਕ ਮੇਲ।',
        'ਕੁਝ ਇਕਾਈਆਂ, ਇੱਕ ਦਿਖਾਈ ਦੇਣ ਵਾਲੀ ਗਲਤੀ।',
        "ਫਾਰਮੂਲੇ ਹੋਰ ਹਰ ਚੀਜ਼ 'ਤੇ ਅਸਹਿਮਤ ਹਨ — ਅਤੇ ਇਸ ਕਹਾਣੀ ਵਿੱਚ ਚਾਰ ਹਨ, ਹਰ ਇੱਕ ਇਸ ਲਈ ਬਣਾਇਆ ਗਿਆ ਕਿਉਂਕਿ ਪਿਛਲੇ ਨੇ ਕੁਝ ਰੰਗ ਗਲਤ ਮਾਪੇ ਸਨ।",
        'ਉਹ ਸਾਰੇ ਰੰਗ ਸਪੇਸ ਦੇ ਇੱਕੋ ਵਿਚਾਰ ਨੂੰ ਸਾਂਝਾ ਕਰਦੇ ਹਨ: ਇੱਕ ਅਜਿਹੀ ਸਪੇਸ ਬਣਾਓ ਜਿੱਥੇ ਬਰਾਬਰ ਦੂਰੀਆਂ ਦਾ ਮਤਲਬ ਬਰਾਬਰ ਫਰਕ ਹੋਵੇ, ਫਿਰ ਦੂਰੀ ਮਾਪੋ।',
        'ਡੈਲਟਾ E ਦਾ ਪੂਰਾ ਇਤਿਹਾਸ ਉਸ ਸਪੇਸ ਦਾ ਸਹਿਯੋਗ ਤੋਂ ਇਨਕਾਰ ਕਰਨਾ ਹੈ।',
    ],
    [
        'ਪਹਿਲੀ ਕੋਸ਼ਿਸ਼ ਸ਼ੁੱਧ ਜਿਓਮੈਟਰੀ ਹੈ।',
        'CIE76, 1976 ਤੋਂ, Lab ਸਪੇਸ ਵਿੱਚ ਦੋ ਰੰਗ ਲੈਂਦਾ ਹੈ — ਹਲਕਾਪਨ ਅਤੇ ਦੋ ਵਿਰੋਧੀ ਧੁਰੇ — ਅਤੇ ਉਹਨਾਂ ਵਿਚਕਾਰ ਸਿੱਧੀ-ਰੇਖਾ ਦੂਰੀ ਮਾਪਦਾ ਹੈ।',
        'ਤਿੰਨ ਫਰਕ, ਵਰਗ, ਜੋੜੇ, ਵਰਗ ਮੂਲ।',
        "ਇਹ ਇਸ ਤੋਂ ਸੌਖਾ ਨਹੀਂ ਹੋ ਸਕਦਾ, ਅਤੇ ਇਹ Lab ਦੇ ਵਾਅਦੇ 'ਤੇ ਟਿਕਿਆ ਹੈ ਕਿ ਇਸਦੀਆਂ ਦੂਰੀਆਂ ਬਰਾਬਰ ਹਨ।",
        'ਉਹ ਨਹੀਂ ਹਨ।',
        'Lab ਕੁਝ ਖੇਤਰਾਂ ਨੂੰ ਖਿੱਚਦਾ ਹੈ ਅਤੇ ਹੋਰਾਂ ਨੂੰ ਸੁੰਗੜਾਉਂਦਾ ਹੈ: ਸੰਤ੍ਰਿਪਤ ਪੀਲਿਆਂ ਵਿਚਕਾਰ ਤਿੰਨ ਇਕਾਈਆਂ ਲਗਭਗ ਅਦਿੱਖ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਫਿੱਕੇ ਸਲੇਟੀਆਂ ਵਿਚਕਾਰ ਉਹੀ ਚੀਕਦੀ ਹੈ, ਅਤੇ ਨੀਲੇ ਸਭ ਤੋਂ ਮਾੜੇ ਗਿਣੇ ਜਾਂਦੇ ਹਨ।',
        'ਐਂਕਰ ਵੀ ਖਿਸਕ ਗਿਆ।',
        'ਇਸ ਤਰ੍ਹਾਂ ਡਿਜ਼ਾਈਨ ਕੀਤਾ ਗਿਆ ਕਿ ਇੱਕ ਇਕਾਈ ਦਾ ਮਤਲਬ ਸਿਰਫ਼-ਧਿਆਨਯੋਗ ਹੋਵੇ।',
        "ਜਦੋਂ ਮਾਹੀ ਅਤੇ ਸਾਥੀਆਂ ਨੇ 1994 ਵਿੱਚ ਵਿਤਕਰੇ ਦੇ ਡੇਟਾ ਦੇ ਵਿਰੁੱਧ ਇਸਨੂੰ ਦੁਬਾਰਾ ਮਾਪਿਆ, ਤਾਂ ਇਸਦਾ ਸਿਰਫ਼-ਧਿਆਨਯੋਗ ਫਰਕ 2.3 ਦੇ ਨੇੜੇ ਨਿਕਲਿਆ।",
        'ਉਦਯੋਗ ਨੇ ਇਸਨੂੰ ਛੱਡਿਆ ਨਹੀਂ — ਇਸਨੂੰ ਪੈਚ ਕੀਤਾ।',
        'ਦੋ ਵਾਰ।',
    ],
    [
        'CIE94 ਇੱਕੋ ਸਪੇਸ ਅਤੇ ਦੂਰੀ ਰੱਖਦਾ ਹੈ, ਪਰ ਫਰਕਾਂ ਨਾਲ ਇੱਕੋ ਜਿਹਾ ਵਿਵਹਾਰ ਕਰਨਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ।',
        'ਇਹ ਪਾੜੇ ਨੂੰ ਹਲਕਾਪਨ, ਕ੍ਰੋਮਾ — ਕਿੰਨਾ ਸੰਤ੍ਰਿਪਤ — ਅਤੇ ਰੰਗਤ ਵਿੱਚ ਵੰਡਦਾ ਹੈ, ਅਤੇ ਹਰ ਇੱਕ ਨੂੰ ਇੱਕ ਭਾਰ ਨਾਲ ਵੰਡਦਾ ਹੈ ਜੋ ਉੱਥੇ ਵਧਦਾ ਹੈ ਜਿੱਥੇ ਅੱਖ ਮਾਫ਼ ਕਰਦੀ ਹੈ।',
        'ਚਮਕਦਾਰ ਦੋ ਰੰਗਾਂ ਵਿਚਕਾਰ ਕ੍ਰੋਮਾ ਫਰਕ ਸਲੇਟੀਆਂ ਵਿਚਕਾਰ ਉਸੇ ਫਰਕ ਨਾਲੋਂ ਘੱਟ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ, ਕਿਉਂਕਿ ਵਿਤਕਰਾ ਇਸੇ ਤਰ੍ਹਾਂ ਵਿਵਹਾਰ ਕਰਦਾ ਹੈ।',
        'ਇਹ ਦੋ ਭਾਰ ਸੈੱਟਾਂ ਨਾਲ ਆਉਂਦਾ ਹੈ: ਇੱਕ ਗ੍ਰਾਫਿਕ ਆਰਟਸ ਲਈ, ਇੱਕ ਟੈਕਸਟਾਈਲ ਲਈ।',
        'ਫਿਰ, 2001 ਵਿੱਚ, CIEDE2000 ਨੇ ਪੰਜ ਸੁਧਾਰਾਂ ਨਾਲ ਫਾਰਮੂਲੇ ਨੂੰ ਦੁਬਾਰਾ ਬਣਾਇਆ: ਹਲਕਾਪਨ, ਕ੍ਰੋਮਾ ਅਤੇ ਰੰਗਤ ਲਈ ਵੱਖਰੇ ਭਾਰ, ਨੇੜੇ-ਨਿਰਪੱਖ ਰੰਗਾਂ ਲਈ ਸਕੇਲ ਨੂੰ ਦੁਬਾਰਾ ਖਿੱਚਣ ਵਾਲਾ ਇੱਕ ਸੁਧਾਰ, ਅਤੇ ਨੀਲੇ ਖੇਤਰ ਲਈ ਇੱਕ ਰੋਟੇਸ਼ਨ ਸ਼ਬਦ, ਜਿੱਥੇ ਫਾਰਮੂਲਿਆਂ ਨੇ ਫਰਕਾਂ ਨੂੰ ਸਭ ਤੋਂ ਮਾੜਾ ਵੱਧ ਅੰਦਾਜ਼ਾ ਲਗਾਇਆ ਸੀ।',
        'ਇਹ ਹੁਣ ਕਿਸੇ ਵੀ ਜਿਓਮੈਟ੍ਰਿਕ ਅਰਥ ਵਿੱਚ ਦੂਰੀ ਨਹੀਂ ਹੈ — ਇਹ ਇੱਕ ਫਿੱਟ ਕੀਤਾ ਯੰਤਰ ਹੈ, ਵੀਹ-ਕੁ ਕਦਮ ਜਦੋਂ ਤੱਕ ਇਸਦੇ ਜਵਾਬ ਹਜ਼ਾਰਾਂ ਨਿਰਣਿਆਂ ਨਾਲ ਮੇਲ ਨਹੀਂ ਖਾਂਦੇ, ਟਿਊਨ ਕੀਤੇ ਗਏ।',
        'ਅਤੇ ਇਹ ਕੰਮ ਕਰ ਗਿਆ: ਇਹ ਅੱਜ ਵੀ ਹਵਾਲਾ ਫਾਰਮੂਲਾ ਹੈ।',
        'ਇਸਦੀ ਦੁਨੀਆ ਰੰਗ ਦੇ ਨਮੂਨੇ ਅਤੇ ਛਪਾਈ ਹੈ — ਆਮ ਰੋਸ਼ਨੀ ਵਿੱਚ, ਸੌ ਕੈਂਡੇਲਾ ਪ੍ਰਤੀ ਵਰਗ ਮੀਟਰ ਦੇ ਨੇੜੇ ਨਮੂਨੇ।',
        "ਲੜੀ ਕਿਤੇ ਵਧੇਰੇ ਚਮਕਦਾਰ ਥਾਂ 'ਤੇ ਗਈ ਹੈ।",
    ],
    [
        "CIEDE2000 ਕਦੇ ਵੀ ਇੱਕ ਕੈਂਡੇਲਾ ਪ੍ਰਤੀ ਵਰਗ ਮੀਟਰ ਤੋਂ ਹੇਠਾਂ ਤਸਦੀਕ ਨਹੀਂ ਕੀਤਾ ਗਿਆ, ਅਤੇ ਸੌ ਤੋਂ ਉੱਪਰ ਵੀ ਨਹੀਂ — ਅਤੇ BT.709 ਨੀਲੇ ਪ੍ਰਾਇਮਰੀ ਲਈ, ਇਹ ਗਲਤੀ ਨੂੰ ਘੱਟ ਅੰਦਾਜ਼ਦਾ ਹੈ।",
        'ਹਾਈ ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਇੱਕ ਹਜ਼ਾਰ ਕੈਂਡੇਲਾ ਅਤੇ ਇਸ ਤੋਂ ਅੱਗੇ ਰਹਿੰਦੀ ਹੈ, HDR ਦੇ ਗੈਮਟਾਂ ਵਿੱਚ, ਇਸ ਲਈ 2019 ਵਿੱਚ ਟੈਲੀਵਿਜ਼ਨ ਨੇ ਆਪਣਾ ਬਣਾਇਆ: ਡੈਲਟਾ E ITP, ITU ਤੋਂ ਸਿਫਾਰਸ਼ BT.2124।',
        'ਇਹ Lab ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਛੱਡ ਦਿੰਦਾ ਹੈ।',
        "ਦੋ ਰੰਗਾਂ ਨੂੰ ICtCp ਵਿੱਚ ਬਦਲਿਆ ਜਾਂਦਾ ਹੈ — PQ ਵਕਰ 'ਤੇ ਬਣੀ HDR ਸਪੇਸ — ਇਸਦੇ ITP ਰੂਪ ਵਿੱਚ ਦੁਬਾਰਾ ਸਕੇਲ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।",
        "ਦੂਰੀ ਉੱਥੇ ਲਈ ਜਾਂਦੀ ਹੈ, 720 ਨਾਲ ਗੁਣਾ ਕੀਤੀ ਜਾਂਦੀ ਹੈ ਤਾਂ ਜੋ ਇੱਕ ਦਾ ਮੁੱਲ ਇੱਕ ਸਿਰਫ਼-ਧਿਆਨਯੋਗ ਫਰਕ 'ਤੇ ਆਵੇ, ਨਾਜ਼ੁਕ ਦੇਖਣ ਹੇਠਾਂ ਜੋ ਮਿਆਰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ।",
        'ਹਰ ਫਾਰਮੂਲਾ ਇੱਕ ਧਾਰਨਾ ਸਾਂਝਾ ਕਰਦਾ ਹੈ — ਕਿ ਦੋ ਰੰਗ ਇੱਕ ਰੋਸ਼ਨੀ ਹੇਠਾਂ, ਇੱਕ ਨਿਰੀਖਕ ਲਈ ਮਾਪੇ ਗਏ ਸਨ।',
        'ਜਦੋਂ ਰੋਸ਼ਨੀ, ਜਾਂ ਅੱਖਾਂ, ਬਦਲਦੀਆਂ ਹਨ ਤਾਂ ਕੀ ਹੁੰਦਾ ਹੈ: ਜਦੋਂ ਦੋ ਰੰਗ ਇੱਕੋ ਜਿਹੇ ਮਾਪਦੇ ਹਨ, ਅਤੇ ਇੱਕੋ ਜਿਹੇ ਨਹੀਂ ਹੁੰਦੇ।',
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
        with open(os.path.join(SUBS, f"delta-e.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "delta-e.en.studio.srt"), "w") as f:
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
