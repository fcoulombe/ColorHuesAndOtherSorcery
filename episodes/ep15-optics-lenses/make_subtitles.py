#!/usr/bin/env python3
# Translations in this file are an AI-assisted, file-in/file-out step:
# sentence-aligned text produced with an LLM (manual paste in/out by
# default; optional endpoint config in build-tools/llm_config.py).
"""Sentence-level subtitles for Episode 15 — Optic and Lenses, 7 languages.

English sentences come from panels.DISPLAY. Translations are sentence-
aligned 1:1 (same sentences/order/beats), following files/i18n/glossary.md
renderings where they exist (display/screen, color) and standard terms for
luminance / candela / exposure / f-number / white balance. Timing: word-
share within each beat (character count for zh), beat offsets cumulative
from the plain build. Outputs: script.<lang>.md (fr/es/it/pt/zh/pa) and
subtitles/ep15-optics-lenses.<lang>.srt for all 7 languages.
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402
SUBS = os.path.join(HERE, "subtitles")
os.makedirs(SUBS, exist_ok=True)
ATEMPO = 0.92
NB = 7


EN = [panels.split_sentences(t) for t in panels.DISPLAY]

FR = [
 ["Avant même de devenir des nombres, la couleur passe par du verre.",
  "Le plus souvent, la lumière traverse une lentille, ou plusieurs lentilles, et elles la courbent, la remodèlent, sur son chemin vers le capteur.",
  "Les lentilles sont intéressantes en elles-mêmes, et elles apportent leurs propres comportements de couleur.",
  "Alors avant les écrans et les fichiers, il nous faut le langage de la lumière elle-même, mesurée à la lentille."],
 ["Commençons par la luminance.",
  "La luminance est une mesure photométrique : l'intensité lumineuse par unité de surface d'une lumière qui voyage dans une direction donnée.",
  "Elle décrit la quantité de lumière qui traverse une surface particulière, qui en est émise ou qui s'y réfléchit, à l'intérieur d'un angle solide donné.",
  "Et ce n'est pas une idée vague.",
  "La conversion du rayonnement spectral en luminance suit une procédure normalisée par la CIE et l'ISO."],
 ["L'unité derrière tout cela, c'est la candela.",
  "La candela, symbole cd, est l'unité SI d'intensité lumineuse.",
  "Elle mesure la puissance lumineuse par unité d'angle solide, émise dans une direction particulière.",
  "Une bougie de cire ordinaire vous donne l'échelle : son intensité lumineuse vaut environ une candela.",
  "La luminance elle-même se mesure en candelas par mètre carré, aussi appelées nits, du latin nitere, briller."],
 ["L'exposition, c'est ce qui atterrit réellement sur le film ou le capteur : la quantité de lumière par unité de surface qui atteint une image du film, ou la surface d'un capteur d'image électronique.",
  "Trois choses la déterminent : la durée d'exposition, le nombre f de l'objectif, et la luminance de la scène.",
  "Elle se mesure en lux-secondes, et peut se calculer à partir de la valeur d'exposition, EV, et de la luminance de la scène dans une région choisie."],
 ["Ce nombre f mérite un examen plus attentif.",
  "Un nombre f mesure la capacité de collecte de lumière d'un système optique, comme un objectif d'appareil photo.",
  "C'est le rapport entre la distance focale du système et le diamètre de sa pupille d'entrée, son ouverture utile.",
  "Écrit f/N, il est sans dimension.",
  "Et il est la clé de trois choses à la fois : la profondeur de champ, la diffraction, et l'exposition d'une photographie."],
 ["La plage d'exposition, c'est l'étendue qu'un système peut capturer.",
  "Elle peut désigner la plage de sensibilité d'un film ou d'un capteur, ou la plage de luminosité de la scène elle-même.",
  "Elle s'exprime habituellement en stops, à partir du logarithme du rapport de contraste.",
  "La vidéo numérique moyenne couvre environ cinq stops et demi.",
  "Le film atteint environ quatorze stops.",
  "Changer votre exposition vous déplace à l'intérieur de cette plage.",
  "Cela ne change pas la plage elle-même."],
 ["Enfin, toutes les lumières n'ont pas la même couleur.",
  "La lumière du soleil est citée comme une lumière blanche pure.",
  "Certains luminaires domestiques donnent une lumière plus chaude, qui tend vers le jaune.",
  "La balance des blancs consiste à interpréter correctement ce signal lumineux, quand on le convertit en couleurs numériques.",
  "Souvent, le but est une peau d'apparence naturelle.",
  "Mais cela peut aussi être un outil créatif, utilisé pour pousser une certaine ambiance et un certain style."],
]
ES = [
 ["Antes de convertirse en números, el color pasa por el cristal.",
  "La mayoría de las veces, la luz viaja a través de una lente, o de muchas lentes, y ellas la doblan, la remodelan, en su camino hacia el sensor.",
  "Las lentes son interesantes por sí mismas, y traen sus propios comportamientos de color.",
  "Así que antes de las pantallas y los archivos, necesitamos el lenguaje de la propia luz, medida en la lente."],
 ["Empecemos con la luminancia.",
  "La luminancia es una medida fotométrica: la intensidad luminosa por unidad de área de la luz que viaja en una dirección dada.",
  "Describe cuánta luz atraviesa una zona determinada, es emitida desde ella o se refleja en ella, dentro de un ángulo sólido dado.",
  "Y no es una idea vaga.",
  "La conversión de la radiancia espectral en luminancia sigue un procedimiento normalizado por la CIE y la ISO."],
 ["La unidad detrás de eso es la candela.",
  "La candela, símbolo cd, es la unidad SI de intensidad luminosa.",
  "Mide la potencia luminosa por unidad de ángulo sólido, emitida en una dirección particular.",
  "Una vela de cera común te da la escala: su intensidad luminosa es aproximadamente una candela.",
  "La luminancia en sí se mide en candelas por metro cuadrado, también llamadas nits, del latín nitere, brillar."],
 ["La exposición es lo que realmente llega a la película o al sensor: la cantidad de luz por unidad de área que alcanza un fotograma de película, o la superficie de un sensor de imagen electrónico.",
  "Tres cosas la determinan: cuánto tiempo expones, el número f del objetivo, y la luminancia de la escena.",
  "Se mide en lux-segundos, y puede calcularse a partir del valor de exposición, EV, y la luminancia de la escena en una región elegida."],
 ["Ese número f merece una mirada más cercana.",
  "Un número f mide la capacidad de captación de luz de un sistema óptico, como un objetivo de cámara.",
  "Es la relación entre la distancia focal del sistema y el diámetro de su pupila de entrada, su apertura útil.",
  "Escrito como f/N, es adimensional.",
  "Y es clave para tres cosas a la vez: la profundidad de campo, la difracción, y la exposición de una fotografía."],
 ["El rango de exposición es el intervalo que un sistema puede capturar.",
  "Puede significar el rango de sensibilidad de una película o un sensor, o el rango de luminosidad de la propia escena.",
  "Suele expresarse en pasos, a partir del logaritmo de la relación de contraste.",
  "El vídeo digital medio cubre unos cinco pasos y medio.",
  "La película llega a unos catorce.",
  "Cambiar tu exposición te mueve dentro de ese rango.",
  "No cambia el rango en sí."],
 ["Por último, no todas las luces tienen el mismo color.",
  "La luz del sol se cita como luz blanca pura.",
  "Algunas luminarias domésticas dan una luz más cálida, que tiende al amarillo.",
  "El balance de blancos consiste en interpretar correctamente esa señal de luz, cuando la conviertes en colores digitales.",
  "A menudo, el objetivo es una piel de aspecto natural.",
  "Pero también puede ser una herramienta creativa, usada para impulsar un cierto ambiente y un cierto estilo."],
]
IT = [
 ["Prima di diventare numeri, il colore passa attraverso il vetro.",
  "Il più delle volte, la luce viaggia attraverso una lente, o molte lenti, ed esse la piegano, la rimodellano, nel suo cammino verso il sensore.",
  "Le lenti sono interessanti di per sé, e portano i propri comportamenti cromatici.",
  "Quindi prima di schermi e file, ci serve il linguaggio della luce stessa, misurata alla lente."],
 ["Partiamo dalla luminanza.",
  "La luminanza è una misura fotometrica: l'intensità luminosa per unità di area della luce che viaggia in una data direzione.",
  "Descrive quanta luce attraversa una particolare area, ne viene emessa o viene riflessa da essa, all'interno di un dato angolo solido.",
  "E non è un'idea vaga.",
  "La conversione dalla radianza spettrale alla luminanza segue una procedura standardizzata da CIE e ISO."],
 ["L'unità dietro tutto questo è la candela.",
  "La candela, simbolo cd, è l'unità SI di intensità luminosa.",
  "Misura la potenza luminosa per unità di angolo solido, emessa in una particolare direzione.",
  "Una comune candela di cera ti dà la scala: la sua intensità luminosa è circa una candela.",
  "La luminanza stessa si misura in candele per metro quadrato, dette anche nit, dal latino nitere, brillare."],
 ["L'esposizione è ciò che arriva davvero sulla pellicola o sul sensore: la quantità di luce per unità di area che raggiunge un fotogramma di pellicola, o la superficie di un sensore elettronico di immagine.",
  "Tre cose la determinano: per quanto tempo esponi, il numero f dell'obiettivo, e la luminanza della scena.",
  "Si misura in lux-secondi, e può essere calcolata dal valore di esposizione, EV, e dalla luminanza della scena in una regione scelta."],
 ["Quel numero f merita uno sguardo più attento.",
  "Un numero f misura la capacità di raccolta della luce di un sistema ottico, come un obiettivo fotografico.",
  "È il rapporto tra la lunghezza focale del sistema e il diametro della sua pupilla di ingresso, la sua apertura utile.",
  "Scritto come f/N, è adimensionale.",
  "Ed è la chiave di tre cose insieme: la profondità di campo, la diffrazione, e l'esposizione di una fotografia."],
 ["L'intervallo di esposizione è l'ampiezza che un sistema può catturare.",
  "Può indicare l'intervallo di sensibilità di una pellicola o di un sensore, o l'intervallo di luminosità della scena stessa.",
  "Di solito si esprime in stop, dal logaritmo del rapporto di contrasto.",
  "Il video digitale medio copre circa cinque stop e mezzo.",
  "La pellicola arriva a circa quattordici.",
  "Cambiare l'esposizione ti sposta dentro quell'intervallo.",
  "Non cambia l'intervallo stesso."],
 ["Infine, non tutte le luci hanno lo stesso colore.",
  "La luce del sole è citata come luce bianca pura.",
  "Alcuni apparecchi domestici danno una luce più calda, che tende al giallo.",
  "Il bilanciamento del bianco consiste nell'interpretare correttamente quel segnale luminoso, quando lo rimappi in colori digitali.",
  "Spesso, l'obiettivo è una pelle dall'aspetto naturale.",
  "Ma può anche essere uno strumento creativo, usato per spingere una certa atmosfera e un certo stile."],
]
PT = [
 ["Antes de se tornar números, a cor passa pelo vidro.",
  "Na maioria das vezes, a luz viaja através de uma lente, ou de muitas lentes, e elas dobram-na, remodelam-na, no seu caminho até o sensor.",
  "As lentes são interessantes por si só, e trazem os seus próprios comportamentos de cor.",
  "Então, antes de telas e arquivos, precisamos da linguagem da própria luz, medida na lente."],
 ["Comecemos pela luminância.",
  "A luminância é uma medida fotométrica: a intensidade luminosa por unidade de área da luz que viaja numa dada direção.",
  "Ela descreve quanta luz atravessa uma área particular, é emitida dela ou é refletida por ela, dentro de um dado ângulo sólido.",
  "E não é uma ideia vaga.",
  "A conversão da radiância espectral em luminância segue um procedimento padronizado pela CIE e pela ISO."],
 ["A unidade por trás disso é a candela.",
  "A candela, símbolo cd, é a unidade SI de intensidade luminosa.",
  "Ela mede a potência luminosa por unidade de ângulo sólido, emitida numa direção particular.",
  "Uma vela de cera comum dá-lhe a escala: a sua intensidade luminosa é aproximadamente uma candela.",
  "A própria luminância é medida em candelas por metro quadrado, também chamadas nits, do latim nitere, brilhar."],
 ["A exposição é o que realmente chega ao filme ou ao sensor: a quantidade de luz por unidade de área que atinge um quadro de filme, ou a superfície de um sensor eletrônico de imagem.",
  "Três coisas a determinam: por quanto tempo você expõe, o número f da lente, e a luminância da cena.",
  "Ela é medida em lux-segundos, e pode ser calculada a partir do valor de exposição, EV, e da luminância da cena numa região escolhida."],
 ["Esse número f merece um olhar mais atento.",
  "Um número f mede a capacidade de captação de luz de um sistema óptico, como uma lente de câmera.",
  "É a razão entre a distância focal do sistema e o diâmetro da sua pupila de entrada, a sua abertura útil.",
  "Escrito como f/N, é adimensional.",
  "E é a chave para três coisas ao mesmo tempo: a profundidade de campo, a difração, e a exposição de uma fotografia."],
 ["O intervalo de exposição é a amplitude que um sistema consegue capturar.",
  "Ele pode significar o intervalo de sensibilidade de um filme ou de um sensor, ou o intervalo de luminosidade da própria cena.",
  "Geralmente é expresso em stops, a partir do logaritmo da razão de contraste.",
  "O vídeo digital médio cobre cerca de cinco stops e meio.",
  "O filme chega a cerca de catorze.",
  "Mudar a sua exposição move você dentro desse intervalo.",
  "Não muda o intervalo em si."],
 ["Por fim, nem todas as luzes têm a mesma cor.",
  "A luz do sol é citada como luz branca pura.",
  "Algumas luminárias domésticas dão uma luz mais quente, tendendo para o amarelo.",
  "O equilíbrio de brancos consiste em interpretar corretamente esse sinal de luz, quando o remapeia para cores digitais.",
  "Frequentemente, o objetivo é uma pele de aspeto natural.",
  "Mas também pode ser uma ferramenta criativa, usada para impulsionar um certo ambiente e um certo estilo."],
]
ZH = [
 ["颜色在变成数字之前，先要穿过玻璃。",
  "大多数时候，光会穿过一片透镜，或许多片透镜，它们在光到达传感器的途中把它弯折、重塑。",
  "透镜本身就很有意思，而且它们带有自己的一套颜色行为。",
  "所以在显示器和文件之前，我们需要光本身的语言，在透镜处测量的语言。"],
 ["先从亮度说起。",
  "亮度是一种光度学度量：沿给定方向传播的光，每单位面积的光强。",
  "它描述有多少光穿过某个特定区域、从该区域发出或被该区域反射，并落入给定的立体角内。",
  "而且它不是一个含糊的概念。",
  "从光谱辐射亮度到亮度的转换，遵循 CIE 和 ISO 标准化的程序。"],
 ["这背后的单位是坎德拉。",
  "坎德拉，符号 cd，是光强的 SI 单位。",
  "它测量沿特定方向发出的、每单位立体角的光功率。",
  "一支普通的蜡烛就能让你感受到这个尺度：它的光强大约是一坎德拉。",
  "亮度本身以每平方米坎德拉为单位，也叫尼特，来自拉丁语 nitere，意为发光。"],
 ["曝光是真正落在胶片或传感器上的东西：到达一帧胶片或电子图像传感器表面的、每单位面积的光量。",
  "三样东西决定它：你曝光多久、镜头的 f 数、以及场景的亮度。",
  "它以勒克斯秒为单位测量，可以由曝光值 EV 和所选区域的场景亮度计算得出。"],
 ["这个 f 数值得仔细看看。",
  "f 数衡量一个光学系统（比如相机镜头）的集光能力。",
  "它是系统焦距与入瞳直径（即有效孔径）之比。",
  "写成 f/N，它是无量纲的。",
  "而且它同时是三样东西的关键：景深、衍射，以及一张照片的曝光。"],
 ["曝光范围是一个系统能够捕获的跨度。",
  "它可以指胶片或传感器的感光范围，也可以指场景本身的亮度范围。",
  "它通常以档为单位表示，来自对比度比值的对数。",
  "普通数字视频大约覆盖五档半。",
  "胶片大约能达到十四档。",
  "改变曝光只会让你在这个范围内移动。",
  "它不会改变范围本身。"],
 ["最后，并非所有光都有相同的颜色。",
  "阳光被引述为纯白光。",
  "一些家用灯具发出更暖的光，偏向黄色。",
  "白平衡就是在把光信号重新映射为数字颜色时，正确地解读它。",
  "通常，目标是自然的肤色。",
  "但它也可以是一种创作工具，用来推动某种氛围和某种风格。"],
]
PA = [
 ["ਰੰਗ ਦੇ ਨੰਬਰ ਬਣਨ ਤੋਂ ਪਹਿਲਾਂ, ਇਹ ਕੱਚ ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ।",
  "ਜ਼ਿਆਦਾਤਰ ਵਾਰ, ਰੌਸ਼ਨੀ ਇੱਕ ਲੈਂਸ, ਜਾਂ ਕਈ ਲੈਂਸਾਂ ਵਿੱਚੋਂ ਲੰਘਦੀ ਹੈ, ਅਤੇ ਉਹ ਸੈਂਸਰ ਵੱਲ ਜਾਂਦੇ ਹੋਏ ਇਸਨੂੰ ਮੋੜਦੇ, ਮੁੜ-ਆਕਾਰ ਦਿੰਦੇ ਹਨ।",
  "ਲੈਂਸ ਆਪਣੇ ਆਪ ਵਿੱਚ ਦਿਲਚਸਪ ਹਨ, ਅਤੇ ਉਹ ਆਪਣੇ ਰੰਗ ਵਿਹਾਰਾਂ ਦਾ ਸੈੱਟ ਲਿਆਉਂਦੇ ਹਨ।",
  "ਇਸ ਲਈ ਡਿਸਪਲੇ ਅਤੇ ਫ਼ਾਈਲਾਂ ਤੋਂ ਪਹਿਲਾਂ, ਸਾਨੂੰ ਰੌਸ਼ਨੀ ਦੀ ਆਪਣੀ ਭਾਸ਼ਾ ਚਾਹੀਦੀ ਹੈ, ਲੈਂਸ 'ਤੇ ਮਾਪੀ ਹੋਈ।"],
 ["ਲੂਮੀਨੈਂਸ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ।",
  "ਲੂਮੀਨੈਂਸ ਇੱਕ ਫੋਟੋਮੈਟ੍ਰਿਕ ਮਾਪ ਹੈ: ਦਿੱਤੀ ਦਿਸ਼ਾ ਵਿੱਚ ਜਾਂਦੀ ਰੌਸ਼ਨੀ ਦੀ ਪ੍ਰਤੀ ਇਕਾਈ ਖੇਤਰ ਚਮਕ ਤੀਬਰਤਾ।",
  "ਇਹ ਦੱਸਦਾ ਹੈ ਕਿ ਕਿੰਨੀ ਰੌਸ਼ਨੀ ਕਿਸੇ ਖਾਸ ਖੇਤਰ ਵਿੱਚੋਂ ਲੰਘਦੀ ਹੈ, ਉਸ ਤੋਂ ਨਿਕਲਦੀ ਹੈ, ਜਾਂ ਉਸ ਤੋਂ ਪ੍ਰਤੀਬਿੰਬਤ ਹੁੰਦੀ ਹੈ, ਦਿੱਤੇ ਠੋਸ ਕੋਣ ਦੇ ਅੰਦਰ।",
  "ਅਤੇ ਇਹ ਕੋਈ ਢਿੱਲਾ ਵਿਚਾਰ ਨਹੀਂ ਹੈ।",
  "ਸਪੈਕਟਰਲ ਰੇਡੀਐਂਸ ਤੋਂ ਲੂਮੀਨੈਂਸ ਵਿੱਚ ਤਬਦੀਲੀ CIE ਅਤੇ ISO ਦੁਆਰਾ ਮਿਆਰੀ ਬਣਾਈ ਪ੍ਰਕਿਰਿਆ ਦੀ ਪਾਲਣਾ ਕਰਦੀ ਹੈ।"],
 ["ਇਸਦੇ ਪਿੱਛੇ ਇਕਾਈ ਕੈਂਡੇਲਾ ਹੈ।",
  "ਕੈਂਡੇਲਾ, ਚਿੰਨ੍ਹ cd, ਚਮਕ ਤੀਬਰਤਾ ਦੀ SI ਇਕਾਈ ਹੈ।",
  "ਇਹ ਕਿਸੇ ਖਾਸ ਦਿਸ਼ਾ ਵਿੱਚ ਨਿਕਲੀ, ਪ੍ਰਤੀ ਠੋਸ ਕੋਣ ਚਮਕ ਸ਼ਕਤੀ ਨੂੰ ਮਾਪਦਾ ਹੈ।",
  "ਇੱਕ ਆਮ ਮੋਮਬੱਤੀ ਤੁਹਾਨੂੰ ਪੈਮਾਨਾ ਦਿੰਦੀ ਹੈ: ਇਸਦੀ ਚਮਕ ਤੀਬਰਤਾ ਲਗਭਗ ਇੱਕ ਕੈਂਡੇਲਾ ਹੈ।",
  "ਲੂਮੀਨੈਂਸ ਆਪਣੇ ਆਪ ਵਿੱਚ ਪ੍ਰਤੀ ਵਰਗ ਮੀਟਰ ਕੈਂਡੇਲਾ ਵਿੱਚ ਮਾਪੀ ਜਾਂਦੀ ਹੈ, ਜਿਸਨੂੰ ਨਿਟ ਵੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਲਾਤੀਨੀ nitere ਤੋਂ, ਚਮਕਣਾ।"],
 ["ਐਕਸਪੋਜ਼ਰ ਉਹ ਹੈ ਜੋ ਅਸਲ ਵਿੱਚ ਫਿਲਮ ਜਾਂ ਸੈਂਸਰ 'ਤੇ ਪੈਂਦਾ ਹੈ: ਫਿਲਮ ਦੇ ਫਰੇਮ, ਜਾਂ ਇਲੈਕਟ੍ਰਾਨਿਕ ਚਿੱਤਰ ਸੈਂਸਰ ਦੀ ਸਤਹ 'ਤੇ ਪਹੁੰਚਦੀ ਪ੍ਰਤੀ ਇਕਾਈ ਖੇਤਰ ਰੌਸ਼ਨੀ ਦੀ ਮਾਤਰਾ।",
  "ਤਿੰਨ ਚੀਜ਼ਾਂ ਇਸਨੂੰ ਤੈਅ ਕਰਦੀਆਂ ਹਨ: ਤੁਸੀਂ ਕਿੰਨੀ ਦੇਰ ਐਕਸਪੋਜ਼ ਕਰਦੇ ਹੋ, ਲੈਂਸ ਦਾ f-ਨੰਬਰ, ਅਤੇ ਦ੍ਰਿਸ਼ ਦੀ ਲੂਮੀਨੈਂਸ।",
  "ਇਹ ਲਕਸ-ਸਕਿੰਟਾਂ ਵਿੱਚ ਮਾਪਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਐਕਸਪੋਜ਼ਰ ਮੁੱਲ, EV, ਅਤੇ ਚੁਣੇ ਖੇਤਰ ਵਿੱਚ ਦ੍ਰਿਸ਼ ਲੂਮੀਨੈਂਸ ਤੋਂ ਗਿਣਿਆ ਜਾ ਸਕਦਾ ਹੈ।"],
 ["ਉਹ f-ਨੰਬਰ ਨੇੜਿਓਂ ਵੇਖਣ ਦੇ ਯੋਗ ਹੈ।",
  "ਇੱਕ f-ਨੰਬਰ ਕਿਸੇ ਆਪਟੀਕਲ ਸਿਸਟਮ, ਜਿਵੇਂ ਕੈਮਰਾ ਲੈਂਸ, ਦੀ ਰੌਸ਼ਨੀ ਇਕੱਠੀ ਕਰਨ ਦੀ ਸਮਰੱਥਾ ਨੂੰ ਮਾਪਦਾ ਹੈ।",
  "ਇਹ ਸਿਸਟਮ ਦੀ ਫੋਕਲ ਲੰਬਾਈ ਅਤੇ ਇਸਦੇ ਪ੍ਰਵੇਸ਼ ਪਿਊਪਲ ਦੇ ਵਿਆਸ, ਇਸਦੇ ਸਪਸ਼ਟ ਅਪਰਚਰ, ਦਾ ਅਨੁਪਾਤ ਹੈ।",
  "f/N ਵਜੋਂ ਲਿਖਿਆ, ਇਹ ਅਯਾਮ-ਰਹਿਤ ਹੈ।",
  "ਅਤੇ ਇਹ ਇੱਕੋ ਵਾਰ ਤਿੰਨ ਚੀਜ਼ਾਂ ਦੀ ਕੁੰਜੀ ਹੈ: ਫੀਲਡ ਦੀ ਡੂੰਘਾਈ, ਵਿਵਰਤਨ, ਅਤੇ ਫੋਟੋ ਦੀ ਐਕਸਪੋਜ਼ਰ।"],
 ["ਐਕਸਪੋਜ਼ਰ ਰੇਂਜ ਉਹ ਸਪੈਨ ਹੈ ਜੋ ਕੋਈ ਸਿਸਟਮ ਕੈਪਚਰ ਕਰ ਸਕਦਾ ਹੈ।",
  "ਇਸਦਾ ਮਤਲਬ ਫਿਲਮ ਜਾਂ ਸੈਂਸਰ ਦੀ ਸੰਵੇਦਨਸ਼ੀਲਤਾ ਰੇਂਜ ਹੋ ਸਕਦਾ ਹੈ, ਜਾਂ ਦ੍ਰਿਸ਼ ਦੀ ਆਪਣੀ ਚਮਕ ਰੇਂਜ।",
  "ਇਹ ਆਮ ਤੌਰ 'ਤੇ ਸਟਾਪਾਂ ਵਿੱਚ ਦਰਸਾਈ ਜਾਂਦੀ ਹੈ, ਕੰਟ੍ਰਾਸਟ ਅਨੁਪਾਤ ਦੇ ਲਘੂਗਣਕ ਤੋਂ।",
  "ਔਸਤ ਡਿਜੀਟਲ ਵੀਡੀਓ ਲਗਭਗ ਸਾਢੇ ਪੰਜ ਸਟਾਪ ਕਵਰ ਕਰਦੀ ਹੈ।",
  "ਫਿਲਮ ਲਗਭਗ ਚੌਦਾਂ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ।",
  "ਆਪਣੀ ਐਕਸਪੋਜ਼ਰ ਬਦਲਣਾ ਤੁਹਾਨੂੰ ਉਸ ਰੇਂਜ ਦੇ ਅੰਦਰ ਘੁੰਮਾਉਂਦਾ ਹੈ।",
  "ਇਹ ਰੇਂਜ ਨੂੰ ਆਪਣੇ ਆਪ ਨਹੀਂ ਬਦਲਦਾ।"],
 ["ਅੰਤ ਵਿੱਚ, ਸਾਰੀਆਂ ਰੌਸ਼ਨੀਆਂ ਦਾ ਰੰਗ ਇੱਕੋ ਜਿਹਾ ਨਹੀਂ ਹੁੰਦਾ।",
  "ਸੂਰਜ ਦੀ ਰੌਸ਼ਨੀ ਨੂੰ ਸ਼ੁੱਧ ਚਿੱਟੀ ਰੌਸ਼ਨੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।",
  "ਕੁਝ ਘਰੇਲੂ ਫਿਕਸਚਰ ਗਰਮ ਰੌਸ਼ਨੀ ਦਿੰਦੇ ਹਨ, ਜੋ ਪੀਲੇ ਵੱਲ ਝੁਕਦੀ ਹੈ।",
  "ਵਾਈਟ ਬੈਲੈਂਸ ਉਸ ਰੌਸ਼ਨੀ ਸਿਗਨਲ ਨੂੰ ਸਹੀ ਢੰਗ ਨਾਲ ਸਮਝਣ ਬਾਰੇ ਹੈ, ਜਦੋਂ ਤੁਸੀਂ ਇਸਨੂੰ ਡਿਜੀਟਲ ਰੰਗਾਂ ਵਿੱਚ ਮੁੜ-ਮੈਪ ਕਰਦੇ ਹੋ।",
  "ਅਕਸਰ, ਟੀਚਾ ਕੁਦਰਤੀ ਦਿਖਣ ਵਾਲੀ ਚਮੜੀ ਹੁੰਦੀ ਹੈ।",
  "ਪਰ ਇਹ ਇੱਕ ਰਚਨਾਤਮਕ ਸਾਧਨ ਵੀ ਹੋ ਸਕਦਾ ਹੈ, ਕਿਸੇ ਖਾਸ ਮੂਡ ਅਤੇ ਕਿਸੇ ਖਾਸ ਸ਼ੈਲੀ ਨੂੰ ਅੱਗੇ ਵਧਾਉਣ ਲਈ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ।"],
]

LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt": PT, "zh": ZH, "pa": PA}
LANG_NAMES = {"fr": "Français", "es": "Español", "it": "Italiano", "pt": "Português", "zh": "中文（简体）", "pa": "ਪੰਜਾਬੀ"}

def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])

def seg_durs():
    ds = []
    for b in range(1, NB + 1):
        seg = os.path.join(HERE, "out", "seg", f"seg{b}.mp4")
        ds.append(dur(seg) if os.path.exists(seg) else dur(os.path.join(HERE, "audio", f"beat{b}.mp3")) / ATEMPO)
    return ds

def weight(s):
    return len(s.split()) if " " in s else len(s)

def srt_time(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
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
        total = sum(weight(c) for c in chunks); t = offset
        for s in chunks:
            sd = d * weight(s) / total; n += 1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t + sd)}\n{s}\n"); t += sd
        offset += d
    path = os.path.join(SUBS, f"ep15-optics-lenses.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f: f.write("\n".join(lines))
    return path, n

def write_script_md(lang, beats):
    out = [f"# Episode 15 — Optic and Lenses — script ({LANG_NAMES[lang]})\n",
           "Machine draft — native review recommended before publishing.\n",
           "Sentence-aligned 1:1 with script.md (English). Core technical terms",
           "follow files/i18n/glossary.md.\n"]
    for i, beat in enumerate(beats):
        out.append(f"## Beat {i + 1} — {panels.TITLES[i]}")
        out.append('"' + " ".join(beat) + '"\n')
    path = os.path.join(HERE, f"script.{lang}.md")
    with open(path, "w", encoding="utf-8") as f: f.write("\n".join(out))
    return path

def main():
    ds = seg_durs()
    print("segment durations:", [round(d, 2) for d in ds], "total", round(sum(ds), 2))
    counts = {}
    for lang, beats in LANGS.items():
        assert len(beats) == NB, lang
        for b, (tb, eb) in enumerate(zip(beats, EN)):
            assert len(tb) == len(eb), f"{lang} beat {b + 1}: {len(tb)} != {len(eb)}"
        p, n = write_srt(lang, beats, ds); counts[lang] = n
        print("srt", p, n, "cues")
        if lang != "en": print("script", write_script_md(lang, beats))
    print("cue counts per language (differ by design):", counts)

if __name__ == "__main__":
    main()
