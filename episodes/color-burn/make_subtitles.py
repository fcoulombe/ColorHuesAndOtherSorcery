"""Subtitles for the Color Burn episode — What is Color Burn?

Created Dec 30, 2026, with the episode (Ep136 of the 172-episode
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

Outputs: subtitles/color-burn.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/color-burn.en.studio.srt (English, pre-shifted by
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


# Color Burn (Ep136) subtitle translations — sentence-aligned
# to the English beats (4/9/4/6). Machine drafts for owner review.
FR = [["Le verbe de la chambre noire est venu en premier : brûler un tirage, c'était donner à une région plus de lumière à travers l'agrandisseur — plus d'exposition, une tache de papier plus sombre.", "Color Burn garde le verbe et lui donne de l'arithmétique.", "Il assombrit l'arrière-plan pour refléter la couleur posée dessus, et plus cette couleur supérieure est sombre, plus la brûlure est profonde.", 'Là où Dissolve choisissait et Darken comparait, Burn calcule — et son calcul contient une falaise.'], ["Voici la formule, telle que la spécification du web l'écrit.", "Inversez l'arrière-plan.", 'Divisez par la couleur supérieure.', 'Inversez le résultat — en serrant tout ce qui déborde à un avant cette dernière étape.', 'La division est le moteur.', "Divisez par une valeur supérieure proche de un, et l'arrière-plan survit presque intact.", "Divisez par un demi, et l'arrière-plan inversé double — ce qui, après l'inversion finale, pousse l'arrière-plan durement vers le noir.", "Divisez par une valeur supérieure proche de zéro, et le quotient explose; le serrage l'attrape, et le pixel atterrit exactement sur le noir.", 'Une couleur supérieure noire divise par zéro elle-même — la spécification épingle cette extrémité par décret : peinture noire, résultat noir.'], ["La propre description d'Adobe dit que Burn fonctionne en augmentant le contraste entre les deux couleurs, et la division montre pourquoi.", "Les canaux se divisent indépendamment, donc un calque supérieur coloré brûle chaque canal par un facteur différent : les teintes se déforment en s'assombrissant, la saturation enfle, et les ombres s'écrasent sur un plancher de noir pur, leurs détails divisés jusqu'à disparaître.", "C'est Color Dodge exécuté sur les négatifs — la même formule, vue dans un miroir de calques inversés — et il hérite du tempérament de Dodge : théâtral, avec pertes, et prompt à écrêter.", "Les éditeurs y recourent pour approfondir les ciels, enrichir les ombres et simuler le poids d'un film sous-exposé."], ['Chaque étape de cette formule suppose discrètement que les nombres vivent entre zéro et un.', "L'inversion — un moins l'arrière-plan — est le signe : dans les données HDR linéaires, un arrière-plan peut valoir dix, ou mille; son prétendu inverse devient négatif, et la division cesse complètement de signifier brûler.", 'Donc le mode reste là où il est né, dans le monde encodé de zéro à un.', "Photoshop n'offre pas Color Burn dans son mode trente-deux bits, et là où le web mélange en CSS, il mélange des valeurs encodées — le seul monde où la formule est chez elle.", "Ensuite, un mode d'assombrissement qui garde la rancune mais remplace la division par une soustraction, et change exactement sa façon d'échouer.", 'Linear Burn.']]
ES = [['El verbo del cuarto oscuro vino primero: quemar una copia era darle a una región más luz a través de la ampliadora — más exposición, un parche de papel más oscuro.', 'Color Burn conserva el verbo y le da aritmética.', 'Oscurece el fondo para reflejar el color colocado encima, y cuanto más oscuro ese color superior, más profunda la quemadura.', 'Donde Dissolve elegía y Darken comparaba, Burn calcula — y su cálculo tiene un precipicio.'], ['Aquí está la fórmula, tal como la escribe la especificación de la web.', 'Invierte el fondo.', 'Divide por el color superior.', 'Invierte el resultado — limitando a uno todo lo que se desborde antes de ese último paso.', 'La división es el motor.', 'Divide por un valor superior cercano a uno, y el fondo sobrevive casi intacto.', 'Divide por un medio, y el fondo invertido se duplica — lo que, tras la inversión final, empuja el fondo con fuerza hacia el negro.', 'Divide por un valor superior cercano a cero, y el cociente explota; el límite lo atrapa, y el píxel aterriza exactamente en el negro.', 'Un color superior negro divide por cero en sí mismo — la especificación fija ese extremo por decreto: pintura negra, resultado negro.'], ['La propia descripción de Adobe dice que Burn funciona aumentando el contraste entre los dos colores, y la división muestra por qué.', 'Los canales se dividen independientemente, así que una capa superior coloreada quema cada canal por un factor distinto: los tonos se tuercen al oscurecerse, la saturación se hincha, y las sombras se aplastan contra un suelo de negro puro, con su detalle dividido hasta desaparecer.', 'Es Color Dodge ejecutado sobre los negativos — la misma fórmula, vista en un espejo de capas invertidas — y hereda el temperamento de Dodge: teatral, con pérdidas, y rápido para recortar.', 'Los editores lo usan para profundizar cielos, enriquecer sombras y fingir el peso de una película subexpuesta.'], ['Cada paso de esa fórmula asume en silencio que los números viven entre cero y uno.', 'La inversión — uno menos el fondo — es la pista: en datos HDR lineales un fondo puede ser diez, o mil; su supuesta inversa se vuelve negativa, y la división deja de significar quemar por completo.', 'Así que el modo se queda donde nació, en el mundo codificado de cero a uno.', 'Photoshop no ofrece Color Burn en su modo de treinta y dos bits, y donde la web mezcla en CSS, mezcla valores codificados — el único mundo donde la fórmula está en casa.', 'A continuación, un modo de oscurecimiento que mantiene el rencor pero cambia la división por una resta, y cambia exactamente cómo fracasa.', 'Linear Burn.']]
IT = [["Il verbo della camera oscura è venuto prima: bruciare una stampa era dare a una regione più luce attraverso l'ingranditore — più esposizione, una macchia di carta più scura.", "Color Burn mantiene il verbo e gli dà l'aritmetica.", 'Scurisce lo sfondo per riflettere il colore steso sopra, e più quel colore superiore è scuro, più profonda la bruciatura.', 'Dove Dissolve sceglieva e Darken confrontava, Burn calcola — e il suo calcolo ha un precipizio.'], ['Ecco la formula, come la scrive la specifica del web.', 'Inverti lo sfondo.', 'Dividi per il colore superiore.', "Inverti il risultato — serrando a uno tutto ciò che trabocca prima di quell'ultimo passo.", 'La divisione è il motore.', 'Dividi per un valore superiore vicino a uno, e lo sfondo sopravvive quasi intatto.', "Dividi per un mezzo, e lo sfondo invertito raddoppia — il che, dopo l'inversione finale, spinge lo sfondo duramente verso il nero.", 'Dividi per un valore superiore vicino a zero, e il quoziente esplode; il serraggio lo cattura, e il pixel atterra esattamente sul nero.', "Un colore superiore nero divide per zero da sé — la specifica fissa quell'estremo per decreto: pittura nera, risultato nero."], ['La stessa descrizione di Adobe dice che Burn funziona aumentando il contrasto tra i due colori, e la divisione mostra perché.', 'I canali si dividono indipendentemente, quindi un livello superiore colorato brucia ogni canale per un fattore diverso: le tinte si deformano mentre scuriscono, la saturazione si gonfia, e le ombre si schiacciano su un pavimento di nero puro, con i dettagli divisi fino a sparire.', 'È Color Dodge eseguito sui negativi — la stessa formula, vista in uno specchio di livelli invertiti — e eredita il temperamento di Dodge: teatrale, con perdite, e rapido a tagliare.', 'Gli editor lo usano per approfondire i cieli, arricchire le ombre e fingere il peso di una pellicola sottoesposta.'], ['Ogni passo di quella formula presume in silenzio che i numeri vivano tra zero e uno.', "L'inversione — uno meno lo sfondo — è l'indizio: nei dati HDR lineari uno sfondo può essere dieci, o mille; la sua cosiddetta inversa diventa negativa, e la divisione smette del tutto di significare bruciare.", 'Quindi il modo resta dove è nato, nel mondo codificato da zero a uno.', "Photoshop non offre Color Burn nella sua modalità a trentadue bit, e dove il web miscela in CSS, miscela valori codificati — l'unico mondo in cui la formula è a casa.", 'Poi, un modo di scurimento che mantiene il rancore ma sostituisce la divisione con una sottrazione, e cambia esattamente il modo in cui fallisce.', 'Linear Burn.']]
PT_BR = [['O verbo da câmara escura veio primeiro: queimar uma cópia era dar a uma região mais luz através do ampliador — mais exposição, uma mancha de papel mais escura.', 'Color Burn mantém o verbo e lhe dá aritmética.', 'Ele escurece o fundo para refletir a cor colocada sobre ele, e quanto mais escura essa cor superior, mais profunda a queimadura.', 'Onde Dissolve escolhia e Darken comparava, Burn calcula — e seu cálculo tem um precipício.'], ['Aqui está a fórmula, como a especificação da web a escreve.', 'Inverta o fundo.', 'Divida pela cor superior.', 'Inverta o resultado — limitando a um tudo o que transbordar antes desse último passo.', 'A divisão é o motor.', 'Divida por um valor superior próximo de um, e o fundo sobrevive quase intacto.', 'Divida por um meio, e o fundo invertido dobra — o que, após a inversão final, empurra o fundo com força para o preto.', 'Divida por um valor superior próximo de zero, e o quociente explode; o limite o segura, e o pixel pousa exatamente no preto.', 'Uma cor superior preta divide por zero ela mesma — a especificação fixa essa ponta por decreto: tinta preta, resultado preto.'], ['A própria descrição da Adobe diz que Burn funciona aumentando o contraste entre as duas cores, e a divisão mostra por quê.', 'Os canais se dividem independentemente, então uma camada superior colorida queima cada canal por um fator diferente: os tons se deformam ao escurecer, a saturação incha, e as sombras esmagam contra um piso de preto puro, com seus detalhes divididos até sumir.', 'É Color Dodge executado nos negativos — a mesma fórmula, vista num espelho de camadas invertidas — e herda o temperamento de Dodge: teatral, com perdas, e rápido para cortar.', 'Os editores recorrem a ele para aprofundar céus, enriquecer sombras e fingir o peso de um filme subexposto.'], ['Cada passo dessa fórmula assume silenciosamente que os números vivem entre zero e um.', 'A inversão — um menos o fundo — é a pista: em dados HDR lineares, um fundo pode ser dez, ou mil; sua suposta inversa fica negativa, e a divisão para de significar queimar de vez.', 'Então o modo fica onde nasceu, no mundo codificado de zero a um.', 'O Photoshop não oferece Color Burn em seu modo de trinta e dois bits, e onde a web mistura em CSS, mistura valores codificados — o único mundo onde a fórmula está em casa.', 'A seguir, um modo de escurecimento que mantém o rancor, mas troca a divisão por uma subtração, e muda exatamente como ele falha.', 'Linear Burn.']]
PT_PT = [['O verbo da câmara escura veio primeiro: queimar uma prova era dar a uma região mais luz através do ampliador — mais exposição, um pedaço de papel mais escuro.', 'Color Burn fica com o verbo e dá-lhe aritmética.', 'Escurece o fundo para reflectir a cor posta por cima, e quanto mais escura for essa cor de cima, mais funda é a queimadura.', 'Onde Dissolve escolhia e Darken comparava, Burn calcula — e o seu cálculo tem um precipício.'], ['Aqui está a fórmula, tal como a especificação da web a escreve.', 'Inverta o fundo.', 'Divida pela cor de cima.', 'Inverta o resultado — apertando em um tudo o que transbordar antes desse último passo.', 'A divisão é o motor.', 'Divida por um valor de cima próximo de um, e o fundo sobrevive quase intacto.', 'Divida por metade, e o fundo invertido duplica — o que, depois da inversão final, empurra o fundo com força para o preto.', 'Divida por um valor de cima próximo de zero, e o quociente explode; o aperto apanha-o, e o píxel aterra exactamente no preto.', 'Uma cor de cima preta divide por zero ela própria — a especificação fixa essa ponta por decreto: tinta preta, resultado preto.'], ['A própria descrição da Adobe diz que Burn funciona ao aumentar o contraste entre as duas cores, e a divisão mostra porquê.', 'Os canais dividem-se de forma independente, por isso uma camada de cima colorida queima cada canal por um factor diferente: os tons deformam-se ao escurecer, a saturação incha, e as sombras esmagam-se contra um chão de preto puro, com os seus detalhes divididos até desaparecerem.', 'É Color Dodge corrido nos negativos — a mesma fórmula, vista num espelho de camadas invertidas — e herda o temperamento de Dodge: teatral, com perdas, e rápido a cortar.', 'Os editores recorrem a ele para aprofundar céus, enriquecer sombras e fingir o peso de um filme subexposto.'], ['Cada passo dessa fórmula parte silenciosamente do princípio de que os números vivem entre zero e um.', 'A inversão — um menos o fundo — é o sinal: em dados HDR lineares, um fundo pode ser dez, ou mil; a sua suposta inversa torna-se negativa, e a divisão deixa de significar queimar de todo.', 'Por isso o modo fica onde nasceu, no mundo codificado de zero a um.', 'O Photoshop não oferece Color Burn no seu modo de trinta e dois bits, e onde a web mistura em CSS, mistura valores codificados — o único mundo onde a fórmula está em casa.', 'A seguir, um modo de escurecimento que mantém o rancor mas troca a divisão por uma subtracção, e muda exactamente a maneira como falha.', 'Linear Burn.']]
ZH = [['暗房的动词先出现:给印相加深,就是通过放大机给某个区域更多的光——更多的曝光,一块更暗的纸。', '颜色加深保留了这个动词,并赋予它算术。', '它使背景变暗以反映铺在上面的颜色,而顶层颜色越暗,加深就越深。', '溶解是选择,变暗是比较,而加深是计算——它的计算里有一道悬崖。'], ['这是公式,按网络规范的写法。', '将背景反相。', '除以顶层颜色。', '将结果反相——在最后一步之前,把任何溢出的值钳制为一。', '除法是引擎。', '除以接近一的顶层值,背景几乎完好无损。', '除以二分之一,反相后的背景翻倍——在最后反相之后,把背景狠狠推向黑色。', '除以接近零的顶层值,商就会爆炸;钳制接住它,像素恰好落在黑色上。', '黑色的顶层颜色本身除以零——规范以法令固定这一端:黑色的颜料,黑色的结果。'], ['Adobe 自己的描述说,加深通过增加两种颜色之间的对比度来工作,而除法说明了原因。', '各通道独立相除,所以彩色的顶层以不同的因子加深每个通道:色调在变暗时偏移,饱和度膨胀,阴影被压到纯黑的地板上,细节被除得一干二净。', '它是在负片上运行的颜色减淡——同一个公式,在反相图层的镜子中看到——它继承了减淡的脾气:戏剧化、有损耗、动不动就溢出。', '编辑们用它来加深天空、丰富阴影、伪造曝光不足的胶片的分量。'], ['这个公式的每一步都悄悄假设数字生活在零和一之间。', '反相——一减去背景——就是线索:在线性 HDR 数据中,背景可以是十,或一千;它所谓的反相变成负数,除法就完全不再意味着加深了。', '所以这个模式留在它诞生的地方,编码的零到一的世界。', 'Photoshop 在其三十二位模式中不提供颜色加深,而网络在 CSS 中混合时,混合的是编码值——这是公式唯一自在的世界。', '接下来,一个保留怨气的变暗模式,但把除法换成减法,并恰好改变它失败的方式。', '线性加深。']]
PA = [['ਡਾਰਕਰੂਮ ਦਾ ਕਿਰਿਆ-ਸ਼ਬਦ ਪਹਿਲਾਂ ਆਇਆ: ਕਿਸੇ ਪ੍ਰਿੰਟ ਨੂੰ ਸਾੜਨਾ ਮਤਲਬ ਇੱਕ ਖੇਤਰ ਨੂੰ ਐਨਲਾਰਜਰ ਰਾਹੀਂ ਵੱਧ ਰੌਸ਼ਨੀ ਦੇਣਾ ਸੀ — ਵੱਧ ਐਕਸਪੋਜ਼ਰ, ਕਾਗਜ਼ ਦਾ ਗੂੜ੍ਹਾ ਧੱਬਾ।', 'ਕਲਰ ਬਰਨ ਕਿਰਿਆ-ਸ਼ਬਦ ਰੱਖਦਾ ਹੈ ਅਤੇ ਇਸ ਨੂੰ ਅੰਕਗਣਿਤ ਦਿੰਦਾ ਹੈ।', 'ਇਹ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਗੂੜ੍ਹਾ ਕਰਦਾ ਹੈ ਤਾਂ ਜੋ ਉੱਪਰ ਰੱਖਿਆ ਰੰਗ ਪ੍ਰਤੀਬਿੰਬਤ ਹੋਵੇ, ਅਤੇ ਉਹ ਉੱਪਰਲਾ ਰੰਗ ਜਿੰਨਾ ਗੂੜ੍ਹਾ, ਸਾੜ ਓਨਾ ਹੀ ਡੂੰਘਾ।', 'ਜਿੱਥੇ ਡਿਜ਼ੌਲਵ ਨੇ ਚੁਣਿਆ ਅਤੇ ਡਾਰਕਨ ਨੇ ਤੁਲਨਾ ਕੀਤੀ, ਬਰਨ ਗਣਨਾ ਕਰਦਾ ਹੈ — ਅਤੇ ਇਸ ਦੀ ਗਣਨਾ ਵਿੱਚ ਇੱਕ ਖੜ੍ਹੀ ਚੱਟਾਨ ਹੈ।'], ['ਇਹ ਰਿਹਾ ਫਾਰਮੂਲਾ, ਜਿਵੇਂ ਵੈੱਬ ਦੀ ਸਪੈਸੀਫਿਕੇਸ਼ਨ ਇਸ ਨੂੰ ਲਿਖਦੀ ਹੈ।', 'ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਉਲਟਾਓ।', 'ਉੱਪਰਲੇ ਰੰਗ ਨਾਲ ਭਾਗ ਦਿਓ।', 'ਨਤੀਜੇ ਨੂੰ ਉਲਟਾਓ — ਉਸ ਆਖਰੀ ਕਦਮ ਤੋਂ ਪਹਿਲਾਂ ਜੋ ਵੀ ਵੱਧ ਜਾਵੇ ਉਸ ਨੂੰ ਇੱਕ ਉੱਤੇ ਕਲੈਂਪ ਕਰਕੇ।', 'ਭਾਗ ਹੀ ਇੰਜਣ ਹੈ।', 'ਇੱਕ ਦੇ ਨੇੜੇ ਉੱਪਰਲੇ ਮੁੱਲ ਨਾਲ ਭਾਗ ਦਿਓ, ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਲਗਭਗ ਬਿਨਾਂ ਛੂਹੇ ਬਚ ਜਾਂਦਾ ਹੈ।', 'ਅੱਧੇ ਨਾਲ ਭਾਗ ਦਿਓ, ਅਤੇ ਉਲਟਾਇਆ ਬੈਕਡ੍ਰੌਪ ਦੁੱਗਣਾ ਹੋ ਜਾਂਦਾ ਹੈ — ਜੋ, ਆਖਰੀ ਉਲਟਾਅ ਤੋਂ ਬਾਅਦ, ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਜ਼ੋਰ ਨਾਲ ਕਾਲੇ ਵੱਲ ਧੱਕਦਾ ਹੈ।', 'ਜ਼ੀਰੋ ਦੇ ਨੇੜੇ ਉੱਪਰਲੇ ਮੁੱਲ ਨਾਲ ਭਾਗ ਦਿਓ, ਅਤੇ ਭਾਗਫਲ ਫਟ ਜਾਂਦਾ ਹੈ; ਕਲੈਂਪ ਇਸ ਨੂੰ ਫੜ ਲੈਂਦਾ ਹੈ, ਅਤੇ ਪਿਕਸਲ ਠੀਕ ਕਾਲੇ ਉੱਤੇ ਉਤਰਦਾ ਹੈ।', 'ਇੱਕ ਕਾਲਾ ਉੱਪਰਲਾ ਰੰਗ ਖੁਦ ਜ਼ੀਰੋ ਨਾਲ ਭਾਗ ਦਿੰਦਾ ਹੈ — ਸਪੈਸੀਫਿਕੇਸ਼ਨ ਉਸ ਸਿਰੇ ਨੂੰ ਹੁਕਮ ਨਾਲ ਪਿੰਨ ਕਰਦੀ ਹੈ: ਕਾਲੀ ਪੇਂਟ, ਕਾਲਾ ਨਤੀਜਾ।'], ['Adobe ਦਾ ਆਪਣਾ ਵਰਣਨ ਕਹਿੰਦਾ ਹੈ ਕਿ ਬਰਨ ਦੋਵਾਂ ਰੰਗਾਂ ਵਿਚਕਾਰ ਕੰਟ੍ਰਾਸਟ ਵਧਾ ਕੇ ਕੰਮ ਕਰਦਾ ਹੈ, ਅਤੇ ਭਾਗ ਦੱਸਦੀ ਹੈ ਕਿ ਕਿਉਂ।', "ਚੈਨਲ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਭਾਗ ਹੁੰਦੇ ਹਨ, ਇਸ ਲਈ ਇੱਕ ਰੰਗੀਨ ਉੱਪਰਲੀ ਪਰਤ ਹਰ ਚੈਨਲ ਨੂੰ ਵੱਖਰੇ ਗੁਣਕ ਨਾਲ ਸਾੜਦੀ ਹੈ: ਰੰਗਤਾਂ ਗੂੜ੍ਹੀਆਂ ਹੁੰਦਿਆਂ ਵਿਗੜਦੀਆਂ ਹਨ, ਸੰਤ੍ਰਿਪਤੀ ਫੁੱਲਦੀ ਹੈ, ਅਤੇ ਪਰਛਾਵੇਂ ਸ਼ੁੱਧ ਕਾਲੇ ਦੇ ਫਰਸ਼ ਉੱਤੇ ਕੁਚਲੇ ਜਾਂਦੇ ਹਨ, ਉਨ੍ਹਾਂ ਦੇ ਵੇਰਵੇ ਭਾਗ ਹੋ ਕੇ ਗਾਇਬ।", 'ਇਹ ਨੈਗੇਟਿਵਾਂ ਉੱਤੇ ਚਲਾਇਆ ਕਲਰ ਡੌਜ ਹੈ — ਉਹੀ ਫਾਰਮੂਲਾ, ਉਲਟਾਈਆਂ ਪਰਤਾਂ ਦੇ ਸ਼ੀਸ਼ੇ ਵਿੱਚ ਵੇਖਿਆ — ਅਤੇ ਇਹ ਡੌਜ ਦਾ ਸੁਭਾਅ ਵਿਰਸੇ ਵਿੱਚ ਲੈਂਦਾ ਹੈ: ਨਾਟਕੀ, ਨੁਕਸਾਨ ਵਾਲਾ, ਅਤੇ ਤੇਜ਼ੀ ਨਾਲ ਕਲਿੱਪ ਕਰਨ ਵਾਲਾ।', 'ਸੰਪਾਦਕ ਇਸ ਨੂੰ ਅਸਮਾਨ ਗੂੜ੍ਹੇ ਕਰਨ, ਪਰਛਾਵੇਂ ਭਰਪੂਰ ਕਰਨ, ਅਤੇ ਘੱਟ ਐਕਸਪੋਜ਼ ਕੀਤੀ ਫਿਲਮ ਦਾ ਭਾਰ ਨਕਲੀ ਬਣਾਉਣ ਲਈ ਵਰਤਦੇ ਹਨ।'], ['ਉਸ ਫਾਰਮੂਲੇ ਦਾ ਹਰ ਕਦਮ ਚੁੱਪਚਾਪ ਮੰਨਦਾ ਹੈ ਕਿ ਸੰਖਿਆਵਾਂ ਜ਼ੀਰੋ ਅਤੇ ਇੱਕ ਵਿਚਕਾਰ ਰਹਿੰਦੀਆਂ ਹਨ।', 'ਉਲਟਾਅ — ਇੱਕ ਘਟਾਓ ਬੈਕਡ੍ਰੌਪ — ਸੰਕੇਤ ਹੈ: ਲੀਨੀਅਰ HDR ਡੇਟਾ ਵਿੱਚ ਬੈਕਡ੍ਰੌਪ ਦਸ, ਜਾਂ ਹਜ਼ਾਰ ਹੋ ਸਕਦਾ ਹੈ; ਇਸ ਦਾ ਕਥਿਤ ਉਲਟਾ ਨੈਗੇਟਿਵ ਹੋ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਭਾਗ ਦਾ ਮਤਲਬ ਸਾੜਨਾ ਬਿਲਕੁਲ ਖਤਮ ਹੋ ਜਾਂਦਾ ਹੈ।', 'ਇਸ ਲਈ ਮੋਡ ਉੱਥੇ ਹੀ ਰਹਿੰਦਾ ਹੈ ਜਿੱਥੇ ਇਹ ਜੰਮਿਆ ਸੀ, ਏਨਕੋਡ ਕੀਤੇ ਜ਼ੀਰੋ-ਤੋਂ-ਇੱਕ ਸੰਸਾਰ ਵਿੱਚ।', 'ਫੋਟੋਸ਼ਾਪ ਆਪਣੇ ਬੱਤੀ-ਬਿੱਟ ਮੋਡ ਵਿੱਚ ਕਲਰ ਬਰਨ ਪੇਸ਼ ਨਹੀਂ ਕਰਦਾ, ਅਤੇ ਜਿੱਥੇ ਵੈੱਬ CSS ਵਿੱਚ ਮਿਲਾਉਂਦਾ ਹੈ, ਉਹ ਏਨਕੋਡ ਕੀਤੇ ਮੁੱਲ ਮਿਲਾਉਂਦਾ ਹੈ — ਇੱਕੋ-ਇੱਕ ਸੰਸਾਰ ਜਿੱਥੇ ਫਾਰਮੂਲਾ ਘਰ ਵਿੱਚ ਹੈ।', 'ਅੱਗੇ, ਇੱਕ ਗੂੜ੍ਹਾ ਕਰਨ ਵਾਲਾ ਮੋਡ ਜੋ ਰੰਜਸ਼ ਰੱਖਦਾ ਹੈ ਪਰ ਭਾਗ ਨੂੰ ਘਟਾਅ ਨਾਲ ਬਦਲਦਾ ਹੈ, ਅਤੇ ਠੀਕ ਤਰੀਕਾ ਬਦਲਦਾ ਹੈ ਜਿਸ ਨਾਲ ਇਹ ਅਸਫਲ ਹੁੰਦਾ ਹੈ।', 'ਲੀਨੀਅਰ ਬਰਨ।']]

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
        with open(os.path.join(SUBS, f"color-burn.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "color-burn.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Burning, From the Darkroom', 2: 'Invert, Divide, Invert', 3: 'Contrast With a Grudge', 4: 'Built for Zero to One'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Color Burn? ({NAMES[lang]})",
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
