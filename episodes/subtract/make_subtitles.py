"""Subtitles for the Subtract episode — What is Subtract?

Created Dec 30, 2026, with the episode (Ep148 of the 172-episode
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

Outputs: subtitles/subtract.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/subtract.en.studio.srt (English, pre-shifted by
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


# Subtract (Ep148) subtitle translations — sentence-aligned
# to the English beats (6/5/5/6). Machine drafts for owner review.
FR = [["Exclusion adoucissait Difference avec un terme produit ; Subtract retire l'adoucissement et fait exactement ce que son nom annonce.", "Prenez l'arrière-plan, canal par canal, et soustrayez-en la couleur supérieure.", "Tout ce qui tomberait sous zéro s'arrête à zéro : le résultat est l'arrière-plan moins la couleur supérieure, planché au noir.", "C'est toute la formule — aucune division, aucun complément, et aucune soudure au point médian.", 'Là où Exclusion gardait une part des deux calques dans la réponse, Subtract ne garde que ce que la couleur supérieure ne peut pas annuler.', "C'est l'arithmétique du retrait de lumière, et rien d'autre."], ["Le noir est ici la couleur neutre : un calque supérieur noir ne soustrait rien, et l'arrière-plan traverse intact.", "Le blanc est l'extrême opposé : un calque supérieur blanc soustrait une gamme entière de chaque canal, et le résultat est noir partout.", "Un arrière-plan à soixante pour cent sous une couleur supérieure à vingt-cinq pour cent atterrit à trente-cinq pour cent — l'écart entre les deux couleurs, conservé.", "Entre le noir et le blanc, le mode ne fait qu'assombrir, parce que soustraire ne peut jamais ajouter de lumière à un canal.", "Le plancher à zéro mange tout ce que la soustraction dépasse, donc les ombres profondes s'écrasent ensemble et leur détail disparaît tout simplement."], ["Le mode est séparable : chaque canal est soustrait de son côté, donc un calque supérieur coloré tire les canaux vers le bas de montants différents, et les teintes bougent en s'assombrissant.", "Subtract est un natif de Photoshop, et c'est aussi l'un des modes de fusion du P D F — un passeport que son proche cousin Linear Burn n'a jamais obtenu.", "La spécification du P D F écrit la même arithmétique par le long chemin : un moins le plus petit de un et du complément de l'arrière-plan plus la couleur supérieure.", "Développez cette expression et elle atterrit exactement sur l'arrière-plan moins la couleur supérieure, planché à zéro — deux écritures, une soustraction.", "Les éditeurs qui reflètent l'étagère de Photoshop portent aussi le mode, tandis que la spécification du web le laisse de côté."], ["Dans les données linéaires, la soustraction simple n'a pas à s'excuser : soustraire de la lumière de la lumière est une arithmétique native, sans constante de l'ancienne gamme soudée dans la formule.", 'Le plancher à zéro est la seule violence, et les pipelines H D R sautent souvent même celui-là.', "La soustraction sans plancher est exactement la façon dont les mattes de différence sont calculés, là où une réponse négative porte encore de l'information au lieu d'être jetée.", "Malgré tout, Photoshop n'offre pas Subtract dans sa liste trente-deux bits, donc dans l'éditeur le mode reste dans le monde codé où il a grandi.", "Ce qui survit est l'assombrisseur le plus simple de l'atlas : retirez la couleur supérieure, et gardez ce qui reste.", 'Divide.']]
ES = [['Exclusion suavizaba Difference con un término de producto; Subtract quita el suavizado y hace exactamente lo que dice su nombre.', 'Toma el fondo, canal por canal, y réstale el color superior.', 'Todo lo que caería bajo cero se detiene en cero: el resultado es el fondo menos el color superior, con suelo en el negro.', 'Esa es toda la fórmula — sin división, sin complemento y sin soldadura en el punto medio.', 'Donde Exclusion guardaba una parte de ambas capas en la respuesta, Subtract guarda solo lo que el color superior no puede cancelar.', 'Es la aritmética de quitar luz, y nada más.'], ['El negro es aquí el color neutro: una capa superior negra no resta nada, y el fondo pasa intacto.', 'El blanco es el extremo opuesto: una capa superior blanca resta un rango completo de cada canal, y el resultado es negro en todas partes.', 'Un fondo al sesenta por ciento bajo un color superior al veinticinco por ciento aterriza al treinta y cinco por ciento — la brecha entre los dos colores, conservada.', 'Entre el negro y el blanco el modo solo oscurece, porque restar nunca puede añadir luz a un canal.', 'El suelo en cero se come todo lo que la resta sobrepasa, así que las sombras profundas se aplastan juntas y su detalle simplemente desaparece.'], ['El modo es separable: cada canal se resta por su cuenta, así que una capa superior coloreada tira de los canales hacia abajo en cantidades distintas, y los tonos se desplazan al oscurecerse.', 'Subtract es un nativo de Photoshop, y también es uno de los modos de fusión del P D F — un pasaporte que su primo cercano Linear Burn nunca obtuvo.', 'La especificación del P D F escribe la misma aritmética por el camino largo: uno menos el menor de uno y el complemento del fondo más el color superior.', 'Desarrolla esa expresión y aterriza exactamente en el fondo menos el color superior, con suelo en cero — dos escrituras, una resta.', 'Los editores que reflejan el estante de Photoshop también llevan el modo, mientras que la especificación de la web lo deja fuera.'], ['En datos lineales, la resta simple no necesita disculpas: restar luz de luz es aritmética nativa, sin ninguna constante del rango antiguo soldada en la fórmula.', 'El suelo en cero es la única violencia, y los flujos H D R a menudo se saltan incluso ese.', 'La resta sin suelo es exactamente cómo se calculan los mates de diferencia, donde una respuesta negativa todavía lleva información en lugar de descartarse.', 'A pesar de todo, Photoshop no ofrece Subtract en su lista de treinta y dos bits, así que en el editor el modo se queda en el mundo codificado donde creció.', 'Lo que sobrevive es el oscurecedor más simple del atlas: quita el color superior y quédate con lo que queda.', 'Divide.']]
IT = [["Exclusion ammorbidiva Difference con un termine di prodotto; Subtract toglie l'ammorbidimento e fa esattamente ciò che dice il suo nome.", 'Prendi lo sfondo, canale per canale, e sottrai da esso il colore superiore.', 'Tutto ciò che cadrebbe sotto zero si ferma a zero: il risultato è lo sfondo meno il colore superiore, con pavimento al nero.', 'È tutta la formula — nessuna divisione, nessun complemento e nessuna saldatura a metà strada.', 'Dove Exclusion teneva una parte di entrambi i livelli nella risposta, Subtract tiene solo ciò che il colore superiore non può cancellare.', "È l'aritmetica del togliere luce, e nient'altro."], ['Il nero è qui il colore neutro: un livello superiore nero non sottrae niente, e lo sfondo passa intatto.', "Il bianco è l'estremo opposto: un livello superiore bianco sottrae un intero intervallo da ogni canale, e il risultato è nero ovunque.", 'Uno sfondo al sessanta per cento sotto un colore superiore al venticinque per cento atterra al trentacinque per cento — lo scarto tra i due colori, conservato.', 'Tra il nero e il bianco il modo scurisce soltanto, perché sottrarre non può mai aggiungere luce a un canale.', 'Il pavimento a zero mangia tutto ciò che la sottrazione oltrepassa, così le ombre profonde si schiacciano insieme e il loro dettaglio semplicemente sparisce.'], ['Il modo è separabile: ogni canale viene sottratto per conto suo, quindi un livello superiore colorato tira i canali verso il basso di quantità diverse, e le tinte si spostano mentre si scuriscono.', 'Subtract è un nativo di Photoshop, ed è anche uno dei metodi di fusione del P D F — un passaporto che il suo stretto cugino Linear Burn non ha mai ottenuto.', 'La specifica del P D F scrive la stessa aritmetica per la strada lunga: uno meno il minore tra uno e il complemento dello sfondo più il colore superiore.', "Svolgi quell'espressione e atterra esattamente sullo sfondo meno il colore superiore, con pavimento a zero — due grafie, una sottrazione.", 'Anche gli editor che rispecchiano lo scaffale di Photoshop portano il modo, mentre la specifica del web lo lascia fuori.'], ['Nei dati lineari, la sottrazione semplice non deve scusarsi: sottrarre luce da luce è aritmetica nativa, senza nessuna costante del vecchio intervallo saldata nella formula.', "Il pavimento a zero è l'unica violenza, e le pipeline H D R spesso saltano anche quello.", 'La sottrazione senza pavimento è esattamente il modo in cui vengono calcolati i matte di differenza, dove una risposta negativa porta ancora informazione invece di essere buttata via.', "Nonostante tutto, Photoshop non offre Subtract nella sua lista a trentadue bit, quindi nell'editor il modo resta nel mondo codificato in cui è cresciuto.", "Ciò che sopravvive è lo scurente più semplice dell'atlante: togli il colore superiore, e tieni ciò che resta.", 'Divide.']]
PT_BR = [['Exclusion suavizava Difference com um termo de produto; Subtract remove a suavização e faz exatamente o que seu nome diz.', 'Pegue o fundo, canal por canal, e subtraia dele a cor superior.', 'Tudo o que cairia abaixo de zero para em zero: o resultado é o fundo menos a cor superior, com piso no preto.', 'Essa é a fórmula inteira — sem divisão, sem complemento e sem solda no meio do caminho.', 'Onde Exclusion mantinha uma parte das duas camadas na resposta, Subtract mantém apenas o que a cor superior não consegue cancelar.', 'É a aritmética de tirar luz, e nada mais.'], ['O preto é aqui a cor neutra: uma camada superior preta não subtrai nada, e o fundo passa intocado.', 'O branco é o extremo oposto: uma camada superior branca subtrai uma faixa inteira de cada canal, e o resultado é preto em todos os lugares.', 'Um fundo a sessenta por cento sob uma cor superior a vinte e cinco por cento pousa em trinta e cinco por cento — a diferença entre as duas cores, mantida.', 'Entre o preto e o branco, o modo só escurece, porque subtrair nunca pode adicionar luz a um canal.', 'O piso em zero come tudo o que a subtração ultrapassa, então as sombras profundas se esmagam juntas e seu detalhe simplesmente some.'], ['O modo é separável: cada canal é subtraído por conta própria, então uma camada superior colorida puxa os canais para baixo em quantidades diferentes, e os tons se deslocam ao escurecer.', 'Subtract é um nativo do Photoshop, e também é um dos modos de mesclagem do P D F — um passaporte que seu primo próximo Linear Burn nunca conseguiu.', 'A especificação do P D F escreve a mesma aritmética pelo caminho longo: um menos o menor entre um e o complemento do fundo mais a cor superior.', 'Desenvolva essa expressão e ela pousa exatamente no fundo menos a cor superior, com piso em zero — duas grafias, uma subtração.', 'Os editores que espelham a prateleira do Photoshop também carregam o modo, enquanto a especificação da web o deixa de fora.'], ['Em dados lineares, a subtração simples não precisa de desculpas: subtrair luz de luz é aritmética nativa, sem nenhuma constante da faixa antiga soldada na fórmula.', 'O piso em zero é a única violência, e os pipelines H D R frequentemente pulam até ele.', 'A subtração sem piso é exatamente como os mates de diferença são calculados, onde uma resposta negativa ainda carrega informação em vez de ser jogada fora.', 'Apesar de tudo, o Photoshop não oferece Subtract em sua lista de trinta e dois bits, então no editor o modo fica no mundo codificado onde cresceu.', 'O que sobrevive é o escurecedor mais simples do atlas: tire a cor superior e fique com o que sobra.', 'Divide.']]
PT_PT = [['Exclusion suavizava Difference com um termo de produto; Subtract tira a suavização e faz exactamente aquilo que o seu nome diz.', 'Pegue-se no fundo, canal a canal, e subtraia-se-lhe a cor de cima.', 'Tudo o que cairia abaixo de zero pára em zero: o resultado é o fundo menos a cor de cima, com chão no preto.', 'É a fórmula inteira — sem divisão, sem complemento e sem soldadura a meio caminho.', 'Onde Exclusion guardava uma parte das duas camadas na resposta, Subtract guarda apenas aquilo que a cor de cima não consegue anular.', 'É a aritmética de tirar luz, e mais nada.'], ['O preto é aqui a cor neutra: uma camada de cima preta não subtrai nada, e o fundo atravessa intacto.', 'O branco é o extremo oposto: uma camada de cima branca subtrai uma gama inteira de cada canal, e o resultado é preto em todo o lado.', 'Um fundo a sessenta por cento sob uma cor de cima a vinte e cinco por cento aterra nos trinta e cinco por cento — o intervalo entre as duas cores, conservado.', 'Entre o preto e o branco, o modo só escurece, porque subtrair nunca pode juntar luz a um canal.', 'O chão em zero come tudo o que a subtracção ultrapassa, pelo que as sombras profundas se esmagam juntas e o seu detalhe desaparece pura e simplesmente.'], ['O modo é separável: cada canal é subtraído por si só, pelo que uma camada de cima colorida puxa os canais para baixo em quantidades diferentes, e os tons deslocam-se ao escurecer.', 'Subtract é um nativo do Photoshop, e é também um dos modos de mistura do P D F — um passaporte que o seu primo próximo Linear Burn nunca obteve.', 'A especificação do P D F escreve a mesma aritmética pelo caminho longo: um menos o menor de entre um e o complemento do fundo mais a cor de cima.', 'Desenvolva-se essa expressão e ela aterra exactamente no fundo menos a cor de cima, com chão em zero — duas grafias, uma subtracção.', 'Os editores que espelham a prateleira do Photoshop também trazem o modo, ao passo que a especificação da web o deixa de fora.'], ['Em dados lineares, a subtracção simples não tem de pedir desculpa: subtrair luz de luz é aritmética nativa, sem nenhuma constante da gama antiga soldada na fórmula.', 'O chão em zero é a única violência, e os pipelines H D R saltam muitas vezes até esse.', 'A subtracção sem chão é exactamente a forma como os mattes de diferença são calculados, onde uma resposta negativa ainda transporta informação em vez de ser deitada fora.', 'Apesar de tudo, o Photoshop não oferece Subtract na sua lista de trinta e dois bits, pelo que no editor o modo fica no mundo codificado onde cresceu.', 'Aquilo que sobrevive é o escurecedor mais simples do atlas: tire-se a cor de cima e fique-se com o que resta.', 'Divide.']]
ZH = [['排除用一个乘积项软化了差值；减去则去掉软化，只做它的名字所说的事情。', '逐个通道取背景，并从中减去顶层颜色。', '任何会落到零以下的部分都停在零：结果是背景减去顶层颜色，以黑色为地板。', '这就是全部公式——没有除法，没有补数，也没有中点的焊接。', '排除在答案中保留了两个图层各一部分，而减去只保留顶层颜色无法抵消的部分。', '这是减去光线的算术，除此之外别无其他。'], ['黑色是这里的中性色：黑色的顶层什么都不减，背景原封不动地穿过。', '白色是相反的极端：白色的顶层从每个通道减去一整个范围，结果处处是黑色。', '百分之六十的背景在百分之二十五的顶层颜色之下，落在百分之三十五——两个颜色之间的差距，被保留下来。', '在黑色和白色之间，这个模式只会变暗，因为减法永远不能给一个通道增加光线。', '零处的地板会吞掉减法超出的一切，因此深阴影挤压在一起，细节就此消失。'], ['这个模式是可分离的：每个通道各自相减，所以彩色的顶层以不同的量把通道向下拉，色调在变暗时发生偏移。', '减去是 Photoshop 的原生模式，也是 P D F 混合模式之一——一本护照，它的近亲线性加深从未获得过。', 'P D F 规范用绕远路的方式写出同样的算术：一，减去一与背景的补数加顶层颜色之中较小的一个。', '把这个表达式展开，它恰好落在背景减去顶层颜色、以零为地板——两种写法，一种减法。', '效仿 Photoshop 货架的编辑器也带有这个模式，而网络规范则把它排除在外。'], ['在线性数据中，简单的减法无需道歉：从光中减去光是原生算术，公式中没有焊入旧范围的常数。', '零处的地板是唯一的暴力，而 H D R 流水线常常连它也跳过。', '没有地板的减法正是差值遮罩的计算方式，在那里负的答案仍然携带信息，而不是被丢弃。', '尽管如此，Photoshop 在其三十二位列表中不提供减去，所以在编辑器中，这个模式留在它成长的编码世界里。', '存活下来的是图集中最简单的变暗模式：拿走顶层颜色，保留剩下的部分。', '除法。']]
PA = [['ਐਕਸਕਲੂਜ਼ਨ ਡਿਫਰੈਂਸ ਨੂੰ ਇੱਕ ਗੁਣਨਫਲ ਪਦ ਨਾਲ ਨਰਮ ਕਰਦਾ ਸੀ; ਸਬਟ੍ਰੈਕਟ ਨਰਮਾਈ ਹਟਾ ਦਿੰਦਾ ਹੈ ਅਤੇ ਬਿਲਕੁਲ ਉਹੀ ਕਰਦਾ ਹੈ ਜੋ ਇਸ ਦਾ ਨਾਮ ਕਹਿੰਦਾ ਹੈ।', 'ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਲਓ, ਚੈਨਲ ਦਰ ਚੈਨਲ, ਅਤੇ ਇਸ ਵਿੱਚੋਂ ਉੱਪਰਲਾ ਰੰਗ ਘਟਾਓ।', 'ਜੋ ਵੀ ਜ਼ੀਰੋ ਤੋਂ ਹੇਠਾਂ ਡਿੱਗੇਗਾ ਉਹ ਜ਼ੀਰੋ ਤੇ ਰੁਕਦਾ ਹੈ: ਨਤੀਜਾ ਬੈਕਡ੍ਰੌਪ ਘਟਾਓ ਉੱਪਰਲਾ ਰੰਗ ਹੈ, ਕਾਲੇ ਤੇ ਫਰਸ਼ ਨਾਲ।', 'ਇਹੀ ਸਾਰਾ ਫਾਰਮੂਲਾ ਹੈ — ਕੋਈ ਭਾਗ ਨਹੀਂ, ਕੋਈ ਪੂਰਕ ਨਹੀਂ, ਅਤੇ ਅੱਧ ਵਿਚਕਾਰ ਕੋਈ ਵੈਲਡ ਨਹੀਂ।', 'ਜਿੱਥੇ ਐਕਸਕਲੂਜ਼ਨ ਜਵਾਬ ਵਿੱਚ ਦੋਵਾਂ ਪਰਤਾਂ ਦਾ ਹਿੱਸਾ ਰੱਖਦਾ ਸੀ, ਸਬਟ੍ਰੈਕਟ ਸਿਰਫ਼ ਉਹੀ ਰੱਖਦਾ ਹੈ ਜੋ ਉੱਪਰਲਾ ਰੰਗ ਰੱਦ ਨਹੀਂ ਕਰ ਸਕਦਾ।', 'ਇਹ ਰੋਸ਼ਨੀ ਲੈ ਜਾਣ ਦਾ ਅੰਕਗਣਿਤ ਹੈ, ਅਤੇ ਹੋਰ ਕੁਝ ਨਹੀਂ।'], ['ਕਾਲਾ ਇੱਥੇ ਨਿਰਪੱਖ ਰੰਗ ਹੈ: ਇੱਕ ਕਾਲੀ ਉੱਪਰਲੀ ਪਰਤ ਕੁਝ ਨਹੀਂ ਘਟਾਉਂਦੀ, ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਬਿਨਾਂ ਛੂਹੇ ਲੰਘ ਜਾਂਦਾ ਹੈ।', 'ਚਿੱਟਾ ਉਲਟਾ ਸਿਰਾ ਹੈ: ਇੱਕ ਚਿੱਟੀ ਉੱਪਰਲੀ ਪਰਤ ਹਰ ਚੈਨਲ ਵਿੱਚੋਂ ਪੂਰੀ ਰੇਂਜ ਘਟਾ ਦਿੰਦੀ ਹੈ, ਅਤੇ ਨਤੀਜਾ ਹਰ ਥਾਂ ਕਾਲਾ ਹੁੰਦਾ ਹੈ।', 'ਸੱਠ ਪ੍ਰਤੀਸ਼ਤ ਤੇ ਇੱਕ ਬੈਕਡ੍ਰੌਪ, ਪੱਚੀ ਪ੍ਰਤੀਸ਼ਤ ਤੇ ਇੱਕ ਉੱਪਰਲੇ ਰੰਗ ਹੇਠ, ਪੈਂਤੀ ਪ੍ਰਤੀਸ਼ਤ ਤੇ ਉਤਰਦਾ ਹੈ — ਦੋਵਾਂ ਰੰਗਾਂ ਵਿਚਕਾਰਲਾ ਫਰਕ, ਸੰਭਾਲਿਆ ਹੋਇਆ।', 'ਕਾਲੇ ਅਤੇ ਚਿੱਟੇ ਵਿਚਕਾਰ ਮੋਡ ਸਿਰਫ਼ ਗੂੜ੍ਹਾ ਕਰਦਾ ਹੈ, ਕਿਉਂਕਿ ਘਟਾਅ ਕਦੇ ਕਿਸੇ ਚੈਨਲ ਵਿੱਚ ਰੋਸ਼ਨੀ ਨਹੀਂ ਜੋੜ ਸਕਦਾ।', 'ਜ਼ੀਰੋ ਤੇ ਫਰਸ਼ ਉਹ ਸਭ ਖਾ ਜਾਂਦਾ ਹੈ ਜੋ ਘਟਾਅ ਤੋਂ ਅੱਗੇ ਨਿਕਲਦਾ ਹੈ, ਇਸ ਲਈ ਡੂੰਘੇ ਪਰਛਾਵੇਂ ਇਕੱਠੇ ਕੁਚਲੇ ਜਾਂਦੇ ਹਨ ਅਤੇ ਉਹਨਾਂ ਦਾ ਵੇਰਵਾ ਬਸ ਗਾਇਬ ਹੋ ਜਾਂਦਾ ਹੈ।'], ['ਮੋਡ ਵੱਖਰਾ ਹੋਣ ਯੋਗ ਹੈ: ਹਰ ਚੈਨਲ ਆਪਣੇ ਆਪ ਘਟਾਇਆ ਜਾਂਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਰੰਗੀਨ ਉੱਪਰਲੀ ਪਰਤ ਚੈਨਲਾਂ ਨੂੰ ਵੱਖ-ਵੱਖ ਮਾਤਰਾਵਾਂ ਨਾਲ ਹੇਠਾਂ ਖਿੱਚਦੀ ਹੈ, ਅਤੇ ਰੰਗਤਾਂ ਗੂੜ੍ਹੀਆਂ ਹੋਣ ਨਾਲ ਹਿੱਲਦੀਆਂ ਹਨ।', 'ਸਬਟ੍ਰੈਕਟ ਫੋਟੋਸ਼ਾਪ ਦਾ ਮੂਲ ਨਿਵਾਸੀ ਹੈ, ਅਤੇ ਇਹ P D F ਬਲੈਂਡ ਮੋਡਾਂ ਵਿੱਚੋਂ ਇੱਕ ਵੀ ਹੈ — ਇੱਕ ਪਾਸਪੋਰਟ ਜੋ ਇਸ ਦੇ ਨੇੜਲੇ ਚਚੇਰੇ ਭਰਾ ਲੀਨੀਅਰ ਬਰਨ ਨੂੰ ਕਦੇ ਨਹੀਂ ਮਿਲਿਆ।', 'P D F ਵਿਸ਼ੇਸ਼ਤਾ ਉਹੀ ਅੰਕਗਣਿਤ ਲੰਬੇ ਰਾਹ ਨਾਲ ਲਿਖਦੀ ਹੈ: ਇੱਕ ਘਟਾਓ ਇੱਕ ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਦੇ ਪੂਰਕ ਜੋੜ ਉੱਪਰਲੇ ਰੰਗ ਵਿੱਚੋਂ ਛੋਟਾ।', 'ਉਸ ਸਮੀਕਰਨ ਨੂੰ ਖੋਲ੍ਹੋ ਅਤੇ ਇਹ ਬਿਲਕੁਲ ਬੈਕਡ੍ਰੌਪ ਘਟਾਓ ਉੱਪਰਲੇ ਰੰਗ ਤੇ ਉਤਰਦਾ ਹੈ, ਜ਼ੀਰੋ ਤੇ ਫਰਸ਼ ਨਾਲ — ਦੋ ਲਿਖਤਾਂ, ਇੱਕ ਘਟਾਅ।', 'ਫੋਟੋਸ਼ਾਪ ਦੀ ਸ਼ੈਲਫ ਨੂੰ ਦਰਸਾਉਣ ਵਾਲੇ ਸੰਪਾਦਕ ਵੀ ਮੋਡ ਨੂੰ ਲੈ ਕੇ ਆਉਂਦੇ ਹਨ, ਜਦੋਂ ਕਿ ਵੈੱਬ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਇਸ ਨੂੰ ਬਾਹਰ ਛੱਡ ਦਿੰਦੀ ਹੈ।'], ['ਲੀਨੀਅਰ ਡੇਟਾ ਵਿੱਚ, ਸਾਦਾ ਘਟਾਅ ਮਾਫ਼ੀ ਨਹੀਂ ਮੰਗਦਾ: ਰੋਸ਼ਨੀ ਵਿੱਚੋਂ ਰੋਸ਼ਨੀ ਘਟਾਉਣਾ ਮੂਲ ਅੰਕਗਣਿਤ ਹੈ, ਫਾਰਮੂਲੇ ਵਿੱਚ ਪੁਰਾਣੀ ਰੇਂਜ ਦਾ ਕੋਈ ਸਥਿਰਾਂਕ ਵੈਲਡ ਨਹੀਂ।', 'ਜ਼ੀਰੋ ਤੇ ਫਰਸ਼ ਹੀ ਇੱਕੋ ਹਿੰਸਾ ਹੈ, ਅਤੇ H D R ਪਾਈਪਲਾਈਨਾਂ ਅਕਸਰ ਉਸ ਨੂੰ ਵੀ ਛੱਡ ਦਿੰਦੀਆਂ ਹਨ।', 'ਬਿਨਾਂ ਫਰਸ਼ ਵਾਲਾ ਘਟਾਅ ਬਿਲਕੁਲ ਉਹੀ ਹੈ ਜਿਵੇਂ ਡਿਫਰੈਂਸ ਮੈਟ ਗਿਣੇ ਜਾਂਦੇ ਹਨ, ਜਿੱਥੇ ਨਕਾਰਾਤਮਕ ਜਵਾਬ ਸੁੱਟੇ ਜਾਣ ਦੀ ਬਜਾਏ ਅਜੇ ਵੀ ਜਾਣਕਾਰੀ ਰੱਖਦਾ ਹੈ।', 'ਇਸ ਸਭ ਦੇ ਬਾਵਜੂਦ, ਫੋਟੋਸ਼ਾਪ ਆਪਣੀ ਬੱਤੀ-ਬਿਟ ਸੂਚੀ ਵਿੱਚ ਸਬਟ੍ਰੈਕਟ ਪੇਸ਼ ਨਹੀਂ ਕਰਦਾ, ਇਸ ਲਈ ਸੰਪਾਦਕ ਵਿੱਚ ਮੋਡ ਉਸੇ ਏਨਕੋਡ ਕੀਤੀ ਦੁਨੀਆ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ ਜਿੱਥੇ ਇਹ ਵੱਡਾ ਹੋਇਆ।', 'ਜੋ ਬਚਦਾ ਹੈ ਉਹ ਐਟਲਸ ਦਾ ਸਭ ਤੋਂ ਸਾਦਾ ਗੂੜ੍ਹਾ ਕਰਨ ਵਾਲਾ ਹੈ: ਉੱਪਰਲਾ ਰੰਗ ਲੈ ਜਾਓ, ਅਤੇ ਜੋ ਬਾਕੀ ਰਹੇ ਉਹ ਰੱਖੋ।', 'ਡਿਵਾਈਡ।']]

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
        with open(os.path.join(SUBS, f"subtract.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "subtract.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Plain Subtraction', 2: 'Black Is Neutral, White Erases', 3: 'A Photoshop Native, Also in PDF', 4: 'At Home in Linear Data'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Subtract? ({NAMES[lang]})",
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
