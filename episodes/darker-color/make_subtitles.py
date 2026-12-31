"""Subtitles for the Darker Color episode — What is Darker Color?

Created Dec 30, 2026, with the episode (Ep138 of the 172-episode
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

Outputs: subtitles/darker-color.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/darker-color.en.studio.srt (English, pre-shifted by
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


# Darker Color (Ep138) subtitle translations — sentence-aligned
# to the English beats (5/5/6/7). Machine drafts for owner review.
FR = [["Il y a trois épisodes, Darken jugeait un pixel un canal à la fois — et pouvait rendre un gris qui n'existait dans aucun des deux calques.", 'Darker Color est le même instinct avec la discipline opposée.', 'Il refuse de juger les canaux séparément.', "Chaque couleur est pesée entière — un nombre pour l'arrière-plan, un pour le calque supérieur — et la couleur la plus sombre gagne carrément, ses trois canaux ensemble.", "Le résultat n'est jamais un mélange, et jamais une nouvelle couleur : c'est l'une des deux couleurs de départ, gardée intacte."], ['La pesée, dans la propre définition de Photoshop, est un total : les trois valeurs de canal de chaque couleur, additionnées.', 'Le total le plus bas prend le pixel.', "Un bleu profond — presque rien en rouge et en vert, un déluge en bleu — peut l'emporter sur un gris chaud dont chaque canal est moyen, si la somme du gris est plus élevée.", "Et parce que le gagnant garde ses trois canaux, il peut gagner tout en étant la couleur la plus claire dans l'un d'eux : le bleu qui prend le pixel peut porter plus de bleu que le gris qu'il a remplacé.", "Plus sombre, pour ce mode, est une propriété de la couleur entière — jamais d'un seul canal."], ['La couleur neutre survit au changement de discipline.', "Le blanc, portant le total maximum de trois, perd contre chaque arrière-plan qu'il couvre, donc un calque supérieur blanc ne change rien — et le noir, avec un total de zéro, gagne contre tout.", 'À quoi sert le mode découle de cette discipline.', "Là où Darken compose le matériau sombre canal par canal et peut décaler sa teinte, Darker Color transplante des couleurs entières : la version la plus sombre d'un sujet, avec ses relations de couleur intactes, parce que rien en elle n'a été recalculé.", 'Photoshop le classe directement sous Darken, comme le frère strict.', 'La liste de fusion du web ne le contient pas du tout.'], ["Voici le coût de juger des ensembles : le verdict dépend d'où vous vous tenez.", 'Un minimum survit à tout encodage — le canal le plus petit est le plus petit en gamma ou en lumière linéaire pareillement.', 'Un total, non.', 'Encodez les deux couleurs, et leurs sommes peuvent échanger leurs places, parce que la courbe de transfert étire les canaux clairs de chaque couleur par un facteur différent.', "Donc Darker Color peut choisir un gagnant dans l'espace encodé d'un éditeur, et l'autre dans un pipeline linéaire, à partir des deux mêmes couleurs.", "Il ne demande aucune marge, et ne crée aucune valeur, donc la gamme H D R ne le brise pas; l'espace dans lequel il est calculé le décide discrètement à la place.", "Ensuite, l'étagère miroir : les mêmes verdicts courent vers la lumière, en commençant par Lighten."]]
ES = [['Hace tres episodios, Darken juzgaba un píxel un canal a la vez — y podía devolver un gris que no existía en ninguna de las dos capas.', 'Darker Color es el mismo instinto con la disciplina opuesta.', 'Se niega a juzgar los canales por separado.', 'Cada color se pesa entero — un número para el fondo, uno para la capa superior — y el color más oscuro gana por completo, sus tres canales juntos.', 'El resultado nunca es una mezcla, y nunca un color nuevo: es uno de los dos colores con los que empezaste, mantenido intacto.'], ['El pesaje, en la propia definición de Photoshop, es un total: los tres valores de canal de cada color, sumados.', 'El total menor se queda con el píxel.', 'Un azul profundo — casi nada en rojo y verde, un diluvio en azul — puede superar a un gris cálido cuyo cada canal es mediano, si la suma del gris es mayor.', 'Y porque el ganador conserva sus tres canales, puede ganar siendo el color más claro en uno de ellos: el azul que toma el píxel puede llevar más azul que el gris que reemplazó.', 'Más oscuro, para este modo, es una propiedad del color entero — nunca de un solo canal.'], ['El color neutro sobrevive al cambio de disciplina.', 'El blanco, con el total máximo de tres, pierde contra cada fondo que cubre, así que una capa superior blanca no cambia nada — y el negro, con un total de cero, gana contra todo.', 'Para qué sirve el modo se sigue de esa disciplina.', 'Donde Darken compone el material oscuro canal por canal y puede desplazar su tono, Darker Color trasplanta colores enteros: la versión más oscura de un sujeto, con sus relaciones de color intactas, porque nada en ella fue recalculado.', 'Photoshop lo archiva directamente bajo Darken, como el hermano estricto.', 'La lista de fusión de la web no lo contiene en absoluto.'], ['Aquí está el costo de juzgar conjuntos: el veredicto depende de dónde te pares.', 'Un mínimo sobrevive a cualquier codificación — el canal menor es menor en gamma o en luz lineal por igual.', 'Un total, no.', 'Codifica los dos colores, y sus sumas pueden intercambiar lugares, porque la curva de transferencia estira los canales brillantes de cada color por un factor diferente.', 'Así que Darker Color puede elegir un ganador en el espacio codificado de un editor, y el otro en un pipeline lineal, a partir de los dos mismos colores.', 'No pide margen, y no crea valores, así que el rango H D R no lo rompe; el espacio en que se calcula lo decide en silencio en su lugar.', 'A continuación, el estante espejo: los mismos veredictos corren hacia la luz, comenzando con Lighten.']]
IT = [['Tre episodi fa, Darken giudicava un pixel un canale alla volta — e poteva restituire un grigio che non esisteva in nessuno dei due livelli.', 'Darker Color è lo stesso istinto con la disciplina opposta.', 'Si rifiuta di giudicare i canali separatamente.', 'Ogni colore è pesato intero — un numero per lo sfondo, uno per il livello superiore — e il colore più scuro vince del tutto, i suoi tre canali insieme.', 'Il risultato non è mai una miscela, e mai un colore nuovo: è uno dei due colori di partenza, mantenuto intatto.'], ['La pesatura, nella definizione stessa di Photoshop, è un totale: i tre valori di canale di ogni colore, sommati insieme.', 'Il totale più basso prende il pixel.', 'Un blu profondo — quasi niente nel rosso e nel verde, un diluvio nel blu — può superare un grigio caldo il cui ogni canale è mediocre, se la somma del grigio è più alta.', 'E poiché il vincitore mantiene tutti e tre i suoi canali, può vincere pur essendo il colore più chiaro in uno di essi: il blu che prende il pixel può portare più blu del grigio che ha sostituito.', "Più scuro, per questo modo, è una proprietà dell'intero colore — mai di un singolo canale."], ['Il colore neutro sopravvive al cambio di disciplina.', 'Il bianco, con il totale massimo di tre, perde contro ogni sfondo che copre, quindi un livello superiore bianco non cambia niente — e il nero, con un totale di zero, vince contro tutto.', 'A cosa serve il modo segue da quella disciplina.', 'Dove Darken compone il materiale scuro canale per canale e può spostare la sua tinta, Darker Color trapianta colori interi: la versione più scura di un soggetto, con le sue relazioni di colore intatte, perché niente in essa è stato ricalcolato.', 'Photoshop lo archivia direttamente sotto Darken, come il fratello rigoroso.', 'La lista di fusione del web non lo contiene affatto.'], ['Ecco il costo di giudicare gli interi: il verdetto dipende da dove ti trovi.', 'Un minimo sopravvive a qualsiasi codifica — il canale più piccolo è più piccolo in gamma o in luce lineare allo stesso modo.', 'Un totale, no.', 'Codifica i due colori, e le loro somme possono scambiarsi di posto, perché la curva di trasferimento allunga i canali luminosi di ogni colore per un fattore diverso.', "Quindi Darker Color può scegliere un vincitore nello spazio codificato di un editor, e l'altro in una pipeline lineare, a partire dagli stessi due colori.", "Non chiede margine, e non crea valori, quindi l'intervallo H D R non lo rompe; lo spazio in cui è calcolato lo decide in silenzio al suo posto.", 'Poi, lo scaffale specchio: gli stessi verdetti corrono verso la luce, cominciando con Lighten.']]
PT_BR = [['Três episódios atrás, Darken julgava um pixel um canal de cada vez — e podia devolver um cinza que não existia em nenhuma das duas camadas.', 'Darker Color é o mesmo instinto com a disciplina oposta.', 'Ele se recusa a julgar os canais separadamente.', 'Cada cor é pesada inteira — um número para o fundo, um para a camada superior — e a cor mais escura vence por completo, seus três canais juntos.', 'O resultado nunca é uma mistura, e nunca uma cor nova: é uma das duas cores com as quais você começou, mantida intacta.'], ['A pesagem, na própria definição do Photoshop, é um total: os três valores de canal de cada cor, somados.', 'O total menor fica com o pixel.', 'Um azul profundo — quase nada em vermelho e verde, uma enxurrada em azul — pode superar um cinza quente cujo cada canal é mediano, se a soma do cinza for maior.', 'E porque o vencedor mantém seus três canais, ele pode vencer sendo a cor mais clara em um deles: o azul que fica com o pixel pode carregar mais azul do que o cinza que substituiu.', 'Mais escuro, para este modo, é uma propriedade da cor inteira — nunca de um único canal.'], ['A cor neutra sobrevive à mudança de disciplina.', 'O branco, carregando o total máximo de três, perde para cada fundo que cobre, então uma camada superior branca não muda nada — e o preto, com um total de zero, vence tudo.', 'Para que o modo serve decorre dessa disciplina.', 'Onde Darken compõe o material escuro canal por canal e pode deslocar seu tom, Darker Color transplanta cores inteiras: a versão mais escura de um sujeito, com suas relações de cor intactas, porque nada nela foi recalculado.', 'O Photoshop o arquiva diretamente sob Darken, como o irmão rigoroso.', 'A lista de mesclagem da web não o contém de forma alguma.'], ['Aqui está o custo de julgar inteiros: o veredito depende de onde você está.', 'Um mínimo sobrevive a qualquer codificação — o canal menor é menor em gama ou em luz linear igualmente.', 'Um total, não.', 'Codifique as duas cores, e suas somas podem trocar de lugar, porque a curva de transferência estica os canais brilhantes de cada cor por um fator diferente.', 'Então Darker Color pode escolher um vencedor no espaço codificado de um editor, e o outro em um pipeline linear, a partir das duas mesmas cores.', 'Ele não pede margem, e não cria valores, então a faixa H D R não o quebra; o espaço em que é calculado o decide silenciosamente em seu lugar.', 'A seguir, a prateleira espelho: os mesmos vereditos correm em direção à luz, começando com Lighten.']]
PT_PT = [['Há três episódios, Darken julgava um píxel um canal de cada vez — e podia devolver um cinzento que não existia em nenhuma das duas camadas.', 'Darker Color é o mesmo instinto com a disciplina oposta.', 'Recusa-se a julgar os canais em separado.', 'Cada cor é pesada inteira — um número para o fundo, um para a camada de cima — e a cor mais escura ganha por completo, os seus três canais juntos.', 'O resultado nunca é uma mistura, e nunca uma cor nova: é uma das duas cores com que se começou, mantida intacta.'], ['A pesagem, na própria definição do Photoshop, é um total: os três valores de canal de cada cor, somados.', 'O total mais baixo fica com o píxel.', 'Um azul fundo — quase nada em vermelho e verde, um dilúvio em azul — pode pesar mais do que um cinzento quente em que cada canal é mediano, se a soma do cinzento for maior.', 'E porque o vencedor fica com os seus três canais, pode ganhar sendo a cor mais clara num deles: o azul que fica com o píxel pode trazer mais azul do que o cinzento que substituiu.', 'Mais escuro, para este modo, é uma propriedade da cor inteira — nunca de um único canal.'], ['A cor neutra sobrevive à mudança de disciplina.', 'O branco, com o total máximo de três, perde contra cada fundo que cobre, por isso uma camada de cima branca não muda nada — e o preto, com um total de zero, ganha contra tudo.', 'Para que serve o modo decorre dessa disciplina.', 'Onde Darken compõe o material escuro canal a canal e pode deslocar a sua tonalidade, Darker Color transplanta cores inteiras: a versão mais escura de um assunto, com as suas relações de cor intactas, porque nada nela foi recalculado.', 'O Photoshop arquiva-o directamente debaixo de Darken, como o irmão rigoroso.', 'A lista de mistura da web não o contém de todo.'], ['Aqui está o custo de julgar inteiros: o veredito depende do sítio onde se está.', 'Um mínimo sobrevive a qualquer codificação — o canal mais pequeno é mais pequeno em gama ou em luz linear da mesma maneira.', 'Um total, não.', 'Codifique as duas cores, e as suas somas podem trocar de lugar, porque a curva de transferência estica os canais brilhantes de cada cor por um factor diferente.', 'Assim, Darker Color pode escolher um vencedor no espaço codificado de um editor, e o outro numa conduta linear, a partir das duas mesmas cores.', 'Não pede margem nenhuma, e não cria valores, por isso a gama H D R não o quebra; o espaço em que é calculado decide-o discretamente em seu lugar.', 'A seguir, a prateleira espelho: os mesmos vereditos correm em direcção à luz, a começar por Lighten.']]
ZH = [['三集之前,变暗逐个通道地评判像素——并能返回一种在两个图层中都不存在的灰色。', '较暗颜色是同样的本能,却有着相反的纪律。', '它拒绝分别评判通道。', '每种颜色被整体称量——背景一个数,顶层一个数——较暗的颜色直接获胜,它的三个通道一起。', '结果从来不是混合物,也从来不是新颜色:它是你开始时的两种颜色之一,保持完好。'], ['称量,按 Photoshop 自己的定义,是一个总和:每种颜色的三个通道值相加。', '总和较低者获得像素。', '一种深蓝色——红色和绿色几乎为零,蓝色泛滥——可以胜过一种每通道都中等的暖灰色,如果灰色的总和更高。', '而因为获胜者保留它的全部三个通道,它可以在其中一个通道上是更亮的颜色却依然获胜:获得像素的蓝色可能比它替换的灰色携带更多的蓝色。', '对这个模式而言,较暗是整个颜色的属性——从来不是任何单个通道的属性。'], ['中性色在纪律改变后依然存在。', '白色携带着最大总和三,输给它覆盖的每一个背景,所以白色的顶层什么都不改变——而黑色,总和为零,胜过一切。', '这个模式的用途源于那种纪律。', '变暗逐个通道地合成暗色材料并能改变其色调,而较暗颜色移植整个颜色:一个主体的最暗版本,其颜色关系完好无损,因为其中没有任何东西被重新计算。', 'Photoshop 把它直接归档在变暗之下,作为严格的兄弟。', '网络的混合列表根本不包含它。'], ['这就是评判整体的代价:判定取决于你站在哪里。', '最小值在任何编码下都能存活——较小的通道在伽马或线性光中都更小。', '总和则不然。', '对两种颜色进行编码,它们的和可以交换位置,因为传递曲线以不同的因子拉伸每种颜色的亮通道。', '所以较暗颜色可以在编辑器的编码空间中选出一个获胜者,在线性流程中选出另一个,来自完全相同的两种颜色。', '它不需要余量,也不创造数值,所以 H D R 范围不会破坏它;计算它的空间悄悄地替它做决定。', '接下来,镜像货架:同样的判定朝向光运行,从变亮开始。']]
PA = [['ਤਿੰਨ ਐਪੀਸੋਡ ਪਹਿਲਾਂ, ਡਾਰਕਨ ਇੱਕ ਪਿਕਸਲ ਨੂੰ ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਚੈਨਲ ਜੱਜਦਾ ਸੀ — ਅਤੇ ਇੱਕ ਸਲੇਟੀ ਵਾਪਸ ਕਰ ਸਕਦਾ ਸੀ ਜੋ ਕਿਸੇ ਵੀ ਪਰਤ ਵਿੱਚ ਮੌਜੂਦ ਨਹੀਂ ਸੀ।', 'ਡਾਰਕਰ ਕਲਰ ਉਹੀ ਸਹਿਜ ਹੈ, ਉਲਟੇ ਅਨੁਸ਼ਾਸਨ ਨਾਲ।', "ਇਹ ਚੈਨਲਾਂ ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਜੱਜਣ ਤੋਂ ਇਨਕਾਰ ਕਰਦਾ ਹੈ।", 'ਹਰ ਰੰਗ ਪੂਰਾ ਤੋਲਿਆ ਜਾਂਦਾ ਹੈ — ਬੈਕਡ੍ਰੌਪ ਲਈ ਇੱਕ ਸੰਖਿਆ, ਉੱਪਰਲੀ ਪਰਤ ਲਈ ਇੱਕ — ਅਤੇ ਗੂੜ੍ਹਾ ਰੰਗ ਸਿੱਧਾ ਜਿੱਤਦਾ ਹੈ, ਇਸ ਦੇ ਤਿੰਨੇ ਚੈਨਲ ਇਕੱਠੇ।', 'ਨਤੀਜਾ ਕਦੇ ਮਿਸ਼ਰਣ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਕਦੇ ਨਵਾਂ ਰੰਗ ਨਹੀਂ: ਇਹ ਉਨ੍ਹਾਂ ਦੋ ਰੰਗਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ ਜਿਨ੍ਹਾਂ ਨਾਲ ਤੁਸੀਂ ਸ਼ੁਰੂਆਤ ਕੀਤੀ ਸੀ, ਬਰਕਰਾਰ ਰੱਖਿਆ।'], ['ਤੋਲ, ਫੋਟੋਸ਼ਾਪ ਦੀ ਆਪਣੀ ਪਰਿਭਾਸ਼ਾ ਵਿੱਚ, ਇੱਕ ਕੁੱਲ ਹੈ: ਹਰ ਰੰਗ ਦੇ ਤਿੰਨ ਚੈਨਲ ਮੁੱਲ, ਇਕੱਠੇ ਜੋੜੇ ਗਏ।', 'ਘੱਟ ਕੁੱਲ ਪਿਕਸਲ ਲੈਂਦਾ ਹੈ।', 'ਇੱਕ ਡੂੰਘਾ ਨੀਲਾ — ਲਾਲ ਅਤੇ ਹਰੇ ਵਿੱਚ ਲਗਭਗ ਕੁਝ ਨਹੀਂ, ਨੀਲੇ ਵਿੱਚ ਹੜ੍ਹ — ਇੱਕ ਗਰਮ ਸਲੇਟੀ ਨੂੰ ਹਰਾ ਸਕਦਾ ਹੈ ਜਿਸ ਦਾ ਹਰ ਚੈਨਲ ਮੱਧਮ ਹੈ, ਜੇ ਸਲੇਟੀ ਦਾ ਜੋੜ ਵੱਧ ਹੋਵੇ।', 'ਅਤੇ ਕਿਉਂਕਿ ਜੇਤੂ ਆਪਣੇ ਤਿੰਨੇ ਚੈਨਲ ਰੱਖਦਾ ਹੈ, ਇਹ ਉਨ੍ਹਾਂ ਵਿੱਚੋਂ ਇੱਕ ਵਿੱਚ ਚਮਕਦਾਰ ਰੰਗ ਹੁੰਦਿਆਂ ਵੀ ਜਿੱਤ ਸਕਦਾ ਹੈ: ਪਿਕਸਲ ਲੈਣ ਵਾਲਾ ਨੀਲਾ ਉਸ ਸਲੇਟੀ ਨਾਲੋਂ ਵੱਧ ਨੀਲਾ ਲੈ ਸਕਦਾ ਹੈ ਜਿਸ ਨੂੰ ਇਸ ਨੇ ਬਦਲਿਆ।', 'ਗੂੜ੍ਹਾ, ਇਸ ਮੋਡ ਲਈ, ਸਾਰੇ ਰੰਗ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ — ਕਦੇ ਕਿਸੇ ਇੱਕ ਚੈਨਲ ਦੀ ਨਹੀਂ।'], ['ਨਿਰਪੱਖ ਰੰਗ ਅਨੁਸ਼ਾਸਨ ਦੀ ਤਬਦੀਲੀ ਤੋਂ ਬਚਦਾ ਹੈ।', 'ਚਿੱਟਾ, ਤਿੰਨ ਦੇ ਵੱਧ ਤੋਂ ਵੱਧ ਕੁੱਲ ਨਾਲ, ਹਰ ਬੈਕਡ੍ਰੌਪ ਤੋਂ ਹਾਰਦਾ ਹੈ ਜਿਸ ਨੂੰ ਇਹ ਢੱਕਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਚਿੱਟੀ ਉੱਪਰਲੀ ਪਰਤ ਕੁਝ ਨਹੀਂ ਬਦਲਦੀ — ਅਤੇ ਕਾਲਾ, ਜ਼ੀਰੋ ਦੇ ਕੁੱਲ ਨਾਲ, ਸਭ ਕੁਝ ਦੇ ਵਿਰੁੱਧ ਜਿੱਤਦਾ ਹੈ।', 'ਮੋਡ ਕਿਸ ਲਈ ਹੈ ਇਹ ਉਸ ਅਨੁਸ਼ਾਸਨ ਤੋਂ ਨਿਕਲਦਾ ਹੈ।', 'ਜਿੱਥੇ ਡਾਰਕਨ ਗੂੜ੍ਹੀ ਸਮੱਗਰੀ ਨੂੰ ਚੈਨਲ ਦਰ ਚੈਨਲ ਕੰਪੋਜ਼ਿਟ ਕਰਦਾ ਹੈ ਅਤੇ ਇਸ ਦੀ ਰੰਗਤ ਬਦਲ ਸਕਦਾ ਹੈ, ਡਾਰਕਰ ਕਲਰ ਪੂਰੇ ਰੰਗ ਟ੍ਰਾਂਸਪਲਾਂਟ ਕਰਦਾ ਹੈ: ਇੱਕ ਵਿਸ਼ੇ ਦਾ ਸਭ ਤੋਂ ਗੂੜ੍ਹਾ ਸੰਸਕਰਣ, ਇਸ ਦੇ ਰੰਗ ਸੰਬੰਧਾਂ ਨੂੰ ਬਿਨਾਂ ਛੂਹੇ, ਕਿਉਂਕਿ ਇਸ ਵਿੱਚ ਕੁਝ ਵੀ ਦੁਬਾਰਾ ਨਹੀਂ ਗਿਣਿਆ ਗਿਆ ਸੀ।', 'ਫੋਟੋਸ਼ਾਪ ਇਸ ਨੂੰ ਸਖਤ ਭਰਾ ਵਜੋਂ, ਸਿੱਧਾ ਡਾਰਕਨ ਦੇ ਹੇਠਾਂ ਰੱਖਦਾ ਹੈ।', 'ਵੈੱਬ ਦੀ ਬਲੈਂਡ ਸੂਚੀ ਇਸ ਨੂੰ ਬਿਲਕੁਲ ਨਹੀਂ ਰੱਖਦੀ।'], ['ਇਹ ਰਹੀ ਪੂਰਿਆਂ ਨੂੰ ਜੱਜਣ ਦੀ ਕੀਮਤ: ਫੈਸਲਾ ਇਸ ਗੱਲ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ ਕਿ ਤੁਸੀਂ ਕਿੱਥੇ ਖੜ੍ਹੇ ਹੋ।', 'ਘੱਟੋ-ਘੱਟ ਕਿਸੇ ਵੀ ਏਨਕੋਡਿੰਗ ਤੋਂ ਬਚਦਾ ਹੈ — ਛੋਟਾ ਚੈਨਲ ਗਾਮਾ ਵਿੱਚ ਜਾਂ ਲੀਨੀਅਰ ਰੌਸ਼ਨੀ ਵਿੱਚ ਇੱਕੋ ਜਿਹਾ ਛੋਟਾ ਹੁੰਦਾ ਹੈ।', 'ਕੁੱਲ ਨਹੀਂ ਬਚਦਾ।', 'ਦੋਵਾਂ ਰੰਗਾਂ ਨੂੰ ਏਨਕੋਡ ਕਰੋ, ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਜੋੜ ਥਾਵਾਂ ਬਦਲ ਸਕਦੇ ਹਨ, ਕਿਉਂਕਿ ਟ੍ਰਾਂਸਫਰ ਕਰਵ ਹਰ ਰੰਗ ਦੇ ਚਮਕਦਾਰ ਚੈਨਲਾਂ ਨੂੰ ਵੱਖਰੇ ਗੁਣਕ ਨਾਲ ਖਿੱਚਦੀ ਹੈ।', 'ਇਸ ਲਈ ਡਾਰਕਰ ਕਲਰ ਇੱਕ ਸੰਪਾਦਕ ਦੇ ਏਨਕੋਡ ਕੀਤੇ ਸਪੇਸ ਵਿੱਚ ਇੱਕ ਜੇਤੂ ਚੁਣ ਸਕਦਾ ਹੈ, ਅਤੇ ਲੀਨੀਅਰ ਪਾਈਪਲਾਈਨ ਵਿੱਚ ਦੂਜਾ, ਬਿਲਕੁਲ ਉਨ੍ਹਾਂ ਹੀ ਦੋ ਰੰਗਾਂ ਤੋਂ।', 'ਇਹ ਕੋਈ ਹੈੱਡਰੂਮ ਨਹੀਂ ਮੰਗਦਾ, ਅਤੇ ਕੋਈ ਮੁੱਲ ਨਹੀਂ ਬਣਾਉਂਦਾ, ਇਸ ਲਈ H D R ਰੇਂਜ ਇਸ ਨੂੰ ਨਹੀਂ ਤੋੜਦੀ; ਜਿਸ ਸਪੇਸ ਵਿੱਚ ਇਹ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ ਉਹ ਚੁੱਪਚਾਪ ਇਸ ਦੀ ਥਾਂ ਫੈਸਲਾ ਕਰਦਾ ਹੈ।', 'ਅੱਗੇ, ਸ਼ੀਸ਼ਾ ਸ਼ੈਲਫ: ਉਹੀ ਫੈਸਲੇ ਰੌਸ਼ਨੀ ਵੱਲ ਦੌੜਦੇ ਹਨ, ਲਾਈਟਨ ਤੋਂ ਸ਼ੁਰੂ ਕਰਕੇ।']]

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
        with open(os.path.join(SUBS, f"darker-color.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "darker-color.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Whole Color on Trial', 2: 'One Total, One Winner', 3: 'Darker in Total, Brighter in Part', 4: 'A Verdict the Working Space Can Flip'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Darker Color? ({NAMES[lang]})",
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
