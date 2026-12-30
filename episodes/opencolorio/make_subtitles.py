"""Subtitles for the 64 episode — What is OpenColorIO?

Created Dec 21, 2026, with the episode (Ep64 of the
108-episode order). Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian,
Brazilian Portuguese, European Portuguese, Chinese and Punjabi
(one label per language, Portuguese split as the sole exception
— the series pattern). Translations are machine drafts (see the
script.<lang>.md headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/opencolorio.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/opencolorio.en.studio.srt (English, pre-shifted by the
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




FR = [["La composition en lumière linéaire ne fonctionne que si chaque programme de la chaîne s'entend sur ce que les nombres signifient.", "Un rendu quittait le moteur de rendu et traversait le compositeur, l'outil de peinture, la suite d'étalonnage et l'écran de revue, et à chaque passage, quelque chose devait deviner.", 'La même image pouvait sembler juste dans une fenêtre et fausse dans la suivante, et personne ne pouvait dire quelle fenêtre disait la vérité.', "Un ciel accordé à la revue du matin pouvait être un ciel légèrement différent l'après-midi — et la différence n'était jamais dans le ciel.", "Une texture peinte sur une machine arrivait sur une autre avec ses couleurs discrètement décalées, et la correction était un savoir populaire, transmis d'artiste en artiste comme une rumeur.", 'Chaque studio colmatait les brèches avec sa propre colle, et la colle ne voyageait jamais : envoyez le plan à un autre établissement, et le colmatage recommençait.', "Ce qu'il fallait à l'industrie, ce n'était pas un espace colorimétrique de plus.", 'Il lui fallait une pièce de machinerie partagée — une bibliothèque que chaque application pouvait intégrer, pour que la conversion entre deux espaces soit la même conversion partout.', "Cette machinerie, c'est OpenColorIO."], ["Le cœur d'OpenColorIO est un seul fichier texte : la configuration — config.ocio.", "Une configuration écrit tout ce qu'une production a décidé au sujet de la couleur.", "Elle liste les espaces colorimétriques en jeu — les espaces caméra, l'espace de travail, les espaces d'affichage — et pour chaque espace, ce que ses nombres signifient.", "Elle attribue des rôles : cet espace est l'espace linéaire de scène, celui-là sert à choisir les couleurs, cet autre contient des données qui ne sont pas de la couleur du tout.", 'Elle décrit les écrans que possède le studio et les vues que chaque écran offre : le rendu de style film pour la revue, la vue log pour vérifier les nombres, la vue brute qui montre la scène intacte.', "Elle peut transporter des looks — des transformations créatives nommées qui appartiennent à l'œuvre, pas à un seul plan.", "Et elle contient des règles pour deviner l'espace d'un fichier d'après son nom, pour qu'une texture qui arrive étiquetée soit lue comme ce qu'elle prétend être.", "Une application charge la configuration — habituellement dirigée vers elle par une seule variable d'environnement — et dès lors, l'application ne décide plus des questions de couleur par elle-même.", 'Demandez à OpenColorIO de transformer cet espace en cet autre, et il compile la chaîne de transformations sur-le-champ, optimisée pour le CPU ou le GPU.', "Changez d'œuvre, et vous changez la configuration.", 'Pas le logiciel.'], ['OpenColorIO a commencé en 2003, chez Sony Pictures Imageworks, comme la réponse de ce studio au problème par lequel cet épisode a commencé.', "Il a fait ses preuves sur les films du studio — Spider-Man 2, Surf's Up, Tempête de boulettes géantes, Alice au pays des merveilles — et en 2011, le studio a publié la version 1.0, avec son code source, ouvertement.", "Le travail a reçu un Oscar pour réalisation scientifique et technique, et le reste de l'industrie a fait le reste : Nuke, Maya, Blender et Unreal Engine l'utilisent tous aujourd'hui.", "En 2019, le projet a déménagé en terrain neutre, devenant le deuxième projet de l'Academy Software Foundation, aux côtés d'OpenEXR.", "Aucun studio ne possède plus la machinerie ; les développeurs et les entreprises qui l'utilisent chaque jour la dirigent ensemble."], ['La version deux, publiée en 2021, a reconstruit la salle des machines : traitement plus rapide sur le GPU, transformations décrites mathématiquement plutôt que seulement sous forme de tables, écrans et vues déclarés comme les pipelines modernes fonctionnent réellement.', "Elle est indifférente aux formats de LUT — quelles que soient les tables qu'un studio possède déjà, elle peut les lire.", "Et elle a fait quelque chose de discrètement radical : elle a livré des configurations terminées à l'intérieur même de la bibliothèque.", "Un studio écrit toujours sa propre configuration pour sa propre œuvre — mais une petite équipe peut maintenant partir des configurations ACES intégrées, l'une compacte, l'autre plus complète, et grandir à partir de là.", "Ce dernier point compte, parce qu'une configuration est un véhicule, et sa cargaison la plus importante mérite un épisode à elle seule.", "OpenColorIO, c'est la plomberie.", "Ce qui y circule, sur la plupart des productions cinématographiques aujourd'hui, c'est ACES — et ACES est le prochain épisode."]]


ES = [['La composición en luz lineal solo funciona si cada programa de la cadena está de acuerdo en lo que significan los números.', 'Un render salía del renderizador y pasaba por el compositor, la herramienta de pintura, la suite de etalonaje y la pantalla de revisión, y en cada entrega algo tenía que adivinar.', 'El mismo fotograma podía verse bien en una ventana y mal en la siguiente, y nadie podía decir qué ventana decía la verdad.', 'Un cielo ajustado en la revisión de la mañana podía ser un cielo ligeramente distinto por la tarde, y la diferencia nunca estaba en el cielo.', 'Una textura pintada en una máquina llegaba a otra con sus colores discretamente desplazados, y la corrección era saber popular, transmitido de artista en artista como un rumor.', 'Cada estudio tapaba los huecos con su propio pegamento, y el pegamento nunca viajaba: envía el plano a otra empresa, y el parcheo empezaba de nuevo.', 'Lo que la industria necesitaba no era otro espacio de color.', 'Necesitaba una pieza de maquinaria compartida: una biblioteca que cada aplicación pudiera integrar, para que la conversión entre dos espacios fuera la misma conversión en todas partes.', 'Esa maquinaria es OpenColorIO.'], ['El corazón de OpenColorIO es un solo archivo de texto plano: la configuración, config.ocio.', 'Una configuración escribe todo lo que una producción ha decidido sobre el color.', 'Enumera los espacios de color en juego (los espacios de cámara, el espacio de trabajo, los espacios de visualización) y, para cada espacio, lo que significan sus números.', 'Asigna roles: este espacio es el espacio lineal de escena, ese es para elegir colores, este otro guarda datos que no son color en absoluto.', 'Describe las pantallas que posee el estudio y las vistas que ofrece cada pantalla: el renderizado estilo cine para la revisión, la vista log para comprobar los números, la vista cruda que muestra la escena intacta.', 'Puede llevar looks: transformaciones creativas con nombre que pertenecen a la obra, no a un solo plano.', 'Y guarda reglas para adivinar el espacio de un archivo por su nombre, para que una textura que llega etiquetada se lea como lo que dice ser.', 'Una aplicación carga la configuración (normalmente dirigida a ella por una sola variable de entorno) y, a partir de ahí, la aplicación ya no decide las cuestiones de color por sí misma.', 'Pide a OpenColorIO que convierta este espacio en ese otro, y compila la cadena de transformaciones en el acto, optimizada para la CPU o la GPU.', 'Cambia la obra, y cambias la configuración.', 'No el software.'], ['OpenColorIO comenzó en 2003, dentro de Sony Pictures Imageworks, como la respuesta de ese estudio al problema con el que abrió este episodio.', "Se ganó su lugar en las películas del estudio (Spider-Man 2, Surf's Up, Lluvia de albóndigas, Alicia en el país de las maravillas) y en 2011 el estudio publicó la versión 1.0, con su código fuente, abiertamente.", 'El trabajo recogió un Premio de la Academia al logro científico y técnico, y el resto de la industria hizo el resto: Nuke, Maya, Blender y Unreal Engine funcionan hoy con él.', 'En 2019 el proyecto se trasladó a terreno neutral, convirtiéndose en el segundo proyecto de la Academy Software Foundation, junto a OpenEXR.', 'Ya ningún estudio es dueño de la maquinaria; los desarrolladores y las empresas que la usan cada día la dirigen juntos.'], ['La versión dos, publicada en 2021, reconstruyó la sala de máquinas: procesamiento más rápido en la GPU, transformaciones descritas matemáticamente y no solo como tablas, pantallas y vistas declaradas como funcionan realmente los pipelines modernos.', 'Es indiferente a los formatos de LUT: sean cuales sean las tablas que un estudio ya posee, puede leerlas.', 'E hizo algo discretamente radical: incluyó configuraciones terminadas dentro de la propia biblioteca.', 'Un estudio sigue escribiendo su propia configuración para su propia obra, pero un equipo pequeño puede ahora partir de las configuraciones ACES integradas, una compacta y otra más completa, y crecer desde ahí.', 'Ese último punto importa, porque una configuración es un vehículo, y su carga más importante merece un episodio propio.', 'OpenColorIO es la fontanería.', 'Lo que fluye por ella, en la mayoría de las producciones cinematográficas de hoy, es ACES, y ACES es el siguiente episodio.']]


IT = [["La composizione in luce lineare funziona solo se ogni programma della catena è d'accordo su cosa significano i numeri.", 'Un render lasciava il renderer e passava attraverso il compositor, lo strumento di pittura, la suite di color grading e lo schermo di revisione, e a ogni passaggio qualcosa doveva tirare a indovinare.', 'Lo stesso fotogramma poteva sembrare giusto in una finestra e sbagliato in quella accanto, e nessuno poteva dire quale finestra dicesse la verità.', 'Un cielo accordato nella revisione del mattino poteva essere un cielo leggermente diverso nel pomeriggio — e la differenza non era mai nel cielo.', "Una texture dipinta su una macchina arrivava su un'altra con i colori discretamente spostati, e la correzione era sapere popolare, tramandato da artista ad artista come una voce.", "Ogni studio rattoppava le falle con la propria colla, e la colla non viaggiava mai: manda la ripresa a un'altra struttura, e il rattoppo ricominciava.", "Ciò di cui l'industria aveva bisogno non era un altro spazio colore.", 'Aveva bisogno di un unico pezzo di macchinario condiviso — una libreria che ogni applicazione potesse incorporare, così che la conversione tra due spazi qualsiasi fosse la stessa conversione ovunque.', 'Quel macchinario è OpenColorIO.'], ['Il cuore di OpenColorIO è un singolo file di testo semplice: la configurazione — config.ocio.', 'Una configurazione mette per iscritto tutto ciò che una produzione ha deciso sul colore.', 'Elenca gli spazi colore in gioco — gli spazi camera, lo spazio di lavoro, gli spazi di visualizzazione — e per ciascuno spazio, cosa significano i suoi numeri.', "Assegna ruoli: questo spazio è lo spazio lineare di scena, quello serve per scegliere i colori, quest'altro contiene dati che non sono affatto colore.", 'Descrive i display che lo studio possiede e le viste che ogni display offre: il rendering in stile film per la revisione, la vista log per controllare i numeri, la vista raw che mostra la scena intatta.', "Può trasportare look — trasformazioni creative con un nome che appartengono all'opera, non a una singola ripresa.", 'E contiene regole per indovinare lo spazio di un file dal suo nome, così che una texture che arriva etichettata venga letta per ciò che dichiara di essere.', "Un'applicazione carica la configurazione — di solito indirizzata a essa da una singola variabile d'ambiente — e da quel momento l'applicazione non decide più le questioni di colore da sé.", "Chiedi a OpenColorIO di trasformare questo spazio in quell'altro, e compila la catena di trasformazioni sul momento, ottimizzata per la CPU o la GPU.", "Cambia l'opera, e cambi la configurazione.", 'Non il software.'], ['OpenColorIO è nato nel 2003, dentro Sony Pictures Imageworks, come risposta di quello studio al problema con cui si è aperto questo episodio.', "Si è guadagnato il suo posto nei film dello studio — Spider-Man 2, Surf's Up, Piovono polpette, Alice in Wonderland — e nel 2011 lo studio ha rilasciato la versione 1.0, con il suo codice sorgente, apertamente.", "Il lavoro ha raccolto un Academy Award per i risultati scientifici e tecnici, e il resto dell'industria ha fatto il resto: Nuke, Maya, Blender e Unreal Engine lo usano tutti oggi.", "Nel 2019 il progetto si è spostato su terreno neutrale, diventando il secondo progetto dell'Academy Software Foundation, accanto a OpenEXR.", 'Nessun singolo studio possiede più il macchinario; gli sviluppatori e le aziende che lo usano ogni giorno lo guidano insieme.'], ['La versione due, rilasciata nel 2021, ha ricostruito la sala macchine: elaborazione più veloce sulla GPU, trasformazioni descritte matematicamente anziché solo come tabelle, display e viste dichiarati come funzionano davvero le pipeline moderne.', 'È indifferente ai formati LUT — qualunque tabella uno studio già possieda, può leggerla.', 'E ha fatto qualcosa di discretamente radicale: ha distribuito configurazioni finite dentro la libreria stessa.', 'Uno studio scrive ancora la propria configurazione per la propria opera — ma un piccolo team può ora partire dalle configurazioni ACES integrate, una compatta, una più completa, e crescere da lì.', "Quest'ultimo punto conta, perché una configurazione è un veicolo, e il suo carico più importante merita un episodio a sé.", "OpenColorIO è l'impianto idraulico.", 'Ciò che vi scorre dentro, nella maggior parte delle produzioni cinematografiche di oggi, è ACES — e ACES è il prossimo episodio.']]


PT_BR = [['A composição em luz linear só funciona se cada programa da cadeia concordar sobre o que os números significam.', 'Um render saía do renderizador e passava pelo compositor, pela ferramenta de pintura, pela suíte de gradação e pela tela de revisão, e a cada entrega algo tinha de adivinhar.', 'O mesmo quadro podia parecer certo em uma janela e errado na seguinte, e ninguém podia dizer qual janela estava dizendo a verdade.', 'Um céu ajustado na revisão da manhã podia ser um céu ligeiramente diferente à tarde — e a diferença nunca estava no céu.', 'Uma textura pintada em uma máquina chegava a outra com suas cores discretamente deslocadas, e a correção era saber popular, passado de artista em artista como um boato.', 'Cada estúdio remendava as lacunas com sua própria cola, e a cola nunca viajava: envie a tomada para outra empresa, e o remendo começava de novo.', 'O que a indústria precisava não era outro espaço de cor.', 'Precisava de uma peça de maquinário compartilhada — uma biblioteca que cada aplicativo pudesse incorporar, para que a conversão entre dois espaços fosse a mesma conversão em todo lugar.', 'Esse maquinário é o OpenColorIO.'], ['O coração do OpenColorIO é um único arquivo de texto simples: a configuração — config.ocio.', 'Uma configuração registra tudo o que uma produção decidiu sobre cor.', 'Ela lista os espaços de cor em jogo — os espaços de câmera, o espaço de trabalho, os espaços de exibição — e, para cada espaço, o que seus números significam.', 'Ela atribui papéis: este espaço é o espaço linear de cena, aquele é para escolher cores, este outro guarda dados que não são cor de forma alguma.', 'Ela descreve os monitores que o estúdio possui e as visualizações que cada monitor oferece: a renderização em estilo filme para revisão, a visualização log para conferir os números, a visualização crua que mostra a cena intacta.', 'Ela pode carregar looks — transformações criativas nomeadas que pertencem à obra, não a uma única tomada.', 'E guarda regras para adivinhar o espaço de um arquivo pelo nome, para que uma textura que chega rotulada seja lida como o que ela afirma ser.', 'Um aplicativo carrega a configuração — geralmente apontado para ela por uma única variável de ambiente — e, a partir daí, o aplicativo não decide mais as questões de cor por si só.', 'Peça ao OpenColorIO para transformar este espaço naquele outro, e ele compila a cadeia de transformações na hora, otimizada para a CPU ou a GPU.', 'Mude a obra, e você muda a configuração.', 'Não o software.'], ['O OpenColorIO começou em 2003, dentro da Sony Pictures Imageworks, como a resposta daquele estúdio ao problema com que este episódio abriu.', 'Ele conquistou seu lugar nos filmes do estúdio — Homem-Aranha 2, Tá Dando Onda, Tá Chovendo Hambúrguer, Alice no País das Maravilhas — e em 2011 o estúdio lançou a versão 1.0, com seu código-fonte, abertamente.', 'O trabalho recebeu um Oscar de realização científica e técnica, e o resto da indústria fez o resto: Nuke, Maya, Blender e Unreal Engine rodam nele hoje.', 'Em 2019, o projeto mudou-se para terreno neutro, tornando-se o segundo projeto da Academy Software Foundation, ao lado do OpenEXR.', 'Nenhum estúdio sozinho é dono do maquinário; os desenvolvedores e empresas que o usam todos os dias o dirigem juntos.'], ['A versão dois, lançada em 2021, reconstruiu a sala de máquinas: processamento mais rápido na GPU, transformações descritas matematicamente em vez de apenas como tabelas, monitores e visualizações declarados do jeito que os pipelines modernos realmente funcionam.', 'Ela é indiferente aos formatos de LUT — quaisquer tabelas que um estúdio já possua, ela pode ler.', 'E fez algo discretamente radical: distribuiu configurações prontas dentro da própria biblioteca.', 'Um estúdio ainda escreve sua própria configuração para sua própria obra — mas uma equipe pequena agora pode partir das configurações ACES integradas, uma compacta, outra mais completa, e crescer a partir daí.', 'Esse último ponto importa, porque uma configuração é um veículo, e sua carga mais importante merece um episódio próprio.', 'O OpenColorIO é o encanamento.', 'O que flui por ele, na maioria das produções de cinema de hoje, é o ACES — e o ACES é o próximo episódio.']]


PT_PT = [['A composição em luz linear só funciona se cada programa da cadeia concordar sobre o que os números significam.', 'Um render saía do renderizador e passava pelo compositor, pela ferramenta de pintura, pela suite de gradação e pelo ecrã de revisão, e a cada passagem algo tinha de adivinhar.', 'A mesma imagem podia parecer certa numa janela e errada na seguinte, e ninguém podia dizer qual janela estava a dizer a verdade.', 'Um céu afinado na revisão da manhã podia ser um céu ligeiramente diferente à tarde — e a diferença nunca estava no céu.', 'Uma textura pintada numa máquina chegava a outra com as suas cores discretamente deslocadas, e a correção era saber popular, passado de artista em artista como um rumor.', 'Cada estúdio remendava as falhas com a sua própria cola, e a cola nunca viajava: envie o plano para outra empresa, e o remendo começava de novo.', 'O que a indústria precisava não era outro espaço de cor.', 'Precisava de uma peça de maquinaria partilhada — uma biblioteca que cada aplicação pudesse incorporar, para que a conversão entre dois espaços fosse a mesma conversão em todo o lado.', 'Essa maquinaria é o OpenColorIO.'], ['O coração do OpenColorIO é um único ficheiro de texto simples: a configuração — config.ocio.', 'Uma configuração regista tudo o que uma produção decidiu sobre a cor.', 'Lista os espaços de cor em jogo — os espaços de câmara, o espaço de trabalho, os espaços de visualização — e, para cada espaço, o que os seus números significam.', 'Atribui papéis: este espaço é o espaço linear de cena, aquele serve para escolher cores, este outro guarda dados que não são cor de todo.', 'Descreve os monitores que o estúdio possui e as vistas que cada monitor oferece: a renderização em estilo filme para revisão, a vista log para verificar os números, a vista crua que mostra a cena intacta.', 'Pode transportar looks — transformações criativas nomeadas que pertencem à obra, não a um único plano.', 'E guarda regras para adivinhar o espaço de um ficheiro pelo seu nome, para que uma textura que chega rotulada seja lida como aquilo que afirma ser.', 'Uma aplicação carrega a configuração — normalmente apontada para ela por uma única variável de ambiente — e, a partir daí, a aplicação já não decide as questões de cor por si só.', 'Peça ao OpenColorIO para transformar este espaço naquele outro, e ele compila a cadeia de transformações no momento, otimizada para a CPU ou a GPU.', 'Mude a obra, e muda a configuração.', 'Não o software.'], ['O OpenColorIO começou em 2003, dentro da Sony Pictures Imageworks, como a resposta daquele estúdio ao problema com que este episódio abriu.', "Ganhou o seu lugar nos filmes do estúdio — Homem-Aranha 2, Surf's Up, Tá a Chover Hambúrgueres, Alice no País das Maravilhas — e em 2011 o estúdio lançou a versão 1.0, com o seu código-fonte, abertamente.", 'O trabalho recebeu um Óscar de realização científica e técnica, e o resto da indústria fez o resto: Nuke, Maya, Blender e Unreal Engine funcionam todos com ele hoje.', 'Em 2019, o projeto mudou-se para terreno neutro, tornando-se o segundo projeto da Academy Software Foundation, ao lado do OpenEXR.', 'Nenhum estúdio sozinho é dono da maquinaria; os programadores e as empresas que a usam todos os dias dirigem-na em conjunto.'], ['A versão dois, lançada em 2021, reconstruiu a sala de máquinas: processamento mais rápido na GPU, transformações descritas matematicamente em vez de apenas como tabelas, monitores e vistas declarados da forma como os pipelines modernos realmente funcionam.', 'É indiferente aos formatos de LUT — quaisquer tabelas que um estúdio já possua, consegue lê-las.', 'E fez algo discretamente radical: distribuiu configurações prontas dentro da própria biblioteca.', 'Um estúdio continua a escrever a sua própria configuração para a sua própria obra — mas uma equipa pequena pode agora partir das configurações ACES integradas, uma compacta, outra mais completa, e crescer a partir daí.', 'Esse último ponto importa, porque uma configuração é um veículo, e a sua carga mais importante merece um episódio próprio.', 'O OpenColorIO é a canalização.', 'O que flui por ela, na maioria das produções de cinema de hoje, é o ACES — e o ACES é o próximo episódio.']]


ZH = [['线性光合成只有在链条中的每个程序都对数字的含义达成一致时才行得通。', '一帧渲染离开渲染器，依次经过合成器、绘画工具、调色套件和审片屏幕，每一次交接都得靠猜。', '同一帧画面在一个窗口里看着对，在下一个窗口里看着错，而且没人能说清哪个窗口说的是真话。', '早上审片时对好的天空，到了下午可能就成了略有不同的天空——而差异从来不在天空本身。', '在一台机器上画好的纹理，到了另一台机器上颜色悄悄地偏了，修正办法是口耳相传的民间知识，像谣言一样从一位艺术家传到另一位艺术家。', '每个工作室都用自己的胶水补缺口，而胶水从不随行：把镜头送到另一家公司，修补就得从头再来。', '行业需要的不是又一个色彩空间。', '它需要一台共享的机器——一个每个应用程序都能嵌入的库，让任意两个空间之间的转换在任何地方都是同一次转换。', '这台机器就是 OpenColorIO。'], ['OpenColorIO 的核心是一个纯文本文件：配置——config.ocio。', '一份配置写下了制作方关于颜色的一切决定。', '它列出所有在用的色彩空间——相机空间、工作空间、显示空间——并为每个空间写明其数字的含义。', '它分配角色：这个空间是场景线性空间，那个用于挑选颜色，另一个存放的则是根本不是颜色的数据。', '它描述工作室拥有的显示器以及每台显示器提供的视图：用于审片的电影风格渲染、用于核对数字的 log 视图、展示未动场景的原始视图。', '它可以携带 looks——属于整部作品而非单个镜头的、具名的创意变换。', '它还保存根据文件名猜测文件空间的规则，让到达时带标签的纹理按其自称的身份被读取。', '应用程序加载配置——通常由一个环境变量指向它——从那以后，应用程序不再自行决定颜色问题。', '让 OpenColorIO 把这个空间变成那个空间，它会当场编译变换链，并针对 CPU 或 GPU 优化。', '换一部作品，就换一份配置。', '而不是换软件。'], ['OpenColorIO 始于 2003 年，在 Sony Pictures Imageworks 内部诞生，是该工作室对本集开篇问题的回答。', '它在工作室的电影中证明了自己——《蜘蛛侠2》《冲浪企鹅》《天降美食》《爱丽丝梦游仙境》——2011 年，工作室连同源代码一起公开发布了 1.0 版本。', '这项工作获得了奥斯卡科学与技术成就奖，行业其余的人完成了其余的事：Nuke、Maya、Blender 和 Unreal Engine 今天都在使用它。', '2019 年，该项目迁至中立之地，成为 Academy Software Foundation 的第二个项目，与 OpenEXR 并列。', '不再有任何单个工作室拥有这台机器；每天使用它的开发者和公司共同掌舵。'], ['2021 年发布的第二版重建了机房：GPU 上更快的处理、以数学方式而非仅用表格描述的变换、按现代管线实际工作方式声明的显示器与视图。', '它对 LUT 格式一视同仁——工作室已有的任何表格，它都能读取。', '它还做了一件悄然激进的事：把现成的配置直接随库一起发布。', '工作室仍然为自己的作品编写自己的配置——但小团队现在可以从内置的 ACES 配置出发，一份精简、一份更完整，并在此基础上成长。', '最后这一点很重要，因为配置是一辆车，而它最重要的货物值得单独一集。', 'OpenColorIO 是管道。', '如今在大多数电影制作中流经它的，是 ACES——而 ACES 就是下一集。']]


PA = [["ਲੀਨੀਅਰ ਰੋਸ਼ਨੀ ਵਿੱਚ ਕੰਪੋਜ਼ਿਟਿੰਗ ਤਾਂ ਹੀ ਕੰਮ ਕਰਦੀ ਹੈ ਜੇ ਲੜੀ ਦਾ ਹਰ ਪ੍ਰੋਗਰਾਮ ਇਸ ਗੱਲ 'ਤੇ ਸਹਿਮਤ ਹੋਵੇ ਕਿ ਨੰਬਰਾਂ ਦਾ ਮਤਲਬ ਕੀ ਹੈ।", "ਇੱਕ ਰੈਂਡਰ ਰੈਂਡਰਰ ਤੋਂ ਨਿਕਲਦਾ ਅਤੇ ਕੰਪੋਜ਼ਿਟਰ, ਪੇਂਟ ਟੂਲ, ਗ੍ਰੇਡਿੰਗ ਸੂਟ ਅਤੇ ਰਿਵਿਊ ਸਕ੍ਰੀਨ ਵਿੱਚੋਂ ਲੰਘਦਾ, ਅਤੇ ਹਰ ਸੌਂਪਣ 'ਤੇ ਕਿਸੇ ਚੀਜ਼ ਨੂੰ ਅੰਦਾਜ਼ਾ ਲਾਉਣਾ ਪੈਂਦਾ।", 'ਉਹੀ ਫਰੇਮ ਇੱਕ ਵਿੰਡੋ ਵਿੱਚ ਸਹੀ ਅਤੇ ਅਗਲੀ ਵਿੱਚ ਗਲਤ ਲੱਗ ਸਕਦਾ ਸੀ, ਅਤੇ ਕੋਈ ਨਹੀਂ ਦੱਸ ਸਕਦਾ ਸੀ ਕਿ ਕਿਹੜੀ ਵਿੰਡੋ ਸੱਚ ਬੋਲ ਰਹੀ ਹੈ।', 'ਸਵੇਰ ਦੇ ਰਿਵਿਊ ਵਿੱਚ ਮਿਲਾਇਆ ਅਸਮਾਨ ਦੁਪਹਿਰ ਤੱਕ ਥੋੜ੍ਹਾ ਵੱਖਰਾ ਅਸਮਾਨ ਹੋ ਸਕਦਾ ਸੀ — ਅਤੇ ਫਰਕ ਕਦੇ ਅਸਮਾਨ ਵਿੱਚ ਨਹੀਂ ਸੀ।', "ਇੱਕ ਮਸ਼ੀਨ 'ਤੇ ਪੇਂਟ ਕੀਤਾ ਟੈਕਸਚਰ ਦੂਜੀ 'ਤੇ ਰੰਗਾਂ ਦੇ ਚੁੱਪਚਾਪ ਖਿਸਕੇ ਨਾਲ ਪਹੁੰਚਦਾ, ਅਤੇ ਇਸ ਦਾ ਹੱਲ ਲੋਕ-ਗਿਆਨ ਸੀ, ਕਲਾਕਾਰ ਤੋਂ ਕਲਾਕਾਰ ਤੱਕ ਅਫਵਾਹ ਵਾਂਗ ਪਹੁੰਚਦਾ।", 'ਹਰ ਸਟੂਡੀਓ ਨੇ ਆਪਣੀ ਗੂੰਦ ਨਾਲ ਖੱਪੇ ਭਰੇ, ਅਤੇ ਗੂੰਦ ਕਦੇ ਸਫਰ ਨਹੀਂ ਕਰਦੀ ਸੀ: ਸ਼ਾਟ ਨੂੰ ਕਿਸੇ ਹੋਰ ਸੰਸਥਾ ਕੋਲ ਭੇਜੋ, ਅਤੇ ਮੁਰੰਮਤ ਮੁੜ ਸ਼ੁਰੂ ਹੋ ਜਾਂਦੀ।', 'ਇੰਡਸਟਰੀ ਨੂੰ ਜੋ ਚਾਹੀਦਾ ਸੀ ਉਹ ਇੱਕ ਹੋਰ ਕਲਰ ਸਪੇਸ ਨਹੀਂ ਸੀ।', 'ਇਸ ਨੂੰ ਇੱਕ ਸਾਂਝੀ ਮਸ਼ੀਨਰੀ ਚਾਹੀਦੀ ਸੀ — ਇੱਕ ਲਾਇਬ੍ਰੇਰੀ ਜੋ ਹਰ ਐਪਲੀਕੇਸ਼ਨ ਆਪਣੇ ਅੰਦਰ ਸਮਾ ਸਕੇ, ਤਾਂ ਜੋ ਕਿਸੇ ਵੀ ਦੋ ਸਪੇਸਾਂ ਵਿਚਕਾਰ ਤਬਦੀਲੀ ਹਰ ਥਾਂ ਇੱਕੋ ਤਬਦੀਲੀ ਹੋਵੇ।', 'ਉਹ ਮਸ਼ੀਨਰੀ ਹੈ OpenColorIO।'], ['OpenColorIO ਦਾ ਦਿਲ ਇੱਕੋ ਇੱਕ ਸਾਦਾ-ਟੈਕਸਟ ਫਾਈਲ ਹੈ: ਕੌਨਫਿਗ — config.ocio।', 'ਇੱਕ ਕੌਨਫਿਗ ਉਹ ਸਭ ਲਿਖਦਾ ਹੈ ਜੋ ਕਿਸੇ ਪ੍ਰੋਡਕਸ਼ਨ ਨੇ ਰੰਗ ਬਾਰੇ ਤੈਅ ਕੀਤਾ ਹੈ।', 'ਇਹ ਖੇਡ ਵਿੱਚ ਸ਼ਾਮਲ ਕਲਰ ਸਪੇਸਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ — ਕੈਮਰਾ ਸਪੇਸ, ਵਰਕਿੰਗ ਸਪੇਸ, ਡਿਸਪਲੇ ਸਪੇਸ — ਅਤੇ ਹਰ ਸਪੇਸ ਲਈ, ਇਸ ਦੇ ਨੰਬਰਾਂ ਦਾ ਮਤਲਬ ਕੀ ਹੈ।', 'ਇਹ ਭੂਮਿਕਾਵਾਂ ਸੌਂਪਦਾ ਹੈ: ਇਹ ਸਪੇਸ ਸੀਨ-ਲੀਨੀਅਰ ਸਪੇਸ ਹੈ, ਉਹ ਰੰਗ ਚੁਣਨ ਲਈ ਹੈ, ਇਹ ਦੂਜੀ ਉਹ ਡੇਟਾ ਰੱਖਦੀ ਹੈ ਜੋ ਬਿਲਕੁਲ ਰੰਗ ਨਹੀਂ ਹੈ।', 'ਇਹ ਉਨ੍ਹਾਂ ਡਿਸਪਲੇਆਂ ਦਾ ਵਰਣਨ ਕਰਦਾ ਹੈ ਜੋ ਸਟੂਡੀਓ ਕੋਲ ਹਨ ਅਤੇ ਹਰ ਡਿਸਪਲੇ ਜੋ ਵਿਊ ਦਿੰਦਾ ਹੈ: ਰਿਵਿਊ ਲਈ ਫਿਲਮ-ਸਟਾਈਲ ਰੈਂਡਰਿੰਗ, ਨੰਬਰ ਜਾਂਚਣ ਲਈ ਲੌਗ ਵਿਊ, ਕੱਚਾ ਵਿਊ ਜੋ ਸੀਨ ਨੂੰ ਅਛੂਤਾ ਦਿਖਾਉਂਦਾ ਹੈ।', 'ਇਹ ਲੁੱਕਸ ਲੈ ਜਾ ਸਕਦਾ ਹੈ — ਨਾਮ ਵਾਲੇ ਰਚਨਾਤਮਕ ਟ੍ਰਾਂਸਫਾਰਮ ਜੋ ਸ਼ੋਅ ਨਾਲ ਸਬੰਧਤ ਹਨ, ਇੱਕ ਸ਼ਾਟ ਨਾਲ ਨਹੀਂ।', 'ਅਤੇ ਇਹ ਕਿਸੇ ਫਾਈਲ ਦੇ ਨਾਮ ਤੋਂ ਉਸ ਦੀ ਸਪੇਸ ਦਾ ਅੰਦਾਜ਼ਾ ਲਾਉਣ ਦੇ ਨਿਯਮ ਰੱਖਦਾ ਹੈ, ਤਾਂ ਜੋ ਲੇਬਲ ਨਾਲ ਆਇਆ ਟੈਕਸਚਰ ਉਵੇਂ ਪੜ੍ਹਿਆ ਜਾਵੇ ਜਿਵੇਂ ਉਹ ਹੋਣ ਦਾ ਦਾਅਵਾ ਕਰਦਾ ਹੈ।', "ਇੱਕ ਐਪਲੀਕੇਸ਼ਨ ਕੌਨਫਿਗ ਲੋਡ ਕਰਦੀ ਹੈ — ਆਮ ਤੌਰ 'ਤੇ ਇੱਕੋ ਇੱਕ ਇਨਵਾਇਰਨਮੈਂਟ ਵੇਰੀਏਬਲ ਦੁਆਰਾ ਇਸ ਵੱਲ ਇਸ਼ਾਰਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ — ਅਤੇ ਉਦੋਂ ਤੋਂ, ਐਪਲੀਕੇਸ਼ਨ ਰੰਗ ਦੇ ਸਵਾਲ ਆਪਣੇ ਆਪ ਤੈਅ ਨਹੀਂ ਕਰਦੀ।", "OpenColorIO ਨੂੰ ਇਸ ਸਪੇਸ ਨੂੰ ਉਸ ਸਪੇਸ ਵਿੱਚ ਬਦਲਣ ਲਈ ਕਹੋ, ਅਤੇ ਇਹ ਮੌਕੇ 'ਤੇ ਹੀ ਟ੍ਰਾਂਸਫਾਰਮਾਂ ਦੀ ਲੜੀ ਕੰਪਾਈਲ ਕਰਦਾ ਹੈ, CPU ਜਾਂ GPU ਲਈ ਅਨੁਕੂਲਿਤ।", 'ਸ਼ੋਅ ਬਦਲੋ, ਅਤੇ ਤੁਸੀਂ ਕੌਨਫਿਗ ਬਦਲਦੇ ਹੋ।', 'ਸਾਫਟਵੇਅਰ ਨਹੀਂ।'], ['OpenColorIO 2003 ਵਿੱਚ, Sony Pictures Imageworks ਦੇ ਅੰਦਰ ਸ਼ੁਰੂ ਹੋਇਆ, ਉਸ ਸਟੂਡੀਓ ਦੇ ਆਪਣੇ ਜਵਾਬ ਵਜੋਂ ਉਸ ਸਮੱਸਿਆ ਦਾ ਜਿਸ ਨਾਲ ਇਹ ਐਪੀਸੋਡ ਖੁੱਲ੍ਹਿਆ।', "ਇਸ ਨੇ ਸਟੂਡੀਓ ਦੀਆਂ ਫਿਲਮਾਂ 'ਤੇ ਆਪਣੀ ਥਾਂ ਕਮਾਈ — Spider-Man 2, Surf's Up, Cloudy with a Chance of Meatballs, Alice in Wonderland — ਅਤੇ 2011 ਵਿੱਚ ਸਟੂਡੀਓ ਨੇ ਸੰਸਕਰਣ 1.0, ਇਸ ਦੇ ਸਰੋਤ ਕੋਡ ਸਮੇਤ, ਖੁੱਲ੍ਹੇ ਤੌਰ 'ਤੇ ਜਾਰੀ ਕੀਤਾ।", "ਇਸ ਕੰਮ ਨੂੰ ਵਿਗਿਆਨਕ ਅਤੇ ਤਕਨੀਕੀ ਪ੍ਰਾਪਤੀ ਲਈ ਅਕੈਡਮੀ ਅਵਾਰਡ ਮਿਲਿਆ, ਅਤੇ ਬਾਕੀ ਇੰਡਸਟਰੀ ਨੇ ਬਾਕੀ ਕੰਮ ਕੀਤਾ: Nuke, Maya, Blender ਅਤੇ Unreal Engine ਸਭ ਅੱਜ ਇਸ 'ਤੇ ਚੱਲਦੇ ਹਨ।", "2019 ਵਿੱਚ ਇਹ ਪ੍ਰੋਜੈਕਟ ਨਿਰਪੱਖ ਜ਼ਮੀਨ 'ਤੇ ਚਲਾ ਗਿਆ, OpenEXR ਦੇ ਨਾਲ-ਨਾਲ Academy Software Foundation ਦਾ ਦੂਜਾ ਪ੍ਰੋਜੈਕਟ ਬਣ ਗਿਆ।", 'ਹੁਣ ਕੋਈ ਇੱਕ ਸਟੂਡੀਓ ਇਸ ਮਸ਼ੀਨਰੀ ਦਾ ਮਾਲਕ ਨਹੀਂ; ਜਿਹੜੇ ਡਿਵੈਲਪਰ ਅਤੇ ਕੰਪਨੀਆਂ ਇਸ ਨੂੰ ਹਰ ਰੋਜ਼ ਵਰਤਦੇ ਹਨ, ਉਹ ਇਸ ਨੂੰ ਇਕੱਠੇ ਚਲਾਉਂਦੇ ਹਨ।'], ["ਸੰਸਕਰਣ ਦੋ, ਜੋ 2021 ਵਿੱਚ ਜਾਰੀ ਹੋਇਆ, ਨੇ ਇੰਜਣ ਰੂਮ ਮੁੜ ਬਣਾਇਆ: GPU 'ਤੇ ਤੇਜ਼ ਪ੍ਰੋਸੈਸਿੰਗ, ਸਿਰਫ ਟੇਬਲਾਂ ਵਜੋਂ ਨਹੀਂ ਸਗੋਂ ਗਣਿਤਿਕ ਤੌਰ 'ਤੇ ਵਰਣਨ ਕੀਤੇ ਟ੍ਰਾਂਸਫਾਰਮ, ਡਿਸਪਲੇ ਅਤੇ ਵਿਊ ਆਧੁਨਿਕ ਪਾਈਪਲਾਈਨਾਂ ਦੇ ਅਸਲ ਕੰਮ ਕਰਨ ਦੇ ਢੰਗ ਨਾਲ ਘੋਸ਼ਿਤ।", 'ਇਹ LUT ਫਾਰਮੈਟਾਂ ਪ੍ਰਤੀ ਉਦਾਸੀਨ ਹੈ — ਜੋ ਵੀ ਟੇਬਲ ਕਿਸੇ ਸਟੂਡੀਓ ਕੋਲ ਪਹਿਲਾਂ ਤੋਂ ਹਨ, ਇਹ ਉਨ੍ਹਾਂ ਨੂੰ ਪੜ੍ਹ ਸਕਦਾ ਹੈ।', 'ਅਤੇ ਇਸ ਨੇ ਕੁਝ ਚੁੱਪਚਾਪ ਕ੍ਰਾਂਤੀਕਾਰੀ ਕੀਤਾ: ਇਸ ਨੇ ਲਾਇਬ੍ਰੇਰੀ ਦੇ ਅੰਦਰ ਹੀ ਮੁਕੰਮਲ ਕੌਨਫਿਗ ਭੇਜੇ।', 'ਇੱਕ ਸਟੂਡੀਓ ਅਜੇ ਵੀ ਆਪਣੇ ਸ਼ੋਅ ਲਈ ਆਪਣਾ ਕੌਨਫਿਗ ਲਿਖਦਾ ਹੈ — ਪਰ ਇੱਕ ਛੋਟੀ ਟੀਮ ਹੁਣ ਬਿਲਟ-ਇਨ ACES ਕੌਨਫਿਗਾਂ ਤੋਂ ਸ਼ੁਰੂ ਕਰ ਸਕਦੀ ਹੈ, ਇੱਕ ਸੰਖੇਪ, ਇੱਕ ਭਰਪੂਰ, ਅਤੇ ਉੱਥੋਂ ਵਧ ਸਕਦੀ ਹੈ।', 'ਉਹ ਆਖਰੀ ਗੱਲ ਮਹੱਤਵਪੂਰਨ ਹੈ, ਕਿਉਂਕਿ ਇੱਕ ਕੌਨਫਿਗ ਇੱਕ ਵਾਹਨ ਹੈ, ਅਤੇ ਇਸ ਦਾ ਸਭ ਤੋਂ ਮਹੱਤਵਪੂਰਨ ਮਾਲ ਆਪਣਾ ਵੱਖਰਾ ਐਪੀਸੋਡ ਹਾਸਲ ਕਰਨ ਦਾ ਹੱਕਦਾਰ ਹੈ।', 'OpenColorIO ਪਲੰਬਿੰਗ ਹੈ।', "ਅੱਜ ਜ਼ਿਆਦਾਤਰ ਫਿਲਮ ਪ੍ਰੋਡਕਸ਼ਨਾਂ 'ਤੇ ਇਸ ਵਿੱਚੋਂ ਜੋ ਵਗਦਾ ਹੈ ਉਹ ਹੈ ACES — ਅਤੇ ACES ਅਗਲਾ ਹੈ।"]]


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
        with open(os.path.join(SUBS, f"opencolorio.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "opencolorio.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Every Tool for Itself', 2: 'One Config to Carry the Answers', 3: 'Born at a Studio, Given to the Industry', 4: 'Version Two, and the Cargo'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is OpenColorIO? ({NAMES[lang]})",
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
