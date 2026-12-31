"""Subtitles for the Difference episode — What is Difference?

Created Dec 30, 2026, with the episode (Ep146 of the 172-episode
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

Outputs: subtitles/difference.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/difference.en.studio.srt (English, pre-shifted by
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


# Difference (Ep146) subtitle translations — sentence-aligned
# to the English beats (5/5/5/7). Machine drafts for owner review.
FR = [["Hard Mix a postérisé chaque canal en noir ou blanc — huit couleurs au maximum dans toute l'image, si riches que fussent les calques.", 'Difference fait le travail inverse : elle mesure.', "Pour chaque pixel, dans chaque canal, elle soustrait le nombre d'un calque de celui de l'autre, et jette le signe.", "Ce qui survit, c'est la distance entre les deux nombres — à quel point ils étaient éloignés, sans aucun souvenir de celui qui était le plus grand.", "C'est tout le mode : une différence absolue, calculée trois fois, une fois par canal."], ['Sa couleur neutre est le noir.', "Posez du noir sur n'importe quel arrière-plan et la soustraction rend l'arrière-plan tel quel : la distance de n'importe quel nombre à zéro est le nombre lui-même, donc le noir est la couleur qui laisse l'image tranquille.", "Posez du blanc par-dessus, plutôt, et chaque canal se retourne bout pour bout : la distance de n'importe quel nombre à un est un moins ce nombre, donc le résultat est une inversion complète, le négatif photographique de l'arrière-plan.", "Et posez une copie exacte de l'image sur elle-même, et chaque canal se soustrait lui-même jusqu'à zéro.", 'Des calques identiques donnent du noir — pixel par pixel, canal par canal, un champ plat de noir pur.'], ['La plupart des modes de cet atlas poussent dans un sens — plus sombre, ou plus clair.', "Difference pousse dans les deux sens à la fois, parce qu'elle mesure une distance et non une luminosité : un dessus sombre sur un arrière-plan clair et un dessus clair sur un arrière-plan sombre peuvent rendre exactement le même résultat.", 'Cette symétrie en fait un mauvais mélangeur et un superbe détecteur.', "Différencez deux photographies censées être identiques, et tout ce qui a changé s'allume sur le noir, tandis que tout ce qui n'a pas changé reste noir et disparaît.", "Décalez un calque d'un seul pixel et les bords fleurissent en franges colorées — le désalignement rendu visible, et c'est pourquoi les contrôles d'alignement et les comparaisons médico-légales recourent d'abord à ce mode."], ["Difference est séparable : chaque canal est soustrait entièrement seul, sans aucun dialogue entre canaux, donc les trois distances peuvent assembler des couleurs qu'aucun des deux calques n'a jamais possédées.", "Les éditeurs l'exposent partout où l'atlas arrive — dans la liste des calques de Photoshop, et comme difference en C S S, dans chaque navigateur.", "Dans les données linéaires et H D R, la formule n'a besoin d'aucun secours : c'est une soustraction simple, native de la lumière linéaire, et rien dans les mathématiques ne serre la réponse.", "Deux valeurs H D R très éloignées rendent une distance qui peut elle-même dépasser un — plus grande que le blanc, rapportée honnêtement au lieu d'être écrêtée.", 'Photoshop offre donc difference dans son mode trente-deux bits, sur la courte liste des modes qui y survivent.', "Ensuite, sa cousine plus douce garde la même forme de famille mais plie la réponse avec un produit, de sorte que des calques identiques n'atterrissent plus sur le noir.", 'Exclusion.']]
ES = [['Hard Mix posterizó cada canal a blanco o negro — como máximo ocho colores en toda la imagen, por ricas que fueran las capas.', 'Difference hace el trabajo contrario: mide.', 'Para cada píxel, en cada canal, resta el número de una capa del de la otra, y desecha el signo.', 'Lo que sobrevive es la distancia entre los dos números — lo lejos que estaban, sin memoria de cuál era mayor.', 'Eso es todo el modo: una diferencia absoluta, calculada tres veces, una por canal.'], ['Su color neutro es el negro.', 'Coloca negro sobre cualquier fondo y la resta devuelve el fondo tal cual: la distancia de cualquier número a cero es el número mismo, así que el negro es el color que deja la imagen en paz.', 'Coloca blanco encima, en cambio, y cada canal se voltea por completo: la distancia de cualquier número a uno es uno menos ese número, así que el resultado es una inversión completa, el negativo fotográfico del fondo.', 'Y coloca una copia exacta de la imagen sobre sí misma, y cada canal se resta a sí mismo hasta cero.', 'Capas idénticas dan negro — píxel a píxel, canal a canal, un campo plano de negro puro.'], ['La mayoría de los modos de este atlas empujan en un sentido — más oscuro, o más claro.', 'Difference empuja en ambos sentidos a la vez, porque mide distancia y no brillo: una capa oscura sobre un fondo claro y una clara sobre uno oscuro pueden devolver exactamente el mismo resultado.', 'Esa simetría lo convierte en un mal mezclador y un detector soberbio.', 'Aplica Difference a dos fotografías que se supone idénticas, y todo lo que cambió se enciende contra el negro, mientras todo lo que no cambió permanece negro y desaparece.', 'Desplaza una capa un solo píxel y los bordes florecen en franjas de colores — el desalineamiento hecho visible, y por eso los controles de alineación y las comparaciones forenses recurren primero a este modo.'], ['Difference es separable: cada canal se resta completamente solo, sin conversación entre canales, así que las tres distancias pueden ensamblar colores que ninguna de las dos capas poseyó jamás.', 'Los editores lo exponen en todas partes adonde llega el atlas — en la lista de capas de Photoshop, y como difference en C S S, en cada navegador.', 'En datos lineales y H D R la fórmula no necesita rescate: es una resta simple, nativa de la luz lineal, y nada en las matemáticas limita la respuesta.', 'Dos valores H D R muy alejados devuelven una distancia que puede ella misma superar el uno — mayor que el blanco, reportada honestamente en vez de recortada.', 'Photoshop, en consecuencia, ofrece difference en su modo de treinta y dos bits, en la corta lista de modos que sobreviven allí.', 'A continuación, su prima más suave mantiene la misma forma de familia pero dobla la respuesta con un producto, de modo que las capas idénticas ya no aterrizan en el negro.', 'Exclusion.']]
IT = [["Hard Mix ha posterizzato ogni canale in bianco o nero — al massimo otto colori in tutta l'immagine, per quanto ricchi fossero i livelli.", 'Difference fa il lavoro opposto: misura.', "Per ogni pixel, in ogni canale, sottrae il numero di un livello da quello dell'altro, e butta via il segno.", 'Ciò che sopravvive è la distanza tra i due numeri — quanto erano lontani, senza memoria di quale fosse il più grande.', 'È tutto il modo: una differenza assoluta, calcolata tre volte, una per canale.'], ['Il suo colore neutro è il nero.', "Stendi il nero su qualsiasi sfondo e la sottrazione restituisce lo sfondo tale e quale: la distanza di qualsiasi numero da zero è il numero stesso, quindi il nero è il colore che lascia l'immagine in pace.", "Stendi invece il bianco sopra, e ogni canale si capovolge da cima a fondo: la distanza di qualsiasi numero da uno è uno meno quel numero, quindi il risultato è un'inversione completa, il negativo fotografico dello sfondo.", "E stendi una copia esatta dell'immagine su se stessa, e ogni canale si sottrae da sé fino a zero.", 'Livelli identici danno il nero — pixel per pixel, canale per canale, un campo piatto di nero puro.'], ['La maggior parte dei modi di questo atlante spinge in una direzione — più scuro, o più chiaro.', 'Difference spinge in entrambe le direzioni insieme, perché misura la distanza e non la luminosità: un sopra scuro su uno sfondo chiaro e un sopra chiaro su uno sfondo scuro possono restituire esattamente lo stesso risultato.', 'Quella simmetria ne fa un cattivo miscelatore e un superbo rilevatore.', 'Applica Difference a due fotografie che dovrebbero essere identiche, e tutto ciò che è cambiato si accende contro il nero, mentre tutto ciò che non è cambiato resta nero e scompare.', 'Sposta un livello di un solo pixel e i bordi fioriscono in frange colorate — il disallineamento reso visibile, ed è per questo che i controlli di allineamento e i confronti forensi ricorrono per primi a questo modo.'], ['Difference è separabile: ogni canale è sottratto interamente da solo, senza dialogo tra canali, quindi le tre distanze possono assemblare colori che nessuno dei due livelli ha mai posseduto.', "Gli editor lo espongono ovunque arrivi l'atlante — nell'elenco dei livelli di Photoshop, e come difference in C S S, in ogni browser.", 'Nei dati lineari e H D R la formula non ha bisogno di soccorso: è una sottrazione semplice, nativa della luce lineare, e niente nella matematica serra la risposta.', 'Due valori H D R molto distanti restituiscono una distanza che può essa stessa superare uno — più grande del bianco, riportata onestamente invece di essere tagliata via.', 'Photoshop offre quindi difference nella sua modalità a trentadue bit, nella breve lista dei modi che vi sopravvivono.', 'Poi, la sua cugina più morbida mantiene la stessa forma di famiglia ma piega la risposta con un prodotto, così che livelli identici non atterrano più sul nero.', 'Exclusion.']]
PT_BR = [['Hard Mix posterizou cada canal para preto ou branco — no máximo oito cores na imagem inteira, por mais ricas que fossem as camadas.', 'Difference faz o trabalho oposto: ele mede.', 'Para cada pixel, em cada canal, ele subtrai o número de uma camada do da outra, e joga fora o sinal.', 'O que sobrevive é a distância entre os dois números — o quão longe eles estavam, sem memória de qual era maior.', 'Isso é o modo inteiro: uma diferença absoluta, calculada três vezes, uma por canal.'], ['Sua cor neutra é o preto.', 'Coloque preto sobre qualquer fundo e a subtração devolve o fundo direto: a distância de qualquer número até zero é o próprio número, então o preto é a cor que deixa a imagem em paz.', 'Coloque branco por cima, em vez disso, e cada canal vira de ponta a ponta: a distância de qualquer número até um é um menos esse número, então o resultado é uma inversão completa, o negativo fotográfico do fundo.', 'E coloque uma cópia exata da imagem sobre si mesma, e cada canal se subtrai até zero.', 'Camadas idênticas dão preto — pixel por pixel, canal por canal, um campo plano de preto puro.'], ['A maioria dos modos deste atlas empurra num sentido só — mais escuro, ou mais claro.', 'Difference empurra nos dois sentidos ao mesmo tempo, porque mede distância e não brilho: um topo escuro sobre um fundo claro e um topo claro sobre um fundo escuro podem devolver exatamente o mesmo resultado.', 'Essa simetria faz dele um péssimo misturador e um detector soberbo.', 'Aplique Difference em duas fotografias que deveriam ser idênticas, e tudo o que mudou acende contra o preto, enquanto tudo o que não mudou fica preto e desaparece.', 'Desloque uma camada por um único pixel e as bordas florescem em franjas coloridas — o desalinhamento tornado visível, e é por isso que verificações de alinhamento e comparações forenses recorrem primeiro a este modo.'], ['Difference é separável: cada canal é subtraído inteiramente sozinho, sem conversa entre canais, então as três distâncias podem montar cores que nenhuma das duas camadas jamais teve.', 'Os editores o expõem em todo lugar aonde o atlas chega — na lista de camadas do Photoshop, e como difference em C S S, em cada navegador.', 'Em dados lineares e H D R, a fórmula não precisa de resgate: é uma subtração simples, nativa da luz linear, e nada na matemática grampeia a resposta.', 'Dois valores H D R bem distantes devolvem uma distância que pode ela mesma passar de um — maior que o branco, reportada honestamente em vez de cortada.', 'O Photoshop, portanto, oferece difference em seu modo de trinta e dois bits, na curta lista de modos que sobrevivem lá.', 'A seguir, sua prima mais suave mantém a mesma forma de família, mas dobra a resposta com um produto, de modo que camadas idênticas não pousam mais no preto.', 'Exclusion.']]
PT_PT = [['Hard Mix posterizou cada canal para preto ou branco — oito cores no máximo na imagem inteira, por mais ricas que fossem as camadas.', 'Difference faz o trabalho oposto: mede.', 'Para cada píxel, em cada canal, subtrai o número de uma camada ao da outra, e deita fora o sinal.', 'O que sobrevive é a distância entre os dois números — quão afastados estavam, sem memória de qual era o maior.', 'É esse o modo inteiro: uma diferença absoluta, calculada três vezes, uma vez por canal.'], ['A sua cor neutra é o preto.', 'Ponha preto sobre qualquer fundo e a subtracção devolve o fundo tal e qual: a distância de qualquer número a zero é o próprio número, por isso o preto é a cor que deixa a imagem em paz.', 'Ponha branco por cima, em vez disso, e cada canal vira de ponta a ponta: a distância de qualquer número a um é um menos esse número, logo o resultado é uma inversão completa, o negativo fotográfico do fundo.', 'E ponha uma cópia exacta da imagem sobre si própria, e cada canal subtrai-se a si mesmo até zero.', 'Camadas idênticas dão preto — píxel a píxel, canal a canal, um campo plano de preto puro.'], ['A maior parte dos modos deste atlas empurra num só sentido — mais escuro, ou mais claro.', 'Difference empurra nos dois sentidos ao mesmo tempo, porque mede distância e não luminosidade: uma camada de cima escura sobre um fundo claro e uma camada de cima clara sobre um fundo escuro podem devolver exactamente o mesmo resultado.', 'Essa simetria faz dele um péssimo misturador e um detector soberbo.', 'Aplique Difference a duas fotografias que deviam ser idênticas, e tudo o que mudou acende-se contra o preto, enquanto tudo o que não mudou fica preto e desaparece.', 'Desloque uma camada de um único píxel e as bordas florescem em franjas coloridas — o desalinhamento tornado visível, e é por isso que as verificações de alinhamento e as comparações médico-legais recorrem primeiro a este modo.'], ['Difference é separável: cada canal é subtraído inteiramente sozinho, sem conversa entre canais, e as três distâncias podem assim montar cores que nenhuma das duas camadas alguma vez teve.', 'Os editores expõem-no em todo o lado onde o atlas chega — na lista de camadas do Photoshop, e como difference em C S S, em qualquer navegador.', 'Em dados lineares e H D R, a fórmula não precisa de resgate: é uma subtracção simples, nativa da luz linear, e nada na matemática aperta a resposta.', 'Dois valores H D R muito afastados devolvem uma distância que pode ela própria passar de um — maior do que o branco, reportada honestamente em vez de ser cortada.', 'O Photoshop oferece assim difference no seu modo de trinta e dois bits, na curta lista de modos que lá sobrevivem.', 'A seguir, a sua prima mais suave mantém a mesma forma de família mas dobra a resposta com um produto, de modo que camadas idênticas já não aterram no preto.', 'Exclusion.']]
ZH = [['硬混合把每个通道都海报化为黑色或白色——整幅画面最多八种颜色,无论图层多么丰富。', '差值做的是相反的工作:它负责测量。', '对每个像素、每个通道,它用一个图层的数字减去另一个图层的数字,并丢掉符号。', '存活下来的是两个数字之间的距离——它们相距多远,不记得哪一个更大。', '这就是这个模式的全部:一个绝对差值,计算三次,每个通道一次。'], ['它的中性色是黑色。', '把黑色铺在任何背景上,减法会把背景原样交还:任何数字到零的距离就是这个数字本身,所以黑色是让画面保持原样的颜色。', '改为把白色铺在上面,每个通道就会彻底翻转:任何数字到一的距离是一减去这个数字,所以结果是完全反相,背景的照相负片。', '把画面的一份精确副本铺在它自己上面,每个通道就会把自己减到零。', '相同的图层给出黑色——逐像素、逐通道,一片平坦的纯黑。'], ['这个图集中的大多数模式只朝一个方向推——更暗,或者更亮。', '差值同时朝两个方向推,因为它测量的是距离而不是亮度:深色顶层压在明亮背景上,与明亮顶层压在深色背景上,可以返回完全相同的结果。', '这种对称性使它成为糟糕的混合器和卓越的探测器。', '对两张本应相同的照片做差值,任何改变了的东西都会在黑色上亮起来,而没有改变的一切保持黑色并消失。', '把一个图层移动一个像素,边缘就会绽开成彩色条纹——错位变得可见,这就是对齐检查和法证比较首先求助于这个模式的原因。'], ['差值是可分离的:每个通道完全独立地相减,通道之间互不通话,所以三个距离可以拼出两个图层都不曾拥有的颜色。', '编辑器在图集所到之处都提供它——在 Photoshop 的图层列表中,以及在每个浏览器的 C S S 中作为 difference。', '在线性和 H D R 数据中,这个公式不需要救援:它就是简单的减法,是线性光的原生操作,数学中没有任何东西钳制答案。', '两个相距很远的 H D R 值返回的距离本身可以超过一——比白色还大,被诚实地报告而不是被剪掉。', '因此 Photoshop 在其三十二位模式中提供差值,它在能在那里存活的模式的短名单上。', '接下来,它的温和表亲保持同样的家族形状,但用一个乘积弯曲响应,使相同的图层不再落在黑色上。', '排除。']]
PA = [['ਹਾਰਡ ਮਿਕਸ ਨੇ ਹਰ ਚੈਨਲ ਨੂੰ ਕਾਲੇ ਜਾਂ ਚਿੱਟੇ ਵਿੱਚ ਪੋਸਟਰਾਈਜ਼ ਕਰ ਦਿੱਤਾ — ਪੂਰੀ ਤਸਵੀਰ ਵਿੱਚ ਵੱਧ ਤੋਂ ਵੱਧ ਅੱਠ ਰੰਗ, ਭਾਵੇਂ ਪਰਤਾਂ ਕਿੰਨੀਆਂ ਵੀ ਅਮੀਰ ਹੋਣ।', 'ਡਿਫਰੈਂਸ ਇਸ ਦੇ ਉਲਟ ਕੰਮ ਕਰਦਾ ਹੈ: ਇਹ ਮਾਪਦਾ ਹੈ।', 'ਹਰ ਪਿਕਸਲ ਲਈ, ਹਰ ਚੈਨਲ ਵਿੱਚ, ਇਹ ਇੱਕ ਪਰਤ ਦੀ ਸੰਖਿਆ ਨੂੰ ਦੂਜੀ ਦੀ ਸੰਖਿਆ ਤੋਂ ਘਟਾਉਂਦਾ ਹੈ, ਅਤੇ ਨਿਸ਼ਾਨ ਸੁੱਟ ਦਿੰਦਾ ਹੈ।', 'ਜੋ ਬਚਦਾ ਹੈ ਉਹ ਦੋਵਾਂ ਸੰਖਿਆਵਾਂ ਵਿਚਕਾਰ ਦੂਰੀ ਹੈ — ਉਹ ਕਿੰਨੇ ਦੂਰ ਸਨ, ਇਸ ਯਾਦ ਤੋਂ ਬਿਨਾਂ ਕਿ ਕਿਹੜੀ ਵੱਡੀ ਸੀ।', 'ਬੱਸ ਇਹੀ ਸਾਰਾ ਮੋਡ ਹੈ: ਇੱਕ ਪੂਰਨ ਅੰਤਰ, ਤਿੰਨ ਵਾਰ ਗਿਣਿਆ ਗਿਆ, ਇੱਕ ਵਾਰ ਹਰ ਚੈਨਲ ਲਈ।'], ['ਇਸ ਦਾ ਨਿਰਪੱਖ ਰੰਗ ਕਾਲਾ ਹੈ।', 'ਕਿਸੇ ਵੀ ਬੈਕਡ੍ਰੌਪ ਉੱਤੇ ਕਾਲਾ ਰੱਖੋ ਅਤੇ ਘਟਾਅ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਸਿੱਧਾ ਵਾਪਸ ਦੇ ਦਿੰਦਾ ਹੈ: ਕਿਸੇ ਵੀ ਸੰਖਿਆ ਦੀ ਜ਼ੀਰੋ ਤੋਂ ਦੂਰੀ ਉਹ ਸੰਖਿਆ ਖੁਦ ਹੈ, ਇਸ ਲਈ ਕਾਲਾ ਉਹ ਰੰਗ ਹੈ ਜੋ ਤਸਵੀਰ ਨੂੰ ਇਕੱਲਾ ਛੱਡਦਾ ਹੈ।', 'ਇਸ ਦੀ ਬਜਾਏ ਉੱਪਰ ਚਿੱਟਾ ਰੱਖੋ, ਅਤੇ ਹਰ ਚੈਨਲ ਸਿਰੇ ਤੋਂ ਸਿਰੇ ਤੱਕ ਪਲਟ ਜਾਂਦਾ ਹੈ: ਕਿਸੇ ਵੀ ਸੰਖਿਆ ਦੀ ਇੱਕ ਤੋਂ ਦੂਰੀ ਇੱਕ ਘਟਾਓ ਉਹ ਸੰਖਿਆ ਹੈ, ਇਸ ਲਈ ਨਤੀਜਾ ਪੂਰਾ ਉਲਟਾਅ ਹੈ, ਬੈਕਡ੍ਰੌਪ ਦਾ ਫੋਟੋਗ੍ਰਾਫਿਕ ਨੈਗੇਟਿਵ।', 'ਅਤੇ ਤਸਵੀਰ ਦੀ ਇੱਕ ਹੂਬਹੂ ਕਾਪੀ ਇਸ ਉੱਤੇ ਰੱਖੋ, ਅਤੇ ਹਰ ਚੈਨਲ ਆਪਣੇ ਆਪ ਨੂੰ ਜ਼ੀਰੋ ਤੱਕ ਘਟਾ ਦਿੰਦਾ ਹੈ।', 'ਇੱਕੋ ਜਿਹੀਆਂ ਪਰਤਾਂ ਕਾਲਾ ਦਿੰਦੀਆਂ ਹਨ — ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ, ਚੈਨਲ ਦਰ ਚੈਨਲ, ਸ਼ੁੱਧ ਕਾਲੇ ਦਾ ਇੱਕ ਸਮਤਲ ਖੇਤਰ।'], ['ਇਸ ਐਟਲਸ ਦੇ ਜ਼ਿਆਦਾਤਰ ਮੋਡ ਇੱਕ ਪਾਸੇ ਧੱਕਦੇ ਹਨ — ਗੂੜ੍ਹਾ, ਜਾਂ ਹਲਕਾ।', 'ਡਿਫਰੈਂਸ ਇੱਕੋ ਵਾਰ ਦੋਵਾਂ ਪਾਸਿਆਂ ਵੱਲ ਧੱਕਦਾ ਹੈ, ਕਿਉਂਕਿ ਇਹ ਚਮਕ ਦੀ ਬਜਾਏ ਦੂਰੀ ਮਾਪਦਾ ਹੈ: ਇੱਕ ਚਮਕਦਾਰ ਬੈਕਡ੍ਰੌਪ ਉੱਤੇ ਗੂੜ੍ਹੀ ਉੱਪਰਲੀ ਪਰਤ ਅਤੇ ਇੱਕ ਗੂੜ੍ਹੇ ਉੱਤੇ ਚਮਕਦਾਰ ਉੱਪਰਲੀ ਪਰਤ ਠੀਕ ਉਹੀ ਨਤੀਜਾ ਵਾਪਸ ਕਰ ਸਕਦੀਆਂ ਹਨ।', 'ਉਹ ਸਮਰੂਪਤਾ ਇਸ ਨੂੰ ਇੱਕ ਮਾੜਾ ਮਿਸ਼ਰਣਕਾਰ ਅਤੇ ਇੱਕ ਸ਼ਾਨਦਾਰ ਖੋਜੀ ਬਣਾਉਂਦੀ ਹੈ।', 'ਦੋ ਫੋਟੋਆਂ ਉੱਤੇ ਡਿਫਰੈਂਸ ਲਾਓ ਜੋ ਇੱਕੋ ਜਿਹੀਆਂ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ, ਅਤੇ ਜੋ ਕੁਝ ਵੀ ਬਦਲਿਆ ਹੈ ਉਹ ਕਾਲੇ ਦੇ ਵਿਰੁੱਧ ਜਗਮਗਾਉਂਦਾ ਹੈ, ਜਦੋਂ ਕਿ ਜੋ ਨਹੀਂ ਬਦਲਿਆ ਉਹ ਕਾਲਾ ਰਹਿੰਦਾ ਹੈ ਅਤੇ ਗਾਇਬ ਹੋ ਜਾਂਦਾ ਹੈ।', 'ਇੱਕ ਪਰਤ ਨੂੰ ਇੱਕ ਪਿਕਸਲ ਖਿਸਕਾਓ ਅਤੇ ਕਿਨਾਰੇ ਰੰਗੀਨ ਝਾਲਰਾਂ ਵਿੱਚ ਖਿੜ ਜਾਂਦੇ ਹਨ — ਗਲਤ ਅਲਾਈਨਮੈਂਟ ਦਿਖਾਈ ਦੇਣ ਲੱਗ ਪੈਂਦੀ ਹੈ, ਅਤੇ ਇਸੇ ਲਈ ਅਲਾਈਨਮੈਂਟ ਜਾਂਚਾਂ ਅਤੇ ਫੋਰੈਂਸਿਕ ਤੁਲਨਾਵਾਂ ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਇਸ ਮੋਡ ਵੱਲ ਜਾਂਦੀਆਂ ਹਨ।'], ['ਡਿਫਰੈਂਸ ਵੱਖਰਾ ਹੈ: ਹਰ ਚੈਨਲ ਪੂਰੀ ਤਰ੍ਹਾਂ ਆਪਣੇ ਆਪ ਘਟਾਇਆ ਜਾਂਦਾ ਹੈ, ਚੈਨਲਾਂ ਵਿਚਕਾਰ ਕੋਈ ਗੱਲਬਾਤ ਨਹੀਂ, ਇਸ ਲਈ ਤਿੰਨ ਦੂਰੀਆਂ ਅਜਿਹੇ ਰੰਗ ਜੋੜ ਸਕਦੀਆਂ ਹਨ ਜੋ ਕਿਸੇ ਵੀ ਪਰਤ ਕੋਲ ਕਦੇ ਨਹੀਂ ਸਨ।', 'ਸੰਪਾਦਕ ਇਸ ਨੂੰ ਹਰ ਥਾਂ ਪੇਸ਼ ਕਰਦੇ ਹਨ ਜਿੱਥੇ ਐਟਲਸ ਪਹੁੰਚਦਾ ਹੈ — ਫੋਟੋਸ਼ਾਪ ਦੀ ਪਰਤ ਸੂਚੀ ਵਿੱਚ, ਅਤੇ ਹਰ ਬ੍ਰਾਊਜ਼ਰ ਦੇ C S S ਵਿੱਚ difference ਵਜੋਂ।', 'ਲੀਨੀਅਰ ਅਤੇ H D R ਡੇਟਾ ਵਿੱਚ ਫਾਰਮੂਲੇ ਨੂੰ ਕਿਸੇ ਬਚਾਅ ਦੀ ਲੋੜ ਨਹੀਂ: ਇਹ ਸਾਦਾ ਘਟਾਅ ਹੈ, ਲੀਨੀਅਰ ਰੌਸ਼ਨੀ ਦਾ ਮੂਲ, ਅਤੇ ਗਣਿਤ ਵਿੱਚ ਕੁਝ ਵੀ ਜਵਾਬ ਨੂੰ ਕਲੈਂਪ ਨਹੀਂ ਕਰਦਾ।', 'ਦੋ ਦੂਰ-ਦੂਰ H D R ਮੁੱਲ ਇੱਕ ਦੂਰੀ ਵਾਪਸ ਕਰਦੇ ਹਨ ਜੋ ਖੁਦ ਇੱਕ ਤੋਂ ਲੰਘ ਸਕਦੀ ਹੈ — ਚਿੱਟੇ ਤੋਂ ਵੱਡੀ, ਕੱਟੇ ਜਾਣ ਦੀ ਬਜਾਏ ਇਮਾਨਦਾਰੀ ਨਾਲ ਰਿਪੋਰਟ ਕੀਤੀ ਗਈ।', 'ਫੋਟੋਸ਼ਾਪ ਇਸੇ ਲਈ ਆਪਣੇ ਬੱਤੀ-ਬਿੱਟ ਮੋਡ ਵਿੱਚ ਡਿਫਰੈਂਸ ਪੇਸ਼ ਕਰਦਾ ਹੈ, ਉੱਥੇ ਬਚਣ ਵਾਲੇ ਮੋਡਾਂ ਦੀ ਛੋਟੀ ਸੂਚੀ ਵਿੱਚ।', 'ਅੱਗੇ, ਇਸ ਦੀ ਨਰਮ ਚਚੇਰੀ ਭੈਣ ਉਹੀ ਪਰਿਵਾਰਕ ਆਕਾਰ ਰੱਖਦੀ ਹੈ ਪਰ ਜਵਾਬ ਨੂੰ ਇੱਕ ਗੁਣਨਫਲ ਨਾਲ ਮੋੜਦੀ ਹੈ, ਤਾਂ ਜੋ ਇੱਕੋ ਜਿਹੀਆਂ ਪਰਤਾਂ ਹੁਣ ਕਾਲੇ ਉੱਤੇ ਨਾ ਉਤਰਨ।', 'ਐਕਸਕਲੂਜ਼ਨ।']]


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
        with open(os.path.join(SUBS, f"difference.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "difference.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Distance Between Two Numbers', 2: 'Black Changes Nothing', 3: 'A Detector, Not a Mixer', 4: 'Subtraction, At Any Range'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Difference? ({NAMES[lang]})",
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
