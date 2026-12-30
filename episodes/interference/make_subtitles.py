"""Subtitles for the Interference episode — What is Interference?

Created Dec 20, 2026, with the episode; re-cut to two beats
Dec 26, 2026 (Light and Perception split, Ep37). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/interference.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/interference.en.studio.srt (English, pre-shifted by the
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
        "La diffraction laissait une onde interférer avec elle-même à travers une ouverture.",
        "Donnons maintenant au phénomène son propre nom et sa pleine portée.",
        "L'interférence est ce qui se produit quand des ondes se rencontrent et s'additionnent.",
        "Là où une crête tombe sur une crête, l'onde qui repart est plus haute qu'aucune de celles qui sont arrivées — la lumière est plus brillante.",
        "Là où une crête tombe sur un creux, les deux s'annulent, et la lumière a simplement disparu de cette direction : pas absorbée, pas bloquée — effacée, par addition.",
        "Lequel des deux se produit est décidé par une seule quantité comptable : la différence de marche — la distance supplémentaire qu'une onde a parcourue, comptée en longueurs d'onde.",
        "Un nombre entier de longueurs d'onde de différence, et les ondes arrivent en phase, se renforçant.",
        "Une demi-longueur d'onde de plus ou de moins, et elles arrivent en opposition, s'annulant.",
        "Voici pourquoi cette arithmétique dirige un épisode d'une série sur la couleur : l'unité de compte est la longueur d'onde, et les longueurs d'onde diffèrent par couleur.",
        "Tout dispositif dont les différences de marche se situent près de l'échelle d'une longueur d'onde renforcera certaines couleurs et en effacera d'autres — il fabriquera de la couleur à partir de simple lumière blanche, en n'utilisant rien que la géométrie.",
        "Le reste de cet épisode est l'un de ces dispositifs : un film de savon.",
        "Le prochain épisode en embauche deux autres — un traitement de lentille, et un papillon.",
    ],
    [
        "Commencez par la bulle de savon, dont la paroi est un film d'eau savonneuse de quelques centaines de nanomètres d'épaisseur — l'épaisseur de quelques longueurs d'onde de lumière.",
        "La lumière le frappe et se réfléchit deux fois : une fois sur la surface avant, et encore sur la surface arrière, après avoir traversé le film deux fois.",
        "Ces deux réflexions sont les deux ondes, et leur différence de marche est fixée par l'épaisseur du film.",
        "Il y a un tour, et il décide de tout : une onde qui se réfléchit sur un matériau d'indice de réfraction plus élevé se retourne, crête pour creux, comme si elle avait parcouru une demi-longueur d'onde supplémentaire.",
        "La réflexion avant se retourne ; celle de derrière, rebondissant à l'intérieur du film sur l'air d'indice plus faible, ne se retourne pas.",
        "Alors même là où le film est le plus mince, les deux réflexions sont déjà opposées — et c'est pourquoi une bulle qui se draine, juste avant d'éclater, développe une tache noire à son point le plus mince : chaque couleur s'y annule en une fois.",
        "Un peu plus épais, et l'arithmétique favorise une longueur d'onde : le vert se renforce ici, le magenta là, les couleurs glissant sur la surface à mesure que le film se draine et s'amincit.",
        "Une nappe d'huile sur un trottoir mouillé présente le même spectacle avec un film différent.",
        "Aucun pigment nulle part — de la couleur écrite par une épaisseur.",
    ],
]

ES = [
    [
        "La difracción dejaba que una onda interfiriera consigo misma a través de una abertura.",
        "Ahora dale al fenómeno su propio nombre y su alcance completo.",
        "La interferencia es lo que ocurre cuando las ondas se encuentran y se suman.",
        "Donde cresta cae sobre cresta, la onda que sale es más alta que cualquiera de las que llegaron: la luz es más brillante.",
        "Donde cresta cae sobre valle, las dos se cancelan, y la luz simplemente ha desaparecido de esa dirección: no absorbida, no bloqueada —borrada, por adición.",
        "Cuál de las dos ocurre lo decide una sola cantidad contable: la diferencia de camino —la distancia extra que una onda ha viajado, contada en longitudes de onda.",
        "Un número entero de longitudes de onda de diferencia, y las ondas llegan en fase, reforzándose.",
        "Media longitud de onda más o menos, y llegan opuestas, cancelándose.",
        "He aquí por qué esta aritmética dirige un episodio de una serie sobre el color: la unidad de cuenta es la longitud de onda, y las longitudes de onda difieren por color.",
        "Cualquier dispositivo cuyas diferencias de camino estén cerca de la escala de una longitud de onda reforzará algunos colores y borrará otros: fabricará color a partir de luz blanca simple, usando nada más que geometría.",
        "El resto de este episodio es uno de esos dispositivos: una película de jabón.",
        "El próximo episodio contrata dos más: un recubrimiento de lente y una mariposa.",
    ],
    [
        "Empieza con la burbuja de jabón, cuya pared es una película de agua jabonosa de unos cientos de nanómetros de espesor: el espesor de unas pocas longitudes de onda de luz.",
        "La luz la golpea y se refleja dos veces: una en la superficie frontal, y otra en la superficie trasera, tras cruzar la película dos veces.",
        "Esas dos reflexiones son las dos ondas, y su diferencia de camino la fija el espesor de la película.",
        "Hay un giro, y lo decide todo: una onda que se refleja en un material de mayor índice de refracción se invierte, cresta por valle, como si hubiera viajado media longitud de onda extra.",
        "La reflexión frontal se invierte; la trasera, rebotando dentro de la película contra el aire de menor índice, no.",
        "Así que incluso donde la película es más fina, las dos reflexiones ya están opuestas —y por eso una burbuja que se drena, justo antes de estallar, desarrolla una mancha negra en su punto más fino: cada color se cancela allí a la vez.",
        "Un poco más gruesa, y la aritmética favorece una longitud de onda: el verde se refuerza aquí, el magenta allá, los colores deslizándose por la superficie a medida que la película se drena y se adelgaza.",
        "Una mancha de aceite sobre el pavimento mojado presenta el mismo espectáculo con una película distinta.",
        "Ningún pigmento en ninguna parte: color escrito por un espesor.",
    ],
]

IT = [
    [
        "La diffrazione lasciava che un'onda interferisse con se stessa attraverso un'apertura.",
        "Ora dai al fenomeno il suo nome e la sua piena portata.",
        "L'interferenza è ciò che accade quando le onde si incontrano e si sommano.",
        "Dove una cresta cade su una cresta, l'onda che riparte è più alta di entrambe quelle arrivate — la luce è più luminosa.",
        "Dove una cresta cade su un ventre, le due si cancellano, e la luce è semplicemente sparita da quella direzione: non assorbita, non bloccata — cancellata, per addizione.",
        "Quale delle due accada è deciso da una sola quantità contabile: la differenza di cammino — la distanza extra che un'onda ha percorso, contata in lunghezze d'onda.",
        "Un numero intero di lunghezze d'onda di differenza, e le onde arrivano in fase, rinforzandosi.",
        "Mezza lunghezza d'onda in più o in meno, e arrivano in opposizione, cancellandosi.",
        "Ecco perché questa aritmetica governa un episodio di una serie sul colore: l'unità di conto è la lunghezza d'onda, e le lunghezze d'onda differiscono per colore.",
        "Qualsiasi dispositivo le cui differenze di cammino stiano vicino alla scala di una lunghezza d'onda rinforzerà alcuni colori e ne cancellerà altri — fabbricherà colore da semplice luce bianca, usando nient'altro che geometria.",
        "Il resto di questo episodio è uno di questi dispositivi: una pellicola di sapone.",
        "Il prossimo episodio ne assume altri due — un rivestimento per lenti, e una farfalla.",
    ],
    [
        "Comincia dalla bolla di sapone, la cui parete è una pellicola di acqua saponata spessa qualche centinaio di nanometri — lo spessore di poche lunghezze d'onda di luce.",
        "La luce la colpisce e si riflette due volte: una sulla superficie anteriore, e di nuovo sulla superficie posteriore, dopo aver attraversato la pellicola due volte.",
        "Quelle due riflessioni sono le due onde, e la loro differenza di cammino è fissata dallo spessore della pellicola.",
        "C'è un trucco, e decide tutto: un'onda che si riflette su un materiale di indice di rifrazione più alto si capovolge, cresta per ventre, come se avesse percorso mezza lunghezza d'onda in più.",
        "La riflessione anteriore si capovolge; quella posteriore, rimbalzando dentro la pellicola sull'aria di indice più basso, no.",
        "Così anche dove la pellicola è più sottile, le due riflessioni sono già in opposizione — ed è perché una bolla che si sta drenando, appena prima di scoppiare, sviluppa una macchia nera nel suo punto più sottile: ogni colore lì si cancella in una volta sola.",
        "Leggermente più spessa, e l'aritmetica favorisce una lunghezza d'onda: il verde si rinforza qui, il magenta là, i colori che scivolano sulla superficie mentre la pellicola si drena e si assottiglia.",
        "Una chiazza d'olio sul marciapiede bagnato presenta lo stesso spettacolo con una pellicola diversa.",
        "Nessun pigmento da nessuna parte — colore scritto da uno spessore.",
    ],
]

PT_BR = [
    [
        "A difração deixava uma onda interferir consigo mesma através de uma abertura.",
        "Agora dê ao fenômeno seu próprio nome e seu alcance completo.",
        "A interferência é o que acontece quando ondas se encontram e se somam.",
        "Onde crista cai sobre crista, a onda que sai é mais alta do que qualquer uma das que chegaram — a luz é mais brilhante.",
        "Onde crista cai sobre vale, as duas se cancelam, e a luz simplesmente desaparece daquela direção: não absorvida, não bloqueada — apagada, por adição.",
        "Qual das duas acontece é decidido por uma única quantidade contábil: a diferença de caminho — a distância extra que uma onda viajou, contada em comprimentos de onda.",
        "Um número inteiro de comprimentos de onda de diferença, e as ondas chegam em fase, reforçando-se.",
        "Meio comprimento de onda a mais ou a menos, e elas chegam em oposição, cancelando-se.",
        "Eis por que esta aritmética comanda um episódio de uma série sobre cor: a unidade de contagem é o comprimento de onda, e os comprimentos de onda diferem por cor.",
        "Qualquer dispositivo cujas diferenças de caminho fiquem perto da escala de um comprimento de onda reforçará algumas cores e apagará outras — fabricará cor a partir de luz branca simples, usando nada além de geometria.",
        "O restante deste episódio é um desses dispositivos: um filme de sabão.",
        "O próximo episódio contrata mais dois — um revestimento de lente, e uma borboleta.",
    ],
    [
        "Comece com a bolha de sabão, cuja parede é uma película de água com sabão de algumas centenas de nanômetros de espessura — a espessura de alguns comprimentos de onda de luz.",
        "A luz a atinge e se reflete duas vezes: uma na superfície da frente, e de novo na superfície de trás, depois de atravessar a película duas vezes.",
        "Essas duas reflexões são as duas ondas, e sua diferença de caminho é fixada pela espessura da película.",
        "Há um truque, e ele decide tudo: uma onda que se reflete em um material de índice de refração maior se inverte, crista por vale, como se tivesse viajado meio comprimento de onda extra.",
        "A reflexão da frente se inverte; a de trás, ricocheteando dentro da película contra o ar de índice menor, não.",
        "Então, mesmo onde a película é mais fina, as duas reflexões já estão em oposição — e é por isso que uma bolha que está drenando, logo antes de estourar, desenvolve uma mancha negra em seu ponto mais fino: cada cor se cancela ali de uma só vez.",
        "Um pouco mais grossa, e a aritmética favorece um comprimento de onda: o verde se reforça aqui, o magenta ali, as cores deslizando pela superfície à medida que a película drena e afina.",
        "Uma mancha de óleo no pavimento molhado exibe o mesmo espetáculo com uma película diferente.",
        "Nenhum pigmento em lugar algum — cor escrita por uma espessura.",
    ],
]

PT_PT = [
    [
        "A difração deixava uma onda interferir consigo mesma através de uma abertura.",
        "Agora dê ao fenómeno o seu próprio nome e o seu alcance completo.",
        "A interferência é o que acontece quando ondas se encontram e se somam.",
        "Onde crista cai sobre crista, a onda que sai é mais alta do que qualquer uma das que chegaram — a luz é mais brilhante.",
        "Onde crista cai sobre vale, as duas cancelam-se, e a luz simplesmente desaparece daquela direção: não absorvida, não bloqueada — apagada, por adição.",
        "Qual das duas acontece é decidido por uma única quantidade contabilística: a diferença de caminho — a distância extra que uma onda viajou, contada em comprimentos de onda.",
        "Um número inteiro de comprimentos de onda de diferença, e as ondas chegam em fase, reforçando-se.",
        "Meio comprimento de onda a mais ou a menos, e elas chegam em oposição, cancelando-se.",
        "Eis porque esta aritmética comanda um episódio de uma série sobre cor: a unidade de contagem é o comprimento de onda, e os comprimentos de onda diferem por cor.",
        "Qualquer dispositivo cujas diferenças de caminho fiquem perto da escala de um comprimento de onda reforçará algumas cores e apagará outras — fabricará cor a partir de luz branca simples, usando nada além de geometria.",
        "O resto deste episódio é um desses dispositivos: uma película de sabão.",
        "O episódio seguinte recorre a mais dois — um revestimento de lente, e uma borboleta.",
    ],
    [
        "Comece com a bolha de sabão, cuja parede é uma película de água com sabão de algumas centenas de nanómetros de espessura — a espessura de alguns comprimentos de onda de luz.",
        "A luz atinge-a e reflete-se duas vezes: uma na superfície da frente, e de novo na superfície de trás, depois de atravessar a película duas vezes.",
        "Essas duas reflexões são as duas ondas, e a sua diferença de caminho é fixada pela espessura da película.",
        "Há um truque, e ele decide tudo: uma onda que se reflete num material de índice de refração maior inverte-se, crista por vale, como se tivesse viajado meio comprimento de onda extra.",
        "A reflexão da frente inverte-se; a de trás, ressaltando dentro da película contra o ar de índice menor, não.",
        "Então, mesmo onde a película é mais fina, as duas reflexões já estão em oposição — e é por isso que uma bolha que está a drenar, logo antes de rebentar, desenvolve uma mancha negra no seu ponto mais fino: cada cor cancela-se ali de uma só vez.",
        "Um pouco mais grossa, e a aritmética favorece um comprimento de onda: o verde reforça-se aqui, o magenta ali, as cores a deslizar pela superfície à medida que a película drena e afina.",
        "Uma mancha de óleo no pavimento molhado exibe o mesmo espetáculo com uma película diferente.",
        "Nenhum pigmento em lugar algum — cor escrita por uma espessura.",
    ],
]

ZH = [
    [
        "衍射让一列波穿过一个开口与自身干涉。",
        "现在给这个现象它自己的名字和它的全部疆域。",
        "干涉是波相遇并相加时发生的事。",
        "当波峰落在波峰上时，离开的波比到达的任何一列都更高——光更亮了。",
        "当波峰落在波谷上时，两者相互抵消，光便从那个方向上干脆消失：不是被吸收，不是被阻挡——而是被相加抹去了。",
        "两者中哪一种发生，由一个记账量决定：光程差——一列波多走的那段距离，以波长计数。",
        "相差整数个波长，波便步调一致地到达，相互增强。",
        "多或少半个波长，它们便对立地到达，相互抵消。",
        "这就是为什么这种算术会主导一集色彩系列：计数单位是波长，而波长因颜色而异。",
        "任何光程差落在波长尺度附近的装置，都会增强某些颜色并抹去另一些——它将仅用几何，从平凡的白光中制造出颜色。",
        "本集剩下的内容就是这样一种装置：一层肥皂膜。",
        "下一集将再请来两种——镜头镀膜和一只蝴蝶。",
    ],
    [
        "从肥皂泡开始，它的壁是一层几百纳米厚的肥皂水膜——几倍光波长的厚度。",
        "光击中它并反射两次：一次在前表面，另一次在后表面，在穿过薄膜两次之后。",
        "这两次反射就是那两列波，它们的光程差由薄膜的厚度决定。",
        "有一个关键转折，它决定一切：一列波从折射率更高的材料上反射时，会翻转，波峰变波谷，仿佛它多走了半个波长。",
        "前表面的反射翻转；后表面的反射在薄膜内部从低折射率的空气上弹回，不翻转。",
        "所以即使在薄膜最薄的地方，两次反射也已经对立——这就是为什么一个正在排液的肥皂泡在破裂之前，会在它最薄的点上长出一个黑斑：每种颜色都在那里同时抵消。",
        "稍厚一点，算术便偏爱某个波长：绿色在这里增强，品红在那里，颜色随着薄膜排液变薄在表面上滑动。",
        "湿路面上的油膜用不同的薄膜上演同样的展示。",
        "任何地方都没有颜料——由厚度写成的颜色。",
    ],
]

PA = [
    [
        "ਵਿਵਰਤਨ ਨੇ ਇੱਕ ਤਰੰਗ ਨੂੰ ਇੱਕ ਖੁੱਲ੍ਹਣ ਵਿੱਚੋਂ ਆਪਣੇ ਆਪ ਨਾਲ ਦਖਲ ਦੇਣ ਦਿੱਤਾ।",
        "ਹੁਣ ਇਸ ਵਰਤਾਰੇ ਨੂੰ ਇਸ ਦਾ ਆਪਣਾ ਨਾਂ ਅਤੇ ਇਸ ਦੀ ਪੂਰੀ ਪਹੁੰਚ ਦਿਓ।",
        "ਦਖਲਅੰਦਾਜ਼ੀ ਉਹ ਹੈ ਜੋ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਤਰੰਗਾਂ ਮਿਲਦੀਆਂ ਹਨ ਅਤੇ ਜੁੜਦੀਆਂ ਹਨ।",
        "ਜਿੱਥੇ ਸਿਖਰ ਸਿਖਰ 'ਤੇ ਡਿੱਗਦਾ ਹੈ, ਉੱਥੇ ਜਾਣ ਵਾਲੀ ਤਰੰਗ ਪਹੁੰਚੀਆਂ ਦੋਵਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਨਾਲੋਂ ਵੀ ਉੱਚੀ ਹੁੰਦੀ ਹੈ — ਰੋਸ਼ਨੀ ਵੱਧ ਚਮਕਦਾਰ ਹੁੰਦੀ ਹੈ।",
        "ਜਿੱਥੇ ਸਿਖਰ ਖੱਡ 'ਤੇ ਡਿੱਗਦਾ ਹੈ, ਦੋਵੇਂ ਰੱਦ ਹੋ ਜਾਂਦੀਆਂ ਹਨ, ਅਤੇ ਰੋਸ਼ਨੀ ਉਸ ਦਿਸ਼ਾ ਤੋਂ ਸਿਰਫ਼ ਗਾਇਬ ਹੋ ਜਾਂਦੀ ਹੈ: ਸੋਖੀ ਨਹੀਂ, ਰੋਕੀ ਨਹੀਂ — ਜੋੜ ਦੁਆਰਾ ਮਿਟਾਈ ਗਈ।",
        "ਦੋਵਾਂ ਵਿੱਚੋਂ ਕਿਹੜੀ ਹੁੰਦੀ ਹੈ ਇਹ ਇੱਕ ਹਿਸਾਬ-ਕਿਤਾਬ ਮਾਤਰਾ ਦੁਆਰਾ ਤੈਅ ਹੁੰਦਾ ਹੈ: ਰਸਤਾ ਅੰਤਰ — ਉਹ ਵਾਧੂ ਦੂਰੀ ਜੋ ਇੱਕ ਤਰੰਗ ਨੇ ਤੈਅ ਕੀਤੀ ਹੈ, ਤਰੰਗ-ਲੰਬਾਈਆਂ ਵਿੱਚ ਗਿਣੀ ਹੋਈ।",
        "ਤਰੰਗ-ਲੰਬਾਈਆਂ ਦੀ ਇੱਕ ਪੂਰੀ ਗਿਣਤੀ ਦਾ ਅੰਤਰ, ਅਤੇ ਤਰੰਗਾਂ ਤਾਲ ਵਿੱਚ ਪਹੁੰਚਦੀਆਂ ਹਨ, ਮਜ਼ਬੂਤ ਕਰਦੀਆਂ ਹੋਈਆਂ।",
        "ਅੱਧੀ ਤਰੰਗ-ਲੰਬਾਈ ਵੱਧ ਜਾਂ ਘੱਟ, ਅਤੇ ਇਹ ਵਿਰੋਧ ਵਿੱਚ ਪਹੁੰਚਦੀਆਂ ਹਨ, ਰੱਦ ਕਰਦੀਆਂ ਹੋਈਆਂ।",
        "ਇਹੀ ਕਾਰਨ ਹੈ ਕਿ ਇਹ ਗਣਿਤ ਰੰਗ ਲੜੀ ਦੇ ਇੱਕ ਐਪੀਸੋਡ ਨੂੰ ਚਲਾਉਂਦਾ ਹੈ: ਗਿਣਤੀ ਦੀ ਇਕਾਈ ਤਰੰਗ-ਲੰਬਾਈ ਹੈ, ਅਤੇ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਰੰਗ ਅਨੁਸਾਰ ਵੱਖਰੀਆਂ ਹੁੰਦੀਆਂ ਹਨ।",
        "ਕੋਈ ਵੀ ਯੰਤਰ ਜਿਸ ਦੇ ਰਸਤਾ ਅੰਤਰ ਤਰੰਗ-ਲੰਬਾਈ ਦੇ ਪੈਮਾਨੇ ਦੇ ਨੇੜੇ ਬੈਠਦੇ ਹਨ ਉਹ ਕੁਝ ਰੰਗਾਂ ਨੂੰ ਮਜ਼ਬੂਤ ਕਰੇਗਾ ਅਤੇ ਹੋਰਾਂ ਨੂੰ ਮਿਟਾ ਦੇਵੇਗਾ — ਇਹ ਸਿਰਫ਼ ਜਿਓਮੈਟਰੀ ਦੀ ਵਰਤੋਂ ਕਰਕੇ, ਸਾਦੀ ਚਿੱਟੀ ਰੋਸ਼ਨੀ ਵਿੱਚੋਂ ਰੰਗ ਬਣਾਵੇਗਾ।",
        "ਇਸ ਐਪੀਸੋਡ ਦਾ ਬਾਕੀ ਹਿੱਸਾ ਅਜਿਹਾ ਹੀ ਇੱਕ ਯੰਤਰ ਹੈ: ਇੱਕ ਸਾਬਣ ਦੀ ਫ਼ਿਲਮ।",
        "ਅਗਲਾ ਐਪੀਸੋਡ ਦੋ ਹੋਰਾਂ ਨੂੰ ਕੰਮ 'ਤੇ ਲਾਉਂਦਾ ਹੈ — ਇੱਕ ਲੈਂਸ ਕੋਟਿੰਗ, ਅਤੇ ਇੱਕ ਤਿਤਲੀ।",
    ],
    [
        "ਸਾਬਣ ਦੇ ਬੁਲਬੁਲੇ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ, ਜਿਸ ਦੀ ਕੰਧ ਕੁਝ ਸੌ ਨੈਨੋਮੀਟਰ ਮੋਟੀ ਸਾਬਣ ਵਾਲੇ ਪਾਣੀ ਦੀ ਫਿਲਮ ਹੈ — ਰੋਸ਼ਨੀ ਦੀਆਂ ਕੁਝ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਦੀ ਮੋਟਾਈ।",
        "ਰੋਸ਼ਨੀ ਇਸ ਨੂੰ ਮਾਰਦੀ ਹੈ ਅਤੇ ਦੋ ਵਾਰ ਪਰਾਵਰਤਿਤ ਹੁੰਦੀ ਹੈ: ਇੱਕ ਵਾਰ ਅਗਲੀ ਸਤਹ ਤੋਂ, ਅਤੇ ਫਿਰ ਪਿਛਲੀ ਸਤਹ ਤੋਂ, ਫਿਲਮ ਨੂੰ ਦੋ ਵਾਰ ਪਾਰ ਕਰਨ ਤੋਂ ਬਾਅਦ।",
        "ਉਹ ਦੋ ਪਰਾਵਰਤਨ ਹੀ ਦੋ ਤਰੰਗਾਂ ਹਨ, ਅਤੇ ਇਨ੍ਹਾਂ ਦਾ ਰਸਤਾ ਅੰਤਰ ਫਿਲਮ ਦੀ ਮੋਟਾਈ ਦੁਆਰਾ ਤੈਅ ਹੁੰਦਾ ਹੈ।",
        "ਇੱਕ ਮੋੜ ਹੈ, ਅਤੇ ਇਹ ਸਭ ਕੁਝ ਤੈਅ ਕਰਦਾ ਹੈ: ਉੱਚੇ ਅਪਵਰਤਨ ਸੂਚਕਾਂਕ ਵਾਲੀ ਸਮੱਗਰੀ ਤੋਂ ਪਰਾਵਰਤਿਤ ਹੋਣ ਵਾਲੀ ਤਰੰਗ ਉਲਟ ਜਾਂਦੀ ਹੈ, ਸਿਖਰ ਖੱਡ ਲਈ, ਜਿਵੇਂ ਇਸ ਨੇ ਇੱਕ ਵਾਧੂ ਅੱਧੀ ਤਰੰਗ-ਲੰਬਾਈ ਦਾ ਸਫ਼ਰ ਕੀਤਾ ਹੋਵੇ।",
        "ਅਗਲਾ ਪਰਾਵਰਤਨ ਉਲਟਦਾ ਹੈ; ਪਿਛਲਾ, ਫਿਲਮ ਦੇ ਅੰਦਰ ਘੱਟ-ਸੂਚਕਾਂਕ ਹਵਾ ਤੋਂ ਉਛਲਦਾ ਹੋਇਆ, ਨਹੀਂ ਉਲਟਦਾ।",
        "ਇਸ ਲਈ ਜਿੱਥੇ ਫਿਲਮ ਸਭ ਤੋਂ ਪਤਲੀ ਹੈ ਉੱਥੇ ਵੀ, ਦੋਵੇਂ ਪਰਾਵਰਤਨ ਪਹਿਲਾਂ ਹੀ ਵਿਰੋਧ ਵਿੱਚ ਹਨ — ਇਸੇ ਲਈ ਨਿਕਲਦਾ ਹੋਇਆ ਬੁਲਬੁਲਾ, ਫਟਣ ਤੋਂ ਠੀਕ ਪਹਿਲਾਂ, ਆਪਣੇ ਸਭ ਤੋਂ ਪਤਲੇ ਬਿੰਦੂ 'ਤੇ ਇੱਕ ਕਾਲਾ ਧੱਬਾ ਉਗਾਉਂਦਾ ਹੈ: ਹਰ ਰੰਗ ਉੱਥੇ ਇੱਕੋ ਵਾਰ ਰੱਦ ਹੋ ਜਾਂਦਾ ਹੈ।",
        "ਥੋੜ੍ਹੀ ਮੋਟੀ, ਅਤੇ ਗਣਿਤ ਇੱਕ ਤਰੰਗ-ਲੰਬਾਈ ਦਾ ਪੱਖ ਲੈਂਦਾ ਹੈ: ਹਰਾ ਇੱਥੇ ਮਜ਼ਬੂਤ ਹੁੰਦਾ ਹੈ, ਮੈਜੈਂਟਾ ਉੱਥੇ, ਰੰਗ ਸਤਹ 'ਤੇ ਸਰਕਦੇ ਹੋਏ ਜਿਵੇਂ ਫਿਲਮ ਨਿਕਲਦੀ ਅਤੇ ਪਤਲੀ ਹੁੰਦੀ ਹੈ।",
        "ਗਿੱਲੀ ਸੜਕ 'ਤੇ ਤੇਲ ਦੀ ਪਰਤ ਉਹੀ ਪ੍ਰਦਰਸ਼ਨ ਇੱਕ ਵੱਖਰੀ ਫਿਲਮ ਨਾਲ ਚਲਾਉਂਦੀ ਹੈ।",
        "ਕਿਤੇ ਕੋਈ ਰੰਗਦਾਰ ਨਹੀਂ — ਮੋਟਾਈ ਦੁਆਰਾ ਲਿਖਿਆ ਰੰਗ।",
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
        with open(os.path.join(SUBS, f"interference.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "interference.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'When Waves Add, and When They Erase',
              2: 'Thin Films: Color from a Layer of Almost Nothing'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Interference? ({NAMES[lang]})",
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
