"""Subtitles for the What is a Real Image? episode — What is a Real Image?

Created Dec 21, 2026, with the episode (Ep45 of the 108-episode order). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/real-image.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/real-image.en.studio.srt (English, pre-shifted by the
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
        'Maintenant, placez quelque chose devant le verre.',
        "Des rayons partent de chaque point de l'objet dans toutes les directions ; la lentille en recueille un cône depuis chaque point et fait reconverger chaque cône vers un point propre de l'autre côté — le haut de l'objet vers le bas de l'image, la gauche vers la droite.",
        "L'image arrive à l'envers, et elle est réelle : la lumière y arrive vraiment.",
        "Placez un écran à cette distance et l'image s'y pose, visible pour quiconque se tient à côté.",
        "Ce n'est pas une métaphore — c'est toute la photographie.",
        "Un appareil photo est une boîte sombre qui tient son capteur là où une lentille convergente projette une image réelle ; un projecteur utilise la même géométrie avec l'objet proche et l'écran lointain.",
        "Déplacez l'objet et l'image se déplace avec lui : approchez le sujet et l'image nette se forme plus loin derrière la lentille, et c'est pourquoi faire la mise au point d'un appareil photo signifie faire glisser la lentille dans sa monture — poursuivre l'endroit où la lumière s'accorde à atterrir.",
        "L'image grandit aussi en voyageant : l'image du projecteur, projetée à des mètres derrière sa lentille, est énorme, tandis que celle de l'appareil photo, captée à des millimètres derrière, est une miniature du monde — même lentille, même loi, distances différentes.",
    ],
    [
        "Approchez l'objet plus près que le point focal et la géométrie change de réponse.",
        "Les rayons sortent du verre en s'écartant encore — la lentille les a courbés vers l'intérieur, mais pas assez pour qu'ils se rencontrent.",
        "Prolongez pourtant ces rayons qui s'écartent vers l'arrière dans l'œil de l'esprit, et ils semblent venir d'un point du même côté du verre que l'objet : une image virtuelle, droite, plus grande que l'objet, et visible seulement pour un œil qui regarde à travers la lentille.",
        "Aucun écran ne peut la capter, parce que la lumière n'y va jamais.",
        "C'est la loupe — une lentille convexe utilisée en deçà de sa propre distance focale — et la pierre de lecture médiévale, une plaque de verre posée sur une page, faisait le même tour quelque trois siècles avant les lunettes.",
        "Un seul morceau de verre fait donc deux sortes d'images : réelle, là où la lumière atterrit vraiment, et virtuelle, là d'où elle semble seulement venir.",
        'Le prochain épisode retourne la lentille comme un gant — mince au milieu, épaisse au bord — et rencontre la lentille qui ne peut jamais faire que la seconde sorte.',
    ],
]


ES = [
    [
        'Ahora coloca algo delante del vidrio.',
        'Los rayos salen de cada punto del objeto en todas direcciones; la lente recoge un cono de ellos desde cada punto y hace reconverger cada cono en un punto propio al otro lado: la parte superior del objeto a la parte inferior de la imagen, la izquierda a la derecha.',
        'La imagen llega boca abajo, y es real: la luz realmente llega allí.',
        'Coloca una pantalla a esa distancia y la imagen se posa en ella, visible para cualquiera que esté al lado.',
        'Eso no es una metáfora: es toda la fotografía.',
        'Una cámara es una caja oscura que sostiene su sensor donde una lente convergente proyecta una imagen real; un proyector usa la misma geometría con el objeto cerca y la pantalla lejos.',
        'Mueve el objeto y la imagen se mueve con él: acerca el sujeto y la imagen nítida se forma más lejos detrás de la lente, y por eso enfocar una cámara significa deslizar la lente en su montura: perseguir el lugar donde la luz acuerda aterrizar.',
        'La imagen también crece a medida que viaja: la imagen del proyector, lanzada a metros detrás de su lente, es enorme, mientras que la de la cámara, captada a milímetros detrás, es una miniatura del mundo: misma lente, misma ley, distancias diferentes.',
    ],
    [
        'Acerca el objeto más que el punto focal y la geometría cambia su respuesta.',
        'Los rayos salen del vidrio todavía extendiéndose: la lente los curvó hacia dentro, pero no lo suficiente para encontrarse.',
        'Extiende, sin embargo, esos rayos que se extienden hacia atrás en el ojo de la mente, y parecen llegar desde un punto en el propio lado del objeto respecto del vidrio: una imagen virtual, derecha, más grande que el objeto, y visible solo para un ojo que mira a través de la lente.',
        'Ninguna pantalla puede captarla, porque la luz nunca va allí.',
        'Esa es la lupa: una lente convexa usada dentro de su propia distancia focal, y la piedra de lectura medieval, una losa de vidrio colocada sobre una página, hacía el mismo truco unos tres siglos antes de las gafas.',
        'Así que un solo trozo de vidrio hace dos tipos de imagen: real, donde la luz realmente aterriza, y virtual, de donde solo parece venir.',
        'El próximo episodio vuelve la lenteja del revés — fina en el centro, gruesa en el borde — y conoce la lente que solo puede hacer el segundo tipo.',
    ],
]


IT = [
    [
        'Ora metti qualcosa davanti al vetro.',
        "I raggi lasciano ogni punto dell'oggetto in tutte le direzioni; la lente ne raccoglie un cono da ciascun punto e fa riconvergere ogni cono in un punto suo proprio dall'altra parte — la cima dell'oggetto al fondo dell'immagine, la sinistra a destra.",
        "L'immagine arriva capovolta, ed è reale: la luce ci arriva davvero.",
        "Metti uno schermo a quella distanza e l'immagine vi si posa sopra, visibile a chiunque si trovi lì accanto.",
        'Non è una metafora — è tutta la fotografia.',
        "Una fotocamera è una scatola buia che tiene il suo sensore dove una lente convergente proietta un'immagine reale; un proiettore usa la stessa geometria con l'oggetto vicino e lo schermo lontano.",
        "Muovi l'oggetto e l'immagine si muove con esso: avvicina il soggetto e l'immagine nitida si forma più lontano dietro la lente, ed è per questo che mettere a fuoco una fotocamera significa far scorrere la lente nella sua montatura — inseguire il luogo dove la luce si accorda per atterrare.",
        "L'immagine cresce anche mentre viaggia: l'immagine del proiettore, lanciata a metri dietro la sua lente, è enorme, mentre quella della fotocamera, catturata a millimetri dietro, è una miniatura del mondo — stessa lente, stessa legge, distanze diverse.",
    ],
    [
        "Avvicina l'oggetto più del punto focale e la geometria cambia la sua risposta.",
        "I raggi lasciano il vetro ancora allargandosi — la lente li ha piegati verso l'interno, ma non abbastanza da incontrarsi.",
        "Estendi però quei raggi che si allargano all'indietro nell'occhio della mente, e sembrano arrivare da un punto sullo stesso lato del vetro dell'oggetto: un'immagine virtuale, diritta, più grande dell'oggetto, e visibile solo a un occhio che guarda attraverso la lente.",
        'Nessuno schermo può catturarla, perché la luce non ci va mai.',
        "Questa è la lente d'ingrandimento — una lente convessa usata entro la sua stessa lunghezza focale — e la pietra da lettura medievale, una lastra di vetro posata su una pagina, faceva lo stesso trucco circa tre secoli prima degli occhiali.",
        'Così un unico pezzo di vetro crea due tipi di immagine: reale, dove la luce atterra davvero, e virtuale, da dove sembra soltanto provenire.',
        'Il prossimo episodio rivolta la lenticchia — sottile al centro, spessa sul bordo — e incontra la lente che può creare soltanto il secondo tipo.',
    ],
]


PT_BR = [
    [
        'Agora coloque algo na frente do vidro.',
        'Raios saem de cada ponto do objeto em todas as direções; a lente reúne um cone deles de cada ponto e faz cada cone reconvergir para um ponto próprio do outro lado — o topo do objeto para a base da imagem, a esquerda para a direita.',
        'A imagem chega de cabeça para baixo, e ela é real: a luz realmente chega lá.',
        'Coloque uma tela a essa distância e a imagem se assenta nela, visível para qualquer pessoa que esteja por perto.',
        'Isso não é uma metáfora — é toda a fotografia.',
        'Uma câmera é uma caixa escura que mantém seu sensor onde uma lente convergente projeta uma imagem real; um projetor usa a mesma geometria com o objeto perto e a tela longe.',
        'Mova o objeto e a imagem se move com ele: aproxime o assunto e a imagem nítida se forma mais longe atrás da lente, e é por isso que focalizar uma câmera significa deslizar a lente em sua montagem — perseguir o lugar onde a luz concorda em pousar.',
        'A imagem também cresce à medida que viaja: a imagem do projetor, lançada a metros atrás de sua lente, é enorme, enquanto a da câmera, capturada a milímetros atrás, é uma miniatura do mundo — mesma lente, mesma lei, distâncias diferentes.',
    ],
    [
        'Traga o objeto para mais perto do que o ponto focal e a geometria muda sua resposta.',
        'Os raios saem do vidro ainda se espalhando — a lente os curvou para dentro, mas não o suficiente para se encontrarem.',
        'Estenda, porém, esses raios que se espalham para trás no olho da mente, e eles parecem chegar de um ponto do próprio lado do objeto em relação ao vidro: uma imagem virtual, direita, maior que o objeto, e visível apenas para um olho que olha através da lente.',
        'Nenhuma tela pode capturá-la, porque a luz nunca vai até lá.',
        'Essa é a lupa — uma lente convexa usada dentro de sua própria distância focal — e a pedra de leitura medieval, uma placa de vidro colocada sobre uma página, fazia o mesmo truque uns três séculos antes dos óculos.',
        'Assim, um único pedaço de vidro faz dois tipos de imagem: real, onde a luz realmente pousa, e virtual, de onde ela apenas parece vir.',
        'O próximo episódio vira a lentilha do avesso — fina no meio, grossa na borda — e conhece a lente que só pode fazer o segundo tipo.',
    ],
]


PT_PT = [
    [
        'Agora coloca algo à frente do vidro.',
        'Os raios saem de cada ponto do objeto em todas as direções; a lente reúne um cone deles de cada ponto e faz cada cone reconvergir para um ponto próprio do outro lado — o topo do objeto para a base da imagem, a esquerda para a direita.',
        'A imagem chega de cabeça para baixo, e é real: a luz chega lá de facto.',
        'Coloca um ecrã a essa distância e a imagem assenta nele, visível para qualquer pessoa que esteja por perto.',
        'Isso não é uma metáfora — é toda a fotografia.',
        'Uma câmara é uma caixa escura que mantém o seu sensor onde uma lente convergente projeta uma imagem real; um projetor usa a mesma geometria com o objeto perto e o ecrã longe.',
        'Move o objeto e a imagem move-se com ele: aproxima o sujeito e a imagem nítida forma-se mais longe atrás da lente, e é por isso que focar uma câmara significa fazer deslizar a lente na sua montagem — perseguir o lugar onde a luz concorda em pousar.',
        'A imagem também cresce à medida que viaja: a imagem do projetor, lançada a metros atrás da sua lente, é enorme, enquanto a da câmara, captada a milímetros atrás, é uma miniatura do mundo — mesma lente, mesma lei, distâncias diferentes.',
    ],
    [
        'Coloca o objeto mais perto do que o ponto focal e a geometria muda a sua resposta.',
        'Os raios saem do vidro ainda a espalhar-se — a lente curvou-os para dentro, mas não o suficiente para se encontrarem.',
        'Estende, porém, esses raios que se espalham para trás no olho da mente, e parecem chegar de um ponto do próprio lado do objeto em relação ao vidro: uma imagem virtual, direita, maior do que o objeto, e visível apenas para um olho que olha através da lente.',
        'Nenhum ecrã a pode captar, porque a luz nunca vai até lá.',
        'Essa é a lupa — uma lente convexa usada dentro da sua própria distância focal — e a pedra de leitura medieval, uma placa de vidro colocada sobre uma página, fazia o mesmo truque uns três séculos antes dos óculos.',
        'Assim, um único pedaço de vidro faz dois tipos de imagem: real, onde a luz pousa de facto, e virtual, de onde ela apenas parece vir.',
        'O próximo episódio vira a lentilha do avesso — fina no meio, grossa na orla — e conhece a lente que só pode fazer o segundo tipo.',
    ],
]


ZH = [
    [
        '现在在玻璃前面立一样东西。',
        '光线从物体的每一个点向各个方向离开；透镜从每一个点汇聚起一个光锥，并使每个光锥在另一侧重新汇聚到它自己的一个点上——物体的顶部到图像的底部，左边到右边。',
        '图像到达时是上下颠倒的，而且它是真实的：光确实到达了那里。',
        '在那个距离放一块屏幕，图像就落在上面，任何站在旁边的人都能看见。',
        '那不是比喻——那就是摄影的全部。',
        '照相机是一个暗箱，它把传感器放在会聚透镜投射实像的地方；投影仪运用同样的几何原理，只是物体近、屏幕远。',
        '移动物体，图像随之移动：把拍摄对象移近，清晰的图像就会在透镜后面更远处形成，这就是为什么对照相机对焦意味着让透镜在支架中滑动——追逐光约定落下的地方。',
        '图像在行进中也会变大：投影仪的图像被投射到其透镜后面数米处，巨大无比，而照相机的图像在后面数毫米处被捕捉，是世界的一个微缩模型——同一块透镜，同一条定律，不同的距离。',
    ],
    [
        '把物体带到比焦点更近的地方，几何原理会改变它的答案。',
        '光线离开玻璃时仍在发散——透镜使它们向内弯折了，但还不足以相遇。',
        '然而，在脑海中把这些发散的光线向后延长，它们似乎是从玻璃的物体同一侧的一个点传来：一个虚像，正立的，比物体大，而且只有用眼睛透过透镜看才能看见。',
        '没有屏幕能捕捉到它，因为光从未到过那里。',
        '那就是放大镜——一块在其自身焦距以内使用的凸透镜——而中世纪的阅读石，一块放在书页上的玻璃板，在眼镜出现大约三个世纪之前就用了同样的把戏。',
        '所以一块玻璃能产生两种图像：实像，光真正落下的地方；虚像，光只是似乎从那里发出的地方。',
        '下一集将把小扁豆翻过来——中间薄，边缘厚——并认识那种只能产生第二种图像的透镜。',
    ],
]


PA = [
    [
        'ਹੁਣ ਕੱਚ ਦੇ ਸਾਹਮਣੇ ਕੁਝ ਖੜ੍ਹਾ ਕਰੋ।',
        "ਕਿਰਨਾਂ ਵਸਤੂ ਦੇ ਹਰ ਬਿੰਦੂ ਨੂੰ ਸਾਰੀਆਂ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਛੱਡਦੀਆਂ ਹਨ; ਲੈਂਜ਼ ਹਰ ਬਿੰਦੂ ਤੋਂ ਉਨ੍ਹਾਂ ਦਾ ਇੱਕ ਸ਼ੰਕੂ ਇਕੱਠਾ ਕਰਦਾ ਹੈ ਅਤੇ ਹਰ ਸ਼ੰਕੂ ਨੂੰ ਦੂਜੇ ਪਾਸੇ ਆਪਣੇ ਬਿੰਦੂ 'ਤੇ ਫਿਰ ਇਕੱਠਾ ਕਰਦਾ ਹੈ — ਵਸਤੂ ਦਾ ਸਿਖਰ ਤਸਵੀਰ ਦੇ ਹੇਠਾਂ ਤੱਕ, ਖੱਬਾ ਸੱਜੇ ਤੱਕ।",
        'ਤਸਵੀਰ ਉਲਟੀ ਆਉਂਦੀ ਹੈ, ਅਤੇ ਇਹ ਅਸਲੀ ਹੈ: ਰੌਸ਼ਨੀ ਸੱਚਮੁੱਚ ਉੱਥੇ ਪਹੁੰਚਦੀ ਹੈ।',
        "ਉਸ ਦੂਰੀ 'ਤੇ ਇੱਕ ਸਕ੍ਰੀਨ ਰੱਖੋ ਅਤੇ ਤਸਵੀਰ ਉਸ 'ਤੇ ਬੈਠ ਜਾਂਦੀ ਹੈ, ਨੇੜੇ ਖੜ੍ਹੇ ਕਿਸੇ ਵੀ ਵਿਅਕਤੀ ਨੂੰ ਦਿਖਾਈ ਦਿੰਦੀ ਹੈ।",
        'ਇਹ ਕੋਈ ਰੂਪਕ ਨਹੀਂ ਹੈ — ਇਹ ਸਾਰੀ ਫੋਟੋਗ੍ਰਾਫੀ ਹੈ।',
        'ਇੱਕ ਕੈਮਰਾ ਇੱਕ ਹਨੇਰਾ ਡੱਬਾ ਹੈ ਜੋ ਆਪਣੇ ਸੈਂਸਰ ਨੂੰ ਉੱਥੇ ਰੱਖਦਾ ਹੈ ਜਿੱਥੇ ਇੱਕ ਅਭਿਸਾਰੀ ਲੈਂਜ਼ ਇੱਕ ਅਸਲੀ ਤਸਵੀਰ ਸੁੱਟਦਾ ਹੈ; ਇੱਕ ਪ੍ਰੋਜੈਕਟਰ ਉਹੀ ਜਿਓਮੈਟਰੀ ਵਰਤਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਵਸਤੂ ਨੇੜੇ ਅਤੇ ਸਕ੍ਰੀਨ ਦੂਰ ਹੁੰਦੀ ਹੈ।',
        'ਵਸਤੂ ਨੂੰ ਹਿਲਾਓ ਅਤੇ ਤਸਵੀਰ ਇਸਦੇ ਨਾਲ ਹਿਲਦੀ ਹੈ: ਵਿਸ਼ੇ ਨੂੰ ਨੇੜੇ ਲਿਆਓ ਅਤੇ ਤਿੱਖੀ ਤਸਵੀਰ ਲੈਂਜ਼ ਦੇ ਪਿੱਛੇ ਹੋਰ ਦੂਰ ਬਣਦੀ ਹੈ, ਇਸੇ ਲਈ ਕੈਮਰੇ ਨੂੰ ਫੋਕਸ ਕਰਨ ਦਾ ਮਤਲਬ ਹੈ ਲੈਂਜ਼ ਨੂੰ ਇਸਦੇ ਮਾਊਂਟ ਵਿੱਚ ਸਰਕਾਉਣਾ — ਉਸ ਥਾਂ ਦਾ ਪਿੱਛਾ ਕਰਨਾ ਜਿੱਥੇ ਰੌਸ਼ਨੀ ਪੈਣ ਲਈ ਸਹਿਮਤ ਹੁੰਦੀ ਹੈ।',
        'ਤਸਵੀਰ ਯਾਤਰਾ ਕਰਦੇ ਸਮੇਂ ਵੀ ਵੱਡੀ ਹੁੰਦੀ ਹੈ: ਪ੍ਰੋਜੈਕਟਰ ਦੀ ਤਸਵੀਰ, ਇਸਦੇ ਲੈਂਜ਼ ਦੇ ਪਿੱਛੇ ਮੀਟਰਾਂ ਦੂਰ ਸੁੱਟੀ ਗਈ, ਬਹੁਤ ਵੱਡੀ ਹੈ, ਜਦੋਂ ਕਿ ਕੈਮਰੇ ਦੀ, ਮਿਲੀਮੀਟਰਾਂ ਪਿੱਛੇ ਫੜੀ ਗਈ, ਦੁਨੀਆ ਦਾ ਇੱਕ ਛੋਟਾ ਰੂਪ ਹੈ — ਇੱਕੋ ਲੈਂਜ਼, ਇੱਕੋ ਕਾਨੂੰਨ, ਵੱਖ-ਵੱਖ ਦੂਰੀਆਂ।',
    ],
    [
        'ਵਸਤੂ ਨੂੰ ਫੋਕਲ ਬਿੰਦੂ ਨਾਲੋਂ ਨੇੜੇ ਲਿਆਓ ਅਤੇ ਜਿਓਮੈਟਰੀ ਆਪਣਾ ਜਵਾਬ ਬਦਲ ਦਿੰਦੀ ਹੈ।',
        'ਕਿਰਨਾਂ ਕੱਚ ਨੂੰ ਅਜੇ ਵੀ ਫੈਲਦੀਆਂ ਹੋਈਆਂ ਛੱਡਦੀਆਂ ਹਨ — ਲੈਂਜ਼ ਨੇ ਉਨ੍ਹਾਂ ਨੂੰ ਅੰਦਰ ਵੱਲ ਮੋੜਿਆ, ਪਰ ਮਿਲਣ ਲਈ ਕਾਫ਼ੀ ਨਹੀਂ।',
        'ਹਾਲਾਂਕਿ, ਉਨ੍ਹਾਂ ਫੈਲਦੀਆਂ ਕਿਰਨਾਂ ਨੂੰ ਮਨ ਦੀ ਅੱਖ ਵਿੱਚ ਪਿੱਛੇ ਵੱਲ ਵਧਾਓ, ਅਤੇ ਉਹ ਕੱਚ ਦੇ ਵਸਤੂ ਵਾਲੇ ਪਾਸੇ ਦੇ ਇੱਕ ਬਿੰਦੂ ਤੋਂ ਆਉਂਦੀਆਂ ਜਾਪਦੀਆਂ ਹਨ: ਇੱਕ ਆਭਾਸੀ ਤਸਵੀਰ, ਸਿੱਧੀ, ਵਸਤੂ ਨਾਲੋਂ ਵੱਡੀ, ਅਤੇ ਸਿਰਫ਼ ਲੈਂਜ਼ ਰਾਹੀਂ ਦੇਖਣ ਵਾਲੀ ਅੱਖ ਨੂੰ ਦਿਖਾਈ ਦਿੰਦੀ ਹੈ।',
        'ਕੋਈ ਸਕ੍ਰੀਨ ਇਸਨੂੰ ਫੜ ਨਹੀਂ ਸਕਦੀ, ਕਿਉਂਕਿ ਰੌਸ਼ਨੀ ਕਦੇ ਉੱਥੇ ਜਾਂਦੀ ਹੀ ਨਹੀਂ।',
        "ਇਹ ਵੱਡਦਰਸ਼ੀ ਕੱਚ ਹੈ — ਇੱਕ ਉੱਤਲ ਲੈਂਜ਼ ਜੋ ਆਪਣੀ ਫੋਕਲ ਲੰਬਾਈ ਦੇ ਅੰਦਰ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ — ਅਤੇ ਮੱਧਕਾਲੀ ਪੜ੍ਹਨ ਵਾਲਾ ਪੱਥਰ, ਇੱਕ ਪੰਨੇ 'ਤੇ ਰੱਖੀ ਕੱਚ ਦੀ ਇੱਕ ਸਲੈਬ, ਐਨਕਾਂ ਤੋਂ ਲਗਭਗ ਤਿੰਨ ਸਦੀਆਂ ਪਹਿਲਾਂ ਇਹੀ ਚਾਲ ਕਰਦਾ ਸੀ।",
        'ਇਸ ਲਈ ਕੱਚ ਦਾ ਇੱਕ ਟੁਕੜਾ ਦੋ ਕਿਸਮਾਂ ਦੀਆਂ ਤਸਵੀਰਾਂ ਬਣਾਉਂਦਾ ਹੈ: ਅਸਲੀ, ਜਿੱਥੇ ਰੌਸ਼ਨੀ ਸੱਚਮੁੱਚ ਪੈਂਦੀ ਹੈ, ਅਤੇ ਆਭਾਸੀ, ਜਿੱਥੋਂ ਇਹ ਸਿਰਫ਼ ਆਉਂਦੀ ਜਾਪਦੀ ਹੈ।',
        'ਅਗਲਾ ਐਪੀਸੋਡ ਦਾਲ ਨੂੰ ਅੰਦਰੋਂ ਬਾਹਰ ਮੋੜ ਦਿੰਦਾ ਹੈ — ਵਿਚਕਾਰੋਂ ਪਤਲਾ, ਕਿਨਾਰੇ ਤੋਂ ਮੋਟਾ — ਅਤੇ ਉਸ ਲੈਂਜ਼ ਨੂੰ ਮਿਲਦਾ ਹੈ ਜੋ ਸਿਰਫ਼ ਦੂਜੀ ਕਿਸਮ ਹੀ ਬਣਾ ਸਕਦਾ ਹੈ।',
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
        with open(os.path.join(SUBS, f"real-image.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "real-image.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Real Images: Light That Actually Arrives', 2: "The Magnifier: An Image That Isn't There"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Real Image? ({NAMES[lang]})",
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
