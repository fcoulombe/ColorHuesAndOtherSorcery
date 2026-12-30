"""Subtitles for the Reflection episode — What is Reflection?

Re-cut Dec 26, 2026 (Light and Perception split, Package A):
beats 1-2 only (Ep31); the former beats 3-4 are now the Fresnel
Effect episode (Ep32). Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian,
Brazilian Portuguese, European Portuguese, Chinese and Punjabi
(one label per language, Portuguese split as the sole
exception — the series pattern). Translations are machine
drafts (see the script.<lang>.md headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/reflection.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/reflection.en.studio.srt (English, pre-shifted by the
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
        "Toute photographie commence par un rebond.",
        "Avant que la lumière atteigne un objectif, avant qu'elle atteigne votre œil, elle a frappé une surface et en est revenue — ce retour, c'est la réflexion, et c'est ainsi que le monde devient visible, tout simplement.",
        "Le rebond obéit à l'une des plus anciennes règles de l'optique, la loi de la réflexion : l'angle sous lequel la lumière arrive sur une surface égale l'angle sous lequel elle la quitte, tous deux mesurés depuis la normale, la ligne dressée perpendiculairement à la surface au point d'impact.",
        "Arrivez à trente degrés, repartez à trente degrés, de l'autre côté de la normale, les trois lignes dans un même plan.",
        "C'est toute la loi, et elle ne se brise jamais.",
        "Ce qui change d'une surface à l'autre, ce n'est pas l'angle — c'est la netteté du rebond.",
        "Sur une surface lisse à l'échelle de la lumière elle-même, chaque rayon respecte la loi en formation, et la lumière réfléchie conserve l'image avec laquelle elle est arrivée.",
        "C'est la réflexion spéculaire : le miroir, l'étang immobile, le capot poli d'une voiture.",
        "C'est la seule sorte de réflexion capable de former une image.",
    ],
    [
        "La plupart des surfaces ne sont pas lisses à cette échelle, et la plupart de ce que vous voyez arrive par la sorte désordonnée : la réflexion diffuse.",
        "Sur un non-métal, la lumière ne rebondit pas simplement sur le dessus.",
        "Une partie s'infiltre juste sous la surface, se cogne parmi les grains et les fibres microscopiques à l'intérieur du matériau, et ressort dans la direction que le hasard lui donne.",
        "La loi de la réflexion tient toujours à chaque facette microscopique — mais les facettes pointent dans tous les sens, alors la lumière qui revient part dans tous les sens aussi, et aucune image ne survit au voyage.",
        "Ce qui survit, c'est une information d'une autre sorte.",
        "Pendant son errance à l'intérieur du matériau, la lumière est absorbée en partie, et pas uniformément : les longueurs d'onde que le matériau boit restent absentes de ce qui ressort.",
        "Cette part manquante décide de la couleur de l'objet : la couleur que vous voyez est la part qui ressort.",
        "Un livre rouge est rouge parce que son rebond diffus renvoie la part rouge de la lumière et garde le reste.",
        "Les surfaces les plus simples répandent cette lumière parfaitement uniformément dans toutes les directions — l'idéal mat nommé d'après Lambert — et presque tout ce que vous avez jamais regardé, visages, pages, murs, est éclairé pour vous par ce rebond désordonné.",
    ],
]

ES = [
    [
        "Toda fotografía comienza con un rebote.",
        "Antes de que la luz llegue a un objetivo, antes de que llegue a tu ojo, ha golpeado una superficie y ha vuelto de ella: ese regreso es la reflexión, y es la manera en que el mundo se vuelve visible, sin más.",
        "El rebote obedece una de las reglas más antiguas de la óptica, la ley de la reflexión: el ángulo con el que la luz llega a una superficie es igual al ángulo con el que sale, ambos medidos desde la normal, la línea perpendicular a la superficie en el punto de impacto.",
        "Llega a treinta grados, sale a treinta grados, al otro lado de la normal, las tres líneas en un mismo plano.",
        "Esa es toda la ley, y nunca se rompe.",
        "Lo que cambia de una superficie a otra no es el ángulo: es lo ordenado que es el rebote.",
        "Sobre una superficie lisa a la escala de la propia luz, cada rayo mantiene la ley en formación, y la luz reflejada conserva la imagen con la que llegó.",
        "Eso es la reflexión especular: el espejo, el estanque quieto, el capó pulido de un coche.",
        "Es el único tipo de reflexión que puede formar una imagen.",
    ],
    [
        "La mayoría de las superficies no son lisas a esa escala, y la mayoría de lo que ves llega por el tipo desordenado: la reflexión difusa.",
        "En un no metal, la luz no simplemente rebota en la parte superior.",
        "Parte de ella se cuela justo bajo la superficie, rebota entre los granos y fibras microscópicos dentro del material, y vuelve a salir en la dirección que el azar le dé.",
        "La ley de la reflexión sigue cumpliéndose en cada faceta microscópica, pero las facetas apuntan en todas direcciones, así que la luz que regresa también va en todas direcciones, y ninguna imagen sobrevive al viaje.",
        "Lo que sobrevive es información de otro tipo.",
        "En su deambular dentro del material, la luz es absorbida en parte, y no de manera uniforme: las longitudes de onda que el material bebe quedan ausentes de lo que vuelve a salir.",
        "Esa parte que falta decide el color del objeto: el color que ves es la parte que logra salir.",
        "Un libro rojo es rojo porque su rebote difuso devuelve la parte roja de la luz y se queda con el resto.",
        "Las superficies más simples esparcen esta luz perfectamente uniforme en todas direcciones —el ideal mate que lleva el nombre de Lambert— y casi todo lo que has mirado alguna vez, rostros, páginas, paredes, está iluminado para ti por este rebote desordenado.",
    ],
]

IT = [
    [
        "Ogni fotografia comincia con un rimbalzo.",
        "Prima che la luce raggiunga un obiettivo, prima che raggiunga il tuo occhio, ha colpito una superficie ed è tornata indietro: quel ritorno è la riflessione, ed è il modo in cui il mondo diventa visibile, punto e basta.",
        "Il rimbalzo obbedisce a una delle regole più antiche dell'ottica, la legge della riflessione: l'angolo con cui la luce arriva su una superficie è uguale all'angolo con cui la lascia, entrambi misurati dalla normale, la linea perpendicolare alla superficie nel punto di impatto.",
        "Arriva a trenta gradi, riparte a trenta gradi, dall'altra parte della normale, tutte e tre le linee in un unico piano.",
        "Questa è tutta la legge, e non si infrange mai.",
        "Ciò che cambia da superficie a superficie non è l'angolo: è quanto è ordinato il rimbalzo.",
        "Su una superficie liscia alla scala della luce stessa, ogni raggio mantiene la legge in formazione, e la luce riflessa conserva l'immagine con cui è arrivata.",
        "Questa è la riflessione speculare: lo specchio, lo stagno immobile, il cofano lucido di un'auto.",
        "È l'unico tipo di riflessione in grado di formare un'immagine.",
    ],
    [
        "La maggior parte delle superfici non è liscia a quella scala, e la maggior parte di ciò che vedi arriva tramite il tipo disordinato: la riflessione diffusa.",
        "Su un non-metallo, la luce non rimbalza semplicemente sulla parte superiore.",
        "Una parte di essa scivola appena sotto la superficie, sbatte tra i grani e le fibre microscopiche dentro il materiale, e risale fuori in qualunque direzione il caso le conceda.",
        "La legge della riflessione vale ancora a ogni faccetta microscopica, ma le faccette puntano in ogni direzione, così anche la luce che ritorna va in ogni direzione, e nessuna immagine sopravvive al viaggio.",
        "Ciò che sopravvive è un'informazione di altro tipo.",
        "Nel suo vagare dentro il materiale, la luce viene in parte assorbita, e non in modo uniforme: le lunghezze d'onda che il materiale beve restano assenti da ciò che torna fuori.",
        "Quella parte mancante decide il colore dell'oggetto: il colore che vedi è la parte che riesce a tornare fuori.",
        "Un libro rosso è rosso perché il suo rimbalzo diffuso rimanda indietro la parte rossa della luce e trattiene il resto.",
        "Le superfici più semplici spargono questa luce in modo perfettamente uniforme in tutte le direzioni — l'ideale opaco che porta il nome di Lambert — e quasi tutto ciò che hai mai guardato, volti, pagine, pareti, è illuminato per te da questo rimbalzo disordinato.",
    ],
]

PT_BR = [
    [
        "Toda fotografia começa com um ricochete.",
        "Antes de a luz chegar a uma lente, antes de chegar ao seu olho, ela atingiu uma superfície e voltou dela — esse retorno é a reflexão, e é assim que o mundo se torna visível, sem mais.",
        "O ricochete obedece a uma das regras mais antigas da óptica, a lei da reflexão: o ângulo com que a luz chega a uma superfície é igual ao ângulo com que ela sai, ambos medidos a partir da normal, a linha perpendicular à superfície no ponto de impacto.",
        "Chega a trinta graus, sai a trinta graus, do outro lado da normal, as três linhas em um único plano.",
        "Essa é a lei inteira, e ela nunca se quebra.",
        "O que muda de superfície para superfície não é o ângulo — é o quanto o ricochete é organizado.",
        "Sobre uma superfície lisa na escala da própria luz, cada raio mantém a lei em formação, e a luz refletida preserva a imagem com que chegou.",
        "Isso é a reflexão especular: o espelho, o lago parado, o capô polido de um carro.",
        "É o único tipo de reflexão que pode formar uma imagem.",
    ],
    [
        "A maioria das superfícies não é lisa nessa escala, e a maior parte do que você vê chega pelo tipo desorganizado: a reflexão difusa.",
        "Em um não metal, a luz não simplesmente ricocheteia no topo.",
        "Parte dela desliza logo abaixo da superfície, chacoalha entre os grãos e fibras microscópicos dentro do material e volta a sair na direção que o acaso lhe der.",
        "A lei da reflexão continua valendo em cada faceta microscópica — mas as facetas apontam para todos os lados, então a luz que retorna também vai para todos os lados, e nenhuma imagem sobrevive à viagem.",
        "O que sobrevive é informação de outro tipo.",
        "Em sua peregrinação dentro do material, a luz é parcialmente absorvida, e não por igual: os comprimentos de onda que o material bebe ficam faltando no que volta a sair.",
        "Essa parcela que falta decide a cor do objeto: a cor que você vê é a parcela que consegue sair.",
        "Um livro vermelho é vermelho porque seu ricochete difuso devolve a parte vermelha da luz e fica com o resto.",
        "As superfícies mais simples espalham essa luz perfeitamente por igual em todas as direções — o ideal fosco que leva o nome de Lambert — e quase tudo o que você já olhou, rostos, páginas, paredes, é iluminado para você por esse ricochete desorganizado.",
    ],
]

PT_PT = [
    [
        "Toda a fotografia começa com um ressalto.",
        "Antes de a luz chegar a uma objetiva, antes de chegar ao seu olho, ela atingiu uma superfície e voltou dela — esse retorno é a reflexão, e é assim que o mundo se torna visível, sem mais.",
        "O ressalto obedece a uma das regras mais antigas da ótica, a lei da reflexão: o ângulo com que a luz chega a uma superfície é igual ao ângulo com que ela sai, ambos medidos a partir da normal, a linha perpendicular à superfície no ponto de impacto.",
        "Chega a trinta graus, sai a trinta graus, do outro lado da normal, as três linhas num único plano.",
        "Essa é a lei inteira, e ela nunca se quebra.",
        "O que muda de superfície para superfície não é o ângulo — é o quanto o ressalto é organizado.",
        "Sobre uma superfície lisa à escala da própria luz, cada raio mantém a lei em formação, e a luz refletida preserva a imagem com que chegou.",
        "Isso é a reflexão especular: o espelho, o lago parado, o capô polido de um carro.",
        "É o único tipo de reflexão que pode formar uma imagem.",
    ],
    [
        "A maioria das superfícies não é lisa nessa escala, e a maior parte do que vê chega pelo tipo desorganizado: a reflexão difusa.",
        "Num não-metal, a luz não ressalta simplesmente no topo.",
        "Parte dela desliza logo abaixo da superfície, chocalha entre os grãos e fibras microscópicos dentro do material e volta a sair na direção que o acaso lhe der.",
        "A lei da reflexão continua a valer em cada faceta microscópica — mas as facetas apontam para todos os lados, logo a luz que regressa também vai para todos os lados, e nenhuma imagem sobrevive à viagem.",
        "O que sobrevive é informação de outro tipo.",
        "Na sua peregrinação dentro do material, a luz é parcialmente absorvida, e não por igual: os comprimentos de onda que o material bebe ficam em falta no que volta a sair.",
        "Essa parcela em falta decide a cor do objeto: a cor que vê é a parcela que consegue sair.",
        "Um livro vermelho é vermelho porque o seu ressalto difuso devolve a parte vermelha da luz e fica com o resto.",
        "As superfícies mais simples espalham esta luz perfeitamente por igual em todas as direções — o ideal mate que tem o nome de Lambert — e quase tudo o que já olhou, rostos, páginas, paredes, é iluminado para si por este ressalto desorganizado.",
    ],
]

ZH = [
    [
        "每一张照片都始于一次反弹。",
        "光在到达镜头之前，在到达你的眼睛之前，已经撞上一块表面并从它身上返回——这种返回就是反射，世界正是因此才变得可见。",
        "这种反弹服从光学中最古老的规则之一，反射定律：光到达表面的角度等于它离开的角度，两者都从法线量起，法线是在撞击点上与表面垂直的那条线。",
        "以三十度到达，以三十度离开，在法线的另一侧，三条线位于同一个平面内。",
        "这就是整条定律，而它从不失效。",
        "从一块表面到另一块表面，改变的不是角度——而是反弹的整齐程度。",
        "在一块在光本身的尺度上光滑的表面上，每条光线都列队遵守这条定律，反射光保留了它到来时携带的画面。",
        "这就是镜面反射：镜子、静止的池塘、汽车抛光的引擎盖。",
        "它是唯一能形成图像的反射。",
    ],
    [
        "大多数表面在那个尺度上并不光滑，你所看到的大部分东西都是经由那种不整齐的方式到达的：漫反射。",
        "在非金属上，光并不只是从顶部弹回。",
        "其中一部分滑到表面之下，在材料内部微观的颗粒和纤维之间乱撞，然后沿着偶然给它的任何方向爬出来。",
        "反射定律在每一个微观小面上仍然成立——但这些小面指向四面八方，所以返回的光也去往四面八方，没有图像能在这趟旅行中幸存。",
        "幸存下来的是另一种信息。",
        "在材料内部的游荡中，光被部分吸收，而且吸收得并不均匀：材料喝掉的波长，在返回的光中就此缺失。",
        "那缺失的部分决定了物体的颜色：你看到的颜色，是成功返回的那一部分。",
        "一本红书之所以是红色，是因为它的漫反射把光的红色部分送回来，把其余的留了下来。",
        "最简单的表面把这种光完美均匀地散向所有方向——那个以朗伯命名的哑光理想——而你曾经看过的几乎一切，面孔、书页、墙壁，都是被这种不整齐的反弹为你照亮的。",
    ],
]

PA = [
    [
        "ਹਰ ਤਸਵੀਰ ਇੱਕ ਉਛਾਲ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ।",
        "ਰੋਸ਼ਨੀ ਕਿਸੇ ਲੈਂਜ਼ ਤੱਕ ਪਹੁੰਚਣ ਤੋਂ ਪਹਿਲਾਂ, ਤੁਹਾਡੀ ਅੱਖ ਤੱਕ ਪਹੁੰਚਣ ਤੋਂ ਪਹਿਲਾਂ, ਇਹ ਕਿਸੇ ਸਤਹ ਨਾਲ ਟਕਰਾ ਕੇ ਉਸ ਤੋਂ ਵਾਪਸ ਆ ਚੁੱਕੀ ਹੁੰਦੀ ਹੈ — ਇਹ ਵਾਪਸੀ ਹੀ ਪਰਾਵਰਤਨ ਹੈ, ਅਤੇ ਇਸੇ ਤਰ੍ਹਾਂ ਸੰਸਾਰ ਦਿਖਾਈ ਦੇਣ ਯੋਗ ਬਣਦਾ ਹੈ।",
        "ਇਹ ਉਛਾਲ ਪ੍ਰਕਾਸ਼ ਵਿਗਿਆਨ ਦੇ ਸਭ ਤੋਂ ਪੁਰਾਣੇ ਨਿਯਮਾਂ ਵਿੱਚੋਂ ਇੱਕ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ, ਪਰਾਵਰਤਨ ਦਾ ਨਿਯਮ: ਜਿਸ ਕੋਣ 'ਤੇ ਰੋਸ਼ਨੀ ਕਿਸੇ ਸਤਹ 'ਤੇ ਪਹੁੰਚਦੀ ਹੈ, ਉਹ ਉਸ ਕੋਣ ਦੇ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ ਜਿਸ 'ਤੇ ਇਹ ਉਸ ਨੂੰ ਛੱਡਦੀ ਹੈ, ਦੋਵੇਂ ਨਾਰਮਲ ਤੋਂ ਮਾਪੇ ਜਾਂਦੇ ਹਨ, ਉਹ ਲਕੀਰ ਜੋ ਟਕਰਾਉਣ ਵਾਲੇ ਬਿੰਦੂ 'ਤੇ ਸਤਹ ਦੇ ਲੰਬਵਤ ਖੜ੍ਹੀ ਹੁੰਦੀ ਹੈ।",
        "ਤੀਹ ਡਿਗਰੀ 'ਤੇ ਪਹੁੰਚੋ, ਤੀਹ ਡਿਗਰੀ 'ਤੇ ਨਿਕਲੋ, ਨਾਰਮਲ ਦੇ ਦੂਜੇ ਪਾਸੇ, ਤਿੰਨੋਂ ਲਕੀਰਾਂ ਇੱਕੋ ਤਲ ਵਿੱਚ।",
        "ਇਹੀ ਸਾਰਾ ਨਿਯਮ ਹੈ, ਅਤੇ ਇਹ ਕਦੇ ਨਹੀਂ ਟੁੱਟਦਾ।",
        "ਇੱਕ ਸਤਹ ਤੋਂ ਦੂਜੀ ਸਤਹ ਤੱਕ ਜੋ ਬਦਲਦਾ ਹੈ ਉਹ ਕੋਣ ਨਹੀਂ ਹੈ — ਇਹ ਹੈ ਕਿ ਉਛਾਲ ਕਿੰਨਾ ਸੁਥਰਾ ਹੈ।",
        "ਖੁਦ ਰੋਸ਼ਨੀ ਦੇ ਪੈਮਾਨੇ 'ਤੇ ਮੁਲਾਇਮ ਸਤਹ ਤੋਂ, ਹਰ ਕਿਰਨ ਕਤਾਰ ਵਿੱਚ ਨਿਯਮ ਦੀ ਪਾਲਣਾ ਕਰਦੀ ਹੈ, ਅਤੇ ਪਰਾਵਰਤਿਤ ਰੋਸ਼ਨੀ ਉਸ ਤਸਵੀਰ ਨੂੰ ਸੰਭਾਲਦੀ ਹੈ ਜਿਸ ਨਾਲ ਇਹ ਆਈ ਸੀ।",
        "ਇਹੀ ਸਪੈਕਿਊਲਰ ਪਰਾਵਰਤਨ ਹੈ: ਸ਼ੀਸ਼ਾ, ਸ਼ਾਂਤ ਤਲਾਅ, ਕਾਰ ਦਾ ਪਾਲਿਸ਼ ਕੀਤਾ ਹੋਇਆ ਬੋਨਟ।",
        "ਇਹ ਪਰਾਵਰਤਨ ਦੀ ਇਕਲੌਤੀ ਕਿਸਮ ਹੈ ਜੋ ਕੋਈ ਤਸਵੀਰ ਬਣਾ ਸਕਦੀ ਹੈ।",
    ],
    [
        "ਜ਼ਿਆਦਾਤਰ ਸਤਹਾਂ ਉਸ ਪੈਮਾਨੇ 'ਤੇ ਮੁਲਾਇਮ ਨਹੀਂ ਹੁੰਦੀਆਂ, ਅਤੇ ਜੋ ਕੁਝ ਵੀ ਤੁਸੀਂ ਵੇਖਦੇ ਹੋ ਉਸ ਦਾ ਜ਼ਿਆਦਾਤਰ ਹਿੱਸਾ ਬੇਤਰਤੀਬ ਕਿਸਮ ਰਾਹੀਂ ਆਉਂਦਾ ਹੈ: ਵਿਸਰਿਤ ਪਰਾਵਰਤਨ।",
        "ਕਿਸੇ ਗੈਰ-ਧਾਤ 'ਤੇ, ਰੋਸ਼ਨੀ ਸਿਰਫ਼ ਉੱਪਰੋਂ ਵਾਪਸ ਨਹੀਂ ਉਛਲਦੀ।",
        "ਇਸ ਦਾ ਕੁਝ ਹਿੱਸਾ ਸਤਹ ਦੇ ਠੀਕ ਹੇਠਾਂ ਖਿਸਕ ਜਾਂਦਾ ਹੈ, ਸਮੱਗਰੀ ਦੇ ਅੰਦਰ ਸੂਖਮ ਦਾਣਿਆਂ ਅਤੇ ਰੇਸ਼ਿਆਂ ਵਿੱਚ ਟਕਰਾਉਂਦਾ ਫਿਰਦਾ ਹੈ, ਅਤੇ ਜਿਸ ਵੀ ਦਿਸ਼ਾ ਵਿੱਚ ਮੌਕਾ ਇਸ ਨੂੰ ਦਿੰਦਾ ਹੈ ਉਸ ਵਿੱਚ ਵਾਪਸ ਬਾਹਰ ਆ ਜਾਂਦਾ ਹੈ।",
        "ਪਰਾਵਰਤਨ ਦਾ ਨਿਯਮ ਹਰ ਸੂਖਮ ਪਹਿਲੂ 'ਤੇ ਅਜੇ ਵੀ ਲਾਗੂ ਹੁੰਦਾ ਹੈ — ਪਰ ਪਹਿਲੂ ਹਰ ਪਾਸੇ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੇ ਹਨ, ਇਸ ਲਈ ਵਾਪਸ ਆਉਣ ਵਾਲੀ ਰੋਸ਼ਨੀ ਵੀ ਹਰ ਪਾਸੇ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਕੋਈ ਤਸਵੀਰ ਇਸ ਸਫ਼ਰ ਵਿੱਚ ਨਹੀਂ ਬਚਦੀ।",
        "ਜੋ ਬਚਦਾ ਹੈ ਉਹ ਇੱਕ ਵੱਖਰੀ ਕਿਸਮ ਦੀ ਜਾਣਕਾਰੀ ਹੈ।",
        "ਸਮੱਗਰੀ ਦੇ ਅੰਦਰ ਆਪਣੀ ਭਟਕਣ ਦੌਰਾਨ, ਰੋਸ਼ਨੀ ਅੰਸ਼ਕ ਤੌਰ 'ਤੇ ਸੋਖੀ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਬਰਾਬਰ ਨਹੀਂ: ਜਿਹੜੀਆਂ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਸਮੱਗਰੀ ਪੀ ਜਾਂਦੀ ਹੈ, ਉਹ ਵਾਪਸ ਆਉਣ ਵਾਲੀ ਰੋਸ਼ਨੀ ਵਿੱਚ ਗਾਇਬ ਰਹਿੰਦੀਆਂ ਹਨ।",
        "ਉਹ ਗਾਇਬ ਹਿੱਸਾ ਵਸਤੂ ਦੇ ਰੰਗ ਦਾ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ: ਜੋ ਰੰਗ ਤੁਸੀਂ ਵੇਖਦੇ ਹੋ, ਉਹ ਉਹ ਹਿੱਸਾ ਹੈ ਜੋ ਵਾਪਸ ਬਾਹਰ ਆਉਣ ਵਿੱਚ ਕਾਮਯਾਬ ਹੁੰਦਾ ਹੈ।",
        "ਇੱਕ ਲਾਲ ਕਿਤਾਬ ਲਾਲ ਹੈ ਕਿਉਂਕਿ ਇਸ ਦਾ ਵਿਸਰਿਤ ਉਛਾਲ ਰੋਸ਼ਨੀ ਦਾ ਲਾਲ ਹਿੱਸਾ ਵਾਪਸ ਭੇਜਦਾ ਹੈ ਅਤੇ ਬਾਕੀ ਆਪਣੇ ਕੋਲ ਰੱਖ ਲੈਂਦਾ ਹੈ।",
        "ਸਭ ਤੋਂ ਸਧਾਰਨ ਸਤਹਾਂ ਇਸ ਰੋਸ਼ਨੀ ਨੂੰ ਸਾਰੀਆਂ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬਰਾਬਰ ਫੈਲਾਉਂਦੀਆਂ ਹਨ — ਲੈਂਬਰਟ ਦੇ ਨਾਂ 'ਤੇ ਰੱਖਿਆ ਗਿਆ ਮੈਟ ਆਦਰਸ਼ — ਅਤੇ ਜੋ ਕੁਝ ਵੀ ਤੁਸੀਂ ਕਦੇ ਵੇਖਿਆ ਹੈ, ਚਿਹਰੇ, ਪੰਨੇ, ਕੰਧਾਂ, ਲਗਭਗ ਸਭ ਕੁਝ ਇਸੇ ਬੇਤਰਤੀਬ ਉਛਾਲ ਦੁਆਰਾ ਤੁਹਾਡੇ ਲਈ ਰੋਸ਼ਨ ਹੁੰਦਾ ਹੈ।",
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
        with open(os.path.join(SUBS, f"reflection.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "reflection.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Bounce, and Its One Law', 2: 'The Untidy Bounce That Shows Us Everything'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Reflection? ({NAMES[lang]})",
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
