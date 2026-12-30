"""Subtitles for the ISO episode — H.265

Created Dec 20, 2026, with the episode (Ep55 of the 88-episode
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

Outputs: subtitles/h265.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/h265.en.studio.srt (English, pre-shifted by the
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
 ['H.264 avait une tâche laissée inachevée.', 'Il a rendu la haute définition praticable, mais les images continuaient de grandir — la 4K compte quatre fois ses pixels — et les réseaux ne grandissaient pas aussi vite.', "Alors ces deux mêmes organismes, l'ITU et le groupe MPEG, ont formé une équipe commune pour construire son successeur.", 'Le résultat est arrivé en 2013.', 'Ses noms formels sont Recommandation H.265 et ISO/IEC 23008-2.', 'Son nom de travail : High Efficiency Video Coding, HEVC en abrégé.', "L'objectif de conception, énoncé dès le départ : la même qualité d'image que H.264, à environ la moitié du débit.", 'Tout sert cet échange : dépenser plus de calcul des deux côtés, dépenser moins de bits sur le fil et sur le disque.'],
 ["H.264 découpait chaque image en macroblocs fixés à 16×16 pixels, et chaque décision se prenait à l'intérieur de cette taille.", "H.265 remplace le macrobloc par l'unité d'arbre de codage.", "Une unité d'arbre de codage atteint 64×64 pixels, et se subdivise comme l'image l'exige : l'encodeur la divise en quatre, et encore, jusqu'à de petits blocs là où se trouve le détail.", 'Un ciel plat est décrit une fois, dans un seul grand bloc.', "La prédiction à l'intérieur d'une image, la prédiction intra, offre 35 modes pour la luminosité, la plupart étant des directions, là où H.264 en offrait neuf pour ses petits blocs, de sorte qu'un bord peut être suivi à cet angle.", "La prédiction de mouvement gagne des formes de bloc plus fines et variées, de sorte qu'un objet en mouvement peut être apparié en morceaux qui épousent son contour, et non en une grille qui l'ignore."],
 ['A-t-il livré ?', "Dans les propres tests subjectifs des organismes de normalisation, pour les séquences et réglages qu'ils ont utilisés, HEVC égalait la qualité d'image jugée de H.264 à environ la moitié du débit.", "H.265 est devenu un codec de travail de la diffusion 4K et d'une grande partie de la diffusion en continu 4K, arrivant à temps pour la plage dynamique élevée.", 'La spécification Ultra HD Blu-ray est bâtie dessus, portant de la vidéo HDR10 en HEVC dans son profil main ten à dix bits.', "Apple a ajouté la capture HEVC avec iOS 11 : l'iPhone sept et les suivants y enregistrent — selon les mots d'Apple, une meilleure compression que H.264, en moins de stockage et à la même qualité visuelle.", 'Le conteneur est HEIF, le High Efficiency Image File Format, du groupe MPEG, avec HEVC comme codec par défaut : une photographie qui y est stockée est un fichier HEIC.', "Avec iOS 11, il est devenu le format photo par défaut de l'iPhone.", "Les tests d'images fixes de l'équipe de normalisation rapportaient environ la moitié de l'espace d'un JPEG de qualité équivalente."],
 ["Puis il y a la partie de l'histoire qui ne concerne pas les images.", "Les brevets de H.264 étaient concédés principalement par un seul bassin, administré par MPEG LA — pour l'essentiel, un seul accord.", "HEVC n'est pas resté dans un seul bassin.", "Les licences se sont formées à plusieurs endroits à la fois : le bassin HEVC de MPEG LA, HEVC Advance, géré par l'entreprise aujourd'hui connue sous le nom d'Access Advance, et Velos Media, avec d'autres titulaires de brevets en dehors de tout bassin.", "Chaque bassin couvrait des brevets différents, à des conditions différentes, et aucun accord unique ne couvrait l'ensemble de la norme.", "Une image HEIC est du HEVC dans un conteneur, elle répond donc aux mêmes bassins ; le conteneur n'ajoute aucune redevance.", "Pourtant, des années après le choix par défaut de l'iPhone, HEIC n'est toujours pas pris en charge universellement, et sous Windows, en ouvrir un pouvait signifier payer Microsoft pour l'extension HEVC.", "Le résultat pratique était l'incertitude — un codec réussi s'est répandu inégalement, vite là où les disques, les diffusions et les téléphones pouvaient absorber la paperasse, et lentement sur le web ouvert."]
]
ES = [
 ['A H.264 le quedaba una tarea sin hacer.', 'Hizo práctica la alta definición, pero las imágenes siguieron creciendo — el 4K tiene cuatro veces sus píxeles — y las redes no crecieron tan rápido.', 'Así que esos dos mismos organismos, la ITU y el grupo MPEG, formaron un equipo conjunto para construir su sucesor.', 'El resultado llegó en 2013.', 'Sus nombres formales son Recomendación H.265 e ISO/IEC 23008-2.', 'Su nombre de trabajo: High Efficiency Video Coding, HEVC para abreviar.', 'El objetivo de diseño, enunciado desde el principio: la misma calidad de imagen que H.264, a aproximadamente la mitad de la tasa de bits.', 'Todo está al servicio de ese intercambio: gastar más cómputo en ambos lados, gastar menos bits en el cable y en el disco.'],
 ['H.264 cortaba cada imagen en macrobloques fijados en 16×16 píxeles, y cada decisión ocurría dentro de ese tamaño.', 'H.265 sustituye el macrobloque por la unidad de árbol de codificación.', 'Una unidad de árbol de codificación alcanza 64×64 píxeles, y se subdivide como la imagen lo exige: el codificador la divide en cuatro, y otra vez, hasta bloques pequeños donde está el detalle.', 'Un cielo plano se describe una vez, en un solo bloque grande.', 'La predicción dentro de una imagen, la predicción intra, ofrece 35 modos para el brillo, la mayoría direcciones, donde H.264 ofrecía nueve para sus bloques pequeños, de modo que un borde puede seguirse en ese ángulo.', 'La predicción de movimiento gana formas de bloque más finas y variadas, de modo que un objeto en movimiento puede emparejarse en piezas que se ajustan a su contorno, no en una rejilla que lo ignora.'],
 ['¿Lo consiguió?', 'En las propias pruebas subjetivas de los organismos de normalización, para las secuencias y ajustes que usaron, HEVC igualó la calidad de imagen juzgada de H.264 a aproximadamente la mitad de la tasa de bits.', 'H.265 se convirtió en un códec de trabajo de la emisión 4K y de gran parte del streaming 4K, llegando a tiempo para el alto rango dinámico.', 'La especificación Ultra HD Blu-ray está construida sobre él, llevando vídeo HDR10 como HEVC en su perfil main ten de diez bits.', 'Apple añadió la captura HEVC con iOS 11: el iPhone siete en adelante graba en él — en palabras de Apple, mejor compresión que H.264, usando menos almacenamiento con la misma calidad visual.', 'El contenedor es HEIF, el High Efficiency Image File Format, del grupo MPEG, con HEVC como su códec por defecto: una fotografía almacenada en él es un archivo HEIC.', 'Con iOS 11, se convirtió en el formato de foto por defecto del iPhone.', 'Las pruebas de imagen fija del equipo de la norma informaron de aproximadamente la mitad del espacio de un JPEG de calidad equivalente.'],
 ['Luego está la parte de la historia que no trata de imágenes.', 'Las patentes de H.264 se licenciaban principalmente a través de un solo fondo, administrado por MPEG LA — en lo principal, un solo acuerdo.', 'HEVC no se quedó en un solo fondo.', 'La concesión de licencias se formó en varios lugares a la vez: el fondo HEVC de MPEG LA, HEVC Advance, gestionado por la empresa hoy conocida como Access Advance, y Velos Media, con otros titulares de patentes fuera de cualquier fondo.', 'Cada fondo cubría patentes diferentes, en términos diferentes, y ningún acuerdo único cubría todo el estándar.', 'Una imagen HEIC es HEVC en un contenedor, así que responde ante los mismos fondos; el contenedor no añade ninguna regalía.', 'Sin embargo, años después del formato por defecto del iPhone, HEIC aún no tiene soporte universal, y en Windows, abrir uno podía significar pagar a Microsoft por la extensión HEVC.', 'El resultado práctico fue la incertidumbre — un códec exitoso se extendió de forma desigual, rápido donde los discos, las emisiones y los teléfonos podían absorber el papeleo, y lento en la web abierta.']
]
IT = [
 ['H.264 aveva un compito lasciato incompiuto.', "Ha reso l'alta definizione pratica, ma le immagini continuavano a crescere — il 4K ha quattro volte i suoi pixel — e le reti non crescevano altrettanto in fretta.", "Così quei due stessi organismi, l'ITU e il gruppo MPEG, hanno formato una squadra congiunta per costruire il suo successore.", 'Il risultato è arrivato nel 2013.', 'I suoi nomi formali sono Raccomandazione H.265 e ISO/IEC 23008-2.', 'Il suo nome di lavoro: High Efficiency Video Coding, HEVC in breve.', "L'obiettivo di progettazione, dichiarato fin dall'inizio: la stessa qualità d'immagine di H.264, a circa metà del bit rate.", "Tutto qui è al servizio di quell'unico scambio: spendere più calcolo su entrambi i lati, spendere meno bit sul cavo e sul disco."],
 ['H.264 tagliava ogni immagine in macroblocchi fissati a 16×16 pixel, e ogni decisione avveniva dentro quella dimensione.', "H.265 sostituisce il macroblocco con l'unità ad albero di codifica.", "Un'unità ad albero di codifica raggiunge 64×64 pixel, e si suddivide come l'immagine richiede: il codificatore la divide in quattro, e ancora, fino a piccoli blocchi dove si trova il dettaglio.", 'Un cielo piatto viene descritto una volta, in un unico grande blocco.', "La predizione all'interno di un'immagine, la predizione intra, offre 35 modi per la luminosità, la maggior parte direzioni, dove H.264 ne offriva nove per i suoi piccoli blocchi, così un bordo può essere seguito a quell'angolo.", 'La predizione del movimento guadagna forme di blocco più fini e variate, così un oggetto in movimento può essere abbinato in pezzi che si adattano al suo contorno, non in una griglia che lo ignora.'],
 ['Ha mantenuto la promessa?', "Nei test soggettivi degli stessi organismi di normazione, per le sequenze e le impostazioni che hanno usato, HEVC ha eguagliato la qualità d'immagine giudicata di H.264 a circa metà del bit rate.", "H.265 è diventato un codec di lavoro della trasmissione 4K e di gran parte dello streaming 4K, arrivando in tempo per l'alta gamma dinamica.", 'La specifica Ultra HD Blu-ray è costruita su di esso, portando video HDR10 come HEVC nel suo profilo main ten a dieci bit.', "Apple ha aggiunto l'acquisizione HEVC con iOS 11: l'iPhone sette in poi vi registra — nelle parole di Apple, una compressione migliore di H.264, usando meno spazio di archiviazione alla stessa qualità visiva.", "Il contenitore è HEIF, l'High Efficiency Image File Format, del gruppo MPEG, con HEVC come codec predefinito: una fotografia memorizzata in esso è un file HEIC.", "Con iOS 11, è diventato il formato foto predefinito dell'iPhone.", 'I test sulle immagini fisse della squadra della norma hanno riportato circa metà dello spazio di un JPEG di qualità equivalente.'],
 ["Poi c'è la parte della storia che non riguarda le immagini.", 'I brevetti di H.264 erano concessi in licenza principalmente attraverso un unico pool, amministrato da MPEG LA — in sostanza, un unico accordo.', 'HEVC non è rimasto in un unico pool.', "Le licenze si sono formate in più luoghi contemporaneamente: il pool HEVC di MPEG LA, HEVC Advance, gestito dall'azienda oggi nota come Access Advance, e Velos Media, con altri titolari di brevetti fuori da qualsiasi pool.", "Ogni pool copriva brevetti diversi, a condizioni diverse, e nessun singolo accordo copriva l'intero standard.", "Un'immagine HEIC è HEVC in un contenitore, quindi risponde agli stessi pool; il contenitore non aggiunge alcuna royalty.", "Eppure, anni dopo la scelta predefinita dell'iPhone, HEIC non è ancora supportato universalmente, e su Windows, aprirne uno poteva significare pagare Microsoft per l'estensione HEVC.", "Il risultato pratico è stata l'incertezza — un codec di successo si è diffuso in modo diseguale, velocemente dove dischi, trasmissioni e telefoni potevano assorbire la burocrazia, e lentamente sul web aperto."]
]
PT_BR = [
 ['O H.264 tinha uma tarefa deixada por fazer.', 'Ele tornou a alta definição prática, mas as imagens continuaram crescendo — o 4K tem quatro vezes os seus pixels — e as redes não cresceram tão rápido.', 'Então esses mesmos dois organismos, a ITU e o grupo MPEG, formaram uma equipe conjunta para construir seu sucessor.', 'O resultado chegou em 2013.', 'Seus nomes formais são Recomendação H.265 e ISO/IEC 23008-2.', 'Seu nome de trabalho: High Efficiency Video Coding, HEVC para abreviar.', 'A meta de projeto, declarada desde o início: a mesma qualidade de imagem do H.264, a cerca de metade da taxa de bits.', 'Tudo aqui está a serviço dessa troca: gastar mais computação dos dois lados, gastar menos bits no fio e no disco.'],
 ['O H.264 cortava cada imagem em macroblocos fixados em 16×16 pixels, e cada decisão acontecia dentro daquele tamanho.', 'O H.265 substitui o macrobloco pela unidade de árvore de codificação.', 'Uma unidade de árvore de codificação alcança 64×64 pixels, e ela se subdivide conforme a imagem exige: o codificador a divide em quatro, e de novo, até blocos pequenos onde está o detalhe.', 'Um céu plano é descrito uma vez, num único bloco grande.', 'A predição dentro de uma imagem, a predição intra, oferece 35 modos para o brilho, a maioria deles direções, onde o H.264 oferecia nove para seus blocos pequenos, de modo que uma borda pode ser seguida naquele ângulo.', 'A predição de movimento ganha formatos de bloco mais finos e variados, de modo que um objeto em movimento pode ser combinado em pedaços que se ajustam ao seu contorno, não numa grade que o ignora.'],
 ['Ele entregou?', 'Nos próprios testes subjetivos dos organismos de normalização, para as sequências e configurações que usaram, o HEVC igualou a qualidade de imagem julgada do H.264 a aproximadamente metade da taxa de bits.', 'O H.265 se tornou um codec de trabalho da transmissão 4K e de grande parte do streaming 4K, chegando a tempo para a alta faixa dinâmica.', 'A especificação Ultra HD Blu-ray é construída sobre ele, carregando vídeo HDR10 como HEVC em seu perfil main ten de dez bits.', 'A Apple adicionou a captura HEVC com o iOS 11: o iPhone sete em diante grava nele — nas palavras da Apple, melhor compressão do que o H.264, usando menos armazenamento com a mesma qualidade visual.', 'O contêiner é o HEIF, o High Efficiency Image File Format, do grupo MPEG, com o HEVC como seu codec padrão: uma fotografia armazenada nele é um arquivo HEIC.', 'Com o iOS 11, ele se tornou o formato de foto padrão do iPhone.', 'Os testes de imagem fixa da equipe da norma relataram cerca de metade do espaço de um JPEG de qualidade equivalente.'],
 ['Depois, há a parte da história que não é sobre imagens.', 'As patentes do H.264 eram licenciadas principalmente por meio de um único pool, administrado pela MPEG LA — no essencial, um único acordo.', 'O HEVC não ficou num único pool.', 'O licenciamento se formou em vários lugares ao mesmo tempo: o pool HEVC da MPEG LA, o HEVC Advance, administrado pela empresa hoje conhecida como Access Advance, e o Velos Media, com outros detentores de patentes fora de qualquer pool.', 'Cada pool cobria patentes diferentes, em termos diferentes, e nenhum acordo único cobria todo o padrão.', 'Uma imagem HEIC é HEVC num contêiner, então ela responde aos mesmos pools; o contêiner não adiciona nenhum royalty.', 'No entanto, anos depois do padrão do iPhone, o HEIC ainda não é universalmente suportado, e no Windows, abrir um podia significar pagar à Microsoft pela extensão HEVC.', 'O resultado prático foi a incerteza — um codec bem-sucedido se espalhou de forma desigual, rápido onde discos, transmissões e telefones podiam absorver a papelada, e lento na web aberta.']
]
ZH = [
 ['H.264 还有一项任务未完成。', '它使高清晰度变得实用,但图像不断变大——4K 的像素是它的四倍——而网络的增长速度没有那么快。', '因此,那同样两个机构,ITU 和 MPEG 小组,组建了一个联合团队来构建其继任者。', '成果于 2013 年问世。', '它的正式名称是建议书 H.265 和 ISO/IEC 23008-2。', '它的工作名称:高效视频编码,简称 HEVC。', '设计目标从一开始就明确:与 H.264 相同的图像质量,比特率约为一半。', '这里的一切都是为了那个权衡:在两端花费更多的计算,在线路和光盘上花费更少的比特。'],
 ['H.264 将每幅图像切割成固定为 16×16 像素的宏块,每个决策都发生在那个尺寸内。', 'H.265 用编码树单元取代了宏块。', '编码树单元可以达到 64×64 像素,并根据图像的需要进行细分:编码器将其分成四部分,再分一次,直到细节所在的小块。', '平坦的天空只描述一次,在一个大块中。', '一幅图像内的预测,即帧内预测,为亮度提供 35 种模式,其中大多数是方向,而 H.264 为其小块提供九种,因此边缘可以按照那个角度被跟踪。', '运动预测获得了更精细、更多样的块形状,因此运动物体可以以贴合其轮廓的碎片进行匹配,而不是用忽略它的网格。'],
 ['它实现了吗?', '在标准机构自己的主观测试中,对于他们使用的序列和设置,HEVC 达到了与 H.264 相同的评判图像质量,比特率约为一半。', 'H.265 成为 4K 广播和许多 4K 流媒体的工作编解码器,恰好赶上高动态范围。', '超高清蓝光规范建立在它之上,携带编码为 HEVC 的 HDR10 视频,使用其十比特 main ten 档次。', '苹果在 iOS 11 中添加了 HEVC 拍摄:iPhone 七及以后的手机用它录制——用苹果的话说,压缩比 H.264 更好,使用更少的存储空间,视觉质量相同。', '容器是 HEIF,即高效图像文件格式,来自 MPEG 小组,以 HEVC 作为其默认编解码器:存储在其中的照片是一个 HEIC 文件。', '随着 iOS 11,它成为 iPhone 的默认照片格式。', '标准团队的静态图像测试报告了约为同等质量 JPEG 空间的一半。'],
 ['然后是故事中与图像无关的部分。', 'H.264 的专利主要通过一个由 MPEG LA 管理的池进行许可——基本上只有一份协议。', 'HEVC 没有停留在一个池中。', '许可在几个地方同时形成:MPEG LA 的 HEVC 池、HEVC Advance 池(由现在称为 Access Advance 的公司运营),以及 Velos Media,还有其他专利持有人在任何池之外。', '每个池涵盖不同的专利,条款不同,没有一份协议涵盖整个标准。', 'HEIC 图像是容器中的 HEVC,因此它受同样的池约束;容器不增加任何版税。', '然而,在 iPhone 将其设为默认多年后,HEIC 仍未得到普遍支持,在 Windows 上,打开一个可能意味着向微软支付 HEVC 扩展的费用。', '实际结果是不确定性——一个成功的编解码器传播不均匀,在光盘、广播和手机可以吸收文书工作的地方传播迅速,而在开放网络上传播缓慢。']
]
PA = [
 ['H.264 ਦਾ ਇੱਕ ਕੰਮ ਅਧੂਰਾ ਰਹਿ ਗਿਆ ਸੀ।', 'ਇਸਨੇ ਉੱਚ ਪਰਿਭਾਸ਼ਾ ਨੂੰ ਵਿਹਾਰਕ ਬਣਾਇਆ, ਪਰ ਤਸਵੀਰਾਂ ਵਧਦੀਆਂ ਰਹੀਆਂ — 4K ਵਿੱਚ ਇਸਦੇ ਚਾਰ ਗੁਣਾ ਪਿਕਸਲ ਹਨ — ਅਤੇ ਨੈੱਟਵਰਕ ਓਨੀ ਤੇਜ਼ੀ ਨਾਲ ਨਹੀਂ ਵਧੇ।', 'ਇਸ ਲਈ ਉਹੀ ਦੋ ਸੰਸਥਾਵਾਂ, ITU ਅਤੇ MPEG ਸਮੂਹ, ਨੇ ਇਸਦੇ ਉੱਤਰਾਧਿਕਾਰੀ ਨੂੰ ਬਣਾਉਣ ਲਈ ਇੱਕ ਸੰਯੁਕਤ ਟੀਮ ਬਣਾਈ।', 'ਨਤੀਜਾ 2013 ਵਿੱਚ ਆਇਆ।', 'ਇਸਦੇ ਰਸਮੀ ਨਾਮ ਸਿਫਾਰਸ਼ H.265 ਅਤੇ ISO/IEC 23008-2 ਹਨ।', 'ਇਸਦਾ ਕਾਰਜਕਾਰੀ ਨਾਮ: ਉੱਚ ਕੁਸ਼ਲਤਾ ਵੀਡੀਓ ਕੋਡਿੰਗ, ਸੰਖੇਪ ਵਿੱਚ HEVC।', "ਡਿਜ਼ਾਈਨ ਟੀਚਾ ਸ਼ੁਰੂ ਤੋਂ ਹੀ ਦੱਸਿਆ ਗਿਆ ਸੀ: H.264 ਵਰਗੀ ਹੀ ਤਸਵੀਰ ਗੁਣਵੱਤਾ, ਲਗਭਗ ਅੱਧੀ ਬਿਟ ਰੇਟ 'ਤੇ।", "ਇੱਥੇ ਹਰ ਚੀਜ਼ ਉਸ ਵਪਾਰ ਦੀ ਸੇਵਾ ਵਿੱਚ ਹੈ: ਦੋਵਾਂ ਪਾਸਿਆਂ 'ਤੇ ਵੱਧ ਗਣਨਾ ਖਰਚ ਕਰੋ, ਤਾਰ ਅਤੇ ਡਿਸਕ 'ਤੇ ਘੱਟ ਬਿਟ ਖਰਚ ਕਰੋ।"],
 ["H.264 ਨੇ ਹਰ ਤਸਵੀਰ ਨੂੰ ਮੈਕਰੋਬਲਾਕਾਂ ਵਿੱਚ ਕੱਟਿਆ, 16×16 ਪਿਕਸਲ 'ਤੇ ਨਿਸ਼ਚਿਤ, ਅਤੇ ਹਰ ਫੈਸਲਾ ਉਸ ਆਕਾਰ ਦੇ ਅੰਦਰ ਹੋਇਆ।", 'H.265 ਮੈਕਰੋਬਲਾਕ ਨੂੰ ਕੋਡਿੰਗ ਟ੍ਰੀ ਯੂਨਿਟ ਨਾਲ ਬਦਲਦਾ ਹੈ।', 'ਇੱਕ ਕੋਡਿੰਗ ਟ੍ਰੀ ਯੂਨਿਟ 64×64 ਪਿਕਸਲ ਤੱਕ ਪਹੁੰਚ ਸਕਦਾ ਹੈ, ਅਤੇ ਇਹ ਤਸਵੀਰ ਦੀ ਮੰਗ ਅਨੁਸਾਰ ਉਪ-ਵਿਭਾਜਿਤ ਹੁੰਦਾ ਹੈ: ਐਨਕੋਡਰ ਇਸਨੂੰ ਚਾਰ ਵਿੱਚ ਵੰਡਦਾ ਹੈ, ਅਤੇ ਫਿਰ, ਛੋਟੇ ਬਲਾਕਾਂ ਤੱਕ ਜਿੱਥੇ ਵੇਰਵਾ ਹੈ।', 'ਇੱਕ ਸਮਤਲ ਅਸਮਾਨ ਇੱਕ ਵਾਰ, ਇੱਕ ਵੱਡੇ ਬਲਾਕ ਵਿੱਚ ਵਰਣਨ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।', "ਇੱਕ ਤਸਵੀਰ ਦੇ ਅੰਦਰ ਭਵਿੱਖਬਾਣੀ, ਇੰਟਰਾ ਭਵਿੱਖਬਾਣੀ, ਚਮਕ ਲਈ 35 ਮੋਡ ਪੇਸ਼ ਕਰਦੀ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚੋਂ ਜ਼ਿਆਦਾਤਰ ਦਿਸ਼ਾਵਾਂ ਹਨ, ਜਿੱਥੇ H.264 ਨੇ ਆਪਣੇ ਛੋਟੇ ਬਲਾਕਾਂ ਲਈ ਨੌਂ ਪੇਸ਼ ਕੀਤੇ ਸਨ, ਤਾਂ ਜੋ ਇੱਕ ਕਿਨਾਰੇ ਨੂੰ ਉਸ ਕੋਣ 'ਤੇ ਅਨੁਸਰਣ ਕੀਤਾ ਜਾ ਸਕੇ।", 'ਮੋਸ਼ਨ ਭਵਿੱਖਬਾਣੀ ਨੂੰ ਬਾਰੀਕ ਅਤੇ ਵਧੇਰੇ ਵਿਭਿੰਨ ਬਲਾਕ ਆਕਾਰ ਮਿਲਦੇ ਹਨ, ਤਾਂ ਜੋ ਇੱਕ ਚਲਦੀ ਵਸਤੂ ਨੂੰ ਉਨ੍ਹਾਂ ਟੁਕੜਿਆਂ ਵਿੱਚ ਮੇਲਿਆ ਜਾ ਸਕੇ ਜੋ ਇਸਦੀ ਰੂਪਰੇਖਾ ਵਿੱਚ ਫਿੱਟ ਹੁੰਦੇ ਹਨ, ਨਾ ਕਿ ਇੱਕ ਗਰਿੱਡ ਵਿੱਚ ਜੋ ਇਸਨੂੰ ਨਜ਼ਰਅੰਦਾਜ਼ ਕਰਦਾ ਹੈ।'],
 ['ਕੀ ਇਸਨੇ ਡਿਲੀਵਰ ਕੀਤਾ?', "ਮਿਆਰੀ ਸੰਸਥਾਵਾਂ ਦੇ ਆਪਣੇ ਵਿਅਕਤੀਗਤ ਟੈਸਟਾਂ ਵਿੱਚ, ਉਨ੍ਹਾਂ ਦੁਆਰਾ ਵਰਤੇ ਗਏ ਕ੍ਰਮਾਂ ਅਤੇ ਸੈਟਿੰਗਾਂ ਲਈ, HEVC ਨੇ H.264 ਦੀ ਨਿਰਣਾ ਕੀਤੀ ਤਸਵੀਰ ਗੁਣਵੱਤਾ ਨੂੰ ਲਗਭਗ ਅੱਧੀ ਬਿਟ ਰੇਟ 'ਤੇ ਮੇਲਿਆ।", "H.265 4K ਪ੍ਰਸਾਰਣ ਅਤੇ ਬਹੁਤ ਸਾਰੀ 4K ਸਟ੍ਰੀਮਿੰਗ ਦਾ ਇੱਕ ਕਾਰਜਸ਼ੀਲ ਕੋਡੈਕ ਬਣ ਗਿਆ, ਉੱਚ ਗਤੀਸ਼ੀਲ ਰੇਂਜ ਲਈ ਸਮੇਂ 'ਤੇ ਪਹੁੰਚਿਆ।", "ਅਲਟਰਾ HD Blu-ray ਨਿਰਧਾਰਨ ਇਸ 'ਤੇ ਬਣਾਇਆ ਗਿਆ ਹੈ, ਇਸਦੇ ਦਸ-ਬਿਟ ਮੇਨ ਟੈਨ ਪ੍ਰੋਫਾਈਲ ਵਿੱਚ HEVC ਵਜੋਂ HDR10 ਵੀਡੀਓ ਲੈ ਕੇ।", "Apple ਨੇ iOS 11 ਨਾਲ HEVC ਕੈਪਚਰ ਜੋੜਿਆ: iPhone ਸੱਤ ਤੋਂ ਬਾਅਦ ਦੇ ਫੋਨ ਇਸ ਵਿੱਚ ਰਿਕਾਰਡ ਕਰਦੇ ਹਨ — Apple ਦੇ ਸ਼ਬਦਾਂ ਵਿੱਚ, H.264 ਨਾਲੋਂ ਬਿਹਤਰ ਕੰਪਰੈਸ਼ਨ, ਉਸੇ ਵਿਜ਼ੂਅਲ ਗੁਣਵੱਤਾ 'ਤੇ ਘੱਟ ਸਟੋਰੇਜ ਵਰਤਦੇ ਹੋਏ।", 'ਕੰਟੇਨਰ HEIF ਹੈ, ਉੱਚ ਕੁਸ਼ਲਤਾ ਚਿੱਤਰ ਫਾਈਲ ਫਾਰਮੈਟ, MPEG ਸਮੂਹ ਤੋਂ, HEVC ਇਸਦੇ ਡਿਫਾਲਟ ਕੋਡੈਕ ਵਜੋਂ: ਇਸ ਵਿੱਚ ਸਟੋਰ ਕੀਤੀ ਇੱਕ ਫੋਟੋ ਇੱਕ HEIC ਫਾਈਲ ਹੈ।', 'iOS 11 ਦੇ ਨਾਲ, ਇਹ iPhone ਦਾ ਡਿਫਾਲਟ ਫੋਟੋ ਫਾਰਮੈਟ ਬਣ ਗਿਆ।', 'ਮਿਆਰ ਟੀਮ ਦੇ ਸਥਿਰ-ਤਸਵੀਰ ਟੈਸਟਾਂ ਨੇ ਬਰਾਬਰ-ਗੁਣਵੱਤਾ ਵਾਲੇ JPEG ਦੀ ਲਗਭਗ ਅੱਧੀ ਥਾਂ ਦੀ ਰਿਪੋਰਟ ਕੀਤੀ।'],
 ['ਫਿਰ ਕਹਾਣੀ ਦਾ ਉਹ ਹਿੱਸਾ ਹੈ ਜੋ ਤਸਵੀਰਾਂ ਬਾਰੇ ਨਹੀਂ ਹੈ।', "H.264 ਦੇ ਪੇਟੈਂਟ ਮੁੱਖ ਤੌਰ 'ਤੇ ਇੱਕ ਪੂਲ ਰਾਹੀਂ ਲਾਇਸੈਂਸ ਕੀਤੇ ਗਏ ਸਨ, MPEG LA ਦੁਆਰਾ ਪ੍ਰਸ਼ਾਸਿਤ — ਮੁੱਖ ਤੌਰ 'ਤੇ, ਇੱਕ ਸਮਝੌਤਾ।", 'HEVC ਇੱਕ ਪੂਲ ਵਿੱਚ ਨਹੀਂ ਰਿਹਾ।', "ਲਾਇਸੈਂਸਿੰਗ ਇੱਕੋ ਵਾਰ ਕਈ ਥਾਵਾਂ 'ਤੇ ਬਣੀ: MPEG LA ਦਾ HEVC ਪੂਲ, HEVC Advance, ਉਸ ਕੰਪਨੀ ਦੁਆਰਾ ਚਲਾਇਆ ਜਾਂਦਾ ਹੈ ਜਿਸਨੂੰ ਹੁਣ Access Advance ਵਜੋਂ ਜਾਣਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ Velos Media, ਹੋਰ ਪੇਟੈਂਟ ਧਾਰਕਾਂ ਦੇ ਕਿਸੇ ਵੀ ਪੂਲ ਤੋਂ ਬਾਹਰ ਹੋਣ ਨਾਲ।", "ਹਰ ਪੂਲ ਵੱਖ-ਵੱਖ ਪੇਟੈਂਟਾਂ ਨੂੰ, ਵੱਖ-ਵੱਖ ਸ਼ਰਤਾਂ 'ਤੇ ਕਵਰ ਕਰਦਾ ਸੀ, ਅਤੇ ਕੋਈ ਵੀ ਇੱਕ ਸਮਝੌਤਾ ਪੂਰੇ ਮਿਆਰ ਨੂੰ ਕਵਰ ਨਹੀਂ ਕਰਦਾ ਸੀ।", 'ਇੱਕ HEIC ਤਸਵੀਰ ਇੱਕ ਕੰਟੇਨਰ ਵਿੱਚ HEVC ਹੈ, ਇਸ ਲਈ ਇਹ ਉਹਨਾਂ ਹੀ ਪੂਲਾਂ ਨੂੰ ਜਵਾਬ ਦਿੰਦੀ ਹੈ; ਕੰਟੇਨਰ ਕੋਈ ਰਾਇਲਟੀ ਨਹੀਂ ਜੋੜਦਾ।', "ਫਿਰ ਵੀ iPhone ਦੁਆਰਾ ਇਸਨੂੰ ਡਿਫਾਲਟ ਬਣਾਏ ਜਾਣ ਤੋਂ ਕਈ ਸਾਲ ਬਾਅਦ, HEIC ਅਜੇ ਵੀ ਸਰਵ ਵਿਆਪਕ ਤੌਰ 'ਤੇ ਸਮਰਥਿਤ ਨਹੀਂ ਹੈ, ਅਤੇ Windows 'ਤੇ, ਇੱਕ ਖੋਲ੍ਹਣ ਦਾ ਮਤਲਬ Microsoft ਨੂੰ HEVC ਐਕਸਟੈਂਸ਼ਨ ਲਈ ਭੁਗਤਾਨ ਕਰਨਾ ਹੋ ਸਕਦਾ ਹੈ।", "ਵਿਹਾਰਕ ਨਤੀਜਾ ਅਨਿਸ਼ਚਿਤਤਾ ਸੀ — ਇੱਕ ਸਫਲ ਕੋਡੈਕ ਅਸਮਾਨ ਰੂਪ ਵਿੱਚ ਫੈਲਿਆ, ਜਿੱਥੇ ਡਿਸਕ, ਪ੍ਰਸਾਰਣ ਅਤੇ ਫੋਨ ਕਾਗਜ਼ੀ ਕਾਰਵਾਈ ਨੂੰ ਸੋਖ ਸਕਦੇ ਸਨ ਉੱਥੇ ਤੇਜ਼ੀ ਨਾਲ, ਅਤੇ ਖੁੱਲ੍ਹੇ ਵੈੱਬ 'ਤੇ ਹੌਲੀ-ਹੌਲੀ।"]
]
PT_PT = [[s.replace("elétrons", "eletrões").replace("eletrón", "eletrão").replace("fotômetro", "fotómetro") for s in beat] for beat in PT_BR]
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
        with open(os.path.join(SUBS, f"h265.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "h265.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Half the Bits, Same Picture', 2: 'The Coding Tree Unit', 3: 'The Four K and HDR Landing', 4: 'The Licensing Thicket'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# H.265 ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 20, 2026) — native-speaker review recommended before publishing.",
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
