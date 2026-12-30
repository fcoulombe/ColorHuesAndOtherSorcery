"""Subtitles for the Thin-Film Interference episode — What is Thin-Film Interference?

Created Dec 20, 2026, with the parent Interference episode;
split off Dec 26, 2026 (Light and Perception split, Ep38).
Beat 1 sentence 2 in every language names the Fresnel effect
instead of the former episode number, matching the seam-fixed
re-recorded take. Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/thin-film-interference.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/thin-film-interference.en.studio.srt (English, pre-shifted by the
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
        "Embauchez maintenant le même effet.",
        "L'effet Fresnel a laissé un problème sur la table : chaque surface de verre nue réfléchit environ quatre pour cent de la lumière, et un objectif zoom peut présenter une douzaine de surfaces — les réflexions se composent en perte de luminosité et en images fantômes.",
        "La solution est un film mince, conçu.",
        "Revêtez le verre d'une couche transparente exactement épaisse d'un quart de longueur d'onde, d'un matériau dont l'indice se situe entre celui de l'air et celui du verre.",
        "La lumière se réfléchit maintenant deux fois — sur l'avant du revêtement et sur le verre en dessous — et chaque réflexion inverse son onde, une crête revenant en creux, au contact du matériau le plus dense.",
        "Les inversions concordent, alors ce qui oppose les deux réflexions, c'est le trajet : l'aller-retour à l'intérieur du revêtement vaut exactement une demi-longueur d'onde, et les deux réflexions arrivent en opposition et s'annulent.",
        "La réflexion sur cette surface tombe de quatre pour cent à environ un.",
        "Le matériau de revêtement classique est le fluorure de magnésium, durable et proche de l'indice idéal ; empilez plusieurs couches accordées à différentes longueurs d'onde et l'annulation s'élargit jusqu'à ce que la surface ne réfléchisse presque rien — la faible floraison pourpre et verte que vous voyez en inclinant un bon objectif sous une lampe est le petit résidu qu'elle laisse derrière elle.",
        "La lumière que le revêtement sauve n'est pas détruite.",
        "Privée de sa réflexion, elle traverse : l'objectif est plus lumineux parce que ses surfaces ont appris à interférer.",
    ],
    [
        "La nature a trouvé le multicouche en premier.",
        "Le bleu d'un papillon Morpho est la couleur la plus célèbre de la famille de cet épisode, et il n'y a pas de bleu dedans.",
        "Réduisez une aile de Morpho en poudre et le bleu meurt avec le broyage — ce qui reste est de la chitine brun terne, le matériau réel de l'aile.",
        "Au microscope, les écailles de l'aile portent des crêtes empilées de minuscules tablettes de chitine séparées par de l'air, espacées d'environ cent quatre-vingts nanomètres — un escalier de films minces, chaque interface réfléchissant un peu, toute la pile conspirant pour renforcer une longueur d'onde et annuler le reste.",
        "La pile est un bien meilleur miroir qu'un seul film : elle peut retourner environ soixante-dix pour cent de la lumière bleue qui la frappe.",
        "Et parce que le renforcement dépend de l'angle, le bleu bouge quand vous bougez — l'iridescence, une couleur qui ne tient pas en place, la signature d'une couleur faite par la structure plutôt que par la matière.",
        "Les plumes de paon, les opales, les carapaces de scarabées font tourner la même machinerie dans des géométries différentes.",
        "Mettez ceci à côté de tout ce que la série a dit sur la couleur jusqu'ici : jusqu'à présent, la couleur venait de ce qu'un matériau est.",
        "L'interférence fait la couleur de la manière dont un matériau est arrangé — de distances, pas d'ingrédients.",
    ],
]

ES = [
    [
        "Ahora contrata el mismo efecto.",
        "El efecto Fresnel dejó un problema sobre la mesa: cada superficie de vidrio desnuda refleja alrededor del cuatro por ciento de la luz, y un objetivo zoom puede presentar una docena de superficies —las reflexiones se componen en pérdida de brillo e imágenes fantasma.",
        "La solución es una película fina, diseñada.",
        "Recubre el vidrio con una capa transparente de exactamente un cuarto de longitud de onda de espesor, de un material cuyo índice se sitúa entre el del aire y el del vidrio.",
        "La luz ahora se refleja dos veces —en el frente del recubrimiento y en el vidrio debajo— y cada reflexión invierte su onda, una cresta vuelve como valle, sobre el material más denso.",
        "Las inversiones coinciden, así que lo que opone a las dos es el viaje: el recorrido de ida y vuelta dentro del recubrimiento es exactamente media longitud de onda, y las reflexiones llegan opuestas y se cancelan.",
        "La reflexión de esa superficie cae del cuatro por ciento a aproximadamente uno.",
        "El material de recubrimiento clásico es el fluoruro de magnesio, duradero y cercano al índice ideal; apila varias capas sintonizadas a distintas longitudes de onda y la cancelación se ensancha hasta que la superficie apenas refleja nada —el tenue resplandor púrpura y verde que ves al inclinar un buen objetivo bajo una lámpara es el pequeño residuo que deja atrás.",
        "La luz que el recubrimiento salva no se destruye.",
        "Negada su reflexión, pasa a través: el objetivo es más brillante porque sus superficies han aprendido a interferir.",
    ],
    [
        "La naturaleza encontró primero la multicapa.",
        "El azul de una mariposa Morpho es el color más famoso de la familia de este episodio, y no hay azul en él.",
        "Muele un ala de Morpho hasta hacerla polvo y el azul muere con la molienda —lo que queda es quitina marrón apagada, el material real del ala.",
        "Bajo un microscopio, las escamas del ala llevan crestas apiladas con diminutas repisas de quitina separadas por aire, espaciadas unos ciento ochenta nanómetros —una escalera de películas finas, cada interfaz reflejando un poco, toda la pila conspirando para reforzar una longitud de onda y cancelar el resto.",
        "La pila es un espejo mucho mejor que una sola película: puede devolver alrededor del setenta por ciento de la luz azul que la golpea.",
        "Y como el refuerzo depende del ángulo, el azul se mueve cuando tú te mueves —iridiscencia, color que no se queda quieto, la firma de un color hecho por estructura en lugar de por materia.",
        "Las plumas de pavo real, los ópalos, los caparazones de escarabajo hacen funcionar la misma maquinaria en geometrías distintas.",
        "Pon esto junto a todo lo que la serie ha dicho sobre el color hasta ahora: hasta ahora, el color venía de lo que un material es.",
        "La interferencia hace el color de cómo está dispuesto un material —de distancias, no de ingredientes.",
    ],
]

IT = [
    [
        "Ora assumi lo stesso effetto.",
        "L'effetto Fresnel ha lasciato un problema sul tavolo: ogni superficie di vetro nuda riflette circa il quattro per cento della luce, e un obiettivo zoom può presentare una dozzina di superfici — le riflessioni si compongono in perdita di luminosità e immagini fantasma.",
        "La soluzione è una pellicola sottile, progettata.",
        "Rivesti il vetro con uno strato trasparente spesso esattamente un quarto di lunghezza d'onda, di un materiale il cui indice sta tra quello dell'aria e quello del vetro.",
        "La luce ora si riflette due volte — sul fronte del rivestimento e sul vetro sotto — e ogni riflessione capovolge la sua onda, una cresta torna come un ventre, sul materiale più denso.",
        "I capovolgimenti coincidono, quindi ciò che oppone le due è il viaggio: l'andata e ritorno dentro il rivestimento è esattamente mezza lunghezza d'onda, e le riflessioni arrivano in opposizione e si cancellano.",
        "La riflessione da quella superficie cade dal quattro per cento a circa uno.",
        "Il materiale di rivestimento classico è il fluoruro di magnesio, durevole e vicino all'indice ideale; impila diversi strati accordati a diverse lunghezze d'onda e la cancellazione si allarga finché la superficie non riflette quasi nulla — la debole fioritura viola e verde che vedi inclinando un buon obiettivo sotto una lampada è il piccolo residuo che lascia dietro di sé.",
        "La luce che il rivestimento salva non viene distrutta.",
        "Negatale la riflessione, passa attraverso: l'obiettivo è più luminoso perché le sue superfici hanno imparato a interferire.",
    ],
    [
        "La natura ha trovato il multistrato per prima.",
        "Il blu di una farfalla Morpho è il colore più famoso della famiglia di questo episodio, e non c'è blu in esso.",
        "Macina un'ala di Morpho fino a farne polvere e il blu muore con la macinazione — ciò che resta è chitina marrone spenta, il materiale reale dell'ala.",
        "Al microscopio, le scaglie dell'ala portano creste impilate con minuscole mensole di chitina separate da aria, distanziate di circa centottanta nanometri — una scala di pellicole sottili, ogni interfaccia che riflette un poco, l'intera pila che cospira per rinforzare una lunghezza d'onda e cancellare il resto.",
        "La pila è uno specchio molto migliore di una sola pellicola: può restituire circa il settanta per cento della luce blu che la colpisce.",
        "E poiché il rinforzo dipende dall'angolo, il blu si muove quando ti muovi — iridescenza, colore che non sta fermo, la firma di un colore fatto dalla struttura piuttosto che dalla materia.",
        "Piume di pavone, opali, gusci di scarabeo fanno girare la stessa macchina in geometrie diverse.",
        "Metti questo accanto a tutto ciò che la serie ha detto finora sul colore: finora, il colore veniva da ciò che un materiale è.",
        "L'interferenza fa il colore da come un materiale è disposto — da distanze, non da ingredienti.",
    ],
]

PT_BR = [
    [
        "Agora contrate o mesmo efeito.",
        "O efeito Fresnel deixou um problema sobre a mesa: cada superfície de vidro nua reflete cerca de quatro por cento da luz, e uma lente zoom pode apresentar uma dúzia de superfícies — as reflexões se compõem em perda de brilho e imagens fantasmas.",
        "A solução é uma película fina, projetada.",
        "Revista o vidro com uma camada transparente de exatamente um quarto de comprimento de onda de espessura, de um material cujo índice fica entre o do ar e o do vidro.",
        "A luz agora se reflete duas vezes — na frente do revestimento e no vidro abaixo — e cada reflexão inverte a sua onda, uma crista volta como um vale, no material mais denso.",
        "As inversões coincidem, então o que opõe as duas é o trajeto: a ida e volta dentro do revestimento é exatamente meio comprimento de onda, e as reflexões chegam em oposição e se cancelam.",
        "A reflexão daquela superfície cai de quatro por cento para cerca de um.",
        "O material de revestimento clássico é o fluoreto de magnésio, durável e próximo do índice ideal; empilhe várias camadas sintonizadas em comprimentos de onda diferentes e o cancelamento se alarga até a superfície refletir quase nada — o tênue florescimento roxo e verde que você vê ao inclinar uma boa lente sob uma lâmpada é o pequeno resíduo que ele deixa para trás.",
        "A luz que o revestimento salva não é destruída.",
        "Negada a sua reflexão, ela atravessa: a lente é mais brilhante porque suas superfícies foram ensinadas a interferir.",
    ],
    [
        "A natureza encontrou a multicamada primeiro.",
        "O azul de uma borboleta Morpho é a cor mais famosa da família deste episódio, e não há azul nele.",
        "Moa uma asa de Morpho até virar pó e o azul morre com a moagem — o que resta é quitina marrom fosca, o material real da asa.",
        "Sob um microscópio, as escamas da asa carregam cristas empilhadas com minúsculas prateleiras de quitina separadas por ar, espaçadas por cerca de cento e oitenta nanômetros — uma escada de películas finas, cada interface refletindo um pouco, a pilha inteira conspirando para reforçar um comprimento de onda e cancelar o resto.",
        "A pilha é um espelho muito melhor do que uma película só: pode devolver cerca de setenta por cento da luz azul que a atinge.",
        "E como o reforço depende do ângulo, o azul se move quando você se move — iridescência, cor que não fica parada, a assinatura de uma cor feita por estrutura em vez de por matéria.",
        "Penas de pavão, opalas, carapaças de besouro fazem a mesma maquinaria funcionar em geometrias diferentes.",
        "Ponha isso ao lado de tudo o que a série disse sobre cor até agora: até agora, a cor vinha do que um material é.",
        "A interferência faz a cor a partir de como um material está arranjado — de distâncias, não de ingredientes.",
    ],
]

PT_PT = [
    [
        "Agora contrate o mesmo efeito.",
        "O efeito Fresnel deixou um problema sobre a mesa: cada superfície de vidro nua reflete cerca de quatro por cento da luz, e uma objetiva zoom pode apresentar uma dúzia de superfícies — as reflexões compõem-se em perda de brilho e imagens fantasmas.",
        "A solução é uma película fina, projetada.",
        "Revista o vidro com uma camada transparente de exatamente um quarto de comprimento de onda de espessura, de um material cujo índice fica entre o do ar e o do vidro.",
        "A luz agora reflete-se duas vezes — na frente do revestimento e no vidro por baixo — e cada reflexão inverte a sua onda, uma crista regressa como um vale, no material mais denso.",
        "As inversões coincidem, pelo que o que opõe as duas é o percurso: a ida e volta dentro do revestimento é exatamente meio comprimento de onda, e as reflexões chegam em oposição e cancelam-se.",
        "A reflexão daquela superfície cai de quatro por cento para cerca de um.",
        "O material de revestimento clássico é o fluoreto de magnésio, durável e próximo do índice ideal; empilhe várias camadas sintonizadas em comprimentos de onda diferentes e o cancelamento alarga-se até a superfície refletir quase nada — o ténue florescimento roxo e verde que vê ao inclinar uma boa objetiva sob uma lâmpada é o pequeno resíduo que ele deixa para trás.",
        "A luz que o revestimento salva não é destruída.",
        "Negada a sua reflexão, ela atravessa: a objetiva é mais brilhante porque as suas superfícies foram ensinadas a interferir.",
    ],
    [
        "A natureza encontrou a multicamada primeiro.",
        "O azul de uma borboleta Morpho é a cor mais famosa da família deste episódio, e não há azul nele.",
        "Moa uma asa de Morpho até virar pó e o azul morre com a moagem — o que resta é quitina castanha fosca, o material real da asa.",
        "Sob um microscópio, as escamas da asa carregam cristas empilhadas com minúsculas prateleiras de quitina separadas por ar, espaçadas por cerca de cento e oitenta nanómetros — uma escada de películas finas, cada interface a refletir um pouco, a pilha inteira a conspirar para reforçar um comprimento de onda e cancelar o resto.",
        "A pilha é um espelho muito melhor do que uma película só: pode devolver cerca de setenta por cento da luz azul que a atinge.",
        "E como o reforço depende do ângulo, o azul move-se quando você se move — iridescência, cor que não fica parada, a assinatura de uma cor feita por estrutura em vez de por matéria.",
        "Penas de pavão, opalas, carapaças de besouro fazem a mesma maquinaria funcionar em geometrias diferentes.",
        "Ponha isto ao lado de tudo o que a série disse sobre cor até agora: até agora, a cor vinha do que um material é.",
        "A interferência faz a cor a partir de como um material está arranjado — de distâncias, não de ingredientes.",
    ],
]

ZH = [
    [
        "现在雇用同样的效应。",
        "菲涅耳效应在桌上留下了一个问题：每块裸玻璃表面反射约百分之四的光，而一支变焦镜头可能呈现十几个表面——反射复合起来成为亮度的损失和鬼影。",
        "解决办法是一层薄膜，经过设计的。",
        "给玻璃镀上一层透明层，厚度恰好是四分之一波长，材料折射率介于空气和玻璃之间。",
        "光现在反射两次——在镀膜的前面和下面的玻璃上——而每一次反射都把它的波翻转过来，在更密的材料上，波峰回来变成波谷。",
        "两次翻转相互匹配，所以使两者对立的是行程：四分之一波的往返恰好是半个波长，两次反射对立地到达并相互抵消。",
        "那块表面的反射从百分之四降到约百分之一。",
        "经典的镀膜材料是氟化镁，耐用且接近理想折射率；堆叠几层针对不同波长调谐的层，抵消便会拓宽，直到表面几乎不反射任何东西——你把一支好镜头在灯下倾斜时看到的淡淡的紫绿色晕光，就是它留下的小小残余。",
        "镀膜挽救的光并没有被摧毁。",
        "被拒绝反射后，它穿了过去：镜头更亮了，因为它的表面被教会了干涉。",
    ],
    [
        "大自然先发现了多层膜。",
        "闪蝶的蓝色是本集家族中最著名的颜色，而其中没有蓝色。",
        "把闪蝶的翅膀磨成粉末，蓝色随研磨而死——剩下的只是暗淡的棕色甲壳素，翅膀的实际材料。",
        "在显微镜下，翅膀的鳞片带有堆叠的脊，脊上有微小的甲壳素层板，与空气隔开，间距约一百八十纳米——一座薄膜的楼梯，每个界面反射一点，整个堆叠合谋增强一个波长并抵消其余的。",
        "这个堆叠是比单层膜好得多的镜子：它能返回击中它的约百分之七十的蓝光。",
        "而且因为增强取决于角度，蓝色随你的移动而移动——虹彩，一种坐不住的颜色，是由结构而非材料制成的颜色的标志。",
        "孔雀羽毛、蛋白石、甲虫壳以不同的几何运行同样的机械。",
        "把这一点放在本系列迄今为止关于颜色所说的一切旁边：到目前为止，颜色来自材料是什么。",
        "干涉从材料的排列方式制造颜色——来自距离，而不是成分。",
    ],
]

PA = [
    [
        "ਹੁਣ ਉਸੇ ਅਸਰ ਨੂੰ ਕਿਰਾਏ 'ਤੇ ਲਓ।",
        "ਫ੍ਰੈਸਨੇਲ ਪ੍ਰਭਾਵ ਨੇ ਮੇਜ਼ 'ਤੇ ਇੱਕ ਸਮੱਸਿਆ ਛੱਡੀ: ਹਰ ਨੰਗੀ ਸ਼ੀਸ਼ੇ ਦੀ ਸਤਹ ਰੋਸ਼ਨੀ ਦਾ ਲਗਭਗ ਚਾਰ ਪ੍ਰਤੀਸ਼ਤ ਪਰਾਵਰਤਿਤ ਕਰਦੀ ਹੈ, ਅਤੇ ਇੱਕ ਜ਼ੂਮ ਲੈਂਜ਼ ਇੱਕ ਦਰਜਨ ਸਤਹਾਂ ਪੇਸ਼ ਕਰ ਸਕਦਾ ਹੈ — ਪਰਾਵਰਤਨ ਚਮਕ ਦੇ ਨੁਕਸਾਨ ਅਤੇ ਭੂਤ ਤਸਵੀਰਾਂ ਵਿੱਚ ਮਿਲ ਜਾਂਦੇ ਹਨ।",
        "ਇਲਾਜ ਇੱਕ ਪਤਲੀ ਫਿਲਮ ਹੈ, ਇੰਜੀਨੀਅਰ ਕੀਤੀ ਹੋਈ।",
        "ਸ਼ੀਸ਼ੇ ਨੂੰ ਇੱਕ ਪਾਰਦਰਸ਼ੀ ਪਰਤ ਨਾਲ ਲੇਪੋ ਜੋ ਬਿਲਕੁਲ ਇੱਕ ਤਰੰਗ-ਲੰਬਾਈ ਦੇ ਇੱਕ ਚੌਥਾਈ ਮੋਟੀ ਹੋਵੇ, ਇੱਕ ਅਜਿਹੀ ਸਮੱਗਰੀ ਦੀ ਜਿਸ ਦਾ ਸੂਚਕਾਂਕ ਹਵਾ ਅਤੇ ਸ਼ੀਸ਼ੇ ਦੇ ਵਿਚਕਾਰ ਬੈਠਦਾ ਹੈ।",
        "ਰੋਸ਼ਨੀ ਹੁਣ ਦੋ ਵਾਰ ਪਰਾਵਰਤਿਤ ਹੁੰਦੀ ਹੈ — ਕੋਟਿੰਗ ਦੇ ਅਗਲੇ ਪਾਸੇ ਤੋਂ ਅਤੇ ਹੇਠਾਂ ਸ਼ੀਸ਼ੇ ਤੋਂ — ਅਤੇ ਹਰ ਪਰਾਵਰਤਨ ਆਪਣੀ ਤਰੰਗ ਨੂੰ ਪਲਟ ਦਿੰਦਾ ਹੈ, ਸੰਘਣੀ ਸਮੱਗਰੀ 'ਤੇ ਇੱਕ ਸਿਖਰ ਘਾਟੀ ਬਣ ਕੇ ਵਾਪਸ ਆਉਂਦਾ ਹੈ।",
        "ਪਲਟਣੀਆਂ ਮੇਲ ਖਾਂਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਜੋ ਦੋਵਾਂ ਨੂੰ ਵਿਰੋਧ ਵਿੱਚ ਲਿਆਉਂਦਾ ਹੈ ਉਹ ਸਫ਼ਰ ਹੈ: ਇੱਕ-ਚੌਥਾਈ-ਤਰੰਗ ਆਵਾਜਾਈ ਬਿਲਕੁਲ ਅੱਧੀ ਤਰੰਗ-ਲੰਬਾਈ ਹੈ, ਅਤੇ ਦੋਵੇਂ ਪਰਾਵਰਤਨ ਵਿਰੋਧ ਵਿੱਚ ਪਹੁੰਚਦੇ ਹਨ ਅਤੇ ਰੱਦ ਹੋ ਜਾਂਦੇ ਹਨ।",
        "ਉਸ ਸਤਹ ਤੋਂ ਪਰਾਵਰਤਨ ਚਾਰ ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਘਟ ਕੇ ਲਗਭਗ ਇੱਕ ਰਹਿ ਜਾਂਦਾ ਹੈ।",
        "ਕਲਾਸਿਕ ਕੋਟਿੰਗ ਸਮੱਗਰੀ ਮੈਗਨੀਸ਼ੀਅਮ ਫਲੋਰਾਈਡ ਹੈ, ਟਿਕਾਊ ਅਤੇ ਆਦਰਸ਼ ਸੂਚਕਾਂਕ ਦੇ ਨੇੜੇ; ਵੱਖ-ਵੱਖ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਲਈ ਟਿਊਨ ਕੀਤੀਆਂ ਕਈ ਪਰਤਾਂ ਨੂੰ ਸਟੈਕ ਕਰੋ ਅਤੇ ਰੱਦ ਕਰਨਾ ਚੌੜਾ ਹੋ ਜਾਂਦਾ ਹੈ ਜਦੋਂ ਤੱਕ ਸਤਹ ਲਗਭਗ ਕੁਝ ਵੀ ਪਰਾਵਰਤਿਤ ਨਹੀਂ ਕਰਦੀ — ਹਲਕੀ ਜਾਮਨੀ ਅਤੇ ਹਰੀ ਖਿੜ ਜੋ ਤੁਸੀਂ ਇੱਕ ਚੰਗੇ ਲੈਂਜ਼ ਨੂੰ ਲੈਂਪ ਹੇਠ ਝੁਕਾਉਂਦੇ ਸਮੇਂ ਵੇਖਦੇ ਹੋ ਉਹ ਛੋਟੀ ਜਿਹੀ ਰਹਿੰਦ-ਖੂੰਹਦ ਹੈ ਜੋ ਇਹ ਪਿੱਛੇ ਛੱਡਦੀ ਹੈ।",
        "ਕੋਟਿੰਗ ਜੋ ਰੋਸ਼ਨੀ ਬਚਾਉਂਦੀ ਹੈ ਉਹ ਨਸ਼ਟ ਨਹੀਂ ਹੁੰਦੀ।",
        "ਇਸ ਦੇ ਪਰਾਵਰਤਨ ਤੋਂ ਇਨਕਾਰ ਕੀਤੇ ਜਾਣ 'ਤੇ, ਇਹ ਅੰਦਰੋਂ ਲੰਘ ਜਾਂਦੀ ਹੈ: ਲੈਂਜ਼ ਵੱਧ ਚਮਕਦਾਰ ਹੈ ਕਿਉਂਕਿ ਇਸ ਦੀਆਂ ਸਤਹਾਂ ਨੂੰ ਦਖਲ ਦੇਣਾ ਸਿਖਾਇਆ ਗਿਆ ਹੈ।",
    ],
    [
        "ਕੁਦਰਤ ਨੇ ਮਲਟੀਲੇਅਰ ਪਹਿਲਾਂ ਲੱਭੀ।",
        "ਮੋਰਫੋ ਤਿਤਲੀ ਦਾ ਨੀਲਾ ਇਸ ਐਪੀਸੋਡ ਦੇ ਪਰਿਵਾਰ ਦਾ ਸਭ ਤੋਂ ਮਸ਼ਹੂਰ ਰੰਗ ਹੈ, ਅਤੇ ਇਸ ਵਿੱਚ ਕੋਈ ਨੀਲਾ ਨਹੀਂ ਹੈ।",
        "ਮੋਰਫੋ ਦੇ ਖੰਭ ਨੂੰ ਪੀਸ ਕੇ ਪਾਊਡਰ ਬਣਾਓ ਅਤੇ ਨੀਲਾ ਪੀਸਣ ਨਾਲ ਮਰ ਜਾਂਦਾ ਹੈ — ਜੋ ਬਚਦਾ ਹੈ ਉਹ ਸੁਸਤ ਭੂਰਾ ਕਾਈਟਿਨ ਹੈ, ਖੰਭ ਦੀ ਅਸਲ ਸਮੱਗਰੀ।",
        "ਮਾਈਕ੍ਰੋਸਕੋਪ ਹੇਠ, ਖੰਭ ਦੇ ਸਕੇਲਾਂ 'ਤੇ ਢੇਰੀਆਂ ਹਨ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਹਵਾ ਨਾਲ ਵੱਖ ਕੀਤੀਆਂ ਕਾਈਟਿਨ ਦੀਆਂ ਛੋਟੀਆਂ ਸ਼ੈਲਫਾਂ ਹਨ, ਲਗਭਗ ਇੱਕ ਸੌ ਅੱਸੀ ਨੈਨੋਮੀਟਰ ਦੀ ਦੂਰੀ 'ਤੇ — ਪਤਲੀਆਂ ਫਿਲਮਾਂ ਦੀ ਇੱਕ ਪੌੜੀ, ਹਰ ਇੰਟਰਫੇਸ ਥੋੜ੍ਹਾ ਜਿਹਾ ਪਰਾਵਰਤਿਤ ਕਰਦਾ ਹੋਇਆ, ਸਾਰਾ ਢੇਰ ਇੱਕ ਤਰੰਗ-ਲੰਬਾਈ ਨੂੰ ਮਜ਼ਬੂਤ ਕਰਨ ਅਤੇ ਬਾਕੀ ਨੂੰ ਰੱਦ ਕਰਨ ਦੀ ਸਾਜ਼ਿਸ਼ ਕਰਦਾ ਹੋਇਆ।",
        "ਢੇਰ ਇੱਕ ਫਿਲਮ ਨਾਲੋਂ ਕਿਤੇ ਵਧੀਆ ਸ਼ੀਸ਼ਾ ਹੈ: ਇਹ ਇਸ 'ਤੇ ਪੈਣ ਵਾਲੀ ਨੀਲੀ ਰੋਸ਼ਨੀ ਦਾ ਲਗਭਗ ਸੱਤਰ ਪ੍ਰਤੀਸ਼ਤ ਵਾਪਸ ਕਰ ਸਕਦਾ ਹੈ।",
        "ਅਤੇ ਕਿਉਂਕਿ ਮਜ਼ਬੂਤੀ ਕੋਣ 'ਤੇ ਨਿਰਭਰ ਕਰਦੀ ਹੈ, ਨੀਲਾ ਹਿੱਲਦਾ ਹੈ ਜਿਵੇਂ ਤੁਸੀਂ ਹਿੱਲਦੇ ਹੋ — ਇਰੀਡੈਸੈਂਸ, ਰੰਗ ਜੋ ਸਥਿਰ ਨਹੀਂ ਬੈਠਦਾ, ਉਸ ਰੰਗ ਦੀ ਨਿਸ਼ਾਨੀ ਜੋ ਸਮੱਗਰੀ ਦੀ ਬਜਾਏ ਬਣਤਰ ਦੁਆਰਾ ਬਣਿਆ ਹੈ।",
        "ਮੋਰ ਦੀਆਂ ਖੰਭਾਂ, ਓਪਲ, ਬੀਟਲ ਦੇ ਖੋਲ ਉਹੀ ਮਸ਼ੀਨਰੀ ਵੱਖ-ਵੱਖ ਜਿਓਮੈਟਰੀਆਂ ਵਿੱਚ ਚਲਾਉਂਦੇ ਹਨ।",
        "ਇਸ ਨੂੰ ਹੁਣ ਤੱਕ ਲੜੀ ਨੇ ਰੰਗ ਬਾਰੇ ਜੋ ਕੁਝ ਕਿਹਾ ਹੈ ਉਸ ਦੇ ਨਾਲ ਰੱਖੋ: ਹੁਣ ਤੱਕ, ਰੰਗ ਉਸ ਤੋਂ ਆਉਂਦਾ ਸੀ ਜੋ ਕੋਈ ਸਮੱਗਰੀ ਹੈ।",
        "ਦਖਲਅੰਦਾਜ਼ੀ ਰੰਗ ਇਸ ਤੋਂ ਬਣਾਉਂਦੀ ਹੈ ਕਿ ਸਮੱਗਰੀ ਕਿਵੇਂ ਵਿਵਸਥਿਤ ਹੈ — ਦੂਰੀਆਂ ਤੋਂ, ਸਮੱਗਰੀ ਤੋਂ ਨਹੀਂ।",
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
        with open(os.path.join(SUBS, f"thin-film-interference.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "thin-film-interference.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Coatings: Interference Hired to Undo Reflection',
              2: "Structural Color: The Butterfly's Stack of Films"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Iridescence? ({NAMES[lang]})",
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
