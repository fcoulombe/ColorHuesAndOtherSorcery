"""Subtitles for the Linear Burn episode — What is Linear Burn?

Created Dec 30, 2026, with the episode (Ep137 of the 172-episode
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

Outputs: subtitles/linear-burn.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/linear-burn.en.studio.srt (English, pre-shifted by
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


# Linear Burn (Ep137) subtitle translations — sentence-aligned
# to the English beats (5/5/4/8). Machine drafts for owner review.
FR = [['Linear Burn est Color Burn avec la division retirée.', 'Ajoutez les deux couleurs, canal par canal — puis soustrayez un : toute la gamme, une fois.', 'Cette soustraction est la brûlure.', "Un calque supérieur blanc ajoute une gamme entière et la retire aussitôt, donc le blanc est la couleur neutre de ce mode, et l'arrière-plan traverse intact.", "Tout ce qui est moins que blanc laisse la somme en déficit, et l'arrière-plan s'assombrit d'exactement ce déficit — jusqu'à atteindre le plancher."], ['Le plancher arrive tôt, et il arrive souvent.', "Deux gris moyens — un demi plus un demi, moins un — font zéro : du noir, à partir de deux couleurs qui n'en étaient nulle part proches.", "Placez Linear Burn à côté de Multiply, l'assombrisseur plus doux qui attend plus loin dans cet atlas, et la soustraction est plus sombre à chaque fois : pour deux valeurs quelconques dans la gamme, la somme moins un ne dépasse jamais le produit.", "Les deux ne s'accordent que lorsqu'un côté est blanc.", "Partout ailleurs, la soustraction gagne, parce qu'elle dépense la luminosité de l'arrière-plan à un taux fixe plutôt que proportionnel."], ["Contrairement à Darken et Color Burn, Linear Burn n'est jamais entré dans la spécification du web, ni dans la liste de fusion du PDF.", "C'est un natif de Photoshop, classé dans le groupe d'assombrissement à côté de ses cousins, et transporté dans Gimp, Krita et les autres éditeurs qui reflètent l'étagère de Photoshop.", "Son arithmétique est celle de la famille additive, exécutée à l'envers : Linear Dodge — que cette série a rencontré sous le nom de Plus, dans la section alpha — additionne les calques et ne soustrait rien.", "Linear Burn est cette même somme avec toute la gamme retirée; dit dans l'autre sens, c'est l'arrière-plan moins le complément de la couleur supérieure."], ["Dans les données linéaires, l'addition elle-même est chez elle : ajouter de la lumière est la seule chose à quoi servent les valeurs linéaires.", "Ce qui date le mode, c'est la constante.", 'Soustraire un signifie soustraire une unité de gamme.', 'Dans un éditeur huit bits, un est le blanc, et la brûlure est totale.', "Dans une scène H D R, un pixel peut contenir cent, et soustraire un ne roussit presque rien — la profondeur de la brûlure reste clouée à l'ancien point blanc pendant que la gamme de la scène grandit au-delà.", "Photoshop garde le mode hors de sa liste trente-deux bits, et la formule explique l'exil.", "Ensuite, l'atlas cesse de juger les canaux un à la fois, et met la couleur entière en procès.", 'Darker Color.']]
ES = [['Linear Burn es Color Burn con la división eliminada.', 'Suma los dos colores, canal por canal — luego resta uno: todo el rango, una vez.', 'Esa resta es la quemadura.', 'Una capa superior blanca añade un rango completo y lo retira de nuevo, así que el blanco es el color neutro de este modo, y el fondo pasa intacto.', 'Cualquier cosa menor que el blanco deja la suma corta, y el fondo se oscurece exactamente en ese déficit — hasta llegar al suelo.'], ['El suelo llega temprano, y llega a menudo.', 'Dos grises medios — un medio más un medio, menos uno — hacen cero: negro, a partir de dos colores que no estaban ni cerca de él.', 'Pon Linear Burn junto a Multiply, el oscurecedor más suave que espera más adelante en este atlas, y la resta es más oscura cada vez: para dos valores cualesquiera en el rango, la suma menos uno nunca supera el producto.', 'Los dos solo coinciden cuando un lado es blanco.', 'En cualquier otro lugar gana la resta, porque gasta el brillo del fondo a una tasa fija en lugar de una proporcional.'], ['A diferencia de Darken y Color Burn, Linear Burn nunca llegó a la especificación de la web, ni a la lista de fusión del PDF.', 'Es un nativo de Photoshop, archivado en el grupo de oscurecimiento junto a sus primos, y llevado a Gimp, Krita y los demás editores que reflejan el estante de Photoshop.', 'Su aritmética es la de la familia aditiva, ejecutada al revés: Linear Dodge — que esta serie conoció como Plus, en la sección alfa — suma las capas y no resta nada.', 'Linear Burn es esa misma suma con todo el rango retirado; dicho al revés, es el fondo menos el complemento del color superior.'], ['En datos lineales, la suma en sí está en casa: sumar luz es para lo único que sirven los valores lineales.', 'Lo que fecha el modo es la constante.', 'Restar uno significa restar una unidad de rango.', 'En un editor de ocho bits, uno es blanco, y la quemadura es total.', 'En una escena H D R un píxel puede contener cien, y restar uno no chamusca casi nada — la profundidad de la quemadura se queda clavada en el antiguo punto blanco mientras el rango de la escena crece más allá.', 'Photoshop mantiene el modo fuera de su lista de treinta y dos bits, y la fórmula explica el exilio.', 'A continuación, el atlas deja de juzgar los canales uno a uno, y pone el color entero en juicio.', 'Darker Color.']]
IT = [['Linear Burn è Color Burn con la divisione tolta.', "Somma i due colori, canale per canale — poi sottrai uno: l'intero intervallo, una volta.", 'Quella sottrazione è la bruciatura.', 'Un livello superiore bianco aggiunge un intero intervallo e lo ritoglie, quindi il bianco è il colore neutro di questo modo, e lo sfondo passa intatto.', 'Qualsiasi cosa meno del bianco lascia la somma in difetto, e lo sfondo si scurisce esattamente di quel difetto — fino a raggiungere il pavimento.'], ['Il pavimento arriva presto, e arriva spesso.', 'Due grigi medi — un mezzo più un mezzo, meno uno — fanno zero: nero, da due colori che non gli erano affatto vicini.', "Metti Linear Burn accanto a Multiply, lo scurente più gentile che aspetta più avanti in questo atlante, e la sottrazione è più scura ogni volta: per due valori qualsiasi nell'intervallo, la somma meno uno non supera mai il prodotto.", 'I due concordano solo quando un lato è bianco.', 'Ovunque altrove vince la sottrazione, perché spende la luminosità dello sfondo a un tasso fisso invece che proporzionale.'], ['A differenza di Darken e Color Burn, Linear Burn non è mai entrato nella specifica del web, né nella lista di fusione del PDF.', 'È un nativo di Photoshop, archiviato nel gruppo di scurimento accanto ai suoi cugini, e portato in Gimp, Krita e gli altri editor che rispecchiano lo scaffale di Photoshop.', 'La sua aritmetica è quella della famiglia additiva, eseguita al contrario: Linear Dodge — che questa serie ha incontrato come Plus, nella sezione alfa — somma i livelli e non sottrae niente.', "Linear Burn è quella stessa somma con l'intero intervallo ritirato; detto al contrario, è lo sfondo meno il complemento del colore superiore."], ["Nei dati lineari, la somma stessa è a casa: aggiungere luce è l'unica cosa a cui servono i valori lineari.", 'Ciò che data il modo è la costante.', "Sottrarre uno significa sottrarre un'unità di intervallo.", 'In un editor a otto bit, uno è bianco, e la bruciatura è totale.', "In una scena H D R un pixel può contenere cento, e sottrarre uno non bruciacchia quasi niente — la profondità della bruciatura resta inchiodata al vecchio punto di bianco mentre l'intervallo della scena cresce oltre.", "Photoshop tiene il modo fuori dalla sua lista a trentadue bit, e la formula spiega l'esilio.", "Poi, l'atlante smette di giudicare i canali uno alla volta, e mette l'intero colore sotto processo.", 'Darker Color.']]
PT_BR = [['Linear Burn é Color Burn com a divisão removida.', 'Some as duas cores, canal por canal — depois subtraia um: toda a faixa, uma vez.', 'Essa subtração é a queimadura.', 'Uma camada superior branca adiciona uma faixa inteira e a retira de novo, então o branco é a cor neutra deste modo, e o fundo passa intocado.', 'Qualquer coisa menor que o branco deixa a soma aquém, e o fundo escurece exatamente nesse déficit — até atingir o piso.'], ['O piso chega cedo, e chega com frequência.', 'Dois cinzas médios — um meio mais um meio, menos um — fazem zero: preto, a partir de duas cores que não estavam nem perto dele.', 'Coloque Linear Burn ao lado de Multiply, o escurecedor mais suave que espera mais adiante neste atlas, e a subtração é mais escura todas as vezes: para quaisquer dois valores na faixa, a soma menos um nunca excede o produto.', 'Os dois só concordam quando um lado é branco.', 'Em qualquer outro lugar, a subtração vence, porque gasta o brilho do fundo a uma taxa fixa em vez de proporcional.'], ['Ao contrário de Darken e Color Burn, Linear Burn nunca entrou na especificação da web, nem na lista de mesclagem do PDF.', 'É um nativo do Photoshop, arquivado no grupo de escurecimento ao lado de seus primos, e levado para Gimp, Krita e os outros editores que espelham a prateleira do Photoshop.', 'Sua aritmética é a da família aditiva, executada ao contrário: Linear Dodge — que esta série conheceu como Plus, na seção alfa — soma as camadas e não subtrai nada.', 'Linear Burn é essa mesma soma com toda a faixa retirada; dito ao contrário, é o fundo menos o complemento da cor superior.'], ['Em dados lineares, a própria soma está em casa: somar luz é a única coisa para a qual os valores lineares servem.', 'O que data o modo é a constante.', 'Subtrair um significa subtrair uma unidade de faixa.', 'Em um editor de oito bits, um é branco, e a queimadura é total.', 'Em uma cena H D R, um pixel pode conter cem, e subtrair um não chamusca quase nada — a profundidade da queimadura fica pregada no antigo ponto branco enquanto a faixa da cena cresce além dele.', 'O Photoshop mantém o modo fora de sua lista de trinta e dois bits, e a fórmula explica o exílio.', 'A seguir, o atlas para de julgar os canais um de cada vez, e coloca a cor inteira em julgamento.', 'Darker Color.']]
PT_PT = [['Linear Burn é Color Burn com a divisão de fora.', 'Some as duas cores, canal a canal — depois subtraia um: a gama inteira, uma vez.', 'Essa subtracção é a queimadura.', 'Uma camada de cima branca junta uma gama inteira e volta a tirá-la, por isso o branco é a cor neutra deste modo, e o fundo atravessa intacto.', 'Qualquer coisa abaixo do branco deixa a soma em falta, e o fundo escurece exactamente nessa falta — até chegar ao chão.'], ['O chão chega cedo, e chega muitas vezes.', 'Dois cinzentos médios — metade mais metade, menos um — fazem zero: preto, a partir de duas cores que não estavam nada perto dele.', 'Ponha Linear Burn ao lado de Multiply, o escurecedor mais suave que espera mais à frente neste atlas, e a subtracção é mais escura de todas as vezes: para quaisquer dois valores na gama, a soma menos um nunca ultrapassa o produto.', 'Os dois só concordam quando um dos lados é branco.', 'Em qualquer outro sítio ganha a subtracção, porque gasta o brilho do fundo a uma taxa fixa em vez de uma proporcional.'], ['Ao contrário de Darken e Color Burn, Linear Burn nunca entrou na especificação da web, nem na lista de mistura do PDF.', 'É um nativo do Photoshop, arquivado no grupo de escurecimento ao lado dos seus primos, e levado para o Gimp, o Krita e os outros editores que espelham a prateleira do Photoshop.', 'A sua aritmética é a da família aditiva, corrida ao contrário: Linear Dodge — que esta série conheceu como Plus, na secção alfa — soma as camadas e não subtrai nada.', 'Linear Burn é essa mesma soma com a gama inteira retirada; dito ao contrário, é o fundo menos o complemento da cor de cima.'], ['Em dados lineares, a própria soma está em casa: somar luz é a única coisa para que servem os valores lineares.', 'O que data o modo é a constante.', 'Subtrair um significa subtrair uma unidade de gama.', 'Num editor de oito bits, um é branco, e a queimadura é total.', 'Numa cena H D R, um píxel pode conter cem, e subtrair um não chamusca quase nada — a profundidade da queimadura fica pregada no antigo ponto branco enquanto a gama da cena cresce para lá dele.', 'O Photoshop mantém o modo fora da sua lista de trinta e dois bits, e a fórmula explica o exílio.', 'A seguir, o atlas deixa de julgar os canais um de cada vez, e põe a cor inteira em julgamento.', 'Darker Color.']]
ZH = [['线性加深就是去掉除法的颜色加深。', '逐个通道把两种颜色相加——然后减去一:整个范围,一次。', '这个减法就是加深。', '白色的顶层加上一个完整的范围,又把它减回去,所以白色是这个模式的中性色,背景原封不动地穿过。', '任何小于白色的值都会让总和不足,背景恰好按不足的量变暗——直到触及地板。'], ['地板来得很早,而且经常来。', '两个中灰——二分之一加二分之一,减去一——得到零:黑色,来自两个离它很远的颜色。', '把线性加深放在正片叠底旁边——那个在本图集后面等待的更温和的变暗模式——减法每次都更暗:对于范围内的任意两个值,和减一从不超过乘积。', '两者只有当一侧是白色时才一致。', '在其他任何地方,减法都获胜,因为它以固定速率而不是比例速率消耗背景的亮度。'], ['与变暗和颜色加深不同,线性加深从未进入网络规范,也没有进入 PDF 混合列表。', '它是 Photoshop 的原生模式,归档在变暗组中,位于其表亲旁边,并被带入 Gimp、Krita 和其他效仿 Photoshop 货架的编辑器。', '它的算术是加色家族的算术,反向运行:线性减淡——本系列在阿尔法部分以相加之名见过它——把图层相加,什么都不减。', '线性加深就是同一个和,再把整个范围减回去;反过来说,它是背景减去顶层颜色的补色。'], ['在线性数据中,加法本身很自在:添加光是线性值唯一的用途。', '让这个模式显老的是那个常数。', '减去一意味着减去一个范围单位。', '在八位编辑器中,一就是白色,加深是彻底的。', '在 H D R 场景中,一个像素可以容纳一百,减去一几乎什么也烧不到——加深的深度钉在旧的白点上,而场景的范围不断增长超过它。', 'Photoshop 把这个模式排除在其三十二位列表之外,而公式解释了这种放逐。', '接下来,图集不再逐个通道地评判,而是把整个颜色送上审判席。', '较暗颜色。']]
PA = [['ਲੀਨੀਅਰ ਬਰਨ ਭਾਗ ਕੱਢਿਆ ਹੋਇਆ ਕਲਰ ਬਰਨ ਹੈ।', 'ਦੋਵਾਂ ਰੰਗਾਂ ਨੂੰ ਚੈਨਲ ਦਰ ਚੈਨਲ ਜੋੜੋ — ਫਿਰ ਇੱਕ ਘਟਾਓ: ਸਾਰੀ ਰੇਂਜ, ਇੱਕ ਵਾਰ।', 'ਉਹ ਘਟਾਅ ਹੀ ਸਾੜ ਹੈ।', 'ਇੱਕ ਚਿੱਟੀ ਉੱਪਰਲੀ ਪਰਤ ਪੂਰੀ ਰੇਂਜ ਜੋੜਦੀ ਹੈ ਅਤੇ ਇਸ ਨੂੰ ਵਾਪਸ ਲੈ ਜਾਂਦੀ ਹੈ, ਇਸ ਲਈ ਚਿੱਟਾ ਇਸ ਮੋਡ ਦਾ ਨਿਰਪੱਖ ਰੰਗ ਹੈ, ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਬਿਨਾਂ ਛੂਹੇ ਲੰਘ ਜਾਂਦਾ ਹੈ।', 'ਚਿੱਟੇ ਤੋਂ ਘੱਟ ਕੋਈ ਵੀ ਚੀਜ਼ ਜੋੜ ਨੂੰ ਘਾਟੇ ਵਿੱਚ ਛੱਡਦੀ ਹੈ, ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਠੀਕ ਉਸੇ ਘਾਟੇ ਨਾਲ ਗੂੜ੍ਹਾ ਹੁੰਦਾ ਹੈ — ਜਦ ਤੱਕ ਇਹ ਫਰਸ਼ ਤੱਕ ਨਾ ਪਹੁੰਚ ਜਾਵੇ।'], ['ਫਰਸ਼ ਜਲਦੀ ਆਉਂਦਾ ਹੈ, ਅਤੇ ਇਹ ਅਕਸਰ ਆਉਂਦਾ ਹੈ।', 'ਦੋ ਮੱਧ ਸਲੇਟੀ — ਅੱਧ ਜੋੜ ਅੱਧ, ਘਟਾਓ ਇੱਕ — ਜ਼ੀਰੋ ਬਣਾਉਂਦੇ ਹਨ: ਕਾਲਾ, ਦੋ ਰੰਗਾਂ ਤੋਂ ਜੋ ਇਸ ਦੇ ਕਿਤੇ ਨੇੜੇ ਨਹੀਂ ਸਨ।', 'ਲੀਨੀਅਰ ਬਰਨ ਨੂੰ ਮਲਟੀਪਲਾਈ ਦੇ ਨਾਲ ਰੱਖੋ, ਇਸ ਐਟਲਸ ਵਿੱਚ ਅੱਗੇ ਉਡੀਕਦਾ ਨਰਮ ਗੂੜ੍ਹਾ ਕਰਨ ਵਾਲਾ, ਅਤੇ ਘਟਾਅ ਹਰ ਵਾਰ ਗੂੜ੍ਹਾ ਹੁੰਦਾ ਹੈ: ਰੇਂਜ ਵਿੱਚ ਕਿਸੇ ਵੀ ਦੋ ਮੁੱਲਾਂ ਲਈ, ਜੋੜ ਘਟਾਓ ਇੱਕ ਕਦੇ ਗੁਣਨਫਲ ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੁੰਦਾ।', 'ਦੋਵੇਂ ਸਿਰਫ਼ ਉਦੋਂ ਸਹਿਮਤ ਹੁੰਦੇ ਹਨ ਜਦੋਂ ਇੱਕ ਪਾਸਾ ਚਿੱਟਾ ਹੋਵੇ।', 'ਹਰ ਹੋਰ ਥਾਂ ਘਟਾਅ ਜਿੱਤਦਾ ਹੈ, ਕਿਉਂਕਿ ਇਹ ਬੈਕਡ੍ਰੌਪ ਦੀ ਚਮਕ ਨੂੰ ਅਨੁਪਾਤੀ ਦਰ ਦੀ ਬਜਾਏ ਨਿਸ਼ਚਿਤ ਦਰ ਨਾਲ ਖਰਚਦਾ ਹੈ।'], ['ਡਾਰਕਨ ਅਤੇ ਕਲਰ ਬਰਨ ਦੇ ਉਲਟ, ਲੀਨੀਅਰ ਬਰਨ ਕਦੇ ਵੈੱਬ ਦੀ ਸਪੈਸੀਫਿਕੇਸ਼ਨ ਵਿੱਚ, ਜਾਂ PDF ਬਲੈਂਡ ਸੂਚੀ ਵਿੱਚ ਨਹੀਂ ਆਇਆ।', 'ਇਹ ਫੋਟੋਸ਼ਾਪ ਦਾ ਮੂਲ ਨਿਵਾਸੀ ਹੈ, ਆਪਣੇ ਚਚੇਰੇ ਭਰਾਵਾਂ ਦੇ ਨਾਲ ਡਾਰਕਨ ਗਰੁੱਪ ਵਿੱਚ ਰੱਖਿਆ, ਅਤੇ Gimp, Krita ਅਤੇ ਫੋਟੋਸ਼ਾਪ ਦੀ ਸ਼ੈਲਫ ਨੂੰ ਦਰਸਾਉਣ ਵਾਲੇ ਹੋਰ ਸੰਪਾਦਕਾਂ ਵਿੱਚ ਲਿਜਾਇਆ ਗਿਆ।', 'ਇਸ ਦਾ ਅੰਕਗਣਿਤ ਜੋੜ ਵਾਲੇ ਪਰਿਵਾਰ ਦਾ ਹੈ, ਉਲਟਾ ਚਲਾਇਆ: ਲੀਨੀਅਰ ਡੌਜ — ਜਿਸ ਨੂੰ ਇਸ ਲੜੀ ਨੇ ਪਲੱਸ ਵਜੋਂ ਮਿਲਿਆ ਸੀ, ਐਲਫਾ ਭਾਗ ਵਿੱਚ — ਪਰਤਾਂ ਨੂੰ ਜੋੜਦਾ ਹੈ ਅਤੇ ਕੁਝ ਨਹੀਂ ਘਟਾਉਂਦਾ।', 'ਲੀਨੀਅਰ ਬਰਨ ਉਹੀ ਜੋੜ ਹੈ ਜਿਸ ਵਿੱਚੋਂ ਸਾਰੀ ਰੇਂਜ ਵਾਪਸ ਕੱਢੀ ਗਈ ਹੈ; ਦੂਜੇ ਤਰੀਕੇ ਨਾਲ ਕਿਹਾ ਜਾਵੇ, ਇਹ ਬੈਕਡ੍ਰੌਪ ਘਟਾਓ ਉੱਪਰਲੇ ਰੰਗ ਦਾ ਪੂਰਕ ਹੈ।'], ['ਲੀਨੀਅਰ ਡੇਟਾ ਵਿੱਚ, ਜੋੜ ਖੁਦ ਘਰ ਵਿੱਚ ਹੈ: ਰੌਸ਼ਨੀ ਜੋੜਨਾ ਹੀ ਇੱਕੋ ਚੀਜ਼ ਹੈ ਜਿਸ ਲਈ ਲੀਨੀਅਰ ਮੁੱਲ ਹਨ।', 'ਜੋ ਚੀਜ਼ ਮੋਡ ਨੂੰ ਪੁਰਾਣਾ ਬਣਾਉਂਦੀ ਹੈ ਉਹ ਸਥਿਰਾਂਕ ਹੈ।', 'ਇੱਕ ਘਟਾਉਣ ਦਾ ਮਤਲਬ ਹੈ ਰੇਂਜ ਦੀ ਇੱਕ ਇਕਾਈ ਘਟਾਉਣਾ।', 'ਅੱਠ-ਬਿੱਟ ਸੰਪਾਦਕ ਵਿੱਚ, ਇੱਕ ਚਿੱਟਾ ਹੈ, ਅਤੇ ਸਾੜ ਪੂਰਾ ਹੈ।', 'H D R ਸੀਨ ਵਿੱਚ ਇੱਕ ਪਿਕਸਲ ਸੌ ਰੱਖ ਸਕਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਘਟਾਉਣ ਨਾਲ ਲਗਭਗ ਕੁਝ ਨਹੀਂ ਝੁਲਸਦਾ — ਸਾੜ ਦੀ ਡੂੰਘਾਈ ਪੁਰਾਣੇ ਚਿੱਟੇ ਬਿੰਦੂ ਉੱਤੇ ਕੀਲੀ ਰਹਿੰਦੀ ਹੈ ਜਦੋਂ ਕਿ ਸੀਨ ਦੀ ਰੇਂਜ ਇਸ ਤੋਂ ਅੱਗੇ ਵਧਦੀ ਹੈ।', 'ਫੋਟੋਸ਼ਾਪ ਮੋਡ ਨੂੰ ਆਪਣੀ ਬੱਤੀ-ਬਿੱਟ ਸੂਚੀ ਤੋਂ ਬਾਹਰ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਫਾਰਮੂਲਾ ਇਸ ਜਲਾਵਤਨੀ ਦੀ ਵਿਆਖਿਆ ਕਰਦਾ ਹੈ।', 'ਅੱਗੇ, ਐਟਲਸ ਚੈਨਲਾਂ ਨੂੰ ਇੱਕ-ਇੱਕ ਕਰਕੇ ਨਿਰਣਾ ਕਰਨਾ ਬੰਦ ਕਰਦਾ ਹੈ, ਅਤੇ ਸਾਰੇ ਰੰਗ ਨੂੰ ਮੁਕੱਦਮੇ ਵਿੱਚ ਪਾਉਂਦਾ ਹੈ।', 'ਡਾਰਕਰ ਕਲਰ।']]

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
        with open(os.path.join(SUBS, f"linear-burn.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "linear-burn.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Addition, Run Backwards', 2: 'Darker Than Multiply', 3: 'A Photoshop Native', 4: 'The One It Cannot Outgrow'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Linear Burn? ({NAMES[lang]})",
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
