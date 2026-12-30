"""Subtitles for the Camera RAW episode — What is Camera RAW?

Created Dec 30, 2026, with the episode (Ep54 of the 172-episode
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

Outputs: subtitles/rolling-shutter.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/rolling-shutter.en.studio.srt (English, pre-shifted by the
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




FR = [['Un fichier RAW est le témoignage du capteur avant que quiconque ne le retouche.', 'Quand un appareil photo enregistre un JPEG, il démosaïque la mosaïque, règle une balance des blancs, plie les valeurs dans une courbe de tonalité, compresse — et jette les mesures originales.', "Un fichier RAW les conserve : les comptes des photosites, un par site, dans l'ordre même de la mosaïque, plus une page de métadonnées décrivant comment elles ont été prises.", "Et malgré les majuscules, RAW n'est ni un acronyme ni un format.", "C'est le mot anglais ordinaire : « non cuit ».", "Chaque fabricant l'assaisonne à sa façon — Canon, Nikon et Sony gardent chacun leur propre contenant — et le DNG d'Adobe, le négatif numérique, est la tentative d'une recette ouverte unique."], ["Ce qui est conservé dépasse tout ce qu'un JPEG peut contenir.", 'Un capteur compte typiquement en douze ou quatorze bits par photosite ; un JPEG stocke huit bits par canal — là où le JPEG a deux cent cinquante-six niveaux pour décrire une luminosité, le compte RAW en a des milliers, et les pas entre eux sont assez fins pour survivre à des retouches lourdes.', 'Les comptes sont aussi honnêtes : ils montent en proportion de la lumière reçue — deux fois plus de photons, deux fois le nombre — sans aucune courbe appliquée.', 'Et les décisions sont repoussées.', "La balance des blancs dans un fichier RAW est une note dans les métadonnées, pas un changement des données — réglez-la, changez-la, revenez en arrière, et rien n'est perdu, parce que la mosaïque en dessous n'a jamais bougé."], ["La facture, c'est la taille et le travail.", 'Un fichier RAW fait couramment plusieurs fois la taille du JPEG que le même appareil aurait écrit — les comptes de la mosaïque pour chaque photosite, gardés à pleine précision, sans pertes de compression prises pour le rétrécir.', "Et un fichier RAW n'est pas encore une image que l'on peut ouvrir partout : il doit être développé — démosaïqué, équilibré, courbé — par un logiciel qui connaît la mosaïque de ce capteur et le contenant de ce fabricant, et c'est pourquoi les fichiers d'un appareil tout neuf peuvent dérouter un vieux convertisseur.", "RAW échange la réponse instantanée de l'appareil contre la vôtre, plus tard.", 'Que cet échange en vaille la peine dépend de la part de la scène que vous espérez sauver.'], ['Les photographes appellent le fichier RAW un négatif numérique, et la comparaison est exacte.', "Le négatif n'a jamais été la photographie ; c'était l'enregistrement fixe à partir duquel des photographies, au pluriel, pouvaient être tirées — plus sombres, plus claires, plus chaudes, plus froides, le tirage une décision, le négatif intact.", 'RAW est le même arrangement à plus haute fidélité : la mesure gardée entière, chaque rendu révisable.', "C'est pourquoi les prochains épisodes traitent l'appareil comme un instrument pour faire de bonnes mesures.", 'Cela commence par la lumière elle-même — combien, et pendant combien de temps.', "Ensuite : l'exposition."]]
ES = [['Un archivo RAW es el testimonio del sensor antes de que nadie lo edite.', 'Cuando una cámara guarda un JPEG, desmosaica el mosaico, ajusta un balance de blancos, dobla los valores con una curva de tono, comprime — y tira las mediciones originales.', 'Un archivo RAW las conserva: los conteos de los fotositios, uno por sitio, en el propio orden del mosaico, más una página de metadatos que describe cómo se tomaron.', 'Y a pesar de las mayúsculas, RAW no es un acrónimo ni un formato.', 'Es la palabra inglesa sencilla: sin cocinar.', 'Cada fabricante lo sazona a su manera — Canon, Nikon y Sony mantienen cada uno su propio contenedor — y el DNG de Adobe, el negativo digital, es el intento de una receta abierta única.'], ['Lo que se conserva es más de lo que un JPEG puede contener jamás.', 'Un sensor cuenta típicamente en doce o catorce bits por fotositio; un JPEG almacena ocho bits por canal — así que donde el JPEG tiene doscientos cincuenta y seis niveles para describir un brillo, el conteo RAW tiene miles, y los pasos entre ellos son lo bastante finos para sobrevivir a una edición intensa.', 'Los conteos también son honestos: suben en proporción a la luz que llegó — el doble de fotones, el doble del número — sin ninguna curva aplicada.', 'Y las decisiones se posponen.', 'El balance de blancos en un archivo RAW es una nota en los metadatos, no un cambio en los datos — ajústalo, cámbialo, vuelve a cambiarlo, y no se pierde nada, porque el mosaico de debajo nunca se movió.'], ['La factura es el tamaño y el trabajo.', 'Un archivo RAW suele ocupar varias veces el tamaño del JPEG que la misma cámara habría escrito — los conteos del mosaico de cada fotositio, conservados a plena precisión, sin pérdidas de compresión aceptadas para encogerlo.', 'Y un archivo RAW aún no es una imagen que se pueda abrir en cualquier sitio: debe revelarse — desmosaicarse, equilibrarse, curvarse — con un software que conoce el mosaico de ese sensor y el contenedor de ese fabricante, y por eso los archivos de una cámara flamante pueden desconcertar a un conversor antiguo.', 'RAW cambia la respuesta instantánea de la cámara por la tuya, posterior.', 'Que ese cambio valga la pena depende de cuánta parte de la escena esperas rescatar.'], ['Los fotógrafos llaman al archivo RAW un negativo digital, y la comparación es exacta.', 'El negativo nunca fue la fotografía; era el registro fijo desde el que podían imprimirse fotografías, en plural — más oscuras, más claras, más cálidas, más frías, la copia una decisión, el negativo intacto.', 'RAW es el mismo arreglo con mayor fidelidad: la medición conservada entera, cada interpretación revisable.', 'Por eso los próximos episodios tratan la cámara como un instrumento para hacer buenas mediciones.', 'Empieza con la luz misma — cuánta, y durante cuánto tiempo.', 'Siguiente: la exposición.']]
IT = [['Un file RAW è la testimonianza del sensore prima che chiunque la modifichi.', 'Quando una fotocamera salva un JPEG, demosaica il mosaico, imposta un bilanciamento del bianco, piega i valori con una curva tonale, comprime — e butta via le misure originali.', "Un file RAW le conserva: i conteggi dei fotositi, uno per sito, nell'ordine stesso del mosaico, più una pagina di metadati che descrive come sono stati presi.", 'E nonostante le maiuscole, RAW non è un acronimo e non è un formato.', 'È la parola inglese comune: crudo, non cotto.', "Ogni produttore lo condisce a modo suo — Canon, Nikon e Sony mantengono ciascuno il proprio contenitore — e il DNG di Adobe, il negativo digitale, è il tentativo di un'unica ricetta aperta."], ['Ciò che viene conservato è più di quanto un JPEG possa mai contenere.', 'Un sensore conta tipicamente a dodici o quattordici bit per fotosito; un JPEG memorizza otto bit per canale — così dove il JPEG ha duecentocinquantasei livelli per descrivere una luminosità, il conteggio RAW ne ha migliaia, e i passi tra loro sono abbastanza fini da sopravvivere a modifiche pesanti.', 'I conteggi sono anche onesti: salgono in proporzione alla luce arrivata — il doppio dei fotoni, il doppio del numero — senza nessuna curva applicata.', 'E le decisioni sono rinviate.', 'Il bilanciamento del bianco in un file RAW è una nota nei metadati, non un cambiamento dei dati — impostalo, cambialo, cambialo di nuovo, e non si perde nulla, perché il mosaico sottostante non si è mai mosso.'], ['Il conto è la dimensione e il lavoro.', 'Un file RAW occupa comunemente diverse volte la dimensione del JPEG che la stessa fotocamera avrebbe scritto — i conteggi del mosaico per ogni fotosito, conservati a piena precisione, senza perdite di compressione accettate per rimpicciolirlo.', "E un file RAW non è ancora un'immagine apribile ovunque: deve essere sviluppato — demosaicato, bilanciato, curvato — da un software che conosce il mosaico di quel sensore e il contenitore di quel produttore, ed è per questo che i file di una fotocamera nuovissima possono mettere in crisi un vecchio convertitore.", 'RAW scambia la risposta istantanea della fotocamera con la tua, successiva.', 'Se quello scambio valga la pena dipende da quanta parte della scena ti aspetti di salvare.'], ['I fotografi chiamano il file RAW un negativo digitale, e il confronto è esatto.', 'Il negativo non è mai stato la fotografia; era la registrazione fissa da cui fotografie, al plurale, potevano essere stampate — più scure, più chiare, più calde, più fredde, la stampa una decisione, il negativo intatto.', 'RAW è lo stesso accordo a fedeltà più alta: la misura conservata intera, ogni sua resa rivedibile.', 'Ecco perché i prossimi episodi trattano la fotocamera come uno strumento per fare buone misure.', 'Si comincia dalla luce stessa — quanta, e per quanto tempo.', "Prossimo: l'esposizione."]]
PT_BR = [['Um arquivo RAW é o testemunho do sensor antes que qualquer pessoa o edite.', 'Quando uma câmera salva um JPEG, ela faz a demosaicação do mosaico, define um balanço de branco, dobra os valores com uma curva de tom, comprime — e joga fora as medições originais.', 'Um arquivo RAW as mantém: as contagens dos fotossítios, uma por sítio, na própria ordem do mosaico, mais uma página de metadados descrevendo como foram feitas.', 'E apesar das letras maiúsculas, RAW não é um acrônimo nem um formato.', 'É a palavra inglesa comum: cru, não cozido.', 'Cada fabricante o tempera de um jeito — Canon, Nikon e Sony mantêm cada um seu próprio contêiner — e o DNG da Adobe, o negativo digital, é a tentativa de uma receita aberta única.'], ['O que é mantido é mais do que um JPEG jamais guarda.', 'Um sensor conta tipicamente em doze ou quatorze bits por fotossítio; um JPEG armazena oito bits por canal — então, onde o JPEG tem duzentos e cinquenta e seis níveis para descrever um brilho, a contagem RAW tem milhares, e os passos entre eles são finos o bastante para sobreviver a edições pesadas.', 'As contagens também são honestas: elas sobem em proporção à luz que chegou — o dobro de fótons, o dobro do número — sem nenhuma curva aplicada.', 'E as decisões são adiadas.', 'O balanço de branco em um arquivo RAW é uma anotação nos metadados, não uma mudança nos dados — ajuste, mude, mude de volta, e nada se perde, porque o mosaico por baixo nunca se moveu.'], ['A conta é o tamanho e o trabalho.', 'Um arquivo RAW comumente ocupa várias vezes o tamanho do JPEG que a mesma câmera teria gravado — as contagens do mosaico para cada fotossítio, mantidas com precisão total, sem perdas de compressão aceitas para encolhê-lo.', 'E um arquivo RAW ainda não é uma imagem que se possa abrir em qualquer lugar: ele precisa ser revelado — demosaicação, equilíbrio, curva — por um software que conhece o mosaico daquele sensor e o contêiner daquele fabricante, e é por isso que os arquivos de uma câmera novíssima podem confundir um conversor antigo.', 'O RAW troca a resposta instantânea da câmera pela sua, posterior.', 'Se essa troca vale a pena depende de quanto da cena você espera resgatar.'], ['Os fotógrafos chamam o arquivo RAW de negativo digital, e a comparação é exata.', 'O negativo nunca foi a fotografia; era o registro fixo do qual fotografias, no plural, podiam ser impressas — mais escuras, mais claras, mais quentes, mais frias, a impressão uma decisão, o negativo intocado.', 'O RAW é o mesmo arranjo em maior fidelidade: a medição mantida inteira, cada renderização revisável.', 'É por isso que os próximos episódios tratam a câmera como um instrumento para fazer boas medições.', 'Começa com a própria luz — quanto dela, por quanto tempo.', 'Próximo: a exposição.']]
PT_PT = [['Um ficheiro RAW é o testemunho do sensor antes de alguém o editar.', 'Quando uma câmara guarda um JPEG, desmosaica o mosaico, define um equilíbrio de brancos, dobra os valores com uma curva de tom, comprime — e deita fora as medições originais.', 'Um ficheiro RAW mantém-nas: as contagens dos fotossítios, uma por sítio, na ordem do próprio mosaico, mais uma página de metadados que descreve como foram obtidas.', 'E apesar das maiúsculas, RAW não é um acrónimo nem um formato.', 'É a palavra inglesa simples: cru, por cozinhar.', 'Cada fabricante o tempera à sua maneira — a Canon, a Nikon e a Sony mantêm cada uma o seu próprio contentor — e o DNG da Adobe, o negativo digital, é a tentativa de uma receita aberta comum.'], ['O que fica guardado é mais do que um JPEG alguma vez contém.', 'Um sensor conta tipicamente a doze ou catorze bits por fotossítio; um JPEG guarda oito bits por canal — onde o JPEG tem duzentos e cinquenta e seis níveis para descrever um brilho, a contagem RAW tem milhares, e os passos entre eles são finos o suficiente para sobreviver a edições pesadas.', 'As contagens também são honestas: sobem em proporção à luz que chegou — o dobro dos fotões, o dobro do número — sem nenhuma curva aplicada.', 'E as decisões ficam adiadas.', 'O equilíbrio de brancos num ficheiro RAW é uma nota nos metadados, não uma alteração aos dados — defina-o, altere-o, volte a alterá-lo, e nada se perde, porque o mosaico por baixo nunca se moveu.'], ['A fatura é o tamanho e o trabalho.', 'Um ficheiro RAW ocupa comummente várias vezes o tamanho do JPEG que a mesma câmara teria escrito — as contagens do mosaico de cada fotossítio, guardadas com precisão total, sem perdas de compressão aceites para o encolher.', 'E um ficheiro RAW ainda não é uma imagem que se consiga abrir em qualquer lado: tem de ser revelado — desmosaicado, equilibrado, curvado — por um programa que conhece o mosaico daquele sensor e o contentor daquele fabricante, e é por isso que os ficheiros de uma câmara novíssima podem baralhar um conversor antigo.', 'O RAW troca a resposta instantânea da câmara pela sua, mais tarde.', 'Se essa troca compensa depende de quanto da cena espera resgatar.'], ['Os fotógrafos chamam ao ficheiro RAW um negativo digital, e a comparação é exacta.', 'O negativo nunca foi a fotografia; era o registo fixo a partir do qual fotografias, no plural, podiam ser impressas — mais escuras, mais claras, mais quentes, mais frias, a impressão uma decisão, o negativo intocado.', 'O RAW é o mesmo arranjo com maior fidelidade: a medição guardada inteira, cada interpretação sua revisível.', 'É por isso que os episódios seguintes tratam a câmara como um instrumento para fazer boas medições.', 'Começa com a própria luz — quanta, e durante quanto tempo.', 'A seguir: a exposição.']]
ZH = [['RAW 文件是传感器在任何人编辑之前的证词。', '当相机保存一张 JPEG 时，它会对马赛克进行去马赛克处理，设定白平衡，让数值经过一条色调曲线弯曲，压缩——然后把原始测量丢掉。', 'RAW 文件把它们保留下来：每个感光点一个计数，按马赛克自身的顺序排列，再加上一页描述它们如何被拍摄的元数据。', '尽管写成大写字母，RAW 不是缩写，也不是一种格式。', '它就是那个平常的英语词：未烹饪的。', '每个厂商的调味方式都不同——佳能、尼康和索尼各自保留自己的容器——而 Adobe 的 DNG，即数字底片，是对一份开放配方的尝试。'], ['被保留下来的，比 JPEG 所能容纳的更多。', '传感器通常以每个感光点十二或十四位计数；JPEG 每个通道存储八位——所以在 JPEG 只有二百五十六个级别来描述一个亮度的地方，RAW 计数有数千个级别，它们之间的步长细到足以经受繁重的编辑。', '这些计数也是诚实的：它们与到达的光成比例上升——光子翻倍，数字翻倍——没有施加任何曲线。', '而决定被推迟了。', 'RAW 文件中的白平衡是元数据里的一条备注，不是数据的改变——设定它、改变它、再改回去，什么都不会丢失，因为下面的马赛克从未动过。'], ['代价是大小和工作量。', '一个 RAW 文件通常是同一台相机会写出的那张 JPEG 大小的数倍——每个感光点的马赛克计数，以完整精度保留，没有为了缩小它而接受压缩损失。', '而且 RAW 文件还不是一张能在任何地方打开的图片：它必须由了解那个传感器的马赛克和那个厂商容器的软件来显影——去马赛克、平衡、加曲线——这就是为什么一台全新相机的文件会难住一个旧的转换器。', 'RAW 用相机即时的答案，换取你后来的答案。', '这笔交易是否值得，取决于你期望从场景中挽救多少。'], ['摄影师把 RAW 文件称为数字底片，这个比较是确切的。', '底片从来不是照片；它是固定的记录，可以从中印出多张照片——更暗、更亮、更暖、更冷，印制是一个决定，底片不动。', 'RAW 是同样安排的更高保真版本：测量被完整保留，它的每一次呈现都可修订。', '这就是为什么接下来的几集把相机当作制造良好测量的仪器。', '它从光本身开始——多少光，持续多久。', '下一集：曝光。']]
PA = [['ਇੱਕ RAW ਫਾਈਲ ਸੈਂਸਰ ਦੀ ਗਵਾਹੀ ਹੈ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਕੋਈ ਇਸਨੂੰ ਸੰਪਾਦਿਤ ਕਰੇ।', 'ਜਦੋਂ ਇੱਕ ਕੈਮਰਾ JPEG ਸੰਭਾਲਦਾ ਹੈ, ਇਹ ਮੋਜ਼ੇਇਕ ਨੂੰ ਡੀਮੋਜ਼ੇਇਕ ਕਰਦਾ ਹੈ, ਇੱਕ ਵਾਈਟ ਬੈਲੇਂਸ ਸੈੱਟ ਕਰਦਾ ਹੈ, ਮੁੱਲਾਂ ਨੂੰ ਇੱਕ ਟੋਨ ਕਰਵ ਰਾਹੀਂ ਮੋੜਦਾ ਹੈ, ਕੰਪਰੈੱਸ ਕਰਦਾ ਹੈ — ਅਤੇ ਅਸਲ ਮਾਪ ਸੁੱਟ ਦਿੰਦਾ ਹੈ।', 'ਇੱਕ RAW ਫਾਈਲ ਉਹਨਾਂ ਨੂੰ ਰੱਖਦੀ ਹੈ: ਫੋਟੋਸਾਈਟਾਂ ਦੀਆਂ ਗਿਣਤੀਆਂ, ਹਰ ਸਾਈਟ ਲਈ ਇੱਕ, ਮੋਜ਼ੇਇਕ ਦੇ ਆਪਣੇ ਕ੍ਰਮ ਵਿੱਚ, ਨਾਲ ਹੀ ਮੈਟਾਡਾਟਾ ਦਾ ਇੱਕ ਪੰਨਾ ਜੋ ਦੱਸਦਾ ਹੈ ਕਿ ਉਹ ਕਿਵੇਂ ਲਈਆਂ ਗਈਆਂ ਸਨ।', 'ਅਤੇ ਵੱਡੇ ਅੱਖਰਾਂ ਦੇ ਬਾਵਜੂਦ, RAW ਕੋਈ ਸੰਖੇਪ ਨਾਮ ਨਹੀਂ ਹੈ ਅਤੇ ਕੋਈ ਫਾਰਮੈਟ ਨਹੀਂ ਹੈ।', 'ਇਹ ਸਾਦਾ ਅੰਗਰੇਜ਼ੀ ਸ਼ਬਦ ਹੈ: ਬਿਨਾਂ ਪਕਾਇਆ।', 'ਹਰ ਨਿਰਮਾਤਾ ਇਸਨੂੰ ਵੱਖਰੇ ਢੰਗ ਨਾਲ ਮਸਾਲਾ ਲਾਉਂਦਾ ਹੈ — Canon, Nikon ਅਤੇ Sony ਹਰ ਇੱਕ ਆਪਣਾ ਕੰਟੇਨਰ ਰੱਖਦਾ ਹੈ — ਅਤੇ Adobe ਦਾ DNG, ਡਿਜੀਟਲ ਨੈਗੇਟਿਵ, ਇੱਕ ਖੁੱਲ੍ਹੀ ਵਿਧੀ ਦੀ ਕੋਸ਼ਿਸ਼ ਹੈ।'], ['ਜੋ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ ਉਹ ਕਿਸੇ JPEG ਦੇ ਰੱਖ ਸਕਣ ਨਾਲੋਂ ਵੱਧ ਹੈ।', "ਇੱਕ ਸੈਂਸਰ ਆਮ ਤੌਰ 'ਤੇ ਪ੍ਰਤੀ ਫੋਟੋਸਾਈਟ ਬਾਰਾਂ ਜਾਂ ਚੌਦਾਂ ਬਿੱਟਾਂ ਵਿੱਚ ਗਿਣਦਾ ਹੈ; ਇੱਕ JPEG ਪ੍ਰਤੀ ਚੈਨਲ ਅੱਠ ਬਿੱਟ ਸੰਭਾਲਦਾ ਹੈ — ਇਸ ਲਈ ਜਿੱਥੇ JPEG ਕੋਲ ਇੱਕ ਚਮਕ ਨੂੰ ਦਰਸਾਉਣ ਲਈ ਦੋ ਸੌ ਛਪੰਜਾ ਪੱਧਰ ਹਨ, RAW ਗਿਣਤੀ ਕੋਲ ਹਜ਼ਾਰਾਂ ਹਨ, ਅਤੇ ਉਹਨਾਂ ਵਿਚਕਾਰ ਕਦਮ ਭਾਰੀ ਸੰਪਾਦਨ ਤੋਂ ਬਚਣ ਲਈ ਕਾਫ਼ੀ ਬਰੀਕ ਹਨ।", 'ਗਿਣਤੀਆਂ ਇਮਾਨਦਾਰ ਵੀ ਹਨ: ਉਹ ਪਹੁੰਚੀ ਰੋਸ਼ਨੀ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਵਧਦੀਆਂ ਹਨ — ਦੁੱਗਣੇ ਫੋਟੋਨ, ਦੁੱਗਣੀ ਗਿਣਤੀ — ਬਿਨਾਂ ਕੋਈ ਕਰਵ ਲਾਗੂ ਕੀਤੇ।', 'ਅਤੇ ਫੈਸਲੇ ਮੁਲਤਵੀ ਕਰ ਦਿੱਤੇ ਜਾਂਦੇ ਹਨ।', 'ਇੱਕ RAW ਫਾਈਲ ਵਿੱਚ ਵਾਈਟ ਬੈਲੇਂਸ ਮੈਟਾਡਾਟਾ ਵਿੱਚ ਇੱਕ ਨੋਟ ਹੈ, ਡਾਟਾ ਵਿੱਚ ਤਬਦੀਲੀ ਨਹੀਂ — ਇਸਨੂੰ ਸੈੱਟ ਕਰੋ, ਬਦਲੋ, ਵਾਪਸ ਬਦਲੋ, ਅਤੇ ਕੁਝ ਨਹੀਂ ਗੁਆਚਦਾ, ਕਿਉਂਕਿ ਹੇਠਾਂ ਵਾਲਾ ਮੋਜ਼ੇਇਕ ਕਦੇ ਨਹੀਂ ਹਿੱਲਿਆ।'], ['ਬਿੱਲ ਆਕਾਰ ਅਤੇ ਕੰਮ ਹੈ।', 'ਇੱਕ RAW ਫਾਈਲ ਆਮ ਤੌਰ ਤੇ ਉਸੇ ਕੈਮਰੇ ਦੁਆਰਾ ਲਿਖੀ ਗਈ JPEG ਦੇ ਆਕਾਰ ਤੋਂ ਕਈ ਗੁਣਾ ਵੱਡੀ ਹੁੰਦੀ ਹੈ — ਹਰ ਫੋਟੋਸਾਈਟ ਲਈ ਮੋਜ਼ੇਇਕ ਦੀਆਂ ਗਿਣਤੀਆਂ, ਪੂਰੀ ਸ਼ੁੱਧਤਾ ਨਾਲ ਰੱਖੀਆਂ, ਇਸਨੂੰ ਛੋਟਾ ਕਰਨ ਲਈ ਕੋਈ ਕੰਪਰੈਸ਼ਨ ਨੁਕਸਾਨ ਨਹੀਂ ਲਿਆ ਗਿਆ।', 'ਅਤੇ ਇੱਕ RAW ਫਾਈਲ ਅਜੇ ਕੋਈ ਤਸਵੀਰ ਨਹੀਂ ਹੈ ਜੋ ਕਿਤੇ ਵੀ ਖੁੱਲ੍ਹ ਸਕੇ: ਇਸਨੂੰ ਉਸ ਸਾਫਟਵੇਅਰ ਦੁਆਰਾ ਵਿਕਸਿਤ ਕਰਨਾ ਪੈਂਦਾ ਹੈ ਜੋ ਉਸ ਸੈਂਸਰ ਦੇ ਮੋਜ਼ੇਇਕ ਅਤੇ ਉਸ ਨਿਰਮਾਤਾ ਦੇ ਕੰਟੇਨਰ ਨੂੰ ਜਾਣਦਾ ਹੈ — ਡੀਮੋਜ਼ੇਇਕ, ਸੰਤੁਲਿਤ, ਕਰਵ ਕੀਤਾ — ਜਿਸ ਕਰਕੇ ਇੱਕ ਬਿਲਕੁਲ ਨਵੇਂ ਕੈਮਰੇ ਦੀਆਂ ਫਾਈਲਾਂ ਪੁਰਾਣੇ ਕਨਵਰਟਰ ਨੂੰ ਉਲਝਾ ਸਕਦੀਆਂ ਹਨ।', 'RAW ਕੈਮਰੇ ਦੇ ਤੁਰੰਤ ਜਵਾਬ ਨੂੰ ਤੁਹਾਡੇ ਬਾਅਦ ਵਾਲੇ ਜਵਾਬ ਨਾਲ ਵਟਾਉਂਦਾ ਹੈ।', 'ਇਹ ਵਪਾਰ ਲਾਭਦਾਇਕ ਹੈ ਜਾਂ ਨਹੀਂ ਇਹ ਇਸ ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ ਕਿ ਤੁਸੀਂ ਦ੍ਰਿਸ਼ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਬਚਾਉਣ ਦੀ ਉਮੀਦ ਰੱਖਦੇ ਹੋ।'], ['ਫੋਟੋਗ੍ਰਾਫਰ RAW ਫਾਈਲ ਨੂੰ ਡਿਜੀਟਲ ਨੈਗੇਟਿਵ ਕਹਿੰਦੇ ਹਨ, ਅਤੇ ਇਹ ਤੁਲਨਾ ਸਹੀ ਹੈ।', 'ਨੈਗੇਟਿਵ ਕਦੇ ਫੋਟੋਗ੍ਰਾਫ ਨਹੀਂ ਸੀ; ਇਹ ਉਹ ਸਥਿਰ ਰਿਕਾਰਡ ਸੀ ਜਿਸ ਤੋਂ ਫੋਟੋਗ੍ਰਾਫ, ਬਹੁਵਚਨ, ਛਾਪੇ ਜਾ ਸਕਦੇ ਸਨ — ਗੂੜ੍ਹੇ, ਹਲਕੇ, ਗਰਮ, ਠੰਢੇ, ਛਪਾਈ ਇੱਕ ਫੈਸਲਾ, ਨੈਗੇਟਿਵ ਅਛੂਤ।', 'RAW ਉੱਚ ਵਫ਼ਾਦਾਰੀ ਤੇ ਉਹੀ ਪ੍ਰਬੰਧ ਹੈ: ਮਾਪ ਪੂਰਾ ਰੱਖਿਆ ਗਿਆ, ਇਸਦੀ ਹਰ ਪੇਸ਼ਕਾਰੀ ਸੋਧਣਯੋਗ।', 'ਇਸੇ ਲਈ ਅਗਲੇ ਐਪੀਸੋਡ ਕੈਮਰੇ ਨੂੰ ਚੰਗੇ ਮਾਪ ਬਣਾਉਣ ਦੇ ਯੰਤਰ ਵਜੋਂ ਲੈਂਦੇ ਹਨ।', 'ਇਹ ਰੋਸ਼ਨੀ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ — ਕਿੰਨੀ, ਅਤੇ ਕਿੰਨੀ ਦੇਰ ਲਈ।', 'ਅੱਗੇ: ਐਕਸਪੋਜ਼ਰ।']]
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
        with open(os.path.join(SUBS, f"camera-raw.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "camera-raw.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Mosaic, Kept',
              2: 'Numbers with Room to Move',
              3: 'The Price of Keeping Everything',
              4: 'The Negative'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Camera RAW? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 30, 2026) — native-speaker review recommended before publishing.",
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
