"""Subtitles for the What is Field of View? episode — What is Field of View?

Created Dec 21, 2026, with the episode (Ep47 of the 108-episode order). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/angle-of-view.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/angle-of-view.en.studio.srt (English, pre-shifted by the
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
        'Maintenant, le partenariat.',
        "Derrière l'objectif se trouve un cadre d'une certaine taille — un capteur, une feuille de film — et le champ de vision, l'angle du monde qui tient dans ce cadre, est fixé par deux nombres ensemble : la distance focale, et la taille du cadre.",
        'La géométrie tient en une ligne : sur le même cadre, une plus longue distance focale capte une tranche plus étroite du monde ; une plus courte, une tranche plus large.',
        "Des nombres, sur l'appareil plein format familier — un cadre de trente-six millimètres de large : un objectif de cinquante millimètres embrasse environ quarante degrés à travers le cadre.",
        'Un vingt-quatre en embrasse plus de soixante-dix.',
        'Un quatre-vingt-cinq, le classique du portraitiste, en embrasse environ vingt-quatre.',
        'Un deux cents comprime la vue à environ dix.',
        "Même appareil, même capteur tout du long — l'objectif seul décide quelle part de la scène est invitée à entrer.",
        "Sur la fiche technique d'un objectif, ce même angle porte un autre nom : l'angle de champ, donné en diagonale, en horizontal et en vertical.",
        "Les photographes nomment les territoires, par convention : trente-cinq millimètres et moins, c'est le pays du grand-angle ; autour de cinquante, c'est normal, la vue qui donne l'impression de simplement regarder ; et quatre-vingt-cinq et au-delà, c'est le téléobjectif, le monde rapproché.",
    ],
    [
        'Maintenant, changez plutôt le cadre.',
        'Montez ce même objectif de cinquante millimètres sur un appareil avec un capteur plus petit.',
        "Rien n'a changé dans l'objectif — sa distance focale est toujours cinquante, gravée et honnête — mais le cadre plus petit ne capte que le milieu de l'image que l'objectif projette, donc le champ de vision se resserre, et l'objectif se comporte comme un soixante-quinze le ferait sur le grand appareil.",
        "Les photographes appellent cette conversion le facteur de recadrage, et donnent une distance focale équivalente pour que le champ de vision survive à la traduction entre formats.",
        "Inversez le raisonnement et le même champ de vision sur un petit capteur exige un objectif plus court — c'est pourquoi les objectifs de téléphone mesurent quelques millimètres et voient pourtant large, et pourquoi le téléphone est annoncé par son équivalent : un vingt-quatre dont le verre mesure vraiment une poignée de millimètres.",
        "Inversez encore, vers un cadre plus grand que le plein format, et le même cinquante s'élargit en un objectif de paysage.",
        "Le verre ne change jamais ; la compagnie qu'il fréquente, si.",
        'Voici la leçon que le fût ne vous dit jamais : la distance focale est une longueur, pas une vue.',
        "La vue, c'est ce que la longueur fait à un cadre particulier.",
        "Le prochain épisode demande ce qui se passe quand l'objectif dévie certains rayons, et certaines couleurs, plus fidèlement que d'autres — le bel échec appelé aberration.",
    ],
]


ES = [
    [
        'Ahora la alianza.',
        'Detrás del objetivo hay un marco de cierto tamaño — un sensor, una hoja de película — y el campo de visión, el ángulo del mundo que cabe dentro de ese marco, lo fijan dos números juntos: la distancia focal y el tamaño del marco.',
        'La geometría cabe en una línea: con el mismo marco, una distancia focal más larga capta una porción más estrecha del mundo; una más corta, una porción más ancha.',
        'Números, en la familiar cámara de formato completo — un marco de treinta y seis milímetros de ancho: un objetivo de cincuenta milímetros abarca unos cuarenta grados a través del marco.',
        'Un veinticuatro abarca más de setenta.',
        'Un ochenta y cinco, el clásico del retratista, abarca unos veinticuatro.',
        'Un doscientos comprime la vista hasta unos diez.',
        'La misma cámara, el mismo sensor en todo momento — el objetivo solo decide cuánto de la escena es invitado a entrar.',
        'En la ficha técnica de un objetivo, ese mismo ángulo lleva otro nombre: el ángulo de visión, citado en diagonal, horizontal y vertical.',
        'Los fotógrafos nombran los territorios, por convención: treinta y cinco milímetros y menos es territorio gran angular; alrededor de cincuenta es normal, la vista que se siente como simplemente mirar; y ochenta y cinco en adelante es teleobjetivo, el mundo acercado.',
    ],
    [
        'Ahora cambia el marco en su lugar.',
        'Atornilla ese mismo objetivo de cincuenta milímetros a una cámara con un sensor más pequeño.',
        'Nada en el objetivo ha cambiado — su distancia focal sigue siendo cincuenta, grabada y honesta — pero el marco más pequeño capta solo el centro de la imagen que proyecta el objetivo, así que el campo de visión se estrecha, y el objetivo se comporta como lo haría un setenta y cinco en la cámara grande.',
        'Los fotógrafos llaman a la conversión el factor de recorte, y citan una distancia focal equivalente para que el campo de visión sobreviva a la traducción entre formatos.',
        'Hazlo al revés y el mismo campo de visión en un sensor pequeño exige un objetivo más corto — por eso los objetivos de los teléfonos miden unos pocos milímetros y aun así ven amplio, y por eso el teléfono se anuncia por su equivalente: un veinticuatro cuyo cristal mide en realidad un puñado de milímetros.',
        'Hazlo en la otra dirección otra vez, hacia un marco más grande que el formato completo, y el mismo cincuenta se ensancha hasta convertirse en un objetivo de paisaje.',
        'El cristal nunca cambia; la compañía que lleva, sí.',
        'Esta es la lección que el barrilete nunca te cuenta: la distancia focal es una longitud, no una vista.',
        'La vista es lo que la longitud le hace a un marco en particular.',
        'El próximo episodio pregunta qué pasa cuando el objetivo desvía algunos rayos, y algunos colores, con más fidelidad que otros — el hermoso fracaso llamado aberración.',
    ],
]


IT = [
    [
        'Ora la partnership.',
        "Dietro l'obiettivo c'è un fotogramma di una certa dimensione — un sensore, un foglio di pellicola — e il campo visivo, l'angolo del mondo che entra in quel fotogramma, è fissato da due numeri insieme: la lunghezza focale e la dimensione del fotogramma.",
        'La geometria sta in una riga: con lo stesso fotogramma, una lunghezza focale più lunga cattura una fetta più stretta del mondo; una più corta, una fetta più larga.',
        'Numeri, sulla familiare fotocamera a pieno formato — un fotogramma largo trentasei millimetri: un obiettivo da cinquanta millimetri abbraccia circa quaranta gradi attraverso il fotogramma.',
        'Un ventiquattro ne abbraccia più di settanta.',
        'Un ottantacinque, il classico del ritrattista, ne abbraccia circa ventiquattro.',
        'Un duecento stringe la vista a circa dieci.',
        "Stessa fotocamera, stesso sensore per tutto il tempo — l'obiettivo da solo decide quanta parte della scena è invitata a entrare.",
        "Nella scheda tecnica di un obiettivo, quello stesso angolo porta un altro nome: l'angolo di campo, indicato diagonale, orizzontale e verticale.",
        'I fotografi danno un nome ai territori, per convenzione: trentacinque millimetri e meno è territorio grandangolare; intorno a cinquanta è normale, la vista che sembra semplicemente guardare; e ottantacinque e oltre è teleobiettivo, il mondo avvicinato.',
    ],
    [
        'Ora cambia invece il fotogramma.',
        'Avvita quello stesso obiettivo da cinquanta millimetri a una fotocamera con un sensore più piccolo.',
        "Nulla nell'obiettivo è cambiato — la sua lunghezza focale è ancora cinquanta, incisa e onesta — ma il fotogramma più piccolo cattura solo il centro dell'immagine che l'obiettivo proietta, così il campo visivo si restringe, e l'obiettivo si comporta come farebbe un settantacinque sulla fotocamera grande.",
        "I fotografi chiamano la conversione fattore di ritaglio, e citano una lunghezza focale equivalente così che il campo visivo sopravviva alla traduzione tra formati.",
        'Fallo al contrario e lo stesso campo visivo su un sensore piccolo richiede un obiettivo più corto — ecco perché gli obiettivi dei telefoni misurano pochi millimetri e vedono comunque largo, e perché il telefono è pubblicizzato con il suo equivalente: un ventiquattro il cui vetro misura davvero una manciata di millimetri.',
        "Fallo di nuovo nell'altra direzione, su un fotogramma più grande del pieno formato, e lo stesso cinquanta si allarga in un obiettivo da paesaggio.",
        'Il vetro non cambia mai; la compagnia che frequenta, sì.',
        'Questa è la lezione che il barilotto non ti racconta mai: la lunghezza focale è una lunghezza, non una vista.',
        'La vista è ciò che la lunghezza fa a un particolare fotogramma.',
        "Il prossimo episodio chiede cosa succede quando l'obiettivo piega alcuni raggi, e alcuni colori, più fedelmente di altri — il bellissimo fallimento chiamato aberrazione.",
    ],
]


PT_BR = [
    [
        'Agora a parceria.',
        'Atrás da lente fica um quadro de algum tamanho — um sensor, uma folha de filme — e o campo de visão, o ângulo do mundo que cabe dentro desse quadro, é definido por dois números juntos: a distância focal e o tamanho do quadro.',
        'A geometria cabe em uma linha: com o mesmo quadro, uma distância focal mais longa captura uma fatia mais estreita do mundo; uma mais curta, uma fatia mais larga.',
        'Números, na familiar câmera de quadro inteiro — um quadro de trinta e seis milímetros de largura: uma lente de cinquenta milímetros abrange cerca de quarenta graus através do quadro.',
        'Uma vinte e quatro abrange mais de setenta.',
        'Uma oitenta e cinco, o clássico do retratista, abrange cerca de vinte e quatro.',
        'Uma duzentos comprime a vista para cerca de dez.',
        'A mesma câmera, o mesmo sensor o tempo todo — a lente sozinha decide quanto da cena é convidado a entrar.',
        'Na ficha técnica de uma lente, esse mesmo ângulo tem outro nome: o ângulo de visão, citado na diagonal, na horizontal e na vertical.',
        'Os fotógrafos nomeiam os territórios, por convenção: trinta e cinco milímetros e menos é território grande-angular; em torno de cinquenta é normal, a vista que parece simplesmente olhar; e oitenta e cinco em diante é teleobjetiva, o mundo aproximado.',
    ],
    [
        'Agora mude o quadro, em vez disso.',
        'Acople essa mesma lente de cinquenta milímetros a uma câmera com um sensor menor.',
        'Nada na lente mudou — sua distância focal continua cinquenta, gravada e honesta — mas o quadro menor captura apenas o meio da imagem que a lente projeta, então o campo de visão se estreita, e a lente se comporta como uma setenta e cinco se comportaria na câmera grande.',
        'Os fotógrafos chamam a conversão de fator de corte, e citam uma distância focal equivalente para que o campo de visão sobreviva à tradução entre formatos.',
        'Faça o contrário e o mesmo campo de visão em um sensor pequeno exige uma lente mais curta — é por isso que as lentes de celular medem poucos milímetros e ainda enxergam amplo, e por isso o celular é anunciado pelo seu equivalente: uma vinte e quatro cujo vidro mede de verdade um punhado de milímetros.',
        'Faça de novo na outra direção, para um quadro maior que o quadro inteiro, e a mesma cinquenta se amplia em uma lente de paisagem.',
        'O vidro nunca muda; a companhia que ele mantém, sim.',
        'Esta é a lição que o corpo nunca conta: distância focal é um comprimento, não uma vista.',
        'A vista é o que o comprimento faz com um quadro específico.',
        'O próximo episódio pergunta o que acontece quando a lente desvia alguns raios, e algumas cores, com mais fidelidade do que outros — a bela falha chamada aberração.',
    ],
]


PT_PT = [
    [
        'Agora a parceria.',
        'Atrás da objetiva fica um quadro de algum tamanho — um sensor, uma folha de película — e o campo de visão, o ângulo do mundo que cabe dentro desse quadro, é definido por dois números em conjunto: a distância focal e o tamanho do quadro.',
        'A geometria cabe numa linha: com o mesmo quadro, uma distância focal mais longa capta uma fatia mais estreita do mundo; uma mais curta, uma fatia mais larga.',
        'Números, na familiar câmara de formato integral — um quadro com trinta e seis milímetros de largura: uma objetiva de cinquenta milímetros abrange cerca de quarenta graus através do quadro.',
        'Uma vinte e quatro abrange mais de setenta.',
        'Uma oitenta e cinco, o clássico do retratista, abrange cerca de vinte e quatro.',
        'Uma duzentos comprime a vista para cerca de dez.',
        'A mesma câmara, o mesmo sensor durante todo o tempo — a objetiva sozinha decide quanto da cena é convidado a entrar.',
        'Na ficha técnica de uma objetiva, esse mesmo ângulo tem outro nome: o ângulo de visão, indicado na diagonal, na horizontal e na vertical.',
        'Os fotógrafos dão nome aos territórios, por convenção: trinta e cinco milímetros e menos é território de grande angular; em torno de cinquenta é normal, a vista que parece simplesmente olhar; e oitenta e cinco em diante é teleobjetiva, o mundo aproximado.',
    ],
    [
        'Agora mude o quadro, em vez disso.',
        'Acople essa mesma objetiva de cinquenta milímetros a uma câmara com um sensor mais pequeno.',
        'Nada na objetiva mudou — a sua distância focal continua a ser cinquenta, gravada e honesta — mas o quadro mais pequeno capta apenas o meio da imagem que a objetiva projeta, por isso o campo de visão estreita, e a objetiva comporta-se como uma setenta e cinco se comportaria na câmara grande.',
        'Os fotógrafos chamam à conversão fator de corte, e citam uma distância focal equivalente para que o campo de visão sobreviva à tradução entre formatos.',
        'Faça o contrário e o mesmo campo de visão num sensor pequeno exige uma objetiva mais curta — é por isso que as objetivas dos telemóveis medem poucos milímetros e mesmo assim veem em grande angular, e por isso o telemóvel é anunciado pelo seu equivalente: uma vinte e quatro cujo vidro mede verdadeiramente um punhado de milímetros.',
        'Faça de novo na outra direção, para um quadro maior do que o formato integral, e a mesma cinquenta alarga-se numa objetiva de paisagem.',
        'O vidro nunca muda; a companhia que mantém, sim.',
        'Esta é a lição que o corpo nunca lhe conta: a distância focal é um comprimento, não uma vista.',
        'A vista é o que o comprimento faz a um quadro específico.',
        'O próximo episódio pergunta o que acontece quando a objetiva desvia alguns raios, e algumas cores, com mais fidelidade do que outros — a bela falha chamada aberração.',
    ],
]


ZH = [
    [
        '现在说伙伴关系。',
        '镜头后面是一个某种尺寸的画框——传感器、一张胶片——而视场，也就是能装进这个画框的世界角度，由两个数字共同决定：焦距和画框的尺寸。',
        '几何关系一句话就能说清：在同一个画框上，较长的焦距捕捉世界中较窄的一片；较短的，则捕捉较宽的一片。',
        '来看数字，在熟悉的全画幅相机上——画框宽三十六毫米：一支五十毫米镜头横跨画框涵盖大约四十度。',
        '一支二十四毫米镜头涵盖七十多度。',
        '一支八十五毫米镜头，也就是人像摄影师的经典选择，涵盖大约二十四度。',
        '一支二百毫米镜头把视野压缩到大约十度。',
        '自始至终是同一台相机、同一个传感器——仅由镜头决定场景有多少被邀请进来。',
        '在镜头的规格表中，同一个角度还有另一个名字：视角，分为对角线、水平和垂直三种。',
        '摄影师按惯例为这些领域命名：三十五毫米及更短是广角领域；五十毫米左右是标准，视野感觉就像单纯地观看；而八十五毫米及更长是长焦，把世界拉近。',
    ],
    [
        '现在改为改变画框。',
        '把同一支五十毫米镜头装到一台传感器更小的相机上。',
        '镜头没有任何改变——它的焦距仍然是五十，刻着且诚实——但较小的画框只捕捉镜头投射图像的中间部分，所以视场变窄，这支镜头表现得就像大相机上一支七十五毫米镜头那样。',
        '摄影师把这种换算称为裁切系数，并给出等效焦距，以便视场在不同画幅之间的转换中得以保留。',
        '反过来，在小传感器上获得相同的视场需要更短的镜头——这就是为什么手机镜头只有几毫米却仍能看得很广，也为什么手机以其等效焦距来宣传：一支二十四毫米镜头，其玻璃实际上只有几毫米。',
        '再反过来，装到比全画幅更大的画框上，同一支五十毫米镜头会变宽，成为一支风景镜头。',
        '玻璃从不改变；改变的是它所陪伴的对象。',
        '这是镜筒从不告诉你的教训：焦距是一个长度，而不是一个视野。',
        '视野是这个长度对某个特定画框所产生的结果。',
        '下一集将探讨当镜头弯折某些光线和某些颜色时比其他更忠实会发生什么——那个美丽的失败，叫做像差。',
    ],
]


PA = [
    [
        'ਹੁਣ ਸਾਂਝੇਦਾਰੀ।',
        'ਲੈਂਜ਼ ਦੇ ਪਿੱਛੇ ਕਿਸੇ ਆਕਾਰ ਦਾ ਇੱਕ ਫਰੇਮ ਹੁੰਦਾ ਹੈ — ਇੱਕ ਸੈਂਸਰ, ਫਿਲਮ ਦੀ ਇੱਕ ਸ਼ੀਟ — ਅਤੇ ਦ੍ਰਿਸ਼ ਖੇਤਰ, ਦੁਨੀਆ ਦਾ ਉਹ ਕੋਣ ਜੋ ਉਸ ਫਰੇਮ ਵਿੱਚ ਸਮਾਉਂਦਾ ਹੈ, ਦੋ ਨੰਬਰਾਂ ਦੁਆਰਾ ਇਕੱਠੇ ਤੈਅ ਹੁੰਦਾ ਹੈ: ਫੋਕਲ ਲੰਬਾਈ, ਅਤੇ ਫਰੇਮ ਦਾ ਆਕਾਰ।',
        'ਜਿਓਮੈਟਰੀ ਇੱਕ ਲਾਈਨ ਲੰਬੀ ਹੈ: ਉਸੇ ਫਰੇਮ ਦੇ ਮੁਕਾਬਲੇ, ਲੰਬੀ ਫੋਕਲ ਲੰਬਾਈ ਦੁਨੀਆ ਦਾ ਸੰਕੁਚਿਤ ਟੁਕੜਾ ਫੜਦੀ ਹੈ; ਛੋਟੀ ਇੱਕ, ਵਿਸ਼ਾਲ ਟੁਕੜਾ।',
        'ਨੰਬਰ, ਜਾਣੇ-ਪਛਾਣੇ ਫੁੱਲ-ਫਰੇਮ ਕੈਮਰੇ ਉੱਤੇ — ਇੱਕ ਫਰੇਮ ਛੱਤੀ ਮਿਲੀਮੀਟਰ ਚੌੜਾ: ਇੱਕ ਪੰਜਾਹ ਮਿਲੀਮੀਟਰ ਲੈਂਜ਼ ਫਰੇਮ ਦੇ ਆਰ-ਪਾਰ ਲਗਭਗ ਚਾਲੀ ਡਿਗਰੀ ਲੈਂਦਾ ਹੈ।',
        'ਇੱਕ ਚੌਵੀ ਸੱਤਰ ਤੋਂ ਵੱਧ ਲੈਂਦਾ ਹੈ।',
        'ਇੱਕ ਪਚਾਸੀ, ਪੋਰਟਰੇਟ ਬਣਾਉਣ ਵਾਲੇ ਦਾ ਕਲਾਸਿਕ, ਲਗਭਗ ਚੌਵੀ ਲੈਂਦਾ ਹੈ।',
        'ਇੱਕ ਦੋ ਸੌ ਦ੍ਰਿਸ਼ ਨੂੰ ਲਗਭਗ ਦਸ ਤੱਕ ਨਿਚੋੜ ਦਿੰਦਾ ਹੈ।',
        'ਉਹੀ ਕੈਮਰਾ, ਉਹੀ ਸੈਂਸਰ ਸਾਰੇ ਸਮੇਂ — ਲੈਂਜ਼ ਇਕੱਲਾ ਫੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ ਦ੍ਰਿਸ਼ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਅੰਦਰ ਸੱਦਿਆ ਜਾਂਦਾ ਹੈ।',
        'ਲੈਂਜ਼ ਦੀ ਡਾਟਾਸ਼ੀਟ ਵਿੱਚ, ਉਹੀ ਕੋਣ ਇੱਕ ਹੋਰ ਨਾਮ ਨਾਲ ਆਉਂਦਾ ਹੈ: ਦ੍ਰਿਸ਼ ਕੋਣ, ਜੋ ਤਿਰਛਾ, ਖਿਤਿਜੀ ਅਤੇ ਲੰਬਕਾਰੀ — ਤਿੰਨ ਤਰ੍ਹਾਂ ਦੱਸਿਆ ਜਾਂਦਾ ਹੈ।',
        'ਫੋਟੋਗ੍ਰਾਫਰ ਖੇਤਰਾਂ ਦੇ ਨਾਮ ਰੱਖਦੇ ਹਨ, ਰਿਵਾਜ ਅਨੁਸਾਰ: ਪੈਂਤੀ ਮਿਲੀਮੀਟਰ ਅਤੇ ਇਸ ਤੋਂ ਛੋਟਾ ਵਾਈਡ-ਐਂਗਲ ਇਲਾਕਾ ਹੈ; ਲਗਭਗ ਪੰਜਾਹ ਸਧਾਰਨ ਹੈ, ਉਹ ਦ੍ਰਿਸ਼ ਜੋ ਸਿਰਫ਼ ਦੇਖਣ ਵਰਗਾ ਲੱਗਦਾ ਹੈ; ਅਤੇ ਪਚਾਸੀ ਅਤੇ ਇਸ ਤੋਂ ਅੱਗੇ ਟੈਲੀਫੋਟੋ ਹੈ, ਦੁਨੀਆ ਨੇੜੇ ਖਿੱਚੀ ਹੋਈ।',
    ],
    [
        'ਹੁਣ ਇਸ ਦੀ ਬਜਾਏ ਫਰੇਮ ਬਦਲੋ।',
        'ਉਸੇ ਪੰਜਾਹ ਮਿਲੀਮੀਟਰ ਲੈਂਜ਼ ਨੂੰ ਛੋਟੇ ਸੈਂਸਰ ਵਾਲੇ ਕੈਮਰੇ ਉੱਤੇ ਲਗਾਓ।',
        'ਲੈਂਜ਼ ਬਾਰੇ ਕੁਝ ਨਹੀਂ ਬਦਲਿਆ — ਇਸ ਦੀ ਫੋਕਲ ਲੰਬਾਈ ਅਜੇ ਵੀ ਪੰਜਾਹ ਹੈ, ਉੱਕਰੀ ਹੋਈ ਅਤੇ ਇਮਾਨਦਾਰ — ਪਰ ਛੋਟਾ ਫਰੇਮ ਲੈਂਜ਼ ਦੁਆਰਾ ਸੁੱਟੀ ਗਈ ਤਸਵੀਰ ਦਾ ਸਿਰਫ਼ ਵਿਚਕਾਰਲਾ ਹਿੱਸਾ ਫੜਦਾ ਹੈ, ਇਸ ਲਈ ਦ੍ਰਿਸ਼ ਖੇਤਰ ਸੰਕੁਚਿਤ ਹੋ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਲੈਂਜ਼ ਇਸ ਤਰ੍ਹਾਂ ਵਿਵਹਾਰ ਕਰਦਾ ਹੈ ਜਿਵੇਂ ਵੱਡੇ ਕੈਮਰੇ ਉੱਤੇ ਇੱਕ ਪੰਝੱਤਰ ਕਰਦਾ।',
        'ਫੋਟੋਗ੍ਰਾਫਰ ਇਸ ਤਬਦੀਲੀ ਨੂੰ ਕ੍ਰੌਪ ਫੈਕਟਰ ਕਹਿੰਦੇ ਹਨ, ਅਤੇ ਇੱਕ ਬਰਾਬਰ ਦੀ ਫੋਕਲ ਲੰਬਾਈ ਦੱਸਦੇ ਹਨ ਤਾਂ ਜੋ ਦ੍ਰਿਸ਼ ਖੇਤਰ ਫਾਰਮੈਟਾਂ ਵਿਚਕਾਰ ਅਨੁਵਾਦ ਵਿੱਚ ਬਚਿਆ ਰਹੇ।',
        'ਇਸ ਨੂੰ ਦੂਜੇ ਪਾਸੇ ਚਲਾਓ ਅਤੇ ਛੋਟੇ ਸੈਂਸਰ ਉੱਤੇ ਉਹੀ ਦ੍ਰਿਸ਼ ਖੇਤਰ ਛੋਟੇ ਲੈਂਜ਼ ਦੀ ਮੰਗ ਕਰਦਾ ਹੈ — ਇਸੇ ਲਈ ਫੋਨ ਦੇ ਲੈਂਜ਼ ਕੁਝ ਮਿਲੀਮੀਟਰ ਮਾਪਦੇ ਹਨ ਅਤੇ ਫਿਰ ਵੀ ਵਿਸ਼ਾਲ ਦੇਖਦੇ ਹਨ, ਅਤੇ ਇਸੇ ਲਈ ਫੋਨ ਦਾ ਇਸ਼ਤਿਹਾਰ ਇਸ ਦੇ ਬਰਾਬਰ ਦੁਆਰਾ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ: ਇੱਕ ਚੌਵੀ ਜਿਸ ਦਾ ਸ਼ੀਸ਼ਾ ਸੱਚਮੁੱਚ ਮੁੱਠੀ ਭਰ ਮਿਲੀਮੀਟਰ ਮਾਪਦਾ ਹੈ।',
        'ਇਸ ਨੂੰ ਫਿਰ ਦੂਜੀ ਦਿਸ਼ਾ ਵਿੱਚ ਚਲਾਓ, ਫੁੱਲ ਫਰੇਮ ਤੋਂ ਵੱਡੇ ਫਰੇਮ ਉੱਤੇ, ਅਤੇ ਉਹੀ ਪੰਜਾਹ ਇੱਕ ਲੈਂਡਸਕੇਪ ਲੈਂਜ਼ ਵਿੱਚ ਵਿਸ਼ਾਲ ਹੋ ਜਾਂਦਾ ਹੈ।',
        'ਸ਼ੀਸ਼ਾ ਕਦੇ ਨਹੀਂ ਬਦਲਦਾ; ਜਿਸ ਸੰਗਤ ਵਿੱਚ ਇਹ ਰਹਿੰਦਾ ਹੈ, ਉਹ ਬਦਲਦੀ ਹੈ।',
        'ਇਹ ਉਹ ਸਬਕ ਹੈ ਜੋ ਬੈਰਲ ਤੁਹਾਨੂੰ ਕਦੇ ਨਹੀਂ ਦੱਸਦਾ: ਫੋਕਲ ਲੰਬਾਈ ਇੱਕ ਲੰਬਾਈ ਹੈ, ਦ੍ਰਿਸ਼ ਨਹੀਂ।',
        'ਦ੍ਰਿਸ਼ ਉਹ ਹੈ ਜੋ ਲੰਬਾਈ ਕਿਸੇ ਖਾਸ ਫਰੇਮ ਨਾਲ ਕਰਦੀ ਹੈ।',
        'ਅਗਲਾ ਐਪੀਸੋਡ ਪੁੱਛਦਾ ਹੈ ਕਿ ਕੀ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਲੈਂਜ਼ ਕੁਝ ਕਿਰਨਾਂ, ਅਤੇ ਕੁਝ ਰੰਗਾਂ ਨੂੰ, ਦੂਜਿਆਂ ਨਾਲੋਂ ਵਧੇਰੇ ਵਫ਼ਾਦਾਰੀ ਨਾਲ ਮੋੜਦਾ ਹੈ — ਉਹ ਸੁੰਦਰ ਅਸਫਲਤਾ ਜਿਸ ਨੂੰ ਅਬੈਰੇਸ਼ਨ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।',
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
        with open(os.path.join(SUBS, f"angle-of-view.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "angle-of-view.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Focal Length Plus Format Makes the Field of View', 2: 'Same Lens, Different Character'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Field of View? ({NAMES[lang]})",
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
