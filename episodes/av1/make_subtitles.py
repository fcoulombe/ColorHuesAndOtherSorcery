"""Subtitles for the ISO episode — AV1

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

Outputs: subtitles/av1.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/av1.en.studio.srt (English, pre-shifted by the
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
 ["Les derniers épisodes ont suivi deux familles : la lignée MPEG, de H.264 à H.265, et la lignée ouverte, de VP9 et ses parents.", "AV1 est l'endroit où la lignée ouverte affronte H.265 de front.", "Il vient de l'Alliance for Open Media, un consortium industriel lancé en 2015 pour construire une technologie média que quiconque pourrait utiliser sans payer de redevances.", "Ses membres, tels que l'Alliance les nomme, couvrent les services de diffusion en continu, les fabricants de navigateurs et les entreprises de puces — toute la chaîne qu'un codec web doit traverser.", "AV1 a été conçu comme le successeur sans redevance de VP9 : le même travail, déplacer des images sur internet, en 4K et au-delà, sur tout appareil moderne à toute bande passante, mais une génération plus efficace.", "Sa spécification de flux binaire a été publiée en 2018, gelée pour que les fabricants de puces puissent la construire en silicium.", "Aucun frais de licence pour encoder, aucun frais de licence pour décoder, aucun frais pour distribuer.", "Cette liberté était le but, autant que la compression elle-même."],
 ["La compression vient du fait de donner à l'encodeur plus de choix, et des choix plus fins, à chaque étape que les épisodes précédents ont décrite.", "Là où VP9 partait de blocs de 64×64, AV1 part de superblocs allant jusqu'à 128×128, et les divise en beaucoup plus de formes, des formes en T et de longues bandes minces parmi elles, de sorte que les zones plates restent dans un seul grand bloc, économisant des bits à les décrire, et que les bords chargés reçoivent de petits blocs qui suivent l'image.", "À l'intérieur d'une image, la prédiction peut pointer dans 56 directions, contre 8 dans VP9, de sorte qu'un bord à presque n'importe quel angle peut être bien deviné à partir de ses voisins.", "Entre les images, le mouvement n'est plus seulement un glissement latéral en lignes droites : le mouvement déformé peut suivre un zoom, une rotation, ou un panoramique de caméra qui change de forme en bougeant, et la compensation de mouvement à blocs chevauchants mélange les prédictions voisines aux bords, de sorte que les frontières de blocs n'apparaissent pas comme des coutures.", "Chaque choix supplémentaire est une chance de mieux deviner l'image — et moins de reste à stocker."],
 ["Après la prédiction, AV1 nettoie son travail à l'intérieur de la boucle de décodage.", "La restauration de boucle répare le détail perdu avant que l'image ne devienne une référence, de sorte que les erreurs ne sont pas copiées vers l'avant.", "Puis vient l'astuce que les amoureux du film devraient connaître.", "Le grain est presque aléatoire, et le détail aléatoire est la chose la plus coûteuse à stocker.", "Alors AV1 retire le grain, envoie l'image propre, et ne transporte qu'une description de celui-ci — sa force et sa texture.", "Le décodeur synthétise du grain à partir de cette description et le pose sur l'image.", "Le grain que vous voyez n'est pas le grain filmé, mais lui ressemble, et il ne coûte presque rien.", "Ses créateurs revendiquent environ 30 % de compression de mieux que VP9 et H.265 à qualité égale, bien que le gain exact dépende de l'image et de l'encodeur.", "Le prix était la vitesse : le premier encodeur était une référence non optimisée, bien plus lent que ce qu'il remplaçait."],
 ["Une image AV1 est une image fixe : AVIF, le format de fichier image AV1.", "Il stocke une image intra AV1 dans une boîte de style HEIF, reprenant là où WebP s'était arrêté.", "AVIF est sans perte ou avec perte, transporte la transparence, et garde sa plage : couleur jusqu'à 12 bits, avec HDR et large gamut.", "L'adoption a attendu le matériel.", "Netflix a d'abord diffusé AV1 vers les téléphones en 2020, et vers les téléviseurs l'année suivante.", "Fin 2026, Netflix rapporte que plus d'un tiers de son visionnage se diffuse en AV1, et le décodage matériel se trouve dans les puces, de l'A17 Pro d'Apple aux cartes RTX 40 de NVIDIA, qui l'encodent aussi en matériel.", "Les images voyagent désormais petites.", "Ce qu'elles signifient est une question d'étiquetage."],
]
ES = [
 ["Los últimos episodios siguieron dos familias: la línea MPEG, de H.264 a H.265, y la línea abierta, de VP9 y sus parientes.", "AV1 es donde la línea abierta se enfrenta a H.265 de frente.", "Viene de la Alliance for Open Media, un consorcio industrial lanzado en 2015 para construir tecnología de medios que cualquiera pudiera usar sin pagar regalías.", "Sus miembros, tal como la Alianza los nombra, abarcan servicios de streaming, fabricantes de navegadores y empresas de chips: toda la cadena que un códec web tiene que recorrer.", "AV1 fue diseñado como el sucesor libre de regalías de VP9: el mismo trabajo, mover imágenes por internet, en 4K y más allá, en cualquier dispositivo moderno con cualquier ancho de banda, pero una generación más eficiente.", "Su especificación de flujo de bits se publicó en 2018, congelada para que los fabricantes de chips pudieran construirla en silicio.", "Sin tarifa de licencia para codificar, sin tarifa de licencia para decodificar, sin tarifa para distribuir.", "Esa libertad era el punto, tanto como la propia compresión."],
 ["La compresión viene de darle al codificador más opciones, y más finas, en cada paso que describieron los episodios anteriores.", "Donde VP9 partía de bloques de 64×64, AV1 parte de superbloques de hasta 128×128, y los divide en muchas más formas, formas en T y tiras largas y finas entre ellas, de modo que las áreas planas se quedan en un solo bloque grande, ahorrando bits al describirlas, y los bordes ocupados reciben bloques pequeños que siguen la imagen.", "Dentro de un fotograma, la predicción puede apuntar en 56 direcciones, frente a 8 en VP9, de modo que un borde en casi cualquier ángulo puede adivinarse bien desde sus vecinos.", "Entre fotogramas, el movimiento ya no es solo deslizarse de lado en líneas rectas: el movimiento deformado puede seguir un zoom, una rotación o un paneo de cámara que cambia de forma al moverse, y la compensación de movimiento de bloques solapados mezcla las predicciones vecinas en los bordes, de modo que las fronteras de bloque no se muestran como costuras.", "Cada opción extra es una oportunidad de adivinar mejor la imagen — y menos sobra que almacenar."],
 ["Tras la predicción, AV1 limpia su trabajo dentro del bucle de decodificación.", "La restauración de bucle repara el detalle perdido antes de que el fotograma se convierta en referencia, de modo que los errores no se copian hacia adelante.", "Luego viene el truco que los amantes del cine deberían conocer.", "El grano es casi aleatorio, y el detalle aleatorio es lo más caro de almacenar.", "Así que AV1 quita el grano, envía la imagen limpia, y lleva solo una descripción de él: su fuerza y su textura.", "El decodificador sintetiza grano a partir de esa descripción y lo coloca sobre la imagen.", "El grano que ves no es el grano filmado, pero se le parece, y cuesta casi nada.", "Sus creadores afirman alrededor de un 30% mejor compresión que VP9 y H.265 a la misma calidad, aunque la ganancia exacta depende de la imagen y del codificador.", "El precio fue la velocidad: el primer codificador era una referencia sin optimizar, mucho más lento que lo que reemplazaba."],
 ["Un fotograma AV1 es una imagen fija: AVIF, el formato de archivo de imagen AV1.", "Almacena un fotograma intra de AV1 dentro de una caja estilo HEIF, retomando donde WebP lo dejó.", "AVIF es sin pérdidas o con pérdidas, lleva transparencia, y mantiene su rango: color de hasta 12 bits, con HDR y amplia gama.", "La adopción esperó al hardware.", "Netflix transmitió AV1 por primera vez a teléfonos en 2020, y a televisores al año siguiente.", "A finales de 2026, Netflix informa de que más de un tercio de su visionado se transmite en AV1, y la decodificación por hardware está en los chips, desde el A17 Pro de Apple hasta las tarjetas RTX 40 de NVIDIA, que también lo codifican por hardware.", "Las imágenes ahora viajan pequeñas.", "Lo que significan es una cuestión de etiquetado."],
]
IT = [
 ["Gli ultimi episodi hanno seguito due famiglie: la linea MPEG, da H.264 a H.265, e la linea aperta, da VP9 e i suoi parenti.", "AV1 è dove la linea aperta affronta H.265 frontalmente.", "Viene dalla Alliance for Open Media, un consorzio industriale lanciato nel 2015 per costruire tecnologia multimediale che chiunque potesse usare senza pagare royalty.", "I suoi membri, come li nomina l'Alleanza, coprono servizi di streaming, produttori di browser e aziende di chip — l'intera catena che un codec web deve percorrere.", "AV1 è stato progettato come il successore senza royalty di VP9: lo stesso lavoro, spostare immagini su internet, in 4K e oltre, su qualsiasi dispositivo moderno a qualsiasi larghezza di banda, ma una generazione più efficiente.", "La sua specifica del flusso di bit è stata pubblicata nel 2018, congelata così che i produttori di chip potessero costruirla in silicio.", "Nessuna tariffa di licenza per codificare, nessuna tariffa di licenza per decodificare, nessuna tariffa per distribuire.", "Quella libertà era il punto, tanto quanto la compressione stessa."],
 ["La compressione viene dal dare al codificatore più scelte, e scelte più fini, a ogni passo descritto dagli episodi precedenti.", "Dove VP9 partiva da blocchi 64×64, AV1 parte da superblocchi fino a 128×128, e li divide in molte più forme, forme a T e lunghe strisce sottili tra esse, così le aree piatte restano in un unico grande blocco, risparmiando bit nel descriverle, e i bordi affollati ricevono piccoli blocchi che seguono l'immagine.", "All'interno di un fotogramma, la predizione può puntare in 56 direzioni, contro 8 in VP9, così un bordo a quasi qualsiasi angolo può essere indovinato bene dai suoi vicini.", "Tra i fotogrammi, il movimento non è più solo scivolare di lato in linee rette: il movimento deformato può seguire uno zoom, una rotazione, o una panoramica della camera che cambia forma mentre si muove, e la compensazione del movimento a blocchi sovrapposti fonde le predizioni vicine ai bordi, così i confini dei blocchi non appaiono come cuciture.", "Ogni scelta extra è un'occasione per indovinare meglio l'immagine — e meno resto da memorizzare."],
 ["Dopo la predizione, AV1 pulisce il suo lavoro all'interno del ciclo di decodifica.", "Il ripristino del ciclo ripara il dettaglio perso prima che il fotogramma diventi un riferimento, così gli errori non vengono copiati in avanti.", "Poi viene il trucco che gli amanti del film dovrebbero conoscere.", "La grana è quasi casuale, e il dettaglio casuale è la cosa più costosa da memorizzare.", "Così AV1 toglie la grana, invia l'immagine pulita, e porta solo una descrizione di essa — la sua forza e la sua tessitura.", "Il decodificatore sintetizza grana da quella descrizione e la stende sull'immagine.", "La grana che vedi non è la grana filmata, ma le somiglia, e costa quasi nulla.", "I suoi creatori dichiarano circa il 30% di compressione in più rispetto a VP9 e H.265 alla stessa qualità, anche se il guadagno esatto dipende dall'immagine e dal codificatore.", "Il prezzo è stata la velocità: il primo codificatore era un riferimento non ottimizzato, molto più lento di ciò che sostituiva."],
 ["Un fotogramma AV1 è un'immagine fissa: AVIF, il formato file immagine AV1.", "Memorizza un fotogramma intra AV1 dentro una scatola in stile HEIF, riprendendo da dove WebP si era fermato.", "AVIF è senza perdite o con perdite, porta la trasparenza, e mantiene la sua gamma: colore fino a 12 bit, con HDR e ampia gamma.", "L'adozione ha atteso l'hardware.", "Netflix ha trasmesso AV1 per la prima volta ai telefoni nel 2020, e ai televisori l'anno dopo.", "A fine 2026, Netflix riporta che più di un terzo delle sue visioni va in AV1, e la decodifica hardware si trova nei chip, dall'A17 Pro di Apple alle schede RTX 40 di NVIDIA, che lo codificano anche in hardware.", "Le immagini ora viaggiano piccole.", "Ciò che significano è una questione di etichettatura."],
]
PT_BR = [
 ["Os últimos episódios seguiram duas famílias: a linhagem MPEG, do H.264 ao H.265, e a linhagem aberta, do VP9 e seus parentes.", "O AV1 é onde a linhagem aberta enfrenta o H.265 de frente.", "Ele vem da Alliance for Open Media, um consórcio da indústria lançado em 2015 para construir tecnologia de mídia que qualquer um pudesse usar sem pagar royalties.", "Seus membros, como a Alliance os nomeia, abrangem serviços de streaming, fabricantes de navegadores e empresas de chips — toda a cadeia que um codec da web precisa percorrer.", "O AV1 foi projetado como o sucessor livre de royalties do VP9: o mesmo trabalho, mover imagens pela internet, em 4K e além, em qualquer dispositivo moderno com qualquer largura de banda, mas uma geração mais eficiente.", "Sua especificação de fluxo de bits foi lançada em 2018, congelada para que os fabricantes de chips pudessem construí-la em silício.", "Nenhuma taxa de licença para codificar, nenhuma taxa de licença para decodificar, nenhuma taxa para distribuir.", "Essa liberdade era o objetivo, tanto quanto a própria compressão."],
 ["A compressão vem de dar ao codificador mais escolhas, e escolhas mais finas, em cada passo que os episódios anteriores descreveram.", "Onde o VP9 partia de blocos de 64×64, o AV1 parte de superblocos de até 128×128, e os divide em muito mais formatos, formatos em T e tiras longas e finas entre eles, de modo que áreas planas ficam num único bloco grande, economizando bits ao descrevê-las, e bordas movimentadas recebem blocos pequenos que seguem a imagem.", "Dentro de um quadro, a predição pode apontar em 56 direções, contra 8 no VP9, de modo que uma borda em quase qualquer ângulo pode ser bem adivinhada a partir de seus vizinhos.", "Entre quadros, o movimento não é mais apenas deslizar para os lados em linhas retas: o movimento deformado pode seguir um zoom, uma rotação, ou uma panorâmica de câmera que muda de forma enquanto se move, e a compensação de movimento de blocos sobrepostos mistura as predições vizinhas nas bordas, de modo que as fronteiras dos blocos não aparecem como costuras.", "Cada escolha extra é uma chance de adivinhar melhor a imagem — e menos sobra para armazenar."],
 ["Depois da predição, o AV1 limpa seu trabalho dentro do loop de decodificação.", "A restauração de loop repara o detalhe perdido antes que o quadro se torne uma referência, de modo que os erros não são copiados adiante.", "Depois vem o truque que os amantes de cinema deveriam conhecer.", "O grão é quase aleatório, e detalhe aleatório é a coisa mais cara de armazenar.", "Então o AV1 retira o grão, envia a imagem limpa, e carrega apenas uma descrição dele — sua força e sua textura.", "O decodificador sintetiza grão a partir dessa descrição e o coloca sobre a imagem.", "O grão que você vê não é o grão filmado, mas parece com ele, e custa quase nada.", "Seus criadores afirmam cerca de 30% melhor compressão do que VP9 e H.265 na mesma qualidade, embora o ganho exato dependa da imagem e do codificador.", "O preço foi a velocidade: o primeiro codificador era uma referência não otimizada, muito mais lento do que aquilo que ele substituiu."],
 ["Um quadro AV1 é uma imagem estática: AVIF, o formato de arquivo de imagem AV1.", "Ele armazena um quadro intra do AV1 dentro de uma caixa estilo HEIF, retomando de onde o WebP parou.", "O AVIF é sem perdas ou com perdas, carrega transparência, e mantém sua faixa: cor de até 12 bits, com HDR e ampla gama.", "A adoção esperou pelo hardware.", "A Netflix transmitiu AV1 pela primeira vez para telefones em 2020, e para televisores no ano seguinte.", "No final de 2026, a Netflix relata que mais de um terço de sua audiência é transmitida em AV1, e a decodificação por hardware está nos chips, do A17 Pro da Apple às placas RTX 40 da NVIDIA, que também o codificam por hardware.", "As imagens agora viajam pequenas.", "O que elas significam é uma questão de rotulagem."],
]
ZH = [
 ["前几集追踪了两个家族:MPEG 线,从 H.264 到 H.265,以及开放线,从 VP9 及其亲属开始。", "AV1 是开放线正面迎战 H.265 的地方。", "它来自开放媒体联盟,这是一个于 2015 年启动的行业联盟,旨在构建任何人都可以免版税使用的媒体技术。", "其成员,正如联盟所命名的那样,涵盖流媒体服务、浏览器制造商和芯片公司——网络编解码器必须穿越的整个链条。", "AV1 被设计为 VP9 的免版税继任者:同样的工作,在互联网上传输图像,以 4K 及更高分辨率,在任何现代设备上以任何带宽传输,但效率提高了一代。", "其比特流规范于 2018 年发布,被冻结以便芯片制造商可以将其构建到硅中。", "编码无需许可费,解码无需许可费,分发无需费用。", "这种自由正是目的所在,与压缩本身一样重要。"],
 ["压缩来自于在前面几集描述的每个步骤中给予编码器更多、更精细的选择。", "VP9 从 64×64 块开始,而 AV1 从高达 128×128 的超级块开始,并将它们分割成更多形状,包括 T 形和长薄条,因此平坦区域保持在一个大块中,节省描述它们的比特,而繁忙的边缘则得到跟随图像的小块。", "在帧内,预测可以指向 56 个方向,而 VP9 为 8 个,因此几乎任何角度的边缘都可以从其邻居中很好地猜测。", "在帧之间,运动不再只是沿直线横向滑动:扭曲运动可以跟随变焦、旋转或在移动时改变形状的相机平移,而重叠块运动补偿在边缘处混合相邻预测,因此块边界不会显示为接缝。", "每一个额外的选择都是更好地猜测图像的机会——也是更少的剩余需要存储。"],
 ["在预测之后,AV1 在解码循环内清理其工作。", "循环恢复在帧成为参考之前修复丢失的细节,因此错误不会被向前复制。", "然后是电影爱好者应该知道的技巧。", "颗粒几乎是随机的,而随机细节是存储成本最高的东西。", "因此 AV1 剥离颗粒,发送干净的图像,只携带对它的描述——它的强度和纹理。", "解码器从该描述中合成颗粒,并将其覆盖在图像上。", "你看到的颗粒不是拍摄的颗粒,但看起来像,而且成本几乎为零。", "其制造商声称在相同质量下比 VP9 和 H.265 压缩效果好约 30%,尽管确切的增益取决于图像和编码器。", "代价是速度:第一个编码器是未优化的参考实现,远比它所取代的慢。"],
 ["一个 AV1 帧是静态图像:AVIF,即 AV1 图像文件格式。", "它将 AV1 帧内帧存储在 HEIF 风格的盒子中,接续 WebP 停下的地方。", "AVIF 是无损或有损的,带有透明度,并保持其范围:高达 12 比特颜色,包括 HDR 和宽色域。", "采用等待了硬件。", "Netflix 于 2020 年首次将 AV1 流式传输到手机,并在次年传输到电视机。", "截至 2026 年末,Netflix 报告其超过三分之一的观看量以 AV1 流式传输,硬件解码位于芯片中,从苹果的 A17 Pro 到 NVIDIA 的 RTX 40 系列卡,后者也在硬件中对其进行编码。", "图像现在以小体积旅行。", "它们的含义是一个标签问题。"],
]
PA = [
 ["ਪਿਛਲੇ ਐਪੀਸੋਡਾਂ ਨੇ ਦੋ ਪਰਿਵਾਰਾਂ ਦਾ ਪਿੱਛਾ ਕੀਤਾ: MPEG ਲਾਈਨ, H.264 ਤੋਂ H.265 ਤੱਕ, ਅਤੇ ਖੁੱਲ੍ਹੀ ਲਾਈਨ, VP9 ਅਤੇ ਇਸਦੇ ਰਿਸ਼ਤੇਦਾਰਾਂ ਤੋਂ।", "AV1 ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਖੁੱਲ੍ਹੀ ਲਾਈਨ H.265 ਦਾ ਸਾਹਮਣਾ ਕਰਦੀ ਹੈ।", "ਇਹ ਓਪਨ ਮੀਡੀਆ ਲਈ ਗਠਜੋੜ ਤੋਂ ਆਉਂਦਾ ਹੈ, ਇੱਕ ਉਦਯੋਗ ਕਨਸੋਰਟੀਅਮ ਜੋ 2015 ਵਿੱਚ ਮੀਡੀਆ ਤਕਨਾਲੋਜੀ ਬਣਾਉਣ ਲਈ ਸ਼ੁਰੂ ਕੀਤਾ ਗਿਆ ਸੀ ਜਿਸਨੂੰ ਕੋਈ ਵੀ ਰਾਇਲਟੀ ਅਦਾ ਕੀਤੇ ਬਿਨਾਂ ਵਰਤ ਸਕਦਾ ਹੈ।", "ਇਸਦੇ ਮੈਂਬਰ, ਜਿਵੇਂ ਕਿ ਗਠਜੋੜ ਉਨ੍ਹਾਂ ਦਾ ਨਾਮ ਦਿੰਦਾ ਹੈ, ਸਟ੍ਰੀਮਿੰਗ ਸੇਵਾਵਾਂ, ਬ੍ਰਾਊਜ਼ਰ ਨਿਰਮਾਤਾਵਾਂ ਅਤੇ ਚਿੱਪ ਕੰਪਨੀਆਂ ਨੂੰ ਫੈਲਾਉਂਦੇ ਹਨ — ਪੂਰੀ ਚੇਨ ਜਿਸ ਵਿੱਚੋਂ ਇੱਕ ਵੈੱਬ ਕੋਡੈਕ ਨੂੰ ਲੰਘਣਾ ਪੈਂਦਾ ਹੈ।", "AV1 ਨੂੰ VP9 ਦੇ ਰਾਇਲਟੀ-ਮੁਕਤ ਉੱਤਰਾਧਿਕਾਰੀ ਵਜੋਂ ਡਿਜ਼ਾਈਨ ਕੀਤਾ ਗਿਆ ਸੀ: ਉਹੀ ਕੰਮ, ਇੰਟਰਨੈੱਟ 'ਤੇ ਤਸਵੀਰਾਂ ਨੂੰ ਹਿਲਾਉਣਾ, 4K ਅਤੇ ਇਸ ਤੋਂ ਅੱਗੇ, ਕਿਸੇ ਵੀ ਆਧੁਨਿਕ ਡਿਵਾਈਸ 'ਤੇ ਕਿਸੇ ਵੀ ਬੈਂਡਵਿਡਥ 'ਤੇ, ਪਰ ਇੱਕ ਪੀੜ੍ਹੀ ਵਧੇਰੇ ਕੁਸ਼ਲ।", "ਇਸਦੀ ਬਿਟਸਟ੍ਰੀਮ ਨਿਰਧਾਰਨ 2018 ਵਿੱਚ ਜਾਰੀ ਕੀਤੀ ਗਈ ਸੀ, ਇਸ ਲਈ ਜੰਮ ਗਈ ਤਾਂ ਜੋ ਚਿੱਪ ਨਿਰਮਾਤਾ ਇਸਨੂੰ ਸਿਲੀਕਾਨ ਵਿੱਚ ਬਣਾ ਸਕਣ।", "ਐਨਕੋਡ ਕਰਨ ਲਈ ਕੋਈ ਲਾਇਸੈਂਸ ਫੀਸ ਨਹੀਂ, ਡੀਕੋਡ ਕਰਨ ਲਈ ਕੋਈ ਲਾਇਸੈਂਸ ਫੀਸ ਨਹੀਂ, ਵੰਡਣ ਲਈ ਕੋਈ ਫੀਸ ਨਹੀਂ।", "ਉਹ ਆਜ਼ਾਦੀ ਮੁੱਦਾ ਸੀ, ਜਿੰਨੀ ਕਿ ਖੁਦ ਕੰਪਰੈਸ਼ਨ।"],
 ["ਕੰਪਰੈਸ਼ਨ ਐਨਕੋਡਰ ਨੂੰ ਪਿਛਲੇ ਐਪੀਸੋਡਾਂ ਦੁਆਰਾ ਵਰਣਨ ਕੀਤੇ ਗਏ ਹਰ ਕਦਮ 'ਤੇ ਵਧੇਰੇ, ਅਤੇ ਬਾਰੀਕ, ਵਿਕਲਪ ਦੇਣ ਤੋਂ ਆਉਂਦੀ ਹੈ।", "ਜਿੱਥੇ VP9 64×64 ਬਲਾਕਾਂ ਤੋਂ ਸ਼ੁਰੂ ਹੋਇਆ, AV1 128×128 ਤੱਕ ਦੇ ਸੁਪਰਬਲਾਕਾਂ ਤੋਂ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਹੋਰ ਬਹੁਤ ਸਾਰੀਆਂ ਆਕਾਰਾਂ ਵਿੱਚ ਵੰਡਦਾ ਹੈ, ਉਨ੍ਹਾਂ ਵਿੱਚ T ਆਕਾਰ ਅਤੇ ਲੰਬੀਆਂ ਪਤਲੀਆਂ ਪੱਟੀਆਂ, ਤਾਂ ਜੋ ਸਮਤਲ ਖੇਤਰ ਇੱਕ ਵੱਡੇ ਬਲਾਕ ਵਿੱਚ ਰਹਿਣ, ਉਨ੍ਹਾਂ ਦਾ ਵਰਣਨ ਕਰਨ 'ਤੇ ਬਿਟ ਬਚਾਉਣ, ਅਤੇ ਵਿਅਸਤ ਕਿਨਾਰਿਆਂ ਨੂੰ ਛੋਟੇ ਬਲਾਕ ਮਿਲਣ ਜੋ ਤਸਵੀਰ ਦਾ ਪਿੱਛਾ ਕਰਦੇ ਹਨ।", "ਇੱਕ ਫਰੇਮ ਦੇ ਅੰਦਰ, ਭਵਿੱਖਬਾਣੀ 56 ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਇਸ਼ਾਰਾ ਕਰ ਸਕਦੀ ਹੈ, VP9 ਵਿੱਚ 8 ਦੇ ਮੁਕਾਬਲੇ, ਤਾਂ ਜੋ ਲਗਭਗ ਕਿਸੇ ਵੀ ਕੋਣ 'ਤੇ ਇੱਕ ਕਿਨਾਰੇ ਨੂੰ ਇਸਦੇ ਗੁਆਂਢੀਆਂ ਤੋਂ ਚੰਗੀ ਤਰ੍ਹਾਂ ਅਨੁਮਾਨ ਲਗਾਇਆ ਜਾ ਸਕੇ।", "ਫਰੇਮਾਂ ਵਿਚਕਾਰ, ਗਤੀ ਹੁਣ ਸਿਰਫ਼ ਸਿੱਧੀਆਂ ਲਾਈਨਾਂ ਵਿੱਚ ਪਾਸੇ ਵੱਲ ਖਿਸਕਣਾ ਨਹੀਂ ਹੈ: ਵਿਗੜੀ ਗਤੀ ਇੱਕ ਜ਼ੂਮ, ਇੱਕ ਰੋਟੇਸ਼ਨ, ਜਾਂ ਇੱਕ ਕੈਮਰਾ ਪੈਨ ਦਾ ਪਿੱਛਾ ਕਰ ਸਕਦੀ ਹੈ ਜੋ ਹਿੱਲਦੇ ਹੋਏ ਆਕਾਰ ਬਦਲਦਾ ਹੈ, ਅਤੇ ਓਵਰਲੈਪਡ ਬਲਾਕ ਮੋਸ਼ਨ ਮੁਆਵਜ਼ਾ ਕਿਨਾਰਿਆਂ 'ਤੇ ਗੁਆਂਢੀ ਭਵਿੱਖਬਾਣੀਆਂ ਨੂੰ ਮਿਲਾਉਂਦਾ ਹੈ, ਤਾਂ ਜੋ ਬਲਾਕ ਸਰਹੱਦਾਂ ਸੀਮਾਂ ਵਜੋਂ ਨਾ ਦਿਖਾਈ ਦੇਣ।", "ਹਰ ਵਾਧੂ ਵਿਕਲਪ ਤਸਵੀਰ ਦਾ ਬਿਹਤਰ ਅਨੁਮਾਨ ਲਗਾਉਣ ਦਾ ਇੱਕ ਮੌਕਾ ਹੈ — ਅਤੇ ਸਟੋਰ ਕਰਨ ਲਈ ਘੱਟ ਬਚਿਆ ਹੈ।"],
 ["ਭਵਿੱਖਬਾਣੀ ਤੋਂ ਬਾਅਦ, AV1 ਡੀਕੋਡਿੰਗ ਲੂਪ ਦੇ ਅੰਦਰ ਆਪਣੇ ਕੰਮ ਨੂੰ ਸਾਫ਼ ਕਰਦਾ ਹੈ।", "ਲੂਪ ਰੀਸਟੋਰੇਸ਼ਨ ਫਰੇਮ ਦੇ ਹਵਾਲਾ ਬਣਨ ਤੋਂ ਪਹਿਲਾਂ ਗੁਆਚੇ ਵੇਰਵੇ ਦੀ ਮੁਰੰਮਤ ਕਰਦੀ ਹੈ, ਤਾਂ ਜੋ ਗਲਤੀਆਂ ਅੱਗੇ ਕਾਪੀ ਨਾ ਹੋਣ।", "ਫਿਰ ਉਹ ਚਾਲ ਆਉਂਦੀ ਹੈ ਜੋ ਫਿਲਮ ਪ੍ਰੇਮੀਆਂ ਨੂੰ ਪਤਾ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।", "ਅਨਾਜ ਲਗਭਗ ਬੇਤਰਤੀਬ ਹੈ, ਅਤੇ ਬੇਤਰਤੀਬ ਵੇਰਵਾ ਸਟੋਰ ਕਰਨ ਲਈ ਸਭ ਤੋਂ ਮਹਿੰਗੀ ਚੀਜ਼ ਹੈ।", "ਇਸ ਲਈ AV1 ਅਨਾਜ ਨੂੰ ਉਤਾਰਦਾ ਹੈ, ਸਾਫ਼ ਤਸਵੀਰ ਭੇਜਦਾ ਹੈ, ਅਤੇ ਇਸ ਦਾ ਸਿਰਫ਼ ਇੱਕ ਵਰਣਨ ਲੈ ਜਾਂਦਾ ਹੈ — ਇਸਦੀ ਤਾਕਤ ਅਤੇ ਇਸਦੀ ਬਣਤਰ।", "ਡੀਕੋਡਰ ਉਸ ਵਰਣਨ ਤੋਂ ਅਨਾਜ ਦਾ ਸੰਸ਼ਲੇਸ਼ਣ ਕਰਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ ਤਸਵੀਰ 'ਤੇ ਵਿਛਾਉਂਦਾ ਹੈ।", "ਜੋ ਅਨਾਜ ਤੁਸੀਂ ਦੇਖਦੇ ਹੋ ਉਹ ਫਿਲਮਾਇਆ ਅਨਾਜ ਨਹੀਂ ਹੈ, ਪਰ ਇਸ ਵਰਗਾ ਲੱਗਦਾ ਹੈ, ਅਤੇ ਇਸਦੀ ਲਾਗਤ ਲਗਭਗ ਕੁਝ ਵੀ ਨਹੀਂ।", "ਇਸਦੇ ਨਿਰਮਾਤਾ VP9 ਅਤੇ H.265 ਨਾਲੋਂ ਉਸੇ ਗੁਣਵੱਤਾ 'ਤੇ ਲਗਭਗ 30% ਬਿਹਤਰ ਕੰਪਰੈਸ਼ਨ ਦਾ ਦਾਅਵਾ ਕਰਦੇ ਹਨ, ਹਾਲਾਂਕਿ ਸਹੀ ਲਾਭ ਤਸਵੀਰ ਅਤੇ ਐਨਕੋਡਰ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ।", "ਕੀਮਤ ਗਤੀ ਸੀ: ਪਹਿਲਾ ਐਨਕੋਡਰ ਇੱਕ ਅਣਅਨੁਕੂਲਿਤ ਹਵਾਲਾ ਸੀ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਇਸਨੇ ਬਦਲਿਆ ਉਨ੍ਹਾਂ ਨਾਲੋਂ ਕਿਤੇ ਹੌਲੀ।"],
 ["ਇੱਕ AV1 ਫਰੇਮ ਇੱਕ ਸਥਿਰ ਤਸਵੀਰ ਹੈ: AVIF, AV1 ਚਿੱਤਰ ਫਾਈਲ ਫਾਰਮੈਟ।", "ਇਹ ਇੱਕ AV1 ਇੰਟਰਾ ਫਰੇਮ ਨੂੰ ਇੱਕ HEIF ਸ਼ੈਲੀ ਦੇ ਬਾਕਸ ਦੇ ਅੰਦਰ ਸਟੋਰ ਕਰਦਾ ਹੈ, ਉੱਥੋਂ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਜਿੱਥੇ WebP ਰੁਕਿਆ ਸੀ।", "AVIF ਨੁਕਸਾਨ ਰਹਿਤ ਜਾਂ ਨੁਕਸਾਨ ਵਾਲਾ ਹੈ, ਪਾਰਦਰਸ਼ਤਾ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਆਪਣੀ ਸੀਮਾ ਨੂੰ ਬਰਕਰਾਰ ਰੱਖਦਾ ਹੈ: 12-ਬਿਟ ਰੰਗ ਤੱਕ, HDR ਅਤੇ ਵਿਆਪਕ ਗੈਮਟ ਨਾਲ।", "ਅਪਣਾਉਣ ਨੇ ਹਾਰਡਵੇਅਰ ਦੀ ਉਡੀਕ ਕੀਤੀ।", "Netflix ਨੇ ਪਹਿਲਾਂ 2020 ਵਿੱਚ ਫੋਨਾਂ 'ਤੇ AV1 ਸਟ੍ਰੀਮ ਕੀਤਾ, ਅਤੇ ਅਗਲੇ ਸਾਲ ਟੈਲੀਵਿਜ਼ਨਾਂ 'ਤੇ।", "2026 ਦੇ ਅੰਤ ਤੱਕ, Netflix ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ ਕਿ ਇਸਦੀ ਦੇਖਣ ਦਾ ਇੱਕ ਤਿਹਾਈ ਤੋਂ ਵੱਧ AV1 ਵਿੱਚ ਸਟ੍ਰੀਮ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਹਾਰਡਵੇਅਰ ਡੀਕੋਡਿੰਗ ਚਿੱਪਾਂ ਵਿੱਚ ਬੈਠਦੀ ਹੈ, Apple ਦੇ A17 Pro ਤੋਂ NVIDIA ਦੀਆਂ RTX 40 ਸੀਰੀਜ਼ ਕਾਰਡਾਂ ਤੱਕ, ਜੋ ਇਸਨੂੰ ਹਾਰਡਵੇਅਰ ਵਿੱਚ ਵੀ ਐਨਕੋਡ ਕਰਦੇ ਹਨ।", "ਤਸਵੀਰਾਂ ਹੁਣ ਛੋਟੀਆਂ ਯਾਤਰਾ ਕਰਦੀਆਂ ਹਨ।", "ਉਨ੍ਹਾਂ ਦਾ ਕੀ ਮਤਲਬ ਹੈ ਇਹ ਇੱਕ ਲੇਬਲਿੰਗ ਸਵਾਲ ਹੈ।"],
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
        with open(os.path.join(SUBS, f"av1.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "av1.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Royalty-Free Answer', 2: 'Bigger Blocks, More Directions', 3: 'Loop Restoration and Film Grain', 4: 'A Still Picture and the Hardware Wait'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# AV1 ({NAMES[lang]})",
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
