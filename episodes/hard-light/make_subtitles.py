"""Subtitles for the Hard Light episode — What is Hard Light?

Created Dec 30, 2026, with the episode (Ep158 of the 172-episode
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

Outputs: subtitles/hard-light.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/hard-light.en.studio.srt (English, pre-shifted by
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


# Hard Light (Ep158) subtitle translations — sentence-aligned
# to the English beats (5/5/4/6). Machine drafts for owner review.
FR = [['Overlay demandait à l’arrière-plan quelle moitié de la soudure utiliser.', 'Hard light demande plutôt à la couche supérieure.', 'Là où un canal supérieur est à cinquante pour cent ou en dessous, le résultat est deux fois l’arrière-plan fois la couleur supérieure — multiply, doublé, comme la moitié inférieure d’overlay le calculait.', 'Là où le canal supérieur est au-dessus de cinquante pour cent, le résultat est un moins deux fois le complément de l’arrière-plan fois le complément de la couleur supérieure — screen, doublé.', 'Cinquante pour cent de gris est de nouveau l’élément neutre : une couleur supérieure au gris moyen rend l’arrière-plan intact depuis les deux moitiés de la soudure.'], ['Ce seul changement de décideur produit l’identité la plus nette de cet atlas : hard light avec un arrière-plan et une couleur supérieure égale overlay avec les deux mêmes couches échangées.', 'Lisez la règle d’overlay avec les couches échangées et le test de l’arrière-plan devient un test de la couche supérieure, terme pour terme, sans rien de reste.', 'Les deux épisodes sont donc une seule formule lue par les deux bouts opposés — overlay laisse la photographie choisir, et hard light laisse choisir la couche posée dessus.', 'Même l’élément neutre survit à l’échange, et c’est pourquoi cinquante pour cent de gris calme les deux modes exactement de la même façon.', 'Et l’identité vaut canal par canal, pas seulement pour les couleurs entières.'], ['Parce que la couche supérieure choisit, hard light est plus dur : Adobe le présente comme un projecteur dur projeté à travers la couche supérieure, et l’arithmétique mérite la métaphore.', 'Une couleur supérieure sombre multiplie l’arrière-plan vers le bas avec une force doublée, tandis qu’une couleur supérieure claire le passe par screen vers le haut tout aussi fort, et le gris moyen seul le laisse tranquille.', 'Les éditeurs mettent cette force au travail pratique : une couche hard light grise portant une texture ou un grain imprime son motif dans la photographie en dessous, sombre et claire à la fois.', 'Le même truc, nourri d’une copie floue ou inversée de l’image elle-même, est un geste classique d’accentuation, parce que la soudure exagère chaque différence locale qu’on lui donne.'], ['Hard light est séparable, comme overlay : une soudure par canal sans aide de la couleur entière, loin des modes non séparables visités juste avant l’ensemble d’enquête.', 'Il figure dans la liste de fusion du PDF et dans la spécification du web à côté d’overlay, et sur les étagères de Photoshop, GIMP, Krita et des éditeurs qui les reflètent.', 'Photoshop le garde quand même hors du mode trente-deux bits : la liste trente-deux bits actuelle nomme normal, dissolve, darken, multiply, lighten, linear dodge, difference, hue, saturation, color et luminosity — et hard light n’en fait pas partie.', 'Son histoire HDR est celle d’overlay, vue depuis l’autre siège : la couture à cinquante pour cent est une adresse dans l’ancienne plage, donc les couches supérieures HDR vivent presque entièrement au-dessus et la soudure dégénère vers screen doublé — les constantes ne voyagent pas.', 'Avec hard light, l’étagère est complète : vingt-cinq modes, du tirage au sort de dissolve à cette dernière soudure, chacun une réponse différente à ce que deux couches devraient faire ensemble.', 'Working Color Space.']]
ES = [['Overlay preguntaba al fondo qué mitad de la soldadura usar.', 'Hard light pregunta en cambio a la capa superior.', 'Donde un canal superior está en cincuenta por ciento o por debajo, el resultado es dos veces el fondo por el color superior: multiply, duplicado, como lo calculaba la mitad inferior de overlay.', 'Donde el canal superior está por encima del cincuenta por ciento, el resultado es uno menos dos veces el complemento del fondo por el complemento del color superior: screen, duplicado.', 'El cincuenta por ciento de gris es otra vez el elemento neutro: un color superior en gris medio devuelve el fondo intacto desde ambas mitades de la soldadura.'], ['Ese único cambio de quién decide produce la identidad más nítida de este atlas: hard light con un fondo y un color superior iguala a overlay con las mismas dos capas intercambiadas.', 'Lee la regla de overlay con las capas intercambiadas y la prueba del fondo se vuelve una prueba de la capa superior, término a término, sin que sobre nada.', 'Los dos episodios son por tanto una sola fórmula leída desde extremos opuestos: overlay deja elegir a la fotografía, y hard light deja elegir a la capa puesta encima.', 'Incluso el elemento neutro sobrevive al intercambio, y por eso el cincuenta por ciento de gris calma ambos modos exactamente igual.', 'Y la identidad vale canal por canal, no solo para colores enteros.'], ['Como elige la capa superior, hard light es más duro: Adobe lo presenta como un foco áspero proyectado a través de la capa superior, y la aritmética se gana la metáfora.', 'Un color superior oscuro multiplica el fondo hacia abajo con fuerza duplicada, mientras un color superior claro lo pasa por screen hacia arriba con la misma fuerza, y el gris medio solo lo deja en paz.', 'Los editores ponen esa fuerza a trabajar en la práctica: una capa hard light gris que lleva textura o grano estampa su patrón en la fotografía de debajo, oscuro y claro a la vez.', 'El mismo truco, alimentado con una copia borrosa o invertida de la propia imagen, es un movimiento clásico de enfoque, porque la soldadura exagera cada diferencia local que se le entrega.'], ['Hard light es separable, como overlay: una soldadura por canal sin ayuda del color entero, lejos de los modos no separables visitados justo antes del conjunto de encuesta.', 'Está en la lista de fusión del PDF y en la especificación de la web junto a overlay, y en los estantes de Photoshop, GIMP, Krita y los editores que los reflejan.', 'Photoshop aun así lo mantiene fuera del modo de treinta y dos bits: la lista actual de treinta y dos bits nombra normal, dissolve, darken, multiply, lighten, linear dodge, difference, hue, saturation, color y luminosity, y hard light no está entre ellos.', 'Su historia HDR es la de overlay, desde el otro asiento: la costura en cincuenta por ciento es una dirección en el rango antiguo, así que las capas superiores HDR viven casi por completo por encima de ella y la soldadura degenera hacia screen duplicado: las constantes no viajan.', 'Con hard light, el estante está completo: veinticinco modos, desde el cara o cruz de dissolve hasta esta última soldadura, cada uno una respuesta diferente a lo que dos capas deberían hacer juntas.', 'Working Color Space.']]
IT = [['Overlay chiedeva allo sfondo quale metà della saldatura usare.', 'Hard light chiede invece allo strato superiore.', 'Dove un canale superiore è al cinquanta per cento o sotto, il risultato è due volte lo sfondo per il colore superiore — multiply, raddoppiato, come lo calcolava la metà inferiore di overlay.', 'Dove il canale superiore è sopra il cinquanta per cento, il risultato è uno meno due volte il complemento dello sfondo per il complemento del colore superiore — screen, raddoppiato.', 'Il cinquanta per cento di grigio è di nuovo l’elemento neutro: un colore superiore al grigio medio restituisce lo sfondo intatto da entrambe le metà della saldatura.'], ['Quel solo cambiamento di chi decide produce l’identità più netta di questo atlante: hard light con uno sfondo e un colore superiore eguaglia overlay con gli stessi due strati scambiati.', 'Leggi la regola di overlay con gli strati scambiati e il test dello sfondo diventa un test dello strato superiore, termine per termine, senza resti.', 'I due episodi sono quindi una sola formula letta dalle estremità opposte — overlay lascia scegliere alla fotografia, e hard light lascia scegliere allo strato posato sopra.', 'Perfino l’elemento neutro sopravvive allo scambio, ed è perché il cinquanta per cento di grigio calma entrambi i modi esattamente allo stesso modo.', 'E l’identità vale canale per canale, non solo per i colori interi.'], ['Poiché sceglie lo strato superiore, hard light è più duro: Adobe lo presenta come un riflettore aspro proiettato attraverso lo strato superiore, e l’aritmetica si merita la metafora.', 'Un colore superiore scuro moltiplica lo sfondo in giù con forza raddoppiata, mentre un colore superiore chiaro lo passa per screen in su con altrettanta forza, e il grigio medio da solo lo lascia in pace.', 'Gli editor mettono quella forza al lavoro pratico: uno strato hard light grigio che porta una texture o una grana stampa il suo motivo nella fotografia sottostante, scuro e chiaro insieme.', 'Lo stesso trucco, nutrito con una copia sfocata o invertita dell’immagine stessa, è una classica mossa di nitidezza, perché la saldatura esagera ogni differenza locale che le viene data.'], ['Hard light è separabile, come overlay: una saldatura per canale senza aiuto dal colore intero, lontano dai modi non separabili visitati appena prima dell’insieme di indagine.', 'È nell’elenco di fusione del PDF e nella specifica del web accanto a overlay, e sugli scaffali di Photoshop, GIMP, Krita e degli editor che li rispecchiano.', 'Photoshop lo tiene comunque fuori dal modo a trentadue bit: l’elenco attuale a trentadue bit nomina normal, dissolve, darken, multiply, lighten, linear dodge, difference, hue, saturation, color e luminosity — e hard light non è tra loro.', 'La sua storia HDR è quella di overlay, dall’altro sedile: la cucitura al cinquanta per cento è un indirizzo nel vecchio intervallo, quindi gli strati superiori HDR vivono quasi interamente sopra di essa e la saldatura degenera verso screen raddoppiato — le costanti non viaggiano.', 'Con hard light, lo scaffale è completo: venticinque modi, dal lancio di moneta di dissolve a quest’ultima saldatura, ognuno una risposta diversa a ciò che due strati dovrebbero fare insieme.', 'Working Color Space.']]
PT_BR = [['Overlay perguntava ao fundo qual metade da solda usar.', 'Hard light pergunta, em vez disso, à camada superior.', 'Onde um canal superior está em cinquenta por cento ou abaixo, o resultado é duas vezes o fundo vezes a cor superior — multiply, dobrado, como a metade inferior do overlay calculava.', 'Onde o canal superior está acima de cinquenta por cento, o resultado é um menos duas vezes o complemento do fundo vezes o complemento da cor superior — screen, dobrado.', 'Cinquenta por cento de cinza é de novo o elemento neutro: uma cor superior em cinza médio devolve o fundo intacto a partir das duas metades da solda.'], ['Essa única mudança de quem decide produz a identidade mais nítida deste atlas: hard light com um fundo e uma cor superior iguala o overlay com as mesmas duas camadas trocadas.', 'Leia a regra do overlay com as camadas trocadas e o teste do fundo vira um teste da camada superior, termo a termo, sem sobrar nada.', 'Os dois episódios são, portanto, uma só fórmula lida de extremos opostos — o overlay deixa a fotografia escolher, e o hard light deixa escolher a camada posta por cima.', 'Até o elemento neutro sobrevive à troca, e é por isso que cinquenta por cento de cinza acalma os dois modos exatamente do mesmo jeito.', 'E a identidade vale canal por canal, não apenas para cores inteiras.'], ['Como quem escolhe é a camada superior, hard light é mais duro: a Adobe o apresenta como um holofote áspero projetado através da camada superior, e a aritmética merece a metáfora.', 'Uma cor superior escura multiplica o fundo para baixo com força dobrada, enquanto uma cor superior clara o passa por screen para cima com a mesma força, e o cinza médio sozinho o deixa em paz.', 'Os editores põem essa força para trabalhar na prática: uma camada hard light cinza carregando textura ou grão carimba seu padrão na fotografia abaixo, escuro e claro ao mesmo tempo.', 'O mesmo truque, alimentado com uma cópia borrada ou invertida da própria imagem, é um movimento clássico de nitidez, porque a solda exagera cada diferença local que lhe é entregue.'], ['Hard light é separável, como o overlay: uma solda por canal sem ajuda da cor inteira, longe dos modos não separáveis visitados logo antes do conjunto de levantamento.', 'Ele está na lista de mesclagem do PDF e na especificação da web ao lado do overlay, e nas prateleiras do Photoshop, do GIMP, do Krita e dos editores que os espelham.', 'O Photoshop ainda assim o mantém fora do modo de trinta e dois bits: a lista atual de trinta e dois bits nomeia normal, dissolve, darken, multiply, lighten, linear dodge, difference, hue, saturation, color e luminosity — e o hard light não está entre eles.', 'Sua história HDR é a do overlay, do outro assento: a costura em cinquenta por cento é um endereço na faixa antiga, então as camadas superiores HDR vivem quase inteiramente acima dela e a solda degenera rumo ao screen dobrado — as constantes não viajam.', 'Com o hard light, a prateleira está completa: vinte e cinco modos, do cara ou coroa do dissolve a esta última solda, cada um uma resposta diferente ao que duas camadas deveriam fazer juntas.', 'Working Color Space.']]
PT_PT = [['Overlay perguntava ao fundo qual a metade da solda a usar.', 'Hard light pergunta antes à camada superior.', 'Onde um canal superior está em cinquenta por cento ou abaixo, o resultado é duas vezes o fundo vezes a cor superior — multiply, dobrado, tal como a metade inferior do overlay a calculava.', 'Onde o canal superior está acima de cinquenta por cento, o resultado é dado por um menos duas vezes o complemento do fundo vezes o complemento da cor superior — screen, dobrado.', 'Cinquenta por cento de cinzento é de novo o elemento neutro: uma cor superior em cinzento médio devolve o fundo intacto a partir das duas metades da solda.'], ['Esta única mudança de quem decide produz a identidade mais nítida deste atlas: hard light com um fundo e uma cor superior iguala o overlay com as mesmas duas camadas trocadas.', 'Leia-se a regra do overlay com as camadas trocadas e o teste do fundo torna-se um teste da camada superior, termo a termo, sem sobrar nada.', 'Os dois episódios são, portanto, uma só fórmula lida de extremos opostos — o overlay deixa a fotografia escolher, e o hard light deixa escolher a camada posta por cima.', 'Até o elemento neutro sobrevive à troca, e é por isso que cinquenta por cento de cinzento acalma os dois modos exactamente do mesmo modo.', 'E a identidade vale canal a canal, não apenas para cores inteiras.'], ['Como quem escolhe é a camada superior, hard light é mais duro: a Adobe apresenta-o como um foco áspero projectado através da camada superior, e a aritmética merece a metáfora.', 'Uma cor superior escura multiplica o fundo para baixo com força dobrada, enquanto uma cor superior clara o passa por screen para cima com a mesma força, e o cinzento médio sozinho deixa-o em paz.', 'Os editores põem essa força a trabalhar na prática: uma camada hard light cinzenta que transporta textura ou grão carimba o seu padrão na fotografia abaixo, escuro e claro ao mesmo tempo.', 'O mesmo truque, alimentado com uma cópia desfocada ou invertida da própria imagem, é um movimento clássico de nitidez, porque a solda exagera cada diferença local que lhe é entregue.'], ['Hard light é separável, como o overlay: uma solda por canal sem ajuda da cor inteira, longe dos modos não separáveis visitados logo antes do conjunto de levantamento.', 'Consta da lista de fusão do PDF e da especificação da web ao lado do overlay, e das prateleiras do Photoshop, do GIMP, do Krita e dos editores que os espelham.', 'O Photoshop, ainda assim, mantém-no fora do modo de trinta e dois bits: a lista actual de trinta e dois bits nomeia normal, dissolve, darken, multiply, lighten, linear dodge, difference, hue, saturation, color e luminosity — e o hard light não consta entre eles.', 'A sua história HDR é a do overlay, do outro assento: a costura em cinquenta por cento é um endereço na gama antiga, pelo que as camadas superiores HDR vivem quase inteiramente acima dela e a solda degenera rumo ao screen dobrado — as constantes não viajam.', 'Com o hard light, a prateleira está completa: vinte e cinco modos, do cara ou coroa do dissolve a esta última solda, cada um uma resposta diferente àquilo que duas camadas deveriam fazer juntas.', 'Working Color Space.']]
ZH = [['Overlay 问背景该用焊缝的哪一半。', 'Hard light 改问顶层。', '当一个顶层通道处于百分之五十或以下时，结果是背景乘以顶层颜色的两倍——multiply，加倍，正如 overlay 的下半边所计算的。', '当顶层通道高于百分之五十时，结果是一减去背景补数乘以顶层颜色补数的两倍——screen，加倍。', '百分之五十灰再次成为中性元素：处于中灰的顶层颜色从焊缝的两个半边都把背景原封不动地交还。'], ['这一个决定者的改变产生了这个图集中最整齐的恒等式：以一个背景和一个顶层颜色计算的 hard light，等于把同样两层交换后的 overlay。', '把 overlay 的规则按交换后的层来读，背景测试就变成顶层测试，逐项对应，什么都不剩。', '所以这两个剧集是从相反两端读出的同一个公式——overlay 让照片来选择，hard light 让盖在它上面的层来选择。', '连中性元素也在交换中存活，这就是为什么百分之五十灰以完全相同的方式让两个模式都平静下来。', '而且这个恒等式逐通道成立，不只是对整体颜色成立。'], ['因为由顶层来选择，hard light 的性格更硬：Adobe 把它描述为一束刺眼的聚光灯穿过顶层照射，而算术配得上这个比喻。', '暗的顶层颜色以加倍的强度把背景向下乘，而亮的顶层颜色以同样的力度把它通过 screen 向上推，只有中灰把它单独留下。', '编辑者把这种力量用于实际工作：一层带着纹理或颗粒的灰色 hard light 层把它的图案印进下面的照片里，同时既暗又亮。', '同样的技巧，喂给它一份模糊或反转的画面自身的副本，是经典的锐化手法，因为焊缝会夸大交给它的每一个局部差异。'], ['Hard light 和 overlay 一样是可分离的：逐通道的焊缝，不从整体颜色借用辅助量，远离在调查集合之前刚访问过的不可分离模式。', '它在 PDF 的混合列表和 web 规范中站在 overlay 旁边，也在 Photoshop、GIMP、Krita 和模仿它们的编辑器的货架上。', '然而 Photoshop 仍把 hard light 排除在三十二位模式之外：当前的三十二位列表点名 normal、dissolve、darken、multiply、lighten、linear dodge、difference、hue、saturation、color 和 luminosity——而 hard light 不在其中。', '它的 HDR 故事是 overlay 的，从另一个座位重述：百分之五十处的焊缝是旧范围中的一个地址，所以 HDR 顶层几乎完全生活在它上方，焊缝退化为加倍的 screen——常数不会旅行。', '有了 hard light，货架完整了：二十五个模式，从 dissolve 的抛硬币到这最后一道焊缝，每一个都是对两层应该共同造出什么的不同回答。', 'Working Color Space。']]
PA = [['Overlay ਨੇ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਪੁੱਛਿਆ ਕਿ ਵੇਲਡ ਦਾ ਕਿਹੜਾ ਅੱਧ ਵਰਤਣਾ ਹੈ।', 'Hard light ਇਸ ਦੀ ਥਾਂ ਉੱਪਰਲੀ ਪਰਤ ਨੂੰ ਪੁੱਛਦਾ ਹੈ।', 'ਜਿੱਥੇ ਕੋਈ ਉੱਪਰਲਾ ਚੈਨਲ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੇ ਜਾਂ ਹੇਠਾਂ ਹੈ, ਨਤੀਜਾ ਹੈ ਦੋ ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ ਗੁਣਾ ਉੱਪਰਲਾ ਰੰਗ — multiply, ਦੁੱਗਣਾ, ਜਿਵੇਂ overlay ਦੇ ਹੇਠਲੇ ਅੱਧ ਨੇ ਗਿਣਿਆ ਸੀ।', 'ਜਿੱਥੇ ਉੱਪਰਲਾ ਚੈਨਲ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੋਂ ਉੱਪਰ ਹੈ, ਨਤੀਜਾ ਹੈ ਇੱਕ ਘਟਾਓ ਦੋ ਗੁਣਾ ਬੈਕਡ੍ਰੌਪ ਦਾ ਪੂਰਕ ਗੁਣਾ ਉੱਪਰਲੇ ਰੰਗ ਦਾ ਪੂਰਕ — screen, ਦੁੱਗਣਾ।', 'ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਫਿਰ ਨਿਰਪੱਖ ਤੱਤ ਹੈ: ਮੱਧ ਸਲੇਟੀ ਤੇ ਉੱਪਰਲਾ ਰੰਗ ਵੇਲਡ ਦੇ ਦੋਵਾਂ ਅੱਧਾਂ ਤੋਂ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਅਛੂਤਾ ਵਾਪਸ ਕਰਦਾ ਹੈ।'], ['ਫੈਸਲਾ ਕਰਨ ਵਾਲੇ ਦੀ ਇਹ ਇੱਕੋ ਤਬਦੀਲੀ ਇਸ ਐਟਲਸ ਦੀ ਸਭ ਤੋਂ ਸਾਫ਼ ਪਛਾਣ ਪੈਦਾ ਕਰਦੀ ਹੈ: ਇੱਕ ਬੈਕਡ੍ਰੌਪ ਅਤੇ ਉੱਪਰਲੇ ਰੰਗ ਨਾਲ hard light, ਉਹਨਾਂ ਹੀ ਦੋ ਪਰਤਾਂ ਨੂੰ ਬਦਲ ਕੇ overlay ਦੇ ਬਰਾਬਰ ਹੈ।', 'Overlay ਦੇ ਨਿਯਮ ਨੂੰ ਪਰਤਾਂ ਬਦਲ ਕੇ ਪੜ੍ਹੋ ਅਤੇ ਬੈਕਡ੍ਰੌਪ ਟੈਸਟ ਉੱਪਰਲੀ ਪਰਤ ਦਾ ਟੈਸਟ ਬਣ ਜਾਂਦਾ ਹੈ, ਪਦ ਦਰ ਪਦ, ਕੁਝ ਬਾਕੀ ਨਹੀਂ।', 'ਇਸ ਲਈ ਦੋਵੇਂ ਐਪੀਸੋਡ ਇੱਕੋ ਫਾਰਮੂਲਾ ਹਨ ਜੋ ਉਲਟੇ ਸਿਰਿਆਂ ਤੋਂ ਪੜ੍ਹਿਆ ਗਿਆ ਹੈ — overlay ਫੋਟੋ ਨੂੰ ਚੁਣਨ ਦਿੰਦਾ ਹੈ, ਅਤੇ hard light ਉਸ ਉੱਤੇ ਰੱਖੀ ਪਰਤ ਨੂੰ ਚੁਣਨ ਦਿੰਦਾ ਹੈ।', 'ਨਿਰਪੱਖ ਤੱਤ ਵੀ ਬਦਲੀ ਵਿੱਚ ਬਚ ਜਾਂਦਾ ਹੈ, ਇਸੇ ਲਈ ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਸਲੇਟੀ ਦੋਵਾਂ ਮੋਡਾਂ ਨੂੰ ਬਿਲਕੁਲ ਇੱਕੋ ਤਰ੍ਹਾਂ ਸ਼ਾਂਤ ਕਰਦਾ ਹੈ।', 'ਅਤੇ ਇਹ ਪਛਾਣ ਹਰ ਚੈਨਲ ਤੇ ਲਾਗੂ ਹੁੰਦੀ ਹੈ, ਸਿਰਫ਼ ਪੂਰੇ ਰੰਗਾਂ ਤੇ ਨਹੀਂ।'], ['ਕਿਉਂਕਿ ਉੱਪਰਲੀ ਪਰਤ ਚੁਣਦੀ ਹੈ, hard light ਹੋਰ ਸਖ਼ਤ ਹੈ: Adobe ਇਸ ਨੂੰ ਉੱਪਰਲੀ ਪਰਤ ਵਿੱਚੋਂ ਪੈਂਦੀ ਇੱਕ ਤੇਜ਼ ਸਪਾਟਲਾਈਟ ਵਜੋਂ ਦਰਸਾਉਂਦਾ ਹੈ, ਅਤੇ ਅੰਕਗਣਿਤ ਇਸ ਰੂਪਕ ਨੂੰ ਹੱਕਦਾਰ ਹੈ।', 'ਇੱਕ ਹਨੇਰਾ ਉੱਪਰਲਾ ਰੰਗ ਬੈਕਡ੍ਰੌਪ ਨੂੰ ਦੁੱਗਣੀ ਤਾਕਤ ਨਾਲ ਥੱਲੇ ਗੁਣਾ ਕਰਦਾ ਹੈ, ਜਦਕਿ ਇੱਕ ਚਮਕਦਾਰ ਉੱਪਰਲਾ ਰੰਗ ਇਸ ਨੂੰ ਉੰਨੀ ਹੀ ਤਾਕਤ ਨਾਲ screen ਰਾਹੀਂ ਉੱਪਰ ਕਰਦਾ ਹੈ, ਅਤੇ ਮੱਧ ਸਲੇਟੀ ਹੀ ਇਸ ਨੂੰ ਇਕੱਲਾ ਛੱਡਦਾ ਹੈ।', 'ਸੰਪਾਦਕ ਇਸ ਤਾਕਤ ਨੂੰ ਅਮਲੀ ਕੰਮ ਵਿੱਚ ਲਾਉਂਦੇ ਹਨ: ਟੈਕਸਚਰ ਜਾਂ ਗ੍ਰੇਨ ਲੈ ਕੇ ਆਉਂਦੀ ਇੱਕ ਸਲੇਟੀ hard light ਪਰਤ ਆਪਣਾ ਪੈਟਰਨ ਹੇਠਲੀ ਫੋਟੋ ਵਿੱਚ ਛਾਪਦੀ ਹੈ, ਇੱਕੋ ਵਾਰ ਹਨੇਰਾ ਅਤੇ ਚਮਕਦਾਰ।', 'ਉਹੀ ਤਰਕੀਬ, ਤਸਵੀਰ ਦੀ ਆਪਣੀ ਧੁੰਦਲੀ ਜਾਂ ਉਲਟੀ ਕਾਪੀ ਖੁਆਉਣ ਤੇ, ਇੱਕ ਕਲਾਸਿਕ ਤਿੱਖਾ ਕਰਨ ਵਾਲੀ ਚਾਲ ਹੈ, ਕਿਉਂਕਿ ਵੇਲਡ ਹਰ ਸਥਾਨਕ ਫਰਕ ਨੂੰ ਵਧਾ ਦਿੰਦੀ ਹੈ ਜੋ ਇਸ ਨੂੰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ।'], ['Hard light, overlay ਵਾਂਗ, ਵੱਖਰਾ ਹੋਣ ਯੋਗ ਹੈ: ਪੂਰੇ ਰੰਗ ਤੋਂ ਕੋਈ ਸਹਾਇਕ ਨਾ ਲੈ ਕੇ ਹਰ ਚੈਨਲ ਦੀ ਵੇਲਡ, ਸਰਵੇਖਣ ਸਮੂਹ ਤੋਂ ਠੀਕ ਪਹਿਲਾਂ ਵੇਖੇ ਅਵੱਖਰੇ ਮੋਡਾਂ ਤੋਂ ਦੂਰ।', 'ਇਹ PDF ਦੀ ਮਿਸ਼ਰਣ ਸੂਚੀ ਅਤੇ ਵੈੱਬ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਵਿੱਚ overlay ਦੇ ਨਾਲ ਖੜ੍ਹਾ ਹੈ, ਅਤੇ Photoshop, GIMP, Krita ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਦਰਸਾਉਣ ਵਾਲੇ ਸੰਪਾਦਕਾਂ ਦੀਆਂ ਸ਼ੈਲਫਾਂ ਤੇ।', 'ਫਿਰ ਵੀ Photoshop ਇਸ ਨੂੰ ਬੱਤੀ-ਬਿਟ ਮੋਡ ਤੋਂ ਬਾਹਰ ਰੱਖਦਾ ਹੈ: ਮੌਜੂਦਾ ਬੱਤੀ-ਬਿਟ ਸੂਚੀ normal, dissolve, darken, multiply, lighten, linear dodge, difference, hue, saturation, color ਅਤੇ luminosity ਦੇ ਨਾਂ ਲੈਂਦੀ ਹੈ — ਅਤੇ hard light ਉਹਨਾਂ ਵਿੱਚ ਨਹੀਂ ਹੈ।', 'ਇਸ ਦੀ HDR ਕਹਾਣੀ overlay ਦੀ ਹੈ, ਦੂਜੀ ਸੀਟ ਤੋਂ: ਪੰਜਾਹ ਪ੍ਰਤੀਸ਼ਤ ਤੇ ਸੀਮ ਪੁਰਾਣੀ ਰੇਂਜ ਵਿੱਚ ਇੱਕ ਪਤਾ ਹੈ, ਇਸ ਲਈ HDR ਉੱਪਰਲੀਆਂ ਪਰਤਾਂ ਲਗਭਗ ਪੂਰੀ ਤਰ੍ਹਾਂ ਇਸ ਤੋਂ ਉੱਪਰ ਰਹਿੰਦੀਆਂ ਹਨ ਅਤੇ ਵੇਲਡ ਦੁੱਗਣੇ screen ਵੱਲ ਖਰਾਬ ਹੋ ਜਾਂਦੀ ਹੈ — ਸਥਿਰਾਂਕ ਯਾਤਰਾ ਨਹੀਂ ਕਰਦੇ।', 'Hard light ਨਾਲ, ਸ਼ੈਲਫ ਪੂਰੀ ਹੋ ਗਈ ਹੈ: ਪੰਝੀ ਮੋਡ, dissolve ਦੇ ਸਿੱਕਾ-ਉਛਾਲ ਤੋਂ ਇਸ ਆਖਰੀ ਵੇਲਡ ਤੱਕ, ਹਰ ਇੱਕ ਇਸ ਦਾ ਵੱਖਰਾ ਜਵਾਬ ਕਿ ਦੋ ਪਰਤਾਂ ਮਿਲ ਕੇ ਕੀ ਬਣਾਉਣ।', 'Working Color Space।']]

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
        with open(os.path.join(SUBS, f"hard-light.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "hard-light.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Top Layer Decides', 2: 'One Formula, Read Backwards', 3: 'A Harsh Spotlight', 4: 'The Shelf Complete'}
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
