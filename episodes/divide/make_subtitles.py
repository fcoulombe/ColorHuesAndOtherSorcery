"""Subtitles for the Divide episode — What is Divide?

Created Dec 30, 2026, with the episode (Ep149 of the 172-episode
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

Outputs: subtitles/divide.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/divide.en.studio.srt (English, pre-shifted by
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


# Divide (Ep149) subtitle translations — sentence-aligned
# to the English beats (5/5/4/6). Machine drafts for owner review.
FR = [["Divide fait l'arithmétique la plus audacieuse de l'atlas : il divise l'arrière-plan par la couleur supérieure elle-même, canal par canal.", "La formule tient en une ligne : l'arrière-plan divisé par la couleur supérieure, avec tout ce qui dépasse le haut de la gamme épinglé à un.", "Gardez ce diviseur en tête, parce que Color Dodge — l'autre division de cet atlas — divise par le complément de la couleur supérieure à la place.", "Même famille, autre diviseur, et un tempérament très différent : aucun complément n'est là pour adoucir le coup quand la couleur supérieure devient petite.", "Et une couleur supérieure d'exactement zéro est épinglée par décret : divisez par zéro ici, et la réponse est le blanc."], ["Le blanc est la couleur neutre : divisez par un, et l'arrière-plan traverse inchangé.", "Un arrière-plan à vingt pour cent sous une couleur supérieure à cinquante pour cent atterrit à quarante pour cent — sombre à l'entrée, plus clair à la sortie.", "Tout diviseur sous un rend le quotient plus grand que l'arrière-plan, donc Divide ne fait qu'éclaircir — il ne peut jamais assombrir.", "Un diviseur d'un demi double l'arrière-plan, et un diviseur d'un quart le quadruple, donc la plupart des arrière-plans atteignent l'épingle blanche bien avant que la couleur supérieure devienne vraiment sombre.", 'Le mode passe la plupart de sa gamme serré au blanc, et ne garde sa subtilité que là où la couleur supérieure reste lumineuse.'], ["Le mode est séparable : chaque canal divise de son côté, donc un calque supérieur coloré met les canaux à l'échelle par des facteurs différents, et les teintes bougent en s'éclaircissant.", "Sa plus belle heure est pratique, pas théâtrale : la correction de champ plat divise une photographie par une copie floue d'elle-même, ou par une image vierge éclairée par la même lumière inégale.", "L'illumination se multiplie dans une scène, donc la diviser en retour annule le vignettage et l'éclairage inégal, et laisse le détail propre de la scène debout.", "Divide est un natif de Photoshop, porté par les éditeurs qui reflètent l'étagère de Photoshop, tandis que la spécification du web et la liste de fusion du P D F le laissent toutes deux de côté."], ["Dans les données H D R et linéaires, Divide est inhabituellement honnête : un rapport de deux valeurs a un sens en soi, sans constante de l'ancienne gamme soudée dedans.", 'Aucun autre mode de cette famille ne peut en dire autant — sa réponse est un rapport pur, pas du tout une luminosité.', "La division reste bien définie sur des valeurs linéaires à n'importe quelle échelle, et c'est pourquoi la correction de champ plat se fait dans des pipelines linéaires, avant qu'un encodage réduise les nombres.", "Même ainsi, Photoshop n'offre pas Divide dans sa liste trente-deux bits, donc dans l'éditeur le mode reste chez lui dans le monde codé.", "Ensuite, l'atlas laisse complètement derrière lui cette arithmétique canal par canal, pour des modes qui jugent la couleur comme un tout.", 'Hue.']]
ES = [['Divide hace la aritmética más audaz del atlas: divide el fondo por el propio color superior, canal por canal.', 'La fórmula cabe en una línea: el fondo dividido por el color superior, con todo lo que pase la parte alta del rango fijado en uno.', 'Ten ese divisor en mente, porque Color Dodge — la otra división de este atlas — divide por el complemento del color superior en su lugar.', 'Misma familia, divisor distinto, y un temperamento muy diferente: ningún complemento está ahí para suavizar el golpe cuando el color superior se hace pequeño.', 'Y un color superior de exactamente cero se fija por decreto: divide por cero aquí, y la respuesta es blanco.'], ['El blanco es el color neutro: divide por uno, y el fondo pasa sin cambios.', 'Un fondo al veinte por ciento bajo un color superior al cincuenta por ciento aterriza al cuarenta por ciento — oscuro al entrar, más claro al salir.', 'Todo divisor bajo uno hace el cociente mayor que el fondo, así que Divide solo aclara — nunca puede oscurecer.', 'Un divisor de un medio duplica el fondo, y un divisor de un cuarto lo cuadruplica, así que la mayoría de los fondos alcanzan el pin blanco mucho antes de que el color superior se vuelva realmente oscuro.', 'El modo pasa la mayor parte de su rango recortado en blanco, y guarda su sutileza solo donde el color superior se mantiene luminoso.'], ['El modo es separable: cada canal divide por su cuenta, así que una capa superior coloreada escala los canales por factores distintos, y los tonos se desplazan al aclararse.', 'Su mejor hora es práctica, no teatral: la corrección de campo plano divide una fotografía por una copia borrosa de sí misma, o por un fotograma en blanco iluminado por la misma luz desigual.', 'La iluminación se multiplica en una escena, así que dividirla de vuelta cancela el viñeteado y la iluminación desigual, y deja el detalle propio de la escena en pie.', 'Divide es un nativo de Photoshop, llevado por los editores que reflejan el estante de Photoshop, mientras que la especificación de la web y la lista de fusión del P D F lo dejan fuera.'], ['En datos H D R y lineales, Divide es inusualmente honesto: una razón de dos valores es significativa en sí misma, sin ninguna constante del rango antiguo soldada dentro.', 'Ningún otro modo de esta familia puede decir tanto — su respuesta es una razón pura, no un brillo en absoluto.', 'La división sigue bien definida sobre valores lineales a cualquier escala, y por eso la corrección de campo plano se hace en flujos lineales, antes de que cualquier codificación encoja los números.', 'Aun así, Photoshop no ofrece Divide en su lista de treinta y dos bits, así que dentro del editor el modo se queda en casa en el mundo codificado.', 'A continuación, el atlas deja esta aritmética canal por canal completamente atrás, por modos que juzgan el color como un todo.', 'Hue.']]
IT = [["Divide fa l'aritmetica più audace dell'atlante: divide lo sfondo per il colore superiore stesso, canale per canale.", "La formula sta in una riga: lo sfondo diviso per il colore superiore, con tutto ciò che supera la cima dell'intervallo fissato a uno.", "Tieni a mente quel divisore, perché Color Dodge — l'altra divisione di questo atlante — divide invece per il complemento del colore superiore.", 'Stessa famiglia, divisore diverso, e un temperamento molto diverso: nessun complemento è lì ad attutire il colpo quando il colore superiore si fa piccolo.', 'E un colore superiore di esattamente zero è fissato per decreto: dividi per zero qui, e la risposta è bianco.'], ['Il bianco è il colore neutro: dividi per uno, e lo sfondo passa invariato.', 'Uno sfondo al venti per cento sotto un colore superiore al cinquanta per cento atterra al quaranta per cento — scuro in entrata, più chiaro in uscita.', 'Ogni divisore sotto uno rende il quoziente più grande dello sfondo, quindi Divide schiarisce soltanto — non può mai scurire.', 'Un divisore di un mezzo raddoppia lo sfondo, e un divisore di un quarto lo quadruplica, quindi la maggior parte degli sfondi raggiunge il perno bianco molto prima che il colore superiore diventi davvero scuro.', 'Il modo passa la maggior parte del suo intervallo serrato al bianco, e conserva la sua sottigliezza solo dove il colore superiore resta luminoso.'], ['Il modo è separabile: ogni canale divide per conto suo, quindi un livello superiore colorato scala i canali per fattori diversi, e le tinte si spostano mentre si schiariscono.', 'La sua ora più bella è pratica, non teatrale: la correzione a campo piatto divide una fotografia per una copia sfocata di sé stessa, o per un fotogramma vuoto illuminato dalla stessa luce irregolare.', "L'illuminazione si moltiplica in una scena, quindi dividerla via annulla la vignettatura e l'illuminazione irregolare, e lascia in piedi il dettaglio proprio della scena.", 'Divide è un nativo di Photoshop, portato dagli editor che rispecchiano lo scaffale di Photoshop, mentre la specifica del web e la lista di fusione del P D F lo lasciano entrambe fuori.'], ['Nei dati H D R e lineari, Divide è insolitamente onesto: un rapporto di due valori è significativo di per sé, senza nessuna costante del vecchio intervallo saldata dentro.', 'Nessun altro modo di questa famiglia può dire altrettanto — la sua risposta è un rapporto puro, per niente una luminosità.', 'La divisione resta ben definita su valori lineari a qualsiasi scala, ed è per questo che la correzione a campo piatto si fa in pipeline lineari, prima che qualsiasi codifica rimpicciolisca i numeri.', "Anche così, Photoshop non offre Divide nella sua lista a trentadue bit, quindi dentro l'editor il modo resta a casa nel mondo codificato.", "Poi, l'atlante lascia completamente alle spalle questa aritmetica canale per canale, per modi che giudicano il colore nel suo insieme.", 'Hue.']]
PT_BR = [['Divide faz a aritmética mais ousada do atlas: divide o fundo pela própria cor superior, canal por canal.', 'A fórmula cabe em uma linha: o fundo dividido pela cor superior, com tudo o que passar do topo da faixa preso em um.', 'Guarde esse divisor em mente, porque Color Dodge — a outra divisão deste atlas — divide pelo complemento da cor superior.', 'Mesma família, divisor diferente, e um temperamento muito diferente: nenhum complemento está ali para suavizar o golpe quando a cor superior fica pequena.', 'E uma cor superior de exatamente zero é fixada por decreto: divida por zero aqui, e a resposta é branco.'], ['O branco é a cor neutra: divida por um, e o fundo passa inalterado.', 'Um fundo a vinte por cento sob uma cor superior a cinquenta por cento pousa em quarenta por cento — escuro ao entrar, mais claro ao sair.', 'Todo divisor abaixo de um torna o quociente maior que o fundo, então Divide só clareia — nunca pode escurecer.', 'Um divisor de um meio dobra o fundo, e um divisor de um quarto o quadruplica, então a maioria dos fundos alcança o pino branco muito antes de a cor superior ficar realmente escura.', 'O modo passa a maior parte de sua faixa cortado no branco, e guarda sua sutileza apenas onde a cor superior permanece luminosa.'], ['O modo é separável: cada canal divide por conta própria, então uma camada superior colorida escala os canais por fatores diferentes, e os tons se deslocam ao clarear.', 'Sua melhor hora é prática, não teatral: a correção de campo plano divide uma fotografia por uma cópia borrada de si mesma, ou por um quadro em branco iluminado pela mesma luz irregular.', 'A iluminação se multiplica em uma cena, então dividi-la de volta cancela a vinheta e a iluminação irregular, e deixa o detalhe próprio da cena de pé.', 'Divide é um nativo do Photoshop, carregado pelos editores que espelham a prateleira do Photoshop, enquanto a especificação da web e a lista de mesclagem do P D F o deixam de fora.'], ['Em dados H D R e lineares, Divide é incomumente honesto: uma razão de dois valores é significativa por si só, sem nenhuma constante da faixa antiga soldada dentro.', 'Nenhum outro modo desta família pode dizer tanto — sua resposta é uma razão pura, não um brilho de forma alguma.', 'A divisão permanece bem definida sobre valores lineares em qualquer escala, e é por isso que a correção de campo plano é feita em pipelines lineares, antes que qualquer codificação encolha os números.', 'Mesmo assim, o Photoshop não oferece Divide em sua lista de trinta e dois bits, então dentro do editor o modo fica em casa no mundo codificado.', 'A seguir, o atlas deixa essa aritmética canal por canal completamente para trás, por modos que julgam a cor como um todo.', 'Hue.']]
PT_PT = [['Divide faz a aritmética mais ousada do atlas: divide o fundo pela própria cor de cima, canal a canal.', 'A fórmula cabe numa linha: o fundo dividido pela cor de cima, com tudo o que passar do topo da gama preso em um.', 'Guarde-se esse divisor em mente, porque Color Dodge — a outra divisão deste atlas — divide pelo complemento da cor de cima.', 'A mesma família, um divisor diferente, e um temperamento muito diferente: nenhum complemento está ali para suavizar o golpe quando a cor de cima fica pequena.', 'E uma cor de cima de exactamente zero é fixada por decreto: divida-se por zero aqui, e a resposta é branco.'], ['O branco é a cor neutra: divida-se por um, e o fundo atravessa inalterado.', 'Um fundo a vinte por cento sob uma cor de cima a cinquenta por cento aterra nos quarenta por cento — escuro à entrada, mais claro à saída.', 'Qualquer divisor abaixo de um torna o quociente maior do que o fundo, pelo que Divide só clareia — nunca pode escurecer.', 'Um divisor de metade duplica o fundo, e um divisor de um quarto quadruplica-o, pelo que a maioria dos fundos alcança o pino branco muito antes de a cor de cima ficar verdadeiramente escura.', 'O modo passa a maior parte da sua gama cortado no branco, e guarda a sua subtileza apenas onde a cor de cima se mantém luminosa.'], ['O modo é separável: cada canal divide por si só, pelo que uma camada de cima colorida escala os canais por factores diferentes, e os tons deslocam-se ao clarear.', 'A sua melhor hora é prática, não teatral: a correcção de campo plano divide uma fotografia por uma cópia desfocada de si própria, ou por um fotograma em branco iluminado pela mesma luz irregular.', 'A iluminação multiplica-se numa cena, pelo que dividi-la de volta anula a vinheta e a iluminação irregular, e deixa o detalhe próprio da cena de pé.', 'Divide é um nativo do Photoshop, trazido pelos editores que espelham a prateleira do Photoshop, ao passo que a especificação da web e a lista de mistura do P D F o deixam de fora.'], ['Em dados H D R e lineares, Divide é invulgarmente honesto: uma razão de dois valores é significativa por si só, sem nenhuma constante da gama antiga soldada dentro.', 'Nenhum outro modo desta família pode dizer tanto — a sua resposta é uma razão pura, de modo nenhum um brilho.', 'A divisão mantém-se bem definida sobre valores lineares a qualquer escala, e é por isso que a correcção de campo plano se faz em pipelines lineares, antes de qualquer codificação encolher os números.', 'Mesmo assim, o Photoshop não oferece Divide na sua lista de trinta e dois bits, pelo que dentro do editor o modo fica em casa no mundo codificado.', 'A seguir, o atlas deixa esta aritmética canal a canal completamente para trás, por modos que julgam a cor como um todo.', 'Hue.']]
ZH = [['除法是图集中最大胆的算术：它逐个通道地用背景除以顶层颜色本身。', '公式装得进一行：背景除以顶层颜色，任何超过范围顶部的部分都被钉在一。', '记住这个除数，因为颜色减淡——本图集中的另一个除法——除以的是顶层颜色的补数。', '同一个家族，不同的除数，脾气也很不一样：当顶层颜色变小时，没有补数来缓冲冲击。', '而恰好为零的顶层颜色由法令钉死：在这里除以零，答案是白色。'], ['白色是中性色：除以一，背景原封不动地穿过。', '百分之二十的背景在百分之五十的顶层颜色之下，落在百分之四十——进来时暗，出去时亮。', '每个小于一的除数都使商大于背景，所以除法只会变亮——永远不会变暗。', '二分之一的除数使背景翻倍，四分之一的除数使它翻两番，所以大多数背景在顶层颜色真正变暗之前早就到达了白色钉点。', '这个模式的大部分范围都花在钳制于白色上，只在顶层颜色保持明亮的地方保留其细腻。'], ['这个模式是可分离的：每个通道各自相除，所以彩色的顶层以不同的因子缩放通道，色调在变亮时发生偏移。', '它最辉煌的时刻是实用的，而不是戏剧性的：平场校正把一张照片除以它自己的模糊副本，或者除以被同样不均匀的光照亮的空白帧。', '照明以乘法进入场景，所以把它除回去就能抵消暗角和不均匀照明，并让场景自身的细节保留下来。', '除法是 Photoshop 的原生模式，由效仿 Photoshop 货架的编辑器携带，而网络规范和 P D F 混合列表都把它排除在外。'], ['在 H D R 和线性数据中，除法异常诚实：两个值的比率本身就有意义，内部没有焊入旧范围的常数。', '这个家族中没有其他模式能这么说——它的答案是一个纯粹的比率，根本不是亮度。', '除法在任何尺度的线性值上都保持良好定义，这就是为什么平场校正在线性流水线中完成，在任何编码缩小数字之前。', '即便如此，Photoshop 在其三十二位列表中不提供除法，所以在编辑器内部，这个模式留在编码世界中。', '接下来，这个图集把逐通道算术完全抛在后面，转向把颜色作为整体来评判的模式。', '色调。']]
PA = [['ਡਿਵਾਈਡ ਐਟਲਸ ਦੀ ਸਭ ਤੋਂ ਦਲੇਰ ਅੰਕਗਣਿਤ ਕਰਦਾ ਹੈ: ਇਹ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਉੱਪਰਲੇ ਰੰਗ ਨਾਲ ਹੀ ਭਾਗ ਦਿੰਦਾ ਹੈ, ਚੈਨਲ ਦਰ ਚੈਨਲ।', 'ਫਾਰਮੂਲਾ ਇੱਕ ਲਾਈਨ ਵਿੱਚ ਸਮਾ ਜਾਂਦਾ ਹੈ: ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਉੱਪਰਲੇ ਰੰਗ ਨਾਲ ਭਾਗ, ਅਤੇ ਰੇਂਜ ਦੇ ਸਿਖਰ ਤੋਂ ਅੱਗੇ ਜਾਣ ਵਾਲੀ ਹਰ ਚੀਜ਼ ਇੱਕ ਤੇ ਪਿੰਨ।', 'ਉਸ ਭਾਜਕ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖੋ, ਕਿਉਂਕਿ ਕਲਰ ਡੌਜ — ਇਸ ਐਟਲਸ ਦੀ ਦੂਜੀ ਭਾਗ — ਇਸ ਦੀ ਬਜਾਏ ਉੱਪਰਲੇ ਰੰਗ ਦੇ ਪੂਰਕ ਨਾਲ ਭਾਗ ਦਿੰਦਾ ਹੈ।', 'ਉਹੀ ਪਰਿਵਾਰ, ਵੱਖਰਾ ਭਾਜਕ, ਅਤੇ ਬਹੁਤ ਵੱਖਰਾ ਸੁਭਾਅ: ਜਦੋਂ ਉੱਪਰਲਾ ਰੰਗ ਛੋਟਾ ਹੁੰਦਾ ਹੈ ਤਾਂ ਝਟਕੇ ਨੂੰ ਨਰਮ ਕਰਨ ਲਈ ਕੋਈ ਪੂਰਕ ਨਹੀਂ ਖੜ੍ਹਾ।', 'ਅਤੇ ਬਿਲਕੁਲ ਜ਼ੀਰੋ ਦਾ ਉੱਪਰਲਾ ਰੰਗ ਹੁਕਮ ਨਾਲ ਪਿੰਨ ਕੀਤਾ ਜਾਂਦਾ ਹੈ: ਇੱਥੇ ਜ਼ੀਰੋ ਨਾਲ ਭਾਗ ਦਿਓ, ਅਤੇ ਜਵਾਬ ਚਿੱਟਾ ਹੈ।'], ['ਚਿੱਟਾ ਨਿਰਪੱਖ ਰੰਗ ਹੈ: ਇੱਕ ਨਾਲ ਭਾਗ ਦਿਓ, ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਬਿਨਾਂ ਬਦਲੇ ਲੰਘ ਜਾਂਦਾ ਹੈ।', 'ਵੀਹ ਪ੍ਰਤੀਸ਼ਤ ਤੇ ਇੱਕ ਬੈਕਡ੍ਰੌਪ, ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੇ ਇੱਕ ਉੱਪਰਲੇ ਰੰਗ ਹੇਠ, ਚਾਲੀ ਪ੍ਰਤੀਸ਼ਤ ਤੇ ਉਤਰਦਾ ਹੈ — ਅੰਦਰ ਜਾਂਦੇ ਸਮੇਂ ਗੂੜ੍ਹਾ, ਬਾਹਰ ਆਉਂਦੇ ਸਮੇਂ ਚਮਕਦਾਰ।', 'ਇੱਕ ਤੋਂ ਹੇਠਾਂ ਹਰ ਭਾਜਕ ਭਾਗਫਲ ਨੂੰ ਬੈਕਡ੍ਰੌਪ ਤੋਂ ਵੱਡਾ ਬਣਾ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਡਿਵਾਈਡ ਸਿਰਫ਼ ਚਮਕਾਉਂਦਾ ਹੈ — ਇਹ ਕਦੇ ਗੂੜ੍ਹਾ ਨਹੀਂ ਕਰ ਸਕਦਾ।', 'ਅੱਧੇ ਦਾ ਭਾਜਕ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਦੁੱਗਣਾ ਕਰ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਚੌਥਾਈ ਦਾ ਭਾਜਕ ਇਸ ਨੂੰ ਚੌਗੁਣਾ ਕਰ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਜ਼ਿਆਦਾਤਰ ਬੈਕਡ੍ਰੌਪ ਚਿੱਟੇ ਪਿੰਨ ਤੇ ਬਹੁਤ ਪਹਿਲਾਂ ਪਹੁੰਚ ਜਾਂਦੇ ਹਨ ਜਦੋਂ ਉੱਪਰਲਾ ਰੰਗ ਸੱਚਮੁੱਚ ਗੂੜ੍ਹਾ ਹੁੰਦਾ ਹੈ।', 'ਮੋਡ ਆਪਣੀ ਜ਼ਿਆਦਾਤਰ ਰੇਂਜ ਚਿੱਟੇ ਤੇ ਕਲਿੱਪ ਕਰਕੇ ਬਿਤਾਉਂਦਾ ਹੈ, ਅਤੇ ਆਪਣੀ ਸੂਖਮਤਾ ਸਿਰਫ਼ ਉੱਥੇ ਰੱਖਦਾ ਹੈ ਜਿੱਥੇ ਉੱਪਰਲਾ ਰੰਗ ਚਮਕਦਾਰ ਰਹਿੰਦਾ ਹੈ।'], ['ਮੋਡ ਵੱਖਰਾ ਹੋਣ ਯੋਗ ਹੈ: ਹਰ ਚੈਨਲ ਆਪਣੇ ਆਪ ਭਾਗ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਰੰਗੀਨ ਉੱਪਰਲੀ ਪਰਤ ਚੈਨਲਾਂ ਨੂੰ ਵੱਖ-ਵੱਖ ਗੁਣਕਾਂ ਨਾਲ ਸਕੇਲ ਕਰਦੀ ਹੈ, ਅਤੇ ਰੰਗਤਾਂ ਚਮਕਣ ਨਾਲ ਹਿੱਲਦੀਆਂ ਹਨ।', 'ਇਸ ਦਾ ਸਭ ਤੋਂ ਵਧੀਆ ਸਮਾਂ ਅਮਲੀ ਹੈ, ਨਾਟਕੀ ਨਹੀਂ: ਫਲੈਟ-ਫੀਲਡ ਸੁਧਾਰ ਇੱਕ ਫੋਟੋ ਨੂੰ ਆਪਣੀ ਧੁੰਦਲੀ ਕਾਪੀ ਨਾਲ ਭਾਗ ਦਿੰਦਾ ਹੈ, ਜਾਂ ਉਸੇ ਅਸਮਾਨ ਰੋਸ਼ਨੀ ਨਾਲ ਰੋਸ਼ਨ ਇੱਕ ਖਾਲੀ ਫਰੇਮ ਨਾਲ।', 'ਰੋਸ਼ਨੀ ਇੱਕ ਸੀਨ ਵਿੱਚ ਗੁਣਾ ਹੋ ਕੇ ਆਉਂਦੀ ਹੈ, ਇਸ ਲਈ ਇਸ ਨੂੰ ਵਾਪਸ ਭਾਗ ਦੇਣਾ ਵਿਗਨੇਟਿੰਗ ਅਤੇ ਅਸਮਾਨ ਰੋਸ਼ਨੀ ਨੂੰ ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਸੀਨ ਦਾ ਆਪਣਾ ਵੇਰਵਾ ਖੜ੍ਹਾ ਛੱਡ ਦਿੰਦਾ ਹੈ।', 'ਡਿਵਾਈਡ ਫੋਟੋਸ਼ਾਪ ਦਾ ਮੂਲ ਨਿਵਾਸੀ ਹੈ, ਫੋਟੋਸ਼ਾਪ ਦੀ ਸ਼ੈਲਫ ਨੂੰ ਦਰਸਾਉਣ ਵਾਲੇ ਸੰਪਾਦਕਾਂ ਦੁਆਰਾ ਲਿਆਂਦਾ ਗਿਆ, ਜਦੋਂ ਕਿ ਵੈੱਬ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਅਤੇ P D F ਬਲੈਂਡ ਸੂਚੀ ਦੋਵੇਂ ਇਸ ਨੂੰ ਬਾਹਰ ਛੱਡ ਦਿੰਦੀਆਂ ਹਨ।'], ['H D R ਅਤੇ ਲੀਨੀਅਰ ਡੇਟਾ ਵਿੱਚ, ਡਿਵਾਈਡ ਅਸਾਧਾਰਨ ਤੌਰ ਤੇ ਇਮਾਨਦਾਰ ਹੈ: ਦੋ ਮੁੱਲਾਂ ਦਾ ਅਨੁਪਾਤ ਆਪਣੇ ਆਪ ਵਿੱਚ ਅਰਥਪੂਰਨ ਹੈ, ਅੰਦਰ ਪੁਰਾਣੀ ਰੇਂਜ ਦਾ ਕੋਈ ਸਥਿਰਾਂਕ ਵੈਲਡ ਨਹੀਂ।', 'ਇਸ ਪਰਿਵਾਰ ਦਾ ਕੋਈ ਹੋਰ ਮੋਡ ਇੰਨਾ ਨਹੀਂ ਕਹਿ ਸਕਦਾ — ਇਸ ਦਾ ਜਵਾਬ ਇੱਕ ਸ਼ੁੱਧ ਅਨੁਪਾਤ ਹੈ, ਬਿਲਕੁਲ ਚਮਕ ਨਹੀਂ।', 'ਭਾਗ ਕਿਸੇ ਵੀ ਪੈਮਾਨੇ ਤੇ ਲੀਨੀਅਰ ਮੁੱਲਾਂ ਤੇ ਚੰਗੀ ਤਰ੍ਹਾਂ ਪਰਿਭਾਸ਼ਿਤ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਇਸੇ ਲਈ ਫਲੈਟ-ਫੀਲਡਿੰਗ ਲੀਨੀਅਰ ਪਾਈਪਲਾਈਨਾਂ ਵਿੱਚ ਕੀਤੀ ਜਾਂਦੀ ਹੈ, ਕਿਸੇ ਵੀ ਏਨਕੋਡਿੰਗ ਦੇ ਸੰਖਿਆਵਾਂ ਨੂੰ ਸੁੰਗੜਾਉਣ ਤੋਂ ਪਹਿਲਾਂ।', 'ਫਿਰ ਵੀ, ਫੋਟੋਸ਼ਾਪ ਆਪਣੀ ਬੱਤੀ-ਬਿਟ ਸੂਚੀ ਵਿੱਚ ਡਿਵਾਈਡ ਪੇਸ਼ ਨਹੀਂ ਕਰਦਾ, ਇਸ ਲਈ ਸੰਪਾਦਕ ਦੇ ਅੰਦਰ ਮੋਡ ਏਨਕੋਡ ਕੀਤੀ ਦੁਨੀਆ ਵਿੱਚ ਘਰ ਹੀ ਰਹਿੰਦਾ ਹੈ।', 'ਅੱਗੇ, ਐਟਲਸ ਇਸ ਚੈਨਲ-ਦਰ-ਚੈਨਲ ਅੰਕਗਣਿਤ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਪਿੱਛੇ ਛੱਡ ਦਿੰਦਾ ਹੈ, ਉਹਨਾਂ ਮੋਡਾਂ ਲਈ ਜੋ ਰੰਗ ਨੂੰ ਸਮੁੱਚੇ ਤੌਰ ਤੇ ਜੱਜ ਕਰਦੇ ਹਨ।', 'ਹਿਊ।']]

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
        with open(os.path.join(SUBS, f"divide.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "divide.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Division by the Source Itself', 2: 'White Is Neutral', 3: 'The Flat-Field Fix', 4: 'A Ratio That Survives HDR'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Divide? ({NAMES[lang]})",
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
