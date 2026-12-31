"""Subtitles for the HDR in Unity episode — What is HDR in Unity?

Created Dec 30, 2026, with the episode (Ep169 of the 172-episode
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

Outputs: subtitles/unity-hdr.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/unity-hdr.en.studio.srt (English, pre-shifted by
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


# HDR in Unity (Ep169) subtitle translations — sentence-aligned
# to the English beats (7/8/5/6). Machine drafts for owner review.
FR = [["Bien avant qu'un téléviseur puisse l'afficher, une caméra Unity le rendait déjà.", "Activez le HDR sur la caméra — un réglage que le moteur transporte depuis des années — et la scène cesse d'être stockée en nombres bien rangés entre zéro et un.", "Elle atterrit dans un tampon en virgule flottante, où un soleil, une étincelle ou un phare peut contenir une valeur de quatre, de seize, ou davantage.", "Rien n'est écrêté au blanc, parce que rien n'a encore été prié de tenir sur un écran.", "C'est de cette marge que se nourrit le bloom : la lueur autour d'une lumière vive est calculée à partir des valeurs mêmes qui dépassent un.", "Rendre lumineux n'a jamais été la partie nouvelle.", "La partie nouvelle, c'est un écran qui peut enfin prendre livraison."], ["Alors, qu'a fait le tonemapper de toute cette plage ?", "Il l'a compressée — poliment, et par conception.", "Une courbe de tonemapping prend la scène ouverte et la replie jusqu'à ce que sa valeur la plus lumineuse tienne dans celle qu'un écran SDR peut afficher.", "Les hautes lumières décroissent en douceur au lieu d'être écrêtées ; les tons moyens gardent leur espacement ; l'image survit, plus petite.", "Voilà pourquoi la courbe se comprend le mieux comme une sortie : c'est la dernière traduction entre la scène telle qu'elle est calculée et l'écran tel qu'il est construit.", "Chaque projet Unity jamais livré sur un moniteur ordinaire est sorti par là.", "La sortie HDR ne met pas le tonemapper à la retraite.", "Elle donne à la sortie une seconde porte, bien plus large."], ["La large porte est un réglage du lecteur.", "Dans le pipeline de rendu haute définition, vous cochez Use Display in HDR Mode ; les versions actuelles le divisent entre autoriser le HDR et utiliser la sortie d'affichage HDR, et le pipeline de rendu universel offre son propre Allow HDR Display Output.", "Un prérequis monte la garde devant toutes : le projet doit fonctionner dans l'espace colorimétrique linéaire — les projets gamma ne se voient tout simplement pas offrir la porte.", "Et une fois la porte franchie, le tonemapping cesse de penser en fractions de un et commence à penser en nits.", "Trois ancres fixent l'échelle : le blanc papier, la luminosité minimale et la luminosité maximale — lues depuis l'écran quand il les annonce, ou réglées à la main quand il ne le fait pas."], ["Voilà la négociation.", "Le moteur offre deux modes de tonemapping pour la sortie lumineuse : Neutral, qui réduit la plage en suivant par défaut la méthode BT.2390, et ACES, avec des préréglages fixes visant des écrans culminant à mille, deux mille ou quatre mille nits.", "Quel que soit le mode choisi, la luminosité quotidienne reste calme : les matériaux non éclairés et l'interface utilisateur siègent au blanc papier, donc les menus ne s'embrasent jamais parce que le soleil de la scène le peut.", "Et un écran incapable de tout cela n'est pas abandonné — la même version retombe sur la présentation SDR tonemappée qu'elle a toujours produite.", "Ensuite, l'outil de peinture — où la couleur n'est pas rendue en direct du tout, mais brossée sur une surface pour le moteur de rendu de quelqu'un d'autre.", "Qu'est-ce que le SDR dans Substance Painter ?"]]

ES = [["Mucho antes de que un televisor pudiera mostrarlo, una cámara de Unity ya lo estaba renderizando.", "Activa el HDR en la cámara — un ajuste que el motor lleva años incluyendo — y la escena deja de guardarse en números ordenados entre cero y uno.", "Aterriza en un búfer de coma flotante, donde un sol, una chispa o un faro puede contener un valor de cuatro, de dieciséis, o más.", "Nada se recorta en el blanco, porque aún no se le ha pedido a nada que quepa en una pantalla.", "De ese margen se alimenta el bloom: el resplandor alrededor de una luz brillante se calcula a partir de los valores exactos que se derraman más allá del uno.", "Renderizar brillante nunca fue la parte nueva.", "La parte nueva es una pantalla que por fin puede recibir la entrega."], ["Entonces, ¿qué ha estado haciendo el tonemapper con todo ese rango?", "Comprimirlo — cortésmente, y por diseño.", "Una curva de tonemapping toma la escena abierta y la pliega hasta que su valor más brillante cabe dentro del que una pantalla SDR puede mostrar.", "Las altas luces decaen suavemente en vez de recortarse; los tonos medios mantienen su espaciado; la imagen sobrevive, más pequeña.", "Por eso la curva se entiende mejor como una salida: es la última traducción entre la escena tal como se calcula y la pantalla tal como está construida.", "Todo proyecto de Unity que se haya publicado en un monitor corriente salió por ella.", "La salida HDR no jubila al tonemapper.", "Le da a la salida una segunda puerta, mucho más ancha."], ["La puerta ancha es un ajuste del reproductor.", "En la canalización de renderizado de alta definición, marcas Use Display in HDR Mode; las versiones actuales lo dividen en permitir el HDR y usar la salida de pantalla HDR, y la canalización de renderizado universal ofrece su propio Allow HDR Display Output.", "Un requisito previo vigila ante todas ellas: el proyecto debe funcionar en el espacio de color lineal — a los proyectos gamma sencillamente no se les ofrece la puerta.", "Y una vez cruzada, el tonemapping deja de pensar en fracciones de uno y empieza a pensar en nits.", "Tres anclas fijan la escala: el blanco papel, el brillo mínimo y el brillo máximo — leídos de la pantalla cuando los anuncia, o ajustados a mano cuando no lo hace."], ["Esa es la negociación.", "El motor ofrece dos modos de tonemapping para la salida brillante: Neutral, que reduce el rango siguiendo por defecto el método BT.2390, y ACES, con ajustes fijos dirigidos a pantallas que alcanzan mil, dos mil o cuatro mil nits.", "Sea cual sea el modo elegido, el brillo cotidiano se mantiene tranquilo: los materiales sin iluminar y la interfaz de usuario se sientan en el blanco papel, así que los menús nunca se encienden porque el sol de la escena sí puede.", "Y una pantalla incapaz de todo esto no queda abandonada — la misma compilación recurre a la presentación SDR con tonemapping que siempre ha producido.", "A continuación, la herramienta de pintura — donde el color no se renderiza en directo en absoluto, sino que se pinta con brocha sobre una superficie para el renderizador de otro.", "¿Qué es el SDR en Substance Painter?"]]

IT = [["Molto prima che un televisore potesse mostrarlo, una camera di Unity lo stava già renderizzando.", "Attivi l'HDR sulla camera — un'impostazione che il motore si porta dietro da anni — e la scena smette di essere memorizzata in numeri ordinati tra zero e uno.", "Atterra in un buffer in virgola mobile, dove un sole, una scintilla o un faro può contenere un valore di quattro, di sedici, o di più.", "Niente viene tagliato sul bianco, perché a niente è ancora stato chiesto di stare su uno schermo.", "È di quel margine che si nutre il bloom: il bagliore intorno a una luce intensa è calcolato a partire proprio dai valori che traboccano oltre l'uno.", "Renderizzare luminoso non è mai stata la parte nuova.", "La parte nuova è uno schermo che finalmente può prendere in consegna."], ["Allora, che cosa ha fatto finora il tonemapper con tutta quella gamma?", "L'ha compressa — educatamente, e per progetto.", "Una curva di tonemapping prende la scena aperta e la ripiega finché il suo valore più luminoso non entra in quello che uno schermo SDR può mostrare.", "Le alte luci decadono dolcemente invece di tagliarsi; i mezzitoni mantengono la loro spaziatura; l'immagine sopravvive, più piccola.", "Ecco perché la curva si capisce meglio come un'uscita: è l'ultima traduzione tra la scena così come viene calcolata e lo schermo così come è costruito.", "Ogni progetto Unity mai pubblicato su un monitor ordinario è uscito da lì.", "L'uscita HDR non manda in pensione il tonemapper.", "Dà all'uscita una seconda porta, molto più larga."], ["La porta larga è un'impostazione del player.", "Nella pipeline di rendering ad alta definizione, spunti Use Display in HDR Mode; le versioni attuali lo dividono tra consentire l'HDR e usare l'uscita display HDR, e la pipeline di rendering universale offre il proprio Allow HDR Display Output.", "Un prerequisito sta di guardia davanti a tutte: il progetto deve girare nello spazio colore lineare — ai progetti gamma la porta semplicemente non viene offerta.", "E una volta oltre la porta, il tonemapping smette di pensare in frazioni di uno e comincia a pensare in nit.", "Tre ancore fissano la scala: il bianco carta, la luminosità minima e la luminosità massima — lette dal display quando le annuncia, o impostate a mano quando non lo fa."], ["Questa è la negoziazione.", "Il motore offre due modalità di tonemapping per l'uscita luminosa: Neutral, che riduce la gamma seguendo per impostazione predefinita il metodo BT.2390, e ACES, con preset fissi mirati a display che culminano a mille, duemila o quattromila nit.", "Qualunque modalità tu scelga, la luminosità quotidiana resta calma: i materiali non illuminati e l'interfaccia utente siedono sul bianco carta, così i menu non si infiammano mai solo perché il sole della scena può farlo.", "E uno schermo incapace di tutto questo non viene abbandonato — la stessa build ricade sulla presentazione SDR con tonemapping che ha sempre prodotto.", "Poi, lo strumento di pittura — dove il colore non viene affatto renderizzato dal vivo, ma spennellato su una superficie per il renderer di qualcun altro.", "Che cos'è l'SDR in Substance Painter?"]]

PT_BR = [["Muito antes de qualquer televisão conseguir mostrá-lo, uma câmera do Unity já o estava renderizando.", "Ligue o HDR na câmera — uma configuração que o motor carrega há anos — e a cena para de ser guardada em números arrumadinhos entre zero e um.", "Ela pousa num buffer de ponto flutuante, onde um sol, uma faísca ou um farol pode guardar um valor de quatro, de dezesseis, ou mais.", "Nada é cortado no branco, porque ainda não pediram a nada que coubesse numa tela.", "É dessa folga que o bloom se alimenta: o brilho ao redor de uma luz forte é calculado a partir exatamente dos valores que transbordam para além do um.", "Renderizar brilhante nunca foi a parte nova.", "A parte nova é uma tela que finalmente pode receber a entrega."], ["Então, o que o tonemapper esteve fazendo com toda essa faixa?", "Comprimindo-a — educadamente, e por projeto.", "Uma curva de tonemapping pega a cena aberta e a dobra até seu valor mais brilhante caber dentro daquele que uma tela SDR consegue mostrar.", "Os realces decaem suavemente em vez de cortar; os tons médios mantêm o espaçamento; a imagem sobrevive, menor.", "É por isso que a curva se entende melhor como uma saída: é a última tradução entre a cena como é calculada e a tela como é construída.", "Todo projeto Unity já lançado num monitor comum saiu por ela.", "A saída HDR não aposenta o tonemapper.", "Ela dá à saída uma segunda porta, muito mais larga."], ["A porta larga é uma configuração do player.", "No pipeline de renderização de alta definição, você marca Use Display in HDR Mode; as versões atuais dividem isso entre permitir o HDR e usar a saída de exibição HDR, e o pipeline de renderização universal oferece seu próprio Allow HDR Display Output.", "Um pré-requisito guarda a porta diante de todas elas: o projeto precisa rodar no espaço de cor linear — projetos gama simplesmente não recebem a oferta da porta.", "E, uma vez através dela, o tonemapping para de pensar em frações de um e começa a pensar em nits.", "Três âncoras definem a escala: o branco papel, o brilho mínimo e o brilho máximo — lidos da tela quando ela os anuncia, ou definidos à mão quando ela não o faz."], ["Essa é a negociação.", "O motor oferece dois modos de tonemapping para a saída brilhante: Neutral, que reduz a faixa seguindo por padrão o método BT.2390, e ACES, com predefinições fixas voltadas a telas que atingem mil, dois mil ou quatro mil nits.", "Qualquer que seja o modo escolhido, o brilho do dia a dia fica calmo: materiais sem iluminação e a interface do usuário ficam no branco papel, então os menus nunca inflamam só porque o sol da cena pode.", "E uma tela incapaz de tudo isso não é abandonada — a mesma compilação recorre à apresentação SDR com tonemapping que sempre fez.", "A seguir, a ferramenta de pintura — onde a cor nem sequer é renderizada ao vivo, mas pincelada sobre uma superfície para o renderizador de outra pessoa.", "O que é o SDR no Substance Painter?"]]

PT_PT = [["Muito antes de qualquer televisão conseguir mostrá-lo, uma câmara do Unity já o estava a renderizar.", "Ligue-se o HDR na câmara — uma definição que o motor traz há anos — e a cena deixa de ser guardada em números arrumadinhos entre zero e um.", "Vai parar a uma memória intermédia de vírgula flutuante, onde um sol, uma faísca ou um farol pode guardar um valor de quatro, de dezasseis, ou mais.", "Nada é cortado no branco, porque ainda não foi pedido a nada que coubesse num ecrã.", "É dessa folga que o bloom se alimenta: o brilho em redor de uma luz forte é calculado a partir exactamente dos valores que transbordam para lá do um.", "Renderizar com brilho nunca foi a parte nova.", "A parte nova é um ecrã que finalmente pode receber a entrega."], ["Então, o que tem feito o tonemapper com toda essa gama?", "Tem-na comprimido — educadamente, e por projecto.", "Uma curva de tonemapping pega na cena aberta e dobra-a até o seu valor mais brilhante caber dentro daquele que um ecrã SDR consegue mostrar.", "Os realces decaem suavemente em vez de cortarem; os meios-tons mantêm o espaçamento; a imagem sobrevive, mais pequena.", "É por isso que a curva se entende melhor como uma saída: é a última tradução entre a cena tal como é calculada e o ecrã tal como é construído.", "Todos os projectos Unity já lançados num monitor comum saíram por ela.", "A saída HDR não reforma o tonemapper.", "Dá à saída uma segunda porta, muito mais larga."], ["A porta larga é uma definição do leitor.", "Na linha de renderização de alta definição, assinala-se Use Display in HDR Mode; as versões actuais dividem-na entre permitir o HDR e utilizar a saída de visualização HDR, e a linha de renderização universal oferece o seu próprio Allow HDR Display Output.", "Um pré-requisito guarda a porta perante todas elas: o projecto tem de correr no espaço de cor linear — aos projectos gama a porta pura e simplesmente não é oferecida.", "E, uma vez do outro lado, o tonemapping deixa de pensar em fracções de um e passa a pensar em nits.", "Três âncoras fixam a escala: o branco papel, o brilho mínimo e o brilho máximo — lidos do ecrã quando este os anuncia, ou definidos à mão quando não o faz."], ["É essa a negociação.", "O motor oferece dois modos de tonemapping para a saída brilhante: Neutral, que reduz a gama seguindo por predefinição o método BT.2390, e ACES, com predefinições fixas dirigidas a ecrãs que culminam nos mil, dois mil ou quatro mil nits.", "Seja qual for o modo escolhido, o brilho do quotidiano mantém-se calmo: os materiais sem iluminação e a interface do utilizador ficam no branco papel, pelo que os menus nunca se inflamam só porque o sol da cena o pode fazer.", "E um ecrã incapaz de tudo isto não fica abandonado — a mesma compilação recorre à apresentação SDR com tonemapping que sempre produziu.", "Segue-se a ferramenta de pintura — onde a cor nem sequer é renderizada ao vivo, mas sim pincelada sobre uma superfície para o motor de renderização de outra pessoa.", "O que é o SDR no Substance Painter?"]]

ZH = [["早在任何电视能显示它之前，Unity 的一台摄像机就已经在渲染它了。", "在摄像机上打开 HDR——这是引擎多年来一直带着的一个设置——场景就不再以零到一之间整齐的数字存储。", "它落进一个浮点缓冲里，在那里，一个太阳、一粒火花或一盏车灯可以装下四、十六、甚至更高的值。", "没有任何东西在白色处被截断，因为还没有任何东西被要求去适配一块屏幕。", "泛光正是靠这份余量生存：明亮光源周围的光晕，恰恰由那些溢出过一的值计算出来。", "把画面渲染得明亮从来不是新的那部分。", "新的那部分，是一块终于能收货的屏幕。"], ["那么，色调映射器一直在拿这么大的范围做什么？", "压缩它——客客气气，而且是刻意为之。", "一条色调映射曲线把开放式的场景折叠下来，直到它最亮的值能装进一块 SDR 屏幕所能显示的那个一里面。", "高光柔和地滚落而不是被截断；中间调保持着彼此的间距；画面活了下来，只是变小了。", "这就是为什么这条曲线最好被理解为一道出口：它是被计算出来的场景与被制造出来的屏幕之间最后的一次翻译。", "每一个曾在普通显示器上发布的 Unity 项目，都是从这里走出去的。", "HDR 输出并不会让色调映射器退休。", "它给这道出口添了第二扇门，一扇宽得多的门。"], ["这扇宽门是一个播放器设置。", "在高清渲染管线里，你勾选 Use Display in HDR Mode；现在的版本把它拆成允许 HDR 与使用 HDR 显示输出两项，而通用渲染管线则提供它自己的 Allow HDR Display Output。", "有一条先决条件守在所有这些设置面前：项目必须运行在线性色彩空间里——伽马项目根本不会被提供这扇门。", "而一旦穿过这扇门，色调映射就不再以一的分数思考，而是开始以尼特思考。", "三根锚定下这个尺度：纸白、最小亮度和最大亮度——显示器报告时就从显示器读取，不报告时就手动设置。"], ["这就是那场协商。", "引擎为明亮输出提供两种色调映射模式：Neutral，默认按照 BT.2390 方法缩减范围；以及 ACES，带有固定预设，面向峰值达到一千、两千或四千尼特的显示器。", "无论你选哪种模式，日常亮度都保持平静：无光照材质和用户界面都坐在纸白上，所以菜单绝不会仅仅因为场景里的太阳可以发烫就跟着燃烧。", "而一块做不到这一切的屏幕也不会被抛弃——同一个构建会退回到它一直在做的、经过色调映射的 SDR 呈现。", "接下来是绘画工具——在那里，颜色根本不是实时渲染的，而是被刷到一个表面上，交给别人的渲染器。", "Substance Painter 中的 SDR 是什么？"]]

PA = [["ਕਿਸੇ ਟੈਲੀਵਿਜ਼ਨ ਦੇ ਇਸ ਨੂੰ ਦਿਖਾ ਸਕਣ ਤੋਂ ਬਹੁਤ ਪਹਿਲਾਂ, ਇੱਕ Unity ਕੈਮਰਾ ਇਸ ਨੂੰ ਪਹਿਲਾਂ ਹੀ ਰੈਂਡਰ ਕਰ ਰਿਹਾ ਸੀ।", "ਕੈਮਰੇ 'ਤੇ HDR ਚਾਲੂ ਕਰੋ — ਇੱਕ ਸੈਟਿੰਗ ਜੋ ਇੰਜਣ ਸਾਲਾਂ ਤੋਂ ਨਾਲ ਲਈ ਫਿਰਦਾ ਹੈ — ਅਤੇ ਸੀਨ ਜ਼ੀਰੋ ਅਤੇ ਇੱਕ ਵਿਚਕਾਰ ਸਾਫ਼-ਸੁਥਰੇ ਨੰਬਰਾਂ ਵਿੱਚ ਸਟੋਰ ਹੋਣਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ।", "ਇਹ ਇੱਕ ਫਲੋਟਿੰਗ-ਪੁਆਇੰਟ ਬਫ਼ਰ ਵਿੱਚ ਉਤਰਦਾ ਹੈ, ਜਿੱਥੇ ਇੱਕ ਸੂਰਜ, ਇੱਕ ਚਿੰਗਾਰੀ ਜਾਂ ਇੱਕ ਹੈੱਡਲਾਈਟ ਚਾਰ, ਸੋਲਾਂ, ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ ਦਾ ਮੁੱਲ ਰੱਖ ਸਕਦੀ ਹੈ।", "ਚਿੱਟੇ 'ਤੇ ਕੁਝ ਵੀ ਨਹੀਂ ਕੱਟਿਆ ਜਾਂਦਾ, ਕਿਉਂਕਿ ਅਜੇ ਕਿਸੇ ਨੂੰ ਵੀ ਕਿਸੇ ਸਕ੍ਰੀਨ ਵਿੱਚ ਫਿੱਟ ਹੋਣ ਲਈ ਨਹੀਂ ਕਿਹਾ ਗਿਆ।", "ਬਲੂਮ ਇਸੇ ਫਾਲਤੂ ਥਾਂ 'ਤੇ ਜਿਉਂਦਾ ਹੈ: ਇੱਕ ਚਮਕਦਾਰ ਰੋਸ਼ਨੀ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਦੀ ਚਮਕ ਬਿਲਕੁਲ ਉਹਨਾਂ ਮੁੱਲਾਂ ਤੋਂ ਗਿਣੀ ਜਾਂਦੀ ਹੈ ਜੋ ਇੱਕ ਤੋਂ ਪਾਰ ਡੁੱਲ੍ਹਦੇ ਹਨ।", "ਚਮਕਦਾਰ ਰੈਂਡਰ ਕਰਨਾ ਕਦੇ ਨਵਾਂ ਹਿੱਸਾ ਨਹੀਂ ਸੀ।", "ਨਵਾਂ ਹਿੱਸਾ ਇੱਕ ਸਕ੍ਰੀਨ ਹੈ ਜੋ ਆਖ਼ਰਕਾਰ ਡਿਲਿਵਰੀ ਲੈ ਸਕਦੀ ਹੈ।"], ["ਤਾਂ ਟੋਨਮੈਪਰ ਇਸ ਸਾਰੀ ਰੇਂਜ ਨਾਲ ਕਰਦਾ ਕੀ ਰਿਹਾ ਹੈ?", "ਇਸ ਨੂੰ ਸੰਕੁਚਿਤ — ਸਲੀਕੇ ਨਾਲ, ਅਤੇ ਜਾਣ-ਬੁੱਝ ਕੇ।", "ਇੱਕ ਟੋਨਮੈਪਿੰਗ ਵਕਰ ਖੁੱਲ੍ਹੇ ਸੀਨ ਨੂੰ ਲੈ ਕੇ ਇਸ ਨੂੰ ਤਹਿ ਕਰਦਾ ਹੈ ਜਦੋਂ ਤੱਕ ਇਸ ਦਾ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਮੁੱਲ ਉਸ ਇੱਕ ਦੇ ਅੰਦਰ ਫਿੱਟ ਨਹੀਂ ਹੋ ਜਾਂਦਾ ਜੋ ਇੱਕ SDR ਸਕ੍ਰੀਨ ਦਿਖਾ ਸਕਦੀ ਹੈ।", "ਹਾਈਲਾਈਟਸ ਕੱਟੇ ਜਾਣ ਦੀ ਬਜਾਏ ਨਰਮੀ ਨਾਲ ਢਲਦੀਆਂ ਹਨ; ਮੱਧ-ਟੋਨ ਆਪਣੀ ਦੂਰੀ ਬਣਾਈ ਰੱਖਦੇ ਹਨ; ਤਸਵੀਰ ਬਚ ਜਾਂਦੀ ਹੈ, ਛੋਟੀ ਹੋ ਕੇ।", "ਇਸੇ ਲਈ ਇਸ ਵਕਰ ਨੂੰ ਇੱਕ ਨਿਕਾਸ ਵਜੋਂ ਸਮਝਣਾ ਸਭ ਤੋਂ ਵਧੀਆ ਹੈ: ਇਹ ਗਿਣੇ ਗਏ ਸੀਨ ਅਤੇ ਬਣਾਈ ਗਈ ਸਕ੍ਰੀਨ ਵਿਚਕਾਰ ਆਖ਼ਰੀ ਅਨੁਵਾਦ ਹੈ।", "ਹਰ Unity ਪ੍ਰੋਜੈਕਟ ਜੋ ਕਦੇ ਕਿਸੇ ਸਾਧਾਰਨ ਮਾਨੀਟਰ 'ਤੇ ਰਿਲੀਜ਼ ਹੋਇਆ, ਇਸੇ ਰਾਹੀਂ ਬਾਹਰ ਨਿਕਲਿਆ।", "HDR ਆਉਟਪੁੱਟ ਟੋਨਮੈਪਰ ਨੂੰ ਸੇਵਾਮੁਕਤ ਨਹੀਂ ਕਰਦਾ।", "ਇਹ ਨਿਕਾਸ ਨੂੰ ਇੱਕ ਦੂਜਾ, ਬਹੁਤ ਚੌੜਾ ਦਰਵਾਜ਼ਾ ਦਿੰਦਾ ਹੈ।"], ["ਚੌੜਾ ਦਰਵਾਜ਼ਾ ਇੱਕ ਪਲੇਅਰ ਸੈਟਿੰਗ ਹੈ।", "ਹਾਈ ਡੈਫ਼ੀਨਿਸ਼ਨ ਰੈਂਡਰ ਪਾਈਪਲਾਈਨ ਵਿੱਚ, ਤੁਸੀਂ Use Display in HDR Mode 'ਤੇ ਨਿਸ਼ਾਨ ਲਾਉਂਦੇ ਹੋ; ਮੌਜੂਦਾ ਵਰਜਨ ਇਸ ਨੂੰ HDR ਦੀ ਇਜਾਜ਼ਤ ਦੇਣ ਅਤੇ HDR ਡਿਸਪਲੇ ਆਉਟਪੁੱਟ ਵਰਤਣ ਵਿੱਚ ਵੰਡਦੇ ਹਨ, ਅਤੇ ਯੂਨੀਵਰਸਲ ਰੈਂਡਰ ਪਾਈਪਲਾਈਨ ਆਪਣਾ Allow HDR Display Output ਦਿੰਦੀ ਹੈ।", "ਇੱਕ ਪੂਰਵ-ਸ਼ਰਤ ਇਹਨਾਂ ਸਭ ਦੇ ਸਾਹਮਣੇ ਪਹਿਰਾ ਦਿੰਦੀ ਹੈ: ਪ੍ਰੋਜੈਕਟ ਨੂੰ ਲੀਨੀਅਰ ਕਲਰ ਸਪੇਸ ਵਿੱਚ ਚੱਲਣਾ ਚਾਹੀਦਾ ਹੈ — ਗਾਮਾ ਪ੍ਰੋਜੈਕਟਾਂ ਨੂੰ ਦਰਵਾਜ਼ਾ ਪੇਸ਼ ਹੀ ਨਹੀਂ ਕੀਤਾ ਜਾਂਦਾ।", "ਅਤੇ ਇੱਕ ਵਾਰ ਇਸ ਦੇ ਪਾਰ, ਟੋਨਮੈਪਿੰਗ ਇੱਕ ਦੇ ਹਿੱਸਿਆਂ ਵਿੱਚ ਸੋਚਣਾ ਬੰਦ ਕਰ ਕੇ ਨਿਟਸ ਵਿੱਚ ਸੋਚਣਾ ਸ਼ੁਰੂ ਕਰ ਦਿੰਦਾ ਹੈ।", "ਤਿੰਨ ਐਂਕਰ ਪੈਮਾਨਾ ਤੈਅ ਕਰਦੇ ਹਨ: ਪੇਪਰ ਵਾਈਟ, ਘੱਟੋ-ਘੱਟ ਚਮਕ ਅਤੇ ਵੱਧ ਤੋਂ ਵੱਧ ਚਮਕ — ਜਦੋਂ ਡਿਸਪਲੇ ਇਹਨਾਂ ਦੀ ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ ਤਾਂ ਉਸ ਤੋਂ ਪੜ੍ਹੇ ਜਾਂਦੇ ਹਨ, ਜਾਂ ਜਦੋਂ ਨਹੀਂ ਕਰਦਾ ਤਾਂ ਹੱਥੀਂ ਸੈੱਟ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।"], ["ਇਹੀ ਉਹ ਸੌਦੇਬਾਜ਼ੀ ਹੈ।", "ਇੰਜਣ ਚਮਕਦਾਰ ਆਉਟਪੁੱਟ ਲਈ ਦੋ ਟੋਨਮੈਪਿੰਗ ਮੋਡ ਦਿੰਦਾ ਹੈ: Neutral, ਜੋ ਡਿਫਾਲਟ ਤੌਰ 'ਤੇ BT.2390 ਵਿਧੀ ਅਨੁਸਾਰ ਰੇਂਜ ਘਟਾਉਂਦਾ ਹੈ, ਅਤੇ ACES, ਜਿਸ ਦੇ ਸਥਿਰ ਪ੍ਰੀਸੈੱਟ ਇੱਕ ਹਜ਼ਾਰ, ਦੋ ਹਜ਼ਾਰ ਜਾਂ ਚਾਰ ਹਜ਼ਾਰ ਨਿਟਸ ਤੱਕ ਪਹੁੰਚਣ ਵਾਲੇ ਡਿਸਪਲੇਆਂ ਲਈ ਹਨ।", "ਤੁਸੀਂ ਜੋ ਵੀ ਮੋਡ ਚੁਣੋ, ਰੋਜ਼ਾਨਾ ਚਮਕ ਸ਼ਾਂਤ ਰਹਿੰਦੀ ਹੈ: ਬਿਨਾਂ ਰੋਸ਼ਨੀ ਵਾਲੇ ਮਟੀਰੀਅਲ ਅਤੇ ਯੂਜ਼ਰ ਇੰਟਰਫੇਸ ਪੇਪਰ ਵਾਈਟ 'ਤੇ ਬੈਠਦੇ ਹਨ, ਇਸ ਲਈ ਮੈਨੂ ਕਦੇ ਨਹੀਂ ਭੜਕਦੇ ਕਿਉਂਕਿ ਸੀਨ ਦਾ ਸੂਰਜ ਭੜਕ ਸਕਦਾ ਹੈ।", "ਅਤੇ ਜੋ ਸਕ੍ਰੀਨ ਇਹ ਸਭ ਨਹੀਂ ਕਰ ਸਕਦੀ, ਉਸ ਨੂੰ ਛੱਡਿਆ ਨਹੀਂ ਜਾਂਦਾ — ਉਹੀ ਬਿਲਡ ਉਸ ਟੋਨਮੈਪ ਕੀਤੀ SDR ਪੇਸ਼ਕਾਰੀ 'ਤੇ ਵਾਪਸ ਆ ਜਾਂਦਾ ਹੈ ਜੋ ਇਹ ਹਮੇਸ਼ਾ ਬਣਾਉਂਦਾ ਆਇਆ ਹੈ।", "ਅੱਗੇ, ਪੇਂਟ ਟੂਲ — ਜਿੱਥੇ ਰੰਗ ਬਿਲਕੁਲ ਲਾਈਵ ਰੈਂਡਰ ਨਹੀਂ ਹੁੰਦਾ, ਸਗੋਂ ਕਿਸੇ ਹੋਰ ਦੇ ਰੈਂਡਰਰ ਲਈ ਇੱਕ ਸਤਹ 'ਤੇ ਬੁਰਸ਼ ਨਾਲ ਲਾਇਆ ਜਾਂਦਾ ਹੈ।", "Substance Painter ਵਿੱਚ SDR ਕੀ ਹੈ?"]]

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
        with open(os.path.join(SUBS, f"unity-hdr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "unity-hdr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Rendering Bright Was Already On', 2: 'The Tonemapper Is the SDR Exit', 3: 'Use Display in HDR Mode', 4: 'Bright Is a Negotiation'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is HDR in Unity? ({NAMES[lang]})",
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
