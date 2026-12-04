#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 9 — What is a LUT?, in 8 languages.

English sentences come from panels.DISPLAY. Translations below are
sentence-aligned 1:1 with the English (same sentences, same order, same beat
structure), keeping YCbCr / sRGB / Vulkan / Metal / Direct3D as standard
terms. Timing: sentence windows come from panels.sentence_windows() —
ASR-anchored onsets from timings.json (make_timings.py) when it exists,
else word share over the beat's SPEECH duration (segment minus
TAIL_PAD). English chunks start at their first word's measured onset;
other languages share their sentence's window by word count (character
count for zh), since the audio is the English take in every track. Beat
offsets are cumulative segment durations from the plain episode build.
The Studio SRT (subtitles/lut.en.studio.srt) is the English
track shifted by the intro card's duration, regenerated here so it can
never go stale against the embedded track.

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa (machine-draft
header) and subtitles/ep9-lut.<lang>.srt for all 8 languages
(en included). Run AFTER build_umbrella.py (segment durations are read
from out/seg/).

Cue splitting is sentence-first (panels.split_sentences /
panels.cue_chunks — shared with the burned portrait .ass in panels.py,
so both caption forms carry identical cue texts): a cue never crosses
a sentence boundary, and a sentence too long for one cue (~84 chars /
2 lines; 36 chars for zh) breaks only at a clause boundary. Cue counts
therefore differ per language; the 1:1 alignment that matters is at
sentence level, asserted below.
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

FR = [["Toute transformation de couleur que vous avez rencontrée jusqu'ici est mathématique.", 'Une matrice multiplie la couleur ; une courbe plie chaque canal — et un moteur de rendu effectue ce calcul pour chaque pixel, à chaque image.', 'Une table de correspondance — une LUT — pose une autre question : pourquoi calculer éternellement les mêmes réponses ?', "Calculez la transformation une seule fois, à l'avance, pour une palette de couleurs d'entrée, et consignez les réponses.", "Après cela, un pixel n'est plus calculé.", 'Il est recherché.', "L'idée vient du cinéma.", "Dans la chaîne de l'intermédiaire numérique — film numérisé, étalonné sur ordinateur, réimprimé sur film — la LUT était la façon dont l'étalonnage voyageait : une seule table indiquant à chaque machine de la chaîne ce que les choix de l'étalonneur faisaient à l'image.", "L'échange est aussi vieux que l'informatique elle-même : de la mémoire, dépensée une fois, rachète des calculs dépensés sur chaque pixel, pour toujours."], ['Commencez par une seule dimension.', 'Une LUT 1D est une courbe stockée sous forme de table : une liste de valeurs de sortie par canal.', "Les fonctions de transfert de l'épisode sept — le gamma, la courbe sRGB — y tiennent exactement, car chaque canal s'occupe de ses propres affaires.", 'Mais dès que les canaux se parlent entre eux — une matrice les mélange — une liste par canal ne suffit plus.', "La table grandit alors : une LUT 3D est un treillis, un cube de couleurs stockées réparties sur l'ensemble du cube RGB.", "La couleur de votre pixel est un point à l'intérieur, et la réponse est lue dans le treillis autour de ce point.", 'Les cubes réels comptent dix-sept, trente-trois ou soixante-cinq points par côté — trente-trois est la norme de travail — et votre couleur tombe presque jamais exactement sur un point, donc le lecteur interpole.', "La plupart des outils mélangent les huit coins de la petite cellule où votre couleur est tombée — interpolation trilinéaire ; certains outils d'étalonnage préfèrent un mélange tétraédrique de quatre.", "La pratique classique alimente la table avec une image encodée en log, dix bits par canal, et écrit le résultat directement dans le tampon d'affichage."], ['Alors pourquoi ne pas tout convertir en LUT — ou rien ?', 'Faites le calcul, et la transformation est exacte : aucune interpolation, aucun arrondi entre les points stockés, aucun effet de bandes dû à un treillis grossier.', "Faites le calcul, et la transformation reste vivante : changez un seul nombre — l'exposition, le gamma — et la courbe se met à jour partout, instantanément.", 'Et une formule ne coûte aucune mémoire du tout.', "La réponse de la table est la vitesse, et ce n'est pas serré.", 'Une chaîne entière de transformations — une matrice, deux courbes, un mappage tonal — est une pile de calculs par pixel ; figée dans une LUT, la chaîne devient une seule lecture.', "Mieux encore, la table est une texture, et le matériel qui échantillonne les textures l'interpole gratuitement : un GPU moderne étalonne des images en pleine HD à travers une LUT 3D à soixante images par seconde et au-delà ; les contrôleurs d'affichage embarquent leurs propres LUT.", "Et la table contient ce que les mathématiques ne peuvent pas : une transformation dont personne n'a la formule — des données mesurées, la réponse d'une pellicule, un après-midi de décisions d'un étalonneur — car la table se moque de l'origine de ses chiffres."], ["C'est pourquoi une LUT n'est pas qu'une simple tuyauterie.", "L'étalonnage d'un étalonneur, exporté sous forme de fichier cube, est le look lui-même — dans un fichier que vous pouvez envoyer par courriel.", "L'émulation d'une pellicule est une LUT ; l'étalonnage signature d'une production en est une.", 'Sur le plateau, la caméra filme à plat — encodée en log, rien de figé — tandis que le moniteur applique la LUT de la production : le réalisateur voit le look final visé, et le négatif reste flexible.', "Les studios de jeux assurent la direction artistique de scènes entières avec une seule LUT : l'ambiance d'un niveau, portée par une seule texture.", 'Les photographes appellent le même fichier un préréglage.', "Mais sachez ce qu'une LUT n'est pas.", "C'est un instantané, pas la transformation : changez l'étalonnage, et vous en figez une nouvelle.", "Elle ne peut pas regarder l'image — rien en elle ne sait où se trouve un pixel, ni ce qui l'entoure.", 'Rendez le treillis grossier, et les écarts entre ses points se manifestent par un effet de bandes.', "Et une couleur hors de la plage du cube n'a tout simplement aucune réponse qui l'attend.", "Une LUT fige une transformation pour que le monde puisse l'utiliser à la vitesse d'une lecture en mémoire — ingénierie et art, dans le même petit fichier."]]

ES = [['Toda transformación de color que has visto hasta ahora es matemática.', 'Una matriz multiplica el color; una curva dobla cada canal — y un renderizador hace ese cálculo para cada píxel, en cada fotograma.', 'Una tabla de consulta — una LUT — plantea una pregunta distinta: ¿por qué calcular las mismas respuestas para siempre?', 'Calcula la transformación una sola vez, de antemano, para una variedad de colores de entrada, y escribe las respuestas.', 'Después de eso, un píxel no se calcula.', 'Se consulta en la tabla.', 'La idea viene del cine.', 'En la cadena del intermedio digital — película escaneada, corregida en una computadora e impresa de nuevo en película — la LUT era la forma en que viajaba la corrección: una sola tabla que le decía a cada máquina de la cadena qué le hacían a la imagen las decisiones del colorista.', 'El intercambio es tan antiguo como la computación misma: la memoria, gastada una sola vez, recupera el cálculo gastado en cada píxel, para siempre.'], ['Empieza con una dimensión.', 'Una LUT 1D es una curva guardada como una tabla: una lista de valores de salida por canal.', 'Las funciones de transferencia del episodio siete — la gamma, la curva sRGB — caben exactamente en una, porque cada canal se ocupa de lo suyo.', 'Pero en el momento en que los canales hablan entre sí — una matriz los mezcla — una lista por canal ya no alcanza.', 'Entonces la tabla crece: una LUT 3D es una retícula, un cubo de colores guardados distribuidos por todo el cubo RGB.', 'El color de tu píxel es un punto dentro de él, y la respuesta se lee desde la retícula que rodea ese punto.', 'Los cubos reales tienen diecisiete, treinta y tres o sesenta y cinco puntos por lado — treinta y tres es el estándar de trabajo — y tu color casi nunca cae exactamente en un punto, así que el lector interpola.', 'La mayoría de las herramientas mezclan las ocho esquinas de la pequeña celda en la que cayó tu color — interpolación trilineal; algunas herramientas de corrección de color prefieren una mezcla tetraédrica de cuatro.', 'La práctica clásica alimenta la tabla con una imagen codificada en log, diez bits por canal, y escribe el resultado directamente en el búfer de pantalla.'], ['Entonces, ¿por qué no usar una LUT para todo — o para nada?', 'Haz el cálculo, y la transformación es exacta: sin interpolación, sin redondeo entre puntos guardados, sin bandas por una retícula gruesa.', 'Haz el cálculo, y la transformación se mantiene viva: cambias un número — la exposición, la gamma — y la curva se actualiza en todas partes, al instante.', 'Y una fórmula no cuesta nada de memoria.', 'La respuesta de la tabla es la velocidad, y no hay competencia.', 'Una cadena completa de transformaciones — una matriz, dos curvas, un mapeo de tonos — es un montón de cálculo por píxel; plasmada en una LUT, la cadena es una sola lectura.', 'Mejor aún, la tabla es una textura, y el hardware que muestrea texturas la interpola gratis: una GPU moderna corrige el color de fotogramas en Full HD a través de una LUT 3D a sesenta fotogramas por segundo y más; los controladores de pantalla llevan sus propias LUT.', 'Y la tabla guarda lo que las matemáticas no pueden: una transformación para la que nadie tiene una fórmula — datos medidos, la respuesta de una película, una tarde de decisiones de un colorista — porque a la tabla no le importa de dónde salieron sus números.'], ['Por eso una LUT no es solo plomería.', 'La corrección de un colorista, exportada como un archivo cube, es el aspecto mismo — en un archivo que puedes enviar por correo.', 'La emulación de película es una LUT; la corrección característica de un programa es una.', 'En el set, la cámara graba en plano — con codificación log, sin nada fijado — mientras el monitor aplica la LUT del programa: el director ve el aspecto final buscado, y el negativo sigue siendo flexible.', 'Los estudios de videojuegos dirigen el arte de escenas enteras con una: el ambiente de un nivel, contenido en una sola textura.', 'Los fotógrafos llaman preset al mismo archivo.', 'Pero ten claro lo que una LUT no es.', 'Es una instantánea, no la transformación: si cambias la corrección, generas una nueva.', 'No puede mirar la imagen — nada en ella sabe dónde está un píxel, ni qué lo rodea.', 'Haz la retícula gruesa, y los huecos entre sus puntos aparecen como bandas.', 'Y un color fuera del rango del cubo simplemente no tiene ninguna respuesta esperándolo.', 'Una LUT congela una transformación para que el mundo pueda usarla a la velocidad de una lectura de memoria — ingeniería y arte, en el mismo archivo pequeño.']]

IT = [['Ogni trasformazione del colore che hai incontrato finora è matematica.', 'Una matrice moltiplica il colore; una curva piega ogni canale — e un renderer fa quel calcolo per ogni pixel, a ogni frame.', 'Una tabella di ricerca — una LUT — pone una domanda diversa: perché calcolare le stesse risposte per sempre?', 'Calcola la trasformazione una volta, in anticipo, per una gamma di colori in ingresso, e scrivi le risposte.', 'Dopo di che, un pixel non viene calcolato.', 'Viene cercato nella tabella.', "L'idea viene dalla pellicola.", "Nella catena del digital intermediate — pellicola scansionata, corretta al computer, ristampata su pellicola — la LUT era il modo in cui la correzione viaggiava: una tabella che diceva a ogni macchina della catena cosa facevano all'immagine le scelte del colorista.", "Lo scambio è vecchio quanto l'informatica stessa: la memoria, spesa una volta, ripaga il calcolo speso su ogni pixel, per sempre."], ['Parti da una dimensione.', 'Una LUT 1D è una curva memorizzata come tabella: un elenco di valori in uscita per ogni canale.', "Le funzioni di trasferimento dell'episodio sette — il gamma, la curva sRGB — ci stanno esattamente, perché ogni canale bada solo a sé stesso.", 'Ma nel momento in cui i canali si parlano — una matrice li mescola — un elenco per canale non basta più.', 'Così la tabella cresce: una LUT 3D è un reticolo, un cubo di colori memorizzati distribuiti su tutto il cubo RGB.', 'Il colore del tuo pixel è un punto al suo interno, e la risposta viene letta dal reticolo intorno a quel punto.', 'I cubi reali hanno diciassette, trentatré o sessantacinque punti per lato — trentatré è lo standard di lavoro — e il tuo colore non cade quasi mai esattamente su un punto, così il lettore deve interpolare.', 'La maggior parte degli strumenti mescola gli otto angoli della piccola cella in cui è caduto il tuo colore — interpolazione trilineare; alcuni strumenti di correzione preferiscono una mescolanza tetraedrica di quattro.', "La pratica classica alimenta la tabella con un'immagine codificata in log, dieci bit per canale, e scrive il risultato direttamente nel buffer del display."], ['Allora perché non usare la LUT per tutto — o per niente?', 'Fai il calcolo, e la trasformazione è esatta: nessuna interpolazione, nessun arrotondamento tra i punti memorizzati, nessun banding da un reticolo grossolano.', "Fai il calcolo, e la trasformazione resta viva: cambi un numero — l'esposizione, il gamma — e la curva si aggiorna ovunque, all'istante.", 'E una formula non costa affatto memoria.', "La risposta della tabella è la velocità, e non c'è confronto.", "Un'intera catena di trasformazioni — una matrice, due curve, una tone map — è una pila di calcoli per pixel; incorporata in una LUT, la catena diventa una singola lettura.", "Ancora meglio, la tabella è una texture, e l'hardware che campiona le texture la interpola gratis: una GPU moderna corregge frame in full HD attraverso una LUT 3D a sessanta frame al secondo e oltre; i controller del display hanno le proprie LUT.", 'E la tabella contiene ciò che la matematica non può contenere: una trasformazione per cui nessuno ha una formula — dati misurati, la risposta di una pellicola, un pomeriggio di decisioni di un colorista — perché alla tabella non importa da dove vengano i suoi numeri.'], ['Ecco perché una LUT non è solo un meccanismo tecnico.', 'La correzione di un colorista, esportata come file cube, è il look stesso — in un file che puoi inviare per email.', "L'emulazione di una pellicola è una LUT; la correzione distintiva di uno show ne è una.", 'Sul set, la camera gira in modo piatto — codificata in log, senza niente di incorporato — mentre il monitor applica la LUT dello show: il regista vede il look finale desiderato, e il negativo resta flessibile.', "Gli studi di videogiochi dirigono artisticamente intere scene con una sola: l'atmosfera di un livello, racchiusa in una singola texture.", 'I fotografi chiamano lo stesso file un preset.', 'Ma sappi cosa non è una LUT.', "È un'istantanea, non la trasformazione: cambi la correzione, e ne fai una nuova.", "Non può guardare l'immagine — niente al suo interno sa dove si trova un pixel, o cosa lo circonda.", 'Rendi il reticolo grossolano, e gli spazi tra i suoi punti si vedono come banding.', 'E un colore fuori dalla gamma del cubo semplicemente non ha una risposta che lo aspetta.', 'Una LUT congela una trasformazione così che il mondo possa usarla alla velocità di una lettura in memoria — ingegneria e arte, nello stesso piccolo file.']]

PT_BR = [['Toda transformação de cor que você conheceu até agora é matemática.', 'Uma matriz multiplica a cor; uma curva dobra cada canal — e um renderizador faz essa aritmética para cada pixel, a cada quadro.', 'Uma tabela de consulta — uma LUT — faz uma pergunta diferente: por que calcular as mesmas respostas para sempre?', 'Calcule a transformação uma vez, com antecedência, para uma variedade de cores de entrada, e anote as respostas.', 'Depois disso, um pixel não é calculado.', 'Ele é consultado.', 'A ideia vem do filme.', 'Na cadeia do intermediário digital — filme escaneado, corrigido em um computador, impresso de volta em filme — a LUT era como a correção viajava: uma tabela dizendo a cada máquina da cadeia o que as escolhas do colorista faziam com a imagem.', 'A troca é tão antiga quanto a própria computação: memória, gasta uma vez, compra de volta a aritmética gasta em cada pixel, para sempre.'], ['Comece com uma dimensão.', 'Uma LUT 1D é uma curva armazenada como uma tabela: uma lista de valores de saída por canal.', 'As funções de transferência do episódio sete — gama, a curva sRGB — cabem exatamente em uma, porque cada canal cuida da própria vida.', 'Mas no momento em que os canais conversam entre si — uma matriz os mistura — uma lista por canal não é suficiente.', 'Então a tabela cresce: uma LUT 3D é uma grade, um cubo de cores armazenadas espalhadas por todo o cubo RGB.', 'A cor do seu pixel é um ponto dentro dele, e a resposta é lida a partir da grade ao redor desse ponto.', 'Cubos reais têm dezessete, trinta e três ou sessenta e cinco pontos por lado — trinta e três é o padrão de trabalho — e a sua cor quase nunca cai exatamente em um ponto, então o leitor interpola.', 'A maioria das ferramentas mistura os oito cantos da pequena célula em que a sua cor caiu — interpolação trilinear; algumas ferramentas de gradação preferem uma mistura tetraédrica de quatro.', 'A prática clássica alimenta a tabela com uma imagem codificada em log, dez bits por canal, e escreve o resultado direto no buffer de exibição.'], ['Então por que não usar LUT para tudo — ou para nada?', 'Faça a matemática, e a transformação é exata: sem interpolação, sem arredondamento entre pontos armazenados, sem banding de uma grade grosseira.', 'Faça a matemática, e a transformação continua viva: mude um número — a exposição, o gama — e a curva se atualiza em todos os lugares, instantaneamente.', 'E uma fórmula não custa memória nenhuma.', 'A resposta da tabela é a velocidade, e nem chega a ser uma disputa.', 'Uma cadeia inteira de transformações — uma matriz, duas curvas, um mapeamento de tons — é uma pilha de aritmética por pixel; embutida em uma LUT, a cadeia é uma única leitura.', 'Melhor ainda, a tabela é uma textura, e o hardware que amostra texturas a interpola de graça: uma GPU moderna faz a gradação de quadros completos em HD através de uma LUT 3D a sessenta quadros por segundo e além; os controladores de exibição trazem suas próprias LUTs.', 'E a tabela guarda o que a matemática não consegue: uma transformação para a qual ninguém tem uma fórmula — dados medidos, a resposta de uma película de filme, uma tarde de decisões de um colorista — porque a tabela não se importa de onde vieram os seus números.'], ['É por isso que uma LUT não é apenas encanamento.', 'A correção de um colorista, exportada como um arquivo cube, é o próprio visual — em um arquivo que você pode enviar por e-mail.', 'A emulação de uma película é uma LUT; a correção característica de uma série é uma.', 'No set, a câmera grava sem contraste — codificada em log, nada incorporado — enquanto o monitor aplica a LUT da série: o diretor vê o visual final pretendido, e o negativo continua flexível.', 'Estúdios de jogos fazem a direção de arte de cenas inteiras com uma: o clima de uma fase, carregado em uma única textura.', 'Fotógrafos chamam o mesmo arquivo de preset.', 'Mas saiba o que uma LUT não é.', 'Ela é um instantâneo, não a transformação: mude a correção, e você grava uma nova.', 'Ela não consegue olhar para a imagem — nada nela sabe onde um pixel está, ou o que o cerca.', 'Torne a grade grosseira, e os espaços entre os seus pontos aparecem como banding.', 'E uma cor fora do alcance do cubo simplesmente não tem nenhuma resposta esperando.', 'Uma LUT congela uma transformação para que o mundo possa usá-la na velocidade de uma leitura de memória — engenharia e arte, no mesmo arquivo pequeno.']]

PT_PT = [['Toda a transformação de cor que viu até aqui é matemática.', 'Uma matriz multiplica a cor; uma curva dobra cada canal — e um renderizador faz essa aritmética para cada pixel, em cada fotograma.', 'Uma tabela de consulta — uma LUT — coloca uma pergunta diferente: porquê calcular as mesmas respostas para sempre?', 'Calcula-se a transformação uma vez, com antecedência, para um conjunto de cores de entrada, e escrevem-se as respostas.', 'Depois disso, um pixel não é calculado.', 'É consultado.', 'A ideia vem do cinema.', 'Na cadeia do intermediário digital — película digitalizada, corrigida num computador, impressa de novo em película — a LUT era a forma como a correção viajava: uma tabela a dizer a cada máquina da cadeia o que as escolhas do colorista faziam à imagem.', 'A troca é tão antiga como a própria computação: memória, gasta uma vez, recupera a aritmética gasta em cada pixel, para sempre.'], ['Comece-se por uma dimensão.', 'Uma LUT 1D é uma curva guardada como tabela: uma lista de valores de saída por canal.', 'As funções de transferência do episódio sete — o gama, a curva sRGB — cabem exatamente numa, porque cada canal trata apenas de si.', 'Mas no momento em que os canais falam entre si — uma matriz mistura-os — uma lista por canal já não chega.', 'Então a tabela cresce: uma LUT 3D é uma grelha, um cubo de cores guardadas espalhadas por todo o cubo RGB.', 'A cor do seu pixel é um ponto dentro dele, e a resposta é lida a partir da grelha à volta desse ponto.', 'Os cubos reais têm dezassete, trinta e três ou sessenta e cinco pontos por lado — trinta e três é o padrão de trabalho — e a sua cor quase nunca cai exatamente num ponto, por isso o leitor interpola.', 'A maioria das ferramentas mistura os oito cantos da pequena célula onde a sua cor caiu — interpolação trilinear; algumas ferramentas de correção preferem uma mistura tetraédrica de quatro.', 'A prática clássica alimenta a tabela com uma imagem codificada em log, dez bits por canal, e escreve o resultado diretamente no buffer do ecrã.'], ['Então, porquê não aplicar uma LUT a tudo — ou a nada?', 'Faça-se a matemática, e a transformação é exata: sem interpolação, sem arredondamentos entre pontos guardados, sem banding de uma grelha grosseira.', 'Faça-se a matemática, e a transformação mantém-se viva: muda-se um número — a exposição, o gama — e a curva atualiza-se em todo o lado, instantaneamente.', 'E uma fórmula não custa memória nenhuma.', 'A resposta da tabela é a velocidade, e não há comparação.', 'Uma cadeia inteira de transformações — uma matriz, duas curvas, um mapeamento de tons — é uma pilha de aritmética por pixel; incorporada numa LUT, a cadeia passa a ser uma única leitura.', 'Melhor ainda, a tabela é uma textura, e o hardware que amostra texturas interpola-a gratuitamente: um GPU moderno faz a correção de fotogramas full HD através de uma LUT 3D a sessenta fotogramas por segundo e mais além; os controladores de ecrã têm LUTs próprias.', 'E a tabela guarda o que a matemática não consegue: uma transformação para a qual ninguém tem uma fórmula — dados medidos, a resposta de um tipo de película, uma tarde de decisões de um colorista — porque a tabela não se importa de onde vieram os seus números.'], ['É por isso que uma LUT não é apenas canalização.', 'A correção de um colorista, exportada como ficheiro cube, é o próprio aspeto — num ficheiro que se pode enviar por e-mail.', 'A emulação de um tipo de película é uma LUT; a correção característica de uma série é uma.', 'No plateau, a câmara filma em plano — codificado em log, sem nada incorporado — enquanto o monitor aplica a LUT da série: o realizador vê o aspeto final pretendido, e o negativo mantém-se flexível.', 'Os estúdios de jogos fazem a direção de arte de cenas inteiras com uma: o ambiente de um nível, transportado numa única textura.', 'Os fotógrafos chamam ao mesmo ficheiro uma predefinição.', 'Mas saiba-se o que uma LUT não é.', 'É um instantâneo, não a transformação: muda-se a correção, e cria-se uma nova.', 'Não consegue olhar para a imagem — nada nela sabe onde um pixel está, ou o que o rodeia.', 'Faça-se a grelha mais grosseira, e os intervalos entre os seus pontos surgem como banding.', 'E uma cor fora da gama do cubo simplesmente não tem nenhuma resposta à espera.', 'Uma LUT congela uma transformação para que o mundo a possa usar à velocidade de uma leitura de memória — engenharia e arte, no mesmo ficheiro pequeno.']]

ZH = [['到目前为止你遇到的每一种颜色变换,都是数学。', '一个矩阵乘以颜色;一条曲线弯曲每个通道——而渲染器会对每一个像素,每一帧都做这样的运算。', '查找表——也就是 LUT——提出了一个不同的问题:为什么要永远重复计算相同的答案?', '提前一次性计算这个变换,覆盖一系列输入颜色,并把答案写下来。', '在那之后,一个像素不是被计算出来的。', '它是被查找出来的。', '这个想法来自电影。', '在数字中间片流程中——电影被扫描,在计算机上调色,再印回电影胶片——LUT 就是调色得以传递的方式:一张表告诉流程中的每一台机器,调色师的选择对画面做了什么。', '这种交换和计算本身一样古老:只花一次的内存,换回了在每一个像素上永远省下的运算。'], ['从一维开始。', '1D LUT 是以表格形式存储的一条曲线:每个通道有一份输出值列表。', '第七集中的传递函数——伽马,sRGB 曲线——恰好能装进这样一张表,因为每个通道只管自己的事。', '但一旦通道之间开始相互影响——一个矩阵把它们混合在一起——每个通道一份列表就不够了。', '于是表格变大了:3D LUT 是一个晶格,一个由存储颜色构成,遍布整个 RGB 立方体的立方体。', '你的像素的颜色是其中的一个点,而答案是从该点周围的晶格中读取的。', '实际的立方体每边有十七,三十三或六十五个点——三十三是工作标准——而你的颜色几乎从不恰好落在某个点上,所以读取时会进行插值。', '大多数工具会混合你的颜色所在小单元格的八个角——三线性插值;一些调色工具则偏好用四个点进行四面体混合。', '经典做法是给表格输入一幅 log 编码的图像,每个通道十比特,并把结果直接写入显示缓冲区。'], ['那么为什么不用 LUT 处理一切——或者完全不用呢?', '用数学计算,变换就是精确的:没有插值,没有存储点之间的舍入,也没有粗糙晶格带来的色带。', '用数学计算,变换就保持着活力:改动一个数字——曝光,伽马——曲线就会在各处即时更新。', '而且一个公式完全不占用内存。', '表格的答案是速度,而且差距大得没法比。', '一整条变换链——一个矩阵,两条曲线,一次色调映射——是每个像素上的一大堆运算;烘焙进 LUT 后,这条链就变成了一次读取。', '更妙的是,表格是一种纹理,而采样纹理的硬件会免费为它插值:现代 GPU 能通过 3D LUT 以每秒六十帧甚至更高的速度为全 HD 帧调色;显示控制器也带有自己的 LUT。', '而且表格能容纳数学做不到的东西:一种没人有公式的变换——测量数据,一种电影胶片的响应,调色师一个下午的决定——因为表格不在乎它的数字来自哪里。'], ['这就是为什么 LUT 不仅仅是基础管线。', '调色师的调色成果,导出为一个 cube 文件,就是外观本身——装在一个你可以发电子邮件的文件里。', '电影胶片模拟是一个 LUT;一部作品的标志性调色也是一个 LUT。', '在片场,摄影机以平坦的画面拍摄——log 编码,什么都不烘焙进去——而监视器则应用作品的 LUT:导演看到预期的最终外观,而底片则保持着灵活性。', '游戏工作室用一个 LUT 为整个场景做美术指导:一个关卡的氛围,就装在一张纹理里。', '摄影师把同样的文件称为预设。', '但也要知道 LUT 不是什么。', '它是一个快照,而不是变换本身:改动调色,你就得烘焙一个新的 LUT。', '它看不到画面——它里面的任何东西都不知道一个像素在哪里,也不知道它周围是什么。', '让晶格变粗糙,它的点之间的间隙就会以色带的形式显现出来。', '而超出立方体范围的颜色,根本就没有现成的答案在等着它。', 'LUT 冻结了一个变换,让全世界都能以内存读取的速度使用它——工程与艺术,装在同一个小文件里。']]

PA = [['ਹਰ ਰੰਗ ਪਰਿਵਰਤਨ ਜਿਸਨੂੰ ਤੁਸੀਂ ਹੁਣ ਤੱਕ ਮਿਲੇ ਹੋ, ਉਹ ਗਣਿਤ ਹੈ।', 'ਇੱਕ ਮੈਟਰਿਕਸ ਰੰਗ ਨੂੰ ਗੁਣਾ ਕਰਦਾ ਹੈ; ਇੱਕ ਵਕਰ ਹਰ ਚੈਨਲ ਨੂੰ ਮੋੜਦਾ ਹੈ — ਅਤੇ ਇੱਕ ਰੈਂਡਰਰ ਹਰ ਪਿਕਸਲ ਲਈ, ਹਰ ਫਰੇਮ ਲਈ ਉਹ ਗਣਨਾ ਕਰਦਾ ਹੈ।', 'ਇੱਕ ਲੁੱਕਅੱਪ ਟੇਬਲ — ਇੱਕ LUT — ਇੱਕ ਵੱਖਰਾ ਸਵਾਲ ਪੁੱਛਦਾ ਹੈ: ਹਮੇਸ਼ਾ ਇੱਕੋ ਜਵਾਬਾਂ ਦੀ ਗਣਨਾ ਕਿਉਂ ਕੀਤੀ ਜਾਵੇ।', 'ਪਰਿਵਰਤਨ ਦੀ ਗਣਨਾ ਇੱਕ ਵਾਰ, ਸਮੇਂ ਤੋਂ ਪਹਿਲਾਂ, ਇਨਪੁੱਟ ਰੰਗਾਂ ਦੀ ਇੱਕ ਸ਼੍ਰੇਣੀ ਲਈ ਕਰੋ, ਅਤੇ ਜਵਾਬਾਂ ਨੂੰ ਲਿਖ ਲਓ।', 'ਉਸ ਤੋਂ ਬਾਅਦ, ਇੱਕ ਪਿਕਸਲ ਦੀ ਗਣਨਾ ਨਹੀਂ ਕੀਤੀ ਜਾਂਦੀ।', 'ਇਸਨੂੰ ਲੱਭਿਆ ਜਾਂਦਾ ਹੈ।', 'ਇਹ ਵਿਚਾਰ ਫਿਲਮ ਤੋਂ ਆਇਆ ਹੈ।', 'ਡਿਜੀਟਲ ਇੰਟਰਮੀਡੀਏਟ ਲੜੀ ਵਿੱਚ — ਫਿਲਮ ਸਕੈਨ ਕੀਤੀ ਗਈ, ਕੰਪਿਊਟਰ ਉੱਤੇ ਗ੍ਰੇਡ ਕੀਤੀ ਗਈ, ਫਿਲਮ ਉੱਤੇ ਵਾਪਸ ਛਾਪੀ ਗਈ — LUT ਉਹ ਤਰੀਕਾ ਸੀ ਜਿਸ ਨਾਲ ਗ੍ਰੇਡ ਯਾਤਰਾ ਕਰਦਾ ਸੀ: ਇੱਕ ਟੇਬਲ ਜੋ ਲੜੀ ਦੀ ਹਰ ਮਸ਼ੀਨ ਨੂੰ ਦੱਸਦਾ ਸੀ ਕਿ ਰੰਗਕਾਰ ਦੀਆਂ ਚੋਣਾਂ ਨੇ ਤਸਵੀਰ ਨਾਲ ਕੀ ਕੀਤਾ।', 'ਇਹ ਸੌਦਾ ਕੰਪਿਊਟਿੰਗ ਜਿੰਨਾ ਹੀ ਪੁਰਾਣਾ ਹੈ: ਇੱਕ ਵਾਰ ਖਰਚ ਕੀਤੀ ਗਈ ਮੈਮੋਰੀ, ਹਰ ਪਿਕਸਲ ਉੱਤੇ ਹਮੇਸ਼ਾ ਖਰਚ ਹੋਣ ਵਾਲੀ ਗਣਨਾ ਨੂੰ ਵਾਪਸ ਖਰੀਦ ਲੈਂਦੀ ਹੈ।'], ['ਇੱਕ ਅਯਾਮ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ।', 'ਇੱਕ 1D LUT ਇੱਕ ਟੇਬਲ ਵਜੋਂ ਸਟੋਰ ਕੀਤਾ ਗਿਆ ਇੱਕ ਵਕਰ ਹੈ: ਹਰ ਚੈਨਲ ਲਈ ਆਉਟਪੁੱਟ ਮੁੱਲਾਂ ਦੀ ਇੱਕ ਸੂਚੀ।', 'ਐਪੀਸੋਡ ਸੱਤ ਦੇ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ — ਗਾਮਾ, sRGB ਵਕਰ — ਇੱਕ ਵਿੱਚ ਬਿਲਕੁਲ ਫਿੱਟ ਹੋ ਜਾਂਦੇ ਹਨ, ਕਿਉਂਕਿ ਹਰ ਚੈਨਲ ਆਪਣੇ ਕੰਮ ਨਾਲ ਮਤਲਬ ਰੱਖਦਾ ਹੈ।', 'ਪਰ ਜਿਸ ਪਲ ਚੈਨਲ ਇੱਕ ਦੂਜੇ ਨਾਲ ਗੱਲ ਕਰਨ ਲੱਗਦੇ ਹਨ — ਇੱਕ ਮੈਟਰਿਕਸ ਉਹਨਾਂ ਨੂੰ ਮਿਲਾਉਂਦਾ ਹੈ — ਹਰ ਚੈਨਲ ਲਈ ਇੱਕ ਸੂਚੀ ਕਾਫੀ ਨਹੀਂ ਹੁੰਦੀ।', 'ਇਸ ਲਈ ਟੇਬਲ ਵਧਦਾ ਹੈ: ਇੱਕ 3D LUT ਇੱਕ ਜਾਲੀ ਹੈ, ਪੂਰੇ RGB ਘਣ ਵਿੱਚ ਫੈਲੇ ਹੋਏ ਸਟੋਰ ਕੀਤੇ ਰੰਗਾਂ ਦਾ ਇੱਕ ਘਣ।', 'ਤੁਹਾਡੇ ਪਿਕਸਲ ਦਾ ਰੰਗ ਇਸਦੇ ਅੰਦਰ ਇੱਕ ਬਿੰਦੂ ਹੈ, ਅਤੇ ਜਵਾਬ ਉਸ ਬਿੰਦੂ ਦੇ ਆਲੇ ਦੁਆਲੇ ਦੀ ਜਾਲੀ ਤੋਂ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ।', 'ਅਸਲ ਘਣ ਹਰ ਪਾਸੇ ਸਤਾਰਾਂ, ਤੇਤੀ, ਜਾਂ ਪੈਂਹਠ ਬਿੰਦੂਆਂ ਵਾਲੇ ਹੁੰਦੇ ਹਨ — ਤੇਤੀ ਕੰਮਕਾਜੀ ਮਿਆਰ ਹੈ — ਅਤੇ ਤੁਹਾਡਾ ਰੰਗ ਲਗਭਗ ਕਦੇ ਵੀ ਬਿਲਕੁਲ ਕਿਸੇ ਬਿੰਦੂ ਉੱਤੇ ਨਹੀਂ ਪੈਂਦਾ, ਇਸ ਲਈ ਪਾਠਕ ਇੰਟਰਪੋਲੇਟ ਕਰਦਾ ਹੈ।', 'ਜ਼ਿਆਦਾਤਰ ਟੂਲ ਉਸ ਛੋਟੇ ਸੈੱਲ ਦੇ ਅੱਠ ਕੋਨਿਆਂ ਨੂੰ ਮਿਲਾਉਂਦੇ ਹਨ ਜਿਸ ਵਿੱਚ ਤੁਹਾਡਾ ਰੰਗ ਪਿਆ — ਟ੍ਰਾਈਲੀਨੀਅਰ ਇੰਟਰਪੋਲੇਸ਼ਨ; ਕੁਝ ਗ੍ਰੇਡਿੰਗ ਟੂਲ ਚਾਰ ਦੇ ਟੈਟਰਾਹੈਡ੍ਰਲ ਮਿਸ਼ਰਣ ਨੂੰ ਤਰਜੀਹ ਦਿੰਦੇ ਹਨ।', 'ਕਲਾਸਿਕ ਅਭਿਆਸ ਟੇਬਲ ਨੂੰ ਇੱਕ ਲੌਗ ਏਨਕੋਡ ਕੀਤੀ ਤਸਵੀਰ ਦਿੰਦਾ ਹੈ, ਹਰ ਚੈਨਲ ਲਈ ਦਸ ਬਿੱਟ, ਅਤੇ ਨਤੀਜੇ ਨੂੰ ਸਿੱਧਾ ਡਿਸਪਲੇ ਬਫਰ ਵਿੱਚ ਲਿਖਦਾ ਹੈ।'], ['ਤਾਂ ਹਰ ਚੀਜ਼ ਨੂੰ LUT ਕਿਉਂ ਨਾ ਕੀਤਾ ਜਾਵੇ — ਜਾਂ ਕੁਝ ਵੀ ਨਹੀਂ।', 'ਗਣਿਤ ਕਰੋ, ਅਤੇ ਪਰਿਵਰਤਨ ਸਹੀ ਹੁੰਦਾ ਹੈ: ਕੋਈ ਇੰਟਰਪੋਲੇਸ਼ਨ ਨਹੀਂ, ਸਟੋਰ ਕੀਤੇ ਬਿੰਦੂਆਂ ਵਿਚਕਾਰ ਕੋਈ ਗੋਲਾਈ ਨਹੀਂ, ਮੋਟੀ ਜਾਲੀ ਤੋਂ ਕੋਈ ਬੈਂਡਿੰਗ ਨਹੀਂ।', 'ਗਣਿਤ ਕਰੋ, ਅਤੇ ਪਰਿਵਰਤਨ ਜਿਉਂਦਾ ਰਹਿੰਦਾ ਹੈ: ਇੱਕ ਨੰਬਰ ਬਦਲੋ — ਐਕਸਪੋਜ਼ਰ, ਗਾਮਾ — ਅਤੇ ਵਕਰ ਹਰ ਥਾਂ, ਤੁਰੰਤ ਅਪਡੇਟ ਹੋ ਜਾਂਦਾ ਹੈ।', 'ਅਤੇ ਇੱਕ ਫਾਰਮੂਲੇ ਲਈ ਬਿਲਕੁਲ ਵੀ ਮੈਮੋਰੀ ਨਹੀਂ ਲੱਗਦੀ।', 'ਟੇਬਲ ਦਾ ਜਵਾਬ ਗਤੀ ਹੈ, ਅਤੇ ਇਹ ਮੁਕਾਬਲਾ ਨੇੜੇ ਵੀ ਨਹੀਂ ਹੈ।', 'ਪਰਿਵਰਤਨਾਂ ਦੀ ਇੱਕ ਪੂਰੀ ਲੜੀ — ਇੱਕ ਮੈਟਰਿਕਸ, ਦੋ ਵਕਰ, ਇੱਕ ਟੋਨ ਮੈਪ — ਹਰ ਪਿਕਸਲ ਲਈ ਗਣਨਾ ਦਾ ਇੱਕ ਢੇਰ ਹੈ; ਇੱਕ LUT ਵਿੱਚ ਬੇਕ ਹੋਣ ਉੱਤੇ, ਲੜੀ ਇੱਕੋ ਇੱਕ ਪੜ੍ਹਨ ਬਣ ਜਾਂਦੀ ਹੈ।', 'ਹੋਰ ਵੀ ਵਧੀਆ, ਟੇਬਲ ਇੱਕ ਟੈਕਸਚਰ ਹੈ, ਅਤੇ ਟੈਕਸਚਰਾਂ ਦਾ ਨਮੂਨਾ ਲੈਣ ਵਾਲਾ ਹਾਰਡਵੇਅਰ ਇਸਨੂੰ ਮੁਫਤ ਵਿੱਚ ਇੰਟਰਪੋਲੇਟ ਕਰਦਾ ਹੈ: ਇੱਕ ਆਧੁਨਿਕ GPU ਇੱਕ 3D LUT ਰਾਹੀਂ ਪੂਰੇ HD ਫਰੇਮਾਂ ਨੂੰ ਇੱਕ ਸਕਿੰਟ ਵਿੱਚ ਸੱਠ ਫਰੇਮ ਅਤੇ ਇਸ ਤੋਂ ਵੱਧ ਉੱਤੇ ਗ੍ਰੇਡ ਕਰਦਾ ਹੈ; ਡਿਸਪਲੇ ਕੰਟਰੋਲਰਾਂ ਕੋਲ ਆਪਣੇ LUT ਹੁੰਦੇ ਹਨ।', 'ਅਤੇ ਟੇਬਲ ਉਹ ਰੱਖਦਾ ਹੈ ਜੋ ਗਣਿਤ ਨਹੀਂ ਰੱਖ ਸਕਦਾ: ਇੱਕ ਪਰਿਵਰਤਨ ਜਿਸਦਾ ਕਿਸੇ ਕੋਲ ਕੋਈ ਫਾਰਮੂਲਾ ਨਹੀਂ ਹੈ — ਮਾਪਿਆ ਗਿਆ ਡੇਟਾ, ਇੱਕ ਫਿਲਮ ਸਟਾਕ ਦੀ ਪ੍ਰਤੀਕਿਰਿਆ, ਇੱਕ ਰੰਗਕਾਰ ਦੀ ਦੁਪਹਿਰ ਦੇ ਫੈਸਲੇ — ਕਿਉਂਕਿ ਟੇਬਲ ਨੂੰ ਇਸ ਗੱਲ ਦੀ ਪਰਵਾਹ ਨਹੀਂ ਹੁੰਦੀ ਕਿ ਇਸਦੇ ਨੰਬਰ ਕਿੱਥੋਂ ਆਏ।'], ['ਇਸੇ ਲਈ ਇੱਕ LUT ਸਿਰਫ ਪਲੰਬਿੰਗ ਨਹੀਂ ਹੈ।', 'ਇੱਕ ਰੰਗਕਾਰ ਦਾ ਗ੍ਰੇਡ, ਇੱਕ ਕਿਊਬ ਫਾਈਲ ਵਜੋਂ ਨਿਰਯਾਤ ਕੀਤਾ ਗਿਆ, ਖੁਦ ਦਿੱਖ ਹੈ — ਇੱਕ ਫਾਈਲ ਵਿੱਚ ਜਿਸਨੂੰ ਤੁਸੀਂ ਈਮੇਲ ਕਰ ਸਕਦੇ ਹੋ।', 'ਫਿਲਮ ਸਟਾਕ ਐਮੂਲੇਸ਼ਨ ਇੱਕ LUT ਹੈ; ਇੱਕ ਸ਼ੋਅ ਦਾ ਦਸਤਖਤੀ ਗ੍ਰੇਡ ਵੀ ਇੱਕ ਹੈ।', 'ਸੈੱਟ ਉੱਤੇ, ਕੈਮਰਾ ਫਲੈਟ ਸ਼ੂਟ ਕਰਦਾ ਹੈ — ਲੌਗ ਏਨਕੋਡ ਕੀਤਾ, ਕੁਝ ਵੀ ਬੇਕ ਨਹੀਂ ਕੀਤਾ — ਜਦੋਂ ਕਿ ਮਾਨੀਟਰ ਸ਼ੋਅ LUT ਲਾਗੂ ਕਰਦਾ ਹੈ: ਨਿਰਦੇਸ਼ਕ ਇਰਾਦਾ ਕੀਤੀ ਅੰਤਿਮ ਦਿੱਖ ਦੇਖਦਾ ਹੈ, ਅਤੇ ਨੈਗੇਟਿਵ ਲਚਕਦਾਰ ਰਹਿੰਦਾ ਹੈ।', 'ਗੇਮ ਸਟੂਡੀਓ ਇੱਕ ਨਾਲ ਪੂਰੇ ਦ੍ਰਿਸ਼ਾਂ ਨੂੰ ਕਲਾ-ਨਿਰਦੇਸ਼ਤ ਕਰਦੇ ਹਨ: ਇੱਕ ਪੱਧਰ ਦਾ ਮੂਡ, ਇੱਕੋ ਇੱਕ ਟੈਕਸਚਰ ਵਿੱਚ ਲਿਜਾਇਆ ਗਿਆ।', 'ਫੋਟੋਗ੍ਰਾਫਰ ਉਸੇ ਫਾਈਲ ਨੂੰ ਪ੍ਰੀਸੈੱਟ ਕਹਿੰਦੇ ਹਨ।', 'ਪਰ ਜਾਣੋ ਕਿ ਇੱਕ LUT ਕੀ ਨਹੀਂ ਹੈ।', 'ਇਹ ਇੱਕ ਸਨੈਪਸ਼ਾਟ ਹੈ, ਪਰਿਵਰਤਨ ਨਹੀਂ: ਗ੍ਰੇਡ ਬਦਲੋ, ਅਤੇ ਤੁਸੀਂ ਇੱਕ ਨਵਾਂ ਬੇਕ ਕਰਦੇ ਹੋ।', 'ਇਹ ਤਸਵੀਰ ਨੂੰ ਨਹੀਂ ਦੇਖ ਸਕਦਾ — ਇਸ ਵਿੱਚ ਕੁਝ ਵੀ ਨਹੀਂ ਜਾਣਦਾ ਕਿ ਇੱਕ ਪਿਕਸਲ ਕਿੱਥੇ ਹੈ, ਜਾਂ ਇਸਦੇ ਆਲੇ ਦੁਆਲੇ ਕੀ ਹੈ।', 'ਜਾਲੀ ਨੂੰ ਮੋਟਾ ਬਣਾਓ, ਅਤੇ ਇਸਦੇ ਬਿੰਦੂਆਂ ਵਿਚਕਾਰ ਪਾੜੇ ਬੈਂਡਿੰਗ ਵਜੋਂ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ।', 'ਅਤੇ ਘਣ ਦੀ ਸੀਮਾ ਤੋਂ ਬਾਹਰਲੇ ਰੰਗ ਲਈ ਬਸ ਕੋਈ ਜਵਾਬ ਉਡੀਕ ਨਹੀਂ ਰਿਹਾ ਹੁੰਦਾ।', 'ਇੱਕ LUT ਇੱਕ ਪਰਿਵਰਤਨ ਨੂੰ ਜੰਮਾ ਦਿੰਦਾ ਹੈ ਤਾਂ ਜੋ ਦੁਨੀਆ ਇਸਨੂੰ ਇੱਕ ਮੈਮੋਰੀ ਰੀਡ ਦੀ ਗਤੀ ਉੱਤੇ ਵਰਤ ਸਕੇ — ਇੰਜੀਨੀਅਰਿੰਗ ਅਤੇ ਕਲਾ, ਉਸੇ ਛੋਟੀ ਫਾਈਲ ਵਿੱਚ।']]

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
        with open(os.path.join(SUBS, f"ep9-lut.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "lut.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Not just a texture",
              2: "The conversion object",
              3: "The catch: immutable samplers",
              4: "The other catch: no sRGB decode"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Episode 10 — What is a YCbCr texture? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 3, 2026) — native-speaker review recommended before publishing.",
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
