"""Subtitles for the episode — What is Additive Blending?

Created Dec 21, 2026, with the episode; tables for
Beats 2-4 and Beat 1 sentence 2 replaced Dec 23, 2026
for the Additive Blending refocus (Ep26). Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian,
Brazilian Portuguese, European Portuguese, Chinese and
Punjabi (one label per language, Portuguese split as the
sole exception — the series pattern). Translations are
machine drafts (see the script.<lang>.md headers).

Timing model (identical to the neighbours): segment
durations are computed ANALYTICALLY from the fitted
Umbrella takes plus TAIL_PAD — exactly the way
build_umbrella derives them. Sentence windows come from
panels.sentence_windows (ASR word onsets). English chunks
are timed by the measured onset of the first word of each
chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages
split each sentence window by word share (character share
for Chinese).

Outputs: subtitles/additive-blend-modes.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella
shifts them by the intro-card duration when embedding)
plus subtitles/additive-blend-modes.en.studio.srt (English, pre-shifted
by the card, for YouTube Studio upload), and the translated
script files script.<lang>.md.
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
        "Porter-Duff a décidé où la peinture d'un calque survit — quelles parties du pixel elle couvre.",
        "Cet épisode parle de ce qui se passe quand deux couleurs se rencontrent dans ce pixel et que la réponse est une somme.",
        "La famille de Porter-Duff avait un membre qui ne divisait jamais rien : plus.",
        "Plus additionne les deux pixels ensemble — couleur à couleur — et le résultat est plus lumineux que chacun des deux.",
        "Cela ressemble à un tour de comptabilité jusqu'à ce qu'on se rappelle ce que les nombres sont.",
        "Dans un pipeline linéaire, la valeur d'un pixel est de la lumière, et la lumière — comme cette série l'a établi dès l'épisode du modèle de couleur — s'additionne, tout simplement.",
        "Deux lampes visant un même mur ne se relaient pas ; le mur reçoit les deux.",
        "Plus est l'opérateur de composition qui dit la vérité sur la lumière, et dans les éditeurs d'images il survit sous un nom plus simple : éclaircissement linéaire, qui n'est que la somme des deux calques.",
        "Son caractère découle de l'arithmétique.",
        "Ajouter du noir ne change rien — le noir n'est aucune lumière du tout.",
        "Ajouter quoi que ce soit d'assez lumineux écrête au blanc et y reste, parce que dans un fichier huit bits la somme n'a nulle part ailleurs où aller.",
        "Mais lancez plus dans les tampons en demi-flottant des épisodes HDR et les sommes ont de la marge : elles s'empilent au-delà de un, intactes, et attendent que le mappage tonal décide ce que blanc signifie finalement.",
        "C'est pourquoi la fusion additive est la langue maternelle de la lueur : le feu, les étincelles, la foudre, et l'éclat que les épisodes HDR n'ont cessé de nommer sont tous plus, appliqué encore et encore.",
    ],
    [
        "L'addition n'est pas un truc de graphisme.",
        "C'est ce que la lumière fait.",
        "Là où deux faisceaux se croisent, le mur reçoit la somme des deux — photon pour photon.",
        "Les physiciens appellent cela la superposition.",
        "C'est pourquoi plus possède la propriété qu'aucun opérateur de la famille de Porter-Duff ne pouvait offrir : il commute.",
        "Échangez les deux calques et la somme est la somme.",
        "Il n'y a ni avant ni arrière, aucun ordre à respecter — l'algorithme du peintre n'a tout simplement rien à décider ici.",
        "Over dépense l'arrière-plan : tout ce que le calque de devant couvre, le calque de derrière le perd.",
        "Plus ne dépense rien.",
        "Chaque calque contribue toute sa lumière, et une pile d'additions peut être construite dans n'importe quel ordre, en n'importe quel nombre de passes, et arriver à la même image.",
    ],
    [
        "Une fois qu'on connaît son nom, plus est partout où la lumière est imitée.",
        "Le feu d'un moteur de jeu est plus : chaque particule ajoute sa couleur à ce qui est déjà dans le tampon, si bien qu'une centaine d'étincelles faibles construisent une seule flamme brillante, et l'arrière-plan transparaît encore à travers la somme.",
        "Les faisceaux de lumière, la lueur des moteurs, le halo autour d'un réverbère — l'addition, accumulée en flottant, s'empilant au-delà du blanc jusqu'à ce que le mappage tonal décide ce que blanc signifie.",
        "La photographie fonctionne aussi avec : empilez les expositions d'une nuit dans un seul tampon et les traînées d'étoiles s'écrivent toutes seules, image ajoutée à image, rien que des sommes.",
        "Et dans un vrai pipeline, il prend la forme que l'épisode précédent a construite.",
        "Un pixel prémultiplié est déjà sa propre contribution — la couleur mise à l'échelle par sa couverture — alors plus n'a besoin ni de pondération ni d'ordre : devant plus derrière, couleur et couverture ensemble, exactement comme stockés.",
    ],
    [
        "Plus est le seul membre de l'étagère qui soit de la physique.",
        "Les autres sont des conventions — de petites fonctions de deux nombres, chacune avec sa propre carrière : produit, qui ne peut qu'assombrir ; superposition, son miroir éclaircissant ; la famille des contrastes qui plie le milieu de la plage.",
        "Cette série leur donne de la place ailleurs : un atlas à la fin prend les modes de fusion un à la fois.",
        "Ce que cet épisode garde, c'est celui que la lumière elle-même utilise.",
        "Un avertissement voyage avec lui.",
        "Plus est défini sur les nombres dans le fichier, et dans un éditeur huit bits ces nombres sont encodés — compressés en gamma, pas de la lumière.",
        "Additionnez des valeurs encodées et la somme est facile à calculer et discrètement fausse, fausse dans la même direction que chaque mélange en espace gamma.",
        "Ce que cela coûte — et à quoi ressemble l'alternative linéaire — est le dernier épisode de cette section.",
    ],
]

ES = [
    [
        "Porter-Duff decidió dónde sobrevive la pintura de una capa: qué partes del píxel cubre.",
        "Este episodio trata de lo que sucede cuando dos colores se encuentran en ese píxel y la respuesta es una suma.",
        "La familia de Porter-Duff tenía un miembro que nunca dividía nada: plus.",
        "Plus suma los dos píxeles entre sí —color con color— y el resultado es más brillante que cualquiera de los dos.",
        "Suena como un truco contable hasta que recuerdas lo que son los números.",
        "En una tubería lineal, el valor de un píxel es luz, y la luz —como esta serie estableció en el episodio del modelo de color— simplemente se suma.",
        "Dos lámparas apuntadas a una misma pared no se turnan; la pared recibe ambas.",
        "Plus es el operador de composición que dice la verdad sobre la luz, y en los editores de imagen sobrevive con un nombre más sencillo: aclarado lineal, que es simplemente la suma de las dos capas.",
        "Su carácter se sigue de la aritmética.",
        "Sumar negro no cambia nada: el negro no es luz en absoluto.",
        "Sumar cualquier cosa lo bastante brillante recorta a blanco y se queda ahí, porque en un archivo de ocho bits la suma no tiene otro lugar adonde ir.",
        "Pero ejecuta plus en los búferes de media precisión flotante de los episodios HDR y las sumas tienen margen: se apilan más allá del uno, intactas, y esperan a que el mapeo tonal decida qué significa finalmente el blanco.",
        "Por eso la mezcla aditiva es la lengua nativa del resplandor: el fuego, las chispas, el rayo y el brillo que los episodios HDR no dejaban de nombrar son todos plus, aplicado una y otra vez.",
    ],
    [
        "La suma no es un truco de gráficos.",
        "Es lo que hace la luz.",
        "Donde dos haces se cruzan, la pared recibe la suma de ambos, fotón a fotón.",
        "Los físicos lo llaman superposición.",
        "Por eso plus posee la propiedad que ningún operador de la familia de Porter-Duff podía ofrecer: conmuta.",
        "Intercambia las dos capas y la suma es la suma.",
        "No hay frente ni fondo, ningún orden que acertar: el algoritmo del pintor simplemente no tiene nada que decidir aquí.",
        "Over gasta el fondo: todo lo que la capa frontal cubre, la capa trasera lo pierde.",
        "Plus no gasta nada.",
        "Cada capa aporta toda su luz, y una pila de sumas puede construirse en cualquier orden, en cualquier número de pasadas, y llegar a la misma imagen.",
    ],
    [
        "Una vez que conoces su nombre, plus está en todas partes donde se finge la luz.",
        "El fuego de un motor de juego es plus: cada partícula suma su color a lo que ya está en el búfer, de modo que cien chispas tenues construyen una sola llama brillante, y el fondo aún se ve a través de la suma.",
        "Los haces de luz, el resplandor de un motor, el halo alrededor de una farola: suma, acumulada en flotante, apilándose más allá del blanco hasta que el mapeo tonal decide qué significa blanco.",
        "La fotografía también funciona con ella: apila las exposiciones de una noche en un solo búfer y las estelas de estrellas se escriben solas, fotograma sumado a fotograma, nada más que sumas.",
        "Y en una canalización real adopta la forma que construyó el episodio anterior.",
        "Un píxel premultiplicado ya es su propia contribución — color escalado por su cobertura — así que plus no necesita ponderación ni orden: frente más fondo, color y cobertura juntos, exactamente como están almacenados.",
    ],
    [
        "Plus es el único miembro de la estantería que es física.",
        "Los demás son convenciones: pequeñas funciones de dos números, cada una con su propia carrera: multiplicar, que solo puede oscurecer; pantalla, su espejo que aclara; la familia del contraste que dobla el centro del rango.",
        "Esta serie les da espacio en otro lugar: un atlas al final toma los modos de fusión uno a la vez.",
        "Lo que este episodio conserva es el que usa la propia luz.",
        "Una advertencia viaja con él.",
        "Plus está definido sobre los números del archivo, y en un editor de ocho bits esos números están codificados: comprimidos en gamma, no luz.",
        "Suma valores codificados y la suma es fácil de calcular y discretamente errónea, errónea en la misma dirección que cada mezcla en espacio gamma.",
        "Lo que eso cuesta — y cómo se ve la alternativa lineal — es el último episodio de esta sección.",
    ],
]

IT = [
    [
        "Porter-Duff ha deciso dove la pittura di un livello sopravvive — quali parti del pixel copre.",
        "Questo episodio parla di ciò che accade quando due colori si incontrano in quel pixel e la risposta è una somma.",
        "La famiglia di Porter-Duff aveva un membro che non divideva mai niente: plus.",
        "Plus somma i due pixel insieme — colore a colore — e il risultato è più luminoso di entrambi.",
        "Sembra un trucco contabile finché non ricordate che cosa sono i numeri.",
        "In una pipeline lineare il valore di un pixel è luce, e la luce — come questa serie ha stabilito fin dall'episodio sul modello di colore — semplicemente si somma.",
        "Due lampade puntate su un solo muro non si alternano; il muro le riceve entrambe.",
        "Plus è l'operatore di composizione che dice la verità sulla luce, e negli editor di immagini sopravvive con un nome più semplice: schiarita lineare, che è solo la somma dei due livelli.",
        "Il suo carattere segue dall'aritmetica.",
        "Aggiungere nero non cambia nulla — il nero non è affatto luce.",
        "Aggiungere qualsiasi cosa abbastanza luminosa taglia al bianco e ci resta, perché in un file a otto bit la somma non ha nessun altro posto dove andare.",
        "Ma eseguite plus nei buffer in mezza precisione degli episodi HDR e le somme hanno margine: si accumulano oltre l'uno, intatte, e aspettano che la mappatura tonale decida che cosa significa infine il bianco.",
        "Ecco perché la fusione additiva è la lingua madre del bagliore: fuoco, scintille, fulmini, e la fioritura che gli episodi HDR continuavano a nominare sono tutti plus, applicato ancora e ancora.",
    ],
    [
        "L'addizione non è un trucco da grafica.",
        "È ciò che fa la luce.",
        "Dove due fasci si incrociano, il muro riceve la somma di entrambi — fotone per fotone.",
        "I fisici la chiamano sovrapposizione.",
        "Ecco perché plus possiede la proprietà che nessun operatore della famiglia di Porter-Duff poteva offrire: commuta.",
        "Scambia i due livelli e la somma è la somma.",
        "Non c'è un davanti e un dietro, nessun ordine da azzeccare — l'algoritmo del pittore qui non ha semplicemente nulla da decidere.",
        "Over spende lo sfondo: tutto ciò che il livello frontale copre, il livello posteriore lo perde.",
        "Plus non spende nulla.",
        "Ogni livello contribuisce con tutta la sua luce, e una pila di addizioni può essere costruita in qualsiasi ordine, in qualsiasi numero di passaggi, e arrivare alla stessa immagine.",
    ],
    [
        "Una volta che ne conosci il nome, plus è ovunque la luce venga imitata.",
        "Il fuoco di un motore di gioco è plus: ogni particella aggiunge il suo colore a ciò che è già nel buffer, così un centinaio di scintille fioche costruiscono una sola fiamma luminosa, e lo sfondo traspare ancora attraverso la somma.",
        "Fasci di luce, bagliore dei motori, l'alone intorno a un lampione — addizione, accumulata in virgola mobile, che si accumula oltre il bianco finché la mappatura tonale decide cosa significa bianco.",
        "Anche la fotografia funziona così: impila le esposizioni di una notte in un unico buffer e le scie stellari si scrivono da sole, fotogramma aggiunto a fotogramma, nient'altro che somme.",
        "E in una vera pipeline indossa la forma che l'episodio precedente ha costruito.",
        "Un pixel premoltiplicato è già il proprio contributo — colore scalato dalla sua copertura — quindi plus non ha bisogno di pesi né di ordine: fronte più retro, colore e copertura insieme, esattamente come memorizzati.",
    ],
    [
        "Plus è l'unico membro dello scaffale che è fisica.",
        "Gli altri sono convenzioni — piccole funzioni di due numeri, ciascuna con la propria carriera: moltiplica, che può solo scurire; scolora, il suo specchio che schiarisce; la famiglia del contrasto che piega il centro dell'intervallo.",
        "Questa serie dà loro spazio altrove: un atlante alla fine prende i metodi di fusione uno alla volta.",
        "Ciò che questo episodio conserva è quello che la luce stessa usa.",
        "Un avvertimento viaggia con lui.",
        "Plus è definito sui numeri nel file, e in un editor a otto bit quei numeri sono codificati — compressi in gamma, non luce.",
        "Somma valori codificati e la somma è facile da calcolare e discretamente sbagliata, sbagliata nella stessa direzione di ogni fusione in spazio gamma.",
        "Quanto costa — e come appare l'alternativa lineare — è l'ultimo episodio di questa sezione.",
    ],
]

PT_BR = [
    [
        "Porter e Duff decidiram onde a tinta de uma camada sobrevive — quais partes do pixel ela cobre.",
        "Este episódio é sobre o que acontece quando duas cores se encontram nesse pixel e a resposta é uma soma.",
        "A família de Porter e Duff tinha um membro que nunca dividia nada: plus.",
        "Plus soma os dois pixels juntos — cor com cor — e o resultado é mais brilhante do que qualquer um dos dois.",
        "Parece um truque de contabilidade até você lembrar o que os números são.",
        "Em um pipeline linear, o valor de um pixel é luz, e a luz — como esta série estabeleceu lá no episódio do modelo de cor — simplesmente se soma.",
        "Duas lâmpadas apontadas para uma mesma parede não se revezam; a parede recebe as duas.",
        "Plus é o operador de composição que conta a verdade sobre a luz, e nos editores de imagem ele sobrevive com um nome mais simples: subexposição linear, que é apenas a soma das duas camadas.",
        "Seu caráter decorre da aritmética.",
        "Somar preto não muda nada — preto não é luz nenhuma.",
        "Somar qualquer coisa brilhante o bastante corta para o branco e fica lá, porque em um arquivo de oito bits a soma não tem outro lugar para ir.",
        "Mas rode plus nos buffers de meia precisão dos episódios HDR e as somas têm folga: elas se empilham além do um, intactas, e esperam o mapeamento de tom decidir o que branco finalmente significa.",
        "É por isso que a mistura aditiva é a língua nativa do brilho: fogo, faíscas, relâmpago e o florescimento que os episódios HDR viviam nomeando são todos plus, aplicado de novo e de novo.",
    ],
    [
        "A adição não é um truque de computação gráfica.",
        "É o que a luz faz.",
        "Onde dois feixes se cruzam, a parede recebe a soma dos dois — fóton por fóton.",
        "Os físicos chamam isso de superposição.",
        "É por isso que o plus possui a propriedade que nenhum operador da família de Porter-Duff podia oferecer: ele comuta.",
        "Troque as duas camadas e a soma é a soma.",
        "Não há frente nem fundo, nenhuma ordem para acertar — o algoritmo do pintor simplesmente não tem nada para decidir aqui.",
        "O over gasta o fundo: tudo o que a camada da frente cobre, a camada de trás perde.",
        "O plus não gasta nada.",
        "Cada camada contribui com toda a sua luz, e uma pilha de adições pode ser construída em qualquer ordem, em qualquer número de passagens, e chegar à mesma imagem.",
    ],
    [
        "Depois que você conhece o nome dele, o plus está em todo lugar onde a luz é fingida.",
        "O fogo de uma engine de jogo é plus: cada partícula adiciona sua cor ao que já está no buffer, de modo que cem faíscas fracas constroem uma única chama brilhante, e o fundo ainda aparece através da soma.",
        "Feixes de luz, o brilho de um motor, o halo ao redor de um poste de luz — adição, acumulada em ponto flutuante, empilhando-se além do branco até que o mapeamento de tons decida o que branco significa.",
        "A fotografia também funciona com ela: empilhe as exposições de uma noite em um único buffer e os rastros de estrelas se escrevem sozinhos, quadro somado a quadro, nada além de somas.",
        "E em um pipeline real ele veste a forma que o episódio anterior construiu.",
        "Um pixel pré-multiplicado já é sua própria contribuição — cor escalada pela sua cobertura — então o plus não precisa de ponderação nem de ordem: frente mais fundo, cor e cobertura juntos, exatamente como armazenados.",
    ],
    [
        "O plus é o único membro da prateleira que é física.",
        "Os demais são convenções — pequenas funções de dois números, cada uma com sua própria carreira: multiplicação, que só pode escurecer; tela, seu espelho que clareia; a família do contraste que dobra o meio da faixa.",
        "Esta série dá espaço a eles em outro lugar: um atlas no final aborda os modos de mesclagem um de cada vez.",
        "O que este episódio mantém é aquele que a própria luz usa.",
        "Um aviso viaja com ele.",
        "O plus é definido sobre os números no arquivo, e em um editor de oito bits esses números são codificados — comprimidos em gama, não luz.",
        "Some valores codificados e a soma é fácil de calcular e silenciosamente errada, errada na mesma direção de cada mesclagem em espaço gama.",
        "O que isso custa — e como é a alternativa linear — é o último episódio desta seção.",
    ],
]

PT_PT = [
    [
        "Porter e Duff decidiram onde a tinta de uma camada sobrevive — que partes do pixel ela cobre.",
        "Este episódio é sobre o que acontece quando duas cores se encontram nesse pixel e a resposta é uma soma.",
        "A família de Porter e Duff tinha um membro que nunca dividia nada: plus.",
        "Plus soma os dois pixels em conjunto — cor com cor — e o resultado é mais brilhante do que qualquer um dos dois.",
        "Parece um truque de contabilidade até nos lembrarmos do que os números são.",
        "Num pipeline linear, o valor de um pixel é luz, e a luz — como esta série estabeleceu lá no episódio do modelo de cor — simplesmente se soma.",
        "Duas lâmpadas apontadas para uma mesma parede não se revezam; a parede recebe as duas.",
        "Plus é o operador de composição que conta a verdade sobre a luz, e nos editores de imagem sobrevive com um nome mais simples: subexposição linear, que é apenas a soma das duas camadas.",
        "O seu caráter decorre da aritmética.",
        "Somar preto não muda nada — preto não é luz nenhuma.",
        "Somar qualquer coisa suficientemente brilhante corta para o branco e fica lá, porque num ficheiro de oito bits a soma não tem outro sítio para onde ir.",
        "Mas corra plus nos buffers de meia precisão dos episódios HDR e as somas têm folga: empilham-se para além do um, intactas, e esperam que o mapeamento de tom decida o que branco significa afinal.",
        "É por isso que a mistura aditiva é a língua nativa do brilho: fogo, faíscas, relâmpago e o florescimento que os episódios HDR viviam a nomear são todos plus, aplicado outra e outra vez.",
    ],
    [
        "A adição não é um truque de gráficos.",
        "É o que a luz faz.",
        "Onde dois feixes se cruzam, a parede recebe a soma de ambos — fotão por fotão.",
        "Os físicos chamam-lhe sobreposição.",
        "É por isso que o plus possui a propriedade que nenhum operador da família de Porter-Duff podia oferecer: comuta.",
        "Troque as duas camadas e a soma é a soma.",
        "Não há frente nem fundo, nenhuma ordem para acertar — o algoritmo do pintor simplesmente não tem nada para decidir aqui.",
        "O over gasta o fundo: tudo o que a camada da frente cobre, a camada de trás perde.",
        "O plus não gasta nada.",
        "Cada camada contribui com toda a sua luz, e uma pilha de adições pode ser construída por qualquer ordem, em qualquer número de passagens, e chegar à mesma imagem.",
    ],
    [
        "Depois de conheceres o seu nome, o plus está em todo o lado onde a luz é fingida.",
        "O fogo de um motor de jogo é plus: cada partícula adiciona a sua cor ao que já está no buffer, de modo que cem faíscas fracas constroem uma única chama brilhante, e o fundo continua a ver-se através da soma.",
        "Feixes de luz, o brilho de um motor, o halo à volta de um candeeiro de rua — adição, acumulada em vírgula flutuante, empilhando-se para lá do branco até que o mapeamento de tons decida o que branco significa.",
        "A fotografia também funciona com ela: empilha as exposições de uma noite num único buffer e os rastos de estrelas escrevem-se sozinhos, fotograma somado a fotograma, nada mais do que somas.",
        "E numa pipeline real ele veste a forma que o episódio anterior construiu.",
        "Um pixel pré-multiplicado já é a sua própria contribuição — cor escalada pela sua cobertura — por isso o plus não precisa de ponderação nem de ordem: frente mais fundo, cor e cobertura juntos, exatamente como guardados.",
    ],
    [
        "O plus é o único membro da prateleira que é física.",
        "Os restantes são convenções — pequenas funções de dois números, cada uma com a sua própria carreira: multiplicação, que só pode escurecer; ecrã, o seu espelho que clareia; a família do contraste que dobra o meio da gama.",
        "Esta série dá-lhes espaço noutro lugar: um atlas no final aborda os modos de mistura um de cada vez.",
        "O que este episódio mantém é aquele que a própria luz usa.",
        "Um aviso viaja com ele.",
        "O plus está definido sobre os números no ficheiro, e num editor de oito bits esses números estão codificados — comprimidos em gama, não luz.",
        "Some valores codificados e a soma é fácil de calcular e silenciosamente errada, errada na mesma direção de cada mistura em espaço gama.",
        "O que isso custa — e como é a alternativa linear — é o último episódio desta secção.",
    ],
]

ZH = [
    [
        "波特-达夫决定了一层的颜料在哪里存活——它覆盖了这个像素的哪些部分。",
        "这一集讲的是当两种颜色在那个像素中相遇、而答案是一个总和时会发生什么。",
        "波特-达夫家族有一个从不做除法的成员：plus。",
        "Plus 把两个像素加在一起——颜色加颜色——结果比两者都更亮。",
        "这听起来像个记账把戏，直到你想起这些数字是什么。",
        "在一条线性管线里，一个像素的值就是光，而光——正如本系列在色彩模型那一集里确立的——就是简单地相加。",
        "两盏灯照向同一面墙，不会轮流来；墙两者都接收。",
        "Plus 是那个对光说真话的合成运算符，在图像编辑器里它以一个更朴素的名字存活：线性减淡，其实就是两层相加。",
        "它的性格来自这套算术。",
        "加上黑色什么都不改变——黑色根本就不是光。",
        "加上任何足够亮的东西都会削到白色并停在那里，因为在一个八位文件里，这个和没有别的地方可去。",
        "但把 plus 放进 HDR 各集的半精度浮点缓冲区里运行，这些和就有余量了：它们越过一堆积起来，完好无损，等着色调映射来决定白色最终意味着什么。",
        "这就是为什么加法混合是辉光的母语：火、火花、闪电，以及 HDR 各集不断提到的泛光，全都是 plus，一遍又一遍地施加。",
    ],
    [
        "加法不是图形学的把戏。",
        "它就是光所做的事情。",
        "两束光相交之处，墙面接收到的是两者的总和——一个光子也不差。",
        "物理学家称之为叠加原理。",
        "这就是为什么 plus 拥有 Porter-Duff 家族中任何算子都无法提供的性质：它满足交换律。",
        "交换两个图层，总和还是总和。",
        "没有前面也没有后面，没有需要排对的顺序——画家算法在这里根本无事可决定。",
        "Over 会消耗背景：前景图层覆盖的部分，背景图层就会失去。",
        "Plus 什么都不消耗。",
        "每个图层都贡献出它的全部光，一堆加法可以按任意顺序、任意次数的通道构建出来，并得到同一幅图像。",
    ],
    [
        "一旦你知道了它的名字，plus 在所有伪造光线的地方无处不在。",
        "游戏引擎的火焰就是 plus：每个粒子都把自己的颜色加到缓冲区里已有的内容上，于是上百个微弱的火花构建出一团明亮的火焰，而背景仍然透过总和显现出来。",
        "光束、引擎的辉光、路灯周围的光晕——加法，在浮点中累积，堆叠着越过白色，直到色调映射决定白色意味着什么。",
        "摄影也靠它运转：把一整夜的曝光堆叠到一个缓冲区里，星轨就会自己写出来，一帧加上一帧，除了总和别无其他。",
        "而在真正的管线中，它穿着上一集所构建的形式。",
        "预乘像素已经是它自己的贡献——颜色按其覆盖率缩放——所以 plus 不需要加权也不需要顺序：前面加后面，颜色和覆盖率一起，完全按照存储的样子。",
    ],
    [
        "Plus 是这个架子上唯一属于物理的成员。",
        "其余的都是约定——两个数字的小函数，每个都有自己的生涯：正片叠底，只能变暗；滤色，它那增亮的镜像；弯曲范围中部的对比度家族。",
        "本系列在别处给它们留了空间：结尾的一部图集会逐个讲解这些混合模式。",
        "这一集保留的，是光本身所使用的那一个。",
        "有一个警告随它同行。",
        "Plus 定义在文件中的数字之上，而在八位编辑器中，那些数字是编码过的——经过伽马压缩，不是光。",
        "把编码值相加，总和很容易计算，却悄悄地错了，错的方向与每一次伽马空间混合相同。",
        "这要付出什么代价——以及线性替代方案是什么样子——是本节的最后一集。",
    ],
]

PA = [
    [
        "ਪੋਰਟਰ-ਡਫ਼ ਨੇ ਫੈਸਲਾ ਕੀਤਾ ਕਿ ਇੱਕ ਪਰਤ ਦਾ ਰੰਗ ਕਿੱਥੇ ਬਚਦਾ ਹੈ — ਪਿਕਸਲ ਦੇ ਕਿਹੜੇ ਹਿੱਸੇ ਇਹ ਢੱਕਦਾ ਹੈ।",
        "ਇਹ ਐਪੀਸੋਡ ਇਸ ਬਾਰੇ ਹੈ ਕਿ ਜਦੋਂ ਦੋ ਰੰਗ ਉਸ ਪਿਕਸਲ ਵਿੱਚ ਮਿਲਦੇ ਹਨ ਅਤੇ ਜਵਾਬ ਇੱਕ ਜੋੜ ਹੁੰਦਾ ਹੈ ਤਾਂ ਕੀ ਹੁੰਦਾ ਹੈ।",
        "ਪੋਰਟਰ-ਡਫ਼ ਪਰਿਵਾਰ ਦਾ ਇੱਕ ਮੈਂਬਰ ਸੀ ਜੋ ਕਦੇ ਕੁਝ ਵੰਡਦਾ ਨਹੀਂ ਸੀ: plus।",
        "Plus ਦੋਵਾਂ ਪਿਕਸਲਾਂ ਨੂੰ ਇਕੱਠੇ ਜੋੜਦਾ ਹੈ — ਰੰਗ ਨਾਲ ਰੰਗ — ਅਤੇ ਨਤੀਜਾ ਦੋਵਾਂ ਨਾਲੋਂ ਚਮਕਦਾਰ ਹੁੰਦਾ ਹੈ।",
        "ਇਹ ਹਿਸਾਬ-ਕਿਤਾਬ ਦੀ ਚਾਲ ਵਰਗਾ ਲੱਗਦਾ ਹੈ ਜਦੋਂ ਤੱਕ ਤੁਹਾਨੂੰ ਯਾਦ ਨਹੀਂ ਆਉਂਦਾ ਕਿ ਇਹ ਸੰਖਿਆਵਾਂ ਹਨ ਕੀ।",
        "ਇੱਕ ਲੀਨੀਅਰ ਪਾਈਪਲਾਈਨ ਵਿੱਚ ਪਿਕਸਲ ਦਾ ਮੁੱਲ ਰੋਸ਼ਨੀ ਹੈ, ਅਤੇ ਰੋਸ਼ਨੀ — ਜਿਵੇਂ ਇਸ ਲੜੀ ਨੇ ਰੰਗ ਮਾਡਲ ਵਾਲੇ ਐਪੀਸੋਡ ਵਿੱਚ ਸਥਾਪਿਤ ਕੀਤਾ ਸੀ — ਬਸ ਜੁੜ ਜਾਂਦੀ ਹੈ।",
        "ਇੱਕੋ ਕੰਧ ਵੱਲ ਮੂੰਹ ਕੀਤੀਆਂ ਦੋ ਲੈਂਪਾਂ ਵਾਰੀ ਨਹੀਂ ਲੈਂਦੀਆਂ; ਕੰਧ ਦੋਵਾਂ ਨੂੰ ਪ੍ਰਾਪਤ ਕਰਦੀ ਹੈ।",
        "Plus ਉਹ ਕੰਪੋਜ਼ਿਟਿੰਗ ਆਪਰੇਟਰ ਹੈ ਜੋ ਰੋਸ਼ਨੀ ਬਾਰੇ ਸੱਚ ਦੱਸਦਾ ਹੈ, ਅਤੇ ਤਸਵੀਰ ਸੰਪਾਦਕਾਂ ਵਿੱਚ ਇਹ ਇੱਕ ਸਾਦੇ ਨਾਂ ਹੇਠ ਜਿਉਂਦਾ ਹੈ: ਲੀਨੀਅਰ ਡੌਜ, ਜੋ ਬਸ ਦੋ ਪਰਤਾਂ ਦਾ ਜੋੜ ਹੈ।",
        "ਇਸ ਦਾ ਸੁਭਾਅ ਹਿਸਾਬ ਤੋਂ ਆਉਂਦਾ ਹੈ।",
        "ਕਾਲਾ ਜੋੜਨ ਨਾਲ ਕੁਝ ਨਹੀਂ ਬਦਲਦਾ — ਕਾਲਾ ਕੋਈ ਰੋਸ਼ਨੀ ਹੀ ਨਹੀਂ ਹੈ।",
        "ਕੋਈ ਵੀ ਕਾਫ਼ੀ ਚਮਕਦਾਰ ਚੀਜ਼ ਜੋੜੋ ਅਤੇ ਇਹ ਚਿੱਟੇ 'ਤੇ ਕੱਟ ਜਾਂਦੀ ਹੈ ਅਤੇ ਉੱਥੇ ਹੀ ਰਹਿੰਦੀ ਹੈ, ਕਿਉਂਕਿ ਅੱਠ-ਬਿੱਟ ਫਾਈਲ ਵਿੱਚ ਜੋੜ ਕੋਲ ਹੋਰ ਕਿਤੇ ਜਾਣ ਨੂੰ ਨਹੀਂ ਹੈ।",
        "ਪਰ plus ਨੂੰ HDR ਐਪੀਸੋਡਾਂ ਦੇ ਅੱਧ-ਫਲੋਟ ਬਫ਼ਰਾਂ ਵਿੱਚ ਚਲਾਓ ਅਤੇ ਜੋੜਾਂ ਕੋਲ ਖਾਲੀ ਥਾਂ ਹੈ: ਉਹ ਇੱਕ ਤੋਂ ਪਾਰ ਢੇਰ ਹੋ ਜਾਂਦੇ ਹਨ, ਸਾਬਤ, ਅਤੇ ਟੋਨ ਮੈਪਿੰਗ ਦੇ ਫੈਸਲੇ ਦੀ ਉਡੀਕ ਕਰਦੇ ਹਨ ਕਿ ਚਿੱਟੇ ਦਾ ਆਖ਼ਰ ਮਤਲਬ ਕੀ ਹੈ।",
        "ਇਸੇ ਲਈ ਜੋੜਨ ਵਾਲੀ ਮਿਸ਼ਰਣ ਚਮਕ ਦੀ ਮਾਂ-ਬੋਲੀ ਹੈ: ਅੱਗ, ਚਿੰਗਾਰੀਆਂ, ਬਿਜਲੀ, ਅਤੇ ਉਹ ਫੁੱਲ ਜਿਸ ਦਾ ਨਾਂ HDR ਐਪੀਸੋਡ ਲੈਂਦੇ ਰਹੇ, ਸਭ plus ਹਨ, ਵਾਰ-ਵਾਰ ਲਾਗੂ ਕੀਤੇ ਹੋਏ।",
    ],
    [
        "ਜੋੜ ਗ੍ਰਾਫਿਕਸ ਦੀ ਕੋਈ ਚਾਲ ਨਹੀਂ ਹੈ।",
        "ਇਹ ਉਹੀ ਹੈ ਜੋ ਰੋਸ਼ਨੀ ਕਰਦੀ ਹੈ।",
        "ਜਿੱਥੇ ਦੋ ਕਿਰਨਾਂ ਮਿਲਦੀਆਂ ਹਨ, ਕੰਧ ਦੋਹਾਂ ਦਾ ਜੋੜ ਪ੍ਰਾਪਤ ਕਰਦੀ ਹੈ — ਫੋਟੋਨ ਦਰ ਫੋਟੋਨ।",
        "ਭੌਤਿਕ ਵਿਗਿਆਨੀ ਇਸ ਨੂੰ ਸੁਪਰਪੋਜ਼ੀਸ਼ਨ ਕਹਿੰਦੇ ਹਨ।",
        "ਇਸੇ ਲਈ plus ਕੋਲ ਉਹ ਗੁਣ ਹੈ ਜੋ Porter-Duff ਦੇ ਪਰਿਵਾਰ ਦਾ ਕੋਈ ਵੀ ਸੰਚਾਲਕ ਪੇਸ਼ ਨਹੀਂ ਕਰ ਸਕਦਾ ਸੀ: ਇਹ ਕ੍ਰਮ-ਵਟਾਂਦਰਾ ਕਰਦਾ ਹੈ।",
        "ਦੋ ਪਰਤਾਂ ਨੂੰ ਵਟਾ ਦਿਓ ਅਤੇ ਜੋੜ ਜੋੜ ਹੀ ਰਹਿੰਦਾ ਹੈ।",
        "ਕੋਈ ਅੱਗਾ ਨਹੀਂ ਅਤੇ ਕੋਈ ਪਿੱਛਾ ਨਹੀਂ, ਸਹੀ ਕਰਨ ਲਈ ਕੋਈ ਕ੍ਰਮ ਨਹੀਂ — ਚਿੱਤਰਕਾਰ ਐਲਗੋਰਿਦਮ ਕੋਲ ਇੱਥੇ ਫੈਸਲਾ ਕਰਨ ਲਈ ਸਿਰਫ਼ ਕੁਝ ਨਹੀਂ ਹੈ।",
        "Over ਪਿਛੋਕੜ ਨੂੰ ਖਰਚਦਾ ਹੈ: ਜੋ ਵੀ ਅਗਲੀ ਪਰਤ ਢੱਕਦੀ ਹੈ, ਪਿਛਲੀ ਪਰਤ ਉਹ ਗੁਆ ਦਿੰਦੀ ਹੈ।",
        "Plus ਕੁਝ ਵੀ ਖਰਚ ਨਹੀਂ ਕਰਦਾ।",
        "ਹਰ ਪਰਤ ਆਪਣੀ ਸਾਰੀ ਰੋਸ਼ਨੀ ਦਾ ਯੋਗਦਾਨ ਪਾਉਂਦੀ ਹੈ, ਅਤੇ ਜੋੜਾਂ ਦਾ ਢੇਰ ਕਿਸੇ ਵੀ ਕ੍ਰਮ ਵਿੱਚ, ਕਿੰਨੇ ਵੀ ਪਾਸਾਂ ਨਾਲ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਉਸੇ ਤਸਵੀਰ 'ਤੇ ਪਹੁੰਚ ਸਕਦਾ ਹੈ।",
    ],
    [
        "ਇੱਕ ਵਾਰ ਜਦੋਂ ਤੁਸੀਂ ਇਸ ਦਾ ਨਾਂ ਜਾਣ ਲੈਂਦੇ ਹੋ, plus ਹਰ ਥਾਂ ਹੈ ਜਿੱਥੇ ਰੋਸ਼ਨੀ ਦਾ ਨਕਲੀ ਰੂਪ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ।",
        "ਗੇਮ ਇੰਜਣ ਦੀ ਅੱਗ plus ਹੈ: ਹਰ ਕਣ ਆਪਣਾ ਰੰਗ ਉਸ ਵਿੱਚ ਜੋੜਦਾ ਹੈ ਜੋ ਪਹਿਲਾਂ ਹੀ ਬਫ਼ਰ ਵਿੱਚ ਹੈ, ਇਸ ਲਈ ਸੌ ਮੱਧਮ ਚਿੰਗਾਰੀਆਂ ਇੱਕ ਚਮਕਦਾਰ ਲਾਟ ਬਣਾਉਂਦੀਆਂ ਹਨ, ਅਤੇ ਪਿਛੋਕੜ ਅਜੇ ਵੀ ਜੋੜ ਵਿੱਚੋਂ ਦਿਖਦਾ ਹੈ।",
        "ਰੋਸ਼ਨੀ ਦੀਆਂ ਕਿਰਨਾਂ, ਇੰਜਣ ਦੀ ਚਮਕ, ਸੜਕ ਦੇ ਲੈਂਪ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਦਾ ਹਾਲੋ — ਜੋੜ, ਫਲੋਟ ਵਿੱਚ ਇਕੱਠਾ ਹੁੰਦਾ, ਚਿੱਟੇ ਤੋਂ ਪਾਰ ਢੇਰ ਹੁੰਦਾ ਜਦੋਂ ਤੱਕ ਟੋਨ ਮੈਪਿੰਗ ਫੈਸਲਾ ਨਹੀਂ ਕਰਦੀ ਕਿ ਚਿੱਟੇ ਦਾ ਕੀ ਮਤਲਬ ਹੈ।",
        "ਫੋਟੋਗ੍ਰਾਫੀ ਵੀ ਇਸ 'ਤੇ ਚੱਲਦੀ ਹੈ: ਇੱਕ ਰਾਤ ਦੀਆਂ ਐਕਸਪੋਜ਼ਰਾਂ ਨੂੰ ਇੱਕ ਬਫ਼ਰ ਵਿੱਚ ਢੇਰ ਕਰੋ ਅਤੇ ਤਾਰਿਆਂ ਦੇ ਰਸਤੇ ਆਪਣੇ ਆਪ ਲਿਖੇ ਜਾਂਦੇ ਹਨ, ਫਰੇਮ ਨਾਲ ਫਰੇਮ ਜੁੜਦਾ, ਜੋੜਾਂ ਤੋਂ ਸਿਵਾ ਕੁਝ ਨਹੀਂ।",
        "ਅਤੇ ਇੱਕ ਅਸਲੀ ਪਾਈਪਲਾਈਨ ਵਿੱਚ ਇਹ ਉਹ ਰੂਪ ਪਹਿਨਦਾ ਹੈ ਜੋ ਪਿਛਲੇ ਐਪੀਸੋਡ ਨੇ ਬਣਾਇਆ ਸੀ।",
        "ਇੱਕ ਪਹਿਲਾਂ-ਗੁਣਾ ਕੀਤਾ ਪਿਕਸਲ ਪਹਿਲਾਂ ਹੀ ਆਪਣਾ ਯੋਗਦਾਨ ਹੈ — ਰੰਗ ਆਪਣੀ ਕਵਰੇਜ ਨਾਲ ਮਾਪਿਆ ਹੋਇਆ — ਇਸ ਲਈ plus ਨੂੰ ਨਾ ਭਾਰ ਦੀ ਲੋੜ ਹੈ ਨਾ ਕ੍ਰਮ ਦੀ: ਅੱਗਾ ਜੋੜ ਪਿੱਛਾ, ਰੰਗ ਅਤੇ ਕਵਰੇਜ ਇਕੱਠੇ, ਬਿਲਕੁਲ ਜਿਵੇਂ ਸਟੋਰ ਕੀਤੇ ਗਏ ਹਨ।",
    ],
    [
        "Plus ਸ਼ੈਲਫ਼ ਦਾ ਇੱਕੋ-ਇੱਕ ਮੈਂਬਰ ਹੈ ਜੋ ਭੌਤਿਕ ਵਿਗਿਆਨ ਹੈ।",
        "ਬਾਕੀ ਸੰਮੇਲਨ ਹਨ — ਦੋ ਸੰਖਿਆਵਾਂ ਦੇ ਛੋਟੇ ਫੰਕਸ਼ਨ, ਹਰ ਇੱਕ ਦਾ ਆਪਣਾ ਕਰੀਅਰ: ਗੁਣਾ, ਜੋ ਸਿਰਫ਼ ਹਨੇਰਾ ਕਰ ਸਕਦਾ ਹੈ; ਸਕ੍ਰੀਨ, ਇਸ ਦਾ ਚਮਕਾਉਣ ਵਾਲਾ ਸ਼ੀਸ਼ਾ; ਕੰਟਰਾਸਟ ਪਰਿਵਾਰ ਜੋ ਰੇਂਜ ਦੇ ਵਿਚਕਾਰ ਨੂੰ ਮੋੜਦਾ ਹੈ।",
        "ਇਹ ਲੜੀ ਉਨ੍ਹਾਂ ਨੂੰ ਕਿਤੇ ਹੋਰ ਥਾਂ ਦਿੰਦੀ ਹੈ: ਅੰਤ ਵਿੱਚ ਇੱਕ ਐਟਲਸ ਮਿਸ਼ਰਣ ਮੋਡਾਂ ਨੂੰ ਇੱਕ-ਇੱਕ ਕਰਕੇ ਲੈਂਦਾ ਹੈ।",
        "ਜੋ ਇਹ ਐਪੀਸੋਡ ਰੱਖਦਾ ਹੈ ਉਹ ਉਹੀ ਹੈ ਜੋ ਰੋਸ਼ਨੀ ਖੁਦ ਵਰਤਦੀ ਹੈ।",
        "ਇੱਕ ਚੇਤਾਵਨੀ ਇਸ ਦੇ ਨਾਲ ਯਾਤਰਾ ਕਰਦੀ ਹੈ।",
        "Plus ਫਾਈਲ ਵਿੱਚ ਸੰਖਿਆਵਾਂ 'ਤੇ ਪਰਿਭਾਸ਼ਿਤ ਹੈ, ਅਤੇ ਅੱਠ-ਬਿੱਟ ਸੰਪਾਦਕ ਵਿੱਚ ਉਹ ਸੰਖਿਆਵਾਂ ਏਨਕੋਡ ਕੀਤੀਆਂ ਹੁੰਦੀਆਂ ਹਨ — ਗਾਮਾ-ਸੰਕੁਚਿਤ, ਰੋਸ਼ਨੀ ਨਹੀਂ।",
        "ਏਨਕੋਡ ਕੀਤੇ ਮੁੱਲ ਜੋੜੋ ਅਤੇ ਜੋੜ ਗਿਣਨਾ ਆਸਾਨ ਹੈ ਅਤੇ ਚੁੱਪਚਾਪ ਗਲਤ ਹੈ, ਹਰ ਗਾਮਾ-ਸਪੇਸ ਮਿਸ਼ਰਣ ਵਾਲੀ ਉਸੇ ਦਿਸ਼ਾ ਵਿੱਚ ਗਲਤ।",
        "ਇਸ ਦੀ ਕੀ ਕੀਮਤ ਹੈ — ਅਤੇ ਲੀਨੀਅਰ ਬਦਲ ਕਿਹੋ ਜਿਹਾ ਦਿਖਦਾ ਹੈ — ਇਹ ਇਸ ਭਾਗ ਦਾ ਆਖ਼ਰੀ ਐਪੀਸੋਡ ਹੈ।",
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
        with open(os.path.join(SUBS, f"additive-blend-modes.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "additive-blend-modes.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Plus: The Operator That Adds Light",
              2: "Addition Is What Light Does",
              3: "Where Addition Runs the World",
              4: "The Rest of the Shelf"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Additive Blending? ({NAMES[lang]})",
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
