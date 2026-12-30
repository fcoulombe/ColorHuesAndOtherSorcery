"""Subtitles for the CAM16 episode — What is CAM16? (Ep128)

Authored Dec 30, 2026. Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian, Brazilian
Portuguese, European Portuguese, Chinese and Punjabi (one label per
language, Portuguese split as the sole exception — the series
pattern). Translations are machine drafts (see the script.<lang>.md
headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus TAIL_PAD —
exactly the way build_umbrella derives them. Sentence windows come
from panels.sentence_windows (ASR word onsets). English chunks are
timed by the measured onset of the first word of each chunk
(panels.chunk_bounds), so the English SRT cues are identical to the
burned portrait .ass cues; other languages split each sentence
window by word share (character share for Chinese).

Outputs: subtitles/cam16.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/cam16.en.studio.srt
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





FR = [['Prenez un échantillon de couleur, avec un seul jeu de nombres XYZ, et regardez-le dans deux pièces.', "Dans une pièce sombre, il a l'air terne et doux ; sous une lumière vive, le même échantillon a l'air éclatant, et ses contrastes semblent plus forts.", "Rien dans l'échantillon n'a changé — ce sont les conditions d'observation qui ont changé.", "C'est l'effet Hunt : la richesse de couleur augmente à mesure que le niveau de lumière augmente.", "Son partenaire, l'effet Stevens, dit que le contraste perçu augmente aussi avec la luminance.", "Et le mur derrière l'échantillon compte : un fond sombre et un fond clair poussent sa clarté apparente dans des directions opposées.", "Un modèle qui ne connaît que XYZ ne peut rien dire de tout cela — il n'a aucune entrée pour la pièce."], ["CAM16 est un modèle d'apparence des couleurs : il prend la pièce comme une entrée, à côté de la couleur.", "Il demande le blanc adopté — la lumière que votre œil traite comme blanche — et la luminance d'adaptation, c'est-à-dire à quel point cette lumière est vive.", "Il demande aussi le fond derrière la couleur, et l'environnement : moyen, faible ou sombre, comme un salon, un bureau peu éclairé ou un cinéma.", "À partir de ces entrées, il renvoie l'apparence de la couleur, pas seulement ce qu'elle est.", "Le trio du quotidien, c'est J, la clarté ; C, le chroma ; et h, l'angle de teinte — tous jugés par rapport au blanc.", 'Leurs partenaires absolus sont Q, la luminosité ; M, la richesse de couleur ; et s, la saturation, plus H, la composition de teinte.', 'J et C décrivent la couleur par rapport à son contexte ; Q et M la décrivent sur une échelle absolue.'], ['CAM16 est arrivé en 2017, dans un article de Changjun Li et neuf co-auteurs, comme une réparation de CIECAM02.', "L'ancien modèle adaptait la couleur dans un espace et la clarté dans un autre, et pour certaines couleurs saturées — notamment certains bleus — il pouvait renvoyer des résultats invraisemblables, voire négatifs.", 'CAM16 effectue les deux adaptations dans un seul espace, ce qui est plus simple, et les défaillances disparaissent.', "Sur les données visuelles, il prédit l'apparence aussi bien, ou mieux, que son prédécesseur.", "Le paquet livre trois outils : le modèle lui-même ; CAT16, sa transformée d'adaptation chromatique, qui remplace CAT02 ; et CAM16-UCS, un espace uniforme construit à partir de ses corrélats, pour mesurer les différences de couleur.", "C'est cette transformée que la gestion moderne des couleurs utilise pour déplacer honnêtement les couleurs entre des blancs différents."], ["La CIE a adopté le modèle sous le nom de CIECAM16, dans la CIE 248, en 2022 — son modèle actuel d'apparence des couleurs pour les systèmes de gestion des couleurs.", 'Et il est déjà dans votre poche : le système HCT de Google, derrière Material You sur Android, est construit sur CAM16.', 'HCT prend sa teinte et son chroma de CAM16, et son ton du L étoile de CIELAB.', "Alors quand un téléphone Android construit une palette d'interface à partir d'une seule couleur de fond d'écran, c'est la modélisation de l'apparence qui choisit.", "L'épisode précédent, IPT, supposait que l'adaptation était réglée avant son démarrage ; CAM16 est le pari opposé — la pièce fait partie de la couleur.", "Ensuite, l'atlas revient aux espaces de travail, en commençant par Adobe RGB."]]


ES = [['Toma una muestra de color, con un solo conjunto de números XYZ, y mírala en dos habitaciones.', 'En una habitación tenue se ve apagada y suave; bajo una luz brillante, la misma muestra se ve vívida, y sus contrastes parecen más fuertes.', 'Nada en la muestra cambió: cambiaron las condiciones de observación.', 'Ese es el efecto Hunt: la coloración aumenta a medida que sube el nivel de luz.', 'Su compañero, el efecto Stevens, dice que el contraste percibido también aumenta con la luminancia.', 'Y la pared detrás de la muestra importa: un fondo oscuro y uno brillante empujan su luminosidad aparente en direcciones opuestas.', 'Un modelo que solo conoce XYZ no puede decir nada de esto: no tiene ninguna entrada para la habitación.'], ['CAM16 es un modelo de apariencia del color: toma la habitación como una entrada, junto con el color.', 'Pide el blanco adoptado —la luz que tu ojo trata como blanca— y la luminancia de adaptación, qué tan brillante es esa luz.', 'También pide el fondo detrás del color, y el entorno: medio, tenue u oscuro, como un salón, una oficina tenue o un cine.', 'A partir de esas entradas devuelve cómo se ve el color, no solo lo que es.', 'El trío cotidiano es J, luminosidad; C, croma; y h, el ángulo de tono, todos juzgados en relación con el blanco.', 'Sus compañeros absolutos son Q, brillo; M, coloración; y s, saturación, más H, composición de tono.', 'J y C describen el color en relación con su contexto; Q y M lo describen en una escala absoluta.'], ['CAM16 llegó en 2017, en un artículo de Changjun Li y nueve coautores, como una reparación de CIECAM02.', 'El modelo anterior adaptaba el color en un espacio y la luminosidad en otro, y para algunos colores saturados —famosamente algunos azules— podía devolver resultados inverosímiles, incluso negativos.', 'CAM16 realiza ambas adaptaciones en un solo espacio, lo que es más simple, y las fallas desaparecen.', 'En los datos visuales, predice la apariencia tan bien como su predecesor, o mejor.', 'El paquete trae tres herramientas: el modelo mismo; CAT16, su transformada de adaptación cromática, que reemplaza a CAT02; y CAM16-UCS, un espacio uniforme construido desde sus correlatos, para medir diferencias de color.', 'Esa transformada es lo que la gestión moderna del color usa para mover colores con honestidad entre blancos diferentes.'], ['La CIE adoptó el modelo como CIECAM16, en la CIE 248, en 2022: su modelo actual de apariencia del color para sistemas de gestión del color.', 'Y ya está en tu bolsillo: el sistema HCT de Google, detrás de Material You en Android, está construido sobre CAM16.', 'HCT toma su tono y su croma de CAM16, y su valor tonal del L estrella de CIELAB.', 'Así que cuando un teléfono Android construye una paleta de interfaz desde un solo color de fondo de pantalla, la modelación de la apariencia es la que elige.', 'El episodio anterior, IPT, suponía que la adaptación ya estaba resuelta antes de empezar; CAM16 es la apuesta opuesta: la habitación es parte del color.', 'A continuación, el atlas vuelve a los espacios de trabajo, empezando por Adobe RGB.']]


IT = [['Prendi un campione di colore, con un solo insieme di numeri XYZ, e guardalo in due stanze.', 'In una stanza fioca sembra smorzato e morbido; sotto una luce intensa lo stesso campione sembra vivido, e i suoi contrasti sembrano più forti.', 'Nulla nel campione è cambiato — sono cambiate le condizioni di osservazione.', "Questo è l'effetto Hunt: la pienezza di colore aumenta man mano che sale il livello di luce.", "Il suo partner, l'effetto Stevens, dice che anche il contrasto percepito aumenta con la luminanza.", 'E la parete dietro il campione conta: uno sfondo scuro e uno luminoso spingono la sua luminosità apparente in direzioni opposte.', 'Un modello che conosce solo XYZ non può dire nulla di tutto questo — non ha alcun ingresso per la stanza.'], ['CAM16 è un modello di apparenza del colore: prende la stanza come un ingresso, accanto al colore.', 'Chiede il bianco adottato — la luce che il tuo occhio tratta come bianca — e la luminanza di adattamento, quanto è intensa quella luce.', 'Chiede anche lo sfondo dietro il colore, e il contorno: medio, fioco o scuro, come un soggiorno, un ufficio fioco o un cinema.', "Da questi ingressi restituisce come appare il colore, non solo che cos'è.", "Il trio quotidiano è J, luminosità; C, croma; e h, l'angolo di tonalità — tutti giudicati rispetto al bianco.", 'I loro partner assoluti sono Q, brillantezza; M, pienezza di colore; e s, saturazione, più H, composizione della tonalità.', 'J e C descrivono il colore rispetto al suo contesto; Q e M lo descrivono su una scala assoluta.'], ['CAM16 è arrivato nel 2017, in un articolo di Changjun Li e nove co-autori, come riparazione di CIECAM02.', 'Il modello precedente adattava il colore in uno spazio e la luminosità in un altro, e per alcuni colori saturi — famosamente alcuni blu — poteva restituire risultati implausibili, persino negativi.', 'CAM16 esegue entrambi gli adattamenti in un unico spazio, il che è più semplice, e i guasti spariscono.', "Sui dati visivi, predice l'apparenza tanto bene quanto il suo predecessore, o meglio.", 'Il pacchetto porta tre strumenti: il modello stesso; CAT16, la sua trasformata di adattamento cromatico, che sostituisce CAT02; e CAM16-UCS, uno spazio uniforme costruito dai suoi correlati, per misurare le differenze di colore.', 'Quella trasformata è ciò che la gestione moderna del colore usa per spostare onestamente i colori tra bianchi diversi.'], ['La CIE ha adottato il modello come CIECAM16, nella CIE 248, nel 2022 — il suo attuale modello di apparenza del colore per i sistemi di gestione del colore.', 'Ed è già nella tua tasca: il sistema HCT di Google, dietro Material You su Android, è costruito su CAM16.', 'HCT prende la sua tonalità e il suo croma da CAM16, e il suo tono dalla L stella di CIELAB.', "Così, quando un telefono Android costruisce una palette di interfaccia da un solo colore di sfondo, è la modellazione dell'apparenza a scegliere.", "L'episodio precedente, IPT, presupponeva che l'adattamento fosse già gestito prima del suo inizio; CAM16 è la scommessa opposta — la stanza fa parte del colore.", "Poi, l'atlante torna agli spazi di lavoro, a partire da Adobe RGB."]]


PT_BR = [['Pegue uma amostra de cor, com um único conjunto de números XYZ, e olhe para ela em dois ambientes.', 'Em um ambiente escuro ela parece apagada e suave; sob luz forte, a mesma amostra parece viva, e seus contrastes parecem mais fortes.', 'Nada na amostra mudou — as condições de observação é que mudaram.', 'Esse é o efeito Hunt: a coloridez aumenta conforme o nível de luz aumenta.', 'Seu parceiro, o efeito Stevens, diz que o contraste percebido também aumenta com a luminância.', 'E a parede atrás da amostra importa: um fundo escuro e um claro empurram sua luminosidade aparente em direções opostas.', 'Um modelo que só conhece XYZ não consegue dizer nada disso — ele não tem entrada para o ambiente.'], ['O CAM16 é um modelo de aparência da cor: ele recebe o ambiente como entrada, junto com a cor.', 'Ele pede o branco adotado — a luz que seu olho trata como branca — e a luminância de adaptação, o quanto essa luz é forte.', 'Ele também pede o fundo atrás da cor, e o entorno: médio, escuro ou bem escuro, como uma sala de estar, um escritório pouco iluminado ou um cinema.', 'A partir dessas entradas, ele devolve como a cor parece, não só o que ela é.', 'O trio do dia a dia é J, luminosidade; C, croma; e h, o ângulo de matiz — todos julgados em relação ao branco.', 'Seus parceiros absolutos são Q, brilho; M, coloridez; e s, saturação, além de H, composição de matiz.', 'J e C descrevem a cor em relação ao seu contexto; Q e M a descrevem em uma escala absoluta.'], ['O CAM16 chegou em 2017, em um artigo de Changjun Li e nove coautores, como um reparo do CIECAM02.', 'O modelo anterior adaptava a cor em um espaço e a luminosidade em outro, e para algumas cores saturadas — famosamente alguns azuis — podia devolver resultados implausíveis, até negativos.', 'O CAM16 faz as duas adaptações em um único espaço, o que é mais simples, e as quebras desaparecem.', 'Nos dados visuais, ele prevê a aparência tão bem quanto seu antecessor, ou melhor.', 'O pacote traz três ferramentas: o próprio modelo; o CAT16, sua transformada de adaptação cromática, que substitui o CAT02; e o CAM16-UCS, um espaço uniforme construído a partir de seus correlatos, para medir diferenças de cor.', 'Essa transformada é o que o gerenciamento de cores moderno usa para mover cores honestamente entre brancos diferentes.'], ['A CIE adotou o modelo como CIECAM16, na CIE 248, em 2022 — seu modelo atual de aparência da cor para sistemas de gerenciamento de cores.', 'E ele já está no seu bolso: o sistema HCT do Google, por trás do Material You no Android, é construído sobre o CAM16.', 'O HCT pega seu matiz e seu croma do CAM16, e seu tom do L estrela do CIELAB.', 'Então, quando um celular Android constrói uma paleta de interface a partir de uma única cor de papel de parede, é a modelagem de aparência que está escolhendo.', 'O episódio anterior, IPT, supunha que a adaptação já estava resolvida antes de começar; o CAM16 é a aposta oposta — o ambiente faz parte da cor.', 'Em seguida, o atlas volta aos espaços de trabalho, começando pelo Adobe RGB.']]


PT_PT = [['Pegue numa amostra de cor, com um único conjunto de números XYZ, e observe-a em duas salas.', 'Numa sala escura, ela parece baça e suave; sob luz forte, a mesma amostra parece viva, e os seus contrastes parecem mais fortes.', 'Nada na amostra mudou — foram as condições de observação que mudaram.', 'Esse é o efeito Hunt: a coloridez aumenta à medida que o nível de luz aumenta.', 'O seu parceiro, o efeito Stevens, diz que o contraste percebido também aumenta com a luminância.', 'E a parede atrás da amostra importa: um fundo escuro e um claro empurram a sua luminosidade aparente em direções opostas.', 'Um modelo que só conhece XYZ não consegue dizer nada disto — não tem qualquer entrada para a sala.'], ['O CAM16 é um modelo de aparência da cor: recebe a sala como entrada, a par da cor.', 'Pede o branco adotado — a luz que o seu olho trata como branca — e a luminância de adaptação, o quão intensa essa luz é.', 'Pede também o fundo atrás da cor, e o envolvente: médio, escuro ou muito escuro, como uma sala de estar, um escritório pouco iluminado ou um cinema.', 'A partir dessas entradas, devolve o aspeto da cor, não apenas o que ela é.', 'O trio do quotidiano é J, luminosidade; C, croma; e h, o ângulo de matiz — todos julgados em relação ao branco.', 'Os seus parceiros absolutos são Q, brilho; M, coloridez; e s, saturação, além de H, composição de matiz.', 'J e C descrevem a cor em relação ao seu contexto; Q e M descrevem-na numa escala absoluta.'], ['O CAM16 chegou em 2017, num artigo de Changjun Li e nove co-autores, como uma reparação do CIECAM02.', 'O modelo anterior adaptava a cor num espaço e a luminosidade noutro, e para algumas cores saturadas — notoriamente alguns azuis — podia devolver resultados implausíveis, até negativos.', 'O CAM16 faz as duas adaptações num único espaço, o que é mais simples, e as falhas desaparecem.', 'Nos dados visuais, prevê a aparência tão bem quanto o seu antecessor, ou melhor.', 'O pacote traz três ferramentas: o próprio modelo; o CAT16, a sua transformada de adaptação cromática, que substitui o CAT02; e o CAM16-UCS, um espaço uniforme construído a partir dos seus correlatos, para medir diferenças de cor.', 'Essa transformada é o que a gestão de cores moderna utiliza para mover cores honestamente entre brancos diferentes.'], ['A CIE adotou o modelo como CIECAM16, na CIE 248, em 2022 — o seu modelo atual de aparência da cor para sistemas de gestão de cores.', 'E já está no seu bolso: o sistema HCT da Google, por trás do Material You no Android, é construído sobre o CAM16.', 'O HCT obtém o seu matiz e o seu croma do CAM16, e o seu tom do L estrela do CIELAB.', 'Assim, quando um telemóvel Android constrói uma paleta de interface a partir de uma única cor de fundo de ecrã, é a modelação de aparência que está a escolher.', 'O episódio anterior, IPT, pressupunha que a adaptação já estava tratada antes de começar; o CAM16 é a aposta oposta — a sala faz parte da cor.', 'De seguida, o atlas regressa aos espaços de trabalho, a começar pelo Adobe RGB.']]


ZH = [['拿一个颜色样本,带着一组XYZ数字,在两个房间里看它。', '在昏暗的房间里它看起来暗淡柔和;在明亮的光线下,同一样本看起来鲜艳,对比也显得更强。', '样本什么都没变——变的是观察条件。', '这就是亨特效应:色彩感随着光照水平上升而上升。', '它的伙伴史蒂文斯效应说,感知对比也随着亮度上升。', '样本背后的墙也很重要:深色背景和明亮背景把它的表观明度推向相反方向。', '一个只知道XYZ的模型什么也说不出这些——它没有房间这个输入。'], ['CAM16是一个颜色外观模型:它把房间和颜色一起作为输入。', '它要求采用白——你的眼睛当作白色的那种光——以及适应亮度,即那种光有多亮。', '它还要求颜色背后的背景,以及环绕:平均、昏暗或黑暗,比如客厅、昏暗的办公室或电影院。', '从这些输入出发,它返回颜色看起来是什么样,而不只是它是什么。', '日常三人组是J,明度;C,彩度;和h,色调角——都相对于白来判断。', '它们的绝对伙伴是Q,亮度;M,色彩感;和s,饱和度,再加上H,色调组成。', 'J和C描述颜色相对于其环境的样子;Q和M在绝对尺度上描述它。'], ['CAM16在2017年问世,出自李长军和九位合著者的一篇论文,是对CIECAM02的修复。', '旧模型在一个空间里适应颜色、在另一个空间里适应明度,对于一些饱和色——出名的是一些蓝色——它可能返回不合理、甚至负数的结果。', 'CAM16在一个空间里完成两种适应,更简单,崩溃也消失了。', '在视觉数据上,它预测外观和前任一样好,或者更好。', '这个包提供三件工具:模型本身;CAT16,它的色适应变换,取代CAT02;以及CAM16-UCS,一个由其相关量构建的均匀空间,用于测量色差。', '现代色彩管理正是用这个变换在不同白之间诚实地移动颜色。'], ['CIE在2022年的CIE 248中采用了这个模型,名为CIECAM16——它当前用于色彩管理系统的颜色外观模型。', '而且它已经在你的口袋里:谷歌的HCT系统,在安卓Material You背后,就是建立在CAM16之上的。', 'HCT从CAM16取它的色调和彩度,从CIELAB的L星取它的明暗调。', '所以当一部安卓手机从一张壁纸颜色构建出一整套界面调色板时,做选择的是外观建模。', '上一集IPT假定适应在它开始之前已经处理好;CAM16是相反的赌注——房间是颜色的一部分。', '接下来,图集转回工作空间,从Adobe RGB开始。']]


PA = [['ਇੱਕ ਰੰਗ ਨਮੂਨਾ ਲਓ, XYZ ਨੰਬਰਾਂ ਦੇ ਇੱਕ ਸੈੱਟ ਨਾਲ, ਅਤੇ ਇਸ ਨੂੰ ਦੋ ਕਮਰਿਆਂ ਵਿੱਚ ਦੇਖੋ।', 'ਇੱਕ ਮੱਧਮ ਕਮਰੇ ਵਿੱਚ ਇਹ ਫਿੱਕਾ ਅਤੇ ਨਰਮ ਦਿਖਦਾ ਹੈ; ਤੇਜ਼ ਰੋਸ਼ਨੀ ਹੇਠ ਉਹੀ ਨਮੂਨਾ ਚਮਕਦਾਰ ਦਿਖਦਾ ਹੈ, ਅਤੇ ਇਸ ਦੇ ਵਿਪਰੀਤ ਹੋਰ ਮਜ਼ਬੂਤ ਲੱਗਦੇ ਹਨ।', 'ਨਮੂਨੇ ਬਾਰੇ ਕੁਝ ਨਹੀਂ ਬਦਲਿਆ — ਬਦਲੀਆਂ ਤਾਂ ਦੇਖਣ ਦੀਆਂ ਸਥਿਤੀਆਂ ਹਨ।', 'ਇਹ ਹੰਟ ਪ੍ਰਭਾਵ ਹੈ: ਰੰਗੀਨਤਾ ਰੋਸ਼ਨੀ ਦੇ ਪੱਧਰ ਦੇ ਵਧਣ ਨਾਲ ਵਧਦੀ ਹੈ।', 'ਇਸ ਦਾ ਸਾਥੀ, ਸਟੀਵਨਜ਼ ਪ੍ਰਭਾਵ, ਕਹਿੰਦਾ ਹੈ ਕਿ ਮਹਿਸੂਸ ਕੀਤਾ ਵਿਪਰੀਤ ਵੀ ਚਮਕ ਨਾਲ ਵਧਦਾ ਹੈ।', 'ਅਤੇ ਨਮੂਨੇ ਪਿੱਛੇ ਦੀ ਕੰਧ ਵੀ ਮਹੱਤਵਪੂਰਨ ਹੈ: ਇੱਕ ਹਨੇਰੀ ਪਿੱਠਭੂਮੀ ਅਤੇ ਇੱਕ ਚਮਕਦਾਰ ਇਸ ਦੀ ਦਿਖਦੀ ਹਲਕੇਪਨ ਨੂੰ ਉਲਟ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਧੱਕਦੀਆਂ ਹਨ।', 'ਇੱਕ ਮਾਡਲ ਜੋ ਸਿਰਫ਼ XYZ ਜਾਣਦਾ ਹੈ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੁਝ ਨਹੀਂ ਕਹਿ ਸਕਦਾ — ਇਸ ਕੋਲ ਕਮਰੇ ਲਈ ਕੋਈ ਇਨਪੁੱਟ ਨਹੀਂ ਹੈ।'], ['CAM16 ਇੱਕ ਰੰਗ ਦਿੱਖ ਮਾਡਲ ਹੈ: ਇਹ ਕਮਰੇ ਨੂੰ ਰੰਗ ਦੇ ਨਾਲ ਇੱਕ ਇਨਪੁੱਟ ਵਜੋਂ ਲੈਂਦਾ ਹੈ।', 'ਇਹ ਅਪਣਾਇਆ ਸਫ਼ੈਦ ਮੰਗਦਾ ਹੈ — ਉਹ ਰੋਸ਼ਨੀ ਜਿਸ ਨੂੰ ਤੁਹਾਡੀ ਅੱਖ ਸਫ਼ੈਦ ਮੰਨਦੀ ਹੈ — ਅਤੇ ਅਨੁਕੂਲਨ ਚਮਕ, ਕਿ ਉਹ ਰੋਸ਼ਨੀ ਕਿੰਨੀ ਤੇਜ਼ ਹੈ।', 'ਇਹ ਰੰਗ ਪਿੱਛੇ ਦੀ ਪਿੱਠਭੂਮੀ ਵੀ ਮੰਗਦਾ ਹੈ, ਅਤੇ ਆਲੇ-ਦੁਆਲੇ: ਔਸਤ, ਮੱਧਮ, ਜਾਂ ਹਨੇਰਾ, ਜਿਵੇਂ ਇੱਕ ਰਹਿਣ ਵਾਲਾ ਕਮਰਾ, ਇੱਕ ਮੱਧਮ ਦਫ਼ਤਰ, ਜਾਂ ਇੱਕ ਸਿਨੇਮਾ।', 'ਇਹਨਾਂ ਇਨਪੁੱਟਾਂ ਤੋਂ ਇਹ ਵਾਪਸ ਕਰਦਾ ਹੈ ਕਿ ਰੰਗ ਕਿਵੇਂ ਦਿਖਦਾ ਹੈ, ਨਾ ਕਿ ਸਿਰਫ਼ ਇਹ ਕਿ ਇਹ ਕੀ ਹੈ।', 'ਰੋਜ਼ਾਨਾ ਤਿੱਕੜੀ ਹੈ J, ਹਲਕਾਪਨ; C, ਕ੍ਰੋਮਾ; ਅਤੇ h, ਰੰਗ ਕੋਣ — ਸਾਰੇ ਸਫ਼ੈਦ ਦੇ ਸਾਪੇਖ ਨਿਰਣੇ ਕੀਤੇ।', 'ਇਹਨਾਂ ਦੇ ਪੂਰਨ ਸਾਥੀ ਹਨ Q, ਚਮਕ; M, ਰੰਗੀਨਤਾ; ਅਤੇ s, ਸੰਤ੍ਰਿਪਤੀ, ਨਾਲ ਹੀ H, ਰੰਗ ਰਚਨਾ।', "J ਅਤੇ C ਰੰਗ ਨੂੰ ਇਸ ਦੇ ਮਾਹੌਲ ਦੇ ਸਾਪੇਖ ਵਰਣਨ ਕਰਦੇ ਹਨ; Q ਅਤੇ M ਇਸ ਨੂੰ ਇੱਕ ਪੂਰਨ ਪੈਮਾਨੇ 'ਤੇ ਵਰਣਨ ਕਰਦੇ ਹਨ।"], ['CAM16 2017 ਵਿੱਚ ਆਇਆ, Changjun Li ਅਤੇ ਨੌਂ ਸਹਿ-ਲੇਖਕਾਂ ਦੇ ਇੱਕ ਪੇਪਰ ਵਿੱਚ, CIECAM02 ਦੀ ਮੁਰੰਮਤ ਵਜੋਂ।', "ਪੁਰਾਣਾ ਮਾਡਲ ਰੰਗ ਨੂੰ ਇੱਕ ਸਪੇਸ ਵਿੱਚ ਅਤੇ ਹਲਕੇਪਨ ਨੂੰ ਦੂਜੇ ਵਿੱਚ ਅਨੁਕੂਲ ਕਰਦਾ ਸੀ, ਅਤੇ ਕੁਝ ਸੰਤ੍ਰਿਪਤ ਰੰਗਾਂ ਲਈ — ਮਸ਼ਹੂਰ ਤੌਰ 'ਤੇ ਕੁਝ ਨੀਲੇ — ਇਹ ਅਸੰਭਵ, ਇੱਥੋਂ ਤੱਕ ਕਿ ਨਕਾਰਾਤਮਕ, ਨਤੀਜੇ ਵਾਪਸ ਕਰ ਸਕਦਾ ਸੀ।", 'CAM16 ਦੋਵੇਂ ਅਨੁਕੂਲਨ ਇੱਕ ਸਪੇਸ ਵਿੱਚ ਕਰਦਾ ਹੈ, ਜੋ ਸਰਲ ਹੈ, ਅਤੇ ਟੁੱਟਣ ਖਤਮ ਹੋ ਜਾਂਦੇ ਹਨ।', "ਦ੍ਰਿਸ਼ਟੀ ਡਾਟੇ 'ਤੇ, ਇਹ ਦਿੱਖ ਦੀ ਭਵਿੱਖਬਾਣੀ ਆਪਣੇ ਪੂਰਵਜ ਜਿੰਨੀ ਚੰਗੀ, ਜਾਂ ਬਿਹਤਰ, ਕਰਦਾ ਹੈ।", 'ਪੈਕੇਜ ਤਿੰਨ ਸਾਧਨ ਦਿੰਦਾ ਹੈ: ਮਾਡਲ ਆਪ; CAT16, ਇਸ ਦਾ ਰੰਗ ਅਨੁਕੂਲਨ ਰੂਪਾਂਤਰ, CAT02 ਦੀ ਥਾਂ; ਅਤੇ CAM16-UCS, ਇਸ ਦੇ ਸਹਿ-ਸਬੰਧਾਂ ਤੋਂ ਬਣਿਆ ਇੱਕ ਇਕਸਾਰ ਸਪੇਸ, ਰੰਗ ਅੰਤਰ ਮਾਪਣ ਲਈ।', 'ਉਹ ਰੂਪਾਂਤਰ ਉਹੀ ਹੈ ਜੋ ਆਧੁਨਿਕ ਰੰਗ ਪ੍ਰਬੰਧਨ ਵੱਖ-ਵੱਖ ਸਫ਼ੈਦਾਂ ਵਿਚਕਾਰ ਰੰਗਾਂ ਨੂੰ ਇਮਾਨਦਾਰੀ ਨਾਲ ਲਿਜਾਣ ਲਈ ਵਰਤਦਾ ਹੈ।'], ['CIE ਨੇ ਮਾਡਲ ਨੂੰ CIECAM16 ਵਜੋਂ ਅਪਣਾਇਆ, CIE 248 ਵਿੱਚ, 2022 ਵਿੱਚ — ਰੰਗ ਪ੍ਰਬੰਧਨ ਪ੍ਰਣਾਲੀਆਂ ਲਈ ਇਸ ਦਾ ਮੌਜੂਦਾ ਰੰਗ ਦਿੱਖ ਮਾਡਲ।', "ਅਤੇ ਇਹ ਪਹਿਲਾਂ ਹੀ ਤੁਹਾਡੀ ਜੇਬ ਵਿੱਚ ਹੈ: Google ਦਾ HCT ਸਿਸਟਮ, Android 'ਤੇ Material You ਦੇ ਪਿੱਛੇ, CAM16 'ਤੇ ਬਣਿਆ ਹੈ।", 'HCT ਆਪਣਾ ਰੰਗ ਅਤੇ ਕ੍ਰੋਮਾ CAM16 ਤੋਂ ਲੈਂਦਾ ਹੈ, ਅਤੇ ਆਪਣਾ ਟੋਨ CIELAB ਦੇ L ਸਟਾਰ ਤੋਂ।', 'ਇਸ ਲਈ ਜਦੋਂ ਇੱਕ Android ਫ਼ੋਨ ਇੱਕ ਵਾਲਪੇਪਰ ਰੰਗ ਤੋਂ ਪੂਰੀ ਇੰਟਰਫੇਸ ਪੈਲੇਟ ਬਣਾਉਂਦਾ ਹੈ, ਤਾਂ ਚੋਣ ਦਿੱਖ ਮਾਡਲਿੰਗ ਕਰ ਰਹੀ ਹੁੰਦੀ ਹੈ।', 'ਪਿਛਲਾ ਐਪੀਸੋਡ, IPT, ਮੰਨਦਾ ਸੀ ਕਿ ਅਨੁਕੂਲਨ ਇਸ ਦੇ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਸੰਭਾਲਿਆ ਗਿਆ ਸੀ; CAM16 ਉਲਟ ਸ਼ਰਤ ਹੈ — ਕਮਰਾ ਰੰਗ ਦਾ ਹਿੱਸਾ ਹੈ।', 'ਅੱਗੇ, ਐਟਲਸ ਕੰਮਕਾਜੀ ਸਪੇਸਾਂ ਵੱਲ ਵਾਪਸ ਮੁੜਦਾ ਹੈ, Adobe RGB ਨਾਲ ਸ਼ੁਰੂ ਕਰਕੇ।']]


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
        with open(os.path.join(SUBS, f"cam16.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "cam16.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Same Patch, Two Rooms', 2: 'The Model Takes the Room', 3: 'One Space, No Breakdowns', 4: 'Adopted, and in Your Phone'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is CAM16? ({NAMES[lang]})",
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
