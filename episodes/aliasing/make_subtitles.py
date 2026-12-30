"""Subtitles for the What is Aliasing episode — What is Aliasing?

Created Dec 21, 2026, with the episode (Ep99 of the
108-episode order). Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian,
Brazilian Portuguese, European Portuguese, Chinese and
Punjabi (one label per language, Portuguese split as the sole
exception — the series pattern). Translations are machine
drafts (see the script.<lang>.md headers).

Timing model (identical to the neighbours): segment durations
are computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them.
Sentence windows come from panels.sentence_windows (ASR word
onsets). English chunks are timed by the measured onset of the
first word of each chunk (panels.chunk_bounds), so the English
SRT cues are identical to the burned portrait .ass cues; other
languages split each sentence window by word share (character
share for Chinese).

Outputs: subtitles/aliasing.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/aliasing.en.studio.srt (English, pre-shifted by the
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




FR = [["Une image rendue n'est pas une fenêtre sur la scène.", "C'est une grille de réponses, une par pixel, et chaque réponse vient d'une seule question posée en un seul point : qu'y a-t-il ici ?", 'Un bord diagonal qui traverse cette grille ne peut pas dire : je passe par le coin de ce carré.', "Il ne peut qu'être dedans ou dehors, pixel par pixel — alors le bord sort en escalier.", 'Ces marches sont les fameux crénelages.', "Rendez un mur de briques ou une chemise rayée de loin, et le motif se déforme en larges bandes qui n'ont jamais été dans la scène : un motif de moiré.", "Les deux apparaissent quand le détail de la scène est plus fin que la grille d'échantillons envoyée pour le capturer — et les deux portent le même nom.", "C'est le crénelage.", 'Remarquez ce que la grille ne fait jamais : elle ne regarde jamais entre ses points.', "Tout ce qui se trouve entre deux échantillons voisins n'est jamais interrogé — alors l'image ment : des marches pour une pente, des rayures pour un tissage."], ["Le crénelage n'est pas qu'une affaire d'espace.", 'Échantillonnez quoi que ce soit dans le temps, trop grossièrement, et il ment de la même façon.', "Une caméra de cinéma prend ses échantillons vingt-quatre fois par seconde, et une roue à rayons qui tourne assez vite rompt le marché : d'une image à l'autre, chaque rayon atterrit presque là où le rayon suivant se trouvait, et la roue semble ralentir, s'arrêter — même tourner à l'envers.", "C'est l'effet de roue de chariot, et c'est le crénelage affublé d'une horloge.", "Vous avez vu ses cousins dans des vidéos de téléphone : des hélices figées en pleine rotation alors qu'elles devraient hurler.", "La cadence d'images de la caméra est la fréquence d'échantillonnage, la rotation est le signal, et le marché se rompt exactement comme pour la roue.", "Les bords immobiles se comportent bien ; poussez la caméra, et l'escalier rampe, les textures scintillent, les lignes fines clignotent hors et dans l'existence.", 'Les échantillons sont repris, image après image, et chaque nouvelle grille est légèrement en désaccord avec la précédente.', 'Le mouvement ne crée pas un nouvel artefact.', "Il anime l'ancien."], ['Voici pourquoi cela arrive.', "Prenez une ondulation fine et rapide et échantillonnez-la parcimonieusement : les points peuvent être reliés en l'ondulation véritable — ou en une onde plus lente et plus douce passant par les mêmes points.", 'Deux signaux différents, des échantillons identiques.', "L'image est reconstruite à partir des points — et les points ne peuvent pas vous dire quel signal les a envoyés.", "Alors la reconstruction choisit un candidat — et passé une certaine finesse, elle choisit l'imposteur : l'onde lente, pas la rapide.", "Le faux motif s'appelle un alias, dans le sens ancien du mot : un nom d'emprunt, une fausse identité.", "Poussez l'ondulation véritable toujours plus fine, et l'imposteur fait quelque chose de révélateur : il devient plus lent.", 'La finesse ajoutée, passé le point que vos échantillons peuvent décrire, se relit comme de la lenteur ajoutée — le spectre se replie sur lui-même.', "C'est pourquoi les rayures d'un moiré sont si convaincantes, et si fausses : une reconstruction réelle, d'un signal qui n'a jamais été là."], ['Il y a une ligne dure, et elle a un nom : Nyquist.', 'Pour capturer une ondulation honnêtement, il vous faut au moins deux échantillons par ondulation — un près de la crête, un près du creux.', "Échantillonnez plus lentement que deux fois le détail le plus fin présent, et les imposteurs s'installent ; échantillonnez plus vite, et la reconstruction peut être vraie.", "La musique est échantillonnée un peu plus de deux fois la hauteur la plus élevée que nous puissions entendre, avec un filtre qui rase tout ce qui dépasse la ligne d'abord.", "Un bord dur n'est pas une ondulation bien rangée ; il porte du détail à toutes les échelles, plus fin sans limite, alors aucune grille de pixels ne l'échantillonne assez vite.", 'Un peu de crénelage survit toujours.', "En principe, il n'y a que deux défenses : échantillonner plus vite, ou retirer le détail trop fin avant d'échantillonner — chaque remède de cette section est l'un de ces gestes, ou un faux-semblant.", "Les épisodes sur le filtrage ont combattu cette même loi à l'intérieur des textures, au moment où une texture est lue.", "Cette section la combat au moment où l'image elle-même est dessinée — et elle commence, au prochain épisode, par le remède le plus brutal de tous : prendre plus d'échantillons."]]
ES = [['Una imagen renderizada no es una ventana a la escena.', 'Es una cuadrícula de respuestas, una por píxel, y cada respuesta viene de hacer una sola pregunta en un solo punto: ¿qué hay aquí?', 'Un borde diagonal que cruza esa cuadrícula no puede decir: paso por la esquina de este cuadrado.', 'Solo puede estar dentro o fuera, píxel a píxel — así que el borde sale como una escalera.', 'Esos escalones son los famosos dientes de sierra.', 'Renderiza una pared de ladrillos o una camisa de rayas desde lejos, y el patrón se deforma en bandas anchas que nunca estuvieron en la escena: un patrón de moiré.', 'Ambos aparecen cuando el detalle de la escena es más fino que la cuadrícula de muestras enviada para capturarlo — y ambos tienen el mismo nombre.', 'Esto es el aliasing.', 'Fíjate en lo que la cuadrícula nunca hace: nunca mira entre sus puntos.', 'Todo lo que hay entre dos muestras vecinas nunca es interrogado — así que la imagen miente: escaleras por una pendiente, rayas por un tejido.'], ['El aliasing no es solo cosa del espacio.', 'Muestrea cualquier cosa en el tiempo, demasiado grueso, y miente de la misma manera.', 'Una cámara de cine toma sus muestras veinticuatro veces por segundo, y una rueda de radios que gira lo bastante rápido rompe el trato: entre fotogramas, cada radio cae casi donde estaba el radio siguiente, y la rueda parece frenar, detenerse — incluso girar hacia atrás.', 'Ese es el efecto de rueda de carro, y es el aliasing con un reloj puesto.', 'Has visto a sus primos en vídeos de teléfono: hélices congeladas en pleno giro cuando deberían estar gritando.', 'La velocidad de fotogramas de la cámara es la frecuencia de muestreo, el giro es la señal, y el trato se rompe exactamente como con la rueda.', 'Los bordes quietos se comportan; empuja la cámara, y la escalera se arrastra, las texturas titilan, las líneas finas parpadean dentro y fuera de la existencia.', 'Las muestras se vuelven a tomar, fotograma tras fotograma, y cada nueva cuadrícula discrepa ligeramente de la anterior.', 'El movimiento no crea un artefacto nuevo.', 'Anima el antiguo.'], ['He aquí por qué ocurre.', 'Toma una ondulación fina y rápida y muéstreala escasamente: los puntos pueden unirse en la ondulación verdadera — o en una onda más lenta y suave que pasa por los mismos puntos.', 'Dos señales diferentes, muestras idénticas.', 'La imagen se reconstruye desde los puntos — y los puntos no pueden decirte qué señal los envió.', 'Así que la reconstrucción elige un candidato — y pasada cierta finura, elige al impostor: la onda lenta, no la rápida.', 'El patrón falso se llama un alias, en el sentido antiguo de la palabra: un nombre asumido, una identidad falsa.', 'Empuja la ondulación verdadera cada vez más fina, y el impostor hace algo revelador: se vuelve más lento.', 'La finura añadida, pasado el punto que tus muestras pueden describir, se lee de vuelta como lentitud añadida — el espectro se pliega sobre sí mismo.', 'Por eso las rayas de un moiré son tan convincentes, y tan falsas: una reconstrucción real, de una señal que nunca estuvo allí.'], ['Hay una línea dura, y tiene un nombre: Nyquist.', 'Para capturar una ondulación honestamente, necesitas al menos dos muestras por ondulación — una cerca de la cresta, una cerca del valle.', 'Muestrea más lento que el doble del detalle más fino presente, y los impostores se instalan; muestrea más rápido, y la reconstrucción puede ser verdadera.', 'La música se muestrea un poco más del doble del tono más alto que podemos oír, con un filtro que afeita todo lo que está por encima de la línea primero.', 'Un borde duro no es una ondulación ordenada; lleva detalle en cada escala, más fino sin límite, así que ninguna cuadrícula de píxeles lo muestrea lo bastante rápido.', 'Algo de aliasing siempre sobrevive.', 'En principio solo hay dos defensas: muestrear más rápido, o eliminar el detalle demasiado fino antes de muestrear — cada cura de esta sección es uno de esos movimientos, o una falsificación de ellos.', 'Los episodios de filtrado lucharon contra esta misma ley dentro de las texturas, en el momento en que una textura se lee.', 'Esta sección la lucha en el momento en que la propia imagen se dibuja — y empieza, en el próximo episodio, con la cura más contundente de todas: tomar más muestras.']]
IT = [["Un'immagine renderizzata non è una finestra sulla scena.", "È una griglia di risposte, una per pixel, e ogni risposta viene dal porre una sola domanda in un solo punto: cosa c'è qui?", "Un bordo diagonale che attraversa quella griglia non può dire: passo per l'angolo di questo quadrato.", 'Può solo essere dentro o fuori, pixel per pixel — così il bordo esce come una scala.', 'Quei gradini sono i famosi scalettamenti.', 'Renderizza un muro di mattoni o una camicia a righe da lontano, e il motivo si deforma in ampie bande che non sono mai state nella scena: un motivo moiré.', 'Entrambi compaiono quando il dettaglio nella scena è più fine della griglia di campioni mandata a catturarlo — ed entrambi hanno lo stesso nome.', "Questo è l'aliasing.", 'Nota ciò che la griglia non fa mai: non guarda mai tra i suoi punti.', "Tutto ciò che sta tra due campioni vicini non viene mai interrogato — così l'immagine mente: scale per una pendenza, righe per una trama."], ["L'aliasing non riguarda solo lo spazio.", 'Campiona qualsiasi cosa nel tempo, troppo grossolanamente, e mente allo stesso modo.', "Una cinepresa prende i suoi campioni ventiquattro volte al secondo, e una ruota a raggi che gira abbastanza veloce rompe il patto: tra un fotogramma e l'altro, ogni raggio atterra quasi dove si trovava il raggio seguente, e la ruota sembra rallentare, fermarsi — perfino girare all'indietro.", "Questo è l'effetto ruota di carro, ed è l'aliasing con indosso un orologio.", 'Hai visto i suoi cugini nei video da telefono: eliche congelate a metà rotazione quando dovrebbero urlare.', 'La frequenza dei fotogrammi della camera è la frequenza di campionamento, la rotazione è il segnale, e il patto si rompe esattamente come per la ruota.', "I bordi fermi si comportano bene; spingi la camera, e la scala striscia, le texture scintillano, le linee sottili lampeggiano dentro e fuori dall'esistenza.", 'I campioni vengono ripresi, fotogramma dopo fotogramma, e ogni nuova griglia è in lieve disaccordo con la precedente.', 'Il movimento non crea un nuovo artefatto.', 'Anima quello vecchio.'], ['Ecco perché succede.', "Prendi un'ondulazione fine e veloce e campionela sparsamente: i punti possono essere uniti nell'ondulazione vera — o in un'onda più lenta e liscia che passa per gli stessi identici punti.", 'Due segnali diversi, campioni identici.', "L'immagine viene ricostruita dai punti — e i punti non possono dirti quale segnale li ha mandati.", "Così la ricostruzione sceglie un candidato — e oltre una certa finezza, sceglie l'impostore: l'onda lenta, non quella veloce.", 'Il motivo falso si chiama alias, nel senso antico della parola: un nome assunto, una falsa identità.', "Spingi l'ondulazione vera sempre più fine, e l'impostore fa qualcosa di rivelatore: diventa più lento.", 'La finezza aggiunta, oltre il punto che i tuoi campioni possono descrivere, si rilegge come lentezza aggiunta — lo spettro si ripiega su sé stesso.', "Ecco perché le righe di un moiré sono così convincenti, e così false: una ricostruzione reale, di un segnale che non c'è mai stato."], ["C'è una linea dura, e ha un nome: Nyquist.", "Per catturare un'ondulazione onestamente, servono almeno due campioni per ondulazione — uno vicino alla cresta, uno vicino al ventre.", 'Campiona più lentamente del doppio del dettaglio più fine presente, e gli impostori si insediano; campiona più velocemente, e la ricostruzione può essere vera.', 'La musica viene campionata poco più del doppio del tono più alto che possiamo udire, con un filtro che rade via tutto ciò che sta sopra la linea per primo.', "Un bordo duro non è un'ondulazione ordinata; porta dettaglio a ogni scala, più fine senza limite, così nessuna griglia di pixel lo campiona abbastanza velocemente.", "Un po' di aliasing sopravvive sempre.", 'In principio ci sono solo due difese: campionare più velocemente, o rimuovere il dettaglio troppo fine prima di campionare — ogni cura in questa sezione è una di queste due mosse, o una loro imitazione.', 'Gli episodi sul filtraggio hanno combattuto questa stessa legge dentro le texture, nel momento in cui una texture viene letta.', "Questa sezione la combatte nel momento in cui l'immagine stessa viene disegnata — e inizia, nel prossimo episodio, con la cura più brutale di tutte: prendere più campioni."]]
PT_BR = [['Uma imagem renderizada não é uma janela para a cena.', 'É uma grade de respostas, uma por pixel, e cada resposta vem de fazer uma única pergunta em um único ponto: o que há aqui?', 'Uma borda diagonal cruzando essa grade não pode dizer: eu passo pelo canto deste quadrado.', 'Ela só pode estar dentro ou fora, pixel por pixel — então a borda sai como uma escada.', 'Esses degraus são os famosos serrilhados.', 'Renderize uma parede de tijolos ou uma camisa listrada de longe, e o padrão se deforma em faixas largas que nunca estiveram na cena: um padrão moiré.', 'Ambos aparecem quando o detalhe da cena é mais fino que a grade de amostras enviada para capturá-lo — e ambos têm o mesmo nome.', 'Isso é aliasing.', 'Repare no que a grade nunca faz: ela nunca olha entre os seus pontos.', 'Tudo entre duas amostras vizinhas nunca é perguntado — então a imagem mente: escadas por uma inclinação, listras por uma trama.'], ['O aliasing não é só sobre espaço.', 'Amostre qualquer coisa no tempo, grosseiramente demais, e ela mente do mesmo jeito.', 'Uma câmera de cinema tira suas amostras vinte e quatro vezes por segundo, e uma roda de raios girando rápido o bastante quebra o acordo: entre quadros, cada raio pousa quase onde o raio seguinte estava, e a roda parece desacelerar, parar — até girar para trás.', 'Esse é o efeito roda de carroça, e é o aliasing vestindo um relógio.', 'Você já viu seus primos em vídeos de celular: hélices congeladas no meio do giro quando deveriam estar gritando.', 'A taxa de quadros da câmera é a taxa de amostragem, o giro é o sinal, e o acordo se quebra exatamente como com a roda.', 'Bordas paradas se comportam; empurre a câmera, e a escada rasteja, as texturas tremeluzem, linhas finas piscam para dentro e fora da existência.', 'As amostras são retomadas, quadro após quadro, e cada nova grade discorda levemente da anterior.', 'O movimento não cria um artefato novo.', 'Ele anima o antigo.'], ['Eis por que isso acontece.', 'Pegue uma ondulação fina e rápida e amostre-a esparsamente: os pontos podem ser ligados na ondulação verdadeira — ou em uma onda mais lenta e suave que passa pelos mesmíssimos pontos.', 'Dois sinais diferentes, amostras idênticas.', 'A imagem é reconstruída a partir dos pontos — e os pontos não podem dizer qual sinal os enviou.', 'Então a reconstrução escolhe um candidato — e além de certa finura, escolhe o impostor: a onda lenta, não a rápida.', 'O padrão falso é chamado de alias, no sentido antigo da palavra: um nome assumido, uma identidade falsa.', 'Empurre a ondulação verdadeira cada vez mais fina, e o impostor faz algo revelador: fica mais lento.', 'A finura adicionada, além do ponto que suas amostras podem descrever, se lê de volta como lentidão adicionada — o espectro se dobra sobre si mesmo.', 'É por isso que as listras de um moiré são tão convincentes, e tão erradas: uma reconstrução real, de um sinal que nunca esteve lá.'], ['Existe uma linha dura, e ela tem um nome: Nyquist.', 'Para capturar uma ondulação honestamente, você precisa de pelo menos duas amostras por ondulação — uma perto da crista, uma perto do vale.', 'Amostre mais devagar que o dobro do detalhe mais fino presente, e os impostores se instalam; amostre mais rápido, e a reconstrução pode ser verdadeira.', 'A música é amostrada um pouco mais que o dobro da altura mais alta que conseguimos ouvir, com um filtro raspando tudo acima da linha primeiro.', 'Uma borda dura não é uma ondulação arrumada; ela carrega detalhe em todas as escalas, mais fino sem limite, então nenhuma grade de pixels a amostra rápido o bastante.', 'Um pouco de aliasing sempre sobrevive.', 'Em princípio, há apenas duas defesas: amostrar mais rápido, ou remover o detalhe fino demais antes de amostrar — cada cura nesta seção é um desses movimentos, ou uma falsificação deles.', 'Os episódios de filtragem lutaram contra essa mesma lei dentro das texturas, no momento em que uma textura é lida.', 'Esta seção a luta no momento em que a própria imagem é desenhada — e começa, no próximo episódio, com a cura mais bruta de todas: tirar mais amostras.']]
PT_PT = PT_BR
ZH = [['一幅渲染出的图像不是通向场景的一扇窗。', '它是一格一格的答案，每个像素一个，而每个答案都来自在一个点上问一个问题：这里有什么？', '一条穿过这格子的对角边无法说：我从这个方格的角上经过。', '它只能在一个像素里是内、在另一个像素里是外——于是这条边出来成了一道楼梯。', '这些台阶就是著名的锯齿。', '从远处渲染一面砖墙或一件条纹衬衫，图案会扭曲成宽阔的带子，而这些带子从未在场景中出现过：一种莫尔条纹。', '两者都出现在当场景中的细节比被派去捕捉它的采样格子更精细时——而且两者有同一个名字。', '这就是混叠。', '注意这格子永远不做的事：它从不看它的点与点之间。', '两个相邻采样点之间的一切从未被问到——于是图像就这样撒谎：斜坡处是楼梯，织纹处是条纹。'], ['混叠不只是关于空间的。', '在时间上采样任何东西，采得太粗，它会以同样的方式撒谎。', '电影摄影机每秒采样二十四次，而一只有辐条的轮子转得足够快就会打破这笔交易：在帧与帧之间，每根辐条几乎落在下一根辐条曾经所在的位置，轮子看起来慢下来、停下来——甚至倒转。', '这就是马车轮效应，是戴着一只时钟的混叠。', '你在手机视频里见过它的表亲：螺旋桨在应该尖叫的时候却冻结在旋转中。', '摄影机的帧率就是采样率，旋转就是信号，而交易破裂的方式与轮子的情形完全一样。', '静止的边缘表现良好；推动摄影机，楼梯就爬行，纹理闪烁，细线在存在与不存在之间闪烁。', '采样被一帧又一帧地重新获取，而每一格新的答案都与上一格略有不同。', '运动不会创造一种新的伪影。', '它让旧的那种动了起来。'], ['这就是它发生的原因。', '取一条精细而快速的波纹，稀疏地采样它：这些点可以连成那条真正的波纹——也可以连成一条更慢、更平滑、穿过同样这些点的波。', '两个不同的信号，相同的采样。', '图像是从这些点重建的，而这些点无法告诉你是哪一个信号发送了它们。', '于是重建挑选了一个候选者——而超过某种精细程度，它挑中的是冒名者：慢的那条波，不是快的那条。', '这个虚假的图案被称为别名，用这个词的古老含义：一个假冒的名字，一个虚假的身份。', '把真正的波纹推得越来越细，冒名者会做一件很有启示性的事：它变得更慢。', '增加的精细，超过你的采样能够描述的点，会被读回为增加的缓慢——频谱折叠回它自己身上。', '这就是为什么莫尔的条纹如此令人信服，又如此错误：它们是一次真实的重建，重建的是一个从未存在过的信号。'], ['有一条硬线，它有一个名字：奈奎斯特。', '要诚实地捕捉一条波纹，你每个波纹至少需要两个采样点——一个靠近波峰，一个靠近波谷。', '采样慢于现存最精细细节的两倍，冒名者就会入驻；采样更快，重建就可能是真的。', '音乐的采样速度略高于我们能听到的最高音高的两倍，并用一个滤波器先把线以上的一切都削掉。', '一条硬边不是一条整齐的波纹；它在每一个尺度上都携带细节，无限地更细，所以没有任何像素格子能足够快地采样它。', '总有一些混叠会存活下来。', '原则上只有两种防御：采样更快，或者在采样之前去除过于精细的细节——而本节中的每一种疗法都是这两种做法之一，或者是它们的伪造。', '滤波的那些剧集在纹理内部与同一条定律作战，在纹理被读取的那一刻。', '本节在图像本身被绘制的那一刻与它作战——并且从下一集开始，用所有疗法中最笨的一种：采取更多的采样。']]
PA = [['ਇੱਕ ਰੈਂਡਰ ਕੀਤੀ ਤਸਵੀਰ ਸੀਨ ਵੱਲ ਇੱਕ ਖਿੜਕੀ ਨਹੀਂ ਹੈ।', "ਇਹ ਜਵਾਬਾਂ ਦਾ ਇੱਕ ਗਰਿੱਡ ਹੈ, ਹਰ ਪਿਕਸਲ ਲਈ ਇੱਕ, ਅਤੇ ਹਰ ਜਵਾਬ ਇੱਕ ਬਿੰਦੂ 'ਤੇ ਇੱਕ ਸਵਾਲ ਪੁੱਛਣ ਤੋਂ ਆਉਂਦਾ ਹੈ: ਇੱਥੇ ਕੀ ਹੈ?", 'ਇਸ ਗਰਿੱਡ ਨੂੰ ਪਾਰ ਕਰਦੀ ਇੱਕ ਤਿਰਛੀ ਕਿਨਾਰੀ ਇਹ ਨਹੀਂ ਕਹਿ ਸਕਦੀ: ਮੈਂ ਇਸ ਵਰਗ ਦੇ ਕੋਨੇ ਵਿੱਚੋਂ ਲੰਘਦੀ ਹਾਂ।', 'ਇਹ ਸਿਰਫ਼ ਅੰਦਰ ਜਾਂ ਬਾਹਰ ਹੋ ਸਕਦੀ ਹੈ, ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ — ਇਸ ਲਈ ਕਿਨਾਰੀ ਇੱਕ ਪੌੜੀ ਵਾਂਗ ਨਿਕਲਦੀ ਹੈ।', 'ਉਹ ਪੌੜੀਆਂ ਮਸ਼ਹੂਰ ਜੈਗੀਜ਼ ਹਨ।', 'ਇੱਕ ਇੱਟਾਂ ਵਾਲੀ ਕੰਧ ਜਾਂ ਇੱਕ ਧਾਰੀਦਾਰ ਕਮੀਜ਼ ਨੂੰ ਦੂਰੋਂ ਰੈਂਡਰ ਕਰੋ, ਅਤੇ ਪੈਟਰਨ ਵੱਡੀਆਂ ਪੱਟੀਆਂ ਵਿੱਚ ਮੁੜ ਜਾਂਦਾ ਹੈ ਜੋ ਸੀਨ ਵਿੱਚ ਕਦੇ ਸਨ ਹੀ ਨਹੀਂ: ਇੱਕ ਮੋਆਰੇ ਪੈਟਰਨ।', 'ਦੋਵੇਂ ਉਦੋਂ ਦਿਸਦੇ ਹਨ ਜਦੋਂ ਸੀਨ ਦਾ ਵੇਰਵਾ ਉਸਨੂੰ ਫੜਨ ਲਈ ਭੇਜੇ ਗਏ ਨਮੂਨਿਆਂ ਦੇ ਗਰਿੱਡ ਨਾਲੋਂ ਬਾਰੀਕ ਹੁੰਦਾ ਹੈ — ਅਤੇ ਦੋਵਾਂ ਦਾ ਇੱਕੋ ਨਾਮ ਹੈ।', 'ਇਹ ਏਲੀਅਸਿੰਗ ਹੈ।', 'ਧਿਆਨ ਦਿਓ ਗਰਿੱਡ ਕੀ ਕਦੇ ਨਹੀਂ ਕਰਦਾ: ਇਹ ਆਪਣੇ ਬਿੰਦੂਆਂ ਦੇ ਵਿਚਕਾਰ ਕਦੇ ਨਹੀਂ ਵੇਖਦਾ।', 'ਦੋ ਗੁਆਂਢੀ ਨਮੂਨਿਆਂ ਦੇ ਵਿਚਕਾਰ ਹਰ ਚੀਜ਼ ਬਾਰੇ ਕਦੇ ਪੁੱਛਿਆ ਹੀ ਨਹੀਂ ਜਾਂਦਾ — ਇਸ ਲਈ ਤਸਵੀਰ ਝੂਠ ਬੋਲਦੀ ਹੈ: ਢਲਾਨ ਲਈ ਪੌੜੀਆਂ, ਬੁਣਤੀ ਲਈ ਧਾਰੀਆਂ।'], ['ਏਲੀਅਸਿੰਗ ਸਿਰਫ਼ ਸਪੇਸ ਬਾਰੇ ਨਹੀਂ ਹੈ।', 'ਸਮੇਂ ਵਿੱਚ ਕਿਸੇ ਵੀ ਚੀਜ਼ ਦਾ ਨਮੂਨਾ ਲਓ, ਬਹੁਤ ਮੋਟੇ ਤਰੀਕੇ ਨਾਲ, ਅਤੇ ਇਹ ਉਸੇ ਤਰ੍ਹਾਂ ਝੂਠ ਬੋਲਦੀ ਹੈ।', 'ਇੱਕ ਫਿਲਮ ਕੈਮਰਾ ਆਪਣੇ ਨਮੂਨੇ ਇੱਕ ਸਕਿੰਟ ਵਿੱਚ ਚੌਵੀ ਵਾਰ ਲੈਂਦਾ ਹੈ, ਅਤੇ ਤੀਲੀਆਂ ਵਾਲਾ ਇੱਕ ਪਹੀਆ ਜੋ ਕਾਫ਼ੀ ਤੇਜ਼ ਘੁੰਮਦਾ ਹੈ ਸੌਦਾ ਤੋੜ ਦਿੰਦਾ ਹੈ: ਫਰੇਮਾਂ ਵਿਚਕਾਰ, ਹਰ ਤੀਲੀ ਲਗਭਗ ਉੱਥੇ ਉਤਰਦੀ ਹੈ ਜਿੱਥੇ ਅਗਲੀ ਤੀਲੀ ਸੀ, ਅਤੇ ਪਹੀਆ ਹੌਲੀ ਹੁੰਦਾ, ਰੁਕਦਾ — ਸਗੋਂ ਉਲਟਾ ਘੁੰਮਦਾ ਵੀ ਦਿਸਦਾ ਹੈ।', 'ਇਹ ਵੈਗਨ-ਵ੍ਹੀਲ ਪ੍ਰਭਾਵ ਹੈ, ਅਤੇ ਇਹ ਘੜੀ ਪਾਈ ਹੋਈ ਏਲੀਅਸਿੰਗ ਹੈ।', 'ਤੁਸੀਂ ਇਸਦੇ ਚਚੇਰੇ ਭਰਾਵਾਂ ਨੂੰ ਫ਼ੋਨ ਫੁਟੇਜ ਵਿੱਚ ਵੇਖਿਆ ਹੈ: ਪ੍ਰੋਪੈਲਰ ਘੁੰਮਣ ਦੇ ਵਿਚਕਾਰ ਜੰਮੇ ਹੋਏ ਜਦੋਂ ਉਹਨਾਂ ਨੂੰ ਚੀਕਣਾ ਚਾਹੀਦਾ ਸੀ।', 'ਕੈਮਰੇ ਦੀ ਫਰੇਮ ਦਰ ਨਮੂਨਾ ਦਰ ਹੈ, ਘੁੰਮਣਾ ਸਿਗਨਲ ਹੈ, ਅਤੇ ਸੌਦਾ ਬਿਲਕੁਲ ਉਸੇ ਤਰ੍ਹਾਂ ਟੁੱਟਦਾ ਹੈ ਜਿਵੇਂ ਪਹੀਏ ਲਈ ਟੁੱਟਦਾ ਹੈ।', 'ਬੈਠੇ ਹੋਏ ਕਿਨਾਰੇ ਵਰਤਾਅ ਠੀਕ ਕਰਦੇ ਹਨ; ਕੈਮਰੇ ਨੂੰ ਧੱਕੋ, ਅਤੇ ਪੌੜੀ ਰੀਂਗਦੀ ਹੈ, ਟੈਕਸਚਰ ਚਮਕਦੇ ਹਨ, ਪਤਲੀਆਂ ਲਕੀਰਾਂ ਹੋਂਦ ਦੇ ਅੰਦਰ-ਬਾਹਰ ਝਪਕਦੀਆਂ ਹਨ।', 'ਨਮੂਨੇ ਮੁੜ ਲਏ ਜਾਂਦੇ ਹਨ, ਫਰੇਮ ਦਰ ਫਰੇਮ, ਅਤੇ ਜਵਾਬਾਂ ਦਾ ਹਰ ਨਵਾਂ ਗਰਿੱਡ ਪਿਛਲੇ ਨਾਲੋਂ ਥੋੜ੍ਹਾ ਅਸਹਿਮਤ ਹੁੰਦਾ ਹੈ।', 'ਗਤੀ ਇੱਕ ਨਵੀਂ ਕਲਾਕ੍ਰਿਤੀ ਨਹੀਂ ਬਣਾਉਂਦੀ।', 'ਇਹ ਪੁਰਾਣੀ ਨੂੰ ਜੀਵਿਤ ਕਰਦੀ ਹੈ।'], ['ਇਹ ਹੈ ਕਿ ਇਹ ਕਿਉਂ ਹੁੰਦਾ ਹੈ।', 'ਇੱਕ ਬਾਰੀਕ, ਤੇਜ਼ ਲਹਿਰ ਲਓ ਅਤੇ ਇਸਦਾ ਘੱਟ ਨਮੂਨਾ ਲਓ: ਬਿੰਦੂਆਂ ਨੂੰ ਸੱਚੀ ਲਹਿਰ ਵਿੱਚ ਜੋੜਿਆ ਜਾ ਸਕਦਾ ਹੈ — ਜਾਂ ਇੱਕ ਹੌਲੀ, ਮੁਲਾਇਮ ਲਹਿਰ ਵਿੱਚ ਜੋ ਉਹਨਾਂ ਹੀ ਬਿੰਦੂਆਂ ਵਿੱਚੋਂ ਲੰਘਦੀ ਹੈ।', 'ਦੋ ਵੱਖਰੇ ਸਿਗਨਲ, ਇੱਕੋ ਜਿਹੇ ਨਮੂਨੇ।', 'ਤਸਵੀਰ ਬਿੰਦੂਆਂ ਤੋਂ ਮੁੜ ਬਣਾਈ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਬਿੰਦੂ ਤੁਹਾਨੂੰ ਨਹੀਂ ਦੱਸ ਸਕਦੇ ਕਿ ਕਿਸ ਸਿਗਨਲ ਨੇ ਉਹਨਾਂ ਨੂੰ ਭੇਜਿਆ।', 'ਇਸ ਲਈ ਮੁੜ-ਬਣਤਰ ਇੱਕ ਉਮੀਦਵਾਰ ਚੁਣਦੀ ਹੈ — ਅਤੇ ਇੱਕ ਖਾਸ ਬਾਰੀਕੀ ਤੋਂ ਪਰੇ, ਇਹ ਧੋਖੇਬਾਜ਼ ਨੂੰ ਚੁਣਦੀ ਹੈ: ਹੌਲੀ ਲਹਿਰ, ਤੇਜ਼ ਵਾਲੀ ਨਹੀਂ।', 'ਝੂਠੇ ਪੈਟਰਨ ਨੂੰ ਏਲੀਅਸ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਸ਼ਬਦ ਦੇ ਪੁਰਾਣੇ ਅਰਥ ਵਿੱਚ: ਇੱਕ ਮੰਨਿਆ ਹੋਇਆ ਨਾਮ, ਇੱਕ ਝੂਠੀ ਪਛਾਣ।', 'ਸੱਚੀ ਲਹਿਰ ਨੂੰ ਹੋਰ ਬਾਰੀਕ ਧੱਕੋ, ਅਤੇ ਧੋਖੇਬਾਜ਼ ਕੁਝ ਦੱਸਣ ਵਾਲਾ ਕਰਦਾ ਹੈ: ਇਹ ਹੌਲੀ ਹੋ ਜਾਂਦਾ ਹੈ।', 'ਵਧੀ ਹੋਈ ਬਾਰੀਕੀ, ਉਸ ਬਿੰਦੂ ਤੋਂ ਪਰੇ ਜਿਸਦਾ ਵਰਣਨ ਤੁਹਾਡੇ ਨਮੂਨੇ ਕਰ ਸਕਦੇ ਹਨ, ਵਧੀ ਹੋਈ ਹੌਲੀ ਵਜੋਂ ਵਾਪਸ ਪੜ੍ਹੀ ਜਾਂਦੀ ਹੈ — ਸਪੈਕਟ੍ਰਮ ਆਪਣੇ ਆਪ ਉੱਤੇ ਮੁੜ ਜਾਂਦਾ ਹੈ।', 'ਇਸੇ ਲਈ ਮੋਆਰੇ ਦੀਆਂ ਧਾਰੀਆਂ ਇੰਨੀਆਂ ਯਕੀਨਨ, ਅਤੇ ਇੰਨੀਆਂ ਗਲਤ ਹਨ: ਇੱਕ ਅਸਲੀ ਮੁੜ-ਬਣਤਰ, ਇੱਕ ਸਿਗਨਲ ਦੀ ਜੋ ਕਦੇ ਉੱਥੇ ਸੀ ਹੀ ਨਹੀਂ।'], ['ਇੱਕ ਸਖ਼ਤ ਲਕੀਰ ਹੈ, ਅਤੇ ਇਸਦਾ ਇੱਕ ਨਾਮ ਹੈ: ਨਾਈਕੁਇਸਟ।', 'ਇੱਕ ਲਹਿਰ ਨੂੰ ਇਮਾਨਦਾਰੀ ਨਾਲ ਫੜਨ ਲਈ, ਤੁਹਾਨੂੰ ਹਰ ਲਹਿਰ ਲਈ ਘੱਟੋ-ਘੱਟ ਦੋ ਨਮੂਨੇ ਚਾਹੀਦੇ ਹਨ — ਇੱਕ ਸਿਖਰ ਦੇ ਨੇੜੇ, ਇੱਕ ਘਾਟੀ ਦੇ ਨੇੜੇ।', 'ਮੌਜੂਦ ਸਭ ਤੋਂ ਬਾਰੀਕ ਵੇਰਵੇ ਦੇ ਦੁੱਗਣੇ ਨਾਲੋਂ ਹੌਲੀ ਨਮੂਨਾ ਲਓ, ਅਤੇ ਧੋਖੇਬਾਜ਼ ਅੰਦਰ ਆ ਜਾਂਦੇ ਹਨ; ਤੇਜ਼ ਨਮੂਨਾ ਲਓ, ਅਤੇ ਮੁੜ-ਬਣਤਰ ਸੱਚੀ ਹੋ ਸਕਦੀ ਹੈ।', 'ਸੰਗੀਤ ਦਾ ਨਮੂਨਾ ਸਾਡੇ ਸੁਣ ਸਕਣ ਵਾਲੀ ਸਭ ਤੋਂ ਉੱਚੀ ਪਿੱਚ ਨਾਲੋਂ ਥੋੜ੍ਹਾ ਦੁੱਗਣੇ ਤੋਂ ਵੱਧ ਲਿਆ ਜਾਂਦਾ ਹੈ, ਇੱਕ ਫਿਲਟਰ ਨਾਲ ਜੋ ਪਹਿਲਾਂ ਲਕੀਰ ਤੋਂ ਉੱਪਰ ਦੀ ਹਰ ਚੀਜ਼ ਨੂੰ ਕੱਟ ਦਿੰਦਾ ਹੈ।', "ਇੱਕ ਸਖ਼ਤ ਕਿਨਾਰਾ ਇੱਕ ਸਾਫ਼ ਲਹਿਰ ਨਹੀਂ ਹੈ; ਇਹ ਹਰ ਪੈਮਾਨੇ 'ਤੇ ਵੇਰਵਾ ਰੱਖਦਾ ਹੈ, ਬਿਨਾਂ ਸੀਮਾ ਦੇ ਬਾਰੀਕ, ਇਸ ਲਈ ਕੋਈ ਪਿਕਸਲ ਗਰਿੱਡ ਇਸਦਾ ਕਾਫ਼ੀ ਤੇਜ਼ ਨਮੂਨਾ ਨਹੀਂ ਲੈਂਦਾ।", 'ਕੁਝ ਏਲੀਅਸਿੰਗ ਹਮੇਸ਼ਾ ਬਚ ਜਾਂਦੀ ਹੈ।', 'ਸਿਧਾਂਤ ਵਿੱਚ ਸਿਰਫ਼ ਦੋ ਬਚਾਅ ਹਨ: ਤੇਜ਼ ਨਮੂਨਾ ਲਓ, ਜਾਂ ਨਮੂਨਾ ਲੈਣ ਤੋਂ ਪਹਿਲਾਂ ਬਹੁਤ ਬਾਰੀਕ ਵੇਰਵਾ ਹਟਾ ਦਿਓ — ਇਸ ਭਾਗ ਦੀ ਹਰ ਦਵਾਈ ਇਹਨਾਂ ਦੋ ਚਾਲਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ, ਜਾਂ ਉਹਨਾਂ ਦੀ ਨਕਲ।', 'ਫਿਲਟਰਿੰਗ ਵਾਲੇ ਐਪੀਸੋਡਾਂ ਨੇ ਟੈਕਸਚਰਾਂ ਦੇ ਅੰਦਰ ਇਸੇ ਕਾਨੂੰਨ ਨਾਲ ਲੜਾਈ ਕੀਤੀ, ਉਸ ਪਲ ਜਦੋਂ ਇੱਕ ਟੈਕਸਚਰ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ।', 'ਇਹ ਭਾਗ ਉਸ ਪਲ ਇਸ ਨਾਲ ਲੜਦਾ ਹੈ ਜਦੋਂ ਤਸਵੀਰ ਖੁਦ ਬਣਾਈ ਜਾਂਦੀ ਹੈ — ਅਤੇ ਇਹ ਅਗਲੇ ਐਪੀਸੋਡ ਵਿੱਚ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, ਸਭ ਤੋਂ ਮੋਟੀ ਦਵਾਈ ਨਾਲ: ਹੋਰ ਨਮੂਨੇ ਲਓ।']]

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
        with open(os.path.join(SUBS, f"aliasing.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "aliasing.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Stairs and Stripes', 2: 'The Wheel That Turns Backward', 3: 'The Impostor', 4: 'The Two-Sample Law'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Aliasing ({NAMES[lang]})",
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
