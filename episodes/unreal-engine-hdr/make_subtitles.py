"""Subtitles for the HDR in Unreal Engine episode — What is HDR in Unreal Engine?

Created Dec 30, 2026, with the episode (Ep167 of the 172-episode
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

Outputs: subtitles/unreal-engine-hdr.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/unreal-engine-hdr.en.studio.srt (English, pre-shifted by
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


def _split_display(text):
    """panels.split_sentences on the DISPLAY text, with the fragment
    split at the abbreviation period in "Rec. 2020" rejoined, so the
    English sentence counts match panels.NARR exactly ([5, 6, 6, 6])."""
    parts = panels.split_sentences(text)
    merged = []
    for p in parts:
        if merged and merged[-1].endswith("Rec."):
            merged[-1] += " " + p
        else:
            merged.append(p)
    return merged


EN = [_split_display(t) for t in panels.DISPLAY]


# HDR in Unreal Engine (Ep167) subtitle translations — sentence-aligned
# to the English beats (5/6/6/6). Machine drafts for owner review.
FR = [['En février deux mille dix-sept, Unreal Engine 4.15 a placé une courbe filmique au cœur de chaque jeu Unreal — et il a construit les sorties lumineuses en même temps.', "Le chemin de l'image passait par le mappeur de tons filmique, et les notes de version préparaient des routes au-delà de l'écran standard : une présentation HDR à mille nits, et une autre à deux mille.", 'La courbe filmique faisait décroître les hautes lumières en douceur au lieu de les écrêter, et les routes lumineuses supposaient des écrans capables d\'utiliser la marge que la courbe préservait.', "L'image SDR n'a jamais été la seule destination.", "C'était une sortie parmi d'autres depuis une scène qui contenait bien plus de lumière que tout écran standard pouvait en montrer, et les autres sorties étaient dessinées sur le plan dès le départ, en attendant des écrans capables de les recevoir."], ['Tenir cette promesse tient à des réglages, et ces réglages sont honnêtes au sujet du matériel.', 'Un interrupteur de sortie HDR active la sortie lumineuse.', 'Un réglage de périphérique de sortie dit quel type de signal lumineux envoyer, et un réglage de gamme de couleurs dit jusqu\'où les couleurs peuvent aller.', 'Derrière eux se trouve ce qui garde la promesse réaliste : les réglages utilisateur du jeu n\'obéissent pas simplement à la demande.', "Ils la ramènent à la correspondance la plus proche que l'écran connecté prend réellement en charge.", "Demandez plus que ce que l'écran peut faire, et le moteur se contente de ce que l'écran peut honnêtement montrer, au lieu d'envoyer un signal qu'il ne peut pas utiliser."], ['Le réglage de périphérique de sortie offre deux encodages pour ce signal lumineux, et ils ne sont pas d\'accord sur ce qu\'un nombre signifie.', 'Le premier est ST 2084 : la courbe PQ, avec les primaires Rec. 2020 — un encodage absolu, où chaque valeur de code représente une quantité fixe de lumière, visant un pic connu.', "Le second est le scRGB que la série a rencontré au niveau de la chaîne d'échange : virgule flottante linéaire, aucune courbe du tout, des valeurs qui dépassent directement un, l'arithmétique même de la scène portée jusqu'à l'écran.", "L'un encode la lumière comme une adresse sur une échelle.", "L'autre remet les nombres eux-mêmes.", "Aucun des deux n'est une version plus large du signal standard : ce sont deux réponses différentes à la même question — comment les valeurs lumineuses doivent être écrites."], ['Un seul jeu livre donc une seule scène, et l\'écran de chaque joueur en reçoit sa propre présentation.', "La scène elle-même reste linéaire et non écrêtée, exactement comme le chemin filmique l'a laissée.", 'Sur un moniteur standard, le mappeur de tons la présente à l\'intérieur de la plage standard.', 'Sur un téléviseur HDR, la même scène s\'ouvre : les hautes lumières grimpent vers le pic que cet écran prend en charge, pendant que l\'image ordinaire reste là où elle doit être.', "L'interface utilisateur reste au blanc de référence sur les écrans lumineux — lisible, stable, non entraînée vers le haut par le spectacle qui l'entoure — pendant que le monde au-delà est libre d'être véritablement lumineux.", "Ensuite : qu'est-ce que le SDR dans Unity ?"]]

ES = [['En febrero de dos mil diecisiete, Unreal Engine 4.15 puso una curva fílmica en el corazón de cada juego de Unreal — y construyó las salidas brillantes al mismo tiempo.', 'La ruta del fotograma pasaba por el mapeador de tonos fílmico, y las notas de la versión preparaban rutas más allá de la pantalla estándar: una presentación HDR a mil nits, y otra a dos mil.', 'La curva fílmica atenuaba los brillos suavemente en vez de recortarlos, y las rutas brillantes suponían pantallas capaces de usar el margen que la curva estaba preservando.', 'La imagen SDR nunca fue el único destino.', 'Era una salida desde una escena que contenía mucha más luz de la que cualquier pantalla estándar podía mostrar, y las demás salidas estaban dibujadas en el plano desde el principio, esperando pantallas capaces de recibirlas.'], ['Activar esa promesa es cuestión de ajustes, y los ajustes son honestos sobre el hardware.', 'Un interruptor de salida HDR activa la salida brillante.', 'Un ajuste de dispositivo de salida dice qué tipo de señal brillante enviar, y un ajuste de gama de colores dice hasta dónde pueden llegar los colores.', 'Detrás de ellos está la parte que mantiene la promesa realista: los ajustes de usuario del juego no obedecen simplemente la solicitud.', 'La ajustan a la coincidencia más cercana que la pantalla conectada realmente admite.', 'Pide más de lo que la pantalla puede hacer, y el motor se conforma con lo que la pantalla puede mostrar honestamente, en vez de enviar una señal que no puede usar.'], ['El ajuste de dispositivo de salida ofrece dos codificaciones para esa señal brillante, y no están de acuerdo sobre lo que significa un número.', 'La primera es ST 2084: la curva PQ, con primarios Rec. 2020 — una codificación absoluta, donde cada valor de código representa una cantidad fija de luz, dirigida a un pico conocido.', 'La segunda es el scRGB que la serie conoció en la cadena de intercambio: coma flotante lineal, ninguna curva en absoluto, valores que pasan directamente de uno, la propia aritmética de la escena llevada hasta la pantalla.', 'Una codifica la luz como una dirección en una escala.', 'La otra entrega los números mismos.', 'Ninguna es una versión más amplia de la señal estándar: son dos respuestas diferentes a la misma pregunta — cómo deben escribirse los valores brillantes.'], ['Así, un solo juego entrega una sola escena, y la pantalla de cada jugador recibe su propia presentación de ella.', 'La escena misma permanece lineal y sin recortar, exactamente como la dejó la ruta fílmica.', 'En un monitor estándar, el mapeador de tonos la presenta dentro del rango estándar.', 'En un televisor HDR, la misma escena se abre: los brillos suben hacia el pico que esa pantalla admite, mientras la imagen ordinaria permanece donde le corresponde.', 'La interfaz de usuario se mantiene en el blanco de referencia en las pantallas brillantes — legible, estable, sin ser arrastrada hacia arriba por el espectáculo que la rodea — mientras el mundo más allá es libre de ser genuinamente brillante.', 'A continuación: ¿Qué es el SDR en Unity?']]

IT = [['Nel febbraio duemiladiciassette, Unreal Engine 4.15 ha messo una curva filmica al cuore di ogni gioco Unreal — e ha costruito le uscite luminose allo stesso tempo.', "Il percorso del fotogramma passava attraverso il tone mapper filmico, e le note di rilascio preparavano percorsi oltre lo schermo standard: una presentazione HDR a mille nit, e un'altra a duemila.", 'La curva filmica faceva decadere dolcemente le alte luci invece di tagliarle, e i percorsi luminosi presupponevano schermi capaci di usare il margine che la curva stava preservando.', "L'immagine SDR non è mai stata l'unica destinazione.", "Era un'uscita da una scena che conteneva molta più luce di quanta qualsiasi schermo standard potesse mostrare, e le altre uscite erano disegnate sul piano fin dall'inizio, in attesa di schermi capaci di accoglierle."], ["Attivare quella promessa è questione di impostazioni, e le impostazioni sono oneste riguardo all'hardware.", "Un interruttore di uscita HDR attiva l'uscita luminosa.", "Un'impostazione del dispositivo di uscita dice quale tipo di segnale luminoso inviare, e un'impostazione della gamma cromatica dice quanto possono spingersi i colori.", 'Dietro di loro sta la parte che mantiene realistica la promessa: le impostazioni utente del gioco non obbediscono semplicemente alla richiesta.', 'La limitano alla corrispondenza più vicina che lo schermo collegato supporta davvero.', 'Chiedi più di quanto lo schermo possa fare, e il motore si accontenta di ciò che lo schermo può onestamente mostrare, invece di inviare un segnale che non può usare.'], ["L'impostazione del dispositivo di uscita offre due codifiche per quel segnale luminoso, e non sono d'accordo su che cosa significhi un numero.", 'La prima è ST 2084: la curva PQ, con primari Rec. 2020 — una codifica assoluta, in cui ogni valore di codice rappresenta una quantità fissa di luce, mirata a un picco noto.', "La seconda è lo scRGB che la serie ha incontrato alla swapchain: virgola mobile lineare, nessuna curva affatto, valori che superano direttamente l'uno, l'aritmetica stessa della scena portata fino allo schermo.", 'Una codifica la luce come un indirizzo su una scala.', "L'altra consegna i numeri stessi.", 'Nessuna delle due è una versione più ampia del segnale standard: sono due risposte diverse alla stessa domanda — come devono essere scritti i valori luminosi.'], ['Così un solo gioco consegna una sola scena, e lo schermo di ogni giocatore ne riceve la propria presentazione.', "La scena stessa resta lineare e non tagliata, esattamente come l'ha lasciata il percorso filmico.", 'Su un monitor standard, il tone mapper la presenta all\'interno della gamma standard.', 'Su un televisore HDR, la stessa scena si apre: le alte luci salgono verso il picco che quello schermo supporta, mentre l\'immagine ordinaria resta dove deve stare.', "L'interfaccia utente resta al bianco di riferimento sugli schermi luminosi — leggibile, stabile, non trascinata verso l'alto dallo spettacolo che la circonda — mentre il mondo oltre è libero di essere genuinamente luminoso.", "Poi: Che cos'è l'SDR in Unity?"]]

PT_BR = [['Em fevereiro de dois mil e dezessete, o Unreal Engine 4.15 colocou uma curva fílmica no coração de cada jogo Unreal — e construiu as saídas brilhantes ao mesmo tempo.', 'O caminho do quadro passava pelo mapeador de tons fílmico, e as notas da versão preparavam rotas além da tela padrão: uma apresentação HDR a mil nits, e outra a dois mil.', 'A curva fílmica atenuava os realces suavemente em vez de cortá-los, e as rotas brilhantes supunham telas capazes de usar a folga que a curva estava preservando.', 'A imagem SDR nunca foi o único destino.', 'Era uma saída de uma cena que continha muito mais luz do que qualquer tela padrão podia mostrar, e as outras saídas estavam desenhadas no plano desde o começo, esperando telas capazes de recebê-las.'], ['Ligar essa promessa é questão de configurações, e as configurações são honestas sobre o hardware.', 'Um interruptor de saída HDR liga a saída brilhante.', 'Uma configuração de dispositivo de saída diz que tipo de sinal brilhante enviar, e uma configuração de gama de cores diz até onde as cores podem ir.', 'Atrás delas fica a parte que mantém a promessa realista: as configurações de usuário do jogo não obedecem simplesmente ao pedido.', 'Elas o limitam à correspondência mais próxima que a tela conectada realmente suporta.', 'Peça mais do que a tela consegue fazer, e o motor se contenta com o que a tela pode mostrar honestamente, em vez de enviar um sinal que ela não consegue usar.'], ['A configuração de dispositivo de saída oferece duas codificações para esse sinal brilhante, e elas discordam sobre o que um número significa.', 'A primeira é ST 2084: a curva PQ, com primárias Rec. 2020 — uma codificação absoluta, em que cada valor de código representa uma quantidade fixa de luz, voltada a um pico conhecido.', 'A segunda é o scRGB que a série conheceu na cadeia de troca: ponto flutuante linear, nenhuma curva, valores que passam direto de um, a própria aritmética da cena levada até a tela.', 'Uma codifica a luz como um endereço numa escala.', 'A outra entrega os próprios números.', 'Nenhuma é uma versão mais ampla do sinal padrão: são duas respostas diferentes à mesma pergunta — como os valores brilhantes devem ser escritos.'], ['Assim, um único jogo entrega uma única cena, e a tela de cada jogador recebe sua própria apresentação dela.', 'A cena em si permanece linear e sem corte, exatamente como o caminho fílmico a deixou.', 'Num monitor padrão, o mapeador de tons a apresenta dentro da faixa padrão.', 'Numa televisão HDR, a mesma cena se abre: os realces sobem em direção ao pico que aquela tela suporta, enquanto a imagem comum fica onde deve ficar.', 'A interface do usuário fica no branco de referência nas telas brilhantes — legível, estável, sem ser arrastada para cima pelo espetáculo ao redor — enquanto o mundo além dela é livre para ser genuinamente brilhante.', 'A seguir: O que é o SDR no Unity?']]

PT_PT = [['Em fevereiro de dois mil e dezassete, o Unreal Engine 4.15 pôs uma curva fílmica no centro de cada jogo Unreal — e construiu, em simultâneo, as saídas luminosas.', 'O percurso do fotograma passava pelo mapeador de tons fílmico, e as notas da versão preparavam percursos para lá do ecrã padrão: uma apresentação HDR a mil nits, e outra a dois mil.', 'A curva fílmica fazia os realces decaírem suavemente em vez de os cortar, e os percursos luminosos pressupunham ecrãs capazes de aproveitar a margem que a curva estava a preservar.', 'A imagem SDR nunca foi o destino único.', 'Era uma saída a partir de uma cena que continha muito mais luz do que qualquer ecrã padrão conseguia mostrar, e as restantes saídas estavam desenhadas no plano desde o início, à espera de ecrãs capazes de as receber.'], ['Ligar essa promessa é uma questão de definições, e as definições são honestas quanto ao hardware.', 'Um interruptor de saída HDR liga a saída luminosa.', 'Uma definição de dispositivo de saída indica que tipo de sinal luminoso deve ser enviado, e uma definição de gama de cores indica até onde as cores podem ir.', 'Por trás delas está a parte que mantém a promessa realista: as definições de utilizador do jogo não obedecem simplesmente ao pedido.', 'Limitam-no à correspondência mais próxima que o ecrã ligado suporta efectivamente.', 'Peça-se mais do que o ecrã consegue fazer, e o motor contenta-se com aquilo que o ecrã consegue mostrar honestamente, em vez de enviar um sinal que este não consegue utilizar.'], ['A definição de dispositivo de saída oferece duas codificações para esse sinal luminoso, e elas discordam quanto ao significado de um número.', 'A primeira é ST 2084: a curva PQ, com primárias Rec. 2020 — uma codificação absoluta, em que cada valor de código representa uma quantidade fixa de luz, orientada para um pico conhecido.', 'A segunda é o scRGB que a série conheceu na cadeia de troca: vírgula flutuante linear, curva nenhuma, valores que ultrapassam directamente o um, a própria aritmética da cena transportada até ao ecrã.', 'Uma codifica a luz como um endereço sobre uma escala.', 'A outra entrega os números em si mesmos.', 'Nenhuma delas é uma versão mais ampla do sinal padrão: são duas respostas distintas à mesma pergunta — como devem ser escritos os valores luminosos.'], ['Assim, um único jogo entrega uma única cena, e o ecrã de cada jogador recebe a sua própria apresentação da mesma.', 'A cena em si mantém-se linear e sem cortes, exactamente como o percurso fílmico a deixou.', 'Num monitor padrão, o mapeador de tons apresenta-a dentro da gama padrão.', 'Num televisor HDR, a mesma cena abre-se: os realces sobem em direcção ao pico que esse ecrã suporta, ao passo que a imagem corrente permanece onde deve permanecer.', 'A interface do utilizador mantém-se no branco de referência nos ecrãs luminosos — legível, estável, sem ser arrastada para cima pelo espectáculo que a rodeia — enquanto o mundo para lá dela é livre de ser genuinamente luminoso.', 'Segue-se: O que é o SDR no Unity?']]

ZH = [['二〇一七年二月，虚幻引擎4.15把一条电影曲线放到了每一款虚幻游戏的核心——同时还建好了明亮的出口。', '画面的路径穿过电影色调映射器，发行说明准备了通往标准屏幕之外的路线：一条一千尼特的HDR呈现，另一条两千尼特。', '电影曲线让高光柔和滚落而不是被截断，而那些明亮路线则假定显示器能够利用曲线正在保留的余量。', 'SDR画面从来都不是唯一的目的地。', '它是从一个场景出来的一条出口，那个场景所含的光远远超过任何标准显示器所能显示的，而其他出口从一开始就画在了计划上，等待着能够接收它们的屏幕。'], ['把那份承诺打开是设置的问题，而这些设置对硬件很诚实。', '一个HDR输出开关打开明亮输出。', '一个输出设备设置说明要发送哪种明亮信号，一个色域设置说明颜色可以走多宽。', '在它们背后，是让承诺保持现实的那部分：游戏用户设置并不会简单地服从请求。', '它们会把请求钳制到所连显示器实际支持的最接近的匹配上。', '要求超过屏幕所能做的，引擎就会安于屏幕所能诚实显示的，而不是发送一个它无法使用的信号。'], ['输出设备设置给那种明亮信号提供两种编码，而它们对一个数字意味着什么意见不一。', '第一种是ST 2084：PQ曲线，配Rec. 2020原色——一种绝对编码，每个码值代表固定量的光，瞄准一个已知的峰值。', '第二种是本系列在交换链遇到的scRGB：线性浮点，完全没有曲线，值直接越过一，场景自身的算术被带到屏幕上。', '一种把光编码成刻度上的一个地址。', '另一种交出的就是数字本身。', '两者都不是标准信号更宽的版本：它们是同一个问题的两种不同答案——明亮的值应该怎样被写下来。'], ['所以一款游戏交付一个场景，而每个玩家的屏幕都得到属于它自己的呈现。', '场景本身保持线性且不被截断，与电影路径留下它时完全一样。', '在标准显示器上，色调映射器把它呈现在标准范围之内。', '在HDR电视上，同一个场景打开来：高光朝着那块屏幕所支持的峰值攀升，而普通画面停留在它所属的位置。', '用户界面在明亮屏幕上停留在参考白上——清晰可读、稳定，不被周围的壮观景象拖着向上——而它之外的世界则可以自由地真正明亮。', '接下来：Unity中的SDR是什么？']]

PA = [['ਫਰਵਰੀ ਦੋ ਹਜ਼ਾਰ ਸਤਾਰਾਂ ਵਿੱਚ, ਅਨਰੀਅਲ ਇੰਜਣ 4.15 ਨੇ ਹਰ ਅਨਰੀਅਲ ਖੇਡ ਦੇ ਕੇਂਦਰ ਵਿੱਚ ਇੱਕ ਫਿਲਮ ਕਰਵ ਰੱਖਿਆ — ਅਤੇ ਉਸੇ ਸਮੇਂ ਚਮਕਦਾਰ ਨਿਕਾਸ ਵੀ ਬਣਾਏ।', 'ਫਰੇਮ ਦਾ ਰਸਤਾ ਫਿਲਮਿਕ ਟੋਨ ਮੈਪਰ ਵਿੱਚੋਂ ਲੰਘਦਾ ਸੀ, ਅਤੇ ਰਿਲੀਜ਼ ਨੋਟਸ ਨੇ ਸਟੈਂਡਰਡ ਸਕ੍ਰੀਨ ਤੋਂ ਪਰੇ ਰਸਤੇ ਤਿਆਰ ਕੀਤੇ: ਇੱਕ ਹਜ਼ਾਰ ਨਿਟਸ \'ਤੇ ਇੱਕ HDR ਪੇਸ਼ਕਾਰੀ, ਅਤੇ ਦੋ ਹਜ਼ਾਰ \'ਤੇ ਦੂਜੀ।', 'ਫਿਲਮਿਕ ਕਰਵ ਨੇ ਹਾਈਲਾਈਟਸ ਨੂੰ ਕੱਟਣ ਦੀ ਬਜਾਏ ਨਰਮੀ ਨਾਲ ਘਟਾਇਆ, ਅਤੇ ਚਮਕਦਾਰ ਰਸਤਿਆਂ ਨੇ ਮੰਨਿਆ ਕਿ ਡਿਸਪਲੇ ਉਸ ਫਾਲਤੂ ਥਾਂ ਦੀ ਵਰਤੋਂ ਕਰ ਸਕਦੇ ਹਨ ਜੋ ਕਰਵ ਬਚਾ ਰਿਹਾ ਸੀ।', 'SDR ਤਸਵੀਰ ਕਦੇ ਵੀ ਇੱਕੋ ਇੱਕ ਮੰਜ਼ਿਲ ਨਹੀਂ ਸੀ।', 'ਇਹ ਇੱਕ ਸੀਨ ਤੋਂ ਇੱਕ ਨਿਕਾਸ ਸੀ ਜਿਸ ਵਿੱਚ ਕਿਸੇ ਵੀ ਸਟੈਂਡਰਡ ਡਿਸਪਲੇ ਦੇ ਦਿਖਾ ਸਕਣ ਨਾਲੋਂ ਕਿਤੇ ਵੱਧ ਰੌਸ਼ਨੀ ਸੀ, ਅਤੇ ਬਾਕੀ ਨਿਕਾਸ ਸ਼ੁਰੂ ਤੋਂ ਹੀ ਯੋਜਨਾ \'ਤੇ ਬਣੇ ਹੋਏ ਸਨ, ਉਹਨਾਂ ਸਕ੍ਰੀਨਾਂ ਦੀ ਉਡੀਕ ਵਿੱਚ ਜੋ ਉਹਨਾਂ ਨੂੰ ਲੈ ਸਕਣ।'], ['ਉਸ ਵਾਅਦੇ ਨੂੰ ਚਾਲੂ ਕਰਨਾ ਸੈਟਿੰਗਾਂ ਦਾ ਮਾਮਲਾ ਹੈ, ਅਤੇ ਸੈਟਿੰਗਾਂ ਹਾਰਡਵੇਅਰ ਬਾਰੇ ਇਮਾਨਦਾਰ ਹਨ।', 'ਇੱਕ HDR ਆਉਟਪੁੱਟ ਸਵਿੱਚ ਚਮਕਦਾਰ ਆਉਟਪੁੱਟ ਨੂੰ ਚਾਲੂ ਕਰਦਾ ਹੈ।', 'ਇੱਕ ਆਉਟਪੁੱਟ ਡਿਵਾਈਸ ਸੈਟਿੰਗ ਦੱਸਦੀ ਹੈ ਕਿ ਕਿਸ ਕਿਸਮ ਦਾ ਚਮਕਦਾਰ ਸਿਗਨਲ ਭੇਜਣਾ ਹੈ, ਅਤੇ ਇੱਕ ਰੰਗ ਗੈਮਟ ਸੈਟਿੰਗ ਦੱਸਦੀ ਹੈ ਕਿ ਰੰਗ ਕਿੰਨੇ ਚੌੜੇ ਜਾ ਸਕਦੇ ਹਨ।', 'ਉਹ ਹਿੱਸਾ ਉਹਨਾਂ ਦੇ ਪਿੱਛੇ ਹੈ ਜੋ ਵਾਅਦੇ ਨੂੰ ਯਥਾਰਥਕ ਰੱਖਦਾ ਹੈ: ਖੇਡ ਉਪਭੋਗਤਾ ਸੈਟਿੰਗਾਂ ਬੇਨਤੀ ਦੀ ਸਿਰਫ਼ ਪਾਲਣਾ ਨਹੀਂ ਕਰਦੀਆਂ।', 'ਉਹ ਇਸ ਨੂੰ ਸਭ ਤੋਂ ਨੇੜਲੇ ਮੇਲ ਤੱਕ ਸੀਮਤ ਕਰ ਦਿੰਦੀਆਂ ਹਨ ਜਿਸ ਦਾ ਜੁੜਿਆ ਡਿਸਪਲੇ ਸੱਚਮੁੱਚ ਸਮਰਥਨ ਕਰਦਾ ਹੈ।', 'ਸਕ੍ਰੀਨ ਦੇ ਕਰ ਸਕਣ ਨਾਲੋਂ ਵੱਧ ਮੰਗੋ, ਅਤੇ ਇੰਜਣ ਉਸ ਨਾਲ ਸੰਤੁਸ਼ਟ ਹੋ ਜਾਂਦਾ ਹੈ ਜੋ ਸਕ੍ਰੀਨ ਇਮਾਨਦਾਰੀ ਨਾਲ ਦਿਖਾ ਸਕਦੀ ਹੈ, ਕੋਈ ਅਜਿਹਾ ਸਿਗਨਲ ਭੇਜਣ ਦੀ ਬਜਾਏ ਜਿਸ ਦੀ ਉਹ ਵਰਤੋਂ ਨਹੀਂ ਕਰ ਸਕਦੀ।'], ['ਆਉਟਪੁੱਟ ਡਿਵਾਈਸ ਸੈਟਿੰਗ ਉਸ ਚਮਕਦਾਰ ਸਿਗਨਲ ਲਈ ਦੋ ਏਨਕੋਡਿੰਗ ਪੇਸ਼ ਕਰਦੀ ਹੈ, ਅਤੇ ਉਹ ਇਸ ਬਾਰੇ ਅਸਹਿਮਤ ਹਨ ਕਿ ਇੱਕ ਨੰਬਰ ਦਾ ਕੀ ਅਰਥ ਹੈ।', 'ਪਹਿਲੀ ST 2084 ਹੈ: PQ ਕਰਵ, Rec. 2020 ਪ੍ਰਾਇਮਰੀਆਂ ਨਾਲ — ਇੱਕ ਸੰਪੂਰਨ ਏਨਕੋਡਿੰਗ, ਜਿੱਥੇ ਹਰ ਕੋਡ ਮੁੱਲ ਰੌਸ਼ਨੀ ਦੀ ਇੱਕ ਨਿਸ਼ਚਿਤ ਮਾਤਰਾ ਲਈ ਖੜ੍ਹਾ ਹੈ, ਇੱਕ ਜਾਣੇ ਸਿਖਰ ਵੱਲ ਨਿਸ਼ਾਨਾ ਰੱਖ ਕੇ।', 'ਦੂਜੀ ਉਹ scRGB ਹੈ ਜਿਸ ਨੂੰ ਲੜੀ ਸਵੈਪਚੇਨ \'ਤੇ ਮਿਲੀ ਸੀ: ਲੀਨੀਅਰ ਫਲੋਟਿੰਗ ਪੁਆਇੰਟ, ਕੋਈ ਕਰਵ ਬਿਲਕੁਲ ਨਹੀਂ, ਮੁੱਲ ਸਿੱਧੇ ਇੱਕ ਤੋਂ ਪਰੇ ਜਾਂਦੇ ਹੋਏ, ਸੀਨ ਦਾ ਆਪਣਾ ਹਿਸਾਬ ਸਕ੍ਰੀਨ ਤੱਕ ਲਿਜਾਇਆ ਗਿਆ।', 'ਇੱਕ ਰੌਸ਼ਨੀ ਨੂੰ ਇੱਕ ਪੈਮਾਨੇ \'ਤੇ ਇੱਕ ਪਤੇ ਵਜੋਂ ਏਨਕੋਡ ਕਰਦੀ ਹੈ।', 'ਦੂਜੀ ਨੰਬਰ ਆਪ ਹੀ ਸੌਂਪ ਦਿੰਦੀ ਹੈ।', 'ਕੋਈ ਵੀ ਸਟੈਂਡਰਡ ਸਿਗਨਲ ਦਾ ਚੌੜਾ ਸੰਸਕਰਣ ਨਹੀਂ ਹੈ: ਦੋਵੇਂ ਇੱਕੋ ਸਵਾਲ ਦੇ ਵੱਖਰੇ ਜਵਾਬ ਹਨ — ਚਮਕਦਾਰ ਮੁੱਲ ਕਿਵੇਂ ਲਿਖੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ।'], ['ਇਸ ਲਈ ਇੱਕ ਖੇਡ ਇੱਕ ਸੀਨ ਭੇਜਦੀ ਹੈ, ਅਤੇ ਹਰ ਖਿਡਾਰੀ ਦੀ ਸਕ੍ਰੀਨ ਨੂੰ ਉਸ ਦੀ ਆਪਣੀ ਪੇਸ਼ਕਾਰੀ ਮਿਲਦੀ ਹੈ।', 'ਸੀਨ ਆਪ ਲੀਨੀਅਰ ਅਤੇ ਬਿਨਾਂ ਕੱਟਿਆ ਰਹਿੰਦਾ ਹੈ, ਬਿਲਕੁਲ ਜਿਵੇਂ ਫਿਲਮਿਕ ਰਸਤੇ ਨੇ ਇਸ ਨੂੰ ਛੱਡਿਆ ਸੀ।', 'ਇੱਕ ਸਟੈਂਡਰਡ ਮਾਨੀਟਰ \'ਤੇ, ਟੋਨ ਮੈਪਰ ਇਸ ਨੂੰ ਸਟੈਂਡਰਡ ਰੇਂਜ ਦੇ ਅੰਦਰ ਪੇਸ਼ ਕਰਦਾ ਹੈ।', 'ਇੱਕ HDR ਟੈਲੀਵਿਜ਼ਨ \'ਤੇ, ਉਹੀ ਸੀਨ ਖੁੱਲ੍ਹ ਜਾਂਦਾ ਹੈ: ਹਾਈਲਾਈਟਸ ਉਸ ਸਿਖਰ ਵੱਲ ਚੜ੍ਹਦੇ ਹਨ ਜਿਸ ਦਾ ਉਹ ਸਕ੍ਰੀਨ ਸਮਰਥਨ ਕਰਦੀ ਹੈ, ਜਦੋਂ ਕਿ ਆਮ ਤਸਵੀਰ ਉੱਥੇ ਹੀ ਰਹਿੰਦੀ ਹੈ ਜਿੱਥੇ ਉਸ ਨੂੰ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।', 'ਉਪਭੋਗਤਾ ਇੰਟਰਫੇਸ ਚਮਕਦਾਰ ਸਕ੍ਰੀਨਾਂ \'ਤੇ ਹਵਾਲਾ ਚਿੱਟੇ \'ਤੇ ਰਹਿੰਦਾ ਹੈ — ਪੜ੍ਹਨਯੋਗ, ਸਥਿਰ, ਆਪਣੇ ਆਲੇ-ਦੁਆਲੇ ਦੇ ਤਮਾਸ਼ੇ ਦੁਆਰਾ ਉੱਪਰ ਨਹੀਂ ਖਿੱਚਿਆ ਜਾਂਦਾ — ਜਦੋਂ ਕਿ ਉਸ ਤੋਂ ਪਰੇ ਦੀ ਦੁਨੀਆ ਸੱਚਮੁੱਚ ਚਮਕਦਾਰ ਹੋਣ ਲਈ ਸੁਤੰਤਰ ਹੈ।', 'ਅੱਗੇ: Unity ਵਿੱਚ SDR ਕੀ ਹੈ?']]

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
        with open(os.path.join(SUBS, f"unreal-engine-hdr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "unreal-engine-hdr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Promised in Twenty Seventeen', 2: 'Turning On the Bright Output', 3: 'Two Encodings for Bright', 4: "One Scene, Every Player's Screen"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is HDR in Unreal Engine? ({NAMES[lang]})",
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
