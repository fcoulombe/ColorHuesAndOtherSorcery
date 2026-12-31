"""Subtitles for the Soft Light episode — What is Soft Light?

Created Dec 30, 2026, with the episode (Ep157 of the 172-episode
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

Outputs: subtitles/soft-light.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/soft-light.en.studio.srt (English, pre-shifted by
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


# Soft Light (Ep157) subtitle translations — sentence-aligned
# to the English beats (5/5/5/6). Machine drafts for owner review.
FR = [['Overlay soudait multiply à screen et laissait l’arrière-plan tenir la clé ; soft light garde la forme de cette soudure et l’adoucit — le toucher le plus doux de cet atlas.', 'Là où la couleur supérieure est sous cinquante pour cent, le résultat penche plus sombre que l’arrière-plan, et là où elle est au-dessus de cinquante pour cent, le résultat penche plus clair.', 'Une couleur supérieure de cinquante pour cent de gris est l’élément neutre, qui rend l’arrière-plan intact, exactement comme pour overlay.', 'Ce que soft light n’a pas, c’est une formule unique : demandez à trois autorités ce qu’il calcule et vous obtenez trois réponses différentes.', 'Une spécification publie une réponse, un concurrent plus simple circule à côté d’elle, et l’éditeur le plus célèbre de tous n’a jamais publié la sienne.'], ['La réponse de la spécification vit dans le document de composition du W3C, héritée de la norme PDF, et cette soudure est indexée sur la couleur supérieure.', 'À cinquante pour cent ou en dessous, le résultat est l’arrière-plan moins un moins deux fois la couleur supérieure, fois l’arrière-plan, fois un moins l’arrière-plan.', 'Au-dessus de cinquante pour cent, le résultat est l’arrière-plan plus deux fois la couleur supérieure moins un, fois une valeur auxiliaire moins l’arrière-plan.', 'Cet auxiliaire est une courbe de l’arrière-plan seul : sous un quart, c’est un cubique — seize fois l’arrière-plan moins douze, fois l’arrière-plan plus quatre, fois l’arrière-plan — et au-dessus d’un quart, c’est la racine carrée de l’arrière-plan.', 'Les deux morceaux se rejoignent exactement à un quart, où tous deux rendent un demi, et à une couleur supérieure de zéro, toute la réponse s’effondre sur l’arrière-plan au carré.'], ['Le concurrent est la formule de Pegtop, nommée d’après le site qui l’a publiée : un moins deux fois la couleur supérieure, fois l’arrière-plan au carré, plus deux fois la couleur supérieure fois l’arrière-plan.', 'C’est une courbe unique et lisse, sans couture et sans auxiliaire, et c’est la forme que GIMP utilise par défaut et que la plupart des bibliothèques de shaders copient.', 'Les deux réponses publiées s’accordent aux ancres : à une couleur supérieure de zéro, toutes deux donnent l’arrière-plan au carré, et à cinquante pour cent de gris, toutes deux rendent l’arrière-plan intact.', 'Au-dessus de la couture, elles se séparent : à une couleur supérieure blanche, la spécification atterrit sur sa courbe auxiliaire — la racine carrée de l’arrière-plan sur la plus grande partie de la plage — tandis que Pegtop atterrit sur un moins le complément de l’arrière-plan au carré, plus clair dans les hautes lumières.', 'Sur les images de démonstration de cet épisode, les deux formes ne diffèrent jamais de plus de onze pour cent de l’échelle et s’écartent en moyenne de moins d’un pour cent — un petit écart, et un écart visible dans les tons clairs.'], ['Photoshop, le programme qui a rendu ce mode célèbre, n’a jamais publié sa formule, et une rétro-ingénierie soigneuse constate qu’elle ne correspond exactement à aucune des deux réponses publiées.', 'Les ajustements les plus proches sont des variantes de style gamma, et les mesures signalent une discontinuité de pente à la couture, là où la couleur supérieure traverse cinquante pour cent.', 'Soft light est séparable, chaque canal calculé seul, et Photoshop le garde hors du travail en trente-deux bits : sa liste trente-deux bits va de normal et dissolve, par multiply et lighten, jusqu’à difference, hue, saturation, color et luminosity, et soft light n’y figure pas.', 'Pour le HDR, les deux formes publiées sont soudées à partir de pièces de l’ancienne plage — une racine carrée, un cubique, un terme au carré — et si l’arithmétique calcule encore au-delà de un, la soudure douce qu’elles décrivent a été conçue à l’intérieur de zéro à un.', 'Le même fichier peut donc s’afficher légèrement différemment dans un navigateur, dans GIMP et dans Photoshop : soft light est une ressemblance de famille, pas une fonction.', 'Hard Light.']]
ES = [['Overlay soldaba multiply a screen y dejaba que el fondo tuviera la llave; soft light conserva la forma de esa soldadura y la suaviza: el toque más gentil de este atlas.', 'Donde el color superior está por debajo del cincuenta por ciento, el resultado se inclina más oscuro que el fondo, y donde está por encima del cincuenta por ciento, el resultado se inclina más claro.', 'Un color superior de cincuenta por ciento de gris es el elemento neutro, que devuelve el fondo intacto, exactamente como hacía con overlay.', 'Lo que soft light no tiene es una fórmula única: pregunta a tres autoridades qué calcula y obtienes tres respuestas diferentes.', 'Una especificación publica una respuesta, un rival más simple circula junto a ella, y el editor más famoso de todos nunca ha publicado la suya.'], ['La respuesta de la especificación vive en el documento de composición del W3C, heredada del estándar PDF, y esta soldadura está indexada por el color superior.', 'En cincuenta por ciento o por debajo, el resultado es el fondo menos uno menos dos veces el color superior, por el fondo, por uno menos el fondo.', 'Por encima del cincuenta por ciento, el resultado es el fondo más dos veces el color superior menos uno, por un valor auxiliar menos el fondo.', 'Ese auxiliar es una curva del fondo solo: por debajo de un cuarto es una cúbica — dieciséis veces el fondo menos doce, por el fondo más cuatro, por el fondo — y por encima de un cuarto es la raíz cuadrada del fondo.', 'Las dos piezas se encuentran exactamente en un cuarto, donde ambas devuelven un medio, y con un color superior de cero toda la respuesta colapsa al fondo al cuadrado.'], ['El rival es la fórmula de Pegtop, llamada así por el sitio que la publicó: uno menos dos veces el color superior, por el fondo al cuadrado, más dos veces el color superior por el fondo.', 'Es una curva única y suave, sin costura y sin auxiliar, y es la forma que GIMP usa por defecto y que copian la mayoría de las bibliotecas de shaders.', 'Las dos respuestas publicadas coinciden en los anclajes: con un color superior de cero ambas dan el fondo al cuadrado, y con cincuenta por ciento de gris ambas devuelven el fondo intacto.', 'Por encima de la costura se separan: con un color superior blanco, la especificación aterriza en su curva auxiliar — la raíz cuadrada del fondo en la mayor parte del rango — mientras Pegtop aterriza en uno menos el complemento del fondo al cuadrado, más brillante en las luces.', 'En las propias imágenes de demostración de este episodio, las dos formas nunca difieren en más de once por ciento de la escala y promedian menos de un por ciento de distancia: una brecha pequeña, y visible en los tonos brillantes.'], ['Photoshop, el programa que hizo famoso este modo, nunca ha publicado su fórmula, y una cuidadosa ingeniería inversa encuentra que no coincide exactamente con ninguna de las dos respuestas publicadas.', 'Los ajustes más cercanos son variantes de estilo gamma, y las mediciones reportan una discontinuidad de pendiente en la costura, donde el color superior cruza el cincuenta por ciento.', 'Soft light es separable, cada canal calculado por su cuenta, y Photoshop lo mantiene fuera del trabajo de treinta y dos bits: su lista de treinta y dos bits va de normal y dissolve, pasando por multiply y lighten, hasta difference, hue, saturation, color y luminosity, y soft light no está en ella.', 'Para HDR, ambas formas publicadas están soldadas con piezas del rango antiguo — una raíz cuadrada, una cúbica, un término al cuadrado — y aunque la aritmética sigue calculando más allá de uno, la soldadura gentil que describen fue diseñada dentro de cero a uno.', 'Así, el mismo archivo puede verse ligeramente distinto en un navegador, en GIMP y en Photoshop: soft light es un parecido de familia, no una función.', 'Hard Light.']]
IT = [['Overlay saldava multiply a screen e lasciava che lo sfondo tenesse la chiave; soft light conserva la forma di quella saldatura e la ammorbidisce — il tocco più gentile di questo atlante.', 'Dove il colore superiore è sotto il cinquanta per cento, il risultato pende più scuro dello sfondo, e dove è sopra il cinquanta per cento, il risultato pende più chiaro.', 'Un colore superiore di cinquanta per cento di grigio è l’elemento neutro, che restituisce lo sfondo intatto, esattamente come faceva per overlay.', 'Ciò che soft light non ha è una formula unica: chiedi a tre autorità che cosa calcola e ottieni tre risposte diverse.', 'Una specifica pubblica una risposta, un rivale più semplice circola accanto a essa, e l’editor più famoso di tutti non ha mai pubblicato la sua.'], ['La risposta della specifica vive nel documento di composizione del W3C, ereditata dallo standard PDF, e questa saldatura è indicizzata sul colore superiore.', 'Al cinquanta per cento o sotto, il risultato è lo sfondo meno uno meno due volte il colore superiore, per lo sfondo, per uno meno lo sfondo.', 'Sopra il cinquanta per cento, il risultato è lo sfondo più due volte il colore superiore meno uno, per un valore ausiliario meno lo sfondo.', 'Quell’ausiliario è una curva del solo sfondo: sotto un quarto è una cubica — sedici volte lo sfondo meno dodici, per lo sfondo più quattro, per lo sfondo — e sopra un quarto è la radice quadrata dello sfondo.', 'I due pezzi si incontrano esattamente a un quarto, dove entrambi restituiscono un mezzo, e con un colore superiore di zero l’intera risposta collassa sullo sfondo al quadrato.'], ['Il rivale è la formula di Pegtop, chiamata così dal sito che l’ha pubblicata: uno meno due volte il colore superiore, per lo sfondo al quadrato, più due volte il colore superiore per lo sfondo.', 'È una curva unica e liscia, senza cucitura e senza ausiliario, ed è la forma che GIMP usa per impostazione predefinita e che la maggior parte delle librerie di shader copia.', 'Le due risposte pubblicate concordano agli ancoraggi: con un colore superiore di zero entrambe danno lo sfondo al quadrato, e con cinquanta per cento di grigio entrambe restituiscono lo sfondo intatto.', 'Sopra la cucitura si separano: con un colore superiore bianco, la specifica atterra sulla sua curva ausiliaria — la radice quadrata dello sfondo sulla maggior parte dell’intervallo — mentre Pegtop atterra su uno meno il complemento dello sfondo al quadrato, più chiaro nelle alte luci.', 'Sulle immagini di dimostrazione di questo stesso episodio, le due forme non differiscono mai di più di undici per cento della scala e distano in media meno di un per cento — un piccolo divario, e un divario visibile nei toni chiari.'], ['Photoshop, il programma che ha reso famoso questo modo, non ha mai pubblicato la sua formula, e un’attenta ingegneria inversa trova che non corrisponde esattamente a nessuna delle due risposte pubblicate.', 'Gli adattamenti più vicini sono varianti in stile gamma, e le misurazioni riportano una discontinuità di pendenza alla cucitura, dove il colore superiore attraversa il cinquanta per cento.', 'Soft light è separabile, ogni canale calcolato da solo, e Photoshop lo tiene fuori dal lavoro a trentadue bit: il suo elenco a trentadue bit va da normal e dissolve, passando per multiply e lighten, fino a difference, hue, saturation, color e luminosity, e soft light non c’è.', 'Per l’HDR, entrambe le forme pubblicate sono saldate da pezzi del vecchio intervallo — una radice quadrata, una cubica, un termine al quadrato — e sebbene l’aritmetica calcoli ancora oltre uno, la saldatura gentile che descrivono è stata progettata dentro da zero a uno.', 'Lo stesso file può quindi apparire leggermente diverso in un browser, in GIMP e in Photoshop: soft light è una somiglianza di famiglia, non una funzione.', 'Hard Light.']]
PT_BR = [['Overlay soldava multiply ao screen e deixava o fundo ficar com a chave; soft light mantém a forma dessa solda e a suaviza — o toque mais gentil deste atlas.', 'Onde a cor superior está abaixo de cinquenta por cento, o resultado pende mais escuro que o fundo, e onde está acima de cinquenta por cento, o resultado pende mais claro.', 'Uma cor superior de cinquenta por cento de cinza é o elemento neutro, que devolve o fundo intacto, exatamente como fazia com o overlay.', 'O que soft light não tem é uma fórmula única: pergunte a três autoridades o que ele calcula e você recebe três respostas diferentes.', 'Uma especificação publica uma resposta, um rival mais simples circula ao lado dela, e o editor mais famoso de todos nunca publicou a sua.'], ['A resposta da especificação vive no documento de composição do W3C, herdada do padrão PDF, e esta solda é indexada pela cor superior.', 'Em cinquenta por cento ou abaixo, o resultado é o fundo menos um menos duas vezes a cor superior, vezes o fundo, vezes um menos o fundo.', 'Acima de cinquenta por cento, o resultado é o fundo mais duas vezes a cor superior menos um, vezes um valor auxiliar menos o fundo.', 'Esse auxiliar é uma curva só do fundo: abaixo de um quarto, é uma cúbica — dezesseis vezes o fundo menos doze, vezes o fundo mais quatro, vezes o fundo — e acima de um quarto, é a raiz quadrada do fundo.', 'As duas peças se encontram exatamente em um quarto, onde as duas devolvem um meio, e com uma cor superior de zero a resposta inteira colapsa para o fundo ao quadrado.'], ['O rival é a fórmula de Pegtop, batizada com o nome do site que a publicou: um menos duas vezes a cor superior, vezes o fundo ao quadrado, mais duas vezes a cor superior vezes o fundo.', 'É uma curva única e suave, sem costura e sem auxiliar, e é a forma que o GIMP usa por padrão e que a maioria das bibliotecas de shaders copia.', 'As duas respostas publicadas concordam nas âncoras: com uma cor superior de zero, as duas dão o fundo ao quadrado, e com cinquenta por cento de cinza, as duas devolvem o fundo intacto.', 'Acima da costura, elas se separam: com uma cor superior branca, a especificação pousa em sua curva auxiliar — a raiz quadrada do fundo na maior parte da faixa — enquanto o Pegtop pousa em um menos o complemento do fundo ao quadrado, mais brilhante nos realces.', 'Nas próprias imagens de demonstração deste episódio, as duas formas nunca diferem em mais de onze por cento da escala e ficam, em média, a menos de um por cento de distância — uma diferença pequena, e visível nos tons claros.'], ['O Photoshop, o programa que tornou este modo famoso, nunca publicou sua fórmula, e uma engenharia reversa cuidadosa constata que ela não corresponde exatamente a nenhuma das duas respostas publicadas.', 'Os ajustes mais próximos são variantes em estilo gama, e as medições relatam uma descontinuidade de inclinação na costura, onde a cor superior cruza cinquenta por cento.', 'Soft light é separável, cada canal calculado sozinho, e o Photoshop o mantém fora do trabalho de trinta e dois bits: sua lista de trinta e dois bits vai de normal e dissolve, passando por multiply e lighten, até difference, hue, saturation, color e luminosity, e o soft light não está nela.', 'Para o HDR, as duas formas publicadas são soldadas a partir de peças da faixa antiga — uma raiz quadrada, uma cúbica, um termo ao quadrado — e, embora a aritmética ainda calcule além de um, a solda gentil que elas descrevem foi projetada dentro de zero a um.', 'Assim, o mesmo arquivo pode aparecer ligeiramente diferente em um navegador, no GIMP e no Photoshop: soft light é uma semelhança de família, não uma função.', 'Hard Light.']]
PT_PT = [['Overlay soldava multiply a screen e deixava o fundo ficar com a chave; soft light mantém a forma dessa solda e suaviza-a — o toque mais suave deste atlas.', 'Onde a cor superior está abaixo de cinquenta por cento, o resultado pende mais escuro do que o fundo, e onde está acima de cinquenta por cento, o resultado pende mais claro.', 'Uma cor superior de cinquenta por cento de cinzento é o elemento neutro, que devolve o fundo intacto, exactamente como fazia com o overlay.', 'Aquilo que soft light não tem é uma fórmula única: pergunte-se a três autoridades o que ele calcula e obtêm-se três respostas diferentes.', 'Uma especificação publica uma resposta, um rival mais simples circula ao lado dela, e o editor mais famoso de todos nunca publicou a sua.'], ['A resposta da especificação vive no documento de composição do W3C, herdada da norma PDF, e esta solda é indexada à cor superior.', 'Em cinquenta por cento ou abaixo, o resultado é dado pelo fundo menos um menos duas vezes a cor superior, vezes o fundo, vezes um menos o fundo.', 'Acima de cinquenta por cento, o resultado é dado pelo fundo mais duas vezes a cor superior menos um, vezes um valor auxiliar menos o fundo.', 'Esse auxiliar é uma curva apenas do fundo: abaixo de um quarto, é uma cúbica — dezasseis vezes o fundo menos doze, vezes o fundo mais quatro, vezes o fundo — e acima de um quarto, é a raiz quadrada do fundo.', 'As duas peças encontram-se exactamente num quarto, onde ambas devolvem um meio, e com uma cor superior de zero a resposta inteira colapsa para o fundo ao quadrado.'], ['O rival é a fórmula de Pegtop, baptizada com o nome do sítio que a publicou: um menos duas vezes a cor superior, vezes o fundo ao quadrado, mais duas vezes a cor superior vezes o fundo.', 'É uma curva única e suave, sem costura e sem auxiliar, e é a forma que o GIMP utiliza por omissão e que a maioria das bibliotecas de shaders copia.', 'As duas respostas publicadas concordam nas âncoras: com uma cor superior de zero, ambas dão o fundo ao quadrado, e com cinquenta por cento de cinzento, ambas devolvem o fundo intacto.', 'Acima da costura, separam-se: com uma cor superior branca, a especificação aterra na sua curva auxiliar — a raiz quadrada do fundo na maior parte da gama — enquanto o Pegtop aterra em um menos o complemento do fundo ao quadrado, mais brilhante nos realces.', 'Nas próprias imagens de demonstração deste episódio, as duas formas nunca diferem em mais de onze por cento da escala e distam, em média, menos de um por cento — uma diferença pequena, e visível nos tons claros.'], ['O Photoshop, o programa que tornou este modo famoso, nunca publicou a sua fórmula, e uma engenharia reversa cuidadosa constata que ela não corresponde exactamente a nenhuma das duas respostas publicadas.', 'Os ajustes mais próximos são variantes em estilo gama, e as medições relatam uma descontinuidade de declive na costura, onde a cor superior cruza cinquenta por cento.', 'Soft light é separável, cada canal calculado sozinho, e o Photoshop mantém-no fora do trabalho de trinta e dois bits: a sua lista de trinta e dois bits vai de normal e dissolve, passando por multiply e lighten, até difference, hue, saturation, color e luminosity, e o soft light não consta dela.', 'Para o HDR, as duas formas publicadas são soldadas a partir de peças da gama antiga — uma raiz quadrada, uma cúbica, um termo ao quadrado — e, embora a aritmética ainda calcule além de um, a solda suave que descrevem foi projectada dentro de zero a um.', 'Assim, o mesmo ficheiro pode surgir ligeiramente diferente num navegador, no GIMP e no Photoshop: soft light é uma semelhança de família, não uma função.', 'Hard Light.']]
ZH = [['Overlay 把 multiply 与 screen 焊接起来，并让背景握有钥匙；soft light 保留那道焊缝的形状并把它柔化——是这个图集里最温柔的触感。', '当顶层颜色低于百分之五十时，结果比背景偏暗；当顶层颜色高于百分之五十时，结果偏亮。', '百分之五十灰的顶层颜色是中性元素，它把背景原封不动地交还，正如它对 overlay 所做的那样。', 'Soft light 所没有的是一条唯一的公式：问三家权威它计算什么，你会得到三个不同的答案。', '一家规范公布了一个答案，一个更简单的挑战者在它旁边流传，而最著名的编辑器从未公布过它自己的答案。'], ['规范的答案载于 W3C 的合成文档，继承自 PDF 标准，而这道焊缝以顶层颜色为索引。', '在百分之五十或以下时，结果是背景减去（一减顶层颜色的两倍）乘以背景、再乘以（一减背景）。', '在百分之五十以上时，结果是背景加上（顶层颜色的两倍减一）乘以（一个辅助值减背景）。', '那个辅助量是只由背景决定的曲线：在四分之一以下，它是一个三次式——十六乘背景减十二，再乘背景加四，再乘背景；在四分之一以上，它是背景的平方根。', '两段恰好在四分之一处相遇，在那里两者都返回二分之一；当顶层颜色为零时，整个答案塌缩为背景的平方。'], ['挑战者是 Pegtop 公式，以发表它的网站命名：一减顶层颜色的两倍，乘以背景的平方，加上顶层颜色的两倍乘以背景。', '它是一条单一而平滑的曲线，没有焊缝，也没有辅助量，它是 GIMP 默认使用的形式，也是大多数着色器库所抄袭的形式。', '两个已公布的答案在锚点上一致：当顶层颜色为零时，两者都给出背景的平方；当顶层颜色为百分之五十灰时，两者都把背景原封不动地交还。', '在焊缝之上它们分道扬镳：当顶层颜色为白色时，规范落在它的辅助曲线上——在大部分范围内是背景的平方根——而 Pegtop 落在一减背景补数的平方上，在高光处更亮。', '在本集自己的演示图像上，两种形式之差从不超过整个量程的百分之十一，平均相差不到百分之一——差距很小，但在明亮色调中看得见。'], ['Photoshop，让这个模式出名的程序，从未公布过它的公式，而细致的逆向工程发现，它与两个已公布的答案都不完全吻合。', '最接近的拟合是伽马风格的变体，测量报告指出在焊缝处存在斜率不连续，也就是顶层颜色穿过百分之五十的地方。', 'Soft light 是可分离的，每个通道都独自计算，而 Photoshop 把它排除在三十二位工作之外：它的三十二位列表从 normal 和 dissolve 经 multiply 和 lighten 到 difference、hue、saturation、color 和 luminosity，而 soft light 不在其中。', '对于 HDR，两个已公布的形式都是由旧范围的部件焊接而成的——一个平方根、一个三次式、一个平方项——尽管算术在超过一之后仍能计算，它们所描述的温柔焊缝是在零到一之内设计的。', '所以同一个文件在浏览器中、在 GIMP 中和在 Photoshop 中渲染出来可以略有不同：soft light 是一种家族相似，而不是一个函数。', 'Hard Light。']]
PA = [['Overlay ਨੇ multiply ਨੂੰ screen ਨਾਲ ਵੇਲਡ ਕੀਤਾ ਅਤੇ ਕੁੰਜੀ ਬੈਕਡ੍ਰੌਪ ਕੋਲ ਰਹਿਣ ਦਿੱਤੀ; soft light ਉਸ ਵੇਲਡ ਦੀ ਸ਼ਕਲ ਰੱਖਦਾ ਹੈ ਅਤੇ ਇਸ ਨੂੰ ਨਰਮ ਕਰਦਾ ਹੈ — ਇਸ ਐਟਲਸ ਦੀ ਸਭ ਤੋਂ ਕੋਮਲ ਛੋਹ।', 'ਜਿੱਥੇ ਉੱਪਰਲਾ ਰੰਗ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਹੇਠਾਂ ਹੈ, ਨਤੀਜਾ ਬੈਕਡ੍ਰੌਪ ਨਾਲੋਂ ਗੂੜ੍ਹਾ ਝੁਕਦਾ ਹੈ, ਅਤੇ ਜਿੱਥੇ ਉਹ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਉੱਪਰ ਹੈ, ਨਤੀਜਾ ਹਲਕਾ ਝੁਕਦਾ ਹੈ।', 'ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਦਾ ਉੱਪਰਲਾ ਰੰਗ ਨਿਰਪੱਖ ਤੱਤ ਹੈ, ਜੋ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਅਛੂਤਾ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਬਿਲਕੁਲ ਜਿਵੇਂ ਉਹ overlay ਲਈ ਕਰਦਾ ਸੀ।', 'Soft light ਕੋਲ ਜੋ ਨਹੀਂ ਹੈ ਉਹ ਹੈ ਇੱਕੋ ਇੱਕ ਫ਼ਾਰਮੂਲਾ: ਤਿੰਨ ਅਧਿਕਾਰੀਆਂ ਨੂੰ ਪੁੱਛੋ ਕਿ ਇਹ ਕੀ ਗਿਣਦਾ ਹੈ ਅਤੇ ਤੁਹਾਨੂੰ ਤਿੰਨ ਵੱਖਰੇ ਜਵਾਬ ਮਿਲਦੇ ਹਨ।', 'ਇੱਕ ਵਿਸ਼ੇਸ਼ਤਾ ਇੱਕ ਜਵਾਬ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਦੀ ਹੈ, ਇੱਕ ਸਰਲ ਚੁਣੌਤੀ ਦੇਣ ਵਾਲਾ ਇਸ ਦੇ ਨਾਲ ਘੁੰਮਦਾ ਹੈ, ਅਤੇ ਸਭ ਤੋਂ ਮਸ਼ਹੂਰ ਸੰਪਾਦਕ ਨੇ ਕਦੇ ਆਪਣਾ ਜਵਾਬ ਪ੍ਰਕਾਸ਼ਿਤ ਨਹੀਂ ਕੀਤਾ।'], ['ਵਿਸ਼ੇਸ਼ਤਾ ਦਾ ਜਵਾਬ W3C ਦੇ ਕੰਪੋਜ਼ਿਟਿੰਗ ਦਸਤਾਵੇਜ਼ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ, PDF ਮਿਆਰ ਤੋਂ ਵਿਰਾਸਤ ਵਿੱਚ ਮਿਲਿਆ, ਅਤੇ ਇਹ ਵੇਲਡ ਉੱਪਰਲੇ ਰੰਗ ਤੇ ਕੁੰਜੀਬੱਧ ਹੈ।', 'ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੇ ਜਾਂ ਹੇਠਾਂ, ਨਤੀਜਾ ਹੈ ਬੈਕਡ੍ਰੌਪ ਘਟਾਓ ਇੱਕ ਘਟਾਓ ਦੋ ਗੁਣਾ ਉੱਪਰਲਾ ਰੰਗ, ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ, ਗੁਣਾ ਇੱਕ ਘਟਾਓ ਬੈਕਡ੍ਰੌਪ।', 'ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਉੱਪਰ, ਨਤੀਜਾ ਹੈ ਬੈਕਡ੍ਰੌਪ ਜੋੜ ਦੋ ਗੁਣਾ ਉੱਪਰਲਾ ਰੰਗ ਘਟਾਓ ਇੱਕ, ਗੁਣਾ ਇੱਕ ਸਹਾਇਕ ਮੁੱਲ ਘਟਾਓ ਬੈਕਡ੍ਰੌਪ।', 'ਉਹ ਸਹਾਇਕ ਇਕੱਲੇ ਬੈਕਡ੍ਰੌਪ ਦੀ ਇੱਕ ਵਕਰ ਹੈ: ਇੱਕ ਚੌਥਾਈ ਤੋਂ ਹੇਠਾਂ ਇਹ ਇੱਕ ਘਣ ਹੈ — ਸੋਲਾਂ ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ ਘਟਾਓ ਬਾਰਾਂ, ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ ਜੋੜ ਚਾਰ, ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ — ਅਤੇ ਇੱਕ ਚੌਥਾਈ ਤੋਂ ਉੱਪਰ ਇਹ ਬੈਕਡ੍ਰੌਪ ਦਾ ਵਰਗਮੂਲ ਹੈ।', 'ਦੋਵੇਂ ਟੁਕੜੇ ਬਿਲਕੁਲ ਇੱਕ ਚੌਥਾਈ ਤੇ ਮਿਲਦੇ ਹਨ, ਜਿੱਥੇ ਦੋਵੇਂ ਅੱਧਾ ਵਾਪਸ ਕਰਦੇ ਹਨ, ਅਤੇ ਜ਼ੀਰੋ ਦੇ ਉੱਪਰਲੇ ਰੰਗ ਤੇ ਸਾਰਾ ਜਵਾਬ ਬੈਕਡ੍ਰੌਪ ਦੇ ਵਰਗ ਤੇ ਢਹਿ ਜਾਂਦਾ ਹੈ।'], ['ਚੁਣੌਤੀ ਦੇਣ ਵਾਲਾ Pegtop ਫ਼ਾਰਮੂਲਾ ਹੈ, ਜਿਸ ਦਾ ਨਾਮ ਉਸ ਸਾਈਟ ਤੇ ਰੱਖਿਆ ਗਿਆ ਹੈ ਜਿਸ ਨੇ ਇਸ ਨੂੰ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ: ਇੱਕ ਘਟਾਓ ਦੋ ਗੁਣਾ ਉੱਪਰਲਾ ਰੰਗ, ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ ਦਾ ਵਰਗ, ਜੋੜ ਦੋ ਗੁਣਾ ਉੱਪਰਲਾ ਰੰਗ ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ।', 'ਇਹ ਇੱਕੋ ਇੱਕ ਨਿਰਵਿਘਨ ਵਕਰ ਹੈ, ਬਿਨਾਂ ਸੀਮ ਅਤੇ ਬਿਨਾਂ ਸਹਾਇਕ ਦੇ, ਅਤੇ ਇਹ ਉਹ ਰੂਪ ਹੈ ਜੋ GIMP ਮੂਲ ਰੂਪ ਵਿੱਚ ਵਰਤਦਾ ਹੈ ਅਤੇ ਜਿਸ ਦੀ ਨਕਲ ਜ਼ਿਆਦਾਤਰ ਸ਼ੇਡਰ ਲਾਇਬ੍ਰੇਰੀਆਂ ਕਰਦੀਆਂ ਹਨ।', 'ਦੋਵੇਂ ਪ੍ਰਕਾਸ਼ਿਤ ਜਵਾਬ ਐਂਕਰਾਂ ਤੇ ਸਹਿਮਤ ਹਨ: ਜ਼ੀਰੋ ਦੇ ਉੱਪਰਲੇ ਰੰਗ ਤੇ ਦੋਵੇਂ ਬੈਕਡ੍ਰੌਪ ਦਾ ਵਰਗ ਦਿੰਦੇ ਹਨ, ਅਤੇ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਤੇ ਦੋਵੇਂ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਅਛੂਤਾ ਵਾਪਸ ਕਰਦੇ ਹਨ।', 'ਸੀਮ ਤੋਂ ਉੱਪਰ ਉਹ ਵੱਖ ਹੋ ਜਾਂਦੇ ਹਨ: ਚਿੱਟੇ ਉੱਪਰਲੇ ਰੰਗ ਤੇ ਵਿਸ਼ੇਸ਼ਤਾ ਆਪਣੀ ਸਹਾਇਕ ਵਕਰ ਤੇ ਉਤਰਦੀ ਹੈ — ਜ਼ਿਆਦਾਤਰ ਰੇਂਜ ਵਿੱਚ ਬੈਕਡ੍ਰੌਪ ਦਾ ਵਰਗਮੂਲ — ਜਦਕਿ Pegtop ਇੱਕ ਘਟਾਓ ਬੈਕਡ੍ਰੌਪ ਦੇ ਪੂਰਕ ਦੇ ਵਰਗ ਤੇ ਉਤਰਦਾ ਹੈ, ਹਾਈਲਾਈਟਾਂ ਵਿੱਚ ਚਮਕਦਾਰ।', 'ਇਸ ਐਪੀਸੋਡ ਦੀਆਂ ਆਪਣੀਆਂ ਡੈਮੋ ਤਸਵੀਰਾਂ ਤੇ, ਦੋਵੇਂ ਰੂਪ ਕਦੇ ਵੀ ਸਕੇਲ ਦੇ ਗਿਆਰਾਂ ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਵੱਧ ਨਹੀਂ ਵੱਖਰੇ ਹੁੰਦੇ ਅਤੇ ਔਸਤਨ ਇੱਕ ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਘੱਟ ਦੂਰ ਹੁੰਦੇ ਹਨ — ਇੱਕ ਛੋਟਾ ਫ਼ਰਕ, ਅਤੇ ਚਮਕਦਾਰ ਟੋਨਾਂ ਵਿੱਚ ਦਿਖਾਈ ਦੇਣ ਵਾਲਾ।'], ['Photoshop, ਉਹ ਪ੍ਰੋਗਰਾਮ ਜਿਸ ਨੇ ਇਸ ਮੋਡ ਨੂੰ ਮਸ਼ਹੂਰ ਕੀਤਾ, ਨੇ ਕਦੇ ਆਪਣਾ ਫ਼ਾਰਮੂਲਾ ਪ੍ਰਕਾਸ਼ਿਤ ਨਹੀਂ ਕੀਤਾ, ਅਤੇ ਸਾਵਧਾਨ ਰਿਵਰਸ ਇੰਜੀਨੀਅਰਿੰਗ ਪਾਉਂਦੀ ਹੈ ਕਿ ਇਹ ਦੋਵਾਂ ਪ੍ਰਕਾਸ਼ਿਤ ਜਵਾਬਾਂ ਨਾਲ ਬਿਲਕੁਲ ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ।', 'ਸਭ ਤੋਂ ਨੇੜਲੇ ਫਿੱਟ ਗਾਮਾ-ਸ਼ੈਲੀ ਦੇ ਰੂਪ ਹਨ, ਅਤੇ ਮਾਪ ਸੀਮ ਤੇ ਢਲਾਨ ਦੀ ਅਨਿਰੰਤਰਤਾ ਦੀ ਰਿਪੋਰਟ ਕਰਦੇ ਹਨ, ਜਿੱਥੇ ਉੱਪਰਲਾ ਰੰਗ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਨੂੰ ਪਾਰ ਕਰਦਾ ਹੈ।', 'Soft light ਵੱਖਰਾ ਹੋਣ ਯੋਗ ਹੈ, ਹਰ ਚੈਨਲ ਆਪਣੇ ਆਪ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ Photoshop ਇਸ ਨੂੰ ਬੱਤੀ-ਬਿਟ ਕੰਮ ਤੋਂ ਬਾਹਰ ਰੱਖਦਾ ਹੈ: ਇਸ ਦੀ ਬੱਤੀ-ਬਿਟ ਸੂਚੀ normal ਅਤੇ dissolve ਤੋਂ multiply ਅਤੇ lighten ਰਾਹੀਂ difference, hue, saturation, color ਅਤੇ luminosity ਤੱਕ ਜਾਂਦੀ ਹੈ, ਅਤੇ soft light ਇਸ ਵਿੱਚ ਨਹੀਂ ਹੈ।', 'HDR ਲਈ, ਦੋਵੇਂ ਪ੍ਰਕਾਸ਼ਿਤ ਰੂਪ ਪੁਰਾਣੀ ਰੇਂਜ ਦੇ ਟੁਕੜਿਆਂ ਤੋਂ ਵੇਲਡ ਕੀਤੇ ਗਏ ਹਨ — ਇੱਕ ਵਰਗਮੂਲ, ਇੱਕ ਘਣ, ਇੱਕ ਵਰਗ ਪਦ — ਅਤੇ ਭਾਵੇਂ ਅੰਕਗਣਿਤ ਇੱਕ ਤੋਂ ਪਾਰ ਵੀ ਗਿਣਦਾ ਰਹਿੰਦਾ ਹੈ, ਉਹ ਕੋਮਲ ਵੇਲਡ ਜਿਸ ਦਾ ਉਹ ਵਰਣਨ ਕਰਦੇ ਹਨ ਜ਼ੀਰੋ ਤੋਂ ਇੱਕ ਦੇ ਅੰਦਰ ਤਿਆਰ ਕੀਤੀ ਗਈ ਸੀ।', 'ਸੋ ਉਹੀ ਫ਼ਾਈਲ ਇੱਕ ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ, GIMP ਵਿੱਚ ਅਤੇ Photoshop ਵਿੱਚ ਥੋੜ੍ਹੀ ਵੱਖਰੀ ਦਿਖ ਸਕਦੀ ਹੈ: soft light ਇੱਕ ਪਰਿਵਾਰਕ ਸਮਾਨਤਾ ਹੈ, ਕੋਈ ਫੰਕਸ਼ਨ ਨਹੀਂ।', 'Hard Light।']]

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
        with open(os.path.join(SUBS, f"soft-light.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "soft-light.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'One Name, Three Answers', 2: "The Specification's Answer", 3: 'The Challenger, Measured', 4: 'A Family Resemblance, Not a Function'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Soft Light? ({NAMES[lang]})",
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
