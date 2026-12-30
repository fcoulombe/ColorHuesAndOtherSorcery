"""Subtitles for the ISO episode — What is ISO?

Created Dec 20, 2026, with the episode (Ep55 of the 88-episode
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

Outputs: subtitles/iso.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/iso.en.studio.srt (English, pre-shifted by the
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




FR = [
 ["L'épisode sur l'exposition a appelé l'I S O la commande étrange — celle qui ne touche pas du tout la lumière — et est passé à autre chose.", "Cet épisode est ce passage à autre chose, défait.", "Sur film, le nombre était simplement vrai.", "La sensibilité d'un film est une propriété de son émulsion : la taille et la faim de ses grains d'halogénure d'argent décident du peu de lumière qui peut encore construire une image développable.", "Un film rapide utilise de gros grains gourmands, un film lent des fins, imprimés sur la boîte sur l'échelle A S A que l'I S O a adoptée : I S O cinquante-huit cents, la norme mesurant le film négatif couleur.", "Le nombre était mesuré, non choisi, son prix écrit dans sa physique : les gros grains qui attrapent la lumière rare sont le grain dans le tirage.", "Vous choisissiez votre sensibilité en chargeant le rouleau, et elle restait choisie pour trente-six vues.", "Les appareils numériques ont hérité de l'échelle, du cadran et du mot — et ont changé ce que le nombre signifie en dessous."],
 ["Voici ce qu'un capteur numérique fait réellement.", "La lumière est comptée avant que le cadran I S O soit consulté : l'ouverture et l'obturateur décident du nombre de photons qui arrivent, et chaque photon qui atterrit a une chance fixe de devenir un électron.", "Cette chance, l'efficacité quantique du capteur, ne bouge pas quand vous tournez le cadran.", "Ce qui bouge, c'est le gain.", "À mesure que la charge capturée est lue et convertie en nombres, l'appareil l'amplifie — et le réglage I S O est l'instruction sur combien.", "Doublez l'I S O, doublez le gain : la même poignée d'électrons est projetée dans un fichier deux fois plus lumineux.", "À l'I S O de base, le gain est le plus doux, réglé pour qu'un pixel rempli à ras bord atterrisse au blanc du fichier.", "Chaque cran au-dessus de la base atteint ce blanc avec moitié moins d'électrons.", "Donc la phrase que le cadran invite — le capteur est devenu plus sensible — est fausse de la seule manière qui compte.", "Pas un seul photon de plus n'est attrapé.", "Il a monté le volume d'une performance terminée, et a écrit à quel point il l'a jouée."],
 ["Alors pourquoi les images à haut I S O ont-elles l'air bruitées — et pourquoi monter le cadran le prédit-il si fidèlement ?", "À cause de la raison pour laquelle vous l'avez monté.", "L'I S O monte quand la lumière descend, et une lumière rare signifie peu de photons, et les photons n'arrivent pas régulièrement.", "Ils atterrissent au hasard, et le compte dans n'importe quel pixel vacille autour de sa moyenne d'environ la racine carrée du compte.", "Recueillez dix mille photons et le vacillement est de cent — un pour cent, invisible.", "Recueillez-en cent et le vacillement est de dix — un dixième du signal entier, écrit dans vos ombres comme du grain.", "C'est le bruit de grenaille, et il appartient à la lumière, non à l'appareil.", "Le gain ne le crée pas.", "Il rend un signal faible et vacillant assez fort pour être vu, vacillement inclus.", "La contribution de l'appareil est un plancher plus petit, le bruit de lecture, le souffle de l'électronique qui mesure chaque pixel, et là le gain aide : amplifiez tôt, et le signal dépasse le bruit ultérieur.", "L'image propre n'a jamais été achetée avec le cadran I S O.", "Elle a été achetée avec des photons, ou elle n'a pas été achetée."]
]
ES = [
 ["El episodio de la exposición llamó al I S O el control extraño — el que no toca la luz en absoluto — y siguió adelante.", "Este episodio es ese seguir adelante, deshecho.", "En película, el número era simplemente verdadero.", "La velocidad de una película es una propiedad de su emulsión: el tamaño y el hambre de sus granos de haluro de plata deciden cuán poca luz puede aún construir una imagen revelable.", "La película rápida usa granos grandes y voraces, la lenta finos, impresos en la caja en la escala que la A S A construyó y la I S O adoptó: I S O cinco mil ochocientos, la norma que mide la película negativa en color.", "El número se medía, no se elegía, su precio escrito en su física: los granos grandes que atrapan la luz escasa son el grano en la copia.", "Elegías tu sensibilidad al cargar el rollo, y quedaba elegida durante treinta y seis fotogramas.", "Las cámaras digitales heredaron la escala, el dial y la palabra — y cambiaron lo que el número significa por debajo."],
 ["Esto es lo que un sensor digital hace en realidad.", "La luz se cuenta antes de consultar el dial I S O: la apertura y el obturador deciden cuántos fotones llegan, y cada fotón que aterriza tiene una probabilidad fija de convertirse en un electrón.", "Esa probabilidad, la eficiencia cuántica del sensor, no se mueve cuando giras el dial.", "Lo que se mueve es la ganancia.", "A medida que la carga capturada se lee y se convierte en números, la cámara la amplifica — y el ajuste I S O es la instrucción de cuánto.", "Duplica el I S O, duplica la ganancia: el mismo puñado de electrones se mapea a un archivo dos veces más brillante.", "En el I S O base la ganancia es la más suave, ajustada para que un píxel lleno hasta el borde aterrice en el blanco del archivo.", "Cada paso por encima de la base alcanza ese blanco con la mitad de electrones.", "Así que la frase que el dial invita — el sensor se volvió más sensible — es falsa en la única manera que importa.", "No se atrapa ni un solo fotón más.", "Subió el volumen de una actuación terminada, y escribió a qué volumen la tocó."],
 ["¿Entonces por qué las fotos con I S O alto se ven ruidosas — y por qué subir el dial lo predice tan fielmente?", "Por la razón por la que lo subiste.", "El I S O sube cuando la luz baja, y luz escasa significa pocos fotones, y los fotones no llegan suavemente.", "Aterrizan al azar, y la cuenta en cualquier píxel oscila alrededor de su promedio en aproximadamente la raíz cuadrada de la cuenta.", "Recoge diez mil fotones y la oscilación es cien — uno por ciento, invisible.", "Recoge cien y la oscilación es diez — una décima parte de toda la señal, escrita en tus sombras como grano.", "Eso es el ruido de disparo, y pertenece a la luz, no a la cámara.", "La ganancia no lo crea.", "Hace que una señal tenue y oscilante sea lo bastante fuerte para verse, oscilación incluida.", "La contribución de la cámara es un suelo más pequeño, el ruido de lectura, el siseo de la electrónica que mide cada píxel, y aquí la ganancia ayuda: amplifica temprano, y la señal supera el ruido posterior.", "La imagen limpia nunca se compró con el dial I S O.", "Se compró con fotones, o no se compró."]
]
IT = [
 ["L'episodio sull'esposizione ha chiamato l'I S O il controllo strano — quello che non tocca affatto la luce — ed è andato avanti.", "Questo episodio è quell'andare avanti, disfatto.", "Su pellicola, il numero era semplicemente vero.", "La sensibilità di una pellicola è una proprietà della sua emulsione: la dimensione e la fame dei suoi grani di alogenuro d'argento decidono quanta poca luce può ancora costruire un'immagine sviluppabile.", "La pellicola rapida usa grani grandi e avidi, quella lenta fini, stampati sulla scatola sulla scala che l'A S A ha costruito e l'I S O ha adottato: I S O cinquemilaottocento, lo standard che misura la pellicola negativa a colori.", "Il numero era misurato, non scelto, il suo prezzo scritto nella sua fisica: i grani grandi che catturano la luce scarsa sono la grana nella stampa.", "Sceglievi la tua sensibilità quando caricavi il rullino, e restava scelta per trentasei fotogrammi.", "Le fotocamere digitali hanno ereditato la scala, il quadrante e la parola — e hanno cambiato ciò che il numero significa sotto."],
 ["Ecco che cosa fa davvero un sensore digitale.", "La luce è contata prima che il quadrante I S O sia consultato: diaframma e otturatore decidono quanti fotoni arrivano, e ogni fotone che atterra ha una probabilità fissa di diventare un elettrone.", "Quella probabilità, l'efficienza quantica del sensore, non si muove quando giri il quadrante.", "Ciò che si muove è il guadagno.", "Mentre la carica catturata viene letta e convertita in numeri, la fotocamera la amplifica — e l'impostazione I S O è l'istruzione su quanto.", "Raddoppia l'I S O, raddoppia il guadagno: la stessa manciata di elettroni viene mappata in un file due volte più luminoso.", "All'I S O base il guadagno è il più gentile, impostato in modo che un pixel pieno fino all'orlo atterri sul bianco del file.", "Ogni stop sopra la base raggiunge quel bianco con metà degli elettroni.", "Quindi la frase che il quadrante invita — il sensore è diventato più sensibile — è falsa nell'unico modo che conta.", "Non viene catturato un solo fotone in più.", "Ha alzato il volume di una performance finita, e ha scritto a che volume l'ha suonata."],
 ["Allora perché le foto ad alto I S O sembrano rumorose — e perché alzare il quadrante lo predice così fedelmente?", "Per il motivo per cui l'hai alzato.", "L'I S O sale quando la luce scende, e luce scarsa significa pochi fotoni, e i fotoni non arrivano in modo uniforme.", "Atterrano a caso, e il conteggio in qualsiasi pixel oscilla intorno alla sua media di circa la radice quadrata del conteggio.", "Raccogli diecimila fotoni e l'oscillazione è cento — l'uno per cento, invisibile.", "Raccogline cento e l'oscillazione è dieci — un decimo dell'intero segnale, scritto nelle tue ombre come grana.", "È il rumore di shot, e appartiene alla luce, non alla fotocamera.", "Il guadagno non lo crea.", "Rende un segnale debole e oscillante abbastanza forte da essere visto, oscillazione inclusa.", "Il contributo della fotocamera è un pavimento più piccolo, il rumore di lettura, il sibilo dell'elettronica che misura ogni pixel, e qui il guadagno aiuta: amplifica presto, e il segnale supera il rumore successivo.", "L'immagine pulita non è mai stata comprata con il quadrante I S O.", "È stata comprata con fotoni, o non è stata comprata."]
]

PT_BR = [
 ["O episódio da exposição chamou o ISO de o controle estranho — aquele que não toca a luz de forma alguma — e seguiu em frente.", "Este episódio é esse seguir em frente, desfeito.", "Em filme, o número era simplesmente verdadeiro.", "A velocidade de um filme é uma propriedade da sua emulsão: o tamanho e a fome dos seus grãos de haleto de prata decidem quão pouca luz ainda pode construir uma imagem revelável.", "Filme rápido usa grãos grandes e ávidos, filme lento finos, impressos na caixa na escala que a ASA construiu e a ISO adotou: ISO cinco mil e oitocentos, o padrão que mede filme negativo colorido.", "O número era medido, não escolhido, seu preço escrito na sua física: os grãos grandes que capturam a luz escassa são o grão na ampliação.", "Você escolhia sua sensibilidade ao carregar o rolo, e ela ficava escolhida por trinta e seis quadros.", "As câmeras digitais herdaram a escala, o seletor e a palavra — e mudaram o que o número significa por baixo."],
 ["Isto é o que um sensor digital realmente faz.", "A luz é contada antes de o seletor ISO ser consultado: abertura e obturador decidem quantos fótons chegam, e cada fóton que pousa tem uma chance fixa de se tornar um elétron.", "Essa chance, a eficiência quântica do sensor, não se move quando você gira o seletor.", "O que se move é o ganho.", "À medida que a carga capturada é lida e convertida em números, a câmera a amplifica — e o ajuste ISO é a instrução de quanto.", "Dobre o ISO, dobre o ganho: o mesmo punhado de elétrons é mapeado para um arquivo duas vezes mais brilhante.", "No ISO base, o ganho é o mais suave, ajustado para que um pixel cheio até a borda pouse no branco do arquivo.", "Cada ponto acima da base alcança esse branco com metade dos elétrons.", "Então a frase que o seletor convida — o sensor ficou mais sensível — é falsa na única maneira que importa.", "Nenhum fóton a mais é capturado.", "Aumentou o volume de uma apresentação encerrada, e escreveu em que volume a tocou."],
 ["Então por que fotos com ISO alto parecem ruidosas — e por que subir o seletor prevê isso tão fielmente?", "Por causa do motivo pelo qual você o subiu.", "O ISO sobe quando a luz desce, e luz escassa significa poucos fótons, e fótons não chegam suavemente.", "Eles pousam ao acaso, e a contagem em qualquer pixel oscila em torno da sua média por cerca da raiz quadrada da contagem.", "Colete dez mil fótons e a oscilação é cem — um por cento, invisível.", "Colete cem e a oscilação é dez — um décimo de todo o sinal, escrito nas suas sombras como grão.", "Isso é ruído de disparo, e ele pertence à luz, não à câmera.", "O ganho não o cria.", "Ele torna um sinal fraco e oscilante alto o bastante para ser visto, oscilação incluída.", "A contribuição da câmera é um piso menor, ruído de leitura, o chiado da eletrônica que mede cada pixel, e aqui o ganho ajuda: amplifique cedo, e o sinal supera o ruído posterior.", "A imagem limpa nunca foi comprada com o seletor ISO.", "Foi comprada com fótons, ou não foi comprada."]
]
PT_PT = [[s.replace("elétrons", "eletrões").replace("eletrón", "eletrão").replace("fotômetro", "fotómetro") for s in beat] for beat in PT_BR]
ZH = [
 ["曝光那一集称 ISO 是那个奇怪的控制——完全不触碰光的那个——然后就继续讲下去了。", "这一集就是把那个继续讲下去撤销掉。", "在胶片上，这个数字就是简单的事实。", "胶片的速度是其乳剂的一种属性：卤化银颗粒的大小与饥饿程度决定了多么少的光仍能构建出一幅可显影的影像。", "快速胶片使用又大又贪的颗粒，慢速胶片使用细小的颗粒，印在盒子上，印在 ASA 建立、ISO 采用的标尺上：ISO 五千八百，即测量彩色负片的标准。", "这个数字是测出来的，不是选出来的，其代价写在它的物理里：那些捕捉稀少光线的大颗粒，就是照片上的颗粒。", "你在装卷时选定灵敏度，它在三十六张里保持选定。", "数码相机继承了标尺、刻度盘和这个词——并改变了这个数字底下的含义。"],
 ["这是一个数码传感器实际所做的事。", "光在 ISO 刻度盘被咨询之前就已被计数：光圈与快门决定有多少光子到达，而每个落下的光子都有一个固定的机会成为一个电子。", "那个机会，即传感器的量子效率，在你转动刻度盘时并不移动。", "移动的是增益。", "当捕获的电荷被读出并转换为数字时，相机会放大它——而 ISO 设置就是放大多少的指令。", "ISO 翻倍，增益翻倍：同一把电子被映射到一个亮两倍的文件。", "在基础 ISO，增益最温和，设定得让一个装满到边缘的像素正好落在文件的白色上。", "基础之上每高一个挡，用一半的电子就达到那个白色。", "所以刻度盘引诱出的那句话——传感器变得更灵敏了——在唯一重要的意义上是假的。", "没有多捕捉到一个光子。", "它把一场已结束的演出的音量调大，并写下演得有多响。"],
 ["那么为什么高 ISO 的照片看起来有噪声——为什么调高刻度盘能如此可靠地预言它？", "因为你调高它的原因。", "ISO 在光线变暗时上升，光线稀少意味着光子很少，而光子并不会平滑地到达。", "它们随机落下，任何像素中的计数都会围绕其平均值摆动约计数的平方根。", "收集一万个光子，摆动是一百——百分之一，看不见。", "收集一百个，摆动是十——整个信号的十分之一，作为颗粒写进你的阴影。", "那就是散粒噪声，它属于光，不属于相机。", "增益并不创造它。", "它只是让一个微弱而摆动的信号响到能被看见，摆动也在其中。", "相机的贡献是一个更小的地板，读取噪声，即电子电路测量每个像素时的嘶声，而在这里增益有帮助：早放大，信号就能越过后续的噪声。", "干净的画面从来不是用 ISO 刻度盘买来的。", "它是用光子买来的，否则就没有买到。"]
]
PA = [
 ["ਐਕਸਪੋਜ਼ਰ ਵਾਲੇ ਐਪੀਸੋਡ ਨੇ ISO ਨੂੰ ਅਜੀਬ ਕੰਟਰੋਲ ਕਿਹਾ — ਉਹ ਜੋ ਰੋਸ਼ਨੀ ਨੂੰ ਬਿਲਕੁਲ ਨਹੀਂ ਛੂੰਹਦਾ — ਅਤੇ ਅੱਗੇ ਵਧ ਗਿਆ।", "ਇਹ ਐਪੀਸੋਡ ਉਹ ਅੱਗੇ ਵਧਣਾ ਵਾਪਸ ਲੈਂਦਾ ਹੈ।", "ਫਿਲਮ 'ਤੇ, ਅੰਕ ਬਸ ਸੱਚ ਸੀ।", "ਫਿਲਮ ਦੀ ਸਪੀਡ ਉਸਦੀ ਇਮਲਸ਼ਨ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ: ਉਸਦੇ ਸਿਲਵਰ ਹੈਲਾਈਡ ਦਾਣਿਆਂ ਦਾ ਆਕਾਰ ਅਤੇ ਭੁੱਖ ਫੈਸਲਾ ਕਰਦੇ ਹਨ ਕਿ ਕਿੰਨੀ ਘੱਟ ਰੋਸ਼ਨੀ ਅਜੇ ਵੀ ਇੱਕ ਵਿਕਸਤਯੋਗ ਤਸਵੀਰ ਬਣਾ ਸਕਦੀ ਹੈ।", "ਤੇਜ਼ ਫਿਲਮ ਵੱਡੇ, ਲਾਲਚੀ ਦਾਣੇ ਵਰਤਦੀ ਹੈ, ਹੌਲੀ ਫਿਲਮ ਬਾਰੀਕ ਦਾਣੇ, ਡੱਬੇ 'ਤੇ ਛਪੇ, ਉਸ ਪੈਮਾਨੇ 'ਤੇ ਜੋ ASA ਨੇ ਬਣਾਇਆ ਅਤੇ ISO ਨੇ ਅਪਣਾਇਆ: ISO ਪੰਜ ਹਜ਼ਾਰ ਅੱਠ ਸੌ, ਰੰਗੀਨ ਨੈਗੇਟਿਵ ਫਿਲਮ ਨੂੰ ਮਾਪਣ ਵਾਲਾ ਮਿਆਰ।", "ਅੰਕ ਮਾਪਿਆ ਗਿਆ ਸੀ, ਚੁਣਿਆ ਨਹੀਂ ਗਿਆ ਸੀ, ਇਸਦੀ ਕੀਮਤ ਇਸਦੀ ਭੌਤਿਕੀ ਵਿੱਚ ਲਿਖੀ ਸੀ: ਵੱਡੇ ਦਾਣੇ ਜੋ ਦੁਰਲੱਭ ਰੋਸ਼ਨੀ ਨੂੰ ਫੜਦੇ ਹਨ, ਉਹੀ ਦਾਣਾ ਪ੍ਰਿੰਟ ਵਿੱਚ ਹੈ।", "ਤੁਸੀਂ ਆਪਣੀ ਸੰਵੇਦਨਸ਼ੀਲਤਾ ਰੋਲ ਲੋਡ ਕਰਦੇ ਸਮੇਂ ਚੁਣੀ, ਅਤੇ ਇਹ ਛੱਤੀ ਫਰੇਮਾਂ ਤੱਕ ਚੁਣੀ ਰਹੀ।", "ਡਿਜੀਟਲ ਕੈਮਰਿਆਂ ਨੇ ਪੈਮਾਨਾ, ਡਾਇਲ ਅਤੇ ਸ਼ਬਦ ਵਿਰਸੇ ਵਿੱਚ ਲਏ — ਅਤੇ ਹੇਠਾਂ ਅੰਕ ਦਾ ਮਤਲਬ ਬਦਲ ਦਿੱਤਾ।"],
 ["ਇੱਥੇ ਹੈ ਕਿ ਇੱਕ ਡਿਜੀਟਲ ਸੈਂਸਰ ਅਸਲ ਵਿੱਚ ਕੀ ਕਰਦਾ ਹੈ।", "ISO ਡਾਇਲ ਨਾਲ ਸਲਾਹ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਰੋਸ਼ਨੀ ਗਿਣੀ ਜਾਂਦੀ ਹੈ: ਅਪਰਚਰ ਅਤੇ ਸ਼ਟਰ ਫੈਸਲਾ ਕਰਦੇ ਹਨ ਕਿ ਕਿੰਨੇ ਫੋਟੋਨ ਆਉਂਦੇ ਹਨ, ਅਤੇ ਹਰ ਆਉਣ ਵਾਲੇ ਫੋਟੋਨ ਕੋਲ ਇਲੈਕਟ੍ਰਾਨ ਬਣਨ ਦਾ ਇੱਕ ਨਿਸ਼ਚਿਤ ਮੌਕਾ ਹੁੰਦਾ ਹੈ।", "ਉਹ ਮੌਕਾ, ਸੈਂਸਰ ਦੀ ਕੁਆਂਟਮ ਕੁਸ਼ਲਤਾ, ਡਾਇਲ ਘੁਮਾਉਣ 'ਤੇ ਨਹੀਂ ਹਿੱਲਦਾ।", "ਜੋ ਹਿੱਲਦਾ ਹੈ ਉਹ ਗੇਨ ਹੈ।", "ਜਿਵੇਂ ਹੀ ਕੈਪਚਰ ਕੀਤਾ ਚਾਰਜ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਅੰਕਾਂ ਵਿੱਚ ਬਦਲਿਆ ਜਾਂਦਾ ਹੈ, ਕੈਮਰਾ ਉਸਨੂੰ ਵਧਾਉਂਦਾ ਹੈ — ਅਤੇ ISO ਸੈਟਿੰਗ ਇਸ ਗੱਲ ਦੀ ਹਦਾਇਤ ਹੈ ਕਿ ਕਿੰਨਾ।", "ISO ਦੁੱਗਣਾ ਕਰੋ, ਗੇਨ ਦੁੱਗਣਾ ਕਰੋ: ਉਹੀ ਮੁੱਠੀ ਭਰ ਇਲੈਕਟ੍ਰਾਨ ਦੁੱਗਣੀ ਚਮਕਦਾਰ ਫਾਈਲ ਵਿੱਚ ਮੈਪ ਹੁੰਦੇ ਹਨ।", "ਬੇਸ ISO 'ਤੇ ਗੇਨ ਸਭ ਤੋਂ ਨਰਮ ਹੁੰਦਾ ਹੈ, ਇਸ ਤਰ੍ਹਾਂ ਸੈੱਟ ਕੀਤਾ ਕਿ ਕਿਨਾਰੇ ਤੱਕ ਭਰਿਆ ਪਿਕਸਲ ਫਾਈਲ ਦੇ ਚਿੱਟੇ 'ਤੇ ਪਵੇ।", "ਬੇਸ ਤੋਂ ਉੱਪਰ ਹਰ ਸਟਾਪ ਅੱਧੇ ਇਲੈਕਟ੍ਰਾਨਾਂ ਨਾਲ ਉਸ ਚਿੱਟੇ ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ।", "ਇਸ ਲਈ ਉਹ ਵਾਕ ਜੋ ਡਾਇਲ ਸੱਦਾ ਦਿੰਦਾ ਹੈ — ਸੈਂਸਰ ਵਧੇਰੇ ਸੰਵੇਦਨਸ਼ੀਲ ਹੋ ਗਿਆ — ਸਿਰਫ਼ ਉਸ ਤਰੀਕੇ ਨਾਲ ਝੂਠਾ ਹੈ ਜੋ ਮਾਇਨੇ ਰੱਖਦਾ ਹੈ।", "ਇੱਕ ਵੀ ਵਾਧੂ ਫੋਟੋਨ ਨਹੀਂ ਫੜਿਆ ਜਾਂਦਾ।", "ਇਸਨੇ ਇੱਕ ਖਤਮ ਹੋਏ ਪ੍ਰਦਰਸ਼ਨ ਦੀ ਆਵਾਜ਼ ਵਧਾ ਦਿੱਤੀ, ਅਤੇ ਲਿਖ ਦਿੱਤਾ ਕਿ ਉਸਨੇ ਉਸਨੂੰ ਕਿੰਨੀ ਉੱਚੀ ਵਜਾਇਆ।"],
 ["ਫਿਰ ਉੱਚ-ISO ਤਸਵੀਰਾਂ ਸ਼ੋਰ ਵਾਲੀਆਂ ਕਿਉਂ ਲੱਗਦੀਆਂ ਹਨ — ਅਤੇ ਡਾਇਲ ਵਧਾਉਣਾ ਇਸਦੀ ਇੰਨੀ ਭਰੋਸੇਯੋਗ ਭਵਿੱਖਬਾਣੀ ਕਿਉਂ ਕਰਦਾ ਹੈ?", "ਇਸ ਕਾਰਨ ਕਰਕੇ ਕਿ ਤੁਸੀਂ ਇਸਨੂੰ ਵਧਾਇਆ।", "ISO ਉਦੋਂ ਵਧਦਾ ਹੈ ਜਦੋਂ ਰੋਸ਼ਨੀ ਘਟਦੀ ਹੈ, ਅਤੇ ਦੁਰਲੱਭ ਰੋਸ਼ਨੀ ਦਾ ਮਤਲਬ ਹੈ ਘੱਟ ਫੋਟੋਨ, ਅਤੇ ਫੋਟੋਨ ਸੁਚਾਰੂ ਢੰਗ ਨਾਲ ਨਹੀਂ ਆਉਂਦੇ।", "ਉਹ ਬੇਤਰਤੀਬੇ ਡਿੱਗਦੇ ਹਨ, ਅਤੇ ਕਿਸੇ ਵੀ ਪਿਕਸਲ ਵਿੱਚ ਗਿਣਤੀ ਆਪਣੀ ਔਸਤ ਦੇ ਆਸ-ਪਾਸ ਗਿਣਤੀ ਦੇ ਵਰਗਮੂਲ ਜਿੰਨੀ ਹਿੱਲਦੀ ਹੈ।", "ਦਸ ਹਜ਼ਾਰ ਫੋਟੋਨ ਇਕੱਠੇ ਕਰੋ ਅਤੇ ਹਿੱਲਣਾ ਸੌ ਹੈ — ਇੱਕ ਪ੍ਰਤੀਸ਼ਤ, ਅਦਿੱਖ।", "ਸੌ ਇਕੱਠੇ ਕਰੋ ਅਤੇ ਹਿੱਲਣਾ ਦਸ ਹੈ — ਪੂਰੇ ਸਿਗਨਲ ਦਾ ਦਸਵਾਂ ਹਿੱਸਾ, ਤੁਹਾਡੀਆਂ ਪਰਛਾਵਾਂ ਵਿੱਚ ਦਾਣੇ ਵਜੋਂ ਲਿਖਿਆ।", "ਇਹ ਸ਼ਾਟ ਸ਼ੋਰ ਹੈ, ਅਤੇ ਇਹ ਰੋਸ਼ਨੀ ਦਾ ਹੈ, ਕੈਮਰੇ ਦਾ ਨਹੀਂ।", "ਗੇਨ ਇਸਨੂੰ ਨਹੀਂ ਬਣਾਉਂਦਾ।", "ਇਹ ਇੱਕ ਮੱਧਮ, ਹਿੱਲਦੇ ਸਿਗਨਲ ਨੂੰ ਵੇਖਣ ਜੋਗਾ ਉੱਚਾ ਕਰ ਦਿੰਦਾ ਹੈ, ਹਿੱਲਣ ਸਮੇਤ।", "ਕੈਮਰੇ ਦਾ ਯੋਗਦਾਨ ਇੱਕ ਛੋਟਾ ਫਰਸ਼ ਹੈ, ਰੀਡ ਸ਼ੋਰ, ਹਰ ਪਿਕਸਲ ਨੂੰ ਮਾਪਣ ਵਾਲੀ ਇਲੈਕਟ੍ਰਾਨਿਕਸ ਦੀ ਸਰਸਰਾਹਟ, ਅਤੇ ਇੱਥੇ ਗੇਨ ਮਦਦ ਕਰਦਾ ਹੈ: ਜਲਦੀ ਵਧਾਓ, ਅਤੇ ਸਿਗਨਲ ਬਾਅਦ ਦੇ ਸ਼ੋਰ ਤੋਂ ਉੱਪਰ ਉੱਠਦਾ ਹੈ।", "ਸਾਫ਼ ਤਸਵੀਰ ਕਦੇ ISO ਡਾਇਲ ਨਾਲ ਨਹੀਂ ਖਰੀਦੀ ਗਈ।", "ਇਹ ਫੋਟੋਨਾਂ ਨਾਲ ਖਰੀਦੀ ਗਈ ਸੀ, ਜਾਂ ਖਰੀਦੀ ਹੀ ਨਹੀਂ ਗਈ।"]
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
        with open(os.path.join(SUBS, f"iso.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "iso.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'On Film, the Number Was True',
              2: 'On a Sensor, the Number Is Gain',
              3: "The Noise Was Never the ISO's Fault"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is ISO? ({NAMES[lang]})",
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
