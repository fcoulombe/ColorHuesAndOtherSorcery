#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 10 — What is Y'CbCr / YUV?, 7 languages.

English sentences come from panels.DISPLAY. Translations are sentence-aligned
1:1 with the English (same sentences, same order, same beat structure), using
i18n/glossary.md renderings for core terms (color space) and keeping Y′CbCr,
BT.601, 4:4:4 / 4:2:2 / 4:2:0 and FourCC symbolic in every language. Timing:
within each beat, every sentence gets a share of the beat's final segment
duration proportional to its word count (character count for zh) — the
word-share method of panels.write_ass, one cue per sentence. Beat offsets are
cumulative segment durations from the plain episode build.

Outputs: script.<lang>.md for fr/es/it/pt/zh/pa and
subtitles/ep11-ycbcr.<lang>.srt for all 7 languages (en included).

Cue splitting is sentence-first (panels.split_sentences / panels.
cue_chunks — shared with the burned portrait .ass in panels.py, so both
caption forms carry identical cue texts): a cue never crosses a
sentence boundary, and a sentence too long for one cue (~84 chars /
2 lines; 36 chars for zh) breaks only at a clause boundary — comma,
semicolon, colon, em dash, conjunction as fallback — never mid-phrase.
Cue counts therefore differ per language (sentence lengths differ);
the 1:1 alignment that matters is at sentence level, asserted below.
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
ATEMPO = 0.92


EN = [panels.split_sentences(t) for t in panels.DISPLAY]

FR = [
    ["Le RGB stocke la luminosité trois fois, une fois dans chaque canal.",
     "Pour la vidéo, c'est du gaspillage.",
     "Le Y′CbCr est une famille d'espaces de couleur utilisés dans les pipelines vidéo et photo, dans le JPEG, le MPEG, le DVB et le Blu-ray.",
     "Il sépare la luminosité de la couleur, en un canal de luminosité et deux canaux de couleur.",
     "Une fois séparés, la couleur peut être stockée à moindre coût, et l'image reste fidèle."],
    ["Ce canal de luminosité s'appelle la luma, et le prime compte.",
     "Y prime n'est pas Y.",
     "Le Y simple est la luminance, une mesure linéaire de la lumière.",
     "Y prime est une luminosité encodée en gamma, calculée à partir d'un RGB corrigé en gamma.",
     "Dans le BT.601, c'est une somme pondérée : zéro virgule deux neuf neuf fois le rouge, plus zéro virgule cinq huit sept fois le vert, plus zéro virgule un un quatre fois le bleu.",
     "Cb est le signal de différence de bleu, et Cr est le signal de différence de rouge.",
     "Le vert n'est jamais stocké.",
     "Il revient par soustraction."],
    ["La conversion n'est donc qu'une matrice.",
     "Multipliez le pixel RGB par une matrice trois par trois, et il en sort Y′, Cb et Cr.",
     "La première ligne contient ces poids de luma : zéro virgule deux neuf neuf, zéro virgule cinq huit sept, zéro virgule un un quatre.",
     "Les autres lignes mélangent les canaux pour former les deux signaux de différence.",
     "Le retour utilise la matrice inverse.",
     "Mais les coefficients viennent des primaires de la norme, six zéro un, sept zéro neuf ou deux mille vingt.",
     "Décodez avec la mauvaise, et chaque couleur se décale."],
    ["Ensuite, la plage.",
     "En plage limitée, aussi appelée plage TV, la luma huit bits n'utilise que les valeurs de code seize à deux cent trente-cinq, et la chroma seize à deux cent quarante.",
     "Les valeurs en dessous et au-dessus sont la marge haute et la marge basse, une convention de l'ère de la diffusion qui laissait de la place au dépassement.",
     "La plage complète utilise tout, de zéro à deux cent cinquante-cinq.",
     "Si un lecteur lit du limité comme du complet, ou l'inverse, l'image semble délavée, ou ses ombres s'écrasent vers le noir."],
    ["C'est là que se fait la vraie économie : le sous-échantillonnage de la chroma.",
     "Vos yeux résolvent les détails de luminosité bien mieux que les détails de couleur, donc la couleur peut être échantillonnée à une résolution plus basse que la luma.",
     "La notation compte les échantillons dans un bloc de quatre par deux.",
     "Le 4:4:4 garde la couleur complète à chaque pixel.",
     "Le 4:2:2 garde la moitié de la résolution horizontale de couleur.",
     "Le 4:2:0 ne garde qu'un quart des échantillons de couleur.",
     "Mais le ratio ne dit pas où se trouve l'échantillon conservé.",
     "En vidéo, il se trouve sur le bord gauche de son bloc, à mi-hauteur.",
     "Dans une image fixe JPEG, il se trouve en plein centre.",
     "Un demi-échantillon d'écart.",
     "Reconstruisez l'image avec la mauvaise position, et la couleur se décale des contours auxquels elle appartient.",
     "C'est le frangeage de couleur.",
     "Les contours restent nets, parce que la luma ne baisse jamais."],
    ["Enfin, comment c'est stocké.",
     "Dans les formats packed, tous les composants sont ensemble dans un seul tableau, pixel après pixel.",
     "Dans les formats planar, chaque composant a son propre tableau : toute la luma d'abord, puis toute la chroma.",
     "Le YUV420 planar est la disposition vidéo la plus courante de toutes.",
     "Strictement, YUV désigne l'ancien encodage analogique PAL.",
     "Le Y′CbCr numérique est quand même appelé YUV, et les codes FourCC existent pour tuer cette ambiguïté."],
]

ES = [
    ["El RGB almacena el brillo tres veces, una en cada canal.",
     "Para el vídeo, eso es un desperdicio.",
     "Y′CbCr es una familia de espacios de color usados en las cadenas de vídeo y fotografía, en JPEG, MPEG, DVB y Blu-ray.",
     "Separa el brillo del color, en un canal de brillo y dos canales de color.",
     "Una vez separados, el color puede almacenarse más barato, y la imagen sigue viéndose bien."],
    ["Ese canal de brillo se llama luma, y el símbolo prima importa.",
     "Y prima no es Y.",
     "La Y simple es la luminancia, una medida lineal de la luz.",
     "Y prima es un brillo codificado en gamma, calculado a partir de un RGB corregido en gamma.",
     "En BT.601, es una suma ponderada: cero punto dos nueve nueve por el rojo, más cero punto cinco ocho siete por el verde, más cero punto uno uno cuatro por el azul.",
     "Cb es la señal de diferencia de azul, y Cr es la señal de diferencia de rojo.",
     "El verde nunca se almacena.",
     "Vuelve por resta."],
    ["Así que la conversión es solo una matriz.",
     "Multiplica el píxel RGB por una matriz de tres por tres, y salen Y′, Cb y Cr.",
     "La primera fila son esos pesos de luma: cero punto dos nueve nueve, cero punto cinco ocho siete, cero punto uno uno cuatro.",
     "Las demás filas mezclan los canales en las dos señales de diferencia.",
     "El camino de vuelta usa la matriz inversa.",
     "Pero los coeficientes vienen de los primarios del estándar, seis cero uno, siete cero nueve o dos mil veinte.",
     "Decodifica con el equivocado, y cada color se desplaza."],
    ["Siguiente, el rango.",
     "En rango limitado, también llamado rango de TV, la luma de ocho bits usa solo los valores de código dieciséis a doscientos treinta y cinco, y la croma dieciséis a doscientos cuarenta.",
     "Los valores por debajo y por encima son margen superior e inferior, una convención de la era de la difusión que dejaba espacio para el sobreimpulso.",
     "El rango completo lo usa todo, de cero a doscientos cincuenta y cinco.",
     "Si un reproductor lee limitado como completo, o al revés, la imagen se ve lavada, o sus sombras se aplastan al negro."],
    ["Aquí ocurre el ahorro real: el submuestreo de croma.",
     "Tus ojos resuelven el detalle de brillo mucho mejor que el detalle de color, así que el color puede muestrearse a una resolución menor que la luma.",
     "La notación cuenta muestras en un bloque de cuatro por dos.",
     "El 4:4:4 mantiene el color completo en cada píxel.",
     "El 4:2:2 mantiene la mitad de la resolución horizontal de color.",
     "El 4:2:0 mantiene solo una cuarta parte de las muestras de color.",
     "Pero la proporción no dice dónde se sitúa la muestra conservada.",
     "En vídeo, se sitúa en el borde izquierdo de su bloque, a media altura.",
     "En una imagen fija JPEG, se sitúa justo en el centro.",
     "Media muestra de diferencia.",
     "Reconstruye la imagen con la posición equivocada, y el color se desplaza de los bordes a los que pertenece.",
     "Eso es el fringing cromático.",
     "Los bordes se mantienen nítidos, porque la luma nunca baja."],
    ["Por último, cómo se almacena.",
     "En los formatos packed, todos los componentes están juntos en una sola matriz, píxel tras píxel.",
     "En los formatos planar, cada componente tiene su propia matriz: toda la luma primero, luego toda la croma.",
     "El YUV420 planar es la disposición de vídeo más común de todas.",
     "Estrictamente, YUV significa la antigua codificación analógica PAL.",
     "Al Y′CbCr digital se le llama YUV de todos modos, y los códigos FourCC existen para matar esa ambigüedad."],
]

IT = [
    ["L'RGB memorizza la luminosità tre volte, una per ogni canale.",
     "Per il video, è uno spreco.",
     "Y′CbCr è una famiglia di spazi colore usati nelle pipeline video e fotografiche, in JPEG, MPEG, DVB e Blu-ray.",
     "Separa la luminosità dal colore, in un canale di luminosità e due canali di colore.",
     "Una volta separati, il colore può essere memorizzato a minor costo, e l'immagine resta corretta."],
    ["Quel canale di luminosità si chiama luma, e l'apice conta.",
     "Y primo non è Y.",
     "La Y semplice è la luminanza, una misura lineare della luce.",
     "Y primo è una luminosità codificata in gamma, calcolata da un RGB corretto in gamma.",
     "Nel BT.601, è una somma pesata: zero virgola due nove nove per il rosso, più zero virgola cinque otto sette per il verde, più zero virgola uno uno quattro per il blu.",
     "Cb è il segnale di differenza del blu, e Cr è il segnale di differenza del rosso.",
     "Il verde non viene mai memorizzato.",
     "Torna per sottrazione."],
    ["Quindi la conversione è solo una matrice.",
     "Moltiplica il pixel RGB per una matrice tre per tre, e ne escono Y′, Cb e Cr.",
     "La prima riga contiene quei pesi di luma: zero virgola due nove nove, zero virgola cinque otto sette, zero virgola uno uno quattro.",
     "Le altre righe mescolano i canali nei due segnali di differenza.",
     "Il ritorno usa la matrice inversa.",
     "Ma i coefficienti vengono dai primari dello standard, sei zero uno, sette zero nove o duemilaventi.",
     "Decodifica con quello sbagliato, e ogni colore si sposta."],
    ["Poi, l'intervallo.",
     "Nell'intervallo limitato, detto anche intervallo TV, la luma a otto bit usa solo i valori di codice da sedici a duecentotrentacinque, e la croma da sedici a duecentoquaranta.",
     "I valori sotto e sopra sono il margine superiore e inferiore, una convenzione dell'era broadcast che lasciava spazio al superamento.",
     "L'intervallo completo usa tutto, da zero a duecentocinquantacinque.",
     "Se un lettore legge il limitato come completo, o il contrario, l'immagine sembra sbiadita, o le sue ombre si schiacciano sul nero."],
    ["Qui avviene il vero risparmio: il sottocampionamento della croma.",
     "I tuoi occhi risolvono i dettagli di luminosità molto meglio dei dettagli di colore, quindi il colore può essere campionato a una risoluzione più bassa della luma.",
     "La notazione conta i campioni in un blocco di quattro per due.",
     "Il 4:4:4 mantiene il colore completo a ogni pixel.",
     "Il 4:2:2 mantiene metà della risoluzione orizzontale del colore.",
     "Il 4:2:0 mantiene solo un quarto dei campioni di colore.",
     "Ma il rapporto non dice dove si trova il campione conservato.",
     "Nel video, si trova sul bordo sinistro del suo blocco, a metà altezza.",
     "In un'immagine fissa JPEG, si trova esattamente al centro.",
     "Mezzo campione di distanza.",
     "Ricostruisci l'immagine con la posizione sbagliata, e il colore si sposta dai bordi a cui appartiene.",
     "È il fringing cromatico.",
     "I bordi restano nitidi, perché la luma non scende mai."],
    ["Infine, come viene memorizzato.",
     "Nei formati packed, tutti i componenti stanno insieme in un unico array, pixel dopo pixel.",
     "Nei formati planar, ogni componente ha il suo array: tutta la luma prima, poi tutta la croma.",
     "Lo YUV420 planar è il layout video più comune di tutti.",
     "Rigorosamente, YUV significa la vecchia codifica analogica PAL.",
     "Lo Y′CbCr digitale viene chiamato YUV comunque, e i codici FourCC esistono per eliminare quell'ambiguità."],
]

PT = [
    ["O RGB guarda o brilho três vezes, uma em cada canal.",
     "Para vídeo, isso é um desperdício.",
     "Y′CbCr é uma família de espaços de cor usados nas cadeias de vídeo e fotografia, em JPEG, MPEG, DVB e Blu-ray.",
     "Ele separa o brilho da cor, num canal de brilho e dois canais de cor.",
     "Depois de separados, a cor pode ser guardada de forma mais barata, e a imagem continua correta."],
    ["Esse canal de brilho chama-se luma, e o símbolo prima importa.",
     "Y prima não é Y.",
     "O Y simples é a luminância, uma medida linear da luz.",
     "Y prima é um brilho codificado em gama, calculado a partir de um RGB corrigido em gama.",
     "No BT.601, é uma soma ponderada: zero vírgula dois nove nove vezes o vermelho, mais zero vírgula cinco oito sete vezes o verde, mais zero vírgula um um quatro vezes o azul.",
     "Cb é o sinal de diferença do azul, e Cr é o sinal de diferença do vermelho.",
     "O verde nunca é guardado.",
     "Ele volta por subtração."],
    ["Portanto, a conversão é apenas uma matriz.",
     "Multiplique o pixel RGB por uma matriz de três por três, e saem Y′, Cb e Cr.",
     "A primeira linha são esses pesos de luma: zero vírgula dois nove nove, zero vírgula cinco oito sete, zero vírgula um um quatro.",
     "As outras linhas misturam os canais nos dois sinais de diferença.",
     "O caminho de volta usa a matriz inversa.",
     "Mas os coeficientes vêm dos primários do padrão, seis zero um, sete zero nove ou dois mil e vinte.",
     "Descodifique com o errado, e cada cor se desloca."],
    ["A seguir, o intervalo.",
     "No intervalo limitado, também chamado intervalo de TV, a luma de oito bits usa apenas os valores de código dezasseis a duzentos e trinta e cinco, e a croma dezasseis a duzentos e quarenta.",
     "Os valores abaixo e acima são a margem superior e inferior, uma convenção da era da difusão que deixava espaço para o excesso.",
     "O intervalo completo usa tudo, de zero a duzentos e cinquenta e cinco.",
     "Se um leitor ler limitado como completo, ou o inverso, a imagem parece deslavada, ou as suas sombras esmagam para o preto."],
    ["É aqui que acontece a verdadeira poupança: a subamostragem de croma.",
     "Os seus olhos resolvem o detalhe de brilho muito melhor do que o detalhe de cor, por isso a cor pode ser amostrada a uma resolução mais baixa do que a luma.",
     "A notação conta amostras num bloco de quatro por dois.",
     "O 4:4:4 mantém a cor completa em cada pixel.",
     "O 4:2:2 mantém metade da resolução horizontal de cor.",
     "O 4:2:0 mantém apenas um quarto das amostras de cor.",
     "Mas o rácio não diz onde se situa a amostra conservada.",
     "Em vídeo, situa-se no bordo esquerdo do seu bloco, a meia altura.",
     "Numa imagem fixa JPEG, situa-se bem no centro.",
     "Meia amostra de diferença.",
     "Reconstrua a imagem com a posição errada, e a cor desloca-se dos contornos a que pertence.",
     "São as franjas de cor.",
     "Os contornos mantêm-se nítidos, porque a luma nunca desce."],
    ["Por fim, como é guardado.",
     "Nos formatos packed, todos os componentes ficam juntos num único array, pixel após pixel.",
     "Nos formatos planar, cada componente tem o seu próprio array: toda a luma primeiro, depois toda a croma.",
     "O YUV420 planar é o layout de vídeo mais comum de todos.",
     "Estritamente, YUV significa a antiga codificação analógica PAL.",
     "O Y′CbCr digital é chamado YUV na mesma, e os códigos FourCC existem para matar essa ambiguidade."],
]

ZH = [
    ["RGB 把亮度存了三遍，每个通道存一遍。",
     "对于视频来说，这很浪费。",
     "Y′CbCr 是一个色彩空间家族，用于视频和摄影流水线中，包括 JPEG、MPEG、DVB 和蓝光。",
     "它把亮度和颜色分开，分成一个亮度通道和两个颜色通道。",
     "一旦分开，颜色就可以用更低的成本存储，而画面看起来仍然正确。"],
    ["那个亮度通道叫做 luma，而那个撇号很重要。",
     "Y′ 不是 Y。",
     "普通的 Y 是亮度，是对光的线性度量。",
     "Y′ 是经过伽马编码的亮度，由经过伽马校正的 RGB 计算得出。",
     "在 BT.601 中，它是一个加权和：零点二九九乘以红色，加上零点五八七乘以绿色，再加上零点一一四乘以蓝色。",
     "Cb 是蓝色差信号，Cr 是红色差信号。",
     "绿色从不被存储。",
     "它通过减法重新得到。"],
    ["所以转换只是一个矩阵。",
     "把 RGB 像素乘以一个三乘三矩阵，就得到 Y′、Cb 和 Cr。",
     "第一行就是那些 luma 权重：零点二九九、零点五八七、零点一一四。",
     "其他行把各个通道混合成两个差信号。",
     "返回时使用逆矩阵。",
     "但这些系数来自标准的原色，六零一、七零九或二零二零。",
     "用错了标准解码，每种颜色都会偏移。"],
    ["接下来是范围。",
     "在有限范围内，也称为电视范围，八位 luma 只使用代码值十六到二百三十五，色度使用十六到二百四十。",
     "低于和高于这些值的是顶部余量和底部余量，这是广播时代的一个约定，为过冲留出了空间。",
     "全范围使用一切，从零到二百五十五。",
     "如果播放器把有限范围读成全范围，或者反过来，图像看起来会发灰，或者阴影会压成一片黑。"],
    ["真正的节省发生在这里：色度抽样。",
     "你的眼睛分辨亮度细节的能力远远强于颜色细节，所以颜色可以用比 luma 更低的分辨率来采样。",
     "这种记法统计一个四乘二块中的样本数。",
     "4:4:4 在每个像素都保留完整的颜色。",
     "4:2:2 保留一半的水平颜色分辨率。",
     "4:2:0 只保留四分之一的颜色样本。",
     "但这个比例并没有说明保留下来的样本位于哪里。",
     "在视频中，它位于其块的左边缘，纵向居中。",
     "在 JPEG 静态图像中，它位于正中心。",
     "相差半个样本。",
     "用错误的位置重建图像，颜色就会偏离它所属的边缘。",
     "这就是色彩镶边。",
     "边缘保持锐利，因为 luma 从不下降。"],
    ["最后，它是如何存储的。",
     "在 packed 格式中，所有分量都放在一个数组里，一个像素接一个像素。",
     "在 planar 格式中，每个分量都有自己的数组：先是全部 luma，然后是全部色度。",
     "YUV420 planar 是最常见的视频布局。",
     "严格来说，YUV 指的是旧的模拟 PAL 编码。",
     "数字 Y′CbCr 还是被叫做 YUV，而 FourCC 代码的存在就是为了消除这种歧义。"],
]

PA = [
    ["RGB ਚਮਕ ਨੂੰ ਤਿੰਨ ਵਾਰ ਸਟੋਰ ਕਰਦਾ ਹੈ, ਹਰ ਚੈਨਲ ਵਿੱਚ ਇੱਕ ਵਾਰ।",
     "ਵੀਡੀਓ ਲਈ, ਇਹ ਫ਼ਜ਼ੂਲ ਹੈ।",
     "Y′CbCr ਰੰਗ ਸਪੇਸਾਂ ਦਾ ਇੱਕ ਪਰਿਵਾਰ ਹੈ ਜੋ ਵੀਡੀਓ ਅਤੇ ਫੋਟੋ ਪਾਈਪਲਾਈਨਾਂ ਵਿੱਚ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, JPEG, MPEG, DVB ਅਤੇ Blu-ray ਵਿੱਚ।",
     "ਇਹ ਚਮਕ ਨੂੰ ਰੰਗ ਤੋਂ ਵੱਖ ਕਰਦਾ ਹੈ, ਇੱਕ ਚਮਕ ਚੈਨਲ ਅਤੇ ਦੋ ਰੰਗ ਚੈਨਲਾਂ ਵਿੱਚ।",
     "ਇੱਕ ਵਾਰ ਵੱਖ ਹੋ ਜਾਣ ਤੋਂ ਬਾਅਦ, ਰੰਗ ਨੂੰ ਸਸਤੇ ਢੰਗ ਨਾਲ ਸਟੋਰ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਤਸਵੀਰ ਫਿਰ ਵੀ ਸਹੀ ਦਿਖਦੀ ਹੈ।"],
    ["ਉਸ ਚਮਕ ਚੈਨਲ ਨੂੰ ਲੂਮਾ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਪ੍ਰਾਈਮ ਮਾਇਨੇ ਰੱਖਦਾ ਹੈ।",
     "Y ਪ੍ਰਾਈਮ Y ਨਹੀਂ ਹੈ।",
     "ਸਾਦਾ Y ਲੂਮੀਨੈਂਸ ਹੈ, ਰੌਸ਼ਨੀ ਦਾ ਇੱਕ ਰੇਖਿਕ ਮਾਪ।",
     "Y ਪ੍ਰਾਈਮ ਗਾਮਾ-ਏਨਕੋਡ ਕੀਤੀ ਚਮਕ ਹੈ, ਗਾਮਾ-ਸੁਧਾਰੇ RGB ਤੋਂ ਗਿਣੀ ਗਈ।",
     "BT.601 ਵਿੱਚ, ਇਹ ਇੱਕ ਭਾਰਤ ਜੋੜ ਹੈ: ਜ਼ੀਰੋ ਪੁਆਇੰਟ ਦੋ ਨੌਂ ਨੌਂ ਗੁਣਾ ਲਾਲ, ਪਲੱਸ ਜ਼ੀਰੋ ਪੁਆਇੰਟ ਪੰਜ ਅੱਠ ਸੱਤ ਗੁਣਾ ਹਰਾ, ਪਲੱਸ ਜ਼ੀਰੋ ਪੁਆਇੰਟ ਇੱਕ ਇੱਕ ਚਾਰ ਗੁਣਾ ਨੀਲਾ।",
     "Cb ਨੀਲਾ-ਫ਼ਰਕ ਸਿਗਨਲ ਹੈ, ਅਤੇ Cr ਲਾਲ-ਫ਼ਰਕ ਸਿਗਨਲ ਹੈ।",
     "ਹਰਾ ਕਦੇ ਸਟੋਰ ਨਹੀਂ ਹੁੰਦਾ।",
     "ਇਹ ਘਟਾਓ ਨਾਲ ਵਾਪਸ ਆਉਂਦਾ ਹੈ।"],
    ["ਇਸ ਲਈ ਪਰਿਵਰਤਨ ਸਿਰਫ਼ ਇੱਕ ਮੈਟ੍ਰਿਕਸ ਹੈ।",
     "RGB ਪਿਕਸਲ ਨੂੰ ਇੱਕ ਤਿੰਨ ਬਾਈ ਤਿੰਨ ਮੈਟ੍ਰਿਕਸ ਨਾਲ ਗੁਣਾ ਕਰੋ, ਅਤੇ Y′, Cb ਅਤੇ Cr ਬਾਹਰ ਆਉਂਦੇ ਹਨ।",
     "ਪਹਿਲੀ ਕਤਾਰ ਉਹੀ ਲੂਮਾ ਭਾਰ ਹਨ: ਜ਼ੀਰੋ ਪੁਆਇੰਟ ਦੋ ਨੌਂ ਨੌਂ, ਜ਼ੀਰੋ ਪੁਆਇੰਟ ਪੰਜ ਅੱਠ ਸੱਤ, ਜ਼ੀਰੋ ਪੁਆਇੰਟ ਇੱਕ ਇੱਕ ਚਾਰ।",
     "ਦੂਜੀਆਂ ਕਤਾਰਾਂ ਚੈਨਲਾਂ ਨੂੰ ਦੋ ਫ਼ਰਕ ਸਿਗਨਲਾਂ ਵਿੱਚ ਮਿਲਾਉਂਦੀਆਂ ਹਨ।",
     "ਵਾਪਸੀ ਲਈ ਉਲਟ ਮੈਟ੍ਰਿਕਸ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।",
     "ਪਰ ਗੁਣਾਂਕ ਮਿਆਰ ਦੇ ਪ੍ਰਾਇਮਰੀਆਂ ਤੋਂ ਆਉਂਦੇ ਹਨ, ਛੇ ਜ਼ੀਰੋ ਇੱਕ, ਸੱਤ ਜ਼ੀਰੋ ਨੌਂ, ਜਾਂ ਦੋ ਹਜ਼ਾਰ ਵੀਹ।",
     "ਗਲਤ ਨਾਲ ਡੀਕੋਡ ਕਰੋ, ਅਤੇ ਹਰ ਰੰਗ ਖਿਸਕ ਜਾਂਦਾ ਹੈ।"],
    ["ਅੱਗੇ, ਰੇਂਜ।",
     "ਸੀਮਤ ਰੇਂਜ ਵਿੱਚ, ਜਿਸਨੂੰ TV ਰੇਂਜ ਵੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਅੱਠ-ਬਿੱਟ ਲੂਮਾ ਸਿਰਫ਼ ਕੋਡ ਮੁੱਲ ਸੋਲਾਂ ਤੋਂ ਦੋ ਸੌ ਪੈਂਤੀ ਵਰਤਦੀ ਹੈ, ਅਤੇ ਕ੍ਰੋਮਾ ਸੋਲਾਂ ਤੋਂ ਦੋ ਸੌ ਚਾਲੀ।",
     "ਹੇਠਾਂ ਅਤੇ ਉੱਪਰ ਦੇ ਮੁੱਲ ਹੈੱਡਰੂਮ ਅਤੇ ਫੁੱਟਰੂਮ ਹਨ, ਪ੍ਰਸਾਰਣ ਯੁੱਗ ਦਾ ਇੱਕ ਰਿਵਾਜ ਜੋ ਓਵਰਸ਼ੂਟ ਲਈ ਜਗ੍ਹਾ ਛੱਡਦਾ ਸੀ।",
     "ਪੂਰੀ ਰੇਂਜ ਸਭ ਕੁਝ ਵਰਤਦੀ ਹੈ, ਜ਼ੀਰੋ ਤੋਂ ਦੋ ਸੌ ਪਚਵੰਜਾ ਤੱਕ।",
     "ਜੇ ਕੋਈ ਪਲੇਅਰ ਸੀਮਤ ਨੂੰ ਪੂਰੀ ਵਜੋਂ ਪੜ੍ਹਦਾ ਹੈ, ਜਾਂ ਉਲਟਾ, ਤਾਂ ਤਸਵੀਰ ਧੋਤੀ ਹੋਈ ਦਿਖਦੀ ਹੈ, ਜਾਂ ਇਸਦੇ ਪਰਛਾਵੇਂ ਕਾਲੇ ਵਿੱਚ ਕੁਚਲ ਜਾਂਦੇ ਹਨ।"],
    ["ਅਸਲੀ ਬੱਚਤ ਇੱਥੇ ਹੁੰਦੀ ਹੈ: ਕ੍ਰੋਮਾ ਸਬਸੈਂਪਲਿੰਗ।",
     "ਤੁਹਾਡੀਆਂ ਅੱਖਾਂ ਚਮਕ ਦੇ ਵੇਰਵੇ ਨੂੰ ਰੰਗ ਦੇ ਵੇਰਵੇ ਨਾਲੋਂ ਕਿਤੇ ਬਿਹਤਰ ਪਛਾਣਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਰੰਗ ਨੂੰ ਲੂਮਾ ਨਾਲੋਂ ਘੱਟ ਰੈਜ਼ੋਲਿਊਸ਼ਨ 'ਤੇ ਸੈਂਪਲ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।",
     "ਇਹ ਸੰਕੇਤ ਇੱਕ ਚਾਰ ਬਾਈ ਦੋ ਬਲਾਕ ਵਿੱਚ ਸੈਂਪਲ ਗਿਣਦਾ ਹੈ।",
     "4:4:4 ਹਰ ਪਿਕਸਲ 'ਤੇ ਪੂਰਾ ਰੰਗ ਰੱਖਦਾ ਹੈ।",
     "4:2:2 ਖਿਤਿਜੀ ਰੰਗ ਰੈਜ਼ੋਲਿਊਸ਼ਨ ਦਾ ਅੱਧਾ ਹਿੱਸਾ ਰੱਖਦਾ ਹੈ।",
     "4:2:0 ਰੰਗ ਸੈਂਪਲਾਂ ਦਾ ਸਿਰਫ਼ ਇੱਕ ਚੌਥਾਈ ਰੱਖਦਾ ਹੈ।",
     "ਪਰ ਇਹ ਅਨੁਪਾਤ ਇਹ ਨਹੀਂ ਦੱਸਦਾ ਕਿ ਰੱਖਿਆ ਗਿਆ ਸੈਂਪਲ ਕਿੱਥੇ ਸਥਿਤ ਹੈ।",
     "ਵੀਡੀਓ ਵਿੱਚ, ਇਹ ਆਪਣੇ ਬਲਾਕ ਦੇ ਖੱਬੇ ਕਿਨਾਰੇ ਉੱਤੇ, ਅੱਧੀ ਉਚਾਈ 'ਤੇ ਸਥਿਤ ਹੈ।",
     "JPEG ਸਥਿਰ ਤਸਵੀਰ ਵਿੱਚ, ਇਹ ਬਿਲਕੁਲ ਕੇਂਦਰ ਵਿੱਚ ਸਥਿਤ ਹੈ।",
     "ਅੱਧੇ ਸੈਂਪਲ ਦਾ ਫ਼ਰਕ।",
     "ਤਸਵੀਰ ਨੂੰ ਗਲਤ ਸਥਿਤੀ ਨਾਲ ਮੁੜ ਬਣਾਓ, ਅਤੇ ਰੰਗ ਉਹਨਾਂ ਕਿਨਾਰਿਆਂ ਤੋਂ ਖਿਸਕ ਜਾਂਦਾ ਹੈ ਜਿੱਥੇ ਇਹ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।",
     "ਇਹੀ ਰੰਗ ਫਰਿੰਜਿੰਗ ਹੈ।",
     "ਕਿਨਾਰੇ ਤਿੱਖੇ ਰਹਿੰਦੇ ਹਨ, ਕਿਉਂਕਿ ਲੂਮਾ ਕਦੇ ਨਹੀਂ ਘੱਟਦੀ।"],
    ["ਅੰਤ ਵਿੱਚ, ਇਹ ਕਿਵੇਂ ਸਟੋਰ ਹੁੰਦਾ ਹੈ।",
     "Packed ਫਾਰਮੈਟਾਂ ਵਿੱਚ, ਸਾਰੇ ਹਿੱਸੇ ਇੱਕੋ ਐਰੇ ਵਿੱਚ ਇਕੱਠੇ ਬੈਠਦੇ ਹਨ, ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ।",
     "Planar ਫਾਰਮੈਟਾਂ ਵਿੱਚ, ਹਰ ਹਿੱਸੇ ਦਾ ਆਪਣਾ ਐਰੇ ਹੁੰਦਾ ਹੈ: ਪਹਿਲਾਂ ਸਾਰੀ ਲੂਮਾ, ਫਿਰ ਸਾਰੀ ਕ੍ਰੋਮਾ।",
     "YUV420 planar ਸਭ ਤੋਂ ਆਮ ਵੀਡੀਓ ਲੇਆਊਟ ਹੈ।",
     "ਸਖ਼ਤੀ ਨਾਲ, YUV ਦਾ ਮਤਲਬ ਪੁਰਾਣੀ ਐਨਾਲਾਗ PAL ਏਨਕੋਡਿੰਗ ਹੈ।",
     "ਡਿਜੀਟਲ Y′CbCr ਨੂੰ ਫਿਰ ਵੀ YUV ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ FourCC ਕੋਡ ਉਸ ਉਲਝਣ ਨੂੰ ਖ਼ਤਮ ਕਰਨ ਲਈ ਮੌਜੂਦ ਹਨ।"],
]

LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt": PT, "zh": ZH, "pa": PA}
LANG_NAMES = {"fr": "Français", "es": "Español", "it": "Italiano",
              "pt": "Português", "zh": "中文（简体）", "pa": "ਪੰਜਾਬੀ"}


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def seg_durs():
    ds = []
    for b in range(1, 7):
        seg = os.path.join(HERE, "out", "seg", f"seg{b}.mp4")
        if os.path.exists(seg):
            ds.append(dur(seg))
        else:
            ds.append(dur(os.path.join(HERE, "audio", f"beat{b}.mp3")) / ATEMPO)
    return ds


def weight(s):
    return len(s.split()) if " " in s else len(s)


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def beat_chunks(beat, lang):
    """Cues for one beat: every sentence chunked by panels.cue_chunks.
    English uses the PIL line measure too, so its cues are identical
    to the burned portrait .ass cues."""
    measure = (lambda t: len(panels.cap_lines(t))) if lang == "en" else None
    return [c for s in beat for c in panels.cue_chunks(s, lang, measure)]


def write_srt(lang, beats, ds):
    lines, n, offset = [], 0, 0.0
    for beat, d in zip(beats, ds):
        chunks = beat_chunks(beat, lang)
        total = sum(weight(c) for c in chunks)
        t = offset
        for c in chunks:
            sd = d * weight(c) / total
            n += 1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t + sd)}\n{c}\n")
            t += sd
        offset += d
    path = os.path.join(SUBS, f"ep11-ycbcr.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path, n


def write_script_md(lang, beats):
    titles = panels.TITLES
    out = [f"# Episode 9 — What is Y'CbCr / YUV? — script ({LANG_NAMES[lang]})\n",
           "Machine draft — native review recommended before publishing.\n",
           "Sentence-aligned 1:1 with script.md (English). Core technical terms",
           "follow files/i18n/glossary.md.\n"]
    for i, beat in enumerate(beats):
        out.append(f"## Beat {i + 1} — {titles[i]}")
        out.append('"' + " ".join(beat) + '"\n')
    path = os.path.join(HERE, f"script.{lang}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    return path


def main():
    ds = seg_durs()
    print("segment durations:", [round(d, 2) for d in ds], "total", round(sum(ds), 2))
    counts = {}
    for lang, beats in LANGS.items():
        assert len(beats) == 6, lang
        for b, (tb, eb) in enumerate(zip(beats, EN)):
            assert len(tb) == len(eb), f"{lang} beat {b + 1}: {len(tb)} != {len(eb)} sentences"
        p, n = write_srt(lang, beats, ds)
        counts[lang] = n
        print("srt", p, n, "cues")
        if lang != "en":
            print("script", write_script_md(lang, beats))
    print("cue counts per language (differ by design — clause splitting "
          "depends on each language's sentence lengths):", counts)


if __name__ == "__main__":
    main()
