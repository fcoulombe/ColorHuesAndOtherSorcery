"""Subtitles for the Multiply episode — What is Multiply?

Created Dec 30, 2026, with the episode (Ep154 of the 172-episode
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

Outputs: subtitles/multiply.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/multiply.en.studio.srt (English, pre-shifted by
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


# Multiply (Ep154) subtitle translations — sentence-aligned
# to the English beats (6/6/4/6). Machine drafts for owner review.
FR = [["Les modes par composantes sont terminés, et l'atlas se referme sur les deux modes les plus anciens de tous.", 'Multiply est le premier des deux, et sa règle ne saurait être plus simple.', "Pour chaque pixel, dans chaque canal, multipliez le nombre de l'arrière-plan par le nombre du calque supérieur.", "Ce produit est le résultat — aucune addition, aucune comparaison, aucun verdict d'aucune sorte.", 'La moitié multipliée par la moitié donne un quart, en rouge, en vert et en bleu pareillement.', 'La spécification dit le mode séparable, parce que chaque canal est multiplié entièrement seul, aveugle aux deux autres.'], ["Le blanc est l'élément neutre de Multiply, et la raison tient dans l'arithmétique elle-même.", "Multipliez n'importe quel nombre par un et le nombre survit, donc un calque supérieur blanc — un dans chaque canal — laisse l'arrière-plan exactement comme il l'a trouvé.", "Le noir est le pôle opposé : multipliez par zéro et chaque canal s'effondre à zéro, quoi que l'arrière-plan contienne.", "Entre ces pôles, le mode ne peut qu'assombrir, parce qu'un produit de deux nombres entre zéro et un ne dépasse jamais ni l'un ni l'autre.", 'Un arrière-plan à quatre-vingts pour cent sous un calque supérieur à cinquante pour cent atterrit à quarante pour cent — plus sombre que ses deux parents.', "Rien dans la formule ne peut inventer de la luminosité; elle ne peut que garder la lumière qu'on lui donne, ou en retirer une partie."], ["L'image physique est celle de transparents empilés : posez un filtre sur un autre, et la lumière qui survit est le produit de ce que chaque filtre laisse passer seul.", "C'est pourquoi Multiply est le mode de l'ombre et de l'impression — les ombres, l'encre et le toner font leur travail en gardant une fraction de la lumière et en laissant passer le reste.", "C'est aussi la façon dont la lumière rencontre la surface en trois dimensions, où une lumière colorée et un mur coloré se multiplient canal par canal, exactement comme ces deux calques.", "Les éditeurs l'exposent partout : dans le groupe d'assombrissement de Photoshop, sur le web en C S S comme mix-blend-mode, multiply, et dans les documents P D F également."], ["Multiply est aussi la seule formule de cet atlas que le H D R n'a jamais demandé de changer.", "La multiplication n'a besoin ni de plafond ni de cas spécial : multipliez deux valeurs au-delà de un et le produit est simplement une valeur plus grande, une lumière plus forte décrite exactement telle quelle.", "Dans un pipeline linéaire, ce n'est pas un truc mais l'arithmétique native, la façon dont les couleurs de lumière et les couleurs de surface se combinent déjà avant qu'un encodage les touche.", 'Photoshop offre donc Multiply dans son mode trente-deux bits, sur la courte liste qui y survit aux côtés de Darken et de Lighten.', "L'épisode suivant est le miroir de Multiply : inversez les deux calques, multipliez les inverses, inversez le résultat — et le mode qui ne fait qu'assombrir devient un mode qui ne fait qu'éclaircir.", 'Screen.']]
ES = [['Los modos por componentes han terminado, y el atlas se cierra con los dos modos más antiguos de todos.', 'Multiply es el primero de ellos, y su regla no podría ser más sencilla.', 'Para cada píxel, en cada canal, multiplica el número del fondo por el número de la capa superior.', 'Ese producto es el resultado — sin suma, sin comparación, sin veredicto de ningún tipo.', 'La mitad por la mitad da un cuarto, en rojo, en verde y en azul por igual.', 'La especificación lo llama separable, porque cada canal se multiplica por completo solo, ciego a los otros dos.'], ['El blanco es el elemento neutro de Multiply, y la razón está en la propia aritmética.', 'Multiplica cualquier número por uno y el número sobrevive, así que una capa superior blanca — uno en cada canal — deja el fondo exactamente como lo encontró.', 'El negro es el polo opuesto: multiplica por cero y cada canal colapsa a cero, contuviera lo que contuviera el fondo.', 'Entre esos polos el modo solo puede oscurecer, porque un producto de dos números entre cero y uno nunca supera a ninguno de los dos.', 'Un fondo al ochenta por ciento bajo una capa superior al cincuenta por ciento aterriza en el cuarenta por ciento — más oscuro que sus dos padres.', 'Nada en la fórmula puede inventar brillo; solo puede conservar la luz que se le da, o quitar parte de ella.'], ['La imagen física es la de transparencias apiladas: pon un filtro sobre otro, y la luz que sobrevive es el producto de lo que cada filtro deja pasar por sí solo.', 'Por eso Multiply es el modo de la sombra y la impresión — las sombras, la tinta y el tóner hacen su trabajo quedándose con una fracción de la luz y dejando pasar el resto.', 'También es como la luz se encuentra con la superficie en tres dimensiones, donde una luz de color y una pared de color se multiplican canal a canal, exactamente como estas dos capas.', 'Los editores lo exponen en todas partes: en el grupo de oscurecimiento de Photoshop, en la web en C S S como mix-blend-mode, multiply, y también en los documentos P D F.'], ['Multiply es también la única fórmula de este atlas que el H D R nunca pidió cambiar.', 'La multiplicación no necesita techo ni caso especial: multiplica dos valores más allá de uno y el producto es simplemente un valor mayor, luz más brillante descrita exactamente tal como está.', 'En una tubería lineal no es un truco sino la aritmética nativa, la forma en que los colores de luz y los colores de superficie ya se combinan antes de que ninguna codificación los toque.', 'Photoshop ofrece por tanto Multiply en su modo de treinta y dos bits, en la corta lista que sobrevive allí junto a Darken y Lighten.', 'El episodio siguiente es el espejo de Multiply: invierte ambas capas, multiplica los inversos, invierte el resultado — y el modo que solo oscurece se convierte en un modo que solo aclara.', 'Screen.']]
IT = [["I modi per componente sono finiti, e l'atlante si chiude con i due modi più antichi di tutti.", 'Multiply è il primo dei due, e la sua regola non potrebbe essere più semplice.', 'Per ogni pixel, in ogni canale, moltiplica il numero dello sfondo per il numero del livello superiore.', 'Quel prodotto è il risultato — nessuna addizione, nessun confronto, nessun verdetto di alcun tipo.', 'Metà per metà dà un quarto, nel rosso, nel verde e nel blu allo stesso modo.', 'La specifica lo chiama separabile, perché ogni canale viene moltiplicato interamente da solo, cieco agli altri due.'], ["Il bianco è l'elemento neutro di Multiply, e la ragione sta nell'aritmetica stessa.", 'Moltiplica qualsiasi numero per uno e il numero sopravvive, quindi un livello superiore bianco — uno in ogni canale — lascia lo sfondo esattamente come lo ha trovato.', 'Il nero è il polo opposto: moltiplica per zero e ogni canale crolla a zero, qualunque cosa contenesse lo sfondo.', 'Tra quei poli il modo può solo scurire, perché un prodotto di due numeri tra zero e uno non supera mai nessuno dei due.', "Uno sfondo all'ottanta per cento sotto un livello superiore al cinquanta per cento atterra al quaranta per cento — più scuro di entrambi i suoi genitori.", 'Niente nella formula può inventare luminosità; può solo tenere la luce che le viene data, o toglierne una parte.'], ["L'immagine fisica è quella di trasparenze impilate: appoggia un filtro sull'altro, e la luce che sopravvive è il prodotto di ciò che ogni filtro lascia passare da solo.", "Ecco perché Multiply è il modo dell'ombra e della stampa — ombre, inchiostro e toner fanno il loro lavoro tenendo una frazione della luce e lasciando passare il resto.", 'È anche il modo in cui la luce incontra la superficie in tre dimensioni, dove una luce colorata e un muro colorato si moltiplicano canale per canale, esattamente come questi due livelli.', 'Gli editor lo espongono ovunque: nel gruppo di scurimento di Photoshop, sul web in C S S come mix-blend-mode, multiply, e anche nei documenti P D F.'], ["Multiply è anche l'unica formula di questo atlante che l'H D R non ha mai chiesto di cambiare.", "La moltiplicazione non ha bisogno di soffitto né di casi speciali: moltiplica due valori oltre uno e il prodotto è semplicemente un valore più grande, luce più intensa descritta esattamente com'è.", "In una pipeline lineare non è un trucco ma l'aritmetica nativa, il modo in cui i colori della luce e i colori della superficie si combinano già prima che qualsiasi codifica li tocchi.", 'Photoshop offre quindi Multiply nella sua modalità a trentadue bit, nella breve lista che vi sopravvive accanto a Darken e Lighten.', "L'episodio seguente è lo specchio di Multiply: inverti entrambi i livelli, moltiplica gli inversi, inverti il risultato — e il modo che può solo scurire diventa un modo che può solo schiarire.", 'Screen.']]
PT_BR = [['Os modos por componente acabaram, e o atlas se fecha com os dois modos mais antigos de todos.', 'Multiply é o primeiro deles, e sua regra não poderia ser mais simples.', 'Para cada pixel, em cada canal, multiplique o número do fundo pelo número da camada superior.', 'Esse produto é o resultado — sem soma, sem comparação, sem veredito de tipo algum.', 'Metade vezes metade dá um quarto, no vermelho, no verde e no azul igualmente.', 'A especificação o chama de separável, porque cada canal é multiplicado inteiramente sozinho, cego aos outros dois.'], ['O branco é o elemento neutro do Multiply, e a razão está na própria aritmética.', 'Multiplique qualquer número por um e o número sobrevive, então uma camada superior branca — um em cada canal — deixa o fundo exatamente como o encontrou.', 'O preto é o polo oposto: multiplique por zero e cada canal desaba para zero, seja o que for que o fundo contivesse.', 'Entre esses polos, o modo só pode escurecer, porque um produto de dois números entre zero e um nunca ultrapassa nenhum dos dois.', 'Um fundo a oitenta por cento sob uma camada superior a cinquenta por cento pousa em quarenta por cento — mais escuro que seus dois pais.', 'Nada na fórmula pode inventar brilho; ela só pode manter a luz que recebe, ou tirar parte dela.'], ['A imagem física é a de transparências empilhadas: coloque um filtro sobre outro, e a luz que sobrevive é o produto do que cada filtro deixa passar sozinho.', 'É por isso que Multiply é o modo da sombra e da impressão — sombras, tinta e toner fazem seu trabalho retendo uma fração da luz e deixando o resto passar.', 'É também como a luz encontra a superfície em três dimensões, onde uma luz colorida e uma parede colorida se multiplicam canal a canal, exatamente como estas duas camadas.', 'Os editores o expõem em toda parte: no grupo de escurecimento do Photoshop, na web em C S S como mix-blend-mode, multiply, e também em documentos P D F.'], ['Multiply é também a única fórmula deste atlas que o H D R nunca pediu para mudar.', 'A multiplicação não precisa de teto nem de caso especial: multiplique dois valores além de um e o produto é simplesmente um valor maior, luz mais brilhante descrita exatamente como está.', 'Num pipeline linear, isso não é truque, mas a aritmética nativa, a forma como as cores de luz e as cores de superfície já se combinam antes que qualquer codificação as toque.', 'O Photoshop, portanto, oferece o Multiply em seu modo de trinta e dois bits, na curta lista que sobrevive lá ao lado de Darken e Lighten.', 'O próximo episódio é o espelho do Multiply: inverta as duas camadas, multiplique os inversos, inverta o resultado — e o modo que só escurece vira um modo que só clareia.', 'Screen.']]
PT_PT = [['Os modos por componente terminaram, e o atlas fecha com os dois modos mais antigos de todos.', 'Multiply é o primeiro deles, e a sua regra não podia ser mais simples.', 'Para cada píxel, em cada canal, multiplique o número do fundo pelo número da camada de cima.', 'Esse produto é o resultado — sem soma, sem comparação, sem veredicto de espécie alguma.', 'Metade vezes metade dá um quarto, no vermelho, no verde e no azul do mesmo modo.', 'A especificação chama-lhe separável, porque cada canal é multiplicado inteiramente sozinho, cego aos outros dois.'], ['O branco é o elemento neutro de Multiply, e a razão está na própria aritmética.', 'Multiplique qualquer número por um e o número sobrevive, pelo que uma camada de cima branca — um em cada canal — deixa o fundo exactamente como o encontrou.', 'O preto é o pólo oposto: multiplique por zero e cada canal cai para zero, fosse o que fosse que o fundo contivesse.', 'Entre esses pólos, o modo só pode escurecer, porque um produto de dois números entre zero e um nunca ultrapassa nenhum deles.', 'Um fundo a oitenta por cento sob uma camada de cima a cinquenta por cento aterra nos quarenta por cento — mais escuro do que os seus dois progenitores.', 'Nada na fórmula consegue inventar brilho; só consegue manter a luz que lhe é dada, ou retirar-lhe uma parte.'], ['A imagem física é a de transparências empilhadas: ponha um filtro sobre outro, e a luz que sobrevive é o produto daquilo que cada filtro deixa passar sozinho.', 'É por isso que Multiply é o modo da sombra e da impressão — as sombras, a tinta e o toner fazem o seu trabalho retendo uma fracção da luz e deixando passar o resto.', 'É também assim que a luz encontra a superfície em três dimensões, onde uma luz colorida e uma parede colorida se multiplicam canal a canal, exactamente como estas duas camadas.', 'Os editores expõem-no em todo o lado: no grupo de escurecimento do Photoshop, na web em C S S como mix-blend-mode, multiply, e também nos documentos P D F.'], ['Multiply é também a única fórmula deste atlas que o H D R nunca pediu para mudar.', 'A multiplicação não precisa de tecto nem de caso especial: multiplique dois valores para lá de um e o produto é simplesmente um valor maior, luz mais brilhante descrita exactamente tal como está.', 'Num pipeline linear, isso não é truque, mas sim a aritmética nativa, a forma como as cores de luz e as cores de superfície já se combinam antes de qualquer codificação lhes tocar.', 'O Photoshop oferece assim Multiply no seu modo de trinta e dois bits, na curta lista que lá sobrevive ao lado de Darken e Lighten.', 'O episódio seguinte é o espelho de Multiply: inverta as duas camadas, multiplique os inversos, inverta o resultado — e o modo que só escurece torna-se um modo que só clareia.', 'Screen.']]
ZH = [['分量模式已经讲完,这个图集以最古老的两个模式收尾。', '正片叠底是其中的第一个,它的规则再简单不过。', '对每个像素、每个通道,把背景的数字乘以顶层的数字。', '这个乘积就是结果——没有加法,没有比较,没有任何判定。', '二分之一乘以二分之一得四分之一,在红色、绿色和蓝色中都一样。', '规范称它为可分离的,因为每个通道完全独立地相乘,对另外两个通道一无所知。'], ['白色是正片叠底的中性元素,原因就在算术本身之中。', '任何数字乘以一,这个数字就保留下来,所以白色的顶层——每个通道都是一——让背景保持原样。', '黑色是相反的极端:乘以零,每个通道都塌缩为零,不管背景里原来有什么。', '在这两个极端之间,这个模式只能变暗,因为两个介于零和一之间的数字的乘积永远不会超过它们中的任何一个。', '百分之八十的背景在百分之五十的顶层之下,落在百分之四十——比它的两个来源都更暗。', '公式中的任何东西都不能发明亮度;它只能保留被给予的光,或者拿走其中的一部分。'], ['物理图景是叠放的透明片:把一个滤镜放在另一个上面,存活下来的光是每个滤镜各自透过量的乘积。', '这就是为什么正片叠底是阴影与印刷的模式——阴影、油墨和墨粉都是靠保留一部分光、让其余部分通过来工作的。', '这也是光在三维中遇到表面的方式,有色的光和有色的墙逐通道相乘,正如这两个图层一样。', '编辑软件到处都提供它:在 Photoshop 的变暗组中,在网络上每个浏览器的 CSS 里写作 mix-blend-mode: multiply,在 PDF 文档中也一样。'], ['正片叠底也是这个图集中唯一一个 H D R 从未要求改变的公式。', '乘法不需要上限,也不需要特例:把两个超过一的值相乘,乘积只是一个更大的值,更亮的光被确切地描述出来。', '在线性流程中,这不是技巧,而是原生的算术,是光的颜色和表面的颜色在任何编码触及它们之前就已经结合的方式。', '因此 Photoshop 在其三十二位模式中提供正片叠底,它在那份短名单上,与变暗和变亮并存。', '下一集是正片叠底的镜像:把两个图层都反相,把反相后的结果相乘,再反相回来——只能变暗的模式就变成了只能变亮的模式。', '滤色。']]
PA = [['ਕੰਪੋਨੈਂਟ ਮੋਡ ਖਤਮ ਹੋ ਗਏ ਹਨ, ਅਤੇ ਐਟਲਸ ਸਭ ਤੋਂ ਪੁਰਾਣੇ ਦੋ ਮੋਡਾਂ ਨਾਲ ਬੰਦ ਹੁੰਦਾ ਹੈ।', 'ਮਲਟੀਪਲਾਈ ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਪਹਿਲਾ ਹੈ, ਅਤੇ ਇਸ ਦਾ ਨਿਯਮ ਇਸ ਤੋਂ ਸੌਖਾ ਨਹੀਂ ਹੋ ਸਕਦਾ।', 'ਹਰ ਪਿਕਸਲ ਲਈ, ਹਰ ਚੈਨਲ ਵਿੱਚ, ਬੈਕਡ੍ਰੌਪ ਦੀ ਸੰਖਿਆ ਨੂੰ ਉੱਪਰਲੀ ਪਰਤ ਦੀ ਸੰਖਿਆ ਨਾਲ ਗੁਣਾ ਕਰੋ।', 'ਉਹ ਗੁਣਨਫਲ ਹੀ ਨਤੀਜਾ ਹੈ — ਕੋਈ ਜੋੜ ਨਹੀਂ, ਕੋਈ ਤੁਲਨਾ ਨਹੀਂ, ਕਿਸੇ ਕਿਸਮ ਦਾ ਕੋਈ ਫੈਸਲਾ ਨਹੀਂ।', 'ਅੱਧਾ ਗੁਣਾ ਅੱਧਾ ਇੱਕ ਚੌਥਾਈ ਦਿੰਦਾ ਹੈ, ਲਾਲ ਵਿੱਚ, ਹਰੇ ਵਿੱਚ ਅਤੇ ਨੀਲੇ ਵਿੱਚ ਇਵੇਂ ਹੀ।', 'ਨਿਰਧਾਰਨ ਇਸ ਨੂੰ ਵੱਖਰਾ ਕਰਨ ਯੋਗ ਕਹਿੰਦਾ ਹੈ, ਕਿਉਂਕਿ ਹਰ ਚੈਨਲ ਪੂਰੀ ਤਰ੍ਹਾਂ ਆਪਣੇ ਆਪ ਗੁਣਾ ਹੁੰਦਾ ਹੈ, ਬਾਕੀ ਦੋਵਾਂ ਤੋਂ ਅਨਜਾਣ।'], ['ਚਿੱਟਾ ਮਲਟੀਪਲਾਈ ਦਾ ਨਿਰਪੱਖ ਤੱਤ ਹੈ, ਅਤੇ ਕਾਰਨ ਖੁਦ ਅੰਕਗਣਿਤ ਵਿੱਚ ਹੈ।', 'ਕਿਸੇ ਵੀ ਸੰਖਿਆ ਨੂੰ ਇੱਕ ਨਾਲ ਗੁਣਾ ਕਰੋ ਅਤੇ ਸੰਖਿਆ ਬਚ ਜਾਂਦੀ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਚਿੱਟੀ ਉੱਪਰਲੀ ਪਰਤ — ਹਰ ਚੈਨਲ ਵਿੱਚ ਇੱਕ — ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਬਿਲਕੁਲ ਉਵੇਂ ਛੱਡਦੀ ਹੈ ਜਿਵੇਂ ਉਹ ਮਿਲਿਆ ਸੀ।', 'ਕਾਲਾ ਉਲਟਾ ਸਿਰਾ ਹੈ: ਜ਼ੀਰੋ ਨਾਲ ਗੁਣਾ ਕਰੋ ਅਤੇ ਹਰ ਚੈਨਲ ਜ਼ੀਰੋ ਤੱਕ ਢਹਿ ਜਾਂਦਾ ਹੈ, ਬੈਕਡ੍ਰੌਪ ਵਿੱਚ ਜੋ ਵੀ ਹੋਵੇ।', 'ਉਨ੍ਹਾਂ ਸਿਰਿਆਂ ਵਿਚਕਾਰ ਮੋਡ ਸਿਰਫ਼ ਗੂੜ੍ਹਾ ਕਰ ਸਕਦਾ ਹੈ, ਕਿਉਂਕਿ ਜ਼ੀਰੋ ਅਤੇ ਇੱਕ ਵਿਚਕਾਰ ਦੋ ਸੰਖਿਆਵਾਂ ਦਾ ਗੁਣਨਫਲ ਕਦੇ ਵੀ ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੁੰਦਾ।', 'ਅੱਸੀ ਪ੍ਰਤੀਸ਼ਤ ਦਾ ਬੈਕਡ੍ਰੌਪ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਦੀ ਉੱਪਰਲੀ ਪਰਤ ਹੇਠ ਚਾਲੀ ਪ੍ਰਤੀਸ਼ਤ ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ — ਆਪਣੇ ਦੋਵਾਂ ਮਾਪਿਆਂ ਤੋਂ ਗੂੜ੍ਹਾ।', 'ਫਾਰਮੂਲੇ ਵਿੱਚ ਕੁਝ ਵੀ ਚਮਕ ਕੱਢ ਨਹੀਂ ਸਕਦਾ; ਇਹ ਸਿਰਫ਼ ਉਹ ਰੌਸ਼ਨੀ ਰੱਖ ਸਕਦਾ ਹੈ ਜੋ ਇਸ ਨੂੰ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ, ਜਾਂ ਇਸ ਦਾ ਕੁਝ ਹਿੱਸਾ ਲੈ ਸਕਦਾ ਹੈ।'], ['ਭੌਤਿਕ ਤਸਵੀਰ ਸਟੈਕ ਕੀਤੀਆਂ ਪਾਰਦਰਸ਼ਤਾਵਾਂ ਦੀ ਹੈ: ਇੱਕ ਫਿਲਟਰ ਦੂਜੇ ਉੱਤੇ ਰੱਖੋ, ਅਤੇ ਜੋ ਰੌਸ਼ਨੀ ਬਚਦੀ ਹੈ ਉਹ ਹਰ ਫਿਲਟਰ ਦੇ ਆਪਣੇ ਆਪ ਲੰਘਣ ਦੇਣ ਦਾ ਗੁਣਨਫਲ ਹੈ।', 'ਇਸੇ ਲਈ ਮਲਟੀਪਲਾਈ ਪਰਛਾਵੇਂ ਅਤੇ ਛਪਾਈ ਦਾ ਮੋਡ ਹੈ — ਪਰਛਾਵੇਂ, ਸਿਆਹੀ ਅਤੇ ਟੋਨਰ ਸਾਰੇ ਰੌਸ਼ਨੀ ਦਾ ਇੱਕ ਹਿੱਸਾ ਰੱਖ ਕੇ ਅਤੇ ਬਾਕੀ ਲੰਘਣ ਦੇ ਕੇ ਆਪਣਾ ਕੰਮ ਕਰਦੇ ਹਨ।', 'ਇਹ ਉਹ ਤਰੀਕਾ ਵੀ ਹੈ ਜਿਸ ਨਾਲ ਰੌਸ਼ਨੀ ਤਿੰਨ ਆਯਾਮਾਂ ਵਿੱਚ ਸਤਹ ਨੂੰ ਮਿਲਦੀ ਹੈ, ਜਿੱਥੇ ਇੱਕ ਰੰਗੀਨ ਰੌਸ਼ਨੀ ਅਤੇ ਇੱਕ ਰੰਗੀਨ ਕੰਧ ਚੈਨਲ ਦਰ ਚੈਨਲ ਗੁਣਾ ਹੁੰਦੀ ਹੈ, ਬਿਲਕੁਲ ਇਨ੍ਹਾਂ ਦੋ ਪਰਤਾਂ ਵਾਂਗ।', 'ਸੰਪਾਦਕ ਇਸ ਨੂੰ ਹਰ ਥਾਂ ਪੇਸ਼ ਕਰਦੇ ਹਨ: Photoshop ਦੇ ਡਾਰਕਨ ਗਰੁੱਪ ਵਿੱਚ, ਵੈੱਬ ਉੱਤੇ C S S ਵਿੱਚ mix-blend-mode, multiply ਵਜੋਂ, ਅਤੇ P D F ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਵੀ।'], ['ਮਲਟੀਪਲਾਈ ਇਸ ਐਟਲਸ ਦਾ ਉਹ ਇੱਕੋ-ਇੱਕ ਫਾਰਮੂਲਾ ਵੀ ਹੈ ਜਿਸ ਨੂੰ H D R ਨੇ ਕਦੇ ਬਦਲਣ ਲਈ ਨਹੀਂ ਕਿਹਾ।', 'ਗੁਣਾ ਨੂੰ ਨਾ ਛੱਤ ਚਾਹੀਦੀ ਹੈ ਨਾ ਖਾਸ ਕੇਸ: ਇੱਕ ਤੋਂ ਵੱਧ ਦੋ ਮੁੱਲਾਂ ਨੂੰ ਗੁਣਾ ਕਰੋ ਅਤੇ ਗੁਣਨਫਲ ਸਿਰਫ਼ ਇੱਕ ਵੱਡਾ ਮੁੱਲ ਹੈ, ਚਮਕਦਾਰ ਰੌਸ਼ਨੀ ਬਿਲਕੁਲ ਉਵੇਂ ਵਰਣਨ ਕੀਤੀ ਗਈ ਜਿਵੇਂ ਉਹ ਹੈ।', 'ਇੱਕ ਲੀਨੀਅਰ ਪਾਈਪਲਾਈਨ ਵਿੱਚ ਇਹ ਕੋਈ ਚਾਲ ਨਹੀਂ, ਸਗੋਂ ਮੂਲ ਅੰਕਗਣਿਤ ਹੈ, ਉਹ ਤਰੀਕਾ ਜਿਸ ਨਾਲ ਰੌਸ਼ਨੀ ਦੇ ਰੰਗ ਅਤੇ ਸਤਹ ਦੇ ਰੰਗ ਕਿਸੇ ਵੀ ਏਨਕੋਡਿੰਗ ਦੇ ਛੂਹਣ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਜੁੜਦੇ ਹਨ।', 'Photoshop ਇਸੇ ਲਈ ਆਪਣੇ ਬੱਤੀ-ਬਿੱਟ ਮੋਡ ਵਿੱਚ ਮਲਟੀਪਲਾਈ ਪੇਸ਼ ਕਰਦਾ ਹੈ, ਉਸ ਛੋਟੀ ਸੂਚੀ ਉੱਤੇ ਜੋ ਉੱਥੇ ਡਾਰਕਨ ਅਤੇ ਲਾਈਟਨ ਦੇ ਨਾਲ ਬਚਦੀ ਹੈ।', 'ਅਗਲਾ ਐਪੀਸੋਡ ਮਲਟੀਪਲਾਈ ਦਾ ਸ਼ੀਸ਼ਾ ਹੈ: ਦੋਵਾਂ ਪਰਤਾਂ ਨੂੰ ਉਲਟਾਓ, ਉਲਟਿਆਂ ਨੂੰ ਗੁਣਾ ਕਰੋ, ਨਤੀਜੇ ਨੂੰ ਵਾਪਸ ਉਲਟਾਓ — ਅਤੇ ਜੋ ਮੋਡ ਸਿਰਫ਼ ਗੂੜ੍ਹਾ ਕਰਦਾ ਸੀ ਉਹ ਸਿਰਫ਼ ਚਮਕਾਉਣ ਵਾਲਾ ਮੋਡ ਬਣ ਜਾਂਦਾ ਹੈ।', 'ਸਕ੍ਰੀਨ।']]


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
        with open(os.path.join(SUBS, f"multiply.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "multiply.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Oldest Arithmetic of All', 2: 'White Lets It Through', 3: 'Stacked Filters, Printed Shadows', 4: 'The One Formula HDR Never Changed'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Multiply? ({NAMES[lang]})",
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
