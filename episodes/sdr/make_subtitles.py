#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 7 — What is SDR?, in 8 languages.

English sentences come from panels.DISPLAY. Translations below are
sentence-aligned 1:1 with the English (same sentences, same order, same beat
structure), using i18n/glossary.md renderings for core terms (color space)
and keeping SDR / sRGB / BT.1886 / gamma as standard terms. Timing
(Nov 30, 2026 — replaces the word-share method, which drifted seconds
off the narration on the long beats): sentence windows come from
panels.sentence_windows() — ASR-anchored onsets from timings.json
(make_timings.py) when it exists, else word share over the beat's
SPEECH duration (segment minus TAIL_PAD; the pad tail is silence and
no longer stretches cues). English chunks start at their first word's
measured onset; other languages share their sentence's window by word
count (character count for zh), since the audio is the English take in
every track. Beat offsets are cumulative segment durations from the
plain episode build (no sting/title offsets). The Studio SRT
(subtitles/sdr.en.studio.srt) is the English track shifted by the
intro card's duration, regenerated here so it can never go stale
against the embedded track.

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa (machine-draft header) and
subtitles/sdr.<lang>.srt for all 8 languages (en included).
Run AFTER build.py (segment durations are read from out/seg/).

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
SEG = os.path.join(HERE, "out", "seg")


EN = [panels.split_sentences(t) for t in panels.DISPLAY]

FR = [
    ["SDR signifie plage dynamique standard.",
     "C'est le monde vidéo hérité de l'ancien tube cathodique, le CRT.",
     "Ses limites sont celles du tube.",
     "La luminosité maximale se situe autour de cent candelas par mètre carré.",
     "Le noir se situe autour de zéro virgule un.",
     "Divisez l'un par l'autre et vous obtenez environ mille pour un : c'est toute la plage.",
     "Et la couleur est tout aussi limitée, restreinte au gamut Rec.709, sRGB, rencontré plus tôt."],
    ["Comme tout dans le monde SDR, sa fonction de transfert est le gamma.",
     "Les signaux SDR sont encodés avec une courbe gamma, et côté écran, la référence est BT.1886, la norme qui a formalisé cette courbe.",
     "Nous avons déjà courbé des signaux avec le gamma dans les épisodes cinq et six, alors considérez ceci comme un pointeur, pas une répétition : le gamma est simplement la façon dont le SDR passe de la lumière aux nombres."],
    ["Voici maintenant l'espace de couleur au cœur du SDR : sRGB, le RGB standard.",
     "Il a été créé par HP et Microsoft en mille neuf cent quatre-vingt-seize, puis normalisé par la CEI, la Commission électrotechnique internationale.",
     "Il a été construit autour des conditions de visionnage typiques de la TVHD.",
     "Aujourd'hui, c'est l'espace de couleur du web.",
     "Quand une image ne contient aucun profil de couleur, le web suppose simplement sRGB.",
     "Essentiellement, toute image en ligne sans étiquette est traitée comme du sRGB."],
    ["La courbe sRGB est habituellement appelée gamma deux virgule deux, mais ce n'est pas une courbe de puissance pure, et ce n'est pas non plus un simple gamma deux virgule quatre.",
     "Ce sont deux fonctions jointes en un seul point.",
     "Pour décoder : si une valeur sRGB est de zéro virgule zéro quatre zéro quatre cinq ou moins, divisez par douze virgule quatre-vingt-douze pour obtenir la lumière linéaire.",
     "Au-dessus de ce point, ajoutez zéro virgule zéro cinq cinq, divisez par un virgule zéro cinq cinq, et élevez le résultat à la puissance deux virgule quatre.",
     "L'encodage est l'inverse exact : sous zéro virgule zéro zéro trois un trois zéro huit en linéaire, multipliez par douze virgule quatre-vingt-douze ; au-dessus, la puissance inverse, même décalage.",
     "Les deux seuils sont le même point vu des deux côtés : divisez le premier par douze virgule quatre-vingt-douze et vous tombez exactement sur le second.",
     "Pourquoi le segment droit ?",
     "La pente d'une courbe de puissance pure grimpe vers l'infini près de zéro, alors la moindre erreur d'arrondi dans le signal exploserait en une grande erreur de lumière.",
     "Le segment droit remplace cette pente infinie par une pente fixe et douce : un sur douze virgule quatre-vingt-douze.",
     "Les constantes sont choisies, pas arbitraires : elles font se rejoindre les deux segments exactement au seuil, avec la même valeur et la même pente.",
     "Aucun coude.",
     "Sur toute la plage, la paire se comporte encore comme un gamma d'environ deux virgule deux.",
     "Et à huit bits par canal, ce pied garde la vingtaine de valeurs de code les plus sombres utilisables, au lieu de les écraser dans le bruit."],
]
ES = [
    ["SDR significa rango dinámico estándar.",
     "Es el mundo del vídeo heredado del viejo tubo de rayos catódicos, el CRT.",
     "Sus límites son los límites del tubo.",
     "El brillo máximo se sitúa en torno a cien candelas por metro cuadrado.",
     "El negro se sitúa en torno a cero coma uno.",
     "Divide uno entre el otro y obtienes aproximadamente mil a uno: ese es todo el rango.",
     "Y el color está igual de limitado, restringido a la gama Rec.709, sRGB, que vimos antes."],
    ["Como todo en el mundo SDR, su función de transferencia es el gamma.",
     "Las señales SDR se codifican con una curva gamma, y en el lado de la pantalla la referencia es BT.1886, el estándar que formalizó esa curva.",
     "Ya curvamos señales con gamma en los episodios cinco y seis, así que tómalo como un puntero, no una repetición: el gamma es simplemente cómo el SDR pasa de la luz a los números."],
    ["Ahora, el espacio de color en el corazón del SDR: sRGB, el RGB estándar.",
     "Fue creado por HP y Microsoft en mil novecientos noventa y seis, y luego estandarizado por la CEI, la Comisión Electrotécnica Internacional.",
     "Se construyó en torno a las condiciones típicas de visualización de la HDTV.",
     "Hoy es el espacio de color de la web.",
     "Cuando una imagen no lleva ningún perfil de color, la web simplemente asume sRGB.",
     "Esencialmente, toda imagen en línea sin etiquetar se trata como sRGB."],
    ["La curva sRGB suele llamarse gamma dos coma dos, pero no es una curva de potencia pura, y tampoco es un simple gamma dos coma cuatro.",
     "Son dos funciones unidas en un solo punto.",
     "Para decodificar: si un valor sRGB es cero coma cero cuatro cero cuatro cinco o menos, divide entre doce coma noventa y dos para obtener la luz lineal.",
     "Por encima de ese punto, suma cero coma cero cinco cinco, divide entre uno coma cero cinco cinco, y eleva el resultado a la potencia dos coma cuatro.",
     "La codificación es la inversa exacta: por debajo de cero coma cero cero tres uno tres cero ocho en lineal, multiplica por doce coma noventa y dos; por encima, la potencia inversa, mismo desplazamiento.",
     "Los dos umbrales son el mismo punto visto desde ambos lados: divide el primero entre doce coma noventa y dos y caes exactamente en el segundo.",
     "¿Por qué el tramo recto?",
     "La pendiente de una curva de potencia pura sube hacia el infinito cerca de cero, así que el menor error de redondeo en la señal explotaría en un gran error en la luz.",
     "El segmento recto reemplaza esa pendiente infinita por una fija y suave: uno sobre doce coma noventa y dos.",
     "Las constantes están elegidas, no son arbitrarias: hacen que los dos segmentos se unan exactamente en el umbral, con el mismo valor y la misma pendiente.",
     "Sin quiebre.",
     "En todo el rango, la pareja sigue comportándose como un gamma de aproximadamente dos coma dos.",
     "Y a ocho bits por canal, ese pie mantiene utilizables los aproximadamente veinte valores de código más oscuros, en lugar de aplastarlos en el ruido."],
]
IT = [
    ["SDR significa gamma dinamica standard.",
     "È il mondo video ereditato dal vecchio tubo a raggi catodici, il CRT.",
     "I suoi limiti sono i limiti del tubo.",
     "La luminosità di picco si aggira intorno a cento candele per metro quadrato.",
     "Il nero si aggira intorno a zero virgola uno.",
     "Dividi l'uno per l'altro e ottieni circa mille a uno: è tutta la gamma.",
     "E il colore è altrettanto limitato, ristretto al gamut Rec.709, sRGB, incontrato in precedenza."],
    ["Come tutto nel mondo SDR, la sua funzione di trasferimento è il gamma.",
     "I segnali SDR sono codificati con una curva gamma, e sul lato display il riferimento è BT.1886, lo standard che ha formalizzato quella curva.",
     "Abbiamo già curvato segnali con il gamma negli episodi cinque e sei, quindi consideralo un puntatore, non una ripetizione: il gamma è semplicemente il modo in cui SDR passa dalla luce ai numeri."],
    ["Ora lo spazio colore al cuore di SDR: sRGB, l'RGB standard.",
     "È stato creato da HP e Microsoft nel millenovecentonovantasei, e poi standardizzato dalla IEC, la Commissione Elettrotecnica Internazionale.",
     "È stato costruito intorno alle tipiche condizioni di visione HDTV.",
     "Oggi è lo spazio colore del web.",
     "Quando un'immagine non contiene alcun profilo colore, il web assume semplicemente sRGB.",
     "Essenzialmente, ogni immagine online senza etichetta viene trattata come sRGB."],
    ["La curva sRGB viene di solito chiamata gamma due virgola due, ma non è una pura curva di potenza, e non è nemmeno un semplice gamma due virgola quattro.",
     "Sono due funzioni unite in un unico punto.",
     "Per decodificare: se un valore sRGB è zero virgola zero quattro zero quattro cinque o meno, dividi per dodici virgola novantadue per ottenere la luce lineare.",
     "Sopra quel punto, aggiungi zero virgola zero cinque cinque, dividi per uno virgola zero cinque cinque, ed eleva il risultato alla potenza due virgola quattro.",
     "La codifica è l'inverso esatto: sotto zero virgola zero zero tre uno tre zero otto in lineare, moltiplica per dodici virgola novantadue; sopra, la potenza inversa, stesso scostamento.",
     "Le due soglie sono lo stesso punto visto dai due lati: dividi la prima per dodici virgola novantadue e arrivi esattamente sulla seconda.",
     "Perché il tratto retto?",
     "La pendenza di una pura curva di potenza sale verso l'infinito vicino allo zero, così il più piccolo errore di arrotondamento nel segnale esploderebbe in un grande errore nella luce.",
     "Il segmento retto sostituisce quella pendenza infinita con una fissa e dolce: uno su dodici virgola novantadue.",
     "Le costanti sono scelte, non arbitrarie: fanno incontrare i due segmenti esattamente alla soglia, con lo stesso valore e la stessa pendenza.",
     "Nessun gomito.",
     "Su tutto l'intervallo, la coppia si comporta ancora come un gamma di circa due virgola due.",
     "E a otto bit per canale, quel piede mantiene utilizzabili i circa venti valori di codice più scuri, invece di schiacciarli nel rumore."],
]
PT_PT = [
 [
  "SDR significa faixa dinâmica padrão.",
  "É o mundo do vídeo herdado do antigo tubo de raios catódicos, o CRT.",
  "Os seus limites são os limites do tubo.",
  "O brilho máximo situa-se em torno de cem candelas por metro quadrado.",
  "O preto situa-se em torno de zero vírgula um.",
  "Divida um pelo outro e obtém aproximadamente mil para um: é toda a faixa.",
  "E a cor é igualmente limitada, restrita à gama Rec.709, sRGB, que vimos antes."
 ],
 [
  "Como tudo no mundo SDR, a sua função de transferência é o gama.",
  "Os sinais SDR são codificados com uma curva gama, e no lado do ecrã a referência é BT.1886, a norma que formalizou essa curva.",
  "Já curvámos sinais com gama nos episódios cinco e seis, por isso considere isto um ponteiro, não uma repetição: o gama é simplesmente a forma como o SDR passa da luz aos números."
 ],
 [
  "Agora, o espaço de cor no coração do SDR: sRGB, o RGB padrão.",
  "Foi criado pela HP e pela Microsoft em mil novecentos e noventa e seis, e depois padronizado pela IEC, a Comissão Eletrotécnica Internacional.",
  "Foi construído em torno das condições típicas de visualização HDTV.",
  "Hoje é o espaço de cor da web.",
  "Quando uma imagem não contém nenhum perfil de cor, a web simplesmente assume sRGB.",
  "Essencialmente, toda imagem online sem etiqueta é tratada como sRGB."
 ],
 [
  "A curva sRGB é geralmente chamada de gama dois vírgula dois, mas não é uma curva de potência pura, e também não é um simples gama dois vírgula quatro.",
  "São duas funções unidas num único ponto.",
  "Para descodificar: se um valor sRGB for zero vírgula zero quatro zero quatro cinco ou menos, divida por doze vírgula noventa e dois para obter a luz linear.",
  "Acima desse ponto, some zero vírgula zero cinco cinco, divida por um vírgula zero cinco cinco, e eleve o resultado à potência dois vírgula quatro.",
  "A codificação é o inverso exato: abaixo de zero vírgula zero zero três um três zero oito em linear, multiplique por doze vírgula noventa e dois; acima, a potência inversa, mesmo desvio.",
  "Os dois limiares são o mesmo ponto visto dos dois lados: divida o primeiro por doze vírgula noventa e dois e cai exatamente no segundo.",
  "Porquê o troço reto?",
  "A inclinação de uma curva de potência pura sobe para o infinito perto de zero, por isso o menor erro de arredondamento no sinal explodiria num grande erro na luz.",
  "O segmento reto substitui essa inclinação infinita por uma fixa e suave: um sobre doze vírgula noventa e dois.",
  "As constantes são escolhidas, não arbitrárias: fazem os dois segmentos encontrarem-se exatamente no limiar, com o mesmo valor e a mesma inclinação.",
  "Sem quebra.",
  "Em toda a faixa, o par ainda se comporta como um gama de cerca de dois vírgula dois.",
  "E a oito bits por canal, esse pé mantém utilizáveis os cerca de vinte valores de código mais escuros, em vez de os esmagar no ruído."
 ]
]

PT_BR = [
 [
  "SDR significa faixa dinâmica padrão.",
  "É o mundo do vídeo herdado do antigo tubo de raios catódicos, o CRT.",
  "Seus limites são os limites do tubo.",
  "O brilho máximo se situa em torno de cem candelas por metro quadrado.",
  "O preto se situa em torno de zero vírgula um.",
  "Divida um pelo outro e você obtém aproximadamente mil para um: é toda a faixa.",
  "E a cor é igualmente limitada, restrita à gama Rec.709, sRGB, que vimos antes."
 ],
 [
  "Como tudo no mundo SDR, sua função de transferência é o gama.",
  "Os sinais SDR são codificados com uma curva gama, e no lado da tela a referência é BT.1886, a norma que formalizou essa curva.",
  "Já curvamos sinais com gama nos episódios cinco e seis, por isso considere isso um ponteiro, não uma repetição: o gama é simplesmente a forma como o SDR passa da luz aos números."
 ],
 [
  "Agora, o espaço de cor no coração do SDR: sRGB, o RGB padrão.",
  "Foi criado pela HP e pela Microsoft em mil novecentos e noventa e seis, e depois padronizado pela IEC, a Comissão Eletrotécnica Internacional.",
  "Foi construído em torno das condições típicas de visualização HDTV.",
  "Hoje é o espaço de cor da web.",
  "Quando uma imagem não contém nenhum perfil de cor, a web simplesmente assume sRGB.",
  "Essencialmente, toda imagem online sem etiqueta é tratada como sRGB."
 ],
 [
  "A curva sRGB é geralmente chamada de gama dois vírgula dois, mas não é uma curva de potência pura, e também não é um simples gama dois vírgula quatro.",
  "São duas funções unidas em um único ponto.",
  "Para decodificar: se um valor sRGB for zero vírgula zero quatro zero quatro cinco ou menos, divida por doze vírgula noventa e dois para obter a luz linear.",
  "Acima desse ponto, some zero vírgula zero cinco cinco, divida por um vírgula zero cinco cinco, e eleve o resultado à potência dois vírgula quatro.",
  "A codificação é o inverso exato: abaixo de zero vírgula zero zero três um três zero oito em linear, multiplique por doze vírgula noventa e dois; acima, a potência inversa, mesmo desvio.",
  "Os dois limiares são o mesmo ponto visto dos dois lados: divida o primeiro por doze vírgula noventa e dois e ele cai exatamente no segundo.",
  "Por que o trecho reto?",
  "A inclinação de uma curva de potência pura sobe para o infinito perto de zero, por isso o menor erro de arredondamento no sinal explodiria em um grande erro na luz.",
  "O segmento reto substitui essa inclinação infinita por uma fixa e suave: um sobre doze vírgula noventa e dois.",
  "As constantes são escolhidas, não arbitrárias: fazem os dois segmentos se encontrarem exatamente no limiar, com o mesmo valor e a mesma inclinação.",
  "Sem quebra.",
  "Em toda a faixa, o par ainda se comporta como um gama de cerca de dois vírgula dois.",
  "E a oito bits por canal, esse pé mantém utilizáveis os cerca de vinte valores de código mais escuros, em vez de esmagá-los no ruído."
 ]
]
ZH = [
    ["SDR 是标准动态范围的缩写。",
     "它是源自老式阴极射线管（CRT）的视频世界。",
     "它的限制就是显像管的限制。",
     "峰值亮度约为每平方米一百坎德拉。",
     "黑电平约为零点一。",
     "两者相除约为一千比一：这就是全部范围。",
     "颜色同样受限，仅限于我们之前见过的 Rec.709、sRGB 色域。"],
    ["和 SDR 世界中的一切一样，它的传递函数是伽马。",
     "SDR 信号用伽马曲线编码，而在显示端，参考标准是 BT.1886，它正式确立了这条曲线。",
     "我们在第五集和第六集已经用伽马弯曲过信号，所以这里只是一个指引，而不是重复：伽马就是 SDR 在光与数字之间转换的方式。"],
    ["现在来看 SDR 的核心色彩空间：sRGB，即标准 RGB。",
     "它由惠普和微软于一九九六年创建，后来由国际电工委员会 IEC 标准化。",
     "它围绕典型的 HDTV 观看条件构建。",
     "如今它是网络的色彩空间。",
     "当一幅图像不带任何色彩配置文件时，网络就直接假定为 sRGB。",
     "基本上，网上每一幅未标记的图像都被当作 sRGB 处理。"],
    ["sRGB 曲线通常被称为二点二伽马，但它不是一条纯幂曲线，也不是简单的二点四伽马。",
     "它是由两条函数在一个点上连接起来的。",
     "解码时：如果 sRGB 值小于或等于零点零四零四五，就除以十二点九二，得到线性光。",
     "高于该点时，加上零点零五五，除以一点零五五，再将结果乘幂二点四。",
     "编码是精确的逆运算：在线性值低于零点零零三一三零八时，乘以十二点九二；高于时，用逆幂运算，同样的偏移。",
     "两个阈值是从两侧看到的同一点：把第一个除以十二点九二，正好落在第二个上。",
     "为什么要有这段直线？",
     "纯幂曲线在接近零时斜率会攀升至无穷大，因此信号中最小的舍入误差也会在光中放大成巨大的误差。",
     "这段直线把无限大的斜率换成一个固定而平缓的斜率：十二点九二分之一。",
     "这些常数是刻意选定的，并非任意：它们让两段曲线恰好在阈值处相接，数值相同，斜率也相同。",
     "没有折点。",
     "在整个范围内，这对曲线整体上仍表现得像约二点二的伽马。",
     "在每通道八比特时，这个趾部让最暗的大约二十个码值保持可用，而不是被压进噪声里。"],
]
PA = [
    ["SDR ਦਾ ਮਤਲਬ ਹੈ ਸਟੈਂਡਰਡ ਡਾਇਨਾਮਿਕ ਰੇਂਜ।",
     "ਇਹ ਪੁਰਾਣੀ ਕੈਥੋਡ ਰੇ ਟਿਊਬ, CRT, ਤੋਂ ਵਿਰਾਸਤ ਵਿੱਚ ਮਿਲੀ ਵੀਡੀਓ ਦੁਨੀਆ ਹੈ।",
     "ਇਸ ਦੀਆਂ ਸੀਮਾਵਾਂ ਟਿਊਬ ਦੀਆਂ ਸੀਮਾਵਾਂ ਹਨ।",
     "ਸਿਖਰ ਚਮਕ ਲਗਭਗ ਸੌ ਕੈਂਡੇਲਾ ਪ੍ਰਤੀ ਵਰਗ ਮੀਟਰ ਹੈ।",
     "ਕਾਲਾ ਲਗਭਗ ਜ਼ੀਰੋ ਦਸ਼ਮਲਵ ਇੱਕ ਹੈ।",
     "ਇੱਕ ਨੂੰ ਦੂਜੇ ਨਾਲ ਵੰਡੋ ਅਤੇ ਤੁਹਾਨੂੰ ਲਗਭਗ ਹਜ਼ਾਰ ਤੋਂ ਇੱਕ ਮਿਲਦਾ ਹੈ: ਇਹੀ ਪੂਰੀ ਰੇਂਜ ਹੈ।",
     "ਅਤੇ ਰੰਗ ਵੀ ਓਨਾ ਹੀ ਸੀਮਤ ਹੈ, ਪਹਿਲਾਂ ਮਿਲੇ Rec.709, sRGB ਗੈਮਟ ਤੱਕ ਸੀਮਤ।"],
    ["SDR ਦੁਨੀਆ ਦੀ ਹਰ ਚੀਜ਼ ਵਾਂਗ, ਇਸਦਾ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ ਗਾਮਾ ਹੈ।",
     "SDR ਸਿਗਨਲ ਗਾਮਾ ਕਰਵ ਨਾਲ ਏਨਕੋਡ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਡਿਸਪਲੇ ਪਾਸੇ ਹਵਾਲਾ BT.1886 ਹੈ, ਉਹ ਮਿਆਰ ਜਿਸਨੇ ਉਸ ਕਰਵ ਨੂੰ ਰਸਮੀ ਰੂਪ ਦਿੱਤਾ।",
     "ਅਸੀਂ ਐਪੀਸੋਡ ਪੰਜ ਅਤੇ ਛੇ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਗਾਮਾ ਨਾਲ ਸਿਗਨਲ ਮੋੜੇ ਹਨ, ਇਸ ਲਈ ਇਸਨੂੰ ਇੱਕ ਇਸ਼ਾਰਾ ਸਮਝੋ, ਦੁਹਰਾਅ ਨਹੀਂ: ਗਾਮਾ ਬਸ ਉਹ ਤਰੀਕਾ ਹੈ ਜਿਸ ਨਾਲ SDR ਰੌਸ਼ਨੀ ਅਤੇ ਸੰਖਿਆਵਾਂ ਵਿਚਕਾਰ ਜਾਂਦਾ ਹੈ।"],
    ["ਹੁਣ SDR ਦੇ ਦਿਲ ਵਿੱਚ ਰੰਗ ਸਪੇਸ: sRGB, ਸਟੈਂਡਰਡ RGB।",
     "ਇਹ HP ਅਤੇ Microsoft ਵੱਲੋਂ ਉਨੀ ਸੌ ਛਿਆਨਵੇਂ ਵਿੱਚ ਬਣਾਇਆ ਗਿਆ ਸੀ, ਅਤੇ ਬਾਅਦ ਵਿੱਚ IEC, ਅੰਤਰਰਾਸ਼ਟਰੀ ਇਲੈਕਟ੍ਰੋਟੈਕਨੀਕਲ ਕਮਿਸ਼ਨ, ਵੱਲੋਂ ਮਿਆਰੀ ਬਣਾਇਆ ਗਿਆ।",
     "ਇਹ ਆਮ HDTV ਦੇਖਣ ਦੀਆਂ ਹਾਲਤਾਂ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਬਣਾਇਆ ਗਿਆ ਸੀ।",
     "ਅੱਜ ਇਹ ਵੈੱਬ ਦਾ ਰੰਗ ਸਪੇਸ ਹੈ।",
     "ਜਦੋਂ ਕਿਸੇ ਤਸਵੀਰ ਵਿੱਚ ਕੋਈ ਰੰਗ ਪ੍ਰੋਫਾਈਲ ਨਹੀਂ ਹੁੰਦਾ, ਵੈੱਬ ਬਸ sRGB ਮੰਨ ਲੈਂਦਾ ਹੈ।",
     "ਅਸਲ ਵਿੱਚ, ਔਨਲਾਈਨ ਹਰ ਬਿਨਾਂ-ਟੈਗ ਤਸਵੀਰ ਨੂੰ sRGB ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ।"],
    ["sRGB ਕਰਵ ਨੂੰ ਆਮ ਤੌਰ 'ਤੇ ਗਾਮਾ ਦੋ ਦਸ਼ਮਲਵ ਦੋ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਪਰ ਇਹ ਸ਼ੁੱਧ ਪਾਵਰ ਕਰਵ ਨਹੀਂ ਹੈ, ਅਤੇ ਨਾ ਹੀ ਇਹ ਸਾਦਾ ਗਾਮਾ ਦੋ ਦਸ਼ਮਲਵ ਚਾਰ ਹੈ।",
     "ਇਹ ਦੋ ਫੰਕਸ਼ਨ ਹਨ ਜੋ ਇੱਕੋ ਬਿੰਦੂ 'ਤੇ ਜੁੜੇ ਹੋਏ ਹਨ।",
     "ਡੀਕੋਡ ਕਰਨ ਲਈ: ਜੇ sRGB ਮੁੱਲ ਜ਼ੀਰੋ ਦਸ਼ਮਲਵ ਜ਼ੀਰੋ ਚਾਰ ਜ਼ੀਰੋ ਚਾਰ ਪੰਜ ਜਾਂ ਇਸ ਤੋਂ ਘੱਟ ਹੈ, ਤਾਂ ਲੀਨੀਅਰ ਰੌਸ਼ਨੀ ਲਈ ਇਸਨੂੰ ਬਾਰਾਂ ਦਸ਼ਮਲਵ ਨੌਂ ਦੋ ਨਾਲ ਵੰਡੋ।",
     "ਉਸ ਬਿੰਦੂ ਤੋਂ ਉੱਪਰ, ਜ਼ੀਰੋ ਦਸ਼ਮਲਵ ਜ਼ੀਰੋ ਪੰਜ ਪੰਜ ਜੋੜੋ, ਇੱਕ ਦਸ਼ਮਲਵ ਜ਼ੀਰੋ ਪੰਜ ਪੰਜ ਨਾਲ ਵੰਡੋ, ਅਤੇ ਨਤੀਜੇ ਨੂੰ ਦੋ ਦਸ਼ਮਲਵ ਚਾਰ ਦੀ ਪਾਵਰ 'ਤੇ ਚੁੱਕੋ।",
     "ਏਨਕੋਡਿੰਗ ਇਸਦਾ ਬਿਲਕੁਲ ਉਲਟ ਹੈ: ਲੀਨੀਅਰ ਵਿੱਚ ਜ਼ੀਰੋ ਦਸ਼ਮਲਵ ਜ਼ੀਰੋ ਜ਼ੀਰੋ ਤਿੰਨ ਇੱਕ ਤਿੰਨ ਜ਼ੀਰੋ ਅੱਠ ਤੋਂ ਹੇਠਾਂ, ਬਾਰਾਂ ਦਸ਼ਮਲਵ ਨੌਂ ਦੋ ਨਾਲ ਗੁਣਾ ਕਰੋ; ਇਸ ਤੋਂ ਉੱਪਰ, ਉਲਟ ਪਾਵਰ, ਉਹੀ ਆਫਸੈੱਟ।",
     "ਦੋਵੇਂ ਥ੍ਰੈਸ਼ਹੋਲਡ ਦੋਵੇਂ ਪਾਸਿਆਂ ਤੋਂ ਦੇਖਿਆ ਇੱਕੋ ਬਿੰਦੂ ਹਨ: ਪਹਿਲੇ ਨੂੰ ਬਾਰਾਂ ਦਸ਼ਮਲਵ ਨੌਂ ਦੋ ਨਾਲ ਵੰਡੋ ਅਤੇ ਤੁਸੀਂ ਬਿਲਕੁਲ ਦੂਜੇ 'ਤੇ ਪਹੁੰਚ ਜਾਂਦੇ ਹੋ।",
     "ਸਿੱਧਾ ਹਿੱਸਾ ਕਿਉਂ?",
     "ਸ਼ੁੱਧ ਪਾਵਰ ਕਰਵ ਦੀ ਢਲਾਨ ਜ਼ੀਰੋ ਦੇ ਨੇੜੇ ਅਨੰਤ ਵੱਲ ਚੜ੍ਹਦੀ ਹੈ, ਇਸ ਲਈ ਸਿਗਨਲ ਵਿੱਚ ਸਭ ਤੋਂ ਛੋਟੀ ਗੋਲ ਕਰਨ ਦੀ ਗਲਤੀ ਵੀ ਰੌਸ਼ਨੀ ਵਿੱਚ ਵੱਡੀ ਗਲਤੀ ਬਣ ਕੇ ਫਟੇਗੀ।",
     "ਸਿੱਧਾ ਹਿੱਸਾ ਉਸ ਅਨੰਤ ਢਲਾਨ ਨੂੰ ਇੱਕ ਸਥਿਰ, ਕੋਮਲ ਢਲਾਨ ਨਾਲ ਬਦਲ ਦਿੰਦਾ ਹੈ: ਬਾਰਾਂ ਦਸ਼ਮਲਵ ਨੌਂ ਦੋ ਵਿੱਚੋਂ ਇੱਕ।",
     "ਅਤੇ ਸਥਿਰਾਂਕ ਚੁਣੇ ਗਏ ਹਨ, ਮਨਮਰਜ਼ੀ ਦੇ ਨਹੀਂ: ਉਹ ਦੋਵਾਂ ਹਿੱਸਿਆਂ ਨੂੰ ਬਿਲਕੁਲ ਥ੍ਰੈਸ਼ਹੋਲਡ 'ਤੇ ਮਿਲਾਉਂਦੇ ਹਨ, ਇੱਕੋ ਮੁੱਲ ਅਤੇ ਇੱਕੋ ਢਲਾਨ ਨਾਲ।",
     "ਕੋਈ ਕਿੰਕ ਨਹੀਂ।",
     "ਪੂਰੀ ਰੇਂਜ ਵਿੱਚ, ਇਹ ਜੋੜਾ ਫਿਰ ਵੀ ਲਗਭਗ ਦੋ ਦਸ਼ਮਲਵ ਦੋ ਦੇ ਗਾਮਾ ਵਾਂਗ ਵਿਵਹਾਰ ਕਰਦਾ ਹੈ।",
     "ਅਤੇ ਪ੍ਰਤੀ ਚੈਨਲ ਅੱਠ ਬਿੱਟਾਂ 'ਤੇ, ਉਹ ਪੈਰ ਸਭ ਤੋਂ ਹਨੇਰੇ ਲਗਭਗ ਵੀਹ ਕੋਡ ਮੁੱਲਾਂ ਨੂੰ ਵਰਤੋਂਯੋਗ ਰੱਖਦਾ ਹੈ, ਉਨ੍ਹਾਂ ਨੂੰ ਸ਼ੋਰ ਵਿੱਚ ਕੁਚਲਣ ਦੀ ਬਜਾਏ।"],
]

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
    segment, when present, is only a cross-check: out/seg can hold a
    STALE segment from an older cut (the VM carried a 67.1 s seg4 from
    an intermediate rework build against the current 99.5 s beat), and
    probing it silently corrupted every later beat's offsets."""
    ds = []
    for beat in range(1, 5):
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
        with open(os.path.join(SUBS, f"sdr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "sdr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Standard Dynamic Range", 2: "Gamma", 3: "sRGB", 4: "sRGB Transfer Function"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Episode 7 — What is SDR? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Nov 25, 2026) — native-speaker review recommended before publishing.",
                 ""]
        for bi, sents in enumerate(LANGS[lang], 1):
            lines.append(f"## Beat {bi} — {titles[bi]}")
            lines.append('"' + " ".join(sents) + '"')
            lines.append("")
        with open(os.path.join(HERE, f"script.{lang}.md"), "w") as f:
            f.write("\n".join(lines))
    print("STATS", stats)


if __name__ == "__main__":
    main()
