"""Subtitles for the Scene-Referred Color Space episode — What is a Scene-Referred Color Space?

Created Dec 30, 2026, with the episode (Ep160 of the 172-episode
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

Outputs: subtitles/scene-referred-color-space.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/scene-referred-color-space.en.studio.srt (English, pre-shifted by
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


# Scene-Referred Color Space (Ep160) subtitle translations —
# sentence-aligned to the English beats (6/6/6/6). Machine drafts.
FR = [["L'épisode précédent vous a laissé un espace de travail — un foyer déclaré unique où se font les calculs, choisi une fois et porteur de tout l'édifice.", "Cet épisode demande quels nombres méritent d'y vivre et d'y être travaillés.", "La réponse : des nombres référés à la scène, des valeurs proportionnelles à la lumière de la scène elle-même, et non à la luminosité d'un écran.", "Une lampe faible, une fenêtre brillante et le soleil gardent leurs rapports réels, si bien qu'une source mille fois plus brillante reçoit une valeur mille fois plus grande.", 'Ces valeurs sont linéaires, ce qui signifie que doubler la lumière de la scène double exactement le nombre qui la décrit.', 'Et elles sont sans borne, sans plafond fixe, si bien que les plus hautes lumières peuvent monter bien au-dessus de un, tout en restant distinctes les unes des autres.'], ["L'autre sorte de nombre ne décrit pas la scène, mais un écran particulier.", "Les valeurs référées à l'affichage sont bornées, comprimées dans l'intervalle de zéro à un qu'un seul appareil peut réellement montrer.", 'Le spécimen quotidien est la photographie sRGB qui se trouve sur votre téléphone.', "Son aspect est déjà figé, parce que le contraste, la luminosité et un rendu choisi ont tous été décidés au moment de la création du fichier, par quiconque ou quoi que ce soit qui l'a créé.", "Tout ce qui dépasse le plafond n'a nulle part où aller, si bien que les hautes lumières s'écrêtent et s'aplatissent en un blanc unique et identique.", "C'est une bonne façon de livrer une image terminée, et un mauvais endroit pour continuer un travail inachevé."], ["Travaillez plutôt en référé à la scène, et l'arithmétique se comporte comme la lumière elle-même dans le monde réel.", "Allumez une deuxième lampe identique, et chaque valeur qu'elle touche double — ni plus, ni moins.", "L'exposition devient l'opération la plus propre du bâtiment : une seule multiplication qui décale toute la scène d'un coup.", "La composition garde sa marge, parce que les calques peuvent s'additionner au-delà de un sans détruire les hautes lumières qu'ils transportent.", "L'étalonnage garde aussi cette marge, puisqu'une valeur au-dessus de un est une information à dépenser plus tard, et non une erreur à corriger.", 'Le rendu pour un écran particulier se fait alors une seule fois, tout à la fin, à partir de nombres qui décrivent encore la scène.'], ['Vous avez déjà rencontré des espaces référés à la scène dans cette série, peut-être sans jamais les nommer.', "ACEScg, l'espace de travail du cinéma, est référé à la scène, tout comme scRGB, le format en virgule flottante conçu pour la grande plage dynamique.", "Le codage d'archive derrière la famille, ACES2065-1, a été conçu pour conserver la scène elle-même, et non un rendu de celle-ci.", 'Dans OCIO, les espaces de travail portent le rôle scene_linear, la même idée sous une étiquette de configuration.', "Chaque outil de cet appendice garde son travail en référé à la scène, et c'est pourquoi un seul diagramme partagé peut honnêtement les décrire tous.", 'Ensuite, ce diagramme partagé reçoit un épisode à lui tout seul : What is a Color Pipeline?']]

ES = [['El episodio anterior te dejó un espacio de trabajo: un hogar declarado y único donde ocurre la matemática, elegido una vez y estructural.', 'Este episodio pregunta qué clase de números merecen vivir y trabajarse allí.', 'La respuesta son los números referidos a la escena: valores proporcionales a la luz de la escena misma, no al brillo de una pantalla.', 'Una lámpara tenue, una ventana brillante y el sol conservan sus proporciones reales, de modo que una fuente mil veces más brillante gana un valor mil veces mayor.', 'Los valores son lineales, lo que significa que duplicar la luz de la escena duplica exactamente el número que la describe.', 'Y no tienen cota, sin techo fijo, de modo que los brillos más intensos pueden subir muy por encima de uno y seguir siendo distintos entre sí.'], ['La otra clase de número no describe la escena, sino una pantalla en particular.', 'Los valores referidos a la pantalla están acotados, comprimidos en el rango de cero a uno que un solo dispositivo puede mostrar en realidad.', 'El espécimen cotidiano es la fotografía sRGB que está en tu teléfono.', 'Su aspecto ya viene cocido, porque el contraste, el brillo y un renderizado elegido se decidieron todos cuando se creó el archivo, por quienquiera o lo que sea que lo creó.', 'Todo lo que supere el techo no tiene adónde ir, así que los brillos se recortan y se aplanan en un blanco único e idéntico.', 'Es una buena manera de entregar una imagen terminada, y un mal lugar para seguir haciendo trabajo sin terminar.'], ['Trabaja referido a la escena, en cambio, y la aritmética se comporta como la luz misma en el mundo real.', 'Enciende una segunda lámpara idéntica, y cada valor que toca se duplica: ni más ni menos.', 'La exposición se convierte en la operación más limpia del edificio: una sola multiplicación que desplaza toda la escena a la vez.', 'La composición conserva su margen, porque las capas pueden sumarse más allá de uno sin destruir los brillos que transportan.', 'La corrección de color también conserva ese margen, ya que un valor por encima de uno es información para gastar después, no un error que corregir.', 'El renderizado para una pantalla en particular ocurre entonces una sola vez, al final de todo, desde números que todavía describen la escena.'], ['Ya has conocido espacios referidos a la escena en esta serie, quizá sin nombrarlos nunca.', 'ACEScg, el espacio de trabajo del cine, está referido a la escena, y también scRGB, el formato de punto flotante creado para el alto rango dinámico.', 'La codificación de archivo detrás de la familia, ACES2065-1, fue diseñada para guardar la escena misma, no un renderizado de ella.', 'En OCIO, los espacios de trabajo llevan el rol scene_linear, la misma idea con una etiqueta de configuración.', 'Cada herramienta de este apéndice mantiene su trabajo referido a la escena, y por eso un solo diagrama compartido puede describirlas a todas con honestidad.', 'A continuación, ese diagrama compartido recibe un episodio propio: What is a Color Pipeline?']]

IT = [["L'episodio precedente vi ha lasciato uno spazio di lavoro — una casa dichiarata e unica dove avviene la matematica, scelta una volta e portante.", 'Questo episodio chiede quali numeri meritino di viverci e di esservi lavorati.', 'La risposta sono i numeri riferiti alla scena: valori proporzionali alla luce della scena stessa, non alla luminosità di uno schermo.', 'Una lampada fioca, una finestra luminosa e il sole conservano i loro rapporti reali, così una sorgente mille volte più luminosa guadagna un valore mille volte più grande.', 'I valori sono lineari, il che significa che raddoppiare la luce nella scena raddoppia esattamente il numero che la descrive.', 'E sono illimitati, senza un tetto fisso, così le luci più intense possono salire ben oltre uno e restare distinte le une dalle altre.'], ["L'altro tipo di numero non descrive la scena, ma uno schermo in particolare.", "I valori riferiti al display sono limitati, compressi nell'intervallo da zero a uno che un singolo dispositivo può davvero mostrare.", "L'esemplare quotidiano è la fotografia sRGB che sta sul vostro telefono.", 'Il suo aspetto è già fissato, perché contrasto, luminosità e un rendering scelto sono stati tutti decisi quando il file è stato creato, da chiunque o qualunque cosa lo abbia creato.', 'Tutto ciò che supera il tetto non ha dove andare, così le alte luci si tagliano e si appiattiscono in un bianco unico e identico.', "È un buon modo per consegnare un'immagine finita, e un brutto posto per continuare un lavoro non finito."], ["Lavorate riferiti alla scena, invece, e l'aritmetica si comporta come la luce stessa nel mondo reale.", 'Accendete una seconda lampada identica, e ogni valore che tocca raddoppia — né più, né meno.', "L'esposizione diventa l'operazione più pulita dell'edificio: una sola moltiplicazione che sposta l'intera scena in una volta.", 'Il compositing conserva il suo margine, perché i livelli possono sommarsi oltre uno senza distruggere le alte luci che trasportano.', 'Anche la correzione del colore conserva quel margine, poiché un valore sopra uno è informazione da spendere più tardi, non un errore da correggere.', 'Il rendering per uno schermo in particolare avviene allora una sola volta, proprio alla fine, da numeri che descrivono ancora la scena.'], ['Avete già incontrato spazi riferiti alla scena in questa serie, forse senza mai nominarli.', "ACEScg, lo spazio di lavoro del cinema, è riferito alla scena, e lo è anche scRGB, il formato in virgola mobile creato per l'alta gamma dinamica.", 'La codifica di archivio dietro la famiglia, ACES2065-1, è stata progettata per custodire la scena stessa, non un suo rendering.', "In OCIO, gli spazi di lavoro portano il ruolo scene_linear, la stessa idea con un'etichetta di configurazione.", 'Ogni strumento di questa appendice mantiene il suo lavoro riferito alla scena, ed è per questo che un solo diagramma condiviso può descriverli tutti onestamente.', 'Poi, quel diagramma condiviso riceve un episodio tutto suo: What is a Color Pipeline?']]

PT_BR = [['O episódio anterior deixou você com um espaço de trabalho — um lar declarado e único onde a matemática acontece, escolhido uma vez e estrutural.', 'Este episódio pergunta que tipo de números merecem viver e ser trabalhados ali.', 'A resposta são os números referenciados à cena: valores proporcionais à luz da própria cena, não ao brilho de uma tela.', 'Uma lâmpada fraca, uma janela brilhante e o sol mantêm suas proporções reais, de modo que uma fonte mil vezes mais brilhante ganha um valor mil vezes maior.', 'Os valores são lineares, o que significa que dobrar a luz da cena dobra exatamente o número que a descreve.', 'E eles são ilimitados, sem teto fixo, de modo que os brilhos mais intensos podem subir muito acima de um e continuar distintos entre si.'], ['O outro tipo de número não descreve a cena, mas uma tela em particular.', 'Os valores referenciados à exibição são limitados, espremidos no intervalo de zero a um que um único dispositivo consegue realmente mostrar.', 'O espécime cotidiano é a fotografia sRGB que está no seu celular.', 'A aparência dela já vem pronta, porque contraste, brilho e uma renderização escolhida foram todos decididos quando o arquivo foi criado, por quem quer que o tenha criado.', 'Tudo o que passa do teto não tem para onde ir, então os brilhos cortam e achatam em um branco único e idêntico.', 'É um bom jeito de entregar uma imagem terminada, e um mau lugar para continuar fazendo trabalho inacabado.'], ['Trabalhe referenciado à cena, em vez disso, e a aritmética se comporta como a própria luz no mundo real.', 'Acenda uma segunda lâmpada idêntica, e cada valor que ela toca dobra — nem mais, nem menos.', 'A exposição vira a operação mais limpa do prédio: uma única multiplicação que desloca a cena inteira de uma vez.', 'A composição mantém sua margem, porque as camadas podem se somar além de um sem destruir os brilhos que carregam.', 'A gradação também mantém essa margem, já que um valor acima de um é informação para gastar depois, não um erro para corrigir.', 'A renderização para uma tela em particular acontece então uma única vez, bem no final, a partir de números que ainda descrevem a cena.'], ['Você já encontrou espaços referenciados à cena nesta série, talvez sem nunca nomeá-los.', 'O ACEScg, o espaço de trabalho do cinema, é referenciado à cena, e o scRGB também, o formato de ponto flutuante criado para a alta faixa dinâmica.', 'A codificação de arquivo por trás da família, o ACES2065-1, foi projetada para guardar a própria cena, não uma renderização dela.', 'No OCIO, os espaços de trabalho carregam o papel scene_linear, a mesma ideia com um rótulo de configuração.', 'Cada ferramenta deste apêndice mantém seu trabalho referenciado à cena, e é por isso que um único diagrama compartilhado pode descrever todas elas com honestidade.', 'A seguir, esse diagrama compartilhado ganha um episódio só dele: What is a Color Pipeline?']]

PT_PT = [['O episódio anterior deixou-lhe um espaço de trabalho — um lar declarado e único onde a matemática acontece, escolhido uma vez e estrutural.', 'Este episódio pergunta que tipo de números merecem viver e ser trabalhados ali.', 'A resposta são os números referenciados à cena: valores proporcionais à luz da própria cena, e não ao brilho de um ecrã.', 'Uma lâmpada fraca, uma janela brilhante e o sol mantêm as suas proporções reais, de modo que uma fonte mil vezes mais brilhante ganha um valor mil vezes maior.', 'Os valores são lineares, o que significa que duplicar a luz da cena duplica exactamente o número que a descreve.', 'E são ilimitados, sem tecto fixo, de modo que os brilhos mais intensos podem subir muito acima de um e continuar distintos entre si.'], ['O outro tipo de número não descreve a cena, mas um ecrã em particular.', 'Os valores referenciados à visualização são limitados, espremidos no intervalo de zero a um que um único dispositivo consegue efectivamente mostrar.', 'O espécime do quotidiano é a fotografia sRGB que está no seu telemóvel.', 'O seu aspecto já vem fechado, porque o contraste, o brilho e uma renderização escolhida foram todos decididos quando o ficheiro foi criado, por quem quer que o tenha criado.', 'Tudo o que passa do tecto não tem para onde ir, pelo que os brilhos cortam e achatam num branco único e idêntico.', 'É uma boa forma de entregar uma imagem terminada, e um mau sítio para continuar a fazer trabalho por acabar.'], ['Trabalhe referenciado à cena, em vez disso, e a aritmética comporta-se como a própria luz no mundo real.', 'Acenda uma segunda lâmpada idêntica, e cada valor que ela toca duplica — nem mais, nem menos.', 'A exposição torna-se a operação mais limpa do edifício: uma única multiplicação que desloca a cena inteira de uma só vez.', 'A composição mantém a sua margem, porque as camadas podem somar-se para além de um sem destruir os brilhos que transportam.', 'A gradação também mantém essa margem, visto que um valor acima de um é informação para gastar mais tarde, e não um erro para corrigir.', 'A renderização para um ecrã em particular acontece então uma única vez, mesmo no fim, a partir de números que ainda descrevem a cena.'], ['Já encontrou espaços referenciados à cena nesta série, talvez sem nunca os nomear.', 'O ACEScg, o espaço de trabalho do cinema, é referenciado à cena, e o scRGB também, o formato de vírgula flutuante criado para a gama dinâmica elevada.', 'A codificação de arquivo por trás da família, o ACES2065-1, foi concebida para guardar a própria cena, e não uma renderização dela.', 'No OCIO, os espaços de trabalho carregam o papel scene_linear, a mesma ideia com um rótulo de configuração.', 'Cada ferramenta deste apêndice mantém o seu trabalho referenciado à cena, e é por isso que um único diagrama partilhado pode descrevê-las a todas com honestidade.', 'Segue-se um episódio dedicado a esse diagrama partilhado: What is a Color Pipeline?']]

ZH = [['上一集留给你一个工作空间——一个声明好的、数学运算发生的唯一家园，一次选定，全程承重。', '这一集要问的是：什么样的数字才配住在里面、在里面被加工。', '答案是场景参照数字：与场景本身的光成正比的值，而不是与任何屏幕上的亮度成正比。', '一盏暗灯、一扇亮窗和太阳保持着它们真实的比例，所以亮一千倍的光源，得到的数值也大一千倍。', '这些值是线性的，也就是说，场景中的光翻倍，描述它的数字就精确地翻倍。', '而且它们没有上界，没有固定的天花板，所以最亮的高光可以远远跑到一以上，同时彼此依然分得清清楚楚。'], ['另一种数字描述的不是场景，而是某一块特定的屏幕。', '显示参照的值是有界的，被挤进单个设备真正能显示的从零到一的范围里。', '日常的标本就是你手机里的 sRGB 照片。', '它的外观已经烘焙好了，因为对比度、亮度和选定的渲染方式都在文件创建时就已决定，无论创建者是谁、是什么。', '任何比天花板更亮的东西都无处可去，于是高光被剪掉，压平成同一种白色。', '这是交付一张成品图片的好方法，却是继续做未完成工作的坏地方。'], ['改用场景参照来工作，算术就会像现实世界中的光本身那样行事。', '再打开一盏相同的灯，它碰到的每个值都会翻倍——不多也不少。', '曝光成为整栋楼里最干净的操作：一次乘法，一次性移动整个场景。', '合成保留了它的余量，因为图层可以相加超过一，而不毁掉它们携带的高光。', '调色也保留了这份余量，因为高于一的值是留待以后花的信息，而不是需要修正的错误。', '于是，针对某块屏幕的渲染只在最后发生一次，出发点仍是描述场景的数字。'], ['你其实已经在本系列里见过场景参照空间了，也许从未给它们起过名字。', 'ACEScg——电影的工作空间——是场景参照的，scRGB 也是，这个为高动态范围而建的浮点格式同样如此。', '这个家族背后的归档编码 ACES2065-1，设计目的就是保存场景本身，而不是保存它的某个渲染结果。', '在 OCIO 中，工作空间承担 scene_linear 角色，是同一个想法换上了一个配置标签。', '本附录中的每件工具都让自己的工作保持场景参照，这就是为什么一张共享图能诚实地描述它们全部。', '接下来，那张共享图将拥有自己的一集：什么是色彩管线？']]

PA = [['ਪਿਛਲੇ ਐਪੀਸੋਡ ਨੇ ਤੁਹਾਨੂੰ ਇੱਕ ਵਰਕਿੰਗ ਸਪੇਸ ਦਿੱਤੀ — ਇੱਕ ਐਲਾਨਿਆ ਹੋਇਆ ਇੱਕੋ-ਇੱਕ ਘਰ ਜਿੱਥੇ ਗਣਿਤ ਹੁੰਦਾ ਹੈ, ਇੱਕ ਵਾਰ ਚੁਣਿਆ ਅਤੇ ਭਾਰ ਚੁੱਕਣ ਵਾਲਾ।', 'ਇਹ ਐਪੀਸੋਡ ਪੁੱਛਦਾ ਹੈ ਕਿ ਕਿਸ ਕਿਸਮ ਦੇ ਨੰਬਰ ਉੱਥੇ ਰਹਿਣ ਅਤੇ ਉੱਥੇ ਕੰਮ ਹੋਣ ਦੇ ਹੱਕਦਾਰ ਹਨ।', 'ਜਵਾਬ ਹੈ ਸੀਨ-ਰੈਫਰਡ ਨੰਬਰ: ਮੁੱਲ ਜੋ ਸੀਨ ਦੀ ਆਪਣੀ ਰੋਸ਼ਨੀ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਹਨ, ਕਿਸੇ ਸਕ੍ਰੀਨ ਦੀ ਚਮਕ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਨਹੀਂ।', 'ਇੱਕ ਮੱਧਮ ਲੈਂਪ, ਇੱਕ ਚਮਕਦਾਰ ਖਿੜਕੀ ਅਤੇ ਸੂਰਜ ਆਪਣੇ ਅਸਲ ਅਨੁਪਾਤ ਬਣਾਈ ਰੱਖਦੇ ਹਨ, ਇਸ ਲਈ ਹਜ਼ਾਰ ਗੁਣਾ ਚਮਕਦਾਰ ਸਰੋਤ ਹਜ਼ਾਰ ਗੁਣਾ ਵੱਡਾ ਮੁੱਲ ਕਮਾਉਂਦਾ ਹੈ।', 'ਮੁੱਲ ਲੀਨੀਅਰ ਹਨ, ਜਿਸ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਸੀਨ ਵਿੱਚ ਰੋਸ਼ਨੀ ਦੁੱਗਣੀ ਕਰਨ ਨਾਲ ਉਸ ਨੂੰ ਦਰਸਾਉਣ ਵਾਲਾ ਨੰਬਰ ਬਿਲਕੁਲ ਦੁੱਗਣਾ ਹੋ ਜਾਂਦਾ ਹੈ।', 'ਅਤੇ ਇਹ ਬਿਨਾਂ ਕਿਸੇ ਹੱਦ ਦੇ ਹਨ, ਬਿਨਾਂ ਕਿਸੇ ਸਥਿਰ ਛੱਤ ਦੇ, ਇਸ ਲਈ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਹਾਈਲਾਈਟਸ ਇੱਕ ਤੋਂ ਕਿਤੇ ਉੱਪਰ ਜਾ ਸਕਦੀਆਂ ਹਨ ਅਤੇ ਇੱਕ ਦੂਜੇ ਤੋਂ ਵੱਖਰੀਆਂ ਰਹਿ ਸਕਦੀਆਂ ਹਨ।'], ['ਦੂਜੀ ਕਿਸਮ ਦਾ ਨੰਬਰ ਸੀਨ ਨੂੰ ਨਹੀਂ, ਇੱਕ ਖਾਸ ਸਕ੍ਰੀਨ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ।', 'ਡਿਸਪਲੇ-ਰੈਫਰਡ ਮੁੱਲ ਸੀਮਿਤ ਹਨ, ਜ਼ੀਰੋ ਤੋਂ ਇੱਕ ਦੀ ਉਸ ਰੇਂਜ ਵਿੱਚ ਸੁੰਗੜੇ ਹੋਏ ਜੋ ਇੱਕੋ ਡਿਵਾਈਸ ਅਸਲ ਵਿੱਚ ਦਿਖਾ ਸਕਦਾ ਹੈ।', 'ਰੋਜ਼ਾਨਾ ਦਾ ਨਮੂਨਾ ਤੁਹਾਡੇ ਫ਼ੋਨ ਵਿੱਚ ਪਈ sRGB ਫੋਟੋ ਹੈ।', 'ਇਸ ਦੀ ਦਿੱਖ ਪਹਿਲਾਂ ਹੀ ਪੱਕੀ ਹੋਈ ਹੈ, ਕਿਉਂਕਿ ਕੰਟਰਾਸਟ, ਚਮਕ ਅਤੇ ਇੱਕ ਚੁਣੀ ਹੋਈ ਰੈਂਡਰਿੰਗ ਸਭ ਫਾਈਲ ਬਣਨ ਵੇਲੇ ਹੀ ਤੈਅ ਹੋ ਗਏ ਸਨ, ਚਾਹੇ ਇਸ ਨੂੰ ਕਿਸੇ ਨੇ ਵੀ ਬਣਾਇਆ ਹੋਵੇ।', 'ਛੱਤ ਤੋਂ ਚਮਕਦਾਰ ਹਰ ਚੀਜ਼ ਕੋਲ ਜਾਣ ਲਈ ਕੋਈ ਥਾਂ ਨਹੀਂ, ਇਸ ਲਈ ਹਾਈਲਾਈਟਸ ਕੱਟ ਜਾਂਦੀਆਂ ਹਨ ਅਤੇ ਇੱਕੋ ਜਿਹੇ ਚਿੱਟੇ ਵਿੱਚ ਸਮਤਲ ਹੋ ਜਾਂਦੀਆਂ ਹਨ।', 'ਇਹ ਇੱਕ ਮੁਕੰਮਲ ਤਸਵੀਰ ਪਹੁੰਚਾਉਣ ਦਾ ਵਧੀਆ ਤਰੀਕਾ ਹੈ, ਅਤੇ ਅਧੂਰਾ ਕੰਮ ਕਰਦੇ ਰਹਿਣ ਲਈ ਮਾੜੀ ਥਾਂ।'], ['ਇਸ ਦੀ ਬਜਾਏ ਸੀਨ-ਰੈਫਰਡ ਕੰਮ ਕਰੋ, ਅਤੇ ਗਣਿਤ ਅਸਲ ਸੰਸਾਰ ਵਿੱਚ ਰੋਸ਼ਨੀ ਵਾਂਗ ਹੀ ਵਿਹਾਰ ਕਰਦਾ ਹੈ।', 'ਦੂਜਾ ਇੱਕੋ ਜਿਹਾ ਲੈਂਪ ਜਗਾਓ, ਅਤੇ ਜਿਸ ਵੀ ਮੁੱਲ ਨੂੰ ਇਹ ਛੂਹਦਾ ਹੈ ਉਹ ਦੁੱਗਣਾ ਹੋ ਜਾਂਦਾ ਹੈ — ਨਾ ਵੱਧ, ਨਾ ਘੱਟ।', 'ਐਕਸਪੋਜ਼ਰ ਇਮਾਰਤ ਦਾ ਸਭ ਤੋਂ ਸਾਫ਼ ਓਪਰੇਸ਼ਨ ਬਣ ਜਾਂਦਾ ਹੈ: ਇੱਕੋ ਗੁਣਾ ਜੋ ਪੂਰੇ ਸੀਨ ਨੂੰ ਇੱਕੋ ਵਾਰ ਖਿਸਕਾ ਦਿੰਦਾ ਹੈ।', 'ਕੰਪੋਜ਼ਿਟਿੰਗ ਆਪਣੀ ਖਾਲੀ ਥਾਂ ਬਣਾਈ ਰੱਖਦੀ ਹੈ, ਕਿਉਂਕਿ ਪਰਤਾਂ ਇੱਕ ਤੋਂ ਪਾਰ ਜੁੜ ਸਕਦੀਆਂ ਹਨ ਬਿਨਾਂ ਉਹਨਾਂ ਹਾਈਲਾਈਟਸ ਨੂੰ ਨਸ਼ਟ ਕੀਤੇ ਜੋ ਉਹ ਲੈ ਕੇ ਚੱਲਦੀਆਂ ਹਨ।', 'ਗਰੇਡਿੰਗ ਵੀ ਉਹ ਖਾਲੀ ਥਾਂ ਬਣਾਈ ਰੱਖਦੀ ਹੈ, ਕਿਉਂਕਿ ਇੱਕ ਤੋਂ ਉੱਪਰ ਦਾ ਮੁੱਲ ਬਾਅਦ ਵਿੱਚ ਖਰਚਣ ਵਾਲੀ ਜਾਣਕਾਰੀ ਹੈ, ਠੀਕ ਕਰਨ ਵਾਲੀ ਗਲਤੀ ਨਹੀਂ।', 'ਕਿਸੇ ਖਾਸ ਸਕ੍ਰੀਨ ਲਈ ਰੈਂਡਰਿੰਗ ਫਿਰ ਇੱਕੋ ਵਾਰ ਹੁੰਦੀ ਹੈ, ਬਿਲਕੁਲ ਅੰਤ ਵਿੱਚ, ਉਹਨਾਂ ਨੰਬਰਾਂ ਤੋਂ ਜੋ ਅਜੇ ਵੀ ਸੀਨ ਨੂੰ ਦਰਸਾਉਂਦੇ ਹਨ।'], ['ਤੁਸੀਂ ਇਸ ਲੜੀ ਵਿੱਚ ਸੀਨ-ਰੈਫਰਡ ਸਪੇਸਾਂ ਨੂੰ ਪਹਿਲਾਂ ਹੀ ਮਿਲ ਚੁੱਕੇ ਹੋ, ਸ਼ਾਇਦ ਉਹਨਾਂ ਦਾ ਨਾਂ ਕਦੇ ਲਏ ਬਿਨਾਂ।', 'ACEScg, ਸਿਨੇਮਾ ਦੀ ਵਰਕਿੰਗ ਸਪੇਸ, ਸੀਨ-ਰੈਫਰਡ ਹੈ, ਅਤੇ scRGB ਵੀ ਹੈ, ਉੱਚ ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਲਈ ਬਣਿਆ ਫਲੋਟਿੰਗ-ਪੁਆਇੰਟ ਫਾਰਮੈਟ।', 'ਪਰਿਵਾਰ ਦੇ ਪਿੱਛੇ ਦੀ ਆਰਕਾਈਵ ਐਨਕੋਡਿੰਗ, ACES2065-1, ਸੀਨ ਨੂੰ ਆਪਣੇ ਆਪ ਨੂੰ ਸੰਭਾਲਣ ਲਈ ਬਣਾਈ ਗਈ ਸੀ, ਇਸ ਦੀ ਕੋਈ ਰੈਂਡਰਿੰਗ ਨਹੀਂ।', 'OCIO ਵਿੱਚ, ਵਰਕਿੰਗ ਸਪੇਸ scene_linear ਰੋਲ ਚੁੱਕਦੀਆਂ ਹਨ, ਉਹੀ ਵਿਚਾਰ ਇੱਕ ਕੌਂਫਿਗਰੇਸ਼ਨ ਲੇਬਲ ਪਹਿਨੇ ਹੋਏ।', 'ਇਸ ਅੰਤਿਕਾ ਦਾ ਹਰ ਟੂਲ ਆਪਣਾ ਕੰਮ ਸੀਨ-ਰੈਫਰਡ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਇਸੇ ਲਈ ਇੱਕੋ ਸਾਂਝੀ ਤਸਵੀਰ ਉਹਨਾਂ ਸਭਨਾਂ ਨੂੰ ਇਮਾਨਦਾਰੀ ਨਾਲ ਦਰਸਾ ਸਕਦੀ ਹੈ।', 'ਅੱਗੇ, ਉਸ ਸਾਂਝੀ ਤਸਵੀਰ ਨੂੰ ਆਪਣਾ ਐਪੀਸੋਡ ਮਿਲਦਾ ਹੈ: ਕਲਰ ਪਾਈਪਲਾਈਨ ਕੀ ਹੈ?']]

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
        with open(os.path.join(SUBS, f"scene-referred-color-space.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "scene-referred-color-space.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Numbers That Describe the Scene', 2: 'The Other Kind: Display-Referred', 3: 'Why Work Scene-Referred', 4: 'Where You Have Already Met It'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Scene-Referred Color Space? ({NAMES[lang]})",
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
