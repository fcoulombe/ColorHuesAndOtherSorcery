"""Subtitles for the Color Pipeline episode — What is a Color Pipeline?

Created Dec 30, 2026, with the episode (Ep161 of the 172-episode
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

Outputs: subtitles/color-pipeline.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/color-pipeline.en.studio.srt (English, pre-shifted by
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


# Color Pipeline (Ep161) subtitle translations — sentence-aligned
# to the English beats (6/6/6/9). Machine drafts for owner review.
# Color Pipeline (Ep161) subtitle translations — sentence-aligned
# to the English beats (7/6/6/7). Machine drafts for owner review.

FR = [['Les mêmes cinq gestes se retrouvent sous chaque outil à gestion de couleur, quel que soit son usage.', "Premièrement, l'outil identifie ce qui entre : quel encodage, et quel espace colorimétrique, les nombres entrants signifient réellement.", "Deuxièmement, il convertit ces nombres dans l'espace de travail, l'unique espace déclaré où tout le travail aura lieu.", 'Troisièmement vient le travail lui-même : étalonnage, rendu, composition, peinture, tout cela fait dans cet espace et dans aucun autre.', "Quatrièmement, quand le travail est terminé, l'outil transforme le résultat pour une sortie particulière, cet écran, ce projecteur, ce fichier.", "Cinquièmement, la sortie est affichée, et seulement alors l'image est terminée.", 'Identifier, convertir, travailler, transformer, afficher : cinq gestes, toujours dans cet ordre.'], ["Entre ces gestes se trouvent les transformées, et les transformées sont la tuyauterie de tout l'ensemble.", "Une transformée d'entrée est la conversion à la porte : elle prend des nombres qui signifient une chose, un encodage de caméra, un encodage d'écran, et les reformule honnêtement dans l'espace de travail.", "Une transformée de sortie est la conversion à la sortie : elle prend les valeurs finies de l'espace de travail et les rend pour un écran précis, avec sa plage, son gamut et sa luminosité.", 'Une transformée peut être des mathématiques : une formule, une courbe, appliquée exactement, de la même façon à chaque fois.', "Ou ce peut être une table précalculée, une table de correspondance, une LUT, où la formule a été échantillonnée à l'avance dans une grille de réponses toutes prêtes.", "Dans les deux cas, le travail est identique : transporter le sens à travers, et ne rien changer d'autre."], ['Un pipeline aussi régulier peut être tenu par des mains très différentes, et les prochains outils de cet appendice le tiennent de trois façons différentes.', "Dans DaVinci Resolve, l'outil d'étalonnage, le pipeline vit sur une page de réglages : des menus qui nomment ce qui entre, où l'étalonnage a lieu, et ce qui sort.", "Dans Blender, l'outil gratuit, il vit dans un menu d'affichage, posé sur une bibliothèque de couleur intégrée au programme lui-même.", "Dans Unreal Engine, c'est un réglage du moteur qui déclare l'espace de travail, plus un plug-in pour les productions qui doivent correspondre exactement à un pipeline de film.", "Trois interfaces, trois tempéraments, un seul diagramme en dessous : les réglages diffèrent, l'architecture non.", 'Apprenez à lire le diagramme, et chaque nouvel outil devient une question de trouver où il garde les mêmes cinq gestes.'], ["Les pipelines échouent d'un petit nombre de façons classiques, et chacune d'elles est un geste fait deux fois, sauté, ou fait sur les mauvais nombres.", "Appliquez une transformée deux fois, et l'image subit la courbe deux fois : le contraste se durcit, et les couleurs dévient.", "Alimentez une texture sans la convertir, ses valeurs encodées pour l'écran lues comme si elles étaient linéaires, et le rendu est discrètement, mathématiquement faux.", "Faites passer des données par une transformée de couleur, une carte de normales, un masque, des nombres qui n'ont jamais été de la couleur, et les données elles-mêmes sont corrompues.", "Ou faites faire un aller-retour au travail par un fichier référencé à l'écran, et les valeurs de scène sont écrêtées à la plage de l'écran : la marge est partie, et aucune transformée ultérieure ne peut la réinventer.", "Les outils à venir sont cinq études de cas pour éviter exactement ces échecs, en commençant par l'outil d'étalonnage.", "Ensuite : Qu'est-ce que le SDR dans DaVinci Resolve ?"]]

ES = [['Los mismos cinco movimientos corren bajo cada herramienta con gestión de color, sea para lo que sea la herramienta.', 'Primero, la herramienta identifica lo que entra: qué codificación, y qué espacio de color, significan realmente los números entrantes.', 'Segundo, convierte esos números al espacio de trabajo, el único espacio declarado donde ocurrirá todo el trabajo.', 'Tercero viene el trabajo mismo: etalonaje, renderizado, composición, pintura, todo hecho en ese espacio y en ningún otro.', 'Cuarto, cuando el trabajo está terminado, la herramienta transforma el resultado para una salida particular, esta pantalla, ese proyector, ese archivo.', 'Quinto, la salida se muestra, y solo entonces la imagen está terminada.', 'Identificar, convertir, trabajar, transformar, mostrar: cinco movimientos, siempre en ese orden.'], ['Entre esos movimientos están las transformaciones, y las transformaciones son la fontanería de todo el conjunto.', 'Una transformación de entrada es la conversión en la puerta: toma números que significan una cosa, una codificación de cámara, una codificación de pantalla, y los reformula honestamente en el espacio de trabajo.', 'Una transformación de salida es la conversión en la salida: toma valores terminados del espacio de trabajo y los renderiza para una pantalla específica, con su rango, su gama y su brillo.', 'Una transformación puede ser matemática: una fórmula, una curva, aplicada exactamente, de la misma manera cada vez.', 'O puede ser una tabla precalculada, una tabla de búsqueda, una LUT, donde la fórmula se muestreó de antemano en una cuadrícula de respuestas listas.', 'De cualquier manera, el trabajo es idéntico: llevar el significado a través, y no cambiar nada más.'], ['Una canalización tan regular puede sostenerse en manos muy distintas, y las siguientes herramientas de este apéndice la sostienen de tres maneras diferentes.', 'En DaVinci Resolve, la herramienta de etalonaje, la canalización vive en una página de ajustes: menús que nombran lo que entra, dónde ocurre el etalonaje y lo que sale.', 'En Blender, la herramienta gratuita, vive en un menú de vista, sobre una biblioteca de color integrada dentro del propio programa.', 'En Unreal Engine, es un ajuste del motor que declara el espacio de trabajo, más un complemento para producciones que deben coincidir exactamente con una canalización de cine.', 'Tres interfaces, tres temperamentos, un diagrama debajo: los ajustes difieren, la arquitectura no.', 'Aprende a leer el diagrama, y cada herramienta nueva se vuelve cuestión de encontrar dónde guarda los mismos cinco movimientos.'], ['Las canalizaciones fallan de un pequeño número de maneras clásicas, y cada una es un movimiento hecho dos veces, saltado, o hecho sobre los números equivocados.', 'Aplica una transformación dos veces, y la imagen recibe la curva dos veces: el contraste se duplica y los colores se desvían.', 'Alimenta una textura sin convertir, sus valores codificados para pantalla leídos como si fueran lineales, y el renderizado es silenciosamente, matemáticamente incorrecto.', 'Haz pasar datos por una transformación de color, un mapa de normales, una máscara, números que nunca fueron color, y los datos mismos se corrompen.', 'O haz que el trabajo haga un viaje de ida y vuelta por un archivo referido a pantalla, y los valores de escena se recortan al rango de la pantalla: el margen se fue, y ninguna transformación posterior puede reinventarlo.', 'Las herramientas que vienen son cinco estudios de caso para evitar exactamente estos fallos, empezando por la herramienta de etalonaje.', 'A continuación: ¿Qué es SDR en DaVinci Resolve?']]

IT = [['Gli stessi cinque movimenti scorrono sotto ogni strumento con gestione del colore, qualunque sia lo scopo dello strumento.', 'Primo, lo strumento identifica ciò che entra: quale codifica, e quale spazio colore, i numeri in arrivo significano realmente.', "Secondo, converte quei numeri nello spazio di lavoro, l'unico spazio dichiarato dove avverrà tutto il lavoro.", 'Terzo viene il lavoro stesso: correzione colore, rendering, compositing, pittura, tutto fatto in quello spazio e in nessun altro.', "Quarto, quando il lavoro è finito, lo strumento trasforma il risultato per un'uscita particolare, questo schermo, quel proiettore, quel file.", "Quinto, l'uscita viene mostrata, e solo allora l'immagine è finita.", "Identificare, convertire, lavorare, trasformare, mostrare: cinque movimenti, sempre in quell'ordine."], ["Tra quei movimenti siedono le trasformazioni, e le trasformazioni sono l'impianto idraulico dell'intero sistema.", 'Una trasformazione di ingresso è la conversione alla porta: prende numeri che significano una cosa, una codifica di camera, una codifica di schermo, e li riformula onestamente nello spazio di lavoro.', "Una trasformazione di uscita è la conversione all'uscita: prende valori finiti dello spazio di lavoro e li rende per uno schermo specifico, con la sua gamma dinamica, il suo gamut e la sua luminosità.", 'Una trasformazione può essere matematica: una formula, una curva, applicata esattamente, allo stesso modo ogni volta.', 'O può essere una tabella precotta, una tabella di ricerca, una LUT, dove la formula è stata campionata in anticipo in una griglia di risposte pronte.', "In entrambi i casi, il lavoro è identico: portare il significato attraverso, e non cambiare nient'altro."], ['Una pipeline così regolare può essere tenuta in mani molto diverse, e i prossimi strumenti di questa appendice la tengono in tre modi diversi.', 'In DaVinci Resolve, lo strumento di correzione colore, la pipeline vive in una pagina di impostazioni: menu che nominano ciò che entra, dove avviene la correzione e ciò che esce.', 'In Blender, lo strumento gratuito, vive in un menu di visualizzazione, sopra una libreria di colore incorporata nel programma stesso.', "In Unreal Engine, è un'impostazione del motore che dichiara lo spazio di lavoro, più un plug-in per le produzioni che devono corrispondere esattamente a una pipeline cinematografica.", "Tre interfacce, tre temperamenti, un diagramma sotto: le impostazioni differiscono, l'architettura no.", 'Impara a leggere il diagramma, e ogni nuovo strumento diventa questione di trovare dove tiene gli stessi cinque movimenti.'], ['Le pipeline falliscono in un piccolo numero di modi classici, e ognuno di essi è un movimento fatto due volte, saltato, o fatto sui numeri sbagliati.', "Applica una trasformazione due volte, e l'immagine subisce la curva due volte: il contrasto raddoppia e i colori deviano.", 'Alimenta una texture senza convertirla, i suoi valori codificati per lo schermo letti come se fossero lineari, e il rendering è silenziosamente, matematicamente sbagliato.', 'Fai passare dati attraverso una trasformazione di colore, una mappa delle normali, una maschera, numeri che non sono mai stati colore, e i dati stessi si corrompono.', 'O fai fare al lavoro un viaggio di andata e ritorno attraverso un file riferito allo schermo, e i valori di scena vengono tagliati alla gamma dello schermo: il margine è sparito, e nessuna trasformazione successiva può reinventarlo.', 'Gli strumenti che seguono sono cinque casi di studio per evitare esattamente questi fallimenti, a partire dallo strumento di correzione colore.', "A seguire: Che cos'è l'SDR in DaVinci Resolve?"]]

PT_BR = [['Os mesmos cinco movimentos correm por baixo de cada ferramenta com gerenciamento de cor, seja a ferramenta para o que for.', 'Primeiro, a ferramenta identifica o que entra: qual codificação, e qual espaço de cor, os números que chegam realmente significam.', 'Segundo, ela converte esses números para o espaço de trabalho, o único espaço declarado onde todo o trabalho vai acontecer.', 'Terceiro vem o trabalho em si: gradação, renderização, composição, pintura, tudo feito nesse espaço e em nenhum outro.', 'Quarto, quando o trabalho está terminado, a ferramenta transforma o resultado para uma saída específica, esta tela, aquele projetor, aquele arquivo.', 'Quinto, a saída é mostrada, e só então a imagem está pronta.', 'Identificar, converter, trabalhar, transformar, exibir: cinco movimentos, sempre nessa ordem.'], ['Entre esses movimentos ficam as transformações, e as transformações são o encanamento de todo o arranjo.', 'Uma transformação de entrada é a conversão na porta: ela pega números que significam uma coisa, uma codificação de câmera, uma codificação de tela, e os reformula honestamente no espaço de trabalho.', 'Uma transformação de saída é a conversão na saída: ela pega valores terminados do espaço de trabalho e os renderiza para uma tela específica, com seu alcance, sua gama e seu brilho.', 'Uma transformação pode ser matemática: uma fórmula, uma curva, aplicada exatamente, do mesmo jeito toda vez.', 'Ou pode ser uma tabela pré-calculada, uma tabela de consulta, uma LUT, onde a fórmula foi amostrada com antecedência numa grade de respostas prontas.', 'De qualquer jeito, o trabalho é idêntico: levar o significado através, e não mudar mais nada.'], ['Um pipeline tão regular pode ser segurado por mãos muito diferentes, e as próximas ferramentas deste apêndice o seguram de três jeitos diferentes.', 'No DaVinci Resolve, a ferramenta de gradação, o pipeline vive numa página de configurações: menus que nomeiam o que entra, onde a gradação acontece e o que sai.', 'No Blender, a ferramenta gratuita, ele vive num menu de visualização, sobre uma biblioteca de cor embutida dentro do próprio programa.', 'Na Unreal Engine, é uma configuração do motor que declara o espaço de trabalho, mais um plug-in para produções que precisam corresponder exatamente a um pipeline de filme.', 'Três interfaces, três temperamentos, um diagrama por baixo: as configurações diferem, a arquitetura não.', 'Aprenda a ler o diagrama, e cada ferramenta nova vira uma questão de encontrar onde ela guarda os mesmos cinco movimentos.'], ['Os pipelines falham de um pequeno número de jeitos clássicos, e cada um deles é um movimento feito duas vezes, pulado, ou feito nos números errados.', 'Aplique uma transformação duas vezes, e a imagem recebe a curva duas vezes: o contraste dobra e as cores desviam.', 'Alimente uma textura sem converter, seus valores codificados para exibição lidos como se fossem lineares, e a renderização fica silenciosamente, matematicamente errada.', 'Passe dados por uma transformação de cor, um mapa de normais, uma máscara, números que nunca foram cor, e os próprios dados são corrompidos.', 'Ou faça o trabalho ir e voltar por um arquivo referido à exibição, e os valores de cena são cortados para o alcance da tela: a margem acabou, e nenhuma transformação posterior pode reinventá-la.', 'As ferramentas a seguir são cinco estudos de caso para evitar exatamente essas falhas, começando pela ferramenta de gradação.', 'A seguir: O que é SDR no DaVinci Resolve?']]

PT_PT = [['Os mesmos cinco movimentos correm por baixo de cada ferramenta com gestão de cor, seja a ferramenta para o que for.', 'Primeiro, a ferramenta identifica o que entra: que codificação, e que espaço de cor, os números que chegam significam realmente.', 'Segundo, converte esses números para o espaço de trabalho, o único espaço declarado onde todo o trabalho irá acontecer.', 'Terceiro vem o trabalho em si: etalonagem, renderização, composição, pintura, tudo feito nesse espaço e em nenhum outro.', 'Quarto, quando o trabalho está terminado, a ferramenta transforma o resultado para uma saída particular, este ecrã, aquele projector, aquele ficheiro.', 'Quinto, a saída é mostrada, e só então a imagem está terminada.', 'Identificar, converter, trabalhar, transformar, mostrar: cinco movimentos, sempre por essa ordem.'], ['Entre esses movimentos estão as transformações, e as transformações são a canalização de todo o conjunto.', 'Uma transformação de entrada é a conversão à porta: pega em números que significam uma coisa, uma codificação de câmara, uma codificação de ecrã, e reformula-os honestamente no espaço de trabalho.', 'Uma transformação de saída é a conversão à saída: pega em valores terminados do espaço de trabalho e renderiza-os para um ecrã específico, com a sua gama, o seu gamut e o seu brilho.', 'Uma transformação pode ser matemática: uma fórmula, uma curva, aplicada exactamente, da mesma maneira de cada vez.', 'Ou pode ser uma tabela pré-calculada, uma tabela de consulta, uma LUT, onde a fórmula foi amostrada antecipadamente numa grelha de respostas prontas.', 'De qualquer das maneiras, o trabalho é idêntico: transportar o significado através, e não alterar mais nada.'], ['Um pipeline tão regular pode ser segurado por mãos muito diferentes, e as ferramentas seguintes deste apêndice seguram-no de três maneiras diferentes.', 'No DaVinci Resolve, a ferramenta de etalonagem, o pipeline vive numa página de definições: menus que nomeiam o que entra, onde a etalonagem acontece e o que sai.', 'No Blender, a ferramenta gratuita, vive num menu de vista, assente sobre uma biblioteca de cor incorporada no próprio programa.', 'No Unreal Engine, é uma definição do motor que declara o espaço de trabalho, mais um plug-in para produções que têm de corresponder exactamente a um pipeline de filme.', 'Três interfaces, três temperamentos, um diagrama por baixo: as definições diferem, a arquitectura não.', 'Aprenda-se a ler o diagrama, e cada ferramenta nova torna-se uma questão de encontrar onde ela guarda os mesmos cinco movimentos.'], ['Os pipelines falham de um pequeno número de maneiras clássicas, e cada uma delas é um movimento feito duas vezes, saltado, ou feito sobre os números errados.', 'Aplique-se uma transformação duas vezes, e a imagem recebe a curva duas vezes: o contraste duplica e as cores desviam-se.', 'Alimente-se uma textura sem a converter, os seus valores codificados para o ecrã lidos como se fossem lineares, e a renderização fica silenciosamente, matematicamente errada.', 'Façam-se passar dados por uma transformação de cor, um mapa de normais, uma máscara, números que nunca foram cor, e os próprios dados ficam corrompidos.', 'Ou faça-se o trabalho ir e voltar por um ficheiro referido ao ecrã, e os valores de cena são cortados para a gama do ecrã: a margem desapareceu, e nenhuma transformação posterior a pode reinventar.', 'As ferramentas que se seguem são cinco estudos de caso para evitar exactamente estas falhas, a começar pela ferramenta de etalonagem.', 'Segue-se: O que é o SDR no DaVinci Resolve?']]

ZH = [['同样的五个步骤运行在每一个色彩管理工具之下，不管这个工具是做什么的。', '第一，工具识别输入的是什么：进来的数字实际上意味着哪种编码、哪个色彩空间。', '第二，它把这些数字转换到工作空间，那个声明好的、所有工作都将发生的唯一空间。', '第三是工作本身：调色、渲染、合成、绘制，全都在那个空间里完成，不在别处。', '第四，当工作完成时，工具把结果为某个特定输出做变换，这块屏幕、那台投影仪、那个文件。', '第五，输出被显示出来，直到这时画面才算完成。', '识别、转换、工作、变换、显示：五个步骤，永远按这个顺序。'], ['在这些步骤之间的是变换，变换是整个结构的管道。', '输入变换是门口的转换：它接收意味着一种东西的数字，一种相机编码、一种显示编码，并把它们诚实地重新表述到工作空间里。', '输出变换是出口的转换：它接收工作空间里完成的值，并为一块特定屏幕渲染它们，带着那块屏幕的范围、色域和亮度。', '变换可以是数学：一个公式、一条曲线，被精确地应用，每次都以同样的方式。', '或者它可以是一张烘焙好的表，一张查找表，一张 LUT，公式被预先采样成一张现成答案的网格。', '无论哪种方式，工作都是相同的：把含义带过去，别的不改。'], ['如此规整的管线可以被非常不同的手握住，本附录接下来的工具以三种不同的方式握住它。', '在 DaVinci Resolve 这个调色工具里，管线住在一个设置页面上：菜单命名什么进来、调色在哪里发生、什么出去。', '在 Blender 这个免费工具里，它住在一个视图菜单里，坐落在程序内部嵌入的一个色彩库之上。', '在 Unreal Engine 里，它是一个声明工作空间的引擎设置，外加一个供必须与电影管线精确匹配的制作使用的插件。', '三种界面，三种脾气，下面是同一张图：设置不同，架构不变。', '学会读这张图，每一个新工具都变成找到它把同样的五个步骤放在哪里的问题。'], ['管线以少数几种经典方式失败，每一种都是某一步被做了两次、被跳过、或被用在了错误的数字上。', '把一个变换应用两次，画面就承受两次曲线：对比度加倍，颜色偏移。', '把一张纹理未经转换地喂进去，它为显示编码的值被当作线性值来读，渲染就悄悄地、数学上错了。', '让数据通过一个色彩变换，一张法线贴图、一张遮罩，从来就不是颜色的数字，数据本身就被损坏了。', '或者让作品通过一个显示参考文件往返一趟，场景值被裁剪到显示范围：余量没了，之后的任何变换都无法把它重新发明出来。', '接下来的工具是五个避免恰恰这些失败的案例研究，从调色工具开始。', '接下来：什么是 DaVinci Resolve 中的 SDR？']]

PA = [['ਉਹੀ ਪੰਜ ਚਾਲਾਂ ਹਰ ਰੰਗ-ਪ੍ਰਬੰਧਿਤ ਟੂਲ ਦੇ ਹੇਠਾਂ ਚੱਲਦੀਆਂ ਹਨ, ਟੂਲ ਭਾਵੇਂ ਕਿਸੇ ਵੀ ਕੰਮ ਲਈ ਹੋਵੇ।', 'ਪਹਿਲਾਂ, ਟੂਲ ਪਛਾਣਦਾ ਹੈ ਕਿ ਕੀ ਆਉਂਦਾ ਹੈ: ਕਿਹੜੀ ਏਨਕੋਡਿੰਗ, ਅਤੇ ਕਿਹੜੀ ਰੰਗ ਸਪੇਸ, ਆਉਣ ਵਾਲੇ ਨੰਬਰ ਅਸਲ ਵਿੱਚ ਮਤਲਬ ਰੱਖਦੇ ਹਨ।', 'ਦੂਜਾ, ਇਹ ਉਹਨਾਂ ਨੰਬਰਾਂ ਨੂੰ ਵਰਕਿੰਗ ਸਪੇਸ ਵਿੱਚ ਬਦਲਦਾ ਹੈ, ਉਹ ਇੱਕ ਘੋਸ਼ਿਤ ਸਪੇਸ ਜਿੱਥੇ ਸਾਰਾ ਕੰਮ ਹੋਵੇਗਾ।', 'ਤੀਜਾ ਆਉਂਦਾ ਹੈ ਕੰਮ ਆਪ: ਗਰੇਡਿੰਗ, ਰੈਂਡਰਿੰਗ, ਕੰਪੋਜ਼ਿਟਿੰਗ, ਪੇਂਟਿੰਗ, ਸਭ ਕੁਝ ਉਸ ਸਪੇਸ ਵਿੱਚ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਹੋਰ ਕਿਤੇ ਨਹੀਂ।', 'ਚੌਥਾ, ਜਦੋਂ ਕੰਮ ਖਤਮ ਹੋ ਜਾਂਦਾ ਹੈ, ਟੂਲ ਨਤੀਜੇ ਨੂੰ ਇੱਕ ਖਾਸ ਆਉਟਪੁੱਟ ਲਈ ਬਦਲਦਾ ਹੈ, ਇਹ ਸਕ੍ਰੀਨ, ਉਹ ਪ੍ਰੋਜੈਕਟਰ, ਉਹ ਫਾਈਲ।', 'ਪੰਜਵਾਂ, ਆਉਟਪੁੱਟ ਦਿਖਾਇਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਸਿਰਫ਼ ਤਦ ਹੀ ਤਸਵੀਰ ਪੂਰੀ ਹੁੰਦੀ ਹੈ।', 'ਪਛਾਣੋ, ਬਦਲੋ, ਕੰਮ ਕਰੋ, ਬਦਲੋ, ਦਿਖਾਓ: ਪੰਜ ਚਾਲਾਂ, ਹਮੇਸ਼ਾ ਉਸੇ ਕ੍ਰਮ ਵਿੱਚ।'], ['ਉਹਨਾਂ ਚਾਲਾਂ ਦੇ ਵਿਚਕਾਰ ਟ੍ਰਾਂਸਫਾਰਮ ਬੈਠਦੇ ਹਨ, ਅਤੇ ਟ੍ਰਾਂਸਫਾਰਮ ਪੂਰੇ ਪ੍ਰਬੰਧ ਦੀ ਨਾਲੀ-ਪ੍ਰਣਾਲੀ ਹਨ।', "ਇੱਕ ਇਨਪੁੱਟ ਟ੍ਰਾਂਸਫਾਰਮ ਦਰਵਾਜ਼ੇ 'ਤੇ ਹੋਣ ਵਾਲੀ ਤਬਦੀਲੀ ਹੈ: ਇਹ ਉਹ ਨੰਬਰ ਲੈਂਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਦਾ ਮਤਲਬ ਇੱਕ ਚੀਜ਼ ਹੈ, ਇੱਕ ਕੈਮਰਾ ਏਨਕੋਡਿੰਗ, ਇੱਕ ਡਿਸਪਲੇ ਏਨਕੋਡਿੰਗ, ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਵਰਕਿੰਗ ਸਪੇਸ ਵਿੱਚ ਇਮਾਨਦਾਰੀ ਨਾਲ ਮੁੜ ਦੱਸਦਾ ਹੈ।", "ਇੱਕ ਆਉਟਪੁੱਟ ਟ੍ਰਾਂਸਫਾਰਮ ਨਿਕਾਸ 'ਤੇ ਹੋਣ ਵਾਲੀ ਤਬਦੀਲੀ ਹੈ: ਇਹ ਵਰਕਿੰਗ ਸਪੇਸ ਦੇ ਮੁੱਕਮਲ ਮੁੱਲ ਲੈਂਦਾ ਹੈ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਇੱਕ ਖਾਸ ਸਕ੍ਰੀਨ ਲਈ ਰੈਂਡਰ ਕਰਦਾ ਹੈ, ਉਸ ਦੀ ਰੇਂਜ, ਉਸ ਦੇ ਗੈਮਟ ਅਤੇ ਉਸ ਦੀ ਚਮਕ ਨਾਲ।", 'ਇੱਕ ਟ੍ਰਾਂਸਫਾਰਮ ਗਣਿਤ ਹੋ ਸਕਦਾ ਹੈ: ਇੱਕ ਫਾਰਮੂਲਾ, ਇੱਕ ਕਰਵ, ਬਿਲਕੁਲ ਲਾਗੂ ਕੀਤਾ ਗਿਆ, ਹਰ ਵਾਰ ਉਸੇ ਤਰ੍ਹਾਂ।', 'ਜਾਂ ਇਹ ਇੱਕ ਪੱਕੀ ਹੋਈ ਟੇਬਲ ਹੋ ਸਕਦੀ ਹੈ, ਇੱਕ ਲੁੱਕ-ਅੱਪ ਟੇਬਲ, ਇੱਕ LUT, ਜਿੱਥੇ ਫਾਰਮੂਲਾ ਪਹਿਲਾਂ ਤੋਂ ਤਿਆਰ ਜਵਾਬਾਂ ਦੇ ਗਰਿੱਡ ਵਿੱਚ ਨਮੂਨਾ ਲਿਆ ਗਿਆ ਹੈ।', 'ਕਿਸੇ ਵੀ ਤਰ੍ਹਾਂ, ਕੰਮ ਇੱਕੋ ਹੈ: ਮਤਲਬ ਨੂੰ ਪਾਰ ਲੈ ਜਾਓ, ਅਤੇ ਹੋਰ ਕੁਝ ਨਾ ਬਦਲੋ।'], ['ਇੰਨੀ ਨਿਯਮਤ ਪਾਈਪਲਾਈਨ ਬਹੁਤ ਵੱਖਰੇ ਹੱਥਾਂ ਵਿੱਚ ਰੱਖੀ ਜਾ ਸਕਦੀ ਹੈ, ਅਤੇ ਇਸ ਅੰਤਿਕਾ ਦੇ ਅਗਲੇ ਟੂਲ ਇਸ ਨੂੰ ਤਿੰਨ ਵੱਖਰੇ ਤਰੀਕਿਆਂ ਨਾਲ ਰੱਖਦੇ ਹਨ।', "DaVinci Resolve ਵਿੱਚ, ਗਰੇਡਿੰਗ ਟੂਲ ਵਿੱਚ, ਪਾਈਪਲਾਈਨ ਇੱਕ ਸੈਟਿੰਗਜ਼ ਪੇਜ 'ਤੇ ਰਹਿੰਦੀ ਹੈ: ਮੀਨੂ ਜੋ ਦੱਸਦੇ ਹਨ ਕਿ ਕੀ ਆਉਂਦਾ ਹੈ, ਗਰੇਡਿੰਗ ਕਿੱਥੇ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਕੀ ਬਾਹਰ ਜਾਂਦਾ ਹੈ।", 'Blender ਵਿੱਚ, ਮੁਫ਼ਤ ਟੂਲ ਵਿੱਚ, ਇਹ ਇੱਕ ਵਿਊ ਮੀਨੂ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ, ਪ੍ਰੋਗਰਾਮ ਦੇ ਅੰਦਰ ਹੀ ਸ਼ਾਮਲ ਇੱਕ ਰੰਗ ਲਾਇਬ੍ਰੇਰੀ ਦੇ ਉੱਪਰ ਬੈਠੀ।', 'Unreal Engine ਵਿੱਚ, ਇਹ ਇੱਕ ਇੰਜਣ ਸੈਟਿੰਗ ਹੈ ਜੋ ਵਰਕਿੰਗ ਸਪੇਸ ਘੋਸ਼ਿਤ ਕਰਦੀ ਹੈ, ਅਤੇ ਨਾਲ ਇੱਕ ਪਲੱਗ-ਇਨ ਉਹਨਾਂ ਪ੍ਰੋਡਕਸ਼ਨਾਂ ਲਈ ਜਿਨ੍ਹਾਂ ਨੂੰ ਫਿਲਮ ਪਾਈਪਲਾਈਨ ਨਾਲ ਬਿਲਕੁਲ ਮੇਲ ਖਾਣਾ ਚਾਹੀਦਾ ਹੈ।', 'ਤਿੰਨ ਇੰਟਰਫੇਸ, ਤਿੰਨ ਸੁਭਾਅ, ਹੇਠਾਂ ਇੱਕ ਡਾਇਗ੍ਰਾਮ: ਸੈਟਿੰਗਜ਼ ਵੱਖਰੀਆਂ ਹਨ, ਬਣਤਰ ਨਹੀਂ।', 'ਡਾਇਗ੍ਰਾਮ ਨੂੰ ਪੜ੍ਹਨਾ ਸਿੱਖੋ, ਅਤੇ ਹਰ ਨਵਾਂ ਟੂਲ ਇਹ ਲੱਭਣ ਦਾ ਮਾਮਲਾ ਬਣ ਜਾਂਦਾ ਹੈ ਕਿ ਇਹ ਉਹੀ ਪੰਜ ਚਾਲਾਂ ਕਿੱਥੇ ਰੱਖਦਾ ਹੈ।'], ["ਪਾਈਪਲਾਈਨਾਂ ਥੋੜ੍ਹੀਆਂ ਜਿਹੀਆਂ ਕਲਾਸਿਕ ਤਰੀਕਿਆਂ ਨਾਲ ਫੇਲ੍ਹ ਹੁੰਦੀਆਂ ਹਨ, ਅਤੇ ਉਹਨਾਂ ਵਿੱਚੋਂ ਹਰ ਇੱਕ ਇੱਕ ਚਾਲ ਹੈ ਜੋ ਦੋ ਵਾਰ ਕੀਤੀ ਗਈ, ਛੱਡੀ ਗਈ, ਜਾਂ ਗਲਤ ਨੰਬਰਾਂ 'ਤੇ ਕੀਤੀ ਗਈ।", 'ਇੱਕ ਟ੍ਰਾਂਸਫਾਰਮ ਦੋ ਵਾਰ ਲਾਗੂ ਕਰੋ, ਅਤੇ ਤਸਵੀਰ ਕਰਵ ਨੂੰ ਦੋ ਵਾਰ ਲੈਂਦੀ ਹੈ: ਕੰਟ੍ਰਾਸਟ ਦੁੱਗਣਾ ਹੋ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਰੰਗ ਭਟਕ ਜਾਂਦੇ ਹਨ।', "ਇੱਕ ਟੈਕਸਚਰ ਨੂੰ ਬਿਨਾਂ ਬਦਲੇ ਖੁਆਓ, ਉਸ ਦੇ ਡਿਸਪਲੇ-ਏਨਕੋਡ ਕੀਤੇ ਮੁੱਲ ਇਸ ਤਰ੍ਹਾਂ ਪੜ੍ਹੇ ਜਾਂਦੇ ਹਨ ਜਿਵੇਂ ਉਹ ਲੀਨੀਅਰ ਹੋਣ, ਅਤੇ ਰੈਂਡਰ ਚੁੱਪਚਾਪ, ਗਣਿਤਕ ਤੌਰ 'ਤੇ ਗਲਤ ਹੁੰਦਾ ਹੈ।", 'ਡੇਟਾ ਨੂੰ ਇੱਕ ਰੰਗ ਟ੍ਰਾਂਸਫਾਰਮ ਵਿੱਚੋਂ ਲੰਘਾਓ, ਇੱਕ ਨਾਰਮਲ ਮੈਪ, ਇੱਕ ਮਾਸਕ, ਉਹ ਨੰਬਰ ਜੋ ਕਦੇ ਰੰਗ ਸਨ ਹੀ ਨਹੀਂ, ਅਤੇ ਡੇਟਾ ਆਪ ਹੀ ਖਰਾਬ ਹੋ ਜਾਂਦਾ ਹੈ।', 'ਜਾਂ ਕੰਮ ਨੂੰ ਇੱਕ ਡਿਸਪਲੇ-ਰੈਫਰਡ ਫਾਈਲ ਵਿੱਚੋਂ ਆਉਣ-ਜਾਣ ਕਰਾਓ, ਅਤੇ ਸੀਨ ਮੁੱਲ ਡਿਸਪਲੇ ਰੇਂਜ ਤੱਕ ਕੱਟੇ ਜਾਂਦੇ ਹਨ: ਖਾਲੀ ਥਾਂ ਖਤਮ ਹੋ ਗਈ, ਅਤੇ ਕੋਈ ਬਾਅਦ ਵਾਲਾ ਟ੍ਰਾਂਸਫਾਰਮ ਇਸ ਨੂੰ ਮੁੜ ਨਹੀਂ ਬਣਾ ਸਕਦਾ।', 'ਅੱਗੇ ਵਾਲੇ ਟੂਲ ਇਹਨਾਂ ਹੀ ਅਸਫਲਤਾਵਾਂ ਤੋਂ ਬਚਣ ਦੇ ਪੰਜ ਕੇਸ ਅਧਿਐਨ ਹਨ, ਗਰੇਡਿੰਗ ਟੂਲ ਤੋਂ ਸ਼ੁਰੂ ਕਰਕੇ।', 'ਅੱਗੇ: DaVinci Resolve ਵਿੱਚ SDR ਕੀ ਹੈ?']]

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
        with open(os.path.join(SUBS, f"color-pipeline.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "color-pipeline.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Same Five Moves', 2: 'Transforms Are the Plumbing', 3: 'Three Ways to Hold the Same Pipeline', 4: 'When Pipelines Break'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Color Pipeline? ({NAMES[lang]})",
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
