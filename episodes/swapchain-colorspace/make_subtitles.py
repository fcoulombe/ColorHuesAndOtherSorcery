#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 16 — What is
VK_EXT_swapchain_colorspace?, in 8 languages.

English sentences come from panels.DISPLAY. Translations below are
sentence-aligned 1:1 with the English (same sentences, same order, same
beat structure), keeping sRGB / scRGB / Vulkan / HDR10 / BT.709 /
BT.2020 as standard terms. Spanish is neutral tú (never voseo);
pt-BR and pt-PT are genuinely different tracks (você/gerúndio/tela vs
impessoal/estar a + infinitivo/ecrã). Timing: sentence windows come
from panels.sentence_windows() — ASR-anchored onsets from
timings.json (make_timings.py) when it exists, else word share over
the beat's SPEECH duration (segment minus TAIL_PAD). English chunks
start at their first word's measured onset; other languages share
their sentence's window by word count (character count for zh), since
the audio is the English take in every track. Beat offsets are
cumulative segment durations from the plain episode build.
The Studio SRT (subtitles/swapchain.en.studio.srt) is the English
track shifted by the intro card's duration, regenerated here so it
can never go stale against the embedded track.

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa
(machine-draft header) and subtitles/swapchain-colorspace.<lang>.srt
for all 8 languages (en included). Run AFTER build_umbrella.py
(segment durations are read from out/seg/).

Cue splitting is sentence-first (panels.split_sentences /
panels.cue_chunks — shared with the burned portrait .ass in
panels.py, so both caption forms carry identical cue texts): a cue
never crosses a sentence boundary, and a sentence too long for one
cue (~84 chars / 2 lines; 36 chars for zh) breaks only at a clause
boundary. Cue counts therefore differ per language; the 1:1
alignment that matters is at sentence level, asserted below.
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

FR = [["Les derniers épisodes ont démonté le HDR — PQ, HLG, Dolby Vision — et ont laissé une question en suspens.", "Votre pipeline se termine maintenant par des pixels encodés pour le HDR — comment l'écran sait-il que c'est bien ce qu'ils sont ?", 'Les pixels ne sont que des nombres.', 'Rien dans une valeur de huit bits ne dit sRGB, PQ ou lumière linéaire.', "Le sens doit voyager avec l'image — dans Vulkan, sous forme de déclaration.", 'En créant un swapchain, vous choisissez un format de surface : un format de pixel et, à côté, un espace de couleur.', 'Le format dit comment les bits sont stockés.', "L'espace de couleur dit ce que les valeurs signifient : quelles primaires, quel point blanc, quelle fonction de transfert le moteur de présentation suppose.", "Et remarquez ce qu'il ne fait pas : il ne convertit rien.", "L'encodage est le travail de l'application, dans ses shaders.", "La déclaration dit simplement à l'autre côté comment lire ce que vous avez écrit.", "Cela reflète l'histoire des textures : une texture sRGB déclare comment les valeurs entrantes sont décodées ; celle-ci déclare comment les valeurs sortantes seront lues."], ['Commencez par la valeur par défaut.', "Le Vulkan de base ne connaît qu'un seul espace de couleur : le sRGB non linéaire, le sRGB de toute la série.", "L'extension ouvre le menu.", 'Le Display P3 existe sous deux formes : non linéaire, avec sa propre courbe de transfert, et linéaire, les mêmes primaires larges à nu.', 'Le sRGB étendu est le cas intéressant.', 'Sa forme linéaire est le scRGB : primaires sRGB, virgule flottante, aucune courbe, des valeurs sous zéro et au-dessus de un — un espace de travail linéaire à large plage.', "Sa forme non linéaire conserve l'encodage scRGB sur la même plage.", 'Le BT.709 existe en paire, linéaire et non linéaire.', 'L\'entrée BT.2020 est linéaire seulement : le gamut large complet des épisodes HDR, sans courbe de transfert — un espace de travail, pas un encodage de livraison ; ses formes non linéaires sont des entrées séparées au menu — PQ et HLG, sous Rec. 2100.', "L'Adobe RGB a sa propre paire linéaire et non linéaire.", 'Et à la fin du menu, le pass-through : des valeurs utilisées exactement telles quelles.', "Aucune primaire, aucune courbe, aucune interprétation promise — celui-là se joue entre vous et l'écran, et le moteur de présentation n'y touche pas."], ['Deux valeurs existent uniquement pour signaler le HDR — les deux encodages que vous avez déjà rencontrés, avec des étiquettes de nom.', 'HDR10, ST 2084 signifie : primaires 2020, point blanc D65 et fonction de transfert PQ.', 'HDR10, HLG remplace la courbe par le hybrid log gamma, pour les mêmes primaires et le même point blanc.', 'Voici maintenant la partie qui compte.', "Choisir l'une de ces valeurs ne rend rien HDR.", 'Cela fait une promesse.', "Tout ce qui se trouve en amont du swapchain doit la tenir : rendre en linéaire, appliquer le mappage tonal vers l'encodage PQ ou HLG, mettre à l'échelle de la luminosité que cet encodage attend.", "La déclaration est la dernière étape d'un pipeline HDR, pas un interrupteur qui en crée un.", "Si la moitié en amont est fausse — déclarer du PQ sur des pixels qui n'ont jamais été encodés en PQ — l'écran décodera fidèlement la mauvaise image, exactement comme demandé."], ['Et vous ne pouvez pas simplement choisir.', "Avant même qu'un swapchain existe, vous demandez à la surface ce qu'elle prend en charge : une liste de paires, format plus espace de couleur.", 'Votre choix doit y figurer.', "Le même format peut apparaître plusieurs fois — le même format huit bits, une fois en sRGB, une fois en Display P3 — parce que le format n'est que du stockage.", 'La paire est le contrat.', "Le contenu de la liste dépend de tout le chemin d'affichage : le GPU, le pilote, le compositeur, le câble, le panneau.", "Un écran d'ordinateur portable peut ne rien offrir au-delà du sRGB ; branchez un téléviseur HDR et la paire PQ apparaît.", "La sortie en gamut large et en HDR est donc une négociation avec le chemin d'affichage, pas un réglage que l'on bascule.", "Un compagnon voyage séparément : les métadonnées de l'écran de mastering — luminosité de crête, gamut de mastering — voyagent dans leur propre extension, pas dans la valeur d'espace de couleur.", "L'espace de couleur dit ce que les pixels signifient.", 'Tout le reste dépend de vous.']]

ES = [['En los últimos episodios desarmamos el HDR — PQ, HLG, Dolby Vision — y quedó una pregunta en el aire.', 'Tu pipeline ahora termina con píxeles codificados para HDR — ¿cómo sabe la pantalla que eso es lo que son?', 'Los píxeles son solo números.', 'Nada en un valor de ocho bits dice sRGB, PQ o luz lineal.', 'El significado tiene que viajar con la imagen — en Vulkan, como una declaración.', 'Al crear un swapchain, eliges un formato de superficie: un formato de píxel y, junto a él, un espacio de color.', 'El formato dice cómo se guardan los bits.', 'El espacio de color dice qué significan los valores: qué primarios, qué punto blanco, qué función de transferencia supone el motor de presentación.', 'Y fíjate en lo que no hace: no convierte nada.', 'La codificación es trabajo de la aplicación, en sus shaders.', 'La declaración solo le dice al otro lado cómo leer lo que escribiste.', 'Refleja la historia de las texturas: una textura sRGB declara cómo se decodifican los valores que entran; esta declara cómo se leerán los valores que salen.'], ['Empieza con el valor por defecto.', 'El Vulkan base conoce exactamente un espacio de color: el sRGB no lineal, el sRGB de toda la serie.', 'La extensión abre el menú.', 'Display P3 viene en dos formas: no lineal, con su propia curva de transferencia, y lineal, los mismos primarios amplios al desnudo.', 'El sRGB extendido es el interesante.', 'Su forma lineal es scRGB: primarios sRGB, coma flotante, sin curva, valores por debajo de cero y por encima de uno — un espacio de trabajo lineal de rango amplio.', 'Su forma no lineal mantiene la codificación scRGB en el mismo rango.', 'BT.709 viene como un par, lineal y no lineal.', 'La entrada BT.2020 es solo lineal: la gama amplia completa de los episodios de HDR, sin curva de transferencia — un espacio de trabajo, no una codificación de entrega; sus formas no lineales son entradas separadas en el menú — PQ y HLG, bajo Rec. 2100.', 'Adobe RGB tiene su propio par lineal y no lineal.', 'Y al final del menú, pass-through: valores usados exactamente tal cual.', 'Sin primarios, sin curva, sin interpretación prometida — eso queda entre tú y la pantalla, y el motor de presentación no se mete.'], ['Dos valores existen solo para señalar HDR — las dos codificaciones que ya conociste, con etiquetas de nombre.', 'HDR10, ST 2084 significa: primarios 2020, punto blanco D65 y la función de transferencia PQ.', 'HDR10, HLG cambia la curva por la hybrid log gamma, para los mismos primarios y el mismo punto blanco.', 'Ahora viene la parte que importa.', 'Elegir uno de estos no hace que nada sea HDR.', 'Hace una promesa.', 'Todo lo que está antes del swapchain tiene que cumplirla: renderizar en lineal, mapear los tonos a la codificación PQ o HLG, escalar al brillo que esa codificación espera.', 'La declaración es el último paso de un pipeline HDR, no un interruptor que crea uno.', 'Si la mitad previa está mal — declarar PQ sobre píxeles que nunca se codificaron como PQ — la pantalla decodificará fielmente la imagen equivocada, exactamente como se le indicó.'], ['Y no puedes simplemente elegir.', 'Antes de que exista cualquier swapchain, le preguntas a la superficie qué admite: una lista de pares, formato más espacio de color.', 'Tu elección tiene que estar en ella.', 'El mismo formato puede aparecer varias veces — el mismo formato de ocho bits, una vez como sRGB, una vez como Display P3 — porque el formato es solo almacenamiento.', 'El par es el contrato.', 'Lo que contiene la lista depende de todo el camino de visualización: la GPU, el controlador, el compositor, el cable, el panel.', 'La pantalla de una laptop puede no ofrecer nada más allá de sRGB; conecta un televisor HDR y aparece el par PQ.', 'Así que la salida en gama amplia y HDR es una negociación con el camino de visualización, no un ajuste que activas.', 'Un compañero viaja por separado: los metadatos de la pantalla de masterización — brillo máximo, gama de masterización — viajan en su propia extensión, no en el valor del espacio de color.', 'El espacio de color dice qué significan los píxeles.', 'Todo lo demás depende de ti.']]

IT = [["Negli ultimi episodi abbiamo smontato l'HDR — PQ, HLG, il Dolby Vision — e una domanda è rimasta in sospeso.", "La tua pipeline ora finisce con pixel codificati per l'HDR — come fa il display a sapere che è quello che sono?", 'I pixel sono solo numeri.', 'Niente in un valore a otto bit dice sRGB, PQ o luce lineare.', "Il significato deve viaggiare con l'immagine — in Vulkan, come una dichiarazione.", 'Creando uno swapchain, scegli un formato di superficie: un formato di pixel e, accanto, uno spazio colore.', 'Il formato dice come sono memorizzati i bit.', 'Lo spazio colore dice cosa significano i valori: quali primari, quale punto di bianco, quale funzione di trasferimento presuppone il motore di presentazione.', 'E nota cosa non fa: non converte nulla.', "La codifica è compito dell'applicazione, nei suoi shader.", "La dichiarazione dice solo all'altro lato come leggere ciò che hai scritto.", 'Rispecchia la storia delle texture: una texture sRGB dichiara come vengono decodificati i valori in entrata; questa dichiara come saranno letti i valori in uscita.'], ['Parti dal valore predefinito.', "Il Vulkan di base conosce esattamente uno spazio colore: l'sRGB non lineare, l'sRGB di tutta la serie.", "L'estensione apre il menu.", 'Display P3 esiste in due forme: non lineare, con la sua curva di trasferimento, e lineare, gli stessi ampi primari a nudo.', "L'sRGB esteso è quello interessante.", 'La sua forma lineare è scRGB: primari sRGB, virgola mobile, nessuna curva, valori sotto zero e sopra uno — uno spazio di lavoro lineare ad ampia gamma.', 'La sua forma non lineare mantiene la codifica scRGB sullo stesso intervallo.', 'BT.709 esiste come coppia, lineare e non lineare.', "La voce BT.2020 è solo lineare: l'intero ampio gamut degli episodi HDR, senza curva di trasferimento — uno spazio di lavoro, non una codifica di consegna; le sue forme non lineari sono voci separate nel menu — PQ e HLG, sotto Rec. 2100.", 'Adobe RGB ha la sua coppia lineare e non lineare.', 'E alla fine del menu, il pass-through: valori usati esattamente così come sono.', 'Nessun primario, nessuna curva, nessuna interpretazione promessa — quello è tra te e il display, e il motore di presentazione non si intromette.'], ["Due valori esistono solo per segnalare l'HDR — le due codifiche che hai già incontrato, con le etichette del nome.", 'HDR10, ST 2084 significa: primari 2020, punto di bianco D65 e la funzione di trasferimento PQ.', 'HDR10, HLG sostituisce la curva con la hybrid log gamma, per gli stessi primari e lo stesso punto di bianco.', 'Ora la parte che conta.', 'Scegliere uno di questi non rende nulla HDR.', 'Fa una promessa.', 'Tutto ciò che sta a monte dello swapchain deve mantenerla: renderizzare in lineare, mappare i toni nella codifica PQ o HLG, scalare alla luminosità che quella codifica si aspetta.', "La dichiarazione è l'ultimo passo di una pipeline HDR, non un interruttore che ne crea una.", "Se sbagli la metà a monte — dichiarare PQ su pixel che non sono mai stati codificati come PQ — il display decodificherà fedelmente l'immagine sbagliata, esattamente come gli è stato detto."], ['E non puoi semplicemente scegliere.', 'Prima che esista qualsiasi swapchain, chiedi alla superficie cosa supporta: un elenco di coppie, formato più spazio colore.', 'La tua scelta deve esserci.', 'Lo stesso formato può comparire più volte — lo stesso formato a otto bit, una volta come sRGB, una volta come Display P3 — perché il formato è solo memorizzazione.', 'La coppia è il contratto.', "Ciò che l'elenco contiene dipende dall'intero percorso di visualizzazione: la GPU, il driver, il compositor, il cavo, il pannello.", "Lo schermo di un laptop può non offrire nulla oltre l'sRGB; collega un televisore HDR e la coppia PQ appare.", "Quindi l'uscita in ampio gamut e in HDR è una negoziazione con il percorso di visualizzazione, non un'impostazione da attivare.", 'Un compagno viaggia separatamente: i metadati del display di mastering — luminosità di picco, gamut di mastering — viaggiano nella loro estensione, non nel valore dello spazio colore.', 'Lo spazio colore dice cosa significano i pixel.', 'Tutto il resto dipende da te.']]

PT_BR = [['Nos últimos episódios, desmontamos o HDR — PQ, HLG, o Dolby Vision — e uma pergunta ficou no ar.', 'Seu pipeline agora termina com pixels codificados para HDR — como a tela sabe que é isso que eles são?', 'Pixels são apenas números.', 'Nada em um valor de oito bits diz sRGB, PQ ou luz linear.', 'O significado tem que viajar com a imagem — no Vulkan, como uma declaração.', 'Ao criar um swapchain, você escolhe um formato de superfície: um formato de pixel e, ao lado dele, um espaço de cor.', 'O formato diz como os bits são armazenados.', 'O espaço de cor diz o que os valores significam: quais primárias, qual ponto branco, qual função de transferência o mecanismo de apresentação pressupõe.', 'E repare no que ele não faz: ele não converte nada.', 'A codificação é trabalho do aplicativo, nos seus shaders.', 'A declaração apenas diz ao outro lado como ler o que você escreveu.', 'Isso espelha a história das texturas: uma textura sRGB declara como os valores de entrada são decodificados; esta declara como os valores de saída serão lidos.'], ['Comece pelo padrão.', 'O Vulkan básico conhece exatamente um espaço de cor: o sRGB não linear, o sRGB de toda a série.', 'A extensão abre o menu.', 'O Display P3 vem em duas formas: não linear, com sua própria curva de transferência, e linear, as mesmas primárias amplas, sem nada a mais.', 'O sRGB estendido é o interessante.', 'Sua forma linear é o scRGB: primárias sRGB, ponto flutuante, sem curva, valores abaixo de zero e acima de um — um espaço de trabalho linear de faixa ampla.', 'Sua forma não linear mantém a codificação scRGB na mesma faixa.', 'O BT.709 vem como um par, linear e não linear.', 'A entrada BT.2020 é apenas linear: a gama ampla completa dos episódios de HDR, sem curva de transferência — um espaço de trabalho, não uma codificação de entrega; suas formas não lineares são entradas separadas no menu — PQ e HLG, sob a Rec. 2100.', 'O Adobe RGB tem seu próprio par linear e não linear.', 'E no fim do menu, o pass-through: valores usados exatamente como estão.', 'Sem primárias, sem curva, sem interpretação prometida — esse fica entre você e a tela, e o mecanismo de apresentação não se mete.'], ['Dois valores existem apenas para sinalizar HDR — as duas codificações que você já conheceu, com crachás de nome.', 'HDR10, ST 2084 significa: primárias 2020, ponto branco D65 e a função de transferência PQ.', 'HDR10, HLG troca a curva pela hybrid log gamma, para as mesmas primárias e o mesmo ponto branco.', 'Agora, a parte que importa.', 'Escolher um deles não torna nada HDR.', 'Ele faz uma promessa.', 'Tudo o que está antes do swapchain tem que cumpri-la: renderizar em linear, mapear os tons para a codificação PQ ou HLG, escalar para o brilho que essa codificação espera.', 'A declaração é a última etapa de um pipeline HDR, não um interruptor que cria um.', 'Se a metade anterior estiver errada — declarar PQ sobre pixels que nunca foram codificados como PQ — a tela vai decodificar fielmente a imagem errada, exatamente como foi instruída.'], ['E você não pode simplesmente escolher.', 'Antes de existir qualquer swapchain, você pergunta à superfície o que ela suporta: uma lista de pares, formato mais espaço de cor.', 'Sua escolha tem que estar nela.', 'O mesmo formato pode aparecer várias vezes — o mesmo formato de oito bits, uma vez como sRGB, uma vez como Display P3 — porque o formato é apenas armazenamento.', 'O par é o contrato.', 'O que a lista contém depende de todo o caminho de exibição: a GPU, o driver, o compositor, o cabo, o painel.', 'A tela de um laptop pode não oferecer nada além de sRGB; conecte uma televisão HDR e o par PQ aparece.', 'Então, a saída em gama ampla e HDR é uma negociação com o caminho de exibição, não uma configuração que você ativa.', 'Um companheiro viaja separadamente: os metadados da tela de masterização — brilho de pico, gama de masterização — viajam em sua própria extensão, não no valor do espaço de cor.', 'O espaço de cor diz o que os pixels significam.', 'Todo o resto depende de você.']]

PT_PT = [['Nos últimos episódios, desmontámos o HDR — PQ, HLG, o Dolby Vision — e ficou uma pergunta no ar.', 'O seu pipeline termina agora com pixels codificados para HDR — como é que o ecrã sabe que é isso que eles são?', 'Os pixels são apenas números.', 'Nada num valor de oito bits diz sRGB, PQ ou luz linear.', 'O significado tem de viajar com a imagem — no Vulkan, como uma declaração.', 'Ao criar um swapchain, escolhe-se um formato de superfície: um formato de pixel e, ao lado, um espaço de cor.', 'O formato diz como os bits são guardados.', 'O espaço de cor diz o que os valores significam: quais as primárias, qual o ponto branco, qual a função de transferência que o motor de apresentação pressupõe.', 'E repare-se no que ele não faz: não converte nada.', 'A codificação é trabalho da aplicação, nos seus shaders.', 'A declaração diz apenas ao outro lado como ler o que foi escrito.', 'Isto espelha a história das texturas: uma textura sRGB declara como os valores de entrada são descodificados; esta declara como os valores de saída serão lidos.'], ['Comece-se pelo padrão.', 'O Vulkan base conhece exatamente um espaço de cor: o sRGB não linear, o sRGB de toda a série.', 'A extensão abre o menu.', 'O Display P3 existe em duas formas: não linear, com a sua própria curva de transferência, e linear, as mesmas primárias amplas a nu.', 'O sRGB estendido é o caso interessante.', 'A sua forma linear é o scRGB: primárias sRGB, vírgula flutuante, sem curva, valores abaixo de zero e acima de um — um espaço de trabalho linear de gama ampla.', 'A sua forma não linear mantém a codificação scRGB na mesma gama.', 'O BT.709 existe como um par, linear e não linear.', 'A entrada BT.2020 é apenas linear: a gama ampla completa dos episódios de HDR, sem curva de transferência — um espaço de trabalho, não uma codificação de entrega; as suas formas não lineares são entradas separadas no menu — PQ e HLG, sob a Rec. 2100.', 'O Adobe RGB tem o seu próprio par linear e não linear.', 'E no fim do menu, o pass-through: valores usados exatamente como estão.', 'Sem primárias, sem curva, sem interpretação prometida — esse fica entre si e o ecrã, e o motor de apresentação não se mete.'], ['Dois valores existem apenas para sinalizar HDR — as duas codificações já apresentadas, com etiquetas de nome.', 'HDR10, ST 2084 significa: primárias 2020, ponto branco D65 e a função de transferência PQ.', 'HDR10, HLG troca a curva pela hybrid log gamma, para as mesmas primárias e o mesmo ponto branco.', 'Agora, a parte que importa.', 'Escolher um deles não torna nada HDR.', 'Faz uma promessa.', 'Tudo o que está antes do swapchain tem de a cumprir: renderizar em linear, mapear os tons para a codificação PQ ou HLG, escalar para o brilho que essa codificação espera.', 'A declaração é o último passo de um pipeline HDR, não um interruptor que cria um.', 'Se a metade anterior estiver errada — declarar PQ sobre pixels que nunca foram codificados como PQ — o ecrã descodifica fielmente a imagem errada, exatamente como lhe foi dito.'], ['E não se pode simplesmente escolher.', 'Antes de existir qualquer swapchain, pergunta-se à superfície o que ela suporta: uma lista de pares, formato mais espaço de cor.', 'A escolha tem de constar dela.', 'O mesmo formato pode aparecer várias vezes — o mesmo formato de oito bits, uma vez como sRGB, uma vez como Display P3 — porque o formato é apenas armazenamento.', 'O par é o contrato.', 'O que a lista contém depende de todo o percurso de visualização: a GPU, o controlador, o compositor, o cabo, o painel.', 'O ecrã de um portátil pode não oferecer nada além de sRGB; ligue-se uma televisão HDR e o par PQ aparece.', 'Assim, a saída em gama ampla e HDR é uma negociação com o percurso de visualização, não uma definição que se ativa.', 'Um companheiro viaja separadamente: os metadados do ecrã de masterização — brilho de pico, gama de masterização — viajam na sua própria extensão, não no valor do espaço de cor.', 'O espaço de cor diz o que os pixels significam.', 'Todo o resto depende de si.']]

ZH = [['前几集我们拆解了 HDR——PQ、HLG、Dolby Vision——并留下了一个悬而未决的问题。', '你的管线现在以针对 HDR 编码的像素收尾——显示器怎么知道它们就是 HDR 呢?', '像素只是数字。', '一个八位值里的任何东西都不会说明它是 sRGB、PQ 还是线性光。', '含义必须随图像一起传递——在 Vulkan 中,以声明的形式。', '创建交换链时,你选择一个表面格式:一个像素格式,在它旁边还有一个色彩空间。', '格式说明比特如何存储。', '色彩空间说明这些值的含义:哪些原色、哪个白点、呈现引擎假定哪条传递函数。', '注意它不做什么:它什么都不转换。', '编码是应用程序的工作,在它的着色器里完成。', '声明只是告诉另一端如何读取你写下的内容。', '这与纹理的故事互为镜像:sRGB 纹理声明输入值如何解码;这个声明则说明输出值将如何被读取。'], ['从默认值开始。', '基础 Vulkan 只知道一个色彩空间:非线性 sRGB,也就是整个系列里的 sRGB。', '这个扩展打开了菜单。', 'Display P3 有两种形式:非线性,带有它自己的传递曲线;以及线性,同样宽广的原色,不加修饰。', '扩展 sRGB 是有趣的那个。', '它的线性形式是 scRGB:sRGB 原色、浮点、没有曲线、值可以低于零、也可以高于一——一个线性的宽范围工作空间。', '它的非线性形式在同一范围内保持 scRGB 编码。', 'BT.709 以一对形式出现,线性和非线性。', 'BT.2020 条目只有线性:HDR 那几集的完整宽色域,没有传递曲线——是一个工作空间,不是交付编码;它的非线性形式是菜单上独立的条目——PQ 和 HLG,属于 Rec. 2100。', 'Adobe RGB 有它自己的线性和非线性一对。', '在菜单的最后,是直通:值完全按原样使用。', '没有原色,没有曲线,不承诺任何解释——那个只关乎你和显示器,呈现引擎不会插手。'], ['有两个值纯粹是为了发出 HDR 信号——就是你已经见过的两种编码,戴着名牌。', 'HDR10,ST 2084 的意思是:2020 原色、D65 白点,以及 PQ 传递函数。', 'HDR10,HLG 则换入混合对数伽马曲线,原色和白点相同。', '现在是关键的部分。', '选择其中任何一个,都不会让任何东西变成 HDR。', '它作出的是一个承诺。', '交换链之前的一切都必须兑现它:在线性空间中渲染、色调映射到 PQ 或 HLG 编码、缩放到该编码所期望的亮度。', '声明是 HDR 管线的最后一步,不是创造 HDR 管线的开关。', '如果前半部分弄错了——在从未按 PQ 编码的像素上声明 PQ——显示器会忠实地解码出错误画面,完全照指示行事。'], ['而且你不能想选就选。', '在任何交换链存在之前,你要向表面询问它支持什么:一份由格式加色彩空间组成的配对列表。', '你的选择必须在列表上。', '同一格式可以出现多次——同一个八位格式,一次作为 sRGB,一次作为 Display P3——因为格式只是存储。', '配对就是契约。', '列表里有什么,取决于整个显示路径:GPU、驱动程序、合成器、线缆、面板。', '笔记本电脑的屏幕可能只提供到 sRGB;接上一台 HDR 电视,PQ 配对就出现了。', '所以宽色域和 HDR 输出是与显示路径的协商,不是你拨一下的设置。', '有一个同伴单独随行:母版显示元数据——峰值亮度、母版色域——在它自己的扩展中传递,不在色彩空间值里。', '色彩空间说明像素的含义。', '其余的一切都取决于你。']]

PA = [['ਪਿਛਲੇ ਐਪੀਸੋਡਾਂ ਨੇ HDR ਨੂੰ ਵੱਖ-ਵੱਖ ਕੀਤਾ — PQ, HLG, Dolby Vision — ਅਤੇ ਇੱਕ ਸਵਾਲ ਲਟਕਦਾ ਛੱਡ ਦਿੱਤਾ।', 'ਤੁਹਾਡੀ ਪਾਈਪਲਾਈਨ ਹੁਣ HDR ਲਈ ਏਨਕੋਡ ਕੀਤੇ ਪਿਕਸਲਾਂ ਨਾਲ ਖਤਮ ਹੁੰਦੀ ਹੈ — ਡਿਸਪਲੇ ਨੂੰ ਕਿਵੇਂ ਪਤਾ ਲੱਗੇ ਕਿ ਉਹ ਇਹੀ ਹਨ?', 'ਪਿਕਸਲ ਸਿਰਫ ਨੰਬਰ ਹਨ।', 'ਅੱਠ ਬਿੱਟ ਮੁੱਲ ਵਿੱਚ ਕੁਝ ਵੀ sRGB, PQ, ਜਾਂ ਲੀਨੀਅਰ ਰੋਸ਼ਨੀ ਨਹੀਂ ਕਹਿੰਦਾ।', 'ਅਰਥ ਨੂੰ ਤਸਵੀਰ ਦੇ ਨਾਲ ਯਾਤਰਾ ਕਰਨੀ ਪੈਂਦੀ ਹੈ — Vulkan ਵਿੱਚ, ਇੱਕ ਘੋਸ਼ਣਾ ਵਜੋਂ।', 'ਇੱਕ swapchain ਬਣਾਉਂਦੇ ਹੋਏ, ਤੁਸੀਂ ਇੱਕ ਸਤਹ ਫਾਰਮੈਟ ਚੁਣਦੇ ਹੋ: ਇੱਕ ਪਿਕਸਲ ਫਾਰਮੈਟ, ਅਤੇ ਇਸਦੇ ਨਾਲ, ਇੱਕ ਰੰਗ ਸਪੇਸ।', 'ਫਾਰਮੈਟ ਦੱਸਦਾ ਹੈ ਕਿ ਬਿੱਟ ਕਿਵੇਂ ਸਟੋਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।', 'ਰੰਗ ਸਪੇਸ ਦੱਸਦੀ ਹੈ ਕਿ ਮੁੱਲਾਂ ਦਾ ਕੀ ਅਰਥ ਹੈ: ਕਿਹੜੇ ਪ੍ਰਾਇਮਰੀ, ਕਿਹੜਾ ਚਿੱਟਾ ਬਿੰਦੂ, ਕਿਹੜਾ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ ਪੇਸ਼ਕਾਰੀ ਇੰਜਣ ਮੰਨਦਾ ਹੈ।', 'ਅਤੇ ਧਿਆਨ ਦਿਓ ਕਿ ਇਹ ਕੀ ਨਹੀਂ ਕਰਦਾ: ਇਹ ਕੁਝ ਵੀ ਨਹੀਂ ਬਦਲਦਾ।', 'ਏਨਕੋਡਿੰਗ ਐਪਲੀਕੇਸ਼ਨ ਦਾ ਕੰਮ ਹੈ, ਇਸਦੇ ਸ਼ੇਡਰਾਂ ਵਿੱਚ।', 'ਘੋਸ਼ਣਾ ਸਿਰਫ ਦੂਜੇ ਪਾਸੇ ਨੂੰ ਦੱਸਦੀ ਹੈ ਕਿ ਤੁਸੀਂ ਜੋ ਲਿਖਿਆ ਹੈ, ਉਸਨੂੰ ਕਿਵੇਂ ਪੜ੍ਹਨਾ ਹੈ।', 'ਇਹ ਟੈਕਸਚਰ ਕਹਾਣੀ ਦਾ ਸ਼ੀਸ਼ਾ ਹੈ: ਇੱਕ sRGB ਟੈਕਸਚਰ ਘੋਸ਼ਿਤ ਕਰਦਾ ਹੈ ਕਿ ਆਉਣ ਵਾਲੇ ਮੁੱਲ ਕਿਵੇਂ ਡੀਕੋਡ ਹੁੰਦੇ ਹਨ; ਇਹ ਘੋਸ਼ਿਤ ਕਰਦਾ ਹੈ ਕਿ ਜਾਣ ਵਾਲੇ ਮੁੱਲ ਕਿਵੇਂ ਪੜ੍ਹੇ ਜਾਣਗੇ।'], ['ਡਿਫੌਲਟ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ।', 'ਬੇਸ Vulkan ਬਿਲਕੁਲ ਇੱਕ ਰੰਗ ਸਪੇਸ ਜਾਣਦਾ ਹੈ: sRGB ਗੈਰ-ਲੀਨੀਅਰ, ਪੂਰੀ ਲੜੀ ਦਾ sRGB।', 'ਐਕਸਟੈਂਸ਼ਨ ਮੈਨੂ ਖੋਲ੍ਹਦੀ ਹੈ।', 'Display P3 ਦੋ ਰੂਪਾਂ ਵਿੱਚ ਆਉਂਦਾ ਹੈ: ਗੈਰ-ਲੀਨੀਅਰ, ਆਪਣੇ ਟ੍ਰਾਂਸਫਰ ਵਕਰ ਨਾਲ, ਅਤੇ ਲੀਨੀਅਰ, ਉਹੀ ਚੌੜੇ ਪ੍ਰਾਇਮਰੀ ਨੰਗੇ।', 'ਵਿਸਤ੍ਰਿਤ sRGB ਦਿਲਚਸਪ ਵਾਲਾ ਹੈ।', 'ਇਸਦਾ ਲੀਨੀਅਰ ਰੂਪ scRGB ਹੈ: sRGB ਪ੍ਰਾਇਮਰੀ, ਫਲੋਟਿੰਗ ਪੁਆਇੰਟ, ਕੋਈ ਵਕਰ ਨਹੀਂ, ਜ਼ੀਰੋ ਤੋਂ ਹੇਠਾਂ ਅਤੇ ਇੱਕ ਤੋਂ ਉੱਪਰ ਮੁੱਲ — ਇੱਕ ਲੀਨੀਅਰ ਚੌੜੀ ਰੇਂਜ ਵਾਲਾ ਕਾਰਜ ਸਪੇਸ।', 'ਇਸਦਾ ਗੈਰ-ਲੀਨੀਅਰ ਰੂਪ ਉਸੇ ਰੇਂਜ ਉੱਤੇ scRGB ਏਨਕੋਡਿੰਗ ਰੱਖਦਾ ਹੈ।', 'BT.709 ਇੱਕ ਜੋੜੇ ਵਜੋਂ ਆਉਂਦਾ ਹੈ, ਲੀਨੀਅਰ ਅਤੇ ਗੈਰ-ਲੀਨੀਅਰ।', 'BT.2020 ਐਂਟਰੀ ਸਿਰਫ ਲੀਨੀਅਰ ਹੈ: HDR ਐਪੀਸੋਡਾਂ ਦਾ ਪੂਰਾ ਚੌੜਾ ਗੈਮਟ, ਕੋਈ ਟ੍ਰਾਂਸਫਰ ਵਕਰ ਨਹੀਂ — ਇੱਕ ਕਾਰਜ ਸਪੇਸ, ਡਿਲਿਵਰੀ ਏਨਕੋਡਿੰਗ ਨਹੀਂ; ਇਸਦੇ ਗੈਰ-ਲੀਨੀਅਰ ਰੂਪ ਮੈਨੂ ਉੱਤੇ ਵੱਖਰੀਆਂ ਐਂਟਰੀਆਂ ਹਨ — PQ ਅਤੇ HLG, Rec. 2100 ਅਧੀਨ।', 'Adobe RGB ਨੂੰ ਆਪਣਾ ਲੀਨੀਅਰ ਅਤੇ ਗੈਰ-ਲੀਨੀਅਰ ਜੋੜਾ ਮਿਲਦਾ ਹੈ।', 'ਅਤੇ ਮੈਨੂ ਦੇ ਅੰਤ ਵਿੱਚ, ਪਾਸ ਥਰੂ: ਮੁੱਲ ਬਿਲਕੁਲ ਜਿਵੇਂ ਹਨ, ਵਰਤੇ ਜਾਂਦੇ ਹਨ।', 'ਕੋਈ ਪ੍ਰਾਇਮਰੀ ਨਹੀਂ, ਕੋਈ ਵਕਰ ਨਹੀਂ, ਕੋਈ ਵਿਆਖਿਆ ਦਾ ਵਾਅਦਾ ਨਹੀਂ — ਉਹ ਤੁਹਾਡੇ ਅਤੇ ਡਿਸਪਲੇ ਵਿਚਕਾਰ ਹੈ, ਅਤੇ ਪੇਸ਼ਕਾਰੀ ਇੰਜਣ ਹੱਥ ਨਹੀਂ ਪਾਉਂਦਾ।'], ['ਦੋ ਮੁੱਲ ਸਿਰਫ HDR ਦਾ ਸੰਕੇਤ ਦੇਣ ਲਈ ਹਨ — ਦੋ ਏਨਕੋਡਿੰਗਾਂ ਜੋ ਤੁਸੀਂ ਪਹਿਲਾਂ ਹੀ ਦੇਖ ਚੁੱਕੇ ਹੋ, ਨਾਮ ਟੈਗ ਪਹਿਨੇ ਹੋਏ।', 'HDR10, ST 2084 ਦਾ ਅਰਥ ਹੈ: 2020 ਪ੍ਰਾਇਮਰੀ, D65 ਚਿੱਟਾ ਬਿੰਦੂ, ਅਤੇ PQ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ।', 'HDR10, HLG ਉਸੇ ਪ੍ਰਾਇਮਰੀ ਅਤੇ ਚਿੱਟੇ ਬਿੰਦੂ ਲਈ ਹਾਈਬ੍ਰਿਡ ਲੌਗ ਗਾਮਾ ਵਕਰ ਲਿਆਉਂਦਾ ਹੈ।', 'ਹੁਣ ਉਹ ਹਿੱਸਾ ਜੋ ਮਹੱਤਵਪੂਰਨ ਹੈ।', 'ਇਹਨਾਂ ਵਿੱਚੋਂ ਇੱਕ ਚੁਣਨ ਨਾਲ ਕੁਝ ਵੀ HDR ਨਹੀਂ ਬਣਦਾ।', 'ਇਹ ਇੱਕ ਵਾਅਦਾ ਕਰਦਾ ਹੈ।', 'swapchain ਤੋਂ ਉੱਪਰਲੀ ਹਰ ਚੀਜ਼ ਨੂੰ ਇਸਨੂੰ ਨਿਭਾਉਣਾ ਪੈਂਦਾ ਹੈ: ਲੀਨੀਅਰ ਵਿੱਚ ਰੈਂਡਰ ਕਰੋ, PQ ਜਾਂ HLG ਏਨਕੋਡਿੰਗ ਵਿੱਚ ਟੋਨ ਮੈਪ ਕਰੋ, ਉਸ ਚਮਕ ਤੱਕ ਸਕੇਲ ਕਰੋ ਜਿਸਦੀ ਉਹ ਏਨਕੋਡਿੰਗ ਉਮੀਦ ਕਰਦੀ ਹੈ।', 'ਘੋਸ਼ਣਾ ਇੱਕ HDR ਪਾਈਪਲਾਈਨ ਦਾ ਆਖਰੀ ਕਦਮ ਹੈ, ਇਸਨੂੰ ਬਣਾਉਣ ਵਾਲਾ ਸਵਿੱਚ ਨਹੀਂ।', 'ਉੱਪਰਲਾ ਅੱਧ ਗਲਤ ਕਰੋ — ਉਹਨਾਂ ਪਿਕਸਲਾਂ ਉੱਤੇ PQ ਘੋਸ਼ਿਤ ਕਰੋ ਜੋ ਕਦੇ PQ ਵਜੋਂ ਏਨਕੋਡ ਨਹੀਂ ਹੋਏ — ਅਤੇ ਡਿਸਪਲੇ ਵਫਾਦਾਰੀ ਨਾਲ ਗਲਤ ਤਸਵੀਰ ਡੀਕੋਡ ਕਰੇਗਾ, ਬਿਲਕੁਲ ਜਿਵੇਂ ਕਿਹਾ ਗਿਆ ਸੀ।'], ['ਅਤੇ ਤੁਸੀਂ ਸਿਰਫ ਚੁਣ ਨਹੀਂ ਸਕਦੇ।', 'ਕੋਈ swapchain ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ, ਤੁਸੀਂ ਸਤਹ ਨੂੰ ਪੁੱਛਦੇ ਹੋ ਕਿ ਇਹ ਕੀ ਸਮਰਥਨ ਕਰਦੀ ਹੈ: ਜੋੜਿਆਂ ਦੀ ਇੱਕ ਸੂਚੀ, ਫਾਰਮੈਟ ਅਤੇ ਰੰਗ ਸਪੇਸ।', 'ਤੁਹਾਡੀ ਚੋਣ ਇਸ ਵਿੱਚ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।', 'ਉਹੀ ਫਾਰਮੈਟ ਕਈ ਵਾਰ ਆ ਸਕਦਾ ਹੈ — ਉਹੀ ਅੱਠ ਬਿੱਟ ਫਾਰਮੈਟ, ਇੱਕ ਵਾਰ sRGB ਵਜੋਂ, ਇੱਕ ਵਾਰ Display P3 ਵਜੋਂ — ਕਿਉਂਕਿ ਫਾਰਮੈਟ ਸਿਰਫ ਸਟੋਰੇਜ ਹੈ।', 'ਜੋੜਾ ਹੀ ਇਕਰਾਰਨਾਮਾ ਹੈ।', 'ਸੂਚੀ ਵਿੱਚ ਕੀ ਹੈ, ਇਹ ਪੂਰੇ ਡਿਸਪਲੇ ਮਾਰਗ ਉੱਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ: GPU, ਡਰਾਈਵਰ, ਕੰਪੋਜ਼ਿਟਰ, ਕੇਬਲ, ਪੈਨਲ।', 'ਲੈਪਟਾਪ ਸਕ੍ਰੀਨ sRGB ਤੋਂ ਅੱਗੇ ਕੁਝ ਨਹੀਂ ਦੇ ਸਕਦੀ; ਇੱਕ HDR ਟੈਲੀਵਿਜ਼ਨ ਲਗਾਓ ਅਤੇ PQ ਜੋੜਾ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ।', 'ਇਸ ਲਈ ਚੌੜਾ ਗੈਮਟ ਅਤੇ HDR ਆਉਟਪੁੱਟ ਡਿਸਪਲੇ ਮਾਰਗ ਨਾਲ ਇੱਕ ਸੌਦੇਬਾਜ਼ੀ ਹੈ, ਕੋਈ ਸੈਟਿੰਗ ਨਹੀਂ ਜਿਸਨੂੰ ਤੁਸੀਂ ਬਦਲ ਦਿਓ।', 'ਇੱਕ ਸਾਥੀ ਵੱਖਰੇ ਤੌਰ ਉੱਤੇ ਯਾਤਰਾ ਕਰਦਾ ਹੈ: ਮਾਸਟਰਿੰਗ ਡਿਸਪਲੇ ਮੈਟਾਡੇਟਾ — ਸਿਖਰ ਚਮਕ, ਮਾਸਟਰਿੰਗ ਗੈਮਟ — ਆਪਣੀ ਐਕਸਟੈਂਸ਼ਨ ਵਿੱਚ ਯਾਤਰਾ ਕਰਦਾ ਹੈ, ਰੰਗ ਸਪੇਸ ਮੁੱਲ ਵਿੱਚ ਨਹੀਂ।', 'ਰੰਗ ਸਪੇਸ ਦੱਸਦੀ ਹੈ ਕਿ ਪਿਕਸਲਾਂ ਦਾ ਕੀ ਅਰਥ ਹੈ।', 'ਬਾਕੀ ਸਭ ਤੁਹਾਡੇ ਉੱਤੇ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"swapchain-colorspace.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "swapchain.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "A label, not a conversion",
              2: "The menu of meanings",
              3: "The HDR signals",
              4: "The negotiation"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Episode 16 — What is VK_EXT_swapchain_colorspace? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 3, 2026) — native-speaker review recommended before publishing.",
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
