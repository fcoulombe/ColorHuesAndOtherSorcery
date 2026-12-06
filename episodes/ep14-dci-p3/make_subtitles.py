#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 12 — DCI-P3, 7 languages.
English from panels.DISPLAY; translations sentence-aligned 1:1, glossary
terms (color space / gamut family) per files/i18n/glossary.md.
Timing: word-share within each beat, beat offsets from out/seg durations.
4 beats since the Nov 26, 2026 expansion (DCI-P3 vs Display P3);
5 beats since Dec 6, 2026 (Pointer's gamut intro beat added at the
owner's decision — the old beats 1–4 shifted down one).

Cue splitting is sentence-first (panels.split_sentences / panels.
cue_chunks — shared with the burned portrait .ass in panels.py, so both
caption forms carry identical cue texts): a cue never crosses a
sentence boundary, and a sentence too long for one cue (~84 chars /
2 lines; 36 chars for zh) breaks only at a clause boundary — comma,
semicolon, colon, em dash, conjunction as fallback — never mid-phrase.
Cue counts therefore differ per language (sentence lengths differ);
the 1:1 alignment that matters is at sentence level, asserted below.
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import panels
SUBS = os.path.join(HERE, "subtitles"); os.makedirs(SUBS, exist_ok=True)
ATEMPO = 0.92


EN = [panels.split_sentences(t) for t in panels.DISPLAY]
FR = [
["Cet épisode parle de P3 — le grand triangle dans lequel les films sont conditionnés.", "Mais pourquoi ce triangle a-t-il exactement cette taille?", "Il n'a pas été choisi au hasard.", "En 1980, Michael Pointer a mesuré les couleurs que les surfaces réelles reflètent — peintures, tissus, peau, feuilles — sous une lumière diffuse.", "Cet ensemble mesuré, le gamut de Pointer, remplit 47,9 % du diagramme xy CIE 1931.", "Et depuis, c'est l'étalon auquel chaque espace de couleur est noté : quelle part du gamut de Pointer votre triangle peut-il couvrir?", "sRGB en couvre 69,4 %.", "P3 en couvre 86,9 %.", "Le Rec. 2020 en couvre 99,9 %.", "Alors quand cet épisode appelle P3 l'étalon du large gamut, il s'appuie sur une mesure."],
["DCI-P3 est un gamut de couleurs né au cinéma.", "Il a été introduit en 2005 par Digital Cinema Initiatives, dans le cadre de la spécification DCDM qui définit comment les films sont conditionnés pour la distribution en salles.", "Sur le diagramme de chromaticité, son triangle s'étend bien au-delà de sRGB."],
["Display P3 reprend ces mêmes primaires et les reconditionne en un espace d'affichage RGB ordinaire.", "Le point blanc passe à D65, le blanc standard des écrans du quotidien, et la courbe de transfert est la familière courbe sRGB.", "Apple l'a introduit en 2015, sur l'iMac et l'iPhone, et il est décrit dans le document SMPTE EG 432-1.", "Quand un téléphone ou un moniteur se vante de P3 aujourd'hui, c'est de ce P3-là qu'il s'agit."],
["Tracez les deux espaces, et les deux triangles se superposent exactement — mêmes primaires, même contour.", "Les vraies différences se cachent dans les détails.", "D'abord, le point blanc.", "DCI-P3 vise un blanc de salle spécial, nettement plus vert que la lumière du jour, tandis que Display P3 utilise le simple D65.", "Ensuite, le transfert.", "La version cinéma est un gamma pur de 2,6, masterisée pour une salle obscure à 48 candelas par mètre carré, et les films voyagent dans un DCP en X′Y′Z′ 12 bits.", "Display P3 fonctionne à la luminosité normale d'un écran, avec la courbe sRGB.", "Confondez les deux — étalonnez dans l'un, affichez-le comme l'autre — et les blancs dérivent, et les tons moyens changent de contraste.", "C'est le même P3, et ce n'est pas la même image."],
["Et vous avez déjà rencontré P3 dans cette série, comme étalon du large gamut.", "Il se situe entre les deux triangles que vous connaissez déjà : un bon cran plus large que sRGB, et toujours bien à l'intérieur du Rec. 2020.", "Quand quoi que ce soit se vante de couleurs larges, P3 est la barre à laquelle il est mesuré."]]
ES = [
["Este episodio trata de P3 — el triángulo amplio en el que se empaquetan las películas.", "Pero ¿por qué ese triángulo tiene exactamente ese tamaño?", "No fue elegido al azar.", "En 1980, Michael Pointer midió los colores que reflejan las superficies reales — pinturas, telas, piel, hojas — bajo luz difusa.", "Ese conjunto medido, la gama de Pointer, llena el 47,9 % del diagrama xy CIE 1931.", "Y desde entonces, es la vara con la que se califica cada espacio de color: ¿cuánto de la gama de Pointer puede cubrir tu triángulo?", "sRGB cubre el 69,4 %.", "P3 cubre el 86,9 %.", "Rec. 2020 cubre el 99,9 %.", "Así que cuando este episodio llama a P3 la vara de medir de la gama amplia, se apoya en una medición."],
["DCI-P3 es una gama de colores nacida en el cine.", "Fue introducido en 2005 por Digital Cinema Initiatives, como parte de la especificación DCDM que define cómo se empaquetan las películas para su distribución en salas.", "En el diagrama de cromaticidad, su triángulo llega mucho más allá de sRGB."],
["Display P3 toma esos mismos primarios y los reempaqueta como un espacio de visualización RGB ordinario.", "El punto blanco pasa a D65, el blanco estándar de las pantallas cotidianas, y la curva de transferencia es la familiar curva sRGB.", "Apple lo introdujo en 2015, en el iMac y el iPhone, y está recogido en el documento SMPTE EG 432-1.", "Cuando un teléfono o un monitor presume de P3 hoy, se refiere a este P3."],
["Dibuja ambos espacios y los dos triángulos caen exactamente uno sobre el otro: mismos primarios, mismo contorno.", "Las diferencias reales se esconden en la letra pequeña.", "Primero, el punto blanco.", "DCI-P3 apunta a un blanco de sala especial, notablemente más verde que la luz del día, mientras que Display P3 usa el simple D65.", "Segundo, la transferencia.", "La versión de cine es una gamma pura de 2,6, masterizada para una sala oscura a 48 candelas por metro cuadrado, y las películas viajan dentro de un DCP como X′Y′Z′ de 12 bits.", "Display P3 funciona con el brillo normal de una pantalla, con la curva sRGB.", "Confunde los dos — etalona en uno, muéstralo como el otro — y los blancos se desplazan, y los tonos medios cambian de contraste.", "Es el mismo P3, y no es la misma imagen."],
["Y ya conociste P3 en esta serie, como la vara de medir de la gama amplia.", "Se sitúa entre los dos triángulos que ya conoces: un buen paso más ancho que sRGB, y todavía bien dentro de Rec. 2020.", "Cuando algo presume de color amplio, P3 es la vara con la que se mide."]]
IT = [
["Questo episodio parla di P3 — l'ampio triangolo in cui i film vengono confezionati.", "Ma perché quel triangolo ha esattamente quella dimensione?", "Non è stato scelto a caso.", "Nel 1980, Michael Pointer misurò i colori che le superfici reali riflettono — vernici, tessuti, pelle, foglie — sotto una luce diffusa.", "Quell'insieme misurato, il gamut di Pointer, riempie il 47,9% del diagramma xy CIE 1931.", "E da allora è il metro con cui ogni spazio colore viene valutato: quanto del gamut di Pointer può coprire il tuo triangolo?", "sRGB ne copre il 69,4%.", "P3 ne copre l'86,9%.", "Rec. 2020 ne copre il 99,9%.", "Così, quando questo episodio chiama P3 il metro di misura del gamut ampio, si appoggia su una misura."],
["DCI-P3 è un gamut di colori nato nel cinema.", "È stato introdotto nel 2005 da Digital Cinema Initiatives, come parte della specifica DCDM che definisce come i film vengono confezionati per la distribuzione nelle sale.", "Sul diagramma di cromaticità, il suo triangolo arriva ben oltre sRGB."],
["Display P3 prende gli stessi primari e li reimpacchetta come un normale spazio di visualizzazione RGB.", "Il punto di bianco passa a D65, il bianco standard degli schermi di tutti i giorni, e la curva di trasferimento è la familiare curva sRGB.", "Apple lo ha introdotto nel 2015, su iMac e iPhone, ed è descritto nel documento SMPTE EG 432-1.", "Quando un telefono o un monitor vanta P3 oggi, è di questo P3 che parla."],
["Disegna entrambi gli spazi, e i due triangoli si sovrappongono esattamente — stessi primari, stesso contorno.", "Le vere differenze si nascondono nei dettagli.", "Primo, il punto di bianco.", "DCI-P3 punta a uno speciale bianco da sala, nettamente più verde della luce diurna, mentre Display P3 usa il semplice D65.", "Secondo, il trasferimento.", "La versione cinematografica è una gamma pura di 2,6, masterizzata per una sala buia a 48 candele per metro quadrato, e i film viaggiano in un DCP come X′Y′Z′ a 12 bit.", "Display P3 funziona alla normale luminosità di uno schermo, con la curva sRGB.", "Confondi i due — correggi il colore in uno, mostralo come l'altro — e i bianchi slittano, e i mezzitoni cambiano contrasto.", "È lo stesso P3, e non è la stessa immagine."],
["E hai già incontrato P3 in questa serie, come metro di misura del gamut ampio.", "Si colloca tra i due triangoli che già conosci: un bel passo più ampio di sRGB, e ancora ben dentro Rec. 2020.", "Quando qualcosa vanta colori ampi, P3 è l'asticella con cui viene misurato."]]
PT = [
["Este episódio é sobre o P3 — o triângulo amplo em que os filmes são empacotados.", "Mas por que esse triângulo tem exatamente esse tamanho?", "Ele não foi escolhido ao acaso.", "Em 1980, Michael Pointer mediu as cores que as superfícies reais refletem — tintas, tecidos, pele, folhas — sob luz difusa.", "Esse conjunto medido, a gama de Pointer, preenche 47,9% do diagrama xy CIE 1931.", "E desde então, é a régua pela qual cada espaço de cor é avaliado: quanto da gama de Pointer o seu triângulo consegue cobrir?", "O sRGB cobre 69,4% dela.", "O P3 cobre 86,9%.", "O Rec. 2020 cobre 99,9%.", "Então, quando este episódio chama o P3 de régua da gama ampla, ele se apoia em uma medição."],
["DCI-P3 é uma gama de cores nascida no cinema.", "Foi introduzido em 2005 pela Digital Cinema Initiatives, como parte da especificação DCDM que define como os filmes são empacotados para distribuição em salas.", "No diagrama de cromaticidade, seu triângulo vai muito além do sRGB."],
["Display P3 pega nesses mesmos primários e os reempacota como um espaço de exibição RGB comum.", "O ponto branco passa para D65, o branco padrão das telas do dia a dia, e a curva de transferência é a familiar curva sRGB.", "A Apple o introduziu em 2015, no iMac e no iPhone, e ele está descrito no documento SMPTE EG 432-1.", "Quando um telefone ou monitor se gaba de P3 hoje, é deste P3 que ele está falando."],
["Desenhe os dois espaços, e os dois triângulos caem exatamente um sobre o outro — mesmos primários, mesmo contorno.", "As diferenças reais se escondem nos detalhes.", "Primeiro, o ponto branco.", "O DCI-P3 mira em um branco de sala especial, visivelmente mais verde que a luz do dia, enquanto o Display P3 usa o simples D65.", "Segundo, a transferência.", "A versão de cinema é um gama puro de 2,6, masterizada para uma sala escura a 48 candelas por metro quadrado, e os filmes viajam dentro de um DCP como X′Y′Z′ de 12 bits.", "O Display P3 funciona no brilho normal de uma tela, com a curva sRGB.", "Confunda os dois — faça a gradação em um, exiba como o outro — e os brancos mudam, e os tons médios mudam de contraste.", "É o mesmo P3, e não é a mesma imagem."],
["E você já encontrou o P3 nesta série, como a régua da gama ampla.", "Ele fica entre os dois triângulos que você já conhece: um bom passo mais largo que o sRGB, e ainda bem dentro do Rec. 2020.", "Quando qualquer coisa se gaba de cores amplas, o P3 é a régua pela qual é medida."]]
ZH = [
["本集讲的是 P3——电影打包所用的那个宽三角形。", "但为什么那个三角形恰好是这个大小？", "它不是随意选定的。", "1980年，Michael Pointer 测量了真实表面反射的颜色——油漆、织物、皮肤、树叶——在漫射光之下。", "这个测量得到的集合，即 Pointer 色域，占据了 CIE 1931 xy 图的 47.9%。", "从那时起，它就是衡量每个色彩空间的标尺：你的三角形能覆盖 Pointer 色域的多少？", "sRGB 覆盖了其中的 69.4%。", "P3 覆盖了 86.9%。", "Rec. 2020 覆盖了 99.9%。", "所以，当本集称 P3 为广色域的标尺时，它依据的是一次测量。"],
["DCI-P3 是一个诞生于电影的色域。", "它由数字电影倡导组织于2005年推出，是 DCDM 规范的一部分，该规范定义了电影如何打包用于影院发行。", "在色度图上，它的三角形远远超出了 sRGB。"],
["Display P3 采用相同的三原色，将它们重新包装成一个普通的 RGB 显示色彩空间。", "白点变为 D65，即日常屏幕的标准白，传输曲线则是大家熟悉的 sRGB 曲线。", "苹果在2015年推出了它，用于 iMac 和 iPhone，它被记录在 SMPTE EG 432-1 文档中。", "如今当一部手机或显示器宣称支持 P3 时，指的就是这个 P3。"],
["把两个色彩空间画出来，两个三角形会精确地重叠在一起——相同的三原色，相同的轮廓。", "真正的区别藏在细节里。", "第一，白点。", "DCI-P3 采用一种特殊的影院白，明显比日光更绿，而 Display P3 使用普通的 D65。", "第二，传输曲线。", "影院版是纯粹的 2.6 伽马，为黑暗的影院以每平方米 48 坎德拉进行母版制作，电影以 12 位 X′Y′Z′ 的形式装在 DCP 中传输。", "Display P3 在屏幕的正常亮度下运行，使用 sRGB 曲线。", "把两者混淆——按一个调色，按另一个显示——白色就会偏移，中间调的对比度也会改变。", "这是同一个 P3，却不是同一幅画面。"],
["而你已经在本系列中见过 P3，它是广色域的标尺。", "它位于你已经认识的两个三角形之间：比 sRGB 宽出一大步，又仍远在 Rec. 2020 之内。", "当任何东西炫耀其广色域时，P3 就是衡量它的那把标尺。"]]
PA = [
["ਇਹ ਐਪੀਸੋਡ P3 ਬਾਰੇ ਹੈ — ਉਹ ਚੌੜੀ ਤਿਕੋਣ ਜਿਸ ਵਿੱਚ ਫ਼ਿਲਮਾਂ ਪੈਕ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।", "ਪਰ ਉਹ ਤਿਕੋਣ ਬਿਲਕੁਲ ਇਸੇ ਆਕਾਰ ਦੀ ਕਿਉਂ ਹੈ?", "ਇਹ ਬੇਤਰਤੀਬ ਨਹੀਂ ਚੁਣੀ ਗਈ।", "1980 ਵਿੱਚ, Michael Pointer ਨੇ ਉਹ ਰੰਗ ਮਾਪੇ ਜੋ ਅਸਲ ਸਤਹਾਂ ਪਰਤਦੀਆਂ ਹਨ — ਰੰਗ-ਰੋਗਨ, ਕੱਪੜੇ, ਚਮੜੀ, ਪੱਤੇ — ਫੈਲੀ ਹੋਈ ਰੌਸ਼ਨੀ ਹੇਠ।", "ਉਹ ਮਾਪਿਆ ਹੋਇਆ ਸਮੂਹ, Pointer ਦਾ ਗੈਮਟ, CIE 1931 xy ਚਿੱਤਰ ਦਾ 47.9% ਭਰਦਾ ਹੈ।", "ਅਤੇ ਉਦੋਂ ਤੋਂ, ਇਹੀ ਉਹ ਮਾਪਦੰਡ ਹੈ ਜਿਸ ਨਾਲ ਹਰ ਰੰਗ ਸਪੇਸ ਨੂੰ ਪਰਖਿਆ ਜਾਂਦਾ ਹੈ: ਤੁਹਾਡੀ ਤਿਕੋਣ Pointer ਦੇ ਗੈਮਟ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਢੱਕ ਸਕਦੀ ਹੈ?", "sRGB ਇਸਦਾ 69.4% ਢੱਕਦਾ ਹੈ।", "P3 86.9% ਢੱਕਦਾ ਹੈ।", "Rec. 2020 99.9% ਢੱਕਦਾ ਹੈ।", "ਇਸ ਲਈ ਜਦੋਂ ਇਹ ਐਪੀਸੋਡ P3 ਨੂੰ ਵਾਈਡ-ਗੈਮਟ ਦਾ ਮਾਪਦੰਡ ਕਹਿੰਦਾ ਹੈ, ਤਾਂ ਇਹ ਇੱਕ ਮਾਪ 'ਤੇ ਖੜ੍ਹਾ ਹੈ।"],
["DCI-P3 ਇੱਕ ਰੰਗ ਗੈਮਟ ਹੈ ਜੋ ਸਿਨੇਮਾ ਵਿੱਚ ਪੈਦਾ ਹੋਇਆ।", "ਇਹ 2005 ਵਿੱਚ ਡਿਜੀਟਲ ਸਿਨੇਮਾ ਇਨੀਸ਼ੀਏਟਿਵਜ਼ ਵੱਲੋਂ ਪੇਸ਼ ਕੀਤਾ ਗਿਆ ਸੀ, DCDM ਨਿਰਧਾਰਨ ਦੇ ਹਿੱਸੇ ਵਜੋਂ ਜੋ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ ਕਿ ਫ਼ਿਲਮਾਂ ਥੀਏਟਰ ਵੰਡ ਲਈ ਕਿਵੇਂ ਪੈਕ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।", "ਕਰੋਮੈਟਿਸਿਟੀ ਚਿੱਤਰ 'ਤੇ, ਇਸਦੀ ਤਿਕੋਣ sRGB ਤੋਂ ਕਾਫ਼ੀ ਅੱਗੇ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ।"],
["Display P3 ਉਹੀ ਮੁੱਢਲੇ ਰੰਗ ਲੈਂਦਾ ਹੈ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਇੱਕ ਆਮ RGB ਡਿਸਪਲੇ ਸਪੇਸ ਵਜੋਂ ਮੁੜ ਪੈਕ ਕਰਦਾ ਹੈ।", "ਚਿੱਟਾ ਬਿੰਦੂ D65 'ਤੇ ਚਲਾ ਜਾਂਦਾ ਹੈ, ਰੋਜ਼ਾਨਾ ਸਕ੍ਰੀਨਾਂ ਦਾ ਮਿਆਰੀ ਚਿੱਟਾ, ਅਤੇ ਟ੍ਰਾਂਸਫਰ ਕਰਵ ਜਾਣੀ-ਪਛਾਣੀ sRGB ਕਰਵ ਹੈ।", "ਐਪਲ ਨੇ ਇਸਨੂੰ 2015 ਵਿੱਚ ਪੇਸ਼ ਕੀਤਾ, iMac ਅਤੇ iPhone 'ਤੇ, ਅਤੇ ਇਹ SMPTE EG 432-1 ਦਸਤਾਵੇਜ਼ ਵਿੱਚ ਦਰਜ ਹੈ।", "ਜਦੋਂ ਅੱਜ ਕੋਈ ਫ਼ੋਨ ਜਾਂ ਮਾਨੀਟਰ P3 ਦਾ ਦਾਅਵਾ ਕਰਦਾ ਹੈ, ਤਾਂ ਉਸਦਾ ਮਤਲਬ ਇਹੀ P3 ਹੁੰਦਾ ਹੈ।"],
["ਦੋਵਾਂ ਸਪੇਸਾਂ ਨੂੰ ਬਣਾਓ, ਅਤੇ ਦੋਵੇਂ ਤਿਕੋਣ ਬਿਲਕੁਲ ਇੱਕ ਦੂਜੇ 'ਤੇ ਆ ਪੈਂਦੀਆਂ ਹਨ — ਉਹੀ ਮੁੱਢਲੇ ਰੰਗ, ਉਹੀ ਰੂਪ-ਰੇਖਾ।", "ਅਸਲ ਫ਼ਰਕ ਵੇਰਵਿਆਂ ਵਿੱਚ ਲੁਕੇ ਹਨ।", "ਪਹਿਲਾਂ, ਚਿੱਟਾ ਬਿੰਦੂ।", "DCI-P3 ਇੱਕ ਖ਼ਾਸ ਥੀਏਟਰ ਚਿੱਟੇ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ, ਜੋ ਦਿਨ ਦੀ ਰੌਸ਼ਨੀ ਨਾਲੋਂ ਸਾਫ਼ ਤੌਰ 'ਤੇ ਹਰਾ ਹੈ, ਜਦਕਿ Display P3 ਸਾਦਾ D65 ਵਰਤਦਾ ਹੈ।", "ਦੂਜਾ, ਟ੍ਰਾਂਸਫਰ।", "ਸਿਨੇਮਾ ਵਰਜ਼ਨ 2.6 ਦਾ ਸ਼ੁੱਧ ਗਾਮਾ ਹੈ, ਹਨੇਰੀ ਸਾਲ ਲਈ 48 ਕੈਂਡੇਲਾ ਪ੍ਰਤੀ ਵਰਗ ਮੀਟਰ 'ਤੇ ਮਾਸਟਰ ਕੀਤਾ ਗਿਆ, ਅਤੇ ਫ਼ਿਲਮਾਂ DCP ਦੇ ਅੰਦਰ 12-ਬਿਟ X′Y′Z′ ਵਜੋਂ ਸਫ਼ਰ ਕਰਦੀਆਂ ਹਨ।", "Display P3 ਸਕ੍ਰੀਨ ਦੀ ਆਮ ਚਮਕ 'ਤੇ ਚੱਲਦਾ ਹੈ, sRGB ਕਰਵ ਨਾਲ।", "ਦੋਵਾਂ ਨੂੰ ਰਲਾਓ — ਇੱਕ ਵਿੱਚ ਗਰੇਡ ਕਰੋ, ਦੂਜੇ ਵਜੋਂ ਵਿਖਾਓ — ਅਤੇ ਚਿੱਟੇ ਰੰਗ ਬਦਲ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਵਿਚਕਾਰਲੇ ਟੋਨਾਂ ਦਾ ਕੰਟ੍ਰਾਸਟ ਬਦਲ ਜਾਂਦਾ ਹੈ।", "ਇਹ ਉਹੀ P3 ਹੈ, ਅਤੇ ਇਹ ਉਹੀ ਤਸਵੀਰ ਨਹੀਂ ਹੈ।"],
["ਅਤੇ ਤੁਸੀਂ ਇਸ ਲੜੀ ਵਿੱਚ P3 ਨੂੰ ਪਹਿਲਾਂ ਹੀ ਮਿਲ ਚੁੱਕੇ ਹੋ, ਵਾਈਡ-ਗੈਮਟ ਦੇ ਮਾਪਦੰਡ ਵਜੋਂ।", "ਇਹ ਉਹਨਾਂ ਦੋ ਤਿਕੋਣਾਂ ਦੇ ਵਿਚਕਾਰ ਬੈਠਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਜਾਣਦੇ ਹੋ: sRGB ਨਾਲੋਂ ਇੱਕ ਚੰਗਾ ਕਦਮ ਚੌੜਾ, ਅਤੇ ਫਿਰ ਵੀ Rec. 2020 ਦੇ ਚੰਗੀ ਤਰ੍ਹਾਂ ਅੰਦਰ।", "ਜਦੋਂ ਕੋਈ ਵੀ ਚੀਜ਼ ਵਾਈਡ ਰੰਗ ਦਾ ਦਾਅਵਾ ਕਰਦੀ ਹੈ, ਤਾਂ P3 ਉਹ ਮਾਪਦੰਡ ਹੈ ਜਿਸ ਨਾਲ ਉਸਨੂੰ ਮਾਪਿਆ ਜਾਂਦਾ ਹੈ।"]]
LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt": PT, "zh": ZH, "pa": PA}
NAMES = {"fr": "Français", "es": "Español", "it": "Italiano", "pt": "Português", "zh": "中文（简体）", "pa": "ਪੰਜਾਬੀ"}

def dur(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", p], capture_output=True, text=True)
    return float(json.loads(o.stdout)["format"]["duration"])

def seg_durs():
    ds = []
    for b in range(1, 6):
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
        for c in chunks:
            sd = d * weight(c) / total; n += 1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t + sd)}\n{c}\n"); t += sd
        offset += d
    p = os.path.join(SUBS, f"ep14-dci-p3.{lang}.srt")
    open(p, "w", encoding="utf-8").write("\n".join(lines))
    return p, n

def write_md(lang, beats):
    out = [f"# Episode 11 — What is DCI-P3? — script ({NAMES[lang]})\n",
           "Machine draft — native review recommended before publishing.\n",
           "Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.\n"]
    for i, beat in enumerate(beats):
        out.append(f"## Beat {i + 1} — {panels.TITLES[i]}")
        out.append('"' + " ".join(beat) + '"\n')
    p = os.path.join(HERE, f"script.{lang}.md")
    open(p, "w", encoding="utf-8").write("\n".join(out))
    return p

def main():
    ds = seg_durs(); print("segs", [round(d, 2) for d in ds], "total", round(sum(ds), 2))
    counts = {}
    for lang, beats in LANGS.items():
        assert len(beats) == 5
        for b, (tb, eb) in enumerate(zip(beats, EN)):
            assert len(tb) == len(eb), f"{lang} beat{b + 1} {len(tb)}!={len(eb)}"
        p, n = write_srt(lang, beats, ds); counts[lang] = n; print("srt", p, n)
        if lang != "en":
            print("script", write_md(lang, beats))
    print("cue counts per language (differ by design — clause splitting "
          "depends on each language's sentence lengths):", counts)

if __name__ == "__main__":
    main()
