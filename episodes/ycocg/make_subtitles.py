"""Subtitles for the YCoCg episode — What is YCoCg? (Ep133)

Authored Dec 30, 2026. Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian, Brazilian
Portuguese, European Portuguese, Chinese and Punjabi (one label per
language, Portuguese split as the sole exception — the series
pattern). Translations are machine drafts (see the script.<lang>.md
headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus TAIL_PAD —
exactly the way build_umbrella derives them. Sentence windows come
from panels.sentence_windows (ASR word onsets). English chunks are
timed by the measured onset of the first word of each chunk
(panels.chunk_bounds), so the English SRT cues are identical to the
burned portrait .ass cues; other languages split each sentence
window by word share (character share for Chinese).

Outputs: subtitles/ycocg.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/ycocg.en.studio.srt
(English, pre-shifted by the card, for YouTube Studio upload), and
the translated script files script.<lang>.md.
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




FR = [["Dans une image naturelle, le rouge, le vert et le bleu se répètent pour l'essentiel les uns les autres.", 'Une feuille lumineuse est lumineuse dans les trois canaux, et une ombre sombre est sombre dans les trois — alors le RGB ordinaire stocke la même luminosité trois fois.', 'La compression déteste cette répétition.', 'En 2003, Henrique Malvar, Gary Sullivan et Sridhar Srinivasan, chez Microsoft Research, ont proposé un partage plus propre : un canal de luminosité, et deux canaux de couleur ne portant que ce que la luminosité laisse derrière elle.', "Ce partage, c'est YCoCg.", 'Comme le YCbCr des épisodes vidéo, il sépare la luma de la chroma — mais il a été conçu pour être bon marché, facile à compresser, et exactement réversible.'], ['Voici toute la transformation, sur un seul pixel.', "Y, la luminosité, c'est le rouge plus deux fois le vert plus le bleu, le tout divisé par quatre — le vert compte double.", "Co est simplement le rouge moins le bleu : l'axe orange.", "Cg, c'est deux fois le vert moins le rouge moins le bleu, le tout divisé par deux : le vert mesuré contre la moyenne du rouge et du bleu.", "Appliquez ces trois formules à une image entière, et quelque chose d'utile se produit.", "Le plan Y conserve l'image — les contours, les visages et la texture.", "Les plans Co et Cg deviennent pour l'essentiel plats et presque gris, parce que les pixels voisins partagent presque la même dominante de couleur.", "Des plans plats, c'est le rêve d'un compresseur : ils ne coûtent presque rien à coder, et ils peuvent même être échantillonnés à demi-résolution, parce que l'œil pardonne une couleur douce bien plus tôt qu'une luminosité douce."], ["La partie astucieuse, c'est de faire tout cela en nombres entiers.", "La forme réversible, YCoCg-R, ne divise jamais du tout ; elle soulève, en quatre étapes faites uniquement d'additions et de décalages de bits.", "D'abord, Co est le rouge moins le bleu ; ensuite une valeur temporaire est le bleu plus la moitié de Co, la moitié obtenue en décalant d'un bit.", 'Ensuite, Cg est le vert moins cette valeur temporaire ; et Y est cette valeur plus la moitié de Cg, décalée de la même façon.', "Chaque étape se défait exactement : exécutez-les à l'envers et le rouge, le vert et le bleu d'origine reviennent bit pour bit, sans dérive d'arrondi.", 'Le YCbCr en virgule flottante ne peut pas promettre cet aller-retour sans perte.', "Le prix est petit : les deux canaux de chroma ont chacun besoin d'un bit de plage supplémentaire."], ['Alors, a-t-il gagné ?', 'Dans leurs tests, les auteurs ont mesuré plus de 0,5 dB de gain de codage sur YCbCr, pour un coût de calcul bien moindre.', "Des versions de la transformation ont atteint HD Photo — le format devenu JPEG XR — et les outils de l'ère H.264.", "Les graphiques l'ont adoptée aussi : les encodages YCoCg apparaissent dans la compression de textures et la compression de framebuffer, où un partage bon marché économise la bande passante mémoire.", "Elle n'a jamais remplacé YCbCr à la télévision — cet empire était déjà bâti.", "Mais partout où une image doit être compressée exactement, cette petite transformation est toujours à l'œuvre.", "Et avec elle, cet atlas des espaces et modèles de couleur se referme : quatorze façons d'écrire la couleur, chacune une réponse différente à la même question.", "Que gardons-nous, et qu'osons-nous jeter ?"]]


ES = [['En una imagen natural, el rojo, el verde y el azul en su mayoría se repiten entre sí.', 'Una hoja brillante es brillante en los tres canales, y una sombra oscura es oscura en los tres, así que el RGB simple almacena el mismo brillo tres veces.', 'La compresión odia esa repetición.', 'En 2003, Henrique Malvar, Gary Sullivan y Sridhar Srinivasan, en Microsoft Research, propusieron una división más ordenada: un canal de brillo y dos canales de color que llevan solo lo que el brillo deja atrás.', 'Esa división es YCoCg.', 'Como el YCbCr de los episodios de video, separa la luma de la croma, pero fue diseñado para ser barato, fácil de comprimir y exactamente reversible.'], ['Aquí está toda la transformación, en un solo píxel.', 'Y, el brillo, es el rojo más dos veces el verde más el azul, todo dividido por cuatro: el verde cuenta doble.', 'Co es simplemente el rojo menos el azul: el eje naranja.', 'Cg es dos veces el verde menos el rojo menos el azul, todo dividido por dos: el verde medido contra el promedio del rojo y el azul.', 'Aplica esas tres fórmulas a una imagen completa y sucede algo útil.', 'El plano Y conserva la imagen: los bordes, las caras y la textura.', 'Los planos Co y Cg se vuelven en su mayoría planos y casi grises, porque los píxeles vecinos comparten casi el mismo tinte de color.', 'Los planos planos son el sueño de un compresor: cuestan casi nada de codificar, y pueden muestrearse incluso a mitad de resolución, porque el ojo perdona el color suave mucho antes que el brillo suave.'], ['La parte ingeniosa es hacer todo eso con enteros.', 'La forma reversible, YCoCg-R, nunca divide; eleva, en cuatro pasos hechos solo de sumas y desplazamientos de bits.', 'Primero, Co es el rojo menos el azul; luego un valor temporal es el azul más la mitad de Co, la mitad tomada desplazando un bit.', 'Después, Cg es el verde menos ese valor temporal; y Y es ese valor más la mitad de Cg, desplazada de la misma manera.', 'Cada paso se deshace exactamente: ejecútalos al revés y el rojo, el verde y el azul originales vuelven bit a bit, sin deriva de redondeo.', 'El YCbCr de punto flotante no puede prometer ese viaje de ida y vuelta sin pérdidas.', 'El precio es pequeño: los dos canales de croma necesitan cada uno un bit extra de rango.'], ['Entonces, ¿ganó?', 'En sus pruebas, los autores midieron más de 0,5 dB de ganancia de codificación sobre YCbCr, con un costo computacional mucho menor.', 'Versiones de la transformación llegaron a HD Photo —el formato que se convirtió en JPEG XR— y a las herramientas de la era H.264.', 'Los gráficos también la adoptaron: las codificaciones YCoCg aparecen en la compresión de texturas y de framebuffer, donde una división barata ahorra ancho de banda de memoria.', 'Nunca reemplazó a YCbCr en la televisión: ese imperio ya estaba construido.', 'Pero dondequiera que una imagen deba comprimirse exactamente, esta pequeña transformación sigue trabajando.', 'Y con ella, este atlas de espacios y modelos de color se cierra: catorce maneras de escribir el color, cada una una respuesta diferente a la misma pregunta.', '¿Qué conservamos, y qué nos atrevemos a tirar?']]


IT = [["In un'immagine naturale, il rosso, il verde e il blu per lo più si ripetono a vicenda.", "Una foglia luminosa è luminosa in tutti e tre i canali, e un'ombra scura è scura in tutti e tre — così l'RGB semplice memorizza la stessa luminosità tre volte.", 'La compressione odia quella ripetizione.', 'Nel 2003, Henrique Malvar, Gary Sullivan e Sridhar Srinivasan, presso Microsoft Research, proposero una divisione più ordinata: un canale di luminosità e due canali di colore che portano solo ciò che la luminosità lascia indietro.', 'Quella divisione è YCoCg.', "Come l'YCbCr degli episodi video, separa la luma dalla croma — ma fu progettata per essere economica, facile da comprimere ed esattamente reversibile."], ["Ecco l'intera trasformazione, su un solo pixel.", 'Y, la luminosità, è il rosso più due volte il verde più il blu, tutto diviso per quattro — il verde conta doppio.', "Co è semplicemente il rosso meno il blu: l'asse arancione.", 'Cg è due volte il verde meno il rosso meno il blu, tutto diviso per due: il verde misurato contro la media del rosso e del blu.', "Applica quelle tre formule a un'intera immagine e succede qualcosa di utile.", "Il piano Y conserva l'immagine — i contorni, i volti e la texture.", 'I piani Co e Cg diventano per lo più piatti e quasi grigi, perché i pixel vicini condividono quasi la stessa dominante di colore.', "I piani piatti sono il sogno di un compressore: costano quasi nulla da codificare e possono persino essere campionati a metà risoluzione, perché l'occhio perdona un colore morbido molto prima di una luminosità morbida."], ['La parte ingegnosa è fare tutto questo con numeri interi.', 'La forma reversibile, YCoCg-R, non divide mai; solleva, in quattro passi fatti solo di addizioni e spostamenti di bit.', 'Prima, Co è il rosso meno il blu; poi un valore temporaneo è il blu più metà di Co, la metà presa spostando di un bit.', 'Poi, Cg è il verde meno quel valore temporaneo; e Y è quel valore più metà di Cg, spostata allo stesso modo.', "Ogni passo si disfa esattamente: eseguili all'indietro e il rosso, il verde e il blu originali tornano bit per bit, senza deriva di arrotondamento.", "L'YCbCr in virgola mobile non può promettere quel viaggio di andata e ritorno senza perdite.", 'Il prezzo è piccolo: i due canali di croma hanno ciascuno bisogno di un bit di intervallo in più.'], ['Allora, ha vinto?', "Nei loro test, gli autori misurarono oltre 0,5 dB di guadagno di codifica sull'YCbCr, a un costo computazionale molto inferiore.", "Versioni della trasformazione raggiunsero HD Photo — il formato diventato JPEG XR — e gli strumenti dell'era H.264.", "Anche la grafica l'ha adottata: le codifiche YCoCg compaiono nella compressione delle texture e del framebuffer, dove una divisione economica risparmia banda di memoria.", "Non ha mai sostituito YCbCr in televisione — quell'impero era già costruito.", "Ma ovunque un'immagine debba essere compressa esattamente, questa piccola trasformazione è ancora al lavoro.", 'E con essa, questo atlante di spazi e modelli di colore si chiude: quattordici modi di scrivere il colore, ciascuno una risposta diversa alla stessa domanda.', 'Che cosa teniamo, e che cosa osiamo buttare via?']]


PT_BR = [['Em uma imagem natural, o vermelho, o verde e o azul, na maior parte, repetem uns aos outros.', 'Uma folha brilhante é brilhante nos três canais, e uma sombra escura é escura nos três — então o RGB simples armazena o mesmo brilho três vezes.', 'A compressão odeia essa repetição.', 'Em 2003, Henrique Malvar, Gary Sullivan e Sridhar Srinivasan, na Microsoft Research, propuseram uma divisão mais arrumada: um canal de brilho e dois canais de cor carregando apenas o que o brilho deixa para trás.', 'Essa divisão é o YCoCg.', 'Como o YCbCr dos episódios de vídeo, ele separa luma de croma — mas foi projetado para ser barato, fácil de comprimir e exatamente reversível.'], ['Aqui está a transformação inteira, em um único pixel.', 'Y, o brilho, é o vermelho mais duas vezes o verde mais o azul, tudo dividido por quatro — o verde conta em dobro.', 'Co é simplesmente o vermelho menos o azul: o eixo laranja.', 'Cg é duas vezes o verde menos o vermelho menos o azul, tudo dividido por dois: o verde medido contra a média do vermelho e do azul.', 'Aplique essas três fórmulas a uma imagem inteira e algo útil acontece.', 'O plano Y guarda a imagem — bordas, rostos e textura.', 'Os planos Co e Cg ficam em sua maioria planos e quase cinzentos, porque os pixels vizinhos compartilham quase o mesmo tom de cor.', 'Planos planos são o sonho de um compressor: custam quase nada para codificar e podem até ser amostrados com metade da resolução, porque o olho perdoa uma cor suave muito antes de um brilho suave.'], ['A parte engenhosa é fazer tudo isso com inteiros.', 'A forma reversível, YCoCg-R, nunca divide; ela eleva, em quatro passos feitos só de somas e deslocamentos de bits.', 'Primeiro, Co é o vermelho menos o azul; depois um valor temporário é o azul mais metade de Co, a metade obtida deslocando um bit.', 'Em seguida, Cg é o verde menos esse valor temporário; e Y é esse valor mais metade de Cg, deslocada da mesma forma.', 'Cada passo se desfaz exatamente: execute-os ao contrário e o vermelho, o verde e o azul originais voltam bit a bit, sem desvio de arredondamento.', 'O YCbCr de ponto flutuante não pode prometer essa ida e volta sem perdas.', 'O preço é pequeno: os dois canais de croma precisam, cada um, de um bit extra de faixa.'], ['Então, ele venceu?', 'Nos testes deles, os autores mediram mais de 0,5 dB de ganho de codificação sobre o YCbCr, com um custo computacional muito menor.', 'Versões da transformação chegaram ao HD Photo — o formato que virou JPEG XR — e às ferramentas da era H.264.', 'Os gráficos também a adotaram: codificações YCoCg aparecem na compressão de texturas e de framebuffer, onde uma divisão barata economiza largura de banda de memória.', 'Ele nunca substituiu o YCbCr na televisão — aquele império já estava construído.', 'Mas onde quer que uma imagem precise ser comprimida exatamente, essa pequena transformação ainda está trabalhando.', 'E com ela, este atlas de espaços e modelos de cor se fecha: catorze maneiras de escrever a cor, cada uma uma resposta diferente à mesma pergunta.', 'O que mantemos, e o que ousamos jogar fora?']]


PT_PT = [['Numa imagem natural, o vermelho, o verde e o azul, na maior parte, repetem-se uns aos outros.', 'Uma folha brilhante é brilhante nos três canais, e uma sombra escura é escura nos três — então o RGB simples armazena o mesmo brilho três vezes.', 'A compressão odeia essa repetição.', 'Em 2003, Henrique Malvar, Gary Sullivan e Sridhar Srinivasan, na Microsoft Research, propuseram uma divisão mais arrumada: um canal de brilho e dois canais de cor que transportam apenas o que o brilho deixa para trás.', 'Essa divisão é o YCoCg.', 'Como o YCbCr dos episódios de vídeo, separa a luma da croma — mas foi concebido para ser barato, fácil de comprimir e exatamente reversível.'], ['Aqui está a transformação inteira, num único pixel.', 'Y, o brilho, é o vermelho mais duas vezes o verde mais o azul, tudo dividido por quatro — o verde conta a dobrar.', 'Co é simplesmente o vermelho menos o azul: o eixo laranja.', 'Cg é duas vezes o verde menos o vermelho menos o azul, tudo dividido por dois: o verde medido contra a média do vermelho e do azul.', 'Aplique essas três fórmulas a uma imagem inteira e acontece algo útil.', 'O plano Y guarda a imagem — contornos, rostos e textura.', 'Os planos Co e Cg ficam, na sua maioria, planos e quase cinzentos, porque os pixels vizinhos partilham quase o mesmo tom de cor.', 'Planos planos são o sonho de um compressor: custam quase nada a codificar e podem até ser amostrados com metade da resolução, porque o olho perdoa uma cor suave muito antes de um brilho suave.'], ['A parte engenhosa é fazer tudo isto com inteiros.', 'A forma reversível, YCoCg-R, nunca divide; eleva, em quatro passos feitos só de somas e deslocamentos de bits.', 'Primeiro, Co é o vermelho menos o azul; depois um valor temporário é o azul mais metade de Co, a metade obtida deslocando um bit.', 'Em seguida, Cg é o verde menos esse valor temporário; e Y é esse valor mais metade de Cg, deslocada da mesma forma.', 'Cada passo desfaz-se exatamente: execute-os ao contrário e o vermelho, o verde e o azul originais voltam bit a bit, sem desvio de arredondamento.', 'O YCbCr de vírgula flutuante não pode prometer esta ida e volta sem perdas.', 'O preço é pequeno: os dois canais de croma precisam, cada um, de um bit extra de amplitude.'], ['Então, venceu?', 'Nos testes deles, os autores mediram mais de 0,5 dB de ganho de codificação sobre o YCbCr, com um custo computacional muito menor.', 'Versões da transformação chegaram ao HD Photo — o formato que se tornou JPEG XR — e às ferramentas da era H.264.', 'Os gráficos também a adotaram: as codificações YCoCg surgem na compressão de texturas e de framebuffer, onde uma divisão barata poupa largura de banda de memória.', 'Nunca substituiu o YCbCr na televisão — esse império já estava construído.', 'Mas onde quer que uma imagem tenha de ser comprimida exatamente, esta pequena transformação continua a trabalhar.', 'E com ela, este atlas de espaços e modelos de cor fecha-se: catorze maneiras de escrever a cor, cada uma uma resposta diferente à mesma pergunta.', 'O que mantemos, e o que ousamos deitar fora?']]


ZH = [['在一幅自然图像中,红、绿、蓝在很大程度上彼此重复。', '一片明亮的叶子在三个通道中都是明亮的,一片黑暗的阴影在三个通道中都是暗的——所以普通的RGB把同样的亮度存了三遍。', '压缩讨厌这种重复。', '二零零三年,微软研究院的 Henrique Malvar、Gary Sullivan 和 Sridhar Srinivasan 提出了一种更整洁的拆分:一个亮度通道,和两个只承载亮度剩下的部分的色彩通道。', '这个拆分就是YCoCg。', '和视频剧集里的YCbCr一样,它把亮度与色度分开——但它从一开始就被设计得便宜、易于压缩,而且精确可逆。'], ['这是整个变换,只看一个像素。', 'Y,也就是亮度,是红色加两倍绿色加蓝色,全部除以四——绿色算双倍。', 'Co就是红色减蓝色:橙色轴。', 'Cg是两倍绿色减红色减蓝色,全部除以二:绿色与红蓝平均值相比较的结果。', '把这三个公式用到整幅图像上,就会发生一件有用的事。', 'Y平面保留了图像——边缘、面孔和纹理。', 'Co和Cg平面则大多变得平坦、接近灰色,因为相邻像素共享着几乎相同的色调。', '平坦的平面正是压缩器梦寐以求的:它们编码的成本几乎为零,甚至可以以一半分辨率采样,因为眼睛原谅柔和的色彩远早于原谅柔和的亮度。'], ['巧妙之处在于,这一切都用整数完成。', '可逆形式YCoCg-R根本不做除法;它通过提升来完成,只用四步加法和位移。', '首先,Co是红色减蓝色;然后一个临时值是蓝色加Co的一半,这一半通过移位一位得到。', '接着,Cg是绿色减去那个临时值;而Y是那个值加Cg的一半,用同样的方式移位。', '每一步都能精确撤销:反着运行这些步骤,原来的红、绿、蓝会逐位返回,没有舍入漂移。', '浮点YCbCr无法承诺这种无损往返。', '代价很小:两个色度通道各需要一个额外的比特范围。'], ['那么它赢了吗?', '在他们的测试中,作者测得它比YCbCr多出超过0.5 dB的编码增益,而计算成本低得多。', '这个变换的版本进入了HD Photo——后来成为JPEG XR的格式——以及H.264时代的工具。', '图形领域也采用了它:YCoCg编码出现在纹理压缩和帧缓冲压缩中,在那里便宜的拆分能节省内存带宽。', '它从未在电视上取代YCbCr——那个帝国已经建成了。', '但在任何必须精确压缩图像的地方,这个小变换仍在工作。', '随着它,这个色彩空间与模型图谱合上了:十四种写下颜色的方法,每一种都是对同一个问题的不同回答。', '我们保留什么,又敢扔掉什么?']]


PA = [['ਇੱਕ ਕੁਦਰਤੀ ਤਸਵੀਰ ਵਿੱਚ, ਲਾਲ, ਹਰਾ ਅਤੇ ਨੀਲਾ ਜ਼ਿਆਦਾਤਰ ਇੱਕ ਦੂਜੇ ਨੂੰ ਦੁਹਰਾਉਂਦੇ ਹਨ।', 'ਇੱਕ ਚਮਕਦਾਰ ਪੱਤਾ ਤਿੰਨਾਂ ਚੈਨਲਾਂ ਵਿੱਚ ਚਮਕਦਾਰ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਹਨੇਰਾ ਪਰਛਾਵਾਂ ਤਿੰਨਾਂ ਵਿੱਚ ਹਨੇਰਾ — ਇਸ ਲਈ ਸਾਦਾ RGB ਇੱਕੋ ਚਮਕ ਨੂੰ ਤਿੰਨ ਵਾਰ ਸਟੋਰ ਕਰਦਾ ਹੈ।', 'ਕੰਪਰੈਸ਼ਨ ਇਸ ਦੁਹਰਾਅ ਨੂੰ ਨਫ਼ਰਤ ਕਰਦਾ ਹੈ।', '2003 ਵਿੱਚ, Microsoft Research ਵਿਖੇ Henrique Malvar, Gary Sullivan ਅਤੇ Sridhar Srinivasan ਨੇ ਇੱਕ ਸਾਫ਼-ਸੁਥਰੀ ਵੰਡ ਪੇਸ਼ ਕੀਤੀ: ਇੱਕ ਚਮਕ ਚੈਨਲ, ਅਤੇ ਦੋ ਰੰਗ ਚੈਨਲ ਜੋ ਸਿਰਫ਼ ਉਹੀ ਲੈ ਕੇ ਜਾਂਦੇ ਹਨ ਜੋ ਚਮਕ ਪਿੱਛੇ ਛੱਡਦੀ ਹੈ।', 'ਉਹ ਵੰਡ YCoCg ਹੈ।', 'ਵੀਡੀਓ ਐਪੀਸੋਡਾਂ ਦੇ YCbCr ਵਾਂਗ, ਇਹ ਲੂਮਾ ਨੂੰ ਕ੍ਰੋਮਾ ਤੋਂ ਵੱਖ ਕਰਦਾ ਹੈ — ਪਰ ਇਹ ਸ਼ੁਰੂ ਤੋਂ ਹੀ ਸਸਤਾ, ਸੌਖਾ ਸਿਕੋੜਨਯੋਗ, ਅਤੇ ਬਿਲਕੁਲ ਉਲਟਾਉਣਯੋਗ ਬਣਾਇਆ ਗਿਆ ਸੀ।'], ['ਇੱਥੇ ਪੂਰਾ ਰੂਪਾਂਤਰ ਹੈ, ਇੱਕ ਪਿਕਸਲ ਉੱਤੇ।', 'Y, ਚਮਕ, ਲਾਲ ਜੋੜ ਦੋ ਗੁਣਾ ਹਰਾ ਜੋੜ ਨੀਲਾ ਹੈ, ਸਭ ਚਾਰ ਨਾਲ ਵੰਡਿਆ — ਹਰਾ ਦੋਹਰਾ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ।', 'Co ਸਿਰਫ਼ ਲਾਲ ਘਟਾਓ ਨੀਲਾ ਹੈ: ਸੰਤਰੀ ਧੁਰਾ।', 'Cg ਦੋ ਗੁਣਾ ਹਰਾ ਘਟਾਓ ਲਾਲ ਘਟਾਓ ਨੀਲਾ ਹੈ, ਸਭ ਦੋ ਨਾਲ ਵੰਡਿਆ: ਹਰਾ, ਲਾਲ ਅਤੇ ਨੀਲੇ ਦੀ ਔਸਤ ਦੇ ਵਿਰੁੱਧ ਮਾਪਿਆ।', 'ਉਹ ਤਿੰਨ ਫ਼ਾਰਮੂਲੇ ਪੂਰੀ ਤਸਵੀਰ ਉੱਤੇ ਚਲਾਓ, ਅਤੇ ਕੁਝ ਲਾਭਦਾਇਕ ਹੁੰਦਾ ਹੈ।', 'Y ਪਲੇਨ ਤਸਵੀਰ ਨੂੰ ਰੱਖਦਾ ਹੈ — ਕਿਨਾਰੇ, ਚਿਹਰੇ ਅਤੇ ਬਣਤਰ।', 'Co ਅਤੇ Cg ਪਲੇਨ ਜ਼ਿਆਦਾਤਰ ਸਮਤਲ ਅਤੇ ਲਗਭਗ ਸਲੇਟੀ ਹੋ ਜਾਂਦੇ ਹਨ, ਕਿਉਂਕਿ ਗੁਆਂਢੀ ਪਿਕਸਲ ਲਗਭਗ ਇੱਕੋ ਰੰਗ ਦੀ ਛਾਇਆ ਸਾਂਝੀ ਕਰਦੇ ਹਨ।', "ਸਮਤਲ ਪਲੇਨ ਇੱਕ ਕੰਪਰੈਸਰ ਦਾ ਸੁਪਨਾ ਹਨ: ਉਨ੍ਹਾਂ ਨੂੰ ਕੋਡ ਕਰਨ ਦੀ ਲਗਭਗ ਕੋਈ ਲਾਗਤ ਨਹੀਂ, ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਅੱਧੇ ਰੈਜ਼ੋਲਿਊਸ਼ਨ 'ਤੇ ਵੀ ਸੈਂਪਲ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ, ਕਿਉਂਕਿ ਅੱਖ ਨਰਮ ਚਮਕ ਤੋਂ ਬਹੁਤ ਪਹਿਲਾਂ ਨਰਮ ਰੰਗ ਨੂੰ ਮਾਫ਼ ਕਰ ਦਿੰਦੀ ਹੈ।"], ['ਚਲਾਕ ਹਿੱਸਾ ਇਹ ਸਭ ਪੂਰਨ ਅੰਕਾਂ ਵਿੱਚ ਕਰਨਾ ਹੈ।', 'ਉਲਟਾਉਣਯੋਗ ਰੂਪ, YCoCg-R, ਕਦੇ ਵੰਡਦਾ ਹੀ ਨਹੀਂ; ਇਹ ਚੁੱਕਦਾ ਹੈ, ਸਿਰਫ਼ ਜੋੜਾਂ ਅਤੇ ਬਿੱਟ ਸ਼ਿਫ਼ਟਾਂ ਦੇ ਚਾਰ ਕਦਮਾਂ ਵਿੱਚ।', 'ਪਹਿਲਾਂ, Co ਲਾਲ ਘਟਾਓ ਨੀਲਾ ਹੈ; ਫਿਰ ਇੱਕ ਅਸਥਾਈ ਮੁੱਲ ਨੀਲਾ ਜੋੜ Co ਦਾ ਅੱਧਾ ਹੈ, ਅੱਧਾ ਇੱਕ ਬਿੱਟ ਸ਼ਿਫ਼ਟ ਕਰਕੇ ਲਿਆ।', 'ਅੱਗੇ, Cg ਹਰਾ ਘਟਾਓ ਉਹ ਅਸਥਾਈ ਮੁੱਲ ਹੈ; ਅਤੇ Y ਉਹ ਮੁੱਲ ਜੋੜ Cg ਦਾ ਅੱਧਾ ਹੈ, ਉਸੇ ਤਰ੍ਹਾਂ ਸ਼ਿਫ਼ਟ ਕੀਤਾ।', 'ਹਰ ਕਦਮ ਬਿਲਕੁਲ ਉਲਟਦਾ ਹੈ: ਉਨ੍ਹਾਂ ਨੂੰ ਪਿੱਛੇ ਵੱਲ ਚਲਾਓ ਅਤੇ ਅਸਲੀ ਲਾਲ, ਹਰਾ ਅਤੇ ਨੀਲਾ ਬਿੱਟ ਦਰ ਬਿੱਟ ਵਾਪਸ ਆ ਜਾਂਦੇ ਹਨ, ਬਿਨਾਂ ਕਿਸੇ ਰਾਊਂਡਿੰਗ ਡ੍ਰਿਫ਼ਟ ਦੇ।', 'ਫਲੋਟਿੰਗ-ਪੁਆਇੰਟ YCbCr ਉਸ ਨੁਕਸਾਨ-ਰਹਿਤ ਵਾਪਸੀ ਦਾ ਵਾਅਦਾ ਨਹੀਂ ਕਰ ਸਕਦਾ।', 'ਕੀਮਤ ਛੋਟੀ ਹੈ: ਦੋਵੇਂ ਕ੍ਰੋਮਾ ਚੈਨਲਾਂ ਨੂੰ ਹਰੇਕ ਨੂੰ ਇੱਕ ਵਾਧੂ ਬਿੱਟ ਰੇਂਜ ਚਾਹੀਦੀ ਹੈ।'], ['ਤਾਂ ਕੀ ਇਹ ਜਿੱਤ ਗਿਆ?', "ਆਪਣੇ ਟੈਸਟਾਂ ਵਿੱਚ, ਲੇਖਕਾਂ ਨੇ YCbCr ਉੱਤੇ 0.5 dB ਤੋਂ ਵੱਧ ਕੋਡਿੰਗ ਲਾਭ ਮਾਪਿਆ, ਬਹੁਤ ਘੱਟ ਗਣਨਾ ਲਾਗਤ 'ਤੇ।", 'ਰੂਪਾਂਤਰ ਦੇ ਸੰਸਕਰਣ HD Photo — ਉਹ ਫਾਰਮੈਟ ਜੋ JPEG XR ਬਣਿਆ — ਅਤੇ H.264 ਯੁੱਗ ਦੇ ਸਾਧਨਾਂ ਤੱਕ ਪਹੁੰਚੇ।', 'ਗ੍ਰਾਫਿਕਸ ਨੇ ਵੀ ਇਸ ਨੂੰ ਅਪਣਾਇਆ: YCoCg ਐਨਕੋਡਿੰਗ ਟੈਕਸਚਰ ਕੰਪਰੈਸ਼ਨ ਅਤੇ ਫ਼ਰੇਮ-ਬਫ਼ਰ ਕੰਪਰੈਸ਼ਨ ਵਿੱਚ ਦਿਖਾਈ ਦਿੰਦੀਆਂ ਹਨ, ਜਿੱਥੇ ਇੱਕ ਸਸਤੀ ਵੰਡ ਮੈਮੋਰੀ ਬੈਂਡਵਿਡਥ ਬਚਾਉਂਦੀ ਹੈ।', "ਇਸ ਨੇ ਟੈਲੀਵਿਜ਼ਨ 'ਤੇ YCbCr ਦੀ ਥਾਂ ਕਦੇ ਨਹੀਂ ਲਈ — ਉਹ ਸਾਮਰਾਜ ਪਹਿਲਾਂ ਹੀ ਬਣਿਆ ਹੋਇਆ ਸੀ।", 'ਪਰ ਜਿੱਥੇ ਵੀ ਕਿਸੇ ਤਸਵੀਰ ਨੂੰ ਬਿਲਕੁਲ ਸਹੀ ਸਿਕੋੜਨਾ ਹੋਵੇ, ਇਹ ਛੋਟਾ ਰੂਪਾਂਤਰ ਅਜੇ ਵੀ ਕੰਮ ਕਰ ਰਿਹਾ ਹੈ।', 'ਅਤੇ ਇਸ ਨਾਲ, ਰੰਗ ਸਪੇਸਾਂ ਅਤੇ ਮਾਡਲਾਂ ਦਾ ਇਹ ਐਟਲਸ ਬੰਦ ਹੁੰਦਾ ਹੈ: ਰੰਗ ਲਿਖਣ ਦੇ ਚੌਦਾਂ ਤਰੀਕੇ, ਹਰ ਇੱਕ ਉਸੇ ਸਵਾਲ ਦਾ ਵੱਖਰਾ ਜਵਾਬ।', 'ਅਸੀਂ ਕੀ ਰੱਖੀਏ, ਅਤੇ ਕੀ ਸੁੱਟਣ ਦੀ ਹਿੰਮਤ ਕਰੀਏ?']]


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
        with open(os.path.join(SUBS, f"ycocg.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "ycocg.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Stop Coding Brightness Three Times', 2: 'The Orange and Green Axes', 3: 'Shifts That Undo Themselves', 4: 'Where the Transform Landed'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is YCoCg? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 21, 2026) — native-speaker review recommended before publishing.",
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
