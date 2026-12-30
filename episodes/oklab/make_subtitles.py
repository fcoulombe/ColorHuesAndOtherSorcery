"""Subtitles for the OKLab episode — What is OKLab? (Ep122)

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

Outputs: subtitles/oklab.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/oklab.en.studio.srt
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





FR = [["CIELAB, il y a deux épisodes, a courbé XYZ jusqu'à ce que la distance corresponde à l'œil — et dans les bleus, il se courbe encore dans le mauvais sens.", 'Pendant des décennies, la réponse à un espace de couleur imparfait était un autre comité et une autre norme.', 'OKLab a pris une autre route.', 'En décembre 2020, Björn Ottosson — un programmeur graphique, pas un comité — a publié un espace de couleur complet dans un seul article de blog : A Perceptual Color Space for Image Processing.', 'Aucune norme, aucun groupe de travail, aucun vote.', "Il s'est répandu comme se répand le bon code : les gens l'ont essayé, mesuré, et gardé.", "Cet épisode raconte ce qu'il a construit, et pourquoi ça marche."], ['Commencez par le sRGB linéaire — les valeurs de lumière elles-mêmes, avant tout encodage gamma.', "Une matrice, M1, transforme ces trois nombres en LMS : les réponses des trois types de cônes de l'œil, longs, moyens et courts.", 'Vient ensuite la courbure que vous connaissez déjà de CIELAB : une racine cubique — mais une racine cubique signée.', 'Les couleurs hors gamut peuvent pousser une réponse de cône sous zéro, et une fonction puissance naïve répond « pas un nombre » ; la racine signée fait traverser le signe et survit.', 'Une deuxième matrice, M2, mélange les trois réponses courbées pour former les coordonnées elles-mêmes.', 'L est la clarté, de zéro à un.', "A est l'axe du vert au rouge, et b est l'axe du bleu au jaune.", "Deux matrices et une racine cubique — voilà toute la machine, et elle fonctionne à l'envers pour le même prix."], ['Pourquoi se donner ce mal, quand CIELAB existe déjà ?', 'À cause des bleus.', 'Maintenez une teinte fixe dans CIELAB et augmentez sa chroma, et un bleu glisse vers le violet — le défaut que Hung et Berns ont mesuré.', 'OKLab a été ajusté pour tuer exactement cela.', "Ottosson a réglé ses nombres par optimisation numérique, face à deux cibles : un comportement de clarté et de chroma tiré des données CAM16, et une linéarité de teinte tirée des travaux IPT — les mesures de teinte constante d'Ebner et Fairchild.", "La structure suit IPT elle aussi : un espace de cônes, une racine cubique, une matrice d'opposition.", 'Le gain est visible.', 'Les lignes de teinte constante restent droites, le bleu reste bleu, et les dégradés mélangés dans OKLab traversent le milieu de façon régulière, au lieu de plonger dans la boue.'], ["Un espace construit pour le traitement d'images doit s'attendre à être utilisé, et celui-ci l'est.", 'Dégradés, mélanges, redimensionnements, choix et mélanges de couleurs — partout où le code pousse des pixels, des pas réguliers gardent honnêtes les couleurs intermédiaires.', "Le web l'a adopté sans détour : CSS Color 4 donne à chaque navigateur oklab et oklch comme fonctions natives, et les outils de design et les bibliothèques graphiques ont suivi depuis 2021.", "Et l'histoire a une deuxième moitié.", "Tout jusqu'ici est une boîte : une clarté, et deux axes d'opposition.", 'Faites-le tourner en coordonnées polaires — une chroma et un angle de teinte, au lieu de a et b — et vous obtenez son frère.', 'Ce frère, OKLCH, est le prochain.']]


ES = [['CIELAB, hace dos episodios, dobló XYZ hasta que la distancia coincidió con el ojo — y en los azules todavía se dobla en la dirección equivocada.', 'Durante décadas, la respuesta a un espacio de color defectuoso fue otro comité y otro estándar.', 'OKLab tomó un camino diferente.', 'En diciembre de 2020, Björn Ottosson —un programador de gráficos, no un comité— publicó un espacio de color completo en una sola entrada de blog: A Perceptual Color Space for Image Processing.', 'Sin estándar, sin grupo de trabajo, sin votación.', 'Se extendió como se extiende el buen código: la gente lo probó, lo midió y se lo quedó.', 'Este episodio trata de lo que construyó, y de por qué funciona.'], ['Empieza con el sRGB lineal —los valores de luz en sí, antes de cualquier codificación gamma.', 'Una matriz, M1, convierte esos tres números en LMS: las respuestas de los tres tipos de conos del ojo, largos, medianos y cortos.', 'Luego viene la curva que ya conoces de CIELAB: una raíz cúbica —pero una raíz cúbica con signo.', 'Los colores fuera de gama pueden empujar una respuesta de cono por debajo de cero, y una función de potencia ingenua responde que no es un número; la raíz con signo hace pasar el signo y sobrevive.', 'Una segunda matriz, M2, mezcla las tres respuestas curvadas en las propias coordenadas.', 'L es la luminosidad, de cero a uno.', 'A es el eje de verde a rojo, y b es el eje de azul a amarillo.', 'Dos matrices y una raíz cúbica —esa es toda la máquina, y funciona hacia atrás igual de barato.'], ['¿Para qué molestarse, si CIELAB ya existe?', 'Por los azules.', 'Mantén fijo un tono en CIELAB y eleva su croma, y un azul se desliza hacia el púrpura —el defecto que midieron Hung y Berns.', 'OKLab fue ajustado para matar exactamente eso.', 'Ottosson afinó sus números por optimización numérica, frente a dos objetivos: un comportamiento de luminosidad y croma extraído de datos CAM16, y una linealidad de tono extraída del trabajo IPT —las mediciones de tono constante de Ebner y Fairchild.', 'La estructura también sigue a IPT: un espacio de conos, una raíz cúbica, una matriz oponente.', 'El resultado es visible.', 'Las líneas de tono constante se mantienen rectas, el azul sigue siendo azul, y los degradados mezclados en OKLab cruzan el centro de manera uniforme, en lugar de hundirse en el barro.'], ['Un espacio construido para el procesamiento de imágenes debe esperar ser usado, y este lo es.', 'Degradados, mezclas, redimensionados, selección y mezcla de colores —dondequiera que el código empuje píxeles, los pasos uniformes mantienen honestos los colores intermedios.', 'La web lo adoptó sin rodeos: CSS Color 4 da a cada navegador oklab y oklch como funciones nativas, y las herramientas de diseño y las bibliotecas gráficas lo han seguido desde 2021.', 'Y la historia tiene una segunda mitad.', 'Todo hasta ahora es una caja: una luminosidad y dos ejes oponentes.', 'Gíralo a coordenadas polares —croma y un ángulo de tono, en lugar de a y b— y obtienes a su hermano.', 'Ese hermano, OKLCH, es el siguiente.']]


IT = [["CIELAB, due episodi fa, ha piegato XYZ finché la distanza non ha coinciso con l'occhio — e nei blu si piega ancora nella direzione sbagliata.", 'Per decenni, la risposta a uno spazio colore imperfetto è stata un altro comitato e un altro standard.', "OKLab ha preso un'altra strada.", 'Nel dicembre 2020, Björn Ottosson — un programmatore grafico, non un comitato — ha pubblicato uno spazio colore completo in un unico post di blog: A Perceptual Color Space for Image Processing.', 'Nessuno standard, nessun gruppo di lavoro, nessun voto.', 'Si è diffuso come si diffonde il buon codice: la gente lo ha provato, misurato e tenuto.', 'Questo episodio parla di ciò che ha costruito, e del perché funziona.'], ['Si parte dal sRGB lineare — i valori di luce in sé, prima di qualsiasi codifica gamma.', "Una matrice, M1, trasforma quei tre numeri in LMS: le risposte dei tre tipi di coni dell'occhio, lunghi, medi e corti.", 'Poi arriva la piega che conoscete già da CIELAB: una radice cubica — ma una radice cubica con segno.', 'I colori fuori gamut possono spingere una risposta di cono sotto zero, e una ingenua funzione potenza risponde che non è un numero; la radice con segno fa passare il segno e sopravvive.', 'Una seconda matrice, M2, mescola le tre risposte piegate nelle coordinate stesse.', 'L è la luminosità, da zero a uno.', "A è l'asse dal verde al rosso, e b è l'asse dal blu al giallo.", "Due matrici e una radice cubica — ecco tutta la macchina, e funziona all'indietro allo stesso prezzo."], ['Perché darsi questo disturbo, se CIELAB esiste già?', 'Per colpa dei blu.', 'Tieni fissa una tonalità in CIELAB e alzane la croma, e un blu scivola verso il viola — il difetto misurato da Hung e Berns.', 'OKLab è stato regolato per uccidere esattamente quello.', "Ottosson ha messo a punto i suoi numeri con l'ottimizzazione numerica, contro due obiettivi: un comportamento di luminosità e croma tratto dai dati CAM16, e una linearità di tonalità tratta dal lavoro IPT — le misure di tonalità costante di Ebner e Fairchild.", 'Anche la struttura segue IPT: uno spazio di coni, una radice cubica, una matrice opponente.', 'Il guadagno è visibile.', 'Le linee di tonalità costante restano dritte, il blu resta blu, e i gradienti mescolati in OKLab attraversano il centro in modo uniforme, invece di affondare nel fango.'], ["Uno spazio costruito per l'elaborazione delle immagini deve aspettarsi di essere usato, e questo lo è.", 'Gradienti, fusioni, ridimensionamenti, scelta e mescolanza dei colori — ovunque il codice spinga pixel, passi uniformi mantengono onesti i colori intermedi.', 'Il web lo ha adottato senza giri di parole: CSS Color 4 offre a ogni browser oklab e oklch come funzioni native, e gli strumenti di design e le librerie grafiche hanno seguito dal 2021.', 'E la storia ha una seconda metà.', 'Tutto finora è una scatola: una luminosità e due assi opponenti.', 'Ruotalo in coordinate polari — croma e un angolo di tonalità, invece di a e b — e ottieni suo fratello.', 'Quel fratello, OKLCH, è il prossimo.']]


PT_BR = [['O CIELAB, dois episódios atrás, dobrou o XYZ até a distância coincidir com o olho — e nos azuis ele ainda se dobra para o lado errado.', 'Por décadas, a resposta para um espaço de cor falho foi outro comitê e outro padrão.', 'O OKLab pegou um caminho diferente.', 'Em dezembro de 2020, Björn Ottosson — um programador de computação gráfica, não um comitê — publicou um espaço de cor completo em um único post de blog: A Perceptual Color Space for Image Processing.', 'Sem padrão, sem grupo de trabalho, sem votação.', 'Ele se espalhou como o bom código se espalha: as pessoas testaram, mediram e ficaram com ele.', 'Este episódio é sobre o que ele construiu, e por que funciona.'], ['Comece com o sRGB linear — os valores de luz em si, antes de qualquer codificação gama.', 'Uma matriz, M1, transforma esses três números em LMS: as respostas dos três tipos de cones do olho, longos, médios e curtos.', 'Depois vem a dobra que você já conhece do CIELAB: uma raiz cúbica — mas uma raiz cúbica com sinal.', 'Cores fora da gama podem empurrar uma resposta de cone para abaixo de zero, e uma função de potência ingênua responde que não é um número; a raiz com sinal carrega o sinal adiante e sobrevive.', 'Uma segunda matriz, M2, mistura as três respostas dobradas nas próprias coordenadas.', 'L é a luminosidade, de zero a um.', 'A é o eixo do verde ao vermelho, e b é o eixo do azul ao amarelo.', 'Duas matrizes e uma raiz cúbica — essa é a máquina inteira, e ela roda para trás pelo mesmo preço.'], ['Para que se dar ao trabalho, se o CIELAB já existe?', 'Por causa dos azuis.', 'Mantenha um matiz fixo no CIELAB e aumente o croma dele, e um azul desliza para o roxo — o defeito que Hung e Berns mediram.', 'O OKLab foi ajustado para matar exatamente isso.', 'Ottosson ajustou seus números por otimização numérica, contra dois alvos: um comportamento de luminosidade e croma tirado de dados CAM16, e uma linearidade de matiz tirada do trabalho IPT — as medições de matiz constante de Ebner e Fairchild.', 'A estrutura também segue o IPT: um espaço de cones, uma raiz cúbica, uma matriz oponente.', 'O ganho é visível.', 'Linhas de matiz constante ficam retas, o azul continua azul, e gradientes misturados no OKLab cruzam o meio de forma uniforme, em vez de afundar na lama.'], ['Um espaço feito para processamento de imagens deve esperar ser usado, e este é.', 'Gradientes, misturas, redimensionamentos, seleção e mistura de cores — em qualquer lugar onde o código empurre pixels, passos uniformes mantêm honestas as cores intermediárias.', 'A web o adotou de imediato: o CSS Color 4 dá a cada navegador oklab e oklch como funções nativas, e ferramentas de design e bibliotecas gráficas seguiram desde 2021.', 'E a história tem uma segunda metade.', 'Tudo até aqui é uma caixa: uma luminosidade e dois eixos oponentes.', 'Gire-o para coordenadas polares — croma e um ângulo de matiz, em vez de a e b — e você obtém o irmão dele.', 'Esse irmão, o OKLCH, é o próximo.']]


PT_PT = [['O CIELAB, há dois episódios, dobrou o XYZ até a distância coincidir com o olho — e nos azuis continua a dobrar-se para o lado errado.', 'Durante décadas, a resposta para um espaço de cor falho foi outro comité e outra norma.', 'O OKLab seguiu um caminho diferente.', 'Em dezembro de 2020, Björn Ottosson — um programador de computação gráfica, não um comité — publicou um espaço de cor completo num único artigo de blogue: A Perceptual Color Space for Image Processing.', 'Sem norma, sem grupo de trabalho, sem votação.', 'Espalhou-se como se espalha o bom código: as pessoas experimentaram-no, mediram-no e ficaram com ele.', 'Este episódio é sobre o que ele construiu, e por que razão funciona.'], ['Comece com o sRGB linear — os valores de luz em si, antes de qualquer codificação gama.', 'Uma matriz, M1, transforma esses três números em LMS: as respostas dos três tipos de cones do olho, longos, médios e curtos.', 'Depois vem a dobra que já conhece do CIELAB: uma raiz cúbica — mas uma raiz cúbica com sinal.', 'Cores fora da gama podem empurrar uma resposta de cone para abaixo de zero, e uma função de potência ingénua responde que não é um número; a raiz com sinal faz passar o sinal e sobrevive.', 'Uma segunda matriz, M2, mistura as três respostas dobradas nas próprias coordenadas.', 'L é a luminosidade, de zero a um.', 'A é o eixo do verde ao vermelho, e b é o eixo do azul ao amarelo.', 'Duas matrizes e uma raiz cúbica — é toda a máquina, e funciona ao contrário pelo mesmo custo.'], ['Para quê dar-se ao trabalho, se o CIELAB já existe?', 'Por causa dos azuis.', 'Mantenha um matiz fixo no CIELAB e aumente-lhe o croma, e um azul desliza para o roxo — o defeito que Hung e Berns mediram.', 'O OKLab foi ajustado para eliminar exatamente isso.', 'Ottosson afinou os seus números por otimização numérica, face a dois alvos: um comportamento de luminosidade e croma retirado de dados CAM16, e uma linearidade de matiz retirada do trabalho IPT — as medições de matiz constante de Ebner e Fairchild.', 'A estrutura também segue o IPT: um espaço de cones, uma raiz cúbica, uma matriz oponente.', 'O ganho é visível.', 'As linhas de matiz constante mantêm-se retas, o azul continua azul, e os gradientes misturados no OKLab cruzam o meio de forma uniforme, em vez de se afundarem na lama.'], ['Um espaço construído para processamento de imagem deve esperar ser usado, e este é.', 'Gradientes, misturas, redimensionamentos, seleção e mistura de cores — onde quer que o código empurre píxeis, passos uniformes mantêm honestas as cores intermédias.', 'A web adotou-o sem rodeios: o CSS Color 4 dá a cada navegador oklab e oklch como funções nativas, e as ferramentas de design e as bibliotecas gráficas seguiram-no desde 2021.', 'E a história tem uma segunda metade.', 'Tudo até aqui é uma caixa: uma luminosidade e dois eixos oponentes.', 'Rode-o para coordenadas polares — croma e um ângulo de matiz, em vez de a e b — e obtém o seu irmão.', 'Esse irmão, o OKLCH, é o próximo.']]


ZH = [['CIELAB,在两个剧集之前,把XYZ弯曲到距离与眼睛相匹配——但在蓝色区域,它仍然朝着错误的方向弯曲。', '几十年来,对有缺陷的色彩空间的回答,是另一个委员会和另一个标准。', 'OKLab走了一条不同的路。', '二零二零年十二月,Björn Ottosson——一位图形程序员,不是委员会——在一篇博客文章中发布了一个完整的色彩空间:《用于图像处理的感知色彩空间》。', '没有标准,没有工作组,没有投票。', '它像优秀代码一样传播开来:人们试用它、测量它,然后留下了它。', '本集讲的是他构建了什么,以及它为何有效。'], ['从线性sRGB开始——光值本身,在任何伽马编码之前。', '一个矩阵M1,把这三个数字变成LMS:眼睛三种视锥细胞的响应,长、中、短。', '然后是你在CIELAB中已经见过的弯曲:立方根——但这是一个带符号的立方根。', '超出色域的颜色可以把视锥响应推到零以下,而朴素的幂函数会回答不是一个数字;带符号的根让符号穿过去并存活下来。', '第二个矩阵M2,把三个弯曲后的响应混合成坐标本身。', 'L是明度,从零到一。', 'a是绿色到红色的轴,b是蓝色到黄色的轴。', '两个矩阵和一个立方根——这就是整台机器,而且它反向运行同样廉价。'], ['CIELAB已经存在了,何必费这个事?', '因为蓝色。', '在CIELAB中固定色调并提高其彩度,一个蓝色就会滑向紫色——这正是Hung和Berns测量到的缺陷。', 'OKLab的拟合正是为了消灭这一点。', 'Ottosson通过数值优化调整它的数字,针对两个目标:取自CAM16数据的明度和彩度行为,以及取自IPT工作的色调线性——Ebner和Fairchild的恒定色调测量。', '其结构也遵循IPT:一个视锥空间、一个立方根、一个对立矩阵。', '收益是看得见的。', '恒定色调的线条保持笔直,蓝色保持蓝色,在OKLab中混合的渐变均匀地穿过中间,而不是沉入泥泞。'], ['一个为图像处理而建的空间应该预料到自己会被使用,而这个空间确实被使用了。', '渐变、混合、缩放、挑选和混合颜色——在代码推动像素的任何地方,均匀的步长让中间颜色保持诚实。', '网络直接采用了它:CSS Color 4为每个浏览器提供了oklab和oklch作为原生函数,设计工具和图形库自2021年以来也紧随其后。', '而这个故事还有下半场。', '到目前为止的一切都是一个盒子:一个明度,加上两个对立轴。', '把它旋转到极坐标——用彩度和色调角,而不是a和b——你就得到了它的兄弟。', '那个兄弟,OKLCH,就是下一个。']]


PA = [['CIELAB, ਦੋ ਐਪੀਸੋਡ ਪਹਿਲਾਂ, XYZ ਨੂੰ ਉਦੋਂ ਤੱਕ ਮੋੜਿਆ ਜਦ ਤੱਕ ਦੂਰੀ ਅੱਖ ਨਾਲ ਮੇਲ ਨਹੀਂ ਖਾ ਗਈ — ਅਤੇ ਨੀਲਿਆਂ ਵਿੱਚ ਇਹ ਅਜੇ ਵੀ ਗਲਤ ਦਿਸ਼ਾ ਵਿੱਚ ਮੁੜਦਾ ਹੈ।', 'ਦਹਾਕਿਆਂ ਤੱਕ, ਇੱਕ ਨੁਕਸਦਾਰ ਰੰਗ ਸਪੇਸ ਦਾ ਜਵਾਬ ਇੱਕ ਹੋਰ ਕਮੇਟੀ ਅਤੇ ਇੱਕ ਹੋਰ ਮਿਆਰ ਸੀ।', 'OKLab ਨੇ ਇੱਕ ਵੱਖਰਾ ਰਾਹ ਲਿਆ।', 'ਦਸੰਬਰ 2020 ਵਿੱਚ, Björn Ottosson — ਇੱਕ ਗ੍ਰਾਫਿਕਸ ਪ੍ਰੋਗਰਾਮਰ, ਕੋਈ ਕਮੇਟੀ ਨਹੀਂ — ਨੇ ਇੱਕੋ ਬਲੌਗ ਪੋਸਟ ਵਿੱਚ ਇੱਕ ਪੂਰਾ ਰੰਗ ਸਪੇਸ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ: A Perceptual Color Space for Image Processing।', 'ਕੋਈ ਮਿਆਰ ਨਹੀਂ, ਕੋਈ ਕਾਰਜ ਸਮੂਹ ਨਹੀਂ, ਕੋਈ ਵੋਟ ਨਹੀਂ।', 'ਇਹ ਉਸੇ ਤਰ੍ਹਾਂ ਫੈਲਿਆ ਜਿਵੇਂ ਚੰਗਾ ਕੋਡ ਫੈਲਦਾ ਹੈ: ਲੋਕਾਂ ਨੇ ਇਸ ਨੂੰ ਅਜ਼ਮਾਇਆ, ਮਾਪਿਆ, ਅਤੇ ਰੱਖ ਲਿਆ।', 'ਇਹ ਐਪੀਸੋਡ ਇਸ ਬਾਰੇ ਹੈ ਕਿ ਉਸ ਨੇ ਕੀ ਬਣਾਇਆ, ਅਤੇ ਇਹ ਕਿਉਂ ਕੰਮ ਕਰਦਾ ਹੈ।'], ['ਲੀਨੀਅਰ sRGB ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ — ਰੋਸ਼ਨੀ ਦੇ ਮੁੱਲ ਖੁਦ, ਕਿਸੇ ਵੀ ਗਾਮਾ ਏਨਕੋਡਿੰਗ ਤੋਂ ਪਹਿਲਾਂ।', 'ਇੱਕ ਮੈਟਰਿਕਸ, M1, ਉਨ੍ਹਾਂ ਤਿੰਨ ਨੰਬਰਾਂ ਨੂੰ LMS ਵਿੱਚ ਬਦਲਦਾ ਹੈ: ਅੱਖ ਦੇ ਤਿੰਨ ਕੋਨ ਪ੍ਰਕਾਰਾਂ ਦੇ ਜਵਾਬ, ਲੰਬੇ, ਮੱਧਮ ਅਤੇ ਛੋਟੇ।', 'ਫਿਰ ਉਹ ਮੋੜ ਆਉਂਦਾ ਹੈ ਜੋ ਤੁਸੀਂ CIELAB ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਜਾਣਦੇ ਹੋ: ਇੱਕ ਘਣ ਮੂਲ — ਪਰ ਇੱਕ ਨਿਸ਼ਾਨ ਵਾਲਾ ਘਣ ਮੂਲ।', 'ਗੈਮਟ ਤੋਂ ਬਾਹਰ ਦੇ ਰੰਗ ਇੱਕ ਕੋਨ ਜਵਾਬ ਨੂੰ ਜ਼ੀਰੋ ਤੋਂ ਹੇਠਾਂ ਧੱਕ ਸਕਦੇ ਹਨ, ਅਤੇ ਇੱਕ ਭੋਲਾ ਪਾਵਰ ਫੰਕਸ਼ਨ ਜਵਾਬ ਦਿੰਦਾ ਹੈ ਕਿ ਇਹ ਕੋਈ ਨੰਬਰ ਨਹੀਂ; ਨਿਸ਼ਾਨ ਵਾਲਾ ਮੂਲ ਨਿਸ਼ਾਨ ਨੂੰ ਲੰਘਾ ਦਿੰਦਾ ਹੈ ਅਤੇ ਬਚ ਜਾਂਦਾ ਹੈ।', 'ਇੱਕ ਦੂਜਾ ਮੈਟਰਿਕਸ, M2, ਤਿੰਨਾਂ ਮੁੜੇ ਜਵਾਬਾਂ ਨੂੰ ਖੁਦ ਨਿਰਦੇਸ਼ ਅੰਕਾਂ ਵਿੱਚ ਮਿਲਾਉਂਦਾ ਹੈ।', 'L ਹਲਕਾਪਨ ਹੈ, ਜ਼ੀਰੋ ਤੋਂ ਇੱਕ ਤੱਕ।', 'A ਹਰੇ ਤੋਂ ਲਾਲ ਵਾਲਾ ਧੁਰਾ ਹੈ, ਅਤੇ b ਨੀਲੇ ਤੋਂ ਪੀਲੇ ਵਾਲਾ ਧੁਰਾ ਹੈ।', 'ਦੋ ਮੈਟਰਿਕਸ ਅਤੇ ਇੱਕ ਘਣ ਮੂਲ — ਇਹੀ ਪੂਰੀ ਮਸ਼ੀਨ ਹੈ, ਅਤੇ ਇਹ ਉਲਟਾ ਵੀ ਓਨੀ ਹੀ ਸਸਤੀ ਚੱਲਦੀ ਹੈ।'], ['ਜਦੋਂ CIELAB ਪਹਿਲਾਂ ਹੀ ਮੌਜੂਦ ਹੈ, ਤਾਂ ਇਹ ਮੁਸੀਬਤ ਕਿਉਂ?', 'ਨੀਲਿਆਂ ਕਰਕੇ।', 'CIELAB ਵਿੱਚ ਇੱਕ ਰੰਗਤ ਨੂੰ ਸਥਿਰ ਰੱਖੋ ਅਤੇ ਇਸ ਦੀ ਕ੍ਰੋਮਾ ਵਧਾਓ, ਅਤੇ ਇੱਕ ਨੀਲਾ ਜਾਮਣੀ ਵੱਲ ਖਿਸਕ ਜਾਂਦਾ ਹੈ — ਉਹ ਨੁਕਸ ਜੋ Hung ਅਤੇ Berns ਨੇ ਮਾਪਿਆ।', 'OKLab ਨੂੰ ਬਿਲਕੁਲ ਇਸੇ ਨੂੰ ਖਤਮ ਕਰਨ ਲਈ ਫਿੱਟ ਕੀਤਾ ਗਿਆ ਸੀ।', 'Ottosson ਨੇ ਆਪਣੇ ਨੰਬਰ ਸੰਖਿਆਤਮਕ ਅਨੁਕੂਲਨ ਨਾਲ, ਦੋ ਨਿਸ਼ਾਨਿਆਂ ਦੇ ਵਿਰੁੱਧ ਠੀਕ ਕੀਤੇ: CAM16 ਡੇਟਾ ਤੋਂ ਲਿਆ ਹਲਕੇਪਨ ਅਤੇ ਕ੍ਰੋਮਾ ਵਿਵਹਾਰ, ਅਤੇ IPT ਕੰਮ ਤੋਂ ਲਈ ਰੰਗਤ ਰੇਖਿਕਤਾ — Ebner ਅਤੇ Fairchild ਦੇ ਸਥਿਰ-ਰੰਗਤ ਮਾਪ।', 'ਢਾਂਚਾ ਵੀ IPT ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ: ਇੱਕ ਕੋਨ ਸਪੇਸ, ਇੱਕ ਘਣ ਮੂਲ, ਇੱਕ ਵਿਰੋਧੀ ਮੈਟਰਿਕਸ।', 'ਫਾਇਦਾ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ।', 'ਸਥਿਰ ਰੰਗਤ ਦੀਆਂ ਲਕੀਰਾਂ ਸਿੱਧੀਆਂ ਰਹਿੰਦੀਆਂ ਹਨ, ਨੀਲਾ ਨੀਲਾ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ OKLab ਵਿੱਚ ਮਿਲਾਏ ਗਰੇਡੀਐਂਟ ਵਿਚਕਾਰੋਂ ਬਰਾਬਰ ਲੰਘਦੇ ਹਨ, ਚਿੱਕੜ ਵਿੱਚ ਡੁੱਬਣ ਦੀ ਬਜਾਏ।'], ['ਚਿੱਤਰ ਪ੍ਰੋਸੈਸਿੰਗ ਲਈ ਬਣਾਏ ਇੱਕ ਸਪੇਸ ਨੂੰ ਵਰਤੇ ਜਾਣ ਦੀ ਉਮੀਦ ਰੱਖਣੀ ਚਾਹੀਦੀ ਹੈ, ਅਤੇ ਇਹ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।', 'ਗਰੇਡੀਐਂਟ, ਮਿਸ਼ਰਣ, ਆਕਾਰ ਬਦਲਣਾ, ਰੰਗ ਚੁਣਨਾ ਅਤੇ ਮਿਲਾਉਣਾ — ਜਿੱਥੇ ਵੀ ਕੋਡ ਪਿਕਸਲ ਧੱਕਦਾ ਹੈ, ਬਰਾਬਰ ਕਦਮ ਵਿਚਕਾਰਲੇ ਰੰਗਾਂ ਨੂੰ ਇਮਾਨਦਾਰ ਰੱਖਦੇ ਹਨ।', 'ਵੈੱਬ ਨੇ ਇਸ ਨੂੰ ਸਿੱਧਾ ਅਪਣਾਇਆ: CSS Color 4 ਹਰ ਬ੍ਰਾਊਜ਼ਰ ਨੂੰ oklab ਅਤੇ oklch ਮੂਲ ਫੰਕਸ਼ਨਾਂ ਵਜੋਂ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਡਿਜ਼ਾਈਨ ਟੂਲ ਅਤੇ ਗ੍ਰਾਫਿਕਸ ਲਾਇਬ੍ਰੇਰੀਆਂ 2021 ਤੋਂ ਬਾਅਦ ਆਈਆਂ ਹਨ।', 'ਅਤੇ ਕਹਾਣੀ ਦਾ ਇੱਕ ਦੂਜਾ ਅੱਧ ਵੀ ਹੈ।', 'ਹੁਣ ਤੱਕ ਸਭ ਕੁਝ ਇੱਕ ਡੱਬਾ ਹੈ: ਇੱਕ ਹਲਕਾਪਨ, ਅਤੇ ਦੋ ਵਿਰੋਧੀ ਧੁਰੇ।', 'ਇਸ ਨੂੰ ਧਰੁਵੀ ਨਿਰਦੇਸ਼ ਅੰਕਾਂ ਵਿੱਚ ਘੁਮਾਓ — a ਅਤੇ b ਦੀ ਬਜਾਏ ਕ੍ਰੋਮਾ ਅਤੇ ਇੱਕ ਰੰਗਤ ਕੋਣ — ਅਤੇ ਤੁਹਾਨੂੰ ਇਸ ਦਾ ਭਰਾ ਮਿਲਦਾ ਹੈ।', 'ਉਹ ਭਰਾ, OKLCH, ਅਗਲਾ ਹੈ।']]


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
        with open(os.path.join(SUBS, f"oklab.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "oklab.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'A Blog Post, Not a Standard', 2: 'Two Matrices and a Cube Root', 3: 'Blue Stays Blue', 4: 'Where OKLab Lives Now'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is OKLab? ({NAMES[lang]})",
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
