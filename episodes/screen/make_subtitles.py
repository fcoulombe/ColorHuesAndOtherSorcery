"""Subtitles for the Screen episode — What is Screen?

Created Dec 30, 2026, with the episode (Ep155 of the 172-episode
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

Outputs: subtitles/screen.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/screen.en.studio.srt (English, pre-shifted by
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


# Screen (Ep155) subtitle translations — sentence-aligned
# to the English beats (6/6/4/6). Machine drafts for owner review.
FR = [['Screen est Multiply vu dans un miroir, et il arrive avec la même arithmétique simple.', 'Pour chaque pixel, dans chaque canal, additionnez les deux nombres, puis soustrayez leur produit.', "Écrit dans l'autre sens, c'est un moins le produit de un moins chaque calque : inversez les deux calques, multipliez, et inversez le résultat.", 'Cette seconde forme est ce qui le trahit, parce que combiner deux couleurs par Screen donne exactement le Multiply inversé des couleurs inversées.', 'La moitié combinée à la moitié donne trois quarts, en rouge, en vert et en bleu pareillement.', 'Comme Multiply, le mode est séparable : chaque canal est traité entièrement seul, aveugle aux deux autres.'], ["Le noir est l'élément neutre de Screen, et la forme en miroir vous dit pourquoi d'un coup d'œil.", "Combinez n'importe quel nombre avec zéro et la somme moins le produit rend le nombre lui-même, donc un calque supérieur noir laisse l'arrière-plan exactement comme il l'a trouvé.", "Le blanc est le pôle opposé : combinez avec un et le résultat est un, quoi que l'arrière-plan en dessous contienne.", "Entre ces pôles, le mode ne peut qu'éclaircir, parce que dans le monde de zéro à un le résultat ne tombe jamais sous aucune des deux entrées.", 'Un arrière-plan à quarante pour cent sous un calque supérieur à cinquante pour cent atterrit à soixante-dix pour cent — plus lumineux que ses deux parents.', "Rien dans la formule ne peut retirer de la lumière; elle ne peut que garder la luminosité qu'on lui donne, ou y ajouter."], ["L'image physique est la projection : deux projecteurs visant un seul écran apportent chacun la lumière qui manque à l'autre, et le mur devant eux reçoit les deux à la fois.", "Les photographes ont rencontré la même arithmétique dans la chambre noire, en double exposition, où deux vues partagent un même morceau de film et leurs lumières s'additionnent.", "C'est la carrière que les éditeurs donnent au mode — halos, reflets et composites lumineux censés ajouter de la lumière à une image plutôt que remplacer ce qui s'y trouve déjà.", "Photoshop le classe dans son groupe d'éclaircissement, et le web l'a aussi : mix-blend-mode, screen, dans le C S S de chaque navigateur."], ["Le miroir de Screen, pourtant, a été poli pour le monde de zéro à un, et c'est le H D R qui révèle la couture.", "Le un dans un-moins est une constante de l'ancien intervalle : donnez à la forme inversée une valeur au-delà de un et ce terme devient négatif, et la formule cesse tranquillement de signifier la projection.", "La forme en produit calcule encore — additionnez les deux valeurs, soustrayez leur produit — mais au-delà de un elle peut assombrir aussi facilement qu'éclaircir, donc l'ancienne garantie a tout simplement disparu.", "La liste trente-deux bits de Photoshop raconte la même histoire du côté de l'éditeur : Screen n'y figure pas, l'exception notable parmi les modes classiques de cet atlas.", "L'épisode suivant soude enfin la paire : Multiply sous le gris moyen, Screen au-dessus, et le contraste lui-même devient un mode de fusion.", 'Overlay.']]
ES = [['Screen es Multiply visto en un espejo, y llega con la misma aritmética sencilla.', 'Para cada píxel, en cada canal, suma los dos números y luego resta su producto.', 'Escrito al revés, es uno menos el producto de uno menos cada capa: invierte ambas capas, multiplica e invierte el resultado.', 'Esa segunda forma es la pista reveladora, porque combinar dos colores con Screen da exactamente el Multiply invertido de los colores invertidos.', 'La mitad combinada con la mitad da tres cuartos, en rojo, en verde y en azul por igual.', 'Como Multiply, el modo es separable: cada canal se trata por completo solo, ciego a los otros dos.'], ['El negro es el elemento neutro de Screen, y la forma en espejo te dice por qué de un vistazo.', 'Combina cualquier número con cero y la suma menos el producto devuelve el propio número, así que una capa superior negra deja el fondo exactamente como lo encontró.', 'El blanco es el polo opuesto: combina con uno y el resultado es uno, contuviera lo que contuviera el fondo debajo.', 'Entre esos polos el modo solo puede aclarar, porque en el mundo de cero a uno el resultado nunca cae por debajo de ninguna de las dos entradas.', 'Un fondo al cuarenta por ciento bajo una capa superior al cincuenta por ciento aterriza en el setenta por ciento — más brillante que sus dos padres.', 'Nada en la fórmula puede quitar luz; solo puede conservar el brillo que se le da, o sumarle.'], ['La imagen física es la proyección: dos proyectores apuntando a una sola pantalla aportan cada uno la luz que le falta al otro, y la pared frente a ellos recibe ambas a la vez.', 'Los fotógrafos encontraron la misma aritmética en el cuarto oscuro, en la doble exposición, donde dos fotogramas comparten un mismo trozo de película y sus luces se suman.', 'Esa es la carrera que los editores dan al modo — brillos, destellos y compuestos luminosos que deben añadir luz a una imagen en lugar de reemplazar lo que ya está allí.', 'Photoshop lo archiva en su grupo de aclarado, y la web también lo tiene: mix-blend-mode, screen, en el C S S de cada navegador.'], ['El espejo de Screen, sin embargo, fue pulido para el mundo de cero a uno, y es el H D R donde la costura empieza a verse.', 'El uno en uno-menos es una constante del rango antiguo: alimenta la forma invertida con un valor más allá de uno y ese término se vuelve negativo, y la fórmula deja en silencio de significar proyección.', 'La forma en producto todavía calcula — suma los dos valores, resta su producto — pero más allá de uno puede oscurecer tan fácilmente como aclarar, así que la antigua garantía simplemente desapareció.', 'La lista de treinta y dos bits de Photoshop cuenta la misma historia desde el lado del editor: Screen no está en ella, la excepción notable entre los modos clásicos de este atlas.', 'El episodio siguiente suelda por fin la pareja: Multiply por debajo del gris medio, Screen por encima, y el contraste mismo se convierte en un modo de fusión.', 'Overlay.']]
IT = [['Screen è Multiply visto in uno specchio, e arriva con la stessa aritmetica semplice.', 'Per ogni pixel, in ogni canale, somma i due numeri e poi sottrai il loro prodotto.', 'Scritto al contrario, è uno meno il prodotto di uno meno ciascun livello: inverti entrambi i livelli, moltiplica e inverti il risultato.', "Quella seconda forma è l'indizio rivelatore, perché combinare due colori con Screen dà esattamente il Multiply invertito dei colori invertiti.", 'Metà combinata con metà dà tre quarti, nel rosso, nel verde e nel blu allo stesso modo.', 'Come Multiply, il modo è separabile: ogni canale viene trattato interamente da solo, cieco agli altri due.'], ["Il nero è l'elemento neutro di Screen, e la forma a specchio ti dice perché a colpo d'occhio.", 'Combina qualsiasi numero con zero e la somma meno il prodotto restituisce il numero stesso, quindi un livello superiore nero lascia lo sfondo esattamente come lo ha trovato.', 'Il bianco è il polo opposto: combina con uno e il risultato è uno, qualunque cosa contenesse lo sfondo sotto.', 'Tra quei poli il modo può solo schiarire, perché nel mondo da zero a uno il risultato non scende mai sotto nessuno dei due ingressi.', 'Uno sfondo al quaranta per cento sotto un livello superiore al cinquanta per cento atterra al settanta per cento — più luminoso di entrambi i suoi genitori.', 'Niente nella formula può togliere luce; può solo tenere la luminosità che le viene data, o aggiungervi.'], ["L'immagine fisica è la proiezione: due proiettori puntati su un unico schermo contribuiscono ciascuno con la luce che manca all'altro, e il muro davanti a loro le riceve entrambe insieme.", 'I fotografi hanno incontrato la stessa aritmetica in camera oscura, nella doppia esposizione, dove due fotogrammi condividono un unico pezzo di pellicola e le loro luci si sommano.', "È la carriera che gli editor danno al modo — bagliori, riflessi e compositi luminosi che devono aggiungere luce a un'immagine invece di sostituire ciò che c'è già.", "Photoshop lo archivia nel suo gruppo di schiarimento, e anche il web ce l'ha: mix-blend-mode, screen, nel CSS di ogni browser."], ["Lo specchio di Screen, però, è stato lucidato per il mondo da zero a uno, ed è l'H D R il punto in cui la cucitura comincia a vedersi.", "L'uno in uno-meno è una costante del vecchio intervallo: dai alla forma invertita un valore oltre uno e quel termine diventa negativo, e la formula smette in silenzio di significare proiezione.", 'La forma in prodotto calcola ancora — somma i due valori, sottrai il loro prodotto — ma oltre uno può scurire con la stessa facilità con cui schiarisce, quindi la vecchia garanzia è semplicemente sparita.', "L'elenco a trentadue bit di Photoshop racconta la stessa storia dal lato dell'editor: Screen non c'è, l'eccezione notevole tra i modi classici di questo atlante.", "L'episodio seguente salda finalmente la coppia: Multiply sotto il grigio medio, Screen sopra, e il contrasto stesso diventa un modo di fusione.", 'Overlay.']]
PT_BR = [['Screen é o Multiply visto num espelho, e chega com a mesma aritmética simples.', 'Para cada pixel, em cada canal, some os dois números e depois subtraia o produto deles.', 'Escrito ao contrário, é um menos o produto de um menos cada camada: inverta as duas camadas, multiplique e inverta o resultado.', 'Essa segunda forma é a pista reveladora, porque combinar duas cores com Screen dá exatamente o Multiply invertido das cores invertidas.', 'Metade combinada com metade dá três quartos, no vermelho, no verde e no azul igualmente.', 'Como o Multiply, o modo é separável: cada canal é tratado inteiramente sozinho, cego aos outros dois.'], ['O preto é o elemento neutro do Screen, e a forma em espelho diz o porquê de relance.', 'Combine qualquer número com zero e a soma menos o produto devolve o próprio número, então uma camada superior preta deixa o fundo exatamente como o encontrou.', 'O branco é o polo oposto: combine com um e o resultado é um, seja o que for que o fundo embaixo contivesse.', 'Entre esses polos, o modo só pode clarear, porque no mundo de zero a um o resultado nunca fica abaixo de nenhuma das duas entradas.', 'Um fundo a quarenta por cento sob uma camada superior a cinquenta por cento pousa em setenta por cento — mais brilhante que seus dois pais.', 'Nada na fórmula pode tirar luz; ela só pode manter o brilho que recebe, ou somar a ele.'], ['A imagem física é a projeção: dois projetores apontados para uma única tela contribuem cada um com a luz que falta ao outro, e a parede diante deles recebe as duas ao mesmo tempo.', 'Os fotógrafos encontraram a mesma aritmética no quarto escuro, na dupla exposição, onde dois quadros dividem um mesmo pedaço de filme e suas luzes se somam.', 'Essa é a carreira que os editores dão ao modo — brilhos, reflexos e composições luminosas que devem acrescentar luz a uma imagem, em vez de substituir o que já está lá.', 'O Photoshop o arquiva em seu grupo de clareamento, e a web também o tem: mix-blend-mode, screen, no CSS de cada navegador.'], ['O espelho do Screen, porém, foi polido para o mundo de zero a um, e é no H D R que a costura começa a aparecer.', 'O um em um-menos é uma constante da faixa antiga: alimente a forma invertida com um valor além de um e esse termo fica negativo, e a fórmula silenciosamente deixa de significar projeção.', 'A forma em produto ainda calcula — some os dois valores, subtraia o produto deles — mas além de um ela pode escurecer tão facilmente quanto clareia, então a antiga garantia simplesmente sumiu.', 'A lista de trinta e dois bits do Photoshop conta a mesma história pelo lado do editor: o Screen não está nela, a exceção notável entre os modos clássicos deste atlas.', 'O próximo episódio solda o par de uma vez: Multiply abaixo do cinza médio, Screen acima dele, e o próprio contraste vira um modo de mesclagem.', 'Overlay.']]
PT_PT = [['Screen é Multiply visto num espelho, e chega com a mesma aritmética simples.', 'Para cada píxel, em cada canal, some os dois números e depois subtraia o produto deles.', 'Escrito ao contrário, é um menos o produto de um menos cada camada: inverta as duas camadas, multiplique e inverta o resultado.', 'Essa segunda forma é a pista reveladora, porque combinar duas cores com Screen dá exactamente o Multiply invertido das cores invertidas.', 'Metade combinada com metade dá três quartos, no vermelho, no verde e no azul do mesmo modo.', 'Como Multiply, o modo é separável: cada canal é tratado inteiramente sozinho, cego aos outros dois.'], ['O preto é o elemento neutro de Screen, e a forma em espelho diz porquê num relance.', 'Combine qualquer número com zero e a soma menos o produto devolve o próprio número, pelo que uma camada de cima preta deixa o fundo exactamente como o encontrou.', 'O branco é o pólo oposto: combine com um e o resultado é um, fosse o que fosse que o fundo por baixo contivesse.', 'Entre esses pólos, o modo só pode clarear, porque no mundo de zero a um o resultado nunca fica abaixo de nenhuma das entradas.', 'Um fundo a quarenta por cento sob uma camada de cima a cinquenta por cento aterra nos setenta por cento — mais brilhante do que os seus dois progenitores.', 'Nada na fórmula consegue retirar luz; só consegue manter o brilho que lhe é dado, ou acrescentar-lhe.'], ['A imagem física é a projecção: dois projectores apontados para um único ecrã contribuem cada um com a luz que falta ao outro, e a parede diante deles recebe as duas ao mesmo tempo.', 'Os fotógrafos encontraram a mesma aritmética na câmara escura, na dupla exposição, onde duas fotografias partilham um mesmo pedaço de película e as suas luzes se somam.', 'É essa a carreira que os editores dão ao modo — brilhos, reflexos e compósitos luminosos que devem acrescentar luz a uma imagem em vez de substituir o que já lá está.', 'O Photoshop arquiva-o no seu grupo de clareamento, e a web também o tem: mix-blend-mode, screen, no CSS de qualquer navegador.'], ['O espelho de Screen, porém, foi polido para o mundo de zero a um, e é no H D R que a costura começa a notar-se.', 'O um em um-menos é uma constante da gama antiga: alimente a forma invertida com um valor para lá de um e esse termo torna-se negativo, e a fórmula deixa silenciosamente de significar projecção.', 'A forma em produto ainda calcula — some os dois valores, subtraia o produto deles — mas para lá de um pode escurecer tão facilmente como clareia, pelo que a antiga garantia simplesmente desapareceu.', 'A lista de trinta e dois bits do Photoshop conta a mesma história do lado do editor: Screen não está nela, a excepção notável entre os modos clássicos deste atlas.', 'O episódio seguinte solda finalmente o par: Multiply abaixo do cinzento médio, Screen acima dele, e o próprio contraste torna-se um modo de mistura.', 'Overlay.']]
ZH = [['滤色是镜中的正片叠底,它带着同样的简单算术而来。', '对每个像素、每个通道,把两个数字相加,然后减去它们的乘积。', '换一种写法,它是一减去一减每个图层之积:把两个图层都反相,相乘,再把结果反相回来。', '这第二种形式正是线索所在,因为对两种颜色做滤色,得到的恰好是反相颜色之乘积的反相。', '二分之一与二分之一滤色得四分之三,在红色、绿色和蓝色中都一样。', '和正片叠底一样,这个模式是可分离的:每个通道完全独立地处理,对另外两个通道一无所知。'], ['黑色是滤色的中性元素,镜像形式一眼就能说明原因。', '任何数字与零滤色,和减去乘积会返回这个数字本身,所以黑色的顶层让背景保持原样。', '白色是相反的极端:与一滤色,结果就是一,不管下面的背景里有什么。', '在这两个极端之间,这个模式只能变亮,因为在零到一的世界里,结果永远不会低于两个输入中的任何一个。', '百分之四十的背景在百分之五十的顶层之下,落在百分之七十——比它的两个来源都更亮。', '公式中的任何东西都不能拿走光;它只能保留被给予的亮度,或者在此之上增加。'], ['物理图景是投影:两台投影仪对准同一块屏幕,各自贡献对方所缺少的光,它们面前的墙同时接收两者。', '摄影师在暗房里遇到了同样的算术,在双重曝光中,两个画面共享同一块胶片,它们的光相加在一起。', '这就是编辑软件给这个模式的职业——辉光、耀斑和明亮的合成,它们应该为画面增加光,而不是替换已有的东西。', 'Photoshop 把它列在其变亮组中,网络上也有它:每个浏览器的 CSS 里都有 mix-blend-mode: screen。'], ['然而,滤色的镜子是为零到一的世界打磨的,而 H D R 正是接缝开始显露的地方。', '一减中的那个一是旧范围的常数:给反相形式喂一个超过一的值,这一项就会变成负数,公式便悄然不再意味着投影。', '乘积形式仍然可以计算——把两个值相加,减去它们的乘积——但超过一之后,它变暗和变亮一样容易,所以旧的保证就此消失。', 'Photoshop 的三十二位名单从编辑软件一侧讲述了同一个故事:滤色不在名单上,是这个图集经典模式中引人注目的例外。', '下一集终于把这一对焊接在一起:中间灰以下用正片叠底,以上用滤色,对比度本身成为一个混合模式。', '叠加。']]
PA = [['ਸਕ੍ਰੀਨ ਸ਼ੀਸ਼ੇ ਵਿੱਚ ਵੇਖਿਆ ਮਲਟੀਪਲਾਈ ਹੈ, ਅਤੇ ਇਹ ਉਸੇ ਸੌਖੇ ਅੰਕਗਣਿਤ ਨਾਲ ਆਉਂਦਾ ਹੈ।', 'ਹਰ ਪਿਕਸਲ ਲਈ, ਹਰ ਚੈਨਲ ਵਿੱਚ, ਦੋਵਾਂ ਸੰਖਿਆਵਾਂ ਨੂੰ ਜੋੜੋ, ਫਿਰ ਉਨ੍ਹਾਂ ਦਾ ਗੁਣਨਫਲ ਘਟਾਓ।', 'ਉਲਟਾ ਲਿਖਿਆ, ਇਹ ਇੱਕ ਘਟਾਓ ਹਰ ਪਰਤ ਦੇ ਇੱਕ ਘਟਾਓ ਦਾ ਗੁਣਨਫਲ ਹੈ: ਦੋਵਾਂ ਪਰਤਾਂ ਨੂੰ ਉਲਟਾਓ, ਗੁਣਾ ਕਰੋ, ਅਤੇ ਨਤੀਜੇ ਨੂੰ ਵਾਪਸ ਉਲਟਾਓ।', 'ਉਹ ਦੂਜਾ ਰੂਪ ਹੀ ਸੁਰਾਗ ਹੈ, ਕਿਉਂਕਿ ਦੋ ਰੰਗਾਂ ਨੂੰ ਸਕ੍ਰੀਨ ਕਰਨਾ ਉਲਟੇ ਰੰਗਾਂ ਦੇ ਉਲਟੇ ਗੁਣਨਫਲ ਨੂੰ ਬਿਲਕੁਲ ਦਿੰਦਾ ਹੈ।', 'ਅੱਧਾ ਅੱਧੇ ਨਾਲ ਸਕ੍ਰੀਨ ਕੀਤਾ ਤਿੰਨ ਚੌਥਾਈ ਦਿੰਦਾ ਹੈ, ਲਾਲ ਵਿੱਚ, ਹਰੇ ਵਿੱਚ ਅਤੇ ਨੀਲੇ ਵਿੱਚ ਇਵੇਂ ਹੀ।', 'ਮਲਟੀਪਲਾਈ ਵਾਂਗ, ਇਹ ਮੋਡ ਵੱਖਰਾ ਕਰਨ ਯੋਗ ਹੈ: ਹਰ ਚੈਨਲ ਪੂਰੀ ਤਰ੍ਹਾਂ ਆਪਣੇ ਆਪ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ, ਬਾਕੀ ਦੋਵਾਂ ਤੋਂ ਅਨਜਾਣ।'], ['ਕਾਲਾ ਸਕ੍ਰੀਨ ਦਾ ਨਿਰਪੱਖ ਤੱਤ ਹੈ, ਅਤੇ ਸ਼ੀਸ਼ੇ ਵਾਲਾ ਰੂਪ ਇੱਕ ਝਲਕ ਵਿੱਚ ਦੱਸਦਾ ਹੈ ਕਿਉਂ।', 'ਕਿਸੇ ਵੀ ਸੰਖਿਆ ਨੂੰ ਜ਼ੀਰੋ ਨਾਲ ਸਕ੍ਰੀਨ ਕਰੋ ਅਤੇ ਜੋੜ ਘਟਾਓ ਗੁਣਨਫਲ ਉਹੀ ਸੰਖਿਆ ਵਾਪਸ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਕਾਲੀ ਉੱਪਰਲੀ ਪਰਤ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਬਿਲਕੁਲ ਉਵੇਂ ਛੱਡਦੀ ਹੈ ਜਿਵੇਂ ਉਹ ਮਿਲਿਆ ਸੀ।', 'ਚਿੱਟਾ ਉਲਟਾ ਸਿਰਾ ਹੈ: ਇੱਕ ਨਾਲ ਸਕ੍ਰੀਨ ਕਰੋ ਅਤੇ ਨਤੀਜਾ ਇੱਕ ਹੈ, ਹੇਠਾਂ ਬੈਕਡ੍ਰੌਪ ਵਿੱਚ ਜੋ ਵੀ ਹੋਵੇ।', 'ਉਨ੍ਹਾਂ ਸਿਰਿਆਂ ਵਿਚਕਾਰ ਮੋਡ ਸਿਰਫ਼ ਚਮਕਾ ਸਕਦਾ ਹੈ, ਕਿਉਂਕਿ ਜ਼ੀਰੋ ਤੋਂ ਇੱਕ ਦੀ ਦੁਨੀਆ ਵਿੱਚ ਨਤੀਜਾ ਕਦੇ ਵੀ ਦੋਵਾਂ ਇਨਪੁਟਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਤੋਂ ਹੇਠਾਂ ਨਹੀਂ ਜਾਂਦਾ।', 'ਚਾਲੀ ਪ੍ਰਤੀਸ਼ਤ ਦਾ ਬੈਕਡ੍ਰੌਪ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਦੀ ਉੱਪਰਲੀ ਪਰਤ ਹੇਠ ਸੱਤਰ ਪ੍ਰਤੀਸ਼ਤ ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ — ਆਪਣੇ ਦੋਵਾਂ ਮਾਪਿਆਂ ਤੋਂ ਚਮਕਦਾਰ।', 'ਫਾਰਮੂਲੇ ਵਿੱਚ ਕੁਝ ਵੀ ਰੌਸ਼ਨੀ ਲੈ ਨਹੀਂ ਸਕਦਾ; ਇਹ ਸਿਰਫ਼ ਉਹ ਚਮਕ ਰੱਖ ਸਕਦਾ ਹੈ ਜੋ ਇਸ ਨੂੰ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ, ਜਾਂ ਇਸ ਵਿੱਚ ਵਾਧਾ ਕਰ ਸਕਦਾ ਹੈ।'], ['ਭੌਤਿਕ ਤਸਵੀਰ ਪ੍ਰੋਜੈਕਸ਼ਨ ਹੈ: ਇੱਕੋ ਸਕ੍ਰੀਨ ਵੱਲ ਇਸ਼ਾਰਾ ਕੀਤੇ ਦੋ ਪ੍ਰੋਜੈਕਟਰ ਹਰ ਇੱਕ ਉਹ ਰੌਸ਼ਨੀ ਦਿੰਦਾ ਹੈ ਜੋ ਦੂਜੇ ਕੋਲ ਘੱਟ ਹੈ, ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਸਾਹਮਣੇ ਵਾਲੀ ਕੰਧ ਦੋਵਾਂ ਨੂੰ ਇੱਕੋ ਵਾਰ ਪ੍ਰਾਪਤ ਕਰਦੀ ਹੈ।', 'ਫੋਟੋਗ੍ਰਾਫਰਾਂ ਨੂੰ ਉਹੀ ਅੰਕਗਣਿਤ ਹਨੇਰੇ ਕਮਰੇ ਵਿੱਚ ਮਿਲਿਆ, ਦੋਹਰੇ ਐਕਸਪੋਜ਼ਰ ਵਿੱਚ, ਜਿੱਥੇ ਦੋ ਫਰੇਮ ਫਿਲਮ ਦਾ ਇੱਕੋ ਟੁਕੜਾ ਸਾਂਝਾ ਕਰਦੇ ਹਨ ਅਤੇ ਉਨ੍ਹਾਂ ਦੀਆਂ ਰੌਸ਼ਨੀਆਂ ਜੁੜ ਜਾਂਦੀਆਂ ਹਨ।', 'ਇਹ ਉਹ ਕੈਰੀਅਰ ਹੈ ਜੋ ਸੰਪਾਦਕ ਇਸ ਮੋਡ ਨੂੰ ਦਿੰਦੇ ਹਨ — ਚਮਕਾਂ, ਲਿਸ਼ਕਾਂ ਅਤੇ ਚਮਕਦਾਰ ਕੰਪੋਜ਼ਿਟ ਜੋ ਤਸਵੀਰ ਵਿੱਚ ਪਹਿਲਾਂ ਤੋਂ ਮੌਜੂਦ ਚੀਜ਼ ਨੂੰ ਬਦਲਣ ਦੀ ਬਜਾਏ ਰੌਸ਼ਨੀ ਜੋੜਨ ਲਈ ਹੁੰਦੇ ਹਨ।', 'Photoshop ਇਸ ਨੂੰ ਆਪਣੇ ਲਾਈਟਨ ਗਰੁੱਪ ਵਿੱਚ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਵੈੱਬ ਕੋਲ ਵੀ ਇਹ ਹੈ: ਹਰ ਬ੍ਰਾਊਜ਼ਰ ਦੇ CSS ਵਿੱਚ mix-blend-mode, screen।'], ['ਸਕ੍ਰੀਨ ਦਾ ਸ਼ੀਸ਼ਾ, ਹਾਲਾਂਕਿ, ਜ਼ੀਰੋ ਤੋਂ ਇੱਕ ਦੀ ਦੁਨੀਆ ਲਈ ਘੜਿਆ ਗਿਆ ਸੀ, ਅਤੇ H D R ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਸੀਵਣ ਦਿਸਣ ਲੱਗਦੀ ਹੈ।', 'ਇੱਕ-ਘਟਾਓ ਵਿੱਚ ਇੱਕ ਪੁਰਾਣੀ ਰੇਂਜ ਦਾ ਸਥਿਰਾਂਕ ਹੈ: ਉਲਟੇ ਰੂਪ ਨੂੰ ਇੱਕ ਤੋਂ ਵੱਧ ਮੁੱਲ ਦਿਓ ਅਤੇ ਉਹ ਪਦ ਨਕਾਰਾਤਮਕ ਹੋ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਫਾਰਮੂਲਾ ਚੁੱਪਚਾਪ ਪ੍ਰੋਜੈਕਸ਼ਨ ਦਾ ਅਰਥ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ।', 'ਗੁਣਨਫਲ ਵਾਲਾ ਰੂਪ ਅਜੇ ਵੀ ਗਿਣਦਾ ਹੈ — ਦੋਵਾਂ ਮੁੱਲਾਂ ਨੂੰ ਜੋੜੋ, ਉਨ੍ਹਾਂ ਦਾ ਗੁਣਨਫਲ ਘਟਾਓ — ਪਰ ਇੱਕ ਤੋਂ ਪਾਰ ਇਹ ਚਮਕਾਉਣ ਜਿੰਨੀ ਆਸਾਨੀ ਨਾਲ ਗੂੜ੍ਹਾ ਵੀ ਕਰ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਪੁਰਾਣੀ ਗਾਰੰਟੀ ਬਸ ਖਤਮ ਹੋ ਗਈ ਹੈ।', 'Photoshop ਦੀ ਬੱਤੀ-ਬਿੱਟ ਸੂਚੀ ਸੰਪਾਦਕ ਵੱਲੋਂ ਉਹੀ ਕਹਾਣੀ ਦੱਸਦੀ ਹੈ: ਸਕ੍ਰੀਨ ਇਸ ਵਿੱਚ ਨਹੀਂ ਹੈ, ਇਸ ਐਟਲਸ ਦੇ ਕਲਾਸਿਕ ਮੋਡਾਂ ਵਿੱਚ ਧਿਆਨ ਖਿੱਚਣ ਵਾਲਾ ਅਪਵਾਦ।', 'ਅਗਲਾ ਐਪੀਸੋਡ ਆਖਰਕਾਰ ਇਸ ਜੋੜੀ ਨੂੰ ਵੈਲਡ ਕਰਦਾ ਹੈ: ਵਿਚਕਾਰਲੇ ਸਲੇਟੀ ਤੋਂ ਹੇਠਾਂ ਮਲਟੀਪਲਾਈ, ਉੱਪਰ ਸਕ੍ਰੀਨ, ਅਤੇ ਕੰਟ੍ਰਾਸਟ ਖੁਦ ਇੱਕ ਬਲੈਂਡ ਮੋਡ ਬਣ ਜਾਂਦਾ ਹੈ।', 'ਓਵਰਲੇ।']]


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
        with open(os.path.join(SUBS, f"screen.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "screen.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Multiply, Seen in a Mirror', 2: 'Black Lets It Through', 3: 'Two Projectors, One Screen', 4: 'The Mirror Cracks Past One'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Screen? ({NAMES[lang]})",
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
