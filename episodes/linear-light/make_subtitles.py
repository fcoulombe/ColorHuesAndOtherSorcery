"""Subtitles for the Linear Light episode — What is Linear Light?

Created Dec 30, 2026, with the episode (Ep143 of the 172-episode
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

Outputs: subtitles/linear-light.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/linear-light.en.studio.srt (English, pre-shifted by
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


# Linear Light (Ep143) subtitle translations — sentence-aligned
# to the English beats (3/5/4/5). Machine drafts for owner review.
FR = [['Linear light est le frère de vivid light : la même soudure au gris moyen, construite à partir de la famille additive au lieu de la famille des divisions.', "Sous la couture, c'est linear burn ; au-dessus, linear dodge — les deux modes, rencontrés plus tôt dans cet atlas, qui additionnent et soustraient des plages entières.", "Une couleur supérieure de cinquante pour cent de gris est de nouveau le point neutre, où les deux moitiés rendent l'arrière-plan intact."], ['Écrivez la soudure et quelque chose de rare arrive : les deux moitiés sont la même droite.', "Sous la couture, le résultat est l'arrière-plan plus deux fois la couleur supérieure, moins un.", "Au-dessus de la couture, c'est l'arrière-plan plus deux fois la couleur supérieure, moins un.", "Linear light est un seul décalage : l'arrière-plan, relevé ou abaissé selon la distance de la couleur supérieure au gris moyen, et serré aux bouts.", "Aucune division, aucun produit — de tous les modes du groupe de contraste, c'est celui qu'une seule addition décrit entièrement."], ['Cette simplicité a un prix, et le prix est celui que linear burn a enseigné : le décalage dépense la luminosité à un taux fixe.', "Une couleur supérieure un quart sous la couture traîne chaque canal vers le bas d'une demi-plage, quoi que l'arrière-plan contienne — les ombres ne s'assombrissent pas, elles finissent, une demi-plage trop tôt.", 'Une couleur supérieure au-dessus de la couture soulève du même montant fixe, et les hautes lumières serrent au blanc avec la même indifférence.', "La description d'Adobe dit que la soudure fonctionne par la luminosité plutôt que par le contraste, et l'arithmétique est d'accord : rien n'est mis à l'échelle, donc rien n'est préservé proportionnellement."], ["Linear light n'est jamais entré dans la spécification du web, ni dans la liste de fusion du PDF.", "C'est un natif de Photoshop, classé dans le groupe de contraste, et transporté dans GIMP, Krita et les autres éditeurs qui reflètent l'étagère de Photoshop.", "Et il partage l'exil de linear burn : le moins un au cœur de la soudure est une unité de l'ancienne plage, donc dans les données HDR le décalage qui traversait autrefois toute l'image devient un petit coup — et Photoshop garde donc linear light hors de son mode trente-deux bits.", 'Ensuite, la soudure apprend à changer entièrement de parents — darken et lighten prennent leurs tours à la couture.', 'Pin light.']]
ES = [['Linear light es el hermano de vivid light: la misma soldadura en el gris medio, construida desde la familia aditiva en lugar de la familia de divisiones.', 'Bajo la costura, es linear burn; sobre ella, linear dodge: los dos modos de antes en este atlas que suman y restan rangos enteros.', 'Un color superior de cincuenta por ciento de gris es otra vez el punto neutro, donde ambas mitades devuelven el fondo intacto.'], ['Escribe la soldadura y ocurre algo raro: las dos mitades son la misma línea.', 'Bajo la costura, el resultado es el fondo más dos veces el color superior, menos uno.', 'Sobre la costura, es el fondo más dos veces el color superior, menos uno.', 'Linear light es un solo desplazamiento: el fondo, subido o bajado según la distancia del color superior al gris medio, y sujeto en los extremos.', 'Sin división, sin producto: de todos los modos del grupo de contraste, este es el que una sola suma describe por completo.'], ['Esa simplicidad tiene un precio, y el precio es el que enseñó linear burn: el desplazamiento gasta luminosidad a una tasa fija.', 'Un color superior un cuarto bajo la costura arrastra cada canal hacia abajo media gama, contenga lo que contenga el fondo: las sombras no se oscurecen, terminan, media gama antes.', 'Un color superior sobre la costura levanta la misma cantidad fija, y las luces altas recortan al blanco con la misma indiferencia.', 'La descripción de Adobe dice que la soldadura funciona por luminosidad más que por contraste, y la aritmética está de acuerdo: nada se escala, así que nada se preserva proporcionalmente.'], ['Linear light nunca entró en la especificación de la web, ni en la lista de fusión del PDF.', 'Es un nativo de Photoshop, archivado en el grupo de contraste, y llevado a GIMP, Krita y los demás editores que reflejan el estante de Photoshop.', 'Y comparte el exilio de linear burn: el menos uno en el corazón de la soldadura es una unidad del rango antiguo, así que en datos HDR el desplazamiento que antes cruzaba toda la imagen se vuelve un empujoncito — y Photoshop mantiene por tanto linear light fuera de su modo de treinta y dos bits.', 'A continuación, la soldadura aprende a cambiar de padres por completo: darken y lighten toman sus turnos en la costura.', 'Pin light.']]
IT = [['Linear light è il fratello di vivid light: la stessa saldatura al grigio medio, costruita dalla famiglia additiva invece che dalla famiglia delle divisioni.', 'Sotto la cucitura, è linear burn; sopra, linear dodge — i due metodi di prima in questo atlante che sommano e sottraggono intervalli interi.', 'Un colore superiore di cinquanta per cento di grigio è di nuovo il punto neutro, dove entrambe le metà restituiscono lo sfondo intatto.'], ['Scrivi la saldatura e accade qualcosa di raro: le due metà sono la stessa retta.', 'Sotto la cucitura, il risultato è lo sfondo più due volte il colore superiore, meno uno.', 'Sopra la cucitura, è lo sfondo più due volte il colore superiore, meno uno.', 'Linear light è un singolo spostamento: lo sfondo, alzato o abbassato secondo la distanza del colore superiore dal grigio medio, e serrato alle estremità.', 'Nessuna divisione, nessun prodotto: di tutti i metodi del gruppo del contrasto, questo è quello che una singola addizione descrive per intero.'], ['Quella semplicità ha un prezzo, e il prezzo è quello che linear burn ha insegnato: lo spostamento spende luminosità a un tasso fisso.', 'Un colore superiore un quarto sotto la cucitura trascina ogni canale giù di mezzo intervallo, qualunque cosa contenga lo sfondo: le ombre non si scuriscono, finiscono, mezzo intervallo prima.', 'Un colore superiore sopra la cucitura solleva della stessa quantità fissa, e le alte luci serrano al bianco con la stessa indifferenza.', "La descrizione di Adobe dice che la saldatura funziona per luminosità piuttosto che per contrasto, e l'aritmetica concorda: niente viene scalato, quindi niente viene preservato proporzionalmente."], ["Linear light non è mai entrato nella specifica del web, né nell'elenco di fusione del PDF.", 'È un nativo di Photoshop, archiviato nel gruppo del contrasto, e portato in GIMP, Krita e gli altri editor che rispecchiano lo scaffale di Photoshop.', "E condivide l'esilio di linear burn: il meno uno nel cuore della saldatura è un'unità del vecchio intervallo, quindi nei dati HDR lo spostamento che una volta attraversava l'intera immagine diventa una spintarella — e Photoshop tiene quindi linear light fuori dal suo modo a trentadue bit.", 'Poi, la saldatura impara a cambiare genitori del tutto: darken e lighten prendono i loro turni alla cucitura.', 'Pin light.']]
PT_BR = [['Linear light é o irmão do vivid light: a mesma solda no cinza médio, construída a partir da família aditiva em vez da família das divisões.', 'Abaixo da costura, é linear burn; acima, linear dodge — os dois modos de antes neste atlas que somam e subtraem faixas inteiras.', 'Uma cor superior de cinquenta por cento de cinza é de novo o ponto neutro, onde as duas metades devolvem o fundo intacto.'], ['Escreva a solda e algo raro acontece: as duas metades são a mesma reta.', 'Abaixo da costura, o resultado é o fundo mais duas vezes a cor superior, menos um.', 'Acima da costura, é o fundo mais duas vezes a cor superior, menos um.', 'Linear light é um único deslocamento: o fundo, levantado ou baixado pela distância da cor superior ao cinza médio, e preso nas pontas.', 'Sem divisão, sem produto — de todos os modos do grupo de contraste, este é o que uma única adição descreve por completo.'], ['Essa simplicidade tem um preço, e o preço é o que o linear burn ensinou: o deslocamento gasta brilho a uma taxa fixa.', 'Uma cor superior um quarto abaixo da costura arrasta cada canal para baixo meia faixa, contenha o fundo o que contiver — as sombras não escurecem, elas terminam, meia faixa antes.', 'Uma cor superior acima da costura levanta a mesma quantidade fixa, e os realces cortam no branco com a mesma indiferença.', 'A descrição da Adobe diz que a solda funciona por brilho em vez de contraste, e a aritmética concorda: nada é escalado, então nada é preservado proporcionalmente.'], ['Linear light nunca entrou na especificação da web, nem na lista de mesclagem do PDF.', 'É um nativo do Photoshop, arquivado no grupo de contraste, e levado ao GIMP, ao Krita e aos outros editores que espelham a prateleira do Photoshop.', 'E ele compartilha o exílio do linear burn: o menos um no coração da solda é uma unidade da faixa antiga, então em dados HDR o deslocamento que antes cruzava a imagem inteira vira um empurrãozinho — e o Photoshop mantém o linear light fora de seu modo de trinta e dois bits.', 'A seguir, a solda aprende a trocar de pais por completo — darken e lighten se revezam na costura.', 'Pin light.']]
PT_PT = [['Linear light é o irmão do vivid light: a mesma solda no cinzento médio, construída a partir da família aditiva em vez da família das divisões.', 'Abaixo da costura, é linear burn; acima, linear dodge — os dois modos de antes neste atlas que somam e subtraem gamas inteiras.', 'Uma cor superior de cinquenta por cento de cinzento é de novo o ponto neutro, onde as duas metades devolvem o fundo intacto.'], ['Escreva-se a solda e acontece algo raro: as duas metades são a mesma recta.', 'Abaixo da costura, o resultado é o fundo mais duas vezes a cor superior, menos um.', 'Acima da costura, é o fundo mais duas vezes a cor superior, menos um.', 'Linear light é um único deslocamento: o fundo, levantado ou baixado pela distância da cor superior ao cinzento médio, e preso nas pontas.', 'Sem divisão, sem produto — de todos os modos do grupo de contraste, este é o que uma única adição descreve por completo.'], ['Essa simplicidade tem um preço, e o preço é o que o linear burn ensinou: o deslocamento gasta brilho a uma taxa fixa.', 'Uma cor superior um quarto abaixo da costura arrasta cada canal para baixo meia gama, contenha o fundo o que contiver — as sombras não escurecem, terminam, meia gama antes.', 'Uma cor superior acima da costura levanta a mesma quantidade fixa, e os realces cortam no branco com a mesma indiferença.', 'A descrição da Adobe diz que a solda funciona por brilho em vez de contraste, e a aritmética concorda: nada é escalado, pelo que nada é preservado proporcionalmente.'], ['Linear light nunca entrou na especificação da web, nem na lista de fusão do PDF.', 'É um nativo do Photoshop, arquivado no grupo de contraste, e levado ao GIMP, ao Krita e aos outros editores que espelham a prateleira do Photoshop.', 'E partilha o exílio do linear burn: o menos um no coração da solda é uma unidade da gama antiga, pelo que em dados HDR o deslocamento que antes cruzava a imagem inteira torna-se um pequeno empurrão — e o Photoshop mantém por isso o linear light fora do seu modo de trinta e dois bits.', 'A seguir, a solda aprende a trocar de pais por completo — darken e lighten revezam-se na costura.', 'Pin light.']]
ZH = [['Linear light 是 vivid light 的兄弟：同样在中间灰处的焊缝，但由加法家族而不是除法家族构建。', '在焊缝以下，它是 linear burn；在焊缝以上，它是 linear dodge——这个图集中早先那两个对整个范围进行加减的模式。', '百分之五十灰的顶层颜色再次成为中性点，在那里两个半边都把背景原封不动地交还。'], ['把焊缝写出来，一件罕见的事发生了：两个半边是同一条直线。', '在焊缝以下，结果是背景加上两倍的顶层颜色，再减去一。', '在焊缝以上，结果是背景加上两倍的顶层颜色，再减去一。', 'Linear light 是一次单一的位移：背景按照顶层颜色到中间灰的距离被抬高或压低，并在两端被钳制。', '没有除法，没有乘积——在所有对比度组模式中，这是唯一一个用一次加法就能完整描述的。'], ['这种简单是有代价的，代价正是 linear burn 教过的：位移以固定速率花费亮度。', '一个比焊缝低四分之一的顶层颜色会把每个通道向下拖半个范围，无论背景里有什么——阴影不是变暗，而是结束，提前半个范围结束。', '焊缝以上的顶层颜色以同样的固定量抬升，高光以同样的漠然在白色处钳制。', 'Adobe 的描述说这道焊缝以亮度而不是对比度工作，而算术表示同意：什么都不缩放，所以什么都不成比例地保留。'], ['Linear light 从未进入网络规范，也未进入 PDF 的混合列表。', '它是 Photoshop 的原生模式，归档在对比度组中，并被带进 GIMP、Krita 和其他模仿 Photoshop 货架的编辑器。', '它与 linear burn 共享流放：焊缝核心的那个减一是旧范围的一个单位，所以在 HDR 数据中，曾经跨越整幅画面的位移变成轻轻一推——因此 Photoshop 把 linear light 排除在其三十二位模式之外。', '接下来，焊缝学会完全更换父模式——darken 和 lighten 在焊缝处轮流登场。', 'Pin light。']]
PA = [['Linear light, vivid light ਦਾ ਭਰਾ ਹੈ: ਮੱਧ ਸਲੇਟੀ ਤੇ ਉਹੀ ਵੇਲਡ, ਭਾਗ ਵਾਲੇ ਪਰਿਵਾਰ ਦੀ ਥਾਂ ਜੋੜ ਵਾਲੇ ਪਰਿਵਾਰ ਤੋਂ ਬਣੀ।', 'ਸੀਮ ਤੋਂ ਹੇਠਾਂ, ਇਹ linear burn ਹੈ; ਇਸ ਤੋਂ ਉੱਪਰ, linear dodge — ਇਸ ਐਟਲਸ ਵਿੱਚ ਪਹਿਲਾਂ ਵਾਲੇ ਦੋ ਮੋਡ ਜੋ ਪੂਰੀਆਂ ਰੇਂਜਾਂ ਜੋੜਦੇ ਅਤੇ ਘਟਾਉਂਦੇ ਹਨ।', 'ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਦਾ ਉੱਪਰਲਾ ਰੰਗ ਫਿਰ ਨਿਰਪੱਖ ਬਿੰਦੂ ਹੈ, ਜਿੱਥੇ ਦੋਵੇਂ ਅੱਧ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਅਛੂਤਾ ਵਾਪਸ ਕਰਦੇ ਹਨ।'], ['ਵੇਲਡ ਨੂੰ ਲਿਖੋ ਅਤੇ ਇੱਕ ਦੁਰਲੱਭ ਗੱਲ ਹੁੰਦੀ ਹੈ: ਦੋਵੇਂ ਅੱਧ ਇੱਕੋ ਲਾਈਨ ਹਨ।', 'ਸੀਮ ਤੋਂ ਹੇਠਾਂ, ਨਤੀਜਾ ਹੈ ਬੈਕਡ੍ਰੌਪ ਜਮ੍ਹਾ ਦੋ ਗੁਣਾ ਉੱਪਰਲਾ ਰੰਗ, ਘਟਾਓ ਇੱਕ।', 'ਸੀਮ ਤੋਂ ਉੱਪਰ, ਇਹ ਹੈ ਬੈਕਡ੍ਰੌਪ ਜਮ੍ਹਾ ਦੋ ਗੁਣਾ ਉੱਪਰਲਾ ਰੰਗ, ਘਟਾਓ ਇੱਕ।', 'Linear light ਇੱਕੋ ਸ਼ਿਫਟ ਹੈ: ਬੈਕਡ੍ਰੌਪ, ਉੱਪਰਲੇ ਰੰਗ ਦੀ ਮੱਧ ਸਲੇਟੀ ਤੋਂ ਦੂਰੀ ਨਾਲ ਚੁੱਕਿਆ ਜਾਂ ਥੱਲੇ ਕੀਤਾ, ਅਤੇ ਸਿਰਿਆਂ ਤੇ ਕਲੈਂਪ ਕੀਤਾ।', 'ਕੋਈ ਭਾਗ ਨਹੀਂ, ਕੋਈ ਗੁਣਾ ਨਹੀਂ — ਕੰਟ੍ਰਾਸਟ ਸਮੂਹ ਦੇ ਸਾਰੇ ਮੋਡਾਂ ਵਿੱਚੋਂ, ਇਹ ਉਹ ਹੈ ਜਿਸ ਨੂੰ ਇੱਕੋ ਜੋੜ ਪੂਰੀ ਤਰ੍ਹਾਂ ਵਰਣਨ ਕਰਦਾ ਹੈ।'], ['ਉਸ ਸਰਲਤਾ ਦੀ ਇੱਕ ਕੀਮਤ ਹੈ, ਅਤੇ ਕੀਮਤ ਉਹ ਹੈ ਜੋ linear burn ਨੇ ਸਿਖਾਈ: ਸ਼ਿਫਟ ਇੱਕ ਨਿਸ਼ਚਿਤ ਦਰ ਤੇ ਚਮਕ ਖਰਚਦੀ ਹੈ।', 'ਸੀਮ ਤੋਂ ਇੱਕ ਚੌਥਾਈ ਹੇਠਾਂ ਉੱਪਰਲਾ ਰੰਗ ਹਰ ਚੈਨਲ ਨੂੰ ਅੱਧੀ ਰੇਂਜ ਥੱਲੇ ਖਿੱਚਦਾ ਹੈ, ਬੈਕਡ੍ਰੌਪ ਵਿੱਚ ਜੋ ਵੀ ਹੋਵੇ — ਪਰਛਾਵੇਂ ਹਨੇਰੇ ਨਹੀਂ ਹੁੰਦੇ, ਉਹ ਖਤਮ ਹੋ ਜਾਂਦੇ ਹਨ, ਅੱਧੀ ਰੇਂਜ ਪਹਿਲਾਂ।', 'ਸੀਮ ਤੋਂ ਉੱਪਰ ਉੱਪਰਲਾ ਰੰਗ ਉੰਨੀ ਹੀ ਨਿਸ਼ਚਿਤ ਮਾਤਰਾ ਚੁੱਕਦਾ ਹੈ, ਅਤੇ ਹਾਈਲਾਈਟਾਂ ਉਸੇ ਉਦਾਸੀਨਤਾ ਨਾਲ ਚਿੱਟੇ ਤੇ ਕਲੈਂਪ ਹੁੰਦੀਆਂ ਹਨ।', 'Adobe ਦਾ ਵਰਣਨ ਕਹਿੰਦਾ ਹੈ ਕਿ ਵੇਲਡ ਕੰਟ੍ਰਾਸਟ ਦੀ ਥਾਂ ਚਮਕ ਨਾਲ ਕੰਮ ਕਰਦੀ ਹੈ, ਅਤੇ ਅੰਕਗਣਿਤ ਸਹਿਮਤ ਹੈ: ਕੁਝ ਵੀ ਸਕੇਲ ਨਹੀਂ ਹੁੰਦਾ, ਇਸ ਲਈ ਕੁਝ ਵੀ ਅਨੁਪਾਤ ਵਿੱਚ ਸੁਰੱਖਿਅਤ ਨਹੀਂ ਰਹਿੰਦਾ।'], ['Linear light ਕਦੇ ਵੈੱਬ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਵਿੱਚ ਨਹੀਂ ਆਇਆ, ਨਾ ਹੀ PDF ਦੀ ਮਿਸ਼ਰਣ ਸੂਚੀ ਵਿੱਚ।', 'ਇਹ Photoshop ਦਾ ਮੂਲ ਹੈ, ਕੰਟ੍ਰਾਸਟ ਸਮੂਹ ਵਿੱਚ ਫਾਈਲ ਕੀਤਾ, ਅਤੇ GIMP, Krita ਅਤੇ Photoshop ਦੀ ਸ਼ੈਲਫ ਨੂੰ ਦਰਸਾਉਣ ਵਾਲੇ ਹੋਰ ਸੰਪਾਦਕਾਂ ਵਿੱਚ ਲਿਜਾਇਆ ਗਿਆ।', 'ਅਤੇ ਇਹ linear burn ਦੀ ਜਲਾਵਤਨੀ ਸਾਂਝੀ ਕਰਦਾ ਹੈ: ਵੇਲਡ ਦੇ ਦਿਲ ਵਿੱਚ ਘਟਾਓ ਇੱਕ ਪੁਰਾਣੀ ਰੇਂਜ ਦੀ ਇੱਕ ਇਕਾਈ ਹੈ, ਇਸ ਲਈ HDR ਡੇਟਾ ਵਿੱਚ ਉਹ ਸ਼ਿਫਟ ਜੋ ਕਦੇ ਪੂਰੀ ਤਸਵੀਰ ਪਾਰ ਕਰਦੀ ਸੀ ਇੱਕ ਹਲਕਾ ਧੱਕਾ ਬਣ ਜਾਂਦੀ ਹੈ — ਅਤੇ Photoshop ਇਸ ਲਈ linear light ਨੂੰ ਆਪਣੇ ਬੱਤੀ-ਬਿਟ ਮੋਡ ਤੋਂ ਬਾਹਰ ਰੱਖਦਾ ਹੈ।', 'ਅੱਗੇ, ਵੇਲਡ ਮਾਪਿਆਂ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬਦਲਣਾ ਸਿੱਖਦੀ ਹੈ — darken ਅਤੇ lighten ਸੀਮ ਤੇ ਆਪਣੀਆਂ ਵਾਰੀਆਂ ਲੈਂਦੇ ਹਨ।', 'Pin light।']]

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
        with open(os.path.join(SUBS, f"linear-light.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "linear-light.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Weld, by Brightness', 2: 'One Line, No Curves', 3: 'A Fixed Rate, Both Ways', 4: 'A Photoshop Native'}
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
