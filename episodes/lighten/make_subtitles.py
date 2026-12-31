"""Subtitles for the Lighten episode — What is Lighten?

Created Dec 30, 2026, with the episode (Ep139 of the 172-episode
order). Eight languages: the English track plus sentence-aligned
translations in French, Spanish, Italian, Brazilian Portuguese,
European Portuguese, Chinese and Punjabi (one label per language,
Portuguese split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers). The European Portuguese table is written independently
(European constructions and vocabulary), not derived from the
Brazilian one.

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/lighten.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/lighten.en.studio.srt (English, pre-shifted by
the card, for YouTube Studio upload), and the translated script
files script.<lang>.md.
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


# Lighten (Ep139) subtitle translations — sentence-aligned
# to the English beats (6/6/4/6). Machine drafts for owner review.
FR = [['Lighten est le miroir de darken, et il est exactement aussi simple.', "Pour chaque pixel, dans chaque canal, il conserve le plus grand des deux nombres : celui de l'arrière-plan ou celui du calque supérieur.", "C'est tout le mode.", "Rien n'est moyenné, rien n'est mis à l'échelle.", "Si le calque supérieur est plus lumineux, il paraît ; là où l'arrière-plan est plus lumineux, l'arrière-plan reste.", 'Le résultat est une image assemblée à partir de la matière la plus lumineuse disponible, un canal à la fois.'], ["Trois canaux signifient trois verdicts séparés, et ils n'ont pas à s'accorder.", 'Posez un rouge chaud — fort en rouge, faible en vert et en bleu — sur un cyan froid, son miroir.', "Canal par canal, le maximum choisit la valeur haute de chaque canal, et le résultat est un gris clair qui n'existe dans aucun des deux calques.", "Lighten peut inventer une couleur, pourvu qu'elle soit plus lumineuse : le résultat ne descend jamais sous aucune des deux entrées, dans aucun canal, donc il ne peut qu'éclaircir ou rester égal.", 'Et il a une vraie couleur neutre : le noir.', "Un calque supérieur noir perd chaque comparaison, et l'arrière-plan traverse intact."], ['Un maximum est un videur avec une seule règle, et les éditeurs le mettent à un travail simple.', "Peignez des marques lumineuses sur un calque noir par-dessus une photographie et seules les parties plus lumineuses que la photographie atterrissent : un fond noir dans le calque supérieur ne gagne simplement jamais, donc les champs d'étoiles, les étincelles et les fuites de lumière tombent sur l'image avec leur obscurité déjà partie.", "C'est la carrière quotidienne de lighten — le ciel nocturne composé sans masque.", "Photoshop le classe comme le nom même de son groupe lighten, et le web l'a aussi : mix-blend-mode, lighten, dans le CSS de chaque navigateur."], ['Lighten partage la vertu rare de darken : aucun encodage ne peut changer son verdict.', "Un maximum demande seulement quel nombre est le plus grand, et chaque courbe de transfert honnête — gamma, log, PQ — préserve l'ordre de deux nombres.", "Donc le même canal gagne en lumière linéaire qu'en valeurs encodées : la valeur du gagnant diffère, le verdict non.", "En HDR, le maximum n'a besoin ni de plafond ni de serrage — de deux valeurs, l'une est plus grande, à n'importe quelle plage — et Photoshop propose donc lighten dans son mode trente-deux bits, là où une grande partie de cet atlas ne peut pas aller.", "L'épisode suivant garde l'éclaircissement mais échange le verdict contre l'arithmétique : une division qui peut claquer une image au blanc.", 'Color dodge.']]
ES = [['Lighten es el espejo de darken, y es exactamente igual de simple.', 'Por cada píxel, en cada canal, conserva el mayor de los dos números: el del fondo o el de la capa superior.', 'Eso es todo el modo.', 'Nada se promedia, nada se escala.', 'Si la capa superior es más luminosa, se muestra; donde el fondo es más luminoso, el fondo se queda.', 'El resultado es una imagen ensamblada con el material más luminoso disponible, un canal a la vez.'], ['Tres canales significan tres veredictos separados, y no tienen por qué coincidir.', 'Pon un rojo cálido — alto en rojo, bajo en verde y azul — sobre un cian frío, su espejo.', 'Canal a canal, el máximo elige el valor alto de cada canal, y el resultado es un gris claro que no existe en ninguna de las dos capas.', 'Lighten puede inventar un color, siempre que sea más luminoso: el resultado nunca cae por debajo de ninguna de las dos entradas en ningún canal, así que solo puede aclarar o mantenerse.', 'Y tiene un color neutro verdadero: el negro.', 'Una capa superior negra pierde cada comparación, y el fondo pasa intacto.'], ['Un máximo es un portero con una sola regla, y los editores lo ponen a trabajo sencillo.', 'Pinta marcas luminosas en una capa negra sobre una fotografía y solo aterrizan las partes más luminosas que la fotografía: un fondo negro en la capa superior simplemente nunca gana, así que los campos de estrellas, las chispas y las fugas de luz caen sobre la imagen con su oscuridad ya desaparecida.', 'Esa es la carrera cotidiana de lighten: el cielo nocturno compuesto sin máscara.', 'Photoshop lo archiva como el nombre mismo de su grupo lighten, y la web también lo tiene: mix-blend-mode, lighten, en el CSS de cada navegador.'], ['Lighten comparte la rara virtud de darken: su veredicto no lo cambia ninguna codificación.', 'Un máximo solo pregunta qué número es mayor, y cada curva de transferencia honesta — gamma, log, PQ — preserva el orden de dos números.', 'Así que el mismo canal gana en luz lineal que en valores codificados: el valor del ganador difiere, el veredicto no.', 'En HDR el máximo no necesita techo ni sujeción — de dos valores, uno es mayor, en cualquier rango — y Photoshop ofrece por tanto lighten en su modo de treinta y dos bits, adonde gran parte de este atlas no puede ir.', 'El episodio siguiente mantiene el aclarado pero cambia el veredicto por aritmética: una división que puede estrellar una imagen contra el blanco.', 'Color dodge.']]
IT = [['Lighten è lo specchio di darken, ed è esattamente altrettanto semplice.', 'Per ogni pixel, in ogni canale, conserva il maggiore dei due numeri: quello dello sfondo o quello del livello superiore.', 'Questo è tutto il metodo.', 'Niente viene mediato, niente viene scalato.', 'Se il livello superiore è più luminoso, si mostra; dove lo sfondo è più luminoso, lo sfondo resta.', "Il risultato è un'immagine assemblata con il materiale più luminoso disponibile, un canale alla volta."], ['Tre canali significano tre verdetti separati, e non devono per forza concordare.', 'Stendi un rosso caldo — alto nel rosso, basso nel verde e nel blu — sopra un ciano freddo, il suo specchio.', 'Canale per canale, il massimo sceglie il valore alto da ogni canale, e il risultato è un grigio chiaro che non esiste in nessuno dei due livelli.', 'Lighten può inventare un colore, purché sia più luminoso: il risultato non scende mai sotto nessuno dei due ingressi in nessun canale, quindi può solo schiarire o restare uguale.', 'E ha un vero colore neutro: il nero.', 'Un livello superiore nero perde ogni confronto, e lo sfondo passa intatto.'], ['Un massimo è un buttafuori con una sola regola, e gli editor lo mettono a lavoro semplice.', "Dipingi segni luminosi su un livello nero sopra una fotografia e atterrano solo le parti più luminose della fotografia: uno sfondo nero nel livello superiore semplicemente non vince mai, così i campi di stelle, le scintille e le perdite di luce cadono sull'immagine con la loro oscurità già andata.", 'È la carriera quotidiana di lighten: il cielo notturno composto senza maschera.', "Photoshop lo archivia come il nome stesso del suo gruppo lighten, e anche il web ce l'ha: mix-blend-mode, lighten, nel CSS di ogni browser."], ['Lighten condivide la rara virtù di darken: nessuna codifica può cambiare il suo verdetto.', "Un massimo chiede solo quale numero è più grande, e ogni curva di trasferimento onesta — gamma, log, PQ — preserva l'ordine di due numeri.", 'Quindi lo stesso canale vince in luce lineare come nei valori codificati: il valore del vincitore differisce, il verdetto no.', 'In HDR il massimo non ha bisogno di soffitto né di serraggio — di due valori, uno è più grande, a qualsiasi intervallo — e Photoshop offre quindi lighten nel suo modo a trentadue bit, dove gran parte di questo atlante non può andare.', "L'episodio seguente mantiene lo schiarimento ma scambia il verdetto con l'aritmetica: una divisione che può sbattere un'immagine sul bianco.", 'Color dodge.']]
PT_BR = [['Lighten é o espelho de darken, e é exatamente tão simples.', 'Para cada pixel, em cada canal, ele guarda o maior dos dois números: o do fundo ou o da camada superior.', 'Isso é o modo inteiro.', 'Nada é calculado em média, nada é escalado.', 'Se a camada superior é mais luminosa, ela aparece; onde o fundo é mais luminoso, o fundo fica.', 'O resultado é uma imagem montada com o material mais luminoso disponível, um canal de cada vez.'], ['Três canais significam três veredictos separados, e eles não precisam concordar.', 'Coloque um vermelho quente — alto no vermelho, baixo no verde e no azul — sobre um ciano frio, seu espelho.', 'Canal a canal, o máximo escolhe o valor alto de cada canal, e o resultado é um cinza claro que não existe em nenhuma das duas camadas.', 'Lighten pode inventar uma cor, desde que seja mais luminosa: o resultado nunca fica abaixo de nenhuma das duas entradas em canal algum, então só pode clarear ou manter.', 'E ele tem uma cor neutra de verdade: o preto.', 'Uma camada superior preta perde todas as comparações, e o fundo passa intacto.'], ['Um máximo é um segurança com uma única regra, e os editores o põem em trabalho simples.', 'Pinte marcas luminosas numa camada preta sobre uma fotografia e só pousam as partes mais luminosas que a fotografia: um fundo preto na camada superior simplesmente nunca vence, então campos de estrelas, faíscas e vazamentos de luz caem sobre a imagem com a escuridão já eliminada.', 'Essa é a carreira cotidiana do lighten — o céu noturno composto sem máscara.', 'O Photoshop o arquiva como o próprio nome do seu grupo lighten, e a web também o tem: mix-blend-mode, lighten, no CSS de cada navegador.'], ['Lighten compartilha a rara virtude de darken: seu veredicto, nenhuma codificação muda.', 'Um máximo só pergunta qual número é maior, e toda curva de transferência honesta — gama, log, PQ — preserva a ordem de dois números.', 'Então o mesmo canal vence na luz linear e nos valores codificados: o valor do vencedor difere, o veredicto não.', 'Em HDR o máximo não precisa de teto nem de corte — de dois valores, um é maior, em qualquer faixa — e o Photoshop oferece o lighten em seu modo de trinta e dois bits, onde boa parte deste atlas não pode ir.', 'O episódio seguinte mantém o clareamento, mas troca o veredicto por aritmética: uma divisão que pode bater uma imagem no branco.', 'Color dodge.']]
PT_PT = [['Lighten é o espelho de darken, e é exactamente tão simples.', 'Para cada pixel, em cada canal, guarda o maior dos dois números: o do fundo ou o da camada superior.', 'É o modo inteiro.', 'Nada é calculado em média, nada é escalado.', 'Se a camada superior é mais luminosa, mostra-se; onde o fundo é mais luminoso, o fundo fica.', 'O resultado é uma imagem montada com o material mais luminoso disponível, um canal de cada vez.'], ['Três canais significam três veredictos separados, e não têm de concordar.', 'Ponha-se um vermelho quente — alto no vermelho, baixo no verde e no azul — sobre um ciano frio, o seu espelho.', 'Canal a canal, o máximo escolhe o valor alto de cada canal, e o resultado é um cinzento claro que não existe em nenhuma das camadas.', 'Lighten pode inventar uma cor, desde que seja mais luminosa: o resultado nunca fica abaixo de nenhuma das entradas em canal algum, pelo que só pode clarear ou manter-se.', 'E tem uma cor neutra a sério: o preto.', 'Uma camada superior preta perde todas as comparações, e o fundo passa intacto.'], ['Um máximo é um segurança com uma única regra, e os editores põem-no em trabalho simples.', 'Pintem-se marcas luminosas numa camada preta sobre uma fotografia e só aterram as partes mais luminosas do que a fotografia: um fundo preto na camada superior simplesmente nunca vence, pelo que os campos de estrelas, as faíscas e as fugas de luz caem sobre a imagem com a escuridão já desaparecida.', 'É a carreira quotidiana do lighten — o céu nocturno composto sem máscara.', 'O Photoshop arquiva-o como o próprio nome do seu grupo lighten, e a web também o tem: mix-blend-mode, lighten, no CSS de cada navegador.'], ['Lighten partilha a rara virtude de darken: o seu veredicto, nenhuma codificação o muda.', 'Um máximo pergunta apenas qual o número maior, e cada curva de transferência honesta — gama, log, PQ — preserva a ordem de dois números.', 'Por isso o mesmo canal vence na luz linear e nos valores codificados: o valor do vencedor difere, o veredicto não.', 'Em HDR o máximo não precisa de tecto nem de corte — de dois valores, um é maior, em qualquer gama — e o Photoshop oferece por isso o lighten no seu modo de trinta e dois bits, onde grande parte deste atlas não pode ir.', 'O episódio seguinte mantém o clareamento mas troca o veredicto pela aritmética: uma divisão que pode bater uma imagem contra o branco.', 'Color dodge.']]
ZH = [['Lighten 是 darken 的镜像，而且同样简单。', '对每个像素、在每个通道中，它保留两个数字里较大的那个：背景的，或者顶层的。', '这就是这个模式的全部。', '什么都不取平均，什么都不缩放。', '顶层更亮的地方，显示顶层；背景更亮的地方，背景留下。', '结果是一幅由手头最亮的材料拼成的画面，一次一个通道。'], ['三个通道意味着三个独立的裁决，而且它们不必一致。', '把一种暖红色——红色高、绿色和蓝色低——放在一种冷青色之上，它的镜像。', '逐通道地，最大值从每个通道中挑出高值，结果是一种两个图层里都不存在的浅灰色。', 'Lighten 可以发明一种颜色，只要它更亮：结果在任何通道中都不会低于两个输入中的任何一个，所以它只能变亮或保持不变。', '而且它有一个真正的中性色：黑色。', '黑色的顶层输掉每一次比较，背景原封不动地通过。'], ['最大值是一个只有一条规则的门卫，编辑软件把它用在简单的工作上。', '在照片之上的黑色图层上画出明亮的标记，只有比照片更亮的部分会落下：顶层中的黑色背景根本永远赢不了，所以星野、火花和漏光会落到画面上，黑暗已经先行消失。', '这就是 lighten 的日常职业——不用蒙版合成的夜空。', 'Photoshop 把它归档为其 lighten 组的名字本身，网络上也有它：mix-blend-mode, lighten，在每个浏览器的 CSS 中。'], ['Lighten 拥有 darken 那种罕见的美德：任何编码都改变不了它的裁决。', '最大值只问哪个数字更大，而每条诚实的传递曲线——伽马、对数、PQ——都保持两个数字的顺序。', '所以同一个通道在线性光中和在编码值中获胜：胜者的数值不同，裁决不变。', '在 HDR 中，最大值不需要上限也不需要钳制——两个数值中总有一个更大，在任何范围内——因此 Photoshop 在其三十二位模式中提供 lighten，而这个图集的很大一部分去不了那里。', '下一集保留变亮，但把裁决换成算术：一个能把画面猛地推向白色的除法。', 'Color dodge。']]
PA = [['Lighten, darken ਦਾ ਸ਼ੀਸ਼ਾ ਹੈ, ਅਤੇ ਇਹ ਬਿਲਕੁਲ ਉੰਨਾ ਹੀ ਸਰਲ ਹੈ।', 'ਹਰ ਪਿਕਸਲ ਲਈ, ਹਰ ਚੈਨਲ ਵਿੱਚ, ਇਹ ਦੋਵਾਂ ਸੰਖਿਆਵਾਂ ਵਿੱਚੋਂ ਵੱਡੀ ਨੂੰ ਰੱਖਦਾ ਹੈ: ਬੈਕਡ੍ਰੌਪ ਵਾਲੀ, ਜਾਂ ਉੱਪਰਲੀ ਪਰਤ ਵਾਲੀ।', 'ਇਹੀ ਸਾਰਾ ਮੋਡ ਹੈ।', 'ਕੁਝ ਵੀ ਔਸਤ ਨਹੀਂ ਹੁੰਦਾ, ਕੁਝ ਵੀ ਸਕੇਲ ਨਹੀਂ ਹੁੰਦਾ।', 'ਜੇ ਉੱਪਰਲੀ ਪਰਤ ਚਮਕਦਾਰ ਹੈ, ਉਹ ਦਿਖਾਈ ਦਿੰਦੀ ਹੈ; ਜਿੱਥੇ ਬੈਕਡ੍ਰੌਪ ਚਮਕਦਾਰ ਹੈ, ਬੈਕਡ੍ਰੌਪ ਰਹਿੰਦਾ ਹੈ।', 'ਨਤੀਜਾ ਇੱਕ ਤਸਵੀਰ ਹੈ ਜੋ ਉਪਲਬਧ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਸਮੱਗਰੀ ਤੋਂ ਬਣੀ ਹੈ, ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਚੈਨਲ।'], ['ਤਿੰਨ ਚੈਨਲਾਂ ਦਾ ਮਤਲਬ ਹੈ ਤਿੰਨ ਵੱਖਰੇ ਫੈਸਲੇ, ਅਤੇ ਉਹਨਾਂ ਦਾ ਸਹਿਮਤ ਹੋਣਾ ਜ਼ਰੂਰੀ ਨਹੀਂ।', 'ਇੱਕ ਗਰਮ ਲਾਲ — ਲਾਲ ਵਿੱਚ ਉੱਚਾ, ਹਰੇ ਅਤੇ ਨੀਲੇ ਵਿੱਚ ਨੀਵਾਂ — ਇੱਕ ਠੰਢੇ ਸਿਆਨ ਉੱਤੇ ਰੱਖੋ, ਉਸ ਦਾ ਸ਼ੀਸ਼ਾ।', 'ਚੈਨਲ ਦਰ ਚੈਨਲ, ਵੱਧ ਤੋਂ ਵੱਧ ਹਰ ਚੈਨਲ ਤੋਂ ਉੱਚਾ ਮੁੱਲ ਚੁਣਦਾ ਹੈ, ਅਤੇ ਨਤੀਜਾ ਇੱਕ ਹਲਕਾ ਸਲੇਟੀ ਹੈ ਜੋ ਕਿਸੇ ਵੀ ਪਰਤ ਵਿੱਚ ਮੌਜੂਦ ਨਹੀਂ।', 'Lighten ਇੱਕ ਰੰਗ ਕੱਢ ਸਕਦਾ ਹੈ, ਬਸ਼ਰਤੇ ਉਹ ਚਮਕਦਾਰ ਹੋਵੇ: ਨਤੀਜਾ ਕਿਸੇ ਵੀ ਚੈਨਲ ਵਿੱਚ ਕਿਸੇ ਵੀ ਇਨਪੁਟ ਤੋਂ ਹੇਠਾਂ ਕਦੇ ਨਹੀਂ ਜਾਂਦਾ, ਇਸ ਲਈ ਇਹ ਸਿਰਫ਼ ਚਮਕਾ ਸਕਦਾ ਹੈ ਜਾਂ ਰੁਕ ਸਕਦਾ ਹੈ।', 'ਅਤੇ ਇਸ ਦਾ ਇੱਕ ਸੱਚਾ ਨਿਰਪੱਖ ਰੰਗ ਹੈ: ਕਾਲਾ।', 'ਇੱਕ ਕਾਲੀ ਉੱਪਰਲੀ ਪਰਤ ਹਰ ਤੁਲਨਾ ਹਾਰਦੀ ਹੈ, ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਅਛੂਤਾ ਲੰਘ ਜਾਂਦਾ ਹੈ।'], ['ਵੱਧ ਤੋਂ ਵੱਧ ਇੱਕ ਨਿਯਮ ਵਾਲਾ ਦਰਬਾਨ ਹੈ, ਅਤੇ ਸੰਪਾਦਕ ਇਸ ਨੂੰ ਸਾਦੇ ਕੰਮ ਵਿੱਚ ਲਾਉਂਦੇ ਹਨ।', 'ਇੱਕ ਫੋਟੋਗ੍ਰਾਫ਼ ਉੱਤੇ ਕਾਲੀ ਪਰਤ ਵਿੱਚ ਚਮਕਦਾਰ ਨਿਸ਼ਾਨ ਬਣਾਓ ਅਤੇ ਸਿਰਫ਼ ਉਹ ਹਿੱਸੇ ਉਤਰਦੇ ਹਨ ਜੋ ਫੋਟੋਗ੍ਰਾਫ਼ ਨਾਲੋਂ ਚਮਕਦਾਰ ਹਨ: ਉੱਪਰਲੀ ਪਰਤ ਵਿੱਚ ਕਾਲਾ ਪਿਛੋਕੜ ਸਿਰਫ਼ ਕਦੇ ਜਿੱਤਦਾ ਹੀ ਨਹੀਂ, ਇਸ ਲਈ ਤਾਰਾ-ਖੇਤਰ, ਚਿੰਗਾਰੀਆਂ ਅਤੇ ਰੋਸ਼ਨੀ ਦੇ ਲੀਕ ਤਸਵੀਰ ਉੱਤੇ ਉਤਰਦੇ ਹਨ, ਉਹਨਾਂ ਦਾ ਹਨੇਰਾ ਪਹਿਲਾਂ ਹੀ ਖਤਮ ਹੋ ਚੁੱਕਾ ਹੁੰਦਾ ਹੈ।', 'ਇਹ lighten ਦਾ ਰੋਜ਼ਾਨਾ ਕਿੱਤਾ ਹੈ — ਬਿਨਾਂ ਮਾਸਕ ਦੇ ਬਣਾਇਆ ਰਾਤ ਦਾ ਅਸਮਾਨ।', 'Photoshop ਇਸ ਨੂੰ ਆਪਣੇ lighten ਸਮੂਹ ਦੇ ਨਾਂ ਵਜੋਂ ਹੀ ਫਾਈਲ ਕਰਦਾ ਹੈ, ਅਤੇ ਵੈੱਬ ਕੋਲ ਵੀ ਇਹ ਹੈ: mix-blend-mode, lighten, ਹਰ ਬ੍ਰਾਊਜ਼ਰ ਦੇ CSS ਵਿੱਚ।'], ['Lighten, darken ਦੀ ਦੁਰਲੱਭ ਖੂਬੀ ਸਾਂਝੀ ਕਰਦਾ ਹੈ: ਇਸ ਦਾ ਫੈਸਲਾ ਕੋਈ ਏਨਕੋਡਿੰਗ ਨਹੀਂ ਬਦਲ ਸਕਦੀ।', 'ਵੱਧ ਤੋਂ ਵੱਧ ਸਿਰਫ਼ ਪੁੱਛਦਾ ਹੈ ਕਿ ਕਿਹੜੀ ਸੰਖਿਆ ਵੱਡੀ ਹੈ, ਅਤੇ ਹਰ ਇਮਾਨਦਾਰ ਟ੍ਰਾਂਸਫਰ ਕਰਵ — ਗਾਮਾ, ਲੌਗ, PQ — ਦੋ ਸੰਖਿਆਵਾਂ ਦਾ ਕ੍ਰਮ ਬਰਕਰਾਰ ਰੱਖਦੀ ਹੈ।', 'ਇਸ ਲਈ ਉਹੀ ਚੈਨਲ ਲੀਨੀਅਰ ਰੋਸ਼ਨੀ ਵਿੱਚ ਜਿੱਤਦਾ ਹੈ ਜੋ ਏਨਕੋਡ ਕੀਤੇ ਮੁੱਲਾਂ ਵਿੱਚ: ਜੇਤੂ ਦਾ ਮੁੱਲ ਵੱਖਰਾ ਹੁੰਦਾ ਹੈ, ਫੈਸਲਾ ਨਹੀਂ।', 'HDR ਵਿੱਚ ਵੱਧ ਤੋਂ ਵੱਧ ਨੂੰ ਨਾ ਛੱਤ ਚਾਹੀਦੀ ਹੈ ਨਾ ਕਲੈਂਪ — ਦੋ ਮੁੱਲਾਂ ਵਿੱਚੋਂ, ਇੱਕ ਵੱਡਾ ਹੁੰਦਾ ਹੈ, ਕਿਸੇ ਵੀ ਰੇਂਜ ਵਿੱਚ — ਅਤੇ Photoshop ਇਸ ਲਈ lighten ਨੂੰ ਆਪਣੇ ਬੱਤੀ-ਬਿਟ ਮੋਡ ਵਿੱਚ ਪੇਸ਼ ਕਰਦਾ ਹੈ, ਜਿੱਥੇ ਇਸ ਐਟਲਸ ਦਾ ਵੱਡਾ ਹਿੱਸਾ ਨਹੀਂ ਜਾ ਸਕਦਾ।', 'ਅਗਲਾ ਐਪੀਸੋਡ ਚਮਕਾਉਣਾ ਰੱਖਦਾ ਹੈ ਪਰ ਫੈਸਲੇ ਨੂੰ ਅੰਕਗਣਿਤ ਨਾਲ ਵਟਾਉਂਦਾ ਹੈ: ਇੱਕ ਭਾਗ ਜੋ ਤਸਵੀਰ ਨੂੰ ਚਿੱਟੇ ਨਾਲ ਠੋਕ ਸਕਦਾ ਹੈ।', 'Color dodge।']]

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
        with open(os.path.join(SUBS, f"lighten.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "lighten.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Larger Number Wins', 2: 'A Maximum, Three Times Over', 3: 'The Black That Never Wins', 4: 'The Same Verdict in Any Encoding'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Dissolve? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 30, 2026) — native-speaker review recommended before publishing.",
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
