"""Subtitles for the OKLCH episode \u2014 What is OKLCH? (Ep123)

Authored Dec 30, 2026. Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian, Brazilian
Portuguese, European Portuguese, Chinese and Punjabi (one label per
language, Portuguese split as the sole exception \u2014 the series
pattern). Translations are machine drafts (see the script.<lang>.md
headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus TAIL_PAD \u2014
exactly the way build_umbrella derives them. Sentence windows come
from panels.sentence_windows (ASR word onsets). English chunks are
timed by the measured onset of the first word of each chunk
(panels.chunk_bounds), so the English SRT cues are identical to the
burned portrait .ass cues; other languages split each sentence
window by word share (character share for Chinese).

Outputs: subtitles/oklch.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/oklch.en.studio.srt
(English, pre-shifted by the card, for YouTube Studio upload), and
the translated script files script.<lang>.md.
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




FR = [["L'épisode précédent nous a donné OKLab : la clarté L, et deux axes d'opposition, a et b — chaque couleur, un point dans une boîte.", "OKLCH garde exactement le même espace et ne change que les coordonnées.", "À la place de la boîte, imaginez un cylindre : gardez la clarté, puis situez le point par sa distance à l'axe des gris, et par son angle autour de cet axe.", "La distance, c'est le chroma, C : la racine carrée de a au carré plus b au carré.", "L'angle, c'est la teinte, h : l'arc tangente à deux arguments de b et a, exprimée en degrés.", "Rien dans la couleur ne change — seule son adresse change.", "Mais l'adresse, c'est la façon dont les gens demandent vraiment une couleur : pas par a et b, mais un bleu, cette intensité, cette clarté."], ["Une fois la teinte réduite à un seul nombre, des tâches entières deviennent directes.", "Gardez l'angle de teinte fixe et faites marcher la clarté du sombre au clair, et la rampe reste dans une seule famille de couleur tout du long — exactement ce qu'il faut à un système de design quand il construit une échelle de nuances.", "Gardez la clarté et le chroma fixes et faites marcher l'angle à la place, et vous faites le tour de la roue des teintes par pas égaux.", "Les outils de palettes vivent de exactement ces parcours.", "CSS écrit l'espace directement : oklch, clarté, chroma, teinte.", "La clarté va de zéro à un, ou en pourcentage ; le chroma des couleurs qu'un écran peut montrer reste habituellement sous environ 0,4.", "Et un gris n'a aucune teinte à donner : à chroma zéro, la teinte est sans pouvoir, et CSS l'écrit none."], ["Le cylindre promet trop.", "Il suggère que toute clarté, tout chroma, à toute teinte devrait être une couleur réelle — mais la plupart de ces triplets sont hors de tout gamut d'affichage.", "Le gamut sRGB, dessiné à l'intérieur d'OKLCH, est un solide irrégulier, pincé et de travers, rien d'un cylindre.", "Le solide rétrécit aussi vers ses deux extrémités : près du noir et près du blanc, presque aucun chroma ne tient, à aucune teinte.", "La quantité de chroma qui existe dépend fortement de la teinte et de la clarté.", "Le jaune atteint son chroma le plus élevé en haut, à forte clarté ; le bleu atteint le sien en bas, dans le sombre.", "Demandez un jaune profond et vif, ou un bleu pâle et éclatant, et le triplet nomme une couleur que votre écran ne peut tout simplement pas montrer."], ["Alors quand une couleur tombe hors du gamut, quelque chose doit céder.", "L'ancien correctif écrêtait chaque canal RGB séparément — et l'écrêtage entraînait la teinte et la clarté avec lui, si bien que la couleur obtenue n'était pas celle demandée.", "CSS Color 4 la mappe à la place : gardez la clarté et la teinte exactement où elles sont, et réduisez le chroma seul, en cherchant vers le bas jusqu'à ce que le résultat soit à moins d'une différence à peine perceptible de la couleur écrêtée.", "La teinte survit ; la clarté survit ; le chroma paie.", "C'est le marché polaire, encaissé.", "Et le marché est plus vieux que les mathématiques : un siècle avant OKLCH, un peintre a construit la même idée avec des échantillons peints.", "Son système est le prochain : Munsell."]]

ES = [["El episodio anterior nos dio OKLab: la luminosidad L y dos ejes oponentes, a y b — cada color, un punto en una caja.", "OKLCH mantiene exactamente el mismo espacio y cambia solo las coordenadas.", "En lugar de la caja, imagina un cilindro: mantén la luminosidad y luego ubica el punto por su distancia al eje de grises y por su ángulo alrededor de ese eje.", "La distancia es el croma, C: la raíz cuadrada de a al cuadrado más b al cuadrado.", "El ángulo es el tono, h: la arcotangente de dos argumentos de b y a, expresada en grados.", "Nada en el color cambia — solo cambia su dirección.", "Pero la dirección es como la gente pide realmente un color: no por a y b, sino un azul, con esta fuerza, con esta luz."], ["Una vez que el tono es un solo número, trabajos enteros se vuelven directos.", "Mantén fijo el ángulo de tono y recorre la luminosidad de oscuro a claro, y la rampa se queda en una sola familia de color todo el camino — exactamente lo que un sistema de diseño necesita cuando construye una escala de tonos.", "Mantén fijas la luminosidad y el croma y recorre el ángulo en su lugar, y das la vuelta a la rueda de tonos en pasos iguales.", "Las herramientas de paletas viven de exactamente estos recorridos.", "CSS escribe el espacio directamente: oklch, luminosidad, croma, tono.", "La luminosidad va de cero a uno, o como porcentaje; el croma de los colores que una pantalla puede mostrar suele quedarse por debajo de aproximadamente 0,4.", "Y un gris no tiene tono que dar: con croma cero, el tono no tiene poder, y CSS lo escribe como none."], ["El cilindro promete demasiado.", "Sugiere que cualquier luminosidad, cualquier croma, en cualquier tono debería ser un color real — pero la mayoría de esos tripletes están fuera de todo gamut de pantalla.", "El gamut sRGB, dibujado dentro de OKLCH, es un sólido irregular, pellizcado y torcido, nada parecido a un cilindro.", "El sólido también se encoge hacia ambos extremos: cerca del negro y cerca del blanco, casi ningún croma cabe en ningún tono.", "Cuánto croma existe en absoluto depende fuertemente del tono y de la luminosidad.", "El amarillo alcanza su croma más alto arriba, con luminosidad alta; el azul alcanza el suyo abajo, en la oscuridad.", "Pide un amarillo profundo y vivo, o un azul pálido y brillante, y el triplete nombra un color que tu pantalla simplemente no puede mostrar."], ["Así que cuando un color cae fuera del gamut, algo tiene que ceder.", "La antigua corrección recortaba cada canal RGB por separado — y el recorte arrastraba el tono y la luminosidad con él, así que el color que obtenías no era el que pediste.", "CSS Color 4 lo mapea en su lugar: mantén la luminosidad y el tono exactamente donde están, y reduce solo el croma, buscando hacia abajo hasta que el resultado quede dentro de una diferencia apenas perceptible del color recortado.", "El tono sobrevive; la luminosidad sobrevive; el croma paga.", "Ese es el trato polar, cobrado.", "Y el trato es más viejo que las matemáticas: un siglo antes de OKLCH, un pintor construyó la misma idea con muestras pintadas.", "Su sistema es el siguiente: Munsell."]]

IT = [["L'episodio precedente ci ha dato OKLab: la luminosità L e due assi opponenti, a e b — ogni colore, un punto in una scatola.", "OKLCH mantiene esattamente lo stesso spazio e cambia solo le coordinate.", "Al posto della scatola, immagina un cilindro: mantieni la luminosità, poi individua il punto con la sua distanza dall'asse dei grigi e con il suo angolo attorno a quell'asse.", "La distanza è la croma, C: la radice quadrata di a al quadrato più b al quadrato.", "L'angolo è la tonalità, h: l'arcotangente a due argomenti di b e a, espressa in gradi.", "Nulla nel colore cambia — cambia solo il suo indirizzo.", "Ma l'indirizzo è il modo in cui le persone chiedono davvero un colore: non con a e b, ma un blu, con questa forza, con questa luce."], ["Una volta che la tonalità è un solo numero, interi lavori diventano diretti.", "Tieni fisso l'angolo di tonalità e fai camminare la luminosità dal buio alla luce, e la rampa resta in un'unica famiglia di colore per tutto il percorso — esattamente ciò che serve a un sistema di design quando costruisce una scala di tonalità.", "Tieni fisse luminosità e croma e fai camminare l'angolo invece, e giri la ruota delle tonalità a passi uguali.", "Gli strumenti per palette vivono di esattamente questi percorsi.", "CSS scrive lo spazio direttamente: oklch, luminosità, croma, tonalità.", "La luminosità va da zero a uno, o come percentuale; la croma dei colori che uno schermo può mostrare di solito resta sotto circa 0,4.", "E un grigio non ha tonalità da dare: a croma zero, la tonalità è impotente, e CSS la scrive come none."], ["Il cilindro promette troppo.", "Suggerisce che qualsiasi luminosità, qualsiasi croma, a qualsiasi tonalità dovrebbe essere un colore reale — ma la maggior parte di quelle terne è fuori da ogni gamut di schermo.", "Il gamut sRGB, disegnato dentro OKLCH, è un solido irregolare, pizzicato e sbilenco, per niente un cilindro.", "Il solido si restringe anche verso entrambe le estremità: vicino al nero e vicino al bianco, quasi nessuna croma entra, a nessuna tonalità.", "Quanta croma esista in assoluto dipende fortemente dalla tonalità e dalla luminosità.", "Il giallo raggiunge la sua croma più alta in alto, a luminosità elevata; il blu raggiunge la sua in basso, nel buio.", "Chiedi un giallo profondo e vivido, o un blu pallido e luminoso, e la terna nomina un colore che il tuo schermo semplicemente non può mostrare."], ["Così, quando un colore cade fuori dal gamut, qualcosa deve cedere.", "La vecchia correzione tagliava ogni canale RGB separatamente — e il taglio trascinava tonalità e luminosità con sé, così il colore che ottenevi non era quello che avevi chiesto.", "CSS Color 4 lo mappa invece: tieni luminosità e tonalità esattamente dove sono, e riduci solo la croma, cercando verso il basso finché il risultato non rientra entro una differenza appena percettibile del colore tagliato.", "La tonalità sopravvive; la luminosità sopravvive; la croma paga.", "È il patto polare, incassato.", "E il patto è più vecchio della matematica: un secolo prima di OKLCH, un pittore costruì la stessa idea con campioni dipinti.", "Il suo sistema è il prossimo: Munsell."]]

PT_BR = [["O episódio anterior nos deu o OKLab: a luminosidade L e dois eixos oponentes, a e b — cada cor, um ponto numa caixa.", "O OKLCH mantém exatamente o mesmo espaço e muda só as coordenadas.", "No lugar da caixa, imagine um cilindro: mantenha a luminosidade e depois localize o ponto pela distância dele ao eixo dos cinzas e pelo ângulo em torno desse eixo.", "A distância é o croma, C: a raiz quadrada de a ao quadrado mais b ao quadrado.", "O ângulo é o matiz, h: o arco tangente de dois argumentos de b e a, expresso em graus.", "Nada na cor muda — só o endereço dela muda.", "Mas o endereço é como as pessoas realmente pedem uma cor: não por a e b, mas um azul, com esta força, com esta luz."], ["Quando o matiz vira um único número, trabalhos inteiros ficam diretos.", "Mantenha o ângulo do matiz fixo e caminhe a luminosidade do escuro ao claro, e a rampa fica numa única família de cor o caminho todo — exatamente o que um sistema de design precisa quando monta uma escala de tons.", "Mantenha a luminosidade e o croma fixos e caminhe o ângulo no lugar, e você gira a roda de matizes em passos iguais.", "As ferramentas de paleta vivem exatamente dessas caminhadas.", "O CSS escreve o espaço diretamente: oklch, luminosidade, croma, matiz.", "A luminosidade vai de zero a um, ou como porcentagem; o croma das cores que uma tela consegue mostrar costuma ficar abaixo de cerca de 0,4.", "E um cinza não tem matiz para dar: com croma zero, o matiz é impotente, e o CSS o escreve como none."], ["O cilindro promete demais.", "Ele sugere que qualquer luminosidade, qualquer croma, em qualquer matiz deveria ser uma cor real — mas a maioria dessas triplas está fora de qualquer gama de tela.", "A gama sRGB, desenhada dentro do OKLCH, é um sólido irregular, apertado e torto, nada parecido com um cilindro.", "O sólido também encolhe nas duas pontas: perto do preto e perto do branco, quase nenhum croma cabe, em nenhum matiz.", "Quanto croma existe, afinal, depende fortemente do matiz e da luminosidade.", "O amarelo alcança seu croma mais alto lá em cima, com luminosidade alta; o azul alcança o dele lá embaixo, no escuro.", "Peça um amarelo profundo e vivo, ou um azul pálido e brilhante, e a tripla nomeia uma cor que a sua tela simplesmente não consegue mostrar."], ["Então, quando uma cor cai fora da gama, alguma coisa precisa ceder.", "A correção antiga cortava cada canal RGB separadamente — e o corte arrastava o matiz e a luminosidade junto, então a cor que você recebia não era a que você pediu.", "O CSS Color 4 mapeia no lugar: mantenha a luminosidade e o matiz exatamente onde estão e reduza só o croma, buscando para baixo até o resultado ficar dentro de uma diferença mal perceptível da cor cortada.", "O matiz sobrevive; a luminosidade sobrevive; o croma paga.", "É o acordo polar, cobrado.", "E o acordo é mais velho que a matemática: um século antes do OKLCH, um pintor construiu a mesma ideia com amostras pintadas.", "O sistema dele é o próximo: Munsell."]]

PT_PT = [["O episódio anterior deu-nos o OKLab: a luminosidade L e dois eixos oponentes, a e b — cada cor, um ponto numa caixa.", "O OKLCH mantém exatamente o mesmo espaço e muda só as coordenadas.", "Em vez da caixa, imagine um cilindro: mantenha a luminosidade e depois localize o ponto pela distância ao eixo dos cinzentos e pelo ângulo em torno desse eixo.", "A distância é o croma, C: a raiz quadrada de a ao quadrado mais b ao quadrado.", "O ângulo é a matiz, h: o arco tangente de dois argumentos de b e a, expresso em graus.", "Nada na cor muda — só muda o endereço dela.", "Mas o endereço é a forma como as pessoas pedem realmente uma cor: não por a e b, mas um azul, com esta força, com esta luz."], ["Quando a matiz passa a ser um único número, trabalhos inteiros tornam-se diretos.", "Mantenha o ângulo da matiz fixo e percorra a luminosidade do escuro ao claro, e a rampa fica numa única família de cor durante todo o percurso — exatamente aquilo de que um sistema de design precisa quando constrói uma escala de tons.", "Mantenha a luminosidade e o croma fixos e percorra o ângulo em vez disso, e dá a volta à roda das matizes em passos iguais.", "As ferramentas de paletas vivem exatamente destes percursos.", "O CSS escreve o espaço diretamente: oklch, luminosidade, croma, matiz.", "A luminosidade vai de zero a um, ou em percentagem; o croma das cores que um ecrã consegue mostrar fica habitualmente abaixo de cerca de 0,4.", "E um cinzento não tem matiz para dar: com croma zero, a matiz não tem poder, e o CSS escreve-a como none."], ["O cilindro promete demasiado.", "Sugere que qualquer luminosidade, qualquer croma, em qualquer matiz deveria ser uma cor real — mas a maioria desses triplos está fora de qualquer gama de ecrã.", "A gama sRGB, desenhada dentro do OKLCH, é um sólido irregular, apertado e torto, nada parecido com um cilindro.", "O sólido também encolhe nas duas extremidades: perto do preto e perto do branco, quase nenhum croma cabe, em nenhuma matiz.", "A quantidade de croma que existe depende fortemente da matiz e da luminosidade.", "O amarelo atinge o seu croma mais alto no topo, com luminosidade elevada; o azul atinge o dele em baixo, no escuro.", "Peça um amarelo profundo e vivo, ou um azul pálido e brilhante, e o triplo nomeia uma cor que o seu ecrã simplesmente não consegue mostrar."], ["Por isso, quando uma cor cai fora da gama, alguma coisa tem de ceder.", "A correção antiga cortava cada canal RGB separadamente — e o corte arrastava a matiz e a luminosidade consigo, pelo que a cor obtida não era a cor pedida.", "O CSS Color 4 mapeia-a em vez disso: mantenha a luminosidade e a matiz exatamente onde estão e reduza só o croma, procurando para baixo até o resultado ficar dentro de uma diferença mal percetível da cor cortada.", "A matiz sobrevive; a luminosidade sobrevive; o croma paga.", "É o acordo polar, cobrado.", "E o acordo é mais antigo do que a matemática: um século antes do OKLCH, um pintor construiu a mesma ideia com amostras pintadas.", "O sistema dele é o próximo: Munsell."]]

ZH = [["上一集给了我们OKLab:L,即明度,还有两条对立轴a和b——每种颜色都是盒子里的一个点。", "OKLCH保留完全相同的空间,只改变坐标。", "不用盒子,想象一个圆柱:保留明度,然后用这个点到灰轴的距离,以及它绕轴的角度来定位它。", "这个距离就是彩度C:a的平方加b的平方的平方根。", "这个角度就是色调h:b和a的双参数反正切,以度表示。", "颜色本身没有任何改变——改变的只有它的地址。", "但地址正是人们真正索要颜色的方式:不是按a和b,而是一个蓝色,这个强度,这个明度。"], ["一旦色调成为一个单一的数字,整件工作就变得直接了。", "固定色调角,让明度从暗走到亮,整个渐变始终停留在一个颜色家族里——这正是设计系统构建色阶时所需要的。", "固定明度和彩度,转而行走角度,你就以均匀的步幅绕色调轮一圈。", "调色板工具正是靠这些行走方式生存。", "CSS直接写出这个空间:oklch,明度,彩度,色调。", "明度从零到一,或者以百分比表示;屏幕能显示的颜色,其彩度通常保持在大约0.4以下。", "而灰色没有色调可给:在彩度为零时,色调是无能的,CSS把它写成none。"], ["这个圆柱承诺得太多了。", "它暗示任何明度、任何彩度、在任何色调下都应该是一种真实的颜色——但这些三元组中的大多数都在任何显示色域之外。", "在OKLCH内部画出的sRGB色域是一个不规则的实体,收紧而歪斜,一点也不像圆柱。", "这个实体在两端也会收缩:接近黑色和接近白色时,在任何色调下几乎都容不下彩度。", "到底存在多少彩度,强烈地取决于色调和明度。", "黄色在明度高时达到最高彩度;蓝色在低处、在黑暗中达到最高彩度。", "要求一个深沉鲜艳的黄色,或者一个苍白耀眼的蓝色,这个三元组命名的颜色,你的屏幕根本无法显示。"], ["所以当一种颜色落到色域之外时,总得有什么让步。", "旧的修法是分别裁剪每个RGB通道——而裁剪会把色调和明度一起拖走,所以你得到的颜色不是你要的颜色。", "CSS Color 4改为映射它:让明度和色调精确地保持原位,只降低彩度,向下搜索,直到结果与裁剪后的颜色只差一个刚刚可察觉的差异。", "色调存活下来;明度存活下来;彩度买单。", "这就是极坐标的交易,兑现了。", "而这笔交易比数学更古老:在OKLCH出现的一个世纪之前,一位画家用涂好的色片构建了同样的想法。", "他的系统就是下一个:Munsell。"]]

PA = [["ਪਿਛਲੇ ਐਪੀਸੋਡ ਨੇ ਸਾਨੂੰ OKLab ਦਿੱਤਾ: ਹਲਕਾਪਨ L, ਅਤੇ ਦੋ ਵਿਰੋਧੀ ਧੁਰੇ, a ਅਤੇ b — ਹਰ ਰੰਗ ਇੱਕ ਡੱਬੇ ਵਿੱਚ ਇੱਕ ਬਿੰਦੂ।", "OKLCH ਬਿਲਕੁਲ ਉਹੀ ਸਪੇਸ ਰੱਖਦਾ ਹੈ ਅਤੇ ਸਿਰਫ਼ ਨਿਰਦੇਸ਼ ਅੰਕ ਬਦਲਦਾ ਹੈ।", "ਡੱਬੇ ਦੀ ਬਜਾਏ, ਇੱਕ ਸਿਲੰਡਰ ਦੀ ਕਲਪਨਾ ਕਰੋ: ਹਲਕਾਪਨ ਰੱਖੋ, ਫਿਰ ਬਿੰਦੂ ਨੂੰ ਸਲੇਟੀ ਧੁਰੇ ਤੋਂ ਉਸ ਦੀ ਦੂਰੀ ਨਾਲ, ਅਤੇ ਉਸ ਧੁਰੇ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਉਸ ਦੇ ਕੋਣ ਨਾਲ ਲੱਭੋ।", "ਦੂਰੀ ਕ੍ਰੋਮਾ ਹੈ, C: a ਵਰਗ ਜਮ੍ਹਾਂ b ਵਰਗ ਦਾ ਵਰਗ ਮੂਲ।", "ਕੋਣ ਰੰਗਤ ਹੈ, h: b ਅਤੇ a ਦਾ ਦੋ-ਤਰਕ ਅਰਕ ਟੈਂਜੈਂਟ, ਡਿਗਰੀਆਂ ਵਿੱਚ ਦਰਸਾਇਆ ਗਿਆ।", "ਰੰਗ ਬਾਰੇ ਕੁਝ ਨਹੀਂ ਬਦਲਦਾ — ਸਿਰਫ਼ ਉਸ ਦਾ ਪਤਾ ਬਦਲਦਾ ਹੈ।", "ਪਰ ਪਤਾ ਹੀ ਉਹ ਤਰੀਕਾ ਹੈ ਜਿਸ ਨਾਲ ਲੋਕ ਅਸਲ ਵਿੱਚ ਰੰਗ ਮੰਗਦੇ ਹਨ: a ਅਤੇ b ਨਾਲ ਨਹੀਂ, ਸਗੋਂ ਇੱਕ ਨੀਲਾ, ਇਹ ਤਾਕਤ, ਇਹ ਰੋਸ਼ਨੀ।"], ["ਇੱਕ ਵਾਰ ਰੰਗਤ ਇੱਕੋ ਨੰਬਰ ਬਣ ਜਾਵੇ, ਤਾਂ ਪੂਰੇ ਕੰਮ ਸਿੱਧੇ ਹੋ ਜਾਂਦੇ ਹਨ।", "ਰੰਗਤ ਕੋਣ ਨੂੰ ਸਥਿਰ ਰੱਖੋ ਅਤੇ ਹਲਕੇਪਨ ਨੂੰ ਹਨੇਰੇ ਤੋਂ ਰੋਸ਼ਨੀ ਵੱਲ ਤੁਰਾਓ, ਅਤੇ ਢਲਾਨ ਸਾਰੇ ਰਸਤੇ ਇੱਕੋ ਰੰਗ ਪਰਿਵਾਰ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ — ਬਿਲਕੁਲ ਉਹੀ ਜੋ ਇੱਕ ਡਿਜ਼ਾਈਨ ਸਿਸਟਮ ਨੂੰ ਚਾਹੀਦਾ ਹੈ ਜਦੋਂ ਇਹ ਇੱਕ ਸ਼ੇਡ ਸਕੇਲ ਬਣਾਉਂਦਾ ਹੈ।", "ਹਲਕੇਪਨ ਅਤੇ ਕ੍ਰੋਮਾ ਨੂੰ ਸਥਿਰ ਰੱਖੋ ਅਤੇ ਇਸ ਦੀ ਬਜਾਏ ਕੋਣ ਨੂੰ ਤੁਰਾਓ, ਅਤੇ ਤੁਸੀਂ ਰੰਗਤ ਚੱਕਰ ਦਾ ਚੱਕਰ ਬਰਾਬਰ ਕਦਮਾਂ ਵਿੱਚ ਲਗਾਉਂਦੇ ਹੋ।", "ਪੈਲੇਟ ਟੂਲ ਬਿਲਕੁਲ ਇਹਨਾਂ ਸੈਰਾਂ 'ਤੇ ਜੀਉਂਦੇ ਹਨ।", "CSS ਸਪੇਸ ਨੂੰ ਸਿੱਧਾ ਲਿਖਦਾ ਹੈ: oklch, ਹਲਕਾਪਨ, ਕ੍ਰੋਮਾ, ਰੰਗਤ।", "ਹਲਕਾਪਨ ਜ਼ੀਰੋ ਤੋਂ ਇੱਕ ਤੱਕ ਜਾਂਦਾ ਹੈ, ਜਾਂ ਪ੍ਰਤੀਸ਼ਤ ਵਜੋਂ; ਉਹਨਾਂ ਰੰਗਾਂ ਦਾ ਕ੍ਰੋਮਾ ਜੋ ਇੱਕ ਸਕ੍ਰੀਨ ਦਿਖਾ ਸਕਦੀ ਹੈ ਆਮ ਤੌਰ 'ਤੇ ਲਗਭਗ 0.4 ਤੋਂ ਹੇਠਾਂ ਰਹਿੰਦਾ ਹੈ।", "ਅਤੇ ਇੱਕ ਸਲੇਟੀ ਕੋਲ ਦੇਣ ਲਈ ਕੋਈ ਰੰਗਤ ਨਹੀਂ ਹੈ: ਜ਼ੀਰੋ ਕ੍ਰੋਮਾ 'ਤੇ, ਰੰਗਤ ਸ਼ਕਤੀਹੀਣ ਹੈ, ਅਤੇ CSS ਇਸ ਨੂੰ none ਲਿਖਦਾ ਹੈ।"], ["ਸਿਲੰਡਰ ਬਹੁਤ ਜ਼ਿਆਦਾ ਵਾਅਦਾ ਕਰਦਾ ਹੈ।", "ਇਹ ਸੁਝਾਅ ਦਿੰਦਾ ਹੈ ਕਿ ਕੋਈ ਵੀ ਹਲਕਾਪਨ, ਕੋਈ ਵੀ ਕ੍ਰੋਮਾ, ਕਿਸੇ ਵੀ ਰੰਗਤ 'ਤੇ ਇੱਕ ਅਸਲ ਰੰਗ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ — ਪਰ ਇਹਨਾਂ ਵਿੱਚੋਂ ਜ਼ਿਆਦਾਤਰ ਤਿੱਕੜੀਆਂ ਹਰ ਡਿਸਪਲੇ ਗੈਮਟ ਤੋਂ ਬਾਹਰ ਹਨ।", "sRGB ਗੈਮਟ, OKLCH ਦੇ ਅੰਦਰ ਬਣਾਇਆ ਗਿਆ, ਇੱਕ ਅਨਿਯਮਿਤ ਠੋਸ ਹੈ, ਸੁੰਗੜਿਆ ਅਤੇ ਟੇਢਾ, ਸਿਲੰਡਰ ਵਰਗਾ ਬਿਲਕੁਲ ਨਹੀਂ।", "ਠੋਸ ਦੋਵਾਂ ਸਿਰਿਆਂ ਵੱਲ ਵੀ ਸੁੰਗੜਦਾ ਹੈ: ਕਾਲੇ ਦੇ ਨੇੜੇ ਅਤੇ ਸਫ਼ੈਦ ਦੇ ਨੇੜੇ, ਕਿਸੇ ਵੀ ਰੰਗਤ 'ਤੇ ਲਗਭਗ ਕੋਈ ਕ੍ਰੋਮਾ ਨਹੀਂ ਸਮਾਉਂਦਾ।", "ਕਿੰਨਾ ਕ੍ਰੋਮਾ ਮੌਜੂਦ ਹੈ, ਇਹ ਮਜ਼ਬੂਤੀ ਨਾਲ ਰੰਗਤ ਅਤੇ ਹਲਕੇਪਨ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ।", "ਪੀਲਾ ਆਪਣਾ ਸਭ ਤੋਂ ਉੱਚਾ ਕ੍ਰੋਮਾ ਉੱਪਰ, ਉੱਚ ਹਲਕੇਪਨ 'ਤੇ ਪਹੁੰਚਦਾ ਹੈ; ਨੀਲਾ ਆਪਣਾ ਸਭ ਤੋਂ ਉੱਚਾ ਹੇਠਾਂ, ਹਨੇਰੇ ਵਿੱਚ ਪਹੁੰਚਦਾ ਹੈ।", "ਇੱਕ ਡੂੰਘਾ, ਚਮਕਦਾਰ ਪੀਲਾ, ਜਾਂ ਇੱਕ ਫਿੱਕਾ, ਭੜਕਦਾ ਨੀਲਾ ਮੰਗੋ, ਅਤੇ ਤਿੱਕੜੀ ਇੱਕ ਅਜਿਹੇ ਰੰਗ ਦਾ ਨਾਮ ਦਿੰਦੀ ਹੈ ਜੋ ਤੁਹਾਡੀ ਸਕ੍ਰੀਨ ਸਿਰਫ਼ ਦਿਖਾ ਹੀ ਨਹੀਂ ਸਕਦੀ।"], ["ਇਸ ਲਈ ਜਦੋਂ ਇੱਕ ਰੰਗ ਗੈਮਟ ਤੋਂ ਬਾਹਰ ਡਿੱਗਦਾ ਹੈ, ਤਾਂ ਕੁਝ ਨਾ ਕੁਝ ਛੱਡਣਾ ਪੈਂਦਾ ਹੈ।", "ਪੁਰਾਣੇ ਹੱਲ ਨੇ ਹਰ RGB ਚੈਨਲ ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਕੱਟਿਆ — ਅਤੇ ਕੱਟਣ ਨੇ ਰੰਗਤ ਅਤੇ ਹਲਕੇਪਨ ਨੂੰ ਆਪਣੇ ਨਾਲ ਘਸੀਟਿਆ, ਇਸ ਲਈ ਜੋ ਰੰਗ ਤੁਹਾਨੂੰ ਮਿਲਿਆ ਉਹ ਉਹ ਨਹੀਂ ਸੀ ਜੋ ਤੁਸੀਂ ਮੰਗਿਆ ਸੀ।", "CSS Color 4 ਇਸ ਦੀ ਬਜਾਏ ਇਸ ਨੂੰ ਮੈਪ ਕਰਦਾ ਹੈ: ਹਲਕੇਪਨ ਅਤੇ ਰੰਗਤ ਨੂੰ ਬਿਲਕੁਲ ਉੱਥੇ ਰੱਖੋ ਜਿੱਥੇ ਉਹ ਹਨ, ਅਤੇ ਸਿਰਫ਼ ਕ੍ਰੋਮਾ ਘਟਾਓ, ਹੇਠਾਂ ਵੱਲ ਖੋਜਦੇ ਹੋਏ ਜਦੋਂ ਤੱਕ ਨਤੀਜਾ ਕੱਟੇ ਹੋਏ ਰੰਗ ਤੋਂ ਸਿਰਫ਼ ਇੱਕ ਮਹਿਸੂਸ ਹੋਣ ਯੋਗ ਫ਼ਰਕ ਦੇ ਅੰਦਰ ਨਾ ਆ ਜਾਵੇ।", "ਰੰਗਤ ਬਚਦੀ ਹੈ; ਹਲਕਾਪਨ ਬਚਦਾ ਹੈ; ਕ੍ਰੋਮਾ ਕੀਮਤ ਦਿੰਦਾ ਹੈ।", "ਇਹ ਧਰੁਵੀ ਸੌਦਾ ਹੈ, ਵਸੂਲਿਆ ਹੋਇਆ।", "ਅਤੇ ਸੌਦਾ ਗਣਿਤ ਤੋਂ ਪੁਰਾਣਾ ਹੈ: OKLCH ਤੋਂ ਇੱਕ ਸਦੀ ਪਹਿਲਾਂ, ਇੱਕ ਚਿੱਤਰਕਾਰ ਨੇ ਪੇਂਟ ਕੀਤੀਆਂ ਚਿਪਸ ਤੋਂ ਉਹੀ ਵਿਚਾਰ ਬਣਾਇਆ।", "ਉਸ ਦਾ ਸਿਸਟਮ ਅਗਲਾ ਹੈ: Munsell।"]]



LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt-br": PT_BR, "pt-pt": PT_PT, "zh": ZH, "pa": PA}
NAMES = {"fr": "Fran\u00e7ais", "es": "Espa\u00f1ol", "it": "Italiano", "pt-br": "Portugu\u00eas (Brasil)", "pt-pt": "Portugu\u00eas (Portugal)",
         "zh": "\u4e2d\u6587", "pa": "\u0a2a\u0a70\u0a1c\u0a3e\u0a2c\u0a40"}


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
        with open(os.path.join(SUBS, f"oklch.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "oklch.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Same Space, New Coordinates', 2: 'Walking the Hue Wheel', 3: 'The Gamut Is Not a Cylinder', 4: 'Mapping Without Breaking Hue'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is OKLCH? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 21, 2026) — native-speaker review recommended before publishing.",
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
