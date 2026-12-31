"""Subtitles for the Substance Painter SDR episode — What is SDR in Substance Painter?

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

Outputs: subtitles/substance-painter-sdr.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/substance-painter-sdr.en.studio.srt (English, pre-shifted by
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


# Substance Painter SDR (Ep170) subtitle translations — sentence-aligned
# to the English beats (6/6/6/9). Machine drafts for owner review.
FR = [["C'est dans Substance Painter que les surfaces d'un modèle reçoivent leur couleur : la peinture usée d'une machine, la rouille sur ses bords, le rouge exact d'un boîtier en plastique.", "Le peintre choisit cette couleur à l'œil, sur un moniteur, en regardant la fenêtre d'affichage.", "Mais la texture ne reste pas dans Painter.", "Elle est exportée, chargée dans un moteur de rendu, et éclairée par des lumières que le peintre n'a jamais vues.", "Les nombres choisis sous une interprétation sont donc dépensés sous une autre.", "Si les deux programmes ne s'accordent pas sur ce que les valeurs signifient, le rouge qui a été approuvé n'est pas le rouge qui est rendu.", "Ce désaccord — silencieux, et intégré à chaque transfert — est le problème que la gestion des couleurs existe pour éliminer."], ["Pendant la plus grande partie de sa vie, Painter a fait une seule hypothèse fixe, et elle est conservée aujourd'hui sous la forme d'un moteur appelé Legacy — toujours celui par défaut.", "Sous Legacy, la gestion des couleurs est prédéfinie : les textures de couleur sont lues en sRGB, et le travail se fait en sRGB linéaire, avec une correction gamma appliquée selon les règles intégrées du programme lui-même.", "Il n'y a aucune configuration à lire, et aucun fichier qui déclare ce que les nombres signifient ; l'hypothèse est simplement intégrée en dur.", "Pour un peintre travaillant seul, finissant sur le même genre d'écran, cela suffisait.", "Mais dès qu'une texture voyage — vers un pipeline de film, un moteur de jeu, le moteur de rendu d'un autre studio — une hypothèse ne peut pas voyager avec elle.", "Une déclaration, elle, le peut."], ["Cela a changé en novembre deux mille vingt et un, quand Painter sept point quatre est arrivé avec OCIO — la version deux de la bibliothèque de configuration ouverte par laquelle cet appendice se termine.", "À partir de cette version, un projet choisit son moteur de gestion des couleurs : Legacy, OCIO, ou l'ACE propre à Adobe.", "Choisissez OCIO, et le projet travaille à partir d'une configuration : Adobe en fournit une appelée Substance, dont l'espace de travail est linéaire ; deux configurations ACES — un point zéro point trois, et un point deux — dont l'espace de travail est ACEScg ; ou une configuration personnalisée propre au studio.", "Et la configuration choisie est stockée à l'intérieur du projet, dans son fichier config.ocio — la déclaration voyage avec le travail, ce qui est exactement ce que Legacy ne pouvait pas faire."], ["Les canaux de Painter sont triés à l'avance en deux sortes.", "Les canaux de couleur — couleur de base, diffus, couleur de revêtement, couleur de dispersion, couleur transmissive — sont gérés en couleur : les transformations s'appliquent, parce que leurs nombres sont de la couleur.", "Le reste, ce sont des données : rugosité, métallicité, la carte de normales, l'occlusion ambiante.", "Aucune transformation de couleur ne les touche jamais, parce qu'une valeur de rugosité n'est pas une couleur qui attend d'être réinterprétée.", "La fenêtre d'affichage, elle aussi, montre le travail à travers une transformation d'affichage qui peut être changée pour chaque vue.", "Et à l'exportation, l'espace colorimétrique de chaque texture est réglé par profondeur de bits — et le mot-clé $colorSpace peut tamponner cet espace directement dans le nom du fichier exporté, si bien que le fichier annonce lui-même sa signification.", "Ensuite, le même peintre avec les lumières poussées à fond : Qu'est-ce que le HDR dans Substance Painter ?"]]

ES = [["Substance Painter es donde las superficies de un modelo reciben su color: la pintura desgastada de una máquina, el óxido en sus bordes, el rojo exacto de una carcasa de plástico.", "El pintor elige ese color a ojo, en un monitor, mirando la ventana gráfica.", "Pero la textura no se queda en Painter.", "Se exporta, se carga en un renderizador, y la iluminan luces que el pintor nunca vio.", "Así que los números elegidos bajo una interpretación se gastan bajo otra.", "Si los dos programas no se ponen de acuerdo sobre lo que significan los valores, el rojo que se aprobó no es el rojo que se renderiza.", "Ese desacuerdo — silencioso, e incorporado en cada entrega — es el problema que la gestión del color existe para eliminar."], ["Durante la mayor parte de su vida, Painter hizo una única suposición fija, y hoy se conserva como un motor llamado Legacy — todavía el predeterminado.", "Con Legacy, la gestión del color está predefinida: las texturas de color se leen como sRGB, y el trabajo ocurre en sRGB lineal, con la corrección gamma aplicada por las propias reglas integradas del programa.", "No hay ninguna configuración que leer, ni ningún archivo que declare lo que significan los números; la suposición viene simplemente incorporada.", "Para un pintor que trabaja solo, terminando en el mismo tipo de pantalla, eso bastaba.", "Pero en el momento en que una textura viaja — a una canalización de cine, a un motor de juego, al renderizador de otro estudio — una suposición no puede viajar con ella.", "Una declaración sí puede."], ["Eso cambió en noviembre de dos mil veintiuno, cuando llegó Painter siete punto cuatro llevando OCIO — la versión dos de la biblioteca de configuración abierta con la que termina este apéndice.", "Desde esa versión, un proyecto elige su motor de gestión del color: Legacy, OCIO, o el ACE propio de Adobe.", "Elige OCIO, y el proyecto trabaja desde una configuración: Adobe incluye una llamada Substance, cuyo espacio de trabajo es lineal; dos configuraciones ACES — uno punto cero punto tres, y uno punto dos — cuyo espacio de trabajo es ACEScg; o una configuración personalizada del propio estudio.", "Y la configuración elegida se guarda dentro del proyecto, en su archivo config.ocio — la declaración viaja con el trabajo, que es exactamente lo que Legacy no podía hacer."], ["Los canales de Painter se ordenan de antemano en dos tipos.", "Los canales de color — color base, difuso, color de recubrimiento, color de dispersión, color transmisivo — tienen gestión del color: las transformaciones se aplican, porque sus números son color.", "El resto son datos: rugosidad, metalicidad, el mapa de normales, la oclusión ambiental.", "Ninguna transformación de color los toca nunca, porque un valor de rugosidad no es un color esperando a ser reinterpretado.", "La ventana gráfica, también, muestra el trabajo a través de una transformación de visualización que se puede cambiar por vista.", "Y al exportar, el espacio de color de cada textura se ajusta por profundidad de bits — y la palabra clave $colorSpace puede estampar ese espacio directamente en el nombre del archivo exportado, para que el archivo anuncie su propio significado.", "A continuación, el mismo pintor con las luces subidas al máximo: ¿Qué es el HDR en Substance Painter?"]]

IT = [["Substance Painter è dove le superfici di un modello ricevono il loro colore: la vernice consumata di una macchina, la ruggine sui suoi bordi, il rosso esatto di un involucro di plastica.", "Il pittore sceglie quel colore a occhio, su un monitor, guardando la vista.", "Ma la texture non resta in Painter.", "Viene esportata, caricata in un renderer, e illuminata da luci che il pittore non ha mai visto.", "Così i numeri scelti sotto un'interpretazione vengono spesi sotto un'altra.", "Se i due programmi non sono d'accordo su che cosa significano i valori, il rosso che è stato approvato non è il rosso che viene renderizzato.", "Quel disaccordo — silenzioso, e incorporato in ogni passaggio di mano — è il problema che la gestione del colore esiste per rimuovere."], ["Per gran parte della sua vita, Painter ha fatto un'unica assunzione fissa, ed è conservata oggi come un motore chiamato Legacy — ancora quello predefinito.", "Con Legacy, la gestione del colore è predefinita: le texture di colore vengono lette come sRGB, e il lavoro avviene in sRGB lineare, con la correzione gamma applicata dalle regole integrate del programma stesso.", "Non c'è nessuna configurazione da leggere, e nessun file che dichiari che cosa significano i numeri; l'assunzione è semplicemente incorporata in modo permanente.", "Per un pittore che lavora da solo, finendo sullo stesso tipo di schermo, bastava.", "Ma nel momento in cui una texture viaggia — verso una pipeline cinematografica, un motore di gioco, il renderer di un altro studio — un'assunzione non può viaggiare con lei.", "Una dichiarazione sì."], ["La cosa è cambiata nel novembre duemilaventuno, quando è arrivato Painter sette punto quattro portando con sé OCIO — la versione due della libreria di configurazione aperta con cui si chiude questa appendice.", "Da quella versione, un progetto sceglie il suo motore di gestione del colore: Legacy, OCIO, o l'ACE propria di Adobe.", "Scegli OCIO, e il progetto lavora a partire da una configurazione: Adobe ne fornisce una chiamata Substance, il cui spazio di lavoro è lineare; due configurazioni ACES — uno punto zero punto tre, e uno punto due — il cui spazio di lavoro è ACEScg; o una configurazione personalizzata dello studio stesso.", "E la configurazione scelta è memorizzata dentro il progetto, nel suo file config.ocio — la dichiarazione viaggia con il lavoro, che è esattamente ciò che Legacy non poteva fare."], ["I canali di Painter sono ordinati in anticipo in due tipi.", "I canali di colore — colore base, diffuso, colore del rivestimento, colore di scattering, colore trasmissivo — sono gestiti nel colore: le trasformazioni si applicano, perché i loro numeri sono colore.", "Il resto sono dati: rugosità, metallicità, la mappa delle normali, l'occlusione ambientale.", "Nessuna trasformazione di colore li tocca mai, perché un valore di rugosità non è un colore in attesa di essere reinterpretato.", "Anche la vista mostra il lavoro attraverso una trasformazione di visualizzazione che può essere cambiata per ogni vista.", "E all'esportazione, lo spazio colore di ogni texture è impostato per profondità di bit — e la parola chiave $colorSpace può timbrare quello spazio direttamente nel nome del file esportato, così il file annuncia il proprio significato.", "Poi, lo stesso pittore con le luci alzate al massimo: Che cos'è l'HDR in Substance Painter?"]]

PT_BR = [["O Substance Painter é onde as superfícies de um modelo ganham sua cor: a tinta desgastada de uma máquina, a ferrugem nas bordas, o vermelho exato de uma carcaça de plástico.", "O pintor escolhe essa cor a olho, num monitor, olhando a viewport.", "Mas a textura não fica no Painter.", "Ela é exportada, carregada num renderizador, e iluminada por luzes que o pintor nunca viu.", "Então os números escolhidos sob uma interpretação são gastos sob outra.", "Se os dois programas discordam sobre o que os valores significam, o vermelho que foi aprovado não é o vermelho que renderiza.", "Essa discordância — silenciosa, e embutida em cada entrega — é o problema que o gerenciamento de cores existe para remover."], ["Durante a maior parte da sua vida, o Painter fez uma única suposição fixa, e ela é preservada hoje como um motor chamado Legacy — ainda o padrão.", "No Legacy, o gerenciamento de cores é predefinido: as texturas de cor são lidas como sRGB, e o trabalho acontece em sRGB linear, com a correção gama aplicada pelas próprias regras embutidas do programa.", "Não há configuração para ler, nem arquivo que declare o que os números significam; a suposição está simplesmente gravada ali dentro.", "Para um pintor trabalhando sozinho, terminando no mesmo tipo de tela, isso bastava.", "Mas no momento em que uma textura viaja — para um pipeline de filme, um motor de jogo, o renderizador de outro estúdio — uma suposição não pode viajar com ela.", "Uma declaração pode."], ["Isso mudou em novembro de dois mil e vinte e um, quando o Painter sete ponto quatro chegou trazendo o OCIO — a versão dois da biblioteca de configuração aberta com a qual este apêndice termina.", "A partir dessa versão, um projeto escolhe seu motor de gerenciamento de cores: Legacy, OCIO, ou o ACE da própria Adobe.", "Escolha o OCIO, e o projeto trabalha a partir de uma configuração: a Adobe fornece uma chamada Substance, cujo espaço de trabalho é linear; duas configurações ACES — um ponto zero ponto três, e um ponto dois — cujo espaço de trabalho é ACEScg; ou uma configuração personalizada do próprio estúdio.", "E a configuração escolhida fica guardada dentro do projeto, no seu arquivo config.ocio — a declaração viaja com o trabalho, que é exatamente o que o Legacy não conseguia fazer."], ["Os canais do Painter são separados de antemão em dois tipos.", "Os canais de cor — cor base, difuso, cor de revestimento, cor de dispersão, cor transmissiva — têm gerenciamento de cor: as transformações se aplicam, porque os números deles são cor.", "O resto é dado: rugosidade, metalicidade, o mapa de normais, a oclusão ambiente.", "Nenhuma transformação de cor jamais toca neles, porque um valor de rugosidade não é uma cor esperando para ser reinterpretada.", "A viewport, também, mostra o trabalho através de uma transformação de exibição que pode ser trocada por vista.", "E na exportação, o espaço de cor de cada textura é definido por profundidade de bits — e a palavra-chave $colorSpace pode carimbar esse espaço direto no nome do arquivo exportado, para que o arquivo anuncie o próprio significado.", "A seguir, o mesmo pintor com as luzes ligadas no máximo: O que é o HDR no Substance Painter?"]]

PT_PT = [["É no Substance Painter que as superfícies de um modelo recebem a sua cor: a tinta gasta de uma máquina, a ferrugem nos seus bordos, o vermelho exacto de uma carcaça de plástico.", "O pintor escolhe essa cor a olho, num monitor, a olhar para a janela de visualização.", "Mas a textura não fica no Painter.", "É exportada, carregada num motor de renderização, e iluminada por luzes que o pintor nunca viu.", "Assim, os números escolhidos sob uma interpretação são gastos sob outra.", "Se os dois programas discordarem quanto ao que os valores significam, o vermelho que foi aprovado não é o vermelho que é renderizado.", "Esse desacordo — silencioso, e incorporado em cada transferência — é o problema que a gestão de cores existe para remover."], ["Durante a maior parte da sua vida, o Painter fez uma única suposição fixa, e esta conserva-se hoje como um motor chamado Legacy — ainda o predefinido.", "No Legacy, a gestão de cores está predefinida: as texturas de cor são lidas como sRGB, e o trabalho faz-se em sRGB linear, com a correcção gama aplicada pelas regras integradas do próprio programa.", "Não há configuração nenhuma para ler, nem ficheiro que declare o que os números significam; a suposição está simplesmente gravada lá dentro.", "Para um pintor a trabalhar sozinho, a acabar no mesmo tipo de ecrã, isso bastava.", "Mas no momento em que uma textura viaja — para uma linha de produção de cinema, um motor de jogo, o motor de renderização de outro estúdio — uma suposição não consegue viajar com ela.", "Uma declaração consegue."], ["Isso mudou em novembro de dois mil e vinte e um, quando chegou o Painter sete ponto quatro, com o OCIO — a versão dois da biblioteca de configuração aberta com a qual este apêndice termina.", "A partir dessa versão, um projecto escolhe o seu motor de gestão de cores: Legacy, OCIO, ou o ACE da própria Adobe.", "Escolha-se o OCIO, e o projecto trabalha a partir de uma configuração: a Adobe fornece uma chamada Substance, cujo espaço de trabalho é linear; duas configurações ACES — um ponto zero ponto três, e um ponto dois — cujo espaço de trabalho é ACEScg; ou uma configuração personalizada do próprio estúdio.", "E a configuração escolhida fica guardada dentro do projecto, no seu ficheiro config.ocio — a declaração viaja com o trabalho, que é exactamente aquilo que o Legacy não conseguia fazer."], ["Os canais do Painter estão separados de antemão em dois tipos.", "Os canais de cor — cor base, difusa, cor de revestimento, cor de dispersão, cor transmissiva — têm gestão de cor: aplicam-se as transformações, porque os seus números são cor.", "O resto são dados: rugosidade, metalicidade, o mapa de normais, a oclusão ambiente.", "Nenhuma transformação de cor lhes toca alguma vez, porque um valor de rugosidade não é uma cor à espera de ser reinterpretada.", "A janela de visualização, também, mostra o trabalho através de uma transformação de apresentação que pode ser alterada por vista.", "E na exportação, o espaço de cor de cada textura define-se por profundidade de bits — e a palavra-chave $colorSpace pode carimbar esse espaço directamente no nome do ficheiro exportado, para que o ficheiro anuncie o seu próprio significado.", "Segue-se o mesmo pintor com as luzes ligadas no máximo: O que é o HDR no Substance Painter?"]]

ZH = [["Substance Painter 是模型的表面获得颜色的地方：一台机器上磨损的油漆、它边缘的锈迹、一个塑料外壳精确的红色。", "画师在显示器上看着视口，凭眼睛选出那个颜色。", "但纹理不会留在 Painter 里。", "它会被导出，载入一个渲染器，并被画师从未见过的灯光照亮。", "于是，在一种解释下选出的数字，会在另一种解释下被花出去。", "如果两个程序对这些值的含义意见不一致，那么被批准的红色就不是被渲染出来的红色。", "这种不一致——无声无息，而且内嵌在每一次交接里——正是色彩管理要消除的问题。"], ["在它生命的大部分时间里，Painter 只做了一个固定的假设，而这个假设今天被保留为一个叫 Legacy 的引擎——仍然是默认的那个。", "在 Legacy 之下，色彩管理是预先定好的：颜色纹理按 sRGB 读取，工作在线性 sRGB 中进行，伽马校正由程序自己内置的规则来应用。", "没有任何配置可读，也没有任何文件声明这些数字是什么意思；这个假设就这么被固化在里面。", "对一个独自工作、在同一种屏幕上收尾的画师来说，这已经够了。", "但纹理一旦开始旅行——去到一条电影流水线、一个游戏引擎、另一个工作室的渲染器——假设就无法跟着它一起旅行。", "声明可以。"], ["这一切在二〇二一年十一月改变了，那时 Painter 七点四携带着 OCIO 抵达——OCIO 是开放配置库的第二版，这个附录正是以该库收尾。", "从那个版本起，一个项目要选择自己的色彩管理引擎：Legacy、OCIO，或者 Adobe 自己的 ACE。", "选择 OCIO，项目就依据一个配置工作：Adobe 提供了一个名为 Substance 的配置，其工作空间是线性的；两个 ACES 配置——一点零点三和一点二——其工作空间是 ACEScg；或者工作室自己的一个自定义配置。", "而所选的配置就存储在项目内部，存放在它的 config.ocio 文件里——声明跟着作品一起旅行，这正是 Legacy 做不到的事情。"], ["Painter 的通道预先被分成了两类。", "颜色通道——基础色、漫反射、涂层色、散射色、透射色——是受色彩管理的：变换会应用到它们身上，因为它们的数字就是颜色。", "其余的都是数据：粗糙度、金属度、法线贴图、环境光遮蔽。", "任何颜色变换都永远不会碰它们，因为一个粗糙度值并不是一个等待被重新解释的颜色。", "视口也一样，它通过一个显示变换来展示作品，而这个变换可以按视图切换。", "而在导出时，每张纹理的颜色空间按位深度来设定——而 $colorSpace 关键字可以把那个空间直接印进导出的文件名里，于是文件自己宣告自己的含义。", "接下来，还是同一位画师，只是把灯光全部开到最亮：Substance Painter 中的 HDR 是什么？"]]

PA = [["Substance Painter ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਇੱਕ ਮਾਡਲ ਦੀਆਂ ਸਤਹਾਂ ਨੂੰ ਆਪਣਾ ਰੰਗ ਮਿਲਦਾ ਹੈ: ਇੱਕ ਮਸ਼ੀਨ 'ਤੇ ਘਸਿਆ ਹੋਇਆ ਪੇਂਟ, ਇਸ ਦੇ ਕਿਨਾਰਿਆਂ 'ਤੇ ਜੰਗ, ਇੱਕ ਪਲਾਸਟਿਕ ਹਾਊਸਿੰਗ ਦਾ ਸਹੀ ਲਾਲ।", "ਪੇਂਟਰ ਉਹ ਰੰਗ ਅੱਖ ਨਾਲ ਚੁਣਦਾ ਹੈ, ਇੱਕ ਮਾਨੀਟਰ 'ਤੇ, ਵਿਊਪੋਰਟ ਨੂੰ ਦੇਖਦੇ ਹੋਏ।", "ਪਰ ਟੈਕਸਚਰ Painter ਵਿੱਚ ਨਹੀਂ ਰਹਿੰਦਾ।", "ਇਸ ਨੂੰ ਐਕਸਪੋਰਟ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਇੱਕ ਰੈਂਡਰਰ ਵਿੱਚ ਲੋਡ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਉਹਨਾਂ ਰੋਸ਼ਨੀਆਂ ਨਾਲ ਰੋਸ਼ਨ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਜੋ ਪੇਂਟਰ ਨੇ ਕਦੇ ਨਹੀਂ ਦੇਖੀਆਂ।", "ਇਸ ਲਈ ਇੱਕ ਵਿਆਖਿਆ ਹੇਠ ਚੁਣੇ ਗਏ ਨੰਬਰ ਦੂਜੀ ਵਿਆਖਿਆ ਹੇਠ ਖਰਚ ਹੋ ਜਾਂਦੇ ਹਨ।", "ਜੇ ਦੋਵੇਂ ਪ੍ਰੋਗਰਾਮ ਇਸ ਬਾਰੇ ਸਹਿਮਤ ਨਾ ਹੋਣ ਕਿ ਮੁੱਲਾਂ ਦਾ ਮਤਲਬ ਕੀ ਹੈ, ਤਾਂ ਜੋ ਲਾਲ ਮਨਜ਼ੂਰ ਕੀਤਾ ਗਿਆ ਸੀ, ਉਹ ਉਹ ਲਾਲ ਨਹੀਂ ਜੋ ਰੈਂਡਰ ਹੁੰਦਾ ਹੈ।", "ਉਹ ਅਸਹਿਮਤੀ — ਚੁੱਪ, ਅਤੇ ਹਰ ਹੈਂਡਔਫ਼ ਵਿੱਚ ਸ਼ਾਮਲ — ਉਹੀ ਸਮੱਸਿਆ ਹੈ ਜਿਸ ਨੂੰ ਹਟਾਉਣ ਲਈ ਰੰਗ ਪ੍ਰਬੰਧਨ ਮੌਜੂਦ ਹੈ।"], ["ਆਪਣੀ ਜ਼ਿਆਦਾਤਰ ਜ਼ਿੰਦਗੀ ਲਈ, Painter ਨੇ ਇੱਕ ਸਥਿਰ ਧਾਰਨਾ ਬਣਾਈ, ਅਤੇ ਇਹ ਅੱਜ Legacy ਨਾਂ ਦੇ ਇੱਕ ਇੰਜਣ ਵਜੋਂ ਸਾਂਭੀ ਹੋਈ ਹੈ — ਅਜੇ ਵੀ ਡਿਫਾਲਟ।", "Legacy ਹੇਠ, ਰੰਗ ਪ੍ਰਬੰਧਨ ਪਹਿਲਾਂ ਤੋਂ ਤੈਅ ਹੈ: ਰੰਗ ਟੈਕਸਚਰ sRGB ਵਜੋਂ ਪੜ੍ਹੇ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਕੰਮ ਲੀਨੀਅਰ sRGB ਵਿੱਚ ਹੁੰਦਾ ਹੈ, ਗਾਮਾ ਸੁਧਾਰ ਪ੍ਰੋਗਰਾਮ ਦੇ ਆਪਣੇ ਬਿਲਟ-ਇਨ ਨਿਯਮਾਂ ਨਾਲ ਲਾਗੂ ਹੁੰਦਾ ਹੈ।", "ਪੜ੍ਹਨ ਲਈ ਕੋਈ ਕੌਨਫਿਗਰੇਸ਼ਨ ਨਹੀਂ ਹੈ, ਅਤੇ ਕੋਈ ਫਾਈਲ ਨਹੀਂ ਜੋ ਐਲਾਨ ਕਰੇ ਕਿ ਨੰਬਰਾਂ ਦਾ ਮਤਲਬ ਕੀ ਹੈ; ਧਾਰਨਾ ਬਸ ਅੰਦਰ ਜੜੀ ਹੋਈ ਹੈ।", "ਇਕੱਲੇ ਕੰਮ ਕਰਨ ਵਾਲੇ ਪੇਂਟਰ ਲਈ, ਉਸੇ ਕਿਸਮ ਦੀ ਸਕ੍ਰੀਨ 'ਤੇ ਖਤਮ ਕਰਦੇ ਹੋਏ, ਇਹ ਕਾਫ਼ੀ ਸੀ।", "ਪਰ ਜਿਸ ਪਲ ਟੈਕਸਚਰ ਯਾਤਰਾ ਕਰਦਾ ਹੈ — ਇੱਕ ਫਿਲਮ ਪਾਈਪਲਾਈਨ ਵੱਲ, ਇੱਕ ਗੇਮ ਇੰਜਣ ਵੱਲ, ਕਿਸੇ ਹੋਰ ਸਟੂਡੀਓ ਦੇ ਰੈਂਡਰਰ ਵੱਲ — ਇੱਕ ਧਾਰਨਾ ਇਸ ਦੇ ਨਾਲ ਯਾਤਰਾ ਨਹੀਂ ਕਰ ਸਕਦੀ।", "ਇੱਕ ਐਲਾਨ ਕਰ ਸਕਦਾ ਹੈ।"], ["ਇਹ ਨਵੰਬਰ ਦੋ ਹਜ਼ਾਰ ਇੱਕੀ ਵਿੱਚ ਬਦਲ ਗਿਆ, ਜਦੋਂ Painter ਸੱਤ ਬਿੰਦੂ ਚਾਰ OCIO ਨੂੰ ਨਾਲ ਲੈ ਕੇ ਆਇਆ — ਉਸ ਖੁੱਲ੍ਹੀ ਕੌਨਫਿਗਰੇਸ਼ਨ ਲਾਇਬ੍ਰੇਰੀ ਦਾ ਵਰਜਨ ਦੋ ਜਿਸ ਨਾਲ ਇਹ ਅੰਤਿਕਾ ਖਤਮ ਹੁੰਦੀ ਹੈ।", "ਉਸ ਰਿਲੀਜ਼ ਤੋਂ, ਇੱਕ ਪ੍ਰੋਜੈਕਟ ਆਪਣਾ ਰੰਗ ਪ੍ਰਬੰਧਨ ਇੰਜਣ ਚੁਣਦਾ ਹੈ: Legacy, OCIO, ਜਾਂ Adobe ਦਾ ਆਪਣਾ ACE।", "OCIO ਚੁਣੋ, ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਇੱਕ ਕੌਨਫਿਗਰੇਸ਼ਨ ਤੋਂ ਕੰਮ ਕਰਦਾ ਹੈ: Adobe Substance ਨਾਂ ਦੀ ਇੱਕ ਦਿੰਦਾ ਹੈ, ਜਿਸ ਦੀ ਵਰਕਿੰਗ ਸਪੇਸ ਲੀਨੀਅਰ ਹੈ; ਦੋ ACES ਕੌਨਫਿਗਰੇਸ਼ਨਾਂ — ਇੱਕ ਬਿੰਦੂ ਜ਼ੀਰੋ ਬਿੰਦੂ ਤਿੰਨ, ਅਤੇ ਇੱਕ ਬਿੰਦੂ ਦੋ — ਜਿਨ੍ਹਾਂ ਦੀ ਵਰਕਿੰਗ ਸਪੇਸ ACEScg ਹੈ; ਜਾਂ ਸਟੂਡੀਓ ਦੀ ਆਪਣੀ ਇੱਕ ਕਸਟਮ ਕੌਨਫਿਗਰੇਸ਼ਨ।", "ਅਤੇ ਚੁਣੀ ਹੋਈ ਕੌਨਫਿਗਰੇਸ਼ਨ ਪ੍ਰੋਜੈਕਟ ਦੇ ਅੰਦਰ ਸਟੋਰ ਹੁੰਦੀ ਹੈ, ਇਸ ਦੀ config.ocio ਫਾਈਲ ਵਿੱਚ — ਐਲਾਨ ਕੰਮ ਦੇ ਨਾਲ ਯਾਤਰਾ ਕਰਦਾ ਹੈ, ਜੋ ਬਿਲਕੁਲ ਉਹੀ ਹੈ ਜੋ Legacy ਨਹੀਂ ਕਰ ਸਕਦਾ ਸੀ।"], ["Painter ਦੇ ਚੈਨਲ ਪਹਿਲਾਂ ਤੋਂ ਦੋ ਕਿਸਮਾਂ ਵਿੱਚ ਵੰਡੇ ਹੋਏ ਹਨ।", "ਰੰਗ ਚੈਨਲ — ਬੇਸ ਕਲਰ, ਡਿਫਿਊਜ਼, ਕੋਟ ਕਲਰ, ਸਕੈਟਰਿੰਗ ਕਲਰ, ਟ੍ਰਾਂਸਮਿਸਿਵ ਕਲਰ — ਰੰਗ-ਪ੍ਰਬੰਧਿਤ ਹਨ: ਟ੍ਰਾਂਸਫਾਰਮ ਲਾਗੂ ਹੁੰਦੇ ਹਨ, ਕਿਉਂਕਿ ਇਹਨਾਂ ਦੇ ਨੰਬਰ ਰੰਗ ਹਨ।", "ਬਾਕੀ ਸਭ ਡੇਟਾ ਹਨ: ਰਫਨੈੱਸ, ਮੈਟਲਨੈੱਸ, ਨਾਰਮਲ ਮੈਪ, ਐਂਬੀਐਂਟ ਔਕਲੂਜ਼ਨ।", "ਕੋਈ ਰੰਗ ਟ੍ਰਾਂਸਫਾਰਮ ਕਦੇ ਇਹਨਾਂ ਨੂੰ ਨਹੀਂ ਛੂਹਦਾ, ਕਿਉਂਕਿ ਇੱਕ ਰਫਨੈੱਸ ਮੁੱਲ ਕੋਈ ਰੰਗ ਨਹੀਂ ਜੋ ਮੁੜ ਵਿਆਖਿਆ ਦੀ ਉਡੀਕ ਕਰ ਰਿਹਾ ਹੋਵੇ।", "ਵਿਊਪੋਰਟ ਵੀ ਕੰਮ ਨੂੰ ਇੱਕ ਡਿਸਪਲੇ ਟ੍ਰਾਂਸਫਾਰਮ ਰਾਹੀਂ ਦਿਖਾਉਂਦਾ ਹੈ ਜਿਸ ਨੂੰ ਹਰ ਵਿਊ ਲਈ ਬਦਲਿਆ ਜਾ ਸਕਦਾ ਹੈ।", "ਅਤੇ ਐਕਸਪੋਰਟ ਵੇਲੇ, ਹਰ ਟੈਕਸਚਰ ਦੀ ਕਲਰ ਸਪੇਸ ਬਿਟ ਡੈਪਥ ਅਨੁਸਾਰ ਸੈੱਟ ਕੀਤੀ ਜਾਂਦੀ ਹੈ — ਅਤੇ $colorSpace ਕੀਵਰਡ ਉਸ ਸਪੇਸ ਨੂੰ ਸਿੱਧਾ ਐਕਸਪੋਰਟ ਕੀਤੇ ਫਾਈਲ ਨਾਂ ਵਿੱਚ ਛਾਪ ਸਕਦਾ ਹੈ, ਤਾਂ ਜੋ ਫਾਈਲ ਆਪਣੇ ਮਤਲਬ ਦਾ ਆਪੇ ਐਲਾਨ ਕਰੇ।", "ਅੱਗੇ, ਉਹੀ ਪੇਂਟਰ ਰੋਸ਼ਨੀਆਂ ਪੂਰੀ ਤਰ੍ਹਾਂ ਚਾਲੂ ਕੀਤੀਆਂ ਹੋਈਆਂ ਨਾਲ: Substance Painter ਵਿੱਚ HDR ਕੀ ਹੈ?"]]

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
        with open(os.path.join(SUBS, f"substance-painter-sdr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "substance-painter-sdr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Mode That Refuses to Mix', 2: 'A Coin Flip for Every Pixel', 3: 'Grain Where the Fade Used to Be', 4: 'Nothing New Is Ever Created'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is SDR in Substance Painter? ({NAMES[lang]})",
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
