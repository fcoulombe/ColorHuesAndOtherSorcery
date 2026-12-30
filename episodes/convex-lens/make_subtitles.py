"""Subtitles for the What is a Convex Lens? episode — What is a Convex Lens?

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

Outputs: subtitles/convex-lens.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/convex-lens.en.studio.srt (English, pre-shifted by the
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
        "Prenez un morceau de verre et donnez-lui la forme d'une lentille — renflé au milieu, mince au bord — et vous obtenez la plus ancienne des lentilles.",
        'Le mot « lens » est le mot latin pour « lentille », et la forme justifie ces deux noms.',
        "Voici une lentille convexe, et son tour caractéristique, c'est de rassembler : la lumière qui arrive en faisceau parallèle, des rayons côte à côte comme la lumière venant d'une colline lointaine, ressort du verre courbée vers l'intérieur, en convergeant.",
        'La famille porte donc deux noms pour une seule chose — convexe pour la forme, convergente pour le comportement.',
        "Le survol qui a ouvert cette section disait que les lentilles courbent la lumière sur son chemin vers le capteur ; la lentille convexe est là où cette courbure est la plus honnête, parce qu'un seul morceau de verre façonné la produit à lui seul.",
        "Tout, dans cette section, commence ici : avec ce que deux surfaces courbes font à un faisceau de rayons, et l'endroit où ces rayons s'accordent à se rencontrer.",
    ],
    [
        'Le rassemblement se fait en deux courbures, une à chaque surface.',
        'Un rayon qui entre dans le verre ralentit et se courbe — la réfraction, qui a eu son propre épisode plus tôt dans cette série — et, en sortant du verre, il se courbe de nouveau.',
        "Façonnez bien ces deux courbures et chaque rayon parallèle est dirigé vers la même destination : un point unique sur l'axe de la lentille, de l'autre côté du verre.",
        'Ce point est le point focal.',
        "Focus est le mot latin pour foyer, et le nom est littéral : tenez une lentille convexe au soleil et le point focal est l'endroit où la lumière rassemblée arrive assez chaude pour enflammer du papier — le verre ardent est plus ancien que l'appareil photo de deux mille ans.",
        "Un rayon dirigé à travers le centre même de la lentille continue tout droit, sans déviation ; un rayon qui arrive parallèle ressort par le point focal ; et un rayon qui passe par le point focal proche — car la lentille est symétrique et garde un point focal de chaque côté — ressort en courant parallèlement à l'axe.",
        'Ces trois règles suffisent à dessiner toutes les images que cet épisode construit.',
        "Et la distance entre le verre et ce point de rencontre — à quelle distance en arrière les rayons s'accordent à se croiser — est le nombre le plus cité qu'une lentille possède.",
        'Il aura son propre épisode, dans trois épisodes.',
    ],
]


ES = [
    [
        'Toma un trozo de vidrio y dale forma de lenteja — abultado en el centro, fino en el borde — y tendrás la lente más antigua de todas.',
        'La palabra lente procede del latín para lenteja, y la forma se merece ambos nombres.',
        'Esta es una lente convexa, y su truco definitorio es reunir: la luz que llega en un haz paralelo, rayos que corren lado a lado como la luz de una ladera lejana, sale del vidrio curvada hacia dentro, convergiendo.',
        'Así que la familia lleva dos nombres para una misma cosa: convexa por la forma, convergente por el comportamiento.',
        'El panorama que abrió esta sección decía que las lentes curvan la luz en su camino hacia el sensor; la lente convexa es donde esa curvatura es más honesta, porque un solo trozo de vidrio moldeado la produce por sí solo.',
        'Todo en esta sección empieza aquí: con lo que dos superficies curvas hacen a un haz de rayos, y dónde esos rayos acuerdan encontrarse.',
    ],
    [
        'La reunión ocurre en dos curvaturas, una en cada superficie.',
        'Un rayo que entra en el vidrio se frena y se curva — la refracción, que tuvo su propio episodio antes en esta serie — y, al salir del vidrio, se curva de nuevo.',
        'Moldea bien las dos curvaturas y cada rayo paralelo es dirigido al mismo destino: un único punto en el eje de la lente, al otro lado del vidrio.',
        'Ese punto es el punto focal.',
        'Focus es la palabra latina para hogar, y el nombre es literal: sostén una lente convexa a la luz del sol y el punto focal es donde la luz reunida llega lo bastante caliente como para encender papel: el vidrio ardiente es más antiguo que la cámara por dos mil años.',
        'Un rayo dirigido a través del centro mismo de la lente pasa recto, sin desviarse; un rayo que llega paralelo sale por el punto focal; y un rayo que pasa por el punto focal cercano — porque la lente es simétrica y guarda un punto focal a cada lado — sale corriendo paralelo al eje.',
        'Esas tres reglas bastan para dibujar cada imagen que hace este episodio.',
        'Y la distancia desde el vidrio hasta ese punto de encuentro — hasta dónde atrás acuerdan cruzarse los rayos — es el número más citado que posee una lente.',
        'Tendrá su propio episodio, dentro de tres episodios.',
    ],
]


IT = [
    [
        'Prendi un pezzo di vetro e modellalo come una lenticchia — gonfio al centro, sottile sul bordo — e avrai la lente più antica di tutte.',
        'La parola «lente» è il latino per lenticchia, e la forma si merita entrambi i nomi.',
        "Questa è una lente convessa, e il suo trucco distintivo è raccogliere: la luce che arriva in un fascio parallelo, raggi che corrono fianco a fianco come la luce da un pendio lontano, esce dal vetro piegata verso l'interno, convergendo.",
        'Così la famiglia porta due nomi per una sola cosa — convessa per la forma, convergente per il comportamento.',
        'La panoramica che ha aperto questa sezione diceva che le lenti piegano la luce nel suo cammino verso il sensore; la lente convessa è dove quella piegatura è più onesta, perché un unico pezzo di vetro modellato la fa da solo.',
        'Tutto in questa sezione inizia qui: con ciò che due superfici curve fanno a un fascio di raggi, e dove quei raggi si accordano per incontrarsi.',
    ],
    [
        'La raccolta avviene in due piegature, una a ogni superficie.',
        'Un raggio che entra nel vetro rallenta e si piega — la rifrazione, che ha avuto un suo episodio più indietro in questa serie — e, uscendo dal vetro, si piega di nuovo.',
        "Modella bene le due piegature e ogni raggio parallelo viene guidato alla stessa destinazione: un unico punto sull'asse della lente, dall'altra parte del vetro.",
        'Quel punto è il punto focale.',
        'Focus è il latino per focolare, e il nome è letterale: tieni una lente convessa alla luce del sole e il punto focale è dove la luce raccolta arriva abbastanza calda da incendiare la carta — il vetro ardente è più antico della fotocamera di duemila anni.',
        "Un raggio diretto attraverso il centro stesso della lente passa dritto, senza deviazione; un raggio che arriva parallelo esce attraverso il punto focale; e un raggio che passa attraverso il punto focale vicino — perché la lente è simmetrica e conserva un punto focale su ciascun lato — esce correndo parallelo all'asse.",
        'Quelle tre regole bastano a disegnare ogni immagine che questo episodio crea.',
        "E la distanza dal vetro a quel punto d'incontro — quanto indietro i raggi si accordano per incrociarsi — è il numero più citato che una lente possieda.",
        'Avrà un episodio tutto suo, tra tre episodi.',
    ],
]


PT_BR = [
    [
        'Pegue um pedaço de vidro e modele-o como uma lentilha — rechonchudo no meio, fino na borda — e você terá a lente mais antiga de todas.',
        'A palavra “lente” vem do latim para lentilha, e o formato faz jus aos dois nomes.',
        'Esta é uma lente convexa, e seu truque definidor é reunir: a luz que chega em um feixe paralelo, raios correndo lado a lado como a luz de uma encosta distante, sai do vidro curvada para dentro, convergindo.',
        'Assim, a família carrega dois nomes para uma só coisa — convexa pelo formato, convergente pelo comportamento.',
        'O panorama que abriu esta seção disse que as lentes curvam a luz a caminho do sensor; a lente convexa é onde essa curvatura é mais honesta, porque um único pedaço de vidro moldado a faz sozinho.',
        'Tudo nesta seção começa aqui: com o que duas superfícies curvas fazem a um feixe de raios, e onde esses raios concordam em se encontrar.',
    ],
    [
        'A reunião acontece em duas curvaturas, uma em cada superfície.',
        'Um raio que entra no vidro desacelera e se curva — a refração, que teve seu próprio episódio mais cedo nesta série — e, ao sair do vidro, curva-se novamente.',
        'Modele bem as duas curvaturas e cada raio paralelo é guiado ao mesmo destino: um único ponto no eixo da lente, do outro lado do vidro.',
        'Esse ponto é o ponto focal.',
        'Focus é a palavra latina para lareira, e o nome é literal: segure uma lente convexa à luz do sol e o ponto focal é onde a luz reunida chega quente o bastante para incendiar papel — o vidro ardente é mais antigo que a câmera por dois mil anos.',
        'Um raio dirigido pelo centro exato da lente passa reto, sem desvio; um raio que chega paralelo sai pelo ponto focal; e um raio que passa pelo ponto focal próximo — pois a lente é simétrica e mantém um ponto focal de cada lado — sai correndo paralelo ao eixo.',
        'Essas três regras bastam para desenhar cada imagem que este episódio faz.',
        'E a distância do vidro até esse ponto de encontro — até onde atrás os raios concordam em se cruzar — é o número mais citado que uma lente possui.',
        'Ele terá seu próprio episódio, daqui a três episódios.',
    ],
]


PT_PT = [
    [
        'Pega num pedaço de vidro e dá-lhe a forma de uma lentilha — rechonchudo no meio, fino na orla — e tens a lente mais antiga de todas.',
        'A palavra “lente” vem do latim para lentilha, e a forma faz jus aos dois nomes.',
        'Esta é uma lente convexa, e o seu truque definidor é reunir: a luz que chega num feixe paralelo, raios a correr lado a lado como a luz de uma encosta distante, sai do vidro curvada para dentro, a convergir.',
        'Assim, a família tem dois nomes para uma só coisa — convexa pela forma, convergente pelo comportamento.',
        'O panorama que abriu esta secção disse que as lentes curvam a luz a caminho do sensor; a lente convexa é onde essa curvatura é mais honesta, porque um único pedaço de vidro moldado a faz sozinho.',
        'Tudo nesta secção começa aqui: com o que duas superfícies curvas fazem a um feixe de raios, e onde esses raios concordam em encontrar-se.',
    ],
    [
        'A reunião acontece em duas curvaturas, uma em cada superfície.',
        'Um raio que entra no vidro abranda e curva-se — a refração, que teve o seu próprio episódio mais cedo nesta série — e, ao sair do vidro, curva-se novamente.',
        'Molda bem as duas curvaturas e cada raio paralelo é guiado para o mesmo destino: um único ponto no eixo da lente, do outro lado do vidro.',
        'Esse ponto é o ponto focal.',
        'Focus é a palavra latina para lareira, e o nome é literal: segura uma lente convexa à luz do sol e o ponto focal é onde a luz reunida chega quente o bastante para incendiar papel — o vidro ardente é mais antigo do que a câmara por dois mil anos.',
        'Um raio dirigido pelo centro exato da lente passa direito, sem desvio; um raio que chega paralelo sai pelo ponto focal; e um raio que passa pelo ponto focal próximo — pois a lente é simétrica e mantém um ponto focal de cada lado — sai a correr paralelo ao eixo.',
        'Essas três regras bastam para desenhar cada imagem que este episódio faz.',
        'E a distância do vidro até esse ponto de encontro — até onde atrás os raios concordam em cruzar-se — é o número mais citado que uma lente possui.',
        'Terá o seu próprio episódio, daqui a três episódios.',
    ],
]


ZH = [
    [
        '拿一块玻璃，把它做成小扁豆的形状——中间丰满，边缘薄——你就得到了最古老的透镜。',
        '英文单词 lens 在拉丁语中就是小扁豆的意思，而这个形状配得上这两个名字。',
        '这是一块凸透镜，它最具代表性的本领是汇聚：光以平行光束到达，光线并排前行，如同来自远方山坡的光，离开玻璃时向内弯折，汇聚起来。',
        '所以这一家族用两个名字称呼同一样东西——凸是说形状，会聚是说行为。',
        '本节开头的综述说，透镜会使光在前往传感器的途中弯折；凸透镜正是这种弯折最坦率的地方，因为一整块成形的玻璃独自就能做到。',
        '本节的一切都从这里开始：从两个弯曲表面会对一束光线做什么，以及这些光线约定在哪里相遇开始。',
    ],
    [
        '汇聚发生在两次弯折中，每一个表面一次。',
        '一条光线进入玻璃时会减速并弯折——这就是折射，它在本系列前面已经有了自己的一集——离开玻璃时，它再次弯折。',
        '把这两次弯折做好，每一条平行光线都会被引向同一个目的地：透镜轴线上的一个点，位于玻璃的另一侧。',
        '那个点就是焦点。',
        'Focus 在拉丁语中是壁炉的意思，而这个名字是字面意义上的：把一块凸透镜举在阳光下，焦点就是汇聚的光落下、热到足以点燃纸张的地方——取火玻璃比照相机早了两千年。',
        '一条瞄准透镜正中心的光线会径直穿过，不发生偏折；一条平行到达的光线会穿过焦点离开；而一条穿过近焦点的光线——因为透镜是对称的，每一侧都有一个焦点——会平行于轴线离开。',
        '这三条规则足以画出本集所做的每一幅图。',
        '而从玻璃到那个相遇点的距离——光线约定向后多远相交——是透镜所拥有的最常被引用的一个数字。',
        '它会有自己的一集，就在三集之后。',
    ],
]


PA = [
    [
        'ਕੱਚ ਦਾ ਇੱਕ ਟੁਕੜਾ ਲਓ ਅਤੇ ਉਸਨੂੰ ਦਾਲ ਵਰਗਾ ਆਕਾਰ ਦਿਓ — ਵਿਚਕਾਰੋਂ ਮੋਟਾ, ਕਿਨਾਰੇ ਤੋਂ ਪਤਲਾ — ਅਤੇ ਤੁਹਾਡੇ ਕੋਲ ਸਭ ਤੋਂ ਪੁਰਾਣਾ ਲੈਂਜ਼ ਹੋਵੇਗਾ।',
        'ਅੰਗਰੇਜ਼ੀ ਸ਼ਬਦ lens ਦਾਲ ਲਈ ਲਾਤੀਨੀ ਸ਼ਬਦ ਹੈ, ਅਤੇ ਆਕਾਰ ਦੋਵੇਂ ਨਾਂ ਕਮਾਉਂਦਾ ਹੈ।',
        'ਇਹ ਇੱਕ ਉੱਤਲ ਲੈਂਜ਼ ਹੈ, ਅਤੇ ਇਸਦੀ ਪਰਿਭਾਸ਼ਾਤਮਕ ਚਾਲ ਇਕੱਠਾ ਕਰਨਾ ਹੈ: ਰੌਸ਼ਨੀ ਜੋ ਸਮਾਨਾਂਤਰ ਬੰਡਲ ਵਿੱਚ ਆਉਂਦੀ ਹੈ, ਕਿਰਨਾਂ ਦੂਰ ਦੀ ਪਹਾੜੀ ਤੋਂ ਆਉਂਦੀ ਰੌਸ਼ਨੀ ਵਾਂਗ ਨਾਲ-ਨਾਲ ਚੱਲਦੀਆਂ ਹਨ, ਕੱਚ ਨੂੰ ਅੰਦਰ ਵੱਲ ਮੁੜ ਕੇ, ਇਕੱਠੀ ਹੁੰਦੀ ਹੋਈ ਛੱਡਦੀ ਹੈ।',
        'ਇਸ ਲਈ ਪਰਿਵਾਰ ਇੱਕੋ ਚੀਜ਼ ਲਈ ਦੋ ਨਾਂ ਰੱਖਦਾ ਹੈ — ਆਕਾਰ ਲਈ ਉੱਤਲ, ਵਿਹਾਰ ਲਈ ਅਭਿਸਾਰੀ।',
        'ਇਸ ਭਾਗ ਨੂੰ ਖੋਲ੍ਹਣ ਵਾਲੇ ਸਰਵੇਖਣ ਨੇ ਕਿਹਾ ਸੀ ਕਿ ਲੈਂਜ਼ ਰੌਸ਼ਨੀ ਨੂੰ ਸੈਂਸਰ ਵੱਲ ਜਾਂਦੇ ਸਮੇਂ ਮੋੜਦੇ ਹਨ; ਉੱਤਲ ਲੈਂਜ਼ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਇਹ ਮੋੜ ਸਭ ਤੋਂ ਇਮਾਨਦਾਰ ਹੈ, ਕਿਉਂਕਿ ਆਕਾਰ ਦਿੱਤੇ ਕੱਚ ਦਾ ਇੱਕੋ ਟੁਕੜਾ ਇਹ ਇਕੱਲਾ ਕਰਦਾ ਹੈ।',
        'ਇਸ ਭਾਗ ਵਿੱਚ ਸਭ ਕੁਝ ਇੱਥੋਂ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ: ਇਸ ਨਾਲ ਕਿ ਦੋ ਵਕਰ ਸਤਹਾਂ ਕਿਰਨਾਂ ਦੇ ਬੰਡਲ ਨਾਲ ਕੀ ਕਰਦੀਆਂ ਹਨ, ਅਤੇ ਉਹ ਕਿਰਨਾਂ ਕਿੱਥੇ ਮਿਲਣ ਲਈ ਸਹਿਮਤ ਹੁੰਦੀਆਂ ਹਨ।',
    ],
    [
        "ਇਕੱਠ ਦੋ ਮੋੜਾਂ ਵਿੱਚ ਹੁੰਦਾ ਹੈ, ਹਰ ਸਤਹ 'ਤੇ ਇੱਕ।",
        "ਕੱਚ ਵਿੱਚ ਦਾਖਲ ਹੋਣ ਵਾਲੀ ਕਿਰਨ ਹੌਲੀ ਹੋ ਜਾਂਦੀ ਹੈ ਅਤੇ ਮੁੜ ਜਾਂਦੀ ਹੈ — ਅਪਵਰਤਨ, ਜਿਸਨੂੰ ਇਸ ਲੜੀ ਵਿੱਚ ਪਹਿਲਾਂ ਆਪਣਾ ਐਪੀਸੋਡ ਮਿਲ ਚੁੱਕਾ ਹੈ — ਅਤੇ ਕੱਚ ਨੂੰ ਛੱਡਣ 'ਤੇ, ਇਹ ਫਿਰ ਮੁੜ ਜਾਂਦੀ ਹੈ।",
        "ਦੋਵੇਂ ਮੋੜਾਂ ਨੂੰ ਚੰਗੀ ਤਰ੍ਹਾਂ ਆਕਾਰ ਦਿਓ ਅਤੇ ਹਰ ਸਮਾਨਾਂਤਰ ਕਿਰਨ ਨੂੰ ਇੱਕੋ ਮੰਜ਼ਿਲ ਵੱਲ ਮੋੜਿਆ ਜਾਂਦਾ ਹੈ: ਲੈਂਜ਼ ਦੇ ਧੁਰੇ 'ਤੇ ਇੱਕੋ ਬਿੰਦੂ, ਕੱਚ ਦੇ ਦੂਜੇ ਪਾਸੇ।",
        'ਉਹ ਬਿੰਦੂ ਫੋਕਲ ਬਿੰਦੂ ਹੈ।',
        'Focus ਚੁੱਲ੍ਹੇ ਲਈ ਲਾਤੀਨੀ ਸ਼ਬਦ ਹੈ, ਅਤੇ ਨਾਂ ਸ਼ਾਬਦਿਕ ਹੈ: ਇੱਕ ਉੱਤਲ ਲੈਂਜ਼ ਨੂੰ ਧੁੱਪ ਵਿੱਚ ਫੜੋ ਅਤੇ ਫੋਕਲ ਬਿੰਦੂ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਇਕੱਠੀ ਹੋਈ ਰੌਸ਼ਨੀ ਕਾਗਜ਼ ਨੂੰ ਜਲਾਉਣ ਲਈ ਕਾਫ਼ੀ ਗਰਮ ਹੋ ਕੇ ਪੈਂਦੀ ਹੈ — ਜਲਾਉਣ ਵਾਲਾ ਕੱਚ ਕੈਮਰੇ ਨਾਲੋਂ ਦੋ ਹਜ਼ਾਰ ਸਾਲ ਪੁਰਾਣਾ ਹੈ।',
        'ਲੈਂਜ਼ ਦੇ ਬਿਲਕੁਲ ਕੇਂਦਰ ਰਾਹੀਂ ਨਿਸ਼ਾਨਾ ਬਣਾਈ ਗਈ ਕਿਰਨ ਸਿੱਧੀ ਲੰਘ ਜਾਂਦੀ ਹੈ, ਬਿਨਾਂ ਮੁੜੇ; ਸਮਾਨਾਂਤਰ ਆਉਣ ਵਾਲੀ ਕਿਰਨ ਫੋਕਲ ਬਿੰਦੂ ਰਾਹੀਂ ਨਿਕਲਦੀ ਹੈ; ਅਤੇ ਨੇੜਲੇ ਫੋਕਲ ਬਿੰਦੂ ਰਾਹੀਂ ਲੰਘਣ ਵਾਲੀ ਕਿਰਨ — ਕਿਉਂਕਿ ਲੈਂਜ਼ ਸਮਰੂਪ ਹੈ, ਅਤੇ ਹਰ ਪਾਸੇ ਇੱਕ ਫੋਕਲ ਬਿੰਦੂ ਰੱਖਦਾ ਹੈ — ਧੁਰੇ ਦੇ ਸਮਾਨਾਂਤਰ ਚੱਲਦੀ ਹੋਈ ਨਿਕਲਦੀ ਹੈ।',
        'ਉਹ ਤਿੰਨ ਨਿਯਮ ਇਸ ਐਪੀਸੋਡ ਦੁਆਰਾ ਬਣਾਈ ਗਈ ਹਰ ਤਸਵੀਰ ਨੂੰ ਬਣਾਉਣ ਲਈ ਕਾਫ਼ੀ ਹਨ।',
        'ਅਤੇ ਕੱਚ ਤੋਂ ਉਸ ਮਿਲਣ ਵਾਲੇ ਬਿੰਦੂ ਤੱਕ ਦੀ ਦੂਰੀ — ਕਿਰਨਾਂ ਕਿੰਨੀ ਦੂਰ ਪਿੱਛੇ ਮਿਲਣ ਲਈ ਸਹਿਮਤ ਹੁੰਦੀਆਂ ਹਨ — ਇੱਕ ਲੈਂਜ਼ ਕੋਲ ਮੌਜੂਦ ਸਭ ਤੋਂ ਵੱਧ ਦੱਸਿਆ ਜਾਣ ਵਾਲਾ ਅੰਕ ਹੈ।',
        'ਇਸਨੂੰ ਆਪਣਾ ਐਪੀਸੋਡ ਮਿਲੇਗਾ, ਹੁਣ ਤੋਂ ਤਿੰਨ ਐਪੀਸੋਡ ਬਾਅਦ।',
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
        with open(os.path.join(SUBS, f"convex-lens.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "convex-lens.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Lentil That Gathers Light', 2: 'Two Bends, One Crossing'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Convex Lens? ({NAMES[lang]})",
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
