"""Subtitles for the ISO episode — What is Supersampling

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

Outputs: subtitles/supersampling.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/supersampling.en.studio.srt (English, pre-shifted by the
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




# Supersampling (Ep100) subtitle translations — sentence-aligned to the
# English beats (12/8/8/13). Machine drafts for owner review.
# NOTE: beat 3 sentence 7 carried the flagged "Episode eighty-eight"
# line; the owner ruled eighty-eight -> ninety-nine on Dec 21,
# 2026, and the fix is applied in every language below.
# RETARGET (Dec 21, 2026, 22:03 EST): the atlas structure shift
# (Cameras capture trio) moved Aliasing to Episode 102, so the
# line now reads "Episode One Hundred Two" in every language
# and the beat was re-recorded. See the episode manifest.

FR = [['Le suréchantillonnage est le remède qui ne demande aucune astuce.', 'Si un échantillon par pixel ne suffit pas, prenez-en plus : quatre, huit, seize questions dans chaque pixel, chacune traitée en entier — géométrie, textures, éclairage, tout — puis faites la moyenne pour obtenir la couleur du pixel.', "Une arête qui couvre un quart du pixel se déclare honnêtement : un échantillon sur quatre tombe au-delà, et le pixel reçoit un quart de dose de la couleur de l'autre côté.", "En pratique, il porte un costume plus simple : rendez la scène au double de largeur et au double de hauteur — quatre fois les pixels — puis réduisez-la à l'écran.", "Comprenez ce qu'est chaque échantillon : pas un coup d'œil, pas un raccourci — un rendu miniature complet.", "Le triangle est testé, la texture est lue, l'éclairage est calculé — tout le pipeline, à ce point, pour ce point.", 'On le connaît sous ses initiales, SSAA, et sous son nom plus ancien, anti-crénelage pleine scène.', "C'est simplement l'aspect réel de l'image, échantillonnée correctement."], ["L'endroit où se placent les échantillons supplémentaires compte presque autant que leur nombre.", "Le choix paresseux est une grille régulière — divisez le pixel en carrés, échantillonnez chaque centre — et cela fonctionne, jusqu'à ce qu'une arête cours presque parallèlement à la grille et que les marches reviennent en miniature.", "Tournez la grille, pour qu'aucune rangée d'échantillons ne s'aligne avec les arêtes des images : une arête presque horizontale croise désormais chaque rangée en un point différent, si bien qu'au lieu de basculer une rangée d'un coup, elle cède sa couverture graduellement, échantillon par échantillon, rangée par rangée.", "Ou dispersez-les au hasard, échangeant les marches contre un fin grain de bruit — souvent le meilleur marché, car l'œil pardonne le bruit plus vite que les motifs.", 'La version raffinée garde le hasard mais impose une distance minimale entre les échantillons — une dispersion sans amas ni déserts : un motif en disque de Poisson.', 'Ou coupez la poire en deux : gardez la grille, mais déplacez chaque échantillon de son centre au hasard.', "Chaque motif est un pari sur le mensonge que l'œil pardonnera le mieux — un motif léger, ou un bruit léger."], ["Ce qui fait du suréchantillonnage la référence, c'est que rien n'y échappe.", "Chaque autre méthode de cette section choisit un champ de bataille : les arêtes, l'image terminée, ou le temps.", "Le suréchantillonnage calcule l'image au taux le plus fin, si bien que tout ce qui peut se replier est échantillonné : la silhouette, le tissage d'une texture, l'éclat d'un reflet, la balustrade qui sinon clignoterait en entrant et en sortant.", 'Voilà pourquoi les techniques nouvelles sont toujours jugées face à une image suréchantillonnée : montrez-moi que vous égalez la réponse en force brute.', "Ce n'est pas la perfection — une arête porte un détail plus fin que toute grille finie, donc le repliement n'atteint jamais zéro.", 'Mais le résidu diminue à chaque doublement, et il diminue partout à la fois.', "Il calme même le rampement de l'épisode cent neuf — non pas en se souvenant de quoi que ce soit, mais parce que la réponse de chaque image est une moyenne de beaucoup d'échantillons, si bien que les images consécutives se contredisent bien moins."], ['Puis la facture arrive.', "Quatre échantillons par pixel signifient quatre fois le tampon d'image, quatre fois le trafic mémoire, et le coût de l'ombrage payé à chaque échantillon, y compris dans les vastes intérieurs de triangles où une seule réponse aurait suffi.", 'Chiffrons : une image 4K contient déjà plus de huit millions de pixels.', "Suréchantillonnez-la en quatre fois et le matériel jongle avec quelque trente-trois millions d'échantillons, chacun portant couleur et profondeur, avant que l'écran ne voie quoi que ce soit.", 'Le rendu hors ligne paie la facture volontiers ; une image de film a des heures.', 'Le rendu en temps réel, le plus souvent, ne le peut pas.', 'Un compromis est donc apparu : le suréchantillonnage adaptatif.', "Prenez quelques échantillons ; là où ils s'accordent, arrêtez — le pixel est réglé ; là où ils divergent, une arête est présente, alors dépensez-en plus.", 'Dépensez le budget là où vit le crénelage.', "L'épisode suivant raconte ce qui s'est passé quand le matériel a appris ce tour — et appris à cesser d'ombrer chaque échantillon : le MSAA."]]

ES = [['El supermuestreo es la cura que no pide ninguna astucia.', 'Si una muestra por píxel es demasiado poco, toma más: cuatro, ocho, dieciséis preguntas dentro de cada píxel, cada una respondida por completo — geometría, texturas, sombreado, todo — y luego promedia en el color del píxel.', 'Un borde que cubre una cuarta parte del píxel se declara con honestidad: una muestra de cada cuatro cae más allá, y el píxel recibe una dosis de un cuarto de la intensidad del color del otro lado.', 'En la práctica lleva un disfraz más simple: renderiza la escena al doble de ancho y al doble de alto — cuatro veces los píxeles — y luego redúcela a la pantalla.', 'Entiende lo que es cada muestra: no un vistazo, no un atajo — una renderización completa en miniatura.', 'El triángulo se comprueba, la textura se lee, la iluminación se calcula — todo el pipeline, en ese punto, para ese punto.', 'Se lo conoce por sus iniciales, SSAA, y por su nombre más antiguo, antialiasing de escena completa.', 'Es simplemente el aspecto real de la imagen, muestreada como es debido.'], ['Dónde se colocan las muestras extra importa casi tanto como cuántas hay.', 'La opción perezosa es una rejilla regular — divide el píxel en cuadrados, muestrea cada centro — y funciona, hasta que un borde corre casi paralelo a la rejilla y las escaleras vuelven en miniatura.', 'Gira la rejilla, para que ninguna fila de muestras se alinee con los bordes de las imágenes: un borde casi horizontal ahora cruza cada fila de muestras en un punto distinto, de modo que en lugar de voltear una fila de golpe, entrega su cobertura gradualmente, muestra a muestra, fila a fila.', 'O dispersa las muestras al azar, cambiando las escaleras por un fino grano de ruido — a menudo el mejor trato, porque el ojo perdona el ruido antes que el patrón.', 'La versión refinada mantiene el azar pero impone una distancia mínima entre muestras — una dispersión sin grumos ni desiertos: un patrón de disco de Poisson.', 'O parte la diferencia: mantén la rejilla, pero desplaza cada muestra de su centro al azar.', 'Cada patrón es una apuesta sobre qué mentira perdonará mejor el ojo — un patrón tenue, o un ruido tenue.'], ['Lo que hace del supermuestreo la referencia es que nada queda exento.', 'Cada otro método de esta sección elige un campo de batalla: los bordes, la imagen terminada, o el tiempo.', 'El supermuestreo calcula la imagen a la tasa más fina, así que todo lo que puede aliasarse se muestrea: la silueta, el tejido de una textura, el destello de un brillo, la barandilla que de otro modo parpadearía entrando y saliendo.', 'Por eso las técnicas nuevas todavía se juzgan contra una imagen supermuestreada: muéstrame que igualas la respuesta de fuerza bruta.', 'No es la perfección — un borde lleva detalle más fino que cualquier rejilla finita, así que el plegado nunca llega a cero.', 'Pero el residuo se reduce con cada duplicación, y se reduce en todas partes a la vez.', 'Incluso calma el arrastre del episodio ciento nueve — no recordando nada, sino porque la respuesta de cada fotograma es un promedio de muchas, así que los fotogramas consecutivos discrepan mucho menos.'], ['Entonces llega la factura.', 'Cuatro muestras por píxel significan cuatro veces el búfer de imagen, cuatro veces el tráfico de memoria, y el coste del sombreado pagado en cada muestra, incluidos los vastos interiores de triángulos donde una sola respuesta habría bastado.', 'Ponle números: un fotograma 4K ya contiene más de ocho millones de píxeles.', 'Supermuestrearlo cuatro veces y el hardware está haciendo malabares con unos treinta y tres millones de muestras, cada una con color y profundidad, antes de que la pantalla vea nada.', 'El renderizado fuera de línea paga la factura con gusto; un fotograma de cine tiene horas.', 'El renderizado en tiempo real, en su mayoría, no puede.', 'Así que apareció un compromiso: el supermuestreo adaptativo.', 'Toma unas pocas muestras; donde coinciden, detente — el píxel está resuelto; donde discrepan, hay un borde presente, así que gasta más.', 'Gasta el presupuesto donde vive el aliasing.', 'El próximo episodio es lo que pasó cuando el hardware aprendió ese truco — y aprendió a dejar de sombrear cada muestra: MSAA.']]

IT = [['Il supercampionamento è la cura che non chiede alcuna astuzia.', 'Se un campione per pixel è troppo poco, prendine di più: quattro, otto, sedici domande dentro ogni pixel, ciascuna con risposta completa — geometria, texture, ombreggiatura, tutto — e poi fai la media nel colore del pixel.', "Un bordo che copre un quarto del pixel si dichiara onestamente: un campione su quattro cade oltre, e il pixel riceve un quarto di dose del colore dell'altro lato.", "In pratica indossa un costume più semplice: renderizza la scena al doppio della larghezza e al doppio dell'altezza — quattro volte i pixel — poi riducila allo schermo.", "Capisci cos'è ogni campione: non un'occhiata, non una scorciatoia — un rendering completo in miniatura.", "Il triangolo viene testato, la texture viene letta, l'illuminazione viene calcolata — l'intera pipeline, in quel punto, per quel punto.", 'È noto con le sue iniziali, SSAA, e con il nome più antico, anti-aliasing a scena intera.', "È semplicemente l'aspetto reale dell'immagine, campionata come si deve."], ['Dove si collocano i campioni extra conta quasi quanto quanti sono.', 'La scelta pigra è una griglia regolare — dividi il pixel in quadrati, campiona ogni centro — e funziona, finché un bordo non corre quasi parallelo alla griglia e le scale tornano in miniatura.', 'Ruota la griglia, in modo che nessuna fila di campioni si allinei con i bordi delle immagini: un bordo quasi orizzontale ora incrocia ogni fila di campioni in un punto diverso, così invece di ribaltare una fila in una volta, cede la sua copertura gradualmente, campione per campione, fila per fila.', "Oppure spargile a caso, scambiando le scale con una fine grana di rumore — spesso l'affare migliore, perché l'occhio perdona il rumore prima dei motivi.", 'La versione raffinata mantiene la casualità ma impone una distanza minima tra i campioni — una dispersione senza grumi né deserti: uno schema a disco di Poisson.', 'Oppure dividi la differenza: tieni la griglia, ma sposta ogni campione dal suo centro a caso.', "Ogni schema è una scommessa su quale bugia l'occhio perdonerà di più — un motivo leggero, o un rumore leggero."], ['Ciò che rende il supercampionamento il riferimento è che nulla è esente.', "Ogni altro metodo in questa sezione sceglie un campo di battaglia: i bordi, l'immagine finita, o il tempo.", "Il supercampionamento calcola l'immagine alla frequenza più fine, così tutto ciò che può aliasare viene campionato: la sagoma, la trama di una texture, lo scintillio di un riflesso, la ringhiera che altrimenti lampeggerebbe entrando e uscendo.", "Ecco perché le tecniche nuove vengono ancora giudicate contro un'immagine supercampionata: mostrami che eguagli la risposta a forza bruta.", 'Non è la perfezione — un bordo porta dettaglio più fine di qualsiasi griglia finita, quindi il ripiegamento non raggiunge mai lo zero.', 'Ma il residuo si riduce a ogni raddoppio, e si riduce ovunque allo stesso tempo.', "Calma persino lo strisciamento dell'episodio centonove — non ricordando nulla, ma perché la risposta di ogni fotogramma è una media di molte, così i fotogrammi consecutivi discordano molto meno."], ['Poi arriva la fattura.', "Quattro campioni per pixel significano quattro volte il framebuffer, quattro volte il traffico di memoria, e il costo dell'ombreggiatura pagato a ogni campione, compresi i vasti interni dei triangoli dove una sola risposta sarebbe bastata.", 'Mettiamoci i numeri: un fotogramma 4K contiene già più di otto milioni di pixel.', "Supercampionalo quattro volte e l'hardware si destreggia con circa trentatré milioni di campioni, ciascuno con colore e profondità, prima che lo schermo veda qualcosa.", 'Il rendering offline paga la fattura volentieri; un fotogramma di film ha ore.', 'Il rendering in tempo reale, per lo più, non può.', 'Così è apparso un compromesso: il supercampionamento adattivo.', 'Prendi pochi campioni; dove concordano, fermati — il pixel è risolto; dove discordano, è presente un bordo, quindi spendine di più.', "Spendi il budget dove vive l'aliasing.", "Il prossimo episodio è ciò che accadde quando l'hardware imparò quel trucco — e imparò a smettere di ombreggiare ogni campione: MSAA."]]

PT_BR = [['A supersamostragem é a cura que não pede nenhuma esperteza.', 'Se uma amostra por pixel é pouco demais, pegue mais: quatro, oito, dezesseis perguntas dentro de cada pixel, cada uma respondida por completo — geometria, texturas, sombreamento, tudo — e depois tire a média na cor do pixel.', 'Uma aresta que cobre um quarto do pixel se declara honestamente: uma amostra em quatro cai além dela, e o pixel recebe um quarto da dose da cor do outro lado.', 'Na prática, ela veste uma fantasia mais simples: renderize a cena com o dobro da largura e o dobro da altura — quatro vezes os pixels — e depois encolha para a tela.', 'Entenda o que é cada amostra: não uma espiada, não um atalho — uma renderização completa em miniatura.', 'O triângulo é testado, a textura é lida, a iluminação é calculada — o pipeline inteiro, naquele ponto, para aquele ponto.', 'Ela é conhecida pelas iniciais, SSAA, e pelo nome mais antigo, anti-aliasing de cena inteira.', 'É simplesmente a aparência real da imagem, amostrada como deve ser.'], ['Onde as amostras extras se sentam importa quase tanto quanto quantas são.', 'A escolha preguiçosa é uma grade regular — divida o pixel em quadrados, amostre cada centro — e funciona, até que uma aresta corra quase paralela à grade e as escadas voltem em miniatura.', 'Gire a grade, para que nenhuma fileira de amostras se alinhe com as arestas das imagens: uma aresta quase horizontal agora cruza cada fileira de amostras em um ponto diferente, de modo que, em vez de virar uma fileira de uma vez, ela entrega sua cobertura gradualmente, amostra por amostra, fileira por fileira.', 'Ou espalhe-as ao acaso, trocando as escadas por um grão fino de ruído — muitas vezes o melhor negócio, porque o olho perdoa o ruído antes do padrão.', 'A versão refinada mantém o acaso, mas impõe uma distância mínima entre as amostras — uma dispersão sem aglomerados nem desertos: um padrão de disco de Poisson.', 'Ou divida a diferença: mantenha a grade, mas desloque cada amostra do seu centro ao acaso.', 'Cada padrão é uma aposta sobre qual mentira o olho vai perdoar mais — um padrão leve, ou um ruído leve.'], ['O que faz da supersamostragem a referência é que nada fica isento.', 'Cada outro método desta seção escolhe um campo de batalha: as arestas, a imagem pronta, ou o tempo.', 'A supersamostragem calcula a imagem na taxa mais fina, então tudo o que pode sofrer aliasing é amostrado: a silhueta, a trama de uma textura, o brilho de um destaque, o corrimão que, de outro modo, piscaria entrando e saindo.', 'É por isso que técnicas novas ainda são julgadas contra uma imagem supersamostrada: mostre-me que você iguala a resposta da força bruta.', 'Não é a perfeição — uma aresta carrega detalhe mais fino que qualquer grade finita, então a dobra nunca chega a zero.', 'Mas o resíduo encolhe a cada duplicação, e encolhe em todos os lugares ao mesmo tempo.', 'Ela até acalma o rastejamento do episódio cento e nove — não por se lembrar de nada, mas porque a resposta de cada quadro é uma média de muitas, então quadros consecutivos discordam bem menos.'], ['Então chega a conta.', 'Quatro amostras por pixel significam quatro vezes o framebuffer, quatro vezes o tráfego de memória, e o custo do sombreamento pago em cada amostra, incluindo os vastos interiores de triângulos onde uma única resposta teria bastado.', 'Coloque números nisso: um quadro 4K já guarda mais de oito milhões de pixels.', 'Supersamostre-o quatro vezes e o hardware está fazendo malabarismo com uns trinta e três milhões de amostras, cada uma carregando cor e profundidade, antes que a tela veja qualquer coisa.', 'A renderização offline paga a conta com prazer; um quadro de filme tem horas.', 'A renderização em tempo real, na maioria das vezes, não consegue.', 'Então surgiu um meio-termo: a supersamostragem adaptativa.', 'Pegue algumas amostras; onde elas concordam, pare — o pixel está resolvido; onde discordam, há uma aresta presente, então gaste mais.', 'Gaste o orçamento onde o aliasing mora.', 'O próximo episódio é o que aconteceu quando o hardware aprendeu esse truque — e aprendeu a parar de sombrear cada amostra: MSAA.']]

ZH = [['超级采样是那种不需要任何小聪明的解法。', '如果每个像素一个样本太少，那就多取一些：每个像素里问四次、八次、十六次，每次都完整作答——几何、纹理、着色，一切——然后把答案平均成像素的颜色。', '一条覆盖像素四分之一的边会诚实地报告：四个样本中有一个落到它的另一侧，像素便取下对侧颜色的四分之一剂量。', '在实践中，它穿着更简单的外衣：把场景以双倍宽度和双倍高度渲染——四倍的像素——然后缩小到屏幕。', '要理解每个样本是什么：不是瞥一眼，不是走捷径——而是一次完整的微型渲染。', '三角形被测试，纹理被读取，光照被计算——整条管线，在那个点，为那个点。', '它以首字母缩写为人所知，SSAA，以及更古老的名字——全场景抗锯齿。', '它就是画面本来的样子，被正确地采样。'], ['额外的样本坐在哪里，几乎和有多少个一样重要。', '懒惰的选择是规则网格——把像素切成方块，采样每个中心——它行之有效，直到一条边几乎与网格平行，阶梯以微型版卷土重来。', '旋转网格，让任何一排样本都不与画面的边对齐：一条近乎水平的边如今在不同位置穿过每一排样本，于是它不再一次性翻转整排，而是逐个样本、逐排地逐渐交出它的覆盖率。', '或者把它们随机散布，用阶梯换来一层细密的噪声颗粒——这往往是更划算的交易，因为眼睛原谅噪声比原谅图案更快。', '精炼版保留随机性，但强制样本之间的最小距离——一种散布，没有团块也没有荒漠：泊松盘图案。', '或者折中：保留网格，但把每个样本从中心随机挪开。', '每种图案都是一个赌注，赌眼睛最不介意哪种谎言——淡淡的图案，还是淡淡的噪声。'], ['超级采样之所以是参照标准，是因为没有任何东西可以豁免。', '本节的每种其他方法都选择了一个战场：边缘，成品图，或者时间。', '超级采样以更精细的速率计算画面，所以一切可能混叠的东西都会被采样：轮廓、纹理的编织、高光的闪烁、那道若不这样就会忽隐忽现的栏杆。', '这就是为什么新技术仍要拿超级采样图来评判：让我看看你能与蛮力答案相匹敌。', '它不是完美——一条边携带的细节比任何有限网格都更精细，所以折叠永远不会归零。', '但残余会随着每一次翻倍而缩小，而且是在所有地方同时缩小。', '它甚至能平息第一百零九集里的爬行——不是靠记住任何东西，而是因为每一帧的答案是许多样本的平均，所以连续帧之间的分歧远小得多。'], ['然后账单来了。', '每像素四个样本意味着四倍的帧缓冲、四倍的内存流量，以及在每个样本上支付的着色成本，包括那些一个答案就足够了的广阔三角形内部。', '给它算笔账：一帧 4K 画面已经容纳了超过八百万个像素。', '把它四倍超级采样，硬件就要在屏幕看到任何东西之前，同时处理大约三千三百万个样本，每个都携带颜色和深度。', '离线渲染乐意支付这笔账单；一帧电影画面有几个小时。', '实时渲染大多做不到。', '于是出现了一个折中：自适应超级采样。', '先取几个样本；在它们一致的地方停下——像素已经确定了；在它们不一致的地方，那里有边缘，就在那里多花一些。', '把预算花在混叠所在的地方。', '下一集讲的是硬件学会了这一招之后发生的事——并学会了不再为每个样本着色：MSAA。']]

PA = [['ਸੁਪਰਸੈਂਪਲਿੰਗ ਉਹ ਇਲਾਜ ਹੈ ਜੋ ਕੋਈ ਚਾਲਾਕੀ ਨਹੀਂ ਮੰਗਦਾ।', 'ਜੇ ਇੱਕ ਪਿਕਸਲ ਲਈ ਇੱਕ ਸੈਂਪਲ ਬਹੁਤ ਘੱਟ ਹੈ, ਤਾਂ ਹੋਰ ਲਓ: ਹਰ ਪਿਕਸਲ ਦੇ ਅੰਦਰ ਚਾਰ, ਅੱਠ, ਸੋਲਾਂ ਸਵਾਲ, ਹਰ ਇੱਕ ਦਾ ਪੂਰਾ ਜਵਾਬ — ਜਿਓਮੈਟਰੀ, ਟੈਕਸਚਰ, ਸ਼ੇਡਿੰਗ, ਸਭ ਕੁਝ — ਅਤੇ ਫਿਰ ਜਵਾਬਾਂ ਦਾ ਔਸਤ ਪਿਕਸਲ ਦੇ ਰੰਗ ਵਿੱਚ ਕੱਢੋ।', 'ਇੱਕ ਕਿਨਾਰਾ ਜੋ ਪਿਕਸਲ ਦਾ ਇੱਕ ਚੌਥਾਈ ਹਿੱਸਾ ਢੱਕਦਾ ਹੈ, ਆਪਣੇ ਆਪ ਨੂੰ ਇਮਾਨਦਾਰੀ ਨਾਲ ਦੱਸਦਾ ਹੈ: ਚਾਰ ਵਿੱਚੋਂ ਇੱਕ ਸੈਂਪਲ ਇਸ ਤੋਂ ਪਾਰ ਪੈਂਦਾ ਹੈ, ਅਤੇ ਪਿਕਸਲ ਦੂਜੇ ਪਾਸੇ ਦੇ ਰੰਗ ਦੀ ਇੱਕ ਚੌਥਾਈ ਖੁਰਾਕ ਲੈਂਦਾ ਹੈ।', "ਅਮਲ ਵਿੱਚ ਇਹ ਸੌਖਾ ਪਹਿਰਾਵਾ ਪਾਉਂਦਾ ਹੈ: ਦ੍ਰਿਸ਼ ਨੂੰ ਦੁੱਗਣੀ ਚੌੜਾਈ ਅਤੇ ਦੁੱਗਣੀ ਉਚਾਈ 'ਤੇ ਰੈਂਡਰ ਕਰੋ — ਚਾਰ ਗੁਣਾ ਪਿਕਸਲ — ਫਿਰ ਇਸਨੂੰ ਸਕ੍ਰੀਨ ਤੱਕ ਸੁੰਗੜਾਓ।", 'ਸਮਝੋ ਕਿ ਹਰ ਸੈਂਪਲ ਕੀ ਹੈ: ਝਾਤ ਨਹੀਂ, ਸ਼ਾਰਟਕੱਟ ਨਹੀਂ — ਇੱਕ ਪੂਰਾ ਛੋਟਾ ਰੈਂਡਰ।', "ਤਿਕੋਣ ਪਰਖਿਆ ਜਾਂਦਾ ਹੈ, ਟੈਕਸਚਰ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ, ਰੋਸ਼ਨੀ ਗਿਣੀ ਜਾਂਦੀ ਹੈ — ਪੂਰੀ ਪਾਈਪਲਾਈਨ, ਉਸ ਬਿੰਦੂ 'ਤੇ, ਉਸ ਬਿੰਦੂ ਲਈ।", 'ਇਹ ਆਪਣੇ ਆਦਿ-ਅੱਖਰਾਂ ਨਾਲ ਜਾਣਿਆ ਜਾਂਦਾ ਹੈ, SSAA, ਅਤੇ ਪੁਰਾਣੇ ਨਾਮ ਨਾਲ, ਪੂਰਾ-ਦ੍ਰਿਸ਼ ਐਂਟੀ-ਅਲਾਇਸਿੰਗ।', 'ਇਹ ਬਸ ਤਸਵੀਰ ਦੀ ਅਸਲੀ ਦਿੱਖ ਹੈ, ਸਹੀ ਤਰ੍ਹਾਂ ਸੈਂਪਲ ਕੀਤੀ ਹੋਈ।'], ['ਵਾਧੂ ਸੈਂਪਲ ਕਿੱਥੇ ਬੈਠਦੇ ਹਨ, ਇਹ ਲਗਭਗ ਓਨਾ ਹੀ ਮਾਇਨੇ ਰੱਖਦਾ ਹੈ ਜਿੰਨਾ ਇਹ ਕਿ ਉਹ ਕਿੰਨੇ ਹਨ।', 'ਆਲਸੀ ਚੋਣ ਇੱਕ ਨਿਯਮਤ ਗਰਿੱਡ ਹੈ — ਪਿਕਸਲ ਨੂੰ ਵਰਗਾਂ ਵਿੱਚ ਵੰਡੋ, ਹਰ ਕੇਂਦਰ ਨੂੰ ਸੈਂਪਲ ਕਰੋ — ਅਤੇ ਇਹ ਕੰਮ ਕਰਦਾ ਹੈ, ਜਦ ਤੱਕ ਕੋਈ ਕਿਨਾਰਾ ਗਰਿੱਡ ਦੇ ਲਗਭਗ ਸਮਾਨਾਂਤਰ ਨਹੀਂ ਦੌੜਦਾ ਅਤੇ ਪੌੜੀਆਂ ਛੋਟੇ ਰੂਪ ਵਿੱਚ ਵਾਪਸ ਨਹੀਂ ਆਉਂਦੀਆਂ।', "ਗਰਿੱਡ ਨੂੰ ਘੁਮਾਓ, ਤਾਂ ਜੋ ਸੈਂਪਲਾਂ ਦੀ ਕੋਈ ਕਤਾਰ ਤਸਵੀਰਾਂ ਦੇ ਕਿਨਾਰਿਆਂ ਨਾਲ ਨਾ ਮਿਲੇ: ਇੱਕ ਲਗਭਗ-ਖਿਤਿਜੀ ਕਿਨਾਰਾ ਹੁਣ ਸੈਂਪਲਾਂ ਦੀ ਹਰ ਕਤਾਰ ਨੂੰ ਵੱਖਰੇ ਬਿੰਦੂ 'ਤੇ ਪਾਰ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਪੂਰੀ ਕਤਾਰ ਨੂੰ ਇੱਕੋ ਵਾਰ ਪਲਟਣ ਦੀ ਬਜਾਏ, ਇਹ ਆਪਣੀ ਕਵਰੇਜ ਹੌਲੀ-ਹੌਲੀ ਸੌਂਪਦਾ ਹੈ, ਸੈਂਪਲ ਦਰ ਸੈਂਪਲ, ਕਤਾਰ ਦਰ ਕਤਾਰ।", 'ਜਾਂ ਉਹਨਾਂ ਨੂੰ ਬੇਤਰਤੀਬ ਖਿਲਾਰੋ, ਪੌੜੀਆਂ ਨੂੰ ਸ਼ੋਰ ਦੇ ਬਾਰੀਕ ਦਾਣੇ ਨਾਲ ਬਦਲਦੇ ਹੋਏ — ਅਕਸਰ ਬਿਹਤਰ ਸੌਦਾ, ਕਿਉਂਕਿ ਅੱਖ ਪੈਟਰਨ ਤੋਂ ਪਹਿਲਾਂ ਸ਼ੋਰ ਨੂੰ ਮਾਫ਼ ਕਰਦੀ ਹੈ।', 'ਸੁਧਰਿਆ ਸੰਸਕਰਣ ਬੇਤਰਤੀਬੀ ਨੂੰ ਰੱਖਦਾ ਹੈ ਪਰ ਸੈਂਪਲਾਂ ਵਿਚਕਾਰ ਘੱਟੋ-ਘੱਟ ਦੂਰੀ ਲਾਗੂ ਕਰਦਾ ਹੈ — ਇੱਕ ਖਿਲਾਰ ਜਿਸ ਵਿੱਚ ਨਾ ਝੁੰਡ ਹਨ ਨਾ ਮਾਰੂਥਲ: ਇੱਕ ਪੋਇਸਨ ਡਿਸਕ ਨਮੂਨਾ।', 'ਜਾਂ ਫਰਕ ਨੂੰ ਵੰਡੋ: ਗਰਿੱਡ ਰੱਖੋ, ਪਰ ਹਰ ਸੈਂਪਲ ਨੂੰ ਇਸ ਦੇ ਕੇਂਦਰ ਤੋਂ ਬੇਤਰਤੀਬ ਹਟਾਓ।', 'ਹਰ ਨਮੂਨਾ ਇੱਕ ਸੱਟਾ ਹੈ ਕਿ ਅੱਖ ਕਿਸ ਝੂਠ ਨੂੰ ਸਭ ਤੋਂ ਘੱਟ ਮੰਨੇਗੀ — ਇੱਕ ਹਲਕਾ ਨਮੂਨਾ, ਜਾਂ ਇੱਕ ਹਲਕਾ ਸ਼ੋਰ।'], ['ਜੋ ਗੱਲ ਸੁਪਰਸੈਂਪਲਿੰਗ ਨੂੰ ਹਵਾਲਾ ਬਣਾਉਂਦੀ ਹੈ ਉਹ ਇਹ ਹੈ ਕਿ ਕੁਝ ਵੀ ਛੋਟ ਨਹੀਂ ਪਾਉਂਦਾ।', 'ਇਸ ਭਾਗ ਦੀ ਹਰ ਹੋਰ ਵਿਧੀ ਇੱਕ ਲੜਾਈ ਦਾ ਮੈਦਾਨ ਚੁਣਦੀ ਹੈ — ਕਿਨਾਰੇ, ਜਾਂ ਮੁਕੰਮਲ ਤਸਵੀਰ, ਜਾਂ ਸਮਾਂ।', "ਸੁਪਰਸੈਂਪਲਿੰਗ ਤਸਵੀਰ ਨੂੰ ਬਾਰੀਕ ਦਰ 'ਤੇ ਗਿਣਦਾ ਹੈ, ਇਸ ਲਈ ਜੋ ਕੁਝ ਵੀ ਅਲਾਇਸ ਹੋ ਸਕਦਾ ਹੈ ਉਹ ਸੈਂਪਲ ਹੁੰਦਾ ਹੈ: ਰੂਪ-ਰੇਖਾ, ਇੱਕ ਟੈਕਸਚਰ ਦੀ ਬੁਣਤੀ, ਇੱਕ ਹਾਈਲਾਈਟ ਦੀ ਚਮਕ, ਉਹ ਰੇਲਿੰਗ ਜੋ ਨਹੀਂ ਤਾਂ ਝਪਕਦੀ ਰਹਿੰਦੀ।", 'ਇਹੀ ਕਾਰਨ ਹੈ ਕਿ ਨਵੀਆਂ ਤਕਨੀਕਾਂ ਨੂੰ ਅਜੇ ਵੀ ਇੱਕ ਸੁਪਰਸੈਂਪਲ ਤਸਵੀਰ ਦੇ ਵਿਰੁੱਧ ਪਰਖਿਆ ਜਾਂਦਾ ਹੈ: ਮੈਨੂੰ ਦਿਖਾਓ ਕਿ ਤੁਸੀਂ ਜ਼ਬਰਦਸਤੀ ਜਵਾਬ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹੋ।', 'ਇਹ ਸੰਪੂਰਨਤਾ ਨਹੀਂ ਹੈ — ਇੱਕ ਕਿਨਾਰਾ ਕਿਸੇ ਵੀ ਸੀਮਤ ਗਰਿੱਡ ਨਾਲੋਂ ਬਾਰੀਕ ਵੇਰਵਾ ਰੱਖਦਾ ਹੈ, ਇਸ ਲਈ ਫੋਲਡਿੰਗ ਕਦੇ ਵੀ ਜ਼ੀਰੋ ਤੱਕ ਨਹੀਂ ਪਹੁੰਚਦੀ।', 'ਪਰ ਰਹਿੰਦ-ਖੂੰਹਦ ਹਰ ਦੁੱਗਣੇ ਹੋਣ ਨਾਲ ਸੁੰਗੜਦੀ ਹੈ, ਅਤੇ ਇਹ ਹਰ ਥਾਂ ਇੱਕੋ ਵਾਰ ਸੁੰਗੜਦੀ ਹੈ।', 'ਇਹ ਇੱਕ ਸੌ ਨੌਵੇਂ ਐਪੀਸੋਡ ਦੀ ਰੀਂਗਣ ਨੂੰ ਵੀ ਸ਼ਾਂਤ ਕਰਦਾ ਹੈ — ਕੁਝ ਯਾਦ ਰੱਖਣ ਕਰਕੇ ਨਹੀਂ, ਸਗੋਂ ਇਸ ਲਈ ਕਿਉਂਕਿ ਹਰ ਫਰੇਮ ਦਾ ਜਵਾਬ ਕਈਆਂ ਦਾ ਔਸਤ ਹੈ, ਇਸ ਲਈ ਲਗਾਤਾਰ ਫਰੇਮ ਬਹੁਤ ਘੱਟ ਅਸਹਿਮਤ ਹੁੰਦੇ ਹਨ।'], ['ਫਿਰ ਇਨਵੌਇਸ ਆਉਂਦੀ ਹੈ।', "ਇੱਕ ਪਿਕਸਲ ਲਈ ਚਾਰ ਸੈਂਪਲਾਂ ਦਾ ਮਤਲਬ ਹੈ ਚਾਰ ਗੁਣਾ ਫਰੇਮਬਫ਼ਰ, ਚਾਰ ਗੁਣਾ ਮੈਮੋਰੀ ਟ੍ਰੈਫਿਕ, ਅਤੇ ਹਰ ਸੈਂਪਲ 'ਤੇ ਅਦਾ ਕੀਤੀ ਸ਼ੇਡਿੰਗ ਲਾਗਤ, ਉਹਨਾਂ ਵਿਸ਼ਾਲ ਤਿਕੋਣ ਅੰਦਰਲਿਆਂ ਸਮੇਤ ਜਿੱਥੇ ਇੱਕ ਜਵਾਬ ਕਾਫ਼ੀ ਹੁੰਦਾ।", "ਇਸ 'ਤੇ ਅੰਕੜੇ ਲਾਓ: ਇੱਕ 4K ਫਰੇਮ ਪਹਿਲਾਂ ਹੀ ਅੱਠ ਮਿਲੀਅਨ ਤੋਂ ਵੱਧ ਪਿਕਸਲ ਰੱਖਦਾ ਹੈ।", 'ਇਸ ਨੂੰ ਚਾਰ ਤਰੀਕਿਆਂ ਨਾਲ ਸੁਪਰਸੈਂਪਲ ਕਰੋ ਅਤੇ ਹਾਰਡਵੇਅਰ ਲਗਭਗ ਤੇਤੀ ਮਿਲੀਅਨ ਸੈਂਪਲਾਂ ਨਾਲ ਜੂਝ ਰਿਹਾ ਹੈ, ਹਰ ਇੱਕ ਰੰਗ ਅਤੇ ਡੂੰਘਾਈ ਲੈ ਕੇ, ਸਕ੍ਰੀਨ ਦੇ ਕੁਝ ਵੇਖਣ ਤੋਂ ਪਹਿਲਾਂ।', 'ਔਫਲਾਈਨ ਰੈਂਡਰਿੰਗ ਖੁਸ਼ੀ ਨਾਲ ਬਿੱਲ ਅਦਾ ਕਰਦੀ ਹੈ; ਇੱਕ ਫਿਲਮ ਫਰੇਮ ਕੋਲ ਘੰਟੇ ਹੁੰਦੇ ਹਨ।', 'ਰੀਅਲ-ਟਾਈਮ ਰੈਂਡਰਿੰਗ ਜ਼ਿਆਦਾਤਰ ਨਹੀਂ ਕਰ ਸਕਦੀ।', 'ਇਸ ਲਈ ਇੱਕ ਸਮਝੌਤਾ ਆਇਆ: ਅਨੁਕੂਲ ਸੁਪਰਸੈਂਪਲਿੰਗ।', 'ਕੁਝ ਸੈਂਪਲ ਲਓ; ਜਿੱਥੇ ਉਹ ਸਹਿਮਤ ਹੁੰਦੇ ਹਨ, ਰੁਕੋ — ਪਿਕਸਲ ਨਿਪਟ ਗਿਆ ਹੈ; ਜਿੱਥੇ ਉਹ ਅਸਹਿਮਤ ਹੁੰਦੇ ਹਨ, ਕੋਈ ਕਿਨਾਰਾ ਮੌਜੂਦ ਹੈ, ਇਸ ਲਈ ਹੋਰ ਖਰਚੋ।', 'ਬਜਟ ਉੱਥੇ ਖਰਚੋ ਜਿੱਥੇ ਅਲਾਇਸਿੰਗ ਰਹਿੰਦੀ ਹੈ।', 'ਅਗਲਾ ਐਪੀਸੋਡ ਉਹ ਹੈ ਜੋ ਉਦੋਂ ਹੋਇਆ ਜਦੋਂ ਹਾਰਡਵੇਅਰ ਨੇ ਉਹ ਚਾਲ ਸਿੱਖ ਲਈ — ਅਤੇ ਹਰ ਸੈਂਪਲ ਨੂੰ ਸ਼ੇਡ ਕਰਨਾ ਬੰਦ ਕਰਨਾ ਸਿੱਖ ਲਿਆ: MSAA।']]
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
        with open(os.path.join(SUBS, f"supersampling.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "supersampling.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Blunt Cure', 2: 'Where the Samples Sit', 3: 'The Reference', 4: 'The Bill'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Supersampling ({NAMES[lang]})",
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
