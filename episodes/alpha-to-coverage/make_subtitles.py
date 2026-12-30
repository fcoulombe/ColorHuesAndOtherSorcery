"""Subtitles for the Alpha-to-Coverage episode — What is Alpha-to-Coverage?

Created Dec 30, 2026, with the episode (Ep112 of the 172-episode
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

Outputs: subtitles/alpha-to-coverage.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/alpha-to-coverage.en.studio.srt (English, pre-shifted by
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


# Alpha-to-Coverage (Ep112) subtitle translations — sentence-aligned
# to the English beats (7/10/7/6). Machine drafts for owner review.
FR = [["La confession de l'épisode précédent avait un reste : la clôture grillagée, la branche découpée dans une texture par un test alpha.", 'La découpe se décide par pixel — chaque échantillon survit, ou aucun — donc le bord de la découpe ne reçoit aucun fondu, et il rampe quand la vue bouge.', 'Mais regardez ce que le test alpha jette.', "Le pixel de bord de la texture n'a jamais été simplement feuille ou pas feuille : son alpha enregistre une fraction — la feuille couvre autant du pixel, pas plus.", 'Le test arrondit cette fraction à tout ou rien.', "L'alpha-to-coverage est le refus d'arrondir.", "Il garde la fraction, et la paie dans la seule monnaie que l'épisode précédent a frappée : la couverture, échantillon par échantillon."], ['La clôture se dessine exactement comme avant — un ombrage par pixel, le marché du MSAA intact.', "Mais activez l'alpha-to-coverage, et l'alpha de l'ombrage cesse d'être une note de passage ou d'échec et devient un budget.", "Le matériel le convertit en un masque de couverture : une part des échantillons du pixel, en proportion de l'alpha.", 'Un alpha de un couvre chaque échantillon.', "Un alpha de zéro n'en couvre aucun.", "Un alpha d'un demi, à quatre échantillons, en couvre deux.", "Ce masque se combine avec la couverture propre du triangle — un échantillon doit être à l'intérieur de la géométrie et choisi par l'alpha — et les échantillons choisis sont écrits avec la couleur du pixel et leur propre profondeur, comme une géométrie opaque.", 'Aucune spécification ne dicte quels échantillons sont choisis.', 'Les garanties ne portent que sur le nombre : aucun à zéro, tous à un, et ça monte entre les deux.', "Le motif appartient au matériel — habituellement un tramage — donc les échantillons choisis se dispersent au lieu de s'agglutiner."], ['Maintenant, la résolution — la moyenne qui termine chaque pixel multi-échantillonné — fait le reste.', "Un pixel de bord dont l'alpha couvrait trois de ses huit échantillons aboutit dans l'image finie à trois huitièmes de feuille et cinq huitièmes de ce qui se tient derrière : le fondu que le test alpha ne pouvait pas donner, calculé sans une seule opération de mélange.", "Et parce que les échantillons couverts portent une profondeur, les découpes qui se chevauchent se trient d'elles-mêmes, échantillon par échantillon.", "Dessinez la clôture avant la haie ou après elle — l'image qui en sort est la même.", 'Aucun tri, aucun ordre de dessin, aucune passe spéciale.', "C'est le truc de la porte moustiquaire de l'épisode vingt-huit, reconstruit à l'intérieur du pixel : là, un motif de pixels entiers feignait une transparence ; ici, le motif est tissé d'échantillons, et l'alpha lui-même tient le pochoir.", 'Le feuillage dense, les clôtures, les cheveux — des surfaces faites de trous — sont là où il gagne sa place.'], ['La facture arrive par niveaux.', "Quatre échantillons achètent cinq alphas et pas un de plus — zéro, un quart, un demi, trois quarts, un — donc un doux dégradé d'alpha gravit un escalier de couverture.", 'Le tramage qui disperse les échantillons transforme les fondus doux en un grain fin et visible, et une vue en mouvement peut faire scintiller le motif.', "Deux couches translucides sur un même pixel se partagent ses échantillons par la profondeur, et non par l'équation de mélange — une approximation qui ne devient honnête qu'à mesure que le nombre d'échantillons grimpe.", "Et il n'en existe aucune version sans multi-échantillonnage : pas d'échantillons, pas de couverture à dépenser.", "La méthode suivante abandonne entièrement les échantillons, et répare l'image une fois terminée : le FXAA."]]

ES = [['La confesión del episodio anterior dejó un resto: la valla de tela metálica, la rama recortada de una textura por una prueba alfa.', 'El recorte se decide por píxel — sobrevive cada muestra, o ninguna — así que el borde del recorte no recibe ninguna mezcla, y se arrastra cuando la vista se mueve.', 'Pero mira lo que la prueba alfa tira a la basura.', 'El píxel de borde de la textura nunca fue simplemente hoja o no hoja: su alfa registra una fracción — la hoja cubre tanto del píxel, ni más.', 'La prueba redondea esa fracción a todo o nada.', 'El alfa-a-cobertura es la negativa a redondear.', 'Guarda la fracción, y la paga en la única moneda que el episodio anterior acuñó: cobertura, muestra a muestra.'], ['La valla se dibuja exactamente como antes — un sombreado por píxel, el trato del MSAA intacto.', 'Pero activa el alfa-a-cobertura, y el alfa del sombreado deja de ser una nota de aprobado o suspenso y se convierte en un presupuesto.', 'El hardware lo convierte en una máscara de cobertura: una parte de las muestras del píxel, en proporción al alfa.', 'Un alfa de uno cubre cada muestra.', 'Un alfa de cero no cubre ninguna.', 'Un alfa de un medio, con cuatro muestras, cubre dos de ellas.', 'Esa máscara se combina con la cobertura propia del triángulo — una muestra debe estar dentro de la geometría y ser elegida por el alfa — y las muestras elegidas se escriben con el color del píxel y su propia profundidad, como geometría opaca.', 'Ninguna especificación dicta qué muestras se eligen.', 'Las garantías son solo el conteo: ninguna en cero, todas en uno, y subiendo entre medias.', 'El patrón es del propio hardware — normalmente un tramado — así que las muestras elegidas se dispersan en vez de amontonarse.'], ['Ahora la resolución — el promedio que cierra cada píxel multimuestra — hace el resto.', 'Un píxel de borde cuyo alfa cubría tres de sus ocho muestras termina en la imagen acabada como tres octavos de hoja y cinco octavos de lo que haya detrás: la mezcla que la prueba alfa no podía dar, calculada sin una sola operación de mezcla.', 'Y como las muestras cubiertas llevan profundidad, los recortes que se solapan se ordenan solos, muestra a muestra.', 'Dibuja la valla antes del seto o después — la imagen sale igual.', 'Sin ordenación, sin orden de dibujo, sin pasada especial.', 'Es el truco de la puerta mosquitera del episodio veintiocho, reconstruido dentro del píxel: allí, un patrón de píxeles enteros fingía una transparencia; aquí el patrón está tejido de muestras, y el propio alfa sostiene la plantilla.', 'El follaje denso, las vallas, el pelo — superficies hechas de agujeros — son donde se gana su lugar.'], ['La cuenta llega por niveles.', 'Cuatro muestras compran cinco alfas y ni uno más — cero, un cuarto, un medio, tres cuartos, uno — así que un degradado suave de alfa sube una escalera de cobertura.', 'El tramado que dispersa las muestras convierte los fundidos suaves en un grano fino y visible, y una vista en movimiento puede hacer titilar el patrón.', 'Dos capas translúcidas sobre un píxel comparten sus muestras por profundidad, no por la ecuación de mezcla — una aproximación que solo se vuelve honesta a medida que sube el número de muestras.', 'Y no existe ninguna versión sin multimuestreo: sin muestras, no hay cobertura que gastar.', 'El método siguiente abandona por completo las muestras, y repara la imagen una vez terminada: FXAA.']]

IT = [["La confessione dell'episodio scorso aveva un resto: la recinzione a maglie, il ramo ritagliato da una texture con un test alfa.", 'Il ritaglio si decide per pixel — ogni campione sopravvive, o nessuno — così il bordo del ritaglio non riceve alcuna fusione, e striscia quando la vista si muove.', 'Ma guarda cosa butta via il test alfa.', 'Il pixel di bordo della texture non è mai stato semplicemente foglia o non foglia: il suo alfa registra una frazione — la foglia copre tanto del pixel, niente di più.', 'Il test arrotonda quella frazione a tutto o niente.', "L'alfa-su-copertura è il rifiuto di arrotondare.", "Conserva la frazione, e la paga nell'unica moneta coniata dall'episodio precedente: la copertura, campione per campione."], ["La recinzione si disegna esattamente come prima — un'ombreggiatura per pixel, il patto dell'MSAA intatto.", "Ma attiva l'alfa-su-copertura, e l'alfa dell'ombreggiatura smette di essere un voto di promosso o bocciato e diventa un budget.", "L'hardware lo converte in una maschera di copertura: una quota dei campioni del pixel, in proporzione all'alfa.", 'Un alfa di uno copre ogni campione.', 'Un alfa di zero non ne copre nessuno.', 'Un alfa di un mezzo, a quattro campioni, ne copre due.', "Quella maschera si combina con la copertura propria del triangolo — un campione deve stare dentro la geometria ed essere scelto dall'alfa — e i campioni scelti vengono scritti con il colore del pixel e la loro propria profondità, come geometria opaca.", 'Nessuna specifica detta quali campioni vengono scelti.', 'Le garanzie riguardano solo il conteggio: nessuno a zero, tutti a uno, e in mezzo si sale.', "Il motivo è dell'hardware stesso — di solito un dithering — così i campioni scelti si sparpagliano invece di ammassarsi."], ['Ora la risoluzione — la media che chiude ogni pixel multicampione — fa il resto.', "Un pixel di bordo il cui alfa copriva tre dei suoi otto campioni finisce nell'immagine completata come tre ottavi di foglia e cinque ottavi di qualunque cosa ci sia dietro: la fusione che il test alfa non poteva dare, calcolata senza una sola operazione di fusione.", 'E poiché i campioni coperti portano la profondità, i ritagli sovrapposti si ordinano da soli, campione per campione.', "Disegna la recinzione prima della siepe o dopo di essa — l'immagine viene fuori uguale.", 'Nessun ordinamento, nessun ordine di disegno, nessuna passata speciale.', "È il trucco della porta a zanzariera dell'episodio ventotto, ricostruito dentro il pixel: lì, un motivo di pixel interi fingeva una trasparenza; qui il motivo è tessuto di campioni, e l'alfa stesso regge lo stencil.", 'Il fogliame denso, le recinzioni, i capelli — superfici fatte di buchi — sono dove si guadagna il suo posto.'], ['Il conto arriva a livelli.', 'Quattro campioni comprano cinque alfa e non di più — zero, un quarto, un mezzo, tre quarti, uno — così una morbida sfumatura di alfa sale una scala di copertura.', 'Il dithering che sparpaglia i campioni trasforma le dissolvenze morbide in una grana fine e visibile, e una vista in movimento può far scintillare il motivo.', "Due strati traslucidi su un pixel ne condividono i campioni per profondità, non per l'equazione di fusione — un'approssimazione che diventa onesta solo man mano che il numero di campioni sale.", 'E non ne esiste alcuna versione senza multicampionamento: niente campioni, niente copertura da spendere.', "Il metodo successivo abbandona del tutto i campioni, e ripara l'immagine una volta finita: FXAA."]]

PT_BR = [['A confissão do episódio passado tinha um resto: a cerca de tela, o galho recortado de uma textura por um teste alfa.', 'O recorte é decidido por pixel — cada amostra sobrevive, ou nenhuma — então a borda do recorte não recebe mistura alguma, e rasteja quando a vista se move.', 'Mas olhe o que o teste alfa joga fora.', 'O pixel de borda da textura nunca foi simplesmente folha ou não-folha: seu alfa registra uma fração — a folha cobre tanto do pixel, nada mais.', 'O teste arredonda essa fração para tudo ou nada.', 'O alfa-para-cobertura é a recusa de arredondar.', 'Ele guarda a fração, e a paga na única moeda que o episódio passado cunhou: cobertura, amostra por amostra.'], ['A cerca é desenhada exatamente como antes — um sombreamento por pixel, o acordo do MSAA intocado.', 'Mas ligue o alfa-para-cobertura, e o alfa do sombreamento deixa de ser uma nota de aprovação ou reprovação e vira um orçamento.', 'O hardware o converte em uma máscara de cobertura: uma parcela das amostras do pixel, em proporção ao alfa.', 'Um alfa de um cobre cada amostra.', 'Um alfa de zero não cobre nenhuma.', 'Um alfa de um meio, com quatro amostras, cobre duas delas.', 'Essa máscara se combina com a cobertura do próprio triângulo — uma amostra precisa estar dentro da geometria e ser escolhida pelo alfa — e as amostras escolhidas são escritas com a cor do pixel e sua própria profundidade, como geometria opaca.', 'Nenhuma especificação dita quais amostras são escolhidas.', 'As garantias são só a contagem: nenhuma em zero, todas em um, e subindo no meio.', 'O padrão é do próprio hardware — normalmente um dithering — então as amostras escolhidas se espalham em vez de se amontoar.'], ['Agora a resolução — a média que encerra cada pixel multissamostrado — faz o resto.', 'Um pixel de borda cujo alfa cobria três de suas oito amostras termina na imagem pronta como três oitavos de folha e cinco oitavos do que estiver atrás: a mistura que o teste alfa não podia dar, calculada sem uma única operação de mistura.', 'E como as amostras cobertas carregam profundidade, os recortes sobrepostos se ordenam sozinhos, amostra por amostra.', 'Desenhe a cerca antes da sebe ou depois dela — a imagem sai a mesma.', 'Sem ordenação, sem ordem de desenho, sem passe especial.', 'É o truque da porta de tela do episódio vinte e oito, reconstruído dentro do pixel: lá, um padrão de pixels inteiros fingia uma transparência; aqui o padrão é tecido de amostras, e o próprio alfa segura o estêncil.', 'A folhagem densa, as cercas, o cabelo — superfícies feitas de buracos — são onde ele ganha seu lugar.'], ['A conta chega em níveis.', 'Quatro amostras compram cinco alfas e nem um a mais — zero, um quarto, um meio, três quartos, um — então um degradê suave de alfa sobe uma escada de cobertura.', 'O dithering que espalha as amostras transforma os desvanecimentos suaves em um grão fino e visível, e uma vista em movimento pode fazer o padrão cintilar.', 'Duas camadas translúcidas sobre um pixel compartilham suas amostras por profundidade, não pela equação de mistura — uma aproximação que só fica honesta conforme o número de amostras sobe.', 'E não existe versão alguma sem multissamostragem: sem amostras, não há cobertura para gastar.', 'O próximo método abandona as amostras por completo, e conserta a imagem depois de pronta: FXAA.']]

PT_PT = [['A confissão do episódio anterior tinha um resto: a vedação de rede, o ramo recortado de uma textura por um teste alfa.', 'O recorte decide-se por pixel — cada amostra sobrevive, ou nenhuma — por isso a borda do recorte não recebe mistura alguma, e vai rastejando à medida que a vista se move.', 'Mas veja o que o teste alfa deita fora.', 'O pixel de borda da textura nunca foi simplesmente folha ou não-folha: o seu alfa regista uma fracção — a folha cobre esta parte do pixel, nem mais.', 'O teste arredonda essa fracção para tudo ou nada.', 'O alfa-para-cobertura é a recusa de arredondar.', 'Guarda a fracção, e paga-a na única moeda que o episódio anterior cunhou: cobertura, amostra a amostra.'], ['A vedação desenha-se exactamente como antes — um sombreamento por pixel, o acordo do MSAA intacto.', 'Mas ligue o alfa-para-cobertura, e o alfa do sombreamento deixa de ser uma nota de passagem ou chumbo e passa a ser um orçamento.', 'O hardware converte-o numa máscara de cobertura: uma parcela das amostras do pixel, em proporção ao alfa.', 'Um alfa de um cobre cada amostra.', 'Um alfa de zero não cobre nenhuma.', 'Um alfa de um meio, com quatro amostras, cobre duas delas.', 'Essa máscara combina-se com a cobertura do próprio triângulo — uma amostra tem de estar dentro da geometria e ser escolhida pelo alfa — e as amostras escolhidas são escritas com a cor do pixel e a sua própria profundidade, como geometria opaca.', 'Nenhuma especificação dita quais as amostras escolhidas.', 'As garantias são apenas a contagem: nenhuma a zero, todas a um, e a subir pelo meio.', 'O padrão é do próprio hardware — normalmente um dithering — por isso as amostras escolhidas se dispersam em vez de se aglomerarem.'], ['Agora a resolução — a média que fecha cada pixel multi-amostrado — faz o resto.', 'Um pixel de borda cujo alfa cobria três das suas oito amostras acaba na imagem final como três oitavos de folha e cinco oitavos do que estiver atrás: a mistura que o teste alfa não podia dar, calculada sem uma única operação de mistura.', 'E como as amostras cobertas transportam profundidade, os recortes sobrepostos ordenam-se sozinhos, amostra a amostra.', 'Desenhe a vedação antes da sebe ou depois dela — a imagem sai igual.', 'Sem ordenação, sem ordem de desenho, sem passagem especial.', 'É o truque da porta de rede do episódio vinte e oito, reconstruído dentro do pixel: lá, um padrão de pixels inteiros fingia uma transparência; aqui o padrão é tecido de amostras, e o próprio alfa segura o stencil.', 'A folhagem densa, as vedações, o cabelo — superfícies feitas de buracos — é onde ele ganha o seu lugar.'], ['A conta chega em níveis.', 'Quatro amostras compram cinco alfas e nem mais um — zero, um quarto, um meio, três quartos, um — por isso um gradiente suave de alfa sobe uma escada de cobertura.', 'O dithering que dispersa as amostras transforma as transições suaves num grão fino e visível, e uma vista em movimento pode pôr o padrão a cintilar.', 'Duas camadas translúcidas sobre um pixel partilham as suas amostras por profundidade, não pela equação de mistura — uma aproximação que só se torna honesta à medida que o número de amostras sobe.', 'E não existe versão alguma sem multi-amostragem: sem amostras, não há cobertura para gastar.', 'O método seguinte abandona as amostras por completo, e repara a imagem depois de estar pronta: FXAA.']]

ZH = [['上一集的自白还留了个尾巴：铁丝网栅栏，那根被 alpha 测试从纹理里切出来的树枝。', '切割是按像素决定的——每个样本要么全部存活，要么一个不剩——所以切口的边缘得不到任何混合，并且会随着视角移动而爬行。', '但看看 alpha 测试扔掉了什么。', '纹理的边缘像素从来不是简单的叶子或非叶子：它的 alpha 记录着一个分数——叶子覆盖了这个像素的这么多，不多不少。', '测试把那个分数四舍五入成全有或全无。', 'Alpha 转覆盖率，就是拒绝四舍五入。', '它保留那个分数，并用上一集铸造的唯一货币来支付它：覆盖率，逐个样本地支付。'], ['栅栏的绘制和以前一模一样——每像素一次着色，MSAA 的交易原封不动。', '但打开 alpha 转覆盖率，着色的 alpha 就不再是及格或不及格的分数，而变成了一笔预算。', '硬件把它转换成一个覆盖掩码：该像素样本中的一份，按 alpha 的比例分配。', 'Alpha 为一，覆盖每一个样本。', 'Alpha 为零，一个也不覆盖。', 'Alpha 为二分之一时，在四个样本里覆盖其中两个。', '这个掩码与三角形自身的覆盖相结合——一个样本必须既在几何体之内，又被 alpha 选中——被选中的样本以像素的颜色和它们各自的深度被写入，就像不透明几何体一样。', '没有任何规范规定该选择哪些样本。', '所保证的只有数量：零时一个都没有，一时全部都有，中间逐渐上升。', '图案由硬件自己决定——通常是一种抖动——所以被选中的样本会分散开，而不是挤成一团。'], ['现在，解析——那个为每个多重采样像素收尾的平均——完成了剩下的工作。', '一个边缘像素，它的 alpha 覆盖了八个样本中的三个，最终在成品图像中呈现为八分之三的叶子和八分之五的背后之物：这正是 alpha 测试给不了的混合，不用任何一次混合操作算出来的。', '而且因为被覆盖的样本携带深度，重叠的切口会逐个样本地自行排序。', '先画栅栏再画树篱，或者反过来——出来的画面都一样。', '不用排序，不用绘制顺序，不用特殊通道。', '这就是第二十八集里的纱门把戏，在像素内部重建了一遍：在那里，整像素的图案伪造出透明；在这里，图案由样本编织而成，而 alpha 本身就是那块镂空模板。', '茂密的枝叶、栅栏、头发——由孔洞构成的表面——正是它大显身手的地方。'], ['账单是按等级送来的。', '四个样本只能买到五个 alpha，多一个都没有——零、四分之一、二分之一、四分之三、一——所以柔和的 alpha 渐变只能爬上一道覆盖率的阶梯。', '把样本分散开的抖动，会把平滑的淡变变成细而可见的颗粒，而移动的视角能让图案闪烁起来。', '同一像素上的两个半透明层按深度分享它的样本，而不是按混合方程——这是一种近似，只有样本数增加时才变得诚实。', '而且它没有任何不用多重采样的版本：没有样本，就没有覆盖率可花。', '下一个方法彻底抛弃样本，在图像完成之后再来修复它：FXAA。']]

PA = [['ਪਿਛਲੇ ਐਪੀਸੋਡ ਦੇ ਇਕਬਾਲੀਆ ਬਿਆਨ ਵਿੱਚ ਇੱਕ ਬਚਿਆ ਹਿੱਸਾ ਸੀ: ਚੇਨ-ਲਿੰਕ ਵਾੜ, ਉਹ ਟਾਹਣੀ ਜੋ ਇੱਕ ਅਲਫ਼ਾ ਟੈਸਟ ਨਾਲ ਟੈਕਸਚਰ ਵਿੱਚੋਂ ਕੱਟੀ ਗਈ।', 'ਕੱਟ ਪ੍ਰਤੀ ਪਿਕਸਲ ਤੈਅ ਹੁੰਦਾ ਹੈ — ਹਰ ਸੈਂਪਲ ਬਚਦਾ ਹੈ, ਜਾਂ ਕੋਈ ਨਹੀਂ — ਇਸ ਲਈ ਕੱਟ ਦੇ ਕਿਨਾਰੇ ਨੂੰ ਕੋਈ ਮਿਸ਼ਰਣ ਨਹੀਂ ਮਿਲਦਾ, ਅਤੇ ਨਜ਼ਰ ਦੇ ਹਿੱਲਣ ਨਾਲ ਇਹ ਰੀਂਗਦਾ ਹੈ।', 'ਪਰ ਵੇਖੋ ਅਲਫ਼ਾ ਟੈਸਟ ਸੁੱਟ ਕੀ ਦਿੰਦਾ ਹੈ।', 'ਟੈਕਸਚਰ ਦਾ ਕਿਨਾਰੇ ਵਾਲਾ ਪਿਕਸਲ ਕਦੇ ਸਿਰਫ਼ ਪੱਤਾ ਜਾਂ ਨਾ-ਪੱਤਾ ਨਹੀਂ ਸੀ: ਇਸ ਦਾ ਅਲਫ਼ਾ ਇੱਕ ਹਿੱਸਾ ਦਰਜ ਕਰਦਾ ਹੈ — ਪੱਤਾ ਇਸ ਪਿਕਸਲ ਦਾ ਇੰਨਾ ਹਿੱਸਾ ਢੱਕਦਾ ਹੈ, ਇਸ ਤੋਂ ਵੱਧ ਨਹੀਂ।', 'ਟੈਸਟ ਉਸ ਹਿੱਸੇ ਨੂੰ ਸਭ ਕੁਝ ਜਾਂ ਕੁਝ ਨਹੀਂ ਵਿੱਚ ਗੋਲ ਕਰ ਦਿੰਦਾ ਹੈ।', 'ਅਲਫ਼ਾ-ਟੂ-ਕਵਰੇਜ ਉਹ ਗੋਲ ਕਰਨ ਤੋਂ ਇਨਕਾਰ ਹੈ।', 'ਇਹ ਉਸ ਹਿੱਸੇ ਨੂੰ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਇਸ ਨੂੰ ਉਸ ਇੱਕੋ ਮੁਦਰਾ ਵਿੱਚ ਅਦਾ ਕਰਦਾ ਹੈ ਜੋ ਪਿਛਲੇ ਐਪੀਸੋਡ ਨੇ ਢਾਲੀ ਸੀ: ਕਵਰੇਜ, ਸੈਂਪਲ ਦਰ ਸੈਂਪਲ।'], ['ਵਾੜ ਬਿਲਕੁਲ ਪਹਿਲਾਂ ਵਾਂਗ ਖਿੱਚੀ ਜਾਂਦੀ ਹੈ — ਪ੍ਰਤੀ ਪਿਕਸਲ ਇੱਕ ਸ਼ੇਡਿੰਗ, MSAA ਦਾ ਸੌਦਾ ਅਛੂਤਾ।', 'ਪਰ ਅਲਫ਼ਾ-ਟੂ-ਕਵਰੇਜ ਚਾਲੂ ਕਰੋ, ਅਤੇ ਸ਼ੇਡਿੰਗ ਦਾ ਅਲਫ਼ਾ ਪਾਸ-ਜਾਂ-ਫੇਲ ਗਰੇਡ ਹੋਣਾ ਬੰਦ ਕਰ ਕੇ ਇੱਕ ਬਜਟ ਬਣ ਜਾਂਦਾ ਹੈ।', 'ਹਾਰਡਵੇਅਰ ਇਸ ਨੂੰ ਇੱਕ ਕਵਰੇਜ ਮਾਸਕ ਵਿੱਚ ਬਦਲ ਦਿੰਦਾ ਹੈ: ਪਿਕਸਲ ਦੇ ਸੈਂਪਲਾਂ ਦਾ ਇੱਕ ਹਿੱਸਾ, ਅਲਫ਼ਾ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ।', 'ਇੱਕ ਦਾ ਅਲਫ਼ਾ ਹਰ ਸੈਂਪਲ ਨੂੰ ਢੱਕਦਾ ਹੈ।', 'ਜ਼ੀਰੋ ਦਾ ਅਲਫ਼ਾ ਕਿਸੇ ਨੂੰ ਨਹੀਂ ਢੱਕਦਾ।', "ਅੱਧੇ ਦਾ ਅਲਫ਼ਾ, ਚਾਰ ਸੈਂਪਲਾਂ 'ਤੇ, ਉਹਨਾਂ ਵਿੱਚੋਂ ਦੋ ਨੂੰ ਢੱਕਦਾ ਹੈ।", 'ਉਹ ਮਾਸਕ ਤਿਕੋਣ ਦੀ ਆਪਣੀ ਕਵਰੇਜ ਨਾਲ ਮਿਲਾਇਆ ਜਾਂਦਾ ਹੈ — ਇੱਕ ਸੈਂਪਲ ਨੂੰ ਜਿਓਮੈਟਰੀ ਦੇ ਅੰਦਰ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ ਅਤੇ ਅਲਫ਼ਾ ਦੁਆਰਾ ਚੁਣਿਆ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ — ਅਤੇ ਚੁਣੇ ਹੋਏ ਸੈਂਪਲ ਪਿਕਸਲ ਦੇ ਰੰਗ ਅਤੇ ਆਪਣੀ ਡੂੰਘਾਈ ਨਾਲ ਲਿਖੇ ਜਾਂਦੇ ਹਨ, ਅਪਾਰਦਰਸ਼ੀ ਜਿਓਮੈਟਰੀ ਵਾਂਗ।', 'ਕੋਈ ਨਿਰਧਾਰਨ ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਕਿਹੜੇ ਸੈਂਪਲ ਚੁਣੇ ਜਾਂਦੇ ਹਨ।', "ਗਰੰਟੀਆਂ ਸਿਰਫ਼ ਗਿਣਤੀ ਦੀਆਂ ਹਨ: ਜ਼ੀਰੋ 'ਤੇ ਕੋਈ ਨਹੀਂ, ਇੱਕ 'ਤੇ ਸਾਰੇ, ਅਤੇ ਵਿਚਕਾਰ ਵਧਦੇ ਹੋਏ।", "ਪੈਟਰਨ ਹਾਰਡਵੇਅਰ ਦਾ ਆਪਣਾ ਹੈ — ਆਮ ਤੌਰ 'ਤੇ ਇੱਕ ਡਿਦਰ — ਇਸ ਲਈ ਚੁਣੇ ਹੋਏ ਸੈਂਪਲ ਢੇਰ ਹੋਣ ਦੀ ਬਜਾਏ ਖਿੱਲਰ ਜਾਂਦੇ ਹਨ।"], ['ਹੁਣ ਰੈਜ਼ੋਲਵ — ਉਹ ਔਸਤ ਜੋ ਹਰ ਮਲਟੀਸੈਂਪਲ ਪਿਕਸਲ ਨੂੰ ਖਤਮ ਕਰਦਾ ਹੈ — ਬਾਕੀ ਕੰਮ ਕਰਦਾ ਹੈ।', 'ਇੱਕ ਕਿਨਾਰੇ ਵਾਲਾ ਪਿਕਸਲ ਜਿਸ ਦੇ ਅਲਫ਼ਾ ਨੇ ਇਸ ਦੇ ਅੱਠ ਸੈਂਪਲਾਂ ਵਿੱਚੋਂ ਤਿੰਨ ਢੱਕੇ ਸਨ, ਮੁਕੰਮਲ ਤਸਵੀਰ ਵਿੱਚ ਅੱਠਵਾਂ-ਤਿੰਨ ਪੱਤੇ ਅਤੇ ਅੱਠਵਾਂ-ਪੰਜ ਜੋ ਵੀ ਇਸ ਦੇ ਪਿੱਛੇ ਖੜ੍ਹਾ ਹੈ ਵਜੋਂ ਉੱਤਰਦਾ ਹੈ: ਉਹ ਮਿਸ਼ਰਣ ਜੋ ਅਲਫ਼ਾ ਟੈਸਟ ਨਹੀਂ ਦੇ ਸਕਿਆ, ਬਿਨਾਂ ਕਿਸੇ ਇੱਕ ਮਿਸ਼ਰਣ ਕਾਰਵਾਈ ਦੇ ਗਿਣਿਆ ਗਿਆ।', 'ਅਤੇ ਕਿਉਂਕਿ ਢੱਕੇ ਹੋਏ ਸੈਂਪਲ ਡੂੰਘਾਈ ਲੈਂਦੇ ਹਨ, ਓਵਰਲੈਪ ਹੋਣ ਵਾਲੇ ਕਟਆਊਟ ਆਪਣੇ ਆਪ ਛਾਂਟਦੇ ਹਨ, ਸੈਂਪਲ ਦਰ ਸੈਂਪਲ।', 'ਵਾੜ ਨੂੰ ਝਾੜੀ ਤੋਂ ਪਹਿਲਾਂ ਖਿੱਚੋ ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ — ਤਸਵੀਰ ਇੱਕੋ ਜਿਹੀ ਨਿਕਲਦੀ ਹੈ।', 'ਕੋਈ ਛਾਂਟ ਨਹੀਂ, ਕੋਈ ਡਰਾਅ ਆਰਡਰ ਨਹੀਂ, ਕੋਈ ਖਾਸ ਪਾਸ ਨਹੀਂ।', 'ਇਹ ਅੱਠਾਈਵੇਂ ਐਪੀਸੋਡ ਦੀ ਸਕ੍ਰੀਨ-ਡੋਰ ਚਾਲ ਹੈ, ਪਿਕਸਲ ਦੇ ਅੰਦਰ ਮੁੜ ਬਣਾਈ ਗਈ: ਉੱਥੇ, ਪੂਰੇ ਪਿਕਸਲਾਂ ਦੇ ਪੈਟਰਨ ਨੇ ਪਾਰਦਰਸ਼ਤਾ ਦਾ ਭਰਮ ਬਣਾਇਆ; ਇੱਥੇ ਪੈਟਰਨ ਸੈਂਪਲਾਂ ਤੋਂ ਬੁਣਿਆ ਗਿਆ ਹੈ, ਅਤੇ ਅਲਫ਼ਾ ਖੁਦ ਸਟੈਂਸਿਲ ਫੜਦਾ ਹੈ।', 'ਸੰਘਣੇ ਪੱਤੇ, ਵਾੜਾਂ, ਵਾਲ — ਛੇਕਾਂ ਨਾਲ ਬਣੀਆਂ ਸਤ੍ਹਾਵਾਂ — ਉਹ ਥਾਂ ਹਨ ਜਿੱਥੇ ਇਹ ਆਪਣੀ ਥਾਂ ਕਮਾਉਂਦਾ ਹੈ।'], ['ਬਿੱਲ ਪੱਧਰਾਂ ਵਿੱਚ ਆਉਂਦਾ ਹੈ।', 'ਚਾਰ ਸੈਂਪਲ ਪੰਜ ਅਲਫ਼ਾ ਖਰੀਦਦੇ ਹਨ ਅਤੇ ਇਸ ਤੋਂ ਵੱਧ ਨਹੀਂ — ਜ਼ੀਰੋ, ਇੱਕ ਚੌਥਾਈ, ਅੱਧਾ, ਤਿੰਨ ਚੌਥਾਈ, ਇੱਕ — ਇਸ ਲਈ ਅਲਫ਼ਾ ਦਾ ਨਰਮ ਗਰੇਡੀਐਂਟ ਕਵਰੇਜ ਦੀ ਪੌੜੀ ਚੜ੍ਹਦਾ ਹੈ।', 'ਉਹ ਡਿਦਰ ਜੋ ਸੈਂਪਲਾਂ ਨੂੰ ਖਿਲਾਰਦਾ ਹੈ, ਨਰਮ ਫੇਡਾਂ ਨੂੰ ਇੱਕ ਬਾਰੀਕ, ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਦਾਣੇ ਵਿੱਚ ਬਦਲ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਹਿੱਲਦੀ ਨਜ਼ਰ ਪੈਟਰਨ ਨੂੰ ਝਿਲਮਿਲਾਉਣ ਲਗਾ ਸਕਦੀ ਹੈ।', 'ਇੱਕ ਪਿਕਸਲ ਉੱਤੇ ਦੋ ਪਾਰਭਾਸੀ ਪਰਤਾਂ ਇਸ ਦੇ ਸੈਂਪਲਾਂ ਨੂੰ ਡੂੰਘਾਈ ਨਾਲ ਸਾਂਝਾ ਕਰਦੀਆਂ ਹਨ, ਮਿਸ਼ਰਣ ਸਮੀਕਰਨ ਨਾਲ ਨਹੀਂ — ਇੱਕ ਅਨੁਮਾਨ ਜੋ ਸਿਰਫ਼ ਸੈਂਪਲ ਗਿਣਤੀ ਦੇ ਵਧਣ ਨਾਲ ਇਮਾਨਦਾਰ ਹੁੰਦਾ ਹੈ।', 'ਅਤੇ ਮਲਟੀਸੈਂਪਲਿੰਗ ਤੋਂ ਬਿਨਾਂ ਇਸ ਦਾ ਕੋਈ ਸੰਸਕਰਣ ਨਹੀਂ ਹੈ: ਕੋਈ ਸੈਂਪਲ ਨਹੀਂ, ਖਰਚ ਕਰਨ ਲਈ ਕੋਈ ਕਵਰੇਜ ਨਹੀਂ।', 'ਅਗਲਾ ਤਰੀਕਾ ਸੈਂਪਲਾਂ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਛੱਡ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਤਸਵੀਰ ਦੇ ਮੁਕੰਮਲ ਹੋਣ ਤੋਂ ਬਾਅਦ ਇਸ ਦੀ ਮੁਰੰਮਤ ਕਰਦਾ ਹੈ: FXAA।']]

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
        with open(os.path.join(SUBS, f"alpha-to-coverage.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "alpha-to-coverage.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Cut That Gets No Blend', 2: 'Alpha Becomes Coverage', 3: 'The Resolve Does the Blending', 4: 'Five Levels and a Dither'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Alpha-to-Coverage? ({NAMES[lang]})",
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
