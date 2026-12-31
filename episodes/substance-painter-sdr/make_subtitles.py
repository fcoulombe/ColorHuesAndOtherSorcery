"""Subtitles for the Dissolve episode — What is Dissolve?

Created Dec 30, 2026, with the episode (Ep134 of the 172-episode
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

Outputs: subtitles/dissolve.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/dissolve.en.studio.srt (English, pre-shifted by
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


# Dissolve (Ep134) subtitle translations — sentence-aligned
# to the English beats (6/6/6/9). Machine drafts for owner review.
FR = [["Le premier atlas de cette série a démonté la couleur en espaces et en modèles.", "Celui-ci démonte l'autre mystère quotidien : les modes de fusion — la liste présente dans chaque éditeur, qui décide comment un calque supérieur se mélange à ce qui se trouve en dessous.", "Vingt-cinq d'entre eux reçoivent un épisode chacun, et la liste s'ouvre sur le réfractaire.", "Chaque mode à venir est une petite fonction : deux nombres en entrée, un nombre en sortie, calculée pixel par pixel.", "Dissolve ne calcule rien.", "Là où les autres modes mélangent, dissolve distribue : chaque pixel du résultat est pris entier dans l'un ou l'autre des calques, et le hasard décide lequel."], ["Le mécanisme tient en une phrase : pour chaque pixel, l'éditeur lance une pièce truquée.", "Face — avec une probabilité pondérée par l'opacité du calque supérieur — le pixel affiche la couleur du calque supérieur, intacte.", "Pile, il affiche l'arrière-plan, intact.", "Aucune moyenne n'est jamais calculée ; aucun mélange partiel n'existe nulle part dans l'image.", "À pleine opacité, la pièce tombe toujours sur face, et dissolve ne se distingue pas du mode normal : le calque supérieur recouvre simplement.", "Baissez l'opacité et pile commence à gagner — mais au lieu de s'estomper uniformément, le calque supérieur se perce de trous, dispersés au hasard, chacun un pixel d'arrière-plan pur qui transparaît."], ["Alors, partout où un mélange normal adoucirait, dissolve crépite.", "Un bord en fondu — l'alpha glissant doucement de plein à vide — devient une gerbe de pixels épars, plus dense là où le calque est fort, plus clairsemée là où il s'estompe, comme une bombe de peinture qui s'épuise.", "Un pinceau doux à faible opacité peint de la neige statique.", "Une ombre portée se dissout en sable.", "Les éditeurs le gardent précisément pour ce grain : champs d'étoiles, fondus en bruit, transitions en pointillé — partout où la texture du hasard est le but.", "C'est le truc de la porte moustiquaire de l'épisode vingt-huit, avec le motif mélangé : là, un motif fixe de trous simulait la transparence ; ici les trous sont distribués par le hasard, et l'opacité fixe les chances."], ["Le gabarit que cet atlas applique à chaque mode demande une couleur neutre — la valeur du calque supérieur qui ne change rien.", "Dissolve n'en a pas.", "Son neutre n'est pas une couleur du tout : c'est une absence, une opacité de zéro.", "Il n'assombrit pas non plus qu'il n'éclaircit.", "Il sélectionne — et parce qu'il ne fait que sélectionner, il ne crée rien : chaque valeur du résultat existait déjà dans l'un des deux calques.", "Il vit dans Photoshop, GIMP et Krita, mais pas dans la liste de fusion du web, ni dans PDF.", "En données linéaires et HDR, la pièce se lance de la même façon — Photoshop propose même dissolve dans son mode trente-deux bits — parce qu'un choix entre deux valeurs n'a besoin d'aucune marge et ne craint aucune plage.", "Ensuite, le tempérament opposé : un mode sans aucun hasard, qui garde simplement le nombre le plus sombre.", "Darken."]]

ES = [["El primer atlas de esta serie desarmó el color en espacios y modelos.", "Este desarma el otro misterio cotidiano: los modos de fusión — la lista en cada editor que decide cómo una capa superior se mezcla con lo que hay debajo.", "Veinticinco de ellos reciben un episodio cada uno, y la lista se abre con el rebelde.", "Cada modo por venir es una función pequeña: dos números entran, un número sale, calculada píxel a píxel.", "Dissolve no calcula nada.", "Donde los demás modos mezclan, dissolve reparte: cada píxel del resultado se toma entero de una capa o de la otra, y el azar decide cuál."], ["El mecanismo cabe en una frase: por cada píxel, el editor lanza una moneda cargada.", "Cara — con probabilidad ponderada por la opacidad de la capa superior — el píxel muestra el color de la capa superior, intacto.", "Cruz, muestra el fondo, intacto.", "Nunca se calcula ningún promedio; no existe ninguna mezcla parcial en ninguna parte de la imagen.", "A opacidad plena la moneda siempre cae en cara, y dissolve es indistinguible del modo normal: la capa superior simplemente cubre.", "Baja la opacidad y la cruz empieza a ganar — pero en vez de desvanecerse uniformemente, en la capa superior se abren agujeros, dispersos al azar, cada uno un píxel de fondo puro que se asoma."], ["Así, donde una fusión normal suavizaría, dissolve crepita.", "Un borde difuminado — el alfa deslizándose suavemente de lleno a vacío — se convierte en una rociada de píxeles sueltos, más densa donde la capa es fuerte, más rala donde se desvanece, como un aerosol que se agota.", "Un pincel suave a baja opacidad pinta estática.", "Una sombra paralela se disuelve en arena.", "Los editores lo conservan exactamente por ese grano: campos de estrellas, fundidos de ruido, transiciones punteadas — donde sea que la textura del azar sea el objetivo.", "Es el truco de la puerta mosquitera del episodio veintiocho con el patrón barajado: allí, un patrón fijo de agujeros fingía transparencia; aquí los agujeros los reparte el azar, y la opacidad fija las probabilidades."], ["La plantilla que este atlas aplica a cada modo pide un color neutro — el valor de la capa superior que no cambia nada.", "Dissolve no tiene ninguno.", "Su neutro no es un color en absoluto: es ausencia, una opacidad de cero.", "Tampoco oscurece ni aclara.", "Selecciona — y como solo selecciona, no crea nada: cada valor del resultado ya existía en una de las dos capas.", "Vive en Photoshop, GIMP y Krita, pero no en la lista de fusión de la web, ni en PDF.", "En datos lineales y HDR la moneda se lanza igual — Photoshop incluso ofrece dissolve en su modo de treinta y dos bits — porque una elección entre dos valores no necesita margen ni teme a ningún rango.", "A continuación, el temperamento opuesto: un modo sin nada de azar, que simplemente conserva el número más oscuro.", "Darken."]]

IT = [["Il primo atlante di questa serie ha smontato il colore in spazi e modelli.", "Questo smonta l'altro mistero quotidiano: i metodi di fusione — l'elenco in ogni editor che decide come un livello superiore si mescola con ciò che sta sotto.", "Venticinque di loro ricevono un episodio ciascuno, e l'elenco si apre con il renitente.", "Ogni metodo a venire è una piccola funzione: due numeri in entrata, un numero in uscita, calcolata pixel per pixel.", "Dissolve non calcola nulla.", "Dove gli altri metodi fondono, dissolve distribuisce: ogni pixel del risultato è preso intero da uno dei due livelli, e il caso decide quale."], ["Il meccanismo sta in una frase: per ogni pixel, l'editor lancia una moneta truccata.", "Testa — con probabilità pesata dall'opacità del livello superiore — il pixel mostra il colore del livello superiore, intatto.", "Croce, mostra lo sfondo, intatto.", "Non viene mai calcolata nessuna media; nessuna fusione parziale esiste in nessun punto dell'immagine.", "A piena opacità la moneta cade sempre su testa, e dissolve è indistinguibile dal metodo normale: il livello superiore semplicemente copre.", "Abbassa l'opacità e croce comincia a vincere — ma invece di svanire in modo uniforme, nel livello superiore si aprono buchi, sparsi a caso, ognuno un pixel di sfondo puro che traspare."], ["Così, ovunque una fusione normale ammorbidirebbe, dissolve crepita.", "Un bordo sfumato — l'alfa che scivola dolcemente da pieno a vuoto — diventa uno spruzzo di pixel sparsi, più denso dove il livello è forte, più rado dove svanisce, come una bomboletta che si esaurisce.", "Un pennello morbido a bassa opacità dipinge statica.", "Un'ombra esterna si dissolve in sabbia.", "Gli editor lo conservano proprio per quella grana: campi di stelle, dissolvenze in rumore, transizioni punteggiate — ovunque la texture del caso sia lo scopo.", "È il trucco della porta a zanzariera dell'episodio ventotto con il motivo mescolato: lì, un motivo fisso di buchi fingeva la trasparenza; qui i buchi sono distribuiti dal caso, e l'opacità fissa le probabilità."], ["Il modello che questo atlante applica a ogni metodo chiede un colore neutro — il valore del livello superiore che non cambia nulla.", "Dissolve non ne ha uno.", "Il suo neutro non è affatto un colore: è assenza, un'opacità di zero.", "E non scurisce né schiarisce.", "Seleziona — e poiché si limita a selezionare, non crea nulla: ogni valore del risultato esisteva già in uno dei due livelli.", "Vive in Photoshop, GIMP e Krita, ma non nell'elenco di fusione del web, né in PDF.", "Nei dati lineari e HDR la moneta si lancia allo stesso modo — Photoshop offre persino dissolve nel suo modo a trentadue bit — perché una scelta tra due valori non ha bisogno di margine e non teme nessun intervallo.", "Poi, il temperamento opposto: un metodo senza alcun caso, che conserva semplicemente il numero più scuro.", "Darken."]]

PT_BR = [["O primeiro atlas desta série desmontou a cor em espaços e modelos.", "Este desmonta o outro mistério cotidiano: os modos de mesclagem — a lista em cada editor que decide como uma camada superior se mistura com o que está por baixo.", "Vinte e cinco deles ganham um episódio cada, e a lista abre com o refratário.", "Cada modo que vem é uma função pequena: dois números entram, um número sai, calculada pixel a pixel.", "O Dissolve não calcula nada.", "Onde os outros modos mesclam, o dissolve distribui: cada pixel do resultado é tomado inteiro de uma camada ou da outra, e o acaso decide qual."], ["O mecanismo cabe numa frase: para cada pixel, o editor joga uma moeda viciada.", "Cara — com probabilidade ponderada pela opacidade da camada superior — o pixel mostra a cor da camada superior, intacta.", "Coroa, mostra o fundo, intacto.", "Nenhuma média é jamais calculada; nenhuma mistura parcial existe em parte alguma da imagem.", "Em opacidade total a moeda sempre cai em cara, e o dissolve é indistinguível do modo normal: a camada superior simplesmente cobre.", "Diminua a opacidade e a coroa começa a ganhar — mas, em vez de desvanecer por igual, furos se abrem na camada superior, espalhados ao acaso, cada um um pixel de fundo puro aparecendo."], ["Então, onde uma mesclagem normal suavizaria, o dissolve crepita.", "Uma borda com difusão — o alfa deslizando suavemente de cheio para vazio — vira um spray de pixels soltos, mais denso onde a camada é forte, mais ralo onde ela desvanece, como tinta spray acabando.", "Um pincel macio em baixa opacidade pinta estática.", "Uma sombra projetada se dissolve em areia.", "Os editores o mantêm exatamente por esse grão: campos de estrelas, desvanecimentos em ruído, transições pontilhadas — onde quer que a textura do acaso seja o objetivo.", "É o truque da porta de tela do episódio vinte e oito com o padrão embaralhado: lá, um padrão fixo de furos fingia transparência; aqui os furos são distribuídos pelo acaso, e a opacidade define as chances."], ["O modelo que este atlas aplica a cada modo pede uma cor neutra — o valor da camada superior que não muda nada.", "O Dissolve não tem nenhuma.", "Seu neutro não é cor alguma: é ausência, uma opacidade de zero.", "Também não escurece nem clareia.", "Ele seleciona — e, como só seleciona, não cria nada: cada valor do resultado já existia em uma das duas camadas.", "Ele vive no Photoshop, no GIMP e no Krita, mas não na lista de mesclagem da web, nem no PDF.", "Em dados lineares e HDR a moeda é jogada do mesmo jeito — o Photoshop até oferece o dissolve em seu modo de trinta e dois bits — porque uma escolha entre dois valores não precisa de margem e não teme faixa alguma.", "A seguir, o temperamento oposto: um modo sem acaso nenhum, que simplesmente guarda o número mais escuro.", "Darken."]]

PT_PT = [["O primeiro atlas desta série desmontou a cor em espaços e modelos.", "Este desmonta o outro mistério do quotidiano: os modos de fusão — a lista presente em cada editor, que decide como uma camada superior se mistura com o que está por baixo.", "Vinte e cinco deles recebem um episódio cada um, e a lista abre com o refractário.", "Cada modo que se segue é uma pequena função: dois números à entrada, um número à saída, calculada pixel a pixel.", "O Dissolve não calcula nada.", "Onde os outros modos fundem, o dissolve distribui: cada pixel do resultado é tomado inteiro de uma das camadas, e o acaso decide qual."], ["O mecanismo cabe numa frase: para cada pixel, o editor lança uma moeda viciada.", "Cara — com probabilidade ponderada pela opacidade da camada superior — o pixel mostra a cor da camada superior, intacta.", "Coroa, mostra o fundo, intacto.", "Nunca é calculada média alguma; não existe mistura parcial em parte nenhuma da imagem.", "Com a opacidade no máximo, a moeda cai sempre em cara, e o dissolve é indistinguível do modo normal: a camada superior limita-se a cobrir.", "Baixe-se a opacidade e a coroa começa a ganhar — mas, em vez de se desvanecer por igual, abrem-se furos na camada superior, dispersos ao acaso, cada um deles um pixel de fundo puro a transparecer."], ["Assim, onde uma fusão normal suavizaria, o dissolve crepita.", "Uma aresta esbatida — o alfa a deslizar suavemente de cheio para vazio — torna-se uma pulverização de pixels dispersos, mais densa onde a camada é forte, mais rala onde se desvanece, como uma lata de spray a acabar.", "Um pincel suave com opacidade baixa pinta estática.", "Uma sombra projetada dissolve-se em areia.", "Os editores guardam-no exactamente por esse grão: campos de estrelas, transições em ruído, passagens pontilhadas — onde quer que a textura do acaso seja o objectivo.", "É o truque da porta de rede do episódio vinte e oito, com o padrão baralhado: ali, um padrão fixo de buracos fingia transparência; aqui os buracos são distribuídos pelo acaso, e a opacidade fixa as probabilidades."], ["O modelo que este atlas aplica a cada modo pede uma cor neutra — o valor da camada superior que não altera nada.", "O Dissolve não tem nenhuma.", "O seu neutro não é cor alguma: é ausência, uma opacidade de zero.", "Também não escurece nem clareia.", "Selecciona — e, como apenas selecciona, não cria nada: cada valor do resultado já existia numa das duas camadas.", "Vive no Photoshop, no GIMP e no Krita, mas não na lista de fusão da web, nem no PDF.", "Em dados lineares e HDR, a moeda lança-se da mesma maneira — o Photoshop até oferece o dissolve no seu modo de trinta e dois bits — porque uma escolha entre dois valores não precisa de margem nem receia gama alguma.", "Segue-se o temperamento oposto: um modo sem acaso algum, que guarda simplesmente o número mais escuro.", "Darken."]]

ZH = [["本系列的第一个图谱把颜色拆解成了空间和模型。", "这一个拆解的是另一个日常谜团：混合模式——每个编辑器里都有的那个列表，决定顶层如何与它下面的内容混合。", "它们一共有二十五个，每个模式一集，而列表以那个拒不合作者开场。", "接下来每个模式都是一个小函数：两个数进，一个数出，逐像素计算。", "溶解什么都不计算。", "其他模式做混合，溶解只做分发：结果中的每个像素都完整地取自两个图层之一，由机会决定取哪一个。"], ["它的机制一句话就能说清：对每个像素，编辑器抛一枚加权硬币。", "正面——概率由顶层的透明度加权——像素显示顶层的颜色，原封不动。", "反面，显示背景，原封不动。", "从不取任何平均值；画面中任何地方都不存在部分混合。", "在完全不透明时，硬币总是落在正面，溶解与正常模式毫无区别：顶层直接盖住一切。", "降低透明度，反面开始获胜——但顶层不是均匀地淡化，而是被打出一堆孔洞，随机散布，每一个孔都是纯背景像素透出来。"], ["所以，在正常混合会柔化的任何地方，溶解都会噼啪作响。", "羽化的边缘——alpha 从满到空平缓滑动——变成一蓬散射的像素，图层强处更密，淡处更疏，就像喷漆快要用完。", "低透明度的柔边画笔，画出的是静电噪点。", "投影则溶解成沙。", "编辑器保留它正是为了这种颗粒：星空、噪声淡变、点画过渡——凡是随机质感本身就是目的的地方。", "这是第二十八集的纱门把戏，只是把图案打乱了：在那里，固定的孔洞图案伪造出透明；在这里，孔洞由机会分发，透明度决定赔率。"], ["本图谱对每个模式套用的模板都会问它的中性色——那个什么都不改变的顶层值。", "溶解没有中性色。", "它的中性根本不是颜色：是缺席，是零透明度。", "它既不压暗，也不提亮。", "它只做选择——正因为只做选择，它什么都不创造：结果中的每个值都早已存在于两个图层之一。", "它存在于 Photoshop、GIMP 和 Krita 中，但不在网页的混合列表里，也不在 PDF 里。", "在线性数据和 HDR 数据里，硬币照样抛——Photoshop 甚至在三十二位模式里提供溶解——因为在两个值之间做选择不需要余量，也不惧怕任何范围。", "接下来是相反的脾气：一个毫无机会成分的模式，只是保留更暗的那个数。", "变暗。"]]

PA = [["ਇਸ ਲੜੀ ਦੇ ਪਹਿਲੇ ਐਟਲਸ ਨੇ ਰੰਗ ਨੂੰ ਸਪੇਸਾਂ ਅਤੇ ਮਾਡਲਾਂ ਵਿੱਚ ਵੰਡਿਆ।", "ਇਹ ਦੂਜੇ ਰੋਜ਼ਾਨਾ ਰਹੱਸ ਨੂੰ ਵੰਡਦਾ ਹੈ: ਬਲੈਂਡ ਮੋਡ — ਹਰ ਐਡੀਟਰ ਵਿੱਚ ਮੌਜੂਦ ਉਹ ਸੂਚੀ ਜੋ ਤੈਅ ਕਰਦੀ ਹੈ ਕਿ ਉੱਪਰਲੀ ਪਰਤ ਆਪਣੇ ਹੇਠਾਂ ਵਾਲੀ ਨਾਲ ਕਿਵੇਂ ਰਲਦੀ ਹੈ।", "ਇਹਨਾਂ ਵਿੱਚੋਂ ਪੰਝੀ ਨੂੰ ਇੱਕ-ਇੱਕ ਐਪੀਸੋਡ ਮਿਲਦਾ ਹੈ, ਅਤੇ ਸੂਚੀ ਸਭ ਤੋਂ ਅੜੀਅਲ ਨਾਲ ਖੁੱਲ੍ਹਦੀ ਹੈ।", "ਆਉਣ ਵਾਲਾ ਹਰ ਮੋਡ ਇੱਕ ਛੋਟਾ ਫੰਕਸ਼ਨ ਹੈ: ਦੋ ਨੰਬਰ ਅੰਦਰ, ਇੱਕ ਨੰਬਰ ਬਾਹਰ, ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ ਗਿਣਿਆ ਗਿਆ।", "ਡਿਜ਼ੌਲਵ ਕੁਝ ਵੀ ਨਹੀਂ ਗਿਣਦਾ।", "ਜਿੱਥੇ ਬਾਕੀ ਮੋਡ ਰਲਾਉਂਦੇ ਹਨ, ਡਿਜ਼ੌਲਵ ਵੰਡਦਾ ਹੈ: ਨਤੀਜੇ ਦਾ ਹਰ ਪਿਕਸਲ ਦੋ ਪਰਤਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਇੱਕ ਤੋਂ ਪੂਰਾ ਲਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਮੌਕਾ ਤੈਅ ਕਰਦਾ ਹੈ ਕਿ ਕਿਹੜੀ ਤੋਂ।"], ["ਇਸ ਦੀ ਵਿਧੀ ਇੱਕ ਵਾਕ ਵਿੱਚ ਸਮਾ ਜਾਂਦੀ ਹੈ: ਹਰ ਪਿਕਸਲ ਲਈ, ਐਡੀਟਰ ਇੱਕ ਭਾਰੀ ਸਿੱਕਾ ਉਛਾਲਦਾ ਹੈ।", "ਚਿੱਤ — ਜਿਸ ਦੀ ਸੰਭਾਵਨਾ ਉੱਪਰਲੀ ਪਰਤ ਦੀ ਓਪੇਸਿਟੀ ਨਾਲ ਤੋਲੀ ਜਾਂਦੀ ਹੈ — ਪਿਕਸਲ ਉੱਪਰਲੀ ਪਰਤ ਦਾ ਰੰਗ ਦਿਖਾਉਂਦਾ ਹੈ, ਅਛੂਤਾ।", "ਪਟ, ਇਹ ਬੈਕਡ੍ਰੌਪ ਦਿਖਾਉਂਦਾ ਹੈ, ਅਛੂਤਾ।", "ਕਦੇ ਕੋਈ ਔਸਤ ਨਹੀਂ ਲਿਆ ਜਾਂਦਾ; ਤਸਵੀਰ ਵਿੱਚ ਕਿਤੇ ਵੀ ਅੰਸ਼ਕ ਮਿਸ਼ਰਣ ਮੌਜੂਦ ਨਹੀਂ।", "ਪੂਰੀ ਓਪੇਸਿਟੀ 'ਤੇ ਸਿੱਕਾ ਹਮੇਸ਼ਾ ਚਿੱਤ ਹੀ ਡਿੱਗਦਾ ਹੈ, ਅਤੇ ਡਿਜ਼ੌਲਵ ਸਾਧਾਰਨ ਮੋਡ ਤੋਂ ਵੱਖ ਨਹੀਂ ਹੁੰਦਾ: ਉੱਪਰਲੀ ਪਰਤ ਸਿਰਫ਼ ਢੱਕ ਦਿੰਦੀ ਹੈ।", "ਓਪੇਸਿਟੀ ਘਟਾਓ ਅਤੇ ਪਟ ਜਿੱਤਣਾ ਸ਼ੁਰੂ ਕਰ ਦਿੰਦਾ ਹੈ — ਪਰ ਉੱਪਰਲੀ ਪਰਤ ਦੇ ਇੱਕਸਾਰ ਫਿੱਕੇ ਪੈਣ ਦੀ ਬਜਾਏ, ਇਸ ਵਿੱਚ ਛੇਕ ਖੁੱਲ੍ਹ ਜਾਂਦੇ ਹਨ, ਬੇਤਰਤੀਬ ਖਿੱਲਰੇ ਹੋਏ, ਹਰ ਛੇਕ ਸ਼ੁੱਧ ਬੈਕਡ੍ਰੌਪ ਦਾ ਇੱਕ ਪਿਕਸਲ ਜੋ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ।"], ["ਇਸ ਲਈ ਜਿੱਥੇ ਸਾਧਾਰਨ ਬਲੈਂਡ ਨਰਮ ਕਰਦਾ, ਡਿਜ਼ੌਲਵ ਚਟਖਦਾ ਹੈ।", "ਇੱਕ ਖੰਭਾਂ ਵਾਲਾ ਕਿਨਾਰਾ — ਅਲਫ਼ਾ ਨਰਮੀ ਨਾਲ ਭਰੇ ਤੋਂ ਖਾਲੀ ਵੱਲ ਖਿਸਕਦਾ — ਖਿੱਲਰੇ ਪਿਕਸਲਾਂ ਦੀ ਫੁਹਾਰ ਬਣ ਜਾਂਦਾ ਹੈ, ਜਿੱਥੇ ਪਰਤ ਮਜ਼ਬੂਤ ਹੈ ਉੱਥੇ ਸੰਘਣਾ, ਜਿੱਥੇ ਫਿੱਕਾ ਪੈਂਦਾ ਹੈ ਉੱਥੇ ਪਤਲਾ, ਜਿਵੇਂ ਸਪਰੇਅ ਪੇਂਟ ਖਤਮ ਹੋ ਰਿਹਾ ਹੋਵੇ।", "ਘੱਟ ਓਪੇਸਿਟੀ ਵਾਲਾ ਨਰਮ ਬੁਰਸ਼ ਸਟੈਟਿਕ ਪੇਂਟ ਕਰਦਾ ਹੈ।", "ਇੱਕ ਡ੍ਰੌਪ ਸ਼ੈਡੋ ਰੇਤ ਵਿੱਚ ਘੁਲ ਜਾਂਦੀ ਹੈ।", "ਐਡੀਟਰ ਇਸ ਨੂੰ ਬਿਲਕੁਲ ਇਸੇ ਦਾਣੇ ਲਈ ਰੱਖਦੇ ਹਨ: ਤਾਰਿਆਂ ਦੇ ਖੇਤ, ਸ਼ੋਰ ਵਾਲੇ ਫੇਡ, ਬਿੰਦੀਆਂ ਵਾਲੀਆਂ ਤਬਦੀਲੀਆਂ — ਜਿੱਥੇ ਵੀ ਬੇਤਰਤੀਬੀ ਦੀ ਬਣਤਰ ਹੀ ਮਕਸਦ ਹੋਵੇ।", "ਇਹ ਅੱਠਾਈਵੇਂ ਐਪੀਸੋਡ ਦੀ ਸਕ੍ਰੀਨ-ਡੋਰ ਚਾਲ ਹੈ, ਪੈਟਰਨ ਰਲਾਇਆ ਹੋਇਆ: ਉੱਥੇ, ਛੇਕਾਂ ਦੇ ਇੱਕ ਸਥਿਰ ਪੈਟਰਨ ਨੇ ਪਾਰਦਰਸ਼ਤਾ ਦਾ ਭਰਮ ਬਣਾਇਆ; ਇੱਥੇ ਛੇਕ ਮੌਕੇ ਨਾਲ ਵੰਡੇ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਓਪੇਸਿਟੀ ਸੰਭਾਵਨਾਵਾਂ ਤੈਅ ਕਰਦੀ ਹੈ।"], ["ਇਹ ਐਟਲਸ ਹਰ ਮੋਡ 'ਤੇ ਜੋ ਖਾਕਾ ਲਾਉਂਦਾ ਹੈ, ਉਹ ਇੱਕ ਨਿਰਪੱਖ ਰੰਗ ਮੰਗਦਾ ਹੈ — ਉੱਪਰਲੀ ਪਰਤ ਦਾ ਉਹ ਮੁੱਲ ਜੋ ਕੁਝ ਨਹੀਂ ਬਦਲਦਾ।", "ਡਿਜ਼ੌਲਵ ਕੋਲ ਕੋਈ ਨਹੀਂ ਹੈ।", "ਇਸ ਦਾ ਨਿਰਪੱਖ ਕੋਈ ਰੰਗ ਹੀ ਨਹੀਂ: ਇਹ ਗੈਰਹਾਜ਼ਰੀ ਹੈ, ਜ਼ੀਰੋ ਦੀ ਓਪੇਸਿਟੀ।", "ਨਾ ਇਹ ਗੂੜ੍ਹਾ ਕਰਦਾ ਹੈ, ਨਾ ਚਮਕਾਉਂਦਾ।", "ਇਹ ਚੁਣਦਾ ਹੈ — ਅਤੇ ਕਿਉਂਕਿ ਇਹ ਸਿਰਫ਼ ਚੁਣਦਾ ਹੈ, ਇਹ ਕੁਝ ਨਹੀਂ ਬਣਾਉਂਦਾ: ਨਤੀਜੇ ਦਾ ਹਰ ਮੁੱਲ ਦੋ ਪਰਤਾਂ ਵਿੱਚੋਂ ਇੱਕ ਵਿੱਚ ਪਹਿਲਾਂ ਹੀ ਮੌਜੂਦ ਸੀ।", "ਇਹ Photoshop, GIMP ਅਤੇ Krita ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ, ਪਰ ਵੈੱਬ ਦੀ ਬਲੈਂਡ ਸੂਚੀ ਵਿੱਚ ਨਹੀਂ, ਨਾ PDF ਵਿੱਚ।", "ਲੀਨੀਅਰ ਅਤੇ HDR ਡੇਟਾ ਵਿੱਚ ਸਿੱਕਾ ਉਸੇ ਤਰ੍ਹਾਂ ਉਛਲਦਾ ਹੈ — Photoshop ਆਪਣੇ ਬੱਤੀ-ਬਿਟ ਮੋਡ ਵਿੱਚ ਵੀ ਡਿਜ਼ੌਲਵ ਦਿੰਦਾ ਹੈ — ਕਿਉਂਕਿ ਦੋ ਮੁੱਲਾਂ ਵਿੱਚੋਂ ਚੋਣ ਨੂੰ ਨਾ ਕਿਸੇ ਖਾਲੀ ਥਾਂ ਦੀ ਲੋੜ ਹੈ, ਨਾ ਕਿਸੇ ਰੇਂਜ ਦਾ ਡਰ।", "ਅੱਗੇ, ਇਸ ਦੇ ਉਲਟ ਸੁਭਾਅ: ਇੱਕ ਮੋਡ ਜਿਸ ਵਿੱਚ ਮੌਕਾ ਬਿਲਕੁਲ ਨਹੀਂ, ਜੋ ਸਿਰਫ਼ ਗੂੜ੍ਹਾ ਨੰਬਰ ਰੱਖਦਾ ਹੈ।", "ਡਾਰਕਨ।"]]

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
        with open(os.path.join(SUBS, f"dissolve.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "dissolve.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Mode That Refuses to Mix', 2: 'A Coin Flip for Every Pixel', 3: 'Grain Where the Fade Used to Be', 4: 'Nothing New Is Ever Created'}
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
