"""Subtitles for the SDR in Unreal Engine episode — What is SDR in Unreal Engine?

Created Dec 30, 2026, with the episode (Ep166 of the 172-episode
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

Outputs: subtitles/unreal-engine-sdr.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/unreal-engine-sdr.en.studio.srt (English, pre-shifted by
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


# SDR in Unreal Engine (Ep166) subtitle translations — sentence-aligned
# to the English beats (5/5/5/6). Machine drafts for owner review.
FR = [["En février deux mille dix-sept, Unreal Engine quatre point un cinq a changé l'apparence de tous les jeux Unreal à venir, avec un seul réglage par défaut.", "L'ancien mappeur de tons du moteur — une courbe simple d'une époque antérieure — a été remplacé par un mappeur de tons filmique aligné sur Aces, activé pour chaque projet.", "Les notes de version d'Epic décrivent le trajet suivi par l'image : une modification de l'aspect, un rendu de référence et une étape de sortie — la chaîne Aces, fonctionnant en temps réel — avec des routes préparées pour les écrans HDR à mille et deux mille nits.", "Du jour au lendemain, le graphisme temps réel a adopté le rendu de l'industrie du cinéma : des hautes lumières qui s'atténuent en douceur au lieu d'être écrêtées, une image qui semble filmée plutôt que calculée.", "Les projets pouvaient réactiver l'ancien comportement avec un seul réglage de console, et presque personne ne l'a fait."], ["À l'intérieur du moteur, la règle est celle sur laquelle repose tout cet appendice : le moteur de rendu travaille en HDR linéaire, et le mappeur de tons est une vue, pas une destination.", "Une scène Unreal contient des plages réelles — un intérieur éclairé à la lampe et une rue ensoleillée dans la même image, des surfaces émissives bien plus brillantes que un — et rien de tout cela n'est écrêté par le moteur de rendu.", "La courbe filmique est appliquée à la fin, au moment de la présentation de l'image, aux côtés des contrôles d'étalonnage du post-traitement : exposition, balance des blancs, lift et gain, tous agissant autour de la courbe.", "Ouvrez d'un stop, et deux fois plus de lumière atteint la courbe.", "Les textures suivent la discipline : les textures de couleur sont créées en sRGB et converties en linéaire à l'entrée ; les textures de données sont marquées comme données et laissées intactes."], ["Unreal cinq a fait de la signification de ses nombres un réglage de projet : l'espace de couleur de travail.", "Le réglage par défaut est le sRGB linéaire — les primaires Rec. 709 sans aucun encodage — ce qui convient aux jeux terminés à l'intérieur du moteur.", "Mais une production qui partage ses ressources avec une chaîne de cinéma peut régler l'espace de travail sur ACEScg à la place : l'espace plus large dans lequel les rendus de film sont composés, de sorte que textures, éclairage et rendu parlent le même espace que les outils du studio.", "Lorsqu'une configuration partagée unique doit porter cet accord, l'idée de configuration attend à la fin de cet appendice, dans OpenColorIO.", "Le réglage tient en une ligne de dialogue, et il est porteur : matériaux, éclairage et étalonnage le supposent — changez-le en cours de projet, et la signification de chaque ressource change avec lui, alors les productions le choisissent avant la première texture peinte, et n'y touchent plus."], ['Cet épisode est la moitié SDR de la paire ; il se termine donc là où le joueur est assis : devant un écran ordinaire.', "L'étalonnage de post-traitement qui entoure la courbe — exposition, balance des blancs, lift et gain — est la façon dont une équipe règle cette présentation : la même scène non écrêtée, un peu plus sombre pour une pièce sombre, un peu plus claire pour une pièce claire, resserrée pour la diffusion.", 'Rien dans la scène ne change quand la présentation change.', 'Le monde reste linéaire et non écrêté ; seul son rendu pour cet écran est choisi — et choisi à nouveau pour le suivant.', "C'était la promesse des notes de quatre point un cinq : la voie filmique est arrivée avec des sorties pour des écrans plus brillants.", "Ensuite : Qu'est-ce que le HDR dans Unreal Engine ?"]]

ES = [['En febrero de dos mil diecisiete, Unreal Engine cuatro punto uno cinco cambió el aspecto de todos los juegos de Unreal en adelante, con un solo ajuste predeterminado.', 'El antiguo mapeador de tonos del motor — una curva sencilla de una época anterior — fue reemplazado por un mapeador de tonos fílmico ajustado a Aces, activado en todos los proyectos.', 'Las notas de la versión de Epic describen el camino que recorría cada imagen: una modificación del aspecto, un renderizado de referencia y una etapa de salida — la cadena de Aces, funcionando en tiempo real — con rutas preparadas para pantallas HDR de mil y dos mil nits.', 'De la noche a la mañana, los gráficos en tiempo real adoptaron el renderizado de la industria del cine: las altas luces se atenúan suavemente en lugar de recortarse, una imagen que parece filmada y no calculada.', 'Los proyectos podían volver al comportamiento antiguo con un solo ajuste de consola, y casi nadie lo hizo.'], ['Dentro del motor, la regla es la misma sobre la que funciona todo este apéndice: el renderizador trabaja en HDR lineal, y el mapeador de tonos es una vista, no un destino.', 'Una escena de Unreal contiene rangos amplios: un interior iluminado con lámparas y una calle soleada en la misma imagen, superficies emisivas mucho más brillantes que uno, y nada de eso lo recorta el renderizador.', 'La curva fílmica se aplica al final, cuando la imagen se presenta, junto a los controles de etalonaje del posprocesado: exposición, balance de blancos, lift y gain, todos operando alrededor de la curva.', 'Abre un paso, y el doble de luz llega a la curva.', 'Las texturas siguen la disciplina: las texturas de color se crean en sRGB y se convierten a lineal al entrar; las texturas de datos se marcan como datos y se dejan intactas.'], ['Unreal cinco convirtió el significado de sus números en un ajuste de proyecto: el espacio de color de trabajo.', 'El predeterminado es sRGB lineal — los primarios Rec. 709 sin codificación — adecuado para juegos terminados dentro del motor.', 'Pero una producción que comparte recursos con una cadena de cine puede ajustar el espacio de trabajo a ACEScg: el espacio más amplio en el que se componen los renders de cine, de modo que texturas, iluminación y renderizado hablan el mismo espacio que las herramientas del estudio.', 'Cuando una sola configuración compartida debe sostener ese acuerdo, la idea de la configuración espera al final de este apéndice, en OpenColorIO.', 'El ajuste es una sola línea de diálogo, y es estructural: los materiales, la iluminación y el etalonaje lo suponen; cámbialo a mitad de proyecto y el significado de cada recurso cambia con él, por lo que las producciones lo eligen antes de pintar la primera textura y lo dejan en paz.'], ['Este episodio es la mitad SDR de la pareja, así que termina donde se sienta el jugador: frente a una pantalla ordinaria.', 'El etalonaje de posprocesado que rodea la curva — exposición, balance de blancos, lift y gain — es como un equipo ajusta esa presentación: la misma escena sin recortar, un poco más oscura para una habitación oscura, un poco más brillante para una luminosa, ajustada para emisión.', 'Nada en la escena cambia cuando cambia la presentación.', 'El mundo permanece lineal y sin recortar; solo se elige su renderizado para esta pantalla, y se elige de nuevo para la siguiente.', 'Esa fue la promesa de las notas de cuatro punto uno cinco: el camino fílmico llegó con salidas para pantallas más brillantes.', 'A continuación: ¿Qué es HDR en Unreal Engine?']]

IT = [["Nel febbraio duemiladiciassette, Unreal Engine quattro punto uno cinque ha cambiato l'aspetto di ogni gioco Unreal a venire, con una sola impostazione predefinita.", "Il vecchio tone mapper del motore — una curva semplice di un'epoca precedente — è stato sostituito da un tone mapper filmico allineato ad Aces, attivo in ogni progetto.", "Le note di rilascio di Epic descrivono il percorso che l'immagine compiva: una modifica dell'aspetto, un rendering di riferimento e una fase di uscita — la catena Aces, in esecuzione in tempo reale — con percorsi preparati per display HDR da mille e duemila nit.", "Da un giorno all'altro, la grafica in tempo reale ha adottato il rendering dell'industria cinematografica: le alte luci sfumano dolcemente invece di essere tagliate, un'immagine che sembra girata e non calcolata.", 'I progetti potevano ripristinare il vecchio comportamento con una sola impostazione da console, e quasi nessuno lo ha fatto.'], ["All'interno del motore, la regola è quella su cui si regge l'intera appendice: il renderer lavora in HDR lineare, e il tone mapper è una vista, non una destinazione.", 'Una scena Unreal contiene intervalli reali: un interno illuminato da lampade e una strada assolata nella stessa inquadratura, superfici emissive molto più luminose di uno, e il renderer non taglia nulla di tutto questo.', "La curva filmica viene applicata alla fine, quando l'immagine viene presentata, accanto ai controlli di correzione del post-processing: esposizione, bilanciamento del bianco, lift e gain, tutti operanti intorno alla curva.", 'Apri di uno stop, e il doppio della luce raggiunge la curva.', "Le texture seguono la disciplina: le texture di colore sono create in sRGB e convertite in lineare all'ingresso; le texture di dati sono contrassegnate come dati e lasciate intatte."], ["Unreal cinque ha reso il significato dei suoi numeri un'impostazione di progetto: lo spazio colore di lavoro.", "L'impostazione predefinita è l'sRGB lineare — i primari Rec. 709 senza codifica — adatto ai giochi completati all'interno del motore.", 'Ma una produzione che condivide risorse con una pipeline cinematografica può impostare lo spazio di lavoro su ACEScg: lo spazio più ampio in cui vengono composti i render cinematografici, così texture, illuminazione e rendering parlano lo stesso spazio degli strumenti dello studio.', "Quando un'unica configurazione condivisa deve reggere quell'accordo, l'idea della configurazione attende alla fine di questa appendice, in OpenColorIO.", "L'impostazione è una sola riga di dialogo, ed è portante: materiali, illuminazione e correzione la presuppongono; cambiala a metà progetto e il significato di ogni risorsa cambia con essa, perciò le produzioni la scelgono prima che la prima texture sia dipinta, e poi la lasciano stare."], ['Questo episodio è la metà SDR della coppia, quindi si chiude dove siede il giocatore: davanti a uno schermo ordinario.', "La correzione di post-processing intorno alla curva — esposizione, bilanciamento del bianco, lift e gain — è il modo in cui un team regola quella presentazione: la stessa scena non tagliata, un po' più scura per una stanza buia, un po' più luminosa per una luminosa, stretta per la trasmissione.", 'Nulla nella scena cambia quando cambia la presentazione.', 'Il mondo resta lineare e non tagliato; viene scelto solo il suo rendering per questo schermo, e scelto di nuovo per il prossimo.', 'Era la promessa delle note della quattro punto uno cinque: il percorso filmico arrivava con uscite per display più luminosi.', "A seguire: Che cos'è l'HDR in Unreal Engine?"]]

PT_BR = [['Em fevereiro de dois mil e dezessete, o Unreal Engine quatro ponto um cinco mudou a aparência de todos os jogos Unreal dali em diante, com um único padrão.', 'O antigo mapeador de tons do motor — uma curva simples de uma era anterior — foi substituído por um mapeador de tons fílmico alinhado ao Aces, ativado em todos os projetos.', 'As notas de lançamento da Epic descrevem o caminho que cada quadro percorria: uma modificação de aparência, uma renderização de referência e um estágio de saída — a cadeia Aces, rodando em tempo real — com rotas preparadas para telas HDR de mil e dois mil nits.', 'Da noite para o dia, os gráficos em tempo real adotaram a renderização da indústria do cinema: os realces rolam suavemente em vez de cortar, uma imagem que parece filmada, não calculada.', 'Os projetos podiam voltar ao comportamento antigo com um único ajuste de console, e quase ninguém voltou.'], ['Dentro do motor, a regra é aquela sobre a qual todo este apêndice funciona: o renderizador trabalha em HDR linear, e o mapeador de tons é uma vista, não um destino.', 'Uma cena do Unreal guarda faixas reais — um interior iluminado por lâmpadas e uma rua ensolarada no mesmo quadro, superfícies emissivas muito mais brilhantes que um — e nada disso é cortado pelo renderizador.', 'A curva fílmica é aplicada no fim, quando o quadro é apresentado, ao lado dos controles de gradação do pós-processamento: exposição, balanço de branco, lift e gain, todos operando ao redor da curva.', 'Abra um stop, e o dobro de luz chega à curva.', 'As texturas seguem a disciplina: texturas de cor são criadas em sRGB e convertidas para linear na entrada; texturas de dados são marcadas como dados e deixadas em paz.'], ['O Unreal cinco transformou o significado dos seus números em um ajuste de projeto: o espaço de cor de trabalho.', 'O padrão é o sRGB linear — os primários Rec. 709 sem codificação — adequado para jogos terminados dentro do motor.', 'Mas uma produção que compartilha assets com um pipeline de cinema pode ajustar o espaço de trabalho para ACEScg: o espaço mais amplo em que os renders de cinema são compostos, de modo que texturas, iluminação e renderização falem o mesmo espaço que as ferramentas do estúdio.', 'Quando uma única configuração compartilhada precisa sustentar esse acordo, a ideia da configuração espera no fim deste apêndice, no OpenColorIO.', 'O ajuste é uma única linha de diálogo, e é estrutural: materiais, iluminação e gradação o pressupõem; mude-o no meio do projeto e o significado de cada asset muda junto, por isso as produções o escolhem antes de a primeira textura ser pintada, e depois o deixam em paz.'], ['Este episódio é a metade SDR da dupla, então termina onde o jogador se senta: diante de uma tela comum.', 'A gradação de pós-processamento ao redor da curva — exposição, balanço de branco, lift e gain — é como uma equipe ajusta essa apresentação: a mesma cena sem cortes, um pouco mais escura para um quarto escuro, um pouco mais brilhante para um claro, ajustada para transmissão.', 'Nada na cena muda quando a apresentação muda.', 'O mundo permanece linear e sem cortes; só a sua renderização para esta tela é escolhida — e escolhida de novo para a próxima.', 'Essa foi a promessa das notas do quatro ponto um cinco: o caminho fílmico veio com saídas para telas mais brilhantes.', 'A seguir: O que é HDR no Unreal Engine?']]

PT_PT = [['Em fevereiro de dois mil e dezassete, o Unreal Engine quatro ponto um cinco mudou o aspeto de todos os jogos Unreal daí em diante, com uma só predefinição.', 'O antigo mapeador de tons do motor — uma curva simples de uma era anterior — foi substituído por um mapeador de tons fílmico alinhado com o Aces, ativado em todos os projetos.', 'As notas de lançamento da Epic descrevem o caminho que cada fotograma percorria: uma modificação do aspeto, uma renderização de referência e uma fase de saída — a cadeia Aces, a funcionar em tempo real — com rotas preparadas para ecrãs HDR de mil e dois mil nits.', 'De um dia para o outro, os gráficos em tempo real adotaram a renderização da indústria do cinema: as altas luzes atenuam-se suavemente em vez de serem cortadas, uma imagem que parece filmada e não calculada.', 'Os projetos podiam repor o comportamento antigo com um só ajuste de consola, e quase ninguém o fez.'], ['Dentro do motor, a regra é aquela sobre a qual funciona todo este apêndice: o renderizador trabalha em HDR linear, e o mapeador de tons é uma vista, não um destino.', 'Uma cena do Unreal guarda intervalos reais — um interior iluminado por candeeiros e uma rua soalheira no mesmo fotograma, superfícies emissivas muito mais brilhantes do que um — e nada disto é cortado pelo renderizador.', 'A curva fílmica é aplicada no fim, quando o fotograma é apresentado, ao lado dos controlos de gradação do pós-processamento: exposição, balanço de brancos, lift e gain, todos a operar em redor da curva.', 'Abra-se um stop, e o dobro da luz chega à curva.', 'As texturas seguem a disciplina: as texturas de cor são criadas em sRGB e convertidas para linear à entrada; as texturas de dados são marcadas como dados e deixadas intactas.'], ['O Unreal cinco fez do significado dos seus números uma definição de projeto: o espaço de cor de trabalho.', 'A predefinição é o sRGB linear — os primários Rec. 709 sem codificação — adequado a jogos terminados dentro do motor.', 'Mas uma produção que partilha ficheiros com uma cadeia de cinema pode definir o espaço de trabalho como ACEScg: o espaço mais amplo em que os renders de cinema são compostos, de modo a que texturas, iluminação e renderização falem o mesmo espaço que as ferramentas do estúdio.', 'Quando uma única configuração partilhada tem de sustentar esse acordo, a ideia da configuração espera no fim deste apêndice, no OpenColorIO.', 'A definição é uma só linha de diálogo, e é estrutural: materiais, iluminação e gradação pressupõem-na; se for alterada a meio do projeto, o significado de cada ficheiro muda com ela, pelo que as produções a escolhem antes de a primeira textura ser pintada, e depois não lhe tocam.'], ['Este episódio é a metade SDR da dupla, pelo que termina onde o jogador está sentado: diante de um ecrã comum.', 'A gradação de pós-processamento em redor da curva — exposição, balanço de brancos, lift e gain — é a forma como uma equipa afina essa apresentação: a mesma cena sem cortes, um pouco mais escura para uma sala escura, um pouco mais brilhante para uma sala clara, ajustada para emissão.', 'Nada na cena muda quando a apresentação muda.', 'O mundo mantém-se linear e sem cortes; apenas a sua renderização para este ecrã é escolhida — e escolhida de novo para o seguinte.', 'Foi essa a promessa das notas do quatro ponto um cinco: o caminho fílmico trazia saídas para ecrãs mais brilhantes.', 'A seguir: O que é o HDR no Unreal Engine?']]

ZH = [['二零一七年二月，Unreal Engine 4.15 只用一个默认设置，就改变了此后每一款 Unreal 游戏的样子。', '引擎旧的色调映射器——一条来自更早时代的简单曲线——被一个与 Aces 对齐的电影感色调映射器取代，并在每个项目中默认开启。', 'Epic 的发布说明描述了每一帧此后要走的完整路径：经过外观修改、参考渲染和输出阶段——实时运行的 Aces 管线——并为一千尼特和两千尼特的 HDR 显示器预备了通道。', '一夜之间，实时图形采用了电影行业的渲染方式：高光平滑滚降而不是被剪掉，画面看起来像是拍摄出来的，而不是计算出来的。', '项目可以用一个控制台设置切回旧的行为，而几乎没有人这样做。'], ['在引擎内部，规则就是整个附录所依据的那一条：渲染器在线性 HDR 中工作，色调映射器是一个视图，而不是终点。', '一个 Unreal 场景容纳着真实的范围——同一帧里既有灯光照亮的室内，也有阳光照亮的街道，还有远比一更亮的自发光表面——而渲染器不会剪掉其中任何一部分。', '电影曲线在最后、画面呈现时才被应用，与后期处理中的调色控制并列：曝光、白平衡、lift 和 gain，全部围绕曲线工作。', '开大一档，到达曲线的光就翻倍。', '纹理遵循同样的纪律：颜色纹理以 sRGB 创作，在进入时转换为线性；数据纹理被标记为数据，保持原样。'], ['Unreal 5 把引擎数字的含义变成了一个项目设置：工作色彩空间。', '默认是线性 sRGB——没有编码的 Rec. 709 原色——适合在引擎内部完成的游戏。', '但与电影管线共享资产的制作可以把工作空间改为 ACEScg：电影渲染合成时所在的更宽空间，这样纹理、灯光和渲染就与工作室的其他工具说同一种空间。', '当需要一份共享配置来承载这份约定时，配置这个想法在本附录的终点等着，在 OpenColorIO 里。', '这个设置只是对话框里的一行，却是承重的：材质、灯光和调色都以它为前提；在项目中途改变它，每个资产的含义都会随之改变，所以制作方会在第一张纹理绘制之前选定它，然后不再动它。'], ['这一集是这一对中的 SDR 一半，所以它在玩家坐着的地方结束：一块普通的屏幕前。', '曲线周围的后期调色——曝光、白平衡、lift 和 gain——是团队调整这种呈现的方式：同一份未剪掉的场景，为昏暗的房间稍暗一些，为明亮的房间稍亮一些，为广播收紧一些。', '呈现改变时，场景本身没有任何改变。', '世界保持线性和未剪裁；被选择的只是它针对这块屏幕的渲染，而且可以为下一块屏幕重新选择。', '这正是 4.15 说明中的承诺：电影路径从一开始就带着通往更亮显示器的出口。', '下一集：Unreal Engine 中的 HDR 是什么？']]

PA = [['ਫਰਵਰੀ ਦੋ ਹਜ਼ਾਰ ਸਤਾਰਾਂ ਵਿੱਚ, Unreal Engine ਚਾਰ ਪੁਆਇੰਟ ਇੱਕ ਪੰਜ ਨੇ ਸਿਰਫ਼ ਇੱਕ ਡਿਫਾਲਟ ਨਾਲ ਹਰ Unreal ਗੇਮ ਦੀ ਦਿੱਖ ਬਦਲ ਦਿੱਤੀ।', 'ਇੰਜਣ ਦਾ ਪੁਰਾਣਾ ਟੋਨ ਮੈਪਰ — ਪਹਿਲੇ ਜ਼ਮਾਨੇ ਦੀ ਇੱਕ ਸਾਦੀ ਕਰਵ — ਇੱਕ ਫ਼ਿਲਮੀ ਟੋਨ ਮੈਪਰ ਨਾਲ ਬਦਲ ਦਿੱਤਾ ਗਿਆ ਜੋ Aces ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਸੀ, ਅਤੇ ਹਰ ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਚਾਲੂ ਸੀ।', 'Epic ਦੇ ਰਿਲੀਜ਼ ਨੋਟਸ ਉਹ ਪੂਰਾ ਰਸਤਾ ਦੱਸਦੇ ਹਨ ਜੋ ਹਰ ਫਰੇਮ ਹੁਣ ਤੈਅ ਕਰਦਾ ਸੀ: ਇੱਕ ਲੁੱਕ ਸੋਧ, ਇੱਕ ਰੈਫਰੈਂਸ ਰੈਂਡਰਿੰਗ ਅਤੇ ਇੱਕ ਆਉਟਪੁੱਟ ਪੜਾਅ — ਅਸਲ ਸਮੇਂ ਵਿੱਚ ਚੱਲਦੀ Aces ਪਾਈਪਲਾਈਨ — ਨਾਲ ਹੀ ਇੱਕ ਹਜ਼ਾਰ ਅਤੇ ਦੋ ਹਜ਼ਾਰ ਨਿਟਸ ਵਾਲੇ HDR ਡਿਸਪਲੇਅ ਲਈ ਰਸਤੇ ਤਿਆਰ ਸਨ।', 'ਰਾਤੋ-ਰਾਤ, ਰੀਅਲ-ਟਾਈਮ ਗ੍ਰਾਫਿਕਸ ਨੇ ਫ਼ਿਲਮ ਉਦਯੋਗ ਦੀ ਰੈਂਡਰਿੰਗ ਅਪਣਾ ਲਈ: ਹਾਈਲਾਈਟਸ ਕੱਟਣ ਦੀ ਬਜਾਏ ਨਰਮੀ ਨਾਲ ਢਲਦੀਆਂ ਹਨ, ਤਸਵੀਰ ਗਿਣੀ ਹੋਈ ਨਹੀਂ, ਸ਼ੂਟ ਕੀਤੀ ਹੋਈ ਲੱਗਦੀ ਹੈ।', 'ਪ੍ਰੋਜੈਕਟ ਇੱਕ ਕੰਸੋਲ ਸੈਟਿੰਗ ਨਾਲ ਪੁਰਾਣਾ ਵਿਹਾਰ ਵਾਪਸ ਲਿਆ ਸਕਦੇ ਸਨ, ਅਤੇ ਲਗਭਗ ਕਿਸੇ ਨੇ ਨਹੀਂ ਲਿਆਂਦਾ।'], ['ਇੰਜਣ ਦੇ ਅੰਦਰ, ਨਿਯਮ ਉਹੀ ਹੈ ਜਿਸ ਉੱਤੇ ਇਹ ਸਾਰਾ ਅਪੈਂਡਿਕਸ ਚੱਲਦਾ ਹੈ: ਰੈਂਡਰਰ ਲੀਨੀਅਰ HDR ਵਿੱਚ ਕੰਮ ਕਰਦਾ ਹੈ, ਅਤੇ ਟੋਨ ਮੈਪਰ ਇੱਕ ਦ੍ਰਿਸ਼ ਹੈ, ਮੰਜ਼ਿਲ ਨਹੀਂ।', 'ਇੱਕ Unreal ਸੀਨ ਅਸਲ ਰੇਂਜਾਂ ਰੱਖਦਾ ਹੈ — ਇੱਕੋ ਫਰੇਮ ਵਿੱਚ ਲੈਂਪ ਨਾਲ ਰੌਸ਼ਨ ਅੰਦਰੂਨੀ ਹਿੱਸਾ ਅਤੇ ਧੁੱਪ ਵਾਲੀ ਗਲੀ, ਇੱਕ ਤੋਂ ਕਿਤੇ ਚਮਕਦਾਰ ਐਮਿਸਿਵ ਸਤਹਾਂ — ਅਤੇ ਰੈਂਡਰਰ ਇਸ ਵਿੱਚੋਂ ਕੁਝ ਵੀ ਨਹੀਂ ਕੱਟਦਾ।', 'ਫ਼ਿਲਮੀ ਕਰਵ ਅੰਤ ਵਿੱਚ ਲਾਗੂ ਹੁੰਦੀ ਹੈ, ਜਦੋਂ ਫਰੇਮ ਪੇਸ਼ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਪੋਸਟ-ਪ੍ਰੋਸੈਸ ਗਰੇਡਿੰਗ ਕੰਟਰੋਲਾਂ ਦੇ ਨਾਲ: ਐਕਸਪੋਜ਼ਰ, ਵਾਈਟ ਬੈਲੈਂਸ, ਲਿਫਟ ਅਤੇ ਗੇਨ, ਸਾਰੇ ਕਰਵ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਕੰਮ ਕਰਦੇ ਹਨ।', 'ਇੱਕ ਸਟਾਪ ਖੋਲ੍ਹੋ, ਅਤੇ ਕਰਵ ਤੱਕ ਦੁੱਗਣੀ ਰੌਸ਼ਨੀ ਪਹੁੰਚਦੀ ਹੈ।', 'ਟੈਕਸਚਰ ਅਨੁਸ਼ਾਸਨ ਦੀ ਪਾਲਣਾ ਕਰਦੇ ਹਨ: ਰੰਗ ਟੈਕਸਚਰ sRGB ਵਿੱਚ ਬਣਾਏ ਜਾਂਦੇ ਹਨ ਅਤੇ ਅੰਦਰ ਆਉਂਦੇ ਸਮੇਂ ਲੀਨੀਅਰ ਵਿੱਚ ਬਦਲੇ ਜਾਂਦੇ ਹਨ; ਡਾਟਾ ਟੈਕਸਚਰ ਡਾਟਾ ਵਜੋਂ ਨਿਸ਼ਾਨਬੱਧ ਕਰਕੇ ਛੱਡ ਦਿੱਤੇ ਜਾਂਦੇ ਹਨ।'], ['Unreal ਪੰਜ ਨੇ ਆਪਣੇ ਅੰਕਾਂ ਦੇ ਅਰਥ ਨੂੰ ਇੱਕ ਪ੍ਰੋਜੈਕਟ ਸੈਟਿੰਗ ਬਣਾ ਦਿੱਤਾ: ਵਰਕਿੰਗ ਕਲਰ ਸਪੇਸ।', 'ਡਿਫਾਲਟ ਲੀਨੀਅਰ sRGB ਹੈ — ਬਿਨਾਂ ਏਨਕੋਡਿੰਗ ਦੇ Rec. 709 ਪ੍ਰਾਇਮਰੀ — ਜੋ ਇੰਜਣ ਦੇ ਅੰਦਰ ਮੁਕੰਮਲ ਹੋਣ ਵਾਲੀਆਂ ਗੇਮਾਂ ਲਈ ਢੁੱਕਵਾਂ ਹੈ।', "ਪਰ ਜੋ ਪ੍ਰੋਡਕਸ਼ਨ ਫ਼ਿਲਮ ਪਾਈਪਲਾਈਨ ਨਾਲ ਸੰਪਤੀਆਂ ਸਾਂਝੀਆਂ ਕਰਦੀ ਹੈ, ਉਹ ਵਰਕਿੰਗ ਸਪੇਸ ਨੂੰ ACEScg 'ਤੇ ਸੈੱਟ ਕਰ ਸਕਦੀ ਹੈ: ਉਹ ਵਿਸ਼ਾਲ ਸਪੇਸ ਜਿਸ ਵਿੱਚ ਫ਼ਿਲਮ ਰੈਂਡਰ ਕੰਪੋਜ਼ਿਟ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਤਾਂ ਜੋ ਟੈਕਸਚਰ, ਰੌਸ਼ਨੀ ਅਤੇ ਰੈਂਡਰਿੰਗ ਸਟੂਡੀਓ ਦੇ ਸਾਧਨਾਂ ਵਾਲੀ ਇੱਕੋ ਸਪੇਸ ਬੋਲਣ।", 'ਜਿੱਥੇ ਇੱਕ ਸਾਂਝੀ ਕੌਨਫਿਗਰੇਸ਼ਨ ਨੂੰ ਉਹ ਸਮਝੌਤਾ ਚੁੱਕਣਾ ਪਵੇ, ਕੌਨਫਿਗਰੇਸ਼ਨ ਦਾ ਵਿਚਾਰ ਇਸ ਅਪੈਂਡਿਕਸ ਦੇ ਅੰਤ ਵਿੱਚ ਉਡੀਕਦਾ ਹੈ, OpenColorIO ਵਿੱਚ।', 'ਸੈਟਿੰਗ ਇੱਕ ਡਾਇਲਾਗ ਦੀ ਇੱਕ ਲਾਈਨ ਹੈ, ਅਤੇ ਇਹ ਭਾਰ-ਚੁੱਕਣ ਵਾਲੀ ਹੈ: ਸਮੱਗਰੀਆਂ, ਰੌਸ਼ਨੀ ਅਤੇ ਗਰੇਡ ਸਭ ਇਸਨੂੰ ਮੰਨਦੇ ਹਨ — ਇਸਨੂੰ ਪ੍ਰੋਜੈਕਟ ਦੇ ਵਿਚਕਾਰ ਬਦਲੋ, ਅਤੇ ਹਰ ਸੰਪਤੀ ਦਾ ਅਰਥ ਇਸ ਨਾਲ ਬਦਲ ਜਾਂਦਾ ਹੈ, ਇਸ ਲਈ ਪ੍ਰੋਡਕਸ਼ਨ ਇਸਨੂੰ ਪਹਿਲਾ ਟੈਕਸਚਰ ਪੇਂਟ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਚੁਣਦੇ ਹਨ, ਅਤੇ ਫਿਰ ਇਸਨੂੰ ਛੱਡ ਦਿੰਦੇ ਹਨ।'], ['ਇਹ ਐਪੀਸੋਡ ਜੋੜੀ ਦਾ SDR ਅੱਧ ਹੈ, ਇਸ ਲਈ ਇਹ ਉੱਥੇ ਖਤਮ ਹੁੰਦਾ ਹੈ ਜਿੱਥੇ ਖਿਡਾਰੀ ਬੈਠਦਾ ਹੈ: ਇੱਕ ਸਾਧਾਰਨ ਸਕ੍ਰੀਨ ਦੇ ਸਾਹਮਣੇ।', 'ਕਰਵ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਪੋਸਟ-ਪ੍ਰੋਸੈਸ ਗਰੇਡ — ਐਕਸਪੋਜ਼ਰ, ਵਾਈਟ ਬੈਲੈਂਸ, ਲਿਫਟ ਅਤੇ ਗੇਨ — ਉਹ ਤਰੀਕਾ ਹੈ ਜਿਸ ਨਾਲ ਟੀਮ ਉਸ ਪੇਸ਼ਕਾਰੀ ਨੂੰ ਟਿਊਨ ਕਰਦੀ ਹੈ: ਇੱਕੋ ਨਾ-ਕੱਟਿਆ ਸੀਨ, ਮੱਧਮ ਕਮਰੇ ਲਈ ਥੋੜ੍ਹਾ ਗੂੜ੍ਹਾ, ਚਮਕਦਾਰ ਕਮਰੇ ਲਈ ਥੋੜ੍ਹਾ ਚਮਕਦਾਰ, ਪ੍ਰਸਾਰਣ ਲਈ ਕੱਸਿਆ ਹੋਇਆ।', 'ਜਦੋਂ ਪੇਸ਼ਕਾਰੀ ਬਦਲਦੀ ਹੈ ਤਾਂ ਸੀਨ ਵਿੱਚ ਕੁਝ ਨਹੀਂ ਬਦਲਦਾ।', 'ਦੁਨੀਆ ਲੀਨੀਅਰ ਅਤੇ ਨਾ-ਕੱਟੀ ਰਹਿੰਦੀ ਹੈ; ਸਿਰਫ਼ ਇਸ ਸਕ੍ਰੀਨ ਲਈ ਉਸਦੀ ਰੈਂਡਰਿੰਗ ਚੁਣੀ ਜਾਂਦੀ ਹੈ — ਅਤੇ ਅਗਲੀ ਲਈ ਫਿਰ ਚੁਣੀ ਜਾਂਦੀ ਹੈ।', 'ਇਹੀ ਵਾਅਦਾ ਚਾਰ ਪੁਆਇੰਟ ਇੱਕ ਪੰਜ ਨੋਟਸ ਵਿੱਚ ਸੀ: ਫ਼ਿਲਮੀ ਰਸਤਾ ਚਮਕਦਾਰ ਡਿਸਪਲੇਅ ਲਈ ਨਿਕਾਸਾਂ ਨਾਲ ਆਇਆ ਸੀ।', 'ਅਗਲਾ: Unreal Engine ਵਿੱਚ HDR ਕੀ ਹੈ?']]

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
        with open(os.path.join(SUBS, f"unreal-engine-sdr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "unreal-engine-sdr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Day Games Put On a Film Curve', 2: 'The Render Is Not the Picture', 3: 'Choosing the Working Space', 4: 'SDR Is a Presentation'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is SDR in Unreal Engine? ({NAMES[lang]})",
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
