"""Subtitles for the SDR in Unity episode — What is SDR in Unity?

Created Dec 30, 2026, with the episode (Ep168 of the 172-episode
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

Outputs: subtitles/unity-sdr.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/unity-sdr.en.studio.srt (English, pre-shifted by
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


# SDR in Unity (Ep168) subtitle translations — sentence-aligned
# to the English beats (6/8/10/5). Machine drafts for owner review.
FR = [["Tout projet Unity porte un réglage qui décide discrètement si ses couleurs sont justes, et ce n'est pas un curseur dans le panneau d'éclairage.", "Il se trouve dans les réglages Player, sous Other Settings, dans la section Rendering, et il s'appelle Color Space.", "Il offre exactement deux choix : Linear, et Gamma.", "Choisissez-en un, et vous avez dit au moteur comment lire chaque texture, comment faire ses calculs d'éclairage, et comment mélanger chaque lumière et chaque surface transparente qui se superposent dans le projet.", "Il s'applique à tout le projet, avant même qu'une seule image soit dessinée, et le changer réinterprète les mêmes ressources autrement.", "Rares sont les interrupteurs uniques, dans n'importe quel outil, qui portent autant de conséquences."], ["En Linear, le moteur fonctionne comme la lumière fonctionne.", "Les textures sont peintes et photographiées en espace gamma, où les nombres stockés sont compressés pour l'affichage.", "À l'entrée, le matériel graphique les décode, par son échantillonneur sRGB, pour les ramener à des valeurs proportionnelles à la lumière.", "L'éclairage, l'ombrage et le mélange se font ensuite dans cet espace linéaire, où l'arithmétique est honnête : additionnez deux lumières, et la luminosité s'additionne.", "Le mélange est linéaire lui aussi, donc les transparences et les lueurs qui se superposent se mélangent comme la lumière se mélange.", "En Gamma, aucun de ce décodage n'a lieu.", "Les valeurs sont utilisées exactement telles qu'elles sont stockées, pourtant les calculs des shaders les traitent toujours comme si elles étaient linéaires.", "La même scène est éclairée et mélangée dans un espace non linéaire, et elle a l'air différente — pas simplement cassée, mais systématiquement différente, surtout là où les lumières se superposent."], ["Linear ne fonctionne que si le moteur sait quelles textures décoder, et ce savoir vit une texture à la fois, dans les réglages d'importation.", "Chaque texture porte une case à cocher étiquetée sRGB, Color Texture.", "Laissez-la cochée, le défaut pour la couleur, et l'échantillonneur décode cette texture à l'entrée.", "Décochez-la, et la texture contourne entièrement l'échantillonneur : ses valeurs passent brutes, intactes.", "Ce contournement n'est pas une exception ; c'est tout l'intérêt pour les données.", "Une carte de normales, une carte de rugosité, un masque — aucun de ceux-ci n'est de la couleur.", "Leurs nombres décrivent une direction, ou une surface, ou une couverture, et les décoder les corromprait.", "La couleur passe par la porte et est convertie.", "Les données la contournent.", "Une petite case à cocher, par texture, garde qui est qui."], ["Travailler en linéaire crée un problème à l'autre bout, parce qu'aucun écran ordinaire n'affiche directement les valeurs linéaires.", "Unity conserve donc le résultat rendu en virgule flottante, où les valeurs lumineuses peuvent dépasser un sans écrêtage, et ne convertit qu'une fois, tout à la fin, en revenant vers l'affichage.", "Dans les pipelines de rendu, cette dernière conversion est façonnée par le tonemapping, et les pipelines offrent des options nommées pour elle, parmi elles Neutral et ACES, chacune repliant la large plage vers le bas dans ce qu'un écran SDR peut afficher.", "Décoder à l'entrée, travailler en linéaire, convertir une fois à la sortie : voilà tout le marché du SDR dans Unity.", "Ensuite, ce qui se passe quand l'écran lui-même peut en montrer davantage : Qu'est-ce que le HDR dans Unity ?"]]

ES = [["Cada proyecto de Unity lleva un ajuste que decide en silencio si sus colores son correctos, y no es un control deslizante en el panel de iluminación.", "Se encuentra en los ajustes de Player, bajo Other Settings, en la sección Rendering, y se llama Color Space.", "Ofrece exactamente dos opciones: Linear y Gamma.", "Elige una, y le has dicho al motor cómo leer cada textura, cómo hacer sus cálculos de iluminación y cómo mezclar cada luz y cada superficie transparente que se superpongan en el proyecto.", "Abarca todo el proyecto, se aplica antes de que se dibuje un solo fotograma, y cambiarlo reinterpreta los mismos recursos de otra manera.", "Pocos interruptores únicos en cualquier herramienta conllevan tanta consecuencia."], ["En Linear, el motor funciona como funciona la luz.", "Las texturas se pintan y se fotografían en espacio gamma, donde los números almacenados están comprimidos para su visualización.", "A la entrada, el hardware gráfico las decodifica, a través de su muestreador sRGB, de vuelta a valores proporcionales a la luz.", "La iluminación, el sombreado y la mezcla ocurren entonces en ese espacio lineal, donde la aritmética es honesta: suma dos luces, y el brillo se suma.", "La mezcla también es lineal, así que las transparencias y los resplandores superpuestos se mezclan como se mezcla la luz.", "En Gamma, no ocurre nada de esa decodificación.", "Los valores se usan exactamente como están almacenados, pero los cálculos de los shaders los siguen tratando como si fueran lineales.", "La misma escena se ilumina y se mezcla en un espacio no lineal, y se ve diferente — no simplemente rota, sino sistemáticamente diferente, sobre todo donde las luces se superponen."], ["Linear solo funciona si el motor sabe qué texturas decodificar, y ese conocimiento vive de textura en textura, en los ajustes de importación.", "Cada textura lleva una casilla etiquetada sRGB, Color Texture.", "Déjala marcada, el valor predeterminado para el color, y el muestreador decodifica esa textura a la entrada.", "Desmárcala, y la textura evita el muestreador por completo: sus valores pasan en bruto, intactos.", "Esa omisión no es una excepción; es todo el sentido para los datos.", "Un mapa de normales, un mapa de rugosidad, una máscara — ninguno de ellos es color.", "Sus números describen dirección, o superficie, o cobertura, y decodificarlos los corrompería.", "El color pasa por la puerta y se convierte.", "Los datos la rodean.", "Una pequeña casilla, por textura, vigila cuál es cuál."], ["Trabajar en lineal crea un problema en el otro extremo, porque ninguna pantalla ordinaria muestra los valores lineales directamente.", "Así que Unity mantiene el resultado renderizado en coma flotante, donde los valores brillantes pueden pasar de uno sin recortarse, y convierte solo una vez, al final del todo, de vuelta hacia la pantalla.", "En las canalizaciones de renderizado, esa última conversión está moldeada por el tonemapping, y las canalizaciones ofrecen opciones con nombre para ella, entre ellas Neutral y ACES, cada una reduciendo el amplio rango hasta lo que una pantalla SDR puede mostrar.", "Decodificar a la entrada, trabajar en lineal, convertir una vez a la salida: ese es todo el trato del SDR en Unity.", "A continuación, qué pasa cuando la propia pantalla puede mostrar más: ¿Qué es el HDR en Unity?"]]

IT = [["Ogni progetto Unity porta con sé un'impostazione che decide in silenzio se i suoi colori sono giusti, e non è un cursore nel pannello dell'illuminazione.", "Si trova nelle impostazioni Player, sotto Other Settings, nella sezione Rendering, e si chiama Color Space.", "Offre esattamente due scelte: Linear e Gamma.", "Scegline una, e hai detto al motore come leggere ogni texture, come fare i suoi calcoli di illuminazione e come fondere ogni luce e ogni superficie trasparente che si sovrappongono nel progetto.", "Vale per l'intero progetto, si applica prima che venga disegnato un solo fotogramma, e cambiarla reinterpreta le stesse risorse in modo diverso.", "Pochi singoli interruttori in qualsiasi strumento portano tanta conseguenza."], ["In Linear, il motore funziona come funziona la luce.", "Le texture sono dipinte e fotografate nello spazio gamma, dove i numeri memorizzati sono compressi per la visualizzazione.", "In entrata, l'hardware grafico le decodifica, attraverso il suo campionatore sRGB, riportandole a valori proporzionali alla luce.", "Illuminazione, ombreggiatura e fusione avvengono poi in quello spazio lineare, dove l'aritmetica è onesta: somma due luci, e la luminosità si somma.", "Anche la fusione è lineare, quindi le trasparenze e i bagliori sovrapposti si mescolano come si mescola la luce.", "In Gamma, nessuna di quella decodifica avviene.", "I valori vengono usati esattamente come sono memorizzati, eppure i calcoli degli shader li trattano ancora come se fossero lineari.", "La stessa scena viene illuminata e fusa in uno spazio non lineare, e ha un aspetto diverso — non semplicemente rotto, ma sistematicamente diverso, soprattutto dove le luci si sovrappongono."], ["Linear funziona solo se il motore sa quali texture decodificare, e quella conoscenza vive una texture alla volta, nelle impostazioni di importazione.", "Ogni texture porta una casella etichettata sRGB, Color Texture.", "Lasciala spuntata, l'impostazione predefinita per il colore, e il campionatore decodifica quella texture in entrata.", "Togli la spunta, e la texture aggira del tutto il campionatore: i suoi valori passano grezzi, intatti.", "Quell'aggiramento non è un'eccezione; è l'intero senso, per i dati.", "Una mappa delle normali, una mappa di rugosità, una maschera — nessuna di queste è colore.", "I loro numeri descrivono direzione, o superficie, o copertura, e decodificarli li corromperebbe.", "Il colore passa dalla porta e viene convertito.", "I dati le girano intorno.", "Una piccola casella, per texture, sorveglia chi è chi."], ["Lavorare in lineare crea un problema all'estremità opposta, perché nessuno schermo ordinario mostra direttamente i valori lineari.", "Così Unity conserva il risultato renderizzato in virgola mobile, dove i valori luminosi possono superare l'uno senza essere tagliati, e converte una sola volta, proprio alla fine, tornando verso il display.", "Nelle pipeline di rendering, quell'ultima conversione è modellata dal tonemapping, e le pipeline offrono opzioni con nome per essa, tra cui Neutral e ACES, ciascuna ripiegando l'ampia gamma fino a ciò che uno schermo SDR può mostrare.", "Decodificare in entrata, lavorare in lineare, convertire una volta in uscita: è tutto qui l'accordo SDR in Unity.", "Poi, che cosa succede quando lo schermo stesso può mostrare di più: Che cos'è l'HDR in Unity?"]]

PT_BR = [["Todo projeto Unity carrega uma configuração que decide silenciosamente se suas cores estão certas, e não é um controle deslizante no painel de iluminação.", "Ela fica nas configurações do Player, em Other Settings, na seção Rendering, e se chama Color Space.", "Ela oferece exatamente duas escolhas: Linear e Gamma.", "Escolha uma, e você disse ao motor como ler cada textura, como fazer suas contas de iluminação e como misturar cada luz e cada superfície transparente que se sobreponham no projeto.", "Ela vale para o projeto inteiro, se aplica antes de qualquer quadro ser desenhado, e mudá-la reinterpreta os mesmos recursos de outro jeito.", "Poucos interruptores únicos em qualquer ferramenta carregam tanta consequência."], ["Em Linear, o motor funciona do jeito que a luz funciona.", "As texturas são pintadas e fotografadas no espaço gama, onde os números armazenados são comprimidos para exibição.", "Na entrada, o hardware gráfico as decodifica, pelo seu amostrador sRGB, de volta a valores proporcionais à luz.", "Iluminação, sombreamento e mistura acontecem então nesse espaço linear, onde a aritmética é honesta: some duas luzes, e o brilho soma.", "A mistura também é linear, então transparências e brilhos sobrepostos se misturam do jeito que a luz se mistura.", "Em Gamma, nada dessa decodificação acontece.", "Os valores são usados exatamente como armazenados, mas as contas dos shaders ainda os tratam como se fossem lineares.", "A mesma cena é iluminada e misturada num espaço não linear, e fica diferente — não simplesmente quebrada, mas sistematicamente diferente, especialmente onde as luzes se sobrepõem."], ["O Linear só funciona se o motor souber quais texturas decodificar, e esse conhecimento mora textura por textura, nas configurações de importação.", "Cada textura carrega uma caixa de seleção rotulada sRGB, Color Texture.", "Deixe-a marcada, o padrão para cor, e o amostrador decodifica essa textura na entrada.", "Desmarque-a, e a textura desvia do amostrador por completo: seus valores passam crus, intocados.", "Esse desvio não é uma exceção; é todo o sentido para os dados.", "Um mapa de normais, um mapa de rugosidade, uma máscara — nenhum deles é cor.", "Os números deles descrevem direção, ou superfície, ou cobertura, e decodificá-los os corromperia.", "A cor passa pela porta e é convertida.", "Os dados dão a volta nela.", "Uma caixinha, por textura, guarda qual é qual."], ["Trabalhar em linear cria um problema na outra ponta, porque nenhuma tela comum mostra valores lineares diretamente.", "Então o Unity guarda o resultado renderizado em ponto flutuante, onde valores brilhantes podem passar de um sem cortar, e converte só uma vez, bem no final, de volta para a tela.", "Nos pipelines de renderização, essa última conversão é moldada pelo tonemapping, e os pipelines oferecem opções nomeadas para ela, entre elas Neutral e ACES, cada uma dobrando a faixa ampla para baixo até o que uma tela SDR consegue mostrar.", "Decodificar na entrada, trabalhar em linear, converter uma vez na saída: esse é todo o acordo do SDR no Unity.", "A seguir, o que acontece quando a própria tela consegue mostrar mais: O que é o HDR no Unity?"]]

PT_PT = [["Todos os projectos Unity trazem uma definição que decide discretamente se as suas cores estão certas, e não é um cursor no painel de iluminação.", "Encontra-se nas definições do Player, em Other Settings, na secção Rendering, e chama-se Color Space.", "Oferece exactamente duas escolhas: Linear e Gamma.", "Escolha-se uma, e disse-se ao motor como ler cada textura, como fazer os seus cálculos de iluminação e como misturar cada luz e cada superfície transparente que se sobreponham no projecto.", "Aplica-se a todo o projecto, antes de ser desenhado um único fotograma, e alterá-la reinterpreta os mesmos recursos de outra forma.", "Poucos interruptores únicos, em qualquer ferramenta, acarretam tanta consequência."], ["Em Linear, o motor funciona da forma como a luz funciona.", "As texturas são pintadas e fotografadas no espaço gama, onde os números armazenados estão comprimidos para exibição.", "À entrada, o hardware gráfico descodifica-as, através do seu amostrador sRGB, de volta a valores proporcionais à luz.", "A iluminação, o sombreamento e a mistura fazem-se então nesse espaço linear, onde a aritmética é honesta: somem-se duas luzes, e o brilho soma-se.", "A mistura também é linear, pelo que as transparências e os brilhos sobrepostos se misturam da forma como a luz se mistura.", "Em Gamma, nada dessa descodificação acontece.", "Os valores são utilizados exactamente como estão armazenados, mas os cálculos dos shaders continuam a tratá-los como se fossem lineares.", "A mesma cena é iluminada e misturada num espaço não linear, e fica diferente — não simplesmente avariada, mas sistematicamente diferente, sobretudo onde as luzes se sobrepõem."], ["O Linear só funciona se o motor souber que texturas descodificar, e esse conhecimento vive textura a textura, nas definições de importação.", "Cada textura traz uma caixa de verificação rotulada sRGB, Color Texture.", "Deixe-a assinalada, a predefinição para a cor, e o amostrador descodifica essa textura à entrada.", "Desmarque-a, e a textura contorna por completo o amostrador: os seus valores passam em bruto, intocados.", "Esse contorno não é uma excepção; é todo o sentido para os dados.", "Um mapa de normais, um mapa de rugosidade, uma máscara — nenhum deles é cor.", "Os seus números descrevem direcção, ou superfície, ou cobertura, e descodificá-los corrompê-los-ia.", "A cor passa pela porta e é convertida.", "Os dados contornam-na.", "Uma caixinha, por textura, guarda qual é qual."], ["Trabalhar em linear cria um problema na outra extremidade, porque nenhum ecrã comum mostra directamente os valores lineares.", "Por isso, o Unity guarda o resultado renderizado em vírgula flutuante, onde os valores brilhantes podem passar de um sem cortarem, e converte apenas uma vez, mesmo no fim, de volta para o ecrã.", "Nas linhas de renderização, essa última conversão é moldada pelo tonemapping, e as linhas oferecem opções com nome para ela, entre elas Neutral e ACES, cada uma dobrando a gama ampla para baixo até ao que um ecrã SDR consegue mostrar.", "Descodificar à entrada, trabalhar em linear, converter uma vez à saída: é esse todo o acordo do SDR no Unity.", "Segue-se o que acontece quando o próprio ecrã consegue mostrar mais: O que é o HDR no Unity?"]]

ZH = [["每个 Unity 项目都带着一个设置，它悄悄决定着项目的颜色对不对，而它不是照明面板里的一个滑块。", "它位于 Player 设置中，在 Other Settings 之下、Rendering 部分里，它的名字叫 Color Space。", "它只提供恰好两个选择：Linear 和 Gamma。", "选定一个，你就已经告诉了引擎该如何读取每一张纹理、如何进行光照运算，以及如何混合项目中每一盏重叠的灯光和每一个透明表面。", "它作用于整个项目，在画出第一帧之前就已生效，而改动它会让同样的资产被重新解读成另一种样子。", "在任何工具里，都很少有单个开关能担起这么大的后果。"], ["在 Linear 下，引擎按照光本身的方式工作。", "纹理是在伽马空间里绘制和拍摄的，在那里，存储的数字是为显示而压缩过的。", "在输入时，图形硬件通过它的 sRGB 采样器把它们解码回来，变回与光成比例的值。", "然后，光照、着色和混合都发生在那个线性空间里，在那里算术是诚实的：把两盏灯相加，亮度就会相加。", "混合也是线性的，所以重叠的透明物和光晕会像光那样混合。", "在 Gamma 下，这一切解码都不会发生。", "这些值被原封不动地按存储的样子使用，然而着色器的运算仍然把它们当作线性的来对待。", "同一个场景在一个非线性空间里被照亮和混合，它看起来就不一样了——不是简单地坏掉了，而是系统性地不一样，尤其是在灯光重叠的地方。"], ["Linear 只有在引擎知道该解码哪些纹理时才行得通，而这份知识一张纹理一张纹理地住在导入设置里。", "每张纹理都带着一个标着 sRGB, Color Texture 的复选框。", "让它保持勾选——这是颜色的默认设置——采样器就会在输入时解码那张纹理。", "取消勾选它，纹理就会完全绕过采样器：它的值原封不动地、未经触碰地通过。", "这种绕行不是例外；对于数据来说，它正是全部意义所在。", "一张法线贴图、一张粗糙度贴图、一张遮罩——它们没有一个是颜色。", "它们的数字描述的是方向、或表面、或覆盖范围，把它们解码会把它们毁掉。", "颜色穿过那扇门，并被转换。", "数据则绕着它走。", "一个小小的复选框，按每张纹理各管一个，守着谁是谁。"], ["在线性空间里工作会在另一端制造一个问题，因为没有一块普通屏幕会直接显示线性值。", "所以 Unity 把渲染结果保存在浮点数里，在那里，明亮的值可以越过一而不被截断，并且只在最后的最后转换一次，回到显示的方向。", "在渲染管线里，这最后一次转换由色调映射塑造，而各条管线为它提供了带名字的选项，其中包括 Neutral 和 ACES，每一个都把宽广的范围滚落到一块 SDR 屏幕所能显示的范围之内。", "在输入时解码，在线性中工作，在输出时转换一次：这就是 Unity 中 SDR 的全部交易。", "接下来，当屏幕本身能显示更多时会发生什么：Unity 中的 HDR 是什么？"]]

PA = [["ਹਰ Unity ਪ੍ਰੋਜੈਕਟ ਵਿੱਚ ਇੱਕ ਸੈਟਿੰਗ ਹੁੰਦੀ ਹੈ ਜੋ ਚੁੱਪ-ਚਾਪ ਤੈਅ ਕਰਦੀ ਹੈ ਕਿ ਇਸ ਦੇ ਰੰਗ ਸਹੀ ਹਨ ਜਾਂ ਨਹੀਂ, ਅਤੇ ਇਹ ਲਾਈਟਿੰਗ ਪੈਨਲ ਵਿੱਚ ਕੋਈ ਸਲਾਈਡਰ ਨਹੀਂ ਹੈ।", "ਇਹ Player ਸੈਟਿੰਗਾਂ ਵਿੱਚ, Other Settings ਦੇ ਹੇਠਾਂ, Rendering ਸੈਕਸ਼ਨ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ, ਅਤੇ ਇਸ ਨੂੰ Color Space ਕਿਹਾ ਜਾਂਦਾ ਹੈ।", "ਇਹ ਬਿਲਕੁਲ ਦੋ ਵਿਕਲਪ ਦਿੰਦੀ ਹੈ: Linear, ਅਤੇ Gamma।", "ਇੱਕ ਚੁਣ ਲਓ, ਅਤੇ ਤੁਸੀਂ ਇੰਜਣ ਨੂੰ ਦੱਸ ਦਿੱਤਾ ਹੈ ਕਿ ਹਰ ਟੈਕਸਚਰ ਨੂੰ ਕਿਵੇਂ ਪੜ੍ਹਨਾ ਹੈ, ਆਪਣੀ ਲਾਈਟਿੰਗ ਗਣਨਾ ਕਿਵੇਂ ਕਰਨੀ ਹੈ, ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਲਈ ਹਰ ਓਵਰਲੈਪਿੰਗ ਰੋਸ਼ਨੀ ਅਤੇ ਪਾਰਦਰਸ਼ੀ ਸਤਹ ਨੂੰ ਕਿਵੇਂ ਮਿਲਾਉਣਾ ਹੈ।", "ਇਹ ਪੂਰੇ ਪ੍ਰੋਜੈਕਟ 'ਤੇ ਲਾਗੂ ਹੁੰਦੀ ਹੈ, ਇੱਕ ਫਰੇਮ ਬਣਨ ਤੋਂ ਪਹਿਲਾਂ ਲਾਗੂ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਇਸ ਨੂੰ ਬਦਲਣ ਨਾਲ ਉਹੀ ਸੰਪਤੀਆਂ ਦੀ ਵਿਆਖਿਆ ਵੱਖਰੇ ਢੰਗ ਨਾਲ ਹੁੰਦੀ ਹੈ।", "ਕਿਸੇ ਵੀ ਟੂਲ ਵਿੱਚ ਬਹੁਤ ਘੱਟ ਇਕੱਲੇ ਸਵਿੱਚ ਇੰਨਾ ਵੱਡਾ ਨਤੀਜਾ ਰੱਖਦੇ ਹਨ।"], ["Linear ਵਿੱਚ, ਇੰਜਣ ਉਸੇ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦਾ ਹੈ ਜਿਵੇਂ ਰੋਸ਼ਨੀ ਕੰਮ ਕਰਦੀ ਹੈ।", "ਟੈਕਸਚਰ ਗਾਮਾ ਸਪੇਸ ਵਿੱਚ ਪੇਂਟ ਅਤੇ ਫੋਟੋਗ੍ਰਾਫ਼ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਜਿੱਥੇ ਸਟੋਰ ਕੀਤੇ ਨੰਬਰ ਡਿਸਪਲੇ ਲਈ ਸੰਕੁਚਿਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।", "ਅੰਦਰ ਆਉਂਦੇ ਸਮੇਂ, ਗ੍ਰਾਫਿਕਸ ਹਾਰਡਵੇਅਰ ਉਹਨਾਂ ਨੂੰ, ਆਪਣੇ sRGB ਸੈਂਪਲਰ ਰਾਹੀਂ, ਰੋਸ਼ਨੀ ਦੇ ਅਨੁਪਾਤੀ ਮੁੱਲਾਂ ਵਿੱਚ ਵਾਪਸ ਡੀਕੋਡ ਕਰਦਾ ਹੈ।", "ਫਿਰ ਲਾਈਟਿੰਗ, ਸ਼ੇਡਿੰਗ ਅਤੇ ਬਲੈਂਡਿੰਗ ਉਸ ਲੀਨੀਅਰ ਸਪੇਸ ਵਿੱਚ ਹੁੰਦੇ ਹਨ, ਜਿੱਥੇ ਹਿਸਾਬ ਇਮਾਨਦਾਰ ਹੁੰਦਾ ਹੈ: ਦੋ ਰੋਸ਼ਨੀਆਂ ਜੋੜੋ, ਅਤੇ ਚਮਕ ਜੁੜ ਜਾਂਦੀ ਹੈ।", "ਬਲੈਂਡਿੰਗ ਵੀ ਲੀਨੀਅਰ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਓਵਰਲੈਪਿੰਗ ਪਾਰਦਰਸ਼ਤਾਵਾਂ ਅਤੇ ਚਮਕਾਂ ਉਸੇ ਤਰ੍ਹਾਂ ਮਿਲਦੀਆਂ ਹਨ ਜਿਵੇਂ ਰੋਸ਼ਨੀ ਮਿਲਦੀ ਹੈ।", "Gamma ਵਿੱਚ, ਉਹ ਡੀਕੋਡਿੰਗ ਬਿਲਕੁਲ ਨਹੀਂ ਹੁੰਦੀ।", "ਮੁੱਲ ਬਿਲਕੁਲ ਉਸੇ ਤਰ੍ਹਾਂ ਵਰਤੇ ਜਾਂਦੇ ਹਨ ਜਿਵੇਂ ਸਟੋਰ ਕੀਤੇ ਗਏ ਹਨ, ਫਿਰ ਵੀ ਸ਼ੇਡਰ ਗਣਨਾ ਉਹਨਾਂ ਨਾਲ ਅਜੇ ਵੀ ਇਸ ਤਰ੍ਹਾਂ ਵਰਤਾਓ ਕਰਦੀ ਹੈ ਜਿਵੇਂ ਉਹ ਲੀਨੀਅਰ ਹੋਣ।", "ਉਹੀ ਸੀਨ ਇੱਕ ਗੈਰ-ਲੀਨੀਅਰ ਸਪੇਸ ਵਿੱਚ ਰੋਸ਼ਨ ਅਤੇ ਮਿਲਾਇਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਇਹ ਵੱਖਰਾ ਦਿਖਦਾ ਹੈ — ਸਿਰਫ਼ ਟੁੱਟਿਆ ਹੋਇਆ ਨਹੀਂ, ਸਗੋਂ ਵਿਵਸਥਿਤ ਤੌਰ 'ਤੇ ਵੱਖਰਾ, ਖਾਸ ਕਰਕੇ ਜਿੱਥੇ ਰੋਸ਼ਨੀਆਂ ਓਵਰਲੈਪ ਕਰਦੀਆਂ ਹਨ।"], ["Linear ਤਾਂ ਹੀ ਕੰਮ ਕਰਦਾ ਹੈ ਜੇ ਇੰਜਣ ਨੂੰ ਪਤਾ ਹੋਵੇ ਕਿ ਕਿਹੜੇ ਟੈਕਸਚਰ ਡੀਕੋਡ ਕਰਨੇ ਹਨ, ਅਤੇ ਉਹ ਜਾਣਕਾਰੀ ਇੱਕ-ਇੱਕ ਟੈਕਸਚਰ ਕਰਕੇ, ਇੰਪੋਰਟ ਸੈਟਿੰਗਾਂ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ।", "ਹਰ ਟੈਕਸਚਰ 'ਤੇ sRGB, Color Texture ਲੇਬਲ ਵਾਲਾ ਇੱਕ ਚੈੱਕਬਾਕਸ ਹੁੰਦਾ ਹੈ।", "ਇਸ ਨੂੰ ਚੈੱਕ ਰੱਖੋ, ਰੰਗ ਲਈ ਡਿਫਾਲਟ, ਅਤੇ ਸੈਂਪਲਰ ਉਸ ਟੈਕਸਚਰ ਨੂੰ ਅੰਦਰ ਆਉਂਦੇ ਸਮੇਂ ਡੀਕੋਡ ਕਰਦਾ ਹੈ।", "ਇਸ ਨੂੰ ਹਟਾ ਦਿਓ, ਅਤੇ ਟੈਕਸਚਰ ਸੈਂਪਲਰ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬਾਈਪਾਸ ਕਰ ਦਿੰਦਾ ਹੈ: ਇਸ ਦੇ ਮੁੱਲ ਕੱਚੇ, ਅਛੂਤੇ ਲੰਘ ਜਾਂਦੇ ਹਨ।", "ਉਹ ਬਾਈਪਾਸ ਕੋਈ ਅਪਵਾਦ ਨਹੀਂ ਹੈ; ਡਾਟਾ ਲਈ ਇਹੀ ਸਾਰਾ ਮਕਸਦ ਹੈ।", "ਇੱਕ ਨਾਰਮਲ ਮੈਪ, ਇੱਕ ਰਫ਼ਨੈੱਸ ਮੈਪ, ਇੱਕ ਮਾਸਕ — ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਰੰਗ ਨਹੀਂ ਹੈ।", "ਉਹਨਾਂ ਦੇ ਨੰਬਰ ਦਿਸ਼ਾ, ਜਾਂ ਸਤਹ, ਜਾਂ ਕਵਰੇਜ ਦਾ ਵਰਣਨ ਕਰਦੇ ਹਨ, ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਡੀਕੋਡ ਕਰਨਾ ਉਹਨਾਂ ਨੂੰ ਖਰਾਬ ਕਰ ਦੇਵੇਗਾ।", "ਰੰਗ ਦਰਵਾਜ਼ੇ ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ ਅਤੇ ਬਦਲਿਆ ਜਾਂਦਾ ਹੈ।", "ਡਾਟਾ ਇਸ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਘੁੰਮ ਕੇ ਜਾਂਦਾ ਹੈ।", "ਇੱਕ ਛੋਟਾ ਚੈੱਕਬਾਕਸ, ਹਰ ਟੈਕਸਚਰ ਲਈ ਇੱਕ, ਪਹਿਰਾ ਦਿੰਦਾ ਹੈ ਕਿ ਕਿਹੜਾ ਕਿਹੜਾ ਹੈ।"], ["ਲੀਨੀਅਰ ਵਿੱਚ ਕੰਮ ਕਰਨਾ ਦੂਰ ਦੇ ਸਿਰੇ 'ਤੇ ਇੱਕ ਸਮੱਸਿਆ ਪੈਦਾ ਕਰਦਾ ਹੈ, ਕਿਉਂਕਿ ਕੋਈ ਵੀ ਸਾਧਾਰਨ ਸਕ੍ਰੀਨ ਲੀਨੀਅਰ ਮੁੱਲਾਂ ਨੂੰ ਸਿੱਧੇ ਨਹੀਂ ਦਿਖਾਉਂਦੀ।", "ਇਸ ਲਈ Unity ਰੈਂਡਰ ਕੀਤੇ ਨਤੀਜੇ ਨੂੰ ਫਲੋਟਿੰਗ ਪੁਆਇੰਟ ਵਿੱਚ ਰੱਖਦਾ ਹੈ, ਜਿੱਥੇ ਚਮਕਦਾਰ ਮੁੱਲ ਕੱਟੇ ਬਿਨਾਂ ਇੱਕ ਤੋਂ ਪਾਰ ਜਾ ਸਕਦੇ ਹਨ, ਅਤੇ ਸਿਰਫ਼ ਇੱਕ ਵਾਰ, ਬਿਲਕੁਲ ਅੰਤ ਵਿੱਚ, ਡਿਸਪਲੇ ਵੱਲ ਵਾਪਸ ਬਦਲਦਾ ਹੈ।", "ਰੈਂਡਰ ਪਾਈਪਲਾਈਨਾਂ ਵਿੱਚ, ਉਸ ਆਖ਼ਰੀ ਬਦਲਾਅ ਨੂੰ ਟੋਨਮੈਪਿੰਗ ਆਕਾਰ ਦਿੰਦੀ ਹੈ, ਅਤੇ ਪਾਈਪਲਾਈਨਾਂ ਇਸ ਲਈ ਨਾਮ ਵਾਲੇ ਵਿਕਲਪ ਦਿੰਦੀਆਂ ਹਨ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ Neutral ਅਤੇ ACES ਸ਼ਾਮਲ ਹਨ, ਹਰ ਇੱਕ ਵਿਸ਼ਾਲ ਰੇਂਜ ਨੂੰ ਉਸ ਵਿੱਚ ਢਾਲਦਾ ਹੈ ਜੋ ਇੱਕ SDR ਸਕ੍ਰੀਨ ਦਿਖਾ ਸਕਦੀ ਹੈ।", "ਅੰਦਰ ਆਉਂਦੇ ਸਮੇਂ ਡੀਕੋਡ ਕਰੋ, ਲੀਨੀਅਰ ਵਿੱਚ ਕੰਮ ਕਰੋ, ਬਾਹਰ ਜਾਂਦੇ ਸਮੇਂ ਇੱਕ ਵਾਰ ਬਦਲੋ: Unity ਵਿੱਚ SDR ਦਾ ਸਾਰਾ ਸੌਦਾ ਇਹੀ ਹੈ।", "ਅੱਗੇ, ਜਦੋਂ ਸਕ੍ਰੀਨ ਖੁਦ ਹੋਰ ਦਿਖਾ ਸਕੇ ਤਾਂ ਕੀ ਹੁੰਦਾ ਹੈ: Unity ਵਿੱਚ HDR ਕੀ ਹੈ?"]]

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
        with open(os.path.join(SUBS, f"unity-sdr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "unity-sdr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Most Consequential Switch in Unity', 2: 'What the Switch Changes', 3: 'The Checkbox That Guards the Door', 4: 'The Return Trip'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is SDR in Unity? ({NAMES[lang]})",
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
