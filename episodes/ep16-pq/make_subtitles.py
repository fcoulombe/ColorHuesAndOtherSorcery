#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 17 — What is PQ?, in 8 languages.

English sentences come from panels.DISPLAY. Translations below are
sentence-aligned 1:1 with the English (same sentences, same order, same beat
structure), keeping PQ / SMPTE ST 2084 / Vulkan / API as standard terms. Timing: sentence windows come from panels.sentence_windows() —
ASR-anchored onsets from timings.json (make_timings.py) when it exists,
else word share over the beat's SPEECH duration (segment minus
TAIL_PAD). English chunks start at their first word's measured onset;
other languages share their sentence's window by word count (character
count for zh), since the audio is the English take in every track. Beat
offsets are cumulative segment durations from the plain episode build.
The Studio SRT (subtitles/pq.en.studio.srt) is the English
track shifted by the intro card's duration, regenerated here so it can
never go stale against the embedded track.

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa (machine-draft
header) and subtitles/ep16-pq.<lang>.srt for all 8 languages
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

FR = [['Il y a un épisode, PQ a eu droit à un paragraphe.', 'Celui-ci le démonte en détail.', 'PQ — le Perceptual Quantizer — est né de recherches chez Dolby sur la façon dont la vision répond réellement à la lumière, et a été publié ouvertement comme norme SMPTE ST 2084.', "Sa propriété définissante est qu'il est absolu.", "Une valeur de code PQ ne désigne pas une fraction de ce que votre écran se trouve capable d'afficher.", 'Elle désigne une quantité fixe de lumière : le code zéro est le noir, le code un vaut dix mille nits, et chaque valeur intermédiaire correspond à une luminance précise, sur chaque écran, partout.', "Le gamma n'a jamais promis cela.", 'Le gamma est relatif — une forme — et le même code peut valoir cent nits sur un écran et quatre cents sur un autre.', "PQ n'est pas une forme.", "C'est une échelle, comme une règle : les nombres sont la lumière elle-même."], ['Le nom est le cahier des charges.', 'La vision humaine ne répond pas à la lumière de façon uniforme.', "Nous distinguons deux gris foncés qui diffèrent d'un souffle, alors que deux blancs éclatants exigent un écart bien plus grand avant qu'une différence apparaisse.", "Les modèles de ce seuil — le modèle de Barten est celui sur lequel PQ s'appuie — indiquent la taille maximale d'un pas à chaque luminosité avant qu'il devienne visible.", 'PQ dépense ses codes le long de ce seuil.', "Des pas de code égaux suivent des pas perçus égaux, du noir jusqu'à dix mille nits.", 'Ainsi, dix bits de PQ ne sont presque jamais gaspillés sur un pas trop petit pour être vu, et ne laissent presque jamais un pas assez grand pour créer des bandes.', 'Une simple courbe de puissance étirée sur la même plage ne peut pas en dire autant : il lui faudrait quelque chose comme quinze bits pour rester invisible partout.', "La courbe, c'est l'œil, dessiné comme une fonction."], ['Alors, à quoi ressemble réellement la fonction ?', "Ce n'est pas une loi de puissance — il n'y a aucun exposant unique à citer.", 'La fonction de transfert PQ est une fonction rationnelle : un rapport de polynômes, élevé à une puissance, ses constantes ajustées au modèle perceptuel.', "Faites-la fonctionner à l'envers et elle encode ; faites-la fonctionner à l'endroit et une valeur de code devient des nits.", "La forme que ces constantes produisent est raide là où l'œil est sensible et généreuse là où il ne l'est pas.", 'La moitié de la valeur de code tombe près de quatre-vingt-dix nits.', "Aux trois quarts de l'espace de code, vous n'êtes qu'à mille nits.", "Le dernier quart des codes couvre la montée de mille à dix mille — une réserve que la courbe garde pour les reflets spéculaires et le soleil, là où l'œil accepte volontiers de grands pas.", 'Chaque valeur de code est une adresse sur cette échelle.'], ["Parce que l'échelle est absolue, le pic d'un master est un nombre réel, pas un espoir.", 'Le contenu est masterisé à mille, quatre mille ou dix mille nits, et dans des formats comme HDR10, ces nombres voyagent avec lui sous forme de métadonnées.', "L'écran les lit et mappe tonalement le master vers son propre pic — une négociation qui ne fonctionne que parce que les deux côtés s'entendent sur ce que valent les codes.", 'Et un dernier fait, pratique.', "Rien dans votre pipeline ne calcule en PQ, et aucun matériel graphique ne l'encode pour vous.", "Il n'existe aucun format de texture PQ, et aucun échantillonneur PQ.", "Dans Vulkan — dans chaque API — l'encodage est une fonction que vous écrivez dans votre shader, exécutée une fois, après le mappage tonal, sur l'image terminée.", "L'espace colorimétrique du swapchain, quand on y arrivera, ne fait qu'étiqueter le résultat.", 'PQ est là où un pipeline se termine : un encodage de livraison, dépensé à la frontière, et nulle part ailleurs.']]

ES = [['Hace un episodio, PQ tuvo un párrafo.', 'Este lo desarma por completo.', 'PQ — el Perceptual Quantizer — comenzó como una investigación en Dolby sobre cómo responde realmente la visión a la luz, y se publicó abiertamente como el estándar SMPTE ST 2084.', 'Su propiedad definitoria es que es absoluto.', 'Un valor de código PQ no significa una fracción de lo que tu pantalla logra mostrar.', 'Significa una cantidad fija de luz: el código cero es negro, el código uno es diez mil nits, y cada valor intermedio cae en una luminancia específica, en cada pantalla, en todas partes.', 'La gamma nunca prometió eso.', 'La gamma es relativa — una forma — y el mismo código puede ser cien nits en una pantalla y cuatrocientos en otra.', 'PQ no es una forma.', 'Es una escala, como una regla: los números son la luz misma.'], ['El nombre es la especificación de diseño.', 'La visión humana no responde a la luz de manera uniforme.', 'Puedes distinguir dos grises oscuros que difieren en un susurro, mientras que dos blancos brillantes necesitan una diferencia mucho mayor antes de que se note algún cambio.', 'Los modelos de ese umbral — el modelo de Barten es en el que se apoya PQ — dicen qué tan grande puede ser un paso en cada brillo antes de que se vuelva visible.', 'PQ gasta sus códigos a lo largo de ese umbral.', 'Pasos de código iguales siguen pasos percibidos iguales, desde el negro hasta los diez mil nits.', 'Así, diez bits de PQ casi nunca se desperdician en un paso demasiado pequeño para verse, y casi nunca dejan un paso lo bastante grande como para producir bandas.', 'Una curva de potencia simple estirada sobre el mismo rango no puede decir eso: necesitaría algo así como quince bits para mantenerse invisible en todas partes.', 'La curva es el ojo, dibujado como una función.'], ['Entonces, ¿cómo es realmente la función?', 'No es una ley de potencia — no hay un único exponente que puedas citar.', 'La función de transferencia PQ es una función racional: una razón de polinomios, elevada a una potencia, con sus constantes ajustadas al modelo perceptual.', 'La ejecutas al revés y codifica; la ejecutas hacia adelante y un valor de código se convierte en nits.', 'La forma que producen esas constantes es pronunciada donde el ojo es sensible y generosa donde no lo es.', 'La mitad del valor de código cae cerca de los noventa nits.', 'A tres cuartos del espacio de código, solo estás en mil nits.', 'El último cuarto de los códigos cubre la subida de mil a diez mil — un margen que la curva reserva para los brillos especulares y el sol, donde el ojo acepta con gusto pasos grandes.', 'Cada valor de código es una dirección en esa escala.'], ['Como la escala es absoluta, el pico de un máster es un número real, no una esperanza.', 'El contenido se masteriza a mil, cuatro mil o diez mil nits, y en formatos como HDR10 esos números viajan con él como metadatos.', 'La pantalla los lee y mapea tonalmente el máster hacia su propio pico — una negociación que solo funciona porque ambos lados están de acuerdo en lo que valen los códigos.', 'Y un último dato, práctico.', 'Nada en tu pipeline calcula en PQ, y ningún hardware gráfico lo codifica por ti.', 'No existe un formato de textura PQ, ni un muestreador PQ.', 'En Vulkan — en cada API — la codificación es una función que escribes en tu shader, que se ejecuta una vez, después del mapeo de tonos, sobre el fotograma terminado.', 'El espacio de color del swapchain, cuando lleguemos a él, solo etiqueta el resultado.', 'PQ es donde termina un pipeline: una codificación de entrega, gastada en el límite, y en ningún otro lugar.']]

IT = [['Un episodio fa, PQ ha avuto un paragrafo.', 'Questo lo smonta pezzo per pezzo.', 'PQ — il Perceptual Quantizer — è nato come ricerca in Dolby su come la vista risponde davvero alla luce, ed è stato pubblicato apertamente come standard SMPTE ST 2084.', 'La sua proprietà distintiva è che è assoluto.', 'Un valore di codice PQ non significa una frazione di ciò che il tuo display riesce a mostrare.', 'Significa una quantità fissa di luce: il codice zero è il nero, il codice uno è diecimila nit, e ogni valore intermedio cade su una luminanza specifica, su ogni display, ovunque.', 'Il gamma non lo ha mai promesso.', 'Il gamma è relativo — una forma — e lo stesso codice può essere cento nit su uno schermo e quattrocento su un altro.', 'PQ non è una forma.', 'È una scala, come un righello: i numeri sono la luce stessa.'], ['Il nome è la specifica di progetto.', 'La vista umana non risponde alla luce in modo uniforme.', 'Riusciamo a distinguere due grigi scuri che differiscono di un soffio, mentre due bianchi luminosi hanno bisogno di uno scarto molto più grande prima che si noti una differenza.', 'I modelli di quella soglia — il modello di Barten è quello su cui si appoggia PQ — dicono quanto può essere grande un passo a ogni luminosità prima che diventi visibile.', 'PQ spende i suoi codici lungo quella soglia.', 'Passi di codice uguali seguono passi percepiti uguali, dal nero fino a diecimila nit.', 'Così dieci bit di PQ non vengono quasi mai sprecati per un passo troppo piccolo da vedere, e quasi mai lasciano un passo abbastanza grande da creare banding.', 'Una semplice curva di potenza estesa sullo stesso intervallo non può dire lo stesso: le servirebbero qualcosa come quindici bit per restare invisibile ovunque.', "La curva è l'occhio, disegnato come una funzione."], ["Allora, com'è fatta davvero la funzione?", "Non è una legge di potenza — non c'è un unico esponente da citare.", 'La funzione di trasferimento PQ è una funzione razionale: un rapporto di polinomi, elevato a una potenza, con le sue costanti adattate al modello percettivo.', 'La fai andare al contrario e codifica; la fai andare in avanti e un valore di codice diventa nit.', "La forma che quelle costanti producono è ripida dove l'occhio è sensibile e generosa dove non lo è.", 'Metà valore di codice cade vicino ai novanta nit.', 'A tre quarti dello spazio dei codici, sei solo a mille nit.', "L'ultimo quarto dei codici copre la salita da mille a diecimila — un margine che la curva riserva ai riflessi speculari e al sole, dove l'occhio accetta volentieri passi grandi.", 'Ogni valore di codice è un indirizzo su quella scala.'], ['Poiché la scala è assoluta, il picco di un master è un numero reale, non una speranza.', 'I contenuti vengono masterizzati a mille, quattromila o diecimila nit, e in formati come HDR10 quei numeri viaggiano con essi come metadati.', "Il display li legge e mappa tonalmente il master verso il suo picco — una negoziazione che funziona solo perché entrambe le parti sono d'accordo su quanto valgono i codici.", 'E un ultimo fatto, pratico.', 'Niente nella tua pipeline calcola in PQ, e nessun hardware grafico lo codifica per te.', 'Non esiste un formato di texture PQ, né un campionatore PQ.', 'In Vulkan — in ogni API — la codifica è una funzione che scrivi nel tuo shader, eseguita una volta, dopo la tone map, sul frame finito.', "Lo spazio colore dello swapchain, quando ci arriveremo, si limita a etichettare il risultato.", 'PQ è dove una pipeline finisce: una codifica di consegna, spesa al confine, e in nessun altro luogo.']]

PT_BR = [['Um episódio atrás, o PQ ganhou um parágrafo.', 'Este aqui o desmonta por completo.', 'O PQ — o Perceptual Quantizer — começou como uma pesquisa na Dolby sobre como a visão realmente responde à luz, e foi publicado abertamente como o padrão SMPTE ST 2084.', 'Sua propriedade definidora é que ele é absoluto.', 'Um valor de código PQ não significa uma fração do que a sua tela consegue exibir.', 'Ele significa uma quantidade fixa de luz: o código zero é o preto, o código um é dez mil nits, e cada valor intermediário cai em uma luminância específica, em cada tela, em todos os lugares.', 'O gama nunca prometeu isso.', 'O gama é relativo — uma forma — e o mesmo código pode ser cem nits em uma tela e quatrocentos em outra.', 'O PQ não é uma forma.', 'Ele é uma escala, como uma régua: os números são a própria luz.'], ['O nome é a especificação do projeto.', 'A visão humana não responde à luz de maneira uniforme.', 'Você consegue distinguir dois cinzas escuros que diferem por um sussurro, enquanto dois brancos brilhantes precisam de uma diferença bem maior antes que qualquer mudança apareça.', 'Os modelos desse limiar — o modelo de Barten é aquele em que o PQ se apoia — dizem quão grande um passo pode ser em cada brilho antes de se tornar visível.', 'O PQ gasta os seus códigos ao longo desse limiar.', 'Passos de código iguais acompanham passos percebidos iguais, do preto até os dez mil nits.', 'Assim, dez bits de PQ quase nunca são desperdiçados em um passo pequeno demais para ser visto, e quase nunca deixam um passo grande o bastante para gerar banding.', 'Uma curva de potência simples esticada sobre a mesma faixa não pode dizer isso: ela precisaria de algo como quinze bits para continuar invisível em todos os lugares.', 'A curva é o olho, desenhado como uma função.'], ['Então, como é a função de verdade?', 'Não é uma lei de potência — não há um único expoente para você citar.', 'A função de transferência PQ é uma função racional: uma razão de polinômios, elevada a uma potência, com as suas constantes ajustadas ao modelo perceptual.', 'Você a executa ao contrário e ela codifica; você a executa para a frente e um valor de código vira nits.', 'A forma que essas constantes produzem é íngreme onde o olho é sensível e generosa onde ele não é.', 'Metade do valor de código cai perto de noventa nits.', 'A três quartos do espaço de código, você está em apenas mil nits.', 'O último quarto dos códigos cobre a subida de mil para dez mil — uma reserva que a curva guarda para os brilhos especulares e o sol, onde o olho aceita passos grandes com prazer.', 'Cada valor de código é um endereço nessa escala.'], ['Como a escala é absoluta, o pico de um master é um número real, não uma esperança.', 'O conteúdo é masterizado em mil, quatro mil ou dez mil nits, e em formatos como o HDR10 esses números viajam com ele como metadados.', 'A tela os lê e faz o mapeamento de tons do master para o seu próprio pico — uma negociação que só funciona porque os dois lados concordam sobre o que os códigos valem.', 'E um último fato, prático.', 'Nada no seu pipeline calcula em PQ, e nenhum hardware gráfico o codifica para você.', 'Não existe um formato de textura PQ, nem um amostrador PQ.', 'No Vulkan — em cada API — a codificação é uma função que você escreve no seu shader, executada uma vez, depois do mapeamento de tons, no quadro terminado.', 'O espaço de cor do swapchain, quando chegarmos a ele, apenas rotula o resultado.', 'O PQ é onde um pipeline termina: uma codificação de entrega, gasta na fronteira, e em nenhum outro lugar.']]

PT_PT = [['Há um episódio, o PQ teve um parágrafo.', 'Este desmonta-o por completo.', 'O PQ — o Perceptual Quantizer — começou como investigação na Dolby sobre a forma como a visão responde realmente à luz, e foi publicado abertamente como a norma SMPTE ST 2084.', 'A sua propriedade definidora é ser absoluto.', 'Um valor de código PQ não significa uma fração daquilo que o ecrã consegue apresentar.', 'Significa uma quantidade fixa de luz: o código zero é o preto, o código um é dez mil nits, e cada valor intermédio cai numa luminância específica, em cada ecrã, em todo o lado.', 'O gama nunca prometeu isso.', 'O gama é relativo — uma forma — e o mesmo código pode ser cem nits num ecrã e quatrocentos noutro.', 'O PQ não é uma forma.', 'É uma escala, como uma régua: os números são a própria luz.'], ['O nome é a especificação do projeto.', 'A visão humana não responde à luz de forma uniforme.', 'Conseguimos distinguir dois cinzentos escuros que diferem por um sussurro, enquanto dois brancos brilhantes precisam de uma diferença muito maior antes de qualquer mudança se notar.', 'Os modelos desse limiar — o modelo de Barten é aquele em que o PQ se apoia — dizem quão grande pode ser um passo em cada brilho antes de se tornar visível.', 'O PQ gasta os seus códigos ao longo desse limiar.', 'Passos de código iguais acompanham passos percebidos iguais, do preto até aos dez mil nits.', 'Assim, dez bits de PQ quase nunca são desperdiçados num passo demasiado pequeno para ser visto, e quase nunca deixam um passo suficientemente grande para criar bandas.', 'Uma curva de potência simples esticada sobre a mesma gama não pode dizer isso: precisaria de algo como quinze bits para se manter invisível em todo o lado.', 'A curva é o olho, desenhado como uma função.'], ['Então, como é a função na realidade?', 'Não é uma lei de potência — não há um único expoente para citar.', 'A função de transferência PQ é uma função racional: uma razão de polinómios, elevada a uma potência, com as suas constantes ajustadas ao modelo percetual.', 'Corre-se ao contrário e ela codifica; corre-se para a frente e um valor de código transforma-se em nits.', 'A forma que essas constantes produzem é íngreme onde o olho é sensível e generosa onde não é.', 'Metade do valor de código cai perto dos noventa nits.', 'A três quartos do espaço de código, está-se apenas nos mil nits.', 'O último quarto dos códigos cobre a subida de mil para dez mil — uma reserva que a curva guarda para os brilhos especulares e para o sol, onde o olho aceita passos grandes de bom grado.', 'Cada valor de código é um endereço nessa escala.'], ['Como a escala é absoluta, o pico de um master é um número real, não uma esperança.', 'O conteúdo é masterizado a mil, quatro mil ou dez mil nits, e em formatos como o HDR10 esses números viajam com ele como metadados.', 'O ecrã lê-os e faz o mapeamento de tons do master para o seu próprio pico — uma negociação que só funciona porque os dois lados concordam sobre o que os códigos valem.', 'E um último facto, prático.', 'Nada no pipeline calcula em PQ, e nenhum hardware gráfico o codifica por si.', 'Não existe um formato de textura PQ, nem um amostrador PQ.', 'No Vulkan — em cada API — a codificação é uma função que se escreve no shader, executada uma vez, depois do mapeamento de tons, sobre o fotograma terminado.', 'O espaço de cor do swapchain, quando lá chegarmos, limita-se a rotular o resultado.', 'O PQ é onde um pipeline termina: uma codificação de entrega, gasta na fronteira, e em mais lado nenhum.']]

ZH = [['上一集,PQ 只占了一个段落。', '这一集把它彻底拆开。', 'PQ——感知量化器(Perceptual Quantizer)——源于 Dolby 对视觉如何真正响应光线的研究,并作为 SMPTE ST 2084 标准公开发布。', '它决定性的特性在于它是绝对的。', '一个 PQ 代码值并不意味着你的显示器所能呈现的某个比例。', '它意味着一个固定的光量:代码零是黑色,代码一是一万尼特,而中间的每一个值都落在特定的亮度上,在每一台显示器上,到处都一样。', '伽马从未承诺过这一点。', '伽马是相对的——它是一个形状——同一个代码在一块屏幕上可以是一百尼特,在另一块屏幕上可以是四百尼特。', 'PQ 不是一个形状。', '它是一把尺子一样的标尺:这些数字就是光本身。'], ['这个名字就是设计目标。', '人类的视觉对光的响应并不均匀。', '我们能分辨出仅相差一丝的两个深灰色,而两个明亮的白色则需要大得多的差距,差异才会显现出来。', '关于这个阈值的模型——PQ 所依据的是 Barten 模型——说明了在每种亮度下,台阶可以大到什么程度才会被看见。', 'PQ 沿着这个阈值花费它的代码。', '相等的代码步长对应相等的感知步长,从黑色一直到一万尼特。', '因此,PQ 的十比特几乎从不浪费在小到看不见的台阶上,也几乎从不留下大到会产生色带的台阶。', '一条拉伸到同样范围的简单幂曲线就做不到这一点:它需要大约十五比特才能在各处都保持不可见。', '这条曲线就是眼睛,被画成了一个函数。'], ['那么这个函数到底长什么样呢?', '它不是幂律——没有一个单一的指数可以引用。', 'PQ 传递函数是一个有理函数:多项式之比,再乘方,它的常数是根据感知模型拟合出来的。', '把它反过来运行,它就进行编码;把它正过来运行,一个代码值就变成尼特。', '这些常数产生的形状在眼睛敏感的地方陡峭,在眼睛不敏感的地方宽松。', '一半的代码值落在九十尼特附近。', '到了代码空间的四分之三处,你也只到一千尼特。', '最后四分之一的代码覆盖了从一千到一万的攀升——这是曲线为镜面高光和太阳保留的余量,在那里眼睛乐意接受大台阶。', '每一个代码值都是这个标尺上的一个地址。'], ['因为这个标尺是绝对的,一个母版的峰值是一个真实的数字,而不是一个希望。', '内容被母版制作到一千、四千或一万尼特,而在 HDR10 等格式中,这些数字会作为元数据随它一起传递。', '显示器读取它们,并把母版色调映射到它自己的峰值——这场协商之所以成立,只是因为双方对代码值的含义达成了一致。', '还有最后一个实用的事实。', '你的管线中没有任何东西用 PQ 计算,也没有任何图形硬件为你编码它。', '不存在 PQ 纹理格式,也不存在 PQ 采样器。', '在 Vulkan 中——在每一个 API 中——编码都是你在着色器里写的一个函数,在色调映射之后,在完成的帧上运行一次。', '交换链色彩空间,等我们讲到它时,也只是给结果贴上标签。', 'PQ 是一条管线的终点:一种交付编码,只在边界处使用,别无他处。']]

PA = [['ਇੱਕ ਐਪੀਸੋਡ ਪਹਿਲਾਂ, PQ ਨੂੰ ਇੱਕ ਪੈਰਾ ਮਿਲਿਆ ਸੀ।', 'ਇਹ ਐਪੀਸੋਡ ਉਸਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਖੋਲ੍ਹਦਾ ਹੈ।', 'PQ — ਪਰਸੈਪਚੁਅਲ ਕੁਆਂਟਾਈਜ਼ਰ — Dolby ਵਿਖੇ ਇਸ ਖੋਜ ਵਜੋਂ ਸ਼ੁਰੂ ਹੋਇਆ ਕਿ ਦ੍ਰਿਸ਼ਟੀ ਅਸਲ ਵਿੱਚ ਰੋਸ਼ਨੀ ਪ੍ਰਤੀ ਕਿਵੇਂ ਪ੍ਰਤੀਕਿਰਿਆ ਕਰਦੀ ਹੈ, ਅਤੇ ਇਸਨੂੰ SMPTE ਸਟੈਂਡਰਡ ST 2084 ਵਜੋਂ ਖੁੱਲ੍ਹੇ ਤੌਰ ਉੱਤੇ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ ਗਿਆ।', 'ਇਸਦੀ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਵਾਲੀ ਵਿਸ਼ੇਸ਼ਤਾ ਇਹ ਹੈ ਕਿ ਇਹ ਐਬਸੋਲਿਊਟ ਹੈ।', 'ਇੱਕ PQ ਕੋਡ ਮੁੱਲ ਦਾ ਮਤਲਬ ਤੁਹਾਡੇ ਡਿਸਪਲੇ ਦੁਆਰਾ ਦਿਖਾਏ ਜਾ ਸਕਣ ਵਾਲੇ ਹਿੱਸੇ ਦਾ ਕੋਈ ਅੰਸ਼ ਨਹੀਂ ਹੁੰਦਾ।', 'ਇਸਦਾ ਮਤਲਬ ਹੈ ਰੋਸ਼ਨੀ ਦੀ ਇੱਕ ਨਿਸ਼ਚਿਤ ਮਾਤਰਾ: ਕੋਡ ਜ਼ੀਰੋ ਕਾਲਾ ਹੈ, ਕੋਡ ਇੱਕ ਦਸ ਹਜ਼ਾਰ ਨਿਟਸ ਹੈ, ਅਤੇ ਵਿਚਕਾਰਲਾ ਹਰ ਮੁੱਲ ਇੱਕ ਖਾਸ ਚਮਕ ਉੱਤੇ ਪੈਂਦਾ ਹੈ, ਹਰ ਡਿਸਪਲੇ ਉੱਤੇ, ਹਰ ਥਾਂ।', 'ਗਾਮਾ ਨੇ ਕਦੇ ਇਸਦਾ ਵਾਅਦਾ ਨਹੀਂ ਕੀਤਾ।', 'ਗਾਮਾ ਸਾਪੇਖਿਕ ਹੈ — ਇੱਕ ਆਕਾਰ — ਅਤੇ ਇੱਕੋ ਕੋਡ ਇੱਕ ਸਕ੍ਰੀਨ ਉੱਤੇ ਸੌ ਨਿਟਸ ਅਤੇ ਦੂਜੀ ਉੱਤੇ ਚਾਰ ਸੌ ਹੋ ਸਕਦਾ ਹੈ।', 'PQ ਇੱਕ ਆਕਾਰ ਨਹੀਂ ਹੈ।', 'ਇਹ ਇੱਕ ਪੈਮਾਨਾ ਹੈ, ਇੱਕ ਫੁੱਟੇ ਵਾਂਗ: ਇਹ ਨੰਬਰ ਖੁਦ ਰੋਸ਼ਨੀ ਹਨ।'], ['ਇਹ ਨਾਂ ਹੀ ਡਿਜ਼ਾਈਨ ਦਾ ਸੰਖੇਪ ਹੈ।', 'ਮਨੁੱਖੀ ਦ੍ਰਿਸ਼ਟੀ ਰੋਸ਼ਨੀ ਪ੍ਰਤੀ ਬਰਾਬਰ ਪ੍ਰਤੀਕਿਰਿਆ ਨਹੀਂ ਕਰਦੀ।', 'ਅਸੀਂ ਦੋ ਗੂੜ੍ਹੇ ਸਲੇਟੀ ਰੰਗਾਂ ਨੂੰ ਵੱਖ ਕਰ ਸਕਦੇ ਹਾਂ ਜਦੋਂ ਉਹ ਇੱਕ ਫੁਸਫੁਸਾਹਟ ਜਿੰਨੇ ਵੱਖਰੇ ਹੋਣ, ਜਦੋਂ ਕਿ ਦੋ ਚਮਕਦਾਰ ਚਿੱਟਿਆਂ ਨੂੰ ਕੋਈ ਫਰਕ ਦਿਖਣ ਤੋਂ ਪਹਿਲਾਂ ਕਿਤੇ ਵੱਡੇ ਪਾੜੇ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।', 'ਉਸ ਥ੍ਰੈਸ਼ਹੋਲਡ ਦੇ ਮਾਡਲ — Barten ਦਾ ਮਾਡਲ ਉਹ ਹੈ ਜਿਸ ਉੱਤੇ PQ ਟਿਕਿਆ ਹੈ — ਦੱਸਦੇ ਹਨ ਕਿ ਹਰ ਚਮਕ ਉੱਤੇ ਇੱਕ ਕਦਮ ਦਿਖਣ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨਾ ਵੱਡਾ ਹੋ ਸਕਦਾ ਹੈ।', 'PQ ਆਪਣੇ ਕੋਡ ਉਸ ਥ੍ਰੈਸ਼ਹੋਲਡ ਦੇ ਨਾਲ-ਨਾਲ ਖਰਚ ਕਰਦਾ ਹੈ।', 'ਬਰਾਬਰ ਕੋਡ ਕਦਮ ਬਰਾਬਰ ਸਮਝੇ ਗਏ ਕਦਮਾਂ ਦਾ ਪਿੱਛਾ ਕਰਦੇ ਹਨ, ਕਾਲੇ ਤੋਂ ਲੈ ਕੇ ਦਸ ਹਜ਼ਾਰ ਨਿਟਸ ਤੱਕ।', 'ਇਸ ਲਈ PQ ਦੇ ਦਸ ਬਿੱਟ ਲਗਭਗ ਕਦੇ ਵੀ ਦੇਖਣ ਲਈ ਬਹੁਤ ਛੋਟੇ ਕਦਮ ਉੱਤੇ ਬਰਬਾਦ ਨਹੀਂ ਹੁੰਦੇ, ਅਤੇ ਲਗਭਗ ਕਦੇ ਵੀ ਬੈਂਡਿੰਗ ਲਈ ਕਾਫੀ ਵੱਡਾ ਕਦਮ ਨਹੀਂ ਛੱਡਦੇ।', 'ਉਸੇ ਸੀਮਾ ਉੱਤੇ ਫੈਲੀ ਇੱਕ ਸਾਦੀ ਪਾਵਰ ਵਕਰ ਇਹ ਨਹੀਂ ਕਹਿ ਸਕਦੀ: ਉਸਨੂੰ ਹਰ ਥਾਂ ਅਦਿੱਖ ਰਹਿਣ ਲਈ ਲਗਭਗ ਪੰਦਰਾਂ ਬਿੱਟਾਂ ਦੀ ਲੋੜ ਪਵੇਗੀ।', 'ਇਹ ਵਕਰ ਅੱਖ ਹੈ, ਇੱਕ ਫੰਕਸ਼ਨ ਵਜੋਂ ਬਣਾਈ ਗਈ।'], ['ਤਾਂ ਇਹ ਫੰਕਸ਼ਨ ਅਸਲ ਵਿੱਚ ਕਿਹੋ ਜਿਹਾ ਦਿਖਦਾ ਹੈ?', 'ਇਹ ਕੋਈ ਪਾਵਰ ਨਿਯਮ ਨਹੀਂ ਹੈ — ਕੋਈ ਇੱਕ ਘਾਤ ਅੰਕ ਨਹੀਂ ਹੈ ਜਿਸਦਾ ਤੁਸੀਂ ਹਵਾਲਾ ਦੇ ਸਕੋ।', 'PQ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ ਇੱਕ ਪਰਿਮੇਯ ਫੰਕਸ਼ਨ ਹੈ: ਬਹੁਪਦਾਂ ਦਾ ਅਨੁਪਾਤ, ਇੱਕ ਘਾਤ ਉੱਤੇ ਚੜ੍ਹਾਇਆ ਗਿਆ, ਜਿਸਦੇ ਸਥਿਰਾਂਕ ਪਰਸੈਪਚੁਅਲ ਮਾਡਲ ਉੱਤੇ ਫਿੱਟ ਕੀਤੇ ਗਏ ਹਨ।', 'ਇਸਨੂੰ ਉਲਟਾ ਚਲਾਓ ਅਤੇ ਇਹ ਏਨਕੋਡ ਕਰਦਾ ਹੈ; ਇਸਨੂੰ ਸਿੱਧਾ ਚਲਾਓ ਅਤੇ ਇੱਕ ਕੋਡ ਮੁੱਲ ਨਿਟਸ ਬਣ ਜਾਂਦਾ ਹੈ।', 'ਉਹ ਆਕਾਰ ਜੋ ਇਹ ਸਥਿਰਾਂਕ ਪੈਦਾ ਕਰਦੇ ਹਨ, ਉੱਥੇ ਖੜ੍ਹਾ ਹੈ ਜਿੱਥੇ ਅੱਖ ਸੰਵੇਦਨਸ਼ੀਲ ਹੈ ਅਤੇ ਉੱਥੇ ਉਦਾਰ ਹੈ ਜਿੱਥੇ ਨਹੀਂ ਹੈ।', 'ਅੱਧਾ ਕੋਡ ਮੁੱਲ ਨੱਬੇ ਨਿਟਸ ਦੇ ਨੇੜੇ ਪੈਂਦਾ ਹੈ।', 'ਕੋਡ ਸਪੇਸ ਦੇ ਤਿੰਨ ਚੌਥਾਈ ਹਿੱਸੇ ਉੱਤੇ, ਤੁਸੀਂ ਸਿਰਫ ਇੱਕ ਹਜ਼ਾਰ ਨਿਟਸ ਉੱਤੇ ਹੋ।', 'ਕੋਡਾਂ ਦਾ ਆਖਰੀ ਚੌਥਾਈ ਹਿੱਸਾ ਇੱਕ ਹਜ਼ਾਰ ਤੋਂ ਦਸ ਹਜ਼ਾਰ ਤੱਕ ਦੀ ਚੜ੍ਹਾਈ ਨੂੰ ਕਵਰ ਕਰਦਾ ਹੈ — ਉਹ ਵਾਧੂ ਥਾਂ ਜੋ ਵਕਰ ਸਪੈਕਿਊਲਰ ਹਾਈਲਾਈਟਸ ਅਤੇ ਸੂਰਜ ਲਈ ਰਾਖਵੀਂ ਰੱਖਦਾ ਹੈ, ਜਿੱਥੇ ਅੱਖ ਖੁਸ਼ੀ ਨਾਲ ਵੱਡੇ ਕਦਮ ਸਵੀਕਾਰ ਕਰਦੀ ਹੈ।', 'ਹਰ ਕੋਡ ਮੁੱਲ ਉਸ ਪੈਮਾਨੇ ਉੱਤੇ ਇੱਕ ਪਤਾ ਹੈ।'], ['ਕਿਉਂਕਿ ਇਹ ਪੈਮਾਨਾ ਐਬਸੋਲਿਊਟ ਹੈ, ਇੱਕ ਮਾਸਟਰ ਦੀ ਸਿਖਰ ਇੱਕ ਅਸਲ ਨੰਬਰ ਹੈ, ਕੋਈ ਉਮੀਦ ਨਹੀਂ।', 'ਸਮੱਗਰੀ ਨੂੰ ਇੱਕ ਹਜ਼ਾਰ, ਚਾਰ ਹਜ਼ਾਰ, ਜਾਂ ਦਸ ਹਜ਼ਾਰ ਨਿਟਸ ਉੱਤੇ ਮਾਸਟਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ HDR10 ਵਰਗੇ ਫਾਰਮੈਟਾਂ ਵਿੱਚ ਉਹ ਨੰਬਰ ਮੈਟਾਡਾਟਾ ਵਜੋਂ ਇਸਦੇ ਨਾਲ ਯਾਤਰਾ ਕਰਦੇ ਹਨ।', 'ਡਿਸਪਲੇ ਉਹਨਾਂ ਨੂੰ ਪੜ੍ਹਦਾ ਹੈ ਅਤੇ ਮਾਸਟਰ ਨੂੰ ਆਪਣੀ ਸਿਖਰ ਤੱਕ ਟੋਨ ਮੈਪ ਕਰਦਾ ਹੈ — ਇੱਕ ਗੱਲਬਾਤ ਜੋ ਸਿਰਫ ਇਸ ਲਈ ਕੰਮ ਕਰਦੀ ਹੈ ਕਿਉਂਕਿ ਦੋਵੇਂ ਪਾਸੇ ਇਸ ਗੱਲ ਉੱਤੇ ਸਹਿਮਤ ਹਨ ਕਿ ਕੋਡ ਮੁੱਲ ਕੀ ਹਨ।', 'ਅਤੇ ਇੱਕ ਆਖਰੀ, ਵਿਹਾਰਕ ਤੱਥ।', 'ਤੁਹਾਡੀ ਪਾਈਪਲਾਈਨ ਵਿੱਚ ਕੁਝ ਵੀ PQ ਵਿੱਚ ਗਣਨਾ ਨਹੀਂ ਕਰਦਾ, ਅਤੇ ਕੋਈ ਗ੍ਰਾਫਿਕਸ ਹਾਰਡਵੇਅਰ ਤੁਹਾਡੇ ਲਈ ਇਸਨੂੰ ਏਨਕੋਡ ਨਹੀਂ ਕਰਦਾ।', 'ਕੋਈ PQ ਟੈਕਸਚਰ ਫਾਰਮੈਟ ਨਹੀਂ ਹੈ, ਅਤੇ ਕੋਈ PQ ਸੈਂਪਲਰ ਨਹੀਂ ਹੈ।', 'Vulkan ਵਿੱਚ — ਹਰ API ਵਿੱਚ — ਏਨਕੋਡ ਇੱਕ ਫੰਕਸ਼ਨ ਹੈ ਜੋ ਤੁਸੀਂ ਆਪਣੇ ਸ਼ੇਡਰ ਵਿੱਚ ਲਿਖਦੇ ਹੋ, ਇੱਕ ਵਾਰ ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ, ਟੋਨ ਮੈਪ ਤੋਂ ਬਾਅਦ, ਮੁਕੰਮਲ ਫਰੇਮ ਉੱਤੇ।', 'ਸਵੈਪਚੇਨ ਕਲਰ ਸਪੇਸ, ਜਦੋਂ ਅਸੀਂ ਉਸ ਤੱਕ ਪਹੁੰਚਾਂਗੇ, ਸਿਰਫ ਨਤੀਜੇ ਨੂੰ ਲੇਬਲ ਕਰਦਾ ਹੈ।', 'PQ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਇੱਕ ਪਾਈਪਲਾਈਨ ਖਤਮ ਹੁੰਦੀ ਹੈ: ਇੱਕ ਡਿਲਿਵਰੀ ਏਨਕੋਡਿੰਗ, ਸੀਮਾ ਉੱਤੇ ਖਰਚ ਕੀਤੀ ਗਈ, ਅਤੇ ਹੋਰ ਕਿਤੇ ਨਹੀਂ।']]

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
        with open(os.path.join(SUBS, f"ep16-pq.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "pq.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "An absolute curve",
              2: "Why perceptual",
              3: "The shape of the function",
              4: "A delivery encoding"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Episode 17 — What is PQ? ({NAMES[lang]})",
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
