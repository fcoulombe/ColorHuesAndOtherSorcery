"""Subtitles for the scRGB episode — What is scRGB? (Ep132)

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

Outputs: subtitles/cielab.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/cielab.en.studio.srt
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





FR = [["sRGB est le langage couleur de l'écran de tous les jours, et c'est une cour clôturée.", 'Chaque canal va de zéro à un : rien de plus sombre que le noir, rien de plus brillant que le blanc, et aucune couleur hors du triangle que dessinent ses trois primaires.', 'Cette clôture convenait aux pages web et aux écrans de bureau pour lesquels sRGB a été conçu.', 'Elle ne convient pas à un coucher de soleil qui éclipse le moniteur, ni à un vert laser saturé que le triangle ne contient tout simplement pas.', 'Poussez une couleur au-delà de la clôture et les nombres se coupent : la luminosité en trop et la couleur en trop sont simplement jetées.', 'La solution évidente serait de nouvelles primaires et une nouvelle norme.', 'Microsoft et Hewlett-Packard en ont choisi une plus étrange.'], ['Ils ont gardé les poteaux de la clôture et retiré la clôture.', "scRGB, normalisé sous le nom d'IEC 61966-2-2 en 2003, utilise exactement les primaires de sRGB — les mêmes chromaticités rouge, verte et bleue, le même blanc D65.", "Ce qui change, c'est la droite des nombres.", "Les valeurs sont de la lumière linéaire — aucune courbe gamma dans l'encodage de base — et elles ont le droit de descendre sous zéro et de monter au-dessus de un.", 'Une composante négative semble impossible — moins que pas de rouge — mais mélangée à du vert et du bleu positifs, elle tombe sur des couleurs réelles hors du triangle sRGB, des couleurs que la clôture gardait dehors.', 'Et au-dessus de un, les mêmes nombres continuent de grimper vers une luminosité que sRGB ne peut pas dire.'], ["L'échelle a besoin d'une ancre, et scRGB emprunte celle de la famille : le blanc à un, un, un est la luminance d'affichage de référence — quatre-vingts candelas par mètre carré, quatre-vingts nits.", "La grande plage dynamique n'est donc pas une nouvelle échelle, juste de plus grands nombres : une valeur de douze et demi vaut mille nits.", 'La norme définit deux encodages.', 'Le principal stocke seize bits par canal, répartis pour que les nombres aillent de moins un demi à juste sous sept et demi.', "Environ quatre-vingts pour cent des combinaisons que cet encodage peut écrire décrivent des couleurs imaginaires qu'aucun œil ne peut voir.", 'La seconde forme, scRGB-nl, comprime la même plage en douze bits par canal en réutilisant la courbe de transfert de sRGB, étendue symétriquement sous zéro.'], ["scRGB est d'abord arrivé dans GDI+ avec Windows Vista, et la prise en charge du quarante-huit bits a suivi dans des composants de Windows 7 — Direct3D, le Windows Imaging Component et le Windows Color System.", "Son vrai foyer aujourd'hui, c'est le bureau Windows à grande plage dynamique.", 'Le compositeur mélange les fenêtres en scRGB en demi-flottant — primaires Rec 709 linéaires, valeurs bien au-delà des encodages entiers — pour que les hautes lumières survivent au voyage vers un écran HDR.', "C'est le même marché que l'ACEScg de l'épisode précédent a conclu pour le cinéma : garder les primaires que tout le monde a déjà, rester linéaire, et laisser les nombres sortir de la plage.", "Ensuite, l'atlas passe des espaces de travail au compactage des images — avec YCoCg."]]


ES = [['sRGB es el lenguaje de color de la pantalla cotidiana, y es un patio cercado.', 'Cada canal va de cero a uno: nada más oscuro que el negro, nada más brillante que el blanco, y ningún color fuera del triángulo que dibujan sus tres primarios.', 'Esa cerca estaba bien para las páginas web y las pantallas de oficina para las que se creó sRGB.', 'No está bien para una puesta de sol que supera en brillo al monitor, ni para un verde láser saturado que el triángulo simplemente no contiene.', 'Empuja un color más allá de la cerca y los números se recortan: el brillo extra y el color extra simplemente se tiran.', 'La solución obvia serían primarios nuevos y un estándar nuevo.', 'Microsoft y Hewlett-Packard eligieron una más extraña.'], ['Mantuvieron los postes de la cerca y quitaron la cerca.', 'scRGB, estandarizado como IEC 61966-2-2 en 2003, usa exactamente los primarios de sRGB: las mismas cromaticidades roja, verde y azul, el mismo blanco D65.', 'Lo que cambia es la recta numérica.', 'Los valores son luz lineal —sin curva gamma en la codificación base— y pueden ir por debajo de cero y por encima de uno.', 'Un componente negativo suena imposible —menos que nada de rojo—, pero mezclado con verde y azul positivos cae en colores reales fuera del triángulo sRGB, colores que la cerca dejaba fuera.', 'Y por encima de uno, los mismos números siguen subiendo hacia un brillo que sRGB no puede decir.'], ['La escala necesita un ancla, y scRGB toma prestada la de la familia: el blanco en uno, uno, uno es la luminancia de pantalla de referencia —ochenta candelas por metro cuadrado, ochenta nits.', 'Así que el alto rango dinámico no es una escala nueva, solo números más grandes: un valor de doce punto cinco es mil nits.', 'El estándar define dos codificaciones.', 'La principal guarda dieciséis bits por canal, mapeados para que los números vayan de menos un medio a justo por debajo de siete punto cinco.', 'Alrededor del ochenta por ciento de las combinaciones que esa codificación puede escribir describen colores imaginarios que ningún ojo puede ver.', 'La segunda forma, scRGB-nl, comprime el mismo rango en doce bits por canal reutilizando la curva de transferencia de sRGB, extendida simétricamente por debajo de cero.'], ['scRGB llegó primero dentro de GDI+ con Windows Vista, y el soporte de cuarenta y ocho bits siguió en componentes de Windows 7 —Direct3D, el Windows Imaging Component y el Windows Color System.', 'Su verdadero hogar hoy es el escritorio Windows de alto rango dinámico.', 'El compositor mezcla las ventanas en scRGB de media precisión —primarios Rec 709 lineales, valores mucho más allá de las codificaciones enteras— para que las luces altas sobrevivan el viaje a una pantalla HDR.', 'Es el mismo trato que el ACEScg del episodio anterior hizo para el cine: conservar los primarios que todos ya tienen, mantenerse lineal y dejar que los números salgan del rango.', 'A continuación, el atlas pasa de los espacios de trabajo a comprimir imágenes —con YCoCg.']]


IT = [['sRGB è il linguaggio del colore dello schermo di tutti i giorni, ed è un cortile recintato.', 'Ogni canale va da zero a uno: niente di più scuro del nero, niente di più luminoso del bianco, e nessun colore fuori dal triangolo che disegnano le sue tre primarie.', 'Quel recinto andava bene per le pagine web e gli schermi da ufficio per cui sRGB è stato creato.', 'Non va bene per un tramonto che supera in luminosità il monitor, né per un verde laser saturo che il triangolo semplicemente non contiene.', 'Spingi un colore oltre il recinto e i numeri si tagliano: la luminosità extra e il colore extra vengono semplicemente buttati via.', 'La soluzione ovvia sarebbero primarie nuove e uno standard nuovo.', 'Microsoft e Hewlett-Packard ne hanno scelta una più strana.'], ['Hanno tenuto i pali del recinto e rimosso il recinto.', 'scRGB, standardizzato come IEC 61966-2-2 nel 2003, usa esattamente le primarie di sRGB — le stesse cromaticità rossa, verde e blu, lo stesso bianco D65.', 'Ciò che cambia è la retta dei numeri.', 'I valori sono luce lineare — nessuna curva gamma nella codifica di base — e possono scendere sotto zero e salire sopra uno.', 'Una componente negativa suona impossibile — meno di nessun rosso — ma mescolata con verde e blu positivi cade su colori reali fuori dal triangolo sRGB, colori che il recinto teneva fuori.', 'E sopra uno, gli stessi numeri continuano a salire verso una luminosità che sRGB non può dire.'], ["La scala ha bisogno di un'ancora, e scRGB prende in prestito quella della famiglia: il bianco a uno, uno, uno è la luminanza di riferimento del display — ottanta candele per metro quadrato, ottanta nit.", "Quindi l'alta gamma dinamica non è una scala nuova, solo numeri più grandi: un valore di dodici virgola cinque è mille nit.", 'Lo standard definisce due codifiche.', 'La principale memorizza sedici bit per canale, mappati in modo che i numeri vadano da meno un mezzo a poco sotto sette virgola cinque.', "Circa l'ottanta per cento delle combinazioni che quella codifica può scrivere descrive colori immaginari che nessun occhio può vedere.", 'La seconda forma, scRGB-nl, comprime lo stesso intervallo in dodici bit per canale riutilizzando la curva di trasferimento di sRGB, estesa simmetricamente sotto zero.'], ['scRGB è arrivato per la prima volta dentro GDI+ con Windows Vista, e il supporto a quarantotto bit è seguito nei componenti di Windows 7 — Direct3D, il Windows Imaging Component e il Windows Color System.', 'La sua vera casa oggi è il desktop Windows ad alta gamma dinamica.', 'Il compositore fonde le finestre in scRGB a mezza precisione — primarie Rec 709 lineari, valori ben oltre le codifiche intere — così che le alte luci sopravvivano al viaggio verso uno schermo HDR.', "È lo stesso patto che l'ACEScg dell'episodio precedente ha stretto per il cinema: tenere le primarie che tutti hanno già, restare lineari, e lasciare che i numeri escano dall'intervallo.", "Ora l'atlante passa dagli spazi di lavoro alla compressione delle immagini — con YCoCg."]]


PT_BR = [['O sRGB é a linguagem de cor da tela do dia a dia, e é um quintal cercado.', 'Cada canal vai de zero a um: nada mais escuro que o preto, nada mais brilhante que o branco, e nenhuma cor fora do triângulo que suas três primárias desenham.', 'Essa cerca servia bem para as páginas da web e as telas de escritório para as quais o sRGB foi criado.', 'Ela não serve para um pôr do sol que brilha mais que o monitor, nem para um verde laser saturado que o triângulo simplesmente não contém.', 'Empurre uma cor para além da cerca e os números são cortados: o brilho extra e a cor extra são simplesmente jogados fora.', 'A solução óbvia seria primárias novas e um padrão novo.', 'A Microsoft e a Hewlett-Packard escolheram uma mais estranha.'], ['Eles mantiveram os postes da cerca e removeram a cerca.', 'O scRGB, padronizado como IEC 61966-2-2 em 2003, usa exatamente as primárias do sRGB — as mesmas cromaticidades vermelha, verde e azul, o mesmo branco D65.', 'O que muda é a reta numérica.', 'Os valores são luz linear — nenhuma curva gama na codificação base — e podem descer abaixo de zero e subir acima de um.', 'Um componente negativo parece impossível — menos do que nenhum vermelho —, mas misturado com verde e azul positivos ele cai em cores reais fora do triângulo sRGB, cores que a cerca mantinha do lado de fora.', 'E acima de um, os mesmos números continuam subindo para um brilho que o sRGB não consegue dizer.'], ['A escala precisa de uma âncora, e o scRGB pega emprestada a da família: o branco em um, um, um é a luminância de referência da tela — oitenta candelas por metro quadrado, oitenta nits.', 'Então a alta faixa dinâmica não é uma escala nova, só números maiores: um valor de doze e meio é mil nits.', 'O padrão define duas codificações.', 'A principal guarda dezesseis bits por canal, mapeados para que os números vão de menos meio até logo abaixo de sete e meio.', 'Cerca de oitenta por cento das combinações que essa codificação consegue escrever descrevem cores imaginárias que nenhum olho pode ver.', 'A segunda forma, o scRGB-nl, comprime a mesma faixa em doze bits por canal reutilizando a curva de transferência do sRGB, estendida simetricamente abaixo de zero.'], ['O scRGB chegou primeiro dentro do GDI+ com o Windows Vista, e o suporte a quarenta e oito bits veio depois em componentes do Windows 7 — Direct3D, o Windows Imaging Component e o Windows Color System.', 'Seu lar de verdade hoje é a área de trabalho HDR do Windows.', 'O compositor mistura as janelas em scRGB de meia precisão — primárias Rec 709 lineares, valores muito além das codificações inteiras — para que os brilhos sobrevivam à viagem até uma tela HDR.', 'É o mesmo acordo que o ACEScg do episódio anterior fez para o cinema: manter as primárias que todos já têm, ficar linear e deixar os números saírem da faixa.', 'A seguir, o atlas passa dos espaços de trabalho para a compressão de imagens — com o YCoCg.']]


PT_PT = [['O sRGB é a linguagem de cor do ecrã do dia a dia, e é um quintal vedado.', 'Cada canal vai de zero a um: nada mais escuro do que o preto, nada mais brilhante do que o branco, e nenhuma cor fora do triângulo que as suas três primárias desenham.', 'Essa vedação servia bem para as páginas web e os ecrãs de escritório para os quais o sRGB foi criado.', 'Não serve para um pôr do sol que brilha mais do que o monitor, nem para um verde laser saturado que o triângulo simplesmente não contém.', 'Empurre uma cor para além da vedação e os números são cortados: o brilho extra e a cor extra são simplesmente deitados fora.', 'A solução óbvia seria primárias novas e uma norma nova.', 'A Microsoft e a Hewlett-Packard escolheram uma mais estranha.'], ['Mantiveram os postes da vedação e removeram a vedação.', 'O scRGB, normalizado como IEC 61966-2-2 em 2003, utiliza exatamente as primárias do sRGB — as mesmas cromaticidades vermelha, verde e azul, o mesmo branco D65.', 'O que muda é a reta numérica.', 'Os valores são luz linear — nenhuma curva gama na codificação base — e podem descer abaixo de zero e subir acima de um.', 'Uma componente negativa parece impossível — menos do que nenhum vermelho —, mas misturada com verde e azul positivos cai em cores reais fora do triângulo sRGB, cores que a vedação mantinha do lado de fora.', 'E acima de um, os mesmos números continuam a subir para um brilho que o sRGB não consegue dizer.'], ['A escala precisa de uma âncora, e o scRGB pede emprestada a da família: o branco em um, um, um é a luminância de referência do ecrã — oitenta candelas por metro quadrado, oitenta nits.', 'Logo, a gama dinâmica alta não é uma escala nova, apenas números maiores: um valor de doze e meio é mil nits.', 'A norma define duas codificações.', 'A principal guarda dezasseis bits por canal, mapeados para que os números vão de menos meio até logo abaixo de sete e meio.', 'Cerca de oitenta por cento das combinações que essa codificação consegue escrever descrevem cores imaginárias que nenhum olho pode ver.', 'A segunda forma, o scRGB-nl, comprime a mesma gama em doze bits por canal reutilizando a curva de transferência do sRGB, estendida simetricamente abaixo de zero.'], ['O scRGB chegou primeiro dentro do GDI+ com o Windows Vista, e o suporte a quarenta e oito bits veio depois em componentes do Windows 7 — Direct3D, o Windows Imaging Component e o Windows Color System.', 'A sua casa verdadeira hoje é o ambiente de trabalho HDR do Windows.', 'O compositor mistura as janelas em scRGB de meia precisão — primárias Rec 709 lineares, valores muito além das codificações inteiras — para que os brilhos sobrevivam à viagem até um ecrã HDR.', 'É o mesmo acordo que o ACEScg do episódio anterior fez para o cinema: manter as primárias que toda a gente já tem, ficar linear e deixar os números saírem da gama.', 'A seguir, o atlas passa dos espaços de trabalho para a compressão de imagens — com o YCoCg.']]


ZH = [['sRGB是日常屏幕的色彩语言,而它是一个围起来的院子。', '每个通道都从零到一:没有比黑更暗的,没有比白更亮的,也没有任何颜色能超出它的三原色画出的三角形。', '这道栅栏对sRGB为之设计的网页和办公屏幕来说足够好。', '但它对一个比显示器还亮的日落,或者三角形根本不包含的饱和激光绿,就不够了。', '把一个颜色推过栅栏,数值就会被削平:多余的亮度和多余的颜色就这样被扔掉。', '显而易见的修法会是新原色和新标准。', '微软和惠普选了一个更奇怪的。'], ['他们保留了栅栏的柱子,拆掉了栅栏。', 'scRGB在二零零三年被标准化为IEC 61966-2-2,它使用的正是sRGB的原色——相同的红、绿、蓝三色度,相同的D65白点。', '改变的是数轴。', '这些值是线性光——基础编码里没有伽马曲线——并且可以跑到零以下和一以上。', '一个负分量听起来不可能——比没有红色还少——但与正的绿色和蓝色混合后,它落在sRGB三角形之外的真实颜色上,是栅栏曾经挡在外面的颜色。', '而在一以上,同样的数字继续向sRGB说不出的亮度攀升。'], ['这个尺度需要一个锚点,而scRGB借用了家族的锚点:一、一、一的白色是参考显示亮度——每平方米八十坎德拉,八十尼特。', '所以高动态范围不是一把新尺子,只是更大的数字:十二点五的值就是一千尼特。', '这个标准定义了两种编码。', '主要的一种每通道存十六位,映射后数字从负二分之一跑到略低于七点五。', '这种编码能写出的组合中,大约百分之八十描述的是任何眼睛都看不见的虚构颜色。', '第二种形式scRGB-nl把同样的范围压进每通道十二位,方法是复用sRGB的传递曲线,并把它对称地扩展到零以下。'], ['scRGB最初随Windows Vista装在GDI+里出现,四十八位的支持随后进入Windows 7的组件——Direct3D、Windows Imaging Component和Windows Color System。', '它今天真正的家是Windows的高动态范围桌面。', '合成器用半浮点scRGB混合窗口——线性的Rec 709原色,数值远超整数编码——让高光在前往HDR屏幕的路上活下来。', '这和上一集的ACEScg为电影做的交易相同:保留大家已经有的原色,保持线性,让数字跑出范围。', '接下来,这本地图册从工作空间转向压缩图像——用YCoCg。']]


PA = [['sRGB ਹਰ ਰੋਜ਼ ਦੀ ਸਕ੍ਰੀਨ ਦੀ ਰੰਗ ਭਾਸ਼ਾ ਹੈ, ਅਤੇ ਇਹ ਇੱਕ ਵਾੜਿਆ ਹੋਇਆ ਵਿਹੜਾ ਹੈ।', 'ਹਰ ਚੈਨਲ ਜ਼ੀਰੋ ਤੋਂ ਇੱਕ ਤੱਕ ਚੱਲਦਾ ਹੈ: ਕਾਲੇ ਤੋਂ ਗੂੜ੍ਹਾ ਕੁਝ ਨਹੀਂ, ਸਫ਼ੈਦ ਤੋਂ ਚਮਕਦਾਰ ਕੁਝ ਨਹੀਂ, ਅਤੇ ਉਸ ਤਿਕੋਣ ਤੋਂ ਬਾਹਰ ਕੋਈ ਰੰਗ ਨਹੀਂ ਜੋ ਇਸ ਦੇ ਤਿੰਨ ਪ੍ਰਾਇਮਰੀ ਖਿੱਚਦੇ ਹਨ।', 'ਉਹ ਵਾੜ ਉਨ੍ਹਾਂ ਵੈੱਬ ਪੰਨਿਆਂ ਅਤੇ ਦਫ਼ਤਰੀ ਸਕ੍ਰੀਨਾਂ ਲਈ ਠੀਕ ਸੀ ਜਿਨ੍ਹਾਂ ਲਈ sRGB ਬਣਾਇਆ ਗਿਆ ਸੀ।', 'ਇਹ ਉਸ ਸੂਰਜ ਡੁੱਬਣ ਲਈ ਠੀਕ ਨਹੀਂ ਜੋ ਮਾਨੀਟਰ ਤੋਂ ਵੱਧ ਚਮਕਦਾ ਹੈ, ਨਾ ਹੀ ਉਸ ਸੰਤ੍ਰਿਪਤ ਲੇਜ਼ਰ ਹਰੇ ਲਈ ਜੋ ਤਿਕੋਣ ਵਿੱਚ ਸਿਰਫ਼ ਹੈ ਹੀ ਨਹੀਂ।', 'ਕਿਸੇ ਰੰਗ ਨੂੰ ਵਾੜ ਤੋਂ ਪਾਰ ਧੱਕੋ ਅਤੇ ਨੰਬਰ ਕੱਟ ਜਾਂਦੇ ਹਨ: ਵਾਧੂ ਚਮਕ ਅਤੇ ਵਾਧੂ ਰੰਗ ਬਸ ਸੁੱਟ ਦਿੱਤੇ ਜਾਂਦੇ ਹਨ।', 'ਸਪਸ਼ਟ ਹੱਲ ਨਵੇਂ ਪ੍ਰਾਇਮਰੀ ਅਤੇ ਇੱਕ ਨਵਾਂ ਮਿਆਰ ਹੁੰਦਾ।', 'Microsoft ਅਤੇ Hewlett-Packard ਨੇ ਇੱਕ ਅਜੀਬ ਜਿਹਾ ਚੁਣਿਆ।'], ['ਉਨ੍ਹਾਂ ਨੇ ਵਾੜ ਦੇ ਖੰਭੇ ਰੱਖੇ ਅਤੇ ਵਾੜ ਹਟਾ ਦਿੱਤੀ।', 'scRGB, ਜਿਸ ਨੂੰ 2003 ਵਿੱਚ IEC 61966-2-2 ਵਜੋਂ ਮਿਆਰੀ ਬਣਾਇਆ ਗਿਆ, sRGB ਦੇ ਬਿਲਕੁਲ ਉਹੀ ਪ੍ਰਾਇਮਰੀ ਵਰਤਦਾ ਹੈ — ਉਹੀ ਲਾਲ, ਹਰੀਆਂ ਅਤੇ ਨੀਲੀਆਂ ਰੰਗਤਾਂ, ਉਹੀ D65 ਸਫ਼ੈਦ।', 'ਜੋ ਬਦਲਦਾ ਹੈ ਉਹ ਨੰਬਰ ਰੇਖਾ ਹੈ।', 'ਮੁੱਲ ਰੇਖਿਕ ਰੋਸ਼ਨੀ ਹਨ — ਮੂਲ ਏਨਕੋਡਿੰਗ ਵਿੱਚ ਕੋਈ ਗਾਮਾ ਵਕਰ ਨਹੀਂ — ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਜ਼ੀਰੋ ਤੋਂ ਹੇਠਾਂ ਅਤੇ ਇੱਕ ਤੋਂ ਉੱਪਰ ਜਾਣ ਦੀ ਇਜਾਜ਼ਤ ਹੈ।', "ਇੱਕ ਨਕਾਰਾਤਮਕ ਹਿੱਸਾ ਅਸੰਭਵ ਲੱਗਦਾ ਹੈ — ਕੋਈ ਲਾਲ ਨਾ ਹੋਣ ਤੋਂ ਵੀ ਘੱਟ — ਪਰ ਸਕਾਰਾਤਮਕ ਹਰੇ ਅਤੇ ਨੀਲੇ ਨਾਲ ਮਿਲ ਕੇ ਇਹ sRGB ਤਿਕੋਣ ਤੋਂ ਬਾਹਰਲੇ ਅਸਲ ਰੰਗਾਂ 'ਤੇ ਜਾ ਪੈਂਦਾ ਹੈ, ਉਹ ਰੰਗ ਜਿਨ੍ਹਾਂ ਨੂੰ ਵਾੜ ਬਾਹਰ ਰੱਖਦੀ ਸੀ।", 'ਅਤੇ ਇੱਕ ਤੋਂ ਉੱਪਰ, ਉਹੀ ਨੰਬਰ ਉਸ ਚਮਕ ਵੱਲ ਚੜ੍ਹਦੇ ਰਹਿੰਦੇ ਹਨ ਜੋ sRGB ਕਹਿ ਨਹੀਂ ਸਕਦਾ।'], ["ਪੈਮਾਨੇ ਨੂੰ ਇੱਕ ਐਂਕਰ ਚਾਹੀਦਾ ਹੈ, ਅਤੇ scRGB ਪਰਿਵਾਰ ਵਾਲਾ ਉਧਾਰ ਲੈਂਦਾ ਹੈ: ਇੱਕ, ਇੱਕ, ਇੱਕ 'ਤੇ ਸਫ਼ੈਦ ਹਵਾਲਾ ਡਿਸਪਲੇ ਚਮਕ ਹੈ — ਅੱਸੀ ਕੈਂਡੇਲਾ ਪ੍ਰਤੀ ਵਰਗ ਮੀਟਰ, ਅੱਸੀ ਨਿਟ।", 'ਇਸ ਲਈ ਉੱਚ ਗਤੀਸ਼ੀਲ ਰੇਂਜ ਕੋਈ ਨਵਾਂ ਪੈਮਾਨਾ ਨਹੀਂ, ਸਿਰਫ਼ ਵੱਡੇ ਨੰਬਰ ਹਨ: ਬਾਰਾਂ ਪੁਆਇੰਟ ਪੰਜ ਦਾ ਮੁੱਲ ਇੱਕ ਹਜ਼ਾਰ ਨਿਟ ਹੈ।', 'ਮਿਆਰ ਦੋ ਏਨਕੋਡਿੰਗਾਂ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ।', 'ਮੁੱਖ ਵਾਲੀ ਹਰ ਚੈਨਲ ਲਈ ਸੋਲਾਂ ਬਿੱਟ ਰੱਖਦੀ ਹੈ, ਇਸ ਤਰ੍ਹਾਂ ਮੈਪ ਕੀਤੀ ਕਿ ਨੰਬਰ ਮਨਫ਼ੀ ਅੱਧੇ ਤੋਂ ਸੱਤ ਪੁਆਇੰਟ ਪੰਜ ਤੋਂ ਥੋੜ੍ਹਾ ਹੇਠਾਂ ਤੱਕ ਚੱਲਦੇ ਹਨ।', 'ਉਸ ਏਨਕੋਡਿੰਗ ਦੁਆਰਾ ਲਿਖੇ ਜਾ ਸਕਣ ਵਾਲੇ ਸੰਯੋਗਾਂ ਵਿੱਚੋਂ ਲਗਭਗ ਅੱਸੀ ਪ੍ਰਤੀਸ਼ਤ ਅਜਿਹੇ ਕਾਲਪਨਿਕ ਰੰਗ ਦੱਸਦੇ ਹਨ ਜੋ ਕੋਈ ਅੱਖ ਨਹੀਂ ਦੇਖ ਸਕਦੀ।', 'ਦੂਜੀ ਸ਼ਕਲ, scRGB-nl, ਉਸੇ ਰੇਂਜ ਨੂੰ ਹਰ ਚੈਨਲ ਲਈ ਬਾਰਾਂ ਬਿੱਟਾਂ ਵਿੱਚ ਨਿਚੋੜਦੀ ਹੈ, sRGB ਟ੍ਰਾਂਸਫਰ ਵਕਰ ਨੂੰ ਮੁੜ ਵਰਤ ਕੇ, ਜਿਸ ਨੂੰ ਜ਼ੀਰੋ ਤੋਂ ਹੇਠਾਂ ਸਮਰੂਪਤਾ ਨਾਲ ਵਧਾਇਆ ਗਿਆ ਹੈ।'], ['scRGB ਪਹਿਲਾਂ Windows Vista ਨਾਲ GDI+ ਦੇ ਅੰਦਰ ਆਇਆ, ਅਤੇ ਅਠਤਾਲੀ-ਬਿੱਟ ਸਮਰਥਨ Windows 7 ਦੇ ਹਿੱਸਿਆਂ ਵਿੱਚ ਆਇਆ — Direct3D, Windows Imaging Component ਅਤੇ Windows Color System।', 'ਇਸ ਦਾ ਅਸਲ ਘਰ ਅੱਜ Windows ਦਾ ਉੱਚ ਗਤੀਸ਼ੀਲ ਰੇਂਜ ਡੈਸਕਟਾਪ ਹੈ।', 'ਕੰਪੋਜ਼ੀਟਰ ਵਿੰਡੋਜ਼ ਨੂੰ ਅੱਧ-ਫਲੋਟ scRGB ਵਿੱਚ ਮਿਲਾਉਂਦਾ ਹੈ — ਰੇਖਿਕ Rec 709 ਪ੍ਰਾਇਮਰੀ, ਪੂਰਨ ਅੰਕ ਏਨਕੋਡਿੰਗਾਂ ਤੋਂ ਕਿਤੇ ਪਰੇ ਮੁੱਲ — ਤਾਂ ਜੋ ਹਾਈਲਾਈਟਸ HDR ਸਕ੍ਰੀਨ ਤੱਕ ਦੇ ਸਫ਼ਰ ਵਿੱਚ ਬਚ ਜਾਣ।', 'ਇਹ ਉਹੀ ਸੌਦਾ ਹੈ ਜੋ ਪਿਛਲੇ ਐਪੀਸੋਡ ਦੇ ACEScg ਨੇ ਫ਼ਿਲਮ ਲਈ ਕੀਤਾ ਸੀ: ਉਹ ਪ੍ਰਾਇਮਰੀ ਰੱਖੋ ਜੋ ਸਭ ਕੋਲ ਪਹਿਲਾਂ ਹੀ ਹਨ, ਰੇਖਿਕ ਰਹੋ, ਅਤੇ ਨੰਬਰਾਂ ਨੂੰ ਰੇਂਜ ਤੋਂ ਬਾਹਰ ਜਾਣ ਦਿਓ।', 'ਅੱਗੇ, ਐਟਲਸ ਕੰਮਕਾਜੀ ਥਾਵਾਂ ਤੋਂ ਤਸਵੀਰਾਂ ਨੂੰ ਨਿਚੋੜਨ ਵੱਲ ਮੁੜਦਾ ਹੈ — YCoCg ਨਾਲ।']]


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
        with open(os.path.join(SUBS, f"scrgb.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "scrgb.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Fence Around sRGB', 2: 'Same Primaries, Bigger Numbers', 3: 'One Is Eighty Nits', 4: 'The Desktop Goes Linear'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is scRGB? ({NAMES[lang]})",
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
