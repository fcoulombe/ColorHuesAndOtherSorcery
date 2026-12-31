"""Subtitles for the Hard Mix episode — What is Hard Mix?

Created Dec 30, 2026, with the episode (Ep145 of the 172-episode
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

Outputs: subtitles/hard-mix.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/hard-mix.en.studio.srt (English, pre-shifted by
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


# Hard Mix (Ep145) subtitle translations — sentence-aligned
# to the English beats (3/3/4/6). Machine drafts for owner review.
FR = [['Hard mix prend vivid light — la soudure burn-et-dodge — et postérise sa réponse : chaque canal sort soit noir, soit blanc, rien entre les deux.', 'La règle est un seuil : partout où le résultat de vivid light tombe sous cinquante pour cent, hard mix rend du noir ; partout où il atteint cinquante pour cent ou plus, hard mix rend du blanc.', "Rien d'autre ne survit à la coupe — aucun gris, aucun demi-ton, aucune pente douce, juste le verdict de la soudure durci en deux valeurs par canal."], ["Le seuil cache un test plus simple, et l'arithmétique est exacte : un canal sort blanc précisément quand l'arrière-plan et la couleur supérieure totalisent un ou plus.", "Additionnez les deux couches canal par canal et comparez la somme à un : sous un, noir ; à exactement un, elle bascule au blanc ; au-dessus d'un, blanc.", 'Parce que le test se fait canal par canal, hard mix est séparable — mais la réponse de chaque canal est une pièce déjà tombée : zéro ou un, sans mémoire de combien le vote était serré.'], ['Trois canaux, deux valeurs chacun : une image hard mix peut contenir au plus huit couleurs — noir, blanc, rouge, vert, bleu, cyan, magenta et jaune.', "Il assombrit et éclaire à la fois de la façon la plus grossière possible : un canal un cheveu sous la ligne tombe jusqu'au noir, et un canal un cheveu au-dessus saute jusqu'au blanc.", "Les dégradés deviennent des cartes aux bords durs de la somme, les photographies deviennent des affiches binaires austères par canal, et toute trace d'ombrage entre les pôles est jetée.", "Adobe le classe au bout féroce du groupe de contraste, et le classement est honnête : c'est du contraste avec rien qui reste entre ses extrêmes."], ["Hard mix n'a aucune couleur neutre : à cinquante pour cent de gris, vivid light rendrait l'arrière-plan intact, mais hard mix seuille tout ce qu'on lui donne, donc l'arrière-plan sort quand même noir ou blanc — lui-même seulement s'il l'était déjà.", "Comme dissolve, la réponse honnête à la question du neutre est qu'il n'y en a pas.", "Hard mix n'est jamais entré dans la spécification du web, ni dans la liste de fusion du PDF ; c'est un natif de Photoshop, transporté dans les éditeurs qui reflètent l'étagère de Photoshop.", "Son seuil est une unité de l'ancienne plage : dans les données HDR, les valeurs d'arrière-plan loin au-delà d'un franchissent presque toujours la ligne et l'image s'effondre vers le blanc — et Photoshop garde hard mix hors de son mode trente-deux bits.", "Ensuite, l'atlas passe des seuils aux distances, et mesure combien deux couleurs sont éloignées.", 'Difference.']]
ES = [['Hard mix toma vivid light — la soldadura de burn y dodge — y posteriza su respuesta: cada canal sale o negro o blanco, nada en medio.', 'La regla es un umbral: donde el resultado de vivid light cae bajo cincuenta por ciento, hard mix devuelve negro; donde alcanza cincuenta por ciento o más, hard mix devuelve blanco.', 'Nada más sobrevive al corte: sin grises, sin medios tonos, sin pendientes suaves, solo el veredicto de la soldadura endurecido en dos valores por canal.'], ['El umbral esconde una prueba más simple, y la aritmética es exacta: un canal sale blanco precisamente cuando el fondo y el color superior suman uno o más.', 'Suma las dos capas canal por canal y compara la suma con uno: bajo uno, negro; en exactamente uno, se inclina al blanco; sobre uno, blanco.', 'Como la prueba corre canal por canal, hard mix es separable — pero la respuesta de cada canal es una moneda ya caída: cero o uno, sin memoria de lo ajustado que fue el voto.'], ['Tres canales, dos valores cada uno: una imagen hard mix puede contener como máximo ocho colores — negro, blanco, rojo, verde, azul, cian, magenta y amarillo.', 'Oscurece y aclara a la vez de la manera más cruda posible: un canal un pelo bajo la línea cae todo el camino hasta el negro, y un canal un pelo sobre ella salta todo el camino hasta el blanco.', 'Los degradados se vuelven mapas de bordes duros de la suma, las fotografías se vuelven pósteres austeros de dos tonos por canal, y todo rastro de sombreado entre los polos se descarta.', 'Adobe lo archiva en el extremo feroz del grupo de contraste, y el archivo es honesto: es contraste sin nada que quede entre sus extremos.'], ['Hard mix no tiene color neutro: con cincuenta por ciento de gris, vivid light devolvería el fondo intacto, pero hard mix umbraliza lo que sea que reciba, así que el fondo sale de todos modos negro o blanco — sí mismo solo si ya lo era.', 'Como dissolve, la respuesta honesta a la pregunta del neutro es que no hay ninguno.', 'Hard mix nunca entró en la especificación de la web, ni en la lista de fusión del PDF; es un nativo de Photoshop, llevado a los editores que reflejan el estante de Photoshop.', 'Su umbral es una unidad del rango antiguo: en datos HDR, los valores de fondo muy pasados de uno casi siempre superan la línea y la imagen colapsa hacia el blanco — y Photoshop mantiene hard mix fuera de su modo de treinta y dos bits.', 'A continuación, el atlas pasa de los umbrales a las distancias, y mide qué tan lejos están dos colores.', 'Difference.']]
IT = [['Hard mix prende vivid light — la saldatura burn-e-dodge — e posterizza la sua risposta: ogni canale esce o nero o bianco, niente in mezzo.', 'La regola è una soglia: dove il risultato di vivid light cade sotto il cinquanta per cento, hard mix restituisce nero; dove raggiunge il cinquanta per cento o più, hard mix restituisce bianco.', "Nient'altro sopravvive al taglio: nessun grigio, nessun mezzotono, nessuna pendenza dolce, solo il verdetto della saldatura indurito in due valori per canale."], ["La soglia nasconde un test più semplice, e l'aritmetica è esatta: un canale esce bianco precisamente quando lo sfondo e il colore superiore sommano a uno o più.", 'Somma i due strati canale per canale e confronta la somma con uno: sotto uno, nero; a esattamente uno, si ribalta al bianco; sopra uno, bianco.', 'Poiché il test corre canale per canale, hard mix è separabile — ma la risposta di ogni canale è una moneta già caduta: zero o uno, senza memoria di quanto il voto fosse vicino.'], ["Tre canali, due valori ciascuno: un'immagine hard mix può contenere al massimo otto colori — nero, bianco, rosso, verde, blu, ciano, magenta e giallo.", 'Scurisce e schiarisce insieme nel modo più rozzo possibile: un canale un pelo sotto la linea cade fino al nero, e un canale un pelo sopra salta fino al bianco.', 'Le sfumature diventano mappe dai bordi duri della somma, le fotografie diventano manifesti austeri a due toni per canale, e ogni traccia di ombreggiatura tra i poli viene scartata.', "Adobe lo archivia all'estremità feroce del gruppo del contrasto, e l'archiviazione è onesta: è contrasto con niente rimasto tra i suoi estremi."], ['Hard mix non ha alcun colore neutro: al cinquanta per cento di grigio, vivid light restituirebbe lo sfondo intatto, ma hard mix soglia qualunque cosa gli venga data, quindi lo sfondo esce comunque nero o bianco — se stesso solo se lo era già.', "Come dissolve, la risposta onesta alla domanda sul neutro è che non ce n'è uno.", "Hard mix non è mai entrato nella specifica del web, né nell'elenco di fusione del PDF; è un nativo di Photoshop, portato negli editor che rispecchiano lo scaffale di Photoshop.", "La sua soglia è un'unità del vecchio intervallo: nei dati HDR, i valori di sfondo ben oltre uno superano quasi sempre la linea e l'immagine collassa verso il bianco — e Photoshop tiene hard mix fuori dal suo modo a trentadue bit.", "Poi, l'atlante passa dalle soglie alle distanze, e misura quanto due colori siano lontani.", 'Difference.']]
PT_BR = [['Hard mix pega o vivid light — a solda de burn e dodge — e posteriza sua resposta: cada canal sai ou preto ou branco, nada no meio.', 'A regra é um limiar: onde o resultado do vivid light cai abaixo de cinquenta por cento, o hard mix devolve preto; onde ele alcança cinquenta por cento ou mais, o hard mix devolve branco.', 'Nada mais sobrevive ao corte — sem cinzas, sem meios-tons, sem rampas suaves, apenas o veredito da solda endurecido em dois valores por canal.'], ['O limiar esconde um teste mais simples, e a aritmética é exata: um canal sai branco precisamente quando o fundo e a cor superior somam um ou mais.', 'Some as duas camadas canal por canal e compare a soma a um: abaixo de um, preto; em exatamente um, ela vira para o branco; acima de um, branco.', 'Como o teste roda canal por canal, hard mix é separável — mas a resposta de cada canal é uma moeda já caída: zero ou um, sem memória de quão apertado foi o voto.'], ['Três canais, dois valores cada: uma imagem hard mix pode conter no máximo oito cores — preto, branco, vermelho, verde, azul, ciano, magenta e amarelo.', 'Ele escurece e clareia ao mesmo tempo da maneira mais crua possível: um canal um fio abaixo da linha cai todo o caminho até o preto, e um canal um fio acima dela salta todo o caminho até o branco.', 'Gradientes viram mapas de bordas duras da soma, fotografias viram pôsteres austeros de dois tons por canal, e todo traço de sombreamento entre os polos é descartado.', 'A Adobe o arquiva na ponta feroz do grupo de contraste, e o arquivamento é honesto: é contraste sem nada restando entre seus extremos.'], ['Hard mix não tem cor neutra: com cinquenta por cento de cinza, o vivid light devolveria o fundo intacto, mas o hard mix limiariza o que quer que receba, então o fundo sai de qualquer jeito preto ou branco — ele mesmo apenas se já era.', 'Como o dissolve, a resposta honesta à pergunta do neutro é que não há nenhum.', 'Hard mix nunca entrou na especificação da web, nem na lista de mesclagem do PDF; é um nativo do Photoshop, levado aos editores que espelham a prateleira do Photoshop.', 'Seu limiar é uma unidade da faixa antiga: em dados HDR, valores de fundo muito além de um quase sempre cruzam a linha e a imagem colapsa para o branco — e o Photoshop mantém o hard mix fora de seu modo de trinta e dois bits.', 'A seguir, o atlas passa dos limiares às distâncias, e mede quão distantes duas cores estão.', 'Difference.']]
PT_PT = [['Hard mix pega no vivid light — a solda de burn e dodge — e posteriza a sua resposta: cada canal sai ou preto ou branco, nada no meio.', 'A regra é um limiar: onde o resultado do vivid light cai abaixo de cinquenta por cento, o hard mix devolve preto; onde atinge cinquenta por cento ou mais, o hard mix devolve branco.', 'Nada mais sobrevive ao corte — sem cinzentos, sem meios-tons, sem rampas suaves, apenas o veredicto da solda endurecido em dois valores por canal.'], ['O limiar esconde um teste mais simples, e a aritmética é exacta: um canal sai branco precisamente quando o fundo e a cor superior somam um ou mais.', 'Some-se as duas camadas canal por canal e compare-se a soma a um: abaixo de um, preto; em exactamente um, inclina-se para o branco; acima de um, branco.', 'Como o teste corre canal por canal, hard mix é separável — mas a resposta de cada canal é uma moeda já caída: zero ou um, sem memória de quão renhido foi o voto.'], ['Três canais, dois valores cada: uma imagem hard mix pode conter no máximo oito cores — preto, branco, vermelho, verde, azul, ciano, magenta e amarelo.', 'Escurece e clareia ao mesmo tempo da maneira mais crua possível: um canal um fio abaixo da linha cai todo o caminho até ao preto, e um canal um fio acima dela salta todo o caminho até ao branco.', 'Os gradientes tornam-se mapas de bordos duros da soma, as fotografias tornam-se cartazes austeros de dois tons por canal, e todo o vestígio de sombreamento entre os polos é descartado.', 'A Adobe arquiva-o na ponta feroz do grupo de contraste, e o arquivamento é honesto: é contraste sem nada restar entre os seus extremos.'], ['Hard mix não tem cor neutra: com cinquenta por cento de cinzento, o vivid light devolveria o fundo intacto, mas o hard mix está a limiarizar tudo o que lhe é dado, pelo que o fundo sai de qualquer maneira preto ou branco — ele mesmo apenas se já o era.', 'Como o dissolve, a resposta honesta à pergunta do neutro é que não há nenhum.', 'Hard mix nunca entrou na especificação da web, nem na lista de fusão do PDF; é um nativo do Photoshop, levado aos editores que espelham a prateleira do Photoshop.', 'O seu limiar é uma unidade da gama antiga: em dados HDR, valores de fundo muito além de um quase sempre cruzam a linha e a imagem colapsa para o branco — e o Photoshop mantém o hard mix fora do seu modo de trinta e dois bits.', 'A seguir, o atlas passa dos limiares às distâncias, e mede quão distantes duas cores estão.', 'Difference.']]
ZH = [['Hard mix 取来 vivid light——那道 burn 与 dodge 的焊缝——并把它的答案海报化：每个通道要么出黑，要么出白，中间什么都没有。', '规则是一个阈值：vivid light 的结果凡是低于百分之五十的地方，hard mix 返回黑；凡是达到百分之五十或更高的地方，hard mix 返回白。', '没有别的东西能活过这一刀——没有灰色，没有半色调，没有平缓的斜坡，只有焊缝的裁决被硬化成每通道两个值。'], ['这个阈值藏着一个更简单的检验，而且算术是精确的：一个通道恰好在背景与顶层颜色之和为一或更大时出白。', '逐通道把两层相加，并把和与一比较：小于一，黑；恰好等于一，它翻向白；大于一，白。', '因为检验逐通道进行，hard mix 是可分离的——但每个通道的答案是一枚已经落地的硬币：零或一，不记得投票有多接近。'], ['三个通道，每个两个值：一幅 hard mix 画面最多可以容纳八种颜色——黑、白、红、绿、蓝、青、品红和黄。', '它以最粗糙的方式同时变暗和变亮：一条线以下一根头发丝的通道一路落到黑，一条线以上一根头发丝的通道一路跳到白。', '渐变变成和的硬边地图，照片变成每通道鲜明的双色海报，两极之间的每一丝阴影渐变都被丢弃。', 'Adobe 把它归档在对比度组凶猛的一端，这个归档是诚实的：这是极端之间什么都不剩的对比度。'], ['Hard mix 没有中性色：在百分之五十灰处，vivid light 本会把背景原封不动地交还，但 hard mix 会对交给它的一切做阈值处理，所以背景仍然出黑或出白——只有它本来就是时，才是它自己。', '像 dissolve 一样，对中性问题的诚实回答是：没有。', 'Hard mix 从未进入网络规范，也未进入 PDF 的混合列表；它是 Photoshop 的原生模式，被带进那些模仿 Photoshop 货架的编辑器。', '它的阈值是旧范围的一个单位：在 HDR 数据中，远远超过一的背景值几乎总是越过这条线，画面向白色坍塌——因此 Photoshop 把 hard mix 排除在其三十二位模式之外。', '接下来，图集从阈值转向距离，测量两种颜色相距多远。', 'Difference。']]
PA = [['Hard mix, vivid light — burn-ਅਤੇ-dodge ਵੇਲਡ — ਨੂੰ ਲੈਂਦਾ ਹੈ ਅਤੇ ਇਸ ਦੇ ਜਵਾਬ ਨੂੰ ਪੋਸਟਰਾਈਜ਼ ਕਰਦਾ ਹੈ: ਹਰ ਚੈਨਲ ਜਾਂ ਕਾਲਾ ਜਾਂ ਚਿੱਟਾ ਨਿਕਲਦਾ ਹੈ, ਵਿਚਕਾਰ ਕੁਝ ਨਹੀਂ।', 'ਨਿਯਮ ਇੱਕ ਥ੍ਰੈਸ਼ਹੋਲਡ ਹੈ: ਜਿੱਥੇ vivid light ਦਾ ਨਤੀਜਾ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਹੇਠਾਂ ਡਿੱਗਦਾ ਹੈ, hard mix ਕਾਲਾ ਵਾਪਸ ਕਰਦਾ ਹੈ; ਜਿੱਥੇ ਇਹ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਜਾਂ ਵੱਧ ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ, hard mix ਚਿੱਟਾ ਵਾਪਸ ਕਰਦਾ ਹੈ।', 'ਹੋਰ ਕੁਝ ਕੱਟ ਤੋਂ ਨਹੀਂ ਬਚਦਾ — ਕੋਈ ਸਲੇਟੀ ਨਹੀਂ, ਕੋਈ ਅੱਧੇ ਟੋਨ ਨਹੀਂ, ਕੋਈ ਨਰਮ ਢਲਾਨਾਂ ਨਹੀਂ, ਸਿਰਫ਼ ਵੇਲਡ ਦਾ ਫੈਸਲਾ ਹਰ ਚੈਨਲ ਲਈ ਦੋ ਮੁੱਲਾਂ ਵਿੱਚ ਸਖ਼ਤ ਹੋਇਆ।'], ['ਥ੍ਰੈਸ਼ਹੋਲਡ ਇੱਕ ਸਰਲ ਟੈਸਟ ਲੁਕਾਉਂਦਾ ਹੈ, ਅਤੇ ਅੰਕਗਣਿਤ ਠੀਕ ਹੈ: ਇੱਕ ਚੈਨਲ ਠੀਕ ਉਦੋਂ ਚਿੱਟਾ ਨਿਕਲਦਾ ਹੈ ਜਦੋਂ ਬੈਕਡ੍ਰੌਪ ਅਤੇ ਉੱਪਰਲੇ ਰੰਗ ਦਾ ਜੋੜ ਇੱਕ ਜਾਂ ਵੱਧ ਹੁੰਦਾ ਹੈ।', 'ਦੋ ਪਰਤਾਂ ਨੂੰ ਚੈਨਲ-ਦਰ-ਚੈਨਲ ਜੋੜੋ ਅਤੇ ਜੋੜ ਦੀ ਤੁਲਨਾ ਇੱਕ ਨਾਲ ਕਰੋ: ਇੱਕ ਤੋਂ ਹੇਠਾਂ, ਕਾਲਾ; ਠੀਕ ਇੱਕ ਤੇ, ਇਹ ਚਿੱਟੇ ਵੱਲ ਝੁਕਦਾ ਹੈ; ਇੱਕ ਤੋਂ ਉੱਪਰ, ਚਿੱਟਾ।', 'ਕਿਉਂਕਿ ਟੈਸਟ ਚੈਨਲ-ਦਰ-ਚੈਨਲ ਚੱਲਦਾ ਹੈ, hard mix ਵੱਖਰਾ ਹੈ — ਪਰ ਹਰ ਚੈਨਲ ਦਾ ਜਵਾਬ ਇੱਕ ਸਿੱਕਾ ਹੈ ਜੋ ਪਹਿਲਾਂ ਹੀ ਡਿੱਗ ਚੁੱਕਾ ਹੈ: ਜ਼ੀਰੋ ਜਾਂ ਇੱਕ, ਵੋਟ ਕਿੰਨੀ ਨੇੜੇ ਸੀ ਇਸ ਦੀ ਕੋਈ ਯਾਦ ਨਹੀਂ।'], ['ਤਿੰਨ ਚੈਨਲ, ਹਰ ਇੱਕ ਦੇ ਦੋ ਮੁੱਲ: ਇੱਕ hard mix ਤਸਵੀਰ ਵੱਧ ਤੋਂ ਵੱਧ ਅੱਠ ਰੰਗ ਰੱਖ ਸਕਦੀ ਹੈ — ਕਾਲਾ, ਚਿੱਟਾ, ਲਾਲ, ਹਰਾ, ਨੀਲਾ, ਸਿਆਨ, ਮੈਜੈਂਟਾ ਅਤੇ ਪੀਲਾ।', 'ਇਹ ਸਭ ਤੋਂ ਕੱਚੇ ਤਰੀਕੇ ਨਾਲ ਇੱਕੋ ਵਾਰ ਹਨੇਰਾ ਅਤੇ ਚਮਕਦਾਰ ਕਰਦਾ ਹੈ: ਲਾਈਨ ਤੋਂ ਵਾਲ ਜਿੰਨਾ ਹੇਠਾਂ ਚੈਨਲ ਸਾਰਾ ਰਸਤਾ ਕਾਲੇ ਤੱਕ ਡਿੱਗਦਾ ਹੈ, ਅਤੇ ਇਸ ਤੋਂ ਵਾਲ ਜਿੰਨਾ ਉੱਪਰ ਚੈਨਲ ਸਾਰਾ ਰਸਤਾ ਚਿੱਟੇ ਤੱਕ ਛਾਲ ਮਾਰਦਾ ਹੈ।', 'ਗ੍ਰੇਡੀਐਂਟ ਜੋੜ ਦੇ ਸਖ਼ਤ-ਕਿਨਾਰੇ ਵਾਲੇ ਨਕਸ਼ੇ ਬਣ ਜਾਂਦੇ ਹਨ, ਫੋਟੋਆਂ ਹਰ ਚੈਨਲ ਲਈ ਸਖ਼ਤ ਦੋ-ਟੋਨ ਪੋਸਟਰ ਬਣ ਜਾਂਦੀਆਂ ਹਨ, ਅਤੇ ਖੰਭਿਆਂ ਵਿਚਕਾਰ ਛਾਂ ਦਾ ਹਰ ਨਿਸ਼ਾਨ ਸੁੱਟ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ।', 'Adobe ਇਸ ਨੂੰ ਕੰਟ੍ਰਾਸਟ ਸਮੂਹ ਦੇ ਭਿਆਨਕ ਸਿਰੇ ਤੇ ਫਾਈਲ ਕਰਦਾ ਹੈ, ਅਤੇ ਫਾਈਲਿੰਗ ਇਮਾਨਦਾਰ ਹੈ: ਇਹ ਕੰਟ੍ਰਾਸਟ ਹੈ ਜਿਸ ਦੇ ਸਿਰਿਆਂ ਵਿਚਕਾਰ ਕੁਝ ਨਹੀਂ ਬਚਿਆ।'], ['Hard mix ਦਾ ਕੋਈ ਨਿਰਪੱਖ ਰੰਗ ਨਹੀਂ ਹੈ: ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਤੇ, vivid light ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਅਛੂਤਾ ਵਾਪਸ ਕਰ ਦਿੰਦਾ, ਪਰ hard mix ਜੋ ਵੀ ਇਸ ਨੂੰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ ਉਸ ਨੂੰ ਥ੍ਰੈਸ਼ਹੋਲਡ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਬੈਕਡ੍ਰੌਪ ਫਿਰ ਵੀ ਕਾਲਾ ਜਾਂ ਚਿੱਟਾ ਨਿਕਲਦਾ ਹੈ — ਆਪਣੇ ਆਪ ਸਿਰਫ਼ ਜੇ ਇਹ ਪਹਿਲਾਂ ਹੀ ਸੀ।', 'Dissolve ਵਾਂਗ, ਨਿਰਪੱਖ ਸਵਾਲ ਦਾ ਇਮਾਨਦਾਰ ਜਵਾਬ ਇਹ ਹੈ ਕਿ ਕੋਈ ਨਹੀਂ ਹੈ।', 'Hard mix ਕਦੇ ਵੈੱਬ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਵਿੱਚ ਨਹੀਂ ਆਇਆ, ਨਾ ਹੀ PDF ਦੀ ਮਿਸ਼ਰਣ ਸੂਚੀ ਵਿੱਚ; ਇਹ Photoshop ਦਾ ਮੂਲ ਹੈ, ਉਹਨਾਂ ਸੰਪਾਦਕਾਂ ਵਿੱਚ ਲਿਜਾਇਆ ਗਿਆ ਜੋ Photoshop ਦੀ ਸ਼ੈਲਫ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹਨ।', 'ਇਸ ਦਾ ਥ੍ਰੈਸ਼ਹੋਲਡ ਪੁਰਾਣੀ ਰੇਂਜ ਦੀ ਇੱਕ ਇਕਾਈ ਹੈ: HDR ਡੇਟਾ ਵਿੱਚ, ਇੱਕ ਤੋਂ ਬਹੁਤ ਅੱਗੇ ਗਏ ਬੈਕਡ੍ਰੌਪ ਮੁੱਲ ਲਗਭਗ ਹਮੇਸ਼ਾ ਲਾਈਨ ਪਾਰ ਕਰਦੇ ਹਨ ਅਤੇ ਤਸਵੀਰ ਚਿੱਟੇ ਵੱਲ ਢਹਿ ਜਾਂਦੀ ਹੈ — ਅਤੇ Photoshop hard mix ਨੂੰ ਆਪਣੇ ਬੱਤੀ-ਬਿਟ ਮੋਡ ਤੋਂ ਬਾਹਰ ਰੱਖਦਾ ਹੈ।', 'ਅੱਗੇ, ਐਟਲਸ ਥ੍ਰੈਸ਼ਹੋਲਡਾਂ ਤੋਂ ਦੂਰੀਆਂ ਵੱਲ ਮੁੜਦਾ ਹੈ, ਅਤੇ ਮਾਪਦਾ ਹੈ ਕਿ ਦੋ ਰੰਗ ਕਿੰਨੇ ਦੂਰ ਹਨ।', 'Difference।']]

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
        with open(os.path.join(SUBS, f"hard-mix.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "hard-mix.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Vivid Light, Posterized', 2: 'The Sum Decides', 3: 'Eight Colors at Most', 4: 'No Neutral Color'}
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
