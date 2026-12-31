"""Subtitles for the What is Anisotropic Filtering? episode — What is Anisotropic Filtering?

Created Dec 20, 2026, with the episode (Ep36 of the 101-episode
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

Outputs: subtitles/anisotropic-filtering.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/anisotropic-filtering.en.studio.srt (English, pre-shifted by the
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




FR = [['Tenez-vous sur une piste, une autoroute, un sol carrelé, et regardez le long.', "À vos pieds, la texture est énorme ; à l'horizon, elle est écrasée en une poignée de pixels.", "Dans l'espace de texture, un pixel d'écran couvre une empreinte comme une ombre étirée : courte en travers, énormément longue le long du regard.", "La texture est réduite durement dans une direction et à peine dans l'autre.", "Tout dans cette section jusqu'ici filtre de façon isotrope — également dans toutes les directions — et sur cette surface, le carré est la mauvaise forme.", 'Choisissez le niveau de mip pour la direction longue, et les marquages en travers de la route se brouillent en soupe.', 'Choisissez-le pour la direction courte, et la surface de la route scintille, sous-moyennée le long de sa longueur.', "Le mot pour la situation s'avère être le mot pour le remède : anisotropie — la direction compte.", "Une empreinte dix fois plus longue que large n'est pas un problème de carré plus petit.", "C'est un problème d'une autre forme."], ["Le filtrage anisotrope — pas le même dans toutes les directions ; le nom est la définition — répond en échantillonnant l'empreinte.", "Au lieu d'une consultation à un niveau, le matériel dispose une rangée de sondes le long du grand axe de l'empreinte, suivant son orientation.", "Chaque sonde est un échantillon de mip filtré — typiquement l'échantillon trilinéaire du dernier épisode — et la couleur du pixel est assemblée à partir de toutes.", "Cet assemblage a un nom : l'assemblage d'empreinte, la construction d'un résultat de filtre à partir de sondes qui remplissent la forme projetée du pixel dans l'espace de texture.", 'Le détail en travers de la route survit : le long de la direction qui a du détail, les sondes se situent à un niveau fin.', "Le scintillement meurt : le long de la direction écrasée, les sondes moyennent de nombreux texels — la moyenne que la réduction a toujours voulue, visée le long de l'axe qui en a besoin.", "La rangée n'a pas à suivre les axes propres de la texture : inclinez la surface en diagonale et les sondes s'inclinent avec elle, suivant l'empreinte plutôt que la grille."], ["Jusqu'où une empreinte étirée le matériel poursuivra est un réglage : deux pour un, quatre pour un, huit pour un, seize pour un.", "Le nombre est l'allongement maximal que le filtre traite : un réglage de quatre pour un affûte des surfaces deux fois plus obliques que ce que deux pour un peut.", "Seize pour un est là où la molette s'arrête sur le matériel grand public — le plafond.", "Seule une minorité de pixels — les lointains, les rasants, souvent moins d'un dixième de l'image — sont assez étirés pour avoir besoin des rapports élevés, donc chaque doublement affûte moins de pixels que le précédent.", 'Et la facture est réelle : à seize pour un, avec des sondes trilinéaires, un seul pixel peut coûter cent vingt-huit lectures de texels.', "Le filtrage anisotrope est une fonction de bande passante portant les habits d'une fonction de qualité — adoucie en pratique par les caches et par le fait que de près, aucune surface n'en a besoin."], ["C'est l'ensemble.", "L'échantillonnage ponctuel prend le texel le plus proche, acceptant les blocs de près et le scintillement de loin.", 'Le bilinéaire moyenne les quatre texels autour du point et lisse le gros plan.', "Le mipmapping pré-moyenne la texture entière en une pyramide, donc chaque distance a un niveau qui l'attend.", 'Le trilinéaire mélange entre les niveaux et efface la couture.', "Le filtrage anisotrope abandonne le carré et échantillonne l'empreinte que le pixel couvre vraiment, jusqu'à seize pour un.", "Cinq filtres, une question, à cinq niveaux d'honnêteté : quels texels ce pixel représente-t-il, et dans quelle proportion ?", "Entre eux, ils couvrent la vie de la texture — grossie, réduite, mélangée entre les niveaux, et étirée — et chaque réglage d'échantillonneur dans chaque API graphique est un point dans l'espace que les cinq réponses cartographient.", "Aucun des cinq n'est le meilleur filtre ; chacun est la meilleure réponse à une combinaison de distance, d'angle et de budget — et c'est pourquoi les cinq survivent.", "La technique est un réglage standard, ajustable par l'utilisateur, sur les cartes graphiques depuis la fin des années mille neuf cent quatre-vingt-dix, ce qui est son propre verdict.", "Mais échantillonner une texture n'est que la moitié de l'histoire de l'aliasing."]]

ES = [['Ponte sobre una pista, una autopista, un suelo de baldosas, y mira a lo largo de ella.', 'A tus pies la textura es enorme; en el horizonte está aplastada en un puñado de píxeles.', 'En el espacio de textura, un píxel de pantalla cubre una huella como una sombra estirada: corta a través, enormemente larga a lo largo de la vista.', 'La textura se minifica con fuerza en una dirección y apenas en la otra.', 'Todo en esta sección hasta ahora filtra isotrópicamente —por igual en todas direcciones— y en esta superficie el cuadrado es la forma equivocada.', 'Elige el nivel mip para la dirección larga, y las marcas a través de la carretera se emborronan hasta hacerse sopa.', 'Elígelo para la dirección corta, y la superficie de la carretera brilla, subpromediada a lo largo de su longitud.', 'La palabra para la situación resulta ser la palabra para la cura: anisotropía; la dirección importa.', 'Una huella diez veces más larga que ancha no es un problema de cuadrado más pequeño.', 'Es un problema de otra forma.'], ['El filtrado anisotrópico —no lo mismo en todas direcciones; el nombre es la definición— responde muestreando la huella.', 'En lugar de una consulta en un nivel, el hardware dispone una fila de sondas a lo largo del eje largo de la huella, siguiendo su orientación.', 'Cada sonda es una muestra mip filtrada —típicamente la muestra trilineal del episodio anterior— y el color del píxel se ensambla a partir de todas ellas.', 'Ese ensamblaje tiene un nombre: ensamblaje de huella, la construcción de un resultado de filtro a partir de sondas que llenan la forma proyectada del píxel en el espacio de textura.', 'El detalle a través de la carretera sobrevive: a lo largo de la dirección que tiene detalle las sondas se sitúan en un nivel fino.', 'El brillo muere: a lo largo de la dirección aplastada las sondas promedian muchos téxeles: el promedio que la minificación siempre quiso, apuntado a lo largo del eje que lo necesita.', 'La fila no tiene que correr a lo largo de los propios ejes de la textura: inclina la superficie en diagonal y las sondas se inclinan con ella, siguiendo la huella en lugar de la cuadrícula.'], ['Hasta dónde perseguirá el hardware una huella estirada es un ajuste: dos a uno, cuatro a uno, ocho a uno, dieciséis a uno.', 'El número es la elongación máxima que el filtro maneja: un ajuste de cuatro a uno afina superficies dos veces más oblicuas de lo que dos a uno puede.', 'Dieciséis a uno es donde se detiene el dial en el hardware de consumo: el techo.', 'Solo una minoría de píxeles —los distantes, los rasantes, a menudo menos de una décima parte del fotograma— están lo bastante estirados para necesitar las proporciones altas, así que cada duplicación afina menos píxeles que la anterior.', 'Y la factura es real: a dieciséis a uno, con sondas trilineales, un solo píxel puede costar ciento veintiocho lecturas de téxeles.', 'El filtrado anisotrópico es una característica de ancho de banda con ropa de característica de calidad, suavizada en la práctica por las cachés y por el hecho de que de cerca ninguna superficie lo necesita.'], ['Ese es el conjunto.', 'El muestreo puntual toma el téxel más cercano, aceptando bloques de cerca y brillo de lejos.', 'El bilineal promedia los cuatro téxeles alrededor del punto y suaviza el primer plano.', 'El mipmapping prepromedia la textura entera en una pirámide, para que cada distancia tenga un nivel esperándola.', 'El trilineal mezcla entre los niveles y borra la costura.', 'El filtrado anisotrópico abandona el cuadrado y muestrea la huella que el píxel realmente cubre, hasta dieciséis a uno.', 'Cinco filtros, una pregunta, en cinco niveles de honestidad: ¿qué téxeles representa este píxel, y en qué proporción?', 'Entre ellos cubren la vida de la textura —magnificada, minificada, mezclada entre niveles y estirada— y cada ajuste de muestreador en cada API gráfica es un punto en el espacio que las cinco respuestas cartografían.', 'Ninguno de los cinco es el mejor filtro; cada uno es la mejor respuesta a una combinación de distancia, ángulo y presupuesto — por lo que los cinco sobreviven.', 'La técnica ha sido un ajuste estándar, regulable por el usuario, en las tarjetas gráficas desde finales de los años mil novecientos noventa, lo cual es su propio veredicto.', 'Pero muestrear una textura es solo la mitad de la historia del aliasing.']]

IT = [["Mettiti su una pista, un'autostrada, un pavimento piastrellato, e guarda lungo di essa.", "Ai tuoi piedi la texture è enorme; all'orizzonte è schiacciata in una manciata di pixel.", "Nello spazio della texture, un pixel dello schermo copre un'impronta come un'ombra allungata: corta attraverso, enormemente lunga lungo la vista.", "La texture è ridotta forte in una direzione e appena nell'altra.", 'Tutto in questa sezione finora filtra isotropicamente — ugualmente in tutte le direzioni — e su questa superficie il quadrato è la forma sbagliata.', 'Scegli il livello mip per la direzione lunga, e le marcature attraverso la strada si sfocano in una zuppa.', 'Sceglilo per la direzione corta, e la superficie della strada scintilla, sotto-mediata lungo la sua lunghezza.', 'La parola per la situazione si rivela essere la parola per la cura: anisotropia — la direzione conta.', "Un'impronta dieci volte più lunga che larga non è un problema di quadrato più piccolo.", "È un problema di un'altra forma."], ["Il filtraggio anisotropico — non lo stesso in tutte le direzioni; il nome è la definizione — risponde campionando l'impronta.", "Invece di una consultazione a un livello, l'hardware dispone una fila di sonde lungo l'asse lungo dell'impronta, seguendo il suo orientamento.", "Ogni sonda è un campione mip filtrato — tipicamente il campione trilineare dell'ultimo episodio — e il colore del pixel è assemblato da tutte loro.", "Quell'assemblaggio ha un nome: assemblaggio dell'impronta, la costruzione di un risultato di filtro da sonde che riempiono la forma proiettata del pixel nello spazio della texture.", 'Il dettaglio attraverso la strada sopravvive: lungo la direzione che ha dettaglio le sonde siedono a un livello fine.', "Lo scintillio muore: lungo la direzione schiacciata le sonde mediano molti texel — la media che la riduzione ha sempre voluto, mirata lungo l'asse che ne ha bisogno.", "La fila non deve correre lungo gli assi propri della texture: inclina la superficie in diagonale e le sonde si inclinano con essa, seguendo l'impronta invece della griglia."], ["Quanto allungata un'impronta l'hardware inseguirà è un'impostazione: due a uno, quattro a uno, otto a uno, sedici a uno.", "Il numero è l'allungamento massimo che il filtro gestisce: un'impostazione di quattro a uno affina superfici due volte più oblique di quanto due a uno possa.", "Sedici a uno è dove la manopola si ferma sull'hardware consumer — il soffitto.", 'Solo una minoranza di pixel — quelli distanti, radenti, spesso meno di un decimo del fotogramma — sono allungati abbastanza da aver bisogno dei rapporti alti, quindi ogni raddoppio affina meno pixel del precedente.', 'E il conto è reale: a sedici a uno, con sonde trilineari, un singolo pixel può costare centoventotto letture di texel.', 'Il filtraggio anisotropico è una funzione di larghezza di banda con i vestiti di una funzione di qualità — ammorbidita in pratica dalle cache e dal fatto che da vicino nessuna superficie ne ha bisogno.'], ["Questo è l'insieme.", 'Il campionamento puntuale prende il texel più vicino, accettando i blocchi da vicino e lo scintillio da lontano.', 'Il bilineare media i quattro texel intorno al punto e liscia il primo piano.', "Il mipmapping pre-media l'intera texture in una piramide, così ogni distanza ha un livello che la aspetta.", 'Il trilineare miscela tra i livelli e cancella la cucitura.', "Il filtraggio anisotropico abbandona il quadrato e campiona l'impronta che il pixel copre davvero, fino a sedici a uno.", 'Cinque filtri, una domanda, a cinque livelli di onestà: quali texel rappresenta questo pixel, e in che proporzione?', 'Tra loro coprono la vita della texture — ingrandita, ridotta, miscelata tra i livelli e allungata — e ogni impostazione di campionatore in ogni API grafica è un punto nello spazio che quelle cinque risposte mappano.', 'Nessuno dei cinque è il filtro migliore; ciascuno è la risposta migliore a una combinazione di distanza, angolo e budget — ed è per questo che tutti e cinque sopravvivono.', "La tecnica è un'impostazione standard, regolabile dall'utente, sulle schede grafiche dalla fine degli anni mille novecento novanta, il che è il suo stesso verdetto.", "Ma campionare una texture è solo metà della storia dell'aliasing."]]

PT_BR = [['Fique de pé numa pista, numa rodovia, num piso de azulejos, e olhe ao longo dele.', 'Aos seus pés, a textura é enorme; no horizonte, ela está esmagada num punhado de pixels.', 'No espaço de textura, um pixel da tela cobre uma pegada como uma sombra esticada: curta na transversal, enormemente longa ao longo da vista.', 'A textura é reduzida com força numa direção e quase nada na outra.', 'Tudo nesta seção até aqui filtra isotropicamente — por igual em todas as direções — e, nesta superfície, o quadrado é a forma errada.', 'Escolha o nível de mip para a direção longa, e as marcações através da estrada borram até virar sopa.', 'Escolha-o para a direção curta, e a superfície da estrada cintila, sub-mediada ao longo do seu comprimento.', 'A palavra para a situação acaba sendo a palavra para a cura: anisotropia — a direção importa.', 'Uma pegada dez vezes mais longa do que larga não é um problema de quadrado menor.', 'É um problema de outra forma.'], ['A filtragem anisotrópica — não a mesma em todas as direções; o nome é a definição — responde amostrando a pegada.', 'Em vez de uma consulta num nível, o hardware dispõe uma fileira de sondas ao longo do eixo longo da pegada, seguindo a sua orientação.', 'Cada sonda é uma amostra de mip filtrada — tipicamente a amostra trilinear do episódio passado — e a cor do pixel é montada a partir de todas elas.', 'Essa montagem tem um nome: montagem de pegada, a construção de um resultado de filtro a partir de sondas que preenchem a forma projetada do pixel no espaço de textura.', 'O detalhe através da estrada sobrevive: ao longo da direção que tem detalhe as sondas ficam num nível fino.', 'O cintilamento morre: ao longo da direção esmagada as sondas fazem a média de muitos texels — a média que a redução sempre quis, mirada ao longo do eixo que precisa dela.', 'A fileira não precisa correr ao longo dos próprios eixos da textura: incline a superfície na diagonal e as sondas inclinam com ela, seguindo a pegada em vez da grade.'], ['Até que ponto o hardware vai perseguir uma pegada esticada é uma configuração: dois para um, quatro para um, oito para um, dezesseis para um.', 'O número é o alongamento máximo que o filtro trata: uma configuração de quatro para um afia superfícies duas vezes mais oblíquas do que dois para um consegue.', 'Dezesseis para um é onde o botão para no hardware de consumo — o teto.', 'Apenas uma minoria de pixels — os distantes, os rasantes, muitas vezes menos de um décimo do quadro — está esticada o bastante para precisar das razões altas, então cada dobra afia menos pixels do que a anterior.', 'E a conta é real: em dezesseis para um, com sondas trilineares, um único pixel pode custar cento e vinte e oito leituras de texels.', 'A filtragem anisotrópica é um recurso de largura de banda vestindo roupas de recurso de qualidade — suavizada na prática pelos caches e pelo fato de que, de perto, nenhuma superfície precisa dela.'], ['Esse é o conjunto.', 'A amostragem pontual pega o texel mais próximo, aceitando blocos de perto e cintilação de longe.', 'O bilinear faz a média dos quatro texels ao redor do ponto e suaviza o close-up.', 'O mipmapping pré-media a textura inteira numa pirâmide, para que cada distância tenha um nível esperando.', 'O trilinear mistura entre os níveis e apaga a costura.', 'A filtragem anisotrópica abandona o quadrado e amostra a pegada que o pixel realmente cobre, até dezesseis para um.', 'Cinco filtros, uma pergunta, em cinco níveis de honestidade: quais texels este pixel representa, e em que proporção?', 'Entre eles, cobrem a vida da textura — ampliada, reduzida, misturada entre níveis e esticada — e cada configuração de amostrador em cada API gráfica é um ponto no espaço que as cinco respostas mapeiam.', 'Nenhum dos cinco é o melhor filtro; cada um é a melhor resposta a uma combinação de distância, ângulo e orçamento — e é por isso que os cinco sobrevivem.', 'A técnica é uma configuração padrão, ajustável pelo usuário, nas placas gráficas desde o fim dos anos mil novecentos e noventa, o que é o seu próprio veredito.', 'Mas amostrar uma textura é apenas metade da história do aliasing.']]

PT_PT = [['Fique de pé numa pista, numa autoestrada, num pavimento de azulejos, e olhe ao longo dele.', 'Aos seus pés, a textura é enorme; no horizonte, está esmagada num punhado de píxeles.', 'No espaço de textura, um píxel do ecrã cobre uma pegada como uma sombra esticada: curta na transversal, enormemente longa ao longo da vista.', 'A textura é reduzida com força numa direção e quase nada na outra.', 'Tudo nesta secção até aqui filtra isotropicamente — por igual em todas as direções — e, nesta superfície, o quadrado é a forma errada.', 'Escolha o nível de mip para a direção longa, e as marcações através da estrada desfocam até virarem sopa.', 'Escolha-o para a direção curta, e a superfície da estrada cintila, sub-mediada ao longo do seu comprimento.', 'A palavra para a situação acaba por ser a palavra para a cura: anisotropia — a direção importa.', 'Uma pegada dez vezes mais longa do que larga não é um problema de quadrado mais pequeno.', 'É um problema de outra forma.'], ['A filtragem anisotrópica — não a mesma em todas as direções; o nome é a definição — responde amostrando a pegada.', 'Em vez de uma consulta num nível, o hardware dispõe uma fila de sondas ao longo do eixo longo da pegada, seguindo a sua orientação.', 'Cada sonda é uma amostra de mip filtrada — tipicamente a amostra trilinear do episódio passado — e a cor do píxel é montada a partir de todas elas.', 'Essa montagem tem um nome: montagem de pegada, a construção de um resultado de filtro a partir de sondas que preenchem a forma projetada do píxel no espaço de textura.', 'O detalhe através da estrada sobrevive: ao longo da direção que tem detalhe as sondas ficam num nível fino.', 'O cintilamento morre: ao longo da direção esmagada as sondas fazem a média de muitos texels — a média que a redução sempre quis, apontada ao longo do eixo que precisa dela.', 'A fila não precisa de correr ao longo dos próprios eixos da textura: incline a superfície na diagonal e as sondas inclinam com ela, seguindo a pegada em vez da grelha.'], ['Até que ponto o hardware vai perseguir uma pegada esticada é uma definição: dois para um, quatro para um, oito para um, dezasseis para um.', 'O número é o alongamento máximo que o filtro trata: uma definição de quatro para um afia superfícies duas vezes mais oblíquas do que dois para um consegue.', 'Dezasseis para um é onde o botão para no hardware de consumo — o teto.', 'Apenas uma minoria de píxeles — os distantes, os rasantes, muitas vezes menos de um décimo do fotograma — está esticada o bastante para precisar das razões altas, pelo que cada duplicação afia menos píxeles do que a anterior.', 'E a conta é real: a dezasseis para um, com sondas trilineares, um único píxel pode custar cento e vinte e oito leituras de texels.', 'A filtragem anisotrópica é uma funcionalidade de largura de banda a vestir roupas de funcionalidade de qualidade — suavizada na prática pelas caches e pelo facto de que, de perto, nenhuma superfície precisa dela.'], ['Esse é o conjunto.', 'A amostragem pontual pega no texel mais próximo, aceitando blocos de perto e cintilação de longe.', 'O bilinear faz a média dos quatro texels em redor do ponto e suaviza o grande plano.', 'O mipmapping pré-media a textura inteira numa pirâmide, para que cada distância tenha um nível à espera.', 'O trilinear mistura entre os níveis e apaga a costura.', 'A filtragem anisotrópica abandona o quadrado e amostra a pegada que o píxel realmente cobre, até dezasseis para um.', 'Cinco filtros, uma pergunta, em cinco níveis de honestidade: que texels representa este píxel, e em que proporção?', 'Entre eles, cobrem a vida da textura — ampliada, reduzida, misturada entre níveis e esticada — e cada definição de amostrador em cada API gráfica é um ponto no espaço que as cinco respostas mapeiam.', 'Nenhum dos cinco é o melhor filtro; cada um é a melhor resposta a uma combinação de distância, ângulo e orçamento — e é por isso que os cinco sobrevivem.', 'A técnica é uma definição padrão, ajustável pelo utilizador, nas placas gráficas desde o fim dos anos mil novecentos e noventa, o que é o seu próprio veredicto.', 'Mas amostrar uma textura é apenas metade da história do aliasing.']]

ZH = [['站在一\xad条跑道、一条高速公路、一片瓷砖地板上，沿着它看去。', '在你脚边，纹理巨大无比；在地平线处，它被压进寥寥几个像素。', '在纹理空间里，一个屏幕像素覆盖的足迹像一道拉长的影子：横向很短，沿视线方向极长。', '纹理在一个方向上被狠狠缩小，在另一个方向上几乎没有。', '本节迄今的一切都各向同性地过滤——在所有方向上相同——而在这块表面上，正方形是错误的形状。', '为长方向选择 mip 层级，道路横向的标记就模糊成一团浆糊。', '为短方向选择它，道路表面就闪烁，沿长度方向平均不足。', '描述这种处境的词，恰好就是描述疗法的词：各向异性——方向很重要。', '一个长是宽十倍的足迹，不是更小的正方形问题。', '它是一个不同形状的问题。'], ['各向异性过滤——在所有方向上并不相同；名字即定义——通过采样足迹来作答。', '硬件不在一个层级做一次查找，而是沿足迹的长轴排布一排探针，跟随它的方向。', '每个探针本身就是一个过滤后的 mip 样本——通常是上一集的三线性样本——而像素的颜色由它们全部组装而成。', '这种组装有名字：足迹组装，即从填满像素在纹理空间中投影形状的探针构建过滤结果。', '道路横向的细节存活下来，因为沿着有细节的方向，探针位于一个精细的层级。', '闪烁消亡，因为沿着被压扁的方向，探针合起来平均了许多纹素——缩小一直想要的平均，沿着需要它的轴瞄准。', '那一排不必沿纹理自身的轴运行：把表面斜着倾斜，探针随之倾斜，跟随足迹而不是网格。'], ['硬件愿意追逐多么拉伸的足迹是一个设置：二比一、四比一、八比一、十六比一。', '这个数字是过滤器处理的最大拉长：四比一的设置能锐化比二比一所能处理的两倍更倾斜的表面。', '十六比一是消费级硬件上旋钮的止点——上限。', '只有少数像素——遥远的、掠射的，往往不到一帧的十分之一——被拉伸到足以需要高比率，所以每一次翻倍锐化的像素都比上一次少。', '而账单是真实的：在十六比一、用三线性探针时，一个像素可以花掉一百二十八次纹素读取。', '各向异性过滤是一个穿着质量功能外衣的带宽功能——在实践中被缓存所软化，也被一个事实所软化：近处没有表面需要它。'], ['这就是全套。', '点采样取最近的纹素，接受近处的块和远处的闪烁。', '双线性对点周围的四个纹素求平均，平滑了特写。', 'Mipmapping 把整个纹理预先平均成一座金字塔，让每个距离都有一个层级在等着。', '三线性在层级之间混合，擦除了接缝。', '各向异性过滤抛弃正方形，采样像素真正覆盖的足迹，直到十六比一。', '五个过滤器，一个问题，以五种诚实程度提出：这个像素代表哪些纹素，按什么比例？', '它们合起来覆盖纹理的整个生命——放大、缩小、在层级之间混合、被拉伸——而每个图形 API 中的每个采样器设置，都是这五个答案所映射的空间中的一个点。', '五者之中没有最好的过滤器；每一个都是在距离、角度和预算的一种组合下的最佳答案，这就是为什么五个都留了下来。', '这项技术自一九九零年代末以来就是显卡上的一个标准、可由用户调节的设置，这本身就是它的裁决。', '但采样一张纹理只是混叠故事的一半。']]

PA = [["ਰਨਵੇ, ਹਾਈਵੇ, ਟਾਈਲਾਂ ਵਾਲੀ ਫਰਸ਼ 'ਤੇ ਖੜ੍ਹੋ, ਅਤੇ ਇਸ ਦੇ ਨਾਲ-ਨਾਲ ਵੇਖੋ।", "ਤੁਹਾਡੇ ਪੈਰਾਂ ਕੋਲ ਟੈਕਸਚਰ ਬਹੁਤ ਵੱਡਾ ਹੈ; ਹੋਰੀਜ਼ਨ 'ਤੇ ਇਹ ਮੁੱਠੀ ਭਰ ਪਿਕਸਲਾਂ ਵਿੱਚ ਨਿਚੋੜਿਆ ਹੋਇਆ ਹੈ।", 'ਟੈਕਸਚਰ ਸਪੇਸ ਵਿੱਚ, ਇੱਕ ਸਕ੍ਰੀਨ ਪਿਕਸਲ ਇੱਕ ਖਿੱਚੀ ਹੋਈ ਪਰਛਾਈ ਵਰਗਾ ਪੈਰਾਂ ਦਾ ਨਿਸ਼ਾਨ ਢੱਕਦਾ ਹੈ: ਪਾਰ ਛੋਟਾ, ਦ੍ਰਿਸ਼ ਦੇ ਨਾਲ ਬਹੁਤ ਲੰਮਾ।', 'ਟੈਕਸਚਰ ਇੱਕ ਦਿਸ਼ਾ ਵਿੱਚ ਸਖ਼ਤੀ ਨਾਲ ਸੁੰਗੜਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਦੂਜੀ ਵਿੱਚ ਮਸਾਂ ਹੀ।', "ਇਸ ਸੈਕਸ਼ਨ ਵਿੱਚ ਹੁਣ ਤੱਕ ਸਭ ਕੁਝ ਆਈਸੋਟ੍ਰੋਪਿਕ ਤੌਰ 'ਤੇ ਫਿਲਟਰ ਕਰਦਾ ਹੈ — ਸਾਰੀਆਂ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਬਰਾਬਰ — ਅਤੇ ਇਸ ਸਤ੍ਹਾ 'ਤੇ ਵਰਗ ਗਲਤ ਸ਼ਕਲ ਹੈ।", 'ਲੰਮੀ ਦਿਸ਼ਾ ਲਈ ਮਿਪ ਪੱਧਰ ਚੁਣੋ, ਅਤੇ ਸੜਕ ਦੇ ਪਾਰ ਨਿਸ਼ਾਨ ਧੁੰਦ ਵਿੱਚ ਘੁਲ ਜਾਂਦੇ ਹਨ।', 'ਇਸਨੂੰ ਛੋਟੀ ਦਿਸ਼ਾ ਲਈ ਚੁਣੋ, ਅਤੇ ਸੜਕ ਦੀ ਸਤ੍ਹਾ ਝਿਲਮਿਲਾਉਂਦੀ ਹੈ, ਆਪਣੀ ਲੰਬਾਈ ਦੇ ਨਾਲ ਘੱਟ-ਔਸਤ ਕੀਤੀ ਹੋਈ।', 'ਹਾਲਾਤ ਲਈ ਸ਼ਬਦ ਇਲਾਜ ਲਈ ਸ਼ਬਦ ਹੀ ਨਿਕਲਦਾ ਹੈ: ਐਨਾਈਸੋਟ੍ਰੋਪੀ — ਦਿਸ਼ਾ ਮਹੱਤਵਪੂਰਨ ਹੈ।', 'ਇੱਕ ਪੈਰਾਂ ਦਾ ਨਿਸ਼ਾਨ ਜੋ ਆਪਣੀ ਚੌੜਾਈ ਨਾਲੋਂ ਦਸ ਗੁਣਾ ਲੰਮਾ ਹੈ, ਛੋਟੇ ਵਰਗ ਦੀ ਸਮੱਸਿਆ ਨਹੀਂ ਹੈ।', 'ਇਹ ਇੱਕ ਵੱਖਰੀ ਸ਼ਕਲ ਦੀ ਸਮੱਸਿਆ ਹੈ।'], ['ਐਨਾਈਸੋਟ੍ਰੋਪਿਕ ਫਿਲਟਰਿੰਗ — ਸਾਰੀਆਂ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਇੱਕੋ ਜਿਹੀ ਨਹੀਂ; ਨਾਂ ਹੀ ਪਰਿਭਾਸ਼ਾ ਹੈ — ਪੈਰਾਂ ਦੇ ਨਿਸ਼ਾਨ ਨੂੰ ਸੈਂਪਲ ਕਰਕੇ ਜਵਾਬ ਦਿੰਦੀ ਹੈ।', "ਇੱਕ ਪੱਧਰ 'ਤੇ ਇੱਕ ਲੁੱਕਅੱਪ ਦੀ ਬਜਾਏ, ਹਾਰਡਵੇਅਰ ਪੈਰਾਂ ਦੇ ਨਿਸ਼ਾਨ ਦੇ ਲੰਮੇ ਧੁਰੇ ਦੇ ਨਾਲ ਪ੍ਰੋਬਾਂ ਦੀ ਇੱਕ ਕਤਾਰ ਵਿਛਾਉਂਦਾ ਹੈ, ਉਸਦੀ ਸਥਿਤੀ ਦਾ ਪਿੱਛਾ ਕਰਦੇ ਹੋਏ।", "ਹਰ ਪ੍ਰੋਬ ਇੱਕ ਫਿਲਟਰ ਕੀਤਾ ਮਿਪ ਨਮੂਨਾ ਹੈ — ਆਮ ਤੌਰ 'ਤੇ ਪਿਛਲੇ ਐਪੀਸੋਡ ਦਾ ਟ੍ਰਾਈਲੀਨੀਅਰ ਨਮੂਨਾ — ਅਤੇ ਪਿਕਸਲ ਦਾ ਰੰਗ ਉਹਨਾਂ ਸਾਰਿਆਂ ਤੋਂ ਜੋੜਿਆ ਜਾਂਦਾ ਹੈ।", 'ਉਸ ਜੋੜ ਦਾ ਇੱਕ ਨਾਂ ਹੈ: ਫੁੱਟਪ੍ਰਿੰਟ ਅਸੈਂਬਲੀ, ਟੈਕਸਚਰ ਸਪੇਸ ਵਿੱਚ ਪਿਕਸਲ ਦੀ ਪ੍ਰੋਜੈਕਟ ਕੀਤੀ ਸ਼ਕਲ ਨੂੰ ਭਰਨ ਵਾਲੇ ਪ੍ਰੋਬਾਂ ਤੋਂ ਫਿਲਟਰ ਨਤੀਜਾ ਬਣਾਉਣਾ।', "ਸੜਕ ਦੇ ਪਾਰ ਵੇਰਵਾ ਬਚਦਾ ਹੈ, ਕਿਉਂਕਿ ਉਸ ਦਿਸ਼ਾ ਦੇ ਨਾਲ ਜਿਸ ਵਿੱਚ ਵੇਰਵਾ ਹੈ, ਪ੍ਰੋਬ ਇੱਕ ਬਾਰੀਕ ਪੱਧਰ 'ਤੇ ਬੈਠਦੇ ਹਨ।", 'ਝਿਲਮਿਲ ਮਰ ਜਾਂਦੀ ਹੈ, ਕਿਉਂਕਿ ਨਿਚੋੜੀ ਦਿਸ਼ਾ ਦੇ ਨਾਲ ਪ੍ਰੋਬ ਕਈ ਟੈਕਸਲਾਂ ਦਾ ਔਸਤ ਕੱਢਦੇ ਹਨ — ਉਹ ਔਸਤ ਜੋ ਸੁੰਗਾੜਨ ਨੇ ਹਮੇਸ਼ਾ ਚਾਹਿਆ, ਉਸ ਧੁਰੇ ਦੇ ਨਾਲ ਨਿਸ਼ਾਨਾ ਬਣਾਇਆ ਜਿਸਨੂੰ ਇਸਦੀ ਲੋੜ ਹੈ।', 'ਕਤਾਰ ਨੂੰ ਟੈਕਸਚਰ ਦੇ ਆਪਣੇ ਧੁਰਿਆਂ ਦੇ ਨਾਲ ਚੱਲਣਾ ਨਹੀਂ ਪੈਂਦਾ: ਸਤ੍ਹਾ ਨੂੰ ਤਿਰਛਾ ਝੁਕਾਓ ਅਤੇ ਪ੍ਰੋਬ ਇਸ ਨਾਲ ਝੁਕਦੇ ਹਨ, ਗਰਿੱਡ ਦੀ ਬਜਾਏ ਪੈਰਾਂ ਦੇ ਨਿਸ਼ਾਨ ਦਾ ਪਿੱਛਾ ਕਰਦੇ ਹੋਏ।'], ['ਹਾਰਡਵੇਅਰ ਕਿੰਨੇ ਖਿੱਚੇ ਪੈਰਾਂ ਦੇ ਨਿਸ਼ਾਨ ਦਾ ਪਿੱਛਾ ਕਰੇਗਾ, ਇਹ ਇੱਕ ਸੈਟਿੰਗ ਹੈ: ਦੋ ਤੋਂ ਇੱਕ, ਚਾਰ ਤੋਂ ਇੱਕ, ਅੱਠ ਤੋਂ ਇੱਕ, ਸੋਲਾਂ ਤੋਂ ਇੱਕ।', 'ਅੰਕੜਾ ਵੱਧ ਤੋਂ ਵੱਧ ਖਿੱਚ ਹੈ ਜੋ ਫਿਲਟਰ ਸੰਭਾਲਦਾ ਹੈ: ਚਾਰ ਤੋਂ ਇੱਕ ਸੈਟਿੰਗ ਉਹਨਾਂ ਸਤ੍ਹਾਵਾਂ ਨੂੰ ਤਿੱਖਾ ਕਰਦੀ ਹੈ ਜੋ ਦੋ ਤੋਂ ਇੱਕ ਦੇ ਸੰਭਾਲਣ ਨਾਲੋਂ ਦੁੱਗਣੀਆਂ ਤਿਰਛੀਆਂ ਹਨ।', "ਸੋਲਾਂ ਤੋਂ ਇੱਕ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਉਪਭੋਗਤਾ ਹਾਰਡਵੇਅਰ 'ਤੇ ਡਾਇਲ ਰੁਕਦਾ ਹੈ — ਛੱਤ।", 'ਸਿਰਫ਼ ਥੋੜ੍ਹੇ ਪਿਕਸਲ — ਦੂਰ ਦੇ, ਚਰਾਗਾਹ ਵਾਲੇ, ਅਕਸਰ ਫਰੇਮ ਦੇ ਦਸਵੇਂ ਹਿੱਸੇ ਤੋਂ ਘੱਟ — ਇੰਨੇ ਖਿੱਚੇ ਹੁੰਦੇ ਹਨ ਕਿ ਉਹਨਾਂ ਨੂੰ ਉੱਚੇ ਅਨੁਪਾਤਾਂ ਦੀ ਲੋੜ ਹੀ ਪਵੇ, ਇਸ ਲਈ ਹਰ ਦੁੱਗਣਾ ਕਰਨਾ ਪਿਛਲੇ ਨਾਲੋਂ ਘੱਟ ਪਿਕਸਲਾਂ ਨੂੰ ਤਿੱਖਾ ਕਰਦਾ ਹੈ।', "ਅਤੇ ਬਿੱਲ ਅਸਲੀ ਹੈ: ਸੋਲਾਂ ਤੋਂ ਇੱਕ 'ਤੇ, ਟ੍ਰਾਈਲੀਨੀਅਰ ਪ੍ਰੋਬਾਂ ਨਾਲ, ਇੱਕੋ ਪਿਕਸਲ ਇੱਕ ਸੌ ਅਠਾਈ ਟੈਕਸਲ ਰੀਡਾਂ ਦੀ ਕੀਮਤ ਲੈ ਸਕਦਾ ਹੈ।", 'ਐਨਾਈਸੋਟ੍ਰੋਪਿਕ ਫਿਲਟਰਿੰਗ ਇੱਕ ਗੁਣਵੱਤਾ ਵਿਸ਼ੇਸ਼ਤਾ ਦੇ ਕੱਪੜਿਆਂ ਵਿੱਚ ਇੱਕ ਬੈਂਡਵਿਡਥ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ — ਅਮਲ ਵਿੱਚ ਕੈਸ਼ਾਂ ਦੁਆਰਾ ਨਰਮ ਕੀਤੀ ਗਈ, ਅਤੇ ਇਸ ਗੱਲ ਦੁਆਰਾ ਕਿ ਨੇੜੇ ਤੋਂ ਕਿਸੇ ਸਤ੍ਹਾ ਨੂੰ ਇਸਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।'], ['ਇਹ ਸੈੱਟ ਹੈ।', 'ਪੁਆਇੰਟ ਸੈਂਪਲਿੰਗ ਸਭ ਤੋਂ ਨੇੜਲਾ ਟੈਕਸਲ ਲੈਂਦੀ ਹੈ, ਅਤੇ ਨੇੜੇ ਤੋਂ ਬਲਾਕ ਅਤੇ ਦੂਰੋਂ ਝਿਲਮਿਲ ਸਵੀਕਾਰ ਕਰਦੀ ਹੈ।', 'ਬਾਈਲੀਨੀਅਰ ਬਿੰਦੂ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਦੇ ਚਾਰ ਟੈਕਸਲਾਂ ਦਾ ਔਸਤ ਕੱਢਦਾ ਹੈ, ਅਤੇ ਕਲੋਜ਼-ਅੱਪ ਨੂੰ ਮੁਲਾਇਮ ਕਰਦਾ ਹੈ।', 'ਮਿਪਮੈਪਿੰਗ ਪੂਰੇ ਟੈਕਸਚਰ ਨੂੰ ਇੱਕ ਪਿਰਾਮਿਡ ਵਿੱਚ ਪਹਿਲਾਂ-ਤੋਂ-ਔਸਤ ਕਰਦੀ ਹੈ, ਤਾਂ ਜੋ ਹਰ ਦੂਰੀ ਲਈ ਇੱਕ ਪੱਧਰ ਉਸਦੀ ਉਡੀਕ ਕਰ ਰਿਹਾ ਹੋਵੇ।', 'ਟ੍ਰਾਈਲੀਨੀਅਰ ਪੱਧਰਾਂ ਵਿਚਕਾਰ ਮਿਲਾਉਂਦਾ ਹੈ, ਅਤੇ ਸੀਮ ਨੂੰ ਮਿਟਾ ਦਿੰਦਾ ਹੈ।', 'ਐਨਾਈਸੋਟ੍ਰੋਪਿਕ ਫਿਲਟਰਿੰਗ ਵਰਗ ਨੂੰ ਛੱਡ ਦਿੰਦੀ ਹੈ, ਅਤੇ ਉਸ ਪੈਰਾਂ ਦੇ ਨਿਸ਼ਾਨ ਨੂੰ ਸੈਂਪਲ ਕਰਦੀ ਹੈ ਜੋ ਪਿਕਸਲ ਸੱਚਮੁੱਚ ਢੱਕਦਾ ਹੈ, ਸੋਲਾਂ ਤੋਂ ਇੱਕ ਤੱਕ।', "ਪੰਜ ਫਿਲਟਰ, ਇੱਕ ਸਵਾਲ, ਇਮਾਨਦਾਰੀ ਦੇ ਪੰਜ ਪੱਧਰਾਂ 'ਤੇ: ਇਹ ਪਿਕਸਲ ਕਿਹੜੇ ਟੈਕਸਲਾਂ ਦੀ ਨੁਮਾਇੰਦਗੀ ਕਰਦਾ ਹੈ, ਅਤੇ ਕਿਸ ਅਨੁਪਾਤ ਵਿੱਚ?", 'ਉਹਨਾਂ ਵਿਚਕਾਰ ਉਹ ਟੈਕਸਚਰ ਦੀ ਜ਼ਿੰਦਗੀ ਨੂੰ ਢੱਕਦੇ ਹਨ — ਵੱਡਾ ਕੀਤਾ, ਸੁੰਗਾੜਿਆ, ਪੱਧਰਾਂ ਵਿਚਕਾਰ ਮਿਲਾਇਆ, ਅਤੇ ਖਿੱਚਿਆ — ਅਤੇ ਹਰ ਗ੍ਰਾਫਿਕਸ API ਵਿੱਚ ਹਰ ਸੈਂਪਲਰ ਸੈਟਿੰਗ ਉਸ ਸਪੇਸ ਵਿੱਚ ਇੱਕ ਬਿੰਦੂ ਹੈ ਜਿਸਨੂੰ ਉਹ ਪੰਜ ਜਵਾਬ ਨਕਸ਼ਾ ਬਣਾਉਂਦੇ ਹਨ।', "ਪੰਜਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਸਭ ਤੋਂ ਵਧੀਆ ਫਿਲਟਰ ਨਹੀਂ ਹੈ; ਹਰ ਇੱਕ ਦੂਰੀ, ਕੋਣ ਅਤੇ ਬਜਟ ਦੇ ਇੱਕ ਸੰਯੋਗ 'ਤੇ ਸਭ ਤੋਂ ਵਧੀਆ ਜਵਾਬ ਹੈ, ਇਸੇ ਲਈ ਪੰਜੇ ਬਚੇ ਰਹਿੰਦੇ ਹਨ।", "ਇਹ ਤਕਨੀਕ ਉਨੀ ਸੌ ਨੱਬੇ ਦੇ ਦਹਾਕੇ ਦੇ ਅੰਤ ਤੋਂ ਗ੍ਰਾਫਿਕਸ ਕਾਰਡਾਂ 'ਤੇ ਇੱਕ ਮਿਆਰੀ, ਉਪਭੋਗਤਾ-ਦੁਆਰਾ-ਅਡਜਸਟ ਕੀਤੀ ਜਾਣ ਵਾਲੀ ਸੈਟਿੰਗ ਰਹੀ ਹੈ, ਜੋ ਇਸਦਾ ਆਪਣਾ ਫੈਸਲਾ ਹੈ।", 'ਪਰ ਟੈਕਸਚਰ ਨੂੰ ਸੈਂਪਲ ਕਰਨਾ ਏਲੀਅਸਿੰਗ ਦੀ ਕਹਾਣੀ ਦਾ ਸਿਰਫ਼ ਅੱਧ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"anisotropic-filtering.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "anisotropic-filtering.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Bounce, and Its One Law",
              2: "The Untidy Bounce That Shows Us Everything",
              3: "Fresnel: How Much Bounces at All",
              4: "Why Metal Shines Colored and Plastic Shines White"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Anisotropic Filtering? ({NAMES[lang]})",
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
