#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 19 — What is Dolby Vision?, in 8 languages.

English sentences come from panels.DISPLAY. Translations below are
sentence-aligned 1:1 with the English (same sentences, same order, same beat
structure), keeping Dolby Vision / HDR10 / HDR10+ / PQ / ST 2084 / ST 2094-40 as standard terms; the translated references carry the FIXED wording (the HDR episode, never "Episode Twelve"). Timing: sentence windows come from panels.sentence_windows() —
ASR-anchored onsets from timings.json (make_timings.py) when it exists,
else word share over the beat's SPEECH duration (segment minus
TAIL_PAD). English chunks start at their first word's measured onset;
other languages share their sentence's window by word count (character
count for zh), since the audio is the English take in every track. Beat
offsets are cumulative segment durations from the plain episode build.
The Studio SRT (subtitles/dolby-vision.en.studio.srt) is the English
track shifted by the intro card's duration, regenerated here so it can
never go stale against the embedded track.

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa (machine-draft
header) and subtitles/ep17-pq.<lang>.srt for all 8 languages
(en included). Run AFTER build_umbrella.py (segment durations are read
from out/seg/).

Cue splitting is sentence-first (panels.split_sentences /
panels.cue_chunks — shared with the burned portrait .ass in panels.py,
so both caption forms carry identical cue texts): a cue never crosses
a sentence boundary, and a sentence too long for one cue (~84 chars /
2 lines; 36 chars for zh) breaks only at a clause boundary. Cue counts
therefore differ per language; the 1:1 alignment that matters is at
sentence level, asserted below.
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

FR = [['Dolby Vision est arrivé le premier — l’épisode HDR a raconté cette histoire : lancé en deux mille quatorze, le premier format HDR du marché.', 'Il est arrivé sur le marché avant que HDR10 n’existe, et une grande partie de sa conception est devenue le modèle que les formats ouverts ont suivi.', "En dessous, ce n'est pas une nouvelle courbe.", "Le signal de base est le même PQ ST 2084 que dans l'épisode PQ, dans sa forme la plus complète, à douze bits.", "Son héritage est la double couche : les premiers profils associaient une couche de base qu'un écran SDR ordinaire pouvait afficher à une couche d'amélioration qui reconstruisait l'image en pleine qualité par-dessus — et sur Blu-ray Ultra HD, cette couche de base est HDR10 lui-même.", "La plupart des livraisons aujourd'hui sont une seule couche de PQ — plus la chose qui en fait réellement Dolby Vision : des métadonnées, rédigées plan par plan, qui disent à votre écran comment le master était censé survivre sur un écran comme le vôtre.", 'La courbe est ouverte.', "L'intention est le produit."], ["Souvenez-vous des métadonnées statiques de HDR10 : une seule description pour tout le film — le volume de couleur de l'écran de mastering, le pixel le plus lumineux, la trame moyenne la plus lumineuse.", 'Un seul jeu de nombres, et le téléviseur devine le reste.', 'Dolby Vision remplace la devinette par des instructions.', 'Cela commence par une analyse : le système de mastering mesure chaque scène — son pixel le plus lumineux, ses moyennes, son volume de couleur.', "À l'étalonnage, une fois le master terminé sur un écran de référence, l'étalonneur rédige des ajustements par-dessus ces mesures : des métadonnées, scène par scène — dans la forme la plus complète, plan par plan, voire image par image — décrivant comment chaque scène doit être mappée tonalement vers la luminosité de crête et le gamut d'un écran inférieur, vérifiées sur de vrais écrans cibles avant la livraison.", "À la maison, votre téléviseur lit les ajustements écrits pour sa classe d'écran, et les suit.", "Le mappage tonal a toujours lieu dans votre téléviseur — mais il suit la carte de l'étalonneur au lieu d'inventer la sienne.", 'Les métadonnées statiques décrivent le film.', 'Les ajustements dynamiques le dirigent.'], ["Dolby Vision n'est pas le seul système à métadonnées dynamiques, et l'honnêteté exige ce paragraphe.", "HDR10+ — le sujet de l'épisode précédent — fait un travail similaire sur la même base PQ : des métadonnées dynamiques, scène par scène — mais là où les ajustements de Dolby sont rédigés par l'étalonneur, les métadonnées de HDR10+ sont mesurées à partir de l'image elle-même : des statistiques de scène et des paramètres de courbe de tonalité, générés au mastering.", "La différence n'est pas l'idée.", "C'est la propriété.", "HDR10+ est une norme ouverte et libre de redevances, publiée pour que quiconque puisse l'implémenter.", 'Dolby Vision appartient à Dolby.', 'Nourris du même master, les deux systèmes produisent des cousins proches, pas des étrangers.', "Ce qui diffère, c'est qui contrôle la chaîne, qui certifie les écrans, et qui est payé.", "Sur le marché, la division apparaît comme des badges sur la boîte : certains téléviseurs portent un système, certains l'autre, quelques-uns les deux — une décision de licence du fabricant, pas une limite technique de l'appareil.", 'Cette série ne prend aucun parti là-dedans — mais un épisode sur Dolby Vision qui passerait le rival sous silence serait de la publicité, pas une explication.'], ["Cette propriété n'est pas une note de bas de page.", "C'est la moitié de ce qu'est Dolby Vision : un écosystème sous licence et certifié, de bout en bout.", 'Les outils de création sont ceux de Dolby.', 'Les écrans de mastering sont certifiés.', "Le décodeur dans le téléviseur ou le lecteur est sous licence, et l'écran lui-même est réglé et certifié selon les cibles de Dolby.", "Rien dans la chaîne n'est improvisé — et c'est, honnêtement, la promesse vendue : les mêmes ajustements, le même comportement, sur chaque écran certifié.", "L'arc se referme donc là où il a commencé.", "PQ est une courbe : une norme, libre d'utilisation pour quiconque.", "Dolby Vision, c'est cette courbe, plus une intention rédigée, plus une industrie organisée pour la livrer intacte.", 'Un produit, construit par-dessus une fonction.']]

ES = [['Dolby Vision llegó primero — el episodio de HDR contó esa historia: lanzado en dos mil catorce, el primer formato HDR del mercado.', 'Llegó al mercado antes de que existiera HDR10, y gran parte de su diseño se convirtió en la plantilla que siguieron los formatos abiertos.', 'Por debajo, no es una curva nueva.', 'La señal base es el mismo PQ ST 2084 del episodio de PQ, en su forma más completa, a doce bits.', 'Su herencia es la doble capa: los primeros perfiles combinaban una capa base que cualquier pantalla SDR ordinaria podía mostrar con una capa de mejora que reconstruía la imagen en calidad completa encima — y en el Blu-ray Ultra HD, esa capa base es el propio HDR10.', 'La mayoría de las entregas de hoy son una sola capa de PQ — más lo que realmente lo convierte en Dolby Vision: metadatos, creados plano a plano, que le dicen a tu pantalla cómo debía sobrevivir el máster en una pantalla como la tuya.', 'La curva es abierta.', 'La intención es el producto.'], ['Recuerda los metadatos estáticos de HDR10: una sola descripción para toda la película — el volumen de color de la pantalla de masterización, el píxel más brillante, el fotograma promedio más brillante.', 'Un solo conjunto de números, y el televisor adivina el resto.', 'Dolby Vision sustituye la adivinanza por instrucciones.', 'Empieza con un análisis: el sistema de masterización mide cada escena — su píxel más brillante, sus promedios, su volumen de color.', 'En la corrección de color, una vez terminado el máster en una pantalla de referencia, el colorista crea ajustes sobre esas mediciones: metadatos, escena por escena — en su forma más completa, plano a plano, incluso fotograma a fotograma — que describen cómo debe mapearse tonalmente cada escena hacia el brillo máximo y la gama de una pantalla menor, comprobados en pantallas objetivo reales antes de enviarse.', 'En casa, tu televisor lee los ajustes escritos para su clase de pantalla, y los sigue.', 'El mapeo de tonos sigue ocurriendo dentro de tu televisor — pero sigue el mapa del colorista en lugar de inventar el suyo.', 'Los metadatos estáticos describen la película.', 'Los ajustes dinámicos la dirigen.'], ['Dolby Vision no es el único sistema de metadatos dinámicos, y la honestidad exige este párrafo.', 'HDR10+ — el tema del episodio anterior — hace un trabajo similar sobre la misma base PQ: metadatos dinámicos, escena por escena — pero mientras los ajustes de Dolby los crea el colorista, los metadatos de HDR10+ se miden desde la propia imagen: estadísticas de escena y parámetros de la curva de tonos, generados en la masterización.', 'La diferencia no es la idea.', 'Es la propiedad.', 'HDR10+ es un estándar abierto y libre de regalías, publicado para que cualquiera pueda implementarlo.', 'Dolby Vision es de Dolby.', 'Alimentados con el mismo máster, los dos sistemas producen primos cercanos, no extraños.', 'Lo que difiere es quién controla la cadena, quién certifica las pantallas y quién cobra.', 'En el mercado, la división se ve en las insignias de la caja: algunos televisores llevan un sistema, otros el otro, unos pocos ambos — una decisión de licencia del fabricante, no un límite técnico del aparato.', 'Esta serie no toma partido en eso — pero un episodio sobre Dolby Vision que se saltara al rival sería publicidad, no una explicación.'], ['Esa propiedad no es una nota al pie.', 'Es la mitad de lo que es Dolby Vision: un ecosistema con licencia y certificado, de principio a fin.', 'Las herramientas de creación son de Dolby.', 'Las pantallas de masterización están certificadas.', 'El decodificador del televisor o del reproductor tiene licencia, y la propia pantalla está ajustada y certificada según los objetivos de Dolby.', 'Nada en la cadena es improvisado — y esa, honestamente, es la promesa que se vende: los mismos ajustes, el mismo comportamiento, en cada pantalla certificada.', 'Así que el arco se cierra donde empezó.', 'PQ es una curva: un estándar, gratuito para que cualquiera lo use.', 'Dolby Vision es esa curva, más la intención creada, más una industria organizada para entregarla intacta.', 'Un producto, construido sobre una función.']]

IT = [['Dolby Vision è arrivato primo — l’episodio HDR ha raccontato quella storia: lanciato nel duemilaquattordici, il primo formato HDR sul mercato.', 'È arrivato sul mercato prima che esistesse HDR10, e gran parte del suo progetto è diventata il modello seguito dai formati aperti.', 'Sotto, non è una curva nuova.', "Il segnale di base è lo stesso PQ ST 2084 dell'episodio su PQ, nella sua forma più completa, a dodici bit.", "La sua eredità è il doppio strato: i primi profili abbinavano uno strato di base che un comune display SDR poteva mostrare a uno strato di miglioramento che ricostruiva l'immagine in piena qualità sopra — e su Blu-ray Ultra HD, quello strato di base è HDR10 stesso.", 'La maggior parte delle consegne oggi è un singolo strato di PQ — più la cosa che lo rende davvero Dolby Vision: metadati, creati ripresa per ripresa, che dicono al tuo display come il master doveva sopravvivere su uno schermo come il tuo.', 'La curva è aperta.', "L'intento è il prodotto."], ["Ricorda i metadati statici di HDR10: una sola descrizione per l'intero film — il volume di colore del display di mastering, il pixel più luminoso, il fotogramma medio più luminoso.", 'Un solo insieme di numeri, e il televisore indovina il resto.', "Dolby Vision sostituisce l'indovinello con istruzioni.", "Si parte da un'analisi: il sistema di mastering misura ogni scena — il suo pixel più luminoso, le sue medie, il suo volume di colore.", 'Nella correzione colore, una volta finito il master su un display di riferimento, il colorista crea rifiniture sopra quelle misure: metadati, scena per scena — nella forma più completa, ripresa per ripresa, persino fotogramma per fotogramma — che descrivono come ogni scena deve essere mappata tonalmente verso la luminosità di picco e la gamma di un display inferiore, verificati su display obiettivo reali prima della consegna.', 'A casa, il tuo televisore legge le rifiniture scritte per la sua classe di display, e le segue.', 'La mappatura tonale avviene comunque dentro il tuo televisore — ma segue la mappa del colorista invece di inventare la propria.', 'I metadati statici descrivono il film.', 'Le rifiniture dinamiche lo dirigono.'], ["Dolby Vision non è l'unico sistema a metadati dinamici, e l'onestà richiede questo paragrafo.", "HDR10+ — il soggetto dell'episodio precedente — fa un lavoro simile sulla stessa base PQ: metadati dinamici, scena per scena — ma mentre le rifiniture di Dolby sono create dal colorista, i metadati di HDR10+ sono misurati dall'immagine stessa: statistiche di scena e parametri della curva tonale, generati al mastering.", "La differenza non è l'idea.", 'È la proprietà.', 'HDR10+ è uno standard aperto e senza royalty, pubblicato perché chiunque possa implementarlo.', 'Dolby Vision è di Dolby.', 'Alimentati con lo stesso master, i due sistemi producono cugini stretti, non estranei.', 'Ciò che differisce è chi controlla la catena, chi certifica i display e chi viene pagato.', "Sul mercato, la divisione si vede nelle etichette sulla scatola: alcuni televisori portano un sistema, alcuni l'altro, pochi entrambi — una decisione di licenza del produttore, non un limite tecnico dell'apparecchio.", 'Questa serie non prende posizione su questo — ma un episodio su Dolby Vision che saltasse il rivale sarebbe pubblicità, non una spiegazione.'], ['Quella proprietà non è una nota a piè di pagina.', "È la metà di ciò che Dolby Vision è: un ecosistema con licenza e certificato, da un capo all'altro.", 'Gli strumenti di creazione sono di Dolby.', 'I display di mastering sono certificati.', 'Il decoder nel televisore o nel lettore è concesso in licenza, e il display stesso è tarato e certificato rispetto agli obiettivi di Dolby.', 'Niente nella catena è improvvisato — e questa, onestamente, è la promessa venduta: le stesse rifiniture, lo stesso comportamento, su ogni schermo certificato.', "Così l'arco si chiude dove è iniziato.", 'PQ è una curva: uno standard, gratuito per chiunque voglia usarlo.', "Dolby Vision è quella curva, più l'intento creato, più un'industria organizzata per consegnarla intatta.", 'Un prodotto, costruito sopra una funzione.']]

PT_BR = [['O Dolby Vision chegou primeiro — o episódio de HDR contou essa história: lançado em dois mil e quatorze, o primeiro formato HDR do mercado.', 'Ele chegou ao mercado antes de o HDR10 existir, e boa parte do seu projeto virou o modelo que os formatos abertos seguiram.', 'Por baixo, ele não é uma curva nova.', 'O sinal base é o mesmo PQ ST 2084 do episódio do PQ, na sua forma mais completa, em doze bits.', 'A sua herança é a camada dupla: os primeiros perfis combinavam uma camada base que qualquer tela SDR comum conseguia exibir com uma camada de aprimoramento que reconstruía a imagem em qualidade total por cima — e no Blu-ray Ultra HD, essa camada base é o próprio HDR10.', 'A maioria das entregas de hoje é uma única camada de PQ — mais a coisa que realmente faz dele Dolby Vision: metadados, criados plano a plano, dizendo à sua tela como o master deveria sobreviver numa tela como a sua.', 'A curva é aberta.', 'A intenção é o produto.'], ['Lembre dos metadados estáticos do HDR10: uma única descrição para o filme inteiro — o volume de cor da tela de masterização, o pixel mais brilhante, o quadro médio mais brilhante.', 'Um único conjunto de números, e a televisão adivinha o resto.', 'O Dolby Vision substitui o palpite por instruções.', 'Ele começa com uma análise: o sistema de masterização mede cada cena — o pixel mais brilhante dela, as médias, o volume de cor.', 'Na gradação, depois que o master é finalizado numa tela de referência, o colorista cria ajustes sobre essas medições: metadados, cena a cena — na forma mais completa, plano a plano, até quadro a quadro — descrevendo como cada cena deve ser mapeada em tons para o brilho de pico e a gama de uma tela menor, conferidos em telas-alvo reais antes do envio.', 'Em casa, a sua televisão lê os ajustes escritos para a classe dela e os segue.', 'O mapeamento de tons continua acontecendo dentro da sua televisão — mas ele segue o mapa do colorista em vez de inventar o próprio.', 'Os metadados estáticos descrevem o filme.', 'Os ajustes dinâmicos dirigem o filme.'], ['O Dolby Vision não é o único sistema de metadados dinâmicos, e a honestidade exige este parágrafo.', 'O HDR10+ — o assunto do episódio anterior — faz um trabalho parecido sobre a mesma base PQ: metadados dinâmicos, cena a cena — mas, enquanto os ajustes da Dolby são criados pelo colorista, os metadados do HDR10+ são medidos da própria imagem: estatísticas de cena e parâmetros da curva de tons, gerados na masterização.', 'A diferença não é a ideia.', 'É a propriedade.', 'O HDR10+ é um padrão aberto e livre de royalties, publicado para qualquer um implementar.', 'O Dolby Vision é da Dolby.', 'Alimentados com o mesmo master, os dois sistemas produzem primos próximos, não estranhos.', 'O que muda é quem controla a cadeia, quem certifica as telas e quem recebe.', 'No mercado, a divisão aparece nos selos da caixa: algumas televisões carregam um sistema, algumas o outro, poucas os dois — uma decisão de licenciamento do fabricante, não um limite técnico do aparelho.', 'Esta série não toma partido nisso — mas um episódio sobre Dolby Vision que pulasse o rival seria propaganda, não explicação.'], ['Essa propriedade não é uma nota de rodapé.', 'Ela é metade do que o Dolby Vision é: um ecossistema licenciado e certificado, de ponta a ponta.', 'As ferramentas de criação são da Dolby.', 'As telas de masterização são certificadas.', 'O decodificador na televisão ou no reprodutor é licenciado, e a própria tela é ajustada e certificada de acordo com os alvos da Dolby.', 'Nada na cadeia é improvisado — e essa, honestamente, é a promessa vendida: os mesmos ajustes, o mesmo comportamento, em cada tela certificada.', 'Então o arco se fecha onde começou.', 'O PQ é uma curva: um padrão, gratuito para qualquer um usar.', 'O Dolby Vision é essa curva, mais a intenção criada, mais uma indústria organizada para entregá-la intacta.', 'Um produto, construído sobre uma função.']]

PT_PT = [['O Dolby Vision chegou primeiro — o episódio HDR contou essa história: lançado em dois mil e catorze, o primeiro formato HDR do mercado.', 'Chegou ao mercado antes de o HDR10 existir, e grande parte do seu desenho tornou-se o modelo que os formatos abertos seguiram.', 'Por baixo, não é uma curva nova.', 'O sinal de base é o mesmo PQ ST 2084 do episódio do PQ, na sua forma mais completa, a doze bits.', 'A sua herança é a dupla camada: os primeiros perfis combinavam uma camada de base que qualquer ecrã SDR comum conseguia mostrar com uma camada de melhoramento que reconstruía a imagem em qualidade total por cima — e no Blu-ray Ultra HD, essa camada de base é o próprio HDR10.', 'A maioria das entregas de hoje é uma única camada de PQ — mais aquilo que realmente o torna Dolby Vision: metadados, criados plano a plano, a dizer ao ecrã como o master devia sobreviver num ecrã como o seu.', 'A curva é aberta.', 'A intenção é o produto.'], ['Recorde os metadados estáticos do HDR10: uma única descrição para todo o filme — o volume de cor do ecrã de masterização, o píxel mais brilhante, o fotograma médio mais brilhante.', 'Um único conjunto de números, e o televisor adivinha o resto.', 'O Dolby Vision substitui o palpite por instruções.', 'Começa com uma análise: o sistema de masterização mede cada cena — o seu píxel mais brilhante, as suas médias, o seu volume de cor.', 'Na gradação, depois de o master estar terminado num ecrã de referência, o colorista cria ajustes sobre essas medições: metadados, cena a cena — na forma mais completa, plano a plano, até fotograma a fotograma — a descrever como cada cena deve ser mapeada em tons para o brilho de pico e a gama de um ecrã inferior, verificados em ecrãs-alvo reais antes do envio.', 'Em casa, o televisor lê os ajustes escritos para a sua classe de ecrã e segue-os.', 'O mapeamento de tons continua a acontecer dentro do televisor — mas segue o mapa do colorista em vez de inventar o seu.', 'Os metadados estáticos descrevem o filme.', 'Os ajustes dinâmicos dirigem-no.'], ['O Dolby Vision não é o único sistema de metadados dinâmicos, e a honestidade exige este parágrafo.', 'O HDR10+ — o assunto do episódio anterior — faz um trabalho semelhante sobre a mesma base PQ: metadados dinâmicos, cena a cena — mas, enquanto os ajustes da Dolby são criados pelo colorista, os metadados do HDR10+ são medidos a partir da própria imagem: estatísticas de cena e parâmetros da curva de tons, gerados na masterização.', 'A diferença não é a ideia.', 'É a propriedade.', 'O HDR10+ é uma norma aberta e isenta de royalties, publicada para qualquer pessoa a implementar.', 'O Dolby Vision é da Dolby.', 'Alimentados com o mesmo master, os dois sistemas produzem primos próximos, não estranhos.', 'O que difere é quem controla a cadeia, quem certifica os ecrãs e quem é pago.', 'No mercado, a divisão aparece nos distintivos da caixa: alguns televisores trazem um sistema, alguns o outro, poucos ambos — uma decisão de licenciamento do fabricante, não um limite técnico do aparelho.', 'Esta série não toma partido nisto — mas um episódio sobre Dolby Vision que saltasse o rival seria publicidade, não uma explicação.'], ['Essa propriedade não é uma nota de rodapé.', 'É metade daquilo que o Dolby Vision é: um ecossistema licenciado e certificado, de uma ponta à outra.', 'As ferramentas de criação são da Dolby.', 'Os ecrãs de masterização são certificados.', 'O descodificador no televisor ou no leitor é licenciado, e o próprio ecrã é afinado e certificado de acordo com os alvos da Dolby.', 'Nada na cadeia é improvisado — e essa, honestamente, é a promessa que está a ser vendida: os mesmos ajustes, o mesmo comportamento, em cada ecrã certificado.', 'Assim, o arco fecha-se onde começou.', 'O PQ é uma curva: uma norma, gratuita para qualquer pessoa usar.', 'O Dolby Vision é essa curva, mais a intenção criada, mais uma indústria organizada para a entregar intacta.', 'Um produto, construído sobre uma função.']]

ZH = [['Dolby Vision 是第一个出现的——HDR 那一集讲过这个故事:它在二零一四年推出,是市场上第一个 HDR 格式。', '它在 HDR10 出现之前就进入了市场,它的许多设计成了后来开放格式所遵循的模板。', '在底层,它并不是一条新曲线。', '基础信号是 PQ 那一集里同样的 ST 2084 PQ,是它最完整的形式,十二比特。', '它的渊源是双层的:最初的配置把一个普通 SDR 显示器就能显示的基础层,与一个在上面重建全质量画面的增强层配在一起——而在 Ultra HD 蓝光上,这个基础层就是 HDR10 本身。', '如今大多数交付是单层的 PQ——再加上真正让它成为 Dolby Vision 的东西:元数据,逐镜头创作,告诉你的显示器母版应该如何在像你这样的屏幕上存活下来。', '曲线是开放的。', '意图才是产品。'], ['回想一下 HDR10 的静态元数据:对整部电影只有一份描述——母版显示器的色域体积、最亮的像素、最亮的平均帧。', '只有一组数字,剩下的由电视去猜。', 'Dolby Vision 用指令取代了猜测。', '它从一次分析开始:母版系统测量每一个场景——它最亮的像素、它的平均值、它的色域体积。', '在调色环节,当母版在一台参考显示器上完成后,调色师在这些测量之上创作调整:元数据,逐场景——在最完整的形式下,逐镜头,甚至逐帧——描述每个场景应如何色调映射到一台较弱显示器的峰值亮度和色域,并在发货前对照真实的目标显示器进行检查。', '在家里,你的电视读取为它那一类显示器写好的调整,并照着执行。', '色调映射仍然在你的电视内部发生——但它遵循的是调色师的映射,而不是自己发明一套。', '静态元数据描述电影。', '动态调整指挥电影。'], ['Dolby Vision 并不是唯一的动态元数据系统,诚实要求我们写下这一段。', 'HDR10+——上一集的主角——在同样的 PQ 基础上做着类似的工作:动态元数据,逐场景——但 Dolby 的调整是调色师创作的,HDR10+ 的元数据则直接从画面本身测量得出:场景统计与色调曲线参数,在母版阶段生成。', '区别不在于想法。', '在于所有权。', 'HDR10+ 是一个开放的、免版税的标准,公开发布,任何人都可以实现。', 'Dolby Vision 是 Dolby 的。', '用同一个母版喂给它们,这两个系统产生的是近亲,而不是陌生人。', '不同的是谁控制这条链、谁认证显示器、谁拿到报酬。', '在市场上,这种分裂表现为盒子上的徽章:有些电视带一个系统,有些带另一个,少数两个都带——这是制造商的许可决定,而不是这台机器的技术限制。', '本系列在这个问题上不站队——但一集讲 Dolby Vision 却跳过对手,那就是广告,而不是讲解。'], ['这种所有权不是脚注。', '它就是 Dolby Vision 的一半:一个获得许可的、经过认证的生态系统,从头到尾。', '创作工具是 Dolby 的。', '母版显示器经过认证。', '电视或播放器中的解码器获得许可,显示器本身也按照 Dolby 的目标进行调校和认证。', '这条链中没有任何环节是即兴的——而这,老实说,正是所出售的承诺:同样的调整,同样的行为,在每一块经过认证的屏幕上。', '于是这条弧线在它开始的地方合拢。', 'PQ 是一条曲线:一个标准,任何人都可以免费使用。', 'Dolby Vision 是那条曲线,加上创作出的意图,再加上一个为完好交付它而组织起来的行业。', '一个产品,建立在一个函数之上。']]

PA = [['Dolby Vision ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਆਇਆ — HDR ਐਪੀਸੋਡ ਨੇ ਉਹ ਕਹਾਣੀ ਦੱਸੀ ਸੀ: ਦੋ ਹਜ਼ਾਰ ਚੌਦਾਂ ਵਿੱਚ ਲਾਂਚ ਹੋਇਆ, ਮਾਰਕੀਟ ਦਾ ਪਹਿਲਾ HDR ਫਾਰਮੈਟ।', 'ਇਹ HDR10 ਦੇ ਹੋਂਦ ਵਿੱਚ ਆਉਣ ਤੋਂ ਪਹਿਲਾਂ ਮਾਰਕੀਟ ਵਿੱਚ ਪਹੁੰਚਿਆ, ਅਤੇ ਇਸਦੇ ਡਿਜ਼ਾਈਨ ਦਾ ਵੱਡਾ ਹਿੱਸਾ ਉਹ ਨਮੂਨਾ ਬਣ ਗਿਆ ਜਿਸਦੀ ਖੁੱਲ੍ਹੇ ਫਾਰਮੈਟਾਂ ਨੇ ਪਾਲਣਾ ਕੀਤੀ।', 'ਹੇਠਾਂ, ਇਹ ਕੋਈ ਨਵੀਂ ਵਕਰ ਨਹੀਂ ਹੈ।', 'ਬੇਸ ਸਿਗਨਲ PQ ਐਪੀਸੋਡ ਵਾਲਾ ਉਹੀ ST 2084 PQ ਹੈ, ਇਸਦੇ ਸਭ ਤੋਂ ਪੂਰੇ ਰੂਪ ਵਿੱਚ, ਬਾਰਾਂ ਬਿੱਟਾਂ ਉੱਤੇ।', 'ਇਸਦੀ ਵਿਰਾਸਤ ਦੋ-ਪਰਤੀ ਹੈ: ਪਹਿਲੇ ਪ੍ਰੋਫਾਈਲਾਂ ਵਿੱਚ ਇੱਕ ਬੇਸ ਪਰਤ ਸੀ ਜੋ ਕੋਈ ਆਮ SDR ਡਿਸਪਲੇ ਦਿਖਾ ਸਕਦਾ ਸੀ, ਅਤੇ ਉੱਤੇ ਇੱਕ ਸੁਧਾਰ ਪਰਤ ਜੋ ਪੂਰੀ-ਗੁਣਵੱਤਾ ਵਾਲੀ ਤਸਵੀਰ ਨੂੰ ਮੁੜ ਬਣਾਉਂਦੀ ਸੀ — ਅਤੇ Ultra HD Blu-ray ਉੱਤੇ, ਉਹ ਬੇਸ ਪਰਤ HDR10 ਖੁਦ ਹੈ।', 'ਅੱਜ ਜ਼ਿਆਦਾਤਰ ਡਿਲਿਵਰੀ PQ ਦੀ ਇੱਕੋ ਪਰਤ ਹੈ — ਅਤੇ ਉਹ ਚੀਜ਼ ਜੋ ਇਸਨੂੰ ਸੱਚਮੁੱਚ Dolby Vision ਬਣਾਉਂਦੀ ਹੈ: ਮੈਟਾਡਾਟਾ, ਸ਼ਾਟ ਦਰ ਸ਼ਾਟ ਲਿਖਿਆ ਗਿਆ, ਜੋ ਤੁਹਾਡੇ ਡਿਸਪਲੇ ਨੂੰ ਦੱਸਦਾ ਹੈ ਕਿ ਮਾਸਟਰ ਤੁਹਾਡੇ ਵਰਗੀ ਸਕ੍ਰੀਨ ਉੱਤੇ ਕਿਵੇਂ ਬਚਣਾ ਸੀ।', 'ਵਕਰ ਖੁੱਲ੍ਹੀ ਹੈ।', 'ਇਰਾਦਾ ਹੀ ਉਤਪਾਦ ਹੈ।'], ['HDR10 ਦੇ ਸਥਿਰ ਮੈਟਾਡਾਟਾ ਨੂੰ ਯਾਦ ਕਰੋ: ਪੂਰੀ ਫਿਲਮ ਲਈ ਇੱਕੋ ਵਰਣਨ — ਮਾਸਟਰਿੰਗ ਡਿਸਪਲੇ ਦਾ ਰੰਗ ਵਾਲੀਅਮ, ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਪਿਕਸਲ, ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਔਸਤ ਫਰੇਮ।', 'ਨੰਬਰਾਂ ਦਾ ਇੱਕੋ ਸੈੱਟ, ਅਤੇ ਟੈਲੀਵਿਜ਼ਨ ਬਾਕੀ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਉਂਦਾ ਹੈ।', 'Dolby Vision ਅੰਦਾਜ਼ੇ ਨੂੰ ਹਦਾਇਤਾਂ ਨਾਲ ਬਦਲ ਦਿੰਦਾ ਹੈ।', 'ਇਹ ਇੱਕ ਵਿਸ਼ਲੇਸ਼ਣ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ: ਮਾਸਟਰਿੰਗ ਸਿਸਟਮ ਹਰ ਸੀਨ ਨੂੰ ਮਾਪਦਾ ਹੈ — ਇਸਦਾ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਪਿਕਸਲ, ਇਸਦੇ ਔਸਤ, ਇਸਦਾ ਰੰਗ ਵਾਲੀਅਮ।', 'ਗਰੇਡ ਵਿੱਚ, ਜਦੋਂ ਮਾਸਟਰ ਇੱਕ ਰੈਫਰੈਂਸ ਡਿਸਪਲੇ ਉੱਤੇ ਮੁਕੰਮਲ ਹੋ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਕਲਰਿਸਟ ਉਹਨਾਂ ਮਾਪਾਂ ਉੱਤੇ ਟ੍ਰਿਮ ਲਿਖਦਾ ਹੈ: ਮੈਟਾਡਾਟਾ, ਸੀਨ ਦਰ ਸੀਨ — ਸਭ ਤੋਂ ਪੂਰੇ ਰੂਪ ਵਿੱਚ, ਸ਼ਾਟ ਦਰ ਸ਼ਾਟ, ਇੱਥੋਂ ਤੱਕ ਕਿ ਫਰੇਮ ਦਰ ਫਰੇਮ — ਜੋ ਵਰਣਨ ਕਰਦਾ ਹੈ ਕਿ ਹਰ ਸੀਨ ਨੂੰ ਇੱਕ ਘੱਟ ਡਿਸਪਲੇ ਦੀ ਸਿਖਰ ਚਮਕ ਅਤੇ ਗੈਮਟ ਤੱਕ ਕਿਵੇਂ ਟੋਨ ਮੈਪ ਕੀਤਾ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ, ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਅਸਲ ਨਿਸ਼ਾਨਾ ਡਿਸਪਲੇਆਂ ਉੱਤੇ ਜਾਂਚਿਆ ਗਿਆ।', 'ਘਰ ਵਿੱਚ, ਤੁਹਾਡਾ ਸੈੱਟ ਉਸਦੀ ਡਿਸਪਲੇ ਸ਼੍ਰੇਣੀ ਲਈ ਲਿਖੇ ਟ੍ਰਿਮ ਪੜ੍ਹਦਾ ਹੈ, ਅਤੇ ਉਹਨਾਂ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ।', 'ਟੋਨ ਮੈਪਿੰਗ ਅਜੇ ਵੀ ਤੁਹਾਡੇ ਟੈਲੀਵਿਜ਼ਨ ਦੇ ਅੰਦਰ ਹੁੰਦੀ ਹੈ — ਪਰ ਇਹ ਕਲਰਿਸਟ ਦੇ ਨਕਸ਼ੇ ਦੀ ਪਾਲਣਾ ਕਰਦੀ ਹੈ, ਆਪਣਾ ਨਕਸ਼ਾ ਘੜਨ ਦੀ ਬਜਾਏ।', 'ਸਥਿਰ ਮੈਟਾਡਾਟਾ ਫਿਲਮ ਦਾ ਵਰਣਨ ਕਰਦਾ ਹੈ।', 'ਗਤੀਸ਼ੀਲ ਟ੍ਰਿਮ ਇਸਨੂੰ ਨਿਰਦੇਸ਼ਤ ਕਰਦੇ ਹਨ।'], ['Dolby Vision ਇੱਕੋ-ਇੱਕ ਗਤੀਸ਼ੀਲ-ਮੈਟਾਡਾਟਾ ਸਿਸਟਮ ਨਹੀਂ ਹੈ, ਅਤੇ ਇਮਾਨਦਾਰੀ ਇਸ ਪੈਰੇ ਦੀ ਮੰਗ ਕਰਦੀ ਹੈ।', 'HDR10+ — ਪਿਛਲੇ ਐਪੀਸੋਡ ਦਾ ਵਿਸ਼ਾ — ਉਸੇ PQ ਬੇਸ ਉੱਤੇ ਇਸੇ ਤਰ੍ਹਾਂ ਦਾ ਕੰਮ ਕਰਦਾ ਹੈ: ਗਤੀਸ਼ੀਲ ਮੈਟਾਡਾਟਾ, ਸੀਨ ਦਰ ਸੀਨ — ਪਰ ਜਿੱਥੇ Dolby ਦੇ ਟ੍ਰਿਮ ਕਲਰਿਸਟ ਵੱਲੋਂ ਲਿਖੇ ਜਾਂਦੇ ਹਨ, HDR10+ ਮੈਟਾਡਾਟਾ ਤਸਵੀਰ ਤੋਂ ਹੀ ਮਾਪਿਆ ਜਾਂਦਾ ਹੈ: ਸੀਨ ਅੰਕੜੇ ਅਤੇ ਟੋਨ-ਵਕਰ ਮਾਪਦੰਡ, ਮਾਸਟਰਿੰਗ ਵੇਲੇ ਤਿਆਰ ਕੀਤੇ ਗਏ।', 'ਫਰਕ ਵਿਚਾਰ ਵਿੱਚ ਨਹੀਂ ਹੈ।', 'ਇਹ ਮਾਲਕੀ ਵਿੱਚ ਹੈ।', 'HDR10+ ਇੱਕ ਖੁੱਲ੍ਹਾ, ਰਾਇਲਟੀ-ਮੁਕਤ ਮਿਆਰ ਹੈ, ਜੋ ਕਿਸੇ ਦੇ ਵੀ ਲਾਗੂ ਕਰਨ ਲਈ ਪ੍ਰਕਾਸ਼ਿਤ ਹੈ।', 'Dolby Vision Dolby ਦਾ ਹੈ।', 'ਉਸੇ ਮਾਸਟਰ ਨਾਲ ਖੁਆਏ ਗਏ, ਦੋਵੇਂ ਸਿਸਟਮ ਨੇੜਲੇ ਚਚੇਰੇ ਭਰਾ ਪੈਦਾ ਕਰਦੇ ਹਨ, ਅਜਨਬੀ ਨਹੀਂ।', 'ਜੋ ਵੱਖਰਾ ਹੈ ਉਹ ਇਹ ਹੈ ਕਿ ਪਾਈਪਲਾਈਨ ਨੂੰ ਕੌਣ ਨਿਯੰਤਰਿਤ ਕਰਦਾ ਹੈ, ਡਿਸਪਲੇਆਂ ਨੂੰ ਕੌਣ ਪ੍ਰਮਾਣਿਤ ਕਰਦਾ ਹੈ, ਅਤੇ ਪੈਸੇ ਕਿਸਨੂੰ ਮਿਲਦੇ ਹਨ।', 'ਮਾਰਕੀਟ ਵਿੱਚ, ਇਹ ਵੰਡ ਡੱਬੇ ਉੱਤੇ ਬੈਜਾਂ ਵਜੋਂ ਦਿਖਦੀ ਹੈ: ਕੁਝ ਟੈਲੀਵਿਜ਼ਨ ਇੱਕ ਸਿਸਟਮ ਲੈ ਕੇ ਆਉਂਦੇ ਹਨ, ਕੁਝ ਦੂਜਾ, ਕੁਝ ਕੁ ਦੋਵੇਂ — ਨਿਰਮਾਤਾ ਦਾ ਇੱਕ ਲਾਇਸੈਂਸਿੰਗ ਫੈਸਲਾ, ਸੈੱਟ ਦੀ ਕੋਈ ਤਕਨੀਕੀ ਸੀਮਾ ਨਹੀਂ।', 'ਇਹ ਲੜੀ ਇਸ ਵਿੱਚ ਕੋਈ ਪੱਖ ਨਹੀਂ ਲੈਂਦੀ — ਪਰ Dolby Vision ਉੱਤੇ ਇੱਕ ਐਪੀਸੋਡ ਜੋ ਵਿਰੋਧੀ ਨੂੰ ਛੱਡ ਦੇਵੇ, ਉਹ ਇਸ਼ਤਿਹਾਰਬਾਜ਼ੀ ਹੋਵੇਗੀ, ਵਿਆਖਿਆ ਨਹੀਂ।'], ['ਉਹ ਮਾਲਕੀ ਕੋਈ ਫੁੱਟਨੋਟ ਨਹੀਂ ਹੈ।', 'ਇਹ Dolby Vision ਦਾ ਅੱਧਾ ਹਿੱਸਾ ਹੈ: ਇੱਕ ਲਾਇਸੈਂਸਸ਼ੁਦਾ, ਪ੍ਰਮਾਣਿਤ ਈਕੋਸਿਸਟਮ, ਸਿਰੇ ਤੋਂ ਸਿਰੇ ਤੱਕ।', 'ਲਿਖਣ ਦੇ ਸਾਧਨ Dolby ਦੇ ਹਨ।', 'ਮਾਸਟਰਿੰਗ ਡਿਸਪਲੇ ਪ੍ਰਮਾਣਿਤ ਹਨ।', 'ਟੈਲੀਵਿਜ਼ਨ ਜਾਂ ਪਲੇਅਰ ਵਿੱਚ ਡੀਕੋਡਰ ਲਾਇਸੈਂਸਸ਼ੁਦਾ ਹੈ, ਅਤੇ ਡਿਸਪਲੇ ਖੁਦ Dolby ਦੇ ਨਿਸ਼ਾਨਿਆਂ ਅਨੁਸਾਰ ਟਿਊਨ ਅਤੇ ਪ੍ਰਮਾਣਿਤ ਹੈ।', 'ਚੇਨ ਵਿੱਚ ਕੁਝ ਵੀ ਘੜਿਆ ਹੋਇਆ ਨਹੀਂ ਹੈ — ਅਤੇ ਇਹ, ਇਮਾਨਦਾਰੀ ਨਾਲ, ਉਹ ਵਾਅਦਾ ਹੈ ਜੋ ਵੇਚਿਆ ਜਾ ਰਿਹਾ ਹੈ: ਉਹੀ ਟ੍ਰਿਮ, ਉਹੀ ਵਿਵਹਾਰ, ਹਰ ਪ੍ਰਮਾਣਿਤ ਸਕ੍ਰੀਨ ਉੱਤੇ।', 'ਇਸ ਲਈ ਇਹ ਚਾਪ ਉੱਥੇ ਬੰਦ ਹੁੰਦੀ ਹੈ ਜਿੱਥੋਂ ਸ਼ੁਰੂ ਹੋਈ ਸੀ।', 'PQ ਇੱਕ ਵਕਰ ਹੈ: ਇੱਕ ਮਿਆਰ, ਕਿਸੇ ਦੇ ਵੀ ਵਰਤਣ ਲਈ ਮੁਫ਼ਤ।', 'Dolby Vision ਉਹ ਵਕਰ ਹੈ, ਅਤੇ ਲਿਖਿਆ ਹੋਇਆ ਇਰਾਦਾ, ਅਤੇ ਇੱਕ ਉਦਯੋਗ ਜੋ ਇਸਨੂੰ ਬਰਕਰਾਰ ਪਹੁੰਚਾਉਣ ਲਈ ਸੰਗਠਿਤ ਹੈ।', 'ਇੱਕ ਉਤਪਾਦ, ਇੱਕ ਫੰਕਸ਼ਨ ਦੇ ਉੱਤੇ ਬਣਿਆ ਹੋਇਆ।']]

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
        with open(os.path.join(SUBS, f"ep19-dolby-vision.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "dolby-vision.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "PQ, plus intent",
              2: "Trims",
              3: "The open rival",
              4: "A product, not just a format"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Episode 19 — What is Dolby Vision? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 4, 2026) — native-speaker review recommended before publishing.",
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
