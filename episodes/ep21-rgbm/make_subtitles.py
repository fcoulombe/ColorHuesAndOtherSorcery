#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 20 — What is RGBM?, in 8 languages.

English sentences come from panels.DISPLAY. Translations below are
sentence-aligned 1:1 with the English (same sentences, same order, same beat
structure), keeping RGBM / RGBE / HDR as standard terms. Timing: sentence windows come from panels.sentence_windows() —
ASR-anchored onsets from timings.json (make_timings.py) when it exists,
else word share over the beat's SPEECH duration (segment minus
TAIL_PAD). English chunks start at their first word's measured onset;
other languages share their sentence's window by word count (character
count for zh), since the audio is the English take in every track. Beat
offsets are cumulative segment durations from the plain episode build.
The Studio SRT (subtitles/rgbm.en.studio.srt) is the English
track shifted by the intro card's duration, regenerated here so it can
never go stale against the embedded track.

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa (machine-draft
header) and subtitles/ep21-rgbm.<lang>.srt for all 8 languages
(en included). Run AFTER build_umbrella.py (segment durations are read
from out/seg/).

Cue splitting is sentence-first (panels.split_sentences /
panels.cue_chunks — shared with the burned portrait .ass in panels.py,
so both caption forms carry identical cue texts): a cue never crosses
a sentence boundary, and a sentence too long for one cue (~84 chars /
2 lines; 36 chars for zh) breaks only at a clause boundary. Cue counts
therefore differ per language; the 1:1 alignment that matters is at
sentence level, asserted below.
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

FR = [['Voici un problème familier.', 'Vous avez des données HDR — une lightmap, une sonde de réflexion, quelque chose avec une vraie luminosité dedans, des valeurs bien au-delà de un.', "Et le matériel devant vous ne vous offre qu'une texture ordinaire de huit bits et rien d'autre : pas de demi-flottants, pas de compression par blocs HDR.", "Huit bits par canal s'arrêtent à un.", 'Tout ce qui est plus lumineux est écrêté.', "L'astuce qui donne son nom à cet épisode est un moyen de faire passer cette luminosité en contrebande malgré tout.", "Vous divisez la couleur par un multiplicateur unique avant de la stocker, ce qui ramène les valeurs dans la plage qu'une texture de huit bits peut contenir.", "Et le multiplicateur lui-même va dans le seul canal que vous n'utilisiez pas : l'alpha.", "À l'échantillonnage, le shader relit le multiplicateur dans l'alpha et multiplie une fois, et la luminosité d'origine est restaurée.", 'Quatre canaux de huit bits, qui transportent une lumière bien au-delà de un.'], ["L'idée est plus ancienne qu'elle n'en a l'air.", "Le format d'image Radiance l'a fait le premier, avec RGBE : trois canaux de couleur de huit bits, et le quatrième octet contenant un exposant partagé — une seule puissance de deux qui remet les trois canaux à l'échelle au décodage.", "RGBM garde la forme et remplace l'exposant par un multiplicateur.", "La couleur stockée est la vraie couleur divisée par ce multiplicateur, et l'alpha contient le multiplicateur lui-même, mis à l'échelle par rapport à un maximum que vous choisissez.", "Le décodage est une seule multiplication : la couleur obtenue égale la couleur stockée fois l'alpha fois ce maximum.", 'Et le maximum est un bouton de réglage.', "Montez-le et la texture peut contenir une lumière plus vive — mais les mêmes deux cent cinquante-six pas s'étirent alors sur une plage plus large, et les dégradés sombres et doux se brisent en bandes.", 'Baissez-le et les pas restent fins, mais les valeurs lumineuses sont écrêtées plus tôt.', 'Autre chose que le partage vous apporte : comme les trois canaux sont divisés par le même nombre, leurs proportions ne changent jamais.', 'La luminosité est compressée.', 'La teinte est intacte.'], ["Maintenant, le défaut honnête, et il est intégré à l'astuce.", 'Le filtrage de texture ne sait rien de tout cela.', 'Quand le matériel filtre la texture de façon bilinéaire, il fait la moyenne des valeurs stockées : les couleurs encodées et les multiplicateurs encodés, séparément.', "Mais la moyenne de deux couleurs encodées n'est pas l'encodage de la lumière moyenne.", "Deux texels voisins avec des multiplicateurs différents se décodent en des luminosités très différentes, et les moyenner avant le décodage aboutit quelque part qui n'est ni l'une ni l'autre.", 'Où est-ce que ça se voit ?', 'Exactement là où la luminosité change le plus vite : les bords à fort contraste.', "Un texel de lightmap lumineux à côté d'un texel sombre laisse fuir la mauvaise couleur à travers la frontière — une frange trop lumineuse, ou un halo trop sombre, et les mipmaps héritent de la même erreur à chaque niveau.", "Les données que RGBM transporte habituellement sont douces — lightmaps, sondes, dégradés doux — et c'est pourquoi le défaut est supportable.", 'Mais il ne disparaît jamais.', 'Vous filtrez des nombres qui ne sont pas de la lumière, et les bords le savent.'], ['Alors, où RGBM est-il réellement utilisé ?', "Partout où les données sont HDR et où le budget matériel ne l'est pas.", "Les lightmaps sont le cas classique : un éclairage précalculé avec une vraie plage dedans, livré à des machines qui n'ont peut-être que des textures de huit bits.", 'Les sondes de lumière et les sondes de réflexion voyagent dedans pour la même raison.', "Et il a eu une longue carrière dans le HDR mobile, sur des téléphones et des tablettes dont les GPU n'avaient pas de textures en demi-flottants, ou les facturaient trop cher, et n'avaient aucune compression par blocs HDR.", "C'est la place de RGBM dans la famille.", "Ce n'est pas un format que le matériel comprend — le matériel voit une texture ordinaire de huit bits et un canal alpha.", "Le côté HDR vit entièrement dans une convention entre l'encodeur et une multiplication dans votre shader.", 'Quand le matériel vous offre un vrai stockage HDR, vous le prenez.', "RGBM est l'astuce que vous gardez pour quand il ne le fait pas."]]

ES = [['Aquí tienes un problema familiar.', 'Tienes datos HDR — un mapa de luz, una sonda de reflexión, algo con brillo real, valores muy por encima de uno.', 'Y el hardware que tienes delante te ofrece una textura ordinaria de ocho bits y nada más: sin medios flotantes, sin compresión por bloques HDR.', 'Ocho bits por canal se detienen en uno.', 'Todo lo que es más brillante se recorta.', 'El truco que da nombre a este episodio es una forma de colar ese brillo de todos modos.', 'Divides el color por un único multiplicador antes de guardarlo, lo que baja los valores al rango que una textura de ocho bits puede contener.', 'Y el multiplicador en sí va al único canal que no estabas usando: el alfa.', 'Al muestrear, el shader vuelve a leer el multiplicador desde el alfa y multiplica una vez, y el brillo original queda restaurado.', 'Cuatro canales de ocho bits, que transportan luz mucho más allá de uno.'], ['La idea es más antigua de lo que parece.', 'El formato de imagen Radiance lo hizo primero, con RGBE: tres canales de color de ocho bits, y el cuarto byte con un exponente compartido — una sola potencia de dos que vuelve a escalar los tres canales al decodificar.', 'RGBM mantiene la forma y cambia el exponente por un multiplicador.', 'El color almacenado es el color verdadero dividido por ese multiplicador, y el alfa guarda el multiplicador en sí, escalado frente a un máximo que tú eliges.', 'Decodificar es una sola multiplicación: el color resultante es igual al color almacenado por el alfa por ese máximo.', 'Y el máximo es un dial.', 'Lo subes y la textura puede contener luz más brillante — pero los mismos doscientos cincuenta y seis pasos ahora se estiran sobre un rango más amplio, y los degradados oscuros suaves se rompen en bandas.', 'Lo bajas y los pasos se mantienen finos, pero los valores brillantes se recortan antes.', 'Otra cosa que te da el compartir: como los tres canales se dividen por el mismo número, sus proporciones nunca cambian.', 'El brillo se comprime.', 'El tono queda intacto.'], ['Ahora, el defecto honesto, y está integrado en el truco.', 'El filtrado de texturas no sabe que nada de esto está pasando.', 'Cuando el hardware filtra la textura de forma bilineal, promedia los valores almacenados: los colores codificados y los multiplicadores codificados, por separado.', 'Pero el promedio de dos colores codificados no es la codificación de la luz promedio.', 'Dos téxeles vecinos con multiplicadores distintos se decodifican en brillos muy diferentes, y promediarlos antes de decodificar cae en un punto que no es ninguno de los dos.', '¿Dónde se nota?', 'Exactamente donde el brillo cambia más rápido: en los bordes de alto contraste.', 'Un téxel de mapa de luz brillante junto a uno oscuro filtra el color equivocado a través del borde — una franja demasiado brillante, o un halo demasiado oscuro, y los mipmaps heredan el mismo error en cada nivel.', 'Los datos que RGBM suele transportar son suaves — mapas de luz, sondas, degradados suaves — y por eso el defecto es soportable.', 'Pero nunca desaparece.', 'Estás filtrando números que no son luz, y los bordes lo saben.'], ['Entonces, ¿dónde se usa RGBM en realidad?', 'Dondequiera que los datos sean HDR y el presupuesto de hardware no lo sea.', 'Los mapas de luz son el caso clásico: iluminación precalculada con rango real, enviada a máquinas que quizá solo tengan texturas de ocho bits.', 'Las sondas de luz y las sondas de reflexión viajan en él por la misma razón.', 'Y tuvo una larga carrera en el HDR móvil, en teléfonos y tabletas cuyas GPU no tenían texturas de medio flotante, o cobraban demasiado por ellas, y no tenían compresión por bloques HDR en absoluto.', 'Ese es el lugar de RGBM en la familia.', 'No es un formato que el hardware entienda — el hardware ve una textura ordinaria de ocho bits y un canal alfa.', 'Lo HDR vive por completo en una convención entre el codificador y una multiplicación en tu shader.', 'Cuando el hardware te ofrece almacenamiento HDR real, lo tomas.', 'RGBM es el truco que guardas para cuando no lo hace.']]

IT = [['Ecco un problema familiare.', 'Hai dati HDR — una lightmap, una sonda di riflessione, qualcosa con una luminosità reale dentro, valori ben oltre uno.', "E l'hardware davanti a te ti offre una normale texture a otto bit e nient'altro: niente mezzi float, niente compressione a blocchi HDR.", 'Otto bit per canale si fermano a uno.', 'Tutto ciò che è più luminoso viene tagliato.', 'Il trucco da cui questo episodio prende il nome è un modo per far passare quella luminosità di contrabbando comunque.', "Dividi il colore per un unico moltiplicatore prima di memorizzarlo, il che riporta i valori nell'intervallo che una texture a otto bit può contenere.", "E il moltiplicatore stesso va nell'unico canale che non stavi usando: l'alfa.", "Al campionamento, lo shader rilegge il moltiplicatore dall'alfa e moltiplica una volta, e la luminosità originale viene ripristinata.", 'Quattro canali a otto bit, che trasportano luce ben oltre uno.'], ["L'idea è più vecchia di quanto sembri.", 'Il formato immagine Radiance lo ha fatto per primo, con RGBE: tre canali di colore a otto bit, e il quarto byte con un esponente condiviso — una singola potenza di due che riscalda tutti e tre i canali alla decodifica.', "RGBM mantiene la forma e sostituisce l'esponente con un moltiplicatore.", "Il colore memorizzato è il colore vero diviso per quel moltiplicatore, e l'alfa contiene il moltiplicatore stesso, scalato rispetto a un massimo che scegli tu.", "La decodifica è una sola moltiplicazione: il colore in uscita è uguale al colore memorizzato per l'alfa per quel massimo.", 'E il massimo è una manopola.', 'Lo alzi e la texture può contenere luce più intensa — ma gli stessi duecentocinquantasei passi ora si allungano su un intervallo più ampio, e i gradienti scuri e morbidi si spezzano in bande.', 'Lo abbassi e i passi restano fini, ma i valori luminosi vengono tagliati prima.', "Un'altra cosa che la condivisione ti dà: poiché tutti e tre i canali sono divisi per lo stesso numero, le loro proporzioni non cambiano mai.", 'La luminosità è compressa.', 'La tonalità è intatta.'], ['Ora, il difetto onesto, ed è incorporato nel trucco.', 'Il filtraggio delle texture non sa che tutto questo sta succedendo.', "Quando l'hardware filtra la texture in modo bilineare, fa la media dei valori memorizzati: i colori codificati e i moltiplicatori codificati, separatamente.", 'Ma la media di due colori codificati non è la codifica della luce media.', 'Due texel vicini con moltiplicatori diversi si decodificano in luminosità molto diverse, e farne la media prima della decodifica atterra in un punto che non è nessuno dei due.', 'Dove si vede?', 'Esattamente dove la luminosità cambia più in fretta: i bordi ad alto contrasto.', 'Un texel di lightmap luminoso accanto a uno scuro lascia filtrare il colore sbagliato attraverso il confine — una frangia troppo luminosa, o un alone troppo scuro, e le mipmap ereditano lo stesso errore a ogni livello.', 'I dati che RGBM di solito trasporta sono morbidi — lightmap, sonde, gradienti delicati — ed è per questo che il difetto è sopportabile.', 'Ma non sparisce mai.', 'Stai filtrando numeri che non sono luce, e i bordi lo sanno.'], ['Allora, dove viene usato davvero RGBM?', 'Ovunque i dati siano HDR e il budget hardware non lo sia.', 'Le lightmap sono il caso classico: illuminazione precalcolata con una vera gamma dentro, spedita a macchine che potrebbero avere solo texture a otto bit.', 'Le sonde di luce e le sonde di riflessione viaggiano in esso per lo stesso motivo.', "E ha avuto una lunga carriera nell'HDR mobile, su telefoni e tablet le cui GPU non avevano texture a mezzi float, o le facevano pagare troppo, e non avevano alcuna compressione a blocchi HDR.", 'Questo è il posto di RGBM nella famiglia.', "Non è un formato che l'hardware capisce — l'hardware vede una normale texture a otto bit e un canale alfa.", 'La parte HDR vive interamente in una convenzione tra il codificatore e una moltiplicazione nel tuo shader.', "Quando l'hardware ti offre una vera memorizzazione HDR, la prendi.", 'RGBM è il trucco che tieni per quando non lo fa.']]

PT_BR = [['Aqui está um problema familiar.', 'Você tem dados HDR — um mapa de luz, uma sonda de reflexão, algo com brilho real dentro, valores bem acima de um.', 'E o hardware na sua frente oferece uma textura comum de oito bits e nada mais: sem meios flutuantes, sem compressão em blocos HDR.', 'Oito bits por canal param em um.', 'Tudo o que é mais brilhante é cortado.', 'O truque que dá nome a este episódio é um jeito de contrabandear esse brilho mesmo assim.', 'Você divide a cor por um único multiplicador antes de armazená-la, o que puxa os valores para dentro da faixa que uma textura de oito bits consegue guardar.', 'E o multiplicador em si vai para o único canal que você não estava usando: o alfa.', 'Na amostragem, o shader lê o multiplicador de volta do alfa e multiplica uma vez, e o brilho original é restaurado.', 'Quatro canais de oito bits, carregando luz muito além de um.'], ['A ideia é mais antiga do que parece.', 'O formato de imagem Radiance fez isso primeiro, com RGBE: três canais de cor de oito bits, e o quarto byte guardando um expoente compartilhado — uma única potência de dois que escala os três canais de volta na decodificação.', 'O RGBM mantém a forma e troca o expoente por um multiplicador.', 'A cor armazenada é a cor verdadeira dividida por esse multiplicador, e o alfa guarda o multiplicador em si, escalado em relação a um máximo que você escolhe.', 'Decodificar é uma única multiplicação: a cor de saída é igual à cor armazenada vezes o alfa vezes esse máximo.', 'E o máximo é um botão giratório.', 'Você aumenta e a textura consegue guardar luz mais brilhante — mas os mesmos duzentos e cinquenta e seis passos agora se esticam por uma faixa mais ampla, e os gradientes escuros suaves se quebram em faixas.', 'Você diminui e os passos continuam finos, mas os valores brilhantes cortam mais cedo.', 'Outra coisa que o compartilhamento traz: como os três canais são divididos pelo mesmo número, as proporções deles nunca mudam.', 'O brilho é comprimido.', 'A matiz fica intacta.'], ['Agora, a falha honesta, e ela faz parte do truque.', 'A filtragem de textura não sabe que nada disso está acontecendo.', 'Quando o hardware filtra a textura de forma bilinear, ele tira a média dos valores armazenados: as cores codificadas e os multiplicadores codificados, separadamente.', 'Mas a média de duas cores codificadas não é a codificação da luz média.', 'Dois texels vizinhos com multiplicadores diferentes decodificam para brilhos muito diferentes, e tirar a média deles antes da decodificação cai em um lugar que não é nenhum dos dois.', 'Onde isso aparece?', 'Exatamente onde o brilho muda mais rápido: nas bordas de alto contraste.', 'Um texel de mapa de luz brilhante ao lado de um escuro vaza a cor errada pela fronteira — uma franja brilhante demais, ou um halo escuro demais, e os mipmaps herdam o mesmo erro em cada nível.', 'Os dados que o RGBM costuma carregar são suaves — mapas de luz, sondas, gradientes suaves — e é por isso que a falha é suportável.', 'Mas ela nunca some.', 'Você está filtrando números que não são luz, e as bordas sabem.'], ['Então, onde o RGBM é realmente usado?', 'Onde quer que os dados sejam HDR e o orçamento de hardware não seja.', 'Os mapas de luz são o caso clássico: iluminação pré-calculada com faixa real dentro, enviada para máquinas que talvez só tenham texturas de oito bits.', 'As sondas de luz e as sondas de reflexão viajam nele pelo mesmo motivo.', 'E ele teve uma longa carreira no HDR móvel, em celulares e tablets cujas GPUs não tinham texturas de meio flutuante, ou cobravam caro demais por elas, e não tinham compressão em blocos HDR nenhuma.', 'Esse é o lugar do RGBM na família.', 'Não é um formato que o hardware entende — o hardware vê uma textura comum de oito bits e um canal alfa.', 'A parte HDR vive inteiramente em uma convenção entre o codificador e uma multiplicação no seu shader.', 'Quando o hardware oferece armazenamento HDR de verdade, você pega.', 'O RGBM é o truque que você guarda para quando ele não oferece.']]

PT_PT = [['Aqui está um problema familiar.', 'Tem dados HDR — um mapa de luz, uma sonda de reflexão, algo com brilho real, valores bem acima de um.', 'E o hardware à sua frente oferece-lhe uma textura comum de oito bits e mais nada: sem meios flutuantes, sem compressão em blocos HDR.', 'Oito bits por canal param em um.', 'Tudo o que é mais brilhante é cortado.', 'O truque que dá nome a este episódio é uma forma de fazer passar esse brilho de contrabando mesmo assim.', 'Divide a cor por um único multiplicador antes de a armazenar, o que puxa os valores para dentro da gama que uma textura de oito bits consegue guardar.', 'E o multiplicador em si vai para o único canal que não estava a usar: o alfa.', 'Na amostragem, o shader volta a ler o multiplicador do alfa e multiplica uma vez, e o brilho original é restaurado.', 'Quatro canais de oito bits, a transportar luz muito além de um.'], ['A ideia é mais antiga do que parece.', 'O formato de imagem Radiance fê-lo primeiro, com RGBE: três canais de cor de oito bits, e o quarto byte a guardar um expoente partilhado — uma única potência de dois que volta a escalar os três canais na descodificação.', 'O RGBM mantém a forma e troca o expoente por um multiplicador.', 'A cor armazenada é a cor verdadeira dividida por esse multiplicador, e o alfa guarda o multiplicador em si, escalado em relação a um máximo que escolhe.', 'Descodificar é uma única multiplicação: a cor de saída é igual à cor armazenada vezes o alfa vezes esse máximo.', 'E o máximo é um seletor.', 'Aumenta-o e a textura consegue guardar luz mais brilhante — mas os mesmos duzentos e cinquenta e seis passos agora esticam-se por uma gama mais ampla, e os gradientes escuros suaves quebram-se em bandas.', 'Diminui-o e os passos mantêm-se finos, mas os valores brilhantes cortam mais cedo.', 'Outra coisa que a partilha lhe dá: como os três canais são divididos pelo mesmo número, as suas proporções nunca mudam.', 'O brilho é comprimido.', 'A tonalidade fica intacta.'], ['Agora, a falha honesta, e está integrada no truque.', 'A filtragem de textura não sabe que nada disto está a acontecer.', 'Quando o hardware filtra a textura de forma bilinear, faz a média dos valores armazenados: as cores codificadas e os multiplicadores codificados, separadamente.', 'Mas a média de duas cores codificadas não é a codificação da luz média.', 'Dois texels vizinhos com multiplicadores diferentes descodificam para brilhos muito diferentes, e fazer a média deles antes da descodificação cai num sítio que não é nenhum dos dois.', 'Onde é que se nota?', 'Exatamente onde o brilho muda mais depressa: nas arestas de alto contraste.', 'Um texel de mapa de luz brilhante ao lado de um escuro deixa passar a cor errada pela fronteira — uma franja brilhante demais, ou um halo escuro demais, e os mipmaps herdam o mesmo erro em cada nível.', 'Os dados que o RGBM costuma transportar são suaves — mapas de luz, sondas, gradientes suaves — e é por isso que a falha é suportável.', 'Mas nunca desaparece.', 'Está a filtrar números que não são luz, e as arestas sabem-no.'], ['Então, onde é que o RGBM é realmente usado?', 'Onde quer que os dados sejam HDR e o orçamento de hardware não seja.', 'Os mapas de luz são o caso clássico: iluminação pré-calculada com gama real, enviada para máquinas que talvez só tenham texturas de oito bits.', 'As sondas de luz e as sondas de reflexão viajam nele pelo mesmo motivo.', 'E teve uma longa carreira no HDR móvel, em telemóveis e tablets cujas GPU não tinham texturas de meio flutuante, ou cobravam demasiado por elas, e não tinham compressão em blocos HDR nenhuma.', 'Esse é o lugar do RGBM na família.', 'Não é um formato que o hardware compreenda — o hardware vê uma textura comum de oito bits e um canal alfa.', 'A parte HDR vive inteiramente numa convenção entre o codificador e uma multiplicação no shader.', 'Quando o hardware lhe oferece armazenamento HDR a sério, aceita-o.', 'O RGBM é o truque que guarda para quando ele não oferece.']]

ZH = [['这是一个熟悉的问题。', '你有 HDR 数据——一张光照贴图、一个反射探针,里面有真实的亮度,数值远远超过一。', '而你面前的硬件只给你一张普通的八位纹理,别的什么都没有:没有半精度浮点,没有 HDR 块压缩。', '每个通道八位,到一就停了。', '比它更亮的一切都会被截断。', '这一集得名的那个技巧,就是一种把这份亮度偷偷带过去的办法。', '在存储之前,你把颜色除以一个单一的乘数,这会把数值拉回到八位纹理能容纳的范围内。', '而乘数本身会进入那个你没有在用的通道:阿尔法通道。', '采样时,着色器从阿尔法通道把乘数读回来,乘一次,原始亮度就恢复了。', '四个八位通道,承载着远远超过一的光。'], ['这个想法比听起来更古老。', 'Radiance 图像格式最先做到了这一点,用的是 RGBE:三个八位颜色通道,第四个字节保存一个共享指数——一个单一的二的幂,在解码时把三个通道一起缩放回去。', 'RGBM 保留了这个形状,把指数换成了一个乘数。', '存储的颜色是真实颜色除以那个乘数,而阿尔法通道保存乘数本身,按你选择的一个最大值进行缩放。', '解码就是一次乘法:输出颜色等于存储颜色乘以阿尔法再乘以那个最大值。', '而这个最大值是一个旋钮。', '把它调高,纹理就能容纳更亮的光——但同样的二百五十六个台阶现在被拉伸到更宽的范围上,平滑的暗部渐变会碎成条带。', '把它调低,台阶保持精细,但亮的数值会更早被截断。', '共享还带来另一件好事:因为三个通道除以同一个数,它们的比例永远不会变。', '亮度被压缩了。', '色调没有被触动。'], ['现在说那个诚实的缺陷,它就内置在这个技巧里。', '纹理过滤并不知道这一切正在发生。', '当硬件对纹理做双线性过滤时,它对存储的数值取平均:编码后的颜色和编码后的乘数,分开来取。', '但两个编码颜色的平均值,并不是平均光的编码。', '两个相邻的、乘数不同的纹素会解码成非常不同的亮度,在解码之前对它们取平均,落点既不是这个也不是那个。', '它在哪里显现出来?', '恰恰在亮度变化最快的地方:高对比度的边缘。', '一个亮的光照贴图纹素挨着一个暗的纹素,会把错误的颜色漏过边界——一条太亮的 fringe,也就是边缘亮斑,或者一个太暗的光晕,而 mipmap 在每个层级都继承同样的错误。', 'RGBM 通常承载的数据是柔和的——光照贴图、探针、平缓的渐变——这就是为什么这个缺陷还能忍受。', '但它永远不会消失。', '你过滤的是一些不是光的数字,而边缘是知道的。'], ['那么 RGBM 到底用在哪里?', '用在数据是 HDR 而硬件预算不是的任何地方。', '光照贴图是经典的例子:烘焙好的、带有真实范围的光照,被送到可能只有八位纹理的机器上。', '光探针和反射探针出于同样的原因在它里面旅行。', '它还在移动 HDR 领域有过很长的生涯,在那些 GPU 没有半精度浮点纹理、或者为此收费太高、而且完全没有 HDR 块压缩的手机和平板上。', '这就是 RGBM 在这个家族中的位置。', '它不是硬件能理解的格式——硬件看到的是一张普通的八位纹理和一个阿尔法通道。', 'HDR 的部分完全活在编码器和你的着色器里一次乘法之间的约定里。', '当硬件给你真正的 HDR 存储时,你就用它。', 'RGBM 是你留着等它不给的时候用的技巧。']]

PA = [['ਇਹ ਇੱਕ ਜਾਣੀ-ਪਛਾਣੀ ਸਮੱਸਿਆ ਹੈ।', 'ਤੁਹਾਡੇ ਕੋਲ HDR ਡਾਟਾ ਹੈ — ਇੱਕ ਲਾਈਟਮੈਪ, ਇੱਕ ਰਿਫਲੈਕਸ਼ਨ ਪ੍ਰੋਬ, ਕੁਝ ਅਜਿਹਾ ਜਿਸ ਵਿੱਚ ਅਸਲ ਚਮਕ ਹੈ, ਮੁੱਲ ਇੱਕ ਤੋਂ ਕਿਤੇ ਪਾਰ।', 'ਅਤੇ ਤੁਹਾਡੇ ਸਾਹਮਣੇ ਵਾਲਾ ਹਾਰਡਵੇਅਰ ਤੁਹਾਨੂੰ ਇੱਕ ਸਾਧਾਰਨ ਅੱਠ-ਬਿੱਟ ਟੈਕਸਚਰ ਦਿੰਦਾ ਹੈ ਅਤੇ ਹੋਰ ਕੁਝ ਨਹੀਂ: ਕੋਈ ਹਾਫ ਫਲੋਟ ਨਹੀਂ, ਕੋਈ HDR ਬਲਾਕ ਕੰਪਰੈਸ਼ਨ ਨਹੀਂ।', 'ਪ੍ਰਤੀ ਚੈਨਲ ਅੱਠ ਬਿੱਟ ਇੱਕ ਉੱਤੇ ਰੁਕ ਜਾਂਦੇ ਹਨ।', 'ਉਸ ਤੋਂ ਚਮਕਦਾਰ ਹਰ ਚੀਜ਼ ਕੱਟ ਜਾਂਦੀ ਹੈ।', 'ਉਹ ਚਾਲ ਜਿਸ ਉੱਤੇ ਇਸ ਐਪੀਸੋਡ ਦਾ ਨਾਂ ਹੈ, ਉਸ ਚਮਕ ਨੂੰ ਫਿਰ ਵੀ ਲੁਕ-ਛਿਪ ਕੇ ਪਾਰ ਲਿਜਾਣ ਦਾ ਇੱਕ ਤਰੀਕਾ ਹੈ।', 'ਤੁਸੀਂ ਰੰਗ ਨੂੰ ਸਟੋਰ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇੱਕੋ ਗੁਣਕ ਨਾਲ ਵੰਡਦੇ ਹੋ, ਜੋ ਮੁੱਲਾਂ ਨੂੰ ਉਸ ਸੀਮਾ ਵਿੱਚ ਖਿੱਚ ਲਿਆਉਂਦਾ ਹੈ ਜੋ ਇੱਕ ਅੱਠ-ਬਿੱਟ ਟੈਕਸਚਰ ਰੱਖ ਸਕਦਾ ਹੈ।', 'ਅਤੇ ਗੁਣਕ ਖੁਦ ਉਸ ਇੱਕੋ ਚੈਨਲ ਵਿੱਚ ਜਾਂਦਾ ਹੈ ਜੋ ਤੁਸੀਂ ਨਹੀਂ ਵਰਤ ਰਹੇ ਸੀ: ਅਲਫ਼ਾ।', 'ਸੈਂਪਲਿੰਗ ਵੇਲੇ, ਸ਼ੇਡਰ ਗੁਣਕ ਨੂੰ ਅਲਫ਼ਾ ਵਿੱਚੋਂ ਵਾਪਸ ਪੜ੍ਹਦਾ ਹੈ ਅਤੇ ਇੱਕ ਵਾਰ ਗੁਣਾ ਕਰਦਾ ਹੈ, ਅਤੇ ਅਸਲ ਚਮਕ ਬਹਾਲ ਹੋ ਜਾਂਦੀ ਹੈ।', 'ਚਾਰ ਅੱਠ-ਬਿੱਟ ਚੈਨਲ, ਇੱਕ ਤੋਂ ਕਿਤੇ ਪਾਰ ਦੀ ਰੋਸ਼ਨੀ ਚੁੱਕੇ ਹੋਏ।'], ['ਇਹ ਵਿਚਾਰ ਜਿੰਨਾ ਸੁਣਨ ਵਿੱਚ ਲੱਗਦਾ ਹੈ, ਉਸ ਤੋਂ ਪੁਰਾਣਾ ਹੈ।', 'Radiance ਇਮੇਜ ਫਾਰਮੈਟ ਨੇ ਇਹ ਪਹਿਲਾਂ ਕੀਤਾ, RGBE ਨਾਲ: ਰੰਗ ਦੇ ਤਿੰਨ ਅੱਠ-ਬਿੱਟ ਚੈਨਲ, ਅਤੇ ਚੌਥਾ ਬਾਈਟ ਇੱਕ ਸਾਂਝਾ ਘਾਤ ਅੰਕ ਰੱਖਦਾ ਹੋਇਆ — ਦੋ ਦੀ ਇੱਕੋ ਘਾਤ ਜੋ ਡੀਕੋਡ ਵੇਲੇ ਤਿੰਨਾਂ ਚੈਨਲਾਂ ਨੂੰ ਵਾਪਸ ਸਕੇਲ ਕਰਦੀ ਹੈ।', 'RGBM ਉਹੀ ਆਕਾਰ ਰੱਖਦਾ ਹੈ ਅਤੇ ਘਾਤ ਅੰਕ ਨੂੰ ਇੱਕ ਗੁਣਕ ਨਾਲ ਬਦਲ ਦਿੰਦਾ ਹੈ।', 'ਸਟੋਰ ਕੀਤਾ ਰੰਗ ਅਸਲ ਰੰਗ ਹੈ ਜੋ ਉਸ ਗੁਣਕ ਨਾਲ ਵੰਡਿਆ ਗਿਆ ਹੈ, ਅਤੇ ਅਲਫ਼ਾ ਗੁਣਕ ਨੂੰ ਖੁਦ ਰੱਖਦਾ ਹੈ, ਤੁਹਾਡੇ ਵੱਲੋਂ ਚੁਣੇ ਇੱਕ ਵੱਧ ਤੋਂ ਵੱਧ ਮੁੱਲ ਦੇ ਮੁਕਾਬਲੇ ਸਕੇਲ ਕੀਤਾ ਹੋਇਆ।', 'ਡੀਕੋਡ ਇੱਕੋ ਗੁਣਾ ਹੈ: ਬਾਹਰ ਆਇਆ ਰੰਗ ਸਟੋਰ ਕੀਤੇ ਰੰਗ ਗੁਣਾ ਅਲਫ਼ਾ ਗੁਣਾ ਉਸ ਵੱਧ ਤੋਂ ਵੱਧ ਮੁੱਲ ਦੇ ਬਰਾਬਰ ਹੈ।', 'ਅਤੇ ਉਹ ਵੱਧ ਤੋਂ ਵੱਧ ਮੁੱਲ ਇੱਕ ਡਾਇਲ ਹੈ।', 'ਇਸਨੂੰ ਉੱਪਰ ਕਰੋ ਅਤੇ ਟੈਕਸਚਰ ਹੋਰ ਚਮਕਦਾਰ ਰੋਸ਼ਨੀ ਰੱਖ ਸਕਦਾ ਹੈ — ਪਰ ਉਹੀ ਦੋ ਸੌ ਛਪੰਜਾ ਕਦਮ ਹੁਣ ਇੱਕ ਵਿਸ਼ਾਲ ਸੀਮਾ ਉੱਤੇ ਫੈਲ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਨਰਮ ਹਨੇਰੇ ਗਰੇਡੀਐਂਟ ਪੱਟੀਆਂ ਵਿੱਚ ਟੁੱਟ ਜਾਂਦੇ ਹਨ।', 'ਇਸਨੂੰ ਹੇਠਾਂ ਕਰੋ ਅਤੇ ਕਦਮ ਬਰੀਕ ਰਹਿੰਦੇ ਹਨ, ਪਰ ਚਮਕਦਾਰ ਮੁੱਲ ਜਲਦੀ ਕੱਟ ਜਾਂਦੇ ਹਨ।', 'ਸਾਂਝਾ ਕਰਨ ਨਾਲ ਇੱਕ ਹੋਰ ਚੀਜ਼ ਮਿਲਦੀ ਹੈ: ਕਿਉਂਕਿ ਤਿੰਨੇ ਚੈਨਲ ਇੱਕੋ ਸੰਖਿਆ ਨਾਲ ਵੰਡੇ ਜਾਂਦੇ ਹਨ, ਉਨ੍ਹਾਂ ਦੇ ਅਨੁਪਾਤ ਕਦੇ ਨਹੀਂ ਬਦਲਦੇ।', 'ਚਮਕ ਸੁੰਗੜਾਈ ਗਈ ਹੈ।', 'ਰੰਗਤ ਅਛੂਤੀ ਹੈ।'], ['ਹੁਣ ਉਹ ਇਮਾਨਦਾਰ ਨੁਕਸ, ਅਤੇ ਇਹ ਚਾਲ ਵਿੱਚ ਹੀ ਬਣਿਆ ਹੋਇਆ ਹੈ।', 'ਟੈਕਸਚਰ ਫਿਲਟਰਿੰਗ ਨੂੰ ਇਸ ਵਿੱਚੋਂ ਕੁਝ ਵੀ ਹੋਣ ਦਾ ਪਤਾ ਨਹੀਂ ਹੈ।', 'ਜਦੋਂ ਹਾਰਡਵੇਅਰ ਟੈਕਸਚਰ ਨੂੰ ਬਾਈਲੀਨੀਅਰ ਤਰੀਕੇ ਨਾਲ ਫਿਲਟਰ ਕਰਦਾ ਹੈ, ਤਾਂ ਇਹ ਸਟੋਰ ਕੀਤੇ ਮੁੱਲਾਂ ਦਾ ਔਸਤ ਕੱਢਦਾ ਹੈ: ਏਨਕੋਡ ਕੀਤੇ ਰੰਗ ਅਤੇ ਏਨਕੋਡ ਕੀਤੇ ਗੁਣਕ, ਵੱਖਰੇ-ਵੱਖਰੇ।', 'ਪਰ ਦੋ ਏਨਕੋਡ ਕੀਤੇ ਰੰਗਾਂ ਦਾ ਔਸਤ ਔਸਤ ਰੋਸ਼ਨੀ ਦੀ ਏਨਕੋਡਿੰਗ ਨਹੀਂ ਹੈ।', 'ਵੱਖ-ਵੱਖ ਗੁਣਕਾਂ ਵਾਲੇ ਦੋ ਗੁਆਂਢੀ ਟੈਕਸਲ ਬਹੁਤ ਵੱਖਰੀਆਂ ਚਮਕਾਂ ਵਿੱਚ ਡੀਕੋਡ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਡੀਕੋਡ ਤੋਂ ਪਹਿਲਾਂ ਉਨ੍ਹਾਂ ਦਾ ਔਸਤ ਕੱਢਣਾ ਕਿਤੇ ਅਜਿਹੀ ਥਾਂ ਪੈਂਦਾ ਹੈ ਜੋ ਦੋਵਾਂ ਵਿੱਚੋਂ ਕੋਈ ਨਹੀਂ ਹੈ।', 'ਇਹ ਕਿੱਥੇ ਦਿਖਦਾ ਹੈ?', 'ਠੀਕ ਉੱਥੇ ਜਿੱਥੇ ਚਮਕ ਸਭ ਤੋਂ ਤੇਜ਼ੀ ਨਾਲ ਬਦਲਦੀ ਹੈ: ਉੱਚ-ਕੰਟਰਾਸਟ ਕਿਨਾਰੇ।', 'ਇੱਕ ਚਮਕਦਾਰ ਲਾਈਟਮੈਪ ਟੈਕਸਲ ਇੱਕ ਹਨੇਰੇ ਟੈਕਸਲ ਦੇ ਨਾਲ ਲੱਗਾ ਹੋਇਆ ਗਲਤ ਰੰਗ ਨੂੰ ਸੀਮਾ ਦੇ ਪਾਰ ਲੀਕ ਕਰਦਾ ਹੈ — ਇੱਕ ਝਾਲਰ ਜੋ ਬਹੁਤ ਚਮਕਦਾਰ ਹੈ, ਜਾਂ ਇੱਕ ਹਾਲੋ ਜੋ ਬਹੁਤ ਹਨੇਰਾ ਹੈ, ਅਤੇ ਮਿਪਮੈਪ ਹਰ ਪੱਧਰ ਉੱਤੇ ਉਹੀ ਗਲਤੀ ਵਿਰਾਸਤ ਵਿੱਚ ਲੈਂਦੇ ਹਨ।', 'ਉਹ ਡਾਟਾ ਜੋ RGBM ਆਮ ਤੌਰ ਉੱਤੇ ਚੁੱਕਦਾ ਹੈ, ਨਰਮ ਹੁੰਦਾ ਹੈ — ਲਾਈਟਮੈਪ, ਪ੍ਰੋਬ, ਕੋਮਲ ਗਰੇਡੀਐਂਟ — ਇਸੇ ਲਈ ਇਹ ਨੁਕਸ ਸਹਿਣਯੋਗ ਹੈ।', 'ਪਰ ਇਹ ਕਦੇ ਦੂਰ ਨਹੀਂ ਹੁੰਦਾ।', 'ਤੁਸੀਂ ਉਨ੍ਹਾਂ ਸੰਖਿਆਵਾਂ ਨੂੰ ਫਿਲਟਰ ਕਰ ਰਹੇ ਹੋ ਜੋ ਰੋਸ਼ਨੀ ਨਹੀਂ ਹਨ, ਅਤੇ ਕਿਨਾਰੇ ਇਹ ਜਾਣਦੇ ਹਨ।'], ['ਤਾਂ RGBM ਅਸਲ ਵਿੱਚ ਕਿੱਥੇ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ?', 'ਜਿੱਥੇ ਵੀ ਡਾਟਾ HDR ਹੈ ਅਤੇ ਹਾਰਡਵੇਅਰ ਬਜਟ ਨਹੀਂ ਹੈ।', 'ਲਾਈਟਮੈਪ ਕਲਾਸਿਕ ਕੇਸ ਹਨ: ਪਕਾਈ ਹੋਈ ਰੋਸ਼ਨੀ ਜਿਸ ਵਿੱਚ ਅਸਲ ਸੀਮਾ ਹੈ, ਉਨ੍ਹਾਂ ਮਸ਼ੀਨਾਂ ਨੂੰ ਭੇਜੀ ਗਈ ਜਿਨ੍ਹਾਂ ਕੋਲ ਸ਼ਾਇਦ ਸਿਰਫ ਅੱਠ-ਬਿੱਟ ਟੈਕਸਚਰ ਹੀ ਹੋਣ।', 'ਲਾਈਟ ਪ੍ਰੋਬ ਅਤੇ ਰਿਫਲੈਕਸ਼ਨ ਪ੍ਰੋਬ ਉਸੇ ਕਾਰਨ ਇਸ ਵਿੱਚ ਯਾਤਰਾ ਕਰਦੇ ਹਨ।', 'ਅਤੇ ਇਸਦਾ ਮੋਬਾਈਲ HDR ਵਿੱਚ ਇੱਕ ਲੰਮਾ ਕੈਰੀਅਰ ਰਿਹਾ, ਉਨ੍ਹਾਂ ਫੋਨਾਂ ਅਤੇ ਟੈਬਲੇਟਾਂ ਉੱਤੇ ਜਿਨ੍ਹਾਂ ਦੇ GPU ਕੋਲ ਹਾਫ-ਫਲੋਟ ਟੈਕਸਚਰ ਨਹੀਂ ਸਨ, ਜਾਂ ਉਨ੍ਹਾਂ ਲਈ ਬਹੁਤ ਜ਼ਿਆਦਾ ਕੀਮਤ ਵਸੂਲਦੇ ਸਨ, ਅਤੇ ਕੋਈ HDR ਬਲਾਕ ਕੰਪਰੈਸ਼ਨ ਬਿਲਕੁਲ ਨਹੀਂ ਸੀ।', 'ਇਹ ਪਰਿਵਾਰ ਵਿੱਚ RGBM ਦੀ ਥਾਂ ਹੈ।', 'ਇਹ ਕੋਈ ਫਾਰਮੈਟ ਨਹੀਂ ਹੈ ਜੋ ਹਾਰਡਵੇਅਰ ਸਮਝਦਾ ਹੋਵੇ — ਹਾਰਡਵੇਅਰ ਇੱਕ ਸਾਧਾਰਨ ਅੱਠ-ਬਿੱਟ ਟੈਕਸਚਰ ਅਤੇ ਇੱਕ ਅਲਫ਼ਾ ਚੈਨਲ ਵੇਖਦਾ ਹੈ।', 'HDR-ਪਨ ਪੂਰੀ ਤਰ੍ਹਾਂ ਏਨਕੋਡਰ ਅਤੇ ਤੁਹਾਡੇ ਸ਼ੇਡਰ ਵਿੱਚ ਇੱਕ ਗੁਣਾ ਦੇ ਵਿਚਕਾਰ ਇੱਕ ਸਮਝੌਤੇ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ।', 'ਜਦੋਂ ਹਾਰਡਵੇਅਰ ਤੁਹਾਨੂੰ ਅਸਲ HDR ਸਟੋਰੇਜ ਦਿੰਦਾ ਹੈ, ਤਾਂ ਤੁਸੀਂ ਉਹ ਲੈ ਲੈਂਦੇ ਹੋ।', 'RGBM ਉਹ ਚਾਲ ਹੈ ਜੋ ਤੁਸੀਂ ਉਸ ਵੇਲੇ ਲਈ ਰੱਖਦੇ ਹੋ ਜਦੋਂ ਇਹ ਨਹੀਂ ਦਿੰਦਾ।']]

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
        with open(os.path.join(SUBS, f"ep21-rgbm.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "rgbm.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "HDR in an eight-bit texture",
              2: "The shared multiplier",
              3: "Filtering the wrong numbers",
              4: "Where it earns its keep"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Episode 20 — What is RGBM? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 4, 2026) — native-speaker review recommended before publishing.",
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
