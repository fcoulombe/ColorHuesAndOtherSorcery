"""Subtitles for the Darken episode — What is Darken?

Created Dec 30, 2026, with the episode (Ep135 of the 172-episode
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

Outputs: subtitles/darken.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/darken.en.studio.srt (English, pre-shifted by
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


# Darken (Ep135) subtitle translations — sentence-aligned
# to the English beats (6/6/4/6). Machine drafts for owner review.
FR = [["Darken est la fonction la plus simple de cet atlas — plus simple que Dissolve, parce qu'il n'y a aucune pièce à lancer.", "Pour chaque pixel, dans chaque canal, elle conserve le plus petit des deux nombres : celui de l'arrière-plan ou celui du calque supérieur.", "C'est tout le mode.", "Rien n'est moyenné, rien n'est mis à l'échelle.", "Si le calque supérieur est plus sombre, il paraît; là où l'arrière-plan est plus sombre, il reste.", 'Le résultat est une image assemblée à partir de la matière la plus sombre disponible, un canal à la fois.'], ["Trois canaux signifient trois verdicts séparés, et ils n'ont pas à s'accorder.", 'Posez un rouge chaud — fort en rouge, faible en vert et en bleu — sur un cyan froid, son miroir.', "Canal par canal, le minimum choisit la valeur basse de chaque canal, et le résultat est un gris foncé qui n'existe dans aucun des deux calques.", "Darken peut inventer une couleur, pourvu qu'elle soit plus sombre : le résultat ne dépasse jamais aucune des deux entrées dans aucun canal, donc il ne peut qu'assombrir ou rester égal.", "Et il possède la première vraie couleur neutre de l'atlas : le blanc.", "Un calque supérieur blanc perd toutes les comparaisons, et l'arrière-plan traverse intact."], ['Un minimum est un videur avec une seule règle, et les éditeurs le mettent à un travail simple.', "Peignez un calque sombre sur une photographie et seules les parties plus sombres que la photographie atterrissent : un fond blanc dans le calque supérieur ne gagne tout simplement jamais, donc le trait sombre tombe sur l'image avec son papier déjà disparu.", "C'est la carrière quotidienne de Darken — signatures, croquis et tampons composés sans masque; des marques sombres pressées dans des ciels lumineux.", "Photoshop le classe comme l'éponyme de son groupe d'assombrissement, et le web l'a aussi : mix-blend-mode, darken, dans le CSS de chaque navigateur."], ['Darken est aussi le rare mode dont le verdict ne peut être changé par aucun encodage.', "Un minimum demande seulement quel nombre est le plus petit, et chaque courbe de transfert honnête — gamma, log, P Q — préserve l'ordre de deux nombres.", 'Donc le même canal gagne en lumière linéaire que dans les valeurs encodées : la valeur du gagnant diffère, le verdict non.', "En H D R, le minimum n'a besoin ni de plafond ni de serrage — de deux valeurs, l'une est plus petite, à toute échelle — et Photoshop offre donc Darken dans son mode trente-deux bits, là où une grande partie de cet atlas ne peut pas aller.", "L'épisode suivant garde l'assombrissement mais échange le verdict contre de l'arithmétique : une division qui peut claquer une image dans le noir.", 'Color Burn.']]
ES = [['Darken es la función más simple de este atlas — más simple que Dissolve, porque no hay moneda.', 'Para cada píxel, en cada canal, conserva el menor de los dos números: el del fondo o el de la capa superior.', 'Eso es todo el modo.', 'Nada se promedia, nada se escala.', 'Si la capa superior es más oscura, se ve; donde el fondo es más oscuro, el fondo se queda.', 'El resultado es una imagen ensamblada con el material más oscuro disponible, un canal a la vez.'], ['Tres canales significan tres veredictos separados, y no tienen por qué coincidir.', 'Coloca un rojo cálido — alto en rojo, bajo en verde y azul — sobre un cian frío, su espejo.', 'Canal por canal, el mínimo elige el valor bajo de cada canal, y el resultado es un gris oscuro que no existe en ninguna de las dos capas.', 'Darken puede inventar un color, siempre que sea más oscuro: el resultado nunca supera a ninguna de las dos entradas en ningún canal, así que solo puede oscurecer o mantenerse.', 'Y tiene el primer color neutro verdadero del atlas: el blanco.', 'Una capa superior blanca pierde todas las comparaciones, y el fondo pasa intacto.'], ['Un mínimo es un portero con una sola regla, y los editores lo ponen a trabajar en tareas sencillas.', 'Pinta una capa oscura sobre una fotografía y solo aterrizan las partes más oscuras que la fotografía: un fondo blanco en la capa superior simplemente nunca gana, así que el trazo oscuro cae sobre la imagen con su papel ya desaparecido.', 'Esa es la carrera cotidiana de Darken — firmas, bocetos y sellos compuestos sin máscara; marcas oscuras presionadas en cielos brillantes.', 'Photoshop lo archiva como el nombre de su grupo de oscurecimiento, y la web también lo tiene: mix-blend-mode, darken, en el CSS de cada navegador.'], ['Darken también es el raro modo cuyo veredicto ningún cifrado puede cambiar.', 'Un mínimo solo pregunta qué número es menor, y cada curva de transferencia honesta — gamma, log, P Q — preserva el orden de dos números.', 'Así que el mismo canal gana en luz lineal que en valores codificados: el valor del ganador difiere, el veredicto no.', 'En H D R el mínimo no necesita techo ni límite — de dos valores, uno es menor, en cualquier rango — y Photoshop, en consecuencia, ofrece Darken en su modo de treinta y dos bits, adonde gran parte de este atlas no puede ir.', 'El próximo episodio mantiene el oscurecimiento pero cambia el veredicto por aritmética: una división que puede estrellar una imagen contra el negro.', 'Color Burn.']]
IT = [["Darken è la funzione più semplice di questo atlante — più semplice di Dissolve, perché non c'è nessuna moneta.", 'Per ogni pixel, in ogni canale, conserva il minore dei due numeri: quello dello sfondo o quello del livello superiore.', 'È tutto il modo.', 'Niente viene mediato, niente viene scalato.', 'Se il livello superiore è più scuro, si vede; dove lo sfondo è più scuro, lo sfondo resta.', "Il risultato è un'immagine assemblata con il materiale più scuro disponibile, un canale alla volta."], ['Tre canali significano tre verdetti separati, e non devono per forza concordare.', 'Stendi un rosso caldo — alto nel rosso, basso nel verde e nel blu — su un ciano freddo, il suo specchio.', 'Canale per canale, il minimo sceglie il valore basso di ogni canale, e il risultato è un grigio scuro che non esiste in nessuno dei due livelli.', 'Darken può inventare un colore, purché più scuro: il risultato non supera mai nessuno dei due input in nessun canale, quindi può solo scurire o restare uguale.', "E ha il primo vero colore neutro dell'atlante: il bianco.", 'Un livello superiore bianco perde ogni confronto, e lo sfondo passa intatto.'], ['Un minimo è un buttafuori con una sola regola, e gli editor lo mettono al lavoro su compiti semplici.', "Dipingi un livello scuro su una fotografia e atterrano solo le parti più scure della fotografia: uno sfondo bianco nel livello superiore semplicemente non vince mai, quindi il tratto scuro cade sull'immagine con la sua carta già sparita.", 'È la carriera quotidiana di Darken — firme, schizzi e timbri composti senza maschera; segni scuri pressati in cieli luminosi.', "Photoshop lo archivia come il nome del suo gruppo di scurimento, e anche il web ce l'ha: mix-blend-mode, darken, nel CSS di ogni browser."], ['Darken è anche il raro modo il cui verdetto nessuna codifica può cambiare.', "Un minimo chiede solo quale numero sia più piccolo, e ogni curva di trasferimento onesta — gamma, log, P Q — preserva l'ordine di due numeri.", 'Quindi lo stesso canale vince nella luce lineare come nei valori codificati: il valore del vincitore cambia, il verdetto no.', 'In H D R il minimo non ha bisogno di soffitto né di serraggio — di due valori, uno è più piccolo, a qualsiasi intervallo — e Photoshop offre quindi Darken nella sua modalità a trentadue bit, dove gran parte di questo atlante non può andare.', "Il prossimo episodio mantiene lo scurimento ma scambia il verdetto con l'aritmetica: una divisione che può sbattere un'immagine nel nero.", 'Color Burn.']]
PT_BR = [['Darken é a função mais simples deste atlas — mais simples que Dissolve, porque não há moeda.', 'Para cada pixel, em cada canal, ele mantém o menor dos dois números: o do fundo ou o da camada superior.', 'Isso é todo o modo.', 'Nada é calculado em média, nada é escalado.', 'Se a camada superior é mais escura, ela aparece; onde o fundo é mais escuro, o fundo fica.', 'O resultado é uma imagem montada com o material mais escuro disponível, um canal de cada vez.'], ['Três canais significam três vereditos separados, e eles não precisam concordar.', 'Coloque um vermelho quente — alto no vermelho, baixo no verde e no azul — sobre um ciano frio, seu espelho.', 'Canal por canal, o mínimo escolhe o valor baixo de cada canal, e o resultado é um cinza escuro que não existe em nenhuma das duas camadas.', 'Darken pode inventar uma cor, desde que seja mais escura: o resultado nunca excede nenhuma das duas entradas em nenhum canal, então só pode escurecer ou manter.', 'E ele tem a primeira cor neutra verdadeira do atlas: o branco.', 'Uma camada superior branca perde todas as comparações, e o fundo passa intocado.'], ['Um mínimo é um segurança com uma única regra, e os editores o colocam em trabalho simples.', 'Pinte uma camada escura sobre uma fotografia e só pousam as partes mais escuras que a fotografia: um fundo branco na camada superior simplesmente nunca vence, então o traço escuro cai sobre a imagem com seu papel já desaparecido.', 'Essa é a carreira cotidiana de Darken — assinaturas, esboços e carimbos compostos sem máscara; marcas escuras pressionadas em céus brilhantes.', 'O Photoshop o arquiva como o nome do seu grupo de escurecimento, e a web também o tem: mix-blend-mode, darken, no CSS de cada navegador.'], ['Darken também é o raro modo cujo veredito nenhuma codificação pode mudar.', 'Um mínimo só pergunta qual número é menor, e cada curva de transferência honesta — gama, log, P Q — preserva a ordem de dois números.', 'Então o mesmo canal vence na luz linear e nos valores codificados: o valor do vencedor difere, o veredito não.', 'Em H D R, o mínimo não precisa de teto nem de grampo — de dois valores, um é menor, em qualquer faixa — e o Photoshop, portanto, oferece Darken em seu modo de trinta e dois bits, onde grande parte deste atlas não pode ir.', 'O próximo episódio mantém o escurecimento, mas troca o veredito por aritmética: uma divisão que pode bater uma imagem no preto.', 'Color Burn.']]
PT_PT = [['Darken é a função mais simples deste atlas — mais simples do que Dissolve, porque não há moeda nenhuma.', 'Para cada píxel, em cada canal, fica com o menor dos dois números: o do fundo ou o da camada de cima.', 'É esse o modo inteiro.', 'Não se faz média de nada, não se escala nada.', 'Se a camada de cima for mais escura, é ela que se vê; onde o fundo for mais escuro, o fundo permanece.', 'O resultado é uma imagem montada a partir do material mais escuro que houver, um canal de cada vez.'], ['Três canais significam três veredictos separados, e não têm de estar de acordo.', 'Ponha um vermelho quente — alto no vermelho, baixo no verde e no azul — sobre um ciano frio, o seu espelho.', 'Canal a canal, o mínimo escolhe o valor baixo de cada canal, e o resultado é um cinzento escuro que não existe em nenhuma das duas camadas.', 'Darken pode inventar uma cor, desde que seja mais escura: o resultado nunca ultrapassa nenhuma das entradas em canal algum, portanto só pode escurecer ou ficar igual.', 'E tem a primeira cor verdadeiramente neutra do atlas: o branco.', 'Uma camada de cima branca perde todas as comparações, e o fundo atravessa intacto.'], ['Um mínimo é um porteiro com uma única regra, e os editores põem-no a fazer trabalho simples.', 'Pinte uma camada escura sobre uma fotografia e só aterram as partes mais escuras do que a fotografia: um fundo branco na camada de cima simplesmente nunca ganha, e o traço escuro cai sobre a imagem já sem o seu papel.', 'É essa a carreira quotidiana de Darken — assinaturas, esboços e carimbos compostos sem máscara; marcas escuras premidas em céus luminosos.', 'O Photoshop arquiva-o como o nome do seu grupo de escurecimento, e a web também o tem: mix-blend-mode, darken, no CSS de qualquer navegador.'], ['Darken é também o raro modo cujo veredito nenhuma codificação consegue mudar.', 'Um mínimo só pergunta qual dos números é mais pequeno, e cada curva de transferência honesta — gama, log, P Q — preserva a ordem de dois números.', 'Por isso, o mesmo canal ganha na luz linear e nos valores codificados: o valor do vencedor difere, o veredito não.', 'Em H D R, o mínimo não precisa de tecto nem de aperto — de dois valores, um é mais pequeno, em qualquer gama — e o Photoshop oferece assim Darken no seu modo de trinta e dois bits, onde grande parte deste atlas não pode ir.', 'O episódio seguinte mantém o escurecimento mas troca o veredito pela aritmética: uma divisão que pode atirar uma imagem para o preto.', 'Color Burn.']]
ZH = [['变暗是这个图集里最简单的函数——比溶解还简单,因为没有硬币。', '对每个像素、每个通道,它保留两个数字中较小的那个:背景的,或者顶层的。', '这就是这个模式的全部。', '不取平均,不做缩放。', '顶层更暗,它就显现;背景更暗,背景就保留。', '结果是一幅由所能提供的最暗材料拼成的画面,一次一个通道。'], ['三个通道意味着三个独立的判定,而它们不必一致。', '把一种暖红色——红色高、绿色和蓝色低——放在一种冷青色上面,后者是它的镜像。', '逐个通道,最小值从每个通道中取低值,结果是一种深灰色,它在两个图层中都不存在。', '变暗能发明一种颜色,只要它是更暗的:结果在任何通道中都不会超过任一输入,所以它只能变暗或保持不变。', '它还有这个图集的第一个真正的中性色:白色。', '白色的顶层输掉每一次比较,背景原封不动地穿过。'], ['最小值是个只有一条规矩的门卫,而编辑们让它干朴素的活。', '在照片上涂一个暗色图层,只有比照片更暗的部分会落下:顶层中的白色背景根本赢不了,所以深色的线条落在画面上时,它的纸已经不见了。', '这就是变暗的日常职业——签名、草图和印章无需蒙版就能合成;深色的标记压进明亮的天空。', 'Photoshop 把它列为其变暗组的同名模式,网络上也有它:每个浏览器的 CSS 里都有 mix-blend-mode: darken。'], ['变暗也是少数判定不因任何编码而改变的模式。', '最小值只问哪个数字更小,而每条诚实的传递曲线——伽马、对数、P Q——都保持两个数字的顺序。', '所以同一个通道在线性光和编码值中都获胜:获胜者的数值不同,判定不变。', '在 H D R 中,最小值不需要上限,也不需要钳制——两个值中总有一个更小,在任何范围内——因此 Photoshop 在其三十二位模式中提供变暗,而这个图集的大部分模式都去不了那里。', '下一集保留变暗,但把判定换成算术:一种能把画面砸进黑色的除法。', '颜色加深。']]
PA = [['ਡਾਰਕਨ ਇਸ ਐਟਲਸ ਦਾ ਸਭ ਤੋਂ ਸੌਖਾ ਫੰਕਸ਼ਨ ਹੈ — ਡਿਜ਼ੌਲਵ ਤੋਂ ਵੀ ਸੌਖਾ, ਕਿਉਂਕਿ ਕੋਈ ਸਿੱਕਾ ਨਹੀਂ ਹੈ।', 'ਹਰ ਪਿਕਸਲ ਲਈ, ਹਰ ਚੈਨਲ ਵਿੱਚ, ਇਹ ਦੋਵਾਂ ਸੰਖਿਆਵਾਂ ਵਿੱਚੋਂ ਛੋਟੀ ਰੱਖਦਾ ਹੈ: ਬੈਕਡ੍ਰੌਪ ਦੀ, ਜਾਂ ਉੱਪਰਲੀ ਪਰਤ ਦੀ।', 'ਬੱਸ ਇਹੀ ਸਾਰਾ ਮੋਡ ਹੈ।', 'ਕੁਝ ਵੀ ਔਸਤ ਨਹੀਂ ਕੀਤਾ ਜਾਂਦਾ, ਕੁਝ ਵੀ ਸਕੇਲ ਨਹੀਂ ਕੀਤਾ ਜਾਂਦਾ।', 'ਜੇ ਉੱਪਰਲੀ ਪਰਤ ਗੂੜ੍ਹੀ ਹੈ, ਉਹ ਦਿਸਦੀ ਹੈ; ਜਿੱਥੇ ਬੈਕਡ੍ਰੌਪ ਗੂੜ੍ਹਾ ਹੈ, ਬੈਕਡ੍ਰੌਪ ਰਹਿੰਦਾ ਹੈ।', 'ਨਤੀਜਾ ਇੱਕ ਤਸਵੀਰ ਹੈ ਜੋ ਉਪਲਬਧ ਸਭ ਤੋਂ ਗੂੜ੍ਹੀ ਸਮੱਗਰੀ ਤੋਂ ਬਣੀ ਹੈ, ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਚੈਨਲ।'], ['ਤਿੰਨ ਚੈਨਲਾਂ ਦਾ ਮਤਲਬ ਹੈ ਤਿੰਨ ਵੱਖਰੇ ਫੈਸਲੇ, ਅਤੇ ਉਨ੍ਹਾਂ ਦਾ ਸਹਿਮਤ ਹੋਣਾ ਜ਼ਰੂਰੀ ਨਹੀਂ।', 'ਇੱਕ ਗਰਮ ਲਾਲ — ਲਾਲ ਵਿੱਚ ਉੱਚਾ, ਹਰੇ ਅਤੇ ਨੀਲੇ ਵਿੱਚ ਨੀਵਾਂ — ਇੱਕ ਠੰਢੇ ਸਾਇਨ ਉੱਤੇ ਰੱਖੋ, ਉਸ ਦਾ ਸ਼ੀਸ਼ਾ।', 'ਚੈਨਲ ਦਰ ਚੈਨਲ, ਘੱਟੋ-ਘੱਟ ਹਰ ਚੈਨਲ ਤੋਂ ਨੀਵਾਂ ਮੁੱਲ ਚੁਣਦਾ ਹੈ, ਅਤੇ ਨਤੀਜਾ ਇੱਕ ਗੂੜ੍ਹਾ ਸਲੇਟੀ ਹੈ ਜੋ ਕਿਸੇ ਵੀ ਪਰਤ ਵਿੱਚ ਮੌਜੂਦ ਨਹੀਂ।', 'ਡਾਰਕਨ ਇੱਕ ਰੰਗ ਕੱਢ ਸਕਦਾ ਹੈ, ਬਸ਼ਰਤੇ ਉਹ ਗੂੜ੍ਹਾ ਹੋਵੇ: ਨਤੀਜਾ ਕਿਸੇ ਵੀ ਚੈਨਲ ਵਿੱਚ ਕਿਸੇ ਵੀ ਇਨਪੁਟ ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੁੰਦਾ, ਇਸ ਲਈ ਇਹ ਸਿਰਫ਼ ਗੂੜ੍ਹਾ ਕਰ ਸਕਦਾ ਹੈ ਜਾਂ ਉਵੇਂ ਰਹਿ ਸਕਦਾ ਹੈ।', 'ਅਤੇ ਇਸ ਕੋਲ ਐਟਲਸ ਦਾ ਪਹਿਲਾ ਸੱਚਾ ਨਿਰਪੱਖ ਰੰਗ ਹੈ: ਚਿੱਟਾ।', 'ਇੱਕ ਚਿੱਟੀ ਉੱਪਰਲੀ ਪਰਤ ਹਰ ਤੁਲਨਾ ਹਾਰਦੀ ਹੈ, ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਬਿਨਾਂ ਛੂਹੇ ਲੰਘ ਜਾਂਦਾ ਹੈ।'], ['ਘੱਟੋ-ਘੱਟ ਇੱਕ ਨਿਯਮ ਵਾਲਾ ਦਰਬਾਨ ਹੈ, ਅਤੇ ਸੰਪਾਦਕ ਇਸ ਨੂੰ ਸਾਦੇ ਕੰਮ ਵਿੱਚ ਲਾਉਂਦੇ ਹਨ।', 'ਇੱਕ ਫੋਟੋ ਉੱਤੇ ਗੂੜ੍ਹੀ ਪਰਤ ਪੇਂਟ ਕਰੋ ਅਤੇ ਸਿਰਫ਼ ਉਹ ਹਿੱਸੇ ਉਤਰਦੇ ਹਨ ਜੋ ਫੋਟੋ ਤੋਂ ਗੂੜ੍ਹੇ ਹਨ: ਉੱਪਰਲੀ ਪਰਤ ਵਿੱਚ ਚਿੱਟਾ ਪਿਛੋਕੜ ਸਿਰਫ਼ ਕਦੇ ਜਿੱਤਦਾ ਹੀ ਨਹੀਂ, ਇਸ ਲਈ ਗੂੜ੍ਹੀ ਲਕੀਰ ਤਸਵੀਰ ਉੱਤੇ ਆਪਣੇ ਕਾਗਜ਼ ਦੇ ਪਹਿਲਾਂ ਹੀ ਗਾਇਬ ਹੋਣ ਨਾਲ ਡਿੱਗਦੀ ਹੈ।', 'ਇਹੀ ਡਾਰਕਨ ਦਾ ਰੋਜ਼ਾਨਾ ਕੈਰੀਅਰ ਹੈ — ਦਸਤਖਤ, ਸਕੈਚ ਅਤੇ ਮੋਹਰਾਂ ਬਿਨਾਂ ਮਾਸਕ ਦੇ ਕੰਪੋਜ਼ਿਟ ਕੀਤੀਆਂ; ਗੂੜ੍ਹੇ ਨਿਸ਼ਾਨ ਚਮਕਦਾਰ ਅਸਮਾਨਾਂ ਵਿੱਚ ਦਬਾਏ ਗਏ।', 'ਫੋਟੋਸ਼ਾਪ ਇਸ ਨੂੰ ਆਪਣੇ ਡਾਰਕਨ ਗਰੁੱਪ ਦੇ ਨਾਮ ਵਜੋਂ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਵੈੱਬ ਕੋਲ ਵੀ ਇਹ ਹੈ: ਹਰ ਬ੍ਰਾਊਜ਼ਰ ਦੇ CSS ਵਿੱਚ mix-blend-mode, darken।'], ['ਡਾਰਕਨ ਉਹ ਦੁਰਲੱਭ ਮੋਡ ਵੀ ਹੈ ਜਿਸ ਦਾ ਫੈਸਲਾ ਕੋਈ ਏਨਕੋਡਿੰਗ ਨਹੀਂ ਬਦਲ ਸਕਦੀ।', 'ਘੱਟੋ-ਘੱਟ ਸਿਰਫ਼ ਪੁੱਛਦਾ ਹੈ ਕਿ ਕਿਹੜੀ ਸੰਖਿਆ ਛੋਟੀ ਹੈ, ਅਤੇ ਹਰ ਇਮਾਨਦਾਰ ਟ੍ਰਾਂਸਫਰ ਕਰਵ — ਗਾਮਾ, ਲੌਗ, P Q — ਦੋ ਸੰਖਿਆਵਾਂ ਦਾ ਕ੍ਰਮ ਬਰਕਰਾਰ ਰੱਖਦੀ ਹੈ।', 'ਇਸ ਲਈ ਉਹੀ ਚੈਨਲ ਲੀਨੀਅਰ ਰੌਸ਼ਨੀ ਵਿੱਚ ਜਿੱਤਦਾ ਹੈ ਜਿਵੇਂ ਏਨਕੋਡ ਕੀਤੇ ਮੁੱਲਾਂ ਵਿੱਚ: ਜੇਤੂ ਦਾ ਮੁੱਲ ਵੱਖਰਾ ਹੁੰਦਾ ਹੈ, ਫੈਸਲਾ ਨਹੀਂ।', 'H D R ਵਿੱਚ ਘੱਟੋ-ਘੱਟ ਨੂੰ ਨਾ ਛੱਤ ਚਾਹੀਦੀ ਹੈ ਨਾ ਕਲੈਂਪ — ਦੋ ਮੁੱਲਾਂ ਵਿੱਚੋਂ ਇੱਕ ਛੋਟਾ ਹੁੰਦਾ ਹੈ, ਕਿਸੇ ਵੀ ਰੇਂਜ ਵਿੱਚ — ਅਤੇ ਫੋਟੋਸ਼ਾਪ ਇਸੇ ਲਈ ਆਪਣੇ ਬੱਤੀ-ਬਿੱਟ ਮੋਡ ਵਿੱਚ ਡਾਰਕਨ ਪੇਸ਼ ਕਰਦਾ ਹੈ, ਜਿੱਥੇ ਇਸ ਐਟਲਸ ਦਾ ਬਹੁਤਾ ਹਿੱਸਾ ਨਹੀਂ ਜਾ ਸਕਦਾ।', 'ਅਗਲਾ ਐਪੀਸੋਡ ਗੂੜ੍ਹਾਪਣ ਰੱਖਦਾ ਹੈ ਪਰ ਫੈਸਲੇ ਨੂੰ ਅੰਕਗਣਿਤ ਨਾਲ ਬਦਲਦਾ ਹੈ: ਇੱਕ ਭਾਗ ਜੋ ਤਸਵੀਰ ਨੂੰ ਕਾਲੇ ਵਿੱਚ ਸੁੱਟ ਸਕਦੀ ਹੈ।', 'ਕਲਰ ਬਰਨ।']]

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
        with open(os.path.join(SUBS, f"darken.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "darken.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Smaller Number Wins', 2: 'A Minimum, Three Times Over', 3: 'The Background That Loses', 4: 'A Verdict No Encoding Can Change'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Darken? ({NAMES[lang]})",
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
