"""Subtitles for What is a Bayer Filter?

Created Dec 30, 2026, with the episode (Ep52 of the 172-episode order). Eight languages: the English track plus sentence-aligned
translations in French, Spanish, Italian, Brazilian Portuguese,
European Portuguese, Chinese and Punjabi (one label per language,
Portuguese split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/bayer-filter.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/bayer-filter.en.studio.srt (English, pre-shifted by the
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




FR = [["Réduisez un capteur d'appareil photo à ses pièces utiles et il ne voit aucune couleur.", "C'est une grille de photosites — des millions de minuscules puits, chacun comptant les photons qui y tombent.", "Le compte est une luminosité et rien de plus : demandez à un photosite de quelle couleur était la lumière, et il n'a aucune réponse.", "Le silicium ne garde aucune trace de la longueur d'onde.", "Alors chaque photographie en couleur commence par une fiction polie : la couleur n'est pas mesurée partout.", "Elle est attribuée — par une feuille de filtres colorés posée sur la grille, un filtre par photosite, décidant à l'avance quelle couleur chaque puits a le droit de voir."], ['La feuille est une mosaïque, et son motif a été fixé en 1975.', "Bryce Bayer, chez Eastman Kodak, a breveté une matrice d'imagerie couleur qui répète une tuile de quatre filtres : rouge, vert, vert, bleu.", 'La moitié des photosites sont derrière du vert, un quart derrière du rouge, un quart derrière du bleu.', 'Le déséquilibre est le dessein même.', 'Dans le brevet de Bayer, les éléments verts sont les éléments de luminance — le canal de luminosité — et le rouge et le bleu sont la chrominance, la différence de couleur.', "La vision humaine fonctionne de la même façon : nous résolvons les détails fins surtout grâce à un signal de luminance dominé par le vert, et nous sommes comparativement négligents sur l'endroit exact où tombent le rouge et le bleu.", "Alors le motif dépense ses échantillons là où l'œil dépense son attention : le vert, échantillonné deux fois plus densément que chacun des autres."], ["Suivez l'arithmétique et une spécification change de sens.", "Un capteur de vingt-quatre mégapixels derrière un filtre de Bayer mesure douze millions d'échantillons verts, six millions de rouges et six millions de bleus.", "Chaque pixel du fichier qu'il alimente contient exactement une couleur mesurée ; les deux autres n'ont jamais été enregistrées à cet endroit.", "La tuile de Bayer n'est pas le seul arrangement — c'est le membre dominant d'une famille.", "Le X-Trans de Fujifilm brouille le motif en un bloc de six par six, de sorte qu'aucune rangée ni aucune colonne ne manque d'une couleur.", 'Certains capteurs de téléphone regroupent quatre sites de même couleur ensemble.', 'Les capteurs Foveon refusent entièrement la mosaïque et empilent leurs couleurs en couches.', "Mais le marché est le même partout : un capteur, une couleur par site, et une dette d'information manquante."], ["La mosaïque n'est pas gratuite.", "Chaque filtre laisse passer sa propre couleur et absorbe le reste, alors à chaque photosite environ les deux tiers de la lumière qui arrive sont rejetés avant de pouvoir être comptés — la couleur s'achète avec la sensibilité.", "Et ce que le capteur remet n'est pas une image.", "C'est un damier de mesures d'une seule couleur, un champ d'allure grise dont seul un ordinateur peut lire le motif comme de la couleur.", "La photographie n'existe pas encore.", 'Deux valeurs de couleur sur trois doivent encore y être estimées — inventées, soigneusement, à partir des voisins.', "Ensuite, l'estimation elle-même : le dématriçage."]]
ES = [['Reduce un sensor de cámara a sus piezas básicas y no puede ver ningún color.', 'Es una cuadrícula de fotositos — millones de pocillos diminutos, cada uno contando los fotones que caen en él.', 'La cuenta es un brillo y nada más: pregúntale a un fotosito de qué color era la luz, y no tiene respuesta.', 'El silicio no guarda ningún registro de la longitud de onda.', 'Así que cada fotografía en color comienza con una ficción amable: el color no se mide en todas partes.', 'Se asigna — mediante una lámina de filtros de colores colocada sobre la cuadrícula, un filtro por fotosito, decidiendo de antemano qué color puede ver cada pocillo.'], ['La lámina es un mosaico, y su patrón se fijó en 1975.', 'Bryce Bayer, en Eastman Kodak, patentó una matriz de imagen en color que repite una tesela de cuatro filtros: rojo, verde, verde, azul.', 'La mitad de los fotositos están detrás del verde, un cuarto detrás del rojo, un cuarto detrás del azul.', 'El desequilibrio es el diseño.', 'En la patente de Bayer, los elementos verdes son los elementos de luminancia — el canal de brillo — y el rojo y el azul son la crominancia, la diferencia de color.', 'La visión humana funciona igual: resolvemos el detalle fino sobre todo mediante una señal de luminancia dominada por el verde, y somos comparativamente descuidados sobre dónde caen exactamente el rojo y el azul.', 'Así que el patrón gasta sus muestras donde el ojo gasta su atención: el verde, muestreado con el doble de densidad que cualquiera de los otros.'], ['Sigue la aritmética y una especificación cambia de significado.', 'Un sensor de veinticuatro megapíxeles detrás de un filtro Bayer mide doce millones de muestras verdes, seis millones rojas y seis millones azules.', 'Cada píxel del archivo que alimenta contiene exactamente un color medido; los otros dos nunca se registraron en ese punto.', 'La tesela de Bayer no es la única disposición — es el miembro dominante de una familia.', 'El X-Trans de Fujifilm desordena el patrón en un bloque de seis por seis para que ninguna fila ni columna carezca de un color.', 'Algunos sensores de teléfono agrupan cuatro sitios del mismo color.', 'Los sensores Foveon rechazan el mosaico por completo y apilan sus colores en capas.', 'Pero el trato es el mismo en todas partes: un sensor, un color por sitio, y una deuda de información faltante.'], ['El mosaico no es gratis.', 'Cada filtro deja pasar su propio color y absorbe el resto, así que en cada fotosito aproximadamente dos tercios de la luz que llega se rechazan antes de poder contarse — el color se compra con sensibilidad.', 'Y lo que el sensor entrega no es una imagen.', 'Es un tablero de ajedrez de mediciones de un solo color, un campo de aspecto gris cuyo patrón solo una computadora puede leer como color.', 'La fotografía aún no existe.', 'Dos de cada tres valores de color todavía tienen que estimarse — inventarse, con cuidado, a partir de los vecinos.', 'A continuación, la estimación misma: la demosaiquización.']]
IT = [['Riduci un sensore fotografico alle sue parti essenziali e non riesce a vedere alcun colore.', 'È una griglia di fotositi — milioni di minuscoli pozzetti, ognuno dei quali conta i fotoni che vi cadono dentro.', "Il conteggio è una luminosità e nient'altro: chiedi a un fotosito di che colore fosse la luce, e non ha risposta.", "Il silicio non conserva alcuna traccia della lunghezza d'onda.", 'Così ogni fotografia a colori comincia con una gentile finzione: il colore non è misurato ovunque.', 'Viene assegnato — da un foglio di filtri colorati steso sulla griglia, un filtro per fotosito, decidendo in anticipo quale colore ogni pozzetto può vedere.'], ['Il foglio è un mosaico, e il suo schema fu stabilito nel 1975.', 'Bryce Bayer, alla Eastman Kodak, brevettò una matrice di imaging a colori che ripete una tessera di quattro filtri: rosso, verde, verde, blu.', 'Metà dei fotositi sta dietro il verde, un quarto dietro il rosso, un quarto dietro il blu.', 'Lo squilibrio è il progetto.', 'Nel brevetto di Bayer gli elementi verdi sono gli elementi di luminanza — il canale di luminosità — e il rosso e il blu sono la crominanza, la differenza di colore.', 'La visione umana funziona allo stesso modo: risolviamo i dettagli fini soprattutto attraverso un segnale di luminanza dominato dal verde, e siamo comparativamente distratti su dove cadano esattamente il rosso e il blu.', "Così lo schema spende i suoi campioni dove l'occhio spende la sua attenzione: il verde, campionato con densità doppia rispetto a ciascuno degli altri."], ["Segui l'aritmetica e una specifica cambia significato.", 'Un sensore da ventiquattro megapixel dietro un filtro Bayer misura dodici milioni di campioni verdi, sei milioni rossi e sei milioni blu.', 'Ogni pixel del file che alimenta contiene esattamente un colore misurato; gli altri due non sono mai stati registrati in quel punto.', "La tessera di Bayer non è l'unica disposizione — è il membro dominante di una famiglia.", "L'X-Trans di Fujifilm rimescola lo schema in un blocco sei per sei, così che nessuna riga né colonna resti senza un colore.", 'Alcuni sensori telefonici raggruppano quattro siti dello stesso colore.', 'I sensori Foveon rifiutano del tutto il mosaico e impilano i colori in strati.', 'Ma il patto è lo stesso ovunque: un sensore, un colore per sito, e un debito di informazione mancante.'], ['Il mosaico non è gratuito.', 'Ogni filtro lascia passare il proprio colore e assorbe il resto, così in ogni fotosito circa due terzi della luce in arrivo vengono respinti prima di poter essere contati — il colore si compra con la sensibilità.', "E ciò che il sensore consegna non è un'immagine.", "È una scacchiera di misurazioni a un solo colore, un campo dall'aspetto grigio il cui schema solo un computer può leggere come colore.", 'La fotografia non esiste ancora.', 'Due valori di colore su tre devono ancora esservi stimati — inventati, con cura, dai vicini.', 'Poi, la stima stessa: la demosaicizzazione.']]
PT_BR = [['Reduza um sensor de câmera às suas peças básicas e ele não consegue ver cor alguma.', 'É uma grade de fotossítios — milhões de pocinhos minúsculos, cada um contando os fótons que caem nele.', 'A contagem é um brilho e nada mais: pergunte a um fotossítio qual era a cor da luz, e ele não tem resposta.', 'O silício não guarda nenhum registro do comprimento de onda.', 'Então toda fotografia colorida começa com uma ficção educada: a cor não é medida em todos os lugares.', 'Ela é atribuída — por uma folha de filtros coloridos colocada sobre a grade, um filtro por fotossítio, decidindo com antecedência qual cor cada pocinho pode ver.'], ['A folha é um mosaico, e seu padrão foi definido em 1975.', 'Bryce Bayer, na Eastman Kodak, patenteou uma matriz de imagem colorida que repete um bloco de quatro filtros: vermelho, verde, verde, azul.', 'Metade dos fotossítios fica atrás do verde, um quarto atrás do vermelho, um quarto atrás do azul.', 'O desequilíbrio é o projeto.', 'Na patente de Bayer, os elementos verdes são os elementos de luminância — o canal de brilho — e o vermelho e o azul são a crominância, a diferença de cor.', 'A visão humana funciona do mesmo jeito: resolvemos os detalhes finos principalmente por um sinal de luminância dominado pelo verde, e somos comparativamente descuidados sobre onde exatamente o vermelho e o azul caem.', 'Então o padrão gasta suas amostras onde o olho gasta sua atenção: o verde, amostrado com o dobro da densidade de qualquer um dos outros.'], ['Siga a aritmética e uma especificação muda de significado.', 'Um sensor de vinte e quatro megapixels atrás de um filtro Bayer mede doze milhões de amostras verdes, seis milhões vermelhas e seis milhões azuis.', 'Cada pixel do arquivo que ele alimenta contém exatamente uma cor medida; as outras duas nunca foram registradas naquele ponto.', 'O bloco de Bayer não é o único arranjo — é o membro dominante de uma família.', 'O X-Trans da Fujifilm embaralha o padrão em um bloco de seis por seis, para que nenhuma linha nem coluna fique sem alguma cor.', 'Alguns sensores de celular agrupam quatro sítios da mesma cor.', 'Os sensores Foveon recusam o mosaico por completo e empilham suas cores em camadas.', 'Mas o acordo é o mesmo em todo lugar: um sensor, uma cor por sítio, e uma dívida de informação que falta.'], ['O mosaico não é grátis.', 'Cada filtro deixa passar sua própria cor e absorve o resto, então em cada fotossítio cerca de dois terços da luz que chega são rejeitados antes de poderem ser contados — a cor é comprada com sensibilidade.', 'E o que o sensor entrega não é uma imagem.', 'É um tabuleiro de xadrez de medições de uma só cor, um campo de aparência cinza cujo padrão só um computador consegue ler como cor.', 'A fotografia ainda não existe.', 'Dois de cada três valores de cor ainda precisam ser estimados nela — inventados, com cuidado, a partir dos vizinhos.', 'A seguir, a própria estimativa: a demosaicação.']]
PT_PT = [['Reduza um sensor de câmara às suas peças de trabalho e ele não consegue ver cor nenhuma.', 'É uma grelha de fotossítios — milhões de poços minúsculos, cada um a contar os fotões que nele caem.', 'A contagem é um brilho e mais nada: pergunte a um fotossítio qual era a cor da luz, e ele não tem resposta.', 'O silício não regista qualquer vestígio do comprimento de onda.', 'Assim, cada fotografia a cores começa com uma ficção cortês: a cor não é medida em todo o lado.', 'É atribuída — por uma folha de filtros coloridos posta sobre a grelha, um filtro por fotossítio, a decidir antecipadamente que cor cada poço está autorizado a ver.'], ['A folha é um mosaico, e o seu padrão ficou assente em 1975.', 'Bryce Bayer, na Eastman Kodak, patenteou uma matriz de imagem a cores que repete um mosaico de quatro filtros: vermelho, verde, verde, azul.', 'Metade dos fotossítios fica atrás do verde, um quarto atrás do vermelho, um quarto atrás do azul.', 'O desequilíbrio é o desenho.', 'Na patente de Bayer, os elementos verdes são os elementos de luminância — o canal de brilho — e o vermelho e o azul são a crominância, a diferença de cor.', 'A visão humana funciona da mesma maneira: resolvemos o detalhe fino sobretudo através de um sinal de luminância dominado pelo verde, e somos comparativamente descuidados quanto ao sítio exacto onde o vermelho e o azul caem.', 'Assim, o padrão gasta as suas amostras onde o olho gasta a sua atenção: o verde, amostrado com o dobro da densidade de qualquer um dos outros.'], ['Siga a aritmética e uma especificação muda de significado.', 'Um sensor de vinte e quatro megapíxeis atrás de um filtro Bayer mede doze milhões de amostras verdes, seis milhões vermelhas e seis milhões azuis.', 'Cada píxel do ficheiro que ele alimenta contém exactamente uma cor medida; as outras duas nunca foram registadas naquele ponto.', 'O mosaico de Bayer não é o único arranjo — é o membro dominante de uma família.', 'O X-Trans da Fujifilm baralha o padrão num bloco de seis por seis, para que nenhuma linha nem coluna fique sem alguma cor.', 'Alguns sensores de telemóvel agrupam quatro sítios da mesma cor.', 'Os sensores Foveon recusam o mosaico por inteiro e empilham as suas cores em camadas.', 'Mas o acordo é o mesmo em todo o lado: um sensor, uma cor por sítio, e uma dívida de informação em falta.'], ['O mosaico não é gratuito.', 'Cada filtro deixa passar a sua própria cor e absorve o resto, pelo que em cada fotossítio cerca de dois terços da luz que chega são rejeitados antes de poderem ser contados — a cor compra-se com sensibilidade.', 'E o que o sensor entrega não é uma imagem.', 'É um tabuleiro de medições de uma só cor, um campo de aspecto cinzento cujo padrão só um computador consegue ler como cor.', 'A fotografia ainda não existe.', 'Dois em cada três valores de cor ainda têm de ser estimados nela — inventados, cuidadosamente, a partir dos vizinhos.', 'A seguir, a própria estimativa: a demosaicação.']]
ZH = [['把相机传感器拆到只剩工作部件，它根本看不见颜色。', '它是一张光敏点网格——数百万个微小的井，每一个都在数落入其中的光子。', '计数只是一个亮度，别无其他：问一个光敏点光是什么颜色，它没有答案。', '硅不记录波长。', '所以每一张彩色照片都始于一个礼貌的虚构：颜色并非处处都被测量。', '它是被赋予的——靠一张铺在网格上的彩色滤光片，每个光敏点一片滤光片，预先决定每个井被允许看见哪种颜色。'], ['这张片是一个马赛克，它的图案在1975年就已定下。', '布莱斯·拜耳在伊士曼柯达公司获得了一项彩色成像阵列的专利，它重复一个由四个滤光片组成的单元：红、绿、绿、蓝。', '一半的光敏点在绿色后面，四分之一在红色后面，四分之一在蓝色后面。', '这种不平衡正是设计本身。', '在拜耳的专利中，绿色元素是亮度元素——亮度通道——红色和蓝色是色度，即颜色差异。', '人类视觉也是同样的工作方式：我们主要通过一个由绿色主导的亮度信号来分辨精细细节，而对于红色和蓝色究竟落在哪里，我们相对并不在意。', '所以这个图案把采样花在眼睛花注意力的地方：绿色，其采样密度是其他任何一种的两倍。'], ['顺着算术看，一个规格的含义就变了。', '一个位于拜耳滤镜后面的两千四百万像素传感器，测得一千二百万个绿色样本、六百万个红色样本和六百万个蓝色样本。', '它所供给的文件中的每一个像素都恰好包含一种被测量的颜色；另外两种从未在那个位置被记录过。', '拜耳的单元不是唯一的排列——它是一个家族中的主导成员。', '富士的X-Trans把图案打乱成一个六乘六的块，使得每一行和每一列都不缺少任何颜色。', '一些手机传感器把四个同色的位点分组在一起。', 'Foveon传感器完全拒绝马赛克，把颜色堆叠成层。', '但这笔交易到处都一样：一个传感器，每个位点一种颜色，以及一份缺失信息的债。'], ['马赛克不是免费的。', '每个滤光片让自己的颜色通过并吸收其余部分，所以在每个光敏点，大约三分之二的入射光在被计数之前就被挡掉了——颜色是用灵敏度买来的。', '而传感器交出来的不是一幅图画。', '它是一块单色测量的棋盘，一个看起来灰色的场，只有计算机才能把它的图案读成颜色。', '照片还不存在。', '其中每三个颜色值就有两个仍须被估计出来——从邻居那里小心地发明出来。', '接下来，是估计本身：去马赛克。']]
PA = [['ਕੈਮਰਾ ਸੈਂਸਰ ਨੂੰ ਉਸਦੇ ਕੰਮ ਵਾਲੇ ਹਿੱਸਿਆਂ ਤੱਕ ਉਤਾਰੋ ਅਤੇ ਉਹ ਬਿਲਕੁਲ ਕੋਈ ਰੰਗ ਨਹੀਂ ਦੇਖ ਸਕਦਾ।', 'ਇਹ ਫੋਟੋਸਾਈਟਾਂ ਦਾ ਇੱਕ ਜਾਲ ਹੈ — ਲੱਖਾਂ ਛੋਟੇ ਖੂਹ, ਹਰ ਇੱਕ ਉਸ ਵਿੱਚ ਡਿੱਗਣ ਵਾਲੇ ਫੋਟੋਨਾਂ ਨੂੰ ਗਿਣਦਾ ਹੈ।', 'ਗਿਣਤੀ ਇੱਕ ਚਮਕ ਹੈ ਅਤੇ ਹੋਰ ਕੁਝ ਨਹੀਂ: ਇੱਕ ਫੋਟੋਸਾਈਟ ਨੂੰ ਪੁੱਛੋ ਕਿ ਰੋਸ਼ਨੀ ਕਿਸ ਰੰਗ ਦੀ ਸੀ, ਅਤੇ ਉਸ ਕੋਲ ਕੋਈ ਜਵਾਬ ਨਹੀਂ।', 'ਸਿਲੀਕਾਨ ਤਰੰਗ-ਲੰਬਾਈ ਦਾ ਕੋਈ ਰਿਕਾਰਡ ਨਹੀਂ ਰੱਖਦਾ।', 'ਇਸ ਲਈ ਹਰ ਰੰਗੀਨ ਫੋਟੋਗ੍ਰਾਫ ਇੱਕ ਸ਼ਿਸ਼ਟ ਕਲਪਨਾ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ: ਰੰਗ ਹਰ ਥਾਂ ਨਹੀਂ ਮਾਪਿਆ ਜਾਂਦਾ।', 'ਇਹ ਸੌਂਪਿਆ ਜਾਂਦਾ ਹੈ — ਜਾਲ ਉੱਤੇ ਰੱਖੀ ਰੰਗੀਨ ਫਿਲਟਰਾਂ ਦੀ ਇੱਕ ਸ਼ੀਟ ਦੁਆਰਾ, ਹਰ ਫੋਟੋਸਾਈਟ ਲਈ ਇੱਕ ਫਿਲਟਰ, ਪਹਿਲਾਂ ਤੋਂ ਤੈਅ ਕਰਦੇ ਹੋਏ ਕਿ ਹਰ ਖੂਹ ਕਿਹੜਾ ਰੰਗ ਦੇਖ ਸਕਦਾ ਹੈ।'], ['ਸ਼ੀਟ ਇੱਕ ਮੋਜ਼ੇਕ ਹੈ, ਅਤੇ ਉਸਦਾ ਪੈਟਰਨ 1975 ਵਿੱਚ ਤੈਅ ਹੋਇਆ ਸੀ।', 'ਬ੍ਰਾਈਸ ਬੇਅਰ ਨੇ, ਈਸਟਮੈਨ ਕੋਡਕ ਵਿਖੇ, ਇੱਕ ਰੰਗ ਇਮੇਜਿੰਗ ਐਰੇ ਦਾ ਪੇਟੈਂਟ ਕਰਵਾਇਆ ਜੋ ਚਾਰ ਫਿਲਟਰਾਂ ਦੀ ਇੱਕ ਟਾਈਲ ਦੁਹਰਾਉਂਦਾ ਹੈ: ਲਾਲ, ਹਰਾ, ਹਰਾ, ਨੀਲਾ।', 'ਅੱਧੇ ਫੋਟੋਸਾਈਟ ਹਰੇ ਦੇ ਪਿੱਛੇ ਹਨ, ਇੱਕ ਚੌਥਾਈ ਲਾਲ ਦੇ ਪਿੱਛੇ, ਇੱਕ ਚੌਥਾਈ ਨੀਲੇ ਦੇ ਪਿੱਛੇ।', 'ਅਸੰਤੁਲਨ ਹੀ ਡਿਜ਼ਾਈਨ ਹੈ।', 'ਬੇਅਰ ਦੇ ਪੇਟੈਂਟ ਵਿੱਚ ਹਰੇ ਤੱਤ ਲੂਮੀਨੈਂਸ ਤੱਤ ਹਨ — ਚਮਕ ਚੈਨਲ — ਅਤੇ ਲਾਲ ਅਤੇ ਨੀਲਾ ਕ੍ਰੋਮੀਨੈਂਸ ਹਨ, ਰੰਗ ਦਾ ਫਰਕ।', "ਮਨੁੱਖੀ ਦ੍ਰਿਸ਼ਟੀ ਵੀ ਇਸੇ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦੀ ਹੈ: ਅਸੀਂ ਬਾਰੀਕ ਵੇਰਵਾ ਜ਼ਿਆਦਾਤਰ ਹਰੇ ਦੇ ਦਬਦਬੇ ਵਾਲੇ ਲੂਮੀਨੈਂਸ ਸਿਗਨਲ ਰਾਹੀਂ ਸੁਲਝਾਉਂਦੇ ਹਾਂ, ਅਤੇ ਅਸੀਂ ਇਸ ਬਾਰੇ ਤੁਲਨਾਤਮਕ ਤੌਰ 'ਤੇ ਲਾਪਰਵਾਹ ਹਾਂ ਕਿ ਲਾਲ ਅਤੇ ਨੀਲਾ ਠੀਕ ਕਿੱਥੇ ਪੈਂਦੇ ਹਨ।", 'ਇਸ ਲਈ ਪੈਟਰਨ ਆਪਣੇ ਨਮੂਨੇ ਉੱਥੇ ਖਰਚਦਾ ਹੈ ਜਿੱਥੇ ਅੱਖ ਆਪਣਾ ਧਿਆਨ ਖਰਚਦੀ ਹੈ: ਹਰਾ, ਦੂਜਿਆਂ ਵਿੱਚੋਂ ਕਿਸੇ ਨਾਲੋਂ ਦੁੱਗਣੀ ਘਣਤਾ ਨਾਲ ਨਮੂਨਾ ਲਿਆ ਗਿਆ।'], ['ਅੰਕਗਣਿਤ ਦਾ ਪਿੱਛਾ ਕਰੋ ਅਤੇ ਇੱਕ ਵਿਸ਼ੇਸ਼ਤਾ ਦਾ ਅਰਥ ਬਦਲ ਜਾਂਦਾ ਹੈ।', 'ਬੇਅਰ ਫਿਲਟਰ ਦੇ ਪਿੱਛੇ ਇੱਕ ਚੌਵੀ ਮੈਗਾਪਿਕਸਲ ਸੈਂਸਰ ਬਾਰਾਂ ਮਿਲੀਅਨ ਹਰੇ ਨਮੂਨੇ, ਛੇ ਮਿਲੀਅਨ ਲਾਲ ਅਤੇ ਛੇ ਮਿਲੀਅਨ ਨੀਲੇ ਮਾਪਦਾ ਹੈ।', "ਉਸ ਫਾਈਲ ਦਾ ਹਰ ਪਿਕਸਲ ਜਿਸਨੂੰ ਇਹ ਖੁਆਉਂਦਾ ਹੈ, ਠੀਕ ਇੱਕ ਮਾਪਿਆ ਰੰਗ ਰੱਖਦਾ ਹੈ; ਬਾਕੀ ਦੋ ਉਸ ਥਾਂ 'ਤੇ ਕਦੇ ਰਿਕਾਰਡ ਨਹੀਂ ਹੋਏ।", 'ਬੇਅਰ ਦੀ ਟਾਈਲ ਇੱਕੋ-ਇੱਕ ਵਿਵਸਥਾ ਨਹੀਂ ਹੈ — ਇਹ ਇੱਕ ਪਰਿਵਾਰ ਦਾ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਮੈਂਬਰ ਹੈ।', 'ਫੂਜੀਫਿਲਮ ਦਾ X-Trans ਪੈਟਰਨ ਨੂੰ ਛੇ-ਗੁਣਾ-ਛੇ ਬਲਾਕ ਵਿੱਚ ਉਲਝਾ ਦਿੰਦਾ ਹੈ ਤਾਂ ਜੋ ਕੋਈ ਕਤਾਰ ਜਾਂ ਕਾਲਮ ਕਿਸੇ ਰੰਗ ਤੋਂ ਵਾਂਝਾ ਨਾ ਰਹੇ।', 'ਕੁਝ ਫੋਨ ਸੈਂਸਰ ਚਾਰ ਇੱਕੋ-ਰੰਗੇ ਸਥਾਨਾਂ ਨੂੰ ਇਕੱਠਾ ਕਰਦੇ ਹਨ।', 'ਫੋਵੀਓਨ ਸੈਂਸਰ ਮੋਜ਼ੇਕ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਰੱਦ ਕਰਦੇ ਹਨ ਅਤੇ ਆਪਣੇ ਰੰਗਾਂ ਨੂੰ ਪਰਤਾਂ ਵਿੱਚ ਸਟੈਕ ਕਰਦੇ ਹਨ।', "ਪਰ ਸੌਦਾ ਹਰ ਥਾਂ ਇੱਕੋ ਹੈ: ਇੱਕ ਸੈਂਸਰ, ਹਰ ਸਥਾਨ 'ਤੇ ਇੱਕ ਰੰਗ, ਅਤੇ ਗੁੰਮ ਜਾਣਕਾਰੀ ਦਾ ਕਰਜ਼ਾ।"], ['ਮੋਜ਼ੇਕ ਮੁਫਤ ਨਹੀਂ ਹੈ।', "ਹਰ ਫਿਲਟਰ ਆਪਣਾ ਰੰਗ ਲੰਘਾਉਂਦਾ ਹੈ ਅਤੇ ਬਾਕੀ ਨੂੰ ਸੋਖ ਲੈਂਦਾ ਹੈ, ਇਸ ਲਈ ਹਰ ਫੋਟੋਸਾਈਟ 'ਤੇ ਆਉਣ ਵਾਲੀ ਰੋਸ਼ਨੀ ਦਾ ਲਗਭਗ ਦੋ-ਤਿਹਾਈ ਹਿੱਸਾ ਗਿਣੇ ਜਾਣ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਵਾਪਸ ਮੋੜ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ — ਰੰਗ ਸੰਵੇਦਨਸ਼ੀਲਤਾ ਨਾਲ ਖਰੀਦਿਆ ਜਾਂਦਾ ਹੈ।", 'ਅਤੇ ਜੋ ਸੈਂਸਰ ਸੌਂਪਦਾ ਹੈ ਉਹ ਤਸਵੀਰ ਨਹੀਂ ਹੈ।', 'ਇਹ ਇੱਕ-ਰੰਗੇ ਮਾਪਾਂ ਦਾ ਸ਼ਤਰੰਜ-ਬੋਰਡ ਹੈ, ਇੱਕ ਸਲੇਟੀ-ਦਿਸਣ ਵਾਲਾ ਖੇਤਰ ਜਿਸਦੇ ਪੈਟਰਨ ਨੂੰ ਸਿਰਫ ਕੰਪਿਊਟਰ ਹੀ ਰੰਗ ਵਜੋਂ ਪੜ੍ਹ ਸਕਦਾ ਹੈ।', 'ਫੋਟੋਗ੍ਰਾਫ ਅਜੇ ਮੌਜੂਦ ਨਹੀਂ ਹੈ।', 'ਉਸ ਵਿੱਚ ਹਰ ਤਿੰਨ ਰੰਗ ਮੁੱਲਾਂ ਵਿੱਚੋਂ ਦੋ ਅਜੇ ਅੰਦਾਜ਼ੇ ਲਗਾਏ ਜਾਣੇ ਹਨ — ਗੁਆਂਢੀਆਂ ਤੋਂ, ਧਿਆਨ ਨਾਲ, ਖੋਜੇ ਜਾਣੇ ਹਨ।', 'ਅੱਗੇ, ਅੰਦਾਜ਼ਾ ਖੁਦ: ਡੀਮੋਜ਼ੇਕਿੰਗ।']]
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
        with open(os.path.join(SUBS, f"bayer-filter.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "bayer-filter.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'A Sensor That Cannot See Color', 2: 'Two Green, One Red, One Blue', 3: 'What a Megapixel Really Counts', 4: 'The Debt'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Bayer Filter? ({NAMES[lang]})",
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
