"""Subtitles for the What is CMYK? episode — What is CMYK?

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

Outputs: subtitles/cmyk.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/cmyk.en.studio.srt (English, pre-shifted by the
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
        "L'épisode d'ouverture de la section vous a présenté la peinture comme un filtre : une couche qui retire de la lumière.",
        "L'impression, c'est cette idée industrialisée.",
        "CMYK est le modèle soustractif transformé en procédé de production — quatre encres, cyan, magenta, jaune et noir, déposées sur du papier blanc une passe à la fois, chaque passe n'imprimant que là où sa couleur a sa place.",
        "Le papier fait la moitié du travail : le blanc n'est pas une encre, c'est la lumière de départ, et chaque encre sur la feuille est là pour en retirer une partie.",
        "Le procédé est plus vieux que l'acronyme.",
        "L'impression en quatre couleurs fonctionnait déjà dans les années 1890, dans les illustrations de journaux et les bandes dessinées, et l'arrangement a à peine changé depuis : séparer l'image en quatre images d'une seule couleur, les imprimer en repérage, et laisser l'œil du lecteur réassembler le tout.",
        "Tout le reste de cet épisode, c'est ce qu'un siècle à faire tourner ce procédé a appris aux imprimeurs.",
    ],
    [
        "Une presse ne peut pas déposer un peu d'encre.",
        "À un endroit donné, elle imprime un point, ou elle n'imprime rien — l'encre elle-même n'existe qu'à pleine force.",
        'Alors comment une encre à pleine force fait-elle un rose pâle ?',
        'En couvrant moins de papier.',
        "Le tramage brise l'image en points minuscules et fait varier leur taille : vingt pour cent de couverture de magenta sur du papier blanc se lisent, à toute distance normale, comme du rose.",
        "Sans lui, quatre encres ne pourraient faire qu'une poignée de couleurs plates — cyan, magenta, jaune, leurs recouvrements deux à deux rouge, vert et bleu, le blanc, et un quasi-noir.",
        'Avec lui, la taille du point devient un cadran continu pour chaque encre à la fois.',
        "Regardez de plus près, sous la loupe, et l'illusion se dissout en rosettes : des motifs nets de points cyan, magenta, jaunes et noirs, certains se recouvrant et se mélangeant de façon soustractive, d'autres assis côte à côte pour que la lumière qu'ils réfléchissent se fonde dans l'œil.",
        'Une photographie imprimée est les deux sortes de mélange à la fois, imprimée en points et achevée par votre système visuel.',
    ],
    [
        'En théorie, cyan, magenta et jaune ensemble devraient atteindre le noir.',
        "Dans l'atelier, ils atteignent un brun boueux : les encres réelles sont des filtres imparfaits, laissant fuir la lumière qu'elles devraient absorber.",
        "La presse ajoute trois chefs d'accusation : trois encres empilées mouillé sur mouillé détrempent le papier et ralentissent le séchage ; un texte fin devient flou dès que les passes dérivent hors repérage ; et trois encres de couleur pour faire le travail d'une seule, c'est du gaspillage.",
        'Alors le noir — le K, de la plaque clé — porte les ombres et le détail tout seul.',
        "Les imprimeurs gardent les deux options : une ombre imprimée avec du noir sur un lit des trois couleurs, appelée noir riche, descend plus profond que l'encre noire seule, tandis que le remplacement du gris décide, région par région, quelle part d'un gris les trois couleurs construisent et quelle part est échangée contre du noir — et le retrait de sous-couleur et l'ajout de sous-couleur tournent le même cadran en sens inverse.",
        "La plaque K est une réponse d'imprimerie, pas une loi de la couleur : les procédés photographiques, dont les colorants sont bien plus transparents, s'en passent très bien.",
    ],
    [
        "Ce qui soulève le problème que tout le monde rencontre quand un design d'écran part à la presse.",
        'RGB et CMYK ne couvrent pas le même territoire.',
        "Chaque modèle dépend de l'appareil : ses nombres signifient ce qu'un écran émet ou ce qu'une presse dépose, alors aucune formule ne convertit de l'un à l'autre.",
        "Une conversion est une négociation, menée par un logiciel de gestion des couleurs à travers des profils ICC : des descriptions mesurées de l'appareil source et de la presse de destination, plus une stratégie choisie pour les couleurs qui ne peuvent pas faire le voyage.",
        'Parce que certaines ne le peuvent pas.',
        "Un vert d'écran saturé ou un bleu électrique peut n'avoir aucun équivalent en encre sur papier ; la conversion doit l'écrêter ou le glisser vers le voisin imprimable le plus proche.",
        "L'industrie publie même des définitions partagées de ses quatre encres, pour que la séparation d'un atelier corresponde à celle d'un autre.",
        'Les imprimeurs qui ont besoin de plus trichent avec le modèle lui-même — des systèmes à gamme étendue ajoutent des encres orange et verte, élargissant le territoire.',
        "La presse l'a appris tôt, et les écrans plus tard : une couleur que vous pouvez nommer n'est pas toujours une couleur que vous pouvez fabriquer.",
    ],
]

ES = [
    [
        'El episodio que abre la sección te dio la pintura como un filtro: una capa que quita luz.',
        'Imprimir es esa idea, industrializada.',
        'CMYK es el modelo sustractivo convertido en un proceso de producción: cuatro tintas, cian, magenta, amarillo y negro, depositadas sobre papel blanco una pasada a la vez, cada pasada imprimiendo solo donde su color pertenece.',
        'El papel hace la mitad del trabajo: el blanco no es una tinta, es la luz inicial, y cada tinta sobre la hoja está ahí para quitar una parte de ella.',
        'El proceso es más viejo que el acrónimo.',
        'La impresión a cuatro colores ya funcionaba en los años noventa del siglo diecinueve, en ilustraciones de periódicos y tiras cómicas, y el arreglo apenas ha cambiado desde entonces: separar la imagen en cuatro imágenes de un solo color, imprimirlas en registro y dejar que el ojo del lector recomponga el todo.',
        'Todo lo demás en este episodio es lo que un siglo de operar ese proceso enseñó a los impresores.',
    ],
    [
        'Una prensa no puede depositar un poco de tinta.',
        'En un punto dado imprime un punto, o no imprime nada: la tinta en sí solo viene a plena fuerza.',
        'Entonces, ¿cómo hace una tinta a plena fuerza un rosa pálido?',
        'Cubriendo menos papel.',
        'El tramado rompe la imagen en puntos diminutos y varía su tamaño: una cobertura del veinte por ciento de magenta sobre papel blanco se lee, a cualquier distancia normal, como rosa.',
        'Sin él, cuatro tintas solo podrían hacer un puñado de colores planos: cian, magenta, amarillo, sus solapamientos por pares rojo, verde y azul, blanco, y un casi negro.',
        'Con él, el tamaño del punto se convierte en un dial continuo para cada tinta a la vez.',
        'Mira más de cerca, con aumento, y la ilusión se disuelve en rosetas: patrones nítidos de puntos cian, magenta, amarillos y negros, algunos solapándose y mezclándose sustractivamente, otros sentados lado a lado para que la luz que reflejan se mezcle en el ojo.',
        'Una fotografía impresa es ambos tipos de mezcla a la vez, impresa en puntos y terminada por tu sistema visual.',
    ],
    [
        'En teoría, cian, magenta y amarillo juntos deberían llegar al negro.',
        'En el taller llegan a un marrón turbio: las tintas reales son filtros imperfectos, que dejan escapar la luz que deberían absorber.',
        'La prensa añade tres cargos: tres tintas apiladas húmedo sobre húmedo empapan el papel y ralentizan el secado; un texto fino se vuelve borroso en cuanto las pasadas se desvían fuera de registro; y tres tintas de color para hacer el trabajo de una sola es un desperdicio.',
        'Así que el negro —la K, de la plancha clave— carga con las sombras y el detalle por sí solo.',
        'Los impresores conservan ambas opciones: una sombra impresa con negro sobre una cama de los tres colores, llamada negro rico, baja más hondo que la tinta negra sola, mientras el reemplazo del componente gris decide, región por región, cuánto de un gris construyen los tres colores y cuánto se cambia por negro — y la eliminación y la adición de subcolor giran el mismo dial al revés.',
        'Y la plancha K es una respuesta de imprenta, no una ley del color: los procesos fotográficos, cuyos colorantes son mucho más transparentes, se las arreglan sin ella.',
    ],
    [
        'Lo que plantea el problema que todos se encuentran cuando un diseño de pantalla va a la prensa.',
        'RGB y CMYK no cubren el mismo territorio.',
        'Cada modelo depende del dispositivo: sus números significan lo que una pantalla emite o lo que una prensa deposita, así que ninguna fórmula convierte entre ellos.',
        'Una conversión es una negociación, conducida por un software de gestión del color a través de perfiles ICC: descripciones medidas del dispositivo de origen y de la prensa de destino, más una estrategia elegida para los colores que no pueden hacer el viaje.',
        'Porque algunos no pueden.',
        'Un verde de pantalla saturado o un azul eléctrico pueden no tener equivalente en tinta sobre papel; la conversión debe recortarlo o deslizarlo hacia el vecino imprimible más cercano.',
        'La industria incluso publica definiciones compartidas de sus cuatro tintas, para que la separación de un taller coincida con la de otro.',
        'Los impresores que necesitan más hacen trampa con el propio modelo: los sistemas de gama extendida añaden tintas naranja y verde, ampliando el territorio.',
        'La prensa lo aprendió pronto, y las pantallas después: un color que puedes nombrar no siempre es un color que puedes fabricar.',
    ],
]

IT = [
    [
        "L'episodio di apertura della sezione vi ha dato la pittura come un filtro: uno strato che toglie luce.",
        "Stampare è quell'idea, industrializzata.",
        'CMYK è il modello sottrattivo trasformato in un processo produttivo — quattro inchiostri, ciano, magenta, giallo e nero, deposti su carta bianca un passaggio alla volta, ogni passaggio stampando solo dove il suo colore appartiene.',
        'La carta fa metà del lavoro: il bianco non è un inchiostro, è la luce di partenza, e ogni inchiostro sul foglio è lì per toglierne una parte.',
        "Il processo è più vecchio dell'acronimo.",
        "La stampa a quattro colori funzionava già negli anni novanta dell'Ottocento, nelle illustrazioni dei giornali e nei fumetti, e l'assetto è appena cambiato da allora: separare l'immagine in quattro immagini a un solo colore, stamparle a registro, e lasciare che l'occhio del lettore ricomponga il tutto.",
        'Tutto il resto di questo episodio è ciò che un secolo di esercizio di quel processo ha insegnato agli stampatori.',
    ],
    [
        "Una macchina da stampa non può deporre un po' d'inchiostro.",
        "In un dato punto stampa un punto, oppure non stampa nulla — l'inchiostro in sé esiste solo a piena forza.",
        'Allora come fa un inchiostro a piena forza a fare un rosa pallido?',
        'Coprendo meno carta.',
        "La retinatura spezza l'immagine in punti minuscoli e ne varia la dimensione: una copertura del venti per cento di magenta su carta bianca si legge, a qualsiasi distanza normale, come rosa.",
        'Senza di essa, quattro inchiostri potrebbero fare solo una manciata di colori piatti — ciano, magenta, giallo, le loro sovrapposizioni a coppie rosso, verde e blu, il bianco, e un quasi-nero.',
        'Con essa, la dimensione del punto diventa una manopola continua per ogni inchiostro insieme.',
        "Guardate più da vicino, sotto ingrandimento, e l'illusione si dissolve in rosette: motivi netti di punti ciano, magenta, gialli e neri, alcuni sovrapposti e mescolati in modo sottrattivo, altri seduti fianco a fianco così che la luce che riflettono si fonde nell'occhio.",
        'Una fotografia stampata è entrambi i tipi di mescolanza insieme, stampata in punti e completata dal vostro sistema visivo.',
    ],
    [
        'In teoria, ciano, magenta e giallo insieme dovrebbero raggiungere il nero.',
        'In tipografia raggiungono un marrone fangoso: gli inchiostri reali sono filtri imperfetti, che lasciano sfuggire la luce che dovrebbero assorbire.',
        "La stampa aggiunge tre accuse: tre inchiostri impilati bagnato su bagnato inzuppano la carta e rallentano l'asciugatura; un testo sottile si sfoca appena i passaggi derivano fuori registro; e tre inchiostri colorati per fare il lavoro di uno solo è uno spreco.",
        'Così il nero — la K, dalla lastra chiave — porta da solo le ombre e il dettaglio.',
        "Gli stampatori mantengono entrambe le opzioni: un'ombra stampata con il nero sopra un letto dei tre colori, chiamata nero ricco, scende più a fondo dell'inchiostro nero da solo, mentre la sostituzione della componente di grigio decide, regione per regione, quanto di un grigio costruiscono i tre colori e quanto viene scambiato con il nero — e la rimozione e l'aggiunta di sottocolore girano la stessa manopola al contrario.",
        'E la lastra K è una risposta tipografica, non una legge del colore: i processi fotografici, i cui coloranti sono molto più trasparenti, ne fanno a meno.',
    ],
    [
        'Il che solleva il problema che tutti incontrano quando un progetto da schermo va in stampa.',
        'RGB e CMYK non coprono lo stesso territorio.',
        'Ogni modello dipende dal dispositivo: i suoi numeri significano ciò che uno schermo emette o una macchina deposita, quindi nessuna formula converte tra i due.',
        'Una conversione è una negoziazione, condotta da un software di gestione del colore attraverso profili ICC: descrizioni misurate del dispositivo sorgente e della macchina di destinazione, più una strategia scelta per i colori che non possono fare il viaggio.',
        'Perché alcuni non possono.',
        'Un verde da schermo saturo o un blu elettrico possono non avere un equivalente in inchiostro su carta; la conversione deve tagliarlo o farlo scivolare verso il vicino stampabile più prossimo.',
        "L'industria pubblica persino definizioni condivise dei suoi quattro inchiostri, perché la separazione di una tipografia corrisponda a quella di un'altra.",
        'Gli stampatori che hanno bisogno di più barano con il modello stesso — sistemi a gamma estesa aggiungono inchiostri arancione e verde, allargando il territorio.',
        'La stampa lo ha imparato presto, e gli schermi dopo: un colore che sai nominare non è sempre un colore che sai fabbricare.',
    ],
]

PT_BR = [
    [
        'O episódio de abertura da seção apresentou a tinta como um filtro: uma camada que retira luz.',
        'Imprimir é essa ideia, industrializada.',
        'CMYK é o modelo subtrativo transformado em processo de produção — quatro tintas, ciano, magenta, amarelo e preto, depositadas sobre papel branco uma passagem de cada vez, cada passagem imprimindo apenas onde a sua cor pertence.',
        'O papel faz metade do trabalho: o branco não é uma tinta, é a luz inicial, e cada tinta na folha está ali para remover parte dela.',
        'O processo é mais velho que a sigla.',
        'A impressão em quatro cores já funcionava na década de 1890, em ilustrações de jornais e histórias em quadrinhos, e o arranjo mal mudou desde então: separar a imagem em quatro imagens de uma só cor, imprimi-las em registro e deixar o olho do leitor remontar o todo.',
        'Tudo o mais neste episódio é o que um século operando esse processo ensinou aos impressores.',
    ],
    [
        'Uma prensa não consegue depositar um pouco de tinta.',
        'Em um dado ponto ela imprime um ponto, ou não imprime nada — a tinta em si só existe em força total.',
        'Então como uma tinta em força total faz um rosa pálido?',
        'Cobrindo menos papel.',
        'A retícula quebra a imagem em pontos minúsculos e varia o tamanho deles: vinte por cento de cobertura de magenta sobre papel branco se lê, a qualquer distância normal, como rosa.',
        'Sem ela, quatro tintas fariam apenas um punhado de cores chapadas — ciano, magenta, amarelo, suas sobreposições em pares vermelho, verde e azul, o branco e um quase-preto.',
        'Com ela, o tamanho do ponto vira um dial contínuo para cada tinta ao mesmo tempo.',
        'Olhe mais de perto, sob ampliação, e a ilusão se dissolve em rosetas: padrões nítidos de pontos ciano, magenta, amarelos e pretos, alguns se sobrepondo e se misturando de forma subtrativa, outros lado a lado para que a luz que refletem se misture no olho.',
        'Uma fotografia impressa é os dois tipos de mistura ao mesmo tempo, impressa em pontos e terminada pelo seu sistema visual.',
    ],
    [
        'Em teoria, ciano, magenta e amarelo juntos deveriam alcançar o preto.',
        'Na gráfica eles alcançam um marrom lamacento — tintas reais são filtros imperfeitos, vazando a luz que deveriam absorver.',
        'A prensa adiciona três acusações: três tintas empilhadas molhado sobre molhado encharcam o papel e retardam a secagem; um texto fino borra assim que as passagens desviam do registro; e três tintas coloridas para fazer o trabalho de uma só é desperdício.',
        'Então o preto — o K, da chapa-chave — carrega as sombras e o detalhe sozinho.',
        'Os impressores mantêm as duas opções: uma sombra impressa com preto sobre uma cama das três cores, chamada preto rico, desce mais fundo que a tinta preta sozinha, enquanto a substituição do componente cinza decide, região por região, quanto de um cinza as três cores constroem e quanto é trocado por preto — e a remoção e a adição de subcor giram o mesmo dial ao contrário.',
        'E a chapa K é uma resposta de impressão, não uma lei da cor: processos fotográficos, cujos corantes são muito mais transparentes, se viram sem ela.',
    ],
    [
        'O que levanta o problema que todos encontram quando um design de tela vai para a gráfica.',
        'RGB e CMYK não cobrem o mesmo território.',
        'Cada modelo depende do dispositivo — seus números significam o que uma tela emite ou o que uma prensa deposita — então nenhuma fórmula converte entre eles.',
        'Uma conversão é uma negociação, conduzida por um software de gerenciamento de cores através de perfis ICC: descrições medidas do dispositivo de origem e da prensa de destino, mais uma estratégia escolhida para as cores que não podem fazer a viagem.',
        'Porque algumas não podem.',
        'Um verde de tela saturado ou um azul elétrico pode não ter equivalente em tinta sobre papel; a conversão precisa cortá-lo ou deslizá-lo para o vizinho imprimível mais próximo.',
        'A indústria até publica definições compartilhadas das suas quatro tintas, para que a separação de uma gráfica corresponda à de outra.',
        'Impressores que precisam de mais trapaceiam com o próprio modelo — sistemas de gama estendida adicionam tintas laranja e verde, ampliando o território.',
        'A prensa aprendeu cedo, e as telas depois: uma cor que você consegue nomear nem sempre é uma cor que você consegue fazer.',
    ],
]

PT_PT = [
    [
        'O episódio de abertura da secção apresentou a tinta como um filtro: uma camada que retira luz.',
        'Imprimir é essa ideia, industrializada.',
        'CMYK é o modelo subtrativo transformado em processo de produção — quatro tintas, ciano, magenta, amarelo e preto, depositadas sobre papel branco uma passagem de cada vez, cada passagem imprimindo apenas onde a sua cor pertence.',
        'O papel faz metade do trabalho: o branco não é uma tinta, é a luz inicial, e cada tinta na folha está ali para remover parte dela.',
        'O processo é mais velho do que a sigla.',
        'A impressão em quatro cores já funcionava na década de 1890, em ilustrações de jornais e bandas desenhadas, e o arranjo mal mudou desde então: separar a imagem em quatro imagens de uma só cor, imprimi-las em registo e deixar o olho do leitor remontar o todo.',
        'Tudo o resto neste episódio é o que um século a operar esse processo ensinou aos impressores.',
    ],
    [
        'Uma prensa não consegue depositar um pouco de tinta.',
        'Num dado ponto imprime um ponto, ou não imprime nada — a tinta em si só existe em força total.',
        'Então como é que uma tinta em força total faz um rosa pálido?',
        'Cobrindo menos papel.',
        'A retícula parte a imagem em pontos minúsculos e varia o tamanho deles: vinte por cento de cobertura de magenta sobre papel branco lê-se, a qualquer distância normal, como rosa.',
        'Sem ela, quatro tintas fariam apenas um punhado de cores lisas — ciano, magenta, amarelo, as suas sobreposições em pares vermelho, verde e azul, o branco e um quase-preto.',
        'Com ela, o tamanho do ponto torna-se um mostrador contínuo para cada tinta ao mesmo tempo.',
        'Olhe mais de perto, sob ampliação, e a ilusão dissolve-se em rosetas: padrões nítidos de pontos ciano, magenta, amarelos e pretos, alguns sobrepondo-se e misturando-se de forma subtrativa, outros lado a lado para que a luz que refletem se misture no olho.',
        'Uma fotografia impressa é os dois tipos de mistura ao mesmo tempo, impressa em pontos e terminada pelo seu sistema visual.',
    ],
    [
        'Em teoria, ciano, magenta e amarelo juntos deveriam alcançar o preto.',
        'Na oficina alcançam um castanho lamacento — tintas reais são filtros imperfeitos, deixando escapar a luz que deveriam absorver.',
        'A prensa acrescenta três acusações: três tintas empilhadas molhado sobre molhado ensopam o papel e atrasam a secagem; um texto fino fica desfocado assim que as passagens se desviam do registo; e três tintas de cor para fazer o trabalho de uma só é desperdício.',
        'Então o preto — o K, da chapa-chave — carrega as sombras e o detalhe sozinho.',
        'Os impressores mantêm as duas opções: uma sombra impressa com preto sobre uma cama das três cores, chamada preto rico, desce mais fundo do que a tinta preta sozinha, enquanto a substituição do componente cinzento decide, região por região, quanto de um cinzento as três cores constroem e quanto é trocado por preto — e a remoção e a adição de subcor giram o mesmo mostrador ao contrário.',
        'E a chapa K é uma resposta de impressão, não uma lei da cor: os processos fotográficos, cujos corantes são muito mais transparentes, desenrascam-se sem ela.',
    ],
    [
        'O que levanta o problema que toda a gente encontra quando um design de ecrã vai para a gráfica.',
        'RGB e CMYK não cobrem o mesmo território.',
        'Cada modelo depende do dispositivo — os seus números significam o que um ecrã emite ou o que uma prensa deposita — por isso nenhuma fórmula converte entre eles.',
        'Uma conversão é uma negociação, conduzida por um programa de gestão de cores através de perfis ICC: descrições medidas do dispositivo de origem e da prensa de destino, mais uma estratégia escolhida para as cores que não podem fazer a viagem.',
        'Porque algumas não podem.',
        'Um verde de ecrã saturado ou um azul elétrico pode não ter equivalente em tinta sobre papel; a conversão tem de o cortar ou deslizá-lo para o vizinho imprimível mais próximo.',
        'A indústria até publica definições partilhadas das suas quatro tintas, para que a separação de uma gráfica corresponda à de outra.',
        'Impressores que precisam de mais fazem batota com o próprio modelo — sistemas de gama alargada acrescentam tintas laranja e verde, ampliando o território.',
        'A prensa aprendeu cedo, e os ecrãs depois: uma cor que consegues nomear nem sempre é uma cor que consegues fazer.',
    ],
]

ZH = [
    [
        '本节的开篇把涂料讲成了一层滤光片：一层会带走光线的涂层。',
        '印刷，就是这个想法被工业化之后的样子。',
        'CMYK 是减色模型变成了一套生产工艺——青、品红、黄、黑四种油墨，一次一遍地印到白纸上，每一遍只印在属于它的颜色该在的地方。',
        '纸承担了一半的工作：白色不是一种油墨，它是起始的光，纸上的每一种油墨都是为了去掉其中一部分光。',
        '这个工艺比这个缩写词还要古老。',
        '四色印刷在十九世纪九十年代就已经运转，用于报纸插图和连环漫画，而这套安排从那时起几乎没有变过：把画面分离成四幅单色图像，对齐套印，再让读者的眼睛把整体重新拼合起来。',
        '本集剩下的全部内容，都是一百年来运行这套工艺的印刷工人们学到的东西。',
    ],
    [
        '印刷机没有办法只下一点点墨。',
        '在任何一个点上，它要么印下一个墨点，要么什么都不印——油墨本身只有满格的浓度。',
        '那么满格浓度的油墨怎么印出淡粉色呢？',
        '靠少覆盖一些纸面。',
        '加网把画面打碎成微小的墨点，并改变它们的大小：百分之二十的品红覆盖率印在白纸上，从任何正常距离看，都是粉色。',
        '没有加网，四种油墨只能做出寥寥几种平色——青、品红、黄、它们两两重叠出的红、绿、蓝、白色，还有一个接近黑色的颜色。',
        '有了加网，墨点大小就成了每种油墨同时可调的连续旋钮。',
        '凑近看，在放大镜下，幻象会溶解成玫瑰花结：青、品红、黄、黑墨点组成的整齐图案，有些彼此重叠、以减色方式混合，有些并排而坐，让它们反射的光在眼睛里混合。',
        '一张印刷照片同时是两种混合：以墨点印出来，再由你的视觉系统完成最后一笔。',
    ],
    [
        '理论上，青、品红、黄三者合在一起应该能得到黑色。',
        '在印刷车间里，它们得到的是一种泥棕色——真实的油墨是不完美的滤光片，会漏掉它本该吸收的光。',
        '印刷机再加上三条罪名：三种油墨湿压湿地叠在一起会浸透纸张、拖慢干燥；精细文字只要各遍套印稍有错位就会变糊；而花三种彩色油墨去干一种油墨的活，是浪费。',
        '所以黑色——K，来自关键版——独自承担起暗部和细节。',
        '印刷工人保留两种选择：一块阴影用黑色印在三色打底之上，叫做富黑，比单用黑墨更深沉；而灰成分替代会逐个区域地决定，一个灰色有多少由三色拼出、多少换成黑墨——底色去除和底色增添则把同一个旋钮反向转动。',
        '而 K 版是一个印刷上的答案，不是一条颜色定律：摄影工艺的染料要透明得多，它们根本不需要 K 版。',
    ],
    [
        '这就引出了每个人把屏幕设计送去印刷时都会遇到的问题。',
        'RGB 和 CMYK 覆盖的疆域并不相同。',
        '每个模型都依赖于设备——它的数值意味着一块屏幕发出的光，或一台印刷机落下的墨——所以两者之间没有换算公式。',
        '转换是一场谈判，由色彩管理软件通过 ICC 配置文件来执行：对源设备和目标印刷机的测量描述，再加上为那些无法成行的颜色选定的策略。',
        '因为有些颜色确实去不了。',
        '一个饱和的屏幕绿或一种电光蓝，可能在纸上根本没有对应的油墨颜色；转换只能把它裁剪掉，或者滑动到最近的可印邻居那里。',
        '这个行业甚至会发布四种油墨的共享定义，让一家作坊的分色能与另一家的相匹配。',
        '需要更多颜色的印刷工人会对模型本身动点手脚——扩展色域系统在四色之外再加上橙色和绿色油墨，把疆域撑得更宽。',
        '印刷机很早就学到了这一课，屏幕后来也学到了：一个你能叫出名字的颜色，不一定是一个你能做出来的颜色。',
    ],
]

PA = [
    [
        'ਇਸ ਹਿੱਸੇ ਦੇ ਪਹਿਲੇ ਐਪੀਸੋਡ ਨੇ ਤੁਹਾਨੂੰ ਪੇਂਟ ਨੂੰ ਇੱਕ ਫਿਲਟਰ ਵਜੋਂ ਦਿੱਤਾ: ਇੱਕ ਪਰਤ ਜੋ ਰੌਸ਼ਨੀ ਲੈ ਜਾਂਦੀ ਹੈ।',
        'ਛਪਾਈ ਉਹੀ ਵਿਚਾਰ ਹੈ, ਉਦਯੋਗਿਕ ਰੂਪ ਵਿੱਚ।',
        'CMYK ਘਟਾਊ ਮਾਡਲ ਦਾ ਉਤਪਾਦਨ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਬਦਲਿਆ ਰੂਪ ਹੈ — ਚਾਰ ਸਿਆਹੀਆਂ, ਸਿਆਨ, ਮੈਜੈਂਟਾ, ਪੀਲੀ ਅਤੇ ਕਾਲੀ, ਚਿੱਟੇ ਕਾਗਜ਼ ਉੱਤੇ ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਪਾਸ ਲਾਈਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਹਰ ਪਾਸ ਸਿਰਫ਼ ਉੱਥੇ ਛਾਪਦਾ ਹੈ ਜਿੱਥੇ ਉਸ ਦਾ ਰੰਗ ਬਣਦਾ ਹੈ।',
        'ਕਾਗਜ਼ ਅੱਧਾ ਕੰਮ ਕਰਦਾ ਹੈ: ਚਿੱਟਾ ਕੋਈ ਸਿਆਹੀ ਨਹੀਂ ਹੈ, ਇਹ ਸ਼ੁਰੂਆਤੀ ਰੌਸ਼ਨੀ ਹੈ, ਅਤੇ ਸ਼ੀਟ ਉੱਤੇ ਹਰ ਸਿਆਹੀ ਉਸ ਦਾ ਇੱਕ ਹਿੱਸਾ ਹਟਾਉਣ ਲਈ ਹੈ।',
        'ਇਹ ਪ੍ਰਕਿਰਿਆ ਇਸ ਸੰਖੇਪ ਨਾਂ ਤੋਂ ਪੁਰਾਣੀ ਹੈ।',
        'ਚਾਰ-ਰੰਗਾਂ ਵਾਲੀ ਛਪਾਈ ਅਠਾਰਾਂ ਸੌ ਨੱਬੇ ਦੇ ਦਹਾਕੇ ਵਿੱਚ ਅਖਬਾਰਾਂ ਦੇ ਚਿੱਤਰਾਂ ਅਤੇ ਕਾਮਿਕ ਸਟ੍ਰਿਪਾਂ ਵਿੱਚ ਚੱਲ ਰਹੀ ਸੀ, ਅਤੇ ਇਹ ਪ੍ਰਬੰਧ ਉਦੋਂ ਤੋਂ ਮੁਸ਼ਕਿਲ ਨਾਲ ਬਦਲਿਆ ਹੈ: ਤਸਵੀਰ ਨੂੰ ਚਾਰ ਇੱਕ-ਰੰਗੀਆਂ ਤਸਵੀਰਾਂ ਵਿੱਚ ਵੰਡੋ, ਉਹਨਾਂ ਨੂੰ ਰਜਿਸਟਰ ਵਿੱਚ ਛਾਪੋ, ਅਤੇ ਪਾਠਕ ਦੀ ਅੱਖ ਨੂੰ ਪੂਰੀ ਤਸਵੀਰ ਮੁੜ ਜੋੜਨ ਦਿਓ।',
        'ਇਸ ਐਪੀਸੋਡ ਵਿੱਚ ਬਾਕੀ ਸਭ ਕੁਝ ਉਹ ਹੈ ਜੋ ਇਸ ਪ੍ਰਕਿਰਿਆ ਨੂੰ ਇੱਕ ਸਦੀ ਚਲਾਉਣ ਨੇ ਛਾਪਣ ਵਾਲਿਆਂ ਨੂੰ ਸਿਖਾਇਆ।',
    ],
    [
        'ਇੱਕ ਪ੍ਰੈੱਸ ਥੋੜ੍ਹੀ ਜਿਹੀ ਸਿਆਹੀ ਨਹੀਂ ਲਾ ਸਕਦੀ।',
        'ਕਿਸੇ ਦਿੱਤੇ ਥਾਂ ਉੱਤੇ ਇਹ ਇੱਕ ਬਿੰਦੀ ਛਾਪਦੀ ਹੈ, ਜਾਂ ਕੁਝ ਨਹੀਂ ਛਾਪਦੀ — ਸਿਆਹੀ ਆਪ ਸਿਰਫ਼ ਪੂਰੀ ਤਾਕਤ ਵਿੱਚ ਆਉਂਦੀ ਹੈ।',
        'ਤਾਂ ਪੂਰੀ ਤਾਕਤ ਵਾਲੀ ਸਿਆਹੀ ਹਲਕਾ ਗੁਲਾਬੀ ਕਿਵੇਂ ਬਣਾਉਂਦੀ ਹੈ?',
        'ਕਾਗਜ਼ ਨੂੰ ਘੱਟ ਢੱਕ ਕੇ।',
        'ਹਾਫ਼ਟੋਨਿੰਗ ਤਸਵੀਰ ਨੂੰ ਛੋਟੀਆਂ ਬਿੰਦੀਆਂ ਵਿੱਚ ਤੋੜਦੀ ਹੈ ਅਤੇ ਉਹਨਾਂ ਦਾ ਆਕਾਰ ਬਦਲਦੀ ਹੈ: ਚਿੱਟੇ ਕਾਗਜ਼ ਉੱਤੇ ਮੈਜੈਂਟਾ ਦੀ ਵੀਹ ਪ੍ਰਤੀਸ਼ਤ ਕਵਰੇਜ, ਕਿਸੇ ਵੀ ਆਮ ਦੂਰੀ ਤੋਂ, ਗੁਲਾਬੀ ਵਜੋਂ ਪੜ੍ਹੀ ਜਾਂਦੀ ਹੈ।',
        'ਇਸ ਤੋਂ ਬਿਨਾਂ, ਚਾਰ ਸਿਆਹੀਆਂ ਸਿਰਫ਼ ਮੁੱਠੀ ਭਰ ਚਪਟੇ ਰੰਗ ਬਣਾ ਸਕਦੀਆਂ ਸਨ — ਸਿਆਨ, ਮੈਜੈਂਟਾ, ਪੀਲਾ, ਉਹਨਾਂ ਦੇ ਜੋੜਿਆਂ ਦੇ ਓਵਰਲੈਪ ਲਾਲ, ਹਰਾ ਅਤੇ ਨੀਲਾ, ਚਿੱਟਾ, ਅਤੇ ਇੱਕ ਲਗਭਗ-ਕਾਲਾ।',
        'ਇਸ ਨਾਲ, ਬਿੰਦੀ ਦਾ ਆਕਾਰ ਹਰ ਸਿਆਹੀ ਲਈ ਇੱਕੋ ਸਮੇਂ ਇੱਕ ਨਿਰੰਤਰ ਡਾਇਲ ਬਣ ਜਾਂਦਾ ਹੈ।',
        'ਹੋਰ ਨੇੜੇ ਤੋਂ, ਵੱਡਦਰਸ਼ੀ ਹੇਠ, ਵੇਖੋ, ਅਤੇ ਭਰਮ ਰੋਜ਼ੈੱਟਾਂ ਵਿੱਚ ਘੁਲ ਜਾਂਦਾ ਹੈ: ਸਿਆਨ, ਮੈਜੈਂਟਾ, ਪੀਲੀਆਂ ਅਤੇ ਕਾਲੀਆਂ ਬਿੰਦੀਆਂ ਦੇ ਸਾਫ਼ ਨਮੂਨੇ, ਕੁਝ ਓਵਰਲੈਪ ਹੋ ਕੇ ਘਟਾਊ ਢੰਗ ਨਾਲ ਮਿਲਦੀਆਂ ਹਨ, ਕੁਝ ਨਾਲ-ਨਾਲ ਬੈਠੀਆਂ ਹਨ ਤਾਂ ਜੋ ਉਹਨਾਂ ਦੀ ਪਰਤਦੀ ਰੌਸ਼ਨੀ ਅੱਖ ਵਿੱਚ ਰਲ ਜਾਵੇ।',
        'ਇੱਕ ਛਪੀ ਹੋਈ ਫੋਟੋ ਇੱਕੋ ਸਮੇਂ ਦੋਵੇਂ ਕਿਸਮਾਂ ਦਾ ਮਿਸ਼ਰਣ ਹੈ, ਬਿੰਦੀਆਂ ਵਿੱਚ ਛਪੀ ਅਤੇ ਤੁਹਾਡੇ ਦ੍ਰਿਸ਼ਟੀ ਤੰਤਰ ਦੁਆਰਾ ਮੁਕੰਮਲ ਕੀਤੀ।',
    ],
    [
        'ਸਿਧਾਂਤ ਵਿੱਚ, ਸਿਆਨ, ਮੈਜੈਂਟਾ ਅਤੇ ਪੀਲੇ ਨੂੰ ਇਕੱਠੇ ਕਾਲੇ ਤੱਕ ਪਹੁੰਚਣਾ ਚਾਹੀਦਾ ਹੈ।',
        'ਛਾਪਾਖਾਨੇ ਵਿੱਚ ਉਹ ਇੱਕ ਮੈਲੇ ਭੂਰੇ ਤੱਕ ਪਹੁੰਚਦੇ ਹਨ — ਅਸਲੀ ਸਿਆਹੀਆਂ ਅਧੂਰੇ ਫਿਲਟਰ ਹਨ, ਉਹ ਰੌਸ਼ਨੀ ਲੀਕ ਕਰਦੀਆਂ ਹਨ ਜੋ ਉਹਨਾਂ ਨੂੰ ਸੋਖਣੀ ਚਾਹੀਦੀ ਸੀ।',
        'ਪ੍ਰੈੱਸ ਤਿੰਨ ਹੋਰ ਦੋਸ਼ ਜੋੜਦੀ ਹੈ: ਤਿੰਨ ਸਿਆਹੀਆਂ ਗਿੱਲੇ ਉੱਤੇ ਗਿੱਲੀਆਂ ਢੇਰ ਹੋ ਕੇ ਕਾਗਜ਼ ਨੂੰ ਭਿਓਂ ਦਿੰਦੀਆਂ ਹਨ ਅਤੇ ਸੁੱਕਣਾ ਹੌਲੀ ਕਰਦੀਆਂ ਹਨ; ਬਾਰੀਕ ਪਾਠ ਉਸੇ ਪਲ ਧੁੰਦਲਾ ਹੋ ਜਾਂਦਾ ਹੈ ਜਦੋਂ ਪਾਸ ਰਜਿਸਟਰ ਤੋਂ ਖਿਸਕ ਜਾਣ; ਅਤੇ ਇੱਕ ਸਿਆਹੀ ਦੇ ਕੰਮ ਲਈ ਤਿੰਨ ਰੰਗਦਾਰ ਸਿਆਹੀਆਂ ਫ਼ਜ਼ੂਲ ਖਰਚੀ ਹੈ।',
        'ਇਸ ਲਈ ਕਾਲਾ — K, ਕੀ ਪਲੇਟ ਤੋਂ — ਹਨੇਰੇ ਅਤੇ ਵੇਰਵੇ ਨੂੰ ਇਕੱਲਾ ਚੁੱਕਦਾ ਹੈ।',
        'ਛਾਪਣ ਵਾਲੇ ਦੋਵੇਂ ਵਿਕਲਪ ਰੱਖਦੇ ਹਨ: ਤਿੰਨ ਰੰਗਾਂ ਦੇ ਬਿਸਤਰੇ ਉੱਤੇ ਕਾਲੇ ਨਾਲ ਛਪਿਆ ਪਰਛਾਵਾਂ, ਜਿਸ ਨੂੰ ਰਿਚ ਬਲੈਕ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਕਾਲੀ ਸਿਆਹੀ ਇਕੱਲੀ ਨਾਲੋਂ ਡੂੰਘਾ ਜਾਂਦਾ ਹੈ, ਜਦੋਂ ਕਿ ਗ੍ਰੇ ਕੰਪੋਨੈਂਟ ਰਿਪਲੇਸਮੈਂਟ ਖੇਤਰ-ਦਰ-ਖੇਤਰ ਫ਼ੈਸਲਾ ਕਰਦੀ ਹੈ ਕਿ ਇੱਕ ਸਲੇਟੀ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਤਿੰਨ ਰੰਗ ਬਣਾਉਣ ਅਤੇ ਕਿੰਨਾ ਕਾਲੇ ਨਾਲ ਬਦਲਿਆ ਜਾਵੇ — ਅਤੇ ਅੰਡਰ ਕਲਰ ਰਿਮੂਵਲ ਅਤੇ ਅੰਡਰ ਕਲਰ ਐਡੀਸ਼ਨ ਉਸੇ ਡਾਇਲ ਨੂੰ ਉਲਟਾ ਘੁਮਾਉਂਦੇ ਹਨ।',
        'ਅਤੇ K ਪਲੇਟ ਛਪਾਈ ਦਾ ਜਵਾਬ ਹੈ, ਰੰਗ ਦਾ ਕਾਨੂੰਨ ਨਹੀਂ: ਫੋਟੋਗ੍ਰਾਫਿਕ ਪ੍ਰਕਿਰਿਆਵਾਂ, ਜਿਨ੍ਹਾਂ ਦੇ ਰੰਗ ਬਹੁਤ ਜ਼ਿਆਦਾ ਪਾਰਦਰਸ਼ੀ ਹਨ, ਇਸ ਤੋਂ ਬਿਨਾਂ ਚਲਾ ਲੈਂਦੀਆਂ ਹਨ।',
    ],
    [
        'ਜੋ ਉਹ ਸਮੱਸਿਆ ਖੜ੍ਹੀ ਕਰਦਾ ਹੈ ਜੋ ਹਰ ਕੋਈ ਉਦੋਂ ਮਿਲਦਾ ਹੈ ਜਦੋਂ ਸਕ੍ਰੀਨ ਡਿਜ਼ਾਈਨ ਪ੍ਰੈੱਸ ਵੱਲ ਜਾਂਦਾ ਹੈ।',
        'RGB ਅਤੇ CMYK ਇੱਕੋ ਇਲਾਕੇ ਨੂੰ ਨਹੀਂ ਢੱਕਦੇ।',
        'ਹਰ ਮਾਡਲ ਯੰਤਰ-ਨਿਰਭਰ ਹੈ — ਇਸ ਦੇ ਅੰਕੜੇ ਉਹ ਮਤਲਬ ਰੱਖਦੇ ਹਨ ਜੋ ਇੱਕ ਸਕ੍ਰੀਨ ਛੱਡਦੀ ਹੈ ਜਾਂ ਇੱਕ ਪ੍ਰੈੱਸ ਲਾਉਂਦੀ ਹੈ — ਇਸ ਲਈ ਉਹਨਾਂ ਵਿਚਕਾਰ ਬਦਲਣ ਦਾ ਕੋਈ ਫਾਰਮੂਲਾ ਨਹੀਂ ਹੈ।',
        'ਇੱਕ ਰੂਪਾਂਤਰਣ ਇੱਕ ਗੱਲਬਾਤ ਹੈ, ਜੋ ਰੰਗ ਪ੍ਰਬੰਧਨ ਸਾਫਟਵੇਅਰ ਦੁਆਰਾ ICC ਪ੍ਰੋਫਾਈਲਾਂ ਰਾਹੀਂ ਚਲਾਈ ਜਾਂਦੀ ਹੈ: ਸਰੋਤ ਯੰਤਰ ਅਤੇ ਮੰਜ਼ਿਲ ਪ੍ਰੈੱਸ ਦੇ ਮਾਪੇ ਹੋਏ ਵੇਰਵੇ, ਅਤੇ ਉਹਨਾਂ ਰੰਗਾਂ ਲਈ ਇੱਕ ਚੁਣੀ ਹੋਈ ਰਣਨੀਤੀ ਜੋ ਸਫ਼ਰ ਨਹੀਂ ਕਰ ਸਕਦੇ।',
        'ਕਿਉਂਕਿ ਕੁਝ ਨਹੀਂ ਕਰ ਸਕਦੇ।',
        'ਇੱਕ ਸੰਤ੍ਰਿਪਤ ਸਕ੍ਰੀਨ ਹਰਾ ਜਾਂ ਇੱਕ ਬਿਜਲੀ ਨੀਲਾ ਸ਼ਾਇਦ ਕਾਗਜ਼ ਉੱਤੇ ਸਿਆਹੀ ਵਿੱਚ ਕੋਈ ਬਰਾਬਰ ਦਾ ਰੰਗ ਹੀ ਨਾ ਰੱਖਦਾ ਹੋਵੇ; ਰੂਪਾਂਤਰਣ ਨੂੰ ਇਸ ਨੂੰ ਕੱਟਣਾ ਜਾਂ ਸਭ ਤੋਂ ਨੇੜਲੇ ਛਪਣਯੋਗ ਗੁਆਂਢੀ ਵੱਲ ਖਿਸਕਾਉਣਾ ਪੈਂਦਾ ਹੈ।',
        'ਉਦਯੋਗ ਆਪਣੀਆਂ ਚਾਰ ਸਿਆਹੀਆਂ ਦੀਆਂ ਸਾਂਝੀਆਂ ਪਰਿਭਾਸ਼ਾਵਾਂ ਵੀ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਦਾ ਹੈ, ਤਾਂ ਜੋ ਇੱਕ ਦੁਕਾਨ ਦਾ ਵਿਛੋੜਾ ਦੂਜੀ ਦਾ ਮੇਲ ਬਣ ਸਕੇ।',
        'ਜਿਨ੍ਹਾਂ ਛਾਪਣ ਵਾਲਿਆਂ ਨੂੰ ਹੋਰ ਰੰਗਾਂ ਦੀ ਲੋੜ ਹੈ ਉਹ ਮਾਡਲ ਨਾਲ ਹੀ ਧੋਖਾ ਕਰਦੇ ਹਨ — ਵਿਸਤ੍ਰਿਤ-ਗੈਮਟ ਪ੍ਰਣਾਲੀਆਂ ਸੰਤਰੀ ਅਤੇ ਹਰੀ ਸਿਆਹੀਆਂ ਜੋੜਦੀਆਂ ਹਨ, ਇਲਾਕਾ ਚੌੜਾ ਕਰਦੀਆਂ ਹਨ।',
        'ਪ੍ਰੈੱਸ ਨੇ ਇਹ ਸਬਕ ਜਲਦੀ ਸਿੱਖਿਆ, ਅਤੇ ਸਕ੍ਰੀਨਾਂ ਨੇ ਬਾਅਦ ਵਿੱਚ: ਇੱਕ ਰੰਗ ਜਿਸ ਦਾ ਤੁਸੀਂ ਨਾਂ ਲੈ ਸਕਦੇ ਹੋ, ਹਮੇਸ਼ਾ ਉਹ ਰੰਗ ਨਹੀਂ ਹੁੰਦਾ ਜੋ ਤੁਸੀਂ ਬਣਾ ਸਕਦੇ ਹੋ।',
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
        with open(os.path.join(SUBS, f"cmyk.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "cmyk.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Four Inks on White Paper',
              2: 'Dots, Not Washes',
              3: 'Why Black Gets Its Own Plate',
              4: 'The Conversion That Loses Colors'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is CMYK? ({NAMES[lang]})",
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
