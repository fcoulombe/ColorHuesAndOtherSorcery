"""Subtitles for the SDR in DaVinci Resolve episode — What is SDR in DaVinci Resolve?

Created Dec 30, 2026, with the episode (Ep162 of the 172-episode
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

Outputs: subtitles/davinci-resolve-sdr.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/davinci-resolve-sdr.en.studio.srt (English, pre-shifted by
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


# SDR in DaVinci Resolve (Ep162) subtitle translations — sentence-aligned
# to the English beats (6/6/6/7). Machine drafts for owner review.
FR = [["Le pipeline de l'épisode précédent — identifier l'entrée, travailler dans un seul espace, rendre pour la sortie — cesse d'être un schéma et devient un programme.", "DaVinci Resolve a commencé comme un système d'étalonnage, et l'étalonnage est l'endroit où la gestion des couleurs cesse d'être une théorie.", "La façon non gérée est un chaos discret : chaque plan reste dans l'encodage de sa propre caméra, l'étalonneur étalonne ce que le moniteur montre, et un écran différent transforme l'étalonnage en rumeur.", 'La réponse de Resolve est de gérer tout le projet depuis une seule page de réglages.', 'Activez Resolve Color Management, et il prend en charge les trois conversions dont tout pipeline géré a besoin.', "L'étalonneur les rencontre sous forme de trois menus — espace de couleur d'entrée, espace de couleur de la timeline, espace de couleur de sortie — et ces trois menus décident de tout."], ["Le menu du milieu compte le plus : l'espace de couleur de la timeline, le seul espace de travail dans lequel tout le film est étalonné, quelles qu'aient été les caméras.", "Son réglage par défaut est l'espace propre à Resolve, introduit en 2020 : DaVinci Wide Gamut, conservé dans son encodage compagnon de type log, DaVinci Intermediate.", 'Le gamut a été construit plus grand que ce que les caméras peuvent capturer, donc les images de toute source y tiennent sans écrêtage.', "L'encodage répartit les valeurs comme les outils d'étalonnage aiment les sentir, en gardant ombres et hautes lumières exploitables sur une large plage.", 'Chaque nœud, chaque roue et chaque courbe travaille dans cet espace, donc une timeline montée à partir de cinq caméras se comporte comme une seule caméra.', "Et parce que les outils connaissent l'espace de couleur, un qualifieur ou une fenêtre se comporte de la même façon sur les images de chaque caméra."], ['Ce qui entre se décide plan par plan.', "Resolve lit les métadonnées de la caméra quand il le peut — ce plan est un encodage log ARRI, celui-là un Sony — et l'étalonneur corrige l'étiquette à la main quand il ne le peut pas.", "Rien n'est converti deux fois, et rien n'est converti en silence : pour chaque plan, l'étalonneur peut voir l'espace dans lequel il est arrivé et celui dans lequel il est étalonné.", "Ces deux faits sont ceux que le flux non géré n'a jamais écrits nulle part.", "Ce qui sort se décide délibérément : l'espace de couleur de sortie nomme le livrable, et pour le travail SDR ce livrable est un écran Rec. 709.", 'Entrée, timeline, sortie : trois réponses déclarées, vérifiées dans cet ordre à chaque configuration de projet.'], ["Le mastering, dans cette pièce, signifie choisir l'écran — et le choisir en dernier.", "L'étalonnage lui-même n'est jamais figé sur un écran : les décisions de l'étalonneur vivent dans l'espace de la timeline, au-dessus de tout livrable.", "Changez le menu de sortie, et Resolve recalcule chaque décision pour le nouvel écran, pendant que l'étalonnage reste exactement ce qu'il était.", 'Un même timeline étalonné peut donc être rendu pour la télévision, pour le web et pour un téléphone, chaque version étant rendue à partir des mêmes décisions.', "Resolve peut aussi parler Aces à la place, ou laisser l'étalonneur le construire comme un sandwich de nœuds — transformée d'entrée, étalonnage, transformée de sortie.", 'Trois façons de le tenir, une seule architecture : identifier la source, travailler dans un seul espace honnête, rendre à la fin.', "Ensuite, la même pièce avec un écran plus lumineux : Qu'est-ce que le HDR dans DaVinci Resolve ?"]]

ES = [['El pipeline del episodio anterior — identificar la entrada, trabajar en un solo espacio, renderizar para la salida — deja de ser un diagrama y se convierte en un programa.', 'DaVinci Resolve empezó como un sistema de etalonaje, y el etalonaje es donde la gestión de color deja de ser una teoría.', 'La manera no gestionada es un caos discreto: cada clip permanece en la codificación de su propia cámara, el colorista etalona lo que el monitor muestra, y una pantalla diferente convierte el etalonaje en un rumor.', 'La respuesta de Resolve es gestionar todo el proyecto desde una sola página de ajustes.', 'Activa Resolve Color Management, y se hace cargo de las tres conversiones que todo pipeline gestionado necesita.', 'El colorista las encuentra como tres menús — espacio de color de entrada, espacio de color de la línea de tiempo, espacio de color de salida — y esos tres menús lo deciden todo.'], ['El menú del medio es el que más importa: el espacio de color de la línea de tiempo, el único espacio de trabajo en el que se etalona toda la película, sean cuales sean las cámaras.', 'Su valor por defecto es el espacio propio de Resolve, introducido en 2020: DaVinci Wide Gamut, guardado en su codificación compañera de tipo log, DaVinci Intermediate.', 'La gama se construyó más grande que lo que las cámaras pueden capturar, así que el material de cualquier fuente cabe dentro sin recorte.', 'La codificación reparte los valores como a las herramientas de etalonaje les gusta sentirlos, manteniendo sombras y luces altas trabajables en un rango amplio.', 'Cada nodo, rueda y curva trabaja en ese espacio, así que una línea de tiempo cortada desde cinco cámaras se comporta como una sola cámara.', 'Y como las herramientas conocen el espacio de color, un calificador o una ventana se comporta igual con el material de cada cámara.'], ['Lo que entra se decide clip a clip.', 'Resolve lee los metadatos de la cámara cuando puede — este clip es una codificación log de ARRI, aquel es una de Sony — y el colorista corrige la etiqueta a mano cuando no puede.', 'Nada se convierte dos veces, y nada se convierte en silencio: para cada clip, el colorista puede ver el espacio en el que llegó y el espacio en el que se está etalonando.', 'Esos dos hechos son los que el flujo no gestionado nunca escribió en ninguna parte.', 'Lo que sale se decide deliberadamente: el espacio de color de salida nombra el entregable, y para el trabajo SDR ese entregable es una pantalla Rec. 709.', 'Entrada, línea de tiempo, salida: tres respuestas declaradas, comprobadas en ese orden en cada configuración de proyecto.'], ['La masterización, en esta sala, significa elegir la pantalla — y elegirla al final.', 'El etalonaje en sí nunca se fija a una pantalla: las decisiones del colorista viven en el espacio de la línea de tiempo, por encima de cualquier entregable.', 'Cambia el menú de salida, y Resolve vuelve a renderizar cada decisión para la nueva pantalla, mientras el etalonaje queda exactamente como estaba.', 'Así, una misma línea de tiempo etalonada puede renderizarse para televisión, para la web y para un teléfono, cada versión renderizada desde las mismas decisiones.', 'Resolve también puede hablar Aces en su lugar, o dejar que el colorista lo construya como un sándwich de nodos — transformada de entrada, etalonaje, transformada de salida.', 'Tres maneras de sostenerlo, una sola arquitectura: identificar la fuente, trabajar en un espacio honesto, renderizar al final.', 'A continuación, la misma sala con una pantalla más brillante: ¿Qué es el HDR en DaVinci Resolve?']]

IT = [["La pipeline dell'episodio precedente — identificare l'ingresso, lavorare in un solo spazio, renderizzare per l'uscita — smette di essere un diagramma e diventa un programma.", 'DaVinci Resolve è nato come sistema di correzione del colore, e la correzione è dove la gestione del colore smette di essere una teoria.', 'Il modo non gestito è un caos discreto: ogni clip resta nella codifica della propria fotocamera, il colorista corregge ciò che il monitor mostra, e uno schermo diverso trasforma la correzione in una voce.', "La risposta di Resolve è gestire l'intero progetto da una sola pagina di impostazioni.", 'Attiva Resolve Color Management, e si fa carico delle tre conversioni di cui ogni pipeline gestita ha bisogno.', 'Il colorista le incontra come tre menu — spazio di colore di ingresso, spazio di colore della timeline, spazio di colore di uscita — e quei tre menu decidono tutto.'], ["Il menu centrale è quello che conta di più: lo spazio di colore della timeline, l'unico spazio di lavoro in cui viene corretto l'intero film, qualunque fossero le fotocamere.", 'Il suo predefinito è lo spazio proprio di Resolve, introdotto nel 2020: DaVinci Wide Gamut, conservato nella sua codifica compagna di tipo log, DaVinci Intermediate.', 'Il gamut è stato costruito più grande di ciò che le fotocamere possono catturare, così il materiale da qualsiasi fonte vi sta dentro senza clipping.', "La codifica distribuisce i valori nel modo in cui gli strumenti di correzione amano sentirli, mantenendo ombre e alte luci lavorabili su un'ampia gamma.", 'Ogni nodo, ruota e curva lavora in quello spazio, così una timeline tagliata da cinque fotocamere si comporta come una sola fotocamera.', 'E poiché gli strumenti conoscono lo spazio di colore, un qualificatore o una finestra si comporta allo stesso modo sul materiale di ogni fotocamera.'], ['Ciò che entra si decide clip per clip.', "Resolve legge i metadati della fotocamera quando può — questa clip è una codifica log ARRI, quella è una Sony — e il colorista corregge l'etichetta a mano quando non può.", 'Nulla viene convertito due volte, e nulla viene convertito in silenzio: per ogni clip, il colorista può vedere lo spazio in cui è arrivata e quello in cui viene corretta.', 'Quei due fatti sono quelli che il flusso non gestito non ha mai scritto da nessuna parte.', 'Ciò che esce si decide deliberatamente: lo spazio di colore di uscita nomina il consegnabile, e per il lavoro SDR quel consegnabile è uno schermo Rec. 709.', "Ingresso, timeline, uscita: tre risposte dichiarate, controllate in quell'ordine a ogni configurazione di progetto."], ['Il mastering, in questa stanza, significa scegliere lo schermo — e sceglierlo per ultimo.', 'La correzione in sé non viene mai fissata su uno schermo: le decisioni del colorista vivono nello spazio della timeline, sopra qualsiasi consegnabile.', "Cambia il menu di uscita, e Resolve renderizza di nuovo ogni decisione per il nuovo schermo, mentre la correzione resta esattamente com'era.", 'Così una stessa timeline corretta può essere renderizzata per la televisione, per il web e per un telefono, ogni versione renderizzata dalle stesse decisioni.', 'Resolve può anche parlare Aces, oppure lasciare che il colorista lo costruisca come un sandwich di nodi — trasformata di ingresso, correzione, trasformata di uscita.', "Tre modi di tenerlo, un'unica architettura: identificare la fonte, lavorare in un solo spazio onesto, renderizzare alla fine.", "Poi, la stessa stanza con uno schermo più luminoso: Che cos'è l'HDR in DaVinci Resolve?"]]

PT_BR = [['O pipeline do episódio anterior — identificar a entrada, trabalhar em um só espaço, renderizar para a saída — deixa de ser um diagrama e vira um programa.', 'O DaVinci Resolve começou como um sistema de correção de cor, e a correção é onde o gerenciamento de cor deixa de ser teoria.', 'O jeito não gerenciado é um caos discreto: cada clipe fica na codificação da sua própria câmera, o colorista corrige o que o monitor mostra, e uma tela diferente transforma a correção em boato.', 'A resposta do Resolve é gerenciar o projeto inteiro a partir de uma única página de configurações.', 'Ligue o Resolve Color Management, e ele assume as três conversões de que todo pipeline gerenciado precisa.', 'O colorista as encontra como três menus — espaço de cor de entrada, espaço de cor da linha do tempo, espaço de cor de saída — e esses três menus decidem tudo.'], ['O menu do meio é o que mais importa: o espaço de cor da linha do tempo, o único espaço de trabalho em que o filme inteiro é corrigido, sejam quais forem as câmeras.', 'Seu padrão é o espaço próprio do Resolve, lançado em 2020: DaVinci Wide Gamut, guardado na sua codificação companheira em estilo log, DaVinci Intermediate.', 'A gama foi construída maior do que as câmeras conseguem capturar, então o material de qualquer fonte cabe dentro dela sem corte.', 'A codificação espalha os valores do jeito que as ferramentas de correção gostam de senti-los, mantendo sombras e altas luzes trabalháveis numa faixa ampla.', 'Cada nó, roda e curva trabalha nesse espaço, então uma linha do tempo cortada de cinco câmeras se comporta como uma câmera só.', 'E como as ferramentas conhecem o espaço de cor, um qualificador ou uma janela se comporta do mesmo jeito no material de cada câmera.'], ['O que entra é decidido clipe a clipe.', 'O Resolve lê os metadados da câmera quando pode — este clipe é uma codificação log da ARRI, aquele é um da Sony — e o colorista corrige a etiqueta à mão quando ele não pode.', 'Nada é convertido duas vezes, e nada é convertido em silêncio: para cada clipe, o colorista consegue ver o espaço em que ele chegou e o espaço em que está sendo corrigido.', 'Esses dois fatos são os que o fluxo não gerenciado nunca escreveu em lugar nenhum.', 'O que sai é decidido de propósito: o espaço de cor de saída nomeia o entregável, e para o trabalho SDR esse entregável é uma tela Rec. 709.', 'Entrada, linha do tempo, saída: três respostas declaradas, conferidas nessa ordem a cada configuração de projeto.'], ['Masterizar, nesta sala, significa escolher a tela — e escolhê-la por último.', 'A correção em si nunca é fixada numa tela: as decisões do colorista vivem no espaço da linha do tempo, acima de qualquer entregável.', 'Mude o menu de saída, e o Resolve renderiza de novo cada decisão para a nova tela, enquanto a correção fica exatamente como estava.', 'Assim, uma mesma linha do tempo corrigida pode ser renderizada para a televisão, para a web e para um telefone, cada versão renderizada a partir das mesmas decisões.', 'O Resolve também pode falar Aces, ou deixar o colorista construir tudo como um sanduíche de nós — transformada de entrada, correção, transformada de saída.', 'Três jeitos de segurar, uma arquitetura só: identificar a fonte, trabalhar num espaço honesto, renderizar no fim.', 'A seguir, a mesma sala com uma tela mais brilhante: O que é HDR no DaVinci Resolve?']]

PT_PT = [['O pipeline do episódio anterior — identificar a entrada, trabalhar num só espaço, renderizar para a saída — deixa de ser um diagrama e torna-se um programa.', 'O DaVinci Resolve começou como um sistema de correcção de cor, e a correcção é onde a gestão de cor deixa de ser uma teoria.', 'A forma não gerida é um caos discreto: cada clipe fica na codificação da sua própria câmara, o colorista corrige aquilo que o monitor mostra, e um ecrã diferente transforma a correcção num rumor.', 'A resposta do Resolve é gerir todo o projecto a partir de uma única página de definições.', 'Active-se o Resolve Color Management, e ele assume as três conversões de que qualquer pipeline gerido necessita.', 'O colorista encontra-as sob a forma de três menus — espaço de cor de entrada, espaço de cor da linha temporal, espaço de cor de saída — e esses três menus decidem tudo.'], ['O menu do meio é o que mais importa: o espaço de cor da linha temporal, o único espaço de trabalho em que todo o filme é corrigido, tenham sido quais forem as câmaras.', 'A sua predefinição é o espaço próprio do Resolve, introduzido em 2020: DaVinci Wide Gamut, guardado na sua codificação companheira de estilo log, DaVinci Intermediate.', 'A gama foi construída maior do que aquilo que as câmaras conseguem captar, pelo que o material de qualquer fonte cabe lá dentro sem corte.', 'A codificação espalha os valores da forma que as ferramentas de correcção gostam de os sentir, mantendo sombras e altas luzes trabalháveis ao longo de uma gama ampla.', 'Cada nó, roda e curva trabalha nesse espaço, pelo que uma linha temporal cortada a partir de cinco câmaras se comporta como uma só câmara.', 'E como as ferramentas conhecem o espaço de cor, um qualificador ou uma janela comporta-se da mesma forma no material de cada câmara.'], ['Aquilo que entra decide-se clipe a clipe.', 'O Resolve lê os metadados da câmara quando pode — este clipe é uma codificação log da ARRI, aquele é um da Sony — e o colorista corrige a etiqueta à mão quando não pode.', 'Nada é convertido duas vezes, e nada é convertido em silêncio: para cada clipe, o colorista consegue ver o espaço em que ele chegou e o espaço em que está a ser corrigido.', 'Esses dois factos são aqueles que o fluxo não gerido nunca escreveu em lado nenhum.', 'Aquilo que sai decide-se deliberadamente: o espaço de cor de saída nomeia o entregável, e para o trabalho SDR esse entregável é um ecrã Rec. 709.', 'Entrada, linha temporal, saída: três respostas declaradas, verificadas por essa ordem em cada configuração de projecto.'], ['Masterizar, nesta sala, significa escolher o ecrã — e escolhê-lo em último lugar.', 'A correcção em si nunca é fixada num ecrã: as decisões do colorista vivem no espaço da linha temporal, acima de qualquer entregável.', 'Mude-se o menu de saída, e o Resolve volta a renderizar cada decisão para o novo ecrã, enquanto a correcção fica exactamente como estava.', 'Assim, uma mesma linha temporal corrigida pode ser renderizada para a televisão, para a web e para um telemóvel, sendo cada versão renderizada a partir das mesmas decisões.', 'O Resolve também pode falar Aces, ou deixar o colorista construir tudo como uma sanduíche de nós — transformada de entrada, correcção, transformada de saída.', 'Três formas de o segurar, uma só arquitectura: identificar a fonte, trabalhar num espaço honesto, renderizar no fim.', 'Segue-se a mesma sala com um ecrã mais brilhante: O que é o HDR no DaVinci Resolve?']]

ZH = [['上一集的管线——识别输入、在一个空间中工作、为输出渲染——在这里不再是图示，而成为一个真正的程序。', 'DaVinci Resolve 最初是一个调色系统，而调色正是颜色管理不再只是理论的地方。', '未管理的方式是一种安静的混乱：每个片段都停留在自己相机的编码中，调色师按监视器碰巧显示的样子调色，而换一块屏幕就会让调色变成传闻。', 'Resolve 的答案是从一个设置页面管理整个项目。', '打开 Resolve Color Management，它就会接管每个受管理管线所需的三项转换。', '调色师以三个菜单的形式遇到它们——输入颜色空间、时间线颜色空间、输出颜色空间——而这三个菜单决定一切。'], ['中间的菜单最重要：时间线颜色空间，也就是整部影片进行调色的唯一工作空间，无论相机是什么。', '它的默认是 Resolve 自己的空间，于 2020 年推出：DaVinci Wide Gamut，并以其配套的对数风格编码 DaVinci Intermediate 保存。', '这个色域被构建得比相机能捕捉的范围更大，所以任何来源的素材都能装进去而不被裁剪。', '这种编码按照调色工具喜欢感受的方式铺开数值，让阴影和高光在很宽的范围内都可处理。', '每个节点、色轮和曲线都在那个空间中工作，所以由五台相机剪成的时间线表现得像一台相机。', '而且因为这些工具了解颜色空间，限定器或窗口在每台相机的素材上都表现一致。'], ['什么进来，是逐个片段决定的。', 'Resolve 在能读时读取相机元数据——这个片段是 ARRI 对数编码，那个是索尼的——在不能读时由调色师手动改正标签。', '任何东西都不会被转换两次，也不会被悄悄转换：对于每个片段，调色师都能看到它到达时所在的空间和它正在被调色的空间。', '这两个事实正是未管理工作流从未在任何地方写下来的。', '什么出去同样是刻意决定的：输出颜色空间命名了交付物，而对于 SDR 工作，这个交付物是一块 Rec. 709 屏幕。', '输入、时间线、输出：三个声明好的答案，在每次项目设置时按这个顺序检查。'], ['在这个房间里，母版制作意味着选择屏幕——而且是最后才选择。', '调色本身从不被固定在某块屏幕上：调色师的决定生活在时间线空间中，高于任何交付物。', '改动输出菜单，Resolve 就会为新屏幕重新渲染每一个决定，而底下的调色保持原样。', '所以同一条已调色的时间线可以为电视、为网络和为手机各渲染一份，每个版本都从相同的决定渲染而来。', 'Resolve 也可以改说 Aces，或者让调色师把它建成节点三明治——输入变换、调色、输出变换。', '三种拿法，一种架构：识别来源、在一个诚实的空间中工作、在最后渲染。', '接下来，同样的房间，换一块更亮的屏幕：什么是 DaVinci Resolve 中的 HDR？']]

PA = [['ਪਿਛਲੇ ਐਪੀਸੋਡ ਦੀ ਪਾਈਪਲਾਈਨ — ਇਨਪੁਟ ਦੀ ਪਛਾਣ ਕਰੋ, ਇੱਕੋ ਸਪੇਸ ਵਿੱਚ ਕੰਮ ਕਰੋ, ਆਉਟਪੁਟ ਲਈ ਰੈਂਡਰ ਕਰੋ — ਇੱਥੇ ਇੱਕ ਚਿੱਤਰ ਹੋਣਾ ਬੰਦ ਕਰ ਕੇ ਇੱਕ ਪ੍ਰੋਗਰਾਮ ਬਣ ਜਾਂਦੀ ਹੈ।', 'DaVinci Resolve ਨੇ ਇੱਕ ਕਲਰ ਗ੍ਰੇਡਿੰਗ ਸਿਸਟਮ ਵਜੋਂ ਸ਼ੁਰੂਆਤ ਕੀਤੀ, ਅਤੇ ਗ੍ਰੇਡਿੰਗ ਹੀ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਕਲਰ ਮੈਨੇਜਮੈਂਟ ਇੱਕ ਸਿਧਾਂਤ ਹੋਣਾ ਬੰਦ ਕਰ ਦਿੰਦਾ ਹੈ।', 'ਬਿਨਾਂ ਪ੍ਰਬੰਧ ਵਾਲਾ ਤਰੀਕਾ ਇੱਕ ਚੁੱਪ ਅਰਾਜਕਤਾ ਹੈ: ਹਰ ਕਲਿੱਪ ਆਪਣੇ ਕੈਮਰੇ ਦੀ ਏਨਕੋਡਿੰਗ ਵਿੱਚ ਬੈਠਾ ਰਹਿੰਦਾ ਹੈ, ਕਲਰਿਸਟ ਉਹੀ ਗ੍ਰੇਡ ਕਰਦਾ ਹੈ ਜੋ ਮਾਨੀਟਰ ਦਿਖਾਉਂਦਾ ਹੈ, ਅਤੇ ਇੱਕ ਵੱਖਰੀ ਸਕ੍ਰੀਨ ਗ੍ਰੇਡ ਨੂੰ ਇੱਕ ਅਫਵਾਹ ਵਿੱਚ ਬਦਲ ਦਿੰਦੀ ਹੈ।', 'Resolve ਦਾ ਜਵਾਬ ਹੈ ਪੂਰੇ ਪ੍ਰੋਜੈਕਟ ਨੂੰ ਇੱਕੋ ਸੈਟਿੰਗ ਪੇਜ ਤੋਂ ਸੰਭਾਲਣਾ।', 'Resolve Color Management ਚਾਲੂ ਕਰੋ, ਅਤੇ ਇਹ ਉਹਨਾਂ ਤਿੰਨਾਂ ਬਦਲਾਅਵਾਂ ਨੂੰ ਸੰਭਾਲ ਲੈਂਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਹਰ ਪ੍ਰਬੰਧਿਤ ਪਾਈਪਲਾਈਨ ਨੂੰ ਲੋੜ ਹੁੰਦੀ ਹੈ।', 'ਕਲਰਿਸਟ ਉਹਨਾਂ ਨੂੰ ਤਿੰਨ ਮੀਨੂਆਂ ਵਜੋਂ ਮਿਲਦਾ ਹੈ — ਇਨਪੁਟ ਕਲਰ ਸਪੇਸ, ਟਾਈਮਲਾਈਨ ਕਲਰ ਸਪੇਸ, ਆਉਟਪੁਟ ਕਲਰ ਸਪੇਸ — ਅਤੇ ਉਹ ਤਿੰਨ ਮੀਨੂ ਹੀ ਸਭ ਕੁਝ ਤੈਅ ਕਰਦੇ ਹਨ।'], ['ਵਿਚਕਾਰਲਾ ਮੀਨੂ ਸਭ ਤੋਂ ਵੱਧ ਮਹੱਤਵਪੂਰਨ ਹੈ: ਟਾਈਮਲਾਈਨ ਕਲਰ ਸਪੇਸ, ਉਹ ਇੱਕੋ ਵਰਕਿੰਗ ਸਪੇਸ ਜਿਸ ਵਿੱਚ ਸਾਰੀ ਫਿਲਮ ਗ੍ਰੇਡ ਕੀਤੀ ਜਾਂਦੀ ਹੈ, ਭਾਵੇਂ ਕੈਮਰੇ ਕੋਈ ਵੀ ਹੋਣ।', 'ਇਸ ਦਾ ਡਿਫਾਲਟ Resolve ਦੀ ਆਪਣੀ ਸਪੇਸ ਹੈ, 2020 ਵਿੱਚ ਪੇਸ਼ ਕੀਤੀ ਗਈ: DaVinci Wide Gamut, ਇਸ ਦੀ ਸਾਥੀ ਲੌਗ-ਸ਼ੈਲੀ ਏਨਕੋਡਿੰਗ, DaVinci Intermediate, ਵਿੱਚ ਰੱਖੀ ਗਈ।', 'ਗੈਮਟ ਨੂੰ ਕੈਮਰੇ ਜੋ ਕੈਪਚਰ ਕਰ ਸਕਦੇ ਹਨ ਉਸ ਤੋਂ ਵੱਡਾ ਬਣਾਇਆ ਗਿਆ ਸੀ, ਇਸ ਲਈ ਕਿਸੇ ਵੀ ਸਰੋਤ ਦੀ ਫੁਟੇਜ ਬਿਨਾਂ ਕੱਟੇ ਇਸ ਦੇ ਅੰਦਰ ਸਮਾ ਜਾਂਦੀ ਹੈ।', 'ਏਨਕੋਡਿੰਗ ਮੁੱਲਾਂ ਨੂੰ ਉਸ ਤਰ੍ਹਾਂ ਫੈਲਾਉਂਦੀ ਹੈ ਜਿਸ ਤਰ੍ਹਾਂ ਗ੍ਰੇਡਿੰਗ ਟੂਲ ਉਹਨਾਂ ਨੂੰ ਮਹਿਸੂਸ ਕਰਨਾ ਪਸੰਦ ਕਰਦੇ ਹਨ, ਪਰਛਾਵਿਆਂ ਅਤੇ ਹਾਈਲਾਈਟਾਂ ਨੂੰ ਇੱਕ ਵਿਸ਼ਾਲ ਸੀਮਾ ਵਿੱਚ ਕੰਮਯੋਗ ਰੱਖਦੀ ਹੈ।', 'ਹਰ ਨੋਡ, ਵ੍ਹੀਲ ਅਤੇ ਕਰਵ ਉਸ ਸਪੇਸ ਵਿੱਚ ਕੰਮ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਪੰਜ ਕੈਮਰਿਆਂ ਤੋਂ ਕੱਟੀ ਟਾਈਮਲਾਈਨ ਇੱਕੋ ਕੈਮਰੇ ਵਾਂਗ ਵਿਹਾਰ ਕਰਦੀ ਹੈ।', "ਅਤੇ ਕਿਉਂਕਿ ਟੂਲ ਕਲਰ ਸਪੇਸ ਨੂੰ ਜਾਣਦੇ ਹਨ, ਇੱਕ ਕੁਆਲੀਫਾਇਰ ਜਾਂ ਇੱਕ ਵਿੰਡੋ ਹਰ ਕੈਮਰੇ ਦੀ ਫੁਟੇਜ 'ਤੇ ਇੱਕੋ ਤਰ੍ਹਾਂ ਵਿਹਾਰ ਕਰਦਾ ਹੈ।"], ['ਕੀ ਅੰਦਰ ਜਾਂਦਾ ਹੈ, ਇਹ ਕਲਿੱਪ ਦਰ ਕਲਿੱਪ ਤੈਅ ਹੁੰਦਾ ਹੈ।', 'Resolve ਜਿੱਥੇ ਸਕਦਾ ਹੈ ਕੈਮਰਾ ਮੈਟਾਡੇਟਾ ਪੜ੍ਹਦਾ ਹੈ — ਇਹ ਕਲਿੱਪ ਇੱਕ ARRI ਲੌਗ ਏਨਕੋਡਿੰਗ ਹੈ, ਉਹ ਇੱਕ Sony ਵਾਲਾ ਹੈ — ਅਤੇ ਜਿੱਥੇ ਨਹੀਂ ਸਕਦਾ, ਕਲਰਿਸਟ ਟੈਗ ਨੂੰ ਹੱਥ ਨਾਲ ਠੀਕ ਕਰਦਾ ਹੈ।', 'ਕੁਝ ਵੀ ਦੋ ਵਾਰ ਨਹੀਂ ਬਦਲਿਆ ਜਾਂਦਾ, ਅਤੇ ਕੁਝ ਵੀ ਚੁੱਪਚਾਪ ਨਹੀਂ ਬਦਲਿਆ ਜਾਂਦਾ: ਹਰ ਕਲਿੱਪ ਲਈ, ਕਲਰਿਸਟ ਦੇਖ ਸਕਦਾ ਹੈ ਕਿ ਉਹ ਕਿਸ ਸਪੇਸ ਵਿੱਚ ਆਇਆ ਅਤੇ ਕਿਸ ਸਪੇਸ ਵਿੱਚ ਗ੍ਰੇਡ ਕੀਤਾ ਜਾ ਰਿਹਾ ਹੈ।', 'ਉਹ ਦੋ ਤੱਥ ਉਹੀ ਹਨ ਜੋ ਬਿਨਾਂ ਪ੍ਰਬੰਧ ਵਾਲੇ ਵਰਕਫਲੋ ਨੇ ਕਦੇ ਕਿਤੇ ਨਹੀਂ ਲਿਖੇ।', 'ਕੀ ਬਾਹਰ ਜਾਂਦਾ ਹੈ, ਇਹ ਜਾਣ-ਬੁੱਝ ਕੇ ਤੈਅ ਹੁੰਦਾ ਹੈ: ਆਉਟਪੁਟ ਕਲਰ ਸਪੇਸ ਡਿਲਿਵਰੇਬਲ ਦਾ ਨਾਮ ਦਿੰਦੀ ਹੈ, ਅਤੇ SDR ਕੰਮ ਲਈ ਉਹ ਡਿਲਿਵਰੇਬਲ ਇੱਕ Rec. 709 ਸਕ੍ਰੀਨ ਹੈ।', "ਇਨਪੁਟ, ਟਾਈਮਲਾਈਨ, ਆਉਟਪੁਟ: ਤਿੰਨ ਘੋਸ਼ਿਤ ਜਵਾਬ, ਹਰ ਪ੍ਰੋਜੈਕਟ ਸੈਟਅਪ 'ਤੇ ਉਸੇ ਕ੍ਰਮ ਵਿੱਚ ਜਾਂਚੇ ਜਾਂਦੇ ਹਨ।"], ['ਇਸ ਕਮਰੇ ਵਿੱਚ ਮਾਸਟਰਿੰਗ ਦਾ ਮਤਲਬ ਹੈ ਸਕ੍ਰੀਨ ਚੁਣਨਾ — ਅਤੇ ਇਸ ਨੂੰ ਸਭ ਤੋਂ ਅਖੀਰ ਵਿੱਚ ਚੁਣਨਾ।', "ਗ੍ਰੇਡ ਆਪ ਕਦੇ ਕਿਸੇ ਸਕ੍ਰੀਨ 'ਤੇ ਪੱਕਾ ਨਹੀਂ ਹੁੰਦਾ: ਕਲਰਿਸਟ ਦੇ ਫੈਸਲੇ ਟਾਈਮਲਾਈਨ ਸਪੇਸ ਵਿੱਚ ਰਹਿੰਦੇ ਹਨ, ਕਿਸੇ ਵੀ ਡਿਲਿਵਰੇਬਲ ਤੋਂ ਉੱਪਰ।", 'ਆਉਟਪੁਟ ਮੀਨੂ ਬਦਲੋ, ਅਤੇ Resolve ਹਰ ਫੈਸਲੇ ਨੂੰ ਨਵੀਂ ਸਕ੍ਰੀਨ ਲਈ ਦੁਬਾਰਾ ਰੈਂਡਰ ਕਰਦਾ ਹੈ, ਜਦਕਿ ਗ੍ਰੇਡ ਬਿਲਕੁਲ ਉਸੇ ਤਰ੍ਹਾਂ ਰਹਿੰਦਾ ਹੈ ਜਿਵੇਂ ਉਹ ਸੀ।', 'ਇਸ ਲਈ ਇੱਕੋ ਗ੍ਰੇਡ ਕੀਤੀ ਟਾਈਮਲਾਈਨ ਟੈਲੀਵਿਜ਼ਨ ਲਈ, ਵੈੱਬ ਲਈ ਅਤੇ ਇੱਕ ਫੋਨ ਲਈ ਰੈਂਡਰ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ, ਹਰ ਸੰਸਕਰਣ ਇੱਕੋ ਫੈਸਲਿਆਂ ਤੋਂ ਰੈਂਡਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।', 'Resolve ਇਸ ਦੀ ਬਜਾਏ Aces ਵੀ ਬੋਲ ਸਕਦਾ ਹੈ, ਜਾਂ ਕਲਰਿਸਟ ਨੂੰ ਇਸ ਨੂੰ ਨੋਡਾਂ ਦੇ ਸੈਂਡਵਿਚ ਵਜੋਂ ਬਣਾਉਣ ਦੇ ਸਕਦਾ ਹੈ — ਇਨਪੁਟ ਟ੍ਰਾਂਸਫਾਰਮ, ਗ੍ਰੇਡ, ਆਉਟਪੁਟ ਟ੍ਰਾਂਸਫਾਰਮ।', 'ਇਸ ਨੂੰ ਫੜਨ ਦੇ ਤਿੰਨ ਤਰੀਕੇ, ਇੱਕੋ ਢਾਂਚਾ: ਸਰੋਤ ਦੀ ਪਛਾਣ ਕਰੋ, ਇੱਕ ਇਮਾਨਦਾਰ ਸਪੇਸ ਵਿੱਚ ਕੰਮ ਕਰੋ, ਅੰਤ ਵਿੱਚ ਰੈਂਡਰ ਕਰੋ।', 'ਅੱਗੇ, ਇੱਕ ਚਮਕਦਾਰ ਸਕ੍ਰੀਨ ਨਾਲ ਉਹੀ ਕਮਰਾ: DaVinci Resolve ਵਿੱਚ HDR ਕੀ ਹੈ?']]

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
        with open(os.path.join(SUBS, f"davinci-resolve-sdr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "davinci-resolve-sdr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Three Menus That Decide Everything', 2: 'The Timeline Is the Working Space', 3: 'What Goes In, What Comes Out', 4: 'Mastering Means Choosing the Screen'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is SDR in DaVinci Resolve? ({NAMES[lang]})",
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
