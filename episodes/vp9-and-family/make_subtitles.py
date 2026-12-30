"""Subtitles for the ISO episode — VP9 and Family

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

Outputs: subtitles/vp9-and-family.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/vp9-and-family.en.studio.srt (English, pre-shifted by the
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
 ["Tous les codecs ne viennent pas d'un comité de normalisation.", "La famille VP vient d'On2 Technologies, construite sur des codecs offerts comme alternatives aux normes MPEG.", "Son dernier codec indépendant était VP8, publié en 2008 comme produit propriétaire.", "En 2010, Google a acheté On2, puis a fait la chose que personne n'était obligé de faire.", "En mai, Google a publié VP8 en source ouverte, sous le projet WebM : le code source sous une licence BSD, la spécification du flux binaire publiée, et les brevets de Google sur celui-ci concédés sans redevance.", "WebM a associé la vidéo VP8 à l'audio Vorbis dans un conteneur Matroska pour le web ouvert : tout navigateur pourrait le livrer sans redevance.", "Un codec commercial est devenu, par achat et par choix, une infrastructure publique."],
 ["VP9 est le successeur que Google a construit sur cette fondation, publié en 2013, la même année que H.265, et visant le même problème depuis la direction opposée.", "Là où H.265 est une norme que l'on licence, VP9 est un codec que Google offre selon des conditions énoncées.", "La concession de brevets du projet WebM, dans les propres mots de Google, est perpétuelle, mondiale, non exclusive, sans frais, sans redevance et irrévocable, avec une exception énoncée, couvrant les brevets que Google détient et que ses implémentations WebM utilisent nécessairement ; le code de référence est en source ouverte.", "Dans les comparaisons publiées par la suite, l'efficacité de VP9 se situait généralement dans à peu près la même fourchette que H.265, de sorte que l'alternative ouverte ne vous demandait pas d'accepter une image nettement moins bonne pour éviter la licence.", "Son centre de conception était le web lui-même : la haute définition et la 4K livrées aux navigateurs, à des débits assez bas pour de vraies connexions.", "Cette combinaison — efficacité moderne, aucune redevance, et un code source que quiconque pouvait lire et livrer — était toute la proposition.", "Et son banc d'essai était tout prêt : YouTube."],
 ["Les chiffres rapportés par Google montrent l'échelle.", "En 2015, les spectateurs de YouTube ont regardé plus de 25 milliards d'heures de vidéo VP9 en une seule année, et Google lui créditait d'avoir coupé les débits jusqu'à moitié par rapport aux codecs dont il parlait : ses propres chiffres, pour son propre service, à une échelle inégalée.", "YouTube a basculé son lecteur par défaut vers HTML5 cette année-là, permettant à VP9 d'atteindre les spectateurs dans le navigateur.", "Tout aussi important est l'endroit où VP9 pouvait être inclus.", "Chrome et Firefox l'ont livré : aucun bassin avec qui négocier d'abord.", "À côté de H.265 et de ses bassins : sur le web ouvert, le codec qui pouvait être livré librement était le codec qui a été livré.", "H.265 a pris le disque et une grande partie du monde de la diffusion.", "VP9 est devenu le codec de travail du navigateur : la preuve qu'un codec sans redevance pouvait porter le plus grand service vidéo sur terre."],
 ["La famille a une branche images fixes, et elle précède VP9.", "En 2010, la même année où VP8 a été ouvert, Google a pris la partie de VP8 qui code une seule image de l'intérieur, son codage intra-image, et l'a enveloppée dans un conteneur léger.", "Le résultat était WebP, un format d'image fixe pour le web : une photographie compressée comme une image clé de vidéo est compressée.", "Dans le propre test de Google, ré-encoder environ un million d'images web en WebP a réduit leur taille de 39 % en moyenne.", "WebP a ensuite gagné le codage sans perte, la transparence et l'animation, mais son cœur avec perte est resté cette unique image VP8.", "WebP est la raison pour laquelle l'histoire des images fixes de cette famille vit ici, avec VP8 et VP9, et non avec la famille qui suit.", "Une lignée de codecs, donc : achetée, ouverte et donnée, faisant tourner le plus grand site vidéo du monde et rétrécissant discrètement ses images fixes aussi.", "La lignée ouverte ne s'est pas arrêtée à VP9."],
]
ES = [
 ["No todos los códecs vienen de un comité de normalización.", "La familia VP vino de On2 Technologies, construida sobre códecs ofrecidos como alternativas a las normas MPEG.", "Su último códec independiente fue VP8, lanzado en 2008 como producto propietario.", "En 2010, Google compró On2, luego hizo lo que nadie tenía que hacer.", "Ese mayo, Google liberó VP8 como código abierto, bajo el proyecto WebM: el código fuente bajo una licencia BSD, la especificación del flujo de bits publicada, y las patentes de Google sobre él concedidas libres de regalías.", "WebM emparejó el vídeo VP8 con audio Vorbis en un contenedor Matroska para la web abierta: cualquier navegador podría incluirlo libre de regalías.", "Un códec comercial se convirtió, por compra y por elección, en infraestructura pública."],
 ["VP9 es el sucesor que Google construyó sobre esa base, lanzado en 2013, el mismo año que H.265, y apuntando al mismo problema desde la dirección opuesta.", "Donde H.265 es un estándar que se licencia, VP9 es un códec que Google ofrece en términos declarados.", "La concesión de patentes del proyecto WebM, en las propias palabras de Google, es perpetua, mundial, no exclusiva, sin cargo, libre de regalías e irrevocable, con una excepción declarada, y cubre las patentes que Google posee y que sus implementaciones de WebM necesariamente usan; el código de referencia es de código abierto.", "En comparaciones publicadas posteriormente, la eficiencia de VP9 se situó generalmente en aproximadamente el mismo rango que H.265, de modo que la alternativa abierta no te pedía aceptar una imagen claramente peor para evitar la licencia.", "Su centro de diseño era la propia web: alta definición y 4K entregados a los navegadores, a tasas de bits lo bastante bajas para conexiones reales.", "Esa combinación, eficiencia moderna, ninguna regalía, y código fuente que cualquiera podía leer e incluir, era toda la propuesta.", "Y su campo de pruebas estaba listo: YouTube."],
 ["Las cifras que Google informó muestran la escala.", "En 2015, los espectadores de YouTube vieron más de 25 mil millones de horas de vídeo VP9 en un solo año, y Google le atribuía haber cortado las tasas de bits hasta la mitad en comparación con los códecs de los que hablaba, sus propias cifras, para su propio servicio, a una escala inigualada.", "YouTube cambió su reproductor por defecto a HTML5 ese año, permitiendo que VP9 llegara a los espectadores en el navegador.", "Igual de importante es dónde VP9 podía incluirse.", "Chrome y Firefox lo incluyeron: ningún fondo con el que negociar primero.", "Junto a H.265 y sus fondos: en la web abierta, el códec que podía enviarse libremente fue el códec que se envió.", "H.265 se quedó con el disco y gran parte del mundo de la emisión.", "VP9 se convirtió en el códec de trabajo del navegador: la prueba de que un códec libre de regalías podía sostener el servicio de vídeo más grande del planeta."],
 ["La familia tiene una rama de imágenes fijas, y es anterior a VP9.", "En 2010, el mismo año en que VP8 se abrió, Google tomó la parte de VP8 que codifica una sola imagen desde dentro de sí misma, su codificación intra-fotograma, y la envolvió en un contenedor ligero.", "El resultado fue WebP, un formato de imagen fija para la web: una fotografía comprimida como se comprime un fotograma clave de vídeo.", "En la propia prueba de Google, recodificar alrededor de un millón de imágenes web como WebP redujo su tamaño en un promedio del 39%.", "WebP después ganó codificación sin pérdidas, transparencia y animación, pero su corazón con pérdidas siguió siendo ese único fotograma VP8.", "WebP es la razón por la que la historia de imágenes fijas de esta familia vive aquí, con VP8 y VP9, y no con la familia que sigue.", "Una línea de códecs, entonces: comprada, abierta y regalada, moviendo el sitio de vídeo más grande del mundo y encogiendo también, discretamente, sus imágenes fijas.", "La línea abierta no se detuvo en VP9."],
]
IT = [
 ["Non tutti i codec nascono da un comitato di normazione.", "La famiglia VP è nata da On2 Technologies, costruita su codec offerti come alternative alle norme MPEG.", "Il suo ultimo codec indipendente è stato VP8, pubblicato nel 2008 come prodotto proprietario.", "Nel 2010, Google ha acquistato On2, poi ha fatto la cosa che nessuno doveva fare.", "Quel maggio, Google ha rilasciato VP8 come open source, sotto il progetto WebM: il codice sorgente sotto una licenza BSD, la specifica del flusso di bit pubblicata, e i brevetti di Google su di esso concessi senza royalty.", "WebM ha abbinato il video VP8 all'audio Vorbis in un contenitore Matroska per il web aperto: qualsiasi browser potrebbe distribuirlo senza royalty.", "Un codec commerciale è diventato, per acquisto e per scelta, infrastruttura pubblica."],
 ["VP9 è il successore che Google ha costruito su quella fondazione, rilasciato nel 2013, lo stesso anno di H.265, e mirato allo stesso problema dalla direzione opposta.", "Dove H.265 è uno standard che si licenzia, VP9 è un codec che Google offre a condizioni dichiarate.", "La concessione di brevetti del progetto WebM, nelle parole stesse di Google, è perpetua, mondiale, non esclusiva, senza costi, senza royalty e irrevocabile, con un'eccezione dichiarata, e copre i brevetti che Google detiene e che le sue implementazioni WebM necessariamente usano; il codice di riferimento è open source.", "In confronti pubblicati successivamente, l'efficienza di VP9 si è generalmente collocata circa nello stesso intervallo di H.265, così l'alternativa aperta non ti chiedeva di accettare un'immagine chiaramente peggiore per evitare la licenza.", "Il suo centro di progettazione era il web stesso: alta definizione e 4K consegnati ai browser, a bit rate abbastanza bassi per connessioni reali.", "Quella combinazione, efficienza moderna, nessuna royalty, e codice sorgente che chiunque poteva leggere e distribuire, era l'intera proposta.", "E il suo banco di prova era già pronto: YouTube."],
 ["I numeri riportati da Google mostrano la scala.", "Nel 2015, gli spettatori di YouTube guardarono più di 25 miliardi di ore di video VP9 in un solo anno, e Google gli attribuiva di aver tagliato i bit rate fino a metà rispetto ai codec di cui parlava, le sue cifre, per il suo servizio, a una scala senza pari.", "YouTube spostò il suo lettore predefinito su HTML5 quell'anno, permettendo a VP9 di raggiungere gli spettatori nel browser.", "Altrettanto importante è dove VP9 poteva essere incluso.", "Chrome e Firefox lo hanno distribuito: nessun pool con cui negoziare prima.", "Accanto a H.265 e ai suoi pool: sul web aperto, il codec che poteva essere distribuito liberamente è stato il codec che è stato distribuito.", "H.265 ha preso il disco e gran parte del mondo della trasmissione.", "VP9 è diventato il codec di lavoro del browser: la prova che un codec senza royalty poteva reggere il più grande servizio video del mondo."],
 ["La famiglia ha un ramo di immagini fisse, e precede VP9.", "Nel 2010, lo stesso anno in cui VP8 è stato aperto, Google ha preso la parte di VP8 che codifica una singola immagine dall'interno di sé stessa, la sua codifica intra-fotogramma, e l'ha avvolta in un contenitore leggero.", "Il risultato è stato WebP, un formato di immagine fissa per il web: una fotografia compressa come viene compresso un fotogramma chiave video.", "Nel test di Google stessa, ricodificare circa un milione di immagini web come WebP ne ha ridotto la dimensione in media del 39%.", "WebP ha poi guadagnato codifica senza perdite, trasparenza e animazione, ma il suo cuore con perdite è rimasto quel singolo fotogramma VP8.", "WebP è la ragione per cui la storia delle immagini fisse di questa famiglia vive qui, con VP8 e VP9, e non con la famiglia che segue.", "Una linea di codec, dunque: comprata, aperta e regalata, che fa funzionare il più grande sito video del mondo e restringe in silenzio anche le sue immagini fisse.", "La linea aperta non si è fermata a VP9."],
]
PT_BR = [
 ["Nem todo codec vem de um comitê de normalização.", "A família VP veio da On2 Technologies, construída em codecs oferecidos como alternativas às normas MPEG.", "Seu último codec independente foi o VP8, lançado em 2008 como um produto proprietário.", "Em 2010, o Google comprou a On2, então fez a coisa que ninguém precisava fazer.", "Naquele maio, o Google lançou o VP8 como código aberto, sob o projeto WebM: o código-fonte sob uma licença BSD, a especificação do fluxo de bits publicada, e as patentes do Google sobre ele concedidas livres de royalties.", "O WebM combinou o vídeo VP8 com o áudio Vorbis num contêiner Matroska para a web aberta: qualquer navegador poderia distribuí-lo livre de royalties.", "Um codec comercial se tornou, por compra e por escolha, infraestrutura pública."],
 ["O VP9 é o sucessor que o Google construiu sobre essa fundação, lançado em 2013, o mesmo ano do H.265, e voltado ao mesmo problema vindo da direção oposta.", "Onde o H.265 é um padrão que você licencia, o VP9 é um codec que o Google oferece em termos declarados.", "A concessão de patentes do projeto WebM, nas próprias palavras do Google, é perpétua, mundial, não exclusiva, sem cobrança, livre de royalties e irrevogável, com uma exceção declarada, cobrindo as patentes que o Google detém e que suas implementações WebM necessariamente usam; o código de referência é de código aberto.", "Em comparações publicadas posteriormente, a eficiência do VP9 geralmente ficou aproximadamente na mesma faixa do H.265, de modo que a alternativa aberta não pedia que você aceitasse uma imagem claramente pior para evitar a licença.", "Seu centro de projeto era a própria web: alta definição e 4K entregues aos navegadores, a taxas de bits baixas o bastante para conexões reais.", "Essa combinação, eficiência moderna, nenhum royalty, e código-fonte que qualquer um podia ler e distribuir, era toda a proposta.", "E seu campo de provas estava pronto: o YouTube."],
 ["Os números que o Google relatou mostram a escala.", "Em 2015, os espectadores do YouTube assistiram a mais de 25 bilhões de horas de vídeo VP9 num único ano, e o Google creditava a ele ter cortado as taxas de bits em até metade em comparação com os codecs de que falava, seus próprios números, para seu próprio serviço, numa escala sem igual.", "O YouTube mudou seu player padrão para HTML5 naquele ano, permitindo ao VP9 alcançar os espectadores no navegador.", "Igualmente importante é onde o VP9 podia ser incluído.", "O Chrome e o Firefox o distribuíram: nenhum pool com o qual negociar primeiro.", "Ao lado do H.265 e de seus pools: na web aberta, o codec que podia ser distribuído livremente foi o codec que foi distribuído.", "O H.265 ficou com o disco e grande parte do mundo da transmissão.", "O VP9 se tornou o codec de trabalho do navegador: a prova de que um codec livre de royalties podia carregar o maior serviço de vídeo do planeta."],
 ["A família tem um ramo de imagens estáticas, e ele é anterior ao VP9.", "Em 2010, o mesmo ano em que o VP8 foi aberto, o Google pegou a parte do VP8 que codifica uma única imagem de dentro de si mesma, sua codificação intra-quadro, e a envolveu num contêiner leve.", "O resultado foi o WebP, um formato de imagem estática para a web: uma fotografia comprimida do jeito que um quadro-chave de vídeo é comprimido.", "No próprio teste do Google, recodificar cerca de um milhão de imagens da web como WebP reduziu seu tamanho em uma média de 39%.", "O WebP depois ganhou codificação sem perdas, transparência e animação, mas seu coração com perdas permaneceu aquele único quadro VP8.", "O WebP é o motivo pelo qual a história das imagens estáticas desta família vive aqui, com VP8 e VP9, e não com a família que vem a seguir.", "Uma linhagem de codecs, então: comprada, aberta e distribuída de graça, rodando o maior site de vídeos do mundo e encolhendo discretamente suas imagens estáticas também.", "A linhagem aberta não parou no VP9."],
]
ZH = [
 ["并非每个编解码器都来自标准委员会。", "VP 家族来自 On2 Technologies,它建立在作为 MPEG 标准替代品的编解码器之上。", "它最后一个独立编解码器是 VP8,于 2008 年作为专有产品发布。", "2010 年,谷歌收购了 On2,然后做了没人必须做的事情。", "那年 5 月,谷歌在 WebM 项目下将 VP8 作为开源发布:源代码以 BSD 许可证发布,比特流规范发布,谷歌对其拥有的专利以免版税方式授予。", "WebM 将 VP8 视频与 Vorbis 音频配对在一个 Matroska 容器中,用于开放网络:任何浏览器可以免版税发布它。", "一个商业编解码器,通过收购和选择,变成了公共基础设施。"],
 ["VP9 是谷歌在这一基础上构建的继任者,于 2013 年发布,与 H.265 同年,并从相反的方向瞄准同一问题。", "在 H.265 是你许可的标准的地方,VP9 是谷歌按既定条款提供的编解码器。", "WebM 项目的专利授权,用谷歌自己的话说,是永久的、全球性的、非排他性的、免费的、免版税的和不可撤销的,有一个既定的例外,涵盖谷歌持有的、其 WebM 实现必然使用的专利;参考代码是开源的。", "在后来发布的比较中,VP9 的效率通常落在与 H.265 大致相同的范围内,因此开放替代方案并不要求你接受明显更差的图像来避免许可证。", "它的设计中心是网络本身:以足够低的比特率向浏览器提供高清晰度和 4K,适应真实连接。", "这种组合——现代效率、无版税,以及任何人都可以阅读和发布的源代码——就是整个提议。", "它的试验场已经现成:YouTube。"],
 ["谷歌报告的数字说明了规模。", "到 2015 年,YouTube 观众在一年内观看了超过 250 亿小时的 VP9 视频,谷歌将比特率与它讨论的编解码器相比削减多达一半归功于它,这是它自己的数字,用于它自己的服务,规模无与伦比。", "YouTube 在那一年将其默认播放器切换到 HTML5,让 VP9 能够在浏览器中到达观众。", "同样重要的是 VP9 可以被包含的地方。", "Chrome 发布了它,Firefox 也发布了它:没有池需要先协商。", "与 H.265 及其池相比:在开放网络上,可以自由发布的编解码器就是被发布的编解码器。", "H.265 占据了光盘和广播世界的大部分。", "VP9 成为浏览器的工作编解码器:证明免版税编解码器可以承载地球上最大的视频服务。"],
 ["该家族有一个静态图像分支,而且它早于 VP9。", "2010 年,也就是 VP8 开源的同一年,谷歌取了 VP8 中从内部编码单幅图像的部分,即其帧内编码,并将其包装在一个轻量级容器中。", "结果是 WebP,一种用于网络的静态图像格式:以视频关键帧被压缩的方式压缩的照片。", "在谷歌自己的测试中,将大约一百万张网络图像重新编码为 WebP 使它们的大小平均减少了 39%。", "WebP 后来获得了无损编码、透明度和动画,但其有损核心仍然是那一个 VP8 帧。", "WebP 是这个家族的静态图像故事存在于这里、与 VP8 和 VP9 在一起而不是与接下来的家族在一起的原因。", "那么,一条编解码器线:被收购、开放和赠送,运行着世界上最大的视频网站,也悄悄地缩小了它的静态图像。", "开放线并没有止步于 VP9。"],
]
PA = [
 ["ਹਰ ਕੋਡੈਕ ਇੱਕ ਮਿਆਰ ਕਮੇਟੀ ਤੋਂ ਨਹੀਂ ਆਉਂਦਾ।", "VP ਪਰਿਵਾਰ On2 Technologies ਤੋਂ ਆਇਆ, ਜੋ MPEG ਮਿਆਰਾਂ ਦੇ ਵਿਕਲਪਾਂ ਵਜੋਂ ਪੇਸ਼ ਕੀਤੇ ਗਏ ਕੋਡੈਕਾਂ 'ਤੇ ਬਣਿਆ ਸੀ।", "ਇਸਦਾ ਆਖਰੀ ਸੁਤੰਤਰ ਕੋਡੈਕ VP8 ਸੀ, ਜੋ 2008 ਵਿੱਚ ਇੱਕ ਮਲਕੀਅਤ ਉਤਪਾਦ ਵਜੋਂ ਜਾਰੀ ਕੀਤਾ ਗਿਆ ਸੀ।", "2010 ਵਿੱਚ, Google ਨੇ On2 ਨੂੰ ਖਰੀਦਿਆ, ਫਿਰ ਉਹ ਕੀਤਾ ਜੋ ਕਿਸੇ ਨੂੰ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ ਸੀ।", "ਉਸ ਮਈ, Google ਨੇ WebM ਪ੍ਰੋਜੈਕਟ ਦੇ ਤਹਿਤ VP8 ਨੂੰ ਓਪਨ ਸੋਰਸ ਵਜੋਂ ਜਾਰੀ ਕੀਤਾ: ਸੋਰਸ ਕੋਡ BSD ਲਾਇਸੈਂਸ ਦੇ ਤਹਿਤ, ਬਿਟਸਟ੍ਰੀਮ ਨਿਰਧਾਰਨ ਪ੍ਰਕਾਸ਼ਿਤ, ਅਤੇ ਇਸ 'ਤੇ Google ਦੇ ਪੇਟੈਂਟ ਰਾਇਲਟੀ ਮੁਕਤ ਦਿੱਤੇ ਗਏ।", "WebM ਨੇ VP8 ਵੀਡੀਓ ਨੂੰ Matroska ਕੰਟੇਨਰ ਵਿੱਚ Vorbis ਆਡੀਓ ਨਾਲ ਖੁੱਲ੍ਹੇ ਵੈੱਬ ਲਈ ਜੋੜਿਆ: ਕੋਈ ਵੀ ਬ੍ਰਾਊਜ਼ਰ ਇਸਨੂੰ ਰਾਇਲਟੀ ਮੁਕਤ ਭੇਜ ਸਕਦਾ ਸੀ।", "ਇੱਕ ਵਪਾਰਕ ਕੋਡੈਕ, ਖਰੀਦ ਅਤੇ ਚੋਣ ਦੁਆਰਾ, ਜਨਤਕ ਬੁਨਿਆਦੀ ਢਾਂਚੇ ਵਿੱਚ ਬਦਲ ਦਿੱਤਾ ਗਿਆ ਸੀ।"],
 ["VP9 ਉਹ ਉੱਤਰਾਧਿਕਾਰੀ ਹੈ ਜੋ Google ਨੇ ਉਸ ਨੀਂਹ 'ਤੇ ਬਣਾਇਆ, 2013 ਵਿੱਚ ਜਾਰੀ ਕੀਤਾ ਗਿਆ, H.265 ਦੇ ਉਸੇ ਸਾਲ, ਅਤੇ ਉਲਟ ਦਿਸ਼ਾ ਤੋਂ ਉਸੇ ਸਮੱਸਿਆ ਦਾ ਟੀਚਾ ਰੱਖਿਆ।", "ਜਿੱਥੇ H.265 ਇੱਕ ਮਿਆਰ ਹੈ ਜਿਸਨੂੰ ਤੁਸੀਂ ਲਾਇਸੈਂਸ ਕਰਦੇ ਹੋ, VP9 ਇੱਕ ਕੋਡੈਕ ਹੈ ਜੋ Google ਦੱਸੀਆਂ ਸ਼ਰਤਾਂ 'ਤੇ ਪੇਸ਼ ਕਰਦਾ ਹੈ।", "WebM ਪ੍ਰੋਜੈਕਟ ਦੀ ਪੇਟੈਂਟ ਗ੍ਰਾਂਟ, Google ਦੇ ਆਪਣੇ ਸ਼ਬਦਾਂ ਵਿੱਚ, ਸਥਾਈ, ਵਿਸ਼ਵਵਿਆਪੀ, ਗੈਰ-ਨਿਵੇਕਲੀ, ਬਿਨਾਂ ਕਿਸੇ ਚਾਰਜ ਦੇ, ਰਾਇਲਟੀ ਮੁਕਤ ਅਤੇ ਨਾ-ਵਾਪਸੀਯੋਗ ਹੈ, ਇੱਕ ਦੱਸੇ ਗਏ ਅਪਵਾਦ ਦੇ ਨਾਲ, Google ਕੋਲ ਮੌਜੂਦ ਪੇਟੈਂਟਾਂ ਨੂੰ ਕਵਰ ਕਰਦੀ ਹੈ ਜੋ ਇਸਦੇ WebM ਲਾਗੂਕਰਨ ਜ਼ਰੂਰੀ ਤੌਰ 'ਤੇ ਵਰਤਦੇ ਹਨ; ਹਵਾਲਾ ਕੋਡ ਓਪਨ ਸੋਰਸ ਹੈ।", "ਬਾਅਦ ਵਿੱਚ ਪ੍ਰਕਾਸ਼ਿਤ ਤੁਲਨਾਵਾਂ ਵਿੱਚ, VP9 ਦੀ ਕੁਸ਼ਲਤਾ ਆਮ ਤੌਰ 'ਤੇ H.265 ਦੇ ਲਗਭਗ ਉਸੇ ਸੀਮਾ ਵਿੱਚ ਆਈ, ਇਸ ਲਈ ਖੁੱਲ੍ਹੇ ਵਿਕਲਪ ਨੇ ਤੁਹਾਨੂੰ ਲਾਇਸੈਂਸ ਤੋਂ ਬਚਣ ਲਈ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ ਮਾੜੀ ਤਸਵੀਰ ਸਵੀਕਾਰ ਕਰਨ ਲਈ ਨਹੀਂ ਕਿਹਾ।", "ਇਸਦਾ ਡਿਜ਼ਾਈਨ ਕੇਂਦਰ ਵੈੱਬ ਖੁਦ ਸੀ: ਉੱਚ ਪਰਿਭਾਸ਼ਾ ਅਤੇ 4K ਬ੍ਰਾਊਜ਼ਰਾਂ ਨੂੰ ਪ੍ਰਦਾਨ ਕੀਤੇ ਗਏ, ਅਸਲ ਕਨੈਕਸ਼ਨਾਂ ਲਈ ਕਾਫ਼ੀ ਘੱਟ ਬਿਟ ਰੇਟ 'ਤੇ।", "ਉਹ ਸੁਮੇਲ, ਆਧੁਨਿਕ ਕੁਸ਼ਲਤਾ, ਕੋਈ ਰਾਇਲਟੀ ਨਹੀਂ, ਅਤੇ ਸੋਰਸ ਕੋਡ ਜੋ ਕੋਈ ਵੀ ਪੜ੍ਹ ਅਤੇ ਭੇਜ ਸਕਦਾ ਸੀ, ਪੂਰਾ ਪ੍ਰਸਤਾਵ ਸੀ।", "ਅਤੇ ਇਸਦਾ ਸਾਬਤ ਕਰਨ ਵਾਲਾ ਮੈਦਾਨ ਤਿਆਰ ਸੀ: YouTube।"],
 ["Google ਦੁਆਰਾ ਰਿਪੋਰਟ ਕੀਤੇ ਗਏ ਅੰਕੜੇ ਪੈਮਾਨੇ ਨੂੰ ਦੱਸਦੇ ਹਨ।", "2015 ਤੱਕ, YouTube ਦਰਸ਼ਕਾਂ ਨੇ ਇੱਕੋ ਸਾਲ ਵਿੱਚ 25 ਅਰਬ ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ VP9 ਵੀਡੀਓ ਦੇਖਿਆ, ਅਤੇ Google ਨੇ ਇਸਨੂੰ ਇਸਦੇ ਦੁਆਰਾ ਚਰਚਾ ਕੀਤੇ ਗਏ ਕੋਡੈਕਾਂ ਦੇ ਮੁਕਾਬਲੇ ਬਿਟ ਰੇਟ ਨੂੰ ਅੱਧੇ ਤੱਕ ਕੱਟਣ ਦਾ ਸਿਹਰਾ ਦਿੱਤਾ, ਇਸਦੇ ਆਪਣੇ ਅੰਕੜੇ, ਇਸਦੀ ਆਪਣੀ ਸੇਵਾ ਲਈ, ਇੱਕ ਬੇਮਿਸਾਲ ਪੈਮਾਨੇ 'ਤੇ।", "YouTube ਨੇ ਉਸ ਸਾਲ ਆਪਣੇ ਡਿਫਾਲਟ ਪਲੇਅਰ ਨੂੰ HTML5 ਵਿੱਚ ਬਦਲ ਦਿੱਤਾ, ਜਿਸ ਨਾਲ VP9 ਬ੍ਰਾਊਜ਼ਰ ਦੇ ਅੰਦਰ ਦਰਸ਼ਕਾਂ ਤੱਕ ਪਹੁੰਚ ਸਕਿਆ।", "ਉਨਾ ਹੀ ਮਹੱਤਵਪੂਰਨ ਹੈ ਜਿੱਥੇ VP9 ਨੂੰ ਸ਼ਾਮਲ ਕੀਤਾ ਜਾ ਸਕਦਾ ਸੀ।", "Chrome ਅਤੇ Firefox ਨੇ ਇਸਨੂੰ ਭੇਜਿਆ: ਪਹਿਲਾਂ ਗੱਲਬਾਤ ਕਰਨ ਲਈ ਕੋਈ ਪੂਲ ਨਹੀਂ ਸੀ।", "H.265 ਅਤੇ ਇਸਦੇ ਪੂਲਾਂ ਦੇ ਨਾਲ: ਖੁੱਲ੍ਹੇ ਵੈੱਬ 'ਤੇ, ਉਹ ਕੋਡੈਕ ਜੋ ਸੁਤੰਤਰ ਤੌਰ 'ਤੇ ਭੇਜਿਆ ਜਾ ਸਕਦਾ ਸੀ, ਉਹ ਕੋਡੈਕ ਸੀ ਜੋ ਭੇਜਿਆ ਗਿਆ।", "H.265 ਨੇ ਡਿਸਕ ਅਤੇ ਪ੍ਰਸਾਰਣ ਸੰਸਾਰ ਦਾ ਬਹੁਤ ਸਾਰਾ ਹਿੱਸਾ ਲਿਆ।", "VP9 ਬ੍ਰਾਊਜ਼ਰ ਦਾ ਕਾਰਜਸ਼ੀਲ ਕੋਡੈਕ ਬਣ ਗਿਆ: ਸਬੂਤ ਕਿ ਇੱਕ ਰਾਇਲਟੀ ਮੁਕਤ ਕੋਡੈਕ ਧਰਤੀ 'ਤੇ ਸਭ ਤੋਂ ਵੱਡੀ ਵੀਡੀਓ ਸੇਵਾ ਨੂੰ ਚੁੱਕ ਸਕਦਾ ਹੈ।"],
 ["ਪਰਿਵਾਰ ਦੀ ਇੱਕ ਸਥਿਰ ਤਸਵੀਰ ਸ਼ਾਖਾ ਹੈ, ਅਤੇ ਇਹ VP9 ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਹੈ।", "2010 ਵਿੱਚ, ਉਸੇ ਸਾਲ ਜਦੋਂ VP8 ਖੋਲ੍ਹਿਆ ਗਿਆ ਸੀ, Google ਨੇ VP8 ਦਾ ਉਹ ਹਿੱਸਾ ਲਿਆ ਜੋ ਇੱਕੋ ਤਸਵੀਰ ਨੂੰ ਆਪਣੇ ਅੰਦਰੋਂ ਕੋਡ ਕਰਦਾ ਹੈ, ਇਸਦੀ ਇੰਟਰਾ ਫਰੇਮ ਕੋਡਿੰਗ, ਅਤੇ ਇਸਨੂੰ ਇੱਕ ਹਲਕੇ ਕੰਟੇਨਰ ਵਿੱਚ ਲਪੇਟਿਆ।", "ਨਤੀਜਾ WebP ਸੀ, ਵੈੱਬ ਲਈ ਇੱਕ ਸਥਿਰ ਚਿੱਤਰ ਫਾਰਮੈਟ: ਇੱਕ ਫੋਟੋ ਜਿਸ ਤਰ੍ਹਾਂ ਇੱਕ ਵੀਡੀਓ ਕੀ ਫਰੇਮ ਨੂੰ ਸੰਕੁਚਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਉਸੇ ਤਰ੍ਹਾਂ ਸੰਕੁਚਿਤ ਕੀਤੀ ਗਈ।", "Google ਦੇ ਆਪਣੇ ਟੈਸਟ ਵਿੱਚ, ਲਗਭਗ ਇੱਕ ਮਿਲੀਅਨ ਵੈੱਬ ਚਿੱਤਰਾਂ ਨੂੰ WebP ਵਜੋਂ ਮੁੜ-ਐਨਕੋਡ ਕਰਨ ਨਾਲ ਉਨ੍ਹਾਂ ਦਾ ਆਕਾਰ ਔਸਤਨ 39% ਘਟ ਗਿਆ।", "WebP ਨੇ ਬਾਅਦ ਵਿੱਚ ਨੁਕਸਾਨ ਰਹਿਤ ਕੋਡਿੰਗ, ਪਾਰਦਰਸ਼ਤਾ ਅਤੇ ਐਨੀਮੇਸ਼ਨ ਪ੍ਰਾਪਤ ਕੀਤੀ, ਪਰ ਇਸਦਾ ਨੁਕਸਾਨ ਵਾਲਾ ਦਿਲ ਉਹ ਇੱਕੋ VP8 ਫਰੇਮ ਰਿਹਾ।", "WebP ਇਸ ਲਈ ਹੈ ਕਿ ਇਸ ਪਰਿਵਾਰ ਦੀ ਸਥਿਰ ਚਿੱਤਰ ਕਹਾਣੀ ਇੱਥੇ ਰਹਿੰਦੀ ਹੈ, VP8 ਅਤੇ VP9 ਨਾਲ, ਅਤੇ ਉਸ ਪਰਿਵਾਰ ਨਾਲ ਨਹੀਂ ਜੋ ਅੱਗੇ ਆਉਂਦਾ ਹੈ।", "ਕੋਡੈਕਾਂ ਦੀ ਇੱਕ ਲਾਈਨ, ਫਿਰ: ਖਰੀਦੀ, ਖੋਲ੍ਹੀ, ਅਤੇ ਦਿੱਤੀ ਗਈ, ਦੁਨੀਆ ਦੀ ਸਭ ਤੋਂ ਵੱਡੀ ਵੀਡੀਓ ਸਾਈਟ ਨੂੰ ਚਲਾਉਂਦੀ ਹੋਈ ਅਤੇ ਇਸਦੀਆਂ ਸਥਿਰ ਤਸਵੀਰਾਂ ਨੂੰ ਵੀ ਚੁੱਪ-ਚਾਪ ਸੁੰਗੜਾਉਂਦੀ ਹੋਈ।", "ਖੁੱਲ੍ਹੀ ਲਾਈਨ VP9 'ਤੇ ਨਹੀਂ ਰੁਕੀ।"],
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
        with open(os.path.join(SUBS, f"vp9-and-family.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "vp9-and-family.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'A Codec Bought and Opened', 2: 'Royalty Free, on Stated Terms', 3: 'YouTube and the Browsers', 4: 'WebP, the Stills Branch'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# VP9 and Family ({NAMES[lang]})",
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
