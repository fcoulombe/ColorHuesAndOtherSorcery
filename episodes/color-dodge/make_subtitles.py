"""Subtitles for the Color Dodge episode — What is Color Dodge?

Created Dec 30, 2026, with the episode (Ep140 of the 172-episode
order). Eight languages: the English track plus sentence-aligned
translations in French, Spanish, Italian, Brazilian Portuguese,
European Portuguese, Chinese and Punjabi (one label per language,
Portuguese split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers). The European Portuguese table is written independently
(European constructions and vocabulary), not derived from the
Brazilian one.

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/color-dodge.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/color-dodge.en.studio.srt (English, pre-shifted by
the card, for YouTube Studio upload), and the translated script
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


# Color Dodge (Ep140) subtitle translations — sentence-aligned
# to the English beats (4/9/4/6). Machine drafts for owner review.
FR = [["Le verbe de chambre noire est venu d'abord : esquiver un tirage, c'était retenir la lumière de l'agrandisseur loin d'une région — moins d'exposition, une tache de papier plus claire.", 'Color dodge garde le verbe et lui donne une arithmétique.', "Il éclaircit l'arrière-plan pour refléter la couleur posée dessus, et plus cette couleur supérieure est lumineuse, plus l'esquive est profonde.", 'Là où dissolve choisissait et darken comparait, dodge calcule — et son calcul a une falaise, le miroir de celle de color burn.'], ["Voici la formule, telle que la spécification du web l'écrit.", "Divisez l'arrière-plan par un moins la couleur supérieure — le complément de la couleur supérieure — et serrez à un tout ce qui déborde.", 'La division est le moteur.', "Divisez par un complément proche de un — une couleur supérieure proche du noir — et l'arrière-plan survit presque intact.", "Divisez par un demi, et l'arrière-plan double.", "Divisez par un complément proche de zéro, et le quotient explose ; le serrage l'attrape, et le pixel atterrit exactement sur le blanc.", 'La spécification épingle les deux bouts par décret.', "Une couleur supérieure blanche divise par zéro elle-même : du blanc, sur n'importe quel arrière-plan sauf le noir.", "Et un arrière-plan noir est vérifié d'abord, et reste noir si fort qu'on le divise — zéro divisé par n'importe quoi fait zéro."], ["La propre description d'Adobe dit que dodge fonctionne en diminuant le contraste entre les deux couleurs, et la division montre pourquoi.", "Les canaux se divisent indépendamment, donc un calque supérieur coloré esquive chaque canal par un facteur différent : les teintes biaisent en s'éclaircissant, la saturation s'écoule, et les hautes lumières s'écrasent sur un plafond de blanc pur, leur détail divisé au loin.", "C'est color burn exécuté sur les négatifs — la même formule, vue dans un miroir de calques inversés — et il hérite du tempérament de burn : théâtral, avec pertes, et prompt à serrer.", "Les éditeurs y recourent pour blanchir les cieux, souffler la lumière, et simuler l'éblouissement d'un film surexposé."], ['Chaque étape de cette formule suppose tranquillement que les nombres vivent entre zéro et un.', 'Le complément — un moins la couleur supérieure — est le signe : dans des données HDR linéaires, une couleur supérieure peut valoir dix, ou mille ; son prétendu complément devient négatif, et la division cesse complètement de signifier esquiver.', 'Donc le mode reste là où il est né, dans le monde encodé de zéro à un.', 'Photoshop ne propose pas color dodge dans son mode trente-deux bits, et là où le web fusionne en CSS, il fusionne des valeurs encodées — le seul monde où la formule est chez elle.', "Ensuite, l'atlas cesse encore de juger les canaux un à la fois, et pèse la couleur entière — cette fois vers la lumière.", 'Lighter color.']]
ES = [['El verbo del cuarto oscuro vino primero: esquivar una copia era retener la luz de la ampliadora lejos de una región — menos exposición, una mancha de papel más clara.', 'Color dodge conserva el verbo y le da aritmética.', 'Aclara el fondo para reflejar el color puesto encima, y cuanto más luminoso es ese color superior, más profunda es la esquiva.', 'Donde dissolve elegía y darken comparaba, dodge calcula — y su cálculo tiene un acantilado, el espejo del de color burn.'], ['Aquí está la fórmula, tal como la escribe la especificación de la web.', 'Divide el fondo por uno menos el color superior — el complemento del color superior — y sujeta a uno todo lo que desborde.', 'La división es el motor.', 'Divide por un complemento cercano a uno — un color superior cercano al negro — y el fondo sobrevive casi intacto.', 'Divide por un medio, y el fondo se duplica.', 'Divide por un complemento cercano a cero, y el cociente explota; la sujeción lo atrapa, y el píxel aterriza exactamente en el blanco.', 'La especificación fija ambos extremos por decreto.', 'Un color superior blanco divide por cero en sí mismo: blanco, sobre cualquier fondo menos el negro.', 'Y un fondo negro se comprueba primero, y sigue negro por mucho que se divida: cero dividido por cualquier cosa es cero.'], ['La propia descripción de Adobe dice que dodge funciona disminuyendo el contraste entre los dos colores, y la división muestra por qué.', 'Los canales se dividen independientemente, así que una capa superior coloreada esquiva cada canal por un factor distinto: los tonos se sesgan al aclararse, la saturación se drena, y las luces altas se aplastan contra un techo de blanco puro, con su detalle dividido hasta perderse.', 'Es color burn ejecutado sobre los negativos — la misma fórmula, vista en un espejo de capas invertidas — y hereda el temperamento de burn: teatral, con pérdidas, y rápido para recortar.', 'Los editores recurren a él para blanquear cielos, quemar la luz y fingir el resplandor de la película sobreexpuesta.'], ['Cada paso de esa fórmula supone en silencio que los números viven entre cero y uno.', 'El complemento — uno menos el color superior — es la señal: en datos HDR lineales un color superior puede ser diez, o mil; su supuesto complemento se vuelve negativo, y la división deja de significar esquivar por completo.', 'Así que el modo se queda donde nació, en el mundo codificado de cero a uno.', 'Photoshop no ofrece color dodge en su modo de treinta y dos bits, y donde la web mezcla en CSS, mezcla valores codificados: el único mundo donde la fórmula está en casa.', 'A continuación, el atlas deja otra vez de juzgar los canales de uno en uno, y pesa el color entero — esta vez hacia la luz.', 'Lighter color.']]
IT = [["Il verbo della camera oscura è venuto prima: schivare una stampa significava trattenere la luce dell'ingranditore lontano da una regione — meno esposizione, una macchia di carta più chiara.", "Color dodge conserva il verbo e gli dà un'aritmetica.", 'Schiarisce lo sfondo per riflettere il colore steso sopra, e più quel colore superiore è luminoso, più profonda è la schivata.', 'Dove dissolve sceglieva e darken confrontava, dodge calcola — e il suo calcolo ha una scogliera, lo specchio di quella di color burn.'], ['Ecco la formula, come la scrive la specifica del web.', 'Dividi lo sfondo per uno meno il colore superiore — il complemento del colore superiore — e serra a uno tutto ciò che trabocca.', 'La divisione è il motore.', 'Dividi per un complemento vicino a uno — un colore superiore vicino al nero — e lo sfondo sopravvive quasi intatto.', 'Dividi per un mezzo, e lo sfondo raddoppia.', 'Dividi per un complemento vicino a zero, e il quoziente esplode; il serraggio lo cattura, e il pixel atterra esattamente sul bianco.', 'La specifica fissa entrambi gli estremi per decreto.', 'Un colore superiore bianco divide per zero in sé: bianco, su qualsiasi sfondo tranne il nero.', 'E uno sfondo nero viene controllato per primo, e resta nero per quanto lo si divida: zero diviso per qualsiasi cosa è zero.'], ['La stessa descrizione di Adobe dice che dodge funziona diminuendo il contrasto tra i due colori, e la divisione mostra perché.', 'I canali si dividono indipendentemente, quindi un livello superiore colorato schiva ogni canale per un fattore diverso: le tinte si inclinano mentre si schiariscono, la saturazione si drena, e le alte luci si schiacciano su un soffitto di bianco puro, con il loro dettaglio diviso via.', 'È color burn eseguito sui negativi — la stessa formula, vista in uno specchio di livelli invertiti — ed eredita il temperamento di burn: teatrale, con perdite, e svelto a serrare.', 'Gli editor vi ricorrono per sbiancare i cieli, bruciare la luce e fingere il bagliore della pellicola sovraesposta.'], ['Ogni passo di quella formula suppone in silenzio che i numeri vivano tra zero e uno.', "Il complemento — uno meno il colore superiore — è l'indizio: nei dati HDR lineari un colore superiore può essere dieci, o mille; il suo cosiddetto complemento diventa negativo, e la divisione smette del tutto di significare schivare.", 'Quindi il metodo resta dove è nato, nel mondo codificato da zero a uno.', "Photoshop non offre color dodge nel suo modo a trentadue bit, e dove il web fonde in CSS, fonde valori codificati: l'unico mondo in cui la formula è a casa.", "Poi, l'atlante smette di nuovo di giudicare i canali uno alla volta, e pesa il colore intero — questa volta verso la luce.", 'Lighter color.']]
PT_BR = [['O verbo da câmara escura veio primeiro: esquivar uma cópia era segurar a luz do ampliador longe de uma região — menos exposição, um trecho de papel mais claro.', 'Color dodge mantém o verbo e lhe dá aritmética.', 'Ele clareia o fundo para refletir a cor colocada por cima, e quanto mais luminosa essa cor superior, mais profunda a esquiva.', 'Onde o dissolve escolhia e o darken comparava, o dodge calcula — e seu cálculo tem um penhasco, o espelho do penhasco do color burn.'], ['Aqui está a fórmula, como a especificação da web a escreve.', 'Divida o fundo por um menos a cor superior — o complemento da cor superior — e prenda em um tudo o que transbordar.', 'A divisão é o motor.', 'Divida por um complemento perto de um — uma cor superior perto do preto — e o fundo sobrevive quase intacto.', 'Divida por um meio, e o fundo dobra.', 'Divida por um complemento perto de zero, e o quociente explode; a prensa o captura, e o pixel pousa exatamente no branco.', 'A especificação fixa as duas pontas por decreto.', 'Uma cor superior branca divide por zero ela mesma: branco, sobre qualquer fundo, menos o preto.', 'E um fundo preto é verificado primeiro, e continua preto por mais que seja dividido — zero dividido por qualquer coisa é zero.'], ['A própria descrição da Adobe diz que o dodge funciona diminuindo o contraste entre as duas cores, e a divisão mostra por quê.', 'Os canais se dividem independentemente, então uma camada superior colorida esquiva cada canal por um fator diferente: os tons se inclinam ao clarear, a saturação drena, e os realces se esmagam contra um teto de branco puro, com o detalhe dividido para longe.', 'É o color burn executado nos negativos — a mesma fórmula, vista num espelho de camadas invertidas — e ele herda o temperamento do burn: teatral, com perdas, e rápido para cortar.', 'Os editores recorrem a ele para branquear céus, estourar a luz e fingir o brilho do filme superexposto.'], ['Cada passo dessa fórmula supõe silenciosamente que os números vivem entre zero e um.', 'O complemento — um menos a cor superior — é o sinal: em dados HDR lineares, uma cor superior pode ser dez, ou mil; seu suposto complemento fica negativo, e a divisão para de significar esquiva por completo.', 'Então o modo fica onde nasceu, no mundo codificado de zero a um.', 'O Photoshop não oferece color dodge em seu modo de trinta e dois bits, e onde a web mistura em CSS, mistura valores codificados — o único mundo onde a fórmula está em casa.', 'A seguir, o atlas para de novo de julgar os canais um de cada vez, e pesa a cor inteira — desta vez em direção à luz.', 'Lighter color.']]
PT_PT = [['O verbo da câmara escura veio primeiro: esquivar uma cópia era reter a luz do ampliador longe de uma região — menos exposição, um pedaço de papel mais claro.', 'Color dodge guarda o verbo e dá-lhe aritmética.', 'Clareia o fundo para reflectir a cor posta por cima, e quanto mais luminosa essa cor superior, mais profunda a esquiva.', 'Onde o dissolve escolhia e o darken comparava, o dodge calcula — e o seu cálculo tem um penhasco, o espelho do penhasco do color burn.'], ['Aqui está a fórmula, tal como a especificação da web a escreve.', 'Divida-se o fundo por um menos a cor superior — o complemento da cor superior — e prenda-se em um tudo o que transbordar.', 'A divisão é o motor.', 'Divida-se por um complemento perto de um — uma cor superior perto do preto — e o fundo sobrevive quase intacto.', 'Divida-se por um meio, e o fundo duplica.', 'Divida-se por um complemento perto de zero, e o quociente explode; a prensa apanha-o, e o pixel aterra exactamente no branco.', 'A especificação fixa as duas pontas por decreto.', 'Uma cor superior branca divide por zero ela própria: branco, sobre qualquer fundo excepto o preto.', 'E um fundo preto é verificado primeiro, e fica preto por mais que seja dividido — zero a dividir por qualquer coisa é zero.'], ['A própria descrição da Adobe diz que o dodge funciona ao diminuir o contraste entre as duas cores, e a divisão mostra porquê.', 'Os canais dividem-se independentemente, pelo que uma camada superior colorida esquiva cada canal por um factor diferente: os tons inclinam-se ao clarear, a saturação drena-se, e os realces esmagam-se contra um tecto de branco puro, com o detalhe dividido para longe.', 'É o color burn executado nos negativos — a mesma fórmula, vista num espelho de camadas invertidas — e herda o temperamento do burn: teatral, com perdas, e rápido a cortar.', 'Os editores recorrem a ele para branquear céus, estourar a luz e fingir o brilho do filme sobre-exposto.'], ['Cada passo dessa fórmula supõe silenciosamente que os números vivem entre zero e um.', 'O complemento — um menos a cor superior — é o sinal: em dados HDR lineares, uma cor superior pode ser dez, ou mil; o seu alegado complemento torna-se negativo, e a divisão deixa por completo de significar esquiva.', 'Por isso o modo fica onde nasceu, no mundo codificado de zero a um.', 'O Photoshop não oferece color dodge no seu modo de trinta e dois bits, e onde a web mistura em CSS, mistura valores codificados — o único mundo onde a fórmula está em casa.', 'A seguir, o atlas deixa outra vez de julgar os canais um a um, e pesa a cor inteira — desta vez em direcção à luz.', 'Lighter color.']]
ZH = [['暗房的动词先来：对一张照片进行减淡，就是把放大机的光从某个区域挡开——曝光更少，一块更浅的相纸。', 'Color dodge 保留了这个动词，并赋予它算术。', '它把背景提亮，以反映铺在上面的颜色，而顶层颜色越亮，减淡就越深。', 'Dissolve 负责选择、darken 负责比较的地方，dodge 负责计算——而它的计算里有一道悬崖，是 color burn 那道悬崖的镜像。'], ['这是公式，照网络规范的写法。', '用背景除以一减去顶层颜色——顶层颜色的补数——并把溢出的部分钳制到一。', '除法是引擎。', '除以一个接近一的补数——顶层颜色接近黑色——背景几乎原封不动地存活。', '除以二分之一，背景翻倍。', '除以一个接近零的补数，商就会爆炸；钳制把它接住，像素恰好落在白色上。', '规范以法令的形式钉死了两端。', '白色的顶层颜色本身除以零：白色，在除黑色以外的任何背景之上。', '而黑色的背景先被检查，无论怎么除都保持黑色——零除以任何数都是零。'], ['Adobe 自己的描述说，dodge 通过降低两种颜色之间的对比度来工作，而除法说明了原因。', '各个通道独立相除，所以彩色的顶层会以不同的因子减淡每个通道：色调在变亮时倾斜，饱和度流失，高光被压到纯白的天花板上，细节被除法带走。', '这是在负片上运行的 color burn——同一个公式，在倒置图层的镜子里看到——它继承了 burn 的脾气：戏剧性、有损耗、而且很快钳制。', '编辑们用它来漂白天空、爆掉光线、伪造过度曝光胶片的眩光。'], ['那个公式的每一步都悄悄假设数字生活在零和一之间。', '补数——一减去顶层颜色——就是破绽：在线性 HDR 数据中，顶层颜色可以是十，或一千；它所谓的补数变成负数，除法就完全不再意味着减淡。', '所以这个模式留在它诞生的地方，编码的零到一世界里。', 'Photoshop 在其三十二位模式中不提供 color dodge，而网络在 CSS 中混合时，混合的是编码值——公式唯一自在的世界。', '接下来，这个图集再次停止逐通道评判，转而称量整个颜色——这一次朝向光。', 'Lighter color。']]
PA = [['ਡਾਰਕਰੂਮ ਦੀ ਕਿਰਿਆ ਪਹਿਲਾਂ ਆਈ: ਇੱਕ ਪ੍ਰਿੰਟ ਨੂੰ ਡੌਜ ਕਰਨਾ ਮਤਲਬ ਐਨਲਾਰਜਰ ਦੀ ਰੋਸ਼ਨੀ ਨੂੰ ਇੱਕ ਖੇਤਰ ਤੋਂ ਰੋਕਣਾ ਸੀ — ਘੱਟ ਐਕਸਪੋਜ਼ਰ, ਕਾਗਜ਼ ਦਾ ਹਲਕਾ ਧੱਬਾ।', 'Color dodge ਕਿਰਿਆ ਨੂੰ ਰੱਖਦਾ ਹੈ ਅਤੇ ਇਸ ਨੂੰ ਅੰਕਗਣਿਤ ਦਿੰਦਾ ਹੈ।', 'ਇਹ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਚਮਕਾਉਂਦਾ ਹੈ ਤਾਂ ਜੋ ਉੱਪਰ ਰੱਖਿਆ ਰੰਗ ਪ੍ਰਤੀਬਿੰਬਤ ਹੋਵੇ, ਅਤੇ ਉਹ ਉੱਪਰਲਾ ਰੰਗ ਜਿੰਨਾ ਚਮਕਦਾਰ, ਡੌਜ ਉੰਨਾ ਡੂੰਘਾ।', 'ਜਿੱਥੇ dissolve ਚੁਣਦਾ ਸੀ ਅਤੇ darken ਤੁਲਨਾ ਕਰਦਾ ਸੀ, dodge ਗਣਨਾ ਕਰਦਾ ਹੈ — ਅਤੇ ਇਸ ਦੀ ਗਣਨਾ ਵਿੱਚ ਇੱਕ ਖੜ੍ਹੀ ਚਟਾਨ ਹੈ, color burn ਵਾਲੀ ਦੀ ਸ਼ੀਸ਼ਾ।'], ['ਇਹ ਰਿਹਾ ਫਾਰਮੂਲਾ, ਜਿਵੇਂ ਵੈੱਬ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਇਸ ਨੂੰ ਲਿਖਦੀ ਹੈ।', 'ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਇੱਕ ਘਟਾਓ ਉੱਪਰਲੇ ਰੰਗ ਨਾਲ ਭਾਗ ਦਿਓ — ਉੱਪਰਲੇ ਰੰਗ ਦਾ ਪੂਰਕ — ਅਤੇ ਜੋ ਵੀ ਓਵਰਫਲੋ ਹੋਵੇ ਉਸ ਨੂੰ ਇੱਕ ਤੇ ਕਲੈਂਪ ਕਰ ਦਿਓ।', 'ਭਾਗ ਹੀ ਇੰਜਣ ਹੈ।', 'ਇੱਕ ਦੇ ਨੇੜੇ ਪੂਰਕ ਨਾਲ ਭਾਗ ਦਿਓ — ਉੱਪਰਲਾ ਰੰਗ ਕਾਲੇ ਦੇ ਨੇੜੇ — ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਲਗਭਗ ਅਛੂਤਾ ਬਚ ਜਾਂਦਾ ਹੈ।', 'ਅੱਧੇ ਨਾਲ ਭਾਗ ਦਿਓ, ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਦੁੱਗਣਾ ਹੋ ਜਾਂਦਾ ਹੈ।', 'ਜ਼ੀਰੋ ਦੇ ਨੇੜੇ ਪੂਰਕ ਨਾਲ ਭਾਗ ਦਿਓ, ਅਤੇ ਭਾਗਫਲ ਫਟ ਜਾਂਦਾ ਹੈ; ਕਲੈਂਪ ਇਸ ਨੂੰ ਫੜਦਾ ਹੈ, ਅਤੇ ਪਿਕਸਲ ਬਿਲਕੁਲ ਚਿੱਟੇ ਤੇ ਉਤਰਦਾ ਹੈ।', 'ਵਿਸ਼ੇਸ਼ਤਾ ਦੋਵਾਂ ਸਿਰਿਆਂ ਨੂੰ ਹੁਕਮ ਨਾਲ ਪਿੰਨ ਕਰਦੀ ਹੈ।', 'ਇੱਕ ਚਿੱਟਾ ਉੱਪਰਲਾ ਰੰਗ ਆਪ ਹੀ ਜ਼ੀਰੋ ਨਾਲ ਭਾਗ ਦਿੰਦਾ ਹੈ: ਚਿੱਟਾ, ਕਾਲੇ ਤੋਂ ਬਿਨਾਂ ਕਿਸੇ ਵੀ ਬੈਕਡ੍ਰੌਪ ਉੱਤੇ।', 'ਅਤੇ ਇੱਕ ਕਾਲਾ ਬੈਕਡ੍ਰੌਪ ਪਹਿਲਾਂ ਜਾਂਚਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਜਿੰਨਾ ਮਰਜ਼ੀ ਭਾਗ ਦਿਓ ਕਾਲਾ ਰਹਿੰਦਾ ਹੈ — ਜ਼ੀਰੋ ਨੂੰ ਕਿਸੇ ਨਾਲ ਵੀ ਭਾਗ ਦਿਓ ਤਾਂ ਜ਼ੀਰੋ।'], ['Adobe ਦਾ ਆਪਣਾ ਵਰਣਨ ਕਹਿੰਦਾ ਹੈ ਕਿ dodge ਦੋਵਾਂ ਰੰਗਾਂ ਵਿਚਕਾਰ ਕੰਟ੍ਰਾਸਟ ਘਟਾ ਕੇ ਕੰਮ ਕਰਦਾ ਹੈ, ਅਤੇ ਭਾਗ ਦਿਖਾਉਂਦਾ ਹੈ ਕਿਉਂ।', 'ਚੈਨਲ ਸੁਤੰਤਰ ਤੌਰ ਤੇ ਭਾਗ ਹੁੰਦੇ ਹਨ, ਇਸ ਲਈ ਇੱਕ ਰੰਗੀਨ ਉੱਪਰਲੀ ਪਰਤ ਹਰ ਚੈਨਲ ਨੂੰ ਵੱਖਰੇ ਗੁਣਕ ਨਾਲ ਡੌਜ ਕਰਦੀ ਹੈ: ਰੰਗਤਾਂ ਚਮਕਣ ਨਾਲ ਝੁਕਦੀਆਂ ਹਨ, ਸੰਤ੍ਰਿਪਤਾ ਨਿਕਲ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਹਾਈਲਾਈਟਾਂ ਸ਼ੁੱਧ ਚਿੱਟੇ ਦੀ ਛੱਤ ਨਾਲ ਟਕਰਾ ਕੇ ਕੁਚਲੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਉਹਨਾਂ ਦਾ ਵੇਰਵਾ ਭਾਗ ਹੋ ਕੇ ਦੂਰ।', 'ਇਹ ਨੈਗੇਟਿਵਾਂ ਉੱਤੇ ਚਲਾਇਆ color burn ਹੈ — ਉਹੀ ਫਾਰਮੂਲਾ, ਉਲਟੀਆਂ ਪਰਤਾਂ ਦੇ ਸ਼ੀਸ਼ੇ ਵਿੱਚ ਵੇਖਿਆ — ਅਤੇ ਇਹ burn ਦਾ ਸੁਭਾਅ ਵਿਰਸੇ ਵਿੱਚ ਲੈਂਦਾ ਹੈ: ਨਾਟਕੀ, ਨੁਕਸਾਨ ਵਾਲਾ, ਅਤੇ ਕਲੈਂਪ ਕਰਨ ਵਿੱਚ ਤੇਜ਼।', 'ਸੰਪਾਦਕ ਇਸ ਨੂੰ ਅਸਮਾਨ ਚਿੱਟੇ ਕਰਨ, ਰੋਸ਼ਨੀ ਉਡਾਉਣ, ਅਤੇ ਜ਼ਿਆਦਾ ਐਕਸਪੋਜ਼ ਹੋਈ ਫਿਲਮ ਦੀ ਚਮਕ ਨਕਲੀ ਬਣਾਉਣ ਲਈ ਵਰਤਦੇ ਹਨ।'], ['ਉਸ ਫਾਰਮੂਲੇ ਦਾ ਹਰ ਕਦਮ ਚੁੱਪਚਾਪ ਮੰਨਦਾ ਹੈ ਕਿ ਸੰਖਿਆਵਾਂ ਜ਼ੀਰੋ ਅਤੇ ਇੱਕ ਵਿਚਕਾਰ ਰਹਿੰਦੀਆਂ ਹਨ।', 'ਪੂਰਕ — ਇੱਕ ਘਟਾਓ ਉੱਪਰਲਾ ਰੰਗ — ਹੀ ਸੰਕੇਤ ਹੈ: ਲੀਨੀਅਰ HDR ਡੇਟਾ ਵਿੱਚ ਉੱਪਰਲਾ ਰੰਗ ਦਸ ਹੋ ਸਕਦਾ ਹੈ, ਜਾਂ ਹਜ਼ਾਰ; ਇਸ ਦਾ ਅਖੌਤੀ ਪੂਰਕ ਨਕਾਰਾਤਮਕ ਹੋ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਭਾਗ ਦਾ ਮਤਲਬ ਡੌਜ ਰਹਿੰਦਾ ਹੀ ਨਹੀਂ।', 'ਇਸ ਲਈ ਮੋਡ ਉੱਥੇ ਹੀ ਰਹਿੰਦਾ ਹੈ ਜਿੱਥੇ ਇਹ ਜਨਮਿਆ ਸੀ, ਏਨਕੋਡ ਕੀਤੀ ਜ਼ੀਰੋ-ਤੋਂ-ਇੱਕ ਦੁਨੀਆ ਵਿੱਚ।', 'Photoshop ਆਪਣੇ ਬੱਤੀ-ਬਿਟ ਮੋਡ ਵਿੱਚ color dodge ਪੇਸ਼ ਨਹੀਂ ਕਰਦਾ, ਅਤੇ ਜਿੱਥੇ ਵੈੱਬ CSS ਵਿੱਚ ਮਿਲਾਉਂਦਾ ਹੈ, ਉਹ ਏਨਕੋਡ ਕੀਤੇ ਮੁੱਲ ਮਿਲਾਉਂਦਾ ਹੈ — ਇੱਕੋ ਦੁਨੀਆ ਜਿੱਥੇ ਫਾਰਮੂਲਾ ਘਰ ਵਰਗਾ ਹੈ।', 'ਅੱਗੇ, ਐਟਲਸ ਫਿਰ ਚੈਨਲਾਂ ਨੂੰ ਇੱਕ-ਇੱਕ ਕਰਕੇ ਜੱਜ ਕਰਨਾ ਬੰਦ ਕਰਦਾ ਹੈ, ਅਤੇ ਪੂਰੇ ਰੰਗ ਨੂੰ ਤੋਲਦਾ ਹੈ — ਇਸ ਵਾਰ ਰੋਸ਼ਨੀ ਵੱਲ।', 'Lighter color।']]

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
        with open(os.path.join(SUBS, f"color-dodge.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "color-dodge.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Dodging, From the Darkroom', 2: 'Divide by the Complement', 3: 'Quick to Clip at White', 4: 'Built for Zero to One'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Dissolve? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 30, 2026) — native-speaker review recommended before publishing.",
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
