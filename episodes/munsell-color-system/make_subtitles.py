"""Subtitles for the Munsell episode — What is the Munsell Color System? (Ep124)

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

Outputs: subtitles/munsell-color-system.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/munsell-color-system.en.studio.srt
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






FR = [["Albert Munsell était un professeur d'art et peintre américain qui voulait ordonner la couleur comme elle apparaît, et non comme les pigments se mélangent.", 'En 1905, dans A Color Notation, il a décrit un système bâti sur trois échelles, chacune conçue en pas visuels égaux.', 'La teinte est ce que la plupart des gens entendent par la couleur elle-même : rouge, jaune, vert, bleu ou violet.', 'La valeur est la clarté, du noir vers le blanc.', "Le chroma est la force : à quel point une couleur s'écarte d'un gris de même clarté.", "Changez n'importe quelle échelle d'un pas, et la couleur devrait sembler changer de la même quantité, partout dans le système.", "Cette promesse, faite avec des échantillons peints, est toute l'idée."], ["La notation écrit les trois échelles dans l'ordre — teinte, valeur, puis chroma — comme ceci : 5R 5/10.", '5R est le rouge du milieu.', 'Autour du cercle siègent cinq teintes principales — rouge, jaune, vert, bleu et violet — avec cinq intermédiaires entre elles, chaque famille divisée en dix pas : cent désignations en tout.', 'La valeur va de zéro, un noir idéal, à dix, un blanc idéal.', "Le chroma commence à zéro pour un gris neutre, puis continue : il n'y a pas de sommet fixe, car les peintures rouge et bleue fortes n'atteignent pas aussi loin l'une que l'autre.", "Le solide n'est donc pas une sphère nette : les jaunes saturés montent haut, près de la valeur huit, les bleus saturés restent bas, près de la valeur trois ou quatre, et la forme se renfle comme un arbre.", 'Un neutre prend plutôt la lettre N : N 5/ est un gris moyen, sans teinte ni chroma.'], ["Munsell est mort en 1918, et le travail a continué de croître : le Munsell Book of Color est paru en 1929, plein d'échantillons.", "La question était de savoir si ces pas d'apparence égale étaient vraiment égaux.", "En 1943, Sidney Newhall, Dorothy Nickerson et Deane Judd y ont répondu pour l'Optical Society of America, dans ce qu'on appelle la renotation.", 'Leur rapport reposait sur environ trois millions de jugements visuels, faits par quarante observateurs comparant les échantillons.', "Ils ont aussi mesuré les échantillons au spectrophotomètre, et tabulé 2 734 couleurs en coordonnées CIE, sous l'illuminant C.", 'Après ce lissage, chaque notation pointait vers des nombres CIE — et inversement.', "La méthode vit encore aujourd'hui comme la pratique normalisée ASTM D1535."], ['Le système rend encore service partout où un échantillon physique bat un écran.', 'Les pédologues emportent les nuanciers de sol Munsell sur le terrain, et comparent une poignée de terre à un échantillon imprimé.', "Les archéologues, les dentistes et les restaurateurs d'art utilisent le même langage pour enregistrer une couleur avant qu'elle change, ou pour en choisir une qui doit correspondre.", "Le Book of Color moderne contient environ mille cinq cents échantillons, en collections mates et brillantes — chacun un étalon physique que l'on peut tenir à côté de la chose elle-même.", "L'épisode précédent, sur OKLCH, atteignait teinte, chroma et clarté par les coordonnées polaires et le calcul.", "Munsell a atteint les mêmes trois idées avec de la peinture, du papier et l'œil, en 1905.", "Ensuite, le Natural Color System prend une autre route : un autre système perceptuel, bâti sur l'apparence des couleurs, et non sur des mélanges mesurés."]]

ES = [['Albert Munsell fue un maestro de arte y pintor estadounidense que quería el color ordenado como se ve, no como los pigmentos se mezclan.', 'En 1905, en A Color Notation, describió un sistema construido sobre tres escalas, cada una diseñada en pasos visuales iguales.', 'El tono es lo que la mayoría entiende por el color mismo: rojo, amarillo, verde, azul o púrpura.', 'El valor es la luminosidad, desde el negro hacia el blanco.', 'El croma es la fuerza: qué tan lejos está un color de un gris de la misma luminosidad.', 'Cambia cualquier escala un paso, y el color debería verse como si hubiera cambiado en la misma cantidad, en cualquier parte del sistema.', 'Esa promesa, hecha con muestras pintadas, es toda la idea.'], ['La notación escribe las tres escalas en orden — tono, valor y luego croma — así: 5R 5/10.', '5R es el rojo del medio.', 'Alrededor del círculo se sientan cinco tonos principales — rojo, amarillo, verde, azul y púrpura — con cinco intermedios entre ellos, cada familia dividida en diez pasos: cien designaciones en total.', 'El valor va de cero, un negro ideal, a diez, un blanco ideal.', 'El croma empieza en cero para un gris neutro y luego sigue: no hay un tope fijo, porque las pinturas roja y azul fuertes no llegan igual de lejos.', 'Así que el sólido no es una esfera pulida: los amarillos saturados suben alto, cerca del valor ocho, los azules saturados quedan bajos, cerca del valor tres o cuatro, y la forma se abulta como un árbol.', 'Un neutro toma en cambio la letra N: N 5/ es un gris medio, sin tono y sin croma.'], ['Munsell murió en 1918, y el trabajo siguió creciendo: el Munsell Book of Color apareció en 1929, lleno de muestras.', 'La pregunta era si esos pasos que parecían iguales realmente lo eran.', 'En 1943, Sidney Newhall, Dorothy Nickerson y Deane Judd la respondieron para la Optical Society of America, en lo que se llama la renotación.', 'Su informe se apoyó en unos tres millones de juicios visuales, hechos por cuarenta observadores que comparaban las muestras.', 'También midieron las muestras con un espectrofotómetro y tabularon 2.734 colores en coordenadas CIE, bajo el Iluminante C.', 'Tras ese suavizado, cada notación apuntaba a números CIE — y de vuelta.', 'El método vive hoy como la práctica estándar ASTM D1535.'], ['El sistema sigue ganándose su lugar donde una muestra física supera a una pantalla.', 'Los científicos del suelo llevan las cartas de color de suelo Munsell al campo y comparan un puñado de tierra con una muestra impresa.', 'Arqueólogos, dentistas y conservadores de arte usan el mismo lenguaje para registrar un color antes de que cambie, o para elegir uno que debe coincidir.', 'El Book of Color guarda aproximadamente mil quinientas muestras, en colecciones mate y brillantes — cada una un estándar físico que puedes sostener junto a la cosa misma.', 'El episodio anterior, sobre OKLCH, llegó al tono, el croma y la luminosidad por coordenadas polares y cálculo.', 'Munsell llegó a las mismas tres ideas con pintura, papel y el ojo, en 1905.', 'A continuación, el Natural Color System toma otro camino: otro sistema perceptual, construido sobre cómo se ven los colores, no sobre mezclas medidas.']]

IT = [["Albert Munsell era un insegnante d'arte e pittore americano che voleva il colore ordinato come appare, non come i pigmenti si mescolano.", 'Nel 1905, in A Color Notation, descrisse un sistema costruito su tre scale, ognuna progettata in passi visivi uguali.', 'La tonalità è ciò che la maggior parte delle persone intende per il colore stesso: rosso, giallo, verde, blu o viola.', 'Il valore è la luminosità, dal nero verso il bianco.', 'Il chroma è la forza: quanto un colore si discosta da un grigio della stessa luminosità.', 'Cambia qualsiasi scala di un passo, e il colore dovrebbe sembrare cambiato della stessa quantità, ovunque nel sistema.', "Quella promessa, fatta con campioni dipinti, è tutta l'idea."], ['La notazione scrive le tre scale in ordine — tonalità, valore, poi chroma — così: 5R 5/10.', '5R è il rosso di mezzo.', 'Intorno al cerchio siedono cinque tonalità principali — rosso, giallo, verde, blu e viola — con cinque intermedie tra loro, ogni famiglia divisa in dieci passi: cento designazioni in tutto.', 'Il valore va da zero, un nero ideale, a dieci, un bianco ideale.', "Il chroma inizia a zero per un grigio neutro e poi continua: non c'è un tetto fisso, perché le vernici rosse e blu forti non arrivano altrettanto lontano.", 'Quindi il solido non è una sfera ordinata: i gialli saturi salgono in alto, vicino al valore otto, i blu saturi restano bassi, vicino al valore tre o quattro, e la forma si gonfia come un albero.', 'Un neutro prende invece la lettera N: N 5/ è un grigio medio, senza tonalità e senza chroma.'], ['Munsell morì nel 1918, e il lavoro continuò a crescere: il Munsell Book of Color apparve nel 1929, pieno di campioni.', "La domanda era se quei passi dall'aspetto uguale fossero davvero uguali.", "Nel 1943, Sidney Newhall, Dorothy Nickerson e Deane Judd risposero per l'Optical Society of America, in quella che viene chiamata la rinotazione.", 'Il loro rapporto poggiava su circa tre milioni di giudizi visivi, fatti da quaranta osservatori che confrontavano i campioni.', "Misurarono anche i campioni con uno spettrofotometro e tabularono 2.734 colori in coordinate CIE, sotto l'Illuminante C.", 'Dopo quella levigatura, ogni notazione puntava a numeri CIE — e viceversa.', 'Il metodo vive oggi come la pratica standard ASTM D1535.'], ['Il sistema si guadagna ancora il suo posto ovunque un campione fisico batte uno schermo.', 'Gli scienziati del suolo portano le carte dei colori del suolo Munsell sul campo e confrontano una manciata di terra con un campione stampato.', "Archeologi, dentisti e restauratori d'arte usano lo stesso linguaggio per registrare un colore prima che cambi, o per sceglierne uno che deve corrispondere.", 'Il Book of Color contiene circa millecinquecento campioni, in collezioni opache e lucide — ognuno uno standard fisico che puoi tenere accanto alla cosa stessa.', "L'episodio precedente, su OKLCH, è arrivato a tonalità, chroma e luminosità attraverso coordinate polari e calcolo.", "Munsell è arrivato alle stesse tre idee con vernice, carta e l'occhio, nel 1905.", "Poi, il Natural Color System prende un'altra strada: un altro sistema percettivo, costruito su come i colori appaiono, non su miscele misurate."]]

PT_BR = [['Albert Munsell foi um professor de arte e pintor americano que queria a cor ordenada como ela parece, e não como os pigmentos se misturam.', 'Em 1905, em A Color Notation, ele descreveu um sistema construído sobre três escalas, cada uma projetada em passos visuais iguais.', 'O matiz é o que a maioria das pessoas entende por cor em si: vermelho, amarelo, verde, azul ou roxo.', 'O valor é a luminosidade, do preto em direção ao branco.', 'O croma é a força: o quanto uma cor se afasta de um cinza da mesma luminosidade.', 'Mude qualquer escala em um passo, e a cor deve parecer ter mudado na mesma quantidade, em qualquer lugar do sistema.', 'Essa promessa, feita com amostras pintadas, é toda a ideia.'], ['A notação escreve as três escalas em ordem — matiz, valor e depois croma — assim: 5R 5/10.', '5R é o vermelho do meio.', 'Ao redor do círculo ficam cinco matizes principais — vermelho, amarelo, verde, azul e roxo — com cinco intermediários entre eles, cada família dividida em dez passos: cem designações ao todo.', 'O valor vai de zero, um preto ideal, a dez, um branco ideal.', 'O croma começa em zero para um cinza neutro e depois continua: não há um topo fixo, porque as tintas vermelha e azul fortes não alcançam tão longe uma quanto a outra.', 'Então o sólido não é uma esfera arrumada: os amarelos saturados sobem alto, perto do valor oito, os azuis saturados ficam baixos, perto do valor três ou quatro, e a forma incha como uma árvore.', 'Um neutro usa em vez disso a letra N: N 5/ é um cinza médio, sem matiz e sem croma.'], ['Munsell morreu em 1918, e o trabalho continuou crescendo: o Munsell Book of Color apareceu em 1929, cheio de amostras.', 'A pergunta era se aqueles passos de aparência igual eram realmente iguais.', 'Em 1943, Sidney Newhall, Dorothy Nickerson e Deane Judd responderam para a Optical Society of America, no que é chamado de renotação.', 'O relatório deles se apoiou em cerca de três milhões de julgamentos visuais, feitos por quarenta observadores comparando as amostras.', 'Eles também mediram as amostras com um espectrofotômetro e tabularam 2.734 cores em coordenadas CIE, sob o Iluminante C.', 'Depois dessa suavização, cada notação apontava para números CIE — e de volta.', 'O método vive hoje como a prática padrão ASTM D1535.'], ['O sistema ainda ganha seu lugar onde uma amostra física supera uma tela.', 'Cientistas do solo levam as cartas de cores de solo Munsell para o campo e comparam um punhado de terra com uma amostra impressa.', 'Arqueólogos, dentistas e conservadores de arte usam a mesma linguagem para registrar uma cor antes que ela mude, ou para escolher uma que precisa corresponder.', 'O Book of Color guarda aproximadamente mil e quinhentas amostras, em coleções foscas e brilhantes — cada uma um padrão físico que você pode segurar ao lado da própria coisa.', 'O episódio anterior, sobre OKLCH, chegou a matiz, croma e luminosidade por coordenadas polares e computação.', 'Munsell chegou às mesmas três ideias com tinta, papel e o olho, em 1905.', 'Em seguida, o Natural Color System toma outro caminho: outro sistema perceptual, construído sobre como as cores parecem, e não sobre misturas medidas.']]

PT_PT = [['Albert Munsell foi um professor de arte e pintor americano que queria a cor ordenada tal como ela parece, e não como os pigmentos se misturam.', 'Em 1905, em A Color Notation, descreveu um sistema construído sobre três escalas, cada uma projetada em passos visuais iguais.', 'A tonalidade é aquilo que a maioria das pessoas entende por cor em si: vermelho, amarelo, verde, azul ou roxo.', 'O valor é a luminosidade, do preto em direção ao branco.', 'O croma é a força: o quanto uma cor se afasta de um cinzento da mesma luminosidade.', 'Mude qualquer escala em um passo, e a cor deverá parecer ter mudado na mesma quantidade, em qualquer lugar do sistema.', 'Essa promessa, feita com amostras pintadas, é toda a ideia.'], ['A notação escreve as três escalas por ordem — tonalidade, valor e depois croma — assim: 5R 5/10.', '5R é o vermelho do meio.', 'Em redor do círculo ficam cinco tonalidades principais — vermelho, amarelo, verde, azul e roxo — com cinco intermédias entre elas, cada família dividida em dez passos: cem designações ao todo.', 'O valor vai de zero, um preto ideal, a dez, um branco ideal.', 'O croma começa em zero para um cinzento neutro e depois continua: não há um topo fixo, porque as tintas vermelha e azul fortes não alcançam igualmente longe.', 'Logo, o sólido não é uma esfera arrumada: os amarelos saturados sobem alto, perto do valor oito, os azuis saturados ficam baixos, perto do valor três ou quatro, e a forma incha como uma árvore.', 'Um neutro usa, em vez disso, a letra N: N 5/ é um cinzento médio, sem tonalidade e sem croma.'], ['Munsell morreu em 1918, e o trabalho continuou a crescer: o Munsell Book of Color surgiu em 1929, cheio de amostras.', 'A pergunta era se aqueles passos de aspeto igual eram realmente iguais.', 'Em 1943, Sidney Newhall, Dorothy Nickerson e Deane Judd responderam para a Optical Society of America, naquilo a que se chama a renotação.', 'O relatório deles apoiou-se em cerca de três milhões de julgamentos visuais, feitos por quarenta observadores a comparar as amostras.', 'Também mediram as amostras com um espetrofotómetro e tabularam 2.734 cores em coordenadas CIE, sob o Iluminante C.', 'Depois dessa suavização, cada notação apontava para números CIE — e de volta.', 'O método vive hoje como a prática normalizada ASTM D1535.'], ['O sistema continua a ganhar o seu lugar onde uma amostra física supera um ecrã.', 'Os cientistas do solo levam as cartas de cores de solo Munsell para o campo e comparam um punhado de terra com uma amostra impressa.', 'Arqueólogos, dentistas e conservadores de arte usam a mesma linguagem para registar uma cor antes de ela mudar, ou para escolher uma que tem de corresponder.', 'O Book of Color guarda aproximadamente mil e quinhentas amostras, em coleções mate e brilhantes — cada uma um padrão físico que se pode segurar ao lado da própria coisa.', 'O episódio anterior, sobre OKLCH, chegou à tonalidade, ao croma e à luminosidade por coordenadas polares e computação.', 'Munsell chegou às mesmas três ideias com tinta, papel e o olho, em 1905.', 'A seguir, o Natural Color System toma outro caminho: outro sistema percetual, construído sobre o aspeto das cores, e não sobre misturas medidas.']]

ZH = [['阿尔伯特·孟塞尔是一位美国美术教师和画家,他想让颜色按它看起来的样子排序,而不是按颜料混合的样子。', '一九零五年,他在《颜色记号法》中描述了一个建立在三个尺度上的系统,每一个尺度都被设计成相等的视觉步长。', '色相是大多数人所说的颜色本身:红、黄、绿、蓝或紫。', '明度是亮度,从黑色走向白色。', '彩度是强度:一种颜色离相同亮度的灰色有多远。', '把任何一个尺度改变一步,颜色看起来应该改变相同的量,在系统的任何位置都一样。', '这个用油漆色片做出的承诺,就是整个想法。'], ['记号按顺序写下三个尺度——色相、明度、然后是彩度——像这样:5R 5/10。', '5R是正中间的红色。', '圆圈周围坐着五个主色相——红、黄、绿、蓝和紫——它们之间有五个中间色相,每个色相族被分成十步:一共一百个记号。', '明度从零(理想的黑色)到十(理想的白色)。', '彩度从中性灰的零开始,然后一直延续下去:没有固定的上限,因为强烈的红色和蓝色颜料走得不一样远。', '所以这个立体不是整齐的球体:饱和的黄色爬得高,接近明度八,饱和的蓝色停得低,接近明度三或四,整个形状像树一样鼓起来。', '中性色改用字母N:N 5/是一个中间灰,没有色相,也没有彩度。'], ['孟塞尔于一九一八年去世,而工作继续增长:《孟塞尔颜色图谱》在一九二九年出现,满是油漆色片。', '问题是,那些看起来相等的步长是否真的相等。', '一九四三年,西德尼·纽霍尔、多萝西·尼克森和迪恩·贾德为美国光学学会回答了这个问题,就是所谓的重新记号。', '他们的报告建立在大约三百万次视觉判断之上,由四十位观察者比较色片做出。', '他们还用分光光度计测量了色片,并在光源C下以CIE坐标列出了二千七百三十四种颜色。', '经过那次平滑之后,每一个孟塞尔记号都指向CIE数值——也可以反过来。', '这种方法今天以标准做法ASTM D1535延续着。'], ['在实物样品胜过屏幕的地方,这个系统仍然有用。', '土壤科学家把孟塞尔土壤颜色图带到野外,把一把土与印刷色片进行比较。', '考古学家、牙医和艺术修复师使用同样的语言,在颜色改变之前把它记录下来,或者选择一个必须匹配的颜色。', '《颜色图谱》保存着大约一千五百个色片,分为哑光和光泽系列——每一个都是可以拿在实物旁边的实物标准。', '上一集关于OKLCH,通过极坐标和计算达到了色相、彩度和亮度。', '孟塞尔在一九零五年用颜料、纸和眼睛达到了同样的三个想法。', '接下来,自然色彩系统走另一条路:另一个知觉系统,建立在颜色看起来的样子之上,而不是测量的混合之上。']]

PA = [['ਐਲਬਰਟ ਮੁਨਸੇਲ ਇੱਕ ਅਮਰੀਕੀ ਕਲਾ ਅਧਿਆਪਕ ਅਤੇ ਚਿੱਤਰਕਾਰ ਸੀ ਜੋ ਰੰਗ ਨੂੰ ਉਸ ਤਰ੍ਹਾਂ ਕ੍ਰਮਬੱਧ ਕਰਨਾ ਚਾਹੁੰਦਾ ਸੀ ਜਿਵੇਂ ਇਹ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ, ਨਾ ਕਿ ਜਿਵੇਂ ਰੰਗਦਾਰ ਪਦਾਰਥ ਮਿਲਦੇ ਹਨ।', "1905 ਵਿੱਚ, A Color Notation ਵਿੱਚ, ਉਸ ਨੇ ਤਿੰਨ ਪੈਮਾਨਿਆਂ 'ਤੇ ਬਣਿਆ ਇੱਕ ਸਿਸਟਮ ਦੱਸਿਆ, ਹਰ ਇੱਕ ਬਰਾਬਰ ਦ੍ਰਿਸ਼ਟੀ ਕਦਮਾਂ ਵਿੱਚ ਡਿਜ਼ਾਈਨ ਕੀਤਾ ਗਿਆ।", 'ਹਿਊ ਉਹ ਹੈ ਜੋ ਜ਼ਿਆਦਾਤਰ ਲੋਕ ਰੰਗ ਤੋਂ ਸਮਝਦੇ ਹਨ: ਲਾਲ, ਪੀਲਾ, ਹਰਾ, ਨੀਲਾ, ਜਾਂ ਜਾਮਣੀ।', 'ਵੈਲਿਊ ਹਲਕਾਪਨ ਹੈ, ਕਾਲੇ ਤੋਂ ਚਿੱਟੇ ਵੱਲ।', 'ਕ੍ਰੋਮਾ ਤਾਕਤ ਹੈ: ਇੱਕ ਰੰਗ ਉਸੇ ਹਲਕੇਪਨ ਦੇ ਸਲੇਟੀ ਤੋਂ ਕਿੰਨੀ ਦੂਰ ਖੜ੍ਹਾ ਹੈ।', 'ਕਿਸੇ ਵੀ ਪੈਮਾਨੇ ਨੂੰ ਇੱਕ ਕਦਮ ਬਦਲੋ, ਅਤੇ ਰੰਗ ਨੂੰ ਸਿਸਟਮ ਵਿੱਚ ਕਿਤੇ ਵੀ ਉਸੇ ਮਾਤਰਾ ਵਿੱਚ ਬਦਲਿਆ ਲੱਗਣਾ ਚਾਹੀਦਾ ਹੈ।', 'ਉਹ ਵਾਅਦਾ, ਪੇਂਟ ਚਿਪਸ ਨਾਲ ਕੀਤਾ ਗਿਆ, ਸਾਰਾ ਵਿਚਾਰ ਹੈ।'], ['ਨੋਟੇਸ਼ਨ ਤਿੰਨਾਂ ਪੈਮਾਨਿਆਂ ਨੂੰ ਕ੍ਰਮ ਵਿੱਚ ਲਿਖਦੀ ਹੈ — ਹਿਊ, ਵੈਲਿਊ, ਫਿਰ ਕ੍ਰੋਮਾ — ਇਸ ਤਰ੍ਹਾਂ: 5R 5/10।', '5R ਵਿਚਕਾਰਲਾ ਲਾਲ ਹੈ।', 'ਚੱਕਰ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਪੰਜ ਮੁੱਖ ਹਿਊ ਬੈਠੇ ਹਨ — ਲਾਲ, ਪੀਲਾ, ਹਰਾ, ਨੀਲਾ ਅਤੇ ਜਾਮਣੀ — ਉਨ੍ਹਾਂ ਵਿਚਕਾਰ ਪੰਜ ਵਿਚਕਾਰਲੇ, ਹਰ ਪਰਿਵਾਰ ਦਸ ਕਦਮਾਂ ਵਿੱਚ ਵੰਡਿਆ: ਕੁੱਲ ਇੱਕ ਸੌ ਨਾਂ।', 'ਵੈਲਿਊ ਜ਼ੀਰੋ, ਇੱਕ ਆਦਰਸ਼ ਕਾਲਾ, ਤੋਂ ਦਸ, ਇੱਕ ਆਦਰਸ਼ ਚਿੱਟਾ, ਤੱਕ ਜਾਂਦੀ ਹੈ।', 'ਕ੍ਰੋਮਾ ਇੱਕ ਨਿਰਪੱਖ ਸਲੇਟੀ ਲਈ ਜ਼ੀਰੋ ਤੋਂ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ ਅਤੇ ਫਿਰ ਚੱਲਦਾ ਰਹਿੰਦਾ ਹੈ: ਕੋਈ ਪੱਕਾ ਸਿਖਰ ਨਹੀਂ, ਕਿਉਂਕਿ ਤੇਜ਼ ਲਾਲ ਅਤੇ ਨੀਲੇ ਪੇਂਟ ਬਰਾਬਰ ਦੂਰ ਨਹੀਂ ਪਹੁੰਚਦੇ।', 'ਇਸ ਲਈ ਠੋਸ ਕੋਈ ਸਾਫ਼ ਗੋਲਾ ਨਹੀਂ ਹੈ: ਸੰਤ੍ਰਿਪਤ ਪੀਲੇ ਉੱਚੇ ਚੜ੍ਹਦੇ ਹਨ, ਵੈਲਿਊ ਅੱਠ ਦੇ ਨੇੜੇ, ਸੰਤ੍ਰਿਪਤ ਨੀਲੇ ਨੀਵੇਂ ਰਹਿੰਦੇ ਹਨ, ਵੈਲਿਊ ਤਿੰਨ ਜਾਂ ਚਾਰ ਦੇ ਨੇੜੇ, ਅਤੇ ਆਕਾਰ ਇੱਕ ਰੁੱਖ ਵਾਂਗ ਫੁੱਲਦਾ ਹੈ।', 'ਇੱਕ ਨਿਰਪੱਖ ਇਸ ਦੀ ਬਜਾਏ ਅੱਖਰ N ਲੈਂਦਾ ਹੈ: N 5/ ਇੱਕ ਵਿਚਕਾਰਲਾ ਸਲੇਟੀ ਹੈ, ਬਿਨਾਂ ਹਿਊ ਅਤੇ ਬਿਨਾਂ ਕ੍ਰੋਮਾ ਦੇ।'], ['ਮੁਨਸੇਲ 1918 ਵਿੱਚ ਮਰ ਗਿਆ, ਅਤੇ ਕੰਮ ਵਧਦਾ ਰਿਹਾ: Munsell Book of Color 1929 ਵਿੱਚ ਆਈ, ਚਿਪਸ ਨਾਲ ਭਰੀ।', 'ਸਵਾਲ ਇਹ ਸੀ ਕਿ ਕੀ ਉਹ ਬਰਾਬਰ ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਕਦਮ ਸੱਚਮੁੱਚ ਬਰਾਬਰ ਸਨ।', '1943 ਵਿੱਚ, ਸਿਡਨੀ ਨਿਊਹਾਲ, ਡੋਰੋਥੀ ਨਿਕਰਸਨ ਅਤੇ ਡੀਨ ਜੱਡ ਨੇ Optical Society of America ਲਈ ਇਸ ਦਾ ਜਵਾਬ ਦਿੱਤਾ, ਜਿਸ ਨੂੰ ਰੀਨੋਟੇਸ਼ਨ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।', "ਉਨ੍ਹਾਂ ਦੀ ਰਿਪੋਰਟ ਲਗਭਗ ਤਿੰਨ ਮਿਲੀਅਨ ਦ੍ਰਿਸ਼ਟੀ ਨਿਰਣਿਆਂ 'ਤੇ ਟਿਕੀ ਸੀ, ਜੋ ਚਾਲੀ ਨਿਰੀਖਕਾਂ ਨੇ ਚਿਪਸ ਦੀ ਤੁਲਨਾ ਕਰਕੇ ਕੀਤੇ।", 'ਉਨ੍ਹਾਂ ਨੇ ਚਿਪਸ ਨੂੰ ਸਪੈਕਟ੍ਰੋਫੋਟੋਮੀਟਰ ਨਾਲ ਵੀ ਮਾਪਿਆ, ਅਤੇ Illuminant C ਹੇਠ CIE ਨਿਰਦੇਸ਼ ਅੰਕਾਂ ਵਿੱਚ 2,734 ਰੰਗ ਸੂਚੀਬੱਧ ਕੀਤੇ।', 'ਉਸ ਸਮੂਥਿੰਗ ਤੋਂ ਬਾਅਦ, ਹਰ ਨੋਟੇਸ਼ਨ CIE ਨੰਬਰਾਂ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੀ ਸੀ — ਅਤੇ ਵਾਪਸ ਵੀ।', 'ਇਹ ਵਿਧੀ ਅੱਜ ਮਿਆਰੀ ਅਭਿਆਸ ASTM D1535 ਵਜੋਂ ਜਿਉਂਦੀ ਹੈ।'], ['ਇਹ ਸਿਸਟਮ ਅਜੇ ਵੀ ਉੱਥੇ ਕੰਮ ਆਉਂਦਾ ਹੈ ਜਿੱਥੇ ਇੱਕ ਭੌਤਿਕ ਨਮੂਨਾ ਸਕ੍ਰੀਨ ਨੂੰ ਹਰਾਉਂਦਾ ਹੈ।', 'ਮਿੱਟੀ ਵਿਗਿਆਨੀ Munsell ਮਿੱਟੀ ਰੰਗ ਚਾਰਟ ਖੇਤ ਵਿੱਚ ਲੈ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਮੁੱਠੀ ਭਰ ਮਿੱਟੀ ਨੂੰ ਇੱਕ ਛਪੀ ਚਿਪ ਨਾਲ ਮਿਲਾਉਂਦੇ ਹਨ।', 'ਪੁਰਾਤੱਤਵ ਵਿਗਿਆਨੀ, ਦੰਦਾਂ ਦੇ ਡਾਕਟਰ ਅਤੇ ਕਲਾ ਸੰਭਾਲਕਰਤਾ ਉਸੇ ਭਾਸ਼ਾ ਦੀ ਵਰਤੋਂ ਰੰਗ ਬਦਲਣ ਤੋਂ ਪਹਿਲਾਂ ਉਸ ਨੂੰ ਦਰਜ ਕਰਨ ਲਈ, ਜਾਂ ਇੱਕ ਅਜਿਹਾ ਰੰਗ ਚੁਣਨ ਲਈ ਕਰਦੇ ਹਨ ਜੋ ਮਿਲਣਾ ਚਾਹੀਦਾ ਹੈ।', 'Book of Color ਵਿੱਚ ਲਗਭਗ ਪੰਦਰਾਂ ਸੌ ਚਿਪਸ ਹਨ, ਮੈਟ ਅਤੇ ਗਲੋਸੀ ਸੰਗ੍ਰਹਿਾਂ ਵਿੱਚ — ਹਰ ਇੱਕ ਇੱਕ ਭੌਤਿਕ ਮਿਆਰ ਹੈ ਜਿਸ ਨੂੰ ਤੁਸੀਂ ਚੀਜ਼ ਦੇ ਨਾਲ ਰੱਖ ਸਕਦੇ ਹੋ।', 'ਪਿਛਲਾ ਐਪੀਸੋਡ, OKLCH ਬਾਰੇ, ਧਰੁਵੀ ਨਿਰਦੇਸ਼ ਅੰਕਾਂ ਅਤੇ ਗਣਨਾ ਰਾਹੀਂ ਹਿਊ, ਕ੍ਰੋਮਾ ਅਤੇ ਹਲਕੇਪਨ ਤੱਕ ਪਹੁੰਚਿਆ।', 'ਮੁਨਸੇਲ 1905 ਵਿੱਚ ਪੇਂਟ, ਕਾਗਜ਼ ਅਤੇ ਅੱਖ ਨਾਲ ਉਨ੍ਹਾਂ ਹੀ ਤਿੰਨ ਵਿਚਾਰਾਂ ਤੱਕ ਪਹੁੰਚਿਆ।', "ਅੱਗੇ, Natural Color System ਇੱਕ ਵੱਖਰਾ ਰਸਤਾ ਲੈਂਦਾ ਹੈ: ਇੱਕ ਹੋਰ ਧਾਰਨਾਤਮਕ ਸਿਸਟਮ, ਜੋ ਰੰਗ ਕਿਵੇਂ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ ਉਸ 'ਤੇ ਬਣਿਆ ਹੈ, ਮਾਪੇ ਮਿਸ਼ਰਣਾਂ 'ਤੇ ਨਹੀਂ।"]]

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
        with open(os.path.join(SUBS, f"munsell-color-system.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "munsell-color-system.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "A Painter's System", 2: 'The Notation and the Tree', 3: 'Three Million Judgments', 4: 'Where It Still Works'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is the Munsell Color System? ({NAMES[lang]})",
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
