"""Subtitles for the Overlay episode — What is Overlay?

Created Dec 30, 2026, with the episode (Ep156 of the 172-episode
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

Outputs: subtitles/overlay.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/overlay.en.studio.srt (English, pre-shifted by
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


# Overlay (Ep156) subtitle translations — sentence-aligned
# to the English beats (4/4/4/6). Machine drafts for owner review.
FR = [['Screen éclaircissait tout ce qu’il touchait ; overlay prend screen pour l’un de ses deux parents et le soude à multiply, le parent assombrissant du début de cet atlas.', 'La soudure est indexée sur l’arrière-plan : là où un canal de l’arrière-plan est à cinquante pour cent ou en dessous, le résultat est deux fois l’arrière-plan fois la couleur supérieure — multiply, doublé.', 'Là où l’arrière-plan est au-dessus de cinquante pour cent, le résultat est un moins deux fois le complément de l’arrière-plan fois le complément de la couleur supérieure — screen, doublé.', 'Une couleur supérieure de cinquante pour cent de gris est l’élément neutre : les deux moitiés rendent l’arrière-plan intact à cette valeur.'], ['Le doublement est ce qui fait se rejoindre la soudure au milieu : multiply seul traînerait un arrière-plan gris moyen vers le bas et screen seul le soulèverait, mais les formes doublées s’accordent exactement à la couture.', 'Mettez l’arrière-plan à cinquante pour cent et la moitié inférieure donne deux fois un demi fois la couleur supérieure — la couleur supérieure elle-même ; la moitié supérieure atteint la même valeur par l’autre côté.', 'Mettez plutôt la couleur supérieure à cinquante pour cent de gris, et la moitié inférieure donne deux fois l’arrière-plan fois un demi — l’arrière-plan lui-même ; la moitié supérieure donne un moins deux fois le complément de l’arrière-plan fois un demi — l’arrière-plan aussi.', 'La couture appartient donc à l’arrière-plan et la valeur invisible à la couche supérieure — deux cinquante pour cent différents, deux rôles différents.'], ['Parce que l’arrière-plan choisit, overlay assombrit et éclaircit dans la même image : les régions sombres de l’arrière-plan sont multipliées vers le noir, tandis que les régions claires passent par screen vers le blanc.', 'Le contraste monte donc autour du gris moyen propre à l’arrière-plan : les ombres s’approfondissent et les hautes lumières s’éclaircissent en s’en éloignant, tandis que le milieu lui-même reste ancré sous un dessus neutre.', 'C’est pourquoi les éditeurs choisissent overlay comme mode de contraste : une seule couche peut approfondir les ombres et soulever les hautes lumières de la photographie en dessous, en un seul passage.', 'Et parce que le test se répète par canal, un canal d’une couleur saturée peut être multiplié pendant qu’un autre passe par screen, donc les teintes bougent autant que les tons.'], ['Overlay est séparable : chaque canal est soudé seul, sans aide empruntée à la couleur entière — contrairement à la famille non séparable de hue, saturation, color et luminosity, achevée juste avant les modes d’enquête.', 'Les éditeurs l’exposent presque partout où le web le fait : il figure dans la liste de fusion du PDF et dans la spécification du web, et sur l’étagère de contraste de Photoshop, GIMP, Krita et leurs semblables.', 'Photoshop garde néanmoins overlay hors de son mode trente-deux bits : sa liste trente-deux bits actuelle va de normal et dissolve, par multiply et lighten, jusqu’à difference et aux modes par composantes, et overlay n’y figure pas.', 'La raison HDR est la couture : une moitié est une adresse dans l’ancienne plage, donc là où presque chaque canal de l’arrière-plan vit au-dessus d’un demi, la soudure dégénère vers screen doublé — les constantes ne voyagent pas.', 'Ensuite, la même soudure adoucit ses bords et apprend un toucher plus doux.', 'Soft Light.']]
ES = [['Screen aclaraba todo lo que tocaba; overlay toma screen como uno de sus dos padres y lo suelda a multiply, el padre oscurecedor del comienzo de este atlas.', 'La soldadura está indexada por el fondo: donde un canal del fondo está en cincuenta por ciento o por debajo, el resultado es dos veces el fondo por el color superior: multiply, duplicado.', 'Donde el fondo está por encima del cincuenta por ciento, el resultado es uno menos dos veces el complemento del fondo por el complemento del color superior: screen, duplicado.', 'Un color superior de cincuenta por ciento de gris es el elemento neutro: ambas mitades devuelven el fondo intacto en ese valor.'], ['La duplicación es lo que hace que la soldadura se encuentre en el medio: multiply solo arrastraría un fondo gris medio hacia abajo y screen solo lo levantaría, pero las formas duplicadas coinciden exactamente en la costura.', 'Pon el fondo en cincuenta por ciento y la mitad inferior da dos veces un medio por el color superior: el propio color superior; la mitad superior llega al mismo valor desde el otro lado.', 'Pon en cambio el color superior en cincuenta por ciento de gris, y la mitad inferior da dos veces el fondo por un medio: el propio fondo; la mitad superior da uno menos dos veces el complemento del fondo por un medio: también el fondo.', 'Así, la costura pertenece al fondo y el valor invisible a la capa superior: dos cincuenta por ciento diferentes, dos trabajos diferentes.'], ['Como elige el fondo, overlay oscurece y aclara en la misma imagen: las regiones oscuras del fondo se multiplican hacia el negro, mientras las regiones claras pasan por screen hacia el blanco.', 'El contraste sube por tanto alrededor del gris medio propio del fondo: las sombras se profundizan y las luces se aclaran al alejarse de él, mientras el propio medio queda anclado bajo una capa neutra.', 'Por eso los editores recurren a overlay como el modo de contraste: una sola capa puede profundizar las sombras y levantar las luces de la fotografía que hay debajo, en una sola pasada.', 'Y como la prueba se repite por canal, un canal de un color saturado puede multiplicarse mientras otro pasa por screen, así que los matices se mueven tanto como los tonos.'], ['Overlay es separable: cada canal se suelda solo, sin ayuda tomada del color entero, a diferencia de la familia no separable de hue, saturation, color y luminosity, terminada justo antes de los modos de encuesta.', 'Los editores lo exponen casi en todas partes donde lo hace la web: está en la lista de fusión del PDF y en la especificación de la web, y en el estante de contraste de Photoshop, GIMP, Krita y sus parientes.', 'Photoshop, sin embargo, mantiene overlay fuera de su modo de treinta y dos bits: su lista actual de treinta y dos bits va de normal y dissolve, pasando por multiply y lighten, hasta difference y los modos por componentes, y overlay no está en ella.', 'La razón HDR es la costura: una mitad es una dirección en el rango antiguo, así que donde casi cada canal del fondo vive por encima de un medio, la soldadura degenera hacia screen duplicado: las constantes no viajan.', 'A continuación, la misma soldadura suaviza sus bordes y aprende un toque más gentil.', 'Soft Light.']]
IT = [['Screen schiariva tutto ciò che toccava; overlay prende screen come uno dei suoi due genitori e lo salda a multiply, il genitore oscurante dell’inizio di questo atlante.', 'La saldatura è indicizzata sullo sfondo: dove un canale dello sfondo è al cinquanta per cento o sotto, il risultato è due volte lo sfondo per il colore superiore — multiply, raddoppiato.', 'Dove lo sfondo è sopra il cinquanta per cento, il risultato è uno meno due volte il complemento dello sfondo per il complemento del colore superiore — screen, raddoppiato.', 'Un colore superiore di cinquanta per cento di grigio è l’elemento neutro: entrambe le metà restituiscono lo sfondo intatto a quel valore.'], ['Il raddoppio è ciò che fa incontrare la saldatura nel mezzo: multiply da solo trascinerebbe uno sfondo grigio medio in giù e screen da solo lo solleverebbe, ma le forme raddoppiate concordano esattamente alla cucitura.', 'Imposta lo sfondo al cinquanta per cento e la metà inferiore dà due volte un mezzo per il colore superiore — il colore superiore stesso; la metà superiore raggiunge lo stesso valore dall’altro lato.', 'Imposta invece il colore superiore al cinquanta per cento di grigio, e la metà inferiore dà due volte lo sfondo per un mezzo — lo sfondo stesso; la metà superiore dà uno meno due volte il complemento dello sfondo per un mezzo — anche lo sfondo.', 'La cucitura appartiene quindi allo sfondo e il valore invisibile allo strato superiore — due cinquanta per cento diversi, due lavori diversi.'], ['Poiché sceglie lo sfondo, overlay scurisce e schiarisce nella stessa immagine: le regioni scure dello sfondo vengono moltiplicate verso il nero, mentre le regioni chiare passano per screen verso il bianco.', 'Il contrasto sale quindi intorno al grigio medio proprio dello sfondo: le ombre si approfondiscono e le alte luci si schiariscono allontanandosi da esso, mentre il mezzo stesso resta ancorato sotto un sopra neutro.', 'Ecco perché gli editor scelgono overlay come modo del contrasto: un solo strato può approfondire le ombre e sollevare le alte luci della fotografia sottostante, in un solo passaggio.', 'E poiché il test si ripete per canale, un canale di un colore saturo può essere moltiplicato mentre un altro passa per screen, così le tinte si muovono quanto i toni.'], ['Overlay è separabile: ogni canale è saldato da solo, senza aiuto preso dal colore intero — a differenza della famiglia non separabile di hue, saturation, color e luminosity, conclusa appena prima dei modi di indagine.', 'Gli editor lo espongono quasi ovunque lo faccia il web: è nell’elenco di fusione del PDF e nella specifica del web, e sullo scaffale del contrasto di Photoshop, GIMP, Krita e dei loro simili.', 'Photoshop tiene comunque overlay fuori dal suo modo a trentadue bit: il suo elenco attuale a trentadue bit va da normal e dissolve, passando per multiply e lighten, fino a difference e ai modi per componenti, e overlay non c’è.', 'La ragione HDR è la cucitura: una metà è un indirizzo nel vecchio intervallo, quindi dove quasi ogni canale dello sfondo vive sopra un mezzo, la saldatura degenera verso screen raddoppiato — le costanti non viaggiano.', 'Poi, la stessa saldatura ammorbidisce i suoi bordi e impara un tocco più gentile.', 'Soft Light.']]
PT_BR = [['Screen clareava tudo o que tocava; overlay toma screen como um de seus dois pais e o solda ao multiply, o pai escurecedor do começo deste atlas.', 'A solda é indexada pelo fundo: onde um canal do fundo está em cinquenta por cento ou abaixo, o resultado é duas vezes o fundo vezes a cor superior — multiply, dobrado.', 'Onde o fundo está acima de cinquenta por cento, o resultado é um menos duas vezes o complemento do fundo vezes o complemento da cor superior — screen, dobrado.', 'Uma cor superior de cinquenta por cento de cinza é o elemento neutro: as duas metades devolvem o fundo intacto nesse valor.'], ['A dobra é o que faz a solda se encontrar no meio: multiply sozinho arrastaria um fundo cinza médio para baixo e screen sozinho o levantaria, mas as formas dobradas concordam exatamente na costura.', 'Ponha o fundo em cinquenta por cento e a metade inferior dá duas vezes um meio vezes a cor superior — a própria cor superior; a metade superior chega ao mesmo valor pelo outro lado.', 'Ponha em vez disso a cor superior em cinquenta por cento de cinza, e a metade inferior dá duas vezes o fundo vezes um meio — o próprio fundo; a metade superior dá um menos duas vezes o complemento do fundo vezes um meio — também o fundo.', 'A costura pertence, assim, ao fundo, e o valor invisível à camada superior — dois cinquenta por cento diferentes, dois trabalhos diferentes.'], ['Como quem escolhe é o fundo, overlay escurece e clareia na mesma imagem: as regiões escuras do fundo são multiplicadas rumo ao preto, enquanto as regiões claras passam por screen rumo ao branco.', 'O contraste sobe, portanto, em torno do cinza médio próprio do fundo: as sombras se aprofundam e os realces clareiam ao se afastar dele, enquanto o próprio meio fica ancorado sob um topo neutro.', 'É por isso que os editores recorrem ao overlay como o modo de contraste: uma única camada pode aprofundar as sombras e levantar os realces da fotografia abaixo dela, em uma só passagem.', 'E como o teste se repete por canal, um canal de uma cor saturada pode ser multiplicado enquanto outro passa por screen, então os matizes se movem tanto quanto os tons.'], ['Overlay é separável: cada canal é soldado sozinho, sem ajuda tomada da cor inteira — diferente da família não separável de hue, saturation, color e luminosity, concluída logo antes dos modos de levantamento.', 'Os editores o expõem em quase todos os lugares onde a web o faz: ele está na lista de mesclagem do PDF e na especificação da web, e na prateleira de contraste do Photoshop, do GIMP, do Krita e de seus parentes.', 'O Photoshop, no entanto, mantém o overlay fora de seu modo de trinta e dois bits: sua lista atual de trinta e dois bits vai de normal e dissolve, passando por multiply e lighten, até difference e os modos por componentes, e o overlay não está nela.', 'A razão HDR é a costura: uma metade é um endereço na faixa antiga, então onde quase cada canal do fundo vive acima de um meio, a solda degenera rumo ao screen dobrado — as constantes não viajam.', 'A seguir, a mesma solda suaviza suas bordas e aprende um toque mais gentil.', 'Soft Light.']]
PT_PT = [['Screen clareava tudo aquilo em que tocava; overlay toma screen como um dos seus dois pais e solda-o ao multiply, o pai escurecedor do início deste atlas.', 'A solda é indexada ao fundo: onde um canal do fundo está em cinquenta por cento ou abaixo, o resultado é duas vezes o fundo vezes a cor superior — multiply, dobrado.', 'Onde o fundo está acima de cinquenta por cento, o resultado é dado por um menos duas vezes o complemento do fundo vezes o complemento da cor superior — screen, dobrado.', 'Uma cor superior de cinquenta por cento de cinzento é o elemento neutro: as duas metades devolvem o fundo intacto nesse valor.'], ['A dobra é o que faz a solda encontrar-se no meio: multiply sozinho arrastaria um fundo cinzento médio para baixo e screen sozinho levantá-lo-ia, mas as formas dobradas concordam exactamente na costura.', 'Ponha-se o fundo em cinquenta por cento e a metade inferior dá duas vezes um meio vezes a cor superior — a própria cor superior; a metade superior chega ao mesmo valor pelo outro lado.', 'Ponha-se antes a cor superior em cinquenta por cento de cinzento, e a metade inferior dá duas vezes o fundo vezes um meio — o próprio fundo; a metade superior dá um menos duas vezes o complemento do fundo vezes um meio — também o fundo.', 'A costura pertence, pois, ao fundo, e o valor invisível à camada superior — dois cinquenta por cento diferentes, dois trabalhos diferentes.'], ['Como quem escolhe é o fundo, overlay escurece e clareia na mesma imagem: as regiões escuras do fundo são multiplicadas rumo ao preto, enquanto as regiões claras passam por screen rumo ao branco.', 'O contraste sobe, portanto, em torno do cinzento médio próprio do fundo: as sombras aprofundam-se e os realces clareiam ao afastar-se dele, enquanto o próprio meio fica ancorado sob um topo neutro.', 'É por isso que os editores recorrem ao overlay como o modo de contraste: uma única camada pode aprofundar as sombras e levantar os realces da fotografia abaixo dela, numa só passagem.', 'E como o teste se repete por canal, um canal de uma cor saturada pode ser multiplicado enquanto outro passa por screen, pelo que os matizes se movem tanto quanto os tons.'], ['Overlay é separável: cada canal é soldado sozinho, sem ajuda tomada da cor inteira — ao contrário da família não separável de hue, saturation, color e luminosity, concluída logo antes dos modos de levantamento.', 'Os editores expõem-no em quase todos os lugares onde a web o faz: consta da lista de fusão do PDF e da especificação da web, e da prateleira de contraste do Photoshop, do GIMP, do Krita e dos seus semelhantes.', 'O Photoshop, contudo, mantém o overlay fora do seu modo de trinta e dois bits: a sua lista actual de trinta e dois bits vai de normal e dissolve, passando por multiply e lighten, até difference e aos modos por componentes, e o overlay não consta dela.', 'A razão HDR é a costura: uma metade é um endereço na gama antiga, pelo que onde quase cada canal do fundo vive acima de um meio, a solda degenera rumo ao screen dobrado — as constantes não viajam.', 'A seguir, a mesma solda suaviza as suas bordas e aprende um toque mais suave.', 'Soft Light.']]
ZH = [['Screen 把它接触到的一切都提亮了；overlay 把 screen 取作它的两个父模式之一，并把它与 multiply 焊接起来——multiply 是这个图集开头那个使颜色变暗的父模式。', '这道焊缝以背景为索引：当一个背景通道处于百分之五十或以下时，结果是背景乘以顶层颜色的两倍——multiply，加倍。', '当背景高于百分之五十时，结果是一减去背景补数乘以顶层颜色补数的两倍——screen，加倍。', '百分之五十灰的顶层颜色是中性元素：两个半边在这个值上都把背景原封不动地交还。'], ['加倍正是让焊缝在中间相遇的原因：单独的 multiply 会把中灰背景向下拉，单独的 screen 会把它抬起来，但加倍后的两种形式在焊缝处恰好一致。', '把背景设为百分之五十，下半边给出两倍的二分之一乘以顶层颜色——就是顶层颜色本身；上半边从另一侧到达同一个值。', '改为把顶层颜色设为百分之五十灰，下半边给出两倍的背景乘以二分之一——就是背景本身；上半边给出一减去背景补数乘以二分之一的两倍——也是背景。', '所以焊缝属于背景，不可见的值属于顶层——两个不同的百分之五十，做着两件不同的事。'], ['因为由背景来选择，overlay 在同一幅画面中既变暗又提亮：背景的暗区被乘向黑色，而亮区通过 screen 走向白色。', '因此对比度围绕背景自身的中灰上升：阴影加深，高光在远离中灰时变亮，而中间本身在中性顶层之下保持锚定。', '这就是编辑者把 overlay 当作对比度模式的原因：一层就能在一次操作中加深下方照片的阴影并抬起它的高光。', '而且由于测试按通道重复，一个饱和颜色的一个通道可以被乘，而另一个通道通过 screen，所以色相和色调一样都会移动。'], ['Overlay 是可分离的：每个通道都独自焊接，不从整体颜色借用任何辅助量——不同于在这个图集里刚在调查模式之前结束的 hue、saturation、color 和 luminosity 的不可分离家族。', '编辑器几乎在 web 提供的所有地方都提供它：它在 PDF 的混合列表和 web 规范中，也在 Photoshop、GIMP、Krita 及其同类的对比度货架上。', '然而 Photoshop 把 overlay 排除在其三十二位模式之外：它当前的三十二位列表从 normal 和 dissolve 经 multiply 和 lighten 到 difference 和分量模式，而 overlay 不在其中。', 'HDR 的原因是焊缝：一半是旧范围中的一个地址，所以在几乎每个背景通道都生活在二分之一以上的地方，焊缝退化为加倍的 screen——常数不会旅行。', '接下来，同一道焊缝柔化它的边缘，学会更温柔的触感。', 'Soft Light。']]
PA = [['Screen ਨੇ ਜੋ ਵੀ ਛੂਹਿਆ ਸਭ ਹਲਕਾ ਕੀਤਾ; overlay, screen ਨੂੰ ਆਪਣੇ ਦੋ ਮਾਪਿਆਂ ਵਿੱਚੋਂ ਇੱਕ ਲੈਂਦਾ ਹੈ ਅਤੇ ਇਸ ਨੂੰ multiply ਨਾਲ ਵੇਲਡ ਕਰਦਾ ਹੈ, ਇਸ ਐਟਲਸ ਦੀ ਸ਼ੁਰੂਆਤ ਵਾਲਾ ਹਨੇਰਾ ਕਰਨ ਵਾਲਾ ਮਾਪਾ।', 'ਵੇਲਡ ਬੈਕਡ੍ਰੌਪ ਤੇ ਕੁੰਜੀਬੱਧ ਹੈ: ਜਿੱਥੇ ਕੋਈ ਬੈਕਡ੍ਰੌਪ ਚੈਨਲ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੇ ਜਾਂ ਹੇਠਾਂ ਹੈ, ਨਤੀਜਾ ਹੈ ਦੋ ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ ਗੁਣਾ ਉੱਪਰਲਾ ਰੰਗ — multiply, ਦੁੱਗਣਾ।', 'ਜਿੱਥੇ ਬੈਕਡ੍ਰੌਪ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਉੱਪਰ ਹੈ, ਨਤੀਜਾ ਹੈ ਇੱਕ ਘਟਾਓ ਦੋ ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ ਦਾ ਪੂਰਕ ਗੁਣਾ ਉੱਪਰਲੇ ਰੰਗ ਦਾ ਪੂਰਕ — screen, ਦੁੱਗਣਾ।', 'ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਦਾ ਉੱਪਰਲਾ ਰੰਗ ਨਿਰਪੱਖ ਤੱਤ ਹੈ: ਦੋਵੇਂ ਅੱਧ ਉਸ ਮੁੱਲ ਤੇ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਅਛੂਤਾ ਵਾਪਸ ਕਰਦੇ ਹਨ।'], ['ਦੁੱਗਣਾ ਕਰਨਾ ਹੀ ਵੇਲਡ ਨੂੰ ਵਿਚਕਾਰ ਮਿਲਾਉਂਦਾ ਹੈ: ਇਕੱਲਾ multiply ਮੱਧ-ਸਲੇਟੀ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਥੱਲੇ ਖਿੱਚੇਗਾ ਅਤੇ ਇਕੱਲਾ screen ਇਸ ਨੂੰ ਚੁੱਕੇਗਾ, ਪਰ ਦੁੱਗਣੇ ਰੂਪ ਸੀਮ ਤੇ ਬਿਲਕੁਲ ਸਹਿਮਤ ਹੁੰਦੇ ਹਨ।', 'ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੇ ਰੱਖੋ ਅਤੇ ਹੇਠਲਾ ਅੱਧ ਦਿੰਦਾ ਹੈ ਦੋ ਗੁਣਾ ਅੱਧਾ ਗੁਣਾ ਉੱਪਰਲਾ ਰੰਗ — ਖੁਦ ਉੱਪਰਲਾ ਰੰਗ; ਉੱਪਰਲਾ ਅੱਧ ਦੂਜੇ ਪਾਸੇ ਤੋਂ ਉਸੇ ਮੁੱਲ ਤੇ ਪਹੁੰਚਦਾ ਹੈ।', 'ਇਸ ਦੀ ਥਾਂ ਉੱਪਰਲੇ ਰੰਗ ਨੂੰ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਤੇ ਰੱਖੋ, ਅਤੇ ਹੇਠਲਾ ਅੱਧ ਦਿੰਦਾ ਹੈ ਦੋ ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ ਗੁਣਾ ਅੱਧਾ — ਖੁਦ ਬੈਕਡ੍ਰੌਪ; ਉੱਪਰਲਾ ਅੱਧ ਦਿੰਦਾ ਹੈ ਇੱਕ ਘਟਾਓ ਦੋ ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ ਦਾ ਪੂਰਕ ਗੁਣਾ ਅੱਧਾ — ਉਹ ਵੀ ਬੈਕਡ੍ਰੌਪ।', 'ਸੋ ਸੀਮ ਬੈਕਡ੍ਰੌਪ ਦੀ ਹੈ ਅਤੇ ਅਦਿੱਖ ਮੁੱਲ ਉੱਪਰਲੀ ਪਰਤ ਦਾ — ਦੋ ਵੱਖਰੇ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ, ਦੋ ਵੱਖਰੇ ਕੰਮ।'], ['ਕਿਉਂਕਿ ਬੈਕਡ੍ਰੌਪ ਚੁਣਦਾ ਹੈ, overlay ਇੱਕੋ ਤਸਵੀਰ ਵਿੱਚ ਹਨੇਰਾ ਅਤੇ ਹਲਕਾ ਦੋਵੇਂ ਕਰਦਾ ਹੈ: ਬੈਕਡ੍ਰੌਪ ਦੇ ਹਨੇਰੇ ਖੇਤਰ ਕਾਲੇ ਵੱਲ ਗੁਣਾ ਹੁੰਦੇ ਹਨ, ਜਦਕਿ ਚਮਕਦਾਰ ਖੇਤਰ screen ਰਾਹੀਂ ਚਿੱਟੇ ਵੱਲ ਜਾਂਦੇ ਹਨ।', 'ਇਸ ਲਈ ਕੰਟ੍ਰਾਸਟ ਬੈਕਡ੍ਰੌਪ ਦੇ ਆਪਣੇ ਮੱਧ ਸਲੇਟੀ ਦੁਆਲੇ ਵਧਦਾ ਹੈ: ਪਰਛਾਵੇਂ ਡੂੰਘੇ ਹੁੰਦੇ ਹਨ ਅਤੇ ਹਾਈਲਾਈਟਾਂ ਇਸ ਤੋਂ ਦੂਰ ਹੁੰਦਿਆਂ ਚਮਕਦੀਆਂ ਹਨ, ਜਦਕਿ ਖੁਦ ਵਿਚਕਾਰ ਨਿਰਪੱਖ ਉੱਪਰਲੀ ਪਰਤ ਹੇਠਾਂ ਸਥਿਰ ਰਹਿੰਦਾ ਹੈ।', 'ਇਸੇ ਲਈ ਸੰਪਾਦਕ overlay ਨੂੰ ਕੰਟ੍ਰਾਸਟ ਮੋਡ ਵਜੋਂ ਚੁਣਦੇ ਹਨ: ਇੱਕੋ ਪਰਤ ਇੱਕੋ ਵਾਰ ਵਿੱਚ ਹੇਠਲੀ ਫੋਟੋ ਦੇ ਪਰਛਾਵਿਆਂ ਨੂੰ ਡੂੰਘਾ ਅਤੇ ਹਾਈਲਾਈਟਾਂ ਨੂੰ ਚੁੱਕ ਸਕਦੀ ਹੈ।', 'ਅਤੇ ਕਿਉਂਕਿ ਟੈਸਟ ਹਰ ਚੈਨਲ ਤੇ ਦੁਹਰਾਇਆ ਜਾਂਦਾ ਹੈ, ਇੱਕ ਸੰਤ੍ਰਿਪਤ ਰੰਗ ਦਾ ਇੱਕ ਚੈਨਲ ਗੁਣਾ ਹੋ ਸਕਦਾ ਹੈ ਜਦਕਿ ਦੂਜਾ screen ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ, ਇਸ ਲਈ ਰੰਗਤਾਂ ਟੋਨਾਂ ਵਾਂਗ ਹੀ ਹਿੱਲਦੀਆਂ ਹਨ।'], ['Overlay ਵੱਖਰਾ ਹੋਣ ਯੋਗ ਹੈ: ਹਰ ਚੈਨਲ ਆਪਣੇ ਆਪ ਵੇਲਡ ਹੁੰਦਾ ਹੈ, ਪੂਰੇ ਰੰਗ ਤੋਂ ਕੋਈ ਸਹਾਇਕ ਨਹੀਂ ਲਿਆ ਜਾਂਦਾ — ਉਸ ਅਵੱਖਰੇ ਪਰਿਵਾਰ ਤੋਂ ਉਲਟ, hue, saturation, color ਅਤੇ luminosity, ਜੋ ਸਰਵੇਖਣ ਮੋਡਾਂ ਤੋਂ ਠੀਕ ਪਹਿਲਾਂ ਖਤਮ ਹੋਇਆ।', 'ਸੰਪਾਦਕ ਇਸ ਨੂੰ ਲਗਭਗ ਹਰ ਥਾਂ ਦਿੰਦੇ ਹਨ ਜਿੱਥੇ ਵੈੱਬ ਦਿੰਦਾ ਹੈ: ਇਹ PDF ਦੀ ਮਿਸ਼ਰਣ ਸੂਚੀ ਅਤੇ ਵੈੱਬ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਵਿੱਚ ਹੈ, ਅਤੇ Photoshop, GIMP, Krita ਅਤੇ ਉਹਨਾਂ ਦੇ ਸਾਥੀਆਂ ਦੀ ਕੰਟ੍ਰਾਸਟ ਸ਼ੈਲਫ ਤੇ।', 'ਫਿਰ ਵੀ Photoshop overlay ਨੂੰ ਆਪਣੇ ਬੱਤੀ-ਬਿਟ ਮੋਡ ਤੋਂ ਬਾਹਰ ਰੱਖਦਾ ਹੈ: ਇਸ ਦੀ ਮੌਜੂਦਾ ਬੱਤੀ-ਬਿਟ ਸੂਚੀ normal ਅਤੇ dissolve ਤੋਂ multiply ਅਤੇ lighten ਰਾਹੀਂ difference ਅਤੇ ਕੰਪੋਨੈਂਟ ਮੋਡਾਂ ਤੱਕ ਜਾਂਦੀ ਹੈ, ਅਤੇ overlay ਇਸ ਵਿੱਚ ਨਹੀਂ ਹੈ।', 'HDR ਦਾ ਕਾਰਨ ਸੀਮ ਹੈ: ਇੱਕ ਅੱਧ ਪੁਰਾਣੀ ਰੇਂਜ ਵਿੱਚ ਇੱਕ ਪਤਾ ਹੈ, ਇਸ ਲਈ ਜਿੱਥੇ ਲਗਭਗ ਹਰ ਬੈਕਡ੍ਰੌਪ ਚੈਨਲ ਅੱਧੇ ਤੋਂ ਉੱਪਰ ਰਹਿੰਦਾ ਹੈ, ਵੇਲਡ ਦੁੱਗਣੇ screen ਵੱਲ ਖਰਾਬ ਹੋ ਜਾਂਦੀ ਹੈ — ਸਥਿਰਾਂਕ ਯਾਤਰਾ ਨਹੀਂ ਕਰਦੇ।', 'ਅੱਗੇ, ਉਹੀ ਵੇਲਡ ਆਪਣੇ ਕਿਨਾਰੇ ਨਰਮ ਕਰਦੀ ਹੈ ਅਤੇ ਇੱਕ ਕੋਮਲ ਛੋਹ ਸਿੱਖਦੀ ਹੈ।', 'Soft Light।']]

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
        with open(os.path.join(SUBS, f"overlay.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "overlay.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Backdrop Decides', 2: 'Doubled, at the Seam', 3: 'Contrast Around the Middle', 4: 'Everywhere but Thirty-Two-Bit'}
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
