"""Subtitles for the IPT episode — What is IPT? (Ep127)

Authored Dec 30, 2026 (resumed after a crew restart; the rest of the
episode folder was already in place). Eight languages: the English
track plus sentence-aligned translations in French, Spanish, Italian,
Brazilian Portuguese, European Portuguese, Chinese and Punjabi (one
label per language, Portuguese split as the sole exception — the
series pattern). Translations are machine drafts (see the
script.<lang>.md headers). Per-beat sentence counts match the English
DISPLAY counts in panels.py exactly: [6, 7, 7, 8].

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus TAIL_PAD —
exactly the way build_umbrella derives them. Sentence windows come
from panels.sentence_windows (ASR word onsets). English chunks are
timed by the measured onset of the first word of each chunk
(panels.chunk_bounds), so the English SRT cues are identical to the
burned portrait .ass cues; other languages split each sentence
window by word share (character share for Chinese).

Outputs: subtitles/ipt.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/ipt.en.studio.srt
(English, pre-shifted by the card, for YouTube Studio upload), and
the translated script files script.<lang>.md.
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


FR = [["Commencez par l'échec que cette série a déjà rencontré : dans CIELAB, la teinte ne reste pas en place.", "Maintenez l'angle de teinte fixe dans les bleus et poussez la couleur vers plus de saturation, et le bleu que vous voyez dérive vers le violet.", "Un espace peut réussir presque parfaitement la clarté et la distance et échouer quand même ici : la teinte est ce que votre œil suit en premier le long d'un dégradé.", "Dans les années 1990, Hung et Berns ont mesuré cette dérive — des lignes de teinte perçue constante, dessinées courbes à l'intérieur de Lab.", "Fritz Ebner et Mark Fairchild ont entrepris de corriger exactement cela.", "Leur espace, publié en 1998, est IPT — et il a un travail au-dessus de tous les autres : les couleurs qui ont l'air d'une seule teinte doivent se trouver sur une seule ligne droite partant de l'axe neutre."], ["Les lettres nomment la recette.", "I est l'intensité, la dimension de clarté ; P est la dimension rouge-vert, dominée par la réponse protane — la dimension que les protanopes perdent ; et T est la dimension jaune-bleu, nommée d'après la réponse tritane.", "Le nom se lit aussi comme Image Processing Transform — à propos, car il a été conçu pour être utilisé, pour des travaux comme le mappage de gamut.", "Partez de XYZ, déjà adapté à la lumière du jour D65.", "Une matrice de Hunt-Pointer-Estevez transforme XYZ en LMS, des signaux modélisés sur les cônes.", "Chaque réponse est élevée à la puissance signée 0,43 — le signe est gardé, la taille comprimée.", "Une matrice finale les mélange en I, P et T : I va de zéro à un, et P et T vont approximativement de moins un à plus un."], ["Maintenant, le test.", "Prenez un dégradé de couleurs qui ont toutes l'air d'une seule teinte, seulement de plus en plus saturées, et tracez où elles atterrissent.", "Dans le plan a* b* de Lab, la ligne se courbe — surtout dans les bleus.", "Dans le plan P–T d'IPT, le même dégradé atterrit sur une ligne droite partant du centre neutre, parce que l'espace a été ajusté à ces données : les mesures de Hung et Berns, et les ensembles de teinte constante d'Ebner et Fairchild.", "Sur ces tests, il a égalé les corrections de teinte basées sur des tables, construites directement à partir des données.", "La correction n'a pas cassé le reste : la clarté, la chroma et l'espacement de Munsell étaient des contrôles de conception, et ils ont tenu.", "Cette rectitude n'est pas cosmétique : un mappage de gamut qui déplace une couleur le long d'une ligne de teinte courbée change la teinte qu'il voulait protéger."], ["IPT n'est jamais devenu la norme de l'industrie que CIELAB est devenue.", "Aucun système de profils ne passe par lui, et la plupart des logiciels n'en ont jamais entendu parler.", "Mais sa forme a survécu.", "L'épisode précédent a rencontré son descendant : Dolby a pris la structure d'IPT — des cônes, une puissance, des axes opposants — et l'a reconstruite pour la vidéo HDR sous le nom d'ICtCp.", "Et OKLab, plus tôt dans cet atlas, suit la même architecture, son comportement de teinte ajusté dans la même tradition de teinte constante.", "C'est une longue ombre pour un espace que presque personne ne distribue.", "IPT fait aussi une omission délibérée : il suppose que l'adaptation est traitée avant qu'il ne commence.", "Modéliser les conditions d'observation elles-mêmes est un travail plus grand — et ce travail est le prochain : CAM16."]]


ES = [["Empieza con el fracaso que esta serie ya conoció: en CIELAB, el tono no se queda quieto.", "Mantén fijo el ángulo de tono en los azules y empuja el color a más saturación, y el azul que ves deriva hacia el púrpura.", "Un espacio puede acertar casi por completo en luminosidad y distancia y aun así fallar aquí: el tono es lo que tu ojo sigue primero a lo largo de un degradado.", "En los años noventa, Hung y Berns midieron esa deriva: líneas de tono percibido constante, dibujadas curvas dentro de Lab.", "Fritz Ebner y Mark Fairchild se propusieron corregir exactamente eso.", "Su espacio, publicado en 1998, es IPT, y tiene un trabajo por encima de todos los demás: los colores que parecen de un solo tono deben situarse en una sola línea recta desde el eje neutro."], ["Las letras nombran la receta.", "I es la intensidad, la dimensión de luminosidad; P es la dimensión rojo-verde, dominada por la respuesta protán —la dimensión que pierden los protanopes—; y T es la dimensión amarillo-azul, llamada así por la respuesta tritán.", "El nombre también se lee como Image Processing Transform, y es apropiado, porque fue construido para ser usado, en trabajos como el mapeo de gama.", "Parte de XYZ, ya adaptado a la luz diurna D65.", "Una matriz de Hunt-Pointer-Estevez convierte XYZ en LMS, señales modeladas a partir de los conos.", "Cada respuesta se eleva a la potencia con signo 0,43: signo conservado, tamaño comprimido.", "Una matriz final las mezcla en I, P y T: I va de cero a uno, y P y T van aproximadamente de menos uno a más uno."], ["Ahora, la prueba.", "Toma una rampa de colores que parecen todos de un solo tono, solo que cada vez más saturados, y traza dónde aterrizan.", "En el plano a* b* de Lab, la línea se dobla, sobre todo en los azules.", "En el plano P–T de IPT, la misma rampa aterriza en una línea recta desde el centro neutro, porque el espacio se ajustó a esos datos: las mediciones de Hung y Berns, y los conjuntos de tono constante de Ebner y Fairchild.", "En esas pruebas igualó a las correcciones de tono basadas en tablas, construidas directamente a partir de los datos.", "La corrección no rompió el resto: la luminosidad, el croma y el espaciamiento de Munsell fueron comprobaciones de diseño, y se mantuvieron.", "Esa rectitud no es cosmética: un mapeo de gama que mueve un color a lo largo de una línea de tono doblada cambia el tono que quería proteger."], ["IPT nunca se convirtió en el estándar de la industria que llegó a ser CIELAB.", "Ningún sistema de perfiles pasa por él, y la mayoría del software ni siquiera ha oído hablar de él.", "Pero su forma sobrevivió.", "El episodio anterior conoció a su descendiente: Dolby tomó la estructura de IPT —conos, una potencia, ejes oponentes— y la reconstruyó para el video HDR como ICtCp.", "Y OKLab, antes en este atlas, sigue la misma arquitectura, con su comportamiento de tono ajustado en la misma tradición de tono constante.", "Es una sombra larga para un espacio que casi nadie distribuye.", "IPT también hace una omisión deliberada: supone que la adaptación se resuelve antes de que él empiece.", "Modelar las propias condiciones de observación es un trabajo mayor, y ese trabajo es el siguiente: CAM16."]]


IT = [["Si parte dal fallimento che questa serie ha già incontrato: in CIELAB la tonalità non resta ferma.", "Tieni fisso l'angolo di tonalità nei blu e spingi il colore verso una maggiore saturazione, e il blu che vedi deriva verso il viola.", "Uno spazio può azzeccare quasi del tutto luminosità e distanza e fallire comunque qui: la tonalità è ciò che il tuo occhio segue per primo lungo un gradiente.", "Negli anni Novanta, Hung e Berns misurarono quella deriva — linee di tonalità percepita costante, disegnate curve dentro Lab.", "Fritz Ebner e Mark Fairchild si misero a correggere esattamente quello.", "Il loro spazio, pubblicato nel 1998, è IPT — e ha un compito sopra tutti gli altri: i colori che sembrano di un'unica tonalità devono stare su un'unica linea retta a partire dall'asse neutro."], ["Le lettere nominano la ricetta.", "I è l'intensità, la dimensione di luminosità; P è la dimensione rosso-verde, dominata dalla risposta protana — la dimensione che i protanopi perdono; e T è la dimensione giallo-blu, chiamata così per la risposta tritana.", "Il nome si legge anche come Image Processing Transform — appropriato, perché fu costruito per essere usato, in lavori come la mappatura della gamma.", "Si parte da XYZ, già adattato alla luce diurna D65.", "Una matrice di Hunt-Pointer-Estevez trasforma XYZ in LMS, segnali modellati sui coni.", "Ogni risposta viene elevata alla potenza con segno 0,43 — segno mantenuto, dimensione compressa.", "Una matrice finale le mescola in I, P e T: I va da zero a uno, e P e T vanno approssimativamente da meno uno a più uno."], ["Ora il test.", "Prendi una rampa di colori che sembrano tutti di un'unica tonalità, solo sempre più saturi, e traccia dove atterrano.", "Nel piano a* b* di Lab, la linea si piega — soprattutto nei blu.", "Nel piano P–T di IPT, la stessa rampa atterra su una linea retta dal centro neutro, perché lo spazio fu adattato a quei dati: le misure di Hung e Berns, e gli insiemi a tonalità costante di Ebner e Fairchild.", "In quei test eguagliò le correzioni di tonalità basate su tabelle, costruite direttamente dai dati.", "La correzione non ruppe il resto: luminosità, croma e spaziatura di Munsell erano controlli di progetto, e tennero.", "Quella rettilineità non è cosmetica: una mappatura di gamma che sposta un colore lungo una linea di tonalità piegata cambia la tonalità che intendeva proteggere."], ["IPT non è mai diventato lo standard industriale che è diventato CIELAB.", "Nessun sistema di profili ci passa attraverso, e la maggior parte del software non ne ha mai sentito parlare.", "Ma la sua forma è sopravvissuta.", "L'episodio precedente ha incontrato il suo discendente: Dolby prese la struttura di IPT — coni, una potenza, assi opponenti — e la ricostruì per il video HDR come ICtCp.", "E OKLab, prima in questo atlante, segue la stessa architettura, con il suo comportamento di tonalità adattato nella stessa tradizione della tonalità costante.", "È un'ombra lunga per uno spazio che quasi nessuno distribuisce.", "IPT fa anche un'omissione deliberata: presume che l'adattamento sia gestito prima che esso inizi.", "Modellare le condizioni di osservazione stesse è un lavoro più grande — e quel lavoro è il prossimo: CAM16."]]


PT_BR = [["Comece com a falha que esta série já encontrou: no CIELAB, o matiz não fica parado.", "Mantenha o ângulo de matiz fixo nos azuis e empurre a cor para mais saturação, e o azul que você vê deriva para o roxo.", "Um espaço pode acertar quase tudo em luminosidade e distância e ainda falhar aqui: o matiz é o que o seu olho acompanha primeiro ao longo de um gradiente.", "Nos anos 1990, Hung e Berns mediram essa deriva — linhas de matiz percebido constante, desenhadas curvas dentro do Lab.", "Fritz Ebner e Mark Fairchild se propuseram a corrigir exatamente isso.", "O espaço deles, publicado em 1998, é o IPT — e ele tem um trabalho acima de todos os outros: cores que parecem de um único matiz devem ficar sobre uma única linha reta a partir do eixo neutro."], ["As letras nomeiam a receita.", "I é a intensidade, a dimensão de luminosidade; P é a dimensão vermelho-verde, dominada pela resposta protan — a dimensão que os protanopes perdem; e T é a dimensão amarelo-azul, nomeada pela resposta tritan.", "O nome também se lê como Image Processing Transform — apropriado, porque ele foi feito para ser usado, em trabalhos como o mapeamento de gama.", "Comece do XYZ, já adaptado à luz do dia D65.", "Uma matriz de Hunt-Pointer-Estevez transforma XYZ em LMS, sinais modelados a partir dos cones.", "Cada resposta é elevada à potência com sinal 0,43 — sinal mantido, tamanho comprimido.", "Uma matriz final as mistura em I, P e T: I vai de zero a um, e P e T vão aproximadamente de menos um a mais um."], ["Agora, o teste.", "Pegue uma rampa de cores que parecem todas de um único matiz, só que cada vez mais saturadas, e trace onde elas pousam.", "No plano a* b* do Lab, a linha se curva — principalmente nos azuis.", "No plano P–T do IPT, a mesma rampa pousa sobre uma linha reta a partir do centro neutro, porque o espaço foi ajustado a esses dados: as medições de Hung e Berns, e os conjuntos de matiz constante de Ebner e Fairchild.", "Nesses testes, ele igualou as correções de matiz baseadas em tabelas, construídas diretamente a partir dos dados.", "A correção não quebrou o resto: luminosidade, croma e espaçamento de Munsell eram verificações de projeto, e se mantiveram.", "Essa retidão não é cosmética: um mapeamento de gama que move uma cor ao longo de uma linha de matiz curvada muda o matiz que ele queria proteger."], ["O IPT nunca se tornou o padrão da indústria que o CIELAB se tornou.", "Nenhum sistema de perfis passa por ele, e a maioria dos softwares nunca ouviu falar dele.", "Mas a sua forma sobreviveu.", "O episódio anterior conheceu o seu descendente: a Dolby pegou a estrutura do IPT — cones, uma potência, eixos oponentes — e a reconstruiu para o vídeo HDR como ICtCp.", "E o OKLab, antes neste atlas, segue a mesma arquitetura, com seu comportamento de matiz ajustado na mesma tradição de matiz constante.", "É uma sombra longa para um espaço que quase ninguém distribui.", "O IPT também faz uma omissão deliberada: ele assume que a adaptação é tratada antes de ele começar.", "Modelar as próprias condições de visualização é um trabalho maior — e esse trabalho é o próximo: CAM16."]]


PT_PT = [["Comece pela falha que esta série já encontrou: no CIELAB, o matiz não fica quieto.", "Mantenha o ângulo de matiz fixo nos azuis e empurre a cor para mais saturação, e o azul que vê começa a derivar para o roxo.", "Um espaço pode acertar quase por completo na luminosidade e na distância e falhar mesmo assim aqui: o matiz é aquilo que o olho segue primeiro ao longo de um gradiente.", "Nos anos 1990, Hung e Berns mediram essa deriva — linhas de matiz percecionado constante, desenhadas curvas dentro do Lab.", "Fritz Ebner e Mark Fairchild propuseram-se corrigir exatamente isso.", "O espaço deles, publicado em 1998, é o IPT — e tem um trabalho acima de todos os outros: as cores que parecem de um único matiz devem ficar sobre uma única linha reta a partir do eixo neutro."], ["As letras nomeiam a receita.", "I é a intensidade, a dimensão de luminosidade; P é a dimensão vermelho-verde, dominada pela resposta protan — a dimensão que os protanopes perdem; e T é a dimensão amarelo-azul, assim chamada pela resposta tritan.", "O nome também se lê como Image Processing Transform — apropriado, porque foi feito para ser usado, em trabalhos como o mapeamento de gama.", "Comece pelo XYZ, já adaptado à luz do dia D65.", "Uma matriz de Hunt-Pointer-Estevez transforma o XYZ em LMS, sinais modelados a partir dos cones.", "Cada resposta é elevada à potência com sinal 0,43 — sinal mantido, tamanho comprimido.", "Uma matriz final mistura-as em I, P e T: I vai de zero a um, e P e T vão aproximadamente de menos um a mais um."], ["Agora, o teste.", "Pegue numa rampa de cores que parecem todas de um único matiz, apenas cada vez mais saturadas, e trace onde vão parar.", "No plano a* b* do Lab, a linha curva-se — sobretudo nos azuis.", "No plano P–T do IPT, a mesma rampa vai parar sobre uma linha reta a partir do centro neutro, porque o espaço foi ajustado a esses dados: as medições de Hung e Berns e os conjuntos de matiz constante de Ebner e Fairchild.", "Nesses testes, igualou as correções de matiz baseadas em tabelas, construídas diretamente a partir dos dados.", "A correção não estragou o resto: a luminosidade, o croma e o espaçamento de Munsell eram verificações de projeto, e mantiveram-se.", "Essa retidão não é cosmética: um mapeamento de gama que desloque uma cor ao longo de uma linha de matiz curvada altera o matiz que pretendia proteger."], ["O IPT nunca se tornou o padrão da indústria que o CIELAB se tornou.", "Nenhum sistema de perfis passa por ele, e a maior parte do software nunca ouviu falar dele.", "Mas a sua forma sobreviveu.", "O episódio anterior conheceu o seu descendente: a Dolby pegou na estrutura do IPT — cones, uma potência, eixos oponentes — e reconstruiu-a para o vídeo HDR como ICtCp.", "E o OKLab, surgido antes neste atlas, segue a mesma arquitetura, com o seu comportamento de matiz ajustado na mesma tradição de matiz constante.", "É uma sombra longa para um espaço que quase ninguém distribui.", "O IPT faz também uma omissão deliberada: assume que a adaptação é tratada antes de ele começar.", "Modelar as próprias condições de visualização é um trabalho maior — e esse trabalho é o próximo: CAM16."]]


ZH = [["先从本系列已经遇到过的失败说起:在CIELAB中,色调并不会停留在原地。", "在蓝色区域保持色调角不变,把颜色推向更高的饱和度,你看到的蓝色就会向紫色漂移。", "一个空间可以在明度和距离上几乎都做对,却仍然在这里失败:色调是你的眼睛沿着渐变最先追踪的东西。", "在二十世纪九十年代,Hung和Berns测量了这种漂移——在Lab内部画出的恒定感知色调线是弯曲的。", "Fritz Ebner和Mark Fairchild着手要修复的正是这一点。", "他们在一九九八年发表的空间就是IPT——它有一项高于一切的任务:看起来是同一种色调的颜色,应当落在从中性轴出发的一条直线上。"], ["这些字母说出了它的配方。", "I是强度,即明度维度;P是红-绿维度,由protan响应主导——那正是红色盲者失去的维度;T是黄-蓝维度,因tritan响应而得名。", "这个名字也可以读作Image Processing Transform(图像处理变换)——很贴切,因为它就是为了被使用而建的,比如用于色域映射这样的工作。", "从XYZ开始,它已经适配到日光D65。", "一个Hunt-Pointer-Estevez矩阵把XYZ变成LMS,也就是以视锥细胞为模型建模的信号。", "每个响应都被提升到带符号的0.43次幂——符号保留,大小被压缩。", "最后一个矩阵把它们混合成I、P和T:I从零到一,P和T大致从负一到正一。"], ["现在来检验。", "取一条颜色渐变带,它们看起来全是同一种色调,只是越来越饱和,然后把它们落点的位置画出来。", "在Lab的a*b*平面里,这条线弯曲了——在蓝色区域最明显。", "在IPT的P–T平面里,同一条渐变带落在从中性中心出发的一条直线上,因为这个空间正是按那批数据拟合的:Hung和Berns的测量,以及Ebner和Fairchild的恒定色调数据集。", "在那些测试中,它与直接由数据构建的基于表格的色调校正不相上下。", "这次修复没有破坏其他部分:明度、彩度和孟塞尔间距都是设计检查项,而且都保持住了。", "这种直并不是装饰性的:一个沿着弯曲色调线移动颜色的色域映射,会改变它本想保护的色调。"], ["IPT从未成为CIELAB所成为的那种行业标准。", "没有配置文件系统会经过它,大多数软件也从未听说过它。", "但它的形状活了下来。", "上一集遇到了它的后代:Dolby采用了IPT的结构——视锥、一个幂、对手轴——并把它为HDR视频重建成了ICtCp。", "而在本图册中更早出现的OKLab遵循同样的架构,它的色调行为也是在同样的恒定色调传统中拟合的。", "对于一个几乎没有人发布的空间来说,这是一道很长的影子。", "IPT还有一个刻意的省略:它假设适应在它开始之前就已经处理好了。", "对观察条件本身建模是一个更大的工作——而那个工作就是下一个:CAM16。"]]


PA = [["ਉਸ ਅਸਫਲਤਾ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ ਜਿਸ ਨੂੰ ਇਹ ਲੜੀ ਪਹਿਲਾਂ ਹੀ ਮਿਲ ਚੁੱਕੀ ਹੈ: CIELAB ਵਿੱਚ ਰੰਗਤ ਇੱਕ ਥਾਂ ਟਿਕੀ ਨਹੀਂ ਰਹਿੰਦੀ।", "ਨੀਲਿਆਂ ਵਿੱਚ ਰੰਗਤ ਕੋਣ ਨੂੰ ਸਥਿਰ ਰੱਖੋ ਅਤੇ ਰੰਗ ਨੂੰ ਹੋਰ ਸੰਤ੍ਰਿਪਤ ਧੱਕੋ, ਅਤੇ ਜੋ ਨੀਲਾ ਤੁਸੀਂ ਦੇਖਦੇ ਹੋ ਉਹ ਜਾਮਣੀ ਵੱਲ ਖਿਸਕਦਾ ਹੈ।", "ਇੱਕ ਸਪੇਸ ਹਲਕਾਪਨ ਅਤੇ ਦੂਰੀ ਲਗਭਗ ਠੀਕ ਕਰ ਸਕਦਾ ਹੈ ਅਤੇ ਫਿਰ ਵੀ ਇੱਥੇ ਅਸਫਲ ਹੋ ਸਕਦਾ ਹੈ: ਰੰਗਤ ਉਹ ਹੈ ਜਿਸ ਨੂੰ ਤੁਹਾਡੀ ਅੱਖ ਇੱਕ ਗਰੇਡੀਐਂਟ ਦੇ ਨਾਲ ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਟ੍ਰੈਕ ਕਰਦੀ ਹੈ।", "1990ਵਿਆਂ ਵਿੱਚ, Hung ਅਤੇ Berns ਨੇ ਉਸ ਖਿਸਕਾਅ ਨੂੰ ਮਾਪਿਆ — ਸਥਿਰ ਮਹਿਸੂਸ ਕੀਤੀ ਰੰਗਤ ਦੀਆਂ ਲਕੀਰਾਂ, Lab ਅੰਦਰ ਵਕਰੀਆਂ ਖਿੱਚੀਆਂ ਹੋਈਆਂ।", "Fritz Ebner ਅਤੇ Mark Fairchild ਨੇ ਬਿਲਕੁਲ ਉਸੇ ਨੂੰ ਠੀਕ ਕਰਨ ਦਾ ਫ਼ੈਸਲਾ ਕੀਤਾ।", "ਉਨ੍ਹਾਂ ਦਾ ਸਪੇਸ, 1998 ਵਿੱਚ ਪ੍ਰਕਾਸ਼ਿਤ, IPT ਹੈ — ਅਤੇ ਇਸ ਦਾ ਸਭ ਤੋਂ ਉੱਪਰ ਇੱਕੋ ਕੰਮ ਹੈ: ਜੋ ਰੰਗ ਇੱਕੋ ਰੰਗਤ ਵਰਗੇ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ, ਉਹ ਨਿਰਪੱਖ ਧੁਰੇ ਤੋਂ ਇੱਕੋ ਸਿੱਧੀ ਲਕੀਰ 'ਤੇ ਬੈਠਣ।"], ["ਅੱਖਰ ਵਿਧੀ ਦਾ ਨਾਂ ਦੱਸਦੇ ਹਨ।", "I ਤੀਬਰਤਾ ਹੈ, ਹਲਕਾਪਨ ਵਾਲਾ ਮਾਪ; P ਲਾਲ-ਹਰਾ ਮਾਪ ਹੈ, ਜਿਸ 'ਤੇ ਪ੍ਰੋਟਾਨ ਪ੍ਰਤੀਕਿਰਿਆ ਹਾਵੀ ਹੈ — ਉਹ ਮਾਪ ਜੋ ਪ੍ਰੋਟਾਨੋਪ ਗੁਆ ਦਿੰਦੇ ਹਨ; ਅਤੇ T ਪੀਲਾ-ਨੀਲਾ ਮਾਪ ਹੈ, ਜਿਸ ਦਾ ਨਾਂ ਟ੍ਰਾਈਟਨ ਪ੍ਰਤੀਕਿਰਿਆ ਤੋਂ ਪਿਆ ਹੈ।", "ਇਹ ਨਾਂ Image Processing Transform ਵੀ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ — ਢੁਕਵਾਂ, ਕਿਉਂਕਿ ਇਹ ਵਰਤੇ ਜਾਣ ਲਈ ਬਣਾਇਆ ਗਿਆ ਸੀ, ਗੈਮਟ ਮੈਪਿੰਗ ਵਰਗੇ ਕੰਮਾਂ ਲਈ।", "XYZ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ, ਜੋ ਪਹਿਲਾਂ ਹੀ ਦਿਨ ਦੀ ਰੋਸ਼ਨੀ D65 ਲਈ ਅਨੁਕੂਲਿਤ ਹੈ।", "ਇੱਕ Hunt-Pointer-Estevez ਮੈਟਰਿਕਸ XYZ ਨੂੰ LMS ਵਿੱਚ ਬਦਲਦਾ ਹੈ, ਕੋਨਾਂ 'ਤੇ ਮਾਡਲ ਕੀਤੇ ਸਿਗਨਲ।", "ਹਰ ਪ੍ਰਤੀਕਿਰਿਆ ਨੂੰ ਚਿੰਨ੍ਹ ਵਾਲੀ 0.43 ਪਾਵਰ ਤੱਕ ਚੁੱਕਿਆ ਜਾਂਦਾ ਹੈ — ਚਿੰਨ੍ਹ ਰੱਖਿਆ, ਆਕਾਰ ਸੰਘਣਾ ਕੀਤਾ।", "ਇੱਕ ਆਖਰੀ ਮੈਟਰਿਕਸ ਉਨ੍ਹਾਂ ਨੂੰ I, P ਅਤੇ T ਵਿੱਚ ਮਿਲਾਉਂਦਾ ਹੈ: I ਜ਼ੀਰੋ ਤੋਂ ਇੱਕ ਤੱਕ ਜਾਂਦਾ ਹੈ, ਅਤੇ P ਅਤੇ T ਲਗਭਗ ਘਟਾਓ ਇੱਕ ਤੋਂ ਪਲੱਸ ਇੱਕ ਤੱਕ ਜਾਂਦੇ ਹਨ।"], ["ਹੁਣ ਪਰੀਖਿਆ।", "ਰੰਗਾਂ ਦੀ ਇੱਕ ਰੈਂਪ ਲਓ ਜੋ ਸਾਰੇ ਇੱਕੋ ਰੰਗਤ ਵਰਗੇ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ, ਸਿਰਫ਼ ਹੋਰ ਅਤੇ ਹੋਰ ਸੰਤ੍ਰਿਪਤ, ਅਤੇ ਨਕਸ਼ਾ ਬਣਾਓ ਕਿ ਉਹ ਕਿੱਥੇ ਉਤਰਦੇ ਹਨ।", "Lab ਦੇ a ਸਟਾਰ b ਸਟਾਰ ਤਲ ਵਿੱਚ, ਲਕੀਰ ਮੁੜਦੀ ਹੈ — ਸਭ ਤੋਂ ਵੱਧ ਨੀਲਿਆਂ ਵਿੱਚ।", "IPT ਦੇ P–T ਤਲ ਵਿੱਚ, ਉਹੀ ਰੈਂਪ ਨਿਰਪੱਖ ਕੇਂਦਰ ਤੋਂ ਇੱਕ ਸਿੱਧੀ ਲਕੀਰ 'ਤੇ ਉਤਰਦੀ ਹੈ, ਕਿਉਂਕਿ ਸਪੇਸ ਉਸ ਡੇਟਾ 'ਤੇ ਫਿੱਟ ਕੀਤਾ ਗਿਆ ਸੀ: Hung ਅਤੇ Berns ਦੇ ਮਾਪ, ਅਤੇ Ebner ਅਤੇ Fairchild ਦੇ ਸਥਿਰ-ਰੰਗਤ ਸੈੱਟ।", "ਉਨ੍ਹਾਂ ਪਰੀਖਿਆਵਾਂ 'ਤੇ ਇਹ ਡੇਟਾ ਤੋਂ ਸਿੱਧਾ ਬਣਾਏ ਟੇਬਲ-ਅਧਾਰਿਤ ਰੰਗਤ ਸੁਧਾਰਾਂ ਦੇ ਬਰਾਬਰ ਰਿਹਾ।", "ਇਸ ਸੁਧਾਰ ਨੇ ਬਾਕੀ ਕੁਝ ਨਹੀਂ ਤੋੜਿਆ: ਹਲਕਾਪਨ, ਕ੍ਰੋਮਾ ਅਤੇ Munsell ਫਾਸਲਾ ਡਿਜ਼ਾਈਨ ਜਾਂਚਾਂ ਸਨ, ਅਤੇ ਕਾਇਮ ਰਹੇ।", "ਇਹ ਸਿੱਧਾਪਣ ਸਜਾਵਟੀ ਨਹੀਂ ਹੈ: ਇੱਕ ਗੈਮਟ ਮੈਪਿੰਗ ਜੋ ਇੱਕ ਰੰਗ ਨੂੰ ਮੁੜੀ ਹੋਈ ਰੰਗਤ ਲਕੀਰ ਦੇ ਨਾਲ ਲੈ ਜਾਂਦੀ ਹੈ, ਉਸ ਰੰਗਤ ਨੂੰ ਬਦਲ ਦਿੰਦੀ ਹੈ ਜਿਸ ਨੂੰ ਇਹ ਬਚਾਉਣਾ ਚਾਹੁੰਦੀ ਸੀ।"], ["IPT ਕਦੇ ਉਹ ਉਦਯੋਗਿਕ ਮਿਆਰ ਨਹੀਂ ਬਣਿਆ ਜੋ CIELAB ਬਣਿਆ।", "ਕੋਈ ਪ੍ਰੋਫਾਈਲ ਸਿਸਟਮ ਇਸ ਵਿੱਚੋਂ ਨਹੀਂ ਲੰਘਦਾ, ਅਤੇ ਜ਼ਿਆਦਾਤਰ ਸਾਫ਼ਟਵੇਅਰ ਨੇ ਇਸ ਬਾਰੇ ਕਦੇ ਸੁਣਿਆ ਹੀ ਨਹੀਂ।", "ਪਰ ਇਸ ਦੀ ਸ਼ਕਲ ਬਚ ਗਈ।", "ਪਿਛਲੇ ਐਪੀਸੋਡ ਨੇ ਇਸ ਦੇ ਵੰਸ਼ਜ ਨੂੰ ਮਿਲਿਆ: Dolby ਨੇ IPT ਦੀ ਬਣਤਰ ਲਈ — ਕੋਨ, ਇੱਕ ਪਾਵਰ, ਵਿਰੋਧੀ ਧੁਰੇ — ਅਤੇ ਇਸ ਨੂੰ HDR ਵੀਡੀਓ ਲਈ ICtCp ਵਜੋਂ ਮੁੜ ਬਣਾਇਆ।", "ਅਤੇ OKLab, ਇਸ ਐਟਲਸ ਵਿੱਚ ਪਹਿਲਾਂ, ਉਹੀ ਬਣਤਰ ਅਪਣਾਉਂਦਾ ਹੈ, ਇਸ ਦਾ ਰੰਗਤ ਵਿਵਹਾਰ ਉਸੇ ਸਥਿਰ-ਰੰਗਤ ਪਰੰਪਰਾ ਵਿੱਚ ਫਿੱਟ ਕੀਤਾ ਹੋਇਆ।", "ਇਹ ਇੱਕ ਸਪੇਸ ਲਈ ਲੰਮਾ ਪਰਛਾਵਾਂ ਹੈ ਜਿਸ ਨੂੰ ਲਗਭਗ ਕੋਈ ਨਹੀਂ ਭੇਜਦਾ।", "IPT ਇੱਕ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੀ ਕਮੀ ਵੀ ਕਰਦਾ ਹੈ: ਇਹ ਮੰਨਦਾ ਹੈ ਕਿ ਅਨੁਕੂਲਨ ਇਸ ਦੇ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਸੰਭਾਲਿਆ ਜਾਂਦਾ ਹੈ।", "ਦੇਖਣ ਦੀਆਂ ਸਥਿਤੀਆਂ ਨੂੰ ਖੁਦ ਮਾਡਲ ਕਰਨਾ ਇੱਕ ਵੱਡਾ ਕੰਮ ਹੈ — ਅਤੇ ਉਹ ਕੰਮ ਅਗਲਾ ਹੈ: CAM16।"]]


LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt-br": PT_BR, "pt-pt": PT_PT, "zh": ZH, "pa": PA}
NAMES = {"fr": "Français", "es": "Español", "it": "Italiano", "pt-br": "Português (Brasil)", "pt-pt": "Português (Portugal)",
         "zh": "中文", "pa": "ਪੰਜਾਬੀ"}

# Beat titles for the translated script files, per language (all 8).
TITLES = {
    "en": ['One Job: Hue That Stays Put', 'Cones, a Power, Opponents', 'The Test: Straight Lines', 'A Quiet Legacy'],
    "fr": ['Un seul travail : une teinte qui reste en place', 'Des cônes, une puissance, des opposants', 'Le test : des lignes droites', 'Un héritage discret'],
    "es": ['Un solo trabajo: un tono que se queda quieto', 'Conos, una potencia, oponentes', 'La prueba: líneas rectas', 'Un legado silencioso'],
    "it": ['Un solo compito: una tonalità che resta ferma', 'Coni, una potenza, opponenti', 'Il test: linee rette', "Un'eredità silenziosa"],
    "pt-br": ['Um só trabalho: um matiz que fica parado', 'Cones, uma potência, oponentes', 'O teste: linhas retas', 'Um legado silencioso'],
    "pt-pt": ['Um só trabalho: um matiz que fica quieto', 'Cones, uma potência, oponentes', 'O teste: linhas retas', 'Um legado silencioso'],
    "zh": ['只有一个任务:色调保持不动', '视锥、一个幂、对手通道', '检验:直线', '一份安静的遗产'],
    "pa": ['ਇੱਕੋ ਕੰਮ: ਰੰਗਤ ਜੋ ਟਿਕੀ ਰਹੇ', 'ਕੋਨ, ਇੱਕ ਪਾਵਰ, ਵਿਰੋਧੀ', 'ਪਰੀਖਿਆ: ਸਿੱਧੀਆਂ ਲਕੀਰਾਂ', 'ਇੱਕ ਸ਼ਾਂਤ ਵਿਰਾਸਤ'],
}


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
        with open(os.path.join(SUBS, f"ipt.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "ipt.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is IPT? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 30, 2026) — native-speaker review recommended before publishing.",
                 ""]
        for bi, sents in enumerate(LANGS[lang], 1):
            if not sents:
                continue  # translation pending — no placeholder text
            lines.append(f"## Beat {bi} — {TITLES[lang][bi - 1]}")
            lines.append('"' + " ".join(sents) + '"')
            lines.append("")
        with open(os.path.join(HERE, f"script.{lang}.md"), "w") as f:
            f.write("\n".join(lines))
    print("STATS", stats)


if __name__ == "__main__":
    main()
