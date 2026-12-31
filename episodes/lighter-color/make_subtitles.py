"""Subtitles for the Lighter Color episode — What is Lighter Color?

Created Dec 30, 2026, with the episode (Ep141 of the 172-episode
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

Outputs: subtitles/lighter-color.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/lighter-color.en.studio.srt (English, pre-shifted by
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


# Lighter Color (Ep141) subtitle translations — sentence-aligned
# to the English beats (5/5/6/8). Machine drafts for owner review.
FR = [["Il y a trois épisodes, lighten jugeait un pixel un canal à la fois — et pouvait rendre un gris qui n'existait dans aucun des deux calques.", 'Lighter color est le même instinct avec la discipline opposée.', 'Il refuse de juger les canaux séparément.', "Chaque couleur est pesée entière — un nombre pour l'arrière-plan, un pour le calque supérieur — et la couleur la plus claire gagne d'emblée, ses trois canaux ensemble.", "Le résultat n'est jamais un mélange, et jamais une couleur nouvelle : c'est l'une des deux couleurs de départ, gardée intacte."], ['La pesée, dans la propre définition de Photoshop, est un total : les trois valeurs de canal de chaque couleur, additionnées.', 'Le total le plus élevé prend le pixel.', "Un gris chaud — chaque canal moyen — peut peser plus lourd qu'un bleu profond avec un flot dans un seul canal, si la somme du gris est plus élevée.", "Et parce que le gagnant garde ses trois canaux, il peut gagner tout en étant la couleur la plus sombre dans l'un d'eux : le gris qui prend le pixel peut porter moins de bleu que le bleu qu'il a remplacé.", "Plus clair, pour ce mode, est une propriété de la couleur entière — jamais d'aucun canal seul."], ['La couleur neutre survit au changement de discipline.', "Le noir, portant le total minimum de zéro, perd contre chaque arrière-plan qu'il couvre, donc un calque supérieur noir ne change rien — et le blanc, avec un total de trois, gagne contre tout.", 'Ce à quoi le mode sert découle de cette discipline.', "Là où lighten compose la matière lumineuse canal par canal et peut déplacer sa teinte, lighter color transplante des couleurs entières : la version la plus claire d'un sujet, ses relations de couleur intactes, parce que rien en elle n'a été recalculé.", 'Photoshop le classe directement sous lighten, comme le frère strict.', 'La liste de fusion du web ne le porte pas du tout.'], ["Voici le coût de juger des entiers : le verdict dépend d'où l'on se tient.", 'Un maximum survit à tout encodage — le canal le plus grand est le plus grand en gamma comme en lumière linéaire.', 'Un total, non.', 'Encodez les deux couleurs, et leurs sommes peuvent échanger leurs places, parce que la courbe de transfert étire les canaux lumineux de chaque couleur par un facteur différent.', "Donc lighter color peut choisir un gagnant dans l'espace encodé d'un éditeur, et l'autre dans un pipeline linéaire, à partir des deux mêmes couleurs.", "Il ne demande aucune marge, et ne crée aucune valeur, donc la plage HDR ne le brise pas ; l'espace dans lequel il est calculé le décide tranquillement à la place.", "Ensuite, l'atlas rencontre le premier des modes à clé de gris — deux modes antérieurs soudés au gris moyen.", 'Vivid light.']]
ES = [['Tres episodios atrás, lighten juzgaba un píxel de un canal a la vez — y podía devolver un gris que no existía en ninguna de las dos capas.', 'Lighter color es el mismo instinto con la disciplina opuesta.', 'Se niega a juzgar los canales por separado.', 'Cada color se pesa entero — un número para el fondo, uno para la capa superior — y el color más claro gana directamente, con sus tres canales juntos.', 'El resultado nunca es una mezcla, y nunca un color nuevo: es uno de los dos colores con los que empezaste, conservado intacto.'], ['La pesada, en la propia definición de Photoshop, es un total: los tres valores de canal de cada color, sumados.', 'El total más alto se lleva el píxel.', 'Un gris cálido — cada canal intermedio — puede pesar más que un azul profundo con una inundación en un canal, si la suma del gris es mayor.', 'Y como el ganador conserva sus tres canales, puede ganar siendo el color más oscuro en uno de ellos: el gris que se lleva el píxel puede llevar menos azul que el azul que reemplazó.', 'Más claro, para este modo, es una propiedad del color entero — nunca de ningún canal solo.'], ['El color neutro sobrevive al cambio de disciplina.', 'El negro, con el total mínimo de cero, pierde contra cada fondo que cubre, así que una capa superior negra no cambia nada — y el blanco, con un total de tres, gana contra todo.', 'Para qué sirve el modo se sigue de esa disciplina.', 'Donde lighten compone material luminoso canal a canal y puede desplazar su tono, lighter color trasplanta colores enteros: la versión más clara de un sujeto, con sus relaciones de color intactas, porque nada en él fue recalculado.', 'Photoshop lo archiva directamente bajo lighten, como el hermano estricto.', 'La lista de fusión de la web no lo lleva en absoluto.'], ['Este es el costo de juzgar enteros: el veredicto depende de dónde estés.', 'Un máximo sobrevive a cualquier codificación: el canal mayor es mayor en gamma o en luz lineal por igual.', 'Un total, no.', 'Codifica los dos colores, y sus sumas pueden intercambiar lugares, porque la curva de transferencia estira los canales luminosos de cada color por un factor distinto.', 'Así que lighter color puede elegir un ganador en el espacio codificado de un editor, y el otro en un pipeline lineal, de los mismos dos colores.', 'No pide margen, y no crea valores, así que el rango HDR no lo rompe; el espacio en el que se calcula lo decide en silencio en su lugar.', 'A continuación, el atlas conoce el primero de los modos con clave de gris: dos modos anteriores soldados en el gris medio.', 'Vivid light.']]
IT = [['Tre episodi fa, lighten giudicava un pixel un canale alla volta — e poteva restituire un grigio che non esisteva in nessuno dei due livelli.', 'Lighter color è lo stesso istinto con la disciplina opposta.', 'Si rifiuta di giudicare i canali separatamente.', 'Ogni colore viene pesato intero — un numero per lo sfondo, uno per il livello superiore — e il colore più chiaro vince subito, tutti e tre i suoi canali insieme.', 'Il risultato non è mai una miscela, e mai un colore nuovo: è uno dei due colori di partenza, conservato intatto.'], ['La pesata, nella stessa definizione di Photoshop, è un totale: i tre valori di canale di ogni colore, sommati insieme.', 'Il totale più alto prende il pixel.', "Un grigio caldo — ogni canale intermedio — può pesare più di un blu profondo con un'inondazione in un solo canale, se la somma del grigio è più alta.", 'E poiché il vincitore conserva tutti e tre i suoi canali, può vincere essendo il colore più scuro in uno di essi: il grigio che prende il pixel può portare meno blu del blu che ha sostituito.', 'Più chiaro, per questo metodo, è una proprietà del colore intero — mai di nessun singolo canale.'], ['Il colore neutro sopravvive al cambio di disciplina.', 'Il nero, con il totale minimo di zero, perde contro ogni sfondo che copre, quindi un livello superiore nero non cambia nulla — e il bianco, con un totale di tre, vince contro tutto.', 'A cosa serve il metodo discende da quella disciplina.', 'Dove lighten compone materiale luminoso canale per canale e può spostarne la tinta, lighter color trapianta colori interi: la versione più chiara di un soggetto, con le sue relazioni di colore intatte, perché niente in esso è stato ricalcolato.', 'Photoshop lo archivia direttamente sotto lighten, come il fratello severo.', "L'elenco di fusione del web non lo porta affatto."], ['Ecco il costo di giudicare gli interi: il verdetto dipende da dove ti trovi.', 'Un massimo sopravvive a qualsiasi codifica: il canale più grande è più grande in gamma o in luce lineare allo stesso modo.', 'Un totale, no.', 'Codifica i due colori, e le loro somme possono scambiarsi di posto, perché la curva di trasferimento allunga i canali luminosi di ogni colore per un fattore diverso.', "Quindi lighter color può scegliere un vincitore nello spazio codificato di un editor, e l'altro in una pipeline lineare, dagli stessi due colori.", "Non chiede margine, e non crea valori, quindi l'intervallo HDR non lo rompe; lo spazio in cui viene calcolato lo decide in silenzio al suo posto.", "Poi, l'atlante incontra il primo dei metodi con chiave di grigio: due metodi precedenti saldati al grigio medio.", 'Vivid light.']]
PT_BR = [['Três episódios atrás, o lighten julgava um pixel um canal de cada vez — e podia devolver um cinza que não existia em nenhuma das duas camadas.', 'Lighter color é o mesmo instinto com a disciplina oposta.', 'Ele se recusa a julgar os canais separadamente.', 'Cada cor é pesada inteira — um número para o fundo, um para a camada superior — e a cor mais clara vence de uma vez, com seus três canais juntos.', 'O resultado nunca é uma mistura, e nunca uma cor nova: é uma das duas cores com que você começou, mantida intacta.'], ['A pesagem, na própria definição do Photoshop, é um total: os três valores de canal de cada cor, somados.', 'O total mais alto fica com o pixel.', 'Um cinza quente — cada canal no meio — pode pesar mais que um azul profundo com uma inundação num canal só, se a soma do cinza for maior.', 'E como o vencedor mantém seus três canais, ele pode vencer sendo a cor mais escura em um deles: o cinza que fica com o pixel pode carregar menos azul que o azul que substituiu.', 'Mais claro, para este modo, é uma propriedade da cor inteira — nunca de qualquer canal sozinho.'], ['A cor neutra sobrevive à mudança de disciplina.', 'O preto, com o total mínimo de zero, perde para cada fundo que cobre, então uma camada superior preta não muda nada — e o branco, com um total de três, vence tudo.', 'Para que o modo serve decorre dessa disciplina.', 'Onde o lighten compõe material luminoso canal a canal e pode deslocar seu tom, o lighter color transplanta cores inteiras: a versão mais clara de um assunto, com suas relações de cor intactas, porque nada nele foi recalculado.', 'O Photoshop o arquiva diretamente sob o lighten, como o irmão rigoroso.', 'A lista de mesclagem da web não o traz de forma alguma.'], ['Aqui está o custo de julgar inteiros: o veredicto depende de onde você está.', 'Um máximo sobrevive a qualquer codificação — o canal maior é maior em gama ou em luz linear, tanto faz.', 'Um total, não.', 'Codifique as duas cores, e suas somas podem trocar de lugar, porque a curva de transferência estica os canais luminosos de cada cor por um fator diferente.', 'Então o lighter color pode escolher um vencedor no espaço codificado de um editor, e o outro num pipeline linear, a partir das mesmas duas cores.', 'Ele não pede margem, e não cria valores, então a faixa HDR não o quebra; o espaço em que é calculado o decide silenciosamente em seu lugar.', 'A seguir, o atlas encontra o primeiro dos modos com chave de cinza — dois modos anteriores soldados no cinza médio.', 'Vivid light.']]
PT_PT = [['Há três episódios, o lighten julgava um pixel um canal de cada vez — e podia devolver um cinzento que não existia em nenhuma das camadas.', 'Lighter color é o mesmo instinto com a disciplina oposta.', 'Recusa-se a julgar os canais separadamente.', 'Cada cor é pesada inteira — um número para o fundo, um para a camada superior — e a cor mais clara vence de imediato, com os seus três canais juntos.', 'O resultado nunca é uma mistura, e nunca uma cor nova: é uma das duas cores com que se começou, mantida intacta.'], ['A pesagem, na própria definição do Photoshop, é um total: os três valores de canal de cada cor, somados.', 'O total mais alto fica com o pixel.', 'Um cinzento quente — cada canal intermédio — pode pesar mais do que um azul profundo com uma inundação num só canal, se a soma do cinzento for maior.', 'E como o vencedor mantém os seus três canais, pode vencer sendo a cor mais escura num deles: o cinzento que fica com o pixel pode transportar menos azul do que o azul que substituiu.', 'Mais claro, para este modo, é uma propriedade da cor inteira — nunca de qualquer canal sozinho.'], ['A cor neutra sobrevive à mudança de disciplina.', 'O preto, com o total mínimo de zero, perde para cada fundo que cobre, pelo que uma camada superior preta não muda nada — e o branco, com um total de três, vence tudo.', 'Para que serve o modo decorre dessa disciplina.', 'Onde o lighten compõe material luminoso canal a canal e pode deslocar a sua tonalidade, o lighter color transplanta cores inteiras: a versão mais clara de um assunto, com as suas relações de cor intactas, porque nada nele foi recalculado.', 'O Photoshop arquiva-o directamente sob o lighten, como o irmão rigoroso.', 'A lista de fusão da web não o traz de todo.'], ['Aqui está o custo de julgar inteiros: o veredicto depende de onde se está.', 'Um máximo sobrevive a qualquer codificação — o canal maior é maior em gama ou em luz linear, é igual.', 'Um total, não.', 'Codifiquem-se as duas cores, e as suas somas podem trocar de lugar, porque a curva de transferência estica os canais luminosos de cada cor por um factor diferente.', 'Por isso o lighter color pode escolher um vencedor no espaço codificado de um editor, e o outro numa pipeline linear, a partir das mesmas duas cores.', 'Não pede margem, e não cria valores, pelo que a gama HDR não o quebra; o espaço em que é calculado decide-o silenciosamente em seu lugar.', 'A seguir, o atlas encontra o primeiro dos modos com chave de cinzento — dois modos anteriores soldados no cinzento médio.', 'Vivid light.']]
ZH = [['三集之前，lighten 一次一个通道地评判像素——并且可能返回一种两个图层里都不存在的灰色。', 'Lighter color 是同样的直觉，却用相反的纪律。', '它拒绝分开评判各个通道。', '每个颜色被整体称量——背景一个数字，顶层一个数字——而较浅的颜色直接获胜，它的三个通道一起。', '结果从来不是混合物，也从来不是新颜色：它是你一开始的两个颜色之一，完整保留。'], ['这种称量，用 Photoshop 自己的定义，是一个总数：每个颜色的三个通道值相加。', '总数较高的拿下像素。', '一种暖灰色——每个通道都居中——可以胜过一种在一个通道里泛滥的深蓝色，如果灰色的总和更高。', '而因为胜者保留它的全部三个通道，它可以在其中一个通道上是较深的颜色却仍然获胜：拿下像素的灰色所携带的蓝色，可能比它替换掉的蓝色还要少。', '对这个模式来说，较浅是整个颜色的属性——从来不是任何单个通道的属性。'], ['中性色在纪律改变后依然成立。', '黑色带着零这个最小总数，会输给它所覆盖的每个背景，所以黑色的顶层什么都不改变——而白色带着三的总数，胜过一切。', '这个模式的用途来自那种纪律。', 'Lighten 逐通道合成明亮材料并可能移动其色调，而 lighter color 移植整个颜色：一个主体的最浅版本，其颜色关系原封不动，因为其中没有任何东西被重新计算。', 'Photoshop 把它直接归档在 lighten 之下，作为严格的兄弟。', '网络的混合列表根本不包含它。'], ['这就是评判整体的代价：裁决取决于你站在哪里。', '最大值在任何编码下都能存活——较大的通道在伽马或线性光中都较大，一样。', '总数不行。', '把两个颜色编码，它们的总和可能交换位置，因为传递曲线以不同的因子拉伸每个颜色的明亮通道。', '所以 lighter color 可以在编辑器的编码空间里挑一个胜者，在线性管线里挑另一个，来自完全相同的两个颜色。', '它不需要余量，也不创造数值，所以 HDR 范围不会打破它；计算它所在的空间悄悄地替它做决定。', '接下来，这个图集遇到第一个灰色键模式——两个早先的模式在中间灰处焊接在一起。', 'Vivid light。']]
PA = [['ਤਿੰਨ ਐਪੀਸੋਡ ਪਹਿਲਾਂ, lighten ਇੱਕ ਪਿਕਸਲ ਨੂੰ ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਚੈਨਲ ਜੱਜਦਾ ਸੀ — ਅਤੇ ਇੱਕ ਸਲੇਟੀ ਵਾਪਸ ਕਰ ਸਕਦਾ ਸੀ ਜੋ ਕਿਸੇ ਵੀ ਪਰਤ ਵਿੱਚ ਮੌਜੂਦ ਨਹੀਂ ਸੀ।', 'Lighter color ਉਹੀ ਸਹਿਜ ਹੈ, ਉਲਟ ਅਨੁਸ਼ਾਸਨ ਨਾਲ।', 'ਇਹ ਚੈਨਲਾਂ ਨੂੰ ਵੱਖਰੇ ਤੌਰ ਤੇ ਜੱਜਣ ਤੋਂ ਇਨਕਾਰ ਕਰਦਾ ਹੈ।', 'ਹਰ ਰੰਗ ਪੂਰਾ ਤੋਲਿਆ ਜਾਂਦਾ ਹੈ — ਬੈਕਡ੍ਰੌਪ ਲਈ ਇੱਕ ਸੰਖਿਆ, ਉੱਪਰਲੀ ਪਰਤ ਲਈ ਇੱਕ — ਅਤੇ ਹਲਕਾ ਰੰਗ ਸਿੱਧਾ ਜਿੱਤਦਾ ਹੈ, ਆਪਣੇ ਤਿੰਨਾਂ ਚੈਨਲਾਂ ਸਮੇਤ।', 'ਨਤੀਜਾ ਕਦੇ ਮਿਸ਼ਰਣ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਕਦੇ ਨਵਾਂ ਰੰਗ ਨਹੀਂ: ਇਹ ਉਹਨਾਂ ਦੋ ਰੰਗਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ ਜਿਨ੍ਹਾਂ ਨਾਲ ਤੁਸੀਂ ਸ਼ੁਰੂ ਕੀਤਾ ਸੀ, ਅਛੂਤਾ ਰੱਖਿਆ।'], ['ਤੋਲ, Photoshop ਦੀ ਆਪਣੀ ਪਰਿਭਾਸ਼ਾ ਵਿੱਚ, ਇੱਕ ਜੋੜ ਹੈ: ਹਰ ਰੰਗ ਦੇ ਤਿੰਨ ਚੈਨਲ ਮੁੱਲ, ਇਕੱਠੇ ਜੋੜੇ।', 'ਵੱਧ ਜੋੜ ਪਿਕਸਲ ਲੈਂਦਾ ਹੈ।', 'ਇੱਕ ਗਰਮ ਸਲੇਟੀ — ਹਰ ਚੈਨਲ ਵਿਚਕਾਰਲਾ — ਇੱਕ ਚੈਨਲ ਵਿੱਚ ਹੜ੍ਹ ਵਾਲੇ ਡੂੰਘੇ ਨੀਲੇ ਤੋਂ ਭਾਰੀ ਹੋ ਸਕਦਾ ਹੈ, ਜੇ ਸਲੇਟੀ ਦਾ ਜੋੜ ਵੱਧ ਹੋਵੇ।', 'ਅਤੇ ਕਿਉਂਕਿ ਜੇਤੂ ਆਪਣੇ ਤਿੰਨੇ ਚੈਨਲ ਰੱਖਦਾ ਹੈ, ਇਹ ਉਹਨਾਂ ਵਿੱਚੋਂ ਇੱਕ ਵਿੱਚ ਗੂੜ੍ਹਾ ਰੰਗ ਹੋ ਕੇ ਵੀ ਜਿੱਤ ਸਕਦਾ ਹੈ: ਪਿਕਸਲ ਲੈਣ ਵਾਲਾ ਸਲੇਟੀ ਉਸ ਨੀਲੇ ਨਾਲੋਂ ਘੱਟ ਨੀਲਾ ਲੈ ਕੇ ਜਾ ਸਕਦਾ ਹੈ ਜਿਸ ਨੂੰ ਇਸ ਨੇ ਬਦਲਿਆ।', 'ਹਲਕਾ, ਇਸ ਮੋਡ ਲਈ, ਪੂਰੇ ਰੰਗ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ — ਕਦੇ ਕਿਸੇ ਇੱਕ ਚੈਨਲ ਦੀ ਨਹੀਂ।'], ['ਨਿਰਪੱਖ ਰੰਗ ਅਨੁਸ਼ਾਸਨ ਦੀ ਤਬਦੀਲੀ ਤੋਂ ਬਚਦਾ ਹੈ।', 'ਕਾਲਾ, ਜ਼ੀਰੋ ਦੇ ਘੱਟੋ-ਘੱਟ ਜੋੜ ਨਾਲ, ਹਰ ਬੈਕਡ੍ਰੌਪ ਤੋਂ ਹਾਰਦਾ ਹੈ ਜਿਸ ਨੂੰ ਇਹ ਢੱਕਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਕਾਲੀ ਉੱਪਰਲੀ ਪਰਤ ਕੁਝ ਨਹੀਂ ਬਦਲਦੀ — ਅਤੇ ਚਿੱਟਾ, ਤਿੰਨ ਦੇ ਜੋੜ ਨਾਲ, ਸਭ ਤੋਂ ਜਿੱਤਦਾ ਹੈ।', 'ਮੋਡ ਕਿਸ ਲਈ ਹੈ, ਇਹ ਉਸ ਅਨੁਸ਼ਾਸਨ ਤੋਂ ਨਿਕਲਦਾ ਹੈ।', 'ਜਿੱਥੇ lighten ਚਮਕਦਾਰ ਸਮੱਗਰੀ ਨੂੰ ਚੈਨਲ ਦਰ ਚੈਨਲ ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ ਇਸ ਦੀ ਰੰਗਤ ਬਦਲ ਸਕਦਾ ਹੈ, lighter color ਪੂਰੇ ਰੰਗ ਟ੍ਰਾਂਸਪਲਾਂਟ ਕਰਦਾ ਹੈ: ਇੱਕ ਵਿਸ਼ੇ ਦਾ ਸਭ ਤੋਂ ਹਲਕਾ ਸੰਸਕਰਣ, ਇਸ ਦੇ ਰੰਗ ਸੰਬੰਧ ਅਛੂਤੇ, ਕਿਉਂਕਿ ਇਸ ਵਿੱਚ ਕੁਝ ਵੀ ਮੁੜ ਗਣਨਾ ਨਹੀਂ ਹੋਇਆ।', 'Photoshop ਇਸ ਨੂੰ ਸਿੱਧਾ lighten ਹੇਠ ਫਾਈਲ ਕਰਦਾ ਹੈ, ਸਖ਼ਤ ਭਰਾ ਵਜੋਂ।', 'ਵੈੱਬ ਦੀ ਮਿਸ਼ਰਣ ਸੂਚੀ ਇਸ ਨੂੰ ਬਿਲਕੁਲ ਨਹੀਂ ਰੱਖਦੀ।'], ['ਇਹ ਰਹੀ ਪੂਰਿਆਂ ਨੂੰ ਜੱਜਣ ਦੀ ਕੀਮਤ: ਫੈਸਲਾ ਇਸ ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ ਕਿ ਤੁਸੀਂ ਕਿੱਥੇ ਖੜ੍ਹੇ ਹੋ।', 'ਇੱਕ ਵੱਧ ਤੋਂ ਵੱਧ ਕਿਸੇ ਵੀ ਏਨਕੋਡਿੰਗ ਤੋਂ ਬਚਦਾ ਹੈ — ਵੱਡਾ ਚੈਨਲ ਗਾਮਾ ਵਿੱਚ ਜਾਂ ਲੀਨੀਅਰ ਰੋਸ਼ਨੀ ਵਿੱਚ ਵੱਡਾ ਹੀ ਹੁੰਦਾ ਹੈ।', 'ਇੱਕ ਜੋੜ ਨਹੀਂ ਬਚਦਾ।', 'ਦੋਵਾਂ ਰੰਗਾਂ ਨੂੰ ਏਨਕੋਡ ਕਰੋ, ਅਤੇ ਉਹਨਾਂ ਦੇ ਜੋੜ ਥਾਵਾਂ ਵਟਾ ਸਕਦੇ ਹਨ, ਕਿਉਂਕਿ ਟ੍ਰਾਂਸਫਰ ਕਰਵ ਹਰ ਰੰਗ ਦੇ ਚਮਕਦਾਰ ਚੈਨਲਾਂ ਨੂੰ ਵੱਖਰੇ ਗੁਣਕ ਨਾਲ ਖਿੱਚਦੀ ਹੈ।', 'ਇਸ ਲਈ lighter color ਇੱਕ ਸੰਪਾਦਕ ਦੀ ਏਨਕੋਡ ਕੀਤੀ ਥਾਂ ਵਿੱਚ ਇੱਕ ਜੇਤੂ ਚੁਣ ਸਕਦਾ ਹੈ, ਅਤੇ ਲੀਨੀਅਰ ਪਾਈਪਲਾਈਨ ਵਿੱਚ ਦੂਜਾ, ਉਹਨਾਂ ਹੀ ਦੋ ਰੰਗਾਂ ਤੋਂ।', 'ਇਹ ਕੋਈ ਮਾਰਜਿਨ ਨਹੀਂ ਮੰਗਦਾ, ਅਤੇ ਕੋਈ ਮੁੱਲ ਨਹੀਂ ਬਣਾਉਂਦਾ, ਇਸ ਲਈ HDR ਰੇਂਜ ਇਸ ਨੂੰ ਨਹੀਂ ਤੋੜਦੀ; ਜਿਸ ਥਾਂ ਵਿੱਚ ਇਹ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ ਉਹ ਚੁੱਪਚਾਪ ਇਸ ਦੀ ਥਾਂ ਫੈਸਲਾ ਕਰਦੀ ਹੈ।', 'ਅੱਗੇ, ਐਟਲਸ ਸਲੇਟੀ-ਕੁੰਜੀ ਵਾਲੇ ਮੋਡਾਂ ਵਿੱਚੋਂ ਪਹਿਲੇ ਨੂੰ ਮਿਲਦਾ ਹੈ — ਦੋ ਪਹਿਲੇ ਮੋਡ ਮੱਧ ਸਲੇਟੀ ਤੇ ਵੇਲਡ ਕੀਤੇ।', 'Vivid light।']]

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
        with open(os.path.join(SUBS, f"lighter-color.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "lighter-color.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Whole Color, Toward the Light', 2: 'One Total, One Winner', 3: 'Brighter in Total, Darker in Part', 4: 'A Verdict the Working Space Can Flip'}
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
