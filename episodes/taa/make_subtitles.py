"""Subtitles for the ISO episode — What is TAA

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

Outputs: subtitles/taa.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/taa.en.studio.srt (English, pre-shifted by the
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




# TAA (Ep103) subtitle translations — sentence-aligned to the English
# beats (11/9/11/13). Machine drafts for owner review.
# NOTE: beat 1 sentence 2 carried the flagged "Episode eighty-eight"
# line; the owner ruled eighty-eight -> ninety-nine on Dec 21,
# 2026, and the fix is applied in every language below.
# RETARGET (Dec 21, 2026, 22:03 EST): the atlas structure shift
# (Cameras capture trio) moved Aliasing to Episode 102, so the
# line now reads "Episode One Hundred Two" in every language
# and the beat was re-recorded. See the episode manifest.

FR = [["L'anti-crénelage temporel a un problème d'identité, alors réglons-le d'abord.", 'Le nom a servi à deux choses différentes.', "La plus ancienne est toute une classe de techniques contre le crénelage temporel lui-même — l'effet de roue de chariot de l'épisode cent neuf, les roues qui tournent à l'envers, le mouvement qui stroboscope d'image en image.", "Sa boîte à outils était l'exposition et le flou : simuler la traînée qu'un appareil donne à une roue rapide.", "La technique moderne qui porte le nom — formellement, le suréchantillonnage amorti temporellement — est une méthode d'anti-crénelage spatial.", 'Son résumé en une ligne : le suréchantillonnage est la référence, et personne ne peut se le payer — alors étalez son coût dans le temps.', "Prenez quelques échantillons cette image, quelques autres la suivante, et gardez le travail de chaque image, fondu dans l'image que vous regardez maintenant.", 'Les premières vitrines furent Halo: Reach et Crysis 2.', "En une décennie, elle était devenue la réponse par défaut du rendu temps réel — l'anti-crénelage le plus répandu dans les moteurs modernes."], ['Son moteur est une imperfection délibérée appelée jitter.', "À chaque image, la scène est rendue décalée d'une fraction de pixel — un petit coup, de côté et vers le haut ou le bas, suivant un motif conçu pour répartir les coups uniformément, comme la suite de Halton.", 'Image après image, chaque pixel est échantillonné à une position légèrement différente en lui-même : cette image près du centre, la suivante vers un coin.', "Seul, cela ferait simplement trembler l'image.", "À la place, le moteur de rendu garde un tampon d'historique — l'image accumulée des images précédentes — et fond chaque nouvelle image dedans.", "Les échantillons sont amortis — payés par versements — et une scène immobile converge vers la réponse en force brute à à peine plus d'un échantillon par image.", "Gardez la caméra immobile et, en quelques images, l'image a rassemblé ses dizaines d'échantillons et s'est stabilisée.", 'Coupez vers un nouveau plan et le tampon repart de zéro — voilà pourquoi la première image après une coupure est la plus rugueuse que le TAA vous montrera jamais.'], ["Le hic, c'est que le monde ne reste pas en place.", "La surface sous un pixel cette image était ailleurs l'image d'avant — la caméra a bougé, le personnage a couru.", 'Alors le moteur de rendu reprojette.', "Chaque pixel porte une vélocité, enregistrée au moment où il est dessiné, indiquant où sa surface était une image plus tôt — et cette comptabilité couvre tout, y compris le mouvement que rien dans la scène n'a fait : quand la caméra pivote, chaque surface gagne une vélocité du seul fait du pivotement.", "L'historique est récupéré à cette ancienne adresse, pas à la même position d'écran, si bien que l'historique d'un personnage qui court suit le personnage.", "Mais l'historique ment aussi.", "Un mur révélé cette image, caché derrière un camion l'image d'avant, n'a aucun passé honnête — allez le chercher quand même, et les couleurs du camion s'étalent sur le mur.", "C'est le ghosting.", "Alors chaque échantillon d'historique est contre-interrogé avant d'être cru — sa profondeur contre les profondeurs désormais enregistrées, sa couleur contre les couleurs qui entourent le pixel aujourd'hui — et en cas d'échec, l'historique est rejeté, ou bridé, et le pixel repart de cette image seule."], ['Ratez le contre-interrogatoire dans un sens, et des fantômes traînent derrière tout ce qui bouge.', "Ratez-le dans l'autre — rejetez trop avidement — et l'accumulation ne se construit jamais : vous voilà revenu aux escaliers.", "Fondre l'historique est une sorte de moyenne, et moyenner adoucit : les images TAA sont notoirement molles, un peu étalées en mouvement.", "Et les choses transparentes — fumée, verre, particules, reflets — portent des vélocités peu fiables, alors c'est là que les artefacts se rassemblent.", "Elle exige aussi des réglages — par jeu, par scène, par effet — comme les méthodes plus anciennes ne l'ont jamais demandé à personne.", 'Et pourtant elle a gagné.', 'Elle travaille main dans la main avec le rendu différé qui a brisé le MSAA.', 'Elle lisse le crénelage de shader en même temps que les silhouettes.', "Voilà qui clôt l'arc de cette section : la force brute, puis la couverture, puis la devinette, puis la mémoire.", 'Quatre réponses à une loi — vous ne pouvez pas montrer un détail plus fin que vos échantillons.', 'Vous pouvez seulement choisir où, et quand, les dépenser.']]

ES = [['El antialiasing temporal tiene un problema de identidad, así que resolvámoslo primero.', 'El nombre se ha usado para dos cosas diferentes.', 'La más antigua es toda una clase de técnicas contra el propio aliasing temporal — el efecto de rueda de carro del episodio ciento nueve, ruedas que giran hacia atrás, movimiento que estroboscopia de fotograma en fotograma.', 'Su caja de herramientas era la exposición y el desenfoque: fingir la estela que una cámara da a una rueda rápida.', 'La técnica moderna que lleva el nombre — formalmente, supermuestreo amortizado temporalmente — es un método de antialiasing espacial.', 'Su resumen en una línea: el supermuestreo es la referencia, y nadie puede pagarlo — así que reparte su coste en el tiempo.', 'Toma unas muestras en este fotograma, unas más en el siguiente, y guarda el trabajo de cada fotograma, mezclado en la imagen que estás mirando ahora.', 'Los primeros escaparates fueron Halo: Reach y Crysis 2.', 'En una década se había convertido en la respuesta por defecto en el renderizado en tiempo real — el antialiasing más común en los motores modernos.'], ['Su motor es una imperfección deliberada llamada jitter.', 'En cada fotograma, la escena se renderiza desplazada por una fracción de píxel — un empujoncito, de lado y hacia arriba o abajo, siguiendo un patrón diseñado para repartir los empujes uniformemente, como la secuencia de Halton.', 'Fotograma a fotograma, cada píxel se muestrea en una posición ligeramente distinta dentro de sí mismo: este fotograma cerca del centro, el siguiente hacia una esquina.', 'Solo, eso simplemente haría temblar la imagen.', 'En su lugar, el renderizador guarda un búfer de historia — la imagen acumulada de los fotogramas anteriores — y mezcla cada fotograma nuevo en él.', 'Las muestras se amortizan — se pagan en cuotas — y una escena quieta converge hacia la respuesta de fuerza bruta a apenas más que una muestra por fotograma.', 'Mantén la cámara quieta y, en un puñado de fotogramas, la imagen ha reunido sus docenas de muestras y se ha asentado.', 'Corta a un plano nuevo y el búfer empieza de cero — por eso el primer fotograma tras un corte es la imagen más áspera que el TAA te mostrará jamás.'], ['El problema es que el mundo no se queda quieto.', 'La superficie bajo un píxel en este fotograma estaba en otro sitio el fotograma pasado — la cámara se movió, el personaje corrió.', 'Así que el renderizador reproyecta.', 'Cada píxel lleva una velocidad, registrada al dibujarse, que indica dónde estaba su superficie un fotograma antes — y esa contabilidad lo cubre todo, incluido el movimiento que nada en la escena hizo: cuando la cámara gira, cada superficie gana una velocidad solo por el giro.', 'La historia se trae desde esa dirección antigua, no desde la misma posición en pantalla, así que la historia de un personaje que corre sigue al personaje.', 'Pero la historia también miente.', 'Una pared revelada en este fotograma, oculta tras un camión el fotograma pasado, no tiene un pasado honesto — ve a buscarla igualmente, y los colores del camión se untan por la pared.', 'Eso es el ghosting.', 'Así que cada muestra de historia es contra-interrogada antes de ser creída — su profundidad contra las profundidades ahora registradas, su color contra los colores que rodean al píxel hoy — y si suspende, la historia es rechazada, o refrenada, y el píxel empieza de nuevo desde este fotograma solo.'], ['Equivócate en el contra-interrogatorio en una dirección, y los fantasmas se arrastran detrás de todo lo que se mueve.', 'Equivócate en la otra — rechaza con demasiada avidez — y la acumulación nunca se construye: vuelves a las escaleras.', 'Mezclar la historia es una clase de promedio, y promediar suaviza: las imágenes TAA son famosamente blandas, un poco untadas en movimiento.', 'Y las cosas transparentes — humo, cristal, partículas, reflejos — llevan velocidades poco fiables, así que ahí es donde se reúnen los artefactos.', 'También exige ajuste — por juego, por escena, por efecto — de un modo que los métodos más viejos nunca pidieron a nadie.', 'Y aun así ganó.', 'Trabaja mano a mano con el renderizado diferido que rompió el MSAA.', 'Suaviza el aliasing de shader junto con las siluetas.', 'Eso cierra el arco de esta sección: fuerza bruta, luego cobertura, luego adivinanza, luego memoria.', 'Cuatro respuestas a una ley — no puedes mostrar detalle más fino que tus muestras.', 'Solo puedes elegir dónde, y cuándo, gastarlas.']]

IT = [["L'anti-aliasing temporale ha un problema di identità, quindi risolviamolo per primo.", 'Il nome è stato usato per due cose diverse.', "La più antica è un'intera classe di tecniche contro l'aliasing temporale stesso — l'effetto ruota di carro dell'episodio centonove, ruote che girano all'indietro, movimento che stroba di fotogramma in fotogramma.", 'La sua cassetta degli attrezzi era esposizione e sfocatura: fingere la scia che una fotocamera dà a una ruota veloce.', 'La tecnica moderna che porta il nome — formalmente, supersampling ammortizzato temporalmente — è un metodo di anti-aliasing spaziale.', 'Il suo riassunto in una riga: il supersampling è il riferimento, e nessuno può permetterselo — quindi spalma il suo costo nel tempo.', "Prendi alcuni campioni in questo fotogramma, alcuni in più nel prossimo, e conserva il lavoro di ogni fotogramma, fuso nell'immagine che stai guardando ora.", 'Le prime vetrine furono Halo: Reach e Crysis 2.', "Nel giro di un decennio era diventata la risposta predefinita nel rendering in tempo reale — l'anti-aliasing più comune nei motori moderni."], ["Il suo motore è un'imperfezione deliberata chiamata jitter.", 'Ogni fotogramma, la scena viene renderizzata spostata di una frazione di pixel — una spintarella, di lato e su o giù, seguendo uno schema progettato per distribuire le spinte uniformemente, come la sequenza di Halton.', 'Fotogramma dopo fotogramma, ogni pixel viene campionato in una posizione leggermente diversa dentro di sé: questo fotogramma vicino al centro, il prossimo verso un angolo.', "Da solo, farebbe semplicemente tremare l'immagine.", "Invece, il renderer conserva un buffer di storia — l'immagine accumulata dai fotogrammi precedenti — e fonde ogni nuovo fotogramma in esso.", 'I campioni sono ammortizzati — pagati a rate — e una scena ferma converge verso la risposta a forza bruta a appena più di un campione per fotogramma.', "Tieni ferma la fotocamera e, in una manciata di fotogrammi, l'immagine ha raccolto le sue dozzine di campioni e si è stabilizzata.", "Taglia a una nuova inquadratura e il buffer riparte da zero — ecco perché il primo fotogramma dopo un taglio è l'immagine più ruvida che il TAA ti mostrerà mai."], ['Il problema è che il mondo non sta fermo.', 'La superficie sotto un pixel in questo fotogramma era altrove il fotogramma scorso — la fotocamera si è mossa, il personaggio ha corso.', 'Quindi il renderer riproietta.', 'Ogni pixel porta una velocità, registrata mentre viene disegnato, che indica dove era la sua superficie un fotogramma fa — e quella contabilità copre tutto, incluso il movimento che nulla nella scena ha fatto: quando la fotocamera oscilla, ogni superficie guadagna una velocità dalla sola oscillazione.', 'La storia viene prelevata da quel vecchio indirizzo, non dalla stessa posizione sullo schermo, così la storia di un personaggio che corre segue il personaggio.', 'Ma la storia mente anche.', 'Un muro rivelato in questo fotogramma, nascosto dietro un camion il fotogramma scorso, non ha un passato onesto — prelevala comunque, e i colori del camion si spalmano sul muro.', 'Questo è il ghosting.', 'Quindi ogni campione di storia viene controinterrogato prima di essere creduto — la sua profondità contro le profondità ora registrate, il suo colore contro i colori che circondano il pixel oggi — e in caso di fallimento, la storia viene respinta, o frenata, e il pixel riparte da questo fotogramma da solo.'], ['Sbaglia il controinterrogatorio in una direzione, e i fantasmi si trascinano dietro tutto ciò che si muove.', "Sbaglialo nell'altra — respingi troppo avidamente — e l'accumulo non si costruisce mai: torni alle scale.", "Fondere la storia è una specie di media, e mediare ammorbidisce: le immagini TAA sono notoriamente morbide, un po' spalate in movimento.", 'E le cose trasparenti — fumo, vetro, particelle, riflessi — portano velocità inaffidabili, quindi è lì che gli artefatti si raccolgono.', 'Richiede anche taratura — per gioco, per scena, per effetto — in un modo che i metodi più vecchi non hanno mai chiesto a nessuno.', 'Eppure ha vinto.', "Lavora mano nella mano con il rendering differito che ha spezzato l'MSAA.", "Leviga l'aliasing da shader insieme alle sagome.", "Questo chiude l'arco di questa sezione: forza bruta, poi copertura, poi indovinello, poi memoria.", 'Quattro risposte a una legge — non puoi mostrare dettaglio più fine dei tuoi campioni.', 'Puoi solo scegliere dove, e quando, spenderli.']]

PT_BR = [['O anti-aliasing temporal tem um problema de identidade, então vamos resolvê-lo primeiro.', 'O nome já foi usado para duas coisas diferentes.', 'A mais antiga é toda uma classe de técnicas contra o próprio aliasing temporal — o efeito de roda de carroça do episódio cento e nove, rodas girando para trás, movimento estroboscópico de quadro em quadro.', 'Sua caixa de ferramentas era exposição e desfoque: fingir o rastro que uma câmera dá a uma roda rápida.', 'A técnica moderna que veste o nome — formalmente, supersamostragem amortizada temporalmente — é um método de anti-aliasing espacial.', 'Seu resumo em uma linha: a supersamostragem é a referência, e ninguém pode pagá-la — então espalhe seu custo pelo tempo.', 'Pegue algumas amostras neste quadro, mais algumas no próximo, e guarde o trabalho de cada quadro, misturado na imagem que você está olhando agora.', 'As primeiras vitrines foram Halo: Reach e Crysis 2.', 'Em uma década, ela havia se tornado a resposta padrão na renderização em tempo real — o anti-aliasing mais comum nos motores modernos.'], ['O motor disso é uma imperfeição deliberada chamada jitter.', 'A cada quadro, a cena é renderizada deslocada por uma fração de pixel — um empurrãozinho, para o lado e para cima ou para baixo, seguindo um padrão projetado para espalhar os empurrões uniformemente, como a sequência de Halton.', 'Quadro a quadro, cada pixel é amostrado em uma posição ligeiramente diferente dentro de si: neste quadro perto do centro, no próximo em direção a um canto.', 'Sozinho, isso só faria a imagem tremer.', 'Em vez disso, o renderizador guarda um buffer de histórico — a imagem acumulada dos quadros anteriores — e mistura cada quadro novo nele.', 'As amostras são amortizadas — pagas em parcelas — e uma cena parada converge para a resposta da força bruta a pouco mais que uma amostra por quadro.', 'Segure a câmera parada e, em um punhado de quadros, a imagem reuniu suas dezenas de amostras e se acomodou.', 'Corte para um plano novo e o buffer começa do nada — é por isso que o primeiro quadro depois de um corte é a imagem mais áspera que o TAA jamais vai lhe mostrar.'], ['O problema é que o mundo não fica parado.', 'A superfície sob um pixel neste quadro estava em outro lugar no quadro passado — a câmera se moveu, o personagem correu.', 'Então o renderizador reprojeta.', 'Cada pixel carrega uma velocidade, registrada enquanto é desenhado, declarando onde sua superfície estava um quadro atrás — e essa contabilidade cobre tudo, incluindo o movimento que nada na cena fez: quando a câmera gira, cada superfície ganha uma velocidade só pelo giro.', 'O histórico é buscado naquele endereço antigo, não na mesma posição de tela, então o histórico de um personagem correndo segue o personagem.', 'Mas o histórico também mente.', 'Uma parede revelada neste quadro, escondida atrás de um caminhão no quadro passado, não tem passado honesto — busque-o mesmo assim, e as cores do caminhão se espalham pela parede.', 'Isso é ghosting.', 'Então cada amostra de histórico é interrogada antes de ser acreditada — sua profundidade contra as profundidades agora registradas, sua cor contra as cores ao redor do pixel hoje — e, se reprovar, o histórico é rejeitado, ou contido, e o pixel começa de novo só deste quadro.'], ['Erre o interrogatório em uma direção, e fantasmas se arrastam atrás de tudo que se move.', 'Erre na outra — rejeite com avidez demais — e o acúmulo nunca se constrói: você está de volta às escadas.', 'Misturar o histórico é um tipo de média, e tirar média amacia: imagens TAA são famosamente macias, um pouco borradas em movimento.', 'E as coisas transparentes — fumaça, vidro, partículas, reflexos — carregam velocidades não confiáveis, então é ali que os artefatos se reúnem.', 'Ele também exige ajuste — por jogo, por cena, por efeito — de um jeito que os métodos mais velhos nunca pediram a ninguém.', 'E ainda assim ele venceu.', 'Ele trabalha de mãos dadas com a renderização diferida que quebrou o MSAA.', 'Ele suaviza o aliasing de shader junto com as silhuetas.', 'Isso fecha o arco desta seção: força bruta, depois cobertura, depois adivinhação, depois memória.', 'Quatro respostas para uma lei — você não pode mostrar detalhe mais fino que suas amostras.', 'Você só pode escolher onde, e quando, gastá-las.']]

ZH = [['时间性抗锯齿有一个身份问题，所以我们先把它弄清楚。', '这个名字曾被用来指两件不同的事。', '较古老的一件是一整类对抗时间混叠本身的技术——第一百零九集里的马车轮效应，轮子倒着转，运动在帧与帧之间频闪。', '它的工具箱是曝光和模糊：伪造相机给快速转动的轮子带来的拖影。', '顶着这个名字的现代技术——正式名称是时间摊销超级采样——是一种空间抗锯齿方法。', '它的一句话总结：超级采样是参照标准，而没人付得起——所以把它的成本摊到时间里。', '这一帧取几个样本，下一帧再取几个，并保留每一帧的工作，混合进你现在正在看的画面里。', '早期的展示作品是《光环：致远星》和《孤岛危机 2》。', '十年之内，它已成为实时渲染的默认答案——现代引擎中最常见的抗锯齿。'], ['它的引擎是一种叫做抖动的蓄意不完美。', '每一帧，场景都被渲染得偏移了不到一个像素——一次轻推，横向并向上或向下，遵循一种旨在均匀分散这些轻推的图案，就像 Halton 序列。', '一帧接一帧，每个像素都在自身内部一个略有不同的位置被采样：这一帧靠近中心，下一帧朝向角落。', '单靠这个，只会让图像发抖。', '取而代之，渲染器保留一个历史缓冲区——前几帧积累的图像——并把每个新帧混合进去。', '样本被摊销了——分期支付——而一个静止场景以几乎不超过每帧一个样本的成本，收敛到蛮力答案。', '让相机保持静止，在寥寥几帧之内，画面已收集了它的几十个样本并稳定下来。', '切换到一个新镜头，缓冲区便从零开始——这就是为什么切换后的第一帧是 TAA 给你看过的最粗糙的画面。'], ['问题在于，世界不会静止不动。', '这一帧某个像素下面的表面，上一帧还在别的地方——相机移动了，角色跑了。', '所以渲染器要做重投影。', '每个像素都携带一个速度，在绘制时记录，声明它的表面一帧之前在哪里——而且这本账涵盖一切，包括场景中任何东西都没有制造的运动：当相机摆动时，每个表面仅凭摆动就获得一个速度。', '历史是从那个旧地址取回的，而不是从同一个屏幕位置，所以一个奔跑角色的历史会跟随这个角色。', '但历史也会撒谎。', '一面在这一帧被揭示、上一帧藏在卡车后面的墙，没有诚实的过去——硬要取回来，卡车的颜色就会涂抹到墙上。', '那就是重影。', '所以每个历史样本在被信任之前都要接受盘问——它的深度与现在记录在案的深度相比，它的颜色与今天像素周围的颜色核对——盘问不及格，历史就被拒绝，或者被约束，像素便仅从这一帧重新开始。'], ['盘问朝一个方向出错，鬼影就会拖在每个移动的东西后面。', '朝另一个方向出错——拒绝得太急切——积累就永远建立不起来，你又回到了锯齿。', '混合历史是一种平均，而平均会柔化：TAA 图像出了名地软，运动时有点拖抹。', '而透明的东西——烟、玻璃、粒子、反射——携带不可靠的速度，所以伪影就聚集在那里。', '它还需要调校——按游戏、按场景、按效果——以一种更古老的方法从未向任何人要求过的方式。', '而它仍然赢了。', '它与打破了 MSAA 的延迟渲染配合得天衣无缝。', '它在平滑轮廓的同时也平滑着色器混叠。', '这就收束了本节的弧线：蛮力，然后覆盖，然后猜测，然后记忆。', '对一条定律的四个回答——你无法展示比你的样本更精细的细节。', '你只能选择在哪里、何时花费它们。']]

PA = [['ਟੈਂਪੋਰਲ ਐਂਟੀ-ਅਲਾਇਸਿੰਗ ਦੀ ਇੱਕ ਪਛਾਣ ਸਮੱਸਿਆ ਹੈ, ਇਸ ਲਈ ਪਹਿਲਾਂ ਇਸ ਨੂੰ ਸੁਲਝਾਈਏ।', 'ਇਹ ਨਾਮ ਦੋ ਵੱਖ-ਵੱਖ ਚੀਜ਼ਾਂ ਲਈ ਵਰਤਿਆ ਗਿਆ ਹੈ।', 'ਪੁਰਾਣੀ ਵਾਲੀ ਤਕਨੀਕਾਂ ਦੀ ਇੱਕ ਪੂਰੀ ਸ਼੍ਰੇਣੀ ਹੈ ਜੋ ਖੁਦ ਟੈਂਪੋਰਲ ਅਲਾਇਸਿੰਗ ਦੇ ਵਿਰੁੱਧ ਹੈ — ਇੱਕ ਸੌ ਨੌਵੇਂ ਐਪੀਸੋਡ ਦਾ ਗੱਡੀ-ਪਹੀਆ ਪ੍ਰਭਾਵ, ਪਹੀਏ ਪਿੱਛੇ ਵੱਲ ਘੁੰਮਦੇ, ਗਤੀ ਫਰੇਮ ਤੋਂ ਫਰੇਮ ਤੱਕ ਝਪਕਦੀ।', 'ਇਸ ਦਾ ਸੰਦ-ਬਕਸਾ ਐਕਸਪੋਜ਼ਰ ਅਤੇ ਧੁੰਦ ਸੀ: ਉਸ ਧੱਬੇ ਨੂੰ ਨਕਲੀ ਬਣਾਉਣਾ ਜੋ ਇੱਕ ਕੈਮਰਾ ਇੱਕ ਤੇਜ਼ ਪਹੀਏ ਨੂੰ ਦਿੰਦਾ ਹੈ।', "ਇਸ ਨਾਮ ਵਾਲੀ ਆਧੁਨਿਕ ਤਕਨੀਕ — ਰਸਮੀ ਤੌਰ 'ਤੇ, ਟੈਂਪੋਰਲੀ ਅਮੋਰਟਾਈਜ਼ਡ ਸੁਪਰਸੈਂਪਲਿੰਗ — ਇੱਕ ਸਥਾਨਿਕ ਐਂਟੀ-ਅਲਾਇਸਿੰਗ ਤਰੀਕਾ ਹੈ।", 'ਇਸ ਦਾ ਇੱਕ-ਲਾਈਨ ਸਾਰ: ਸੁਪਰਸੈਂਪਲਿੰਗ ਹਵਾਲਾ ਹੈ, ਅਤੇ ਕੋਈ ਇਸ ਨੂੰ ਖਰੀਦ ਨਹੀਂ ਸਕਦਾ — ਇਸ ਲਈ ਇਸ ਦੀ ਲਾਗਤ ਨੂੰ ਸਮੇਂ ਵਿੱਚ ਫੈਲਾਓ।', 'ਇਸ ਫਰੇਮ ਵਿੱਚ ਕੁਝ ਸੈਂਪਲ ਲਓ, ਅਗਲੇ ਫਰੇਮ ਵਿੱਚ ਕੁਝ ਹੋਰ, ਅਤੇ ਹਰ ਫਰੇਮ ਦਾ ਕੰਮ ਰੱਖੋ, ਉਸ ਤਸਵੀਰ ਵਿੱਚ ਮਿਲਾਇਆ ਜੋ ਤੁਸੀਂ ਹੁਣ ਵੇਖ ਰਹੇ ਹੋ।', 'ਸ਼ੁਰੂਆਤੀ ਪ੍ਰਦਰਸ਼ਨ Halo: Reach ਅਤੇ Crysis 2 ਸਨ।', 'ਇੱਕ ਦਹਾਕੇ ਦੇ ਅੰਦਰ ਇਹ ਰੀਅਲ-ਟਾਈਮ ਰੈਂਡਰਿੰਗ ਵਿੱਚ ਮੂਲ ਜਵਾਬ ਬਣ ਗਿਆ ਸੀ — ਆਧੁਨਿਕ ਇੰਜਣਾਂ ਵਿੱਚ ਸਭ ਤੋਂ ਆਮ ਐਂਟੀ-ਅਲਾਇਸਿੰਗ।'], ['ਇਸ ਦਾ ਇੰਜਣ ਜਿਟਰ ਨਾਮ ਦੀ ਇੱਕ ਜਾਣ-ਬੁੱਝ ਕੇ ਕੀਤੀ ਅਪੂਰਨਤਾ ਹੈ।', 'ਹਰ ਫਰੇਮ, ਦ੍ਰਿਸ਼ ਇੱਕ ਪਿਕਸਲ ਦੇ ਹਿੱਸੇ ਜਿੰਨਾ ਹਟਾ ਕੇ ਰੈਂਡਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ — ਇੱਕ ਹਲਕਾ ਧੱਕਾ, ਪਾਸੇ ਵੱਲ ਅਤੇ ਉੱਪਰ ਜਾਂ ਥੱਲੇ, ਇੱਕ ਨਮੂਨੇ ਦੀ ਪਾਲਣਾ ਕਰਦੇ ਹੋਏ ਜੋ ਧੱਕਿਆਂ ਨੂੰ ਬਰਾਬਰ ਫੈਲਾਉਣ ਲਈ ਬਣਾਇਆ ਗਿਆ ਹੈ, ਜਿਵੇਂ Halton ਕ੍ਰਮ।', "ਫਰੇਮ ਦਰ ਫਰੇਮ, ਹਰ ਪਿਕਸਲ ਆਪਣੇ ਅੰਦਰ ਇੱਕ ਥੋੜ੍ਹੀ ਵੱਖਰੀ ਸਥਿਤੀ 'ਤੇ ਸੈਂਪਲ ਹੁੰਦਾ ਹੈ: ਇਸ ਫਰੇਮ ਕੇਂਦਰ ਦੇ ਨੇੜੇ, ਅਗਲੇ ਫਰੇਮ ਇੱਕ ਕੋਨੇ ਵੱਲ।", 'ਇਕੱਲਾ, ਇਹ ਬਸ ਤਸਵੀਰ ਨੂੰ ਕੰਬਾਏਗਾ।', 'ਇਸ ਦੀ ਬਜਾਏ, ਰੈਂਡਰਰ ਇੱਕ ਇਤਿਹਾਸ ਬਫ਼ਰ ਰੱਖਦਾ ਹੈ — ਪਿਛਲੇ ਫਰੇਮਾਂ ਤੋਂ ਇਕੱਠੀ ਤਸਵੀਰ — ਅਤੇ ਹਰ ਨਵੇਂ ਫਰੇਮ ਨੂੰ ਇਸ ਵਿੱਚ ਮਿਲਾਉਂਦਾ ਹੈ।', "ਸੈਂਪਲ ਅਮੋਰਟਾਈਜ਼ ਹੁੰਦੇ ਹਨ — ਕਿਸ਼ਤਾਂ ਵਿੱਚ ਅਦਾ ਕੀਤੇ — ਅਤੇ ਇੱਕ ਸਥਿਰ ਦ੍ਰਿਸ਼ ਪ੍ਰਤੀ ਫਰੇਮ ਇੱਕ ਸੈਂਪਲ ਨਾਲੋਂ ਮੁਸ਼ਕਿਲ ਨਾਲ ਜ਼ਿਆਦਾ ਖਰਚ 'ਤੇ ਜ਼ਬਰਦਸਤੀ ਜਵਾਬ ਵੱਲ ਕਨਵਰਜ ਹੁੰਦਾ ਹੈ।", 'ਕੈਮਰਾ ਸਥਿਰ ਰੱਖੋ ਅਤੇ, ਮੁੱਠੀ ਭਰ ਫਰੇਮਾਂ ਦੇ ਅੰਦਰ, ਤਸਵੀਰ ਨੇ ਆਪਣੇ ਦਰਜਨਾਂ ਸੈਂਪਲ ਇਕੱਠੇ ਕਰ ਲਏ ਹਨ ਅਤੇ ਸਥਿਰ ਹੋ ਗਈ ਹੈ।', "ਇੱਕ ਨਵੇਂ ਸ਼ਾਟ 'ਤੇ ਕੱਟੋ ਅਤੇ ਬਫ਼ਰ ਸਿਫ਼ਰ ਤੋਂ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ — ਇਸ ਲਈ ਕੱਟ ਤੋਂ ਬਾਅਦ ਪਹਿਲਾ ਫਰੇਮ TAA ਦੁਆਰਾ ਤੁਹਾਨੂੰ ਦਿਖਾਈ ਜਾਣ ਵਾਲੀ ਸਭ ਤੋਂ ਖੁਰਦਰੀ ਤਸਵੀਰ ਹੈ।"], ['ਅੜਚਨ ਇਹ ਹੈ ਕਿ ਦੁਨੀਆ ਸਥਿਰ ਨਹੀਂ ਬੈਠੇਗੀ।', 'ਇਸ ਫਰੇਮ ਇੱਕ ਪਿਕਸਲ ਹੇਠਲੀ ਸਤ੍ਹਾ ਪਿਛਲੇ ਫਰੇਮ ਕਿਤੇ ਹੋਰ ਸੀ — ਕੈਮਰਾ ਹਿੱਲਿਆ, ਪਾਤਰ ਦੌੜਿਆ।', 'ਇਸ ਲਈ ਰੈਂਡਰਰ ਰੀਪ੍ਰੋਜੈਕਟ ਕਰਦਾ ਹੈ।', 'ਹਰ ਪਿਕਸਲ ਇੱਕ ਵੈਲੋਸਿਟੀ ਰੱਖਦਾ ਹੈ, ਜਿਵੇਂ ਇਹ ਖਿੱਚਿਆ ਜਾਂਦਾ ਹੈ ਦਰਜ ਕੀਤੀ, ਜੋ ਦੱਸਦੀ ਹੈ ਕਿ ਇਸ ਦੀ ਸਤ੍ਹਾ ਇੱਕ ਫਰੇਮ ਪਹਿਲਾਂ ਕਿੱਥੇ ਸੀ — ਅਤੇ ਉਸ ਹਿਸਾਬ-ਕਿਤਾਬ ਨੂੰ ਸਭ ਕੁਝ ਢੱਕਣਾ ਪੈਂਦਾ ਹੈ, ਉਸ ਗਤੀ ਸਮੇਤ ਜੋ ਦ੍ਰਿਸ਼ ਵਿੱਚ ਕਿਸੇ ਨੇ ਨਹੀਂ ਬਣਾਈ: ਜਦੋਂ ਕੈਮਰਾ ਝੂਲਦਾ ਹੈ, ਤਾਂ ਹਰ ਸਤ੍ਹਾ ਸਿਰਫ਼ ਝੂਲਣ ਤੋਂ ਇੱਕ ਵੈਲੋਸਿਟੀ ਕਮਾਉਂਦੀ ਹੈ।', 'ਇਤਿਹਾਸ ਉਸ ਪੁਰਾਣੇ ਪਤੇ ਤੋਂ ਲਿਆਂਦਾ ਜਾਂਦਾ ਹੈ, ਉਸੇ ਸਕ੍ਰੀਨ ਸਥਿਤੀ ਤੋਂ ਨਹੀਂ, ਇਸ ਲਈ ਇੱਕ ਦੌੜਦੇ ਪਾਤਰ ਦਾ ਇਤਿਹਾਸ ਪਾਤਰ ਦਾ ਪਿੱਛਾ ਕਰਦਾ ਹੈ।', 'ਪਰ ਇਤਿਹਾਸ ਝੂਠ ਵੀ ਬੋਲਦਾ ਹੈ।', "ਇਸ ਫਰੇਮ ਪ੍ਰਗਟ ਹੋਈ ਇੱਕ ਕੰਧ, ਪਿਛਲੇ ਫਰੇਮ ਇੱਕ ਟਰੱਕ ਦੇ ਪਿੱਛੇ ਲੁਕੀ, ਦਾ ਕੋਈ ਇਮਾਨਦਾਰ ਅਤੀਤ ਨਹੀਂ ਹੈ — ਇਸ ਨੂੰ ਫਿਰ ਵੀ ਲਿਆਓ, ਅਤੇ ਟਰੱਕ ਦੇ ਰੰਗ ਕੰਧ 'ਤੇ ਫੈਲ ਜਾਂਦੇ ਹਨ।", 'ਇਹ ਘੋਸਟਿੰਗ ਹੈ।', "ਇਸ ਲਈ ਹਰ ਇਤਿਹਾਸ ਸੈਂਪਲ 'ਤੇ ਭਰੋਸਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਸ ਦੀ ਪੁੱਛ-ਗਿੱਛ ਕੀਤੀ ਜਾਂਦੀ ਹੈ — ਇਸ ਦੀ ਡੂੰਘਾਈ ਹੁਣ ਦਰਜ ਡੂੰਘਾਈਆਂ ਨਾਲ, ਇਸ ਦਾ ਰੰਗ ਅੱਜ ਪਿਕਸਲ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਦੇ ਰੰਗਾਂ ਨਾਲ — ਅਤੇ ਫੇਲ੍ਹ ਹੋਣ 'ਤੇ ਇਤਿਹਾਸ ਰੱਦ ਹੋ ਜਾਂਦਾ ਹੈ, ਜਾਂ ਕਾਬੂ ਵਿੱਚ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਪਿਕਸਲ ਸਿਰਫ਼ ਇਸ ਫਰੇਮ ਤੋਂ ਮੁੜ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ।"], ['ਪੁੱਛ-ਗਿੱਛ ਨੂੰ ਇੱਕ ਦਿਸ਼ਾ ਵਿੱਚ ਗਲਤ ਕਰੋ, ਅਤੇ ਭੂਤ ਹਰ ਹਿੱਲਦੀ ਚੀਜ਼ ਦੇ ਪਿੱਛੇ ਲਟਕਦੇ ਹਨ।', "ਇਸ ਨੂੰ ਦੂਜੀ ਦਿਸ਼ਾ ਵਿੱਚ ਗਲਤ ਕਰੋ — ਬਹੁਤ ਉਤਸ਼ਾਹ ਨਾਲ ਰੱਦ ਕਰੋ — ਅਤੇ ਇਕੱਠ ਕਦੇ ਨਹੀਂ ਬਣਦਾ: ਤੁਸੀਂ ਪੌੜੀਆਂ 'ਤੇ ਵਾਪਸ ਆ ਜਾਂਦੇ ਹੋ।", "ਇਤਿਹਾਸ ਨੂੰ ਮਿਲਾਉਣਾ ਇੱਕ ਤਰ੍ਹਾਂ ਦਾ ਔਸਤ ਹੈ, ਅਤੇ ਔਸਤ ਨਰਮ ਕਰਦਾ ਹੈ: TAA ਤਸਵੀਰਾਂ ਮਸ਼ਹੂਰ ਤੌਰ 'ਤੇ ਨਰਮ ਹੁੰਦੀਆਂ ਹਨ, ਗਤੀ ਵਿੱਚ ਥੋੜ੍ਹੀਆਂ ਫੈਲੀਆਂ।", 'ਅਤੇ ਪਾਰਦਰਸ਼ੀ ਚੀਜ਼ਾਂ — ਧੂੰਆਂ, ਸ਼ੀਸ਼ਾ, ਕਣ, ਪ੍ਰਤੀਬਿੰਬ — ਅਭਰੋਸੇਯੋਗ ਵੈਲੋਸਿਟੀਆਂ ਰੱਖਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਕਲਾ-ਕਮਜ਼ੋਰੀਆਂ ਉੱਥੇ ਇਕੱਠੀਆਂ ਹੁੰਦੀਆਂ ਹਨ।', 'ਇਹ ਟਿਊਨਿੰਗ ਵੀ ਮੰਗਦਾ ਹੈ — ਪ੍ਰਤੀ ਖੇਡ, ਪ੍ਰਤੀ ਦ੍ਰਿਸ਼, ਪ੍ਰਤੀ ਪ੍ਰਭਾਵ — ਇੱਕ ਤਰੀਕੇ ਨਾਲ ਜੋ ਪੁਰਾਣੇ ਤਰੀਕਿਆਂ ਨੇ ਕਦੇ ਕਿਸੇ ਤੋਂ ਨਹੀਂ ਮੰਗੀ।', 'ਅਤੇ ਫਿਰ ਵੀ ਇਹ ਜਿੱਤ ਗਿਆ।', 'ਇਹ ਉਸ ਡੈਫਰਡ ਰੈਂਡਰਿੰਗ ਨਾਲ ਹੱਥ ਵਿੱਚ ਹੱਥ ਪਾ ਕੇ ਕੰਮ ਕਰਦਾ ਹੈ ਜਿਸ ਨੇ MSAA ਨੂੰ ਤੋੜਿਆ।', 'ਇਹ ਰੂਪ-ਰੇਖਾਵਾਂ ਦੇ ਨਾਲ-ਨਾਲ ਸ਼ੇਡਰ ਅਲਾਇਸਿੰਗ ਨੂੰ ਨਰਮ ਕਰਦਾ ਹੈ।', 'ਇਹ ਇਸ ਭਾਗ ਦੇ ਚਾਪ ਨੂੰ ਬੰਦ ਕਰਦਾ ਹੈ: ਜ਼ਬਰਦਸਤੀ, ਫਿਰ ਕਵਰੇਜ, ਫਿਰ ਅੰਦਾਜ਼ਾ, ਫਿਰ ਯਾਦ।', 'ਇੱਕ ਕਾਨੂੰਨ ਦੇ ਚਾਰ ਜਵਾਬ — ਤੁਸੀਂ ਆਪਣੇ ਸੈਂਪਲਾਂ ਨਾਲੋਂ ਬਾਰੀਕ ਵੇਰਵਾ ਨਹੀਂ ਦਿਖਾ ਸਕਦੇ।', 'ਤੁਸੀਂ ਸਿਰਫ਼ ਇਹ ਚੁਣ ਸਕਦੇ ਹੋ ਕਿ ਉਹਨਾਂ ਨੂੰ ਕਿੱਥੇ, ਅਤੇ ਕਦੋਂ, ਖਰਚਣਾ ਹੈ।']]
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
        with open(os.path.join(SUBS, f"taa.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "taa.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Two Techniques, One Name', 2: 'Jitter and the History Buffer', 3: 'Reprojection and Rejection', 4: 'Softness, Ghosts, and the Default'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is TAA ({NAMES[lang]})",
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
