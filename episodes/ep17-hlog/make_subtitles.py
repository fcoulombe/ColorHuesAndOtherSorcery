#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 18 — What is HLOG?, in 8 languages.

English sentences come from panels.DISPLAY. Translations below are
sentence-aligned 1:1 with the English (same sentences, same order, same beat
structure), keeping HLG / PQ / BT.2100 / BT.2020 / BBC / NHK / OOTF as standard terms. Timing: sentence windows come from panels.sentence_windows() —
ASR-anchored onsets from timings.json (make_timings.py) when it exists,
else word share over the beat's SPEECH duration (segment minus
TAIL_PAD). English chunks start at their first word's measured onset;
other languages share their sentence's window by word count (character
count for zh), since the audio is the English take in every track. Beat
offsets are cumulative segment durations from the plain episode build.
The Studio SRT (subtitles/hlog.en.studio.srt) is the English
track shifted by the intro card's duration, regenerated here so it can
never go stale against the embedded track.

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa (machine-draft
header) and subtitles/ep17-hlog.<lang>.srt for all 8 languages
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

FR = [["L'épisode précédent a démonté PQ, l'une des deux fonctions de transfert que normalise BT.2100.", "Voici l'autre.", "HLG — Hybrid Log-Gamma — a été développé conjointement par la BBC et la NHK, et il a été façonné par un problème que PQ n'a jamais eu à résoudre : la diffusion en direct.", 'Un diffuseur envoie un seul signal, une seule fois, vers tous les écrans du pays.', "Il n'y a aucune session de mastering où le programme est étalonné plan par plan.", "Il se peut qu'aucune métadonnée ne mérite confiance.", 'Et la majeure partie du public regarde encore sur des téléviseurs SDR ordinaires.', 'Quel que soit le signal HDR, il doit survivre à tout cela.', "HLG est ce que l'on obtient lorsque ce sont là les contraintes.", "C'est la réponse de la diffusion à la même question à laquelle PQ répond pour le contenu masterisé.", "Comme PQ, il associe les primaires BT.2020 à une profondeur de dix bits — l'emballage autour de la courbe est à peu près le même.", 'Seule la philosophie de la courbe diffère.'], ['Le nom est la recette.', 'Hybride : deux courbes en une.', 'La moitié inférieure du signal suit la courbe gamma familière — la même forme que le SDR a toujours utilisée, la forme que tout écran ordinaire parle déjà.', 'Puis, à un coude situé à peu près à mi-hauteur du signal, la courbe passe la main à un logarithme.', "La moitié lumineuse est en log : chaque doublement de la lumière prend le même pas de signal, de sorte qu'une grande plage de hautes lumières se comprime dans la moitié supérieure de l'espace de code sans s'écraser.", 'Le gamma là où vit le SDR.', 'Le log là où se trouve la réserve HDR.', "Et parce que la moitié sombre suit le même type de courbe gamma que les caméras SDR ont toujours utilisé, un écran SDR qui comprend le conteneur Rec. 2020 peut quand même afficher une image regardable : il lit le signal comme une image ordinaire, les hautes lumières étant compressées par le segment log au lieu d'être écrêtées."], ['HLG est référencé à la scène, et relatif — comme le gamma, et contrairement à PQ.', "Une valeur de code en HLG n'est pas un nombre de nits.", "C'est une position dans la plage propre de la scène, produite par rapport à une référence nominale, et l'écran l'étire jusqu'au pic que cet écran possède réellement.", "L'écran fait lui-même la dernière étape, à travers la fonction de transfert opto-optique — l'OOTF — dont le gamma système croît avec la luminosité de pic de l'écran, de sorte qu'un écran plus lumineux rend le même signal avec davantage de contraste.", "Et il n'y a aucune métadonnée.", 'Ni par scène, ni statique — aucune.', 'Une seule production, tous les récepteurs, aucune négociation.', "Les formats PQ s'appuient sur les métadonnées pour négocier avec l'écran.", "HLG ne le peut pas : un signal en direct doit se suffire entièrement à lui-même, donc le format ne transporte rien d'autre que l'image."], ['Les deux fonctions de transfert de BT.2100 ne sont donc pas rivales.', 'Ce sont des réponses à deux problèmes de diffusion différents.', "PQ est absolu et référencé à l'écran, conçu pour le contenu masterisé — films et streaming — où un étalonneur fixe l'échelle et où les métadonnées peuvent voyager avec le contenu pour la décrire.", "HLG est relatif et référencé à la scène, conçu pour la diffusion en direct, où un seul signal doit être ses propres instructions et arriver quand même de façon acceptable sur tous les écrans qu'il rencontre.", 'Le compromis est réel, et il vaut la peine de le dire clairement.', "Le spectateur SDR d'une diffusion HLG voit une image correcte — pas l'image qu'un étalonnage SDR dédié lui aurait donnée.", "Et le spectateur HDR fait davantage confiance aux choix de l'écran que PQ ne le lui demande jamais.", "Aucune des deux courbes n'est la meilleure.", "Chacune est la forme juste pour le tuyau qu'elle doit emprunter."]]

ES = [['El episodio anterior desarmó PQ, una de las dos funciones de transferencia que estandariza BT.2100.', 'Esta es la otra.', 'HLG — Hybrid Log-Gamma — fue desarrollado conjuntamente por la BBC y la NHK, y fue moldeado por un problema que PQ nunca tuvo que resolver: la transmisión en vivo.', 'Una emisora envía una sola señal, una sola vez, a todas las pantallas del país.', 'No hay ninguna sesión de masterización en la que el programa se corrija plano a plano.', 'Puede que no haya metadatos en los que valga la pena confiar.', 'Y la mayor parte del público sigue viendo en televisores SDR comunes.', 'Sea cual sea la señal HDR, tiene que sobrevivir a todo eso.', 'HLG es lo que obtienes cuando esas son las restricciones.', 'Es la respuesta de la transmisión a la misma pregunta que PQ responde para el contenido masterizado.', 'Como PQ, combina los primarios BT.2020 con una profundidad de diez bits: el paquete alrededor de la curva es casi el mismo.', 'Solo difiere la filosofía de la curva.'], ['El nombre es la receta.', 'Híbrido: dos curvas en una.', 'La mitad inferior de la señal sigue la familiar curva gamma: la misma forma que el SDR ha usado siempre, la forma que toda pantalla común ya habla.', 'Luego, en un codo situado aproximadamente a mitad de la señal, la curva le pasa el relevo a un logaritmo.', 'La mitad brillante es logarítmica: cada duplicación de la luz ocupa el mismo paso de señal, de modo que un amplio rango de luces altas se comprime en la mitad superior del espacio de código sin aplastarse.', 'Gamma donde vive el SDR.', 'Logaritmo donde está el margen HDR.', 'Y como la mitad oscura sigue el mismo tipo de curva gamma que las cámaras SDR han usado siempre, una pantalla SDR que entiende el contenedor Rec. 2020 aún puede mostrar una imagen aceptable: lee la señal como una imagen común, con las luces altas comprimidas por el segmento logarítmico en lugar de recortadas.'], ['HLG está referido a la escena, y es relativo: como la gamma, y a diferencia de PQ.', 'Un valor de código en HLG no es un número de nits.', 'Es una posición dentro del propio rango de la escena, producida frente a una referencia nominal, y la pantalla lo estira hasta el pico que esa pantalla realmente tiene.', 'La pantalla da el último paso por sí misma, a través de la función de transferencia opto-óptica — la OOTF —, cuya gamma del sistema crece con el brillo pico de la pantalla, de modo que una pantalla más brillante muestra la misma señal con más contraste.', 'Y no hay metadatos.', 'Ni por escena, ni estáticos: ninguno.', 'Una sola producción, todos los receptores, ninguna negociación.', 'Los formatos PQ se apoyan en los metadatos para negociar con la pantalla.', 'HLG no puede: una señal en vivo tiene que sostenerse por sí sola por completo, así que el formato no lleva nada más que la imagen.'], ['Así que las dos funciones de transferencia de BT.2100 no son rivales.', 'Son respuestas a dos problemas de entrega diferentes.', 'PQ es absoluto y referido a la pantalla, pensado para el contenido masterizado — películas y streaming —, donde un colorista fija la escala y los metadatos pueden viajar con el contenido para describirla.', 'HLG es relativo y referido a la escena, pensado para la transmisión en vivo, donde una sola señal tiene que ser sus propias instrucciones y aun así llegar de forma aceptable a cada pantalla que encuentra.', 'El compromiso es real, y vale la pena decirlo con claridad.', 'El espectador SDR de una transmisión HLG ve una imagen decente: no la imagen que le habría dado una corrección SDR dedicada.', 'Y el espectador HDR está confiando en las decisiones de la pantalla más de lo que PQ jamás le pide.', 'Ninguna de las dos curvas es la mejor.', 'Cada una es la forma correcta para el conducto por el que tiene que viajar.']]

IT = [["L'episodio precedente ha smontato PQ, una delle due funzioni di trasferimento standardizzate da BT.2100.", "Questa è l'altra.", 'HLG — Hybrid Log-Gamma — è stato sviluppato congiuntamente da BBC e NHK, ed è stato plasmato da un problema che PQ non ha mai dovuto risolvere: la trasmissione in diretta.', "Un'emittente invia un solo segnale, una sola volta, a tutti gli schermi del paese.", 'Non esiste una sessione di mastering in cui il programma viene corretto inquadratura per inquadratura.', 'Potrebbero non esserci metadati di cui valga la pena fidarsi.', 'E la maggior parte del pubblico guarda ancora su normali televisori SDR.', 'Qualunque sia il segnale HDR, deve sopravvivere a tutto questo.', 'HLG è ciò che si ottiene quando i vincoli sono questi.', 'È la risposta della trasmissione alla stessa domanda a cui PQ risponde per i contenuti masterizzati.', 'Come PQ, abbina i primari BT.2020 a una profondità di dieci bit: il pacchetto intorno alla curva è più o meno lo stesso.', 'A differire è solo la filosofia della curva.'], ['Il nome è la ricetta.', 'Ibrido: due curve in una.', "La metà inferiore del segnale segue la familiare curva gamma: la stessa forma che l'SDR ha sempre usato, la forma che ogni display comune parla già.", 'Poi, a un ginocchio situato circa a metà del segnale, la curva passa il testimone a un logaritmo.', "La metà luminosa è logaritmica: ogni raddoppio della luce occupa lo stesso passo di segnale, così un'ampia gamma di alte luci si comprime nella metà superiore dello spazio dei codici senza schiacciarsi.", "Gamma dove vive l'SDR.", 'Logaritmo dove si trova il margine HDR.', "E poiché la metà scura segue lo stesso tipo di curva gamma che le fotocamere SDR hanno sempre usato, un display SDR che capisce il contenitore Rec. 2020 può comunque mostrare un'immagine guardabile: legge il segnale come un'immagine normale, con le alte luci compresse dal segmento logaritmico invece che tagliate."], ['HLG è riferito alla scena, ed è relativo: come il gamma, e a differenza di PQ.', 'Un valore di codice in HLG non è un numero di nit.', "È una posizione all'interno della gamma propria della scena, prodotta rispetto a un riferimento nominale, e il display la estende fino al picco che quel display ha realmente.", "Il display compie l'ultimo passo da sé, attraverso la funzione di trasferimento opto-ottica — l'OOTF — la cui gamma di sistema cresce con la luminosità di picco del display, così uno schermo più luminoso rende lo stesso segnale con più contrasto.", 'E non ci sono metadati.', 'Né per scena, né statici: nessuno.', 'Una sola produzione, ogni ricevitore, nessuna negoziazione.', 'I formati PQ si appoggiano ai metadati per negoziare con il display.', "HLG non può: un segnale in diretta deve reggersi interamente da solo, quindi il formato non trasporta nient'altro che l'immagine."], ['Le due funzioni di trasferimento di BT.2100 non sono quindi rivali.', 'Sono risposte a due problemi di distribuzione diversi.', 'PQ è assoluto e riferito al display, pensato per i contenuti masterizzati — film e streaming — dove un colorista fissa la scala e i metadati possono viaggiare con il contenuto per descriverla.', 'HLG è relativo e riferito alla scena, pensato per la trasmissione in diretta, dove un solo segnale deve essere le proprie istruzioni e arrivare comunque in modo accettabile su ogni schermo che incontra.', 'Il compromesso è reale, e vale la pena dirlo chiaramente.', "Lo spettatore SDR di una trasmissione HLG vede un'immagine decente: non l'immagine che gli avrebbe dato una correzione SDR dedicata.", 'E lo spettatore HDR si sta fidando delle scelte del display più di quanto PQ gli chieda mai.', 'Nessuna delle due curve è quella migliore.', 'Ciascuna è la forma giusta per il condotto che deve percorrere.']]

PT_BR = [['O episódio anterior desmontou o PQ, uma das duas funções de transferência que o BT.2100 padroniza.', 'Esta é a outra.', 'O HLG — Hybrid Log-Gamma — foi desenvolvido em conjunto pela BBC e pela NHK, e foi moldado por um problema que o PQ nunca precisou resolver: a transmissão ao vivo.', 'Uma emissora envia um único sinal, uma única vez, para todas as telas do país.', 'Não existe uma sessão de masterização em que o programa seja corrigido plano a plano.', 'Pode não haver metadados em que valha a pena confiar.', 'E a maior parte do público ainda assiste em televisores SDR comuns.', 'Seja qual for o sinal HDR, ele precisa sobreviver a tudo isso.', 'O HLG é o que você obtém quando essas são as restrições.', 'Ele é a resposta da transmissão à mesma pergunta que o PQ responde para o conteúdo masterizado.', 'Como o PQ, ele combina os primários BT.2020 com uma profundidade de dez bits: o pacote ao redor da curva é praticamente o mesmo.', 'Só a filosofia da curva é que difere.'], ['O nome é a receita.', 'Híbrido: duas curvas em uma.', 'A metade inferior do sinal segue a familiar curva gama: a mesma forma que o SDR sempre usou, a forma que toda tela comum já fala.', 'Então, em um joelho situado mais ou menos no meio do sinal, a curva passa o bastão para um logaritmo.', 'A metade brilhante é logarítmica: cada duplicação da luz ocupa o mesmo passo de sinal, de modo que uma ampla faixa de altas luzes se comprime na metade superior do espaço de código sem ser esmagada.', 'Gama onde o SDR vive.', 'Logaritmo onde fica a reserva do HDR.', 'E como a metade escura segue o mesmo tipo de curva gama que as câmeras SDR sempre usaram, uma tela SDR que entende o contêiner Rec. 2020 ainda consegue mostrar uma imagem assistível: ela lê o sinal como uma imagem comum, com as altas luzes comprimidas pelo segmento logarítmico em vez de cortadas.'], ['O HLG é referido à cena, e relativo: como o gama, e diferente do PQ.', 'Um valor de código no HLG não é um número de nits.', 'Ele é uma posição dentro da própria faixa da cena, produzida em relação a uma referência nominal, e a tela o estica até o pico que aquela tela realmente tem.', 'A tela dá o último passo sozinha, através da função de transferência opto-óptica — a OOTF —, cuja gama do sistema cresce com o brilho de pico da tela, de modo que uma tela mais brilhante mostra o mesmo sinal com mais contraste.', 'E não há metadados.', 'Nem por cena, nem estáticos: nenhum.', 'Uma única produção, todos os receptores, nenhuma negociação.', 'Os formatos PQ se apoiam nos metadados para negociar com a tela.', 'O HLG não pode: um sinal ao vivo precisa se sustentar inteiramente sozinho, então o formato não carrega nada além da imagem.'], ['Então as duas funções de transferência do BT.2100 não são rivais.', 'Elas são respostas a dois problemas de entrega diferentes.', 'O PQ é absoluto e referido à tela, feito para o conteúdo masterizado — filmes e streaming —, em que um colorista fixa a escala e os metadados podem viajar junto para descrevê-la.', 'O HLG é relativo e referido à cena, feito para a transmissão ao vivo, em que um único sinal precisa ser as suas próprias instruções e ainda assim chegar de forma aceitável a cada tela que encontra.', 'O compromisso é real, e vale a pena dizê-lo com clareza.', 'O espectador SDR de uma transmissão HLG vê uma imagem decente: não a imagem que uma correção SDR dedicada teria dado a ele.', 'E o espectador HDR está confiando nas escolhas da tela mais do que o PQ jamais pede a ele.', 'Nenhuma das duas curvas é a melhor.', 'Cada uma é a forma certa para o duto pelo qual precisa viajar.']]

PT_PT = [['O episódio anterior desmontou o PQ, uma das duas funções de transferência que a BT.2100 normaliza.', 'Esta é a outra.', 'O HLG — Hybrid Log-Gamma — foi desenvolvido conjuntamente pela BBC e pela NHK, e foi moldado por um problema que o PQ nunca teve de resolver: a emissão em direto.', 'Uma emissora envia um único sinal, uma única vez, para todos os ecrãs do país.', 'Não há nenhuma sessão de masterização em que o programa seja corrigido plano a plano.', 'Pode não haver metadados em que valha a pena confiar.', 'E a maior parte do público continua a ver em televisores SDR comuns.', 'Seja qual for o sinal HDR, tem de sobreviver a tudo isso.', 'O HLG é aquilo que se obtém quando os constrangimentos são estes.', 'É a resposta da emissão à mesma pergunta a que o PQ responde para o conteúdo masterizado.', 'Tal como o PQ, combina os primários BT.2020 com uma profundidade de dez bits: o pacote em torno da curva é praticamente o mesmo.', 'Apenas difere a filosofia da curva.'], ['O nome é a receita.', 'Híbrido: duas curvas numa só.', 'A metade inferior do sinal segue a familiar curva gama: a mesma forma que o SDR sempre utilizou, a forma que qualquer ecrã comum já fala.', 'Depois, num joelho situado sensivelmente a meio do sinal, a curva passa o testemunho a um logaritmo.', 'A metade brilhante é logarítmica: cada duplicação da luz ocupa o mesmo passo de sinal, de modo que uma vasta gama de altas luzes se comprime na metade superior do espaço de código sem ficar esmagada.', 'Gama onde vive o SDR.', 'Logaritmo onde está a margem do HDR.', 'E como a metade escura segue o mesmo tipo de curva gama que as câmaras SDR sempre usaram, um ecrã SDR que percebe o contentor Rec. 2020 ainda consegue mostrar uma imagem visível: lê o sinal como uma imagem comum, com as altas luzes comprimidas pelo segmento logarítmico em vez de cortadas.'], ['O HLG é referido à cena, e relativo: como o gama, e ao contrário do PQ.', 'Um valor de código no HLG não é um número de nits.', 'É uma posição dentro da própria gama da cena, produzida face a uma referência nominal, e o ecrã estica-o até ao pico que esse ecrã realmente tem.', 'O ecrã dá o último passo por si só, através da função de transferência opto-ótica — a OOTF —, cuja gama do sistema cresce com o brilho de pico do ecrã, de modo que um ecrã mais brilhante apresenta o mesmo sinal com mais contraste.', 'E não há metadados.', 'Nem por cena, nem estáticos: nenhuns.', 'Uma única produção, todos os recetores, nenhuma negociação.', 'Os formatos PQ apoiam-se nos metadados para negociar com o ecrã.', 'O HLG não pode: um sinal em direto tem de se sustentar inteiramente por si só, pelo que o formato não transporta mais nada senão a imagem.'], ['Portanto, as duas funções de transferência da BT.2100 não são rivais.', 'São respostas a dois problemas de distribuição diferentes.', 'O PQ é absoluto e referido ao ecrã, feito para o conteúdo masterizado — filmes e streaming —, em que um colorista fixa a escala e os metadados podem viajar com o conteúdo para a descrever.', 'O HLG é relativo e referido à cena, feito para a emissão em direto, em que um único sinal tem de ser as suas próprias instruções e, ainda assim, chegar de forma aceitável a cada ecrã que encontra.', 'O compromisso é real, e vale a pena dizê-lo com clareza.', 'O espectador SDR de uma emissão HLG vê uma imagem decente: não a imagem que uma correção SDR dedicada lhe teria dado.', 'E o espectador HDR está a confiar nas escolhas do ecrã mais do que o PQ alguma vez lhe pede.', 'Nenhuma das duas curvas é a melhor.', 'Cada uma é a forma certa para o canal por onde tem de viajar.']]

ZH = [['上一集拆解了 PQ,它是 BT.2100 标准化的两种传递函数之一。', '这一集讲的是另一种。', 'HLG——混合对数伽马(Hybrid Log-Gamma)——由 BBC 和 NHK 联合开发,它的诞生源于 PQ 从未需要解决的问题:直播。', '广播机构只发送一次信号,就把它送达全国的每一块屏幕。', '不存在一个母版制作环节,可以把节目逐镜头地进行调色。', '可能没有任何值得信任的元数据。', '而且大多数观众仍在用普通的 SDR 电视收看。', '无论 HDR 信号是什么,它都必须在这一切之中存活下来。', '当约束条件是这些时,你得到的就是 HLG。', '对于母版内容的问题,PQ 给出了答案;而 HLG 是广播给出的答案,针对的是同一个问题。', '和 PQ 一样,它将 BT.2020 原色与十比特位深搭配在一起——曲线周围的整套配置大体相同。', '不同的只有曲线背后的理念。'], ['名字就是配方。', '混合:一条曲线里装着两条曲线。', '信号的下半部分遵循熟悉的伽马曲线——SDR 一直使用的形状,每个普通显示器都已经会说的形状。', '然后,在信号大约一半高度的一个拐点处,曲线把接力棒交给对数。', '明亮的那一半是对数的:光线每翻一倍,占用的信号步长都相同,因此很大的高光范围可以压缩进代码空间的上半部分而不会被压扁。', '伽马在 SDR 生活的地方。', '对数在 HDR 余量所在的地方。', '而且因为暗的那一半遵循的是 SDR 相机一直使用的同一种伽马曲线,能理解 Rec. 2020 容器的 SDR 显示器仍然能显示出可以观看的画面:它把信号当作一幅普通图像来读取,高光被对数段压缩,而不是被剪掉。'], ['HLG 是场景参考的,而且是相对的——像伽马一样,与 PQ 不同。', 'HLG 中的一个代码值不是一个尼特数值。', '它是场景自身范围内的一个位置,是相对于一个标称参考产生的,而显示器会把它拉伸到该显示器实际拥有的峰值。', '显示器自己完成最后一步,这是通过光电光学传递函数——OOTF——实现的,它的系统伽马会随着显示器峰值亮度的提高而增大,因此更亮的屏幕会以更大的对比度呈现同一信号。', '而且它没有任何元数据。', '没有逐场景的,也没有静态的——什么都没有。', '一次制作,所有接收端,不需要协商。', 'PQ 格式依赖元数据来与显示器协商。', 'HLG 做不到这一点:直播信号必须完全依靠自己站立,因此这个格式除了图像本身什么都不携带。'], ['所以 BT.2100 的两种传递函数并不是竞争对手。', '它们是针对两个不同的交付问题给出的答案。', 'PQ 是绝对的、显示参考的,是为母版内容——电影和流媒体——打造的,在那里调色师固定标尺,元数据可以随内容一起传递来描述它。', 'HLG 是相对的、场景参考的,是为直播打造的,在那里一个信号必须自己充当自己的说明书,并且仍然可以被它遇到的每一块屏幕接受。', '这种取舍是真实的,值得直说。', '观看 HLG 广播的 SDR 观众看到的是一幅还不错的图像——而不是专门的 SDR 调色本可以给他们的那幅图像。', '而 HDR 观众对显示器选择的信任程度,超过了 PQ 对他们的任何要求。', '两条曲线没有哪一条更好。', '每一条都是它必须通过的那条管道的正确形状。']]

PA = [['ਪਿਛਲੇ ਐਪੀਸੋਡ ਨੇ PQ ਨੂੰ ਖੋਲ੍ਹਿਆ ਸੀ, ਜੋ BT.2100 ਦੁਆਰਾ ਮਾਨਕੀਕ੍ਰਿਤ ਦੋ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ।', 'ਇਹ ਦੂਜਾ ਵਾਲਾ ਹੈ।', 'HLG — ਹਾਈਬ੍ਰਿਡ ਲੌਗ-ਗਾਮਾ — ਨੂੰ BBC ਅਤੇ NHK ਨੇ ਸਾਂਝੇ ਤੌਰ ਉੱਤੇ ਵਿਕਸਿਤ ਕੀਤਾ ਸੀ, ਅਤੇ ਇਸਨੂੰ ਇੱਕ ਅਜਿਹੀ ਸਮੱਸਿਆ ਨੇ ਆਕਾਰ ਦਿੱਤਾ ਜੋ PQ ਨੂੰ ਕਦੇ ਹੱਲ ਨਹੀਂ ਕਰਨੀ ਪਈ: ਲਾਈਵ ਪ੍ਰਸਾਰਣ।', 'ਇੱਕ ਪ੍ਰਸਾਰਕ ਇੱਕ ਸਿਗਨਲ, ਇੱਕ ਵਾਰ, ਦੇਸ਼ ਦੀ ਹਰ ਸਕ੍ਰੀਨ ਤੱਕ ਭੇਜਦਾ ਹੈ।', 'ਕੋਈ ਮਾਸਟਰਿੰਗ ਸੈਸ਼ਨ ਨਹੀਂ ਹੁੰਦਾ ਜਿੱਥੇ ਪ੍ਰੋਗਰਾਮ ਨੂੰ ਸ਼ਾਟ ਦਰ ਸ਼ਾਟ ਗ੍ਰੇਡ ਕੀਤਾ ਜਾਵੇ।', 'ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਭਰੋਸਾ ਕਰਨ ਯੋਗ ਕੋਈ ਮੈਟਾਡਾਟਾ ਹੀ ਨਾ ਹੋਵੇ।', 'ਅਤੇ ਜ਼ਿਆਦਾਤਰ ਦਰਸ਼ਕ ਅਜੇ ਵੀ ਆਮ SDR ਸੈੱਟਾਂ ਉੱਤੇ ਦੇਖ ਰਹੇ ਹਨ।', 'HDR ਸਿਗਨਲ ਜੋ ਵੀ ਹੋਵੇ, ਉਸਨੂੰ ਇਸ ਸਭ ਵਿੱਚੋਂ ਬਚ ਕੇ ਨਿਕਲਣਾ ਪੈਂਦਾ ਹੈ।', 'ਜਦੋਂ ਰੁਕਾਵਟਾਂ ਇਹ ਹੋਣ, ਤਾਂ ਜੋ ਮਿਲਦਾ ਹੈ ਉਹ HLG ਹੈ।', 'ਇਹ ਉਸੇ ਸਵਾਲ ਦਾ ਪ੍ਰਸਾਰਣ ਵਾਲਾ ਜਵਾਬ ਹੈ ਜਿਸਦਾ ਜਵਾਬ PQ ਮਾਸਟਰ ਕੀਤੀ ਸਮੱਗਰੀ ਲਈ ਦਿੰਦਾ ਹੈ।', 'PQ ਵਾਂਗ, ਇਹ BT.2020 ਪ੍ਰਾਇਮਰੀਆਂ ਨੂੰ ਦਸ-ਬਿੱਟ ਡੂੰਘਾਈ ਨਾਲ ਜੋੜਦਾ ਹੈ — ਵਕਰ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਦਾ ਪੈਕੇਜ ਬਹੁਤ ਹੱਦ ਤੱਕ ਇੱਕੋ ਜਿਹਾ ਹੈ।', 'ਸਿਰਫ ਵਕਰ ਦਾ ਫ਼ਲਸਫ਼ਾ ਵੱਖਰਾ ਹੈ।'], ['ਇਹ ਨਾਂ ਹੀ ਵਿਧੀ ਹੈ।', 'ਹਾਈਬ੍ਰਿਡ: ਇੱਕ ਵਿੱਚ ਦੋ ਵਕਰ।', 'ਸਿਗਨਲ ਦਾ ਹੇਠਲਾ ਅੱਧ ਜਾਣੀ-ਪਛਾਣੀ ਗਾਮਾ ਵਕਰ ਦਾ ਪਿੱਛਾ ਕਰਦਾ ਹੈ — ਉਹੀ ਆਕਾਰ ਜੋ SDR ਨੇ ਹਮੇਸ਼ਾ ਵਰਤਿਆ ਹੈ, ਉਹ ਆਕਾਰ ਜੋ ਹਰ ਆਮ ਡਿਸਪਲੇ ਪਹਿਲਾਂ ਹੀ ਬੋਲਦਾ ਹੈ।', 'ਫਿਰ, ਸਿਗਨਲ ਦੇ ਲਗਭਗ ਅੱਧ ਤੱਕ ਇੱਕ ਗੋਡੇ ਉੱਤੇ, ਵਕਰ ਲਘੂਗਣਕ ਨੂੰ ਸੌਂਪ ਦਿੰਦੀ ਹੈ।', 'ਚਮਕਦਾਰ ਅੱਧ ਲੌਗ ਹੈ: ਰੋਸ਼ਨੀ ਦਾ ਹਰ ਦੁੱਗਣਾ ਹੋਣਾ ਸਿਗਨਲ ਦਾ ਇੱਕੋ ਜਿਹਾ ਕਦਮ ਲੈਂਦਾ ਹੈ, ਇਸ ਲਈ ਹਾਈਲਾਈਟਾਂ ਦੀ ਇੱਕ ਵੱਡੀ ਸੀਮਾ ਕੋਡ ਸਪੇਸ ਦੇ ਉਪਰਲੇ ਅੱਧ ਵਿੱਚ ਕੁਚਲੇ ਬਿਨਾਂ ਸੁੰਗੜ ਜਾਂਦੀ ਹੈ।', 'ਗਾਮਾ ਉੱਥੇ ਜਿੱਥੇ SDR ਰਹਿੰਦਾ ਹੈ।', 'ਲੌਗ ਉੱਥੇ ਜਿੱਥੇ HDR ਦੀ ਵਾਧੂ ਥਾਂ ਹੈ।', 'ਅਤੇ ਕਿਉਂਕਿ ਹਨੇਰਾ ਅੱਧ ਉਸੇ ਕਿਸਮ ਦੀ ਗਾਮਾ ਵਕਰ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ ਜੋ SDR ਕੈਮਰਿਆਂ ਨੇ ਹਮੇਸ਼ਾ ਵਰਤੀ ਹੈ, ਇੱਕ SDR ਡਿਸਪਲੇ ਜੋ Rec. 2020 ਕੰਟੇਨਰ ਨੂੰ ਸਮਝਦਾ ਹੈ, ਅਜੇ ਵੀ ਵੇਖਣਯੋਗ ਤਸਵੀਰ ਦਿਖਾ ਸਕਦਾ ਹੈ: ਇਹ ਸਿਗਨਲ ਨੂੰ ਇੱਕ ਆਮ ਤਸਵੀਰ ਵਜੋਂ ਪੜ੍ਹਦਾ ਹੈ, ਹਾਈਲਾਈਟਾਂ ਕੱਟੇ ਜਾਣ ਦੀ ਬਜਾਏ ਲੌਗ ਹਿੱਸੇ ਨਾਲ ਸੰਕੁਚਿਤ ਹੁੰਦੀਆਂ ਹਨ।'], ['HLG ਸੀਨ-ਰੈਫਰੈਂਸਡ ਹੈ, ਅਤੇ ਸਾਪੇਖਿਕ ਹੈ — ਗਾਮਾ ਵਾਂਗ, ਅਤੇ PQ ਤੋਂ ਉਲਟ।', 'HLG ਵਿੱਚ ਇੱਕ ਕੋਡ ਮੁੱਲ ਨਿਟਸ ਦੀ ਗਿਣਤੀ ਨਹੀਂ ਹੁੰਦਾ।', 'ਇਹ ਸੀਨ ਦੀ ਆਪਣੀ ਸੀਮਾ ਵਿੱਚ ਇੱਕ ਸਥਿਤੀ ਹੈ, ਇੱਕ ਨਾਮਮਾਤਰ ਹਵਾਲੇ ਦੇ ਵਿਰੁੱਧ ਪੈਦਾ ਕੀਤੀ ਗਈ, ਅਤੇ ਡਿਸਪਲੇ ਇਸਨੂੰ ਉਸ ਸਿਖਰ ਤੱਕ ਖਿੱਚਦਾ ਹੈ ਜੋ ਉਸ ਡਿਸਪਲੇ ਕੋਲ ਅਸਲ ਵਿੱਚ ਹੈ।', 'ਡਿਸਪਲੇ ਆਖਰੀ ਕਦਮ ਖੁਦ ਚੁੱਕਦਾ ਹੈ, ਔਪਟੋ-ਔਪਟੀਕਲ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ — OOTF — ਰਾਹੀਂ, ਜਿਸਦਾ ਸਿਸਟਮ ਗਾਮਾ ਡਿਸਪਲੇ ਦੀ ਸਿਖਰ ਚਮਕ ਨਾਲ ਵਧਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਵਧੇਰੇ ਚਮਕਦਾਰ ਸਕ੍ਰੀਨ ਉਸੇ ਸਿਗਨਲ ਨੂੰ ਵਧੇਰੇ ਕੰਟ੍ਰਾਸਟ ਨਾਲ ਦਿਖਾਉਂਦੀ ਹੈ।', 'ਅਤੇ ਕੋਈ ਮੈਟਾਡਾਟਾ ਨਹੀਂ ਹੈ।', 'ਨਾ ਸੀਨ ਦਰ ਸੀਨ, ਨਾ ਸਥਿਰ — ਕੁਝ ਵੀ ਨਹੀਂ।', 'ਇੱਕ ਉਤਪਾਦਨ, ਹਰ ਰਿਸੀਵਰ, ਕੋਈ ਗੱਲਬਾਤ ਨਹੀਂ।', 'PQ ਫਾਰਮੈਟ ਡਿਸਪਲੇ ਨਾਲ ਗੱਲਬਾਤ ਕਰਨ ਲਈ ਮੈਟਾਡਾਟਾ ਉੱਤੇ ਟਿਕੇ ਹਨ।', 'HLG ਨਹੀਂ ਕਰ ਸਕਦਾ: ਇੱਕ ਲਾਈਵ ਸਿਗਨਲ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਆਪਣੇ ਦਮ ਉੱਤੇ ਖੜ੍ਹਾ ਹੋਣਾ ਪੈਂਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ ਫਾਰਮੈਟ ਤਸਵੀਰ ਤੋਂ ਬਿਨਾਂ ਕੁਝ ਨਹੀਂ ਲੈ ਕੇ ਜਾਂਦਾ।'], ['ਇਸ ਲਈ BT.2100 ਦੇ ਦੋ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ ਵਿਰੋਧੀ ਨਹੀਂ ਹਨ।', 'ਇਹ ਦੋ ਵੱਖ-ਵੱਖ ਡਿਲਿਵਰੀ ਸਮੱਸਿਆਵਾਂ ਦੇ ਜਵਾਬ ਹਨ।', 'PQ ਐਬਸੋਲਿਊਟ ਅਤੇ ਡਿਸਪਲੇ-ਰੈਫਰੈਂਸਡ ਹੈ, ਮਾਸਟਰ ਕੀਤੀ ਸਮੱਗਰੀ — ਫ਼ਿਲਮਾਂ ਅਤੇ ਸਟ੍ਰੀਮਿੰਗ — ਲਈ ਬਣਾਇਆ ਗਿਆ, ਜਿੱਥੇ ਇੱਕ ਕਲਰਿਸਟ ਪੈਮਾਨਾ ਤੈਅ ਕਰਦਾ ਹੈ ਅਤੇ ਮੈਟਾਡਾਟਾ ਇਸਦਾ ਵਰਣਨ ਕਰਨ ਲਈ ਨਾਲ ਯਾਤਰਾ ਕਰ ਸਕਦਾ ਹੈ।', 'HLG ਸਾਪੇਖਿਕ ਅਤੇ ਸੀਨ-ਰੈਫਰੈਂਸਡ ਹੈ, ਲਾਈਵ ਪ੍ਰਸਾਰਣ ਲਈ ਬਣਾਇਆ ਗਿਆ, ਜਿੱਥੇ ਇੱਕ ਸਿਗਨਲ ਨੂੰ ਆਪਣੀਆਂ ਹਦਾਇਤਾਂ ਖੁਦ ਬਣਨਾ ਪੈਂਦਾ ਹੈ ਅਤੇ ਫਿਰ ਵੀ ਹਰ ਸਕ੍ਰੀਨ ਉੱਤੇ ਸਵੀਕਾਰਯੋਗ ਢੰਗ ਨਾਲ ਪਹੁੰਚਣਾ ਪੈਂਦਾ ਹੈ।', 'ਇਹ ਸੌਦਾ ਅਸਲ ਹੈ, ਅਤੇ ਇਸਨੂੰ ਸਾਫ਼ ਤੌਰ ਉੱਤੇ ਕਹਿਣਾ ਬਣਦਾ ਹੈ।', 'ਇੱਕ HLG ਪ੍ਰਸਾਰਣ ਦਾ SDR ਦਰਸ਼ਕ ਇੱਕ ਵਧੀਆ ਤਸਵੀਰ ਦੇਖਦਾ ਹੈ — ਉਹ ਤਸਵੀਰ ਨਹੀਂ ਜੋ ਇੱਕ ਸਮਰਪਿਤ SDR ਗ੍ਰੇਡ ਨੇ ਉਸਨੂੰ ਦਿੱਤੀ ਹੁੰਦੀ।', 'ਅਤੇ HDR ਦਰਸ਼ਕ ਡਿਸਪਲੇ ਦੀਆਂ ਚੋਣਾਂ ਉੱਤੇ ਉਸ ਤੋਂ ਵੱਧ ਭਰੋਸਾ ਕਰ ਰਿਹਾ ਹੈ ਜਿੰਨਾ PQ ਕਦੇ ਉਸ ਤੋਂ ਮੰਗਦਾ ਹੈ।', 'ਦੋਵਾਂ ਵਕਰਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਬਿਹਤਰ ਨਹੀਂ ਹੈ।', 'ਹਰ ਇੱਕ ਉਸ ਪਾਈਪ ਲਈ ਸਹੀ ਆਕਾਰ ਹੈ ਜਿਸ ਵਿੱਚੋਂ ਉਸਨੂੰ ਲੰਘਣਾ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"ep17-hlog.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "hlog.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The other transfer function",
              2: "The hybrid curve",
              3: "Scene-referred, no metadata",
              4: "Two siblings, two problems"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Episode 18 — What is HLOG? ({NAMES[lang]})",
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
