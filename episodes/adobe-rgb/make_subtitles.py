"""Subtitles for the Adobe RGB episode — What is Adobe RGB? (Ep129)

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

Outputs: subtitles/adobe-rgb.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/adobe-rgb.en.studio.srt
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





FR = [['En 1998, les photographes faisaient face à un décalage discret.', "Leur espace de travail était sRGB, conçu pour les écrans et le web naissant — mais la presse à imprimer, à l'autre bout de la chaîne, pouvait imprimer des couleurs que sRGB ne contenait tout simplement pas.", 'Le trou se situait dans les cyans et les verts : des sarcelles saturées dans une photo de produit, des verts profonds dans un paysage, écrêtés parce que les nombres manquaient de place avant la presse.', "Adobe Systems a construit sa réponse la même année : Adobe RGB, 1998 — un espace de travail pour la photographie et l'impression, dessiné pour contenir la plupart des couleurs qu'une presse CMYK peut produire, avec des primaires qu'un écran peut encore afficher."], ['Remarquablement, une seule primaire bouge.', 'Le rouge reste à 0,64, 0,33, et le bleu reste à 0,15, 0,06 — exactement comme dans sRGB.', 'Le vert saute de 0,30, 0,60 à 0,21, 0,71, beaucoup plus près du lieu spectral, les couleurs pures au bord de la vision.', 'Le point blanc reste D65.', 'Le transfert est aussi plus simple que sRGB : une seule loi de puissance pure — gamma 563/256, 2,1992, en pratique 2,2 — sans pied en ligne droite près du noir.', "Sur le diagramme de chromaticité, ce seul coin déplacé étire le triangle d'environ 35,9 % de la surface visible à environ 52,1 %."], ["Cet étirement est tout le compromis — et il s'arrête là où il s'arrête, à dessein.", 'Un espace beaucoup plus large étale ses pas de huit bits si finement que les dégradés lisses se brisent en bandes visibles.', "Adobe RGB est assez grand pour contenir la presse, et assez petit pour que l'encodage en huit bits lui survive encore.", 'Son écran de référence est aussi plus lumineux : un blanc à 160 candelas par mètre carré, le double des 80 de sRGB.', "Et c'est un espace de travail, pas une capture de scène : un encodage référencé à la sortie — des couleurs déjà rendues pour un écran ou une presse, pas des mesures brutes d'une scène."], ["Il y a une condition, et la briser est l'erreur classique.", "Un fichier Adobe RGB ne veut dire ce qu'il dit que si chaque programme de la chaîne respecte son profil ICC — l'étiquette qui dit aux nombres dans quel espace ils vivent.", 'Retirez le profil, ou ignorez-le, et les mêmes nombres sont lus comme du sRGB : les verts et les cyans à large gamut sont écrasés dans le triangle plus petit, et la photographie ressort plate et désaturée.', "C'est pourquoi tant de retouches Adobe RGB soignées ont l'air ternes sur le web : publiées sans conversion préalable en sRGB.", "Respectez le profil, convertissez à l'exportation, et l'espace tient exactement ce qu'il promettait en 1998.", "Ensuite, le maximaliste : ProPhoto RGB, qui pousse les primaires bien au-delà du compromis d'Adobe."]]


ES = [['En 1998, los fotógrafos se enfrentaban a un desajuste silencioso.', 'Su espacio de trabajo era sRGB, creado para monitores y la web joven — pero la imprenta, al otro extremo del flujo de trabajo, podía imprimir colores que sRGB simplemente no contenía.', 'El agujero estaba en los cianes y los verdes: turquesas saturados en una foto de producto, verdes profundos en un paisaje, recortados porque los números se quedaron sin espacio antes que la imprenta.', 'Adobe Systems construyó su respuesta ese mismo año: Adobe RGB, 1998 — un espacio de trabajo para fotografía e impresión, dibujado para contener la mayoría de los colores que una imprenta CMYK puede producir, con primarios que un monitor todavía puede mostrar.'], ['Sorprendentemente, solo se mueve un primario.', 'El rojo se queda en 0,64, 0,33, y el azul se queda en 0,15, 0,06 — exactamente como en sRGB.', 'El verde salta de 0,30, 0,60 a 0,21, 0,71, mucho más cerca del lugar espectral, los colores puros en el borde de la visión.', 'El punto blanco se queda en D65.', 'La transferencia también es más simple que la de sRGB: una sola ley de potencia pura — gamma 563/256, 2,1992, en la práctica 2,2 — sin pie lineal cerca del negro.', 'En el diagrama de cromaticidad, esa única esquina movida estira el triángulo desde alrededor del 35,9 % del área visible hasta alrededor del 52,1 %.'], ['Ese estiramiento es todo el trato — y se detiene donde se detiene a propósito.', 'Un espacio mucho más amplio reparte sus pasos de ocho bits tan finamente que los degradados suaves se rompen en bandas visibles.', 'Adobe RGB es lo bastante grande para contener la imprenta, y lo bastante pequeño para que la codificación de ocho bits todavía lo sobreviva.', 'Su pantalla de referencia también es más brillante: blanco a 160 candelas por metro cuadrado, el doble de las 80 de sRGB.', 'Y es un espacio de trabajo, no una captura de escena: una codificación referida a la salida — colores ya renderizados para una pantalla o una imprenta, no mediciones en bruto de una escena.'], ['Hay una condición, y romperla es el error clásico.', 'Un archivo Adobe RGB solo significa lo que dice si cada programa de la cadena respeta su perfil ICC — la etiqueta que dice a los números en qué espacio viven.', 'Quita el perfil, o ignóralo, y los mismos números se leen como sRGB: los verdes y cianes de gama amplia se comprimen en el triángulo más pequeño, y la fotografía sale plana y desaturada.', 'Por eso tantas ediciones cuidadosas en Adobe RGB se ven apagadas en la web: publicadas sin convertirlas primero a sRGB.', 'Respeta el perfil, convierte al exportar, y el espacio entrega exactamente lo que prometió en 1998.', 'A continuación, el maximalista: ProPhoto RGB, que empuja los primarios mucho más allá del compromiso de Adobe.']]


IT = [['Nel 1998, i fotografi affrontavano una discrepanza silenziosa.', "Il loro spazio di lavoro era sRGB, costruito per i monitor e il web giovane — ma la macchina da stampa, all'altro capo del flusso di lavoro, poteva stampare colori che sRGB semplicemente non conteneva.", 'Il buco stava nei ciani e nei verdi: turchesi saturi in una foto di prodotto, verdi profondi in un paesaggio, tagliati via perché i numeri finivano lo spazio prima della stampa.', 'Adobe Systems costruì la sua risposta quello stesso anno: Adobe RGB, 1998 — uno spazio di lavoro per la fotografia e la stampa, disegnato per contenere la maggior parte dei colori che una stampa CMYK può produrre, con primari che un monitor può ancora mostrare.'], ['Sorprendentemente, si muove un solo primario.', 'Il rosso resta a 0,64, 0,33, e il blu resta a 0,15, 0,06 — esattamente come in sRGB.', 'Il verde salta da 0,30, 0,60 a 0,21, 0,71, molto più vicino al luogo spettrale, i colori puri al bordo della visione.', 'Il punto di bianco resta D65.', 'Anche il trasferimento è più semplice di sRGB: una sola legge di potenza pura — gamma 563/256, 2,1992, in pratica 2,2 — senza piede in linea retta vicino al nero.', "Sul diagramma di cromaticità, quell'unico angolo spostato allunga il triangolo da circa il 35,9 % dell'area visibile a circa il 52,1 %."], ["Quell'allungamento è tutto l'accordo — e si ferma dove si ferma di proposito.", 'Uno spazio molto più ampio spalma i suoi passi a otto bit così finemente che le sfumature lisce si rompono in bande visibili.', 'Adobe RGB è abbastanza grande da contenere la stampa, e abbastanza piccolo perché la codifica a otto bit gli sopravviva ancora.', 'Il suo display di riferimento è anche più luminoso: bianco a 160 candele per metro quadrato, il doppio delle 80 di sRGB.', "Ed è uno spazio di lavoro, non una cattura di scena: una codifica riferita all'uscita — colori già resi per un display o una stampa, non misure grezze di una scena."], ["C'è una condizione, e romperla è l'errore classico.", "Un file Adobe RGB significa ciò che dice solo se ogni programma della catena rispetta il suo profilo ICC — l'etichetta che dice ai numeri in quale spazio vivono.", 'Togli il profilo, o ignoralo, e gli stessi numeri vengono letti come sRGB: i verdi e i ciani ad ampia gamma vengono schiacciati nel triangolo più piccolo, e la fotografia esce piatta e desaturata.', 'Ecco perché tante modifiche Adobe RGB curate sembrano spente sul web: pubblicate senza convertirle prima in sRGB.', "Rispetta il profilo, converti all'esportazione, e lo spazio mantiene esattamente ciò che prometteva nel 1998.", 'Poi, il massimalista: ProPhoto RGB, che spinge i primari ben oltre il compromesso di Adobe.']]


PT_BR = [['Em 1998, os fotógrafos enfrentavam um descompasso silencioso.', 'O espaço de trabalho deles era o sRGB, feito para monitores e para a web jovem — mas a gráfica, na outra ponta do fluxo de trabalho, conseguia imprimir cores que o sRGB simplesmente não continha.', 'O buraco ficava nos cianos e nos verdes: turquesas saturados numa foto de produto, verdes profundos numa paisagem, cortados porque os números ficaram sem espaço antes da gráfica.', 'A Adobe Systems construiu sua resposta naquele mesmo ano: Adobe RGB, 1998 — um espaço de trabalho para fotografia e impressão, desenhado para conter a maioria das cores que uma gráfica CMYK consegue produzir, com primárias que um monitor ainda consegue mostrar.'], ['Surpreendentemente, só uma primária se move.', 'O vermelho fica em 0,64, 0,33, e o azul fica em 0,15, 0,06 — exatamente como no sRGB.', 'O verde salta de 0,30, 0,60 para 0,21, 0,71, muito mais perto do lugar espectral, as cores puras na borda da visão.', 'O ponto branco continua D65.', 'A transferência também é mais simples que a do sRGB: uma única lei de potência pura — gama 563/256, 2,1992, na prática 2,2 — sem pé em linha reta perto do preto.', 'No diagrama de cromaticidade, esse único canto movido estica o triângulo de cerca de 35,9% da área visível para cerca de 52,1%.'], ['Esse esticamento é todo o acordo — e ele para onde para de propósito.', 'Um espaço muito mais amplo espalha seus passos de oito bits tão finamente que gradientes suaves se quebram em faixas visíveis.', 'O Adobe RGB é grande o bastante para conter a gráfica, e pequeno o bastante para que a codificação de oito bits ainda sobreviva a ele.', 'Sua tela de referência também é mais brilhante: branco a 160 candelas por metro quadrado, o dobro das 80 do sRGB.', 'E ele é um espaço de trabalho, não uma captura de cena: uma codificação referida à saída — cores já renderizadas para uma tela ou uma gráfica, não medições brutas de uma cena.'], ['Há uma condição, e quebrá-la é o erro clássico.', 'Um arquivo Adobe RGB só significa o que diz se cada programa da cadeia respeitar seu perfil ICC — o rótulo que diz aos números em que espaço eles vivem.', 'Remova o perfil, ou ignore-o, e os mesmos números são lidos como sRGB: os verdes e cianos de gama ampla são espremidos no triângulo menor, e a fotografia sai plana e dessaturada.', 'É por isso que tantas edições cuidadosas em Adobe RGB parecem sem graça na web: publicadas sem converter primeiro para sRGB.', 'Respeite o perfil, converta na exportação, e o espaço entrega exatamente o que prometeu em 1998.', 'A seguir, o maximalista: ProPhoto RGB, que empurra as primárias muito além do compromisso da Adobe.']]


PT_PT = [['Em 1998, os fotógrafos enfrentavam um desfasamento silencioso.', 'O espaço de trabalho deles era o sRGB, feito para monitores e para a web jovem — mas a tipografia, na outra ponta do fluxo de trabalho, conseguia imprimir cores que o sRGB simplesmente não continha.', 'O buraco ficava nos cianos e nos verdes: turquesas saturados numa fotografia de produto, verdes profundos numa paisagem, cortados porque os números ficaram sem espaço antes da tipografia.', 'A Adobe Systems construiu a sua resposta nesse mesmo ano: Adobe RGB, 1998 — um espaço de trabalho para fotografia e impressão, desenhado para conter a maioria das cores que uma tipografia CMYK consegue produzir, com primárias que um ecrã ainda consegue mostrar.'], ['Surpreendentemente, só uma primária se move.', 'O vermelho fica em 0,64, 0,33, e o azul fica em 0,15, 0,06 — exatamente como no sRGB.', 'O verde salta de 0,30, 0,60 para 0,21, 0,71, muito mais perto do lugar espetral, as cores puras na orla da visão.', 'O ponto branco continua a ser D65.', 'A transferência também é mais simples do que a do sRGB: uma única lei de potência pura — gama 563/256, 2,1992, na prática 2,2 — sem pé em linha reta perto do preto.', 'No diagrama de cromaticidade, esse único canto movido estica o triângulo de cerca de 35,9% da área visível para cerca de 52,1%.'], ['Esse esticamento é todo o acordo — e ele para onde para de propósito.', 'Um espaço muito mais amplo espalha os seus passos de oito bits tão finamente que os gradientes suaves se quebram em faixas visíveis.', 'O Adobe RGB é grande o bastante para conter a tipografia, e pequeno o bastante para que a codificação de oito bits ainda lhe sobreviva.', 'O seu ecrã de referência também é mais brilhante: branco a 160 candelas por metro quadrado, o dobro das 80 do sRGB.', 'E ele é um espaço de trabalho, não uma captura de cena: uma codificação referida à saída — cores já renderizadas para um ecrã ou uma tipografia, não medições em bruto de uma cena.'], ['Há uma condição, e quebrá-la é o erro clássico.', 'Um ficheiro Adobe RGB só significa o que diz se cada programa da cadeia respeitar o seu perfil ICC — a etiqueta que diz aos números em que espaço eles vivem.', 'Remova o perfil, ou ignore-o, e os mesmos números são lidos como sRGB: os verdes e cianos de gama ampla são espremidos no triângulo mais pequeno, e a fotografia sai plana e dessaturada.', 'É por isso que tantas edições cuidadosas em Adobe RGB parecem baças na web: publicadas sem converter primeiro para sRGB.', 'Respeite o perfil, converta na exportação, e o espaço entrega exatamente o que prometeu em 1998.', 'A seguir, o maximalista: ProPhoto RGB, que empurra as primárias muito para lá do compromisso da Adobe.']]


ZH = [['一九九八年,摄影师们面对着一种悄无声息的不匹配。', '他们的工作空间是sRGB,为显示器和年轻的网络而建——但工作流程另一端的印刷机,能印出sRGB根本不包含的颜色。', '缺口就在青色和绿色:产品照片里饱和的蓝绿色,风景里深沉的绿色,都被裁掉了,因为数字先于印刷机用完了空间。', 'Adobe Systems在同一年给出了答案:Adobe RGB,一九九八——一个为摄影和印刷而设的工作空间,旨在容纳CMYK印刷机能印出的大多数颜色,而其原色又是显示器仍然能够显示的。'], ['令人惊讶的是,只有一个原色移动。', '红色停留在0.64,0.33,蓝色停留在0.15,0.06——与sRGB完全相同。', '绿色从0.30,0.60跃升到0.21,0.71,离光谱轨迹近得多,那是视觉边缘的纯色。', '白点仍然是D65。', '传递函数也比sRGB更简单:一条纯幂律——伽马563/256,2.1992,实际上就是2.2——在黑色附近没有直线趾部。', '在色度图上,这一个移动的角把三角形从可见面积的约35.9%拉伸到约52.1%。'], ['这次拉伸就是整个交易——而且它故意停在那里。', '一个大得多的空间会把它的八位步长摊得太薄,以至于平滑的渐变会断裂成可见的条带。', 'Adobe RGB大到足以容纳印刷,又小到足以让八位编码仍然承受得住。', '它的参考显示器也更亮:白点为每平方米160坎德拉,是sRGB的80的两倍。', '而且它是一个工作空间,不是场景捕获:一种输出参考的编码——已经为显示器或印刷机渲染好的颜色,而不是场景的原始测量。'], ['有一个条件,而打破它就是那个经典错误。', '一个Adobe RGB文件只有在链条中的每个程序都尊重它的ICC配置文件时,才意味着它所说的内容——那个标签告诉数字它们生活在哪个空间。', '剥掉配置文件,或者忽略它,同样的数字就会被当作sRGB读取:宽色域的绿色和青色被挤进更小的三角形,照片变得平淡而去饱和。', '这就是为什么那么多精心的Adobe RGB编辑在网上看起来黯淡无光:发布之前没有先转换到sRGB。', '尊重配置文件,导出时转换,这个空间就会兑现它在一九九八年许下的承诺。', '接下来,是极端主义者:ProPhoto RGB,它把原色推得远远超过Adobe的妥协。']]


PA = [['1998 ਵਿੱਚ, ਫੋਟੋਗ੍ਰਾਫ਼ਰਾਂ ਨੂੰ ਇੱਕ ਚੁੱਪ ਅਸੰਗਤੀ ਦਾ ਸਾਹਮਣਾ ਕਰਨਾ ਪਿਆ।', 'ਉਨ੍ਹਾਂ ਦੀ ਕਾਰਜ ਥਾਂ sRGB ਸੀ, ਮਾਨੀਟਰਾਂ ਅਤੇ ਨੌਜਵਾਨ ਵੈੱਬ ਲਈ ਬਣੀ — ਪਰ ਵਰਕਫਲੋ ਦੇ ਦੂਜੇ ਸਿਰੇ ਤੇ ਛਾਪਾਖਾਨਾ ਉਹ ਰੰਗ ਛਾਪ ਸਕਦਾ ਸੀ ਜੋ sRGB ਵਿੱਚ ਸਿਰਫ਼ ਸਨ ਹੀ ਨਹੀਂ।', 'ਛੇਕ ਸਿਆਨਾਂ ਅਤੇ ਹਰਿਆਂ ਵਿੱਚ ਸੀ: ਇੱਕ ਉਤਪਾਦ ਫੋਟੋ ਵਿੱਚ ਸੰਤ੍ਰਿਪਤ ਟੀਲ, ਇੱਕ ਲੈਂਡਸਕੇਪ ਵਿੱਚ ਡੂੰਘੇ ਹਰੇ, ਕੱਟੇ ਗਏ ਕਿਉਂਕਿ ਨੰਬਰ ਪ੍ਰੈੱਸ ਤੋਂ ਪਹਿਲਾਂ ਥਾਂ ਤੋਂ ਬਾਹਰ ਹੋ ਗਏ।', 'Adobe Systems ਨੇ ਉਸੇ ਸਾਲ ਆਪਣਾ ਜਵਾਬ ਬਣਾਇਆ: Adobe RGB, 1998 — ਫੋਟੋਗ੍ਰਾਫ਼ੀ ਅਤੇ ਛਪਾਈ ਲਈ ਇੱਕ ਕਾਰਜ ਥਾਂ, ਇੱਕ CMYK ਪ੍ਰੈੱਸ ਜੋ ਰੰਗ ਪੈਦਾ ਕਰ ਸਕਦੀ ਹੈ ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਜ਼ਿਆਦਾਤਰ ਨੂੰ ਰੱਖਣ ਲਈ ਬਣਾਈ ਗਈ, ਉਨ੍ਹਾਂ ਪ੍ਰਾਇਮਰੀਆਂ ਵਿੱਚ ਜੋ ਇੱਕ ਮਾਨੀਟਰ ਅਜੇ ਵੀ ਦਿਖਾ ਸਕਦਾ ਹੈ।'], ['ਹੈਰਾਨੀ ਦੀ ਗੱਲ ਹੈ, ਸਿਰਫ਼ ਇੱਕ ਪ੍ਰਾਇਮਰੀ ਹਿੱਲਦੀ ਹੈ।', 'ਲਾਲ 0.64, 0.33 ਤੇ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਨੀਲਾ 0.15, 0.06 ਤੇ ਰਹਿੰਦਾ ਹੈ — ਬਿਲਕੁਲ sRGB ਵਾਂਗ।', 'ਹਰਾ 0.30, 0.60 ਤੋਂ 0.21, 0.71 ਤੇ ਛਾਲ ਮਾਰਦਾ ਹੈ, ਸਪੈਕਟ੍ਰਲ ਲੋਕਸ ਦੇ ਬਹੁਤ ਨੇੜੇ, ਦ੍ਰਿਸ਼ਟੀ ਦੇ ਕਿਨਾਰੇ ਤੇ ਸ਼ੁੱਧ ਰੰਗ।', 'ਸਫ਼ੈਦ ਬਿੰਦੂ D65 ਹੀ ਰਹਿੰਦਾ ਹੈ।', 'ਟ੍ਰਾਂਸਫਰ ਵੀ sRGB ਨਾਲੋਂ ਸਰਲ ਹੈ: ਇੱਕ ਸ਼ੁੱਧ ਪਾਵਰ ਨਿਯਮ — ਗਾਮਾ 563/256, 2.1992, ਅਮਲ ਵਿੱਚ 2.2 — ਕਾਲੇ ਦੇ ਨੇੜੇ ਕੋਈ ਸਿੱਧੀ-ਲਕੀਰ ਟੋ ਨਹੀਂ।', 'ਕ੍ਰੋਮੈਟਿਸਿਟੀ ਡਾਇਗ੍ਰਾਮ ਤੇ, ਉਹ ਇੱਕ ਹਿੱਲਿਆ ਕੋਨਾ ਤਿਕੋਣ ਨੂੰ ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਖੇਤਰ ਦੇ ਲਗਭਗ 35.9 ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਲਗਭਗ 52.1 ਪ੍ਰਤੀਸ਼ਤ ਤੱਕ ਖਿੱਚਦਾ ਹੈ।'], ['ਉਹ ਖਿੱਚ ਹੀ ਸਾਰਾ ਸੌਦਾ ਹੈ — ਅਤੇ ਇਹ ਜਿੱਥੇ ਰੁਕਦੀ ਹੈ, ਜਾਣਬੁੱਝ ਕੇ ਰੁਕਦੀ ਹੈ।', 'ਇੱਕ ਬਹੁਤ ਵੱਡੀ ਥਾਂ ਆਪਣੇ ਅੱਠ-ਬਿੱਟ ਕਦਮਾਂ ਨੂੰ ਇੰਨਾ ਪਤਲਾ ਫੈਲਾਉਂਦੀ ਹੈ ਕਿ ਨਿਰਵਿਘਨ ਗ੍ਰੇਡੀਐਂਟ ਦਿਖਾਈ ਦੇਣ ਵਾਲੀਆਂ ਪੱਟੀਆਂ ਵਿੱਚ ਟੁੱਟ ਜਾਂਦੇ ਹਨ।', 'Adobe RGB ਪ੍ਰੈੱਸ ਨੂੰ ਰੱਖਣ ਲਈ ਕਾਫ਼ੀ ਵੱਡਾ ਹੈ, ਅਤੇ ਇੰਨਾ ਛੋਟਾ ਹੈ ਕਿ ਅੱਠ-ਬਿੱਟ ਏਨਕੋਡਿੰਗ ਅਜੇ ਵੀ ਇਸ ਤੋਂ ਬਚ ਜਾਂਦੀ ਹੈ।', 'ਇਸ ਦਾ ਹਵਾਲਾ ਡਿਸਪਲੇ ਵੀ ਚਮਕਦਾਰ ਹੈ: ਸਫ਼ੈਦ 160 ਕੈਂਡੇਲਾ ਪ੍ਰਤੀ ਵਰਗ ਮੀਟਰ ਤੇ, sRGB ਦੇ 80 ਦਾ ਦੁੱਗਣਾ।', 'ਅਤੇ ਇਹ ਇੱਕ ਕਾਰਜ ਥਾਂ ਹੈ, ਕੋਈ ਦ੍ਰਿਸ਼ ਕੈਪਚਰ ਨਹੀਂ: ਇੱਕ ਆਉਟਪੁੱਟ-ਰੈਫਰਡ ਏਨਕੋਡਿੰਗ — ਰੰਗ ਪਹਿਲਾਂ ਹੀ ਇੱਕ ਡਿਸਪਲੇ ਜਾਂ ਪ੍ਰੈੱਸ ਲਈ ਰੈਂਡਰ ਕੀਤੇ ਹੋਏ, ਕਿਸੇ ਦ੍ਰਿਸ਼ ਦੇ ਕੱਚੇ ਮਾਪ ਨਹੀਂ।'], ['ਇੱਕ ਸ਼ਰਤ ਹੈ, ਅਤੇ ਇਸ ਨੂੰ ਤੋੜਨਾ ਕਲਾਸਿਕ ਗਲਤੀ ਹੈ।', 'ਇੱਕ Adobe RGB ਫ਼ਾਈਲ ਸਿਰਫ਼ ਉਹੀ ਮਤਲਬ ਰੱਖਦੀ ਹੈ ਜੋ ਇਹ ਕਹਿੰਦੀ ਹੈ ਜੇ ਲੜੀ ਦਾ ਹਰ ਪ੍ਰੋਗਰਾਮ ਇਸ ਦੇ ICC ਪ੍ਰੋਫ਼ਾਈਲ ਦਾ ਸਤਕਾਰ ਕਰੇ — ਉਹ ਲੇਬਲ ਜੋ ਨੰਬਰਾਂ ਨੂੰ ਦੱਸਦਾ ਹੈ ਕਿ ਉਹ ਕਿਸ ਥਾਂ ਵਿੱਚ ਰਹਿੰਦੇ ਹਨ।', 'ਪ੍ਰੋਫ਼ਾਈਲ ਹਟਾਓ, ਜਾਂ ਇਸ ਨੂੰ ਨਜ਼ਰਅੰਦਾਜ਼ ਕਰੋ, ਅਤੇ ਉਹੀ ਨੰਬਰ sRGB ਵਜੋਂ ਪੜ੍ਹੇ ਜਾਂਦੇ ਹਨ: ਵੱਡੇ-ਗੈਮਟ ਹਰੇ ਅਤੇ ਸਿਆਨ ਛੋਟੀ ਤਿਕੋਣ ਵਿੱਚ ਨਿਚੋੜੇ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਫੋਟੋਗ੍ਰਾਫ਼ ਫਿੱਕੀ ਅਤੇ ਅਸੰਤ੍ਰਿਪਤ ਨਿਕਲਦੀ ਹੈ।', 'ਇਸੇ ਲਈ ਇੰਨੀਆਂ ਸਾਵਧਾਨ Adobe RGB ਸੰਪਾਦਨਾਂ ਵੈੱਬ ਤੇ ਫਿੱਕੀਆਂ ਲੱਗਦੀਆਂ ਹਨ: ਪਹਿਲਾਂ sRGB ਵਿੱਚ ਬਦਲੇ ਬਿਨਾਂ ਪੋਸਟ ਕੀਤੀਆਂ ਗਈਆਂ।', 'ਪ੍ਰੋਫ਼ਾਈਲ ਦਾ ਸਤਕਾਰ ਕਰੋ, ਨਿਰਯਾਤ ਤੇ ਬਦਲੋ, ਅਤੇ ਥਾਂ ਬਿਲਕੁਲ ਉਹੀ ਦਿੰਦੀ ਹੈ ਜਿਸ ਦਾ ਵਾਅਦਾ ਇਸ ਨੇ 1998 ਵਿੱਚ ਕੀਤਾ ਸੀ।', 'ਅੱਗੇ, ਅਤਿਵਾਦੀ: ProPhoto RGB, ਜੋ ਪ੍ਰਾਇਮਰੀਆਂ ਨੂੰ Adobe ਦੇ ਸਮਝੌਤੇ ਤੋਂ ਬਹੁਤ ਅੱਗੇ ਧੱਕਦਾ ਹੈ।']]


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
        with open(os.path.join(SUBS, f"adobe-rgb.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "adobe-rgb.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Colors the Press Could Print', 2: 'One Primary Moves', 3: 'Big Enough, Small Enough', 4: 'The Profile Trap'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Adobe RGB? ({NAMES[lang]})",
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
