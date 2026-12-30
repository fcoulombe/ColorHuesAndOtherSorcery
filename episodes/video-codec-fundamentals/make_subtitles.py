"""Subtitles for the ISO episode — Video Codec Fundamentals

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

Outputs: subtitles/video-codec-fundamentals.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/video-codec-fundamentals.en.studio.srt (English, pre-shifted by the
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
 ["Commencez par la façon évidente : prenez un codec d'image fixe — une image à la fois, comme JPEG — et faites-le tourner trente fois par seconde.", 'Ça fonctionne.', "C'est aussi un gaspillage, parce que presque rien n'a changé.", 'Le mur derrière la personne qui parle est le même mur.', "Le bureau, la lumière de la fenêtre, la plupart des visages : image après image, les mêmes pixels arrivent, et un codec d'image fixe les décrit à nouveau, en entier, à chaque fois.", "Dans une image fixe, la redondance vit à l'intérieur de l'image — zones lisses, motifs répétés.", 'La redondance dans la vidéo vit surtout entre les images, dans le temps.', 'Un codec vidéo pose donc une autre question.', 'Non pas : à quoi ressemble cette image ?', "Mais : qu'est-ce qui a changé depuis la précédente — et le décodeur, qui détient déjà cette image, peut-il reconstruire celle-ci à partir de la réponse ?", "Envoyez le changement, pas l'image.", "Ce basculement est l'essentiel de la compression vidéo ; ce qui suit rend le changement aussi petit et aussi peu coûteux à décrire que possible."],
 ['Cette machinerie trie les images en trois sortes.', "Une image I — I pour intra, codée en elle-même — est une image complète, compressée comme une image fixe : elle n'a besoin d'aucune autre image, donc un décodeur peut commencer là, à froid.", "C'est aussi, de loin, la plus grosse sorte.", 'Une image P, prédite, ne stocke aucune image entière.', 'Elle regarde en arrière : un réarrangement des images précédentes, plus des corrections.', 'Une image B, bidirectionnelle, regarde des deux côtés, empruntant à une image avant et à une image après, parfois en moyennant les deux essais en un meilleur.', 'En choisissant le côté qui correspond le mieux, une image B est habituellement la plus petite des trois.', "Le schéma est un marché répété dans toute la vidéo : les images qui portent le moins d'information s'appuient le plus fort sur leurs voisines.", 'Une image I se tient seule et paie le plein prix.', 'Les images P et B ne paient que pour ce que leurs références ne peuvent pas dire au décodeur — les références sont gratuites à réutiliser.'],
 ["Comment une image s'appuie-t-elle sur une autre ?", 'Bloc par bloc.', "L'encodeur découpe l'image en blocs et cherche dans une image de référence, pour chaque bloc, le morceau qui correspond le mieux — un visage décalé de six pixels, une voiture de deux pixels vers le bas.", "Cette recherche est l'estimation de mouvement.", "Son résumé est un vecteur de mouvement — l'instruction : prends ce morceau, déplace-le ici.", "La construire à partir de morceaux décalés est la compensation de mouvement ; le résultat est une prédiction de l'image courante à partir d'images que le décodeur possède déjà.", "Soustrayez la prédiction de l'image réelle ; ce qui reste — le résidu — est envoyé, compressé avec les outils de transformation d'un codec d'image fixe.", "Là où l'essai était bon, le résidu est presque vide : plat, clairsemé, bon marché.", "Là où la scène a défié la prédiction — nouveaux objets qui entrent, lumières qui clignotent, détails fins qui tourbillonnent — le résidu grossit, et l'encodeur peut se rabattre sur un codage frais de ce bloc, à l'intérieur de l'image.", "Le mouvement est l'essai.", 'Le résidu est la correction.', "Le codage vidéo est l'art de garder la correction minuscule."],
 ["Les images sont organisées en un groupe d'images — un GOP — d'une image I, en passant par des images P et B, jusqu'à l'image I suivante.", 'Cette structure décide où un lecteur peut commencer.', "Appuyez sur recherche, et la lecture atterrit sur une image I, la seule sorte qui se décode seule ; le reste est décodé vers l'avant jusqu'à ce que votre image puisse être montrée.", 'Les dépendances tordent aussi le temps.', "Une image B a besoin qu'une image future soit décodée d'abord, donc les images voyagent en ordre de décodage, pas en ordre d'affichage, et le lecteur les réordonne avant de les montrer — une attente que la vidéo en direct et interactive peut mal se permettre.", "La dépendance signifie que les dégâts voyagent aussi : perdez ou corrompez une image, et chaque image prédite à partir d'elle hérite de l'erreur, jusqu'à ce que l'image I suivante coupe la chaîne.", 'Les groupes plus longs compressent mieux, parce que les images I sont coûteuses et éloignées.', 'Les groupes plus courts cherchent plus vite, récupèrent plus tôt et retardent moins.', "Chaque vidéo que vous avez regardée est ce compromis, fait par quelqu'un, exprès."],
]
ES = [
 ['Empieza por la forma obvia: toma un códec de imagen fija — una imagen a la vez, como JPEG — y ejecútalo treinta veces por segundo.', 'Funciona.', 'También es un desperdicio, porque casi nada ha cambiado.', 'La pared detrás de la persona que habla es la misma pared.', 'El escritorio, la luz de la ventana, la mayoría de los rostros: fotograma tras fotograma, llegan los mismos píxeles, y un códec de imagen fija los describe otra vez, por completo, cada vez.', 'En una imagen fija, la redundancia vive dentro de la imagen: zonas suaves, patrones repetidos.', 'La redundancia en el vídeo vive sobre todo entre imágenes, en el tiempo.', 'Así que un códec de vídeo plantea una pregunta diferente.', 'No: ¿qué aspecto tiene este fotograma?', 'Sino: ¿qué ha cambiado desde el anterior, y puede el decodificador, que ya tiene ese fotograma, reconstruir este a partir de la respuesta?', 'Envía el cambio, no la imagen.', 'Ese cambio es la mayor parte de la compresión de vídeo; lo que sigue hace el cambio lo más pequeño y barato de describir posible.'],
 ['Esa maquinaria ordena los fotogramas en tres tipos.', 'Un fotograma I — I de intra, codificado dentro de sí mismo — es una imagen completa, comprimida como una imagen fija: no necesita nada de ningún otro fotograma, así que un decodificador puede empezar ahí, en frío.', 'También es, de lejos, el tipo más grande.', 'Un fotograma P, predicho, no almacena ninguna imagen completa.', 'Mira hacia atrás: una reorganización de fotogramas anteriores, más correcciones.', 'Un fotograma B, bidireccional, mira en ambas direcciones, tomando prestado de un fotograma anterior y de uno posterior, a veces promediando ambas estimaciones en una mejor.', 'Al elegir el lado que mejor coincide, un fotograma B suele ser el más pequeño de los tres.', 'El patrón es un trato repetido en todo el vídeo: los fotogramas que llevan menos información son los que más se apoyan en sus vecinos.', 'Un fotograma I está solo y paga el precio completo.', 'Los fotogramas P y B pagan solo por lo que sus referencias no pueden decirle al decodificador — las referencias son gratis de reutilizar.'],
 ['¿Cómo se apoya un fotograma en otro?', 'Bloque a bloque.', 'El codificador corta la imagen en bloques y busca en un fotograma de referencia, para cada bloque, el parche que mejor coincide — un rostro desplazado seis píxeles, un coche dos píxeles hacia abajo.', 'Esa búsqueda es la estimación de movimiento.', 'Su resumen es un vector de movimiento: la instrucción: toma ese parche, muévelo aquí.', 'Construirlo con parches desplazados es la compensación de movimiento; el resultado es una predicción del fotograma actual usando fotogramas que el decodificador ya tiene.', 'Resta la predicción del fotograma real; lo que queda — el residual — se envía, comprimido con las herramientas de transformación de un códec de imagen fija.', 'Donde la estimación fue buena, el residual está casi vacío: plano, escaso, barato.', 'Donde la escena desafió la predicción — objetos nuevos que entran, luces que parpadean, detalle fino que se agita — el residual crece, y el codificador puede recurrir a codificar ese bloque de nuevo, dentro del fotograma.', 'El movimiento es la estimación.', 'El residual es la corrección.', 'La codificación de vídeo es el arte de mantener la corrección diminuta.'],
 ['Los fotogramas se organizan en un grupo de imágenes — un GOP — desde un fotograma I, pasando por fotogramas P y B, hasta el siguiente fotograma I.', 'Esa estructura decide dónde puede empezar un reproductor.', 'Pulsa buscar, y la reproducción aterriza en un fotograma I, el único tipo que se decodifica solo; el resto se decodifica hacia adelante hasta que tu fotograma puede mostrarse.', 'Las dependencias también doblan el tiempo.', 'Un fotograma B necesita que un fotograma futuro se decodifique primero, así que los fotogramas viajan en orden de decodificación, no en orden de visualización, y el reproductor los reordena antes de mostrarlos — una espera que el vídeo en vivo e interactivo difícilmente puede permitirse.', 'La dependencia significa que el daño también viaja: pierde o corrompe un fotograma, y cada fotograma predicho a partir de él hereda el error, hasta que el siguiente fotograma I corta la cadena.', 'Los grupos más largos comprimen mejor, porque los fotogramas I son caros y están lejos entre sí.', 'Los grupos más cortos buscan más rápido, se recuperan antes y retrasan menos.', 'Cada vídeo que has visto es ese compromiso, hecho por alguien, a propósito.'],
]
IT = [
 ["Partite dal modo ovvio: prendete un codec per immagini fisse — un'immagine alla volta, come JPEG — e fatelo girare trenta volte al secondo.", 'Funziona.', 'È anche uno spreco, perché quasi nulla è cambiato.', 'Il muro dietro a chi parla è lo stesso muro.', 'La scrivania, la luce della finestra, la maggior parte dei volti: fotogramma dopo fotogramma arrivano gli stessi pixel, e un codec per immagini fisse li descrive di nuovo, per intero, ogni volta.', "In un'immagine fissa, la ridondanza vive dentro l'immagine — zone lisce, motivi ripetuti.", 'La ridondanza nel video vive soprattutto tra le immagini, nel tempo.', 'Quindi un codec video pone una domanda diversa.', 'Non: che aspetto ha questo fotogramma?', "Ma: che cosa è cambiato dall'ultimo — e il decodificatore, che detiene già quell'ultimo fotogramma, può ricostruire questo dalla risposta?", "Mandate il cambiamento, non l'immagine.", "Quell'interruttore è la maggior parte della compressione video; ciò che segue rende il cambiamento il più piccolo e il più economico da descrivere possibile."],
 ['Quel macchinario ordina i fotogrammi in tre tipi.', "Un fotogramma I — I per intra, codificato in se stesso — è un'immagine completa, compressa come un'immagine fissa: non ha bisogno di nulla da nessun altro fotogramma, quindi un decodificatore può partire da lì, a freddo.", 'È anche, di gran lunga, il tipo più grande.', 'Un fotogramma P, predetto, non immagazzina nessuna immagine intera.', 'Guarda indietro: un riarrangiamento dei fotogrammi precedenti, più le correzioni.', 'Un fotogramma B, bidirezionale, guarda in entrambe le direzioni, prendendo in prestito da un fotogramma prima e da uno dopo, a volte mediando le due stime in una migliore.', 'Scegliendo il lato che corrisponde meglio, un fotogramma B è di solito il più piccolo dei tre.', 'Lo schema è un patto ripetuto in tutto il video: i fotogrammi che portano meno informazione si appoggiano più forte ai loro vicini.', 'Un fotogramma I sta da solo e paga il prezzo pieno.', 'I fotogrammi P e B pagano solo per ciò che i loro riferimenti non possono dire al decodificatore — i riferimenti sono gratuiti da riusare.'],
 ['Come si appoggia un fotogramma a un altro?', 'Blocco per blocco.', "Il codificatore taglia l'immagine in blocchi e cerca in un fotogramma di riferimento, per ogni blocco, la pezza che corrisponde meglio — un volto spostato di sei pixel, un'auto di due pixel in giù.", 'Quella ricerca è la stima del movimento.', "Il suo riassunto è un vettore di movimento — l'istruzione: prendi quella pezza, spostala qui.", 'Costruirlo con pezze spostate è la compensazione del movimento; il risultato è una predizione del fotogramma corrente da fotogrammi che il decodificatore ha già.', 'Sottraete la predizione dal fotogramma reale; ciò che resta — il residuo — viene inviato, compresso con gli strumenti di trasformazione di un codec per immagini fisse.', 'Dove la stima era buona, il residuo è quasi vuoto: piatto, sparso, economico.', 'Dove la scena ha sfidato la predizione — nuovi oggetti che entrano, luci che lampeggiano, dettagli fini che turbinano — il residuo cresce, e il codificatore può ripiegare sul codificare quel blocco da zero, dentro il fotogramma.', 'Il movimento è la stima.', 'Il residuo è la correzione.', "La codifica video è l'arte di mantenere la correzione minuscola."],
 ['I fotogrammi sono organizzati in un gruppo di immagini — un GOP — da un fotogramma I, attraverso fotogrammi P e B, fino al prossimo fotogramma I.', 'Quella struttura decide dove un lettore può iniziare.', "Premi cerca, e la riproduzione atterra su un fotogramma I, l'unico tipo che si decodifica da solo; il resto viene decodificato in avanti finché il tuo fotogramma può essere mostrato.", 'Le dipendenze piegano anche il tempo.', "Un fotogramma B ha bisogno che un fotogramma futuro venga decodificato prima, quindi i fotogrammi viaggiano in ordine di decodifica, non in ordine di visualizzazione, e il lettore li riordina prima di mostrarli — un'attesa che il video in diretta e interattivo può mal permettersi.", "Dipendenza significa che anche il danno viaggia: perdi o corrompi un fotogramma, e ogni fotogramma predetto da esso eredita l'errore, finché il prossimo fotogramma I non taglia la catena.", 'I gruppi più lunghi comprimono meglio, perché i fotogrammi I sono costosi e distanti.', 'I gruppi più corti cercano più in fretta, recuperano prima e ritardano meno.', 'Ogni video che avete mai guardato è quel compromesso, fatto da qualcuno, apposta.'],
]
PT_BR = [
 ['Comece pela maneira óbvia: pegue um codec de imagem estática — uma imagem por vez, como o JPEG — e rode-o trinta vezes por segundo.', 'Funciona.', 'Também é um desperdício, porque quase nada mudou.', 'A parede atrás de quem fala é a mesma parede.', 'A mesa, a luz da janela, a maioria dos rostos: quadro após quadro, os mesmos pixels chegam, e um codec de imagem estática os descreve de novo, por inteiro, toda vez.', 'Numa imagem estática, a redundância vive dentro da imagem — áreas suaves, padrões repetidos.', 'A redundância no vídeo vive principalmente entre as imagens, no tempo.', 'Então um codec de vídeo faz uma pergunta diferente.', 'Não: como é este quadro?', 'Mas: o que mudou desde o último — e o decodificador, que já detém esse último quadro, pode reconstruir este a partir da resposta?', 'Envie a mudança, não a imagem.', 'Essa troca é a maior parte da compressão de vídeo; o que se segue torna a mudança o menor e o mais barato de descrever possível.'],
 ['Essa maquinaria separa os quadros em três tipos.', 'Um quadro I — I de intra, codificado dentro de si mesmo — é uma imagem completa, comprimida como uma imagem estática: ele não precisa de nada de nenhum outro quadro, então um decodificador pode começar ali, a frio.', 'Ele também é, de longe, o maior tipo.', 'Um quadro P, predito, não armazena nenhuma imagem inteira.', 'Ele olha para trás: um rearranjo dos quadros anteriores, mais correções.', 'Um quadro B, bidirecional, olha para os dois lados, pegando emprestado de um quadro antes e de um quadro depois, às vezes tirando a média dos dois palpites em um melhor.', 'Ao escolher o lado que combina melhor, um quadro B costuma ser o menor dos três.', 'O padrão é uma barganha repetida por todo o vídeo: os quadros que carregam menos informação são os que mais se apoiam nos vizinhos.', 'Um quadro I fica sozinho e paga o preço cheio.', 'Quadros P e B pagam apenas pelo que suas referências não podem dizer ao decodificador — referências são gratuitas para reutilizar.'],
 ['Como um quadro se apoia em outro?', 'Bloco a bloco.', 'O codificador corta a imagem em blocos e procura num quadro de referência, para cada bloco, o trecho que combina melhor — um rosto deslocado seis pixels, um carro dois pixels para baixo.', 'Essa busca é a estimação de movimento.', 'Seu resumo é um vetor de movimento — a instrução: pegue aquele trecho, mova-o para cá.', 'Construí-lo a partir de trechos deslocados é a compensação de movimento; o resultado é uma predição do quadro atual a partir de quadros que o decodificador já tem.', 'Subtraia a predição do quadro real; o que resta — o residual — é enviado, comprimido com as ferramentas de transformação de um codec de imagem estática.', 'Onde o palpite foi bom, o residual é quase vazio: plano, esparso, barato.', 'Onde a cena desafiou a predição — objetos novos entrando, luzes piscando, detalhes finos fervilhando — o residual cresce, e o codificador pode recorrer a codificar aquele bloco do zero, dentro do quadro.', 'O movimento é o palpite.', 'O residual é a correção.', 'A codificação de vídeo é a arte de manter a correção minúscula.'],
 ['Os quadros são organizados num grupo de imagens — um GOP — de um quadro I, passando por quadros P e B, até o próximo quadro I.', 'Essa estrutura define onde um reprodutor pode começar.', 'Aperte buscar, e a reprodução pousa num quadro I, o único tipo que decodifica sozinho; o resto decodifica para frente até que seu quadro possa ser mostrado.', 'As dependências também dobram o tempo.', 'Um quadro B precisa que um quadro futuro seja decodificado primeiro, então os quadros viajam em ordem de decodificação, não em ordem de exibição, e o reprodutor os reordena antes de mostrá-los — uma espera que o vídeo ao vivo e interativo mal pode pagar.', 'Dependência significa que o dano também viaja: perca ou corrompa um quadro, e cada quadro predito a partir dele herda o erro, até o próximo quadro I cortar a corrente.', 'Grupos mais longos comprimem melhor, porque os quadros I são caros e distantes.', 'Grupos mais curtos buscam mais rápido, se recuperam mais cedo e atrasam menos.', 'Cada vídeo que você já assistiu é esse compromisso, feito por alguém, de propósito.'],
]
ZH = [
 ['先从最明显的方法开始:拿一个静态图像编解码器——一次一幅图像,比如 JPEG——每秒运行三十次。', '它能工作。', '它也很浪费,因为几乎什么都没有改变。', '说话者身后的墙还是同一面墙。', '桌子、窗户的光线、大多数面孔:一帧又一帧,相同的像素到达,而静态编解码器每一次都把它们重新完整地描述一遍。', '在静态图像中,冗余存在于图像内部——平滑区域、重复图案。', '视频中的冗余主要存在于图像之间,存在于时间之中。', '所以视频编解码器提出一个不同的问题。', '不是:这一帧是什么样子?', '而是:自上一帧以来什么发生了变化——而已经持有上一帧的解码器,能否从答案中重建这一帧?', '发送变化,而不是图像。', '这一个转换就是视频压缩的大部分内容;之后的一切让变化尽可能小、尽可能便宜地描述。'],
 ['这套机制将帧分为三种类型。', 'I 帧——I 代表帧内,在自身内部编码——是一幅完整的图像,像静态图像一样压缩:它不需要任何其他帧的任何东西,因此解码器可以从那里冷启动。', '它也是迄今为止最大的类型。', 'P 帧,即预测帧,根本不存储完整的图像。', '它向后看:之前帧的重组,加上修正。', 'B 帧,即双向帧,向两个方向看,从它之前的一帧和它之后的一帧借用,有时将两个猜测平均为一个更好的猜测。', '由于它可以选择匹配更好的一侧,B 帧通常是三者中最小的。', '这一模式是贯穿整个视频的重复交易:携带信息最少的帧最用力地依赖邻居。', 'I 帧独立存在并支付全价。', 'P 帧和 B 帧只为其参考无法告诉解码器的内容付费——参考可以免费重复使用。'],
 ['一帧如何依赖另一帧?', '逐块进行。', '编码器将图像切成块,并为每个块在参考帧中搜索与之最匹配的斑块——一张移动六个像素的脸,一辆向下移动两个像素的汽车。', '这种搜索就是运动估计。', '它找到的内容总结为一个运动矢量——指令:拿那个斑块,把它移到这里。', '用移位的斑块构建它就是运动补偿,其结果是使用解码器已经拥有的帧对当前帧的预测。', '预测从真实帧中减去,剩下的东西——残差——被发送,用静态编解码器的变换工具压缩。', '在猜测良好的地方,残差几乎是空的:平坦、稀疏、便宜。', '在场景违背预测的地方——新物体进入、灯光闪烁、精细细节翻腾——残差增长,编码器可以退回到在帧内全新地编码该块。', '运动是猜测。', '残差是修正。', '视频编码是保持修正微小的艺术。'],
 ['帧被组织成一个图像组——一个 GOP——从一个 I 帧经过 P 帧和 B 帧,直到下一个 I 帧。', '这种结构决定了播放器可以从哪里开始。', '按下搜索,播放会落在 I 帧上,它是唯一能自行解码的类型;其余部分被向前解码,直到你的帧可以显示。', '依赖性也弯曲了时间。', 'B 帧需要先解码未来的帧,因此帧以解码顺序而不是显示顺序传输,播放器在显示它们之前重新排序——这是直播和互动视频难以承受的等待。', '依赖性意味着损坏也会传播:丢失或损坏一帧,从它预测的每一帧都继承错误,直到下一个 I 帧切断链条。', '较长的组压缩效果更好,因为 I 帧昂贵且相距遥远。', '较短的组搜索更快、恢复更早、延迟更少。', '你看过的每一个视频都是那种权衡,由某个人有意做出的。'],
]
PA = [
 ['ਸਪੱਸ਼ਟ ਤਰੀਕੇ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ: ਇੱਕ ਸਥਿਰ ਤਸਵੀਰ ਕੋਡੈਕ ਲਓ — ਇੱਕ ਸਮੇਂ ਵਿੱਚ ਇੱਕ ਤਸਵੀਰ, ਜਿਵੇਂ JPEG — ਅਤੇ ਇਸਨੂੰ ਇੱਕ ਸਕਿੰਟ ਵਿੱਚ ਤੀਹ ਵਾਰ ਚਲਾਓ।', 'ਇਹ ਕੰਮ ਕਰਦਾ ਹੈ।', 'ਇਹ ਫਜ਼ੂਲ ਵੀ ਹੈ, ਕਿਉਂਕਿ ਲਗਭਗ ਕੁਝ ਵੀ ਨਹੀਂ ਬਦਲਿਆ।', 'ਬੋਲਣ ਵਾਲੇ ਦੇ ਪਿੱਛੇ ਦੀ ਕੰਧ ਉਹੀ ਕੰਧ ਹੈ।', 'ਮੇਜ਼, ਖਿੜਕੀ ਦੀ ਰੋਸ਼ਨੀ, ਜ਼ਿਆਦਾਤਰ ਚਿਹਰੇ: ਫਰੇਮ ਦਰ ਫਰੇਮ, ਉਹੀ ਪਿਕਸਲ ਆਉਂਦੇ ਹਨ, ਅਤੇ ਇੱਕ ਸਥਿਰ ਕੋਡੈਕ ਉਨ੍ਹਾਂ ਨੂੰ ਦੁਬਾਰਾ, ਪੂਰੀ ਤਰ੍ਹਾਂ, ਹਰ ਵਾਰ ਵਰਣਨ ਕਰਦਾ ਹੈ।', 'ਸਥਿਰ ਤਸਵੀਰ ਵਿੱਚ, ਫਾਲਤੂਪਣ ਤਸਵੀਰ ਦੇ ਅੰਦਰ ਰਹਿੰਦਾ ਹੈ — ਮੁਲਾਇਮ ਖੇਤਰ, ਦੁਹਰਾਏ ਗਏ ਪੈਟਰਨ।', 'ਵੀਡੀਓ ਵਿੱਚ ਫਾਲਤੂਪਣ ਜ਼ਿਆਦਾਤਰ ਤਸਵੀਰਾਂ ਦੇ ਵਿਚਕਾਰ, ਸਮੇਂ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ।', 'ਇਸ ਲਈ ਇੱਕ ਵੀਡੀਓ ਕੋਡੈਕ ਇੱਕ ਵੱਖਰਾ ਸਵਾਲ ਪੁੱਛਦਾ ਹੈ।', 'ਨਹੀਂ: ਇਹ ਫਰੇਮ ਕਿਸ ਤਰ੍ਹਾਂ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ?', 'ਪਰ: ਪਿਛਲੇ ਤੋਂ ਕੀ ਬਦਲਿਆ ਹੈ — ਅਤੇ ਕੀ ਡੀਕੋਡਰ, ਜਿਸ ਕੋਲ ਪਹਿਲਾਂ ਹੀ ਉਹ ਆਖਰੀ ਫਰੇਮ ਹੈ, ਜਵਾਬ ਤੋਂ ਇਸਨੂੰ ਦੁਬਾਰਾ ਬਣਾ ਸਕਦਾ ਹੈ?', 'ਤਬਦੀਲੀ ਭੇਜੋ, ਤਸਵੀਰ ਨਹੀਂ।', 'ਉਹ ਬਦਲਾਅ ਵੀਡੀਓ ਸੰਕੁਚਨ ਦਾ ਜ਼ਿਆਦਾਤਰ ਹਿੱਸਾ ਹੈ; ਇਸ ਤੋਂ ਬਾਅਦ ਆਉਣ ਵਾਲੀ ਹਰ ਚੀਜ਼ ਤਬਦੀਲੀ ਨੂੰ ਜਿੰਨਾ ਸੰਭਵ ਹੋ ਸਕੇ ਛੋਟਾ ਅਤੇ ਵਰਣਨ ਕਰਨ ਲਈ ਸਸਤਾ ਬਣਾਉਂਦੀ ਹੈ।'],
 ['ਉਹ ਮਸ਼ੀਨਰੀ ਫਰੇਮਾਂ ਨੂੰ ਤਿੰਨ ਕਿਸਮਾਂ ਵਿੱਚ ਛਾਂਟਦੀ ਹੈ।', 'ਇੱਕ I ਫਰੇਮ — I ਇੰਟਰਾ ਲਈ, ਆਪਣੇ ਅੰਦਰ ਕੋਡ ਕੀਤਾ ਗਿਆ — ਇੱਕ ਪੂਰੀ ਤਸਵੀਰ ਹੈ, ਇੱਕ ਸਥਿਰ ਤਸਵੀਰ ਵਾਂਗ ਸੰਕੁਚਿਤ: ਇਸਨੂੰ ਕਿਸੇ ਹੋਰ ਫਰੇਮ ਤੋਂ ਕਿਸੇ ਚੀਜ਼ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਡੀਕੋਡਰ ਉੱਥੇ ਸ਼ੁਰੂ ਕਰ ਸਕਦਾ ਹੈ, ਠੰਡਾ।', 'ਇਹ, ਹੁਣ ਤੱਕ, ਸਭ ਤੋਂ ਵੱਡੀ ਕਿਸਮ ਵੀ ਹੈ।', 'ਇੱਕ P ਫਰੇਮ, ਭਵਿੱਖਬਾਣੀ ਕੀਤਾ ਗਿਆ, ਕੋਈ ਪੂਰੀ ਤਸਵੀਰ ਸਟੋਰ ਨਹੀਂ ਕਰਦਾ।', 'ਇਹ ਪਿੱਛੇ ਵੱਲ ਦੇਖਦਾ ਹੈ: ਪਹਿਲਾਂ ਦੇ ਫਰੇਮਾਂ ਦਾ ਪੁਨਰਗਠਨ, ਅਤੇ ਸੁਧਾਰ।', 'ਇੱਕ B ਫਰੇਮ, ਦੋ-ਦਿਸ਼ਾਵੀ, ਦੋਵੇਂ ਪਾਸੇ ਦੇਖਦਾ ਹੈ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਫਰੇਮ ਅਤੇ ਇਸ ਤੋਂ ਬਾਅਦ ਦੇ ਫਰੇਮ ਤੋਂ ਉਧਾਰ ਲੈਂਦਾ ਹੈ, ਕਈ ਵਾਰ ਦੋਵਾਂ ਅਨੁਮਾਨਾਂ ਨੂੰ ਇੱਕ ਬਿਹਤਰ ਵਿੱਚ ਔਸਤ ਕਰਦਾ ਹੈ।', "ਜਿਹੜਾ ਪਾਸਾ ਬਿਹਤਰ ਮੇਲ ਖਾਂਦਾ ਹੈ ਉਸਨੂੰ ਚੁਣ ਕੇ, ਇੱਕ B ਫਰੇਮ ਆਮ ਤੌਰ 'ਤੇ ਤਿੰਨਾਂ ਵਿੱਚੋਂ ਸਭ ਤੋਂ ਛੋਟਾ ਹੁੰਦਾ ਹੈ।", "ਇਹ ਪੈਟਰਨ ਪੂਰੇ ਵੀਡੀਓ ਵਿੱਚ ਦੁਹਰਾਇਆ ਗਿਆ ਇੱਕ ਸੌਦਾ ਹੈ: ਸਭ ਤੋਂ ਘੱਟ ਜਾਣਕਾਰੀ ਲੈ ਕੇ ਜਾਣ ਵਾਲੇ ਫਰੇਮ ਆਪਣੇ ਗੁਆਂਢੀਆਂ 'ਤੇ ਸਭ ਤੋਂ ਵੱਧ ਝੁਕਦੇ ਹਨ।", 'ਇੱਕ I ਫਰੇਮ ਇਕੱਲਾ ਖੜ੍ਹਾ ਹੁੰਦਾ ਹੈ ਅਤੇ ਪੂਰੀ ਕੀਮਤ ਅਦਾ ਕਰਦਾ ਹੈ।', 'P ਅਤੇ B ਫਰੇਮ ਸਿਰਫ਼ ਉਸ ਲਈ ਭੁਗਤਾਨ ਕਰਦੇ ਹਨ ਜੋ ਉਨ੍ਹਾਂ ਦੇ ਹਵਾਲੇ ਡੀਕੋਡਰ ਨੂੰ ਨਹੀਂ ਦੱਸ ਸਕਦੇ — ਹਵਾਲੇ ਦੁਬਾਰਾ ਵਰਤਣ ਲਈ ਮੁਫ਼ਤ ਹਨ।'],
 ["ਇੱਕ ਫਰੇਮ ਦੂਜੇ 'ਤੇ ਕਿਵੇਂ ਝੁਕਦਾ ਹੈ?", 'ਬਲਾਕ ਦਰ ਬਲਾਕ।', 'ਐਨਕੋਡਰ ਤਸਵੀਰ ਨੂੰ ਬਲਾਕਾਂ ਵਿੱਚ ਕੱਟਦਾ ਹੈ ਅਤੇ ਹਰੇਕ ਬਲਾਕ ਲਈ ਇੱਕ ਹਵਾਲਾ ਫਰੇਮ ਵਿੱਚ ਸਭ ਤੋਂ ਵਧੀਆ ਮੇਲ ਖਾਂਦਾ ਪੈਚ ਖੋਜਦਾ ਹੈ — ਇੱਕ ਚਿਹਰਾ ਛੇ ਪਿਕਸਲ ਸ਼ਿਫਟ ਕੀਤਾ ਗਿਆ, ਇੱਕ ਕਾਰ ਦੋ ਪਿਕਸਲ ਹੇਠਾਂ।', 'ਉਹ ਖੋਜ ਮੋਸ਼ਨ ਅਨੁਮਾਨ ਹੈ।', 'ਇਸਦਾ ਸਾਰ ਇੱਕ ਮੋਸ਼ਨ ਵੈਕਟਰ ਹੈ — ਹਦਾਇਤ: ਉਹ ਪੈਚ ਲਓ, ਇਸਨੂੰ ਇੱਥੇ ਲੈ ਜਾਓ।', 'ਸ਼ਿਫਟ ਕੀਤੇ ਪੈਚਾਂ ਤੋਂ ਇਸਨੂੰ ਬਣਾਉਣਾ ਮੋਸ਼ਨ ਮੁਆਵਜ਼ਾ ਹੈ; ਨਤੀਜਾ ਉਨ੍ਹਾਂ ਫਰੇਮਾਂ ਤੋਂ ਮੌਜੂਦਾ ਫਰੇਮ ਦੀ ਭਵਿੱਖਬਾਣੀ ਹੈ ਜੋ ਡੀਕੋਡਰ ਕੋਲ ਪਹਿਲਾਂ ਹੀ ਹਨ।', 'ਭਵਿੱਖਬਾਣੀ ਨੂੰ ਅਸਲ ਫਰੇਮ ਤੋਂ ਘਟਾਓ; ਜੋ ਬਚਦਾ ਹੈ — ਬਚਿਆ ਹੋਇਆ — ਉਹੀ ਭੇਜਿਆ ਜਾਂਦਾ ਹੈ, ਇੱਕ ਸਥਿਰ ਕੋਡੈਕ ਦੇ ਤਬਦੀਲੀ ਸਾਧਨਾਂ ਨਾਲ ਸੰਕੁਚਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।', 'ਜਿੱਥੇ ਅਨੁਮਾਨ ਚੰਗਾ ਸੀ, ਬਚਿਆ ਹੋਇਆ ਲਗਭਗ ਖਾਲੀ ਹੈ: ਸਮਤਲ, ਵਿਰਲਾ, ਸਸਤਾ।', "ਜਿੱਥੇ ਦ੍ਰਿਸ਼ ਨੇ ਭਵਿੱਖਬਾਣੀ ਨੂੰ ਨਕਾਰਿਆ — ਨਵੀਆਂ ਵਸਤੂਆਂ ਦਾਖਲ ਹੋ ਰਹੀਆਂ ਹਨ, ਰੋਸ਼ਨੀਆਂ ਚਮਕ ਰਹੀਆਂ ਹਨ, ਬਾਰੀਕ ਵੇਰਵਾ ਮੰਥਨ ਹੋ ਰਿਹਾ ਹੈ — ਬਚਿਆ ਹੋਇਆ ਵਧਦਾ ਹੈ, ਅਤੇ ਐਨਕੋਡਰ ਫਰੇਮ ਦੇ ਅੰਦਰ, ਉਸ ਬਲਾਕ ਨੂੰ ਤਾਜ਼ਾ ਕੋਡ ਕਰਨ 'ਤੇ ਵਾਪਸ ਆ ਸਕਦਾ ਹੈ।", 'ਮੋਸ਼ਨ ਅਨੁਮਾਨ ਹੈ।', 'ਬਚਿਆ ਹੋਇਆ ਸੁਧਾਰ ਹੈ।', 'ਵੀਡੀਓ ਕੋਡਿੰਗ ਸੁਧਾਰ ਨੂੰ ਛੋਟਾ ਰੱਖਣ ਦੀ ਕਲਾ ਹੈ।'],
 ['ਫਰੇਮਾਂ ਨੂੰ ਤਸਵੀਰਾਂ ਦੇ ਇੱਕ ਸਮੂਹ — ਇੱਕ GOP — ਵਿੱਚ ਸੰਗਠਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਇੱਕ I ਫਰੇਮ ਤੋਂ P ਅਤੇ B ਫਰੇਮਾਂ ਰਾਹੀਂ ਅਗਲੇ I ਫਰੇਮ ਤੱਕ।', 'ਉਹ ਬਣਤਰ ਤੈਅ ਕਰਦੀ ਹੈ ਕਿ ਇੱਕ ਖਿਡਾਰੀ ਕਿੱਥੇ ਸ਼ੁਰੂ ਕਰ ਸਕਦਾ ਹੈ।', "ਖੋਜ ਦਬਾਓ, ਅਤੇ ਪਲੇਬੈਕ ਇੱਕ I ਫਰੇਮ 'ਤੇ ਉਤਰਦਾ ਹੈ, ਇੱਕੋ ਕਿਸਮ ਜੋ ਇਕੱਲੀ ਡੀਕੋਡ ਹੁੰਦੀ ਹੈ; ਬਾਕੀ ਅੱਗੇ ਡੀਕੋਡ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਜਦੋਂ ਤੱਕ ਤੁਹਾਡਾ ਫਰੇਮ ਨਹੀਂ ਦਿਖਾਇਆ ਜਾ ਸਕਦਾ।", 'ਨਿਰਭਰਤਾਵਾਂ ਸਮੇਂ ਨੂੰ ਵੀ ਮੋੜਦੀਆਂ ਹਨ।', 'ਇੱਕ B ਫਰੇਮ ਨੂੰ ਪਹਿਲਾਂ ਇੱਕ ਭਵਿੱਖ ਦੇ ਫਰੇਮ ਨੂੰ ਡੀਕੋਡ ਕਰਨ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਫਰੇਮ ਡੀਕੋਡਿੰਗ ਕ੍ਰਮ ਵਿੱਚ ਯਾਤਰਾ ਕਰਦੇ ਹਨ, ਡਿਸਪਲੇ ਕ੍ਰਮ ਵਿੱਚ ਨਹੀਂ, ਅਤੇ ਖਿਡਾਰੀ ਉਨ੍ਹਾਂ ਨੂੰ ਦਿਖਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਮੁੜ-ਕ੍ਰਮਬੱਧ ਕਰਦਾ ਹੈ — ਇੱਕ ਉਡੀਕ ਜੋ ਲਾਈਵ ਅਤੇ ਇੰਟਰਐਕਟਿਵ ਵੀਡੀਓ ਮੁਸ਼ਕਿਲ ਨਾਲ ਬਰਦਾਸ਼ਤ ਕਰ ਸਕਦਾ ਹੈ।', 'ਨਿਰਭਰਤਾ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਨੁਕਸਾਨ ਵੀ ਯਾਤਰਾ ਕਰਦਾ ਹੈ: ਇੱਕ ਫਰੇਮ ਗੁਆਓ ਜਾਂ ਖਰਾਬ ਕਰੋ, ਅਤੇ ਇਸ ਤੋਂ ਭਵਿੱਖਬਾਣੀ ਕੀਤੀ ਗਈ ਹਰ ਫਰੇਮ ਗਲਤੀ ਨੂੰ ਵਿਰਸੇ ਵਿੱਚ ਲੈਂਦੀ ਹੈ, ਜਦੋਂ ਤੱਕ ਅਗਲਾ I ਫਰੇਮ ਚੇਨ ਨੂੰ ਨਹੀਂ ਕੱਟਦਾ।', 'ਲੰਬੇ ਸਮੂਹ ਬਿਹਤਰ ਸੰਕੁਚਿਤ ਹੁੰਦੇ ਹਨ, ਕਿਉਂਕਿ I ਫਰੇਮ ਮਹਿੰਗੇ ਅਤੇ ਦੂਰ-ਦੂਰ ਹੁੰਦੇ ਹਨ।', 'ਛੋਟੇ ਸਮੂਹ ਤੇਜ਼ੀ ਨਾਲ ਖੋਜਦੇ ਹਨ, ਜਲਦੀ ਠੀਕ ਹੋ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਘੱਟ ਦੇਰੀ ਕਰਦੇ ਹਨ।', 'ਹਰ ਵੀਡੀਓ ਜੋ ਤੁਸੀਂ ਕਦੇ ਦੇਖਿਆ ਹੈ ਉਹ ਸਮਝੌਤਾ ਹੈ, ਕਿਸੇ ਦੁਆਰਾ, ਮਕਸਦ ਨਾਲ ਕੀਤਾ ਗਿਆ।'],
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
        with open(os.path.join(SUBS, f"video-codec-fundamentals.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "video-codec-fundamentals.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Not Just Moving Stills', 2: 'Three Kinds of Frame', 3: 'Guess the Motion, Send the Difference', 4: 'Groups of Pictures and the Price of Prediction'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Video Codec Fundamentals ({NAMES[lang]})",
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
