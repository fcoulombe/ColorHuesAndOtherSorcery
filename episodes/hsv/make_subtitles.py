#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 3 — HSV, in 8 languages.

English sentences come from panels.DISPLAY (the caption text). Translations
below are sentence-aligned 1:1 with the English (same sentences, same order,
same beat structure), using i18n/glossary.md renderings for core terms.
Timing: within each beat, every sentence gets a share of the beat's final
segment duration proportional to its word count (character count for zh,
which has no spaces) — the word-share method of panels.write_ass, one cue
per sentence. Beat offsets are cumulative segment durations from the plain
episode build (no sting/title offsets).

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa and
subtitles/hsv.<lang>.srt for all 8 languages (en included).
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
    ["La dernière fois, RGB écrivait chaque couleur sous forme de trois nombres : la quantité de rouge, de vert et de bleu.",
     "Ce cube est parfait pour les machines.",
     "Mais ce n'est pas ainsi que les gens parlent.",
     "Personne ne décrit une peinture comme soixante pour cent de rouge et vingt pour cent de vert.",
     "Nous disons : c'est un orange profond, assez vif, plutôt sombre.",
     "HSV et HSL sont deux modèles de couleur qui réarrangent exactement les mêmes couleurs, avec des mots plus proches de notre façon de les voir."],
    ["Première coordonnée : la teinte.",
     "La teinte est la partie d'une couleur qui permet de la nommer : rouge, orange, jaune, vert, bleu, violet.",
     "Dans HSV, la teinte est un angle sur un cercle.",
     "Le rouge se trouve à zéro degré.",
     "Tournez jusqu'à cent vingt degrés et vous atteignez le vert.",
     "Deux cent quarante : le bleu.",
     "Continuez de tourner et vous revenez au rouge à trois cent soixante.",
     "Un tour complet du cercle visite toutes les familles de couleurs qui existent."],
    ["Deuxième coordonnée : la saturation.",
     "La saturation, c'est la pureté : à quel point une couleur semble colorée par rapport à sa propre luminosité.",
     "Ou, dit autrement, à quel point elle est libre de blancheur.",
     "Une saturation totale est vive : une tomate mûre, un feu de signalisation net.",
     "Réduisez la saturation et le blanc s'infiltre.",
     "La couleur devient pâle, délavée, puis grise.",
     "Et une surface garde à peu près la même saturation quand la lumière change, jusqu'à ce que la luminosité devienne extrême."],
    ["Troisième coordonnée — et c'est ici que les deux modèles se séparent.",
     "HSV l'appelle la valeur : à quel point la couleur est lumineuse, du noir jusqu'à la teinte pure et complète.",
     "HSL l'appelle plutôt la luminosité.",
     "La luminosité n'est pas la lumière elle-même.",
     "La luminance est la mesure physique.",
     "La luminosité est votre perception de cette luminance, jugée par rapport à un objet éclairé de façon semblable, tout près.",
     "Même lumière, environnement différent, luminosité différente.",
     "C'est pourquoi HSL semble souvent plus proche de la perception."],
    ["Imaginez la géométrie.",
     "HSV est souvent dessiné comme un cône, ou un cylindre : la teinte tout autour, la saturation du centre gris vers l'extérieur, la valeur du point noir jusqu'au bord lumineux.",
     "HSL étire cette forme pour que le blanc et le noir se terminent tous deux en pointe, avec les couleurs les plus pures vers le milieu.",
     "Vous avez déjà rencontré les deux : presque chaque sélecteur de couleur sur votre téléphone ou votre ordinateur est l'une de ces formes déguisée."],
    ["Alors retenez ceci : HSV et HSL n'inventent aucune couleur nouvelle.",
     "Ils prennent le cube RGB et lui donnent des coordonnées humaines.",
     "La teinte nomme la famille, sous forme d'angle.",
     "La saturation mesure la pureté, l'absence de blanc.",
     "Et la valeur, ou la luminosité, dit à quel point elle semble lumineuse.",
     "Les mêmes couleurs.",
     "Les mêmes nombres en dessous.",
     "Simplement arrangés comme les gens décrivent vraiment ce qu'ils voient."],
]

ES = [
    ["La vez pasada, RGB escribía cada color como tres números: cuánto rojo, cuánto verde y cuánto azul.",
     "Ese cubo es perfecto para las máquinas.",
     "Pero no es así como habla la gente.",
     "Nadie describe una pintura como sesenta por ciento roja y veinte por ciento verde.",
     "Decimos: es un naranja profundo, bastante vivo, bastante oscuro.",
     "HSV y HSL son dos modelos de color que reordenan exactamente los mismos colores, con palabras más cercanas a cómo los vemos."],
    ["Primera coordenada: el tono.",
     "El tono es la parte de un color que te permite nombrarlo: rojo, naranja, amarillo, verde, azul, violeta.",
     "En HSV, el tono es un ángulo alrededor de una rueda.",
     "El rojo está en cero grados.",
     "Gira hasta ciento veinte grados y llegas al verde.",
     "Doscientos cuarenta: el azul.",
     "Sigue girando y vuelves al rojo en trescientos sesenta.",
     "Una vuelta completa de la rueda visita todas las familias de color que existen."],
    ["Segunda coordenada: la saturación.",
     "La saturación es pureza: cuánto color parece tener un color en proporción a su propio brillo.",
     "O, dicho de otro modo, qué tan libre está de blancura.",
     "La saturación total es viva: un tomate maduro, una luz de señal clara.",
     "Baja la saturación y el blanco se cuela.",
     "El color se vuelve pálido, lavado, y luego gris.",
     "Y una superficie mantiene más o menos la misma saturación cuando cambia la luz, hasta que el brillo se vuelve extremo."],
    ["Tercera coordenada, y aquí los dos modelos se separan.",
     "HSV la llama valor: qué tan brillante es el color, desde el negro hasta el tono puro y completo.",
     "HSL la llama luminosidad en su lugar.",
     "La luminosidad no es la luz en sí.",
     "La luminancia es la medición física.",
     "La luminosidad es tu percepción de esa luminancia, juzgada frente a un objeto cercano iluminado de forma similar.",
     "Misma luz, entorno distinto, luminosidad distinta.",
     "Por eso HSL suele sentirse más cercano a la percepción."],
    ["Imagina la geometría.",
     "HSV suele dibujarse como un cono, o un cilindro: el tono alrededor, la saturación desde el centro gris hacia afuera, el valor desde el punto negro hasta el borde brillante.",
     "HSL estira esa forma para que el blanco y el negro terminen ambos en punta, con los colores más puros hacia el medio.",
     "Ya conociste a ambos: casi cada selector de color en tu teléfono o computadora es una de estas formas disfrazada."],
    ["Así que recuerda: HSV y HSL no inventan colores nuevos.",
     "Toman el cubo RGB y le dan coordenadas humanas.",
     "El tono nombra la familia, como un ángulo.",
     "La saturación mide la pureza, la libertad frente al blanco.",
     "Y el valor, o la luminosidad, dice qué tan brillante parece.",
     "Los mismos colores.",
     "Los mismos números debajo.",
     "Solo ordenados como la gente describe de verdad lo que ve."],
]

IT = [
    ["L'ultima volta, RGB descriveva ogni colore con tre numeri: quanto rosso, quanto verde e quanto blu.",
     "Quel cubo è perfetto per le macchine.",
     "Ma non è così che parla la gente.",
     "Nessuno descrive una vernice come sessanta per cento rossa e venti per cento verde.",
     "Diciamo: è un arancione profondo, piuttosto vivido, abbastanza scuro.",
     "HSV e HSL sono due modelli di colore che riordinano esattamente gli stessi colori, con parole più vicine a come li vediamo."],
    ["Prima coordinata: la tonalità.",
     "La tonalità è la parte di un colore che ti permette di dargli un nome: rosso, arancione, giallo, verde, blu, viola.",
     "In HSV, la tonalità è un angolo intorno a una ruota.",
     "Il rosso si trova a zero gradi.",
     "Gira fino a centoventi gradi e arrivi al verde.",
     "Duecentoquaranta: il blu.",
     "Continua a girare e torni al rosso a trecentosessanta.",
     "Un giro completo della ruota visita ogni famiglia di colore che esista."],
    ["Seconda coordinata: la saturazione.",
     "La saturazione è purezza: quanto un colore sembra colorato in proporzione alla sua luminosità.",
     "O, detto altrimenti, quanto è libero dalla bianchezza.",
     "La saturazione piena è vivida: un pomodoro maturo, una luce di segnalazione netta.",
     "Abbassa la saturazione e il bianco si insinua.",
     "Il colore diventa pallido, slavato, poi grigio.",
     "E una superficie mantiene più o meno la stessa saturazione al cambiare della luce, finché la luminosità non diventa estrema."],
    ["Terza coordinata — ed è qui che i due modelli si dividono.",
     "HSV la chiama valore: quanto è luminoso il colore, dal nero fino alla tonalità pura e piena.",
     "HSL la chiama invece luminosità.",
     "La luminosità non è la luce stessa.",
     "La luminanza è la misura fisica.",
     "La luminosità è la tua percezione di quella luminanza, giudicata rispetto a un oggetto vicino illuminato in modo simile.",
     "Stessa luce, dintorni diversi, luminosità diversa.",
     "Ecco perché HSL spesso sembra più vicino alla percezione."],
    ["Immagina la geometria.",
     "HSV è spesso disegnato come un cono, o un cilindro: la tonalità tutto intorno, la saturazione dal centro grigio verso l'esterno, il valore dal punto nero fino al bordo luminoso.",
     "HSL allunga quella forma in modo che il bianco e il nero finiscano entrambi a punta, con i colori più puri verso il centro.",
     "Li hai già incontrati entrambi: quasi ogni selettore di colore sul tuo telefono o computer è una di queste forme travestita."],
    ["Quindi ricorda: HSV e HSL non inventano nessun colore nuovo.",
     "Prendono il cubo RGB e gli danno coordinate umane.",
     "La tonalità nomina la famiglia, come un angolo.",
     "La saturazione misura la purezza, la libertà dal bianco.",
     "E il valore, o la luminosità, dice quanto sembra luminoso.",
     "Gli stessi colori.",
     "Gli stessi numeri sotto.",
     "Solo disposti come le persone descrivono davvero ciò che vedono."],
]

PT_BR = [
 [
  "Da última vez, o RGB escrevia cada cor como três números: quanto vermelho, quanto verde e quanto azul.",
  "Esse cubo é perfeito para as máquinas.",
  "Mas não é assim que as pessoas falam.",
  "Ninguém descreve uma tinta como sessenta por cento vermelha e vinte por cento verde.",
  "Nós dizemos: é um laranja profundo, bem vivo, bastante escuro.",
  "HSV e HSL são dois modelos de cor que reorganizam exatamente as mesmas cores, com palavras mais próximas de como as vemos."
 ],
 [
  "Primeira coordenada: o matiz.",
  "O matiz é a parte de uma cor que permite nomeá-la: vermelho, laranja, amarelo, verde, azul, violeta.",
  "No HSV, o matiz é um ângulo ao redor de uma roda.",
  "O vermelho fica em zero grau.",
  "Gire até cento e vinte graus e você chega ao verde.",
  "Duzentos e quarenta: o azul.",
  "Continue girando e você volta ao vermelho em trezentos e sessenta.",
  "Uma volta completa da roda visita todas as famílias de cor que existem."
 ],
 [
  "Segunda coordenada: a saturação.",
  "A saturação é pureza: o quanto uma cor parece colorida em proporção ao seu próprio brilho.",
  "Ou, dito de outro modo, o quanto ela está livre de brancura.",
  "A saturação total é viva: um tomate maduro, uma luz de sinalização nítida.",
  "Diminua a saturação e o branco se infiltra.",
  "A cor fica pálida, desbotada, depois cinza.",
  "E uma superfície mantém mais ou menos a mesma saturação quando a luz muda, até o brilho ficar extremo."
 ],
 [
  "Terceira coordenada — e é aqui que os dois modelos se separam.",
  "O HSV a chama de valor: o quanto a cor é brilhante, do preto até o matiz puro e completo.",
  "O HSL a chama de luminosidade, em vez disso.",
  "A luminosidade não é a luz em si.",
  "A luminância é a medição física.",
  "A luminosidade é a sua percepção dessa luminância, julgada em relação a um objeto próximo iluminado de forma semelhante.",
  "Mesma luz, arredores diferentes, luminosidade diferente.",
  "É por isso que o HSL muitas vezes parece mais próximo da percepção."
 ],
 [
  "Imagine a geometria.",
  "O HSV costuma ser desenhado como um cone, ou um cilindro: o matiz ao redor, a saturação do centro cinza para fora, o valor do ponto preto até a borda brilhante.",
  "O HSL estica essa forma para que o branco e o preto terminem ambos em ponta, com as cores mais puras pelo meio.",
  "Você já conheceu os dois: quase todo seletor de cores no seu telefone ou computador é uma dessas formas disfarçada."
 ],
 [
  "Então lembre: HSV e HSL não inventam nenhuma cor nova.",
  "Eles pegam o cubo RGB e lhe dão coordenadas humanas.",
  "O matiz nomeia a família, como um ângulo.",
  "A saturação mede a pureza, a liberdade do branco.",
  "E o valor, ou a luminosidade, diz o quanto ela parece brilhante.",
  "As mesmas cores.",
  "Os mesmos números por baixo.",
  "Apenas organizadas como as pessoas realmente descrevem o que veem."
 ]
]

PT_PT = [
 [
  "Da última vez, o RGB escrevia cada cor como três números: quanto vermelho, quanto verde e quanto azul.",
  "Esse cubo é perfeito para as máquinas.",
  "Mas não é assim que as pessoas falam.",
  "Ninguém descreve uma tinta como sessenta por cento vermelha e vinte por cento verde.",
  "Nós dizemos: é um laranja profundo, bem vivo, bastante escuro.",
  "HSV e HSL são dois modelos de cor que reorganizam exatamente as mesmas cores, com palavras mais próximas de como as vemos."
 ],
 [
  "Primeira coordenada: o matiz.",
  "O matiz é a parte de uma cor que permite nomeá-la: vermelho, laranja, amarelo, verde, azul, violeta.",
  "No HSV, o matiz é um ângulo em torno de uma roda.",
  "O vermelho fica em zero grau.",
  "Rode até cento e vinte graus e chega-se ao verde.",
  "Duzentos e quarenta: o azul.",
  "Continue a girar e regressa-se ao vermelho em trezentos e sessenta.",
  "Uma volta completa da roda visita todas as famílias de cor que existem."
 ],
 [
  "Segunda coordenada: a saturação.",
  "A saturação é pureza: quão colorida uma cor parece em proporção ao seu próprio brilho.",
  "Ou, dito de outro modo, quão livre de brancura ela está.",
  "A saturação total é viva: um tomate maduro, uma luz de sinalização nítida.",
  "Reduza-se a saturação e o branco infiltra-se.",
  "A cor fica pálida, desbotada, depois cinzento.",
  "E uma superfície mantém mais ou menos a mesma saturação quando a luz muda, até ao brilho ficar extremo."
 ],
 [
  "Terceira coordenada — e é aqui que os dois modelos se separam.",
  "O HSV chama-lhe valor: quão brilhante é a cor, do preto até ao matiz puro e completo.",
  "O HSL chama-lhe luminosidade, em vez disso.",
  "A luminosidade não é a luz em si.",
  "A luminância é a medição física.",
  "A luminosidade é a percepção dessa luminância, julgada em relação a um objeto próximo iluminado de forma semelhante.",
  "Mesma luz, arredores diferentes, luminosidade diferente.",
  "É por isso que o HSL muitas vezes parece mais próximo da percepção."
 ],
 [
  "Imagine-se a geometria.",
  "O HSV costuma ser desenhado como um cone, ou um cilindro: o matiz em torno, a saturação do centro cinzento para fora, o valor do ponto preto até à borda brilhante.",
  "O HSL estica essa forma para que o branco e o preto terminem ambos em ponta, com as cores mais puras pelo meio.",
  "Já se conhecem os dois: quase todos os seletores de cores no telemóvel ou no computador são uma dessas formas disfarçada."
 ],
 [
  "Então, lembre-se: HSV e HSL não inventam nenhuma cor nova.",
  "Pegam no cubo RGB e dão-lhe coordenadas humanas.",
  "O matiz nomeia a família, como um ângulo.",
  "A saturação mede a pureza, a liberdade do branco.",
  "E o valor, ou a luminosidade, diz quão brilhante ela parece.",
  "As mesmas cores.",
  "Os mesmos números por baixo.",
  "Apenas organizadas como as pessoas realmente descrevem o que veem."
 ]
]

ZH = [
    ["上一次，RGB 把每种颜色写成三个数字：多少红、多少绿、多少蓝。",
     "那个立方体对机器来说非常完美。",
     "但人们说话并不是这样。",
     "没有人会把一种油漆描述成百分之六十的红和百分之二十的绿。",
     "我们会说：这是一种深橙色，相当鲜艳，比较暗。",
     "HSV 和 HSL 是两个颜色模型，它们把完全相同的颜色重新排列，用更接近我们观看方式的词语来表达。"],
    ["第一个坐标：色相。",
     "色相是颜色中让你能为它命名的部分：红、橙、黄、绿、蓝、紫。",
     "在 HSV 中，色相是色轮上的一个角度。",
     "红色位于零度。",
     "转到一百二十度，你就到达绿色。",
     "二百四十度，是蓝色。",
     "继续转下去，你会在三百六十度回到红色。",
     "色轮完整地转一圈，就走遍了所有存在的颜色家族。"],
    ["第二个坐标：饱和度。",
     "饱和度就是纯度：一种颜色相对于它自身亮度看起来有多鲜艳。",
     "或者换句话说，它在多大程度上没有白色的混入。",
     "完全饱和时颜色鲜艳：一颗成熟的番茄，一盏清晰的信号灯。",
     "降低饱和度，白色就会渗入。",
     "颜色变得苍白、褪色，然后变成灰色。",
     "而且当光线变化时，一个表面的饱和度大致保持不变，除非亮度变得非常极端。"],
    ["第三个坐标——两个模型正是在这里分开。",
     "HSV 把它叫做明度值：颜色有多亮，从黑色一直到完整纯粹的色相。",
     "HSL 则把它叫做明度。",
     "明度不是光本身。",
     "亮度是物理上的测量值。",
     "明度是你对那个亮度的感知，是相对于附近一个以类似方式被照亮的物体来判断的。",
     "同样的光，不同的环境，不同的明度。",
     "这就是为什么 HSL 往往感觉更接近感知。"],
    ["想象一下这个几何形状。",
     "HSV 通常被画成一个圆锥，或者一个圆柱：色相环绕在外侧，饱和度从灰色的中心向外，明度值从黑色的点一直到明亮的边缘。",
     "HSL 把这个形状拉长，让白色和黑色都收成尖点，最纯的颜色位于中间一带。",
     "这两个你都已经见过了：你手机或电脑上几乎每一个颜色选择器，都是这些形状之一伪装起来的。"],
    ["所以记住：HSV 和 HSL 没有发明任何新颜色。",
     "它们拿来 RGB 立方体，给它换上人类的坐标。",
     "色相以角度命名颜色家族。",
     "饱和度测量纯度，也就是摆脱白色的程度。",
     "而明度值，或者明度，说明它看起来有多亮。",
     "同样的颜色。",
     "底下同样的数字。",
     "只是按照人们真正描述所见事物的方式排列而已。"],
]

PA = [
    ["ਪਿਛਲੀ ਵਾਰ, RGB ਨੇ ਹਰ ਰੰਗ ਨੂੰ ਤਿੰਨ ਨੰਬਰਾਂ ਵਜੋਂ ਲਿਖਿਆ: ਕਿੰਨਾ ਲਾਲ, ਕਿੰਨਾ ਹਰਾ, ਅਤੇ ਕਿੰਨਾ ਨੀਲਾ।",
     "ਉਹ ਘਣ ਮਸ਼ੀਨਾਂ ਲਈ ਬਿਲਕੁਲ ਸਹੀ ਹੈ।",
     "ਪਰ ਲੋਕ ਇਸ ਤਰ੍ਹਾਂ ਗੱਲ ਨਹੀਂ ਕਰਦੇ।",
     "ਕੋਈ ਵੀ ਕਿਸੇ ਪੇਂਟ ਨੂੰ ਸੱਠ ਪ੍ਰਤੀਸ਼ਤ ਲਾਲ ਅਤੇ ਵੀਹ ਪ੍ਰਤੀਸ਼ਤ ਹਰਾ ਨਹੀਂ ਕਹਿੰਦਾ।",
     "ਅਸੀਂ ਕਹਿੰਦੇ ਹਾਂ: ਇਹ ਇੱਕ ਗੂੜ੍ਹਾ ਸੰਤਰੀ ਰੰਗ ਹੈ, ਕਾਫ਼ੀ ਚਮਕਦਾਰ, ਕਾਫ਼ੀ ਹਨੇਰਾ।",
     "HSV ਅਤੇ HSL ਦੋ ਰੰਗ ਮਾਡਲ ਹਨ ਜੋ ਬਿਲਕੁਲ ਉਹੀ ਰੰਗਾਂ ਨੂੰ ਮੁੜ-ਤਰਤੀਬ ਦਿੰਦੇ ਹਨ, ਉਹਨਾਂ ਸ਼ਬਦਾਂ ਵਿੱਚ ਜੋ ਸਾਡੇ ਵੇਖਣ ਦੇ ਤਰੀਕੇ ਦੇ ਨੇੜੇ ਹਨ।"],
    ["ਪਹਿਲਾ ਨਿਰਦੇਸ਼ਾਂਕ: ਰੰਗਤ।",
     "ਰੰਗਤ ਰੰਗ ਦਾ ਉਹ ਹਿੱਸਾ ਹੈ ਜੋ ਤੁਹਾਨੂੰ ਇਸਦਾ ਨਾਂ ਲੈਣ ਦਿੰਦਾ ਹੈ: ਲਾਲ, ਸੰਤਰੀ, ਪੀਲਾ, ਹਰਾ, ਨੀਲਾ, ਜਾਮਣੀ।",
     "HSV ਵਿੱਚ, ਰੰਗਤ ਇੱਕ ਪਹੀਏ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਇੱਕ ਕੋਣ ਹੈ।",
     "ਲਾਲ ਜ਼ੀਰੋ ਡਿਗਰੀ 'ਤੇ ਬੈਠਾ ਹੈ।",
     "ਇੱਕ ਸੌ ਵੀਹ ਡਿਗਰੀ ਤੱਕ ਘੁੰਮੋ ਅਤੇ ਤੁਸੀਂ ਹਰੇ ਤੱਕ ਪਹੁੰਚ ਜਾਂਦੇ ਹੋ।",
     "ਦੋ ਸੌ ਚਾਲੀ: ਨੀਲਾ।",
     "ਘੁੰਮਦੇ ਰਹੋ ਅਤੇ ਤੁਸੀਂ ਤਿੰਨ ਸੌ ਸੱਠ 'ਤੇ ਲਾਲ 'ਤੇ ਵਾਪਸ ਆ ਜਾਂਦੇ ਹੋ।",
     "ਪਹੀਏ ਦਾ ਇੱਕ ਪੂਰਾ ਚੱਕਰ ਹਰ ਉਸ ਰੰਗ ਪਰਿਵਾਰ ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ ਜੋ ਮੌਜੂਦ ਹੈ।"],
    ["ਦੂਜਾ ਨਿਰਦੇਸ਼ਾਂਕ: ਸੈਚੁਰੇਸ਼ਨ।",
     "ਸੈਚੁਰੇਸ਼ਨ ਸ਼ੁੱਧਤਾ ਹੈ: ਕੋਈ ਰੰਗ ਆਪਣੀ ਚਮਕ ਦੇ ਮੁਕਾਬਲੇ ਕਿੰਨਾ ਰੰਗਦਾਰ ਲੱਗਦਾ ਹੈ।",
     "ਜਾਂ, ਦੂਜੇ ਤਰੀਕੇ ਨਾਲ ਕਹੀਏ, ਇਹ ਚਿੱਟੇਪਣ ਤੋਂ ਕਿੰਨਾ ਮੁਕਤ ਹੈ।",
     "ਪੂਰੀ ਸੈਚੁਰੇਸ਼ਨ ਚਮਕਦਾਰ ਹੁੰਦੀ ਹੈ: ਇੱਕ ਪੱਕਾ ਟਮਾਟਰ, ਇੱਕ ਸਾਫ਼ ਸਿਗਨਲ ਲਾਈਟ।",
     "ਸੈਚੁਰੇਸ਼ਨ ਘਟਾਓ ਅਤੇ ਚਿੱਟਾ ਅੰਦਰ ਘੁਸ ਆਉਂਦਾ ਹੈ।",
     "ਰੰਗ ਫਿੱਕਾ ਹੋ ਜਾਂਦਾ ਹੈ, ਧੁੰਦਲਾ, ਫਿਰ ਸਲੇਟੀ।",
     "ਅਤੇ ਜਦੋਂ ਰੌਸ਼ਨੀ ਬਦਲਦੀ ਹੈ ਤਾਂ ਕੋਈ ਸਤ੍ਹ ਲਗਭਗ ਉਹੀ ਸੈਚੁਰੇਸ਼ਨ ਬਣਾਈ ਰੱਖਦੀ ਹੈ, ਜਦੋਂ ਤੱਕ ਚਮਕ ਬਹੁਤ ਜ਼ਿਆਦਾ ਨਾ ਹੋ ਜਾਵੇ।"],
    ["ਤੀਜਾ ਨਿਰਦੇਸ਼ਾਂਕ — ਅਤੇ ਇੱਥੇ ਹੀ ਦੋਵੇਂ ਮਾਡਲ ਵੱਖ ਹੋ ਜਾਂਦੇ ਹਨ।",
     "HSV ਇਸਨੂੰ ਵੈਲਿਊ ਕਹਿੰਦਾ ਹੈ: ਰੰਗ ਕਿੰਨਾ ਚਮਕਦਾਰ ਹੈ, ਕਾਲੇ ਤੋਂ ਲੈ ਕੇ ਪੂਰੀ, ਸ਼ੁੱਧ ਰੰਗਤ ਤੱਕ।",
     "HSL ਇਸਨੂੰ ਇਸਦੀ ਥਾਂ ਲਾਈਟਨੈੱਸ ਕਹਿੰਦਾ ਹੈ।",
     "ਲਾਈਟਨੈੱਸ ਰੌਸ਼ਨੀ ਆਪ ਨਹੀਂ ਹੈ।",
     "ਲੂਮੀਨੈਂਸ ਭੌਤਿਕ ਮਾਪ ਹੈ।",
     "ਲਾਈਟਨੈੱਸ ਉਸ ਲੂਮੀਨੈਂਸ ਬਾਰੇ ਤੁਹਾਡੀ ਧਾਰਨਾ ਹੈ, ਜਿਸਦਾ ਅੰਦਾਜ਼ਾ ਨੇੜੇ ਦੀ ਇਸੇ ਤਰ੍ਹਾਂ ਰੌਸ਼ਨ ਇੱਕ ਵਸਤੂ ਦੇ ਮੁਕਾਬਲੇ ਲਗਾਇਆ ਜਾਂਦਾ ਹੈ।",
     "ਉਹੀ ਰੌਸ਼ਨੀ, ਵੱਖਰਾ ਮਾਹੌਲ, ਵੱਖਰੀ ਲਾਈਟਨੈੱਸ।",
     "ਇਸੇ ਲਈ HSL ਅਕਸਰ ਧਾਰਨਾ ਦੇ ਨੇੜੇ ਮਹਿਸੂਸ ਹੁੰਦਾ ਹੈ।"],
    ["ਜਿਓਮੈਟਰੀ ਦੀ ਕਲਪਨਾ ਕਰੋ।",
     "HSV ਨੂੰ ਅਕਸਰ ਇੱਕ ਕੋਨ, ਜਾਂ ਇੱਕ ਸਿਲੰਡਰ ਵਜੋਂ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ: ਰੰਗਤ ਬਾਹਰ ਦੇ ਆਲੇ-ਦੁਆਲੇ, ਸੈਚੁਰੇਸ਼ਨ ਸਲੇਟੀ ਕੇਂਦਰ ਤੋਂ ਬਾਹਰ ਵੱਲ, ਵੈਲਿਊ ਕਾਲੇ ਬਿੰਦੂ ਤੋਂ ਚਮਕਦਾਰ ਕਿਨਾਰੇ ਤੱਕ।",
     "HSL ਉਸ ਆਕਾਰ ਨੂੰ ਖਿੱਚਦਾ ਹੈ ਤਾਂ ਜੋ ਚਿੱਟਾ ਅਤੇ ਕਾਲਾ ਦੋਵੇਂ ਬਿੰਦੂਆਂ ਵਿੱਚ ਖਤਮ ਹੋਣ, ਸਭ ਤੋਂ ਸ਼ੁੱਧ ਰੰਗ ਵਿਚਕਾਰ ਦੇ ਆਲੇ-ਦੁਆਲੇ।",
     "ਤੁਸੀਂ ਦੋਵਾਂ ਨੂੰ ਪਹਿਲਾਂ ਹੀ ਮਿਲ ਚੁੱਕੇ ਹੋ: ਤੁਹਾਡੇ ਫ਼ੋਨ ਜਾਂ ਕੰਪਿਊਟਰ 'ਤੇ ਲਗਭਗ ਹਰ ਰੰਗ ਚੁਣਨ ਵਾਲਾ ਇਹਨਾਂ ਆਕਾਰਾਂ ਵਿੱਚੋਂ ਇੱਕ ਦਾ ਭੇਸ ਹੈ।"],
    ["ਇਸ ਲਈ ਯਾਦ ਰੱਖੋ: HSV ਅਤੇ HSL ਕੋਈ ਨਵੇਂ ਰੰਗ ਨਹੀਂ ਬਣਾਉਂਦੇ।",
     "ਉਹ RGB ਘਣ ਨੂੰ ਲੈਂਦੇ ਹਨ ਅਤੇ ਇਸਨੂੰ ਮਨੁੱਖੀ ਨਿਰਦੇਸ਼ਾਂਕ ਦਿੰਦੇ ਹਨ।",
     "ਰੰਗਤ ਪਰਿਵਾਰ ਦਾ ਨਾਂ ਦਿੰਦੀ ਹੈ, ਇੱਕ ਕੋਣ ਵਜੋਂ।",
     "ਸੈਚੁਰੇਸ਼ਨ ਸ਼ੁੱਧਤਾ ਨੂੰ ਮਾਪਦੀ ਹੈ, ਚਿੱਟੇ ਤੋਂ ਮੁਕਤੀ।",
     "ਅਤੇ ਵੈਲਿਊ, ਜਾਂ ਲਾਈਟਨੈੱਸ, ਦੱਸਦੀ ਹੈ ਕਿ ਇਹ ਕਿੰਨਾ ਚਮਕਦਾਰ ਲੱਗਦਾ ਹੈ।",
     "ਉਹੀ ਰੰਗ।",
     "ਹੇਠਾਂ ਉਹੀ ਨੰਬਰ।",
     "ਬਸ ਇਸ ਤਰ੍ਹਾਂ ਤਰਤੀਬ ਦਿੱਤੇ ਗਏ ਜਿਵੇਂ ਲੋਕ ਸੱਚਮੁੱਚ ਵਰਣਨ ਕਰਦੇ ਹਨ ਕਿ ਉਹ ਕੀ ਵੇਖਦੇ ਹਨ।"],
]

LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt-br": PT_BR, "pt-pt": PT_PT, "zh": ZH, "pa": PA}
LANG_NAMES = {"fr": "Français", "es": "Español", "it": "Italiano",
              "pt-br": "Português (Brasil)", "pt-pt": "Português (Portugal)", "zh": "中文（简体）", "pa": "ਪੰਜਾਬੀ"}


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
        for s in chunks:
            sd = d * weight(s) / total
            n += 1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t + sd)}\n{s}\n")
            t += sd
        offset += d
    path = os.path.join(SUBS, f"hsv.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path, n


def write_script_md(lang, beats):
    titles = panels.TITLES
    out = [f"# Episode 3 — What is a Color Model? HSV — script ({LANG_NAMES[lang]})\n",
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
    print("cue counts per language (differ by design):", counts)


if __name__ == "__main__":
    main()
