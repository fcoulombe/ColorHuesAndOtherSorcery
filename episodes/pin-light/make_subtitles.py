"""Subtitles for the Pin Light episode — What is Pin Light?

Created Dec 30, 2026, with the episode (Ep144 of the 172-episode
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

Outputs: subtitles/pin-light.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/pin-light.en.studio.srt (English, pre-shifted by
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


# Pin Light (Ep144) subtitle translations — sentence-aligned
# to the English beats (3/4/4/6). Machine drafts for owner review.
FR = [["Pin light est la soudure qui apprend à changer entièrement de parents : sous le gris moyen, c'est darken ; au-dessus, lighten — les deux modes qui gardent simplement la valeur la plus petite ou la plus grande.", "La construction double d'abord la couleur supérieure, comme les soudures précédentes : sous la couture, darken reçoit deux fois la couleur supérieure ; au-dessus de la couture, lighten reçoit deux fois la couleur supérieure, moins un.", "Une couleur supérieure d'exactement cinquante pour cent de gris est le point neutre, où darken contre un et lighten contre zéro rendent tous deux l'arrière-plan intact."], ["Écrivez-la canal par canal et les parents apparaissent clairement : sous la couture, le résultat est le plus petit de l'arrière-plan et de deux fois la couleur supérieure.", "Au-dessus de la couture, le résultat est le plus grand de l'arrière-plan et de deux fois la couleur supérieure, moins un.", "Aux extrêmes, la soudure atteint exactement les extrêmes des parents : une couleur supérieure noire assombrit chaque canal jusqu'au noir, et une couleur supérieure blanche éclaire chaque canal jusqu'au blanc.", "Et parce que chaque canal est jugé de son côté, pin light est séparable — un canal peut s'assombrir pendant que son voisin s'éclaircit, et les teintes peuvent se fendre à la couture."], ["Cette simplicité a un caractère propre : pin light assombrit et éclaire à la fois, mais ne mélange jamais — chaque canal sort soit comme l'arrière-plan lui-même, soit comme la couleur supérieure doublée, selon ce que le parent choisit.", "Sous la couture, rien ne peut s'éclaircir : darken garde seulement la plus petite valeur, donc les ombres s'approfondissent ou restent, et les hautes lumières survivent seulement là où l'arrière-plan était déjà plus sombre.", "Au-dessus de la couture, rien ne peut s'assombrir : lighten garde seulement la plus grande valeur, donc les hautes lumières montent ou restent, et les ombres survivent seulement là où l'arrière-plan était déjà plus clair.", "L'image qui en résulte garde des bords durs là où le choix bascule : les tons sautent entre les deux candidats au lieu d'ombrager doucement entre eux."], ["Pin light n'est jamais entré dans la spécification du web, ni dans la liste de fusion du PDF.", "C'est un natif de Photoshop, classé dans le groupe de contraste avec vivid light, linear light et hard mix, et transporté dans les éditeurs qui reflètent l'étagère de Photoshop.", "Sa couture et son doublement sont des unités de l'ancienne plage, comme ses soudures sœurs : les candidats doublés s'arrêtent toujours à un, donc dans les données HDR lighten ne peut jamais soulever un arrière-plan déjà loin au-delà du blanc, et darken ne peut que l'écraser vers le bas — le choix équilibré que la soudure promet a disparu.", 'Photoshop garde donc pin light hors de son mode trente-deux bits.', "Ensuite, l'atlas mène l'idée de la soudure à son bout le plus dur, où chaque canal est forcé au noir ou au blanc.", 'Hard mix.']]
ES = [['Pin light es la soldadura que aprende a cambiar de padres por completo: bajo el gris medio, es darken; sobre él, lighten — los dos modos que simplemente conservan el valor menor o el mayor.', 'La construcción duplica primero el color superior, como hicieron las soldaduras anteriores: bajo la costura, darken recibe dos veces el color superior; sobre la costura, lighten recibe dos veces el color superior, menos uno.', 'Un color superior de exactamente cincuenta por ciento de gris es el punto neutro, donde darken contra un uno y lighten contra un cero devuelven ambos el fondo intacto.'], ['Escríbela canal por canal y los padres se muestran claramente: bajo la costura, el resultado es el menor entre el fondo y dos veces el color superior.', 'Sobre la costura, el resultado es el mayor entre el fondo y dos veces el color superior, menos uno.', 'En los extremos, la soldadura alcanza exactamente los extremos de los padres: un color superior negro oscurece cada canal hasta el negro, y un color superior blanco aclara cada canal hasta el blanco.', 'Y como cada canal se juzga por su cuenta, pin light es separable: un canal puede oscurecerse mientras su vecino se aclara, y los tonos pueden partirse en la costura.'], ['Esa simplicidad tiene un carácter propio: pin light oscurece y aclara a la vez, pero nunca mezcla: cada canal sale o como el fondo mismo o como el color superior duplicado, según lo que el padre seleccione.', 'Bajo la costura, nada puede aclararse: darken solo conserva el valor menor, así que las sombras se profundizan o se quedan, y las luces altas sobreviven solo donde el fondo ya era más oscuro.', 'Sobre la costura, nada puede oscurecerse: lighten solo conserva el valor mayor, así que las luces altas suben o se quedan, y las sombras sobreviven solo donde el fondo ya era más claro.', 'La imagen resultante conserva bordes duros donde la elección cambia: los tonos saltan entre los dos candidatos en lugar de sombrear suavemente entre ellos.'], ['Pin light nunca entró en la especificación de la web, ni en la lista de fusión del PDF.', 'Es un nativo de Photoshop, archivado en el grupo de contraste con vivid light, linear light y hard mix, y llevado a los editores que reflejan el estante de Photoshop.', 'Su costura y su duplicación son unidades del rango antiguo, como sus soldaduras hermanas: los candidatos duplicados siguen deteniéndose en uno, así que en datos HDR lighten nunca puede levantar un fondo ya muy pasado del blanco, y darken solo puede aplastarlo hacia abajo: la elección equilibrada que promete la soldadura ha desaparecido.', 'Photoshop mantiene por tanto pin light fuera de su modo de treinta y dos bits.', 'A continuación, el atlas lleva la idea de la soldadura a su extremo más duro, donde cada canal es forzado al negro o al blanco.', 'Hard mix.']]
IT = [['Pin light è la saldatura che impara a cambiare genitori del tutto: sotto il grigio medio, è darken; sopra, lighten — i due metodi che conservano semplicemente il valore più piccolo o più grande.', 'La costruzione raddoppia prima il colore superiore, come le saldature precedenti: sotto la cucitura, darken riceve due volte il colore superiore; sopra la cucitura, lighten riceve due volte il colore superiore, meno uno.', 'Un colore superiore di esattamente il cinquanta per cento di grigio è il punto neutro, dove darken contro un uno e lighten contro uno zero restituiscono entrambi lo sfondo intatto.'], ['Scrivetela canale per canale e i genitori si mostrano chiaramente: sotto la cucitura, il risultato è il più piccolo tra lo sfondo e due volte il colore superiore.', 'Sopra la cucitura, il risultato è il più grande tra lo sfondo e due volte il colore superiore, meno uno.', 'Agli estremi, la saldatura raggiunge esattamente gli estremi dei genitori: un colore superiore nero scurisce ogni canale fino al nero, e un colore superiore bianco schiarisce ogni canale fino al bianco.', 'E poiché ogni canale è giudicato per conto suo, pin light è separabile: un canale può scurirsi mentre il suo vicino si schiarisce, e le tinte possono spaccarsi alla cucitura.'], ['Quella semplicità ha un carattere proprio: pin light scurisce e schiarisce insieme, ma non mescola mai: ogni canale esce o come lo sfondo stesso o come il colore superiore raddoppiato, secondo ciò che il genitore seleziona.', 'Sotto la cucitura, niente può schiarirsi: darken conserva solo il valore più piccolo, quindi le ombre si approfondiscono o restano, e le alte luci sopravvivono solo dove lo sfondo era già più scuro.', 'Sopra la cucitura, niente può scurirsi: lighten conserva solo il valore più grande, quindi le alte luci salgono o restano, e le ombre sopravvivono solo dove lo sfondo era già più chiaro.', "L'immagine risultante conserva bordi duri dove la scelta si ribalta: i toni saltano tra i due candidati invece di sfumare dolcemente tra loro."], ["Pin light non è mai entrato nella specifica del web, né nell'elenco di fusione del PDF.", 'È un nativo di Photoshop, archiviato nel gruppo del contrasto con vivid light, linear light e hard mix, e portato negli editor che rispecchiano lo scaffale di Photoshop.', 'La sua cucitura e il suo raddoppio sono unità del vecchio intervallo, come le sue saldature sorelle: i candidati raddoppiati si fermano ancora a uno, quindi nei dati HDR lighten non può mai sollevare uno sfondo già ben oltre il bianco, e darken può solo schiacciarlo verso il basso: la scelta equilibrata che la saldatura promette è sparita.', 'Photoshop tiene quindi pin light fuori dal suo modo a trentadue bit.', "Poi, l'atlante porta l'idea della saldatura alla sua estremità più dura, dove ogni canale è forzato al nero o al bianco.", 'Hard mix.']]
PT_BR = [['Pin light é a solda que aprende a trocar de pais por completo: abaixo do cinza médio, é darken; acima, lighten — os dois modos que simplesmente mantêm o valor menor ou o maior.', 'A construção dobra a cor superior primeiro, como as soldas anteriores fizeram: abaixo da costura, darken recebe duas vezes a cor superior; acima da costura, lighten recebe duas vezes a cor superior, menos um.', 'Uma cor superior de exatamente cinquenta por cento de cinza é o ponto neutro, onde darken contra um um e lighten contra um zero devolvem ambos o fundo intacto.'], ['Escreva-a canal por canal e os pais aparecem claramente: abaixo da costura, o resultado é o menor entre o fundo e duas vezes a cor superior.', 'Acima da costura, o resultado é o maior entre o fundo e duas vezes a cor superior, menos um.', 'Nos extremos, a solda alcança exatamente os extremos dos pais: uma cor superior preta escurece cada canal até o preto, e uma cor superior branca clareia cada canal até o branco.', 'E como cada canal é julgado por conta própria, pin light é separável — um canal pode escurecer enquanto seu vizinho clareia, e os tons podem se partir na costura.'], ['Essa simplicidade tem um caráter próprio: pin light escurece e clareia ao mesmo tempo, mas nunca mistura: cada canal sai ou como o próprio fundo ou como a cor superior dobrada, conforme o pai seleciona.', 'Abaixo da costura, nada pode clarear — darken só mantém o valor menor, então as sombras aprofundam ou ficam, e os realces sobrevivem apenas onde o fundo já era mais escuro.', 'Acima da costura, nada pode escurecer — lighten só mantém o valor maior, então os realces sobem ou ficam, e as sombras sobrevivem apenas onde o fundo já era mais claro.', 'A imagem resultante mantém bordas duras onde a escolha vira: os tons saltam entre os dois candidatos em vez de sombrear suavemente entre eles.'], ['Pin light nunca entrou na especificação da web, nem na lista de mesclagem do PDF.', 'É um nativo do Photoshop, arquivado no grupo de contraste com vivid light, linear light e hard mix, e levado aos editores que espelham a prateleira do Photoshop.', 'Sua costura e sua duplicação são unidades da faixa antiga, como suas soldas irmãs: os candidatos dobrados ainda param em um, então em dados HDR o lighten nunca pode levantar um fundo já muito além do branco, e o darken só pode esmagá-lo para baixo — a escolha equilibrada que a solda promete desapareceu.', 'O Photoshop mantém, portanto, o pin light fora de seu modo de trinta e dois bits.', 'A seguir, o atlas leva a ideia da solda ao seu extremo mais duro, onde cada canal é forçado ao preto ou ao branco.', 'Hard mix.']]
PT_PT = [['Pin light é a solda que aprende a trocar de pais por completo: abaixo do cinzento médio, é darken; acima, lighten — os dois modos que simplesmente mantêm o valor menor ou o maior.', 'A construção dobra a cor superior primeiro, como as soldas anteriores fizeram: abaixo da costura, darken recebe duas vezes a cor superior; acima da costura, lighten recebe duas vezes a cor superior, menos um.', 'Uma cor superior de exactamente cinquenta por cento de cinzento é o ponto neutro, onde darken contra um um e lighten contra um zero devolvem ambos o fundo intacto.'], ['Escreva-se canal por canal e os pais aparecem com clareza: abaixo da costura, o resultado é o menor entre o fundo e duas vezes a cor superior.', 'Acima da costura, o resultado é o maior entre o fundo e duas vezes a cor superior, menos um.', 'Nos extremos, a solda atinge exactamente os extremos dos pais: uma cor superior preta escurece cada canal até ao preto, e uma cor superior branca clareia cada canal até ao branco.', 'E como cada canal é julgado por si só, pin light é separável — um canal pode escurecer enquanto o vizinho está a clarear, e os tons podem partir-se na costura.'], ['Essa simplicidade tem um carácter próprio: pin light escurece e clareia ao mesmo tempo, mas nunca mistura: cada canal sai ou como o próprio fundo ou como a cor superior dobrada, consoante o pai selecciona.', 'Abaixo da costura, nada pode clarear — darken mantém apenas o valor menor, pelo que as sombras aprofundam ou ficam, e os realces sobrevivem apenas onde o fundo já era mais escuro.', 'Acima da costura, nada pode escurecer — lighten mantém apenas o valor maior, pelo que os realces sobem ou ficam, e as sombras sobrevivem apenas onde o fundo já era mais claro.', 'A imagem resultante mantém bordos duros onde a escolha se inverte: os tons saltam entre os dois candidatos em vez de sombrearem suavemente entre eles.'], ['Pin light nunca entrou na especificação da web, nem na lista de fusão do PDF.', 'É um nativo do Photoshop, arquivado no grupo de contraste com vivid light, linear light e hard mix, e levado aos editores que espelham a prateleira do Photoshop.', 'A sua costura e a sua duplicação são unidades da gama antiga, como as suas soldas irmãs: os candidatos dobrados continuam a parar em um, pelo que em dados HDR o lighten nunca pode levantar um fundo já muito além do branco, e o darken só o pode esmagar para baixo — a escolha equilibrada que a solda promete desapareceu.', 'O Photoshop mantém, por isso, o pin light fora do seu modo de trinta e dois bits.', 'A seguir, o atlas leva a ideia da solda ao seu extremo mais duro, onde cada canal é forçado ao preto ou ao branco.', 'Hard mix.']]
ZH = [['Pin light 是学会彻底更换父模式的焊缝：在中间灰以下，它是 darken；在它以上，它是 lighten——那两个只是保留较小值或较大值的模式。', '这种构造先把顶层颜色加倍，和之前的焊缝一样：在焊缝以下，darken 被喂以两倍的顶层颜色；在焊缝以上，lighten 被喂以两倍的顶层颜色减去一。', '恰好百分之五十灰的顶层颜色是中性点，在那里对一进行 darken 和对零进行 lighten 都把背景原封不动地交还。'], ['逐通道写出来，父模式便清楚显现：在焊缝以下，结果是背景与两倍顶层颜色中较小的那个。', '在焊缝以上，结果是背景与两倍顶层颜色减去一中较大的那个。', '在极端处，焊缝恰好达到父模式自己的极端：黑色的顶层颜色把每个通道变暗到黑，白色的顶层颜色把每个通道变亮到白。', '而且因为每个通道各自评判，pin light 是可分离的——一个通道可以变暗而其邻居变亮，色调可以在焊缝处分裂。'], ['这种简单有它自己的性格：pin light 同时变暗和变亮，但从不混合——每个通道要么以背景本身出现，要么以加倍的顶层颜色出现，取决于父模式选择哪一个。', '在焊缝以下，什么都不能变亮——darken 只保留较小的值，所以阴影加深或保持，高光只在背景本来就更暗的地方存活。', '在焊缝以上，什么都不能变暗——lighten 只保留较大的值，所以高光抬升或保持，阴影只在背景本来就更亮的地方存活。', '得到的画面在选择翻转处保持硬边：色调在两个候选之间跳跃，而不是在它们之间平滑地渐变。'], ['Pin light 从未进入网络规范，也未进入 PDF 的混合列表。', '它是 Photoshop 的原生模式，归档在对比度组中，与 vivid light、linear light 和 hard mix 在一起，并被带进那些模仿 Photoshop 货架的编辑器。', '它的焊缝和加倍是旧范围的单位，和它的兄弟焊缝一样：加倍的候选仍然止于一，所以在 HDR 数据中，lighten 永远无法抬升一个已经远远超过白色的背景，而 darken 只能把它压下去——焊缝所承诺的平衡选择已经消失。', '因此 Photoshop 把 pin light 排除在其三十二位模式之外。', '接下来，图集把焊缝的想法推向它最硬的尽头，在那里每个通道都被迫成为黑或白。', 'Hard mix。']]
PA = [['Pin light ਉਹ ਵੇਲਡ ਹੈ ਜੋ ਮਾਪਿਆਂ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬਦਲਣਾ ਸਿੱਖਦੀ ਹੈ: ਮੱਧ ਸਲੇਟੀ ਤੋਂ ਹੇਠਾਂ, ਇਹ darken ਹੈ; ਇਸ ਤੋਂ ਉੱਪਰ, lighten — ਦੋ ਮੋਡ ਜੋ ਸਿਰਫ਼ ਛੋਟਾ ਜਾਂ ਵੱਡਾ ਮੁੱਲ ਰੱਖਦੇ ਹਨ।', 'ਬਣਤਰ ਪਹਿਲਾਂ ਉੱਪਰਲੇ ਰੰਗ ਨੂੰ ਦੁੱਗਣਾ ਕਰਦੀ ਹੈ, ਪਿਛਲੀਆਂ ਵੇਲਡਾਂ ਵਾਂਗ: ਸੀਮ ਤੋਂ ਹੇਠਾਂ, darken ਨੂੰ ਦੋ ਗੁਣਾ ਉੱਪਰਲਾ ਰੰਗ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ; ਸੀਮ ਤੋਂ ਉੱਪਰ, lighten ਨੂੰ ਦੋ ਗੁਣਾ ਉੱਪਰਲਾ ਰੰਗ, ਘਟਾਓ ਇੱਕ, ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ।', 'ਠੀਕ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਦਾ ਉੱਪਰਲਾ ਰੰਗ ਨਿਰਪੱਖ ਬਿੰਦੂ ਹੈ, ਜਿੱਥੇ ਇੱਕ ਦੇ ਵਿਰੁੱਧ darken ਅਤੇ ਜ਼ੀਰੋ ਦੇ ਵਿਰੁੱਧ lighten ਦੋਵੇਂ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਅਛੂਤਾ ਵਾਪਸ ਕਰਦੇ ਹਨ।'], ['ਇਸ ਨੂੰ ਚੈਨਲ-ਦਰ-ਚੈਨਲ ਲਿਖੋ ਅਤੇ ਮਾਪੇ ਸਾਫ਼ ਦਿਖਦੇ ਹਨ: ਸੀਮ ਤੋਂ ਹੇਠਾਂ, ਨਤੀਜਾ ਬੈਕਡ੍ਰੌਪ ਅਤੇ ਦੋ ਗੁਣਾ ਉੱਪਰਲੇ ਰੰਗ ਵਿੱਚੋਂ ਛੋਟਾ ਹੈ।', 'ਸੀਮ ਤੋਂ ਉੱਪਰ, ਨਤੀਜਾ ਬੈਕਡ੍ਰੌਪ ਅਤੇ ਦੋ ਗੁਣਾ ਉੱਪਰਲੇ ਰੰਗ, ਘਟਾਓ ਇੱਕ, ਵਿੱਚੋਂ ਵੱਡਾ ਹੈ।', 'ਸਿਰਿਆਂ ਤੇ ਵੇਲਡ ਮਾਪਿਆਂ ਦੇ ਆਪਣੇ ਸਿਰਿਆਂ ਤੱਕ ਠੀਕ ਪਹੁੰਚਦੀ ਹੈ: ਕਾਲਾ ਉੱਪਰਲਾ ਰੰਗ ਹਰ ਚੈਨਲ ਨੂੰ ਕਾਲੇ ਤੱਕ ਹਨੇਰਾ ਕਰਦਾ ਹੈ, ਅਤੇ ਚਿੱਟਾ ਉੱਪਰਲਾ ਰੰਗ ਹਰ ਚੈਨਲ ਨੂੰ ਚਿੱਟੇ ਤੱਕ ਚਮਕਾਉਂਦਾ ਹੈ।', 'ਅਤੇ ਕਿਉਂਕਿ ਹਰ ਚੈਨਲ ਆਪਣੇ ਆਪ ਨਿਰਣਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, pin light ਵੱਖਰਾ ਹੈ — ਇੱਕ ਚੈਨਲ ਹਨੇਰਾ ਹੋ ਸਕਦਾ ਹੈ ਜਦੋਂ ਕਿ ਇਸ ਦਾ ਗੁਆਂਢੀ ਚਮਕਦਾ ਹੈ, ਅਤੇ ਰੰਗਤਾਂ ਸੀਮ ਤੇ ਵੰਡੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ।'], ['ਉਸ ਸਰਲਤਾ ਦਾ ਆਪਣਾ ਸੁਭਾਅ ਹੈ: pin light ਇੱਕੋ ਵਾਰ ਹਨੇਰਾ ਅਤੇ ਚਮਕਦਾਰ ਕਰਦਾ ਹੈ, ਪਰ ਕਦੇ ਮਿਲਾਉਂਦਾ ਨਹੀਂ — ਹਰ ਚੈਨਲ ਜਾਂ ਤਾਂ ਬੈਕਡ੍ਰੌਪ ਆਪ ਜਾਂ ਦੁੱਗਣਾ ਉੱਪਰਲਾ ਰੰਗ ਬਣ ਕੇ ਨਿਕਲਦਾ ਹੈ, ਜੋ ਵੀ ਮਾਪਾ ਚੁਣਦਾ ਹੈ।', 'ਸੀਮ ਤੋਂ ਹੇਠਾਂ, ਕੁਝ ਵੀ ਚਮਕ ਨਹੀਂ ਸਕਦਾ — darken ਸਿਰਫ਼ ਛੋਟਾ ਮੁੱਲ ਰੱਖਦਾ ਹੈ, ਇਸ ਲਈ ਪਰਛਾਵੇਂ ਡੂੰਘੇ ਹੁੰਦੇ ਹਨ ਜਾਂ ਰਹਿੰਦੇ ਹਨ, ਅਤੇ ਹਾਈਲਾਈਟਾਂ ਸਿਰਫ਼ ਉੱਥੇ ਬਚਦੀਆਂ ਹਨ ਜਿੱਥੇ ਬੈਕਡ੍ਰੌਪ ਪਹਿਲਾਂ ਹੀ ਹਨੇਰਾ ਸੀ।', 'ਸੀਮ ਤੋਂ ਉੱਪਰ, ਕੁਝ ਵੀ ਹਨੇਰਾ ਨਹੀਂ ਹੋ ਸਕਦਾ — lighten ਸਿਰਫ਼ ਵੱਡਾ ਮੁੱਲ ਰੱਖਦਾ ਹੈ, ਇਸ ਲਈ ਹਾਈਲਾਈਟਾਂ ਚੁੱਕੀਆਂ ਜਾਂਦੀਆਂ ਹਨ ਜਾਂ ਰਹਿੰਦੀਆਂ ਹਨ, ਅਤੇ ਪਰਛਾਵੇਂ ਸਿਰਫ਼ ਉੱਥੇ ਬਚਦੇ ਹਨ ਜਿੱਥੇ ਬੈਕਡ੍ਰੌਪ ਪਹਿਲਾਂ ਹੀ ਚਮਕਦਾਰ ਸੀ।', 'ਨਤੀਜੇ ਵਜੋਂ ਤਸਵੀਰ ਉੱਥੇ ਸਖ਼ਤ ਕਿਨਾਰੇ ਰੱਖਦੀ ਹੈ ਜਿੱਥੇ ਚੋਣ ਪਲਟਦੀ ਹੈ: ਟੋਨ ਦੋ ਉਮੀਦਵਾਰਾਂ ਵਿਚਕਾਰ ਛਾਲ ਮਾਰਦੇ ਹਨ, ਉਹਨਾਂ ਵਿਚਕਾਰ ਨਰਮੀ ਨਾਲ ਛਾਂ ਕਰਨ ਦੀ ਥਾਂ।'], ['Pin light ਕਦੇ ਵੈੱਬ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਵਿੱਚ ਨਹੀਂ ਆਇਆ, ਨਾ ਹੀ PDF ਦੀ ਮਿਸ਼ਰਣ ਸੂਚੀ ਵਿੱਚ।', 'ਇਹ Photoshop ਦਾ ਮੂਲ ਹੈ, ਕੰਟ੍ਰਾਸਟ ਸਮੂਹ ਵਿੱਚ vivid light, linear light ਅਤੇ hard mix ਨਾਲ ਫਾਈਲ ਕੀਤਾ, ਅਤੇ ਉਹਨਾਂ ਸੰਪਾਦਕਾਂ ਵਿੱਚ ਲਿਜਾਇਆ ਗਿਆ ਜੋ Photoshop ਦੀ ਸ਼ੈਲਫ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹਨ।', 'ਇਸ ਦੀ ਸੀਮ ਅਤੇ ਇਸ ਦਾ ਦੁੱਗਣਾ ਪੁਰਾਣੀ ਰੇਂਜ ਦੀਆਂ ਇਕਾਈਆਂ ਹਨ, ਇਸ ਦੀਆਂ ਭੈਣ ਵੇਲਡਾਂ ਵਾਂਗ: ਦੁੱਗਣੇ ਉਮੀਦਵਾਰ ਅਜੇ ਵੀ ਇੱਕ ਤੇ ਰੁਕਦੇ ਹਨ, ਇਸ ਲਈ HDR ਡੇਟਾ ਵਿੱਚ lighten ਕਦੇ ਵੀ ਚਿੱਟੇ ਤੋਂ ਬਹੁਤ ਅੱਗੇ ਗਏ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਨਹੀਂ ਚੁੱਕ ਸਕਦਾ, ਅਤੇ darken ਸਿਰਫ਼ ਇਸ ਨੂੰ ਥੱਲੇ ਕੁਚਲ ਸਕਦਾ ਹੈ — ਵੇਲਡ ਜੋ ਸੰਤੁਲਿਤ ਚੋਣ ਦਾ ਵਾਅਦਾ ਕਰਦੀ ਹੈ ਉਹ ਚਲੀ ਗਈ ਹੈ।', 'Photoshop ਇਸ ਲਈ pin light ਨੂੰ ਆਪਣੇ ਬੱਤੀ-ਬਿਟ ਮੋਡ ਤੋਂ ਬਾਹਰ ਰੱਖਦਾ ਹੈ।', 'ਅੱਗੇ, ਐਟਲਸ ਵੇਲਡ ਦੇ ਵਿਚਾਰ ਨੂੰ ਇਸ ਦੇ ਸਭ ਤੋਂ ਸਖ਼ਤ ਸਿਰੇ ਤੱਕ ਲੈ ਜਾਂਦਾ ਹੈ, ਜਿੱਥੇ ਹਰ ਚੈਨਲ ਨੂੰ ਕਾਲੇ ਜਾਂ ਚਿੱਟੇ ਹੋਣ ਲਈ ਮਜਬੂਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।', 'Hard mix।']]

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
        with open(os.path.join(SUBS, f"pin-light.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "pin-light.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Parents Swap at the Seam', 2: 'Min Below, Max Above', 3: 'It Selects, It Never Blends', 4: 'A Photoshop Native'}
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
