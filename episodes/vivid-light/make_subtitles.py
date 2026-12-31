"""Subtitles for the Vivid Light episode — What is Vivid Light?

Created Dec 30, 2026, with the episode (Ep142 of the 172-episode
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

Outputs: subtitles/vivid-light.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/vivid-light.en.studio.srt (English, pre-shifted by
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


# Vivid Light (Ep142) subtitle translations — sentence-aligned
# to the English beats (4/4/3/6). Machine drafts for owner review.
FR = [["Vivid light n'est pas un mode mais deux, soudés au gris moyen.", "Sous la soudure, c'est color burn ; au-dessus, color dodge — et la couleur supérieure seule décide lequel.", "Une couleur supérieure d'exactement cinquante pour cent de gris est la couture, et la couleur neutre du mode : burn contre un un doublé, et dodge contre un zéro doublé, rendent tous deux l'arrière-plan intact.", "Tout ce que l'atlas a construit sur burn et dodge — les divisions, les serrages, les falaises — est hérité ici, à force double."], ['La construction double la distance de la couleur supérieure à la couture.', "Une valeur supérieure d'un quart est donnée à color burn comme un demi ; une valeur supérieure de trois quarts est donnée à color dodge comme un demi.", 'Donc la moitié basse de la plage supérieure conduit burn de son blanc neutre vers son bout noir, et la moitié haute conduit dodge de son noir neutre vers son bout blanc.', "Aux extrêmes, les parents atteignent leurs propres extrêmes : une couleur supérieure proche du noir brûle presque tout jusqu'au plancher, et une couleur supérieure proche du blanc esquive presque tout jusqu'au plafond — la pleine force des deux modes parents, compressée dans la moitié de la plage chacun."], ['Adobe décrit la soudure dans le langage du contraste : sous le gris moyen, le mode augmente le contraste, comme un burn ; au-dessus, le contraste diminue, comme un dodge.', 'Parce que chaque canal traverse la couture de son côté, un seul pixel coloré peut brûler un canal tout en esquivant un autre — les teintes ne se déplacent pas seulement, elles peuvent se fendre.', "Le résultat est plus féroce que chaque parent seul : la saturation jaillit, les ombres et les hautes lumières s'écrasent toutes deux, et le détail près des extrêmes est divisé au loin des deux directions à la fois."], ["Vivid light n'est jamais entré dans la spécification du web, ni dans la liste de fusion du PDF.", "C'est un natif de Photoshop, classé dans le groupe de contraste à côté d'overlay, soft light et hard light, et transporté dans les éditeurs qui reflètent l'étagère de Photoshop.", 'Ses parents sont des créatures de zéro à un, et la soudure hérite de leur limite : Photoshop ne propose pas vivid light dans son mode trente-deux bits.', "Ce que la soudure achète, c'est une seule course de burn à dodge avec un milieu neutre — le premier mode de l'atlas à clé de gris.", 'Sa soudure sœur dépense la luminosité au lieu du contraste.', 'Linear light.']]
ES = [['Vivid light no es un modo sino dos, soldados en el gris medio.', 'Bajo la soldadura, es color burn; sobre ella, color dodge — y el color superior solo decide cuál.', 'Un color superior de exactamente cincuenta por ciento de gris es la costura, y el color neutro del modo: burn contra un uno duplicado, y dodge contra un cero duplicado, devuelven ambos el fondo intacto.', 'Todo lo que el atlas ha construido sobre burn y dodge — las divisiones, las sujeciones, los acantilados — se hereda aquí, con fuerza doble.'], ['La construcción duplica la distancia del color superior a la costura.', 'Un valor superior de un cuarto se entrega a color burn como un medio; un valor superior de tres cuartos se entrega a color dodge como un medio.', 'Así que la mitad baja del rango superior conduce a burn desde su blanco neutro hacia su extremo negro, y la mitad alta conduce a dodge desde su negro neutro hacia su extremo blanco.', 'En los extremos los padres alcanzan sus propios extremos: un color superior cercano al negro quema casi todo hasta el suelo, y un color superior cercano al blanco esquiva casi todo hasta el techo: la fuerza completa de ambos modos padres, comprimida en la mitad del rango cada uno.'], ['Adobe describe la soldadura en el lenguaje del contraste: bajo el gris medio el modo aumenta el contraste, como un burn; sobre él, el contraste disminuye, como un dodge.', 'Como cada canal cruza la costura por su cuenta, un solo píxel coloreado puede quemar un canal mientras esquiva otro: los tonos no solo se desplazan, pueden partirse.', 'El resultado es más feroz que cualquiera de los padres solo: la saturación se dispara, sombras y luces altas se aplastan ambas, y el detalle cerca de los extremos se divide hasta perderse desde las dos direcciones a la vez.'], ['Vivid light nunca entró en la especificación de la web, ni en la lista de fusión del PDF.', 'Es un nativo de Photoshop, archivado en el grupo de contraste junto a overlay, soft light y hard light, y llevado a los editores que reflejan el estante de Photoshop.', 'Sus padres son criaturas de cero a uno, y la soldadura hereda su límite: Photoshop no ofrece vivid light en su modo de treinta y dos bits.', 'Lo que la soldadura compra es una sola carrera de burn a dodge con un medio neutro: el primer modo del atlas con clave de gris.', 'Su soldadura hermana gasta luminosidad en lugar de contraste.', 'Linear light.']]
IT = [['Vivid light non è un metodo ma due, saldati al grigio medio.', 'Sotto la saldatura, è color burn; sopra, color dodge — e il colore superiore da solo decide quale.', 'Un colore superiore di esattamente il cinquanta per cento di grigio è la cucitura, e il colore neutro del metodo: burn contro un uno raddoppiato, e dodge contro uno zero raddoppiato, restituiscono entrambi lo sfondo intatto.', "Tutto ciò che l'atlante ha costruito su burn e dodge — le divisioni, i serraggi, le scogliere — è ereditato qui, a forza doppia."], ['La costruzione raddoppia la distanza del colore superiore dalla cucitura.', 'Un valore superiore di un quarto viene dato a color burn come un mezzo; un valore superiore di tre quarti viene dato a color dodge come un mezzo.', "Quindi la metà bassa dell'intervallo superiore guida burn dal suo bianco neutro verso la sua estremità nera, e la metà alta guida dodge dal suo nero neutro verso la sua estremità bianca.", 'Agli estremi i genitori raggiungono i propri estremi: un colore superiore vicino al nero brucia quasi tutto fino al pavimento, e un colore superiore vicino al bianco schiva quasi tutto fino al soffitto: la piena forza di entrambi i metodi genitori, compressa in metà intervallo ciascuno.'], ['Adobe descrive la saldatura nel linguaggio del contrasto: sotto il grigio medio il metodo aumenta il contrasto, come un burn; sopra, il contrasto diminuisce, come un dodge.', 'Poiché ogni canale attraversa la cucitura per conto suo, un singolo pixel colorato può bruciare un canale mentre ne schiva un altro: le tinte non si spostano soltanto, possono spaccarsi.', 'Il risultato è più feroce di ciascun genitore da solo: la saturazione schizza, ombre e alte luci si schiacciano entrambe, e il dettaglio vicino agli estremi viene diviso via da entrambe le direzioni insieme.'], ["Vivid light non è mai entrato nella specifica del web, né nell'elenco di fusione del PDF.", 'È un nativo di Photoshop, archiviato nel gruppo del contrasto accanto a overlay, soft light e hard light, e portato negli editor che rispecchiano lo scaffale di Photoshop.', 'I suoi genitori sono creature da zero a uno, e la saldatura eredita il loro limite: Photoshop non offre vivid light nel suo modo a trentadue bit.', "Ciò che la saldatura compra è una singola corsa da burn a dodge con un mezzo neutro: il primo metodo dell'atlante con chiave di grigio.", 'La sua saldatura sorella spende luminosità invece di contrasto.', 'Linear light.']]
PT_BR = [['Vivid light não é um modo, mas dois, soldados no cinza médio.', 'Abaixo da solda, é color burn; acima, color dodge — e a cor superior sozinha decide qual.', 'Uma cor superior de exatamente cinquenta por cento de cinza é a costura, e a cor neutra do modo: burn contra um um duplicado, e dodge contra um zero duplicado, ambos devolvem o fundo intacto.', 'Tudo o que o atlas construiu sobre burn e dodge — as divisões, as prensas, os penhascos — é herdado aqui, com força dobrada.'], ['A construção dobra a distância da cor superior à costura.', 'Um valor superior de um quarto é entregue ao color burn como um meio; um valor superior de três quartos é entregue ao color dodge como um meio.', 'Então a metade inferior da faixa superior conduz o burn do seu branco neutro até sua ponta preta, e a metade superior conduz o dodge do seu preto neutro até sua ponta branca.', 'Nos extremos, os pais alcançam seus próprios extremos: uma cor superior perto do preto queima quase tudo até o chão, e uma cor superior perto do branco esquiva quase tudo até o teto — a força total dos dois modos pais, comprimida em metade da faixa cada um.'], ['A Adobe descreve a solda na linguagem do contraste: abaixo do cinza médio o modo aumenta o contraste, como um burn; acima dele, o contraste diminui, como um dodge.', 'Como cada canal cruza a costura por conta própria, um único pixel colorido pode queimar um canal enquanto esquiva outro — os tons não apenas se deslocam, podem se partir.', 'O resultado é mais feroz que qualquer um dos pais sozinho: a saturação dispara, sombras e realces se esmagam ambos, e o detalhe perto dos extremos é dividido para longe das duas direções ao mesmo tempo.'], ['Vivid light nunca entrou na especificação da web, nem na lista de mesclagem do PDF.', 'É um nativo do Photoshop, arquivado no grupo de contraste ao lado de overlay, soft light e hard light, e levado aos editores que espelham a prateleira do Photoshop.', 'Seus pais são criaturas de zero a um, e a solda herda o limite deles: o Photoshop não oferece vivid light em seu modo de trinta e dois bits.', 'O que a solda compra é uma única corrida de burn a dodge com um meio neutro — o primeiro modo do atlas com chave de cinza.', 'Sua solda irmã gasta brilho em vez de contraste.', 'Linear light.']]
PT_PT = [['Vivid light não é um modo, mas dois, soldados no cinzento médio.', 'Abaixo da solda, é color burn; acima, color dodge — e a cor superior sozinha decide qual.', 'Uma cor superior de exactamente cinquenta por cento de cinzento é a costura, e a cor neutra do modo: burn contra um um duplicado, e dodge contra um zero duplicado, ambos devolvem o fundo intacto.', 'Tudo o que o atlas construiu sobre burn e dodge — as divisões, as prensas, os penhascos — é herdado aqui, com força dobrada.'], ['A construção duplica a distância da cor superior à costura.', 'Um valor superior de um quarto é entregue ao color burn como um meio; um valor superior de três quartos é entregue ao color dodge como um meio.', 'Por isso a metade inferior da gama superior conduz o burn do seu branco neutro até à sua ponta preta, e a metade superior conduz o dodge do seu preto neutro até à sua ponta branca.', 'Nos extremos, os pais alcançam os seus próprios extremos: uma cor superior perto do preto queima quase tudo até ao chão, e uma cor superior perto do branco esquiva quase tudo até ao tecto — a força total dos dois modos pais, comprimida em metade da gama cada um.'], ['A Adobe descreve a solda na linguagem do contraste: abaixo do cinzento médio o modo aumenta o contraste, como um burn; acima dele, o contraste diminui, como um dodge.', 'Como cada canal cruza a costura por conta própria, um único pixel colorido pode queimar um canal enquanto esquiva outro — os tons não se limitam a deslocar-se, podem partir-se.', 'O resultado é mais feroz do que qualquer um dos pais sozinho: a saturação dispara, sombras e realces esmagam-se ambos, e o detalhe perto dos extremos é dividido para longe das duas direcções ao mesmo tempo.'], ['Vivid light nunca entrou na especificação da web, nem na lista de fusão do PDF.', 'É um nativo do Photoshop, arquivado no grupo de contraste ao lado de overlay, soft light e hard light, e levado aos editores que espelham a prateleira do Photoshop.', 'Os seus pais são criaturas de zero a um, e a solda herda o limite deles: o Photoshop não oferece vivid light no seu modo de trinta e dois bits.', 'O que a solda compra é uma única corrida de burn a dodge com um meio neutro — o primeiro modo do atlas com chave de cinzento.', 'A sua solda irmã gasta brilho em vez de contraste.', 'Linear light.']]
ZH = [['Vivid light 不是一个模式，而是两个，在中间灰处焊接在一起。', '在焊缝以下，它是 color burn；在焊缝以上，它是 color dodge——而由顶层颜色独自决定是哪一个。', '恰好百分之五十灰的顶层颜色就是焊缝，也是这个模式的中性色：对加倍的一进行 burn，对加倍的零进行 dodge，两者都把背景原封不动地交还。', '这个图集关于 burn 和 dodge 建立的一切——除法、钳制、悬崖——都在这里继承，强度加倍。'], ['这种构造把顶层颜色到焊缝的距离加倍。', '四分之一的顶层值以二分之一喂给 color burn；四分之三的顶层值以二分之一喂给 color dodge。', '所以顶层范围的下半部分把 burn 从其中性白驱动到其黑色端，上半部分把 dodge 从其中性黑驱动到其白色端。', '在极端处，父模式达到它们自己的极端：接近黑色的顶层颜色把几乎一切 burn 到地板，接近白色的顶层颜色把几乎一切 dodge 到天花板——两个父模式的全部力量，各自压缩进一半的范围。'], ['Adobe 用对比度的语言描述这道焊缝：在中间灰以下，这个模式像 burn 一样增加对比度；在它以上，对比度像 dodge 一样降低。', '因为每个通道各自越过焊缝，单个彩色像素可以 burn 一个通道同时 dodge 另一个——色调不只是移动，还可以分裂。', '结果比任何一个父模式单独都更凶猛：饱和度激增，阴影和高光同时被压碎，极端附近的细节从两个方向同时被除法带走。'], ['Vivid light 从未进入网络规范，也未进入 PDF 的混合列表。', '它是 Photoshop 的原生模式，归档在对比度组中，位于 overlay、soft light 和 hard light 旁边，并被带进那些模仿 Photoshop 货架的编辑器。', '它的父模式是零到一的生物，焊缝继承了它们的限制：Photoshop 在其三十二位模式中不提供 vivid light。', '这道焊缝买到的是一次从 burn 到 dodge 的完整行程，中间是中性的——这个图集第一个以灰色为键的模式。', '它的兄弟焊缝花的是亮度而不是对比度。', 'Linear light。']]
PA = [['Vivid light ਇੱਕ ਮੋਡ ਨਹੀਂ, ਸਗੋਂ ਦੋ ਹਨ, ਮੱਧ ਸਲੇਟੀ ਤੇ ਵੇਲਡ ਕੀਤੇ।', 'ਵੇਲਡ ਤੋਂ ਹੇਠਾਂ, ਇਹ color burn ਹੈ; ਇਸ ਤੋਂ ਉੱਪਰ, color dodge — ਅਤੇ ਉੱਪਰਲਾ ਰੰਗ ਇਕੱਲਾ ਫੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ ਕਿਹੜਾ।', 'ਠੀਕ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਦਾ ਉੱਪਰਲਾ ਰੰਗ ਹੀ ਸੀਮ ਹੈ, ਅਤੇ ਮੋਡ ਦਾ ਨਿਰਪੱਖ ਰੰਗ: ਦੁੱਗਣੇ ਇੱਕ ਦੇ ਵਿਰੁੱਧ burn, ਅਤੇ ਦੁੱਗਣੇ ਜ਼ੀਰੋ ਦੇ ਵਿਰੁੱਧ dodge, ਦੋਵੇਂ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਅਛੂਤਾ ਵਾਪਸ ਕਰਦੇ ਹਨ।', 'ਇਸ ਐਟਲਸ ਨੇ burn ਅਤੇ dodge ਬਾਰੇ ਜੋ ਕੁਝ ਬਣਾਇਆ ਹੈ — ਭਾਗ, ਕਲੈਂਪ, ਖੜ੍ਹੀਆਂ ਚਟਾਨਾਂ — ਸਭ ਇੱਥੇ ਵਿਰਸੇ ਵਿੱਚ ਮਿਲਦਾ ਹੈ, ਦੁੱਗਣੀ ਤਾਕਤ ਨਾਲ।'], ['ਬਣਤਰ ਉੱਪਰਲੇ ਰੰਗ ਦੀ ਸੀਮ ਤੋਂ ਦੂਰੀ ਨੂੰ ਦੁੱਗਣਾ ਕਰਦੀ ਹੈ।', 'ਇੱਕ ਚੌਥਾਈ ਦਾ ਉੱਪਰਲਾ ਮੁੱਲ color burn ਨੂੰ ਅੱਧੇ ਵਜੋਂ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ; ਤਿੰਨ ਚੌਥਾਈ ਦਾ ਉੱਪਰਲਾ ਮੁੱਲ color dodge ਨੂੰ ਅੱਧੇ ਵਜੋਂ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ।', 'ਇਸ ਲਈ ਉੱਪਰਲੀ ਰੇਂਜ ਦਾ ਹੇਠਲਾ ਅੱਧ burn ਨੂੰ ਇਸ ਦੇ ਨਿਰਪੱਖ ਚਿੱਟੇ ਤੋਂ ਇਸ ਦੇ ਕਾਲੇ ਸਿਰੇ ਵੱਲ ਚਲਾਉਂਦਾ ਹੈ, ਅਤੇ ਉੱਪਰਲਾ ਅੱਧ dodge ਨੂੰ ਇਸ ਦੇ ਨਿਰਪੱਖ ਕਾਲੇ ਤੋਂ ਇਸ ਦੇ ਚਿੱਟੇ ਸਿਰੇ ਵੱਲ ਚਲਾਉਂਦਾ ਹੈ।', 'ਸਿਰਿਆਂ ਤੇ ਮਾਪੇ ਆਪਣੇ ਸਿਰਿਆਂ ਤੱਕ ਪਹੁੰਚਦੇ ਹਨ: ਕਾਲੇ ਦੇ ਨੇੜੇ ਉੱਪਰਲਾ ਰੰਗ ਲਗਭਗ ਸਭ ਕੁਝ ਫਰਸ਼ ਤੱਕ ਸਾੜਦਾ ਹੈ, ਅਤੇ ਚਿੱਟੇ ਦੇ ਨੇੜੇ ਉੱਪਰਲਾ ਰੰਗ ਲਗਭਗ ਸਭ ਕੁਝ ਛੱਤ ਤੱਕ ਡੌਜ ਕਰਦਾ ਹੈ — ਦੋਵਾਂ ਮਾਪੇ ਮੋਡਾਂ ਦੀ ਪੂਰੀ ਤਾਕਤ, ਹਰ ਇੱਕ ਅੱਧੀ ਰੇਂਜ ਵਿੱਚ ਸੰਕੁਚਿਤ।'], ['Adobe ਵੇਲਡ ਨੂੰ ਕੰਟ੍ਰਾਸਟ ਦੀ ਭਾਸ਼ਾ ਵਿੱਚ ਵਰਣਨ ਕਰਦਾ ਹੈ: ਮੱਧ ਸਲੇਟੀ ਤੋਂ ਹੇਠਾਂ ਮੋਡ ਕੰਟ੍ਰਾਸਟ ਵਧਾਉਂਦਾ ਹੈ, burn ਵਾਂਗ; ਇਸ ਤੋਂ ਉੱਪਰ, ਕੰਟ੍ਰਾਸਟ ਘਟਦਾ ਹੈ, dodge ਵਾਂਗ।', 'ਕਿਉਂਕਿ ਹਰ ਚੈਨਲ ਆਪਣੇ ਆਪ ਸੀਮ ਪਾਰ ਕਰਦਾ ਹੈ, ਇੱਕੋ ਰੰਗੀਨ ਪਿਕਸਲ ਇੱਕ ਚੈਨਲ ਨੂੰ ਸਾੜ ਸਕਦਾ ਹੈ ਜਦੋਂ ਕਿ ਦੂਜੇ ਨੂੰ ਡੌਜ ਕਰਦਾ ਹੈ — ਰੰਗਤਾਂ ਸਿਰਫ਼ ਖਿਸਕਦੀਆਂ ਨਹੀਂ, ਉਹ ਵੰਡੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ।', 'ਨਤੀਜਾ ਕਿਸੇ ਵੀ ਮਾਪੇ ਨਾਲੋਂ ਇਕੱਲਾ ਜ਼ਿਆਦਾ ਭਿਆਨਕ ਹੈ: ਸੰਤ੍ਰਿਪਤਾ ਉਛਲਦੀ ਹੈ, ਪਰਛਾਵੇਂ ਅਤੇ ਹਾਈਲਾਈਟਾਂ ਦੋਵੇਂ ਕੁਚਲੇ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਸਿਰਿਆਂ ਦੇ ਨੇੜੇ ਦਾ ਵੇਰਵਾ ਦੋਵਾਂ ਦਿਸ਼ਾਵਾਂ ਤੋਂ ਇੱਕੋ ਵਾਰ ਭਾਗ ਹੋ ਕੇ ਦੂਰ ਜਾਂਦਾ ਹੈ।'], ['Vivid light ਕਦੇ ਵੈੱਬ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਵਿੱਚ ਨਹੀਂ ਆਇਆ, ਨਾ ਹੀ PDF ਦੀ ਮਿਸ਼ਰਣ ਸੂਚੀ ਵਿੱਚ।', 'ਇਹ Photoshop ਦਾ ਮੂਲ ਹੈ, ਕੰਟ੍ਰਾਸਟ ਸਮੂਹ ਵਿੱਚ overlay, soft light ਅਤੇ hard light ਦੇ ਕੋਲ ਫਾਈਲ ਕੀਤਾ, ਅਤੇ ਉਹਨਾਂ ਸੰਪਾਦਕਾਂ ਵਿੱਚ ਲਿਜਾਇਆ ਗਿਆ ਜੋ Photoshop ਦੀ ਸ਼ੈਲਫ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹਨ।', 'ਇਸ ਦੇ ਮਾਪੇ ਜ਼ੀਰੋ-ਤੋਂ-ਇੱਕ ਦੇ ਜੀਵ ਹਨ, ਅਤੇ ਵੇਲਡ ਉਹਨਾਂ ਦੀ ਸੀਮਾ ਵਿਰਸੇ ਵਿੱਚ ਲੈਂਦੀ ਹੈ: Photoshop ਆਪਣੇ ਬੱਤੀ-ਬਿਟ ਮੋਡ ਵਿੱਚ vivid light ਪੇਸ਼ ਨਹੀਂ ਕਰਦਾ।', 'ਵੇਲਡ ਜੋ ਖਰੀਦਦੀ ਹੈ ਉਹ ਹੈ burn ਤੋਂ dodge ਤੱਕ ਇੱਕੋ ਦੌੜ, ਵਿਚਕਾਰ ਨਿਰਪੱਖ — ਐਟਲਸ ਦਾ ਪਹਿਲਾ ਸਲੇਟੀ-ਕੁੰਜੀ ਵਾਲਾ ਮੋਡ।', 'ਇਸ ਦੀ ਭੈਣ ਵੇਲਡ ਕੰਟ੍ਰਾਸਟ ਦੀ ਥਾਂ ਚਮਕ ਖਰਚਦੀ ਹੈ।', 'Linear light।']]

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
        with open(os.path.join(SUBS, f"vivid-light.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "vivid-light.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Two Modes, Welded at Gray', 2: 'Burn Below, Dodge Above', 3: 'Contrast, Pushed Both Ways', 4: 'A Photoshop Native'}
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
