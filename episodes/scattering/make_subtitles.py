"""Subtitles for the Reflection episode — What is Reflection?

Created Dec 20, 2026, with the episode (Ep36 of the 101-episode
order). Eight languages: the English track plus sentence-aligned
translations in French, Spanish, Italian, Brazilian Portuguese,
European Portuguese, Chinese and Punjabi (one label per language,
Portuguese split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/scattering.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/scattering.en.studio.srt (English, pre-shifted by the
card, for YouTube Studio upload), and the translated script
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




# Machine-draft translations for What is Scattering? (Ep41) — sentence-aligned
# to panels.DISPLAY ([11,11,10,6]). Written Dec 21, 2026.
FR = [
["Jusqu'ici, cette section a suivi la lumière en ligne droite : dans l'œil, sur la rétine.",
"Mais dans le monde hors de l'œil, la lumière voyage rarement longtemps en ligne droite.",
"Tôt ou tard, elle rencontre quelque chose — une molécule, une gouttelette, un grain de poussière — et elle est déviée de sa route.",
"C'est cela, la diffusion : de la lumière redirigée.",
"Le photon n'est ni consommé, ni modifié.",
"Il repart avec exactement la couleur avec laquelle il est arrivé ; il repart simplement dans une nouvelle direction.",
"Un faisceau qui brille dans une pièce sombre ne semble solide, vu de côté, que parce qu'une partie de sa lumière est diffusée vers vos yeux en chemin.",
"Retirez la diffusion, et le faisceau serait invisible jusqu'à ce qu'il frappe quelque chose.",
"Tout, dans cet épisode, tient à une seule question : quelle est la taille de l'objet que la lumière rencontre, comparée à la longueur d'onde de la lumière elle-même ?",
"La lumière visible va d'environ quatre cents à sept cents nanomètres, comme l'a établi l'épisode sur la lumière et la perception.",
"Les diffuseurs existent dans toutes les tailles autour de cette échelle, et la taille décide de tout : avec quelle force chaque couleur est diffusée, et où la lumière diffusée s'en va."],
["Commençons par le petit bout, avec des diffuseurs bien plus petits que la longueur d'onde — plus petits qu'environ un dixième d'elle.",
"L'air lui-même est admissible : ses molécules sont minuscules à côté d'une longueur d'onde de lumière.",
"C'est la diffusion de Rayleigh, nommée d'après Lord Rayleigh, qui a mis au point les mathématiques de la lumière du ciel dans les années dix-huit cent soixante-dix.",
"Et ces mathématiques ont un aiguillon.",
"La force de la diffusion grimpe avec la puissance quatre inverse de la longueur d'onde.",
"En termes simples : divisez la longueur d'onde par deux, et la diffusion ne double pas, ni ne quadruple — elle se multiplie par seize.",
"Donc l'extrémité courte du spectre est diffusée bien plus fortement que l'extrémité longue.",
"La lumière bleue est diffusée plusieurs fois plus que la rouge pendant que la lumière du soleil traverse l'air.",
"Ce bleu diffusé arrive à votre œil depuis chaque partie du ciel, et c'est pourquoi le ciel est bleu.",
"Le violet est diffusé encore plus, mais la lumière du soleil en contient moins, et vos yeux y sont moins sensibles, alors le ciel se lit bleu et non violet.",
"Seule une part minuscule de la lumière est diffusée dans chaque mètre d'air — environ une part sur cent mille — mais la lumière du soleil traverse des kilomètres d'air, et les petites parts s'additionnent en un ciel."],
["Maintenant, agrandissez le diffuseur.",
"Quand les particules font environ la taille de la longueur d'onde elle-même — ou davantage — la règle de la puissance quatre lâche prise.",
"C'est le régime que Gustav Mie a mis au point en dix-neuf cent huit, en résolvant les équations complètes de la lumière pour une seule sphère.",
"Les gouttelettes d'eau des nuages et du brouillard vivent ici : des micromètres de large, contre la fraction de micromètre de la lumière.",
"Et dans ce régime, la diffusion se soucie à peine de la longueur d'onde.",
"Le rouge, le vert et le bleu sont diffusés à peu près également — alors la lumière diffusée garde la couleur de la lumière arrivée, et les nuages sont blancs.",
"Le brouillard est la même physique au niveau du sol : chaque couleur diffusée dans tous les sens, le monde lavé en gris-blanc et la vue raccourcie.",
"La diffusion de Mie projette aussi plus de lumière vers l'avant que vers l'arrière, et plus la particule est grosse, plus cette projection vers l'avant est forte.",
"C'est pourquoi les phares d'en face fleurissent dans le brouillard, et pourquoi le ciel près du soleil blanchit même par temps clair.",
"Le lait est blanc pour la même raison qu'un nuage : des gouttelettes et des particules de la taille d'une longueur d'onde, qui diffusent chaque couleur pareillement."],
["Regardez les deux régimes partager un même ciel au coucher du soleil.",
"Avec le soleil bas, sa lumière prend une longue route à travers l'air, et la diffusion de Rayleigh écrème le bleu du faisceau tout du long.",
"Ce qui atteint directement votre œil a été filtré par soustraction : le soleil lui-même devient jaune, puis orange, puis rouge, tandis que le ciel loin de lui reste bleu de la lumière qui en a été diffusée.",
"Un faisceau, deux destins — et les deux sont de la diffusion.",
"La diffusion ne détruit pas la lumière ; elle la déplace.",
"Le prochain épisode parle de la lumière qui ne revient pas du tout."]]
ES = [
["Hasta ahora, esta sección ha seguido la luz en línea recta: hacia el ojo, sobre la retina.",
"Pero en el mundo fuera del ojo, la luz rara vez viaja recta por mucho tiempo.",
"Tarde o temprano se encuentra con algo —una molécula, una gotita, un grano de polvo— y es desviada de su camino.",
"Eso es la dispersión: luz redirigida.",
"El fotón no se consume, y no cambia.",
"Sale con exactamente el color con el que llegó; simplemente sale en una nueva dirección.",
"Un haz que brilla en una habitación oscura solo parece sólido desde un lado porque parte de su luz se dispersa hacia tus ojos en el camino.",
"Quita la dispersión, y el haz sería invisible hasta que golpeara algo.",
"Todo en este episodio depende de una pregunta: ¿qué tan grande es aquello con lo que la luz se topa, comparado con la longitud de onda de la propia luz?",
"La luz visible va de unos cuatrocientos a setecientos nanómetros, como estableció el episodio de la luz y la percepción.",
"Los dispersores vienen en todos los tamaños alrededor de esa escala, y el tamaño lo decide todo: con qué fuerza se dispersa cada color, y adónde va la luz dispersada."],
["Empieza por el extremo pequeño, con dispersores mucho menores que la longitud de onda: menores que aproximadamente una décima parte de ella.",
"El propio aire cumple: sus moléculas son diminutas junto a una longitud de onda de luz.",
"Esto es la dispersión de Rayleigh, llamada así por Lord Rayleigh, que desarrolló las matemáticas de la luz del cielo en los años setenta del siglo diecinueve.",
"Y las matemáticas tienen un aguijón.",
"La fuerza de la dispersión crece con la cuarta potencia inversa de la longitud de onda.",
"En términos simples: reduce la longitud de onda a la mitad, y la dispersión no se duplica, ni se cuadruplica: se multiplica por dieciséis.",
"Así que el extremo corto del espectro se dispersa mucho más fuertemente que el extremo largo.",
"La luz azul se dispersa varias veces más que la roja mientras la luz del sol cruza el aire.",
"Ese azul dispersado llega a tu ojo desde cada parte del cielo, y por eso el cielo es azul.",
"El violeta se dispersa aún más, pero la luz del sol trae menos de él, y tus ojos son menos sensibles a él, así que el cielo se lee azul y no violeta.",
"Solo una parte diminuta de la luz se dispersa en cada metro de aire —aproximadamente una parte entre cien mil—, pero la luz del sol cruza kilómetros de aire, y las partes pequeñas se suman hasta formar un cielo."],
["Ahora haz crecer el dispersor.",
"Cuando las partículas tienen aproximadamente el tamaño de la propia longitud de onda —o más—, la regla de la cuarta potencia se suelta.",
"Este es el régimen que Gustav Mie desarrolló en mil novecientos ocho, resolviendo las ecuaciones completas de la luz para una sola esfera.",
"Las gotitas de agua en las nubes y la niebla viven aquí: micrómetros de ancho, frente a la fracción de micrómetro de la luz.",
"Y en este régimen a la dispersión apenas le importa la longitud de onda.",
"El rojo, el verde y el azul se dispersan más o menos por igual, así que la luz dispersada conserva el color de la luz que llegó, y las nubes son blancas.",
"La niebla es la misma física a nivel del suelo: cada color dispersado en todas direcciones, el mundo lavado a blanco grisáceo y la vista acortada.",
"La dispersión de Mie también lanza más luz hacia adelante que hacia atrás, y cuanto más grande es la partícula, más fuerte es ese lanzamiento hacia adelante.",
"Por eso los faros que vienen de frente florecen en la niebla, y por eso el cielo cerca del sol se blanquea incluso en un día despejado.",
"La leche es blanca por la misma razón que una nube: gotitas y partículas del tamaño de una longitud de onda, que dispersan cada color por igual."],
["Mira cómo los dos regímenes comparten un mismo cielo al atardecer.",
"Con el sol bajo, su luz toma un camino largo a través del aire, y la dispersión de Rayleigh va desnatando el azul del haz durante todo el trayecto.",
"Lo que llega directamente a tu ojo ha sido filtrado por sustracción: el propio sol se vuelve amarillo, luego naranja, luego rojo, mientras el cielo lejos de él permanece azul con la luz que fue dispersada fuera.",
"Un haz, dos destinos, y ambos son dispersión.",
"La dispersión no destruye la luz; la mueve.",
"El próximo episodio trata de la luz que no vuelve en absoluto."]]
IT = [
["Finora questa sezione ha seguito la luce in linea retta: dentro l'occhio, sulla retina.",
"Ma nel mondo fuori dall'occhio, la luce raramente viaggia dritta a lungo.",
"Prima o poi incontra qualcosa — una molecola, una gocciolina, un granello di polvere — e viene deviata dal suo percorso.",
"Questa è la diffusione: luce reindirizzata.",
"Il fotone non viene consumato, e non viene cambiato.",
"Se ne va con esattamente il colore con cui è arrivato; se ne va semplicemente in una nuova direzione.",
"Un fascio che brilla in una stanza buia sembra solido, visto di lato, solo perché parte della sua luce viene diffusa verso i tuoi occhi lungo il percorso.",
"Togli la diffusione, e il fascio sarebbe invisibile finché non colpisse qualcosa.",
"Tutto in questo episodio dipende da una domanda: quanto è grande la cosa contro cui la luce va a sbattere, rispetto alla lunghezza d'onda della luce stessa?",
"La luce visibile va da circa quattrocento a settecento nanometri, come ha stabilito l'episodio sulla luce e la percezione.",
"I diffusori esistono in ogni dimensione attorno a quella scala, e la dimensione decide tutto: con quanta forza ogni colore viene diffuso, e dove va la luce diffusa."],
["Parti dall'estremità piccola, con diffusori molto più piccoli della lunghezza d'onda — più piccoli di circa un decimo di essa.",
"L'aria stessa è qualificata: le sue molecole sono minuscole accanto a una lunghezza d'onda di luce.",
"Questa è la diffusione di Rayleigh, dal nome di Lord Rayleigh, che elaborò la matematica della luce del cielo negli anni settanta dell'Ottocento.",
"E la matematica ha un pungiglione.",
"La forza della diffusione cresce con la quarta potenza inversa della lunghezza d'onda.",
"In termini semplici: dimezza la lunghezza d'onda, e la diffusione non raddoppia, né quadruplica — si moltiplica per sedici.",
"Quindi l'estremità corta dello spettro viene diffusa molto più fortemente di quella lunga.",
"La luce blu viene diffusa diverse volte più della rossa mentre la luce del sole attraversa l'aria.",
"Quel blu diffuso arriva al tuo occhio da ogni parte del cielo, ed è per questo che il cielo è blu.",
"Il violetto viene diffuso ancora di più, ma la luce del sole ne contiene meno, e i tuoi occhi vi sono meno sensibili, così il cielo si legge blu e non violetto.",
"Solo una parte minuscola della luce viene diffusa in ogni metro d'aria — circa una parte su centomila — ma la luce del sole attraversa chilometri d'aria, e le piccole parti si sommano fino a fare un cielo."],
["Ora fai crescere il diffusore.",
"Quando le particelle hanno circa la dimensione della lunghezza d'onda stessa — o di più — la regola della quarta potenza molla la presa.",
"Questo è il regime che Gustav Mie elaborò nel millenovecentootto, risolvendo le equazioni complete della luce per una singola sfera.",
"Le goccioline d'acqua nelle nuvole e nella nebbia vivono qui: micrometri di larghezza, contro la frazione di micrometro della luce.",
"E in questo regime alla diffusione importa appena della lunghezza d'onda.",
"Rosso, verde e blu vengono diffusi più o meno allo stesso modo — così la luce diffusa conserva il colore della luce arrivata, e le nuvole sono bianche.",
"La nebbia è la stessa fisica a livello del suolo: ogni colore diffuso in ogni direzione, il mondo lavato in bianco-grigio e la vista accorciata.",
"La diffusione di Mie lancia anche più luce in avanti che indietro, e più grande è la particella, più forte è quel lancio in avanti.",
"È il motivo per cui i fari in arrivo fioriscono nella nebbia, e perché il cielo vicino al sole sbianca anche in una giornata limpida.",
"Il latte è bianco per la stessa ragione di una nuvola: goccioline e particelle della dimensione di una lunghezza d'onda, che diffondono ogni colore allo stesso modo."],
["Guarda i due regimi condividere un unico cielo al tramonto.",
"Con il sole basso, la sua luce prende una lunga strada attraverso l'aria, e la diffusione di Rayleigh screma il blu dal fascio per tutto il percorso.",
"Ciò che raggiunge direttamente il tuo occhio è stato filtrato per sottrazione: il sole stesso diventa giallo, poi arancione, poi rosso, mentre il cielo lontano da lui resta blu della luce che ne è stata diffusa fuori.",
"Un fascio, due destini — ed entrambi sono diffusione.",
"La diffusione non distrugge la luce; la sposta.",
"Il prossimo episodio parla della luce che non torna affatto."]]
PT_BR = [
["Até aqui, esta seção seguiu a luz em linha reta: para dentro do olho, sobre a retina.",
"Mas no mundo fora do olho, a luz raramente viaja reta por muito tempo.",
"Cedo ou tarde, ela encontra algo — uma molécula, uma gotícula, um grão de poeira — e é desviada do seu caminho.",
"Isso é espalhamento: luz redirecionada.",
"O fóton não é consumido, e não é alterado.",
"Ele sai com exatamente a cor com que chegou; apenas sai em uma nova direção.",
"Um feixe brilhando em um quarto escuro só parece sólido, visto de lado, porque parte da sua luz está sendo espalhada em direção aos seus olhos ao longo do caminho.",
"Tire o espalhamento, e o feixe seria invisível até atingir algo.",
"Tudo neste episódio depende de uma pergunta: quão grande é aquilo em que a luz esbarra, comparado ao comprimento de onda da própria luz?",
"A luz visível vai de cerca de quatrocentos a setecentos nanômetros, como o episódio sobre luz e percepção estabeleceu.",
"Os espalhadores vêm em todos os tamanhos ao redor dessa escala, e o tamanho decide tudo: com que força cada cor é espalhada, e para onde vai a luz espalhada."],
["Comece pela extremidade pequena, com espalhadores muito menores que o comprimento de onda — menores que cerca de um décimo dele.",
"O próprio ar se qualifica: suas moléculas são minúsculas ao lado de um comprimento de onda de luz.",
"Isso é o espalhamento de Rayleigh, em homenagem a Lord Rayleigh, que desenvolveu a matemática da luz do céu nos anos setenta do século dezenove.",
"E a matemática tem um ferrão.",
"A força do espalhamento cresce com a quarta potência inversa do comprimento de onda.",
"Em termos simples: reduza o comprimento de onda à metade, e o espalhamento não dobra, nem quadruplica — ele se multiplica por dezesseis.",
"Então a extremidade curta do espectro é espalhada muito mais fortemente que a extremidade longa.",
"A luz azul é espalhada várias vezes mais que a vermelha enquanto a luz do sol atravessa o ar.",
"Esse azul espalhado chega ao seu olho de todas as partes do céu, e é por isso que o céu é azul.",
"O violeta é espalhado ainda mais, mas a luz do sol carrega menos dele, e seus olhos são menos sensíveis a ele, então o céu se lê azul e não violeta.",
"Apenas uma parte minúscula da luz é espalhada em cada metro de ar — cerca de uma parte em cem mil —, mas a luz do sol atravessa quilômetros de ar, e as pequenas partes se somam até formar um céu."],
["Agora faça o espalhador crescer.",
"Quando as partículas têm cerca do tamanho do próprio comprimento de onda — ou mais —, a regra da quarta potência afrouxa.",
"Este é o regime que Gustav Mie desenvolveu em mil novecentos e oito, resolvendo as equações completas da luz para uma única esfera.",
"Gotículas de água em nuvens e neblina vivem aqui: micrômetros de largura, contra a fração de micrômetro da luz.",
"E, neste regime, o espalhamento mal se importa com o comprimento de onda.",
"Vermelho, verde e azul são espalhados mais ou menos igualmente — então a luz espalhada mantém a cor da luz que chegou, e as nuvens são brancas.",
"A neblina é a mesma física ao nível do solo: cada cor espalhada para todos os lados, o mundo lavado em branco-acinzentado e a vista encurtada.",
"O espalhamento de Mie também lança mais luz para a frente do que para trás, e quanto maior a partícula, mais forte esse lançamento para a frente.",
"É por isso que faróis em sentido contrário florescem na neblina, e por que o céu perto do sol embranquece mesmo em um dia claro.",
"O leite é branco pela mesma razão que uma nuvem: gotículas e partículas do tamanho de um comprimento de onda, espalhando cada cor por igual."],
["Veja os dois regimes compartilharem um mesmo céu ao pôr do sol.",
"Com o sol baixo, sua luz toma um longo caminho através do ar, e o espalhamento de Rayleigh vai desnatando o azul do feixe ao longo de todo o caminho.",
"O que chega diretamente ao seu olho foi filtrado por subtração: o próprio sol fica amarelo, depois laranja, depois vermelho, enquanto o céu longe dele permanece azul com a luz que foi espalhada para fora.",
"Um feixe, dois destinos — e ambos são espalhamento.",
"O espalhamento não destrói a luz; ele a move.",
"O próximo episódio é sobre a luz que não volta de jeito nenhum."]]
PT_PT = [
["Até aqui, esta secção seguiu a luz em linha reta: para dentro do olho, sobre a retina.",
"Mas no mundo fora do olho, a luz raramente viaja em linha reta durante muito tempo.",
"Mais cedo ou mais tarde, ela encontra algo — uma molécula, uma gotícula, um grão de poeira — e é desviada do seu caminho.",
"Isto é espalhamento: luz redirecionada.",
"O fóton não é consumido, nem é alterado.",
"Ele sai com exatamente a cor com que chegou; sai apenas numa nova direção.",
"Um feixe a brilhar num quarto escuro só parece sólido, visto de lado, porque parte da sua luz está a ser espalhada em direção aos seus olhos ao longo do caminho.",
"Retire o espalhamento, e o feixe seria invisível até atingir algo.",
"Tudo neste episódio depende de uma pergunta: quão grande é aquilo em que a luz embate, comparado com o comprimento de onda da própria luz?",
"A luz visível vai de cerca de quatrocentos a setecentos nanómetros, como o episódio sobre luz e perceção estabeleceu.",
"Os espalhadores existem em todos os tamanhos em torno dessa escala, e o tamanho decide tudo: com que força cada cor é espalhada, e para onde vai a luz espalhada."],
["Comece pela extremidade pequena, com espalhadores muito menores do que o comprimento de onda — menores do que cerca de um décimo dele.",
"O próprio ar qualifica-se: as suas moléculas são minúsculas ao lado de um comprimento de onda de luz.",
"Este é o espalhamento de Rayleigh, em homenagem a Lord Rayleigh, que desenvolveu a matemática da luz do céu nos anos setenta do século dezanove.",
"E a matemática tem um ferrão.",
"A força do espalhamento cresce com a quarta potência inversa do comprimento de onda.",
"Em termos simples: reduza o comprimento de onda para metade, e o espalhamento não duplica, nem quadruplica — multiplica-se por dezasseis.",
"Logo, a extremidade curta do espectro é espalhada muito mais fortemente do que a extremidade longa.",
"A luz azul é espalhada várias vezes mais do que a vermelha enquanto a luz do sol atravessa o ar.",
"Esse azul espalhado chega aos olhos vindo de todas as partes do céu, e é por isso que o céu é azul.",
"O violeta é espalhado ainda mais, mas a luz do sol transporta menos dele, e os olhos são-lhe menos sensíveis, pelo que o céu se lê azul e não violeta.",
"Apenas uma parte minúscula da luz é espalhada em cada metro de ar — cerca de uma parte em cem mil —, mas a luz do sol atravessa quilómetros de ar, e as pequenas partes somam-se até formar um céu."],
["Agora, faça crescer o espalhador.",
"Quando as partículas têm sensivelmente o tamanho do próprio comprimento de onda — ou mais —, a regra da quarta potência afrouxa.",
"Este é o regime que Gustav Mie desenvolveu em mil novecentos e oito, ao resolver as equações completas da luz para uma única esfera.",
"Gotículas de água nas nuvens e na neblina vivem aqui: micrómetros de largura, contra a fração de micrómetro da luz.",
"E, neste regime, o espalhamento quase não se importa com o comprimento de onda.",
"O vermelho, o verde e o azul são espalhados mais ou menos por igual — pelo que a luz espalhada mantém a cor da luz que chegou, e as nuvens são brancas.",
"A neblina é a mesma física ao nível do solo: cada cor espalhada para todos os lados, o mundo lavado num branco acinzentado e a vista encurtada.",
"O espalhamento de Mie também projeta mais luz para a frente do que para trás, e quanto maior a partícula, mais forte essa projeção para a frente.",
"É por isso que os faróis em sentido contrário florescem na neblina, e por que o céu perto do sol embranquece mesmo num dia claro.",
"O leite é branco pela mesma razão que uma nuvem: gotículas e partículas do tamanho de um comprimento de onda, a espalhar cada cor por igual."],
["Veja os dois regimes a partilhar o mesmo céu ao pôr do sol.",
"Com o sol baixo, a sua luz toma um longo caminho através do ar, e o espalhamento de Rayleigh vai retirando o azul do feixe ao longo de todo o caminho.",
"O que chega diretamente ao olho foi filtrado por subtração: o próprio sol torna-se amarelo, depois laranja, depois vermelho, enquanto o céu longe dele permanece azul com a luz que foi espalhada para fora.",
"Um feixe, dois destinos — e ambos são espalhamento.",
"O espalhamento não destrói a luz; move-a.",
"O próximo episódio é sobre a luz que não volta de modo nenhum."]]
ZH = [
["到目前为止，本节一直沿着直线追踪光：进入眼睛，落到视网膜上。",
"但在眼睛之外的世界里，光很少能长时间走直线。",
"迟早，它会遇上某种东西——一个分子、一颗小水滴、一粒尘埃——然后被撞离原来的路径。",
"这就是散射：光被重新定向。",
"光子没有被用掉，也没有被改变。",
"它离开时带着与到达时完全相同的颜色；只是离开的方向变了。",
"一束光照进黑暗的房间，从侧面看之所以显得像固体，只是因为它的一部分光在途中被散射向了你的眼睛。",
"去掉散射，这束光在击中某物之前将是看不见的。",
"本集的一切都取决于一个问题：光所撞上的东西有多大，与光本身的波长相比如何？",
"可见光的范围约为四百到七百纳米，正如《光与知觉》一集所阐明的。",
"散射体的尺寸在那个尺度上下无所不有，而尺寸决定一切：每种颜色被散射的强度，以及散射光去向何方。"],
["从小的一端开始，散射体远小于波长——小于大约波长的十分之一。",
"空气本身就符合条件：它的分子与光的波长相比微乎其微。",
"这就是瑞利散射，得名于瑞利勋爵，他在十九世纪七十年代推导出了天空光的数学原理。",
"而这套数学藏着一根刺。",
"散射的强度随波长的负四次方攀升。",
"简单来说：将波长减半，散射不会翻倍，也不会变为四倍——而是变为十六倍。",
"所以光谱的短波端被散射的强度远远超过长波端。",
"当阳光穿过空气时，蓝光被散射的程度是红光的数倍。",
"那些被散射的蓝光从天空的各个部分到达你的眼睛，这就是天空是蓝色的原因。",
"紫光被散射得更多，但阳光中紫光较少，而且你的眼睛对它也不那么敏感，所以天空看起来是蓝色的而不是紫色的。",
"每一米空气中只有极小一部分光被散射——大约十万分之一——但阳光要穿过数公里的空气，这些小小的份额累积成了整片天空。"],
["现在让散射体变大。",
"当粒子的尺寸与波长本身大致相当——或更大时——四次方规则便不再适用。",
"这是古斯塔夫·米在一九零八年所推导的范畴，他为单个球体求解了光的完整方程。",
"云和雾中的水滴就生活在这里：宽度为数微米，而光只有不到一微米。",
"在这一范畴中，散射几乎完全不在乎波长。",
"红、绿、蓝被大致同等地散射——所以散射光保持了到达光的颜色，云也因此是白色的。",
"雾是同样物理在地面上的版本：每种颜色都被散射到四面八方，世界被冲刷成灰白色，视野也被截短。",
"米氏散射还会把更多的光向前抛出，而不是向后，而且粒子越大，向前的抛出就越强。",
"这就是为什么迎面而来的车灯会在雾中绽开光晕，为什么即使在晴朗的日子里，太阳附近的天空也会发白。",
"牛奶是白色的，原因与云相同：尺寸与波长相当的液滴和粒子，将每种颜色同等地散射。"],
["看这两个范畴如何在日落时共享同一片天空。",
"当太阳低垂时，它的光要穿过空气走一条长路，瑞利散射一路上将蓝光从光束中撇去。",
"直接到达你眼睛的光已经被减法过滤：太阳本身变黄，然后变橙，再变红，而远离它的天空则因被散射出去的光而保持蓝色。",
"一束光，两种命运——而两者都是散射。",
"散射并不毁灭光；它只是移动光。",
"下一集讲的是那再也不回来的光。"]]
PA = [
["ਹੁਣ ਤੱਕ ਇਸ ਭਾਗ ਨੇ ਰੋਸ਼ਨੀ ਨੂੰ ਸਿੱਧੀ ਲਕੀਰ 'ਤੇ ਅੱਗੇ ਵਧਾਇਆ ਹੈ: ਅੱਖ ਵਿੱਚ, ਰੈਟਿਨਾ 'ਤੇ।",
"ਪਰ ਅੱਖ ਤੋਂ ਬਾਹਰ ਦੀ ਦੁਨੀਆ ਵਿੱਚ, ਰੋਸ਼ਨੀ ਘੱਟ ਹੀ ਲੰਬੇ ਸਮੇਂ ਲਈ ਸਿੱਧੀ ਯਾਤਰਾ ਕਰਦੀ ਹੈ।",
"ਦੇਰ-ਸਵੇਰ ਇਹ ਕਿਸੇ ਚੀਜ਼ ਨਾਲ ਮਿਲਦੀ ਹੈ — ਇੱਕ ਅਣੂ, ਇੱਕ ਬੂੰਦ, ਧੂੜ ਦਾ ਇੱਕ ਕਣ — ਅਤੇ ਆਪਣੇ ਰਸਤੇ ਤੋਂ ਠੁਕਰਾ ਦਿੱਤੀ ਜਾਂਦੀ ਹੈ।",
"ਇਹੀ ਖਿੰਡਾਅ ਹੈ: ਰੋਸ਼ਨੀ ਨੂੰ ਮੋੜ ਦਿੱਤਾ ਜਾਣਾ।",
"ਫੋਟੋਨ ਖ਼ਤਮ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਇਹ ਬਦਲਦਾ ਵੀ ਨਹੀਂ।",
"ਇਹ ਉਸੇ ਰੰਗ ਨਾਲ ਨਿਕਲਦਾ ਹੈ ਜਿਸ ਨਾਲ ਇਹ ਆਇਆ ਸੀ; ਇਹ ਸਿਰਫ਼ ਇੱਕ ਨਵੀਂ ਦਿਸ਼ਾ ਵਿੱਚ ਨਿਕਲਦਾ ਹੈ।",
"ਇੱਕ ਹਨੇਰੇ ਕਮਰੇ ਵਿੱਚ ਚਮਕਦੀ ਕਿਰਨ ਪਾਸੇ ਤੋਂ ਠੋਸ ਸਿਰਫ਼ ਇਸ ਲਈ ਦਿਸਦੀ ਹੈ ਕਿਉਂਕਿ ਇਸ ਦੀ ਕੁਝ ਰੋਸ਼ਨੀ ਰਸਤੇ ਵਿੱਚ ਤੁਹਾਡੀਆਂ ਅੱਖਾਂ ਵੱਲ ਖਿੰਡ ਰਹੀ ਹੁੰਦੀ ਹੈ।",
"ਖਿੰਡਾਅ ਨੂੰ ਹਟਾ ਦਿਓ, ਅਤੇ ਕਿਰਨ ਉਦੋਂ ਤੱਕ ਅਦਿੱਖ ਰਹੇਗੀ ਜਦੋਂ ਤੱਕ ਇਹ ਕਿਸੇ ਚੀਜ਼ ਨਾਲ ਨਾ ਟਕਰਾਵੇ।",
"ਇਸ ਐਪੀਸੋਡ ਵਿੱਚ ਸਭ ਕੁਝ ਇੱਕ ਸਵਾਲ 'ਤੇ ਟਿਕਿਆ ਹੈ: ਜਿਸ ਚੀਜ਼ ਨਾਲ ਰੋਸ਼ਨੀ ਟਕਰਾਉਂਦੀ ਹੈ ਉਹ ਕਿੰਨੀ ਵੱਡੀ ਹੈ, ਖੁਦ ਰੋਸ਼ਨੀ ਦੀ ਤਰੰਗ-ਲੰਬਾਈ ਦੇ ਮੁਕਾਬਲੇ?",
"ਦਿਖਾਈ ਦੇਣ ਵਾਲੀ ਰੋਸ਼ਨੀ ਲਗਭਗ ਚਾਰ ਸੌ ਤੋਂ ਸੱਤ ਸੌ ਨੈਨੋਮੀਟਰ ਤੱਕ ਚੱਲਦੀ ਹੈ, ਜਿਵੇਂ ਕਿ ਰੋਸ਼ਨੀ ਅਤੇ ਧਾਰਨਾ ਵਾਲੇ ਐਪੀਸੋਡ ਨੇ ਦੱਸਿਆ ਸੀ।",
"ਖਿੰਡਾਉਣ ਵਾਲੇ ਉਸ ਪੈਮਾਨੇ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਹਰ ਆਕਾਰ ਵਿੱਚ ਆਉਂਦੇ ਹਨ, ਅਤੇ ਆਕਾਰ ਹੀ ਸਭ ਕੁਝ ਤੈਅ ਕਰਦਾ ਹੈ: ਹਰ ਰੰਗ ਕਿੰਨੀ ਤੀਬਰਤਾ ਨਾਲ ਖਿੰਡਦਾ ਹੈ, ਅਤੇ ਖਿੰਡੀ ਹੋਈ ਰੋਸ਼ਨੀ ਕਿੱਥੇ ਜਾਂਦੀ ਹੈ।"],
["ਛੋਟੇ ਸਿਰੇ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ, ਤਰੰਗ-ਲੰਬਾਈ ਨਾਲੋਂ ਕਿਤੇ ਛੋਟੇ ਖਿੰਡਾਉਣ ਵਾਲਿਆਂ ਨਾਲ — ਇਸ ਦੇ ਲਗਭਗ ਦਸਵੇਂ ਹਿੱਸੇ ਤੋਂ ਵੀ ਛੋਟੇ।",
"ਹਵਾ ਖੁਦ ਇਸ ਦੇ ਯੋਗ ਹੈ: ਇਸ ਦੇ ਅਣੂ ਰੋਸ਼ਨੀ ਦੀ ਤਰੰਗ-ਲੰਬਾਈ ਦੇ ਮੁਕਾਬਲੇ ਛੋਟੇ ਹਨ।",
"ਇਹ ਰੇਲੇ ਖਿੰਡਾਅ ਹੈ, ਜਿਸ ਦਾ ਨਾਂ ਲਾਰਡ ਰੇਲੇ 'ਤੇ ਰੱਖਿਆ ਗਿਆ ਹੈ, ਜਿਸ ਨੇ ਅਠਾਰਾਂ ਸੌ ਸੱਤਰਵਿਆਂ ਵਿੱਚ ਆਕਾਸ਼ ਦੀ ਰੋਸ਼ਨੀ ਦਾ ਗਣਿਤ ਤਿਆਰ ਕੀਤਾ ਸੀ।",
"ਅਤੇ ਗਣਿਤ ਵਿੱਚ ਇੱਕ ਕੰਡਾ ਹੈ।",
"ਖਿੰਡਾਅ ਦੀ ਤਾਕਤ ਤਰੰਗ-ਲੰਬਾਈ ਦੀ ਉਲਟ ਚੌਥੀ ਘਾਤ ਨਾਲ ਵਧਦੀ ਹੈ।",
"ਸਰਲ ਸ਼ਬਦਾਂ ਵਿੱਚ: ਤਰੰਗ-ਲੰਬਾਈ ਨੂੰ ਅੱਧਾ ਕਰ ਦਿਓ, ਅਤੇ ਖਿੰਡਾਅ ਦੁੱਗਣਾ ਨਹੀਂ ਹੁੰਦਾ, ਨਾ ਹੀ ਚੌਗੁਣਾ — ਇਹ ਸੋਲ੍ਹਾਂ ਗੁਣਾ ਹੋ ਜਾਂਦਾ ਹੈ।",
"ਇਸ ਲਈ ਸਪੈਕਟ੍ਰਮ ਦਾ ਛੋਟਾ ਸਿਰਾ ਲੰਬੇ ਸਿਰੇ ਨਾਲੋਂ ਕਿਤੇ ਵੱਧ ਤਾਕਤ ਨਾਲ ਖਿੰਡਦਾ ਹੈ।",
"ਜਦੋਂ ਸੂਰਜ ਦੀ ਰੋਸ਼ਨੀ ਹਵਾ ਵਿੱਚੋਂ ਲੰਘਦੀ ਹੈ ਤਾਂ ਨੀਲੀ ਰੋਸ਼ਨੀ ਲਾਲ ਨਾਲੋਂ ਕਈ ਗੁਣਾ ਵੱਧ ਖਿੰਡਦੀ ਹੈ।",
"ਉਹ ਖਿੰਡੀ ਹੋਈ ਨੀਲੀ ਰੋਸ਼ਨੀ ਆਕਾਸ਼ ਦੇ ਹਰ ਹਿੱਸੇ ਤੋਂ ਤੁਹਾਡੀ ਅੱਖ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ, ਅਤੇ ਇਸੇ ਲਈ ਆਕਾਸ਼ ਨੀਲਾ ਹੈ।",
"ਬੈਂਗਣੀ ਰੋਸ਼ਨੀ ਹੋਰ ਵੀ ਵੱਧ ਖਿੰਡਦੀ ਹੈ, ਪਰ ਸੂਰਜ ਦੀ ਰੋਸ਼ਨੀ ਵਿੱਚ ਇਹ ਘੱਟ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਤੁਹਾਡੀਆਂ ਅੱਖਾਂ ਇਸ ਪ੍ਰਤੀ ਘੱਟ ਸੰਵੇਦਨਸ਼ੀਲ ਹਨ, ਇਸ ਲਈ ਆਕਾਸ਼ ਨੀਲਾ ਦਿਸਦਾ ਹੈ, ਬੈਂਗਣੀ ਨਹੀਂ।",
"ਹਵਾ ਦੇ ਹਰ ਮੀਟਰ ਵਿੱਚ ਰੋਸ਼ਨੀ ਦਾ ਸਿਰਫ਼ ਇੱਕ ਛੋਟਾ ਜਿਹਾ ਹਿੱਸਾ ਖਿੰਡਦਾ ਹੈ — ਲਗਭਗ ਇੱਕ ਲੱਖ ਵਿੱਚੋਂ ਇੱਕ ਹਿੱਸਾ — ਪਰ ਸੂਰਜ ਦੀ ਰੋਸ਼ਨੀ ਕਿਲੋਮੀਟਰਾਂ ਦੀ ਹਵਾ ਪਾਰ ਕਰਦੀ ਹੈ, ਅਤੇ ਛੋਟੇ-ਛੋਟੇ ਹਿੱਸੇ ਮਿਲ ਕੇ ਇੱਕ ਆਕਾਸ਼ ਬਣ ਜਾਂਦੇ ਹਨ।"],
["ਹੁਣ ਖਿੰਡਾਉਣ ਵਾਲੇ ਨੂੰ ਵੱਡਾ ਕਰੋ।",
"ਜਦੋਂ ਕਣ ਲਗਭਗ ਖੁਦ ਤਰੰਗ-ਲੰਬਾਈ ਦੇ ਆਕਾਰ ਦੇ ਹੁੰਦੇ ਹਨ — ਜਾਂ ਵੱਡੇ — ਤਾਂ ਚੌਥੀ-ਘਾਤ ਦਾ ਨਿਯਮ ਢਿੱਲਾ ਪੈ ਜਾਂਦਾ ਹੈ।",
"ਇਹ ਉਹ ਖੇਤਰ ਹੈ ਜਿਸ ਨੂੰ ਗੁਸਤਾਵ ਮੀ ਨੇ ਉਨੀ ਸੌ ਅੱਠ ਵਿੱਚ ਤਿਆਰ ਕੀਤਾ ਸੀ, ਇੱਕ ਇਕੱਲੇ ਗੋਲੇ ਲਈ ਰੋਸ਼ਨੀ ਦੀਆਂ ਪੂਰੀਆਂ ਸਮੀਕਰਨਾਂ ਨੂੰ ਹੱਲ ਕਰਕੇ।",
"ਬੱਦਲ ਅਤੇ ਧੁੰਦ ਵਿੱਚ ਪਾਣੀ ਦੀਆਂ ਬੂੰਦਾਂ ਇੱਥੇ ਰਹਿੰਦੀਆਂ ਹਨ: ਮਾਈਕ੍ਰੋਮੀਟਰਾਂ ਵਿੱਚ ਫੈਲੀਆਂ, ਰੋਸ਼ਨੀ ਦੇ ਮਾਈਕ੍ਰੋਮੀਟਰ ਦੇ ਹਿੱਸੇ ਦੇ ਮੁਕਾਬਲੇ।",
"ਅਤੇ ਇਸ ਖੇਤਰ ਵਿੱਚ ਖਿੰਡਾਅ ਨੂੰ ਤਰੰਗ-ਲੰਬਾਈ ਦੀ ਲਗਭਗ ਕੋਈ ਪਰਵਾਹ ਨਹੀਂ ਹੁੰਦੀ।",
"ਲਾਲ, ਹਰੀ ਅਤੇ ਨੀਲੀ ਰੋਸ਼ਨੀ ਲਗਭਗ ਬਰਾਬਰ ਖਿੰਡਦੀ ਹੈ — ਇਸ ਲਈ ਖਿੰਡੀ ਹੋਈ ਰੋਸ਼ਨੀ ਆਈ ਹੋਈ ਰੋਸ਼ਨੀ ਦਾ ਰੰਗ ਬਰਕਰਾਰ ਰੱਖਦੀ ਹੈ, ਅਤੇ ਬੱਦਲ ਚਿੱਟੇ ਹੁੰਦੇ ਹਨ।",
"ਧੁੰਦ ਜ਼ਮੀਨੀ ਪੱਧਰ 'ਤੇ ਉਹੀ ਭੌਤਿਕ ਵਿਗਿਆਨ ਹੈ: ਹਰ ਰੰਗ ਹਰ ਪਾਸੇ ਖਿੰਡਿਆ ਹੋਇਆ, ਦੁਨੀਆ ਸਲੇਟੀ-ਚਿੱਟੇ ਰੰਗ ਵਿੱਚ ਧੋਤੀ ਹੋਈ ਅਤੇ ਨਜ਼ਰ ਛੋਟੀ ਹੋ ਗਈ।",
"ਮੀ ਖਿੰਡਾਅ ਰੋਸ਼ਨੀ ਨੂੰ ਪਿੱਛੇ ਨਾਲੋਂ ਅੱਗੇ ਵੱਲ ਵੱਧ ਸੁੱਟਦਾ ਹੈ, ਅਤੇ ਕਣ ਜਿੰਨਾ ਵੱਡਾ ਹੁੰਦਾ ਹੈ, ਅੱਗੇ ਵੱਲ ਦਾ ਸੁੱਟਣਾ ਓਨਾ ਹੀ ਤੇਜ਼ ਹੁੰਦਾ ਹੈ।",
"ਇਸੇ ਲਈ ਸਾਹਮਣੇ ਤੋਂ ਆਉਂਦੀਆਂ ਹੈੱਡਲਾਈਟਾਂ ਧੁੰਦ ਵਿੱਚ ਫੁੱਲ ਜਾਂਦੀਆਂ ਹਨ, ਅਤੇ ਇਸੇ ਲਈ ਸਾਫ਼ ਦਿਨ ਵਿੱਚ ਵੀ ਸੂਰਜ ਦੇ ਨੇੜੇ ਦਾ ਆਕਾਸ਼ ਚਿੱਟਾ ਹੋ ਜਾਂਦਾ ਹੈ।",
"ਦੁੱਧ ਚਿੱਟਾ ਉਸੇ ਕਾਰਨ ਕਰਕੇ ਹੈ ਜਿਸ ਕਾਰਨ ਬੱਦਲ: ਤਰੰਗ-ਲੰਬਾਈ ਦੇ ਆਕਾਰ ਦੀਆਂ ਬੂੰਦਾਂ ਅਤੇ ਕਣ, ਹਰ ਰੰਗ ਨੂੰ ਇੱਕੋ ਜਿਹਾ ਖਿੰਡਾਉਂਦੇ ਹੋਏ।"],
["ਸੂਰਜ ਡੁੱਬਣ ਵੇਲੇ ਦੋਵਾਂ ਖੇਤਰਾਂ ਨੂੰ ਇੱਕੋ ਆਕਾਸ਼ ਸਾਂਝਾ ਕਰਦੇ ਦੇਖੋ।",
"ਸੂਰਜ ਨੀਵਾਂ ਹੋਣ 'ਤੇ, ਇਸ ਦੀ ਰੋਸ਼ਨੀ ਹਵਾ ਵਿੱਚੋਂ ਲੰਬਾ ਰਸਤਾ ਲੈਂਦੀ ਹੈ, ਅਤੇ ਰੇਲੇ ਖਿੰਡਾਅ ਸਾਰੇ ਰਸਤੇ ਵਿੱਚ ਕਿਰਨ ਵਿੱਚੋਂ ਨੀਲਾ ਰੰਗ ਕੱਢਦਾ ਰਹਿੰਦਾ ਹੈ।",
"ਜੋ ਕੁਝ ਸਿੱਧਾ ਤੁਹਾਡੀ ਅੱਖ ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ ਉਹ ਘਟਾਓ ਦੁਆਰਾ ਫਿਲਟਰ ਕੀਤਾ ਗਿਆ ਹੁੰਦਾ ਹੈ: ਸੂਰਜ ਖੁਦ ਪੀਲਾ, ਫਿਰ ਸੰਤਰੀ, ਫਿਰ ਲਾਲ ਹੋ ਜਾਂਦਾ ਹੈ, ਜਦੋਂ ਕਿ ਇਸ ਤੋਂ ਦੂਰ ਦਾ ਆਕਾਸ਼ ਖਿੰਡ ਕੇ ਬਾਹਰ ਨਿਕਲੀ ਰੋਸ਼ਨੀ ਨਾਲ ਨੀਲਾ ਰਹਿੰਦਾ ਹੈ।",
"ਇੱਕ ਕਿਰਨ, ਦੋ ਕਿਸਮਤਾਂ — ਅਤੇ ਦੋਵੇਂ ਖਿੰਡਾਅ ਹਨ।",
"ਖਿੰਡਾਅ ਰੋਸ਼ਨੀ ਨੂੰ ਨਸ਼ਟ ਨਹੀਂ ਕਰਦਾ; ਇਹ ਇਸ ਨੂੰ ਹਿਲਾਉਂਦਾ ਹੈ।",
"ਅਗਲਾ ਐਪੀਸੋਡ ਉਸ ਰੋਸ਼ਨੀ ਬਾਰੇ ਹੈ ਜੋ ਬਿਲਕੁਲ ਵਾਪਸ ਨਹੀਂ ਆਉਂਦੀ।"]]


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
        with open(os.path.join(SUBS, f"scattering.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "scattering.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Light, Sent Elsewhere",
              2: "The Small End: Rayleigh",
              3: "The Large End: Mie",
              4: "The Sunset"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Scattering? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 20, 2026) — native-speaker review recommended before publishing.",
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
