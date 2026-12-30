"""Subtitles for the Hardware Image Codecs (DXT/ASTC) episode — What is Hardware Image Codecs (DXT/ASTC)?

Created Dec 21, 2026, with the episode (Ep47 of the 108-episode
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

Outputs: subtitles/hardware-image-codecs.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/hardware-image-codecs.en.studio.srt (English, pre-shifted by the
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




FR = [["Tous les formats d'image vus jusqu'ici étaient des formats de fichier.", "Un JPEG ou un PNG se trouve sur le disque, et avant que le GPU puisse l'utiliser, le CPU décode toute l'image en texels ordinaires.", "Un fichier est lu une seule fois, dans l'ordre.", 'Une texture ne se lit pas de cette façon.', "Un shader demande un texel maintenant — n'importe quel texel, choisi par la perspective et le mouvement — et le filtrage a aussi besoin des voisins.", 'Personne ne sait quel texel viendra ensuite, et personne ne peut attendre que toute une image soit décodée.', 'Le GPU le refuse donc.', "Ses propres codecs d'image fonctionnent dans l'autre sens : la texture n'est jamais décodée en mémoire du tout.", "Elle reste compressée sur la carte, et le matériel décode uniquement le morceau qu'il touche, au moment où il le touche.", "La compression cesse d'être quelque chose que l'on défait avant le vrai travail : elle devient la forme dans laquelle vit la texture, et les économies se paient en mémoire et en bande passante."], ["Cette seule exigence — n'importe quel texel, tout de suite — dicte toute la conception.", "Découpez l'image en petits blocs, quatre texels par quatre, chacun compressé séparément, sans l'aide de ses voisins.", "Donnez ensuite à chaque bloc exactement le même nombre de bits, qu'il contienne un ciel plat ou un visage.", "Une taille fixe est ce qui permet l'accès aléatoire : le matériel trouve n'importe quel bloc avec une arithmétique simple, et décode ce bloc seul.", "Rien d'autre n'est touché.", "Il n'y a aucun flux à rembobiner, aucun historique à reconstruire, aucune dépendance à ce qui a été échantillonné un instant plus tôt.", "Le prix est l'honnêteté sur la qualité : un bloc difficile ne peut pas emprunter de bits à un bloc facile, donc le débit ne s'adapte jamais à l'image.", "Ce que le concepteur contrôle, c'est la façon dont les bits fixes sont dépensés à l'intérieur du bloc — et la réponse la plus ancienne façonne toute la famille.", 'Elle ne stocke presque rien, et reconstruit le reste par mélange.'], ['Les formats DXT — BC1 à BC3 dans DirectX, nés sous le nom de S3 Texture Compression — dépensent leurs bits de cette façon.', 'Prenez BC1 : soixante-quatre bits pour le bloc de quatre par quatre.', "Deux couleurs d'extrémité sont stockées telles quelles, à seize bits chacune, cinq pour le rouge, six pour le vert, cinq pour le bleu.", 'Les seize autres texels ne sont pas stockés du tout.', "Chacun reçoit un code de deux bits choisissant un point sur la ligne entre les extrémités — une extrémité elle-même, ou l'un des deux mélanges entre les deux.", "Quatre couleurs, reconstruites à partir de deux : quatre bits par texel, huit fois plus petit que la texture de trente-deux bits qu'elle remplace.", "Besoin d'alpha, et BC2 et BC3 doublent le bloc à cent vingt-huit bits pour la transparence.", 'Le même tour tourne ensuite de côté : BC4 compresse un seul canal, BC5 deux, chacun avec ses propres extrémités et ses propres codes — la forme qui a rendu les cartes de normales peu coûteuses.', 'Une ligne, deux extrémités, un code par texel.', 'Tout ce qui suit est du raffinement.'], ["ASTC, développé par Arm et AMD et adopté par Khronos, demande ce qui se passe si le bloc cesse d'être de quatre par quatre.", 'Le bloc coûte toujours cent vingt-huit bits — cela ne change jamais.', "Ce qui change, c'est le nombre de texels que ces bits doivent couvrir.", "L'empreinte est un choix — quatre par quatre à l'extrémité la plus serrée, douze par douze à l'extrémité la plus lâche — et le débit suit : huit bits par texel, tombant à 0.89, à partir des mêmes cent vingt-huit bits.", "Le débit cesse d'être une propriété du format et devient un réglage tourné par texture.", "C'est la réponse du monde mobile, là où la bande passante est la plus rare — au cœur de OpenGL ES 3.2, une fonctionnalité optionnelle standard dans Vulkan.", 'La famille BC pour ordinateur de bureau a fait le pari inverse : quatre par quatre, et la totalité des cent vingt-huit bits dépensée pour la qualité.', "Et c'est là qu'intervient BC7."]]


ES = [['Todos los formatos de imagen hasta ahora eran formatos de archivo.', 'Un JPEG o un PNG está en el disco, y antes de que la GPU pueda usarlo, la CPU decodifica toda la imagen en texels simples.', 'Un archivo se lee una vez, en orden.', 'Una textura no se lee de esa manera.', 'Un shader pide un texel ahora — cualquier texel, elegido por la perspectiva y el movimiento — y el filtrado también necesita los vecinos.', 'Nadie sabe qué texel viene a continuación, y nadie puede esperar a que se decodifique una imagen completa.', 'Así que la GPU lo rechaza.', 'Sus propios códecs de imagen funcionan al revés: la textura nunca se decodifica en la memoria en absoluto.', 'Permanece comprimida en la tarjeta, y el hardware decodifica solo la parte que toca, en el momento en que la toca.', 'La compresión deja de ser algo que se deshace antes del trabajo real: se convierte en la forma en la que vive la textura, y el ahorro se paga en memoria y en ancho de banda.'], ['Esa única exigencia — cualquier texel, ahora mismo — dicta todo el diseño.', 'Corta la imagen en bloques pequeños, de cuatro texels por cuatro, cada uno comprimido por su cuenta, sin ayuda de sus vecinos.', 'Luego dale a cada bloque exactamente el mismo número de bits, ya contenga un cielo plano o una cara.', 'Un tamaño fijo es lo que compra el acceso aleatorio: el hardware encuentra cualquier bloque con aritmética simple, y decodifica solo ese bloque.', 'No se toca nada más.', 'No hay ningún flujo que rebobinar, ningún historial que reconstruir, ninguna dependencia de lo que se muestreó hace un momento.', 'El precio es la honestidad sobre la calidad: un bloque difícil no puede tomar bits prestados de uno fácil, así que la tasa nunca se adapta a la imagen.', 'Lo que controla el diseñador es cómo se gastan los bits fijos dentro del bloque — y la respuesta más antigua da forma a toda la familia.', 'Almacena casi nada, y reconstruye el resto mezclando.'], ['Los formatos DXT — BC1 a BC3 en DirectX, nacidos como S3 Texture Compression — gastan sus bits así.', 'Toma BC1: sesenta y cuatro bits para el bloque de cuatro por cuatro.', 'Dos colores extremos se almacenan directamente, con dieciséis bits cada uno, cinco para el rojo, seis para el verde, cinco para el azul.', 'Los otros dieciséis texels no se almacenan en absoluto.', 'Cada uno recibe un código de dos bits que elige un punto en la línea entre los extremos — un extremo en sí, o una de dos mezclas intermedias.', 'Cuatro colores, reconstruidos a partir de dos: cuatro bits por texel, ocho veces más pequeño que la textura de treinta y dos bits que reemplaza.', 'Necesitas alfa, y BC2 y BC3 duplican el bloque a ciento veintiocho bits para la transparencia.', 'El mismo truco luego gira de lado: BC4 comprime un solo canal, BC5 dos, cada uno con sus propios extremos y sus propios códigos — la forma que hizo baratos los mapas de normales.', 'Una línea, dos extremos, un código por texel.', 'Todo lo demás es refinamiento.'], ['ASTC, desarrollado por Arm y AMD y adoptado por Khronos, pregunta qué pasa si el bloque deja de ser de cuatro por cuatro.', 'El bloque sigue costando ciento veintiocho bits — eso nunca cambia.', 'Lo que cambia es cuántos texels deben cubrir esos bits.', 'La huella es una elección — cuatro por cuatro en el extremo más ajustado, doce por doce en el extremo más suelto — y la tasa sigue: ocho bits por texel, cayendo a 0.89, a partir de los mismos ciento veintiocho bits.', 'La tasa deja de ser una propiedad del formato y se convierte en un dial que se gira por textura.', 'Es la respuesta del mundo móvil, donde el ancho de banda es más escaso — núcleo en OpenGL ES 3.2, una característica opcional estándar en Vulkan.', 'La familia BC de escritorio hizo la apuesta opuesta: cuatro por cuatro, y los ciento veintiocho bits completos gastados en calidad.', 'Y ahí es donde entra BC7.']]


IT = [['Ogni formato di immagine finora era un formato di file.', "Un JPEG o un PNG sta sul disco, e prima che la GPU possa usarlo, la CPU decodifica l'intera immagine in semplici texel.", 'Un file viene letto una volta, in ordine.', 'Una texture non viene letta in quel modo.', 'Uno shader chiede un texel ora — qualsiasi texel, scelto dalla prospettiva e dal movimento — e il filtraggio ha bisogno anche dei vicini.', "Nessuno sa quale texel verrà dopo, e nessuno può aspettare che un'intera immagine venga decodificata.", 'Quindi la GPU lo rifiuta.', 'I suoi codec di immagine funzionano al contrario: la texture non viene mai decodificata in memoria.', "Resta compressa sulla scheda, e l'hardware decodifica solo il pezzo che tocca, nel momento in cui lo tocca.", 'La compressione smette di essere qualcosa che si annulla prima del lavoro vero: diventa la forma in cui vive la texture, e i risparmi si pagano in memoria e in larghezza di banda.'], ["Quell'unica esigenza — qualsiasi texel, proprio ora — detta l'intero progetto.", "Taglia l'immagine in piccoli blocchi, quattro texel per quattro, ciascuno compresso da solo, senza l'aiuto dei suoi vicini.", 'Poi dai a ogni blocco esattamente lo stesso numero di bit, che contenga un cielo piatto o un volto.', "Una dimensione fissa è ciò che compra l'accesso casuale: l'hardware trova qualsiasi blocco con una semplice aritmetica, e decodifica solo quel blocco.", "Nient'altro viene toccato.", "Non c'è nessun flusso da riavvolgere, nessuna storia da ricostruire, nessuna dipendenza da ciò che è stato campionato un momento fa.", "Il prezzo è l'onestà sulla qualità: un blocco difficile non può prendere in prestito bit da uno facile, quindi la velocità non si adatta mai all'immagine.", 'Ciò che il progettista controlla è come i bit fissi vengono spesi dentro il blocco — e la risposta più antica dà forma a tutta la famiglia.', 'Memorizza quasi nulla, e ricostruisce il resto mescolando.'], ['I formati DXT — da BC1 a BC3 in DirectX, nati come S3 Texture Compression — spendono i loro bit in questo modo.', 'Prendi BC1: sessantaquattro bit per il blocco quattro per quattro.', 'Due colori estremi vengono memorizzati direttamente, a sedici bit ciascuno, cinque per il rosso, sei per il verde, cinque per il blu.', 'Gli altri sedici texel non vengono memorizzati affatto.', 'Ognuno riceve un codice a due bit che sceglie un punto sulla linea tra gli estremi — un estremo stesso, o una delle due miscele intermedie.', 'Quattro colori, ricostruiti da due: quattro bit per texel, otto volte più piccolo della texture a trentadue bit che sostituisce.', "Serve l'alfa, e BC2 e BC3 raddoppiano il blocco a centoventotto bit per la trasparenza.", 'Lo stesso trucco poi si gira di lato: BC4 comprime un singolo canale, BC5 due, ciascuno con i propri estremi e i propri codici — la forma che ha reso economiche le mappe delle normali.', 'Una linea, due estremi, un codice per texel.', 'Tutto ciò che segue è raffinamento.'], ['ASTC, sviluppato da Arm e AMD e adottato da Khronos, chiede cosa succede se il blocco smette di essere quattro per quattro.', 'Il blocco costa ancora centoventotto bit — questo non cambia mai.', 'Ciò che cambia è quanti texel quei bit devono coprire.', "L'impronta è una scelta — quattro per quattro all'estremo più stretto, dodici per dodici all'estremo più largo — e la velocità segue: otto bit per texel, scendendo a 0.89, dagli stessi centoventotto bit.", 'La velocità smette di essere una proprietà del formato e diventa una manopola regolata per texture.', 'È la risposta del mondo mobile, dove la larghezza di banda è più scarsa — nucleo in OpenGL ES 3.2, una funzione opzionale standard in Vulkan.', 'La famiglia BC desktop ha fatto la scommessa opposta: quattro per quattro, e tutti i centoventotto bit spesi per la qualità.', 'Ed è qui che entra BC7.']]


PT_BR = [['Todos os formatos de imagem até agora eram formatos de arquivo.', 'Um JPEG ou um PNG fica no disco, e antes que a GPU possa usá-lo, a CPU decodifica a imagem inteira em texels simples.', 'Um arquivo é lido uma vez, em ordem.', 'Uma textura não é lida dessa maneira.', 'Um shader pede um texel agora — qualquer texel, escolhido pela perspectiva e pelo movimento — e a filtragem também precisa dos vizinhos.', 'Ninguém sabe qual texel vem a seguir, e ninguém pode esperar que uma imagem inteira seja decodificada.', 'Então a GPU recusa isso.', 'Seus próprios codecs de imagem funcionam ao contrário: a textura nunca é decodificada na memória.', 'Ela permanece compactada na placa, e o hardware decodifica apenas o pedaço que toca, no momento em que o toca.', 'A compactação deixa de ser algo que você desfaz antes do trabalho real: ela se torna a forma em que a textura vive, e a economia é paga em memória e em largura de banda.'], ['Essa única exigência — qualquer texel, agora mesmo — dita todo o projeto.', 'Corte a imagem em blocos pequenos, quatro texels por quatro, cada um compactado sozinho, sem ajuda dos vizinhos.', 'Depois dê a cada bloco exatamente o mesmo número de bits, seja um céu plano ou um rosto.', 'Um tamanho fixo é o que compra o acesso aleatório: o hardware encontra qualquer bloco com aritmética simples, e decodifica apenas aquele bloco.', 'Nada mais é tocado.', 'Não há fluxo para rebobinar, nenhum histórico para reconstruir, nenhuma dependência do que foi amostrado há um momento.', 'O preço é a honestidade sobre a qualidade: um bloco difícil não pode pegar bits emprestados de um fácil, então a taxa nunca se adapta à imagem.', 'O que o projetista controla é como os bits fixos são gastos dentro do bloco — e a resposta mais antiga dá forma a toda a família.', 'Ele armazena quase nada, e reconstrói o resto misturando.'], ['Os formatos DXT — BC1 a BC3 no DirectX, nascidos como S3 Texture Compression — gastam seus bits assim.', 'Veja o BC1: sessenta e quatro bits para o bloco de quatro por quatro.', 'Duas cores de extremidade são armazenadas diretamente, com dezesseis bits cada, cinco para o vermelho, seis para o verde, cinco para o azul.', 'Os outros dezesseis texels não são armazenados de forma alguma.', 'Cada um recebe um código de dois bits que escolhe um ponto na linha entre as extremidades — a própria extremidade, ou uma de duas misturas no meio.', 'Quatro cores, reconstruídas a partir de duas: quatro bits por texel, oito vezes menor que a textura de trinta e dois bits que ela substitui.', 'Precisa de alfa, e BC2 e BC3 dobram o bloco para cento e vinte e oito bits para a transparência.', 'O mesmo truque então vira de lado: BC4 compacta um único canal, BC5 dois, cada um com suas próprias extremidades e seus próprios códigos — a forma que tornou os mapas de normais baratos.', 'Uma linha, duas extremidades, um código por texel.', 'Tudo depois disso é refinamento.'], ['ASTC, desenvolvido pela Arm e pela AMD e adotado pelo Khronos, pergunta o que acontece se o bloco deixar de ser quatro por quatro.', 'O bloco ainda custa cento e vinte e oito bits — isso nunca muda.', 'O que muda é quantos texels esses bits precisam cobrir.', 'A área ocupada é uma escolha — quatro por quatro na extremidade mais apertada, doze por doze na extremidade mais solta — e a taxa segue: oito bits por texel, caindo para 0.89, a partir dos mesmos cento e vinte e oito bits.', 'A taxa deixa de ser uma propriedade do formato e se torna um botão ajustado por textura.', 'É a resposta do mundo móvel, onde a largura de banda é mais escassa — núcleo no OpenGL ES 3.2, um recurso opcional padrão no Vulkan.', 'A família BC para desktop fez a aposta oposta: quatro por quatro, e todos os cento e vinte e oito bits gastos com qualidade.', 'E é aí que entra o BC7.']]


PT_PT = [['Todos os formatos de imagem até agora eram formatos de ficheiro.', 'Um JPEG ou um PNG está no disco, e antes de a GPU o poder utilizar, a CPU descodifica a imagem inteira em texels simples.', 'Um ficheiro é lido uma vez, por ordem.', 'Uma textura não é lida dessa maneira.', 'Um shader pede um texel agora — qualquer texel, escolhido pela perspetiva e pelo movimento — e a filtragem também precisa dos vizinhos.', 'Ninguém sabe qual texel vem a seguir, e ninguém pode esperar que uma imagem inteira seja descodificada.', 'Por isso, a GPU recusa isso.', 'Os seus próprios codecs de imagem funcionam ao contrário: a textura nunca é descodificada na memória.', 'Permanece comprimida na placa, e o hardware descodifica apenas o pedaço em que toca, no momento em que lhe toca.', 'A compressão deixa de ser algo que se desfaz antes do trabalho real: torna-se a forma em que a textura vive, e a poupança paga-se em memória e em largura de banda.'], ['Essa única exigência — qualquer texel, agora mesmo — dita todo o desenho.', 'Corte a imagem em blocos pequenos, quatro texels por quatro, cada um comprimido sozinho, sem ajuda dos vizinhos.', 'Depois dê a cada bloco exatamente o mesmo número de bits, quer contenha um céu plano ou um rosto.', 'Um tamanho fixo é o que compra o acesso aleatório: o hardware encontra qualquer bloco com aritmética simples, e descodifica apenas esse bloco.', 'Nada mais é tocado.', 'Não há fluxo para rebobinar, nenhum histórico para reconstruir, nenhuma dependência do que foi amostrado há um momento.', 'O preço é a honestidade sobre a qualidade: um bloco difícil não pode pedir bits emprestados a um fácil, por isso a taxa nunca se adapta à imagem.', 'O que o projetista controla é como os bits fixos são gastos dentro do bloco — e a resposta mais antiga continua a dar forma a toda a família.', 'Armazena quase nada, e reconstrói o resto misturando.'], ['Os formatos DXT — BC1 a BC3 no DirectX, nascidos como S3 Texture Compression — gastam os seus bits assim.', 'Veja o BC1: sessenta e quatro bits para o bloco de quatro por quatro.', 'Duas cores de extremidade são armazenadas diretamente, com dezasseis bits cada, cinco para o vermelho, seis para o verde, cinco para o azul.', 'Os outros dezasseis texels não são armazenados de todo.', 'Cada um recebe um código de dois bits que escolhe um ponto na linha entre as duas extremidades — a própria extremidade, ou uma de duas misturas no meio.', 'Quatro cores, reconstruídas a partir de duas: quatro bits por texel, oito vezes menor do que a textura de trinta e dois bits que substitui.', 'Precisa de alfa, e BC2 e BC3 duplicam o bloco para cento e vinte e oito bits para a transparência.', 'O mesmo truque vira depois de lado: BC4 comprime um único canal, BC5 dois canais, cada um com o seu próprio par de extremidades e os seus próprios códigos — a forma que tornou os mapas de normais baratos.', 'Uma linha, duas extremidades, um código por texel.', 'Tudo depois disso é refinamento.'], ['ASTC, desenvolvido pela Arm e pela AMD e adotado pelo Khronos, pergunta o que acontece se o bloco deixar de ser quatro por quatro.', 'O bloco continua a custar cento e vinte e oito bits — isso nunca muda.', 'O que muda é quantos texels esses bits têm de cobrir.', 'A área ocupada é uma escolha: quatro por quatro na extremidade mais apertada, doze por doze na extremidade mais solta — e a taxa segue: oito bits por texel, caindo para 0.89, a partir dos mesmos cento e vinte e oito bits.', 'A taxa deixa de ser uma propriedade do formato e torna-se um botão ajustado por textura.', 'É a resposta do mundo móvel, onde a largura de banda é mais escassa — núcleo no OpenGL ES 3.2, uma funcionalidade opcional padrão no Vulkan.', 'A família BC para computador de secretária fez a aposta oposta: quatro por quatro, e gastar todos os cento e vinte e oito bits com qualidade.', 'E é aí que entra o BC7.']]


ZH = [['到目前为止，每种图像格式都是文件格式。', 'JPEG 或 PNG 位于磁盘上，在 GPU 能够使用它之前，CPU 会把整幅图像解码成普通的 texel。', '文件只会被按顺序读取一次。', '纹理不是这样读取的。', '着色器现在就要一个 texel——任何一个 texel，由透视和运动决定——而过滤也需要相邻的 texel。', '没有人知道下一个 texel 是哪一个，也没有人能等整幅图像解码完。', '所以 GPU 拒绝了它。', '它自己的图像编解码器反其道而行：纹理根本不会被解码到内存中。', '它在显卡上保持压缩状态，硬件只解码它接触到的那一小部分，就在接触的那一刻。', '压缩不再是你在真正工作开始之前要撤销的东西：它成为纹理赖以存在的形式，节省下来的开销以内存和带宽来支付。'], ['这一个要求——任何 texel，立刻就要——决定了整个设计。', '把图像切成小块，四乘四个 texel，每一块单独压缩，不借助相邻块的帮助。', '然后给每一块完全相同数量的比特，无论它装的是平坦的天空还是一张脸。', '固定大小正是换取随机访问的关键：硬件用简单的算术就能找到任何一块，并单独解码它。', '其他任何东西都不会被触及。', '没有需要倒回的数据流，没有需要重建的历史，也不依赖于刚才采样过什么。', '代价是在质量上诚实：难的块不能从容易的块借比特，所以码率永远不会适应图像。', '设计者能控制的是固定比特在块内如何花费——而最古老的答案塑造了整个家族。', '它几乎不存储任何东西，其余的靠混合重建。'], ['DXT 格式——DirectX 中的 BC1 到 BC3，诞生时叫作 S3 Texture Compression——就是这样花费它们的比特的。', '以 BC1 为例：四乘四块共六十四比特。', '两个端点颜色被直接存储，每个十六比特，红色五比特，绿色六比特，蓝色五比特。', '其余十六个 texel 根本不存储。', '每个 texel 得到一个两比特代码，在端点之间的直线上选取一个点——端点本身，或者中间的两种混合之一。', '四种颜色，由两种重建而成：每个 texel 四比特，比它取代的三十二比特纹理小八倍。', '需要 alpha 时，BC2 和 BC3 把块翻倍到一百二十八比特，用于透明度。', '同样的技巧随后横过来：BC4 压缩单个通道，BC5 压缩两个，每个都有自己的端点和代码——正是这种形态让法线贴图变得便宜。', '一条线，两个端点，每个 texel 一个代码。', '之后的一切都是改进。'], ['ASTC 由 Arm 和 AMD 开发，并被 Khronos 采用，它问的是：如果块不再是四乘四，会发生什么。', '这个块仍然花费一百二十八比特——这一点永远不变。', '改变的是这些比特必须覆盖多少个 texel。', '覆盖范围是一种选择——最紧的一端是四乘四，最松的一端是十二乘十二——码率随之而来：每个 texel 八比特，降到 0.89，来自同样的一百二十八比特。', '码率不再是格式的属性，而成为按纹理调节的旋钮。', '这是移动世界的答案，在那里带宽最为稀缺——OpenGL ES 3.2 的核心功能，Vulkan 中的标准可选功能。', '桌面 BC 家族下了相反的赌注：把块保持在四乘四，并把完整的一百二十八比特全部花在质量上。', '而这正是 BC7 登场的地方。']]


PA = [['ਹੁਣ ਤੱਕ ਹਰ ਤਸਵੀਰ ਫਾਰਮੈਟ ਇੱਕ ਫਾਈਲ ਫਾਰਮੈਟ ਸੀ।', 'ਇੱਕ JPEG ਜਾਂ ਇੱਕ PNG ਡਿਸਕ ਉੱਤੇ ਪਿਆ ਹੁੰਦਾ ਹੈ, ਅਤੇ GPU ਦੇ ਇਸਨੂੰ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ, CPU ਪੂਰੀ ਤਸਵੀਰ ਨੂੰ ਸਾਦੇ texel ਵਿੱਚ ਡੀਕੋਡ ਕਰਦਾ ਹੈ।', 'ਫਾਈਲ ਇੱਕ ਵਾਰ, ਕ੍ਰਮ ਵਿੱਚ ਪੜ੍ਹੀ ਜਾਂਦੀ ਹੈ।', 'ਟੈਕਸਚਰ ਇਸ ਤਰ੍ਹਾਂ ਨਹੀਂ ਪੜ੍ਹਿਆ ਜਾਂਦਾ।', 'ਇੱਕ ਸ਼ੇਡਰ ਹੁਣੇ ਇੱਕ texel ਮੰਗਦਾ ਹੈ — ਕੋਈ ਵੀ texel, ਪਰਸਪੈਕਟਿਵ ਅਤੇ ਗਤੀ ਦੁਆਰਾ ਚੁਣਿਆ ਹੋਇਆ — ਅਤੇ ਫਿਲਟਰਿੰਗ ਨੂੰ ਗੁਆਂਢੀਆਂ ਦੀ ਵੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।', 'ਕੋਈ ਨਹੀਂ ਜਾਣਦਾ ਕਿ ਅਗਲਾ texel ਕਿਹੜਾ ਆਵੇਗਾ, ਅਤੇ ਕੋਈ ਵੀ ਪੂਰੀ ਤਸਵੀਰ ਦੇ ਡੀਕੋਡ ਹੋਣ ਦੀ ਉਡੀਕ ਨਹੀਂ ਕਰ ਸਕਦਾ।', 'ਇਸ ਲਈ GPU ਇਸਨੂੰ ਠੁਕਰਾ ਦਿੰਦਾ ਹੈ।', 'ਇਸਦੇ ਆਪਣੇ ਚਿੱਤਰ ਕੋਡੈਕ ਉਲਟੇ ਤਰੀਕੇ ਨਾਲ ਚੱਲਦੇ ਹਨ: ਟੈਕਸਚਰ ਕਦੇ ਵੀ ਮੈਮੋਰੀ ਵਿੱਚ ਡੀਕੋਡ ਨਹੀਂ ਹੁੰਦਾ।', 'ਇਹ ਕਾਰਡ ਉੱਤੇ ਸੰਕੁਚਿਤ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਹਾਰਡਵੇਅਰ ਸਿਰਫ਼ ਉਸੇ ਹਿੱਸੇ ਨੂੰ ਡੀਕੋਡ ਕਰਦਾ ਹੈ ਜਿਸਨੂੰ ਇਹ ਛੂਹਦਾ ਹੈ, ਉਸੇ ਪਲ ਜਦੋਂ ਇਹ ਛੂਹਦਾ ਹੈ।', 'ਸੰਕੁਚਨ ਉਹ ਚੀਜ਼ ਨਹੀਂ ਰਹਿੰਦਾ ਜਿਸਨੂੰ ਤੁਸੀਂ ਅਸਲ ਕੰਮ ਤੋਂ ਪਹਿਲਾਂ ਖੋਲ੍ਹਦੇ ਹੋ: ਇਹ ਉਹ ਰੂਪ ਬਣ ਜਾਂਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਟੈਕਸਚਰ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਬਚਤ ਮੈਮੋਰੀ ਅਤੇ ਬੈਂਡਵਿਡਥ ਵਿੱਚ ਮਿਲਦੀ ਹੈ।'], ['ਉਹ ਇੱਕ ਮੰਗ — ਕੋਈ ਵੀ texel, ਹੁਣੇ — ਪੂਰੇ ਡਿਜ਼ਾਈਨ ਨੂੰ ਤੈਅ ਕਰਦੀ ਹੈ।', 'ਤਸਵੀਰ ਨੂੰ ਛੋਟੇ ਬਲਾਕਾਂ ਵਿੱਚ ਕੱਟੋ, ਚਾਰ texel ਬਾਈ ਚਾਰ, ਹਰ ਬਲਾਕ ਆਪਣੇ ਆਪ ਸੰਕੁਚਿਤ, ਇਸਦੇ ਗੁਆਂਢੀਆਂ ਦੀ ਮਦਦ ਤੋਂ ਬਿਨਾਂ।', 'ਫਿਰ ਹਰ ਬਲਾਕ ਨੂੰ ਬਿਲਕੁਲ ਇੱਕੋ ਜਿੰਨੇ ਬਿੱਟ ਦਿਓ, ਭਾਵੇਂ ਇਸ ਵਿੱਚ ਸਮਤਲ ਅਸਮਾਨ ਹੋਵੇ ਜਾਂ ਚਿਹਰਾ।', 'ਇੱਕ ਨਿਸ਼ਚਿਤ ਆਕਾਰ ਹੀ ਬੇਤਰਤੀਬ ਪਹੁੰਚ ਖਰੀਦਦਾ ਹੈ: ਹਾਰਡਵੇਅਰ ਸਧਾਰਨ ਅੰਕਗਣਿਤ ਨਾਲ ਕੋਈ ਵੀ ਬਲਾਕ ਲੱਭ ਲੈਂਦਾ ਹੈ, ਅਤੇ ਇਸਨੂੰ ਇਕੱਲਾ ਡੀਕੋਡ ਕਰਦਾ ਹੈ।', 'ਹੋਰ ਕੁਝ ਵੀ ਨਹੀਂ ਛੂਹਿਆ ਜਾਂਦਾ।', 'ਕੋਈ ਸਟਰੀਮ ਪਿੱਛੇ ਮੋੜਨ ਲਈ ਨਹੀਂ ਹੈ, ਕੋਈ ਇਤਿਹਾਸ ਮੁੜ ਬਣਾਉਣ ਲਈ ਨਹੀਂ ਹੈ, ਕੋਈ ਨਿਰਭਰਤਾ ਨਹੀਂ ਕਿ ਇੱਕ ਪਲ ਪਹਿਲਾਂ ਕੀ ਸੈਂਪਲ ਕੀਤਾ ਗਿਆ ਸੀ।', 'ਕੀਮਤ ਗੁਣਵੱਤਾ ਬਾਰੇ ਇਮਾਨਦਾਰੀ ਹੈ: ਇੱਕ ਔਖਾ ਬਲਾਕ ਇੱਕ ਸੌਖੇ ਬਲਾਕ ਤੋਂ ਬਿੱਟ ਉਧਾਰ ਨਹੀਂ ਲੈ ਸਕਦਾ, ਇਸ ਲਈ ਦਰ ਕਦੇ ਵੀ ਤਸਵੀਰ ਦੇ ਅਨੁਕੂਲ ਨਹੀਂ ਹੁੰਦੀ।', 'ਡਿਜ਼ਾਈਨਰ ਜੋ ਕੰਟਰੋਲ ਕਰਦਾ ਹੈ ਉਹ ਇਹ ਹੈ ਕਿ ਨਿਸ਼ਚਿਤ ਬਿੱਟ ਬਲਾਕ ਦੇ ਅੰਦਰ ਕਿਵੇਂ ਖਰਚੇ ਜਾਂਦੇ ਹਨ — ਅਤੇ ਸਭ ਤੋਂ ਪੁਰਾਣਾ ਜਵਾਬ ਪੂਰੇ ਪਰਿਵਾਰ ਨੂੰ ਆਕਾਰ ਦਿੰਦਾ ਹੈ।', 'ਇਹ ਲਗਭਗ ਕੁਝ ਵੀ ਸਟੋਰ ਨਹੀਂ ਕਰਦਾ, ਅਤੇ ਬਾਕੀ ਨੂੰ ਮਿਲਾ ਕੇ ਮੁੜ ਬਣਾਉਂਦਾ ਹੈ।'], ['DXT ਫਾਰਮੈਟ — DirectX ਵਿੱਚ BC1 ਤੋਂ BC3, S3 Texture Compression ਵਜੋਂ ਜਨਮੇ — ਆਪਣੇ ਬਿੱਟ ਇਸ ਤਰ੍ਹਾਂ ਖਰਚਦੇ ਹਨ।', 'BC1 ਲਓ: ਚਾਰ-ਬਾਈ-ਚਾਰ ਬਲਾਕ ਲਈ ਚੌਂਹਠ ਬਿੱਟ।', 'ਦੋ ਅੰਤ-ਬਿੰਦੂ ਰੰਗ ਸਿੱਧੇ ਸਟੋਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਹਰ ਇੱਕ ਸੋਲਾਂ ਬਿੱਟ, ਲਾਲ ਲਈ ਪੰਜ, ਹਰੇ ਲਈ ਛੇ, ਨੀਲੇ ਲਈ ਪੰਜ।', 'ਬਾਕੀ ਸੋਲਾਂ texel ਬਿਲਕੁਲ ਸਟੋਰ ਨਹੀਂ ਕੀਤੇ ਜਾਂਦੇ।', 'ਹਰ ਇੱਕ ਨੂੰ ਦੋ-ਬਿੱਟ ਕੋਡ ਮਿਲਦਾ ਹੈ ਜੋ ਅੰਤ-ਬਿੰਦੂਆਂ ਵਿਚਕਾਰ ਲਾਈਨ ਉੱਤੇ ਇੱਕ ਬਿੰਦੂ ਚੁਣਦਾ ਹੈ — ਖੁਦ ਇੱਕ ਅੰਤ-ਬਿੰਦੂ, ਜਾਂ ਵਿਚਕਾਰਲੇ ਦੋ ਮਿਸ਼ਰਣਾਂ ਵਿੱਚੋਂ ਇੱਕ।', 'ਚਾਰ ਰੰਗ, ਦੋ ਤੋਂ ਮੁੜ ਬਣਾਏ ਗਏ: ਚਾਰ ਬਿੱਟ ਪ੍ਰਤੀ texel, ਇਸਦੀ ਥਾਂ ਲੈਣ ਵਾਲੇ ਬੱਤੀ-ਬਿੱਟ ਟੈਕਸਚਰ ਨਾਲੋਂ ਅੱਠ ਗੁਣਾ ਛੋਟਾ।', 'ਅਲਫ਼ਾ ਚਾਹੀਦਾ ਹੈ, ਅਤੇ BC2 ਅਤੇ BC3 ਬਲਾਕ ਨੂੰ ਇੱਕ ਸੌ ਅਠਾਈ ਬਿੱਟ ਤੱਕ ਦੁੱਗਣਾ ਕਰ ਦਿੰਦੇ ਹਨ, ਪਾਰਦਰਸ਼ਤਾ ਲਈ।', 'ਉਹੀ ਚਾਲ ਫਿਰ ਪਾਸੇ ਵੱਲ ਮੁੜ ਜਾਂਦੀ ਹੈ: BC4 ਇੱਕ ਸਿੰਗਲ ਚੈਨਲ ਨੂੰ ਸੰਕੁਚਿਤ ਕਰਦਾ ਹੈ, BC5 ਦੋ, ਹਰ ਇੱਕ ਆਪਣੇ ਅੰਤ-ਬਿੰਦੂਆਂ ਅਤੇ ਆਪਣੇ ਕੋਡਾਂ ਨਾਲ — ਉਹ ਸ਼ਕਲ ਜਿਸਨੇ ਨਾਰਮਲ ਮੈਪਾਂ ਨੂੰ ਸਸਤਾ ਬਣਾਇਆ।', 'ਇੱਕ ਲਾਈਨ, ਦੋ ਅੰਤ-ਬਿੰਦੂ, ਪ੍ਰਤੀ texel ਇੱਕ ਕੋਡ।', 'ਇਸ ਤੋਂ ਬਾਅਦ ਸਭ ਕੁਝ ਸੁਧਾਰ ਹੈ।'], ['ASTC, Arm ਅਤੇ AMD ਦੁਆਰਾ ਵਿਕਸਿਤ ਅਤੇ Khronos ਦੁਆਰਾ ਅਪਣਾਇਆ ਗਿਆ, ਪੁੱਛਦਾ ਹੈ ਕਿ ਜੇ ਬਲਾਕ ਚਾਰ ਬਾਈ ਚਾਰ ਹੋਣਾ ਬੰਦ ਕਰ ਦੇਵੇ ਤਾਂ ਕੀ ਹੁੰਦਾ ਹੈ।', 'ਬਲਾਕ ਅਜੇ ਵੀ ਇੱਕ ਸੌ ਅਠਾਈ ਬਿੱਟ ਖਰਚਦਾ ਹੈ — ਇਹ ਕਦੇ ਨਹੀਂ ਬਦਲਦਾ।', 'ਜੋ ਬਦਲਦਾ ਹੈ ਉਹ ਇਹ ਹੈ ਕਿ ਉਹਨਾਂ ਬਿੱਟਾਂ ਨੂੰ ਕਿੰਨੇ texel ਢੱਕਣੇ ਪੈਂਦੇ ਹਨ।', 'ਫੁੱਟਪ੍ਰਿੰਟ ਇੱਕ ਚੋਣ ਹੈ — ਤੰਗ ਸਿਰੇ ਉੱਤੇ ਚਾਰ ਬਾਈ ਚਾਰ, ਢਿੱਲੇ ਸਿਰੇ ਉੱਤੇ ਬਾਰਾਂ ਬਾਈ ਬਾਰਾਂ — ਅਤੇ ਦਰ ਇਸਦੇ ਮਗਰ ਆਉਂਦੀ ਹੈ: ਅੱਠ ਬਿੱਟ ਪ੍ਰਤੀ texel, 0.89 ਤੱਕ ਡਿੱਗਦੀ ਹੋਈ, ਉਹਨਾਂ ਹੀ ਇੱਕ ਸੌ ਅਠਾਈ ਬਿੱਟਾਂ ਤੋਂ।', 'ਦਰ ਫਾਰਮੈਟ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੋਣਾ ਬੰਦ ਕਰ ਦਿੰਦੀ ਹੈ ਅਤੇ ਪ੍ਰਤੀ ਟੈਕਸਚਰ ਘੁਮਾਇਆ ਜਾਣ ਵਾਲਾ ਡਾਇਲ ਬਣ ਜਾਂਦੀ ਹੈ।', 'ਇਹ ਮੋਬਾਈਲ ਦੁਨੀਆ ਦਾ ਜਵਾਬ ਹੈ, ਜਿੱਥੇ ਬੈਂਡਵਿਡਥ ਸਭ ਤੋਂ ਘੱਟ ਹੈ — OpenGL ES 3.2 ਵਿੱਚ ਕੋਰ, Vulkan ਵਿੱਚ ਇੱਕ ਮਿਆਰੀ ਵਿਕਲਪਿਕ ਵਿਸ਼ੇਸ਼ਤਾ।', 'ਡੈਸਕਟਾਪ BC ਪਰਿਵਾਰ ਨੇ ਉਲਟਾ ਦਾਅ ਲਾਇਆ: ਚਾਰ ਬਾਈ ਚਾਰ, ਅਤੇ ਪੂਰੇ ਇੱਕ ਸੌ ਅਠਾਈ ਬਿੱਟ ਗੁਣਵੱਤਾ ਉੱਤੇ ਖਰਚੇ।', 'ਅਤੇ ਇਹੀ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ BC7 ਆਉਂਦਾ ਹੈ।']]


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
        with open(os.path.join(SUBS, f"hardware-image-codecs.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "hardware-image-codecs.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'A Texture Cannot Wait',
              2: 'Small Blocks, One Fixed Rate',
              3: 'Two Endpoints and a Code',
              4: 'The Rate Becomes a Dial'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Hardware Image Codecs (DXT/ASTC)? ({NAMES[lang]})",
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
