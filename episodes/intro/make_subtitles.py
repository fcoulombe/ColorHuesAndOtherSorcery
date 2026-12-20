#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 1 — Colors are complicated, 8 languages.

English sentences come from panels.DISPLAY. Translations are sentence-
aligned 1:1 (same sentences/order/beats), recovered from the episode's
existing translated script texts (script.<lang>.md / subtitles pass 1).
Cue splitting is sentence-first (panels.split_sentences / panels.
cue_chunks — shared with the burned portrait .ass in panels.py, so both
caption forms carry identical cue texts): a cue never crosses a
sentence boundary, and a sentence too long for one cue (~84 chars /
2 lines; 36 chars for zh) breaks only at a clause boundary — comma,
semicolon, colon, em dash, conjunction as fallback — never mid-phrase.
Cue counts therefore differ per language (sentence lengths differ);
the 1:1 alignment that matters is at sentence level, asserted below.
Timing: word-share within each beat (character count for zh), beat offsets
cumulative. Segment durations are measured from the Rueful Umbrella
narration in audio-umbrella/ exactly as build_umbrella.py computes them
(raw duration / ATEMPO); beat 2 is two scenes, so its duration is
beat2a + beat2b — there is no unsplit beat2.mp3 in audio-umbrella/.
The sentence splitter also breaks after a closing quote, so the opening
quoted question ('"sRGB. That thing ... right?"') stays one cue.
Outputs: script.<lang>.md (fr/es/it/pt-br/pt-pt/zh/pa) and
subtitles/intro.<lang>.srt for all 8 languages.
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels  # noqa: E402
SUBS = os.path.join(HERE, "subtitles")
os.makedirs(SUBS, exist_ok=True)
ATEMPO = 0.92
NB = 7
PREFIX = "intro"

EN = [panels.split_sentences(t) for t in panels.DISPLAY]

FR = [
 ["sRGB. C'est plutôt simple, non ?",
  "C'est la question qui m'a mis dans ce pétrin.",
  "Je l'ai posée au chef du lookdev du studio d'effets visuels où je travaillais.",
  "Il m'a juste regardé, l'air sonné.",
  "On voyait qu'il avait accumulé trop de cicatrices de guerre des couleurs.",
  'Et ça a piqué ma curiosité.'],
 ["Alors, c'est quoi, les couleurs, au juste ?",
  "Quand on y pense, une couleur n'existe pas vraiment sans observateur — la lumière rebondit sur le monde, atteint votre œil, et votre système visuel l'interprète comme une image colorée.",
  "Le rouge n'existe pas vraiment, sauf comme mot pour désigner une certaine teinte.",
  'Et vous vous êtes sans doute demandé : votre vert est-il le même que le mien ?',
  "On peut facilement s'entendre pour dire que quelque chose est rouge.",
  'Mais essayez de communiquer une nuance précise de rouge.',
  "Foncé, clair, vibrant — ce n'est pas précis.",
  "Essayez de l'expliquer au gars de la quincaillerie.",
  "Une photo ne fera pas l'affaire non plus — personne ne sait sous quelle lumière elle a été prise."],
 ["Cinq ans plus tard, j'essaie encore de comprendre sRGB, et tout ce qui gravite autour de la science des couleurs.",
  'Parce que les couleurs sont fondamentales en infographie.',
  "Vous décodez la couleur de chaque image qui entre, et vous la réencodez en direction de l'écran.",
  "Si vous vous trompez, vous obtenez du bruit, de l'imprécision, de l'écrêtage : une mauvaise qualité visuelle qu'aucun algorithme en aval ne peut réparer.",
  "Vous corrigez un problème de couleur, et vous en cassez trois autres cas d'utilisation.",
  "C'est ça, l'enfer des couleurs, mon ami."],
 ['Et voici le paradoxe.',
  'La plupart des gens pensent comprendre les couleurs.',
  "Au fond, ce n'est pas le cas.",
  "Alors tout le sujet est négligé, repoussé, bricolé et rafistolé — jusqu'à la toute fin, quand quelqu'un trouve le cas limite qui transforme les mauvaises couleurs en problème bloquant.",
  'Et là, vous ramez à contre-courant, en appliquant des correctifs qui changent les couleurs non pas sur un seul produit, mais sur toute une gamme de produits.'],
 ['Pourquoi est-ce si fragile ?',
  "Parce que la couleur n'est pas une seule chose.",
  "Les caméras et les capteurs l'interprètent différemment.",
  'Les formats de fichiers la stockent différemment.',
  'Les API, les bibliothèques et le matériel la lisent chacun à leur façon.',
  "Et les normes ne cessent d'évoluer.",
  'Si vous ne définissez pas la couleur rigoureusement, tout votre pipeline en souffre — silencieusement, à chaque étape.'],
 ["Et à l'arrivée se trouve la partie la plus étrange du pipeline : votre système visuel.",
  'Tout le monde en a un, et celui de chacun est légèrement différent.',
  "Vous vous souvenez de la robe sur laquelle personne n'arrivait à s'entendre — bleue et noire, ou blanche et dorée ?",
  'La même image.',
  'Des couleurs différentes.',
  "Parce que votre cerveau est incroyablement flexible : il complète involontairement l'information, en devinant la lumière, avant même que vous voyiez le résultat."],
 ['Donc : les mêmes nombres, des couleurs différentes.',
  'La même image, des cerveaux différents.',
  "Si vous voulez apprendre à vous sortir de l'enfer des couleurs — comment la couleur fonctionne vraiment, de la lumière aux nombres jusqu'à votre écran — c'est pour vous.",
  'Démêlons tout ça.'],
]
ES = [
 ['sRGB. Eso es bastante sencillo, ¿no?',
  'Esa es la pregunta que me metió en este lío.',
  'Se la hice al jefe de lookdev del estudio de efectos visuales donde trabajaba.',
  'Solo me miró fijamente, con cara de aturdido.',
  'Se notaba que tenía demasiadas cicatrices de batalla del color.',
  'Y eso despertó mi interés.'],
 ['Entonces, ¿qué son los colores, en realidad?',
  'Si lo piensas, un color no existe realmente sin un observador: la luz rebota en el mundo, llega a tu ojo y tu sistema visual la interpreta como una imagen colorida.',
  'El rojo no existe realmente, excepto como palabra para un cierto tono.',
  'Y probablemente te has preguntado: ¿tu verde es el mismo que mi verde?',
  'Podemos ponernos de acuerdo fácilmente en que algo es rojo.',
  'Pero intenta comunicar un tono específico de rojo.',
  'Oscuro, claro, vibrante: eso no es preciso.',
  'Intenta explicárselo al dependiente de la ferretería.',
  'Una foto tampoco servirá: nadie sabe con qué luz se tomó.'],
 ['Cinco años después, sigo tratando de entender sRGB y todo lo que gira en torno a la ciencia del color.',
  'Porque los colores son fundamentales en los gráficos por computadora.',
  'Decodificas el color de cada imagen que entra y lo vuelves a codificar camino a la pantalla.',
  'Si lo haces mal, obtienes ruido, imprecisión, recorte: mala calidad visual que ningún algoritmo posterior puede deshacer.',
  'Corriges un problema de color y rompes otros tres casos de uso.',
  'Eso es el infierno del color, amigo mío.'],
 ['Y aquí está la paradoja.',
  'La mayoría de la gente cree que entiende los colores.',
  'En el fondo, no los entiende.',
  'Así que todo el tema se descuida, se pospone, se parchea y se remienda, hasta el final, cuando alguien encuentra el caso límite que convierte los colores malos en un problema bloqueante.',
  'Entonces toca remar a contracorriente, aplicando correcciones que cambian los colores no solo en un producto, sino en toda una línea de productos.'],
 ['¿Por qué es tan frágil?',
  'Porque el color no es una sola cosa.',
  'Las cámaras y los sensores lo interpretan de manera diferente.',
  'Los formatos de archivo lo almacenan de manera diferente.',
  'Las API, las bibliotecas y el hardware lo leen cada uno a su manera.',
  'Y los estándares siguen evolucionando.',
  'Si no defines el color estrictamente, todo tu pipeline sufre, silenciosamente, en cada paso.'],
 ['Y en el extremo receptor está la parte más extraña del pipeline: tu sistema visual.',
  'Todos tienen uno, y el de cada persona es ligeramente diferente.',
  '¿Recuerdas el vestido en el que nadie se ponía de acuerdo: azul y negro, o blanco y dorado?',
  'La misma imagen.',
  'Colores diferentes.',
  'Porque tu cerebro es increíblemente flexible: completa información involuntariamente, adivinando la luz, antes de que veas el resultado.'],
 ['Entonces: los mismos números, colores diferentes.',
  'La misma imagen, cerebros diferentes.',
  'Si quieres aprender a salir del infierno del color, cómo funciona realmente el color, desde la luz, pasando por los números, hasta tu pantalla, esto es para ti.',
  'Vamos a desenredarlo.'],
]
IT = [
 ['sRGB. È piuttosto semplice, giusto?',
  'È la domanda che mi ha cacciato in questo guaio.',
  "L'ho posta al responsabile del lookdev dello studio di effetti visivi dove lavoravo.",
  "Mi ha solo fissato, con l'aria sconvolta.",
  'Si capiva che aveva troppe cicatrici di battaglia legate ai colori.',
  'E questo ha stuzzicato il mio interesse.'],
 ['Allora, cosa sono davvero i colori?',
  "Se ci pensi, un colore non esiste davvero senza un osservatore: la luce rimbalza sul mondo, raggiunge il tuo occhio e il tuo sistema visivo la interpreta come un'immagine colorata.",
  'Il rosso non esiste davvero, se non come parola per una certa tonalità.',
  'E probabilmente ti sei chiesto: il tuo verde è uguale al mio verde?',
  'Possiamo accordarci facilmente sul fatto che qualcosa è rosso.',
  'Ma prova a comunicare una specifica tonalità di rosso.',
  'Scuro, chiaro, vibrante: non è preciso.',
  'Prova a spiegarlo al commesso del negozio di ferramenta.',
  'Nemmeno una foto funzionerebbe: nessuno sa con quale luce è stata scattata.'],
 ['Cinque anni dopo, sto ancora cercando di capire sRGB e tutto ciò che ruota intorno alla scienza del colore.',
  'Perché i colori sono fondamentali nella computer grafica.',
  'Decodifichi il colore da ogni immagine che entra e lo ricodifichi di nuovo verso lo schermo.',
  'Se sbagli, ottieni rumore, imprecisione, clipping: una cattiva qualità visiva che nessun algoritmo a valle può annullare.',
  "Risolvi un problema di colore e ne rompi altri tre casi d'uso.",
  "Questo è l'inferno dei colori, amico mio."],
 ['Ed ecco il paradosso.',
  'La maggior parte delle persone pensa di capire i colori.',
  'In fondo, non li capisce.',
  "Così l'intero argomento viene trascurato, rimandato, rattoppato alla meglio, fino alla fine, quando qualcuno trova il caso limite che rende i colori sbagliati un problema bloccante.",
  "Allora devi remare controcorrente, applicando correzioni che cambiano i colori non solo su un prodotto, ma su un'intera linea di prodotti."],
 ['Perché è così fragile?',
  'Perché il colore non è una cosa sola.',
  'Fotocamere e sensori lo interpretano in modo diverso.',
  'I formati di file lo memorizzano in modo diverso.',
  'API, librerie e hardware lo leggono ciascuno a modo suo.',
  'E gli standard continuano a evolversi.',
  "Se non definisci il colore in modo rigoroso, l'intera pipeline ne soffre, silenziosamente, a ogni passo."],
 ["E all'estremità ricevente si trova la parte più strana della pipeline: il tuo sistema visivo.",
  'Tutti ne hanno uno, e quello di ognuno è leggermente diverso.',
  "Ricordi il vestito su cui nessuno riusciva a mettersi d'accordo: blu e nero, o bianco e oro?",
  'La stessa immagine.',
  'Colori diversi.',
  'Perché il tuo cervello è incredibilmente flessibile: completa involontariamente le informazioni, indovinando la luce, prima ancora che tu veda il risultato.'],
 ['Quindi: stessi numeri, colori diversi.',
  'La stessa immagine, cervelli diversi.',
  "Se vuoi imparare a uscire dall'inferno dei colori, a capire come funziona davvero il colore, dalla luce ai numeri fino al tuo schermo, questo è per te.",
  'Districhiamo la questione.'],
]
PT_BR = [
 [
  "sRGB. Isso é bem simples, certo?",
  "Essa é a pergunta que me meteu nessa confusão.",
  "Fiz essa pergunta ao chefe de lookdev do estúdio de efeitos visuais onde eu trabalhava.",
  "Ele apenas me encarou, atordoado.",
  "Dava para ver que ele tinha cicatrizes de batalha demais com cores.",
  "E isso despertou meu interesse."
 ],
 [
  "Então, o que são as cores, afinal?",
  "Se você parar para pensar, uma cor não existe de verdade sem um observador: a luz rebate no mundo, chega ao seu olho e o seu sistema visual a interpreta como uma imagem colorida.",
  "O vermelho não existe de verdade, exceto como palavra para um certo tom.",
  "E você provavelmente já se perguntou: o seu verde é o mesmo que o meu verde?",
  "Podemos concordar facilmente que algo é vermelho.",
  "Mas tente comunicar um tom específico de vermelho.",
  "Escuro, claro, vibrante — isso não é preciso.",
  "Tente explicar isso para o funcionário da loja de ferragens.",
  "Uma foto também não resolve: ninguém sabe sob que luz ela foi tirada."
 ],
 [
  "Cinco anos depois, ainda estou tentando entender o sRGB e tudo o que gira em torno da ciência das cores.",
  "Porque as cores são fundamentais na computação gráfica.",
  "Você decodifica a cor de cada imagem que entra e a codifica de novo a caminho da tela.",
  "Se errar, você obtém ruído, imprecisão, corte: má qualidade visual que nenhum algoritmo posterior consegue desfazer.",
  "Você corrige um problema de cor e quebra outros três casos de uso.",
  "Isso é o inferno das cores, meu amigo."
 ],
 [
  "E aqui está o paradoxo.",
  "A maioria das pessoas acha que entende as cores.",
  "No fundo, não entende.",
  "Então o assunto inteiro é negligenciado, empurrado para depois, remendado e improvisado — até o final, quando alguém encontra o caso extremo que transforma cores ruins em um problema bloqueador.",
  "Aí você tem que remar contra a maré, aplicando correções que mudam as cores não só em um produto, mas em toda uma linha de produtos."
 ],
 [
  "Por que isso é tão frágil?",
  "Porque a cor não é uma coisa só.",
  "Câmeras e sensores a interpretam de maneira diferente.",
  "Formatos de arquivo a armazenam de maneira diferente.",
  "APIs, bibliotecas e hardware leem cada um do seu jeito.",
  "E os padrões continuam evoluindo.",
  "Se você não definir a cor de forma rigorosa, todo o seu pipeline sofre — silenciosamente, a cada etapa."
 ],
 [
  "E na ponta receptora está a parte mais estranha do pipeline: o seu sistema visual.",
  "Todo mundo tem um, e o de cada pessoa é ligeiramente diferente.",
  "Lembra do vestido sobre o qual ninguém conseguia concordar — azul e preto, ou branco e dourado?",
  "A mesma imagem.",
  "Cores diferentes.",
  "Porque o seu cérebro é incrivelmente flexível: ele preenche informações involuntariamente, adivinhando a luz, antes mesmo de você ver o resultado."
 ],
 [
  "Então: os mesmos números, cores diferentes.",
  "A mesma imagem, cérebros diferentes.",
  "Se você quer aprender a sair do inferno das cores — como a cor realmente funciona, da luz aos números até a sua tela — isto é para você.",
  "Vamos desembaraçar isso."
 ]
]

PT_PT = [
 [
  "sRGB. Isto é muito simples, certo?",
  "Esta é a pergunta que me meteu nesta confusão.",
  "Fiz esta pergunta ao chefe de lookdev do estúdio de efeitos visuais onde eu trabalhava.",
  "Ele apenas me encarou, atordoado.",
  "Via-se que ele tinha demasiadas cicatrizes de batalha com as cores.",
  "E isso despertou-me o interesse."
 ],
 [
  "Então, o que são as cores, afinal?",
  "Se pararmos para pensar, uma cor não existe realmente sem um observador: a luz reflete-se no mundo, chega ao nosso olho e o nosso sistema visual interpreta-a como uma imagem colorida.",
  "O vermelho não existe realmente, excepto como palavra para um determinado tom.",
  "E provavelmente já nos perguntámos: o seu verde é o mesmo que o meu verde?",
  "Podemos concordar facilmente que algo é vermelho.",
  "Mas tentemos comunicar um tom específico de vermelho.",
  "Escuro, claro, vibrante — isto não é preciso.",
  "Tentemos explicar isso ao empregado da loja de ferragens.",
  "Uma foto também não resolve: ninguém sabe sob que luz ela foi tirada."
 ],
 [
  "Cinco anos depois, ainda estou a tentar perceber o sRGB e tudo o que gira em torno da ciência das cores.",
  "Porque as cores são fundamentais na computação gráfica.",
  "Descodificamos a cor de cada imagem que entra e codificamo-la de novo a caminho do ecrã.",
  "Se errarmos, obtemos ruído, imprecisão, corte: má qualidade visual que nenhum algoritmo posterior consegue desfazer.",
  "Corrigimos um problema de cor e estragamos outros três casos de uso.",
  "Isto é o inferno das cores, meu amigo."
 ],
 [
  "E aqui está o paradoxo.",
  "A maioria das pessoas acha que entende as cores.",
  "No fundo, não entende.",
  "Então o assunto todo é negligenciado, empurrado para depois, remendado e improvisado — até ao final, quando alguém encontra o caso extremo que transforma cores más num problema bloqueador.",
  "Nessa altura, tem de se remar contra a maré, aplicando correções que mudam as cores não só num produto, mas em toda uma linha de produtos."
 ],
 [
  "Porque é que isto é tão frágil?",
  "Porque a cor não é uma só coisa.",
  "Câmaras e sensores interpretam-na de maneira diferente.",
  "Formatos de ficheiro armazenam-na de maneira diferente.",
  "APIs, bibliotecas e hardware leem cada um à sua maneira.",
  "E os padrões continuam a evoluir.",
  "Se não definirmos a cor de forma rigorosa, todo o nosso pipeline sofre — silenciosamente, a cada etapa."
 ],
 [
  "E na ponta recetora está a parte mais estranha do pipeline: o nosso sistema visual.",
  "Toda a gente tem um, e o de cada pessoa é ligeiramente diferente.",
  "Lembramo-nos do vestido sobre o qual ninguém conseguia concordar — azul e preto, ou branco e dourado?",
  "A mesma imagem.",
  "Cores diferentes.",
  "Porque o nosso cérebro é incrivelmente flexível: preenche informações involuntariamente, a adivinhar a luz, antes mesmo de vermos o resultado."
 ],
 [
  "Então: os mesmos números, cores diferentes.",
  "A mesma imagem, cérebros diferentes.",
  "Se queremos aprender a sair do inferno das cores — como a cor realmente funciona, da luz aos números até ao nosso ecrã — isto é para nós.",
  "Vamos desembaraçar isto."
 ]
]
ZH = [
 ['sRGB。那东西挺简单的，对吧？',
  '就是这个问题把我拖进了这个烂摊子。',
  '我把这个问题问了我当时工作的视觉特效工作室的 lookdev 负责人。',
  '他只是盯着我，一脸震惊。',
  '看得出来，他身上有太多与颜色搏斗留下的伤疤。',
  '这勾起了我的兴趣。'],
 ['那么，颜色到底是什么？',
  '仔细想想，没有观察者，颜色并不真正存在——光从世界上反弹，进入你的眼睛，你的视觉系统把它解读成一幅彩色的图像。',
  '红色并不真正存在，它只是一个表示某种色相的词。',
  '你大概也想过：你的绿色和我的绿色是一样的吗？',
  '我们很容易就能认同某样东西是红色的。',
  '但试着传达某一种确切的红色色调。',
  '深、浅、鲜艳——这并不精确。',
  '试着跟五金店的店员解释一下。',
  '照片也不行——没人知道它是在什么光线下拍的。'],
 ['五年过去了，我还在努力搞懂 sRGB，以及围绕色彩科学的一切。',
  '因为颜色是计算机图形学的基础。',
  '你解码每一张输入图像的颜色，又在送往显示器的路上重新编码。',
  '弄错了，就会得到噪声、不精确、截断：糟糕的视觉质量，下游任何算法都无法挽回。',
  '你修好一个颜色问题，就会弄坏另外三个用例。',
  '这就是色彩地狱，我的朋友。'],
 ['而悖论就在这里。',
  '大多数人以为自己懂颜色。',
  '内心深处，他们并不懂。',
  '于是整个话题被忽视、被拖延、被拼凑修补——直到最后，有人发现那个让糟糕颜色成为拦路虎的边缘情况。',
  '然后你就得拼命往回划，应用的修正不只改变一个产品的颜色，而是整条产品线。'],
 ['为什么它如此脆弱？',
  '因为颜色不是单一的东西。',
  '相机和传感器对它的解读各不相同。',
  '文件格式存储它的方式各不相同。',
  'API、库和硬件各有各的读取方式。',
  '而且标准还在不断演变。',
  '如果你不严格定义颜色，整个流程都会受损——悄无声息地，在每一步。'],
 ['而在接收端，坐着整个流程中最奇怪的部分：你的视觉系统。',
  '每个人都有一个，而且每个人的都略有不同。',
  '还记得那条没人能达成一致的裙子吗——蓝黑，还是白金？',
  '同一张图像。',
  '不同的颜色。',
  '因为你的大脑极其灵活：它会不自觉地填补信息，猜测光线，在你看到结果之前就完成了。'],
 ['所以：相同的数字，不同的颜色。',
  '同一张图像，不同的大脑。',
  '如果你想学会如何从色彩地狱中脱身——颜色究竟如何运作，从光，到数字，再到你的屏幕——这就是为你准备的。',
  '让我们把它理清楚。'],
]
PA = [
 ['sRGB। ਉਹ ਚੀਜ਼ ਕਾਫ਼ੀ ਸਿੱਧੀ-ਸਾਦੀ ਹੈ, ਹੈ ਨਾ?',
  'ਇਹੀ ਸਵਾਲ ਹੈ ਜਿਸ ਨੇ ਮੈਨੂੰ ਇਸ ਝੰਜਟ ਵਿੱਚ ਪਾਇਆ।',
  'ਮੈਂ ਇਹ ਸਵਾਲ ਉਸ VFX ਸਟੂਡੀਓ ਦੇ ਲੁੱਕਡੈਵ ਮੁਖੀ ਨੂੰ ਪੁੱਛਿਆ ਜਿੱਥੇ ਮੈਂ ਕੰਮ ਕਰਦਾ ਸੀ।',
  'ਉਸ ਨੇ ਬਸ ਮੇਰੇ ਵੱਲ ਘੂਰ ਕੇ ਦੇਖਿਆ, ਹੈਰਾਨ-ਪ੍ਰੇਸ਼ਾਨ।',
  'ਸਾਫ਼ ਦਿਸਦਾ ਸੀ ਕਿ ਉਸ ਕੋਲ ਰੰਗਾਂ ਦੀਆਂ ਲੜਾਈਆਂ ਦੇ ਬਹੁਤ ਸਾਰੇ ਜ਼ਖ਼ਮ ਸਨ।',
  'ਅਤੇ ਇਸ ਨੇ ਮੇਰੀ ਦਿਲਚਸਪੀ ਜਗਾਈ।'],
 ['ਤਾਂ ਰੰਗ ਅਸਲ ਵਿੱਚ ਹਨ ਕੀ?',
  'ਜਦੋਂ ਤੁਸੀਂ ਸੋਚਦੇ ਹੋ, ਕੋਈ ਰੰਗ ਦੇਖਣ ਵਾਲੇ ਤੋਂ ਬਿਨਾਂ ਅਸਲ ਵਿੱਚ ਮੌਜੂਦ ਨਹੀਂ ਹੁੰਦਾ — ਰੋਸ਼ਨੀ ਦੁਨੀਆ ਤੋਂ ਟਕਰਾ ਕੇ ਤੁਹਾਡੀ ਅੱਖ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ, ਅਤੇ ਤੁਹਾਡਾ ਦ੍ਰਿਸ਼ਟੀ ਸਿਸਟਮ ਇਸ ਨੂੰ ਇੱਕ ਰੰਗੀਨ ਤਸਵੀਰ ਵਜੋਂ ਸਮਝਦਾ ਹੈ।',
  'ਲਾਲ ਅਸਲ ਵਿੱਚ ਮੌਜੂਦ ਨਹੀਂ ਹੈ, ਸਿਵਾਏ ਇੱਕ ਖ਼ਾਸ ਰੰਗਤ ਲਈ ਇੱਕ ਸ਼ਬਦ ਵਜੋਂ।',
  'ਅਤੇ ਤੁਸੀਂ ਸ਼ਾਇਦ ਸੋਚਿਆ ਹੋਵੇਗਾ: ਕੀ ਤੁਹਾਡਾ ਹਰਾ ਮੇਰੇ ਹਰੇ ਵਰਗਾ ਹੀ ਹੈ?',
  'ਅਸੀਂ ਆਸਾਨੀ ਨਾਲ ਸਹਿਮਤ ਹੋ ਸਕਦੇ ਹਾਂ ਕਿ ਕੋਈ ਚੀਜ਼ ਲਾਲ ਹੈ।',
  'ਪਰ ਲਾਲ ਦੀ ਇੱਕ ਖ਼ਾਸ ਛਾਂ ਨੂੰ ਦੱਸਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੋ।',
  'ਗੂੜ੍ਹਾ, ਹਲਕਾ, ਚਮਕੀਲਾ — ਇਹ ਸਟੀਕ ਨਹੀਂ ਹੈ।',
  'ਇਸ ਨੂੰ ਹਾਰਡਵੇਅਰ ਸਟੋਰ ਵਾਲੇ ਬੰਦੇ ਨੂੰ ਸਮਝਾਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੋ।',
  'ਫੋਟੋ ਵੀ ਕੰਮ ਨਹੀਂ ਕਰੇਗੀ — ਕੋਈ ਨਹੀਂ ਜਾਣਦਾ ਕਿ ਇਹ ਕਿਹੜੀ ਰੋਸ਼ਨੀ ਵਿੱਚ ਲਈ ਗਈ ਸੀ।'],
 ['ਪੰਜ ਸਾਲ ਬੀਤ ਗਏ, ਅਤੇ ਮੈਂ ਅਜੇ ਵੀ sRGB ਨੂੰ ਸਮਝਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰ ਰਿਹਾ ਹਾਂ, ਅਤੇ ਰੰਗ ਵਿਗਿਆਨ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਘੁੰਮਦੀ ਹਰ ਚੀਜ਼ ਨੂੰ।',
  'ਕਿਉਂਕਿ ਰੰਗ ਕੰਪਿਊਟਰ ਗ੍ਰਾਫਿਕਸ ਲਈ ਬੁਨਿਆਦੀ ਹਨ।',
  'ਤੁਸੀਂ ਅੰਦਰ ਆਉਣ ਵਾਲੀ ਹਰ ਤਸਵੀਰ ਤੋਂ ਰੰਗ ਨੂੰ ਡੀਕੋਡ ਕਰਦੇ ਹੋ, ਅਤੇ ਡਿਸਪਲੇ ਵੱਲ ਜਾਂਦੇ ਸਮੇਂ ਇਸ ਨੂੰ ਫਿਰ ਏਨਕੋਡ ਕਰਦੇ ਹੋ।',
  'ਗਲਤ ਕਰੋ ਤਾਂ ਤੁਹਾਨੂੰ ਸ਼ੋਰ, ਅਸਟੀਕਤਾ, ਕਲਿੱਪਿੰਗ ਮਿਲਦੀ ਹੈ: ਮਾੜੀ ਦ੍ਰਿਸ਼ਟੀ ਗੁਣਵੱਤਾ ਜਿਸ ਨੂੰ ਕੋਈ ਵੀ ਬਾਅਦ ਵਾਲਾ ਐਲਗੋਰਿਦਮ ਠੀਕ ਨਹੀਂ ਕਰ ਸਕਦਾ।',
  'ਤੁਸੀਂ ਇੱਕ ਰੰਗ ਦੀ ਸਮੱਸਿਆ ਠੀਕ ਕਰਦੇ ਹੋ, ਅਤੇ ਤਿੰਨ ਹੋਰ ਵਰਤੋਂ-ਕੇਸ ਤੋੜ ਦਿੰਦੇ ਹੋ।',
  'ਇਹੀ ਹੈ ਰੰਗਾਂ ਦਾ ਨਰਕ, ਮੇਰੇ ਦੋਸਤ।'],
 ['ਅਤੇ ਇੱਥੇ ਵਿਰੋਧਾਭਾਸ ਹੈ।',
  'ਜ਼ਿਆਦਾਤਰ ਲੋਕ ਸੋਚਦੇ ਹਨ ਕਿ ਉਹ ਰੰਗਾਂ ਨੂੰ ਸਮਝਦੇ ਹਨ।',
  'ਡੂੰਘਾਈ ਵਿੱਚ, ਉਹ ਨਹੀਂ ਸਮਝਦੇ।',
  'ਇਸ ਲਈ ਸਾਰਾ ਵਿਸ਼ਾ ਅਣਗੌਲਿਆ ਰਹਿ ਜਾਂਦਾ ਹੈ, ਟਾਲਿਆ ਜਾਂਦਾ ਹੈ, ਠੁੱਕ-ਪੈਚ ਕੀਤਾ ਜਾਂਦਾ ਹੈ — ਅਖੀਰ ਤੱਕ, ਜਦੋਂ ਕੋਈ ਉਹ ਕਿਨਾਰੇ ਵਾਲਾ ਕੇਸ ਲੱਭ ਲੈਂਦਾ ਹੈ ਜੋ ਮਾੜੇ ਰੰਗਾਂ ਨੂੰ ਸ਼ੋਅ-ਸਟੌਪਰ ਬਣਾ ਦਿੰਦਾ ਹੈ।',
  "ਫਿਰ ਤੁਸੀਂ ਪਿੱਛੇ ਹਟਦੇ ਹੋਏ ਸੁਧਾਰ ਲਾਗੂ ਕਰਦੇ ਹੋ ਜੋ ਸਿਰਫ਼ ਇੱਕ ਉਤਪਾਦ 'ਤੇ ਨਹੀਂ, ਸਗੋਂ ਉਤਪਾਦਾਂ ਦੀ ਪੂਰੀ ਲਾਈਨ 'ਤੇ ਰੰਗ ਬਦਲ ਦਿੰਦੇ ਹਨ।"],
 ['ਇਹ ਇੰਨਾ ਨਾਜ਼ੁਕ ਕਿਉਂ ਹੈ?',
  'ਕਿਉਂਕਿ ਰੰਗ ਇੱਕੋ ਚੀਜ਼ ਨਹੀਂ ਹੈ।',
  'ਕੈਮਰੇ ਅਤੇ ਸੈਂਸਰ ਇਸ ਨੂੰ ਵੱਖਰੇ ਢੰਗ ਨਾਲ ਸਮਝਦੇ ਹਨ।',
  'ਫਾਈਲ ਫਾਰਮੈਟ ਇਸ ਨੂੰ ਵੱਖਰੇ ਢੰਗ ਨਾਲ ਸਟੋਰ ਕਰਦੇ ਹਨ।',
  'API, ਲਾਇਬ੍ਰੇਰੀਆਂ ਅਤੇ ਹਾਰਡਵੇਅਰ ਹਰ ਕੋਈ ਇਸ ਨੂੰ ਆਪਣੇ ਢੰਗ ਨਾਲ ਪੜ੍ਹਦਾ ਹੈ।',
  'ਅਤੇ ਮਿਆਰ ਲਗਾਤਾਰ ਵਿਕਸਤ ਹੁੰਦੇ ਰਹਿੰਦੇ ਹਨ।',
  "ਜੇ ਤੁਸੀਂ ਰੰਗ ਨੂੰ ਸਖ਼ਤੀ ਨਾਲ ਪਰਿਭਾਸ਼ਿਤ ਨਹੀਂ ਕਰਦੇ, ਤਾਂ ਤੁਹਾਡੀ ਪੂਰੀ ਪਾਈਪਲਾਈਨ ਪ੍ਰਭਾਵਿਤ ਹੁੰਦੀ ਹੈ — ਚੁੱਪ-ਚਾਪ, ਹਰ ਕਦਮ 'ਤੇ।"],
 ["ਅਤੇ ਪ੍ਰਾਪਤ ਕਰਨ ਵਾਲੇ ਸਿਰੇ 'ਤੇ ਪਾਈਪਲਾਈਨ ਦਾ ਸਭ ਤੋਂ ਅਜੀਬ ਹਿੱਸਾ ਬੈਠਾ ਹੈ: ਤੁਹਾਡਾ ਦ੍ਰਿਸ਼ਟੀ ਸਿਸਟਮ।",
  'ਹਰ ਕਿਸੇ ਕੋਲ ਇੱਕ ਹੈ, ਅਤੇ ਹਰ ਕਿਸੇ ਦਾ ਥੋੜ੍ਹਾ ਵੱਖਰਾ ਹੈ।',
  "ਉਹ ਡਰੈੱਸ ਯਾਦ ਹੈ ਜਿਸ 'ਤੇ ਕੋਈ ਸਹਿਮਤ ਨਹੀਂ ਹੋ ਸਕਿਆ — ਨੀਲਾ ਅਤੇ ਕਾਲਾ, ਜਾਂ ਚਿੱਟਾ ਅਤੇ ਸੁਨਹਿਰੀ?",
  'ਉਹੀ ਤਸਵੀਰ।',
  'ਵੱਖਰੇ ਰੰਗ।',
  "ਕਿਉਂਕਿ ਤੁਹਾਡਾ ਦਿਮਾਗ ਅਵਿਸ਼ਵਾਸ਼ਯੋਗ ਤੌਰ 'ਤੇ ਲਚਕਦਾਰ ਹੈ: ਇਹ ਅਣਇੱਛਤ ਤੌਰ 'ਤੇ ਜਾਣਕਾਰੀ ਭਰ ਦਿੰਦਾ ਹੈ, ਰੋਸ਼ਨੀ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਉਂਦਾ ਹੈ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਤੁਸੀਂ ਨਤੀਜਾ ਦੇਖੋ।"],
 ['ਇਸ ਲਈ: ਉਹੀ ਨੰਬਰ, ਵੱਖਰੇ ਰੰਗ।',
  'ਉਹੀ ਤਸਵੀਰ, ਵੱਖਰੇ ਦਿਮਾਗ।',
  'ਜੇ ਤੁਸੀਂ ਸਿੱਖਣਾ ਚਾਹੁੰਦੇ ਹੋ ਕਿ ਰੰਗਾਂ ਦੇ ਨਰਕ ਵਿੱਚੋਂ ਕਿਵੇਂ ਬਾਹਰ ਨਿਕਲਣਾ ਹੈ — ਰੰਗ ਅਸਲ ਵਿੱਚ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ, ਰੋਸ਼ਨੀ ਤੋਂ, ਨੰਬਰਾਂ ਤੋਂ, ਤੁਹਾਡੀ ਸਕ੍ਰੀਨ ਤੱਕ — ਤਾਂ ਇਹ ਤੁਹਾਡੇ ਲਈ ਹੈ।',
  'ਆਓ ਇਸ ਨੂੰ ਸੁਲਝਾਈਏ।'],
]

LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt-br": PT_BR, "pt-pt": PT_PT, "zh": ZH, "pa": PA}
LANG_NAMES = {"fr": "Français", "es": "Español", "it": "Italiano", "pt-br": "Português (Brasil)", "pt-pt": "Português (Portugal)", "zh": "中文（简体）", "pa": "ਪੰਜਾਬੀ"}

def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def weight(s):
    return len(s.split()) if " " in s else len(s)


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def beat_chunks(beat, lang):
    """Cues for one beat: every sentence chunked by panels.cue_chunks.
    English uses the PIL line measure too, so its cues are identical
    to the burned portrait .ass cues."""
    measure = (lambda t: len(panels.cap_lines(t))) if lang == "en" else None
    return [c for s in beat for c in panels.cue_chunks(s, lang, measure)]


def write_srt(lang, beats, ds):
    lines, n, offset = [], 0, 0.0
    for beat, d in zip(beats, ds):
        chunks = beat_chunks(beat, lang)
        total = sum(weight(c) for c in chunks)
        t = offset
        for c in chunks:
            sd = d * weight(c) / total
            n += 1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t + sd)}\n{c}\n")
            t += sd
        offset += d
    path = os.path.join(SUBS, f"{PREFIX}.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path, n


def seg_durs():
    ds = []
    for b in range(1, NB + 1):
        if b == 2:
            ds.append((dur(os.path.join(HERE, "audio-umbrella", "beat2a.mp3"))
                       + dur(os.path.join(HERE, "audio-umbrella", "beat2b.mp3"))) / ATEMPO)
        else:
            ds.append(dur(os.path.join(HERE, "audio-umbrella", f"beat{b}.mp3")) / ATEMPO)
    return ds


def write_script_md(lang, beats):
    out = [f"# Episode 1 — Colors are complicated — script ({LANG_NAMES[lang]})\n",
           "Machine draft — native review recommended before publishing.\n",
           "Sentence-aligned 1:1 with script.md (English). Core technical terms",
           "follow files/i18n/glossary.md.\n"]
    for i, beat in enumerate(beats):
        out.append(f"## Beat {i + 1} — {panels.TITLES[i]}")
        out.append('"' + " ".join(beat) + '"\n')
    path = os.path.join(HERE, f"script.{lang}.md")
    with open(path, "w", encoding="utf-8") as f: f.write("\n".join(out))
    return path


def main():
    ds = seg_durs()
    print("segment durations:", [round(d, 2) for d in ds], "total", round(sum(ds), 2))
    counts = {}
    for lang, beats in LANGS.items():
        assert len(beats) == NB, lang
        for b, (tb, eb) in enumerate(zip(beats, EN)):
            assert len(tb) == len(eb), f"{lang} beat {b + 1}: {len(tb)} != {len(eb)}"
        p, n = write_srt(lang, beats, ds); counts[lang] = n
        print("srt", p, n, "cues")
        if lang != "en": print("script", write_script_md(lang, beats))
    print("cue counts per language (differ by design — clause splitting "
          "depends on each language's sentence lengths):", counts)

if __name__ == "__main__":
    main()
