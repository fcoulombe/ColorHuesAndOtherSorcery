"""Subtitles for the Exclusion episode — What is Exclusion?

Created Dec 30, 2026, with the episode (Ep147 of the 172-episode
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

Outputs: subtitles/exclusion.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/exclusion.en.studio.srt (English, pre-shifted by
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


# Exclusion (Ep147) subtitle translations — sentence-aligned
# to the English beats (5/5/5/7). Machine drafts for owner review.
FR = [["Difference mesurait l'écart entre deux calques avec un bord dur : soustraire, et jeter le signe.", 'Exclusion mesure un cousin de cet écart, avec le bord plié en douceur.', 'Pour chaque pixel, dans chaque canal, elle additionne les deux nombres, puis soustrait deux fois leur produit.', 'Ce terme de produit est toute la personnalité du mode : plus les deux nombres sont grands, plus il tire la somme vers le bas.', 'Le résultat se lit toujours comme une comparaison — mais une comparaison plus douce, avec un terrain lisse là où difference gardait une falaise de signe.'], ["Sa couleur neutre est le noir, exactement comme difference : un dessus noir n'ajoute rien, ne multiplie rien, et l'arrière-plan traverse intact.", "Le blanc inverse toujours, par la même route : la somme devient un plus l'arrière-plan, le terme de produit retire deux fois l'arrière-plan, et un moins l'arrière-plan reste — le négatif de l'image.", 'Mais la signature de ce mode vit au milieu de la plage.', "Posez un dessus gris à cinquante pour cent sur n'importe quoi, et le résultat est un gris à cinquante pour cent — pas approximativement, mais exactement, quel qu'ait été l'arrière-plan.", "L'arrière-plan s'annule dans sa propre équation : ajoutez un demi, soustrayez l'arrière-plan entier une fois par le produit, et un demi est tout ce qui survit."], ["C'est ici que les deux cousins se séparent.", "Différencez deux calques identiques et la réponse est le noir; excluez un calque contre lui-même et la réponse est deux fois l'arrière-plan fois un moins l'arrière-plan — une courbe, pas un vide.", "Le noir identique donne toujours le noir, et le blanc identique donne toujours le noir — mais le gris moyen identique rend le gris moyen directement, comme si rien ne s'était passé du tout.", "Donc exclusion ne peut pas accomplir le tour médico-légal de difference : l'identité ne se lit pas comme du noir, seulement comme le calque plié doucement contre lui-même.", "Elle assombrit certaines paires et en éclaircit d'autres, comme sa cousine — une comparaison, pas une poussée — mais chaque réponse est pliée vers le milieu, et c'est pourquoi les éditeurs y recourent quand difference semble trop dure."], ['Exclusion est séparable : la somme et le produit sont calculés canal par canal, sans aucun dialogue entre canaux.', "Les éditeurs l'exposent à côté de sa cousine — dans la liste des calques de Photoshop, et comme exclusion en C S S.", "Mais elle ne suit pas difference sur l'étagère des trente-deux bits : la liste actuelle des trente-deux bits de Photoshop laisse exclusion dehors.", "L'histoire H D R montre pourquoi cette formule appartient à l'ancienne plage : ses constantes sont taillées pour des nombres entre zéro et un, et dans les données linéaires bien au-delà de un, le terme de produit croît avec le carré des valeurs et écrase la somme.", "Le résultat peut plonger sous zéro et entièrement hors de la plage — le doux inverseur cesse d'être doux, et cesse d'être un inverseur.", "Ensuite, l'atlas cesse de comparer les calques et commence à en retirer un de l'autre, purement et simplement.", 'Subtract.']]
ES = [['Difference medía la brecha entre dos capas con un borde duro: restar, y desechar el signo.', 'Exclusion mide una prima de esa brecha, con el borde doblado suavemente.', 'Para cada píxel, en cada canal, suma los dos números, y luego resta dos veces su producto.', 'Ese término de producto es toda la personalidad del modo: cuanto mayores son ambos números, más fuerte tira de la suma hacia abajo.', 'El resultado sigue leyéndose como una comparación — pero una más suave, con terreno liso donde Difference guardaba un precipicio de signo.'], ['Su color neutro es el negro, exactamente como Difference: una capa superior negra no suma nada, multiplica por nada, y el fondo pasa intacto.', 'El blanco sigue invirtiendo, por el mismo camino: la suma se convierte en uno más el fondo, el término de producto quita dos veces el fondo, y queda uno menos el fondo — el negativo de la imagen.', 'Pero la firma de este modo vive en el medio del rango.', 'Coloca una capa superior gris al cincuenta por ciento sobre cualquier cosa, y el resultado es gris al cincuenta por ciento — no aproximadamente, sino exactamente, fuera lo que fuera el fondo.', 'El fondo se cancela en su propia ecuación: suma un medio, resta el fondo entero una vez a través del producto, y un medio es todo lo que sobrevive.'], ['Aquí es donde las dos primas se separan.', 'Aplica Difference a dos capas idénticas y la respuesta es negro; excluye una capa contra sí misma y la respuesta es dos veces el fondo por uno menos el fondo — una curva, no un vacío.', 'El negro idéntico sigue dando negro, y el blanco idéntico sigue dando negro — pero el gris medio idéntico devuelve el gris medio directamente, como si no hubiera pasado nada.', 'Así que Exclusion no puede hacer el truco forense de Difference: la igualdad no se lee como negro, solo como la capa doblada suavemente contra sí misma.', 'Oscurece algunos pares y aclara otros, como su prima — una comparación, no un empuje — pero cada respuesta está doblada hacia el medio, y por eso los editores recurren a ella cuando Difference se siente demasiado dura.'], ['Exclusion es separable: la suma y el producto se calculan canal por canal, sin conversación entre canales.', 'Los editores lo exponen junto a su prima — en la lista de capas de Photoshop, y como exclusion en C S S.', 'Pero no sigue a Difference al estante de los treinta y dos bits: la lista actual de treinta y dos bits de Photoshop deja fuera a Exclusion.', 'La historia H D R muestra por qué esta fórmula pertenece al rango antiguo: sus constantes están dimensionadas para números entre cero y uno, y en datos lineales mucho más allá de uno el término de producto crece con el cuadrado de los valores y aplasta la suma.', 'El resultado puede hundirse bajo cero y salir del rango por completo — el inversor suave deja de ser suave, y deja de ser un inversor.', 'A continuación, el atlas deja de comparar las capas y empieza a quitar una de la otra directamente.', 'Subtract.']]
IT = [['Difference misurava il divario tra due livelli con un bordo duro: sottrarre, e buttare via il segno.', 'Exclusion misura un cugino di quel divario, con il bordo piegato morbido.', 'Per ogni pixel, in ogni canale, somma i due numeri, poi sottrae due volte il loro prodotto.', 'Quel termine di prodotto è tutta la personalità del modo: più grandi sono entrambi i numeri, più forte tira la somma verso il basso.', 'Il risultato si legge sempre come un confronto — ma più gentile, con terreno liscio dove Difference teneva una scogliera di segno.'], ['Il suo colore neutro è il nero, esattamente come Difference: un sopra nero non aggiunge niente, moltiplica per niente, e lo sfondo passa intatto.', "Il bianco inverte ancora, per la stessa strada: la somma diventa uno più lo sfondo, il termine di prodotto toglie due volte lo sfondo, e resta uno meno lo sfondo — il negativo dell'immagine.", "Ma la firma di questo modo vive nel mezzo dell'intervallo.", 'Stendi un sopra grigio al cinquanta per cento su qualsiasi cosa, e il risultato è grigio al cinquanta per cento — non approssimativamente, ma esattamente, qualunque fosse lo sfondo.', "Lo sfondo si cancella nella sua stessa equazione: aggiungi un mezzo, sottrai l'intero sfondo una volta attraverso il prodotto, e un mezzo è tutto ciò che sopravvive."], ['È qui che i due cugini si separano.', 'Applica Difference a due livelli identici e la risposta è il nero; escludi un livello contro se stesso e la risposta è due volte lo sfondo per uno meno lo sfondo — una curva, non un vuoto.', 'Il nero identico dà ancora il nero, e il bianco identico dà ancora il nero — ma il grigio medio identico restituisce il grigio medio direttamente, come se non fosse successo niente.', "Quindi Exclusion non può fare il trucco forense di Difference: l'identità non si legge come nero, solo come il livello piegato morbidamente contro se stesso.", 'Scurisce alcune coppie e ne schiarisce altre, come la sua cugina — un confronto, non una spinta — ma ogni risposta è piegata verso il mezzo, ed è per questo che gli editor vi ricorrono quando Difference sembra troppo dura.'], ['Exclusion è separabile: la somma e il prodotto sono calcolati canale per canale, senza dialogo tra canali.', "Gli editor lo espongono accanto alla sua cugina — nell'elenco dei livelli di Photoshop, e come exclusion in C S S.", "Ma non segue Difference sullo scaffale dei trentadue bit: l'attuale lista dei trentadue bit di Photoshop lascia fuori Exclusion.", 'La storia H D R mostra perché questa formula appartiene al vecchio intervallo: le sue costanti sono dimensionate per numeri tra zero e uno, e nei dati lineari ben oltre uno il termine di prodotto cresce con il quadrato dei valori e schiaccia la somma.', 'Il risultato può tuffarsi sotto zero e interamente fuori intervallo — il gentile invertitore smette di essere gentile, e smette di essere un invertitore.', "Poi, l'atlante smette di confrontare i livelli e inizia a toglierne uno dall'altro direttamente.", 'Subtract.']]
PT_BR = [['Difference media a lacuna entre duas camadas com uma borda dura: subtrair, e jogar fora o sinal.', 'Exclusion mede uma prima dessa lacuna, com a borda dobrada suave.', 'Para cada pixel, em cada canal, ele soma os dois números e depois subtrai duas vezes o produto deles.', 'Esse termo de produto é toda a personalidade do modo: quanto maiores os dois números, mais forte ele puxa a soma para baixo.', 'O resultado ainda se lê como uma comparação — mas uma mais gentil, com terreno liso onde Difference guardava um precipício de sinal.'], ['Sua cor neutra é o preto, exatamente como Difference: um topo preto não soma nada, multiplica por nada, e o fundo passa intocado.', 'O branco ainda inverte, pelo mesmo caminho: a soma vira um mais o fundo, o termo de produto tira duas vezes o fundo, e resta um menos o fundo — o negativo da imagem.', 'Mas a assinatura deste modo vive no meio da faixa.', 'Coloque um topo cinza de cinquenta por cento sobre qualquer coisa, e o resultado é cinza de cinquenta por cento — não aproximadamente, mas exatamente, seja lá o que fosse o fundo.', 'O fundo se cancela na sua própria equação: some um meio, subtraia o fundo inteiro uma vez através do produto, e um meio é tudo o que sobrevive.'], ['É aqui que as duas primas se separam.', 'Aplique Difference em duas camadas idênticas e a resposta é preto; exclua uma camada contra si mesma e a resposta é duas vezes o fundo vezes um menos o fundo — uma curva, não um vazio.', 'Preto idêntico ainda dá preto, e branco idêntico ainda dá preto — mas cinza médio idêntico devolve cinza médio direto, como se nada tivesse acontecido.', 'Então Exclusion não consegue fazer o truque forense de Difference: a igualdade não se lê como preto, apenas como a camada dobrada suavemente contra si mesma.', 'Ele escurece alguns pares e clareia outros, como sua prima — uma comparação, não um empurrão — mas cada resposta é dobrada em direção ao meio, e é por isso que os editores recorrem a ele quando Difference parece dura demais.'], ['Exclusion é separável: a soma e o produto são calculados canal por canal, sem conversa entre canais.', 'Os editores o expõem ao lado de sua prima — na lista de camadas do Photoshop, e como exclusion em C S S.', 'Mas ele não segue Difference para a prateleira dos trinta e dois bits: a lista atual de trinta e dois bits do Photoshop deixa Exclusion de fora.', 'A história H D R mostra por que esta fórmula pertence à faixa antiga: suas constantes são dimensionadas para números entre zero e um, e em dados lineares muito além de um o termo de produto cresce com o quadrado dos valores e esmaga a soma.', 'O resultado pode mergulhar abaixo de zero e sair da faixa por completo — o inversor gentil para de ser gentil, e para de ser um inversor.', 'A seguir, o atlas para de comparar as camadas e começa a remover uma da outra diretamente.', 'Subtract.']]
PT_PT = [['Difference media o fosso entre duas camadas com uma borda dura: subtrair, e deitar fora o sinal.', 'Exclusion mede um primo desse fosso, com a borda dobrada ao de leve.', 'Para cada píxel, em cada canal, soma os dois números e depois subtrai duas vezes o produto deles.', 'Esse termo de produto é toda a personalidade do modo: quanto maiores forem os dois números, com mais força puxa a soma para baixo.', 'O resultado continua a ler-se como uma comparação — mas mais suave, com terreno liso onde Difference guardava um precipício de sinal.'], ['A sua cor neutra é o preto, exactamente como Difference: uma camada de cima preta não soma nada, multiplica por nada, e o fundo atravessa intacto.', 'O branco continua a inverter, pelo mesmo caminho: a soma torna-se um mais o fundo, o termo de produto retira duas vezes o fundo, e fica um menos o fundo — o negativo da imagem.', 'Mas a assinatura deste modo vive no meio da gama.', 'Ponha uma camada de cima cinzenta a cinquenta por cento sobre o que quer que seja, e o resultado é cinzento a cinquenta por cento — não aproximadamente, mas exactamente, fosse o fundo o que fosse.', 'O fundo cancela-se na sua própria equação: some metade, subtraia o fundo inteiro uma vez através do produto, e metade é tudo o que sobrevive.'], ['É aqui que os dois primos se separam.', 'Aplique Difference a duas camadas idênticas e a resposta é preto; exclua uma camada contra si própria e a resposta é duas vezes o fundo vezes um menos o fundo — uma curva, não um vazio.', 'Preto idêntico continua a dar preto, e branco idêntico continua a dar preto — mas cinzento médio idêntico devolve cinzento médio directamente, como se nada tivesse acontecido.', 'Por isso Exclusion não consegue fazer o truque médico-legal de Difference: a igualdade não se lê como preto, apenas como a camada dobrada suavemente contra si própria.', 'Escurece uns pares e clareia outros, como a sua prima — uma comparação, não um empurrão — mas cada resposta é dobrada em direcção ao meio, e é por isso que os editores recorrem a ele quando Difference parece demasiado dura.'], ['Exclusion é separável: a soma e o produto são calculados canal a canal, sem conversa entre canais.', 'Os editores expõem-no ao lado da sua prima — na lista de camadas do Photoshop, e como exclusion em C S S.', 'Mas não segue Difference para a prateleira dos trinta e dois bits: a lista actual de trinta e dois bits do Photoshop deixa Exclusion de fora.', 'A história H D R mostra por que razão esta fórmula pertence à gama antiga: as suas constantes são dimensionadas para números entre zero e um, e em dados lineares muito para lá de um o termo de produto cresce com o quadrado dos valores e esmaga a soma.', 'O resultado pode mergulhar abaixo de zero e sair da gama por completo — o inversor suave deixa de ser suave, e deixa de ser um inversor.', 'A seguir, o atlas deixa de comparar as camadas e começa a retirar uma da outra directamente.', 'Subtract.']]
ZH = [['差值以一条硬边测量两个图层之间的差距:相减,并丢掉符号。', '排除测量这条差距的一个表亲,边缘被弯得柔和。', '对每个像素、每个通道,它把两个数字相加,然后减去它们乘积的两倍。', '这个乘积项是这个模式的全部个性:两个数字越大,它把总和往下拉得越狠。', '结果读起来仍然是一次比较——但更温和的一次,在差值保持符号悬崖的地方有平滑的地面。'], ['它的中性色是黑色,与差值完全一样:黑色顶层什么都不加,乘以任何数都得零,背景原封不动地穿过。', '白色仍然反相,走的是同一条路:总和变成一加背景,乘积项去掉两倍的背景,剩下的是一减去背景——画面的负片。', '但这个模式的签名活在范围的中间。', '把一个百分之五十灰色的顶层铺在任何东西上,结果都是百分之五十灰色——不是近似,而是精确,无论背景是什么。', '背景在自己的方程中抵消了:加上二分之一,通过乘积减去整个背景一次,存活下来的只有二分之一。'], ['这就是两个表亲分道扬镳的地方。', '对两个相同的图层做差值,答案是黑色;把一个图层对自己排除,答案是背景的两倍乘以一减背景——一条曲线,不是空无。', '相同的黑色仍然给出黑色,相同的白色仍然给出黑色——但相同的中灰直接交还中灰,仿佛什么都没发生过。', '所以排除无法完成差值的法证把戏:相同不会读作黑色,只会读作图层柔和地对折在自己身上。', '它使一些配对变暗,使另一些变亮,和它的表亲一样——是一次比较,不是一次推动——但每个响应都向中间弯曲,这就是编辑们在差值感觉太生硬时求助于它的原因。'], ['排除是可分离的:总和与乘积逐通道计算,通道之间互不通话。', '编辑器把它放在表亲旁边提供——在 Photoshop 的图层列表中,以及在 C S S 中作为 exclusion。', '但它没有跟随差值登上三十二位的货架:Photoshop 当前的三十二位名单把排除排除在外。', 'H D R 的故事说明这个公式为什么属于旧范围:它的常数是为零到一之间的数字定制的,而在线性数据远远超过一时,乘积项随值的平方增长并压垮总和。', '结果可以潜到零以下并完全超出范围——温和的反相器不再温和,也不再是反相器。', '接下来,图集停止比较图层,开始把一个图层从另一个图层中直接移除。', '减去。']]
PA = [['ਡਿਫਰੈਂਸ ਨੇ ਦੋ ਪਰਤਾਂ ਵਿਚਕਾਰ ਪਾੜੇ ਨੂੰ ਇੱਕ ਸਖ਼ਤ ਕਿਨਾਰੇ ਨਾਲ ਮਾਪਿਆ: ਘਟਾਓ, ਅਤੇ ਨਿਸ਼ਾਨ ਸੁੱਟ ਦਿਓ।', 'ਐਕਸਕਲੂਜ਼ਨ ਉਸ ਪਾੜੇ ਦੇ ਇੱਕ ਚਚੇਰੇ ਭਰਾ ਨੂੰ ਮਾਪਦਾ ਹੈ, ਕਿਨਾਰਾ ਨਰਮ ਮੋੜਿਆ ਹੋਇਆ।', 'ਹਰ ਪਿਕਸਲ ਲਈ, ਹਰ ਚੈਨਲ ਵਿੱਚ, ਇਹ ਦੋਵਾਂ ਸੰਖਿਆਵਾਂ ਨੂੰ ਜੋੜਦਾ ਹੈ, ਫਿਰ ਉਨ੍ਹਾਂ ਦੇ ਗੁਣਨਫਲ ਦਾ ਦੁੱਗਣਾ ਘਟਾਉਂਦਾ ਹੈ।', 'ਉਹ ਗੁਣਨਫਲ ਪਦ ਹੀ ਮੋਡ ਦੀ ਸਾਰੀ ਸ਼ਖਸੀਅਤ ਹੈ: ਦੋਵੇਂ ਸੰਖਿਆਵਾਂ ਜਿੰਨੀਆਂ ਵੱਡੀਆਂ, ਇਹ ਜੋੜ ਨੂੰ ਓਨਾ ਹੀ ਜ਼ੋਰ ਨਾਲ ਥੱਲੇ ਖਿੱਚਦਾ ਹੈ।', 'ਨਤੀਜਾ ਫਿਰ ਵੀ ਇੱਕ ਤੁਲਨਾ ਵਾਂਗ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ — ਪਰ ਇੱਕ ਨਰਮ ਤੁਲਨਾ, ਜਿੱਥੇ ਡਿਫਰੈਂਸ ਨੇ ਨਿਸ਼ਾਨ ਦੀ ਚੱਟਾਨ ਰੱਖੀ ਸੀ ਉੱਥੇ ਨਿਰਵਿਘਨ ਜ਼ਮੀਨ ਨਾਲ।'], ['ਇਸ ਦਾ ਨਿਰਪੱਖ ਰੰਗ ਕਾਲਾ ਹੈ, ਠੀਕ ਡਿਫਰੈਂਸ ਵਾਂਗ: ਇੱਕ ਕਾਲੀ ਉੱਪਰਲੀ ਪਰਤ ਕੁਝ ਨਹੀਂ ਜੋੜਦੀ, ਕਿਸੇ ਨਾਲ ਵੀ ਗੁਣਾ ਹੋ ਕੇ ਕੁਝ ਨਹੀਂ ਬਣਦੀ, ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਬਿਨਾਂ ਛੂਹੇ ਲੰਘ ਜਾਂਦਾ ਹੈ।', 'ਚਿੱਟਾ ਫਿਰ ਵੀ ਉਲਟਾਉਂਦਾ ਹੈ, ਉਸੇ ਰਾਹ ਨਾਲ: ਜੋੜ ਇੱਕ ਜੋੜ ਬੈਕਡ੍ਰੌਪ ਬਣ ਜਾਂਦਾ ਹੈ, ਗੁਣਨਫਲ ਪਦ ਬੈਕਡ੍ਰੌਪ ਦਾ ਦੁੱਗਣਾ ਹਟਾ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਘਟਾਓ ਬੈਕਡ੍ਰੌਪ ਰਹਿ ਜਾਂਦਾ ਹੈ — ਤਸਵੀਰ ਦਾ ਨੈਗੇਟਿਵ।', 'ਪਰ ਇਸ ਮੋਡ ਦਾ ਦਸਤਖ਼ਤ ਰੇਂਜ ਦੇ ਵਿਚਕਾਰ ਰਹਿੰਦਾ ਹੈ।', 'ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਉੱਪਰਲੀ ਪਰਤ ਕਿਸੇ ਵੀ ਚੀਜ਼ ਉੱਤੇ ਰੱਖੋ, ਅਤੇ ਨਤੀਜਾ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਹੈ — ਲਗਭਗ ਨਹੀਂ, ਬਲਕਿ ਠੀਕ, ਬੈਕਡ੍ਰੌਪ ਜੋ ਵੀ ਸੀ।', 'ਬੈਕਡ੍ਰੌਪ ਆਪਣੀ ਹੀ ਸਮੀਕਰਨ ਵਿੱਚ ਰੱਦ ਹੋ ਜਾਂਦਾ ਹੈ: ਅੱਧਾ ਜੋੜੋ, ਗੁਣਨਫਲ ਰਾਹੀਂ ਪੂਰਾ ਬੈਕਡ੍ਰੌਪ ਇੱਕ ਵਾਰ ਘਟਾਓ, ਅਤੇ ਅੱਧਾ ਹੀ ਸਭ ਕੁਝ ਹੈ ਜੋ ਬਚਦਾ ਹੈ।'], ['ਇਹੀ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਦੋਵੇਂ ਚਚੇਰੇ ਭਰਾ ਵੱਖ ਹੋ ਜਾਂਦੇ ਹਨ।', 'ਦੋ ਇੱਕੋ ਜਿਹੀਆਂ ਪਰਤਾਂ ਉੱਤੇ ਡਿਫਰੈਂਸ ਲਾਓ ਅਤੇ ਜਵਾਬ ਕਾਲਾ ਹੈ; ਇੱਕ ਪਰਤ ਨੂੰ ਆਪਣੇ ਹੀ ਵਿਰੁੱਧ ਐਕਸਕਲੂਡ ਕਰੋ ਅਤੇ ਜਵਾਬ ਬੈਕਡ੍ਰੌਪ ਦਾ ਦੁੱਗਣਾ ਗੁਣਾ ਇੱਕ ਘਟਾਓ ਬੈਕਡ੍ਰੌਪ ਹੈ — ਇੱਕ ਵਕਰ, ਖਾਲੀਪਣ ਨਹੀਂ।', 'ਇੱਕੋ ਜਿਹਾ ਕਾਲਾ ਫਿਰ ਵੀ ਕਾਲਾ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਇੱਕੋ ਜਿਹਾ ਚਿੱਟਾ ਫਿਰ ਵੀ ਕਾਲਾ ਦਿੰਦਾ ਹੈ — ਪਰ ਇੱਕੋ ਜਿਹਾ ਮੱਧ ਸਲੇਟੀ ਮੱਧ ਸਲੇਟੀ ਸਿੱਧਾ ਵਾਪਸ ਦਿੰਦਾ ਹੈ, ਜਿਵੇਂ ਕੁਝ ਹੋਇਆ ਹੀ ਨਾ ਹੋਵੇ।', 'ਇਸ ਲਈ ਐਕਸਕਲੂਜ਼ਨ ਡਿਫਰੈਂਸ ਦੀ ਫੋਰੈਂਸਿਕ ਚਾਲ ਨਹੀਂ ਕਰ ਸਕਦਾ: ਇੱਕੋ ਜਿਹਾਪਣ ਕਾਲੇ ਵਜੋਂ ਨਹੀਂ ਪੜ੍ਹਿਆ ਜਾਂਦਾ, ਸਿਰਫ਼ ਪਰਤ ਦੇ ਆਪਣੇ ਆਪ ਉੱਤੇ ਨਰਮੀ ਨਾਲ ਮੁੜੇ ਹੋਏ ਵਜੋਂ।', 'ਇਹ ਕੁਝ ਜੋੜਿਆਂ ਨੂੰ ਗੂੜ੍ਹਾ ਕਰਦਾ ਹੈ ਅਤੇ ਕੁਝ ਨੂੰ ਹਲਕਾ, ਆਪਣੀ ਚਚੇਰੀ ਭੈਣ ਵਾਂਗ — ਇੱਕ ਤੁਲਨਾ, ਧੱਕਾ ਨਹੀਂ — ਪਰ ਹਰ ਜਵਾਬ ਵਿਚਕਾਰ ਵੱਲ ਮੁੜਿਆ ਹੋਇਆ ਹੈ, ਅਤੇ ਇਸੇ ਲਈ ਸੰਪਾਦਕ ਇਸ ਵੱਲ ਜਾਂਦੇ ਹਨ ਜਦੋਂ ਡਿਫਰੈਂਸ ਬਹੁਤ ਸਖ਼ਤ ਲੱਗਦਾ ਹੈ।'], ['ਐਕਸਕਲੂਜ਼ਨ ਵੱਖਰਾ ਹੈ: ਜੋੜ ਅਤੇ ਗੁਣਨਫਲ ਚੈਨਲ ਦਰ ਚੈਨਲ ਗਿਣੇ ਜਾਂਦੇ ਹਨ, ਚੈਨਲਾਂ ਵਿਚਕਾਰ ਕੋਈ ਗੱਲਬਾਤ ਨਹੀਂ।', 'ਸੰਪਾਦਕ ਇਸ ਨੂੰ ਇਸ ਦੀ ਚਚੇਰੀ ਭੈਣ ਦੇ ਨਾਲ ਪੇਸ਼ ਕਰਦੇ ਹਨ — ਫੋਟੋਸ਼ਾਪ ਦੀ ਪਰਤ ਸੂਚੀ ਵਿੱਚ, ਅਤੇ C S S ਵਿੱਚ exclusion ਵਜੋਂ।', 'ਪਰ ਇਹ ਡਿਫਰੈਂਸ ਦੇ ਪਿੱਛੇ ਬੱਤੀ-ਬਿੱਟ ਸ਼ੈਲਫ ਉੱਤੇ ਨਹੀਂ ਜਾਂਦਾ: ਫੋਟੋਸ਼ਾਪ ਦੀ ਮੌਜੂਦਾ ਬੱਤੀ-ਬਿੱਟ ਸੂਚੀ ਐਕਸਕਲੂਜ਼ਨ ਨੂੰ ਬਾਹਰ ਛੱਡਦੀ ਹੈ।', 'H D R ਦੀ ਕਹਾਣੀ ਦੱਸਦੀ ਹੈ ਕਿ ਇਹ ਫਾਰਮੂਲਾ ਪੁਰਾਣੀ ਰੇਂਜ ਨਾਲ ਕਿਉਂ ਸਬੰਧਤ ਹੈ: ਇਸ ਦੇ ਸਥਿਰਾਂਕ ਜ਼ੀਰੋ ਅਤੇ ਇੱਕ ਵਿਚਕਾਰਲੀਆਂ ਸੰਖਿਆਵਾਂ ਲਈ ਆਕਾਰ ਦੇ ਹਨ, ਅਤੇ ਇੱਕ ਤੋਂ ਕਿਤੇ ਅੱਗੇ ਲੀਨੀਅਰ ਡੇਟਾ ਵਿੱਚ ਗੁਣਨਫਲ ਪਦ ਮੁੱਲਾਂ ਦੇ ਵਰਗ ਨਾਲ ਵਧਦਾ ਹੈ ਅਤੇ ਜੋੜ ਨੂੰ ਕੁਚਲ ਦਿੰਦਾ ਹੈ।', 'ਨਤੀਜਾ ਜ਼ੀਰੋ ਤੋਂ ਥੱਲੇ ਡੁੱਬ ਸਕਦਾ ਹੈ ਅਤੇ ਪੂਰੀ ਤਰ੍ਹਾਂ ਰੇਂਜ ਤੋਂ ਬਾਹਰ ਜਾ ਸਕਦਾ ਹੈ — ਨਰਮ ਉਲਟਾਉਣ ਵਾਲਾ ਨਰਮ ਹੋਣਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਉਲਟਾਉਣ ਵਾਲਾ ਹੋਣਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ।', 'ਅੱਗੇ, ਐਟਲਸ ਪਰਤਾਂ ਦੀ ਤੁਲਨਾ ਕਰਨਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ ਅਤੇ ਇੱਕ ਨੂੰ ਦੂਜੀ ਤੋਂ ਸਿੱਧਾ ਹਟਾਉਣਾ ਸ਼ੁਰੂ ਕਰ ਦਿੰਦਾ ਹੈ।', 'ਸਬਟ੍ਰੈਕਟ।']]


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
        with open(os.path.join(SUBS, f"exclusion.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "exclusion.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Gap, Bent Soft', 2: 'The Gray That Ignores the Backdrop', 3: 'Where the Cousins Part', 4: 'Built for the Old Range'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Exclusion? ({NAMES[lang]})",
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
