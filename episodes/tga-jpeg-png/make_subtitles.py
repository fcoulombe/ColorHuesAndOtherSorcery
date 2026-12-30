"""Subtitles for the TGA/JPEG/PNG episode — What is TGA/JPEG/PNG?

Created Dec 21, 2026, with the episode (Ep46 of the 108-episode
order). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/tga-jpeg-png.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/tga-jpeg-png.en.studio.srt (English, pre-shifted by the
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




FR = [
    [
        'Commençons par le plus simple des trois : TGA.',
        "Le format a été défini en 1984, pour des cartes vidéo parmi les premières capables d'afficher la couleur vraie sur un ordinateur personnel.",
        'Un fichier TGA est à peine un format.',
        'Il commence par un en-tête court et fixe : la largeur, la hauteur, et le nombre de bits que porte chaque pixel.',
        "Viennent ensuite les pixels eux-mêmes, dans l'ordre.",
        "C'est presque tout.",
        'Il existe une astuce facultative : le codage par plages, effectué par paquets.',
        "Chaque paquet stocke soit ses pixels littéralement, soit répète une seule valeur de pixel, jusqu'à cent vingt-huit fois.",
        'La couleur plate se compresse bien ainsi ; les photographies ne rétrécissent presque pas, et TGA ne prétend pas le contraire.',
        "Et pourtant, il n'a jamais disparu : on le lit et on l'écrit encore constamment, pour une raison simple — c'est trivial à faire.",
        "Aucun état embrouillé, aucune table ; un programme de lecture ou d'écriture correct est réalisable en un après-midi.",
        "Quand un outil a besoin d'une image sur disque, la simplicité gagne.",
    ],
    [
        'JPEG est le compromis inverse : une vraie norme de compression, conçue pour les photographies.',
        "Il est arrivé en 1992, sous la forme de la Recommendation T.81 de l'ITU et de la norme ISO 10918-1.",
        "Le JPEG de base applique la recette partagée de l'épisode précédent.",
        "L'image est d'abord écrite comme une luminosité plus deux canaux de différence de couleur, généralement sous-échantillonnés.",
        'Ensuite, chaque canal est découpé en blocs de huit sur huit, et chaque bloc passe par la transformée en cosinus discrète, le DCT.',
        'Ses soixante-quatre pixels deviennent soixante-quatre coefficients : un pour la moyenne, les autres pour des motifs de plus en plus fins.',
        "Ensuite vient la quantification, l'étape avec perte : chaque coefficient est divisé par son entrée dans la table et arrondi, avec de grands pas pour les détails fins, de sorte que la plupart deviennent zéro.",
        'Les survivants sont lus en zigzag, du large au fin, et le codage entropique compacte les zéros rassemblés sans perte.',
        "Décodez, et vous obtenez une image proche, jamais l'image exacte.",
    ],
    [
        'PNG a été conçu pour faire la promesse inverse, pour une raison juridique.',
        "GIF, le format d'image du web, utilisait LZW — et à la fin de 1994, Unisys a annoncé des redevances sur son brevet.",
        'En quelques semaines, les développeurs concevaient un format que personne ne pourrait facturer.',
        'PNG, Portable Network Graphics, est devenu une Recommendation du World Wide Web Consortium le premier octobre 1996.',
        'Il ne perd jamais un pixel.',
        'Sa méthode comporte deux étapes.',
        "D'abord, chaque ligne de balayage est filtrée : l'encodeur choisit l'une des cinq façons de prédire chaque octet à partir des pixels déjà vus, et ne stocke que la différence.",
        'Ensuite, Deflate — RFC 1951 — associe LZ77, qui remplace les suites répétées par des pointeurs vers leur occurrence précédente, au codage de Huffman, qui donne des codes courts aux valeurs fréquentes.',
        "PNG transporte un canal alpha complet : une valeur d'opacité pour chaque pixel.",
    ],
    [
        "Trois formats, trois réponses à la même question : que peut jeter un fichier d'image ?",
        'TGA ne jette presque rien et ne demande presque rien : un en-tête, les pixels, une simple astuce de codage par plages — pour les cas où lire le fichier ne doit jamais être la partie difficile.',
        "JPEG jette ce que l'œil a le moins de chances de remarquer, guidé par ses tables de quantification, et rend les photographies assez petites pour être stockées par milliers.",
        'Ses dégâts sont pourtant réels : les bords nets, la couleur plate et le texte sont exactement là où ses blocs et ses arrondis se voient.',
        "PNG ne jette rien : le filtrage et Deflate ne suppriment que le gaspillage, de sorte que l'image décodée correspond à l'originale pixel par pixel — ce qui explique pourquoi il convient aux graphiques et aux captures d'écran.",
        'Son prix est la taille : sur une photographie, il ne peut pas approcher JPEG.',
        'Chaque réponse est juste pour le travail pour lequel elle a été conçue.',
    ],
]


ES = [
    [
        'Empecemos por el más simple de los tres: TGA.',
        'El formato se definió en 1984, para tarjetas de video entre las primeras que podían mostrar color verdadero en una computadora personal.',
        'Un archivo TGA apenas es un formato.',
        'Comienza con un encabezado corto y fijo: qué tan ancha, qué tan alta, y cuántos bits lleva cada píxel.',
        'Luego vienen los píxeles mismos, en orden.',
        'Eso es casi todo.',
        'Hay un truco opcional: la codificación por longitud de racha, hecha en paquetes.',
        'Cada paquete o bien almacena sus píxeles literalmente, o bien repite un solo valor de píxel, hasta ciento veintiocho veces.',
        'El color plano se comprime bien así; las fotografías apenas se reducen, y TGA no pretende lo contrario.',
        'Y sin embargo nunca desapareció: todavía se lee y se escribe constantemente, por una razón sencilla: hacerlo es trivial.',
        'Sin ningún estado enredado, sin tablas; un programa lector o escritor correcto es trabajo de una tarde.',
        'Cuando una herramienta necesita una imagen en disco, lo simple gana.',
    ],
    [
        'JPEG es el trato opuesto: un verdadero estándar de compresión, construido para fotografías.',
        'Llegó en 1992, como Recommendation T.81 de la ITU y estándar ISO 10918-1.',
        'El JPEG básico aplica la receta compartida del episodio anterior.',
        'La imagen se escribe primero como brillo más dos canales de diferencia de color, generalmente submuestreados.',
        'Luego cada canal se corta en bloques de ocho por ocho, y cada bloque pasa por la transformada de coseno discreta, el DCT.',
        'Sus sesenta y cuatro píxeles se convierten en sesenta y cuatro coeficientes: uno para el promedio, el resto para patrones cada vez más finos.',
        'Después, la cuantización, el paso con pérdida: cada coeficiente se divide por su entrada en la tabla y se redondea, con pasos grandes para el detalle fino, de modo que la mayoría se vuelven cero.',
        'Los sobrevivientes se leen en zigzag, de lo amplio a lo fino, y la codificación de entropía empaqueta los ceros reunidos sin pérdida.',
        'Decodifica, y obtienes una imagen cercana, nunca la exacta.',
    ],
    [
        'PNG fue construido para hacer la promesa opuesta, por una razón legal.',
        'GIF, el formato de imagen de la web, usaba LZW — y a finales de 1994 Unisys anunció regalías por su patente.',
        'En pocas semanas, los desarrolladores estaban diseñando uno por el que nadie pudiera cobrar.',
        'PNG, Portable Network Graphics, se convirtió en una Recommendation del World Wide Web Consortium el primero de octubre de 1996.',
        'Nunca pierde un píxel.',
        'Su método tiene dos etapas.',
        'Primero, cada línea de escaneo se filtra: el codificador elige una de cinco formas de predecir cada byte a partir de píxeles ya vistos, y almacena solo la diferencia.',
        'Segundo, Deflate — RFC 1951 — combina LZ77, que reemplaza los tramos repetidos con punteros a su aparición anterior, con la codificación Huffman, que da códigos cortos a los valores frecuentes.',
        'PNG lleva un canal alfa completo: un valor de opacidad para cada píxel.',
    ],
    [
        'Tres formatos, tres respuestas a la misma pregunta: ¿qué puede desechar un archivo de imagen?',
        'TGA desecha casi nada y pide casi nada: un encabezado, los píxeles, un simple truco de codificación por longitud de racha — para cuando leer el archivo nunca debe ser la parte difícil.',
        'JPEG desecha lo que el ojo tiene menos probabilidades de echar de menos, guiado por sus tablas de cuantización, y hace que las fotografías sean lo bastante pequeñas para almacenarlas por miles.',
        'Sin embargo, su daño es real: los bordes afilados, el color plano y el texto son exactamente donde se notan sus bloques y su redondeo.',
        'PNG no desecha nada: el filtrado y Deflate eliminan solo desperdicio, de modo que la imagen decodificada coincide con la original píxel por píxel — por lo que conviene a gráficos y capturas de pantalla.',
        'Su precio es el tamaño: en una fotografía no puede acercarse a JPEG.',
        'Cada respuesta es correcta para el trabajo para el que fue construida.',
    ],
]


IT = [
    [
        'Partiamo dal più semplice dei tre: TGA.',
        'Il formato è stato definito nel 1984, per schede video tra le prime in grado di mostrare il colore vero su un personal computer.',
        'Un file TGA è a malapena un formato.',
        "Si apre con un'intestazione breve e fissa: quanto è larga, quanto è alta l'immagine, e quanti bit porta ogni pixel.",
        'Poi arrivano i pixel stessi, in ordine.',
        'È quasi tutto qui.',
        "C'è un trucco facoltativo: la codifica run-length, fatta a pacchetti.",
        'Ogni pacchetto memorizza i suoi pixel letteralmente, oppure ripete un singolo valore di pixel, fino a centoventotto volte.',
        'Il colore piatto si comprime bene in quel modo; le fotografie si riducono a malapena, e TGA non finge il contrario.',
        'Eppure non è mai scomparso: viene ancora letto e scritto costantemente, per una ragione semplice: farlo è banale.',
        'Nessuno stato intricato, nessuna tabella; un programma di lettura o scrittura corretto è un lavoro di un pomeriggio.',
        "Quando uno strumento ha bisogno di un'immagine su disco, vince la semplicità.",
    ],
    [
        "JPEG è l'accordo opposto: un vero standard di compressione, costruito per le fotografie.",
        "È arrivato nel 1992, come Recommendation T.81 dell'ITU e standard ISO 10918-1.",
        "Il JPEG di base applica la ricetta condivisa dell'episodio precedente.",
        "L'immagine viene prima scritta come luminosità più due canali di differenza di colore, di solito sottocampionati.",
        'Poi ogni canale viene tagliato in blocchi di otto per otto, e ogni blocco passa attraverso la trasformata discreta del coseno, il DCT.',
        'I suoi sessantaquattro pixel diventano sessantaquattro coefficienti: uno per la media, gli altri per motivi sempre più fini.',
        'Poi, la quantizzazione, il passo con perdita: ogni coefficiente viene diviso per la sua voce nella tabella e arrotondato, con passi grandi per i dettagli fini, così la maggior parte diventa zero.',
        'I sopravvissuti vengono letti a zigzag, dal largo al fine, e la codifica entropica impacchetta gli zeri raccolti senza perdita.',
        "Decodifica, e ottieni un'immagine vicina, mai quella esatta.",
    ],
    [
        'PNG è stato costruito per fare la promessa opposta, per una ragione legale.',
        'GIF, il formato immagine del web, usava LZW — e alla fine del 1994 Unisys annunciò royalties sul suo brevetto.',
        'Nel giro di poche settimane, gli sviluppatori stavano progettando un formato per cui nessuno potesse far pagare.',
        'PNG, Portable Network Graphics, è diventato una Recommendation del World Wide Web Consortium il primo ottobre 1996.',
        'Non perde mai un pixel.',
        'Il suo metodo ha due fasi.',
        'Prima, ogni linea di scansione viene filtrata: il codificatore sceglie uno dei cinque modi per prevedere ogni byte dai pixel già visti, e memorizza solo la differenza.',
        'Poi, Deflate — RFC 1951 — abbina LZ77, che sostituisce i tratti ripetuti con puntatori alla loro occorrenza precedente, alla codifica di Huffman, che dà codici brevi ai valori frequenti.',
        'PNG trasporta un canale alfa completo: un valore di opacità per ogni pixel.',
    ],
    [
        'Tre formati, tre risposte alla stessa domanda: cosa può buttare via un file immagine?',
        "TGA butta via quasi niente e chiede quasi niente: un'intestazione, i pixel, un semplice trucco di codifica run-length — per quando leggere il file non deve mai essere la parte difficile.",
        "JPEG butta via ciò che l'occhio ha meno probabilità di notare, guidato dalle sue tabelle di quantizzazione, e rende le fotografie abbastanza piccole da memorizzarle a migliaia.",
        'Il suo danno è però reale: i bordi netti, il colore piatto e il testo sono esattamente dove si vedono i suoi blocchi e arrotondamenti.',
        "PNG non butta via niente: il filtraggio e Deflate rimuovono solo spreco, così l'immagine decodificata corrisponde all'originale pixel per pixel — ed è per questo che è adatto a grafica e screenshot.",
        "Il suo prezzo è la dimensione: su una fotografia non può avvicinarsi a JPEG.",
        'Ogni risposta è giusta per il lavoro per cui è stata costruita.',
    ],
]


PT_BR = [
    [
        'Comece pelo mais simples dos três: TGA.',
        'O formato foi definido em 1984, para placas de vídeo entre as primeiras que podiam mostrar cor verdadeira em um computador pessoal.',
        'Um arquivo TGA mal é um formato.',
        'Ele começa com um cabeçalho curto e fixo: qual é a largura, qual é a altura, e quantos bits cada pixel carrega.',
        'Depois vêm os próprios pixels, em ordem.',
        'Isso é quase tudo.',
        'Há um truque opcional: codificação por comprimento de sequência, feita em pacotes.',
        'Cada pacote ou armazena seus pixels literalmente, ou repete um único valor de pixel, até cento e vinte e oito vezes.',
        'A cor plana comprime bem dessa forma; as fotografias mal encolhem, e o TGA não finge o contrário.',
        'E ainda assim ele nunca desapareceu: ainda é lido e escrito constantemente, por um motivo simples: fazer isso é trivial.',
        'Nenhum estado emaranhado, nenhuma tabela; um leitor ou gravador correto é trabalho de uma tarde.',
        'Quando uma ferramenta precisa de uma imagem em disco, o simples vence.',
    ],
    [
        'JPEG é o acordo oposto: um padrão de compressão de verdade, feito para fotografias.',
        'Ele chegou em 1992, como Recommendation T.81 da ITU e padrão ISO 10918-1.',
        'O JPEG básico aplica a receita compartilhada do episódio anterior.',
        'A imagem é primeiro escrita como brilho mais dois canais de diferença de cor, geralmente subamostrados.',
        'Depois, cada canal é cortado em blocos de oito por oito, e cada bloco passa pela transformada discreta de cosseno, o DCT.',
        'Seus sessenta e quatro pixels se tornam sessenta e quatro coeficientes: um para a média, o restante para padrões cada vez mais finos.',
        'Em seguida, a quantização, a etapa com perdas: cada coeficiente é dividido por sua entrada na tabela e arredondado, com passos grandes para detalhes finos, de modo que a maioria se torna zero.',
        'Os sobreviventes são lidos em zigue-zague, do amplo ao fino, e a codificação de entropia empacota os zeros reunidos sem perdas.',
        'Decodifique, e você obtém uma imagem próxima, nunca a exata.',
    ],
    [
        'PNG foi feito para fazer a promessa oposta, por um motivo legal.',
        'GIF, o formato de imagem da web, usava LZW — e no final de 1994 a Unisys anunciou royalties pela sua patente.',
        'Em poucas semanas, os desenvolvedores estavam projetando um pelo qual ninguém pudesse cobrar.',
        'PNG, Portable Network Graphics, tornou-se uma Recommendation do World Wide Web Consortium em primeiro de outubro de 1996.',
        'Ele nunca perde um pixel.',
        'Seu método tem dois estágios.',
        'Primeiro, cada linha de varredura é filtrada: o codificador escolhe uma de cinco maneiras de prever cada byte a partir de pixels já vistos, e armazena apenas a diferença.',
        'Segundo, Deflate — RFC 1951 — combina LZ77, que substitui trechos repetidos por ponteiros para sua ocorrência anterior, com a codificação de Huffman, que dá códigos curtos a valores frequentes.',
        'PNG carrega um canal alfa completo: um valor de opacidade para cada pixel.',
    ],
    [
        'Três formatos, três respostas para a mesma pergunta: o que um arquivo de imagem pode jogar fora?',
        'TGA joga fora quase nada e pede quase nada: um cabeçalho, os pixels, um truque simples de codificação por comprimento de sequência — para quando ler o arquivo nunca deve ser a parte difícil.',
        'JPEG joga fora o que o olho tem menos probabilidade de sentir falta, guiado por suas tabelas de quantização, e torna as fotografias pequenas o suficiente para armazená-las aos milhares.',
        'Seu dano é real, porém: bordas nítidas, cor plana e texto são exatamente onde seus blocos e arredondamentos aparecem.',
        'PNG não joga fora nada: a filtragem e o Deflate removem apenas desperdício, de modo que a imagem decodificada corresponde à original pixel por pixel — e é por isso que ele serve para gráficos e capturas de tela.',
        'Seu preço é o tamanho: em uma fotografia ele não pode se aproximar do JPEG.',
        'Cada resposta é certa para o trabalho para o qual foi feita.',
    ],
]


PT_PT = [
    [
        'Comece pelo mais simples dos três: TGA.',
        'O formato foi definido em 1984, para placas de vídeo entre as primeiras que podiam mostrar cor verdadeira num computador pessoal.',
        'Um ficheiro TGA mal é um formato.',
        'Abre com um cabeçalho curto e fixo: qual é a largura, qual é a altura, e quantos bits cada pixel transporta.',
        'Depois vêm os próprios pixels, por ordem.',
        'Isso é quase tudo.',
        'Há um truque opcional: codificação por comprimento de sequência, feita em pacotes.',
        'Cada pacote ou armazena os seus pixels literalmente, ou repete um único valor de pixel, até cento e vinte e oito vezes.',
        'A cor plana comprime bem dessa forma; as fotografias mal encolhem, e o TGA não finge o contrário.',
        'E, ainda assim, nunca desapareceu: continua a ser lido e escrito constantemente, por uma razão simples: fazê-lo é trivial.',
        'Nenhum estado emaranhado, nenhuma tabela; um programa de leitura ou escrita correto é trabalho de uma tarde.',
        'Quando uma ferramenta precisa de uma imagem em disco, o simples vence.',
    ],
    [
        'JPEG é o acordo oposto: uma verdadeira norma de compressão, construída para fotografias.',
        'Chegou em 1992, como Recommendation T.81 da ITU e norma ISO 10918-1.',
        'O JPEG de base aplica a receita partilhada do episódio anterior.',
        'A imagem é primeiro escrita como brilho mais dois canais de diferença de cor, geralmente subamostrados.',
        'Depois, cada canal é cortado em blocos de oito por oito, e cada bloco passa pela transformada discreta de cosseno, o DCT.',
        'Os seus sessenta e quatro pixels tornam-se sessenta e quatro coeficientes: um para a média, o restante para padrões cada vez mais finos.',
        'Seguidamente, a quantização, a etapa com perdas: cada coeficiente é dividido pela sua entrada na tabela e arredondado, com passos grandes para o detalhe fino, de modo que a maioria se torna zero.',
        'Os sobreviventes são lidos em ziguezague, do largo ao fino, e a codificação de entropia empacota os zeros reunidos sem perdas.',
        'Descodifique, e obtém uma imagem próxima, nunca a exata.',
    ],
    [
        'PNG foi construído para fazer a promessa oposta, por uma razão legal.',
        'GIF, o formato de imagem da web, usava um algoritmo chamado LZW — e no final de 1994 a Unisys anunciou royalties pela sua patente.',
        'Em poucas semanas, os programadores estavam a conceber um pelo qual ninguém pudesse cobrar.',
        'PNG, Portable Network Graphics, tornou-se uma Recommendation do World Wide Web Consortium a um de outubro de 1996.',
        'Nunca perde um pixel.',
        'O seu método tem duas fases.',
        'Primeiro, cada linha de varrimento é filtrada: o codificador escolhe uma de cinco formas de prever cada byte a partir de pixels já vistos, e armazena apenas a diferença.',
        'Segundo, Deflate — RFC 1951 — combina LZ77, que substitui troços repetidos por ponteiros para a sua ocorrência anterior, com a codificação de Huffman, que dá códigos curtos a valores frequentes.',
        'PNG transporta um canal alfa completo: um valor de opacidade para cada pixel.',
    ],
    [
        'Três formatos, três respostas à mesma pergunta: o que pode um ficheiro de imagem deitar fora?',
        'TGA deita fora quase nada e pede quase nada: um cabeçalho, os pixels, um truque simples de codificação por comprimento de sequência — para quando ler o ficheiro nunca deve ser a parte difícil.',
        'JPEG deita fora o que o olho tem menos probabilidade de dar por falta, guiado pelas suas tabelas de quantização, e torna as fotografias suficientemente pequenas para as armazenar aos milhares.',
        'O seu dano é real, porém: arestas nítidas, cor plana e texto são exatamente onde os seus blocos e arredondamentos se veem.',
        'PNG não deita fora nada: a filtragem e o Deflate removem apenas desperdício, de modo que a imagem descodificada corresponde à original pixel a pixel, e é por isso que serve para gráficos e capturas de ecrã.',
        'O seu preço é o tamanho: numa fotografia não pode aproximar-se de JPEG.',
        'Cada resposta é certa para o trabalho para o qual foi construída.',
    ],
]


ZH = [
    [
        '先从三者中最简单的开始：TGA。',
        '该格式于 1984 年定义，用于首批能在个人计算机上显示真彩色的视频板卡。',
        'TGA 文件几乎算不上一种格式。',
        '它以一个简短的固定文件头开头，说明图像有多宽、多高，以及每个像素携带多少位。',
        '然后是像素本身，按顺序排列。',
        '差不多就是这些。',
        '有一个可选技巧：游程编码，以数据包形式进行。',
        '每个数据包要么逐字存储其像素，要么重复单个像素值，最多重复一百二十八次。',
        '平坦颜色用这种方式压缩得很好；照片几乎不会缩小，TGA 也不假装并非如此。',
        '然而它从未消失：仍然不断被读写，原因很简单——这样做非常容易。',
        '没有纠缠状态，没有表格；一个正确的读取器或写入器只是一个下午的工作。',
        '当工具只需要在磁盘上有一张图像时，简单获胜。',
    ],
    [
        'JPEG 是相反的交易：一种真正的压缩标准，专为照片而建。',
        '它于 1992 年问世，作为 ITU 的 Recommendation T.81 和 ISO 标准 10918-1。',
        '基线 JPEG 采用上一集的共同方法。',
        '图像首先被写成亮度加两个色差通道，通常被子采样。',
        '然后每个通道被切成八乘八的块，每个块都经过离散余弦变换，即 DCT。',
        '它的六十四个像素变成六十四个系数：一个代表平均值，其余代表越来越精细的图案。',
        '接下来是量化，这个有损步骤：每个系数除以它在表中的条目并四舍五入，对精细细节使用大步长，因此大多数系数变为零。',
        '幸存者按之字形读取，从粗到细，熵编码将聚集的零无损打包。',
        '解码后，你得到一张接近的图像，永远不是完全相同的那张。',
    ],
    [
        'PNG 的建立是为了做出相反的承诺，原因是法律方面的。',
        'GIF 是网络的图像格式，它使用 LZW，1994 年底，Unisys 宣布对其专利收取版税。',
        '几周之内，开发者们就在设计一种没人能收费的格式。',
        'PNG，即 Portable Network Graphics，于 1996 年 10 月 1 日成为 World Wide Web Consortium 的 Recommendation。',
        '它从不丢失一个像素。',
        '它的方法有两个阶段。',
        '第一，每个扫描行都被过滤：编码器从五种方法中选择一种，根据已见的像素预测每个字节，并且只存储差值。',
        '第二，Deflate——RFC 1951——将 LZ77 与 Huffman 编码配对：LZ77 用一个指回其先前出现位置的指针替换重复的片段，Huffman 编码则为频繁值提供短代码。',
        'PNG 携带一个完整的 alpha 通道：每个像素都有一个不透明度值。',
    ],
    [
        '三种格式，对同一问题给出三种答案：图像文件可以丢弃什么？',
        'TGA 几乎不丢弃任何东西，也几乎不要求任何东西：一个文件头、像素，以及一个简单的游程技巧——用于读取文件绝不能成为困难部分的场合。',
        'JPEG 在其量化表的引导下，丢弃眼睛最不可能注意到的内容，使照片小到可以成千上万地存储。',
        '不过，它的损害是真实的：锐利的边缘、平坦的颜色和文字正是其块和舍入显现的地方。',
        'PNG 什么都不丢弃：过滤和 Deflate 只去除浪费，因此解码后的图像与原始图像逐像素匹配——这就是为什么它适合图形和截图。',
        '它的代价是大小：在照片上它无法接近 JPEG。',
        '每个答案都适合它所要做的工作。',
    ],
]


PA = [
    [
        'ਤਿੰਨਾਂ ਵਿੱਚੋਂ ਸਭ ਤੋਂ ਸਰਲ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ: TGA.',
        'ਇਹ ਫਾਰਮੈਟ 1984 ਵਿਚ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ ਗਿਆ ਸੀ, ਉਹਨਾਂ ਪਹਿਲੀਆਂ ਵੀਡੀਓ ਬੋਰਡਾਂ ਲਈ ਜੋ ਨਿੱਜੀ ਕੰਪਿਊਟਰ ਉੱਤੇ ਸੱਚਾ ਰੰਗ ਦਿਖਾ ਸਕਦੀਆਂ ਸਨ.',
        'TGA ਫਾਈਲ ਮੁਸ਼ਕਲ ਨਾਲ ਹੀ ਇੱਕ ਫਾਰਮੈਟ ਹੈ.',
        'ਇਹ ਇੱਕ ਛੋਟੇ, ਸਥਿਰ ਹੈਡਰ ਨਾਲ ਖੁੱਲ੍ਹਦੀ ਹੈ ਜੋ ਦੱਸਦਾ ਹੈ ਕਿ ਤਸਵੀਰ ਕਿੰਨੀ ਚੌੜੀ ਅਤੇ ਕਿੰਨੀ ਉੱਚੀ ਹੈ, ਅਤੇ ਹਰ ਪਿਕਸਲ ਕਿੰਨੇ ਬਿੱਟ ਲੈ ਕੇ ਜਾਂਦਾ ਹੈ.',
        'ਫਿਰ ਪਿਕਸਲ ਆਪ ਆਉਂਦੇ ਹਨ, ਕ੍ਰਮ ਵਿੱਚ.',
        'ਇਹ ਲਗਭਗ ਸਭ ਕੁਝ ਹੈ.',
        'ਇੱਕ ਵਿਕਲਪਿਕ ਚਾਲ ਹੈ: ਰਨ-ਲੈਂਥ ਏਨਕੋਡਿੰਗ, ਪੈਕੇਟਾਂ ਵਿੱਚ ਕੀਤੀ ਜਾਂਦੀ ਹੈ.',
        'ਹਰ ਪੈਕੇਟ ਜਾਂ ਤਾਂ ਆਪਣੇ ਪਿਕਸਲ ਸ਼ਾਬਦਿਕ ਤੌਰ ਉੱਤੇ ਸਟੋਰ ਕਰਦਾ ਹੈ, ਜਾਂ ਇੱਕ ਸਿੰਗਲ ਪਿਕਸਲ ਮੁੱਲ ਨੂੰ ਇੱਕ ਸੌ ਅਠਾਈ ਵਾਰ ਤੱਕ ਦੁਹਰਾਉਂਦਾ ਹੈ.',
        'ਫਲੈਟ ਰੰਗ ਇਸ ਤਰ੍ਹਾਂ ਚੰਗੀ ਤਰ੍ਹਾਂ ਸੰਕੁਚਿਤ ਹੁੰਦਾ ਹੈ; ਇੱਕ ਫੋਟੋ ਮੁਸ਼ਕਲ ਨਾਲ ਹੀ ਸੁੰਗੜਦੀ ਹੈ, ਅਤੇ TGA ਇਸ ਤੋਂ ਉਲਟ ਦਿਖਾਵਾ ਨਹੀਂ ਕਰਦਾ.',
        'ਅਤੇ ਫਿਰ ਵੀ ਇਹ ਕਦੇ ਦੂਰ ਨਹੀਂ ਗਿਆ: ਇਹ ਅਜੇ ਵੀ ਲਗਾਤਾਰ ਪੜ੍ਹਿਆ ਅਤੇ ਲਿਖਿਆ ਜਾਂਦਾ ਹੈ, ਇੱਕ ਸਾਦੇ ਕਾਰਨ ਕਰਕੇ: ਅਜਿਹਾ ਕਰਨਾ ਬਹੁਤ ਸੌਖਾ ਹੈ.',
        'ਕੋਈ ਉਲਝੀ ਹੋਈ ਸਥਿਤੀ ਨਹੀਂ, ਕੋਈ ਟੇਬਲ ਨਹੀਂ; ਇੱਕ ਸਹੀ ਰੀਡਰ ਜਾਂ ਰਾਈਟਰ ਇੱਕ ਦੁਪਹਿਰ ਦਾ ਕੰਮ ਹੈ.',
        'ਜਦੋਂ ਇੱਕ ਟੂਲ ਨੂੰ ਡਿਸਕ ਉੱਤੇ ਇੱਕ ਤਸਵੀਰ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ, ਤਾਂ ਸਰਲ ਜਿੱਤਦਾ ਹੈ.',
    ],
    [
        'JPEG ਉਲਟ ਸੌਦਾ ਹੈ: ਇੱਕ ਅਸਲੀ ਸੰਕੁਚਨ ਮਿਆਰ, ਫੋਟੋਆਂ ਲਈ ਬਣਾਇਆ ਗਿਆ.',
        'ਇਹ 1992 ਵਿੱਚ ਆਇਆ, ITU Recommendation T.81 ਅਤੇ ISO ਮਿਆਰ 10918-1 ਵਜੋਂ.',
        'Baseline JPEG ਪਿਛਲੇ ਐਪੀਸੋਡ ਦੀ ਸਾਂਝੀ ਵਿਧੀ ਉੱਤੇ ਕੰਮ ਕਰਦਾ ਹੈ.',
        'ਤਸਵੀਰ ਨੂੰ ਪਹਿਲਾਂ ਚਮਕ ਅਤੇ ਦੋ ਰੰਗ-ਅੰਤਰ ਚੈਨਲਾਂ ਵਜੋਂ ਲਿਖਿਆ ਜਾਂਦਾ ਹੈ, ਆਮ ਤੌਰ ਉੱਤੇ ਸਬਸੈਂਪਲ ਕੀਤੇ ਜਾਂਦੇ ਹਨ.',
        'ਫਿਰ ਹਰ ਚੈਨਲ ਨੂੰ ਅੱਠ ਬਾਈ ਅੱਠ ਦੇ ਬਲਾਕਾਂ ਵਿੱਚ ਕੱਟਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਹਰ ਬਲਾਕ ਡਿਸਕ੍ਰੀਟ ਕੋਸਾਈਨ ਟ੍ਰਾਂਸਫਾਰਮ, DCT, ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ.',
        'ਇਸ ਦੇ ਚੌਂਹਠ ਪਿਕਸਲ ਚੌਂਹਠ ਗੁਣਾਂਕ ਬਣ ਜਾਂਦੇ ਹਨ: ਇੱਕ ਔਸਤ ਲਈ, ਬਾਕੀ ਹੋਰ ਬਾਰੀਕ ਪੈਟਰਨਾਂ ਲਈ.',
        'ਅੱਗੇ, ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ, ਨੁਕਸਾਨ ਵਾਲਾ ਕਦਮ: ਹਰ ਗੁਣਾਂਕ ਨੂੰ ਟੇਬਲ ਵਿੱਚ ਇਸ ਦੀ ਐਂਟਰੀ ਨਾਲ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਗੋਲ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਬਾਰੀਕ ਵੇਰਵੇ ਲਈ ਵੱਡੇ ਕਦਮਾਂ ਨਾਲ, ਇਸ ਲਈ ਜ਼ਿਆਦਾਤਰ ਜ਼ੀਰੋ ਬਣ ਜਾਂਦੇ ਹਨ.',
        'ਬਚੇ ਹੋਏ ਨੂੰ ਜ਼ਿਗਜ਼ੈਗ ਵਿੱਚ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ, ਚੌੜੇ ਤੋਂ ਬਾਰੀਕ ਤੱਕ, ਅਤੇ ਐਂਟਰੋਪੀ ਕੋਡਿੰਗ ਇਕੱਠੇ ਹੋਏ ਜ਼ੀਰੋ ਨੂੰ ਬਿਨਾਂ ਨੁਕਸਾਨ ਦੇ ਪੈਕ ਕਰਦੀ ਹੈ.',
        'ਡੀਕੋਡ ਕਰੋ, ਅਤੇ ਤੁਹਾਨੂੰ ਇੱਕ ਨੇੜਲੀ ਤਸਵੀਰ ਮਿਲਦੀ ਹੈ, ਕਦੇ ਵੀ ਸਹੀ ਵਾਲੀ ਨਹੀਂ.',
    ],
    [
        'PNG ਨੂੰ ਉਲਟ ਵਾਅਦਾ ਕਰਨ ਲਈ ਬਣਾਇਆ ਗਿਆ ਸੀ, ਇੱਕ ਕਾਨੂੰਨੀ ਕਾਰਨ ਕਰਕੇ.',
        'GIF, ਵੈੱਬ ਦਾ ਤਸਵੀਰ ਫਾਰਮੈਟ, LZW ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਸੀ — ਅਤੇ 1994 ਦੇ ਅੰਤ ਵਿੱਚ Unisys ਨੇ ਇਸ ਦੇ ਪੇਟੈਂਟ ਉੱਤੇ ਰਾਇਲਟੀ ਦਾ ਐਲਾਨ ਕੀਤਾ.',
        'ਹਫ਼ਤਿਆਂ ਦੇ ਅੰਦਰ, ਡਿਵੈਲਪਰ ਇੱਕ ਅਜਿਹਾ ਫਾਰਮੈਟ ਤਿਆਰ ਕਰ ਰਹੇ ਸਨ ਜਿਸ ਲਈ ਕੋਈ ਵੀ ਚਾਰਜ ਨਹੀਂ ਕਰ ਸਕਦਾ ਸੀ.',
        'PNG, Portable Network Graphics, ਪਹਿਲੀ ਅਕਤੂਬਰ, 1996 ਨੂੰ World Wide Web Consortium ਦੀ ਇੱਕ Recommendation ਬਣ ਗਿਆ.',
        'ਇਹ ਕਦੇ ਵੀ ਇੱਕ ਪਿਕਸਲ ਨਹੀਂ ਗੁਆਉਂਦਾ.',
        'ਇਸ ਦੀ ਵਿਧੀ ਦੇ ਦੋ ਪੜਾਅ ਹਨ.',
        'ਪਹਿਲਾਂ, ਹਰ ਸਕੈਨਲਾਈਨ ਨੂੰ ਫਿਲਟਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ: ਏਨਕੋਡਰ ਪਹਿਲਾਂ ਤੋਂ ਵੇਖੇ ਗਏ ਪਿਕਸਲਾਂ ਤੋਂ ਹਰ ਬਾਈਟ ਦੀ ਭਵਿੱਖਬਾਣੀ ਕਰਨ ਦੇ ਪੰਜ ਤਰੀਕਿਆਂ ਵਿੱਚੋਂ ਇੱਕ ਨੂੰ ਚੁਣਦਾ ਹੈ, ਅਤੇ ਸਿਰਫ਼ ਅੰਤਰ ਨੂੰ ਸਟੋਰ ਕਰਦਾ ਹੈ.',
        'ਦੂਜਾ, Deflate — RFC 1951 — LZ77 ਨੂੰ Huffman ਕੋਡਿੰਗ ਨਾਲ ਜੋੜਦਾ ਹੈ: LZ77 ਦੁਹਰਾਏ ਗਏ ਹਿੱਸਿਆਂ ਨੂੰ ਉਹਨਾਂ ਦੀ ਪਹਿਲਾਂ ਵਾਲੀ ਮੌਜੂਦਗੀ ਵੱਲ ਪੁਆਇੰਟਰਾਂ ਨਾਲ ਬਦਲ ਦਿੰਦਾ ਹੈ, ਅਤੇ Huffman ਕੋਡਿੰਗ ਅਕਸਰ ਆਉਣ ਵਾਲੇ ਮੁੱਲਾਂ ਨੂੰ ਛੋਟੇ ਕੋਡ ਦਿੰਦੀ ਹੈ.',
        'PNG ਇੱਕ ਪੂਰਾ alpha ਚੈਨਲ ਲੈ ਕੇ ਜਾਂਦਾ ਹੈ: ਹਰ ਪਿਕਸਲ ਲਈ ਇੱਕ ਧੁੰਦਲਾਪਨ ਮੁੱਲ.',
    ],
    [
        'ਤਿੰਨ ਫਾਰਮੈਟ, ਇੱਕੋ ਸਵਾਲ ਦੇ ਤਿੰਨ ਜਵਾਬ: ਇੱਕ ਤਸਵੀਰ ਫਾਈਲ ਕੀ ਸੁੱਟ ਸਕਦੀ ਹੈ?',
        'TGA ਲਗਭਗ ਕੁਝ ਵੀ ਨਹੀਂ ਸੁੱਟਦਾ ਅਤੇ ਲਗਭਗ ਕੁਝ ਵੀ ਨਹੀਂ ਮੰਗਦਾ: ਇੱਕ ਹੈਡਰ, ਪਿਕਸਲ, ਅਤੇ ਇੱਕ ਸਰਲ ਰਨ-ਲੈਂਥ ਚਾਲ — ਉਸ ਸਮੇਂ ਲਈ ਜਦੋਂ ਇਸਨੂੰ ਪੜ੍ਹਨਾ ਕਦੇ ਵੀ ਔਖਾ ਹਿੱਸਾ ਨਹੀਂ ਹੋਣਾ ਚਾਹੀਦਾ.',
        'JPEG ਉਹ ਸੁੱਟ ਦਿੰਦਾ ਹੈ ਜਿਸ ਨੂੰ ਅੱਖ ਦੇ ਖੁੰਝਣ ਦੀ ਸੰਭਾਵਨਾ ਸਭ ਤੋਂ ਘੱਟ ਹੁੰਦੀ ਹੈ, ਇਸ ਦੇ ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ ਟੇਬਲਾਂ ਦੁਆਰਾ ਨਿਰਦੇਸ਼ਤ, ਅਤੇ ਫੋਟੋਆਂ ਨੂੰ ਇੰਨਾ ਛੋਟਾ ਬਣਾ ਦਿੰਦਾ ਹੈ ਕਿ ਉਹਨਾਂ ਨੂੰ ਹਜ਼ਾਰਾਂ ਵਿੱਚ ਸਟੋਰ ਕੀਤਾ ਜਾ ਸਕੇ.',
        'ਇਸ ਦਾ ਨੁਕਸਾਨ ਅਸਲੀ ਹੈ, ਹਾਲਾਂਕਿ: ਤਿੱਖੇ ਕਿਨਾਰੇ, ਫਲੈਟ ਰੰਗ ਅਤੇ ਟੈਕਸਟ ਬਿਲਕੁਲ ਉਹੀ ਹਨ ਜਿੱਥੇ ਇਸ ਦੇ ਬਲਾਕ ਅਤੇ ਗੋਲ ਕਰਨਾ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ.',
        'PNG ਕੁਝ ਵੀ ਨਹੀਂ ਸੁੱਟਦਾ: ਫਿਲਟਰਿੰਗ ਅਤੇ Deflate ਸਿਰਫ਼ ਬਰਬਾਦੀ ਨੂੰ ਹਟਾਉਂਦੇ ਹਨ, ਇਸ ਲਈ ਡੀਕੋਡ ਕੀਤੀ ਤਸਵੀਰ ਮੂਲ ਨਾਲ ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ ਮੇਲ ਖਾਂਦੀ ਹੈ — ਇਸੇ ਲਈ ਇਹ ਗ੍ਰਾਫਿਕਸ ਅਤੇ ਸਕ੍ਰੀਨਸ਼ਾਟ ਲਈ ਢੁਕਵਾਂ ਹੈ.',
        'ਇਸ ਦੀ ਕੀਮਤ ਆਕਾਰ ਹੈ: ਇੱਕ ਫੋਟੋ ਉੱਤੇ ਇਹ JPEG ਦੇ ਨੇੜੇ ਨਹੀਂ ਪਹੁੰਚ ਸਕਦਾ.',
        'ਹਰ ਜਵਾਬ ਉਸ ਕੰਮ ਲਈ ਸਹੀ ਹੈ ਜਿਸ ਲਈ ਇਹ ਬਣਾਇਆ ਗਿਆ ਸੀ.',
    ],
]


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
        with open(os.path.join(SUBS, f"tga-jpeg-png.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "tga-jpeg-png.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Targa, Simplicity Itself',
              2: 'JPEG, the Lossy Standard',
              3: 'PNG, the Lossless Answer',
              4: 'Three Formats, Three Promises'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is TGA/JPEG/PNG? ({NAMES[lang]})",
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
