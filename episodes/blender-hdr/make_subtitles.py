"""Subtitles for the Blender HDR episode — What is HDR in Blender?

Created Dec 30, 2026, with the episode (Ep165 of the 172-episode
order). Eight languages: the English track plus sentence-aligned
translations in French, Spanish, Italian, Brazilian Portuguese,
European Portuguese, Chinese and Punjabi (one label per language,
Portuguese split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers). The European Portuguese table is written independently
(European constructions and vocabulary), not derived from the
Brazilian one.

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/blender-hdr.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/blender-hdr.en.studio.srt (English, pre-shifted by
the card, for YouTube Studio upload), and the translated script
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


# Blender HDR (Ep165) subtitle translations — sentence-aligned
# to the English beats (6/6/6/6). Machine drafts for owner review.
FR = [["L'épisode précédent s'est penché sur les vues de Blender pour les écrans ordinaires — AgX et Filmic, qui compriment une scène jusqu'à ce qu'un écran SDR peut montrer.", "Voici ce que cette compression cachait : le rendu en dessous n'a jamais été du SDR.", "Blender rend en virgule flottante linéaire par rapport à la scène, où un n'est pas un plafond mais un point de référence.", 'Le blanc diffus se situe près de un, une lampe peut se situer à dix, et un disque solaire peut atteindre mille — tout est stocké, tout est réel.', 'La vue SDR ne crée pas cette plage, et elle ne la détruit pas : elle comprime les données pour vos yeux seulement.', 'Les données au-dessus de cette ligne sont toujours là, exactement comme elles ont été rendues.'], ['Cette marge est une marge de travail, et Blender la dépense partout.', "Ajoutez deux rendus en virgule flottante, et les valeurs au-delà de un s'ajoutent : une lampe à six plus une lampe à sept donne treize, proprement.", "Écrêtez-les d'abord à un, et l'addition s'effondre — les deux lampes deviennent le même blanc plat, et le détail entre elles a disparu.", "La composition, l'éblouissement et l'exposition vivent de cette différence : travaillez en flottant, et la scène peut encore être rééclairée ; travaillez écrêté, et elle ne le peut plus.", "Pour voir où se situe la plage, Blender propose la vue False Color : une carte thermique de l'intensité de la scène, en bandes du noir et du bleu, en passant par le vert et le jaune, jusqu'au rouge et au blanc.", "Ce n'est pas un aspect à publier — c'est un instrument de mesure, la façon documentée du manuel de lire la vraie luminosité de la scène."], ["Pendant des années, cette plage n'avait nulle part où aller : chaque écran montrait encore la vue comprimée.", "Le Blender actuel — Blender 5 — change la dernière étape : son manuel répertorie désormais les dispositifs d'affichage HDR à côté des dispositifs familiers.", 'À côté de sRGB et de Display P3 se trouvent Rec.2100 PQ et Rec.2100 HLG, conçus pour les écrans à grande plage dynamique.', 'Choisissez-en un, et la vue est calculée pour un écran capable de dépenser cette marge.', "Les vues grandissent aussi : à côté d'AgX se trouvent des vues ACES — ACES 1.3 et ACES 2.0 — pour le travail qui se termine dans ce système.", "L'espace de travail s'élargit aussi : Linear Rec.2020 et ACEScg figurent parmi ses options."], ['Quand le rendu quitte Blender, la plage peut partir avec lui — dans le bon conteneur.', 'OpenEXR est ce conteneur : Blender le stocke toujours en linéaire par rapport à la scène, sans aucune vue intégrée, donc le fichier contient les nombres de la scène, au-delà de un inclus.', "Un PNG raconte l'histoire inverse : la vue appliquée à la sortie, la plage comprimée, terminé pour un seul écran ordinaire.", "Envoyez l'EXR plus loin, et la scène arrive intacte dans un outil d'étalonnage — DaVinci Resolve, la destination de cet appendice pour ce travail — prête pour une finition HDR sur un écran lumineux.", "Ce sont les mêmes données linéaires par rapport à la scène, transportées du moteur de rendu à l'étalonneur, sans jamais être comprimées.", "Ensuite, un outil qui doit faire tout cela soixante fois par seconde : Qu'est-ce que le SDR dans Unreal Engine ?"]]

ES = [['El episodio anterior se ocupó de las vistas de Blender para pantallas ordinarias — AgX y Filmic, comprimiendo una escena hasta lo que una pantalla SDR puede mostrar.', 'Esto es lo que esa compresión ocultaba: el render de debajo nunca fue SDR.', 'Blender renderiza en punto flotante lineal a la escena, donde uno no es un techo sino un punto de referencia.', 'El blanco difuso se sitúa cerca de uno, una lámpara puede situarse en diez, y un disco solar puede llegar a mil — todo almacenado, todo real.', 'La vista SDR no crea ese rango, y no lo destruye: comprime los datos solo para tus ojos.', 'Los datos por encima de esa línea siguen ahí, exactamente como fueron renderizados.'], ['Ese margen es espacio de trabajo, y Blender lo gasta en todas partes.', 'Suma dos renders en punto flotante, y los valores más allá de uno se suman: una lámpara en seis más una lámpara en siete da trece, limpiamente.', 'Recórtalos primero a uno, y la suma se derrumba — ambas lámparas se vuelven el mismo blanco plano, y el detalle entre ellas desaparece.', 'La composición, el resplandor y la exposición viven de esa diferencia: trabaja en flotante, y la escena todavía puede volver a iluminarse; trabaja recortado, y no puede.', 'Para ver dónde está el rango, Blender ofrece la vista False Color: un mapa de calor de la intensidad de la escena, en bandas desde el negro y el azul, pasando por el verde y el amarillo, hasta el rojo y el blanco.', 'No es un aspecto para publicar — es un medidor, la forma documentada en el manual de leer cuán brillante es realmente la escena.'], ['Durante años ese rango no tenía adónde ir: cada pantalla seguía mostrando la vista comprimida.', 'El Blender actual — Blender 5 — cambia el último paso: su manual ahora enumera dispositivos de visualización HDR junto a los familiares.', 'Junto a sRGB y Display P3 están Rec.2100 PQ y Rec.2100 HLG, creados para pantallas de alto rango dinámico.', 'Elige uno, y la vista se calcula para una pantalla que puede gastar ese margen.', 'Las vistas también crecen: junto a AgX hay vistas ACES — ACES 1.3 y ACES 2.0 — para el trabajo que termina dentro de ese sistema.', 'El espacio de trabajo también se amplía: Linear Rec.2020 y ACEScg están entre sus opciones.'], ['Cuando el render sale de Blender, el rango puede salir con él — en el contenedor adecuado.', 'OpenEXR es ese contenedor: Blender siempre lo almacena lineal a la escena, sin ninguna vista incorporada, así que el archivo guarda los números de la escena, más allá de uno incluido.', 'Un PNG cuenta la historia contraria: la vista aplicada a la salida, el rango comprimido, terminado para una sola pantalla ordinaria.', 'Envía el EXR en adelante, y la escena llega intacta a una herramienta de etalonaje — DaVinci Resolve, el destino de este apéndice para ese trabajo — lista para un acabado HDR en una pantalla brillante.', 'Son los mismos datos lineales a la escena, llevados del renderizador al etalonador, sin ser nunca comprimidos.', 'A continuación, una herramienta que tiene que hacer todo esto sesenta veces por segundo: ¿Qué es SDR en Unreal Engine?']]

IT = [["L'episodio precedente ha esaminato le viste di Blender per gli schermi ordinari — AgX e Filmic, che comprimono una scena fino a ciò che un display SDR può mostrare.", 'Ecco che cosa nascondeva quella compressione: il rendering sottostante non è mai stato SDR.', 'Blender renderizza in virgola mobile lineare rispetto alla scena, dove uno non è un soffitto ma un punto di riferimento.', 'Il bianco diffuso si trova vicino a uno, una lampada può trovarsi a dieci, e un disco solare può arrivare a mille — tutto memorizzato, tutto reale.', "La vista SDR non crea quell'intervallo, e non lo distrugge: comprime i dati solo per i tuoi occhi.", 'I dati sopra quella linea sono ancora lì, esattamente come sono stati renderizzati.'], ['Quel margine è spazio di lavoro, e Blender lo spende ovunque.', 'Somma due rendering in virgola mobile, e i valori oltre uno si sommano: una lampada a sei più una lampada a sette fa tredici, pulitamente.', 'Tagliali prima a uno, e la somma crolla — entrambe le lampade diventano lo stesso bianco piatto, e il dettaglio tra loro è sparito.', 'Composizione, bagliore ed esposizione vivono di quella differenza: lavora in virgola mobile, e la scena può ancora essere ri-illuminata; lavora tagliato, e non può.', "Per vedere dove si trova l'intervallo, Blender offre la vista False Color: una mappa termica dell'intensità della scena, a bande dal nero e blu, attraverso il verde e il giallo, fino al rosso e al bianco.", 'Non è un aspetto da pubblicare — è un misuratore, il modo documentato nel manuale per leggere quanto è davvero luminosa la scena.'], ["Per anni quell'intervallo non aveva dove andare: ogni schermo mostrava ancora la vista compressa.", "Il Blender attuale — Blender 5 — cambia l'ultimo passo: il suo manuale ora elenca i dispositivi di visualizzazione HDR accanto a quelli familiari.", 'Accanto a sRGB e Display P3 ci sono Rec.2100 PQ e Rec.2100 HLG, creati per gli schermi ad alta gamma dinamica.', 'Scegline uno, e la vista viene calcolata per uno schermo che può spendere quel margine.', 'Anche le viste crescono: accanto ad AgX ci sono le viste ACES — ACES 1.3 e ACES 2.0 — per il lavoro che si conclude dentro quel sistema.', 'Anche lo spazio di lavoro si allarga: Linear Rec.2020 e ACEScg sono tra le sue opzioni.'], ["Quando il rendering lascia Blender, l'intervallo può partire con lui — nel contenitore giusto.", 'OpenEXR è quel contenitore: Blender lo memorizza sempre lineare rispetto alla scena, senza nessuna vista incorporata, così il file contiene i numeri della scena, oltre uno incluso.', "Un PNG racconta la storia opposta: la vista applicata all'uscita, l'intervallo compresso, finito per un solo schermo ordinario.", "Invia l'EXR oltre, e la scena arriva intatta in uno strumento di correzione del colore — DaVinci Resolve, la destinazione di questa appendice per quel lavoro — pronta per una finitura HDR su uno schermo luminoso.", 'Sono gli stessi dati lineari rispetto alla scena, portati dal renderer al colorista, senza mai essere compressi.', "Poi, uno strumento che deve fare tutto questo sessanta volte al secondo: Che cos'è l'SDR in Unreal Engine?"]]

PT_BR = [['O episódio anterior examinou as visualizações do Blender para telas comuns — AgX e Filmic, comprimindo uma cena até o que uma tela SDR consegue mostrar.', 'Eis o que essa compressão escondia: a renderização por baixo nunca foi SDR.', 'O Blender renderiza em ponto flutuante linear à cena, onde um não é um teto, mas um ponto de referência.', 'O branco difuso fica perto de um, uma lâmpada pode ficar em dez, e um disco solar pode chegar a mil — tudo armazenado, tudo real.', 'A visualização SDR não cria essa faixa, e não a destrói: ela comprime os dados só para os seus olhos.', 'Os dados acima dessa linha continuam lá, exatamente como foram renderizados.'], ['Essa margem é espaço de trabalho, e o Blender a gasta em toda parte.', 'Some duas renderizações em ponto flutuante, e os valores além de um se somam: uma lâmpada em seis mais uma lâmpada em sete dá treze, limpidamente.', 'Recorte-as primeiro para um, e a soma desaba — as duas lâmpadas viram o mesmo branco chapado, e o detalhe entre elas some.', 'Composição, brilho intenso e exposição vivem dessa diferença: trabalhe em flutuante, e a cena ainda pode ser reiluminada; trabalhe recortado, e não pode.', 'Para ver onde a faixa se encontra, o Blender oferece a visualização False Color: um mapa de calor da intensidade da cena, em faixas do preto e do azul, passando pelo verde e pelo amarelo, até o vermelho e o branco.', 'Não é um visual para publicar — é um medidor, a maneira documentada no manual de ler quão brilhante a cena realmente é.'], ['Por anos, essa faixa não tinha para onde ir: toda tela ainda mostrava a visualização comprimida.', 'O Blender atual — Blender 5 — muda o último passo: seu manual agora lista dispositivos de exibição HDR ao lado dos familiares.', 'Ao lado de sRGB e Display P3 estão Rec.2100 PQ e Rec.2100 HLG, feitos para telas de alta faixa dinâmica.', 'Escolha um, e a visualização é calculada para uma tela que consegue gastar essa margem.', 'As visualizações também crescem: ao lado do AgX ficam visualizações ACES — ACES 1.3 e ACES 2.0 — para o trabalho que termina dentro desse sistema.', 'O espaço de trabalho também se amplia: Linear Rec.2020 e ACEScg estão entre as suas opções.'], ['Quando a renderização sai do Blender, a faixa pode sair com ela — no contêiner certo.', 'O OpenEXR é esse contêiner: o Blender sempre o armazena linear à cena, sem nenhuma visualização embutida, então o arquivo guarda os números da cena, além de um incluído.', 'Um PNG conta a história oposta: a visualização aplicada na saída, a faixa comprimida, terminado para uma única tela comum.', 'Envie o EXR adiante, e a cena chega intacta a uma ferramenta de gradação — DaVinci Resolve, o destino deste apêndice para esse trabalho — pronta para um acabamento HDR numa tela brilhante.', 'São os mesmos dados lineares à cena, levados do renderizador ao colorista, sem nunca serem comprimidos.', 'A seguir, uma ferramenta que precisa fazer tudo isso sessenta vezes por segundo: O que é SDR no Unreal Engine?']]

PT_PT = [['O episódio anterior examinou as vistas do Blender para ecrãs comuns — AgX e Filmic, a comprimir uma cena até àquilo que um ecrã SDR consegue mostrar.', 'Eis o que essa compressão escondia: a renderização por baixo nunca foi SDR.', 'O Blender renderiza em vírgula flutuante linear à cena, onde um não é um tecto, mas um ponto de referência.', 'O branco difuso fica perto de um, uma lâmpada pode ficar em dez, e um disco solar pode chegar a mil — tudo guardado, tudo real.', 'A vista SDR não cria essa gama, e não a destrói: comprime os dados apenas para os seus olhos.', 'Os dados acima dessa linha continuam lá, exactamente como foram renderizados.'], ['Essa margem é espaço de trabalho, e o Blender gasta-a em toda a parte.', 'Somem-se duas renderizações em vírgula flutuante, e os valores além de um somam-se: uma lâmpada em seis mais uma lâmpada em sete dá treze, limpamente.', 'Cortem-se primeiro para um, e a soma desaba — as duas lâmpadas tornam-se o mesmo branco plano, e o detalhe entre elas desaparece.', 'Composição, brilho e exposição vivem dessa diferença: trabalhe-se em flutuante, e a cena ainda pode ser reiluminada; trabalhe-se cortado, e não pode.', 'Para ver onde a gama se encontra, o Blender oferece a vista False Color: um mapa de calor da intensidade da cena, em bandas do preto e do azul, passando pelo verde e pelo amarelo, até ao vermelho e ao branco.', 'Não é um aspecto para publicar — é um medidor, a forma documentada no manual de ler quão brilhante a cena realmente é.'], ['Durante anos, essa gama não tinha para onde ir: cada ecrã mostrava ainda a vista comprimida.', 'O Blender actual — Blender 5 — muda o último passo: o seu manual lista agora dispositivos de visualização HDR ao lado dos familiares.', 'Ao lado de sRGB e Display P3 estão Rec.2100 PQ e Rec.2100 HLG, feitos para ecrãs de gama dinâmica elevada.', 'Escolha-se um, e a vista é calculada para um ecrã que consegue gastar essa margem.', 'As vistas também crescem: ao lado do AgX ficam vistas ACES — ACES 1.3 e ACES 2.0 — para o trabalho que termina dentro desse sistema.', 'O espaço de trabalho também se alarga: Linear Rec.2020 e ACEScg estão entre as suas opções.'], ['Quando a renderização sai do Blender, a gama pode sair com ela — no contentor certo.', 'O OpenEXR é esse contentor: o Blender guarda-o sempre linear à cena, sem nenhuma vista incorporada, pelo que o ficheiro guarda os números da cena, além de um incluído.', 'Um PNG conta a história oposta: a vista aplicada à saída, a gama comprimida, terminado para um único ecrã comum.', 'Envie-se o EXR em frente, e a cena chega intacta a uma ferramenta de correcção de cor — DaVinci Resolve, o destino deste apêndice para esse trabalho — pronta para um acabamento HDR num ecrã brilhante.', 'São os mesmos dados lineares à cena, levados do renderizador ao colorista, sem nunca serem comprimidos.', 'Segue-se uma ferramenta que tem de fazer tudo isto sessenta vezes por segundo: O que é SDR no Unreal Engine?']]

ZH = [['上一集讲的是 Blender 为普通屏幕准备的视图——AgX 和 Filmic，把场景压缩到 SDR 显示器能显示的范围。', '这就是那种压缩所隐藏的东西：底层的渲染从来都不是 SDR。', 'Blender 以场景线性浮点数渲染，其中一不是上限，而是一个参考点。', '漫反射白色位于一附近，一盏灯可以位于十，而太阳圆盘可以达到一千——全部被存储，全部真实存在。', 'SDR 视图不创造那个范围，也不销毁它：它只是为了你的眼睛而压缩数据。', '那条线以上的数据依然在那里，与渲染时完全一样。'], ['那份余量是工作空间，Blender 到处都在花它。', '把两个渲染以浮点数相加，超过一的值直接相加：一盏六的灯加一盏七的灯等于十三，干干净净。', '先把它们剪切到一，相加就会崩塌——两盏灯变成同一种平坦的白色，它们之间的细节消失了。', '合成、辉光和曝光都依赖那个区别：以浮点工作，场景还可以重新布光；以剪切后的数据工作，就不行了。', '要查看范围到底在哪里，Blender 提供 False Color 视图：一张场景强度的热力图，按从黑与蓝、经过绿与黄、直到红与白的色带绘制。', '它不是用来发布的画面——它是一把尺子，是手册记载的读取场景真实亮度的方法。'], ['多年来，那个范围无处可去：每个屏幕显示的仍然是压缩后的视图。', '当前的 Blender——Blender 5——改变了最后一步：它的手册现在把 HDR 显示设备与熟悉的设备并列列出。', '在 sRGB 和 Display P3 旁边，是为高动态范围屏幕而建的 Rec.2100 PQ 和 Rec.2100 HLG。', '选择其中一个，视图就会为一块真正能花掉那份余量的屏幕计算。', '视图也变多了：在 AgX 旁边有 ACES 视图——ACES 1.3 和 ACES 2.0——供在那个系统内完成的工作使用。', '工作空间也可以变宽：Linear Rec.2020 和 ACEScg 都在它的选项之中。'], ['当渲染离开 Blender 时，那个范围可以随它一起离开——装在正确的容器里。', 'OpenEXR 就是那个容器：Blender 始终以场景线性方式存储它，不烘焙任何视图，所以文件保存的是场景的数字，包括超过一的部分。', 'PNG 讲述的是相反的故事：视图在输出时被应用，范围被压缩，为一块普通屏幕完成。', '把 EXR 继续送出去，场景就会完好地到达一个调色工具——DaVinci Resolve，本附录为这项工作造访的目的地——准备好在一块明亮的屏幕上完成 HDR 制作。', '这是同一份场景线性数据，从渲染器送到调色师手中，从未被压缩。', '接下来，一个必须每秒做这一切六十次的工具：Unreal Engine 中的 SDR 是什么？']]

PA = [['ਪਿਛਲੇ ਐਪੀਸੋਡ ਨੇ ਆਮ ਸਕ੍ਰੀਨਾਂ ਲਈ Blender ਦੀਆਂ ਵਿਊਜ਼ ਨੂੰ ਵੇਖਿਆ — AgX ਅਤੇ Filmic, ਇੱਕ ਸੀਨ ਨੂੰ ਉਸ ਹੱਦ ਤੱਕ ਨਿਚੋੜਦੀਆਂ ਜੋ ਇੱਕ SDR ਡਿਸਪਲੇ ਦਿਖਾ ਸਕਦਾ ਹੈ।', 'ਇਹੀ ਉਹ ਹੈ ਜੋ ਉਹ ਨਿਚੋੜ ਲੁਕਾ ਰਿਹਾ ਸੀ: ਹੇਠਲਾ ਰੈਂਡਰ ਕਦੇ ਵੀ SDR ਨਹੀਂ ਸੀ।', 'Blender ਸੀਨ-ਲੀਨੀਅਰ ਫਲੋਟਿੰਗ ਪੁਆਇੰਟ ਵਿੱਚ ਰੈਂਡਰ ਕਰਦਾ ਹੈ, ਜਿੱਥੇ ਇੱਕ ਛੱਤ ਨਹੀਂ, ਇੱਕ ਹਵਾਲਾ ਬਿੰਦੂ ਹੈ।', "ਡਿਫਿਊਜ਼ ਚਿੱਟਾ ਇੱਕ ਦੇ ਨੇੜੇ ਬੈਠਦਾ ਹੈ, ਇੱਕ ਲੈਂਪ ਦਸ 'ਤੇ ਬੈਠ ਸਕਦਾ ਹੈ, ਅਤੇ ਸੂਰਜ ਦੀ ਡਿਸਕ ਹਜ਼ਾਰ ਤੱਕ ਪਹੁੰਚ ਸਕਦੀ ਹੈ — ਸਭ ਸਟੋਰ ਕੀਤਾ, ਸਭ ਅਸਲੀ।", 'SDR ਵਿਊ ਉਹ ਰੇਂਜ ਨਹੀਂ ਬਣਾਉਂਦੀ, ਅਤੇ ਨਾ ਹੀ ਉਸ ਨੂੰ ਨਸ਼ਟ ਕਰਦੀ ਹੈ: ਇਹ ਡੇਟਾ ਨੂੰ ਸਿਰਫ਼ ਤੁਹਾਡੀਆਂ ਅੱਖਾਂ ਲਈ ਨਿਚੋੜਦੀ ਹੈ।', 'ਉਸ ਲਾਈਨ ਤੋਂ ਉੱਪਰਲਾ ਡੇਟਾ ਅਜੇ ਵੀ ਉੱਥੇ ਹੈ, ਬਿਲਕੁਲ ਜਿਵੇਂ ਰੈਂਡਰ ਕੀਤਾ ਗਿਆ ਸੀ।'], ['ਉਹ ਖਾਲੀ ਥਾਂ ਕੰਮ ਦੀ ਥਾਂ ਹੈ, ਅਤੇ Blender ਇਸ ਨੂੰ ਹਰ ਥਾਂ ਖਰਚਦਾ ਹੈ।', "ਦੋ ਰੈਂਡਰਾਂ ਨੂੰ ਫਲੋਟਿੰਗ ਪੁਆਇੰਟ ਵਿੱਚ ਜੋੜੋ, ਅਤੇ ਇੱਕ ਤੋਂ ਪਾਰ ਦੇ ਮੁੱਲ ਜੁੜ ਜਾਂਦੇ ਹਨ: ਛੇ 'ਤੇ ਇੱਕ ਲੈਂਪ ਅਤੇ ਸੱਤ 'ਤੇ ਇੱਕ ਲੈਂਪ ਤੇਰਾਂ ਬਣਦਾ ਹੈ, ਸਾਫ਼-ਸਾਫ਼।", "ਪਹਿਲਾਂ ਉਹਨਾਂ ਨੂੰ ਇੱਕ 'ਤੇ ਕੱਟੋ, ਅਤੇ ਜੋੜ ਢਹਿ ਜਾਂਦਾ ਹੈ — ਦੋਵੇਂ ਲੈਂਪ ਇੱਕੋ ਜਿਹਾ ਚਪਟਾ ਚਿੱਟਾ ਬਣ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਉਹਨਾਂ ਵਿਚਕਾਰਲਾ ਵੇਰਵਾ ਖਤਮ ਹੋ ਜਾਂਦਾ ਹੈ।", "ਕੰਪੋਜ਼ਿਟਿੰਗ, ਚਮਕ ਅਤੇ ਐਕਸਪੋਜ਼ਰ ਉਸ ਫਰਕ 'ਤੇ ਜੀਉਂਦੇ ਹਨ: ਫਲੋਟ ਵਿੱਚ ਕੰਮ ਕਰੋ, ਅਤੇ ਸੀਨ ਨੂੰ ਅਜੇ ਵੀ ਮੁੜ-ਰੌਸ਼ਨ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ; ਕੱਟ ਕੇ ਕੰਮ ਕਰੋ, ਅਤੇ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ।", 'ਰੇਂਜ ਕਿੱਥੇ ਬੈਠਦੀ ਹੈ ਇਹ ਵੇਖਣ ਲਈ, Blender False Color ਵਿਊ ਦਿੰਦਾ ਹੈ: ਸੀਨ ਦੀ ਤੀਬਰਤਾ ਦਾ ਇੱਕ ਹੀਟ ਮੈਪ, ਕਾਲੇ ਅਤੇ ਨੀਲੇ ਤੋਂ, ਹਰੇ ਅਤੇ ਪੀਲੇ ਵਿੱਚੋਂ ਲੰਘ ਕੇ, ਲਾਲ ਅਤੇ ਚਿੱਟੇ ਤੱਕ ਬੈਂਡਾਂ ਵਿੱਚ।', 'ਇਹ ਪ੍ਰਕਾਸ਼ਿਤ ਕਰਨ ਵਾਲਾ ਰੂਪ ਨਹੀਂ — ਇਹ ਇੱਕ ਮੀਟਰ ਹੈ, ਮੈਨੂਅਲ ਦਾ ਦਸਤਾਵੇਜ਼ੀ ਤਰੀਕਾ ਕਿ ਸੀਨ ਸੱਚਮੁੱਚ ਕਿੰਨਾ ਚਮਕਦਾਰ ਹੈ।'], ['ਸਾਲਾਂ ਤੱਕ ਉਸ ਰੇਂਜ ਕੋਲ ਜਾਣ ਲਈ ਕੋਈ ਥਾਂ ਨਹੀਂ ਸੀ: ਹਰ ਸਕ੍ਰੀਨ ਅਜੇ ਵੀ ਨਿਚੋੜੀ ਹੋਈ ਵਿਊ ਦਿਖਾਉਂਦੀ ਸੀ।', 'ਮੌਜੂਦਾ Blender — Blender 5 — ਆਖਰੀ ਕਦਮ ਬਦਲਦਾ ਹੈ: ਇਸ ਦਾ ਮੈਨੂਅਲ ਹੁਣ HDR ਡਿਸਪਲੇ ਡਿਵਾਈਸਾਂ ਨੂੰ ਜਾਣੀਆਂ-ਪਛਾਣੀਆਂ ਦੇ ਨਾਲ ਸੂਚੀਬੱਧ ਕਰਦਾ ਹੈ।', 'sRGB ਅਤੇ Display P3 ਦੇ ਨਾਲ Rec.2100 PQ ਅਤੇ Rec.2100 HLG ਬੈਠਦੇ ਹਨ, ਉੱਚ ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਸਕ੍ਰੀਨਾਂ ਲਈ ਬਣਾਏ ਗਏ।', 'ਇੱਕ ਚੁਣੋ, ਅਤੇ ਵਿਊ ਉਸ ਸਕ੍ਰੀਨ ਲਈ ਗਿਣੀ ਜਾਂਦੀ ਹੈ ਜੋ ਉਹ ਖਾਲੀ ਥਾਂ ਸੱਚਮੁੱਚ ਖਰਚ ਸਕਦੀ ਹੈ।', 'ਵਿਊਜ਼ ਵੀ ਵਧਦੀਆਂ ਹਨ: AgX ਦੇ ਨਾਲ ACES ਵਿਊਜ਼ ਬੈਠਦੀਆਂ ਹਨ — ACES 1.3 ਅਤੇ ACES 2.0 — ਉਸ ਸਿਸਟਮ ਦੇ ਅੰਦਰ ਖਤਮ ਹੋਣ ਵਾਲੇ ਕੰਮ ਲਈ।', 'ਵਰਕਿੰਗ ਸਪੇਸ ਵੀ ਚੌੜੀ ਹੋ ਸਕਦੀ ਹੈ: Linear Rec.2020 ਅਤੇ ACEScg ਇਸ ਦੀਆਂ ਚੋਣਾਂ ਵਿੱਚੋਂ ਹਨ।'], ['ਜਦੋਂ ਰੈਂਡਰ Blender ਨੂੰ ਛੱਡਦਾ ਹੈ, ਰੇਂਜ ਉਸ ਦੇ ਨਾਲ ਜਾ ਸਕਦੀ ਹੈ — ਸਹੀ ਕੰਟੇਨਰ ਵਿੱਚ।', 'OpenEXR ਉਹੀ ਕੰਟੇਨਰ ਹੈ: Blender ਇਸ ਨੂੰ ਹਮੇਸ਼ਾ ਸੀਨ-ਲੀਨੀਅਰ ਸਟੋਰ ਕਰਦਾ ਹੈ, ਕੋਈ ਵਿਊ ਬੇਕ ਨਹੀਂ ਕੀਤੀ, ਇਸ ਲਈ ਫਾਈਲ ਸੀਨ ਦੇ ਨੰਬਰ ਰੱਖਦੀ ਹੈ, ਇੱਕ ਤੋਂ ਪਾਰ ਵਾਲੇ ਸਮੇਤ।', 'ਇੱਕ PNG ਇਸ ਦੇ ਉਲਟ ਕਹਾਣੀ ਦੱਸਦਾ ਹੈ: ਬਾਹਰ ਜਾਂਦੇ ਸਮੇਂ ਵਿਊ ਲਾਗੂ, ਰੇਂਜ ਨਿਚੋੜੀ ਹੋਈ, ਇੱਕ ਆਮ ਸਕ੍ਰੀਨ ਲਈ ਮੁਕੰਮਲ।', "EXR ਨੂੰ ਅੱਗੇ ਭੇਜੋ, ਅਤੇ ਸੀਨ ਇੱਕ ਗ੍ਰੇਡਿੰਗ ਟੂਲ ਵਿੱਚ ਅਟੁੱਟ ਪਹੁੰਚਦਾ ਹੈ — DaVinci Resolve, ਇਸ ਅੰਤਿਕਾ ਦਾ ਉਸ ਕੰਮ ਲਈ ਟਿਕਾਣਾ — ਇੱਕ ਚਮਕਦਾਰ ਸਕ੍ਰੀਨ 'ਤੇ HDR ਫਿਨਿਸ਼ ਲਈ ਤਿਆਰ।", 'ਇਹੀ ਸੀਨ-ਲੀਨੀਅਰ ਡੇਟਾ ਹੈ, ਰੈਂਡਰਰ ਤੋਂ ਗ੍ਰੇਡਰ ਤੱਕ ਲਿਜਾਇਆ ਗਿਆ, ਕਦੇ ਨਿਚੋੜਿਆ ਨਹੀਂ ਗਿਆ।', 'ਅੱਗੇ, ਇੱਕ ਟੂਲ ਜਿਸ ਨੂੰ ਇਹ ਸਭ ਹਰ ਸਕਿੰਟ ਵਿੱਚ ਸੱਠ ਵਾਰ ਕਰਨਾ ਪੈਂਦਾ ਹੈ: Unreal Engine ਵਿੱਚ SDR ਕੀ ਹੈ?']]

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
        with open(os.path.join(SUBS, f"blender-hdr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "blender-hdr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Render Was Always HDR', 2: 'Headroom You Can Spend', 3: 'New Displays, New Views', 4: 'Out the Door in EXR'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is HDR in Blender? ({NAMES[lang]})",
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
