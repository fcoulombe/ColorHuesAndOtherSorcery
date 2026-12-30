"""Subtitles for the Absorption episode — What is Absorption?

Created Dec 21, 2026, with the episode (Ep78 of the 108-episode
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

Outputs: subtitles/absorption.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/absorption.en.studio.srt (English, pre-shifted by the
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


EN = [
['Scattering moved light around.',
'Absorption removes it.',
"When light is absorbed, matter takes up the photon's energy and keeps it — most often as plain heat.",
'A black car roof in summer sun is absorption you can feel.',
'A photon is absorbed when its energy matches a step the material can make — a jump an electron can take, a vibration it can start.',
'Match, and the photon is gone.',
'Miss, and the light passes through or bounces off untouched.',
'So every material carries a private list of the wavelengths it will absorb, and lets the rest go.',
'That list is its absorption spectrum — as close to a fingerprint as matter gets: measure which wavelengths a substance absorbs, and you can name the substance.',
'You never see the wavelengths a thing absorbed.',
'You see the ones it refused.'],
['Take the leaf.',
'Its green pigment, chlorophyll, is built to absorb: it takes in blue and red light strongly, harvesting their energy to power photosynthesis, and absorbs the green in between only weakly.',
'The green is what escapes — reflected off the leaf, passed through it — so the leaf looks green.',
'The leaf is not green because it makes green light.',
'It is green because green is what it keeps least.',
'A lemon runs the same logic with a different list: its skin absorbs the blue and lets the red and green go, and red with green is the mixture your visual system reads as yellow.',
'Sunglasses are absorption worn on the face.',
'What a surface does with the light it does not absorb is the rest of the story of its appearance — but the color starts here, with the keeping.'],
['Absorption is also gradual, and its arithmetic is the arithmetic of multiplication.',
'Pass light through one centimeter of a tinted liquid, and say half of some color survives.',
'Pass it through a second centimeter, and half of what is left survives — a quarter of the original.',
'A third centimeter leaves an eighth.',
'Each equal slice takes the same fraction, never the same amount, so the light dies away exponentially, slice by slice.',
'Two knobs set the rate: thickness — how far the light travels — and concentration — how much absorbing stuff is in the way.',
'And the two knobs trade off evenly — double the thickness has the same effect as double the concentration.',
'Together this is the Beer-Lambert law — found first in starlight dimming through the atmosphere, then in colored solutions.'],
['You will meet this law again, in a paint can.',
'Subtractive mixing is absorption: lay one pigment over another, and the light that comes back is what neither pigment absorbed — which is why mixed paints darken.',
'A renderer keeps the same books.',
"In a simulation, a surface's color is nothing but its absorption list written per wavelength: reflect what you do not absorb, and the reflected remainder is the color.",
'Scattering redirects, absorption retires — together they are the whole fate of light in matter.',
'Sunlight, rain, and geometry: the rainbow, next.',
'No pigment, no filter, no surface doing the keeping — just water drops taking sunlight apart in the open air.'],
]
FR = [
['La diffusion déplaçait la lumière.',
"L'absorption la retire.",
"Quand la lumière est absorbée, la matière prend l'énergie du photon et la garde — le plus souvent comme simple chaleur.",
"Un toit de voiture noir sous le soleil d'été est une absorption que l'on peut sentir.",
"Un photon est absorbé quand son énergie correspond à un pas que le matériau peut franchir — un saut qu'un électron peut faire, une vibration qu'il peut amorcer.",
'Si ça correspond, le photon disparaît.',
'Sinon, la lumière traverse ou rebondit, intacte.',
"Chaque matériau porte donc une liste privée des longueurs d'onde qu'il absorbera, et laisse passer le reste.",
"Cette liste est son spectre d'absorption — ce que la matière a de plus proche d'une empreinte digitale : mesurez les longueurs d'onde qu'une substance absorbe, et vous pouvez nommer la substance.",
"Vous ne voyez jamais les longueurs d'onde qu'une chose a absorbées.",
"Vous voyez celles qu'elle a refusées."],
['Prenez la feuille.',
"Son pigment vert, la chlorophylle, est fait pour absorber : il capte fortement la lumière bleue et rouge, récoltant leur énergie pour alimenter la photosynthèse, et n'absorbe que faiblement le vert entre les deux.",
"Le vert est ce qui s'échappe — réfléchi par la feuille, ou la traversant — alors la feuille paraît verte.",
"La feuille n'est pas verte parce qu'elle fabrique de la lumière verte.",
"Elle est verte parce que le vert est ce qu'elle garde le moins.",
'Un citron suit la même logique avec une autre liste : sa peau absorbe le bleu et laisse aller le rouge et le vert, et le rouge avec le vert est le mélange que votre système visuel lit comme du jaune.',
"Les lunettes de soleil sont de l'absorption portée sur le visage.",
"Ce qu'une surface fait de la lumière qu'elle n'absorbe pas est le reste de l'histoire de son apparence — mais la couleur commence ici, avec ce qui est gardé."],
["L'absorption est aussi graduelle, et son arithmétique est l'arithmétique de la multiplication.",
"Faites passer la lumière à travers un centimètre d'un liquide teinté, et disons que la moitié d'une couleur survit.",
"Faites-la passer à travers un deuxième centimètre, et la moitié de ce qui reste survit — un quart de l'original.",
'Un troisième centimètre en laisse un huitième.',
"Chaque tranche égale prend la même fraction, jamais la même quantité, alors la lumière s'éteint de façon exponentielle, tranche par tranche.",
"Deux boutons règlent le rythme : l'épaisseur — la distance que parcourt la lumière — et la concentration — la quantité de matière absorbante sur le chemin.",
"Et les deux boutons s'échangent à égalité — doubler l'épaisseur a le même effet que doubler la concentration.",
"Ensemble, c'est la loi de Beer-Lambert — découverte d'abord dans la lumière des étoiles s'atténuant à travers l'atmosphère, puis dans les solutions colorées."],
['Vous reverrez cette loi, dans un pot de peinture.',
"Le mélange soustractif est de l'absorption : posez un pigment sur un autre, et la lumière qui revient est ce qu'aucun des deux pigments n'a absorbé — c'est pourquoi les peintures mélangées s'assombrissent.",
'Un moteur de rendu tient les mêmes comptes.',
"Dans une simulation, la couleur d'une surface n'est rien d'autre que sa liste d'absorption écrite longueur d'onde par longueur d'onde : réfléchissez ce que vous n'absorbez pas, et le reste réfléchi est la couleur.",
"La diffusion redirige, l'absorption retire — ensemble, elles sont tout le destin de la lumière dans la matière.",
"Soleil, pluie et géométrie : l'arc-en-ciel, ensuite.",
"Aucun pigment, aucun filtre, aucune surface pour faire le tri — juste des gouttes d'eau qui décomposent la lumière du soleil au grand air."],
]
ES = [
['La dispersión movía la luz de un lado a otro.',
'La absorción la elimina.',
'Cuando la luz es absorbida, la materia toma la energía del fotón y se la queda — la mayoría de las veces como simple calor.',
'Un techo de coche negro bajo el sol de verano es absorción que se puede sentir.',
'Un fotón es absorbido cuando su energía coincide con un paso que el material puede dar: un salto que un electrón puede dar, una vibración que puede iniciar.',
'Si coincide, el fotón desaparece.',
'Si no, la luz atraviesa o rebota intacta.',
'Así que cada material lleva una lista privada de las longitudes de onda que absorberá, y deja ir el resto.',
'Esa lista es su espectro de absorción — lo más cerca de una huella dactilar que tiene la materia: mide qué longitudes de onda absorbe una sustancia, y puedes nombrar la sustancia.',
'Nunca ves las longitudes de onda que una cosa absorbió.',
'Ves las que rechazó.'],
['Toma la hoja.',
'Su pigmento verde, la clorofila, está hecho para absorber: capta con fuerza la luz azul y roja, cosechando su energía para impulsar la fotosíntesis, y absorbe solo débilmente el verde de en medio.',
'El verde es lo que escapa —reflejado por la hoja, o atravesándola—, así que la hoja se ve verde.',
'La hoja no es verde porque fabrique luz verde.',
'Es verde porque el verde es lo que menos se queda.',
'Un limón sigue la misma lógica con una lista distinta: su piel absorbe el azul y deja ir el rojo y el verde, y el rojo con el verde es la mezcla que tu sistema visual lee como amarillo.',
'Las gafas de sol son absorción llevada en la cara.',
'Lo que una superficie hace con la luz que no absorbe es el resto de la historia de su apariencia, pero el color empieza aquí, con lo que se queda.'],
['La absorción también es gradual, y su aritmética es la aritmética de la multiplicación.',
'Pasa luz a través de un centímetro de un líquido teñido, y digamos que sobrevive la mitad de algún color.',
'Pásala a través de un segundo centímetro, y sobrevive la mitad de lo que queda: una cuarta parte del original.',
'Un tercer centímetro deja una octava parte.',
'Cada porción igual toma la misma fracción, nunca la misma cantidad, así que la luz se extingue exponencialmente, porción a porción.',
'Dos mandos fijan el ritmo: el grosor — cuánto viaja la luz — y la concentración — cuánta sustancia absorbente hay en el camino.',
'Y los dos mandos se compensan por igual: doblar el grosor tiene el mismo efecto que doblar la concentración.',
'Juntos, esto es la ley de Beer-Lambert — encontrada primero en la luz de las estrellas atenuándose a través de la atmósfera, y luego en soluciones coloreadas.'],
['Volverás a encontrarte esta ley, en una lata de pintura.',
'La mezcla sustractiva es absorción: pon un pigmento sobre otro, y la luz que vuelve es lo que ninguno de los dos pigmentos absorbió — que es por lo que las pinturas mezcladas se oscurecen.',
'Un renderizador lleva las mismas cuentas.',
'En una simulación, el color de una superficie no es más que su lista de absorción escrita por longitud de onda: refleja lo que no absorbes, y el resto reflejado es el color.',
'La dispersión redirige, la absorción retira: juntas son todo el destino de la luz en la materia.',
'Sol, lluvia y geometría: el arcoíris, a continuación.',
'Sin pigmento, sin filtro, sin superficie haciendo la selección: solo gotas de agua desarmando la luz del sol al aire libre.'],
]
IT = [
['La diffusione spostava la luce in giro.',
"L'assorbimento la rimuove.",
"Quando la luce viene assorbita, la materia prende l'energia del fotone e la trattiene — il più delle volte semplice calore.",
"Un tetto d'auto nero sotto il sole estivo è assorbimento che si può sentire.",
'Un fotone viene assorbito quando la sua energia corrisponde a un passo che il materiale può compiere — un salto che un elettrone può fare, una vibrazione che può avviare.',
'Se corrisponde, il fotone sparisce.',
'Se no, la luce passa attraverso o rimbalza via intatta.',
"Così ogni materiale porta con sé un elenco privato delle lunghezze d'onda che assorbirà, e lascia andare il resto.",
"Quell'elenco è il suo spettro di assorbimento — quanto di più vicino a un'impronta digitale la materia possieda: misura quali lunghezze d'onda una sostanza assorbe, e puoi dare un nome alla sostanza.",
"Non vedi mai le lunghezze d'onda che una cosa ha assorbito.",
'Vedi quelle che ha rifiutato.'],
['Prendi la foglia.',
'Il suo pigmento verde, la clorofilla, è fatto per assorbire: cattura fortemente la luce blu e rossa, raccogliendo la loro energia per alimentare la fotosintesi, e assorbe solo debolmente il verde nel mezzo.',
'Il verde è ciò che sfugge — riflesso dalla foglia, o trasmesso attraverso di essa — così la foglia appare verde.',
'La foglia non è verde perché produce luce verde.',
'È verde perché il verde è ciò che trattiene di meno.',
'Un limone segue la stessa logica con un elenco diverso: la sua buccia assorbe il blu e lascia andare il rosso e il verde, e il rosso con il verde è la miscela che il tuo sistema visivo legge come giallo.',
'Gli occhiali da sole sono assorbimento indossato sul viso.',
'Ciò che una superficie fa con la luce che non assorbe è il resto della storia del suo aspetto, ma il colore inizia qui, con ciò che viene tenuto.'],
["L'assorbimento è anche graduale, e la sua aritmetica è l'aritmetica della moltiplicazione.",
'Fai passare la luce attraverso un centimetro di un liquido colorato, e diciamo che sopravvive metà di un certo colore.',
"Falla passare attraverso un secondo centimetro, e sopravvive metà di ciò che resta — un quarto dell'originale.",
'Un terzo centimetro ne lascia un ottavo.',
'Ogni fetta uguale prende la stessa frazione, mai la stessa quantità, così la luce si spegne in modo esponenziale, fetta dopo fetta.',
"Due manopole impostano il ritmo: lo spessore — quanto lontano viaggia la luce — e la concentrazione — quanta sostanza assorbente c'è sul cammino.",
'E le due manopole si scambiano alla pari — raddoppiare lo spessore ha lo stesso effetto che raddoppiare la concentrazione.',
"Insieme, questa è la legge di Beer-Lambert — trovata prima nella luce delle stelle che si affievoliva attraverso l'atmosfera, poi nelle soluzioni colorate."],
['Incontrerai di nuovo questa legge, in un barattolo di vernice.',
'La miscelazione sottrattiva è assorbimento: stendi un pigmento sopra un altro, e la luce che torna è ciò che nessuno dei due pigmenti ha assorbito — ed è per questo che le vernici mescolate si scuriscono.',
'Un renderer tiene gli stessi conti.',
"In una simulazione, il colore di una superficie non è altro che il suo elenco di assorbimento scritto lunghezza d'onda per lunghezza d'onda: rifletti ciò che non assorbi, e il resto riflesso è il colore.",
"La diffusione reindirizza, l'assorbimento ritira — insieme sono l'intero destino della luce nella materia.",
"Sole, pioggia e geometria: l'arcobaleno, prossimo.",
"Nessun pigmento, nessun filtro, nessuna superficie a fare la scelta — solo gocce d'acqua che scompongono la luce del sole all'aria aperta."],
]
PT_BR = [
['O espalhamento movia a luz de um lado para o outro.',
'A absorção a remove.',
'Quando a luz é absorvida, a matéria toma a energia do fóton e a guarda — na maioria das vezes simples calor.',
'Um teto de carro preto sob o sol de verão é absorção que se pode sentir.',
'Um fóton é absorvido quando sua energia corresponde a um passo que o material pode dar — um salto que um elétron pode dar, uma vibração que ele pode iniciar.',
'Se corresponde, o fóton some.',
'Se não, a luz atravessa ou rebate intacta.',
'Então cada material carrega uma lista privada dos comprimentos de onda que vai absorver, e deixa o resto ir.',
'Essa lista é seu espectro de absorção — o mais perto de uma impressão digital que a matéria tem: meça quais comprimentos de onda uma substância absorve, e você pode nomear a substância.',
'Você nunca vê os comprimentos de onda que uma coisa absorveu.',
'Você vê aqueles que ela recusou.'],
['Pegue a folha.',
'Seu pigmento verde, a clorofila, é feito para absorver: ele capta fortemente a luz azul e vermelha, colhendo sua energia para alimentar a fotossíntese, e absorve apenas fracamente o verde no meio.',
'O verde é o que escapa — refletido pela folha, ou transmitido através dela —, então a folha parece verde.',
'A folha não é verde porque fabrica luz verde.',
'Ela é verde porque o verde é o que ela guarda menos.',
'Um limão segue a mesma lógica com uma lista diferente: sua casca absorve o azul e deixa ir o vermelho e o verde, e o vermelho com o verde é a mistura que o seu sistema visual lê como amarelo.',
'Óculos de sol são absorção vestida no rosto.',
'O que uma superfície faz com a luz que não absorve é o resto da história de sua aparência, mas a cor começa aqui, com o que é guardado.'],
['A absorção também é gradual, e sua aritmética é a aritmética da multiplicação.',
'Passe luz através de um centímetro de um líquido tingido, e digamos que metade de alguma cor sobrevive.',
'Passe através de um segundo centímetro, e metade do que restou sobrevive — um quarto do original.',
'Um terceiro centímetro deixa um oitavo.',
'Cada fatia igual toma a mesma fração, nunca a mesma quantidade, então a luz morre exponencialmente, fatia por fatia.',
'Dois botões definem o ritmo: a espessura — o quanto a luz viaja — e a concentração — quanta substância absorvente há no caminho.',
'E os dois botões se trocam por igual — dobrar a espessura tem o mesmo efeito que dobrar a concentração.',
'Juntos, isso é a lei de Beer-Lambert — encontrada primeiro na luz das estrelas diminuindo ao atravessar a atmosfera, e depois em soluções coloridas.'],
['Você vai encontrar essa lei de novo, em uma lata de tinta.',
'A mistura subtrativa é absorção: coloque um pigmento sobre outro, e a luz que volta é o que nenhum dos dois pigmentos absorveu — e é por isso que tintas misturadas escurecem.',
'Um renderizador mantém as mesmas contas.',
'Em uma simulação, a cor de uma superfície nada mais é que sua lista de absorção escrita por comprimento de onda: reflita o que você não absorve, e o restante refletido é a cor.',
'O espalhamento redireciona, a absorção aposenta — juntos, eles são todo o destino da luz na matéria.',
'Sol, chuva e geometria: o arco-íris, a seguir.',
'Nenhum pigmento, nenhum filtro, nenhuma superfície fazendo a guarda — apenas gotas de água desmontando a luz do sol ao ar livre.'],
]
PT_PT = [
['O espalhamento deslocava a luz de um lado para o outro.',
'A absorção remove-a.',
'Quando a luz é absorvida, a matéria toma a energia do fóton e guarda-a — na maioria das vezes simples calor.',
'O tejadilho preto de um carro sob o sol de verão é absorção que se pode sentir.',
'Um fóton é absorvido quando a sua energia corresponde a um passo que o material pode dar — um salto que um elétron pode dar, uma vibração que ele pode iniciar.',
'Se corresponde, o fóton desaparece.',
'Se não, a luz atravessa ou é refletida intacta.',
'Cada material transporta, assim, uma lista privada dos comprimentos de onda que vai absorver, e deixa ir o resto.',
'Essa lista é o seu espectro de absorção — o mais perto de uma impressão digital que a matéria tem: meça-se quais os comprimentos de onda que uma substância absorve, e consegue-se nomear a substância.',
'Nunca se veem os comprimentos de onda que uma coisa absorveu.',
'Veem-se os que ela recusou.'],
['Pegue na folha.',
'O seu pigmento verde, a clorofila, é feito para absorver: capta fortemente a luz azul e vermelha, colhendo a sua energia para alimentar a fotossíntese, e absorve apenas fracamente o verde do meio.',
'O verde é o que escapa — refletido pela folha, ou transmitido através dela —, pelo que a folha parece verde.',
'A folha não é verde porque fabrica luz verde.',
'É verde porque o verde é aquilo que ela guarda menos.',
'Um limão segue a mesma lógica com uma lista diferente: a sua casca absorve o azul e deixa ir o vermelho e o verde, e o vermelho com o verde é a mistura que o seu sistema visual lê como amarelo.',
'Óculos de sol são absorção vestida no rosto.',
'O que uma superfície faz com a luz que não absorve é o resto da história da sua aparência, mas a cor começa aqui, com o que é guardado.'],
['A absorção também é gradual, e a sua aritmética é a aritmética da multiplicação.',
'Passe luz através de um centímetro de um líquido tingido, e suponha que metade de alguma cor sobrevive.',
'Passe-a através de um segundo centímetro, e sobrevive metade do que restou — um quarto do original.',
'Um terceiro centímetro deixa um oitavo.',
'Cada fatia igual toma a mesma fração, nunca a mesma quantidade, pelo que a luz morre exponencialmente, fatia por fatia.',
'Dois controlos definem o ritmo: a espessura — quanto a luz viaja — e a concentração — quanta substância absorvente há no caminho.',
'E os dois controlos trocam-se por igual — dobrar a espessura tem o mesmo efeito que dobrar a concentração.',
'Juntos, isto é a lei de Beer-Lambert — encontrada primeiro na luz das estrelas a diminuir ao atravessar a atmosfera, e depois em soluções coloridas.'],
['Essa lei volta a aparecer, numa lata de tinta.',
'A mistura subtrativa é absorção: coloque um pigmento sobre outro, e a luz que volta é aquilo que nenhum dos dois pigmentos absorveu — e é por isso que as tintas misturadas escurecem.',
'Um renderizador mantém as mesmas contas.',
'Numa simulação, a cor de uma superfície nada mais é do que a sua lista de absorção escrita por comprimento de onda: reflita-se o que não se absorve, e o restante refletido é a cor.',
'O espalhamento redireciona, a absorção aposenta — juntos, são todo o destino da luz na matéria.',
'Sol, chuva e geometria: o arco-íris, a seguir.',
'Nenhum pigmento, nenhum filtro, nenhuma superfície a fazer a guarda — apenas gotas de água a desmontar a luz do sol ao ar livre.'],
]
ZH = [
['散射把光挪来挪去。',
'吸收则把光去除。',
'当光被吸收时，物质吸收光子的能量并将其保留——大多数情况下就是普通的热量。',
'夏日阳光下的黑色车顶，就是一种你能感受到的吸收。',
'当光子的能量与材料能跃迁的能级相匹配时——电子可以跃迁的一步，分子可以开始的一种振动——光子就会被吸收。',
'匹配，光子就消失。',
'不匹配，光就会穿过或原封不动地反射回去。',
'因此，每种材料都携带一份私人的清单，列出它会吸收的波长，并放行其余的波长。',
'这份清单就是它的吸收光谱——是物质最接近指纹的东西：测量一种物质吸收哪些波长，你就能说出这种物质的名称。',
'你永远看不到某个东西吸收掉的那些波长。',
'你看到的是它拒绝的那些波长。'],
['拿叶子来说。',
'它的绿色色素——叶绿素——就是为吸收而生的：它强烈地吸收蓝光和红光，收集它们的能量来驱动光合作用，而对中间的绿光只微弱地吸收。',
'绿光是逃逸出去的那部分——被叶子反射，或穿透叶子——所以叶子看起来是绿色的。',
'叶子之所以是绿色，并不是因为它制造绿光。',
'它之所以是绿色，是因为绿色是它保留得最少的部分。',
'柠檬遵循同样的逻辑，只是清单不同：它的皮吸收蓝光，放行红光和绿光，而红光与绿光的混合正是你的视觉系统解读为黄色的东西。',
'太阳镜就是戴在脸上的吸收。',
'表面对它不吸收的光所做的事情，是它外观故事的其余部分，但颜色从这里开始，从保留开始。'],
['吸收也是渐进的，它的算术是乘法的算术。',
'让光穿过一厘米厚的有色液体，假设某种颜色有一半存活下来。',
'再穿过第二厘米，剩下的一半存活下来——是原来的四分之一。',
'第三厘米留下八分之一。',
'每一个等厚的切片取走相同的比例，从不取走相同的量，所以光以指数方式逐片消亡。',
'两个旋钮决定这个速率：厚度——光行进的距离——和浓度——路上有多少吸收物质。',
'而这两个旋钮可以等价交换——厚度加倍与浓度加倍效果相同。',
'合在一起，这就是比尔-朗伯定律——它最早发现于星光穿过大气层时的变暗，后来又在有色溶液中被发现。'],
['你会在一罐油漆中再次遇到这条定律。',
'减法混合就是吸收：将一种颜料叠加在另一种颜料之上，返回的光是两种颜料都没有吸收的部分——这就是为什么混合颜料会变暗。',
'渲染器保持着同样的账目。',
'在模拟中，表面的颜色无非是其按波长写出的吸收清单：反射你未吸收的部分，反射后的剩余部分就是颜色。',
'散射改变方向，吸收则退场——两者共同构成光在物质中的全部命运。',
'阳光、雨水和几何学：接下来是彩虹。',
'没有颜料，没有滤光片，没有表面在做保留——只有水滴在露天中将阳光分解开来。'],
]
PA = [
['ਖਿੰਡਾਅ ਰੋਸ਼ਨੀ ਨੂੰ ਇਧਰ-ਉਧਰ ਘੁੰਮਾਉਂਦਾ ਸੀ।',
'ਸੋਸ਼ਣ ਇਸ ਨੂੰ ਹਟਾ ਦਿੰਦਾ ਹੈ।',
'ਜਦੋਂ ਰੋਸ਼ਨੀ ਸੋਸ਼ਿਤ ਹੁੰਦੀ ਹੈ, ਤਾਂ ਪਦਾਰਥ ਫੋਟੋਨ ਦੀ ਊਰਜਾ ਲੈ ਲੈਂਦਾ ਹੈ ਅਤੇ ਇਸ ਨੂੰ ਰੱਖ ਲੈਂਦਾ ਹੈ — ਅਕਸਰ ਸਾਦੀ ਗਰਮੀ।',
'ਗਰਮੀਆਂ ਦੀ ਧੁੱਪ ਵਿੱਚ ਕਾਰ ਦੀ ਕਾਲੀ ਛੱਤ ਉਹ ਸੋਸ਼ਣ ਹੈ ਜਿਸ ਨੂੰ ਤੁਸੀਂ ਮਹਿਸੂਸ ਕਰ ਸਕਦੇ ਹੋ।',
'ਇੱਕ ਫੋਟੋਨ ਤਦ ਸੋਸ਼ਿਤ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਇਸ ਦੀ ਊਰਜਾ ਉਸ ਕਦਮ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ ਜੋ ਪਦਾਰਥ ਚੁੱਕ ਸਕਦਾ ਹੈ — ਇੱਕ ਛਾਲ ਜੋ ਇੱਕ ਇਲੈਕਟ੍ਰੌਨ ਮਾਰ ਸਕਦਾ ਹੈ, ਇੱਕ ਕੰਬਣੀ ਜੋ ਇਹ ਸ਼ੁਰੂ ਕਰ ਸਕਦਾ ਹੈ।',
'ਮੇਲ ਖਾਧਾ, ਅਤੇ ਫੋਟੋਨ ਖ਼ਤਮ।',
'ਮੇਲ ਨਾ ਖਾਧਾ, ਤਾਂ ਰੋਸ਼ਨੀ ਲੰਘ ਜਾਂਦੀ ਹੈ ਜਾਂ ਅਛੂਤੀ ਵਾਪਸ ਉਛਲ ਜਾਂਦੀ ਹੈ।',
'ਇਸ ਲਈ ਹਰ ਪਦਾਰਥ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਦੀ ਇੱਕ ਨਿੱਜੀ ਸੂਚੀ ਰੱਖਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਇਹ ਸੋਸ਼ਿਤ ਕਰੇਗਾ, ਅਤੇ ਬਾਕੀਆਂ ਨੂੰ ਜਾਣ ਦਿੰਦਾ ਹੈ।',
'ਉਹ ਸੂਚੀ ਇਸ ਦਾ ਸੋਸ਼ਣ ਸਪੈਕਟ੍ਰਮ ਹੈ — ਪਦਾਰਥ ਕੋਲ ਉਂਗਲੀ-ਨਿਸ਼ਾਨ ਦੇ ਸਭ ਤੋਂ ਨੇੜੇ ਦੀ ਚੀਜ਼: ਮਾਪੋ ਕਿ ਕੋਈ ਪਦਾਰਥ ਕਿਹੜੀਆਂ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਸੋਸ਼ਿਤ ਕਰਦਾ ਹੈ, ਅਤੇ ਤੁਸੀਂ ਉਸ ਪਦਾਰਥ ਦਾ ਨਾਂ ਲੈ ਸਕਦੇ ਹੋ।',
'ਤੁਸੀਂ ਕਦੇ ਉਹ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਨਹੀਂ ਦੇਖਦੇ ਜੋ ਕਿਸੇ ਚੀਜ਼ ਨੇ ਸੋਸ਼ਿਤ ਕੀਤੀਆਂ।',
'ਤੁਸੀਂ ਉਹ ਦੇਖਦੇ ਹੋ ਜਿਨ੍ਹਾਂ ਨੂੰ ਇਸ ਨੇ ਇਨਕਾਰ ਕੀਤਾ।'],
['ਪੱਤੇ ਨੂੰ ਲਵੋ।',
'ਇਸ ਦਾ ਹਰਾ ਰੰਗਦਾਰ ਪਦਾਰਥ, ਕਲੋਰੋਫਿਲ, ਸੋਸ਼ਣ ਲਈ ਹੀ ਬਣਿਆ ਹੈ: ਇਹ ਨੀਲੀ ਅਤੇ ਲਾਲ ਰੋਸ਼ਨੀ ਨੂੰ ਜ਼ੋਰ ਨਾਲ ਲੈਂਦਾ ਹੈ, ਉਨ੍ਹਾਂ ਦੀ ਊਰਜਾ ਨੂੰ ਪ੍ਰਕਾਸ਼-ਸੰਸਲੇਸ਼ਣ ਚਲਾਉਣ ਲਈ ਇਕੱਠਾ ਕਰਦਾ ਹੈ, ਅਤੇ ਵਿਚਕਾਰਲੀ ਹਰੀ ਰੋਸ਼ਨੀ ਨੂੰ ਸਿਰਫ਼ ਕਮਜ਼ੋਰ ਢੰਗ ਨਾਲ ਸੋਸ਼ਿਤ ਕਰਦਾ ਹੈ।',
'ਹਰੀ ਰੋਸ਼ਨੀ ਉਹ ਹੈ ਜੋ ਬਚ ਨਿਕਲਦੀ ਹੈ — ਪੱਤੇ ਤੋਂ ਪਰਾਵਰਤਿਤ ਹੋ ਕੇ, ਜਾਂ ਇਸ ਵਿੱਚੋਂ ਲੰਘ ਕੇ — ਇਸ ਲਈ ਪੱਤਾ ਹਰਾ ਦਿਸਦਾ ਹੈ।',
'ਪੱਤਾ ਇਸ ਲਈ ਹਰਾ ਨਹੀਂ ਹੈ ਕਿਉਂਕਿ ਇਹ ਹਰੀ ਰੋਸ਼ਨੀ ਬਣਾਉਂਦਾ ਹੈ।',
'ਇਹ ਇਸ ਲਈ ਹਰਾ ਹੈ ਕਿਉਂਕਿ ਹਰੀ ਉਹ ਰੋਸ਼ਨੀ ਹੈ ਜਿਸ ਨੂੰ ਇਹ ਸਭ ਤੋਂ ਘੱਟ ਰੱਖਦਾ ਹੈ।',
'ਇੱਕ ਨਿੰਬੂ ਉਹੀ ਤਰਕ ਇੱਕ ਵੱਖਰੀ ਸੂਚੀ ਨਾਲ ਚਲਾਉਂਦਾ ਹੈ: ਇਸ ਦੀ ਛਿੱਲ ਨੀਲੀ ਰੋਸ਼ਨੀ ਸੋਸ਼ਿਤ ਕਰਦੀ ਹੈ ਅਤੇ ਲਾਲ ਤੇ ਹਰੀ ਨੂੰ ਜਾਣ ਦਿੰਦੀ ਹੈ, ਅਤੇ ਲਾਲ ਹਰੀ ਨਾਲ ਮਿਲ ਕੇ ਉਹ ਮਿਸ਼ਰਣ ਹੈ ਜਿਸ ਨੂੰ ਤੁਹਾਡੀ ਦ੍ਰਿਸ਼ਟੀ ਪ੍ਰਣਾਲੀ ਪੀਲਾ ਪੜ੍ਹਦੀ ਹੈ।',
"ਧੁੱਪ ਦੇ ਚਸ਼ਮੇ ਚਿਹਰੇ 'ਤੇ ਪਹਿਨਿਆ ਸੋਸ਼ਣ ਹਨ।",
'ਇੱਕ ਸਤ੍ਹਾ ਉਸ ਰੋਸ਼ਨੀ ਨਾਲ ਕੀ ਕਰਦੀ ਹੈ ਜਿਸ ਨੂੰ ਇਹ ਸੋਸ਼ਿਤ ਨਹੀਂ ਕਰਦੀ, ਉਹ ਇਸ ਦੀ ਦਿੱਖ ਦੀ ਕਹਾਣੀ ਦਾ ਬਾਕੀ ਹਿੱਸਾ ਹੈ, ਪਰ ਰੰਗ ਇੱਥੋਂ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, ਰੱਖਣ ਨਾਲ।'],
['ਸੋਸ਼ਣ ਵੀ ਹੌਲੀ-ਹੌਲੀ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਇਸ ਦਾ ਹਿਸਾਬ ਗੁਣਾ ਦਾ ਹਿਸਾਬ ਹੈ।',
'ਰੋਸ਼ਨੀ ਨੂੰ ਇੱਕ ਰੰਗੀਨ ਤਰਲ ਦੇ ਇੱਕ ਸੈਂਟੀਮੀਟਰ ਵਿੱਚੋਂ ਲੰਘਾਓ, ਅਤੇ ਮੰਨ ਲਵੋ ਕਿ ਕਿਸੇ ਰੰਗ ਦਾ ਅੱਧਾ ਹਿੱਸਾ ਬਚ ਜਾਂਦਾ ਹੈ।',
'ਇਸ ਨੂੰ ਦੂਜੇ ਸੈਂਟੀਮੀਟਰ ਵਿੱਚੋਂ ਲੰਘਾਓ, ਅਤੇ ਜੋ ਬਚਿਆ ਸੀ ਉਸ ਦਾ ਅੱਧਾ ਬਚਦਾ ਹੈ — ਅਸਲ ਦਾ ਇੱਕ ਚੌਥਾਈ।',
'ਤੀਜਾ ਸੈਂਟੀਮੀਟਰ ਅੱਠਵਾਂ ਹਿੱਸਾ ਛੱਡਦਾ ਹੈ।',
'ਹਰ ਬਰਾਬਰ ਟੁਕੜਾ ਉਹੀ ਹਿੱਸਾ ਲੈਂਦਾ ਹੈ, ਕਦੇ ਉਹੀ ਮਾਤਰਾ ਨਹੀਂ, ਇਸ ਲਈ ਰੋਸ਼ਨੀ ਘਾਤਾਂਕੀ ਢੰਗ ਨਾਲ ਮਰਦੀ ਜਾਂਦੀ ਹੈ, ਟੁਕੜਾ-ਦਰ-ਟੁਕੜਾ।',
'ਦੋ ਘੁੰਡੀਆਂ ਦਰ ਤੈਅ ਕਰਦੀਆਂ ਹਨ: ਮੋਟਾਈ — ਰੋਸ਼ਨੀ ਕਿੰਨੀ ਦੂਰ ਯਾਤਰਾ ਕਰਦੀ ਹੈ — ਅਤੇ ਗਾੜ੍ਹਾਪਣ — ਰਸਤੇ ਵਿੱਚ ਕਿੰਨਾ ਸੋਸ਼ਣ ਕਰਨ ਵਾਲਾ ਪਦਾਰਥ ਹੈ।',
'ਅਤੇ ਦੋਵੇਂ ਘੁੰਡੀਆਂ ਬਰਾਬਰ ਵਟਾਂਦਰਾ ਕਰਦੀਆਂ ਹਨ — ਮੋਟਾਈ ਦੁੱਗਣੀ ਕਰਨ ਦਾ ਉਹੀ ਅਸਰ ਹੈ ਜੋ ਗਾੜ੍ਹਾਪਣ ਦੁੱਗਣਾ ਕਰਨ ਦਾ।',
'ਇਕੱਠੇ ਇਹ ਬੀਅਰ-ਲੈਂਬਰਟ ਨਿਯਮ ਹੈ — ਪਹਿਲਾਂ ਤਾਰਿਆਂ ਦੀ ਰੋਸ਼ਨੀ ਦੇ ਵਾਯੂਮੰਡਲ ਵਿੱਚੋਂ ਲੰਘਦਿਆਂ ਮੱਧਮ ਪੈਣ ਵਿੱਚ ਲੱਭਿਆ ਗਿਆ, ਫਿਰ ਰੰਗੀਨ ਘੋਲਾਂ ਵਿੱਚ।'],
['ਤੁਸੀਂ ਇਸ ਨਿਯਮ ਨੂੰ ਫਿਰ ਮਿਲੋਗੇ, ਇੱਕ ਪੇਂਟ ਦੇ ਡੱਬੇ ਵਿੱਚ।',
'ਘਟਾਓ ਮਿਸ਼ਰਣ ਹੀ ਸੋਸ਼ਣ ਹੈ: ਇੱਕ ਰੰਗਦਾਰ ਪਦਾਰਥ ਦੂਜੇ ਉੱਤੇ ਲਾਓ, ਅਤੇ ਜੋ ਰੋਸ਼ਨੀ ਵਾਪਸ ਆਉਂਦੀ ਹੈ ਉਹ ਹੈ ਜੋ ਦੋਵਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਨੇ ਵੀ ਸੋਸ਼ਿਤ ਨਹੀਂ ਕੀਤੀ — ਜਿਸ ਕਰਕੇ ਮਿਲਾਏ ਹੋਏ ਪੇਂਟ ਗੂੜ੍ਹੇ ਹੋ ਜਾਂਦੇ ਹਨ।',
'ਇੱਕ ਰੈਂਡਰਰ ਉਹੀ ਹਿਸਾਬ-ਕਿਤਾਬ ਰੱਖਦਾ ਹੈ।',
'ਇੱਕ ਸਿਮੂਲੇਸ਼ਨ ਵਿੱਚ, ਇੱਕ ਸਤ੍ਹਾ ਦਾ ਰੰਗ ਇਸ ਦੀ ਤਰੰਗ-ਲੰਬਾਈ ਅਨੁਸਾਰ ਲਿਖੀ ਸੋਸ਼ਣ ਸੂਚੀ ਤੋਂ ਵੱਧ ਕੁਝ ਨਹੀਂ: ਜੋ ਤੁਸੀਂ ਸੋਸ਼ਿਤ ਨਹੀਂ ਕਰਦੇ ਉਸ ਨੂੰ ਪਰਾਵਰਤਿਤ ਕਰੋ, ਅਤੇ ਪਰਾਵਰਤਿਤ ਬਾਕੀ ਹੀ ਰੰਗ ਹੈ।',
'ਖਿੰਡਾਅ ਮੁੜ-ਦਿਸ਼ਾ ਦਿੰਦਾ ਹੈ, ਸੋਸ਼ਣ ਸੇਵਾਮੁਕਤ ਹੋ ਜਾਂਦਾ ਹੈ — ਇਕੱਠੇ ਇਹ ਪਦਾਰਥ ਵਿੱਚ ਰੋਸ਼ਨੀ ਦੀ ਸਾਰੀ ਕਿਸਮਤ ਹਨ।',
'ਸੂਰਜ ਦੀ ਰੋਸ਼ਨੀ, ਮੀਂਹ, ਅਤੇ ਜਿਓਮੈਟਰੀ: ਸਤਰੰਗੀ ਪੀਂਘ, ਅਗਲੀ।',
'ਕੋਈ ਰੰਗਦਾਰ ਪਦਾਰਥ ਨਹੀਂ, ਕੋਈ ਫਿਲਟਰ ਨਹੀਂ, ਕੋਈ ਸਤ੍ਹਾ ਰੱਖਣ ਦਾ ਕੰਮ ਨਹੀਂ ਕਰ ਰਹੀ — ਸਿਰਫ਼ ਪਾਣੀ ਦੀਆਂ ਬੂੰਦਾਂ ਖੁੱਲ੍ਹੀ ਹਵਾ ਵਿੱਚ ਸੂਰਜ ਦੀ ਰੋਸ਼ਨੀ ਨੂੰ ਵੱਖ-ਵੱਖ ਕਰ ਰਹੀਆਂ ਹਨ।'],
]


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
        with open(os.path.join(SUBS, f"absorption.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "absorption.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Light That Stays",
              2: "Why Things Have Color",
              3: "Thicker, Stronger, Exponential",
              4: "The Keeping, at Work"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Absorption? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 21, 2026) — native-speaker review recommended before publishing.",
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
