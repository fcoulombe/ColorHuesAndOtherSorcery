"""Subtitles for the Exposure episode — What is Exposure?

Created Dec 20, 2026, with the episode (Ep52 of the 101-episode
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

Outputs: subtitles/exposure.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/exposure.en.studio.srt (English, pre-shifted by the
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




FR = [["L'épisode sur les objectifs a donné à l'exposition sa définition, en un souffle : l'exposition est la quantité de lumière par unité de surface qui atterrit sur le film ou le capteur — la "
  "luminosité à la surface, multipliée par le temps qu'elle s'accumule, mesurée en lux-secondes.",
  'Cet épisode parle du reste : comment un photographe achète cette quantité, et ce que chaque paiement coûte.',
  'Le produit est tout ce qui compte — luminosité fois temps.',
  "Réduisez de moitié la luminosité qui atteint le capteur et doublez le temps, et l'exposition est identique.",
  "Les photographes appellent cet échange la réciprocité, le moteur sous chaque décision d'exposition : il n'y a jamais un seul réglage correct, seulement une famille de réglages équivalents, une "
  'échelle, et le métier est de choisir sur quel barreau se tenir.',
  'Parce que les barreaux ne sont pas gratuits.',
  'Chaque contrôle qui achète de la lumière la paie dans une monnaie différente — et les monnaies sont les trois prochains temps.'],
 ['La monnaie de tout le système est le stop : un stop est un doublement ou une réduction de moitié de la lumière.',
  'Deux contrôles les dépensent honnêtement, en changeant la lumière elle-même.',
  "L'ouverture — l'orifice réglable de l'objectif — fixe le débit : ouvrez-la d'un stop et deux fois la lumière par seconde entre à flots.",
  "L'obturateur fixe la durée : laissez-le ouvert un stop de plus et deux fois le total atterrit.",
  "Une scène peut s'exposer à un cinq centième à travers une ouverture, ou à un cent vingt-cinquième à travers une plus petite — la même exposition, de deux façons.",
  'Mais les effets secondaires diffèrent, et les effets secondaires sont la photographie.',
  "Le prix de l'ouverture est la profondeur de champ, l'épaisseur qui ressort nette — l'épisode cinquante-neuf y consacrera une visite.",
  "Le prix de l'obturateur est le mouvement : ralentissez-le et les choses s'étalent ; accélérez-le et vous gelez l'aile d'un colibri, au prix d'une lumière que la scène n'a peut-être pas.",
  'Chaque exposition est cette négociation : le budget de lumière équilibré, les prix choisis à dessein.'],
 ["Parce que les réglages équivalents forment une famille, les photographes ont il y a longtemps donné à la famille un nom unique : la valeur d'exposition.",
  "EV zéro est l'exposition que vous obtenez à F un pour une seconde.",
  "Chaque pas vers le haut de l'échelle EV réduit la lumière de moitié, un stop par nombre — un seul EV nomme chaque paire ouverture-obturateur qui livre le même total.",
  "Puis l'idée se retourne : exprimez l'EV à ISO cent, et le nombre cesse de décrire les réglages et commence à décrire la scène.",
  "Le plein soleil sur un sujet typique est EV quinze — la fameuse condition du sunny sixteen, F seize à une vitesse d'obturation proche de l'inverse de l'ISO.",
  "À l'intérieur, l'échelle tombe vite : un salon éclairé est entre EV cinq et sept, une rue la nuit plus bas.",
  'Un posemètre, au fond, lit une scène et répond par un de ces nombres.'],
 ["Le troisième contrôle est l'étrange, parce qu'il ne touche pas du tout à la lumière.",
  'Le réglage ISO nomme la sensibilité du film ou du capteur : la quantité de lumière dont le système a besoin pour une image correcte.',
  "Doublez l'ISO et le système a besoin d'un stop de lumière de moins.",
  "D'une façon ou de l'autre, le prix est le bruit.",
  "Le grain dans le film, le moucheté dans le numérique — la taxe de l'ISO est la texture.",
  "Enfin, le placement — la décision qu'aucun posemètre ne peut prendre pour vous.",
  "La plage utile du capteur — l'étendue entre son plancher et son plafond — est plus étroite que celle du monde.",
  "Choisir une exposition signifie choisir quoi perdre : réglez-la haut et les hautes lumières explosent en blanc sans traits ; réglez-la bas et les ombres s'écrasent en noir.",
  "Vous glissez l'exposition à l'intérieur de la plage pour protéger ce qui compte — et quand rien ne rentre, vous trichez : plusieurs expositions, combinées plus tard.",
  'Les épisodes HDR, plus tôt dans cette série, commencent exactement là.']]


ES = [['El episodio de los objetivos dio a la exposición su definición, en un suspiro: la exposición es la cantidad de luz por unidad de área que aterriza sobre la película o el sensor —el brillo de la '
  'imagen en la superficie, multiplicado por el tiempo que se le permite acumularse, medido en lux-segundos.',
  'Este episodio trata del resto: cómo un fotógrafo compra esa cantidad, y lo que cuesta cada pago.',
  'El producto es todo lo que importa: brillo por tiempo.',
  'Reduce a la mitad el brillo que llega al sensor y duplica el tiempo, y la exposición es idéntica.',
  'Los fotógrafos llaman a ese intercambio reciprocidad, el motor bajo cada decisión de exposición: nunca hay un solo ajuste correcto, solo una familia de ajustes equivalentes, una escalera, y el '
  'oficio es elegir en qué peldaño pararse.',
  'Porque los peldaños no son gratis.',
  'Cada control que compra luz cobra por ella en una moneda distinta —y las monedas son los próximos tres tiempos.'],
 ['La moneda de todo el sistema es el paso: un paso es una duplicación o una reducción a la mitad de la luz.',
  'Dos controles los gastan honestamente, cambiando la propia luz.',
  'La abertura —la apertura ajustable del objetivo— fija la tasa: ábrela un paso y entra el doble de luz por segundo.',
  'El obturador fija la duración: déjalo abierto un paso más y aterriza el doble del total.',
  'Una escena puede exponerse a un quinientosavo a través de una abertura, o a un ciento veinticincoavo a través de una más pequeña —la misma exposición, de dos maneras.',
  'Pero los efectos secundarios difieren, y los efectos secundarios son la fotografía.',
  'El precio de la abertura es la profundidad de campo, el espesor que sale nítido —el episodio cincuenta y nueve le dedicará una visita.',
  'El precio del obturador es el movimiento: ralentízalo y las cosas se untan; aceléralo y congelas el ala de un colibrí, costando luz que la escena quizá no tenga.',
  'Cada exposición es esta negociación: el presupuesto de luz equilibrado, los precios elegidos a propósito.'],
 ['Como los ajustes equivalentes forman una familia, los fotógrafos hace mucho dieron a la familia un solo nombre: el valor de exposición.',
  'EV cero es la exposición que obtienes a F uno durante un segundo.',
  'Cada paso hacia arriba en la escalera EV reduce la luz a la mitad, un paso por número —un solo EV nombra cada par abertura-obturador que entrega el mismo total.',
  'La idea se da vuelta: cita el EV a ISO cien, y el número deja de describir los ajustes y empieza a describir la escena.',
  'El pleno sol sobre un sujeto típico es EV quince —la famosa condición sunny sixteen, F dieciséis a una velocidad de obturación cercana al recíproco del ISO.',
  'En interiores cae rápido: un salón iluminado está entre EV cinco y siete, y una calle de noche, más abajo.',
  'Un fotómetro, en el fondo, lee una escena y responde con uno de estos números.'],
 ['El tercer control es el raro, porque no toca la luz en absoluto.',
  'ISO nombra la sensibilidad de la película o del sensor: cuánta luz necesita el sistema para una imagen adecuada.',
  'Duplica el ISO y el sistema necesita un paso menos de luz.',
  'De cualquier manera, el precio es el ruido.',
  'Grano en la película, moteado en lo digital —el impuesto del ISO es la textura.',
  'Por último, la colocación —la decisión que ningún fotómetro puede tomar por ti.',
  'El rango útil del sensor —el tramo entre su suelo y su techo— es más estrecho que el del mundo.',
  'Elegir una exposición significa elegir qué perder: ponla alta y las altas luces estallan a blanco sin rasgos; ponla baja y las sombras se aplastan a negro.',
  'Deslizas la exposición dentro del rango para proteger lo que importa —y cuando nada cabe, haces trampa: varias exposiciones, combinadas después.',
  'Los episodios HDR, antes en esta serie, empiezan exactamente ahí.']]


IT = [["L'episodio sugli obiettivi ha dato all'esposizione la sua definizione, in un respiro: l'esposizione è la quantità di luce per unità di area che atterra sulla pellicola o sul sensore — la "
  "luminosità dell'immagine alla superficie, moltiplicata per il tempo che le è permesso accumularsi, misurata in lux-secondi.",
  'Questo episodio riguarda il resto: come un fotografo compra quella quantità, e cosa costa ogni pagamento.',
  'Il prodotto è tutto ciò che conta — luminosità per tempo.',
  "Dimezza la luminosità che raggiunge il sensore e raddoppia il tempo, e l'esposizione è identica.",
  "I fotografi chiamano quello scambio reciprocità, il motore sotto ogni decisione di esposizione: non c'è mai un'unica impostazione corretta, solo una famiglia di impostazioni equivalenti, una "
  'scala, e il mestiere è scegliere su quale gradino stare.',
  'Perché i gradini non sono gratuiti.',
  'Ogni controllo che compra luce la fa pagare in una valuta diversa — e le valute sono i prossimi tre tempi.'],
 ["La valuta dell'intero sistema è lo stop: uno stop è un raddoppio o un dimezzamento della luce.",
  'Due controlli li spendono onestamente, cambiando la luce stessa.',
  "Il diaframma — l'apertura regolabile dell'obiettivo — fissa il tasso: aprilo di uno stop e il doppio della luce per secondo entra a fiotti.",
  "L'otturatore fissa la durata: lascialo aperto uno stop più a lungo e il doppio del totale atterra.",
  "Una scena luminosa può essere esposta a un cinquecentesimo attraverso un'apertura, o a un centoventicinquesimo attraverso una più piccola — la stessa esposizione, in due modi.",
  'Ma gli effetti collaterali differiscono, e gli effetti collaterali sono la fotografia.',
  "Il prezzo del diaframma è la profondità di campo, lo spessore che viene fuori nitido — l'episodio cinquantanove vi dedicherà una visita.",
  "Il prezzo dell'otturatore è il movimento: rallentalo e le cose si spalmano; acceleralo e congeli l'ala di un colibrì, al costo di luce che la scena potrebbe non avere.",
  'Ogni esposizione è questa negoziazione: il bilancio di luce equilibrato, i prezzi scelti di proposito.'],
 ['Poiché le impostazioni equivalenti formano una famiglia, i fotografi hanno da tempo dato alla famiglia un unico nome: il valore di esposizione.',
  "EV zero è l'esposizione che ottieni a F uno per un secondo.",
  'Ogni passo su per la scala EV dimezza la luce, uno stop per numero — un singolo EV nomina ogni coppia diaframma-otturatore che consegna lo stesso totale.',
  "L'idea si capovolge: cita l'EV a ISO cento, e il numero smette di descrivere le impostazioni e comincia a descrivere la scena.",
  "Il pieno sole su un soggetto tipico è EV quindici — la famosa condizione sunny sixteen, F sedici a un tempo di otturazione vicino al reciproco dell'ISO.",
  'Al chiuso la scala cade in fretta: un soggiorno illuminato è tra EV cinque e sette, una strada di notte ancora più in basso.',
  'Un esposimetro, in fondo, legge una scena e risponde con uno di questi numeri.'],
 ['Il terzo controllo è quello strano, perché non tocca affatto la luce.',
  "ISO nomina la sensibilità della pellicola o del sensore: quanta luce il sistema ha bisogno per un'immagine adeguata.",
  "Raddoppia l'ISO e il sistema ha bisogno di uno stop di luce in meno.",
  'In ogni caso il prezzo è il rumore.',
  "Grana nella pellicola, macchiettatura nel digitale — la tassa dell'ISO è la texture.",
  'Infine, il posizionamento — la decisione che nessun esposimetro può prendere per te.',
  "La gamma utile del sensore — l'intervallo tra il suo pavimento e il suo soffitto — è più stretta di quella del mondo.",
  "Scegliere un'esposizione significa scegliere cosa perdere: impostala alta e le alte luci esplodono in bianco senza tratti; impostala bassa e le ombre si schiacciano in nero.",
  "Fai scivolare l'esposizione dentro la gamma per proteggere ciò che conta — e quando niente ci sta, imbrogli: diverse esposizioni, combinate dopo.",
  'Gli episodi HDR, prima in questa serie, cominciano esattamente lì.']]


PT_BR = [['O episódio das lentes deu à exposição sua definição, em um fôlego: exposição é a quantidade de luz por unidade de área que pousa no filme ou no sensor — o brilho da imagem na superfície, '
  'multiplicado pelo tempo que lhe é permitido acumular, medido em lux-segundos.',
  'Este episódio é sobre o resto: como um fotógrafo compra essa quantidade, e o que cada pagamento custa.',
  'O produto é tudo o que importa — brilho vezes tempo.',
  'Reduza pela metade o brilho que alcança o sensor e dobre o tempo, e a exposição é idêntica.',
  'Os fotógrafos chamam essa troca de reciprocidade, o motor sob cada decisão de exposição: nunca há um único ajuste correto, apenas uma família de ajustes equivalentes, uma escada, e o ofício é '
  'escolher em qual degrau ficar.',
  'Porque os degraus não são gratuitos.',
  'Cada controle que compra luz cobra por ela em uma moeda diferente — e as moedas são os próximos três tempos.'],
 ['A moeda de todo o sistema é o stop: um stop é uma duplicação ou uma redução pela metade da luz.',
  'Dois controles os gastam honestamente, mudando a própria luz.',
  'A abertura — a abertura ajustável da lente — define a taxa: abra-a um stop e o dobro da luz por segundo entra em torrente.',
  'O obturador define a duração: deixe-o aberto um stop a mais e o dobro do total pousa.',
  'Uma cena pode ser exposta a um quinhentésimo através de uma abertura, ou a um cento e vinte e cinco avos através de uma menor — a mesma exposição, de duas maneiras.',
  'Mas os efeitos colaterais diferem, e os efeitos colaterais são a fotografia.',
  'O preço da abertura é a profundidade de campo, a espessura que sai nítida — o episódio cinquenta e nove dedicará uma visita a ela.',
  'O preço do obturador é o movimento: diminua-o e as coisas se espalham pelo quadro; acelere-o e você congela a asa de um beija-flor, custando luz que a cena pode não ter.',
  'Cada exposição é esta negociação: o orçamento de luz equilibrado, os preços escolhidos de propósito.'],
 ['Como os ajustes equivalentes formam uma família, os fotógrafos há muito deram à família um único nome: o valor de exposição.',
  'EV zero é a exposição que você obtém em f/1 por um segundo.',
  'Cada passo acima na escada EV reduz a luz pela metade, um stop por número — um único EV nomeia cada par abertura-obturador que entrega o mesmo total.',
  'A ideia se inverte: cite o EV em ISO cem, e o número para de descrever os ajustes e começa a descrever a cena.',
  'Sol pleno sobre um assunto típico é EV quinze — a famosa condição sunny sixteen, f/16 a uma velocidade de obturador próxima do recíproco do ISO.',
  'Em ambientes internos a escada cai rápido: uma sala de estar iluminada fica entre EV cinco e sete, e uma rua à noite, mais abaixo ainda.',
  'Um fotômetro, no fundo, lê uma cena e responde com um desses números.'],
 ['O terceiro controle é o estranho, porque não toca na luz de forma alguma.',
  'O ISO nomeia a sensibilidade do filme ou do sensor: quanta luz o sistema precisa para fazer uma imagem adequada.',
  'Dobre o ISO e o sistema precisa de um stop a menos de luz.',
  'De qualquer maneira, o preço é o ruído.',
  'Grão no filme, salpico no digital — o imposto do ISO é a textura.',
  'Finalmente, o posicionamento — a decisão que nenhum fotômetro pode tomar por você.',
  'A faixa útil do sensor — o intervalo entre seu piso e seu teto — é mais estreita do que a do mundo.',
  'Escolher uma exposição significa escolher o que perder: ajuste-a alta e as altas luzes estouram para um branco sem feições; ajuste-a baixa e as sombras esmagam para o preto.',
  'Você desliza a exposição dentro da faixa para proteger o que importa — e quando nada cabe, você trapaceia: várias exposições, combinadas depois.',
  'Os episódios HDR, anteriores nesta série, começam exatamente aí.']]


PT_PT = [['O episódio das objetivas deu à exposição a sua definição, num fôlego: exposição é a quantidade de luz por unidade de área que pousa no filme ou no sensor — o brilho da imagem na superfície, '
  'multiplicado pelo tempo que lhe é permitido acumular, medido em lux-segundos.',
  'Este episódio é sobre o resto: como um fotógrafo compra essa quantidade, e o que cada pagamento custa.',
  'O produto é tudo o que importa — brilho vezes tempo.',
  'Reduza para metade o brilho que alcança o sensor e dobre o tempo, e a exposição é idêntica.',
  'Os fotógrafos chamam a essa troca reciprocidade, o motor sob cada decisão de exposição: nunca há um único ajuste correto, apenas uma família de ajustes equivalentes, uma escada, e o ofício é '
  'escolher em qual degrau ficar.',
  'Porque os degraus não são gratuitos.',
  'Cada controlo que compra luz cobra por ela numa moeda diferente — e as moedas são os próximos três tempos.'],
 ['A moeda de todo o sistema é o stop: um stop é uma duplicação ou uma redução para metade da luz.',
  'Dois controlos gastam-nos honestamente, mudando a própria luz.',
  'A abertura — a abertura ajustável da objetiva — define a taxa: abra-a um stop e o dobro da luz por segundo entra em torrente.',
  'O obturador define a duração: deixe-o aberto um stop a mais e o dobro do total pousa.',
  'Uma cena pode ser exposta a um quinhentésimo através de uma abertura, ou a um cento e vinte e cinco avos através de uma menor — a mesma exposição, de duas maneiras.',
  'Mas os efeitos secundários diferem, e os efeitos secundários são a fotografia.',
  'O preço da abertura é a profundidade de campo, a espessura que sai nítida — o episódio cinquenta e nove dedicará uma visita a ela.',
  'O preço do obturador é o movimento: abrande-o e as coisas em movimento espalham-se pelo quadro; acelere-o e congela a asa de um beija-flor, custando luz que a cena pode não ter.',
  'Cada exposição é esta negociação: o orçamento de luz equilibrado, os preços escolhidos de propósito.'],
 ['Como os ajustes equivalentes formam uma família, os fotógrafos há muito deram à família um único nome: o valor de exposição.',
  'EV zero é a exposição que obtém em f/1 por um segundo.',
  'Cada passo acima na escada EV reduz a luz para metade, um stop por número — um único EV nomeia cada par abertura-obturador que entrega o mesmo total.',
  'A ideia inverte-se: cite o EV na sensibilidade de referência de ISO cem, e o número para de descrever os seus ajustes e começa a descrever a cena.',
  'Sol pleno sobre um assunto típico é EV quinze — a famosa condição sunny sixteen, f/16 a uma velocidade de obturador próxima do recíproco do ISO.',
  'Em interiores a escada cai depressa: uma sala de estar iluminada fica algures entre EV cinco e sete, e uma rua à noite, mais abaixo ainda.',
  'Um fotómetro, no fundo, lê uma cena e responde com um destes números.'],
 ['O terceiro controlo é o estranho, porque não toca na luz de forma alguma.',
  'O ISO nomeia a sensibilidade do filme ou do sensor: quanta luz o sistema precisa para fazer uma imagem adequada.',
  'Dobre o ISO e o sistema precisa de um stop a menos de luz.',
  'De qualquer maneira, o preço é o ruído.',
  'Grão no filme, salpico no digital — o imposto do ISO é a textura.',
  'Finalmente, o posicionamento — a decisão que nenhum fotómetro pode tomar por si.',
  'A faixa útil do sensor — o intervalo entre o seu piso e o seu teto — é mais estreita do que a do mundo.',
  'Escolher uma exposição significa escolher o que perder: ajuste-a alta e as altas luzes rebentam para um branco sem feições; ajuste-a baixa e as sombras esmagam para o preto.',
  'Desliza toda a exposição dentro da faixa para proteger o que importa — e quando nada cabe, faz batota: várias exposições da mesma cena, combinadas depois.',
  'Os episódios HDR, anteriores nesta série, começam exatamente aí.']]


ZH = [['镜头那一集给了曝光它的定义，一口气就能说完：曝光是落在胶片或传感器上的每单位面积的光量——表面处图像的亮度，乘以它累积的时间，以勒克斯秒计量。',
  '本集讲的是其余部分：摄影师如何购买那份光量，以及每种支付的代价。',
  '乘积是唯一重要的东西——亮度乘以时间。',
  '把到达传感器的亮度减半，把时间加倍，曝光完全相同。',
  '摄影师把这种交换称为互易律，它是每一个曝光决定之下的引擎：从来没有一个唯一正确的设置，只有一族等效的设置，一架梯子，而手艺在于选择站在哪一级上。',
  '因为梯级不是免费的。',
  '每个购买光的控制都以不同的货币收费——而这些货币就是接下来的三节。'],
 ['整个系统的货币是档：一个档是光的加倍或减半。',
  '两个控制诚实地花费它们，通过改变光本身。',
  '光圈——镜头可调的开口——设定速率：打开一个档，每秒涌入的光加倍。',
  '快门设定时长：多打开一个档，落下的总量加倍。',
  '一个场景可以在五百分之一秒通过一个光圈曝光，或者在一百二十五分之一秒通过一个更小的光圈——同样的曝光，两种方式。',
  '但副作用不同，而副作用就是照片本身。',
  '光圈的代价是景深，即清晰呈现的厚度——第五十九集将专门拜访它。',
  '快门的代价是运动：放慢它，物体便拖影；加快它，你冻结蜂鸟的翅膀，代价是场景可能没有的光。',
  '每一次曝光都是这场谈判：光预算平衡，代价有意选择。'],
 ['因为等效设置形成一个家族，摄影师很久以前给了这个家族一个单一的名字：曝光值。',
  'EV 零是在 f/1 下曝光一秒所得到的曝光。',
  '沿 EV 梯子每上升一级，光就减半，每个数字一个档——单个 EV 就能命名每一对交付相同总量的光圈-快门组合。',
  '这个想法翻转过来：在 ISO 一百下引用 EV，这个数字就不再描述设置，而开始描述场景。',
  '典型主体上的全日照是 EV 十五——著名的 sunny sixteen 条件，f/16 配接近 ISO 倒数的快门速度。',
  '在室内，梯子下降得很快：一个灯火通明的客厅在 EV 五到七之间，夜晚的街道还要更低。',
  '测光表在根本上是读取一个场景，并用这些数字中的一个来回答。'],
 ['第三个控制是奇怪的那个，因为它根本不碰光。',
  'ISO 命名胶片或传感器的灵敏度：系统需要多少光才能做出一张恰当的照片。',
  '把 ISO 加倍，系统需要的光就少一个档。',
  '无论哪种方式，代价都是噪声。',
  '胶片中的颗粒，数字中的斑点——ISO 的税就是纹理。',
  '最后是安置——测光表无法替你做的决定。',
  '传感器的有用范围——它的地板和天花板之间的跨度——比世界的更窄。',
  '选择曝光意味着选择失去什么：设得高，高光便炸成无特征的白色；设得低，阴影便压成黑色。',
  '你把曝光在范围内滑动，以保护重要的东西——而当什么都装不下时，你作弊：同一场景的几次曝光，稍后合成。',
  '本系列前面的 HDR 各集正是从那里开始的。']]


PA = [["ਲੈਂਜ਼ ਐਪੀਸੋਡ ਨੇ ਐਕਸਪੋਜ਼ਰ ਨੂੰ ਇਸ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿੱਤੀ, ਇੱਕ ਸਾਹ ਵਿੱਚ: ਐਕਸਪੋਜ਼ਰ ਰੋਸ਼ਨੀ ਦੀ ਉਹ ਮਾਤਰਾ ਹੈ ਪ੍ਰਤੀ ਇਕਾਈ ਖੇਤਰ ਜੋ ਫਿਲਮ ਜਾਂ ਸੈਂਸਰ 'ਤੇ ਡਿੱਗਦੀ ਹੈ — ਸਤਹ 'ਤੇ ਤਸਵੀਰ ਦੀ ਚਮਕ, ਉਸ ਸਮੇਂ ਨਾਲ ਗੁਣਾ ਜਿਸ ਲਈ ਇਸ "
  'ਨੂੰ ਇਕੱਠਾ ਹੋਣ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ, ਲਕਸ-ਸਕਿੰਟਾਂ ਵਿੱਚ ਮਾਪੀ ਗਈ।',
  'ਇਹ ਐਪੀਸੋਡ ਬਾਕੀ ਸਭ ਬਾਰੇ ਹੈ: ਫੋਟੋਗ੍ਰਾਫਰ ਰੋਸ਼ਨੀ ਦੀ ਉਹ ਮਾਤਰਾ ਕਿਵੇਂ ਖਰੀਦਦਾ ਹੈ, ਅਤੇ ਹਰ ਭੁਗਤਾਨ ਦੀ ਕੀ ਕੀਮਤ ਹੈ।',
  'ਗੁਣਨਫਲ ਹੀ ਸਭ ਕੁਝ ਹੈ ਜੋ ਮਾਇਨੇ ਰੱਖਦਾ ਹੈ — ਚਮਕ ਗੁਣਾ ਸਮਾਂ।',
  'ਸੈਂਸਰ ਤੱਕ ਪਹੁੰਚਣ ਵਾਲੀ ਚਮਕ ਨੂੰ ਅੱਧਾ ਕਰੋ ਅਤੇ ਸਮਾਂ ਦੁੱਗਣਾ ਕਰੋ, ਅਤੇ ਐਕਸਪੋਜ਼ਰ ਇੱਕੋ ਜਿਹਾ ਹੈ।',
  'ਫੋਟੋਗ੍ਰਾਫਰ ਉਸ ਵਟਾਂਦਰੇ ਨੂੰ ਪਰਸਪਰਤਾ ਕਹਿੰਦੇ ਹਨ, ਹਰ ਐਕਸਪੋਜ਼ਰ ਫੈਸਲੇ ਹੇਠ ਇੰਜਣ: ਕਦੇ ਵੀ ਇੱਕ ਸਹੀ ਸੈਟਿੰਗ ਨਹੀਂ ਹੁੰਦੀ, ਸਿਰਫ਼ ਬਰਾਬਰ ਸੈਟਿੰਗਾਂ ਦਾ ਇੱਕ ਪਰਿਵਾਰ ਹੁੰਦਾ ਹੈ, ਇੱਕ ਪੌੜੀ, ਅਤੇ ਕਲਾ ਇਹ ਚੁਣਨਾ ਹੈ ਕਿ ਕਿਸ ਪੌੜੀ '
  "'ਤੇ ਖੜ੍ਹਨਾ ਹੈ।",
  'ਕਿਉਂਕਿ ਪੌੜੀਆਂ ਮੁਫ਼ਤ ਨਹੀਂ ਹਨ।',
  'ਹਰ ਨਿਯੰਤਰਣ ਜੋ ਰੋਸ਼ਨੀ ਖਰੀਦਦਾ ਹੈ ਉਹ ਇਸ ਲਈ ਇੱਕ ਵੱਖਰੀ ਮੁਦਰਾ ਵਿੱਚ ਕੀਮਤ ਲੈਂਦਾ ਹੈ — ਅਤੇ ਮੁਦਰਾਵਾਂ ਅਗਲੇ ਤਿੰਨ ਭਾਗ ਹਨ।'],
 ['ਸਾਰੇ ਸਿਸਟਮ ਦੀ ਮੁਦਰਾ ਸਟਾਪ ਹੈ: ਇੱਕ ਸਟਾਪ ਰੋਸ਼ਨੀ ਦਾ ਦੁੱਗਣਾ ਜਾਂ ਅੱਧਾ ਹੋਣਾ ਹੈ।',
  'ਦੋ ਨਿਯੰਤਰਣ ਇਨ੍ਹਾਂ ਨੂੰ ਇਮਾਨਦਾਰੀ ਨਾਲ ਖਰਚ ਕਰਦੇ ਹਨ, ਖੁਦ ਰੋਸ਼ਨੀ ਨੂੰ ਬਦਲ ਕੇ।',
  'ਅਪਰਚਰ — ਲੈਂਜ਼ ਦਾ ਵਿਵਸਥਿਤ ਖੁੱਲ੍ਹਣ — ਦਰ ਤੈਅ ਕਰਦਾ ਹੈ: ਇਸ ਨੂੰ ਇੱਕ ਸਟਾਪ ਖੋਲ੍ਹੋ ਅਤੇ ਪ੍ਰਤੀ ਸਕਿੰਟ ਦੁੱਗਣੀ ਰੋਸ਼ਨੀ ਅੰਦਰ ਵਗਦੀ ਹੈ।',
  'ਸ਼ਟਰ ਸਮਾਂ ਤੈਅ ਕਰਦਾ ਹੈ: ਇਸ ਨੂੰ ਇੱਕ ਸਟਾਪ ਹੋਰ ਖੁੱਲ੍ਹਾ ਛੱਡੋ ਅਤੇ ਦੁੱਗਣਾ ਕੁੱਲ ਡਿੱਗਦਾ ਹੈ।',
  "ਇੱਕ ਸੀਨ ਇੱਕ ਅਪਰਚਰ ਵਿੱਚੋਂ ਪੰਜ ਸੌਵੇਂ ਸਕਿੰਟ 'ਤੇ, ਜਾਂ ਇੱਕ ਛੋਟੇ ਵਿੱਚੋਂ ਸੌ ਪੱਚੀਵੇਂ 'ਤੇ ਐਕਸਪੋਜ਼ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ — ਉਹੀ ਐਕਸਪੋਜ਼ਰ, ਦੋ ਤਰੀਕਿਆਂ ਨਾਲ।",
  'ਪਰ ਪਾਸੇ ਦੇ ਅਸਰ ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਪਾਸੇ ਦੇ ਅਸਰ ਹੀ ਫੋਟੋ ਹਨ।',
  "ਅਪਰਚਰ ਦੀ ਕੀਮਤ ਖੇਤਰ ਦੀ ਡੂੰਘਾਈ ਹੈ, ਉਹ ਮੋਟਾਈ ਜੋ ਤਿੱਖੀ ਨਿਕਲਦੀ ਹੈ — ਐਪੀਸੋਡ ਉਣਾਹਟਵੇਂ ਇਸ 'ਤੇ ਇੱਕ ਫੇਰੀ ਲਾਵੇਗਾ।",
  "ਸ਼ਟਰ ਦੀ ਕੀਮਤ ਗਤੀ ਹੈ: ਇਸ ਨੂੰ ਹੌਲੀ ਕਰੋ ਅਤੇ ਚੀਜ਼ਾਂ ਧੁੰਦਲੀਆਂ ਹੋ ਜਾਂਦੀਆਂ ਹਨ; ਇਸ ਨੂੰ ਤੇਜ਼ ਕਰੋ ਅਤੇ ਤੁਸੀਂ ਇੱਕ ਹਮਿੰਗਬਰਡ ਦੇ ਖੰਭ ਨੂੰ ਜੰਮਾ ਦਿੰਦੇ ਹੋ, ਉਸ ਰੋਸ਼ਨੀ ਦੀ ਕੀਮਤ 'ਤੇ ਜੋ ਸੀਨ ਕੋਲ ਸ਼ਾਇਦ ਨਾ ਹੋਵੇ।",
  'ਹਰ ਐਕਸਪੋਜ਼ਰ ਇਹੀ ਗੱਲਬਾਤ ਹੈ: ਰੋਸ਼ਨੀ ਦਾ ਬਜਟ ਸੰਤੁਲਿਤ, ਕੀਮਤਾਂ ਜਾਣ-ਬੁੱਝ ਕੇ ਚੁਣੀਆਂ ਹੋਈਆਂ।'],
 ['ਕਿਉਂਕਿ ਬਰਾਬਰ ਸੈਟਿੰਗਾਂ ਇੱਕ ਪਰਿਵਾਰ ਬਣਾਉਂਦੀਆਂ ਹਨ, ਫੋਟੋਗ੍ਰਾਫਰਾਂ ਨੇ ਬਹੁਤ ਪਹਿਲਾਂ ਪਰਿਵਾਰ ਨੂੰ ਇੱਕੋ ਨਾਂ ਦਿੱਤਾ: ਐਕਸਪੋਜ਼ਰ ਮੁੱਲ।',
  "EV ਜ਼ੀਰੋ ਉਹ ਐਕਸਪੋਜ਼ਰ ਹੈ ਜੋ ਤੁਹਾਨੂੰ f/1 'ਤੇ ਇੱਕ ਸਕਿੰਟ ਲਈ ਮਿਲਦਾ ਹੈ।",
  'EV ਪੌੜੀ ਦਾ ਹਰ ਕਦਮ ਉੱਪਰ ਰੋਸ਼ਨੀ ਨੂੰ ਅੱਧਾ ਕਰਦਾ ਹੈ — ਪ੍ਰਤੀ ਨੰਬਰ ਇੱਕ ਸਟਾਪ — ਇਸ ਲਈ ਇੱਕੋ EV ਹਰ ਅਪਰਚਰ-ਅਤੇ-ਸ਼ਟਰ ਜੋੜੀ ਨੂੰ ਨਾਂ ਦਿੰਦਾ ਹੈ ਜੋ ਉਹੀ ਕੁੱਲ ਦਿੰਦੀ ਹੈ।',
  "ਫਿਰ ਵਿਚਾਰ ਮੁੜ ਜਾਂਦਾ ਹੈ: ISO ਸੌ 'ਤੇ EV ਦਾ ਹਵਾਲਾ ਦਿਓ, ਅਤੇ ਨੰਬਰ ਸੈਟਿੰਗਾਂ ਦਾ ਵਰਣਨ ਕਰਨਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ ਅਤੇ ਸੀਨ ਦਾ ਵਰਣਨ ਕਰਨਾ ਸ਼ੁਰੂ ਕਰ ਦਿੰਦਾ ਹੈ।",
  "ਇੱਕ ਆਮ ਵਿਸ਼ੇ 'ਤੇ ਪੂਰੀ ਧੁੱਪ EV ਪੰਦਰਾਂ ਹੈ — ਮਸ਼ਹੂਰ ਸੰਨੀ ਸੋਲਾਂ ਸਥਿਤੀ, f/16 ISO ਦੇ ਉਲਟ ਦੇ ਨੇੜੇ ਸ਼ਟਰ ਗਤੀ 'ਤੇ।",
  'ਅੰਦਰ ਪੌੜੀ ਤੇਜ਼ੀ ਨਾਲ ਡਿੱਗਦੀ ਹੈ: ਇੱਕ ਰੋਸ਼ਨ ਲਿਵਿੰਗ ਰੂਮ EV ਪੰਜ ਅਤੇ ਸੱਤ ਦੇ ਵਿਚਕਾਰ ਹੈ, ਅਤੇ ਰਾਤ ਨੂੰ ਇੱਕ ਸੜਕ ਹੋਰ ਵੀ ਹੇਠਾਂ।',
  "ਇੱਕ ਲਾਈਟ ਮੀਟਰ, ਤਲ 'ਤੇ, ਇੱਕ ਸੀਨ ਨੂੰ ਪੜ੍ਹਦਾ ਹੈ ਅਤੇ ਇਨ੍ਹਾਂ ਵਿੱਚੋਂ ਇੱਕ ਨੰਬਰ ਨਾਲ ਜਵਾਬ ਦਿੰਦਾ ਹੈ।"],
 ['ਤੀਜਾ ਨਿਯੰਤਰਣ ਅਜੀਬ ਹੈ, ਕਿਉਂਕਿ ਇਹ ਰੋਸ਼ਨੀ ਨੂੰ ਬਿਲਕੁਲ ਨਹੀਂ ਛੂਹਦਾ।',
  'ISO ਫਿਲਮ ਜਾਂ ਸੈਂਸਰ ਦੀ ਸੰਵੇਦਨਸ਼ੀਲਤਾ ਨੂੰ ਨਾਂ ਦਿੰਦਾ ਹੈ: ਸਿਸਟਮ ਨੂੰ ਇੱਕ ਸਹੀ ਤਸਵੀਰ ਲਈ ਕਿੰਨੀ ਰੋਸ਼ਨੀ ਦੀ ਲੋੜ ਹੈ।',
  'ISO ਨੂੰ ਦੁੱਗਣਾ ਕਰੋ ਅਤੇ ਸਿਸਟਮ ਨੂੰ ਇੱਕ ਸਟਾਪ ਘੱਟ ਰੋਸ਼ਨੀ ਦੀ ਲੋੜ ਹੈ।',
  'ਕਿਸੇ ਵੀ ਤਰ੍ਹਾਂ ਕੀਮਤ ਸ਼ੋਰ ਹੈ।',
  'ਫਿਲਮ ਵਿੱਚ ਦਾਣਾ, ਡਿਜੀਟਲ ਵਿੱਚ ਧੱਬੇ — ISO ਦਾ ਟੈਕਸ ਬਣਤਰ ਹੈ।',
  'ਅੰਤ ਵਿੱਚ, ਸਥਿਤੀ — ਉਹ ਫੈਸਲਾ ਜੋ ਕੋਈ ਮੀਟਰ ਤੁਹਾਡੇ ਲਈ ਨਹੀਂ ਕਰ ਸਕਦਾ।',
  'ਸੈਂਸਰ ਦੀ ਉਪਯੋਗੀ ਰੇਂਜ — ਇਸ ਦੇ ਫਰਸ਼ ਅਤੇ ਇਸ ਦੀ ਛੱਤ ਵਿਚਕਾਰਲਾ ਫ਼ਾਸਲਾ — ਸੰਸਾਰ ਨਾਲੋਂ ਤੰਗ ਹੈ।',
  'ਐਕਸਪੋਜ਼ਰ ਚੁਣਨਾ ਮਤਲਬ ਹੈ ਕੀ ਗੁਆਉਣਾ ਹੈ ਇਹ ਚੁਣਨਾ: ਇਸ ਨੂੰ ਉੱਚਾ ਰੱਖੋ ਅਤੇ ਹਾਈਲਾਈਟਾਂ ਬਿਨਾਂ ਵਿਸ਼ੇਸ਼ਤਾ ਵਾਲੇ ਚਿੱਟੇ ਵਿੱਚ ਫਟ ਜਾਂਦੀਆਂ ਹਨ; ਇਸ ਨੂੰ ਨੀਵਾਂ ਰੱਖੋ ਅਤੇ ਪਰਛਾਵੇਂ ਕਾਲੇ ਵਿੱਚ ਕੁਚਲੇ ਜਾਂਦੇ ਹਨ।',
  'ਤੁਸੀਂ ਐਕਸਪੋਜ਼ਰ ਨੂੰ ਰੇਂਜ ਦੇ ਅੰਦਰ ਸਰਕਾਉਂਦੇ ਹੋ ਤਾਂ ਜੋ ਜੋ ਮਾਇਨੇ ਰੱਖਦਾ ਹੈ ਉਸ ਦੀ ਰੱਖਿਆ ਕੀਤੀ ਜਾ ਸਕੇ — ਅਤੇ ਜਦੋਂ ਕੁਝ ਵੀ ਨਹੀਂ ਸਮਾਉਂਦਾ, ਤੁਸੀਂ ਧੋਖਾ ਦਿੰਦੇ ਹੋ: ਇੱਕੋ ਸੀਨ ਦੇ ਕਈ ਐਕਸਪੋਜ਼ਰ, ਬਾਅਦ ਵਿੱਚ ਮਿਲਾਏ ਗਏ।',
  'ਇਸ ਲੜੀ ਵਿੱਚ ਪਹਿਲਾਂ ਦੇ HDR ਐਪੀਸੋਡ ਬਿਲਕੁਲ ਉੱਥੋਂ ਸ਼ੁਰੂ ਹੁੰਦੇ ਹਨ।']]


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
        with open(os.path.join(SUBS, f"exposure.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "exposure.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Definition Is One Line; the Craft Is the Rest',
              2: 'Stops, and the Two Honest Controls',
              3: 'Exposure Value: One Number for the Light Itself',
              4: 'The Third Control, and Where to Stand in the Range'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Exposure? ({NAMES[lang]})",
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
