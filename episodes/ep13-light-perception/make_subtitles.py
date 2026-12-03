#!/usr/bin/env python3
# Translations in this file are an AI-assisted, file-in/file-out step:
# sentence-aligned text produced with an LLM (manual paste in/out by
# default; optional endpoint config in build-tools/llm_config.py).
"""Sentence-level subtitles for Episode 13 — Light and Perception, 7 languages.
English from panels.DISPLAY; translations sentence-aligned 1:1. Timing:
word-share within each beat (character count for zh), offsets from final
segment durations, timed to the plain episode. Outputs script.<lang>.md
(fr/es/it/pt/zh/pa) + subtitles/ep13-light-perception.<lang>.srt (all 7)."""
import json, os, re, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import panels
SUBS=os.path.join(HERE,"subtitles"); os.makedirs(SUBS,exist_ok=True)
ATEMPO=0.92
EN = [panels.split_sentences(t) for t in panels.DISPLAY]
FR=[
["Tout ce que vous voyez commence comme de la lumière, et votre système visuel la transforme en image du monde.","Il fonctionne en deux moitiés.","La moitié optique, la cornée et le cristallin, recueille la lumière et la focalise dans l'œil.","La moitié neuronale, la rétine et le cortex visuel, détecte cette lumière, la convertit en signaux et les interprète, construisant un modèle mental de tout ce qui vous entoure."],
["À l'intérieur de la rétine se trouvent deux types de photorécepteurs.","Le premier est le bâtonnet.","Les bâtonnets assurent la vision scotopique : voir dans la pénombre et la nuit.","Ils sont extrêmement sensibles, ils captent le mouvement, et ils couvrent votre conscience périphérique, le mouvement au bord de votre champ de vision.","Mais les bâtonnets ne rapportent que la luminosité.","La nuit, le monde a encore une forme et du mouvement, mais il n'a pas de couleur."],
["Les cônes sont le deuxième photorécepteur, et ils font le travail inverse.","Ils assurent la vision photopique : voir en pleine lumière, avec une grande acuité spatiale et des détails nets.","Les cônes existent en trois types, répartis par longueur d'onde.","Les cônes L répondent aux grandes longueurs d'onde, l'extrémité rouge.","Les cônes M aux longueurs d'onde moyennes, les verts.","Les cônes S aux courtes longueurs d'onde, les bleus.","Trois canaux qui se chevauchent : c'est la trichromie, la base de la couleur humaine."],
["Combinez les trois réponses des cônes et vous obtenez un espace de couleur : LMS.","Chaque couleur que vous avez jamais vue est arrivée sous forme de trois nombres, l'intensité de réponse de vos cônes L, M et S.","Mais ne vous imaginez pas un type de cône par canal RVB : ça ne fonctionne pas comme ça.","Les cônes L et M se chevauchent largement, et aucun primaire ne s'adresse à un seul type de cône.","Ce que RVB vous donne, c'est le contrôle : mélangez les trois primaires, et vous pouvez obtenir presque n'importe quelle réponse LMS.","Chaque étape d'un pipeline graphique parle son propre espace de couleur.","Pour le système visuel au bout de ce pipeline, LMS est l'espace de couleur d'entrée."],
["Alors, qu'est-ce que la lumière elle-même ?","La lumière visible est un rayonnement électromagnétique que votre œil peut percevoir, rien de plus.","C'est une mince tranche du spectre électromagnétique, des longueurs d'onde d'environ quatre cents à sept cents nanomètres.","D'un côté se trouve l'infrarouge, longueurs d'onde plus grandes, fréquences plus basses.","De l'autre, l'ultraviolet, plus courtes et plus hautes.","Tout ce que vous avez jamais vu vit à l'intérieur de cette bande étroite."],
["Une lumière a une couleur, et la température de couleur la nomme.","Imaginez un corps noir idéal, opaque et non réfléchissant, et chauffez-le.","Il rayonne, et la couleur de son rayonnement ne dépend que de sa température.","Associez une lumière au corps noir dont le rayonnement semble identique, et cette température, en kelvins, est sa température de couleur.","Chauffez-le davantage et le rayonnement se déplace, du rouge, à travers le blanc, vers le bleu."],
["Enfin, le contraste : la différence de luminance, ou de couleur, qui permet à un objet de se détacher de son arrière-plan.","Et voici le fait clé.","Votre vision est bien plus sensible aux différences relatives qu'à la luminance absolue.","Doublez la lumière dans une pièce, et la scène semble presque inchangée.","L'apparence reste stable malgré d'énormes changements d'éclairage, parce que votre système visuel lit des rapports, pas des quantités brutes."]]
ES=[
["Todo lo que ves empieza como luz, y tu sistema visual la convierte en una imagen del mundo.","Funciona en dos mitades.","La mitad óptica, la córnea y el cristalino, recoge la luz y la enfoca dentro del ojo.","La mitad neural, la retina y la corteza visual, detecta esa luz, la convierte en señales y las interpreta, construyendo un modelo mental de todo lo que te rodea."],
["Dentro de la retina hay dos tipos de fotorreceptores.","El primero es el bastón.","Los bastones se encargan de la visión escotópica: ver con poca luz y de noche.","Son extremadamente sensibles, captan el movimiento y cubren tu conciencia periférica, el movimiento al borde de tu visión.","Pero los bastones solo informan del brillo.","De noche el mundo sigue teniendo forma y movimiento, pero no tiene color."],
["Los conos son el segundo fotorreceptor, y hacen el trabajo contrario.","Se encargan de la visión fotópica: ver con luz brillante, con gran agudeza espacial y detalle nítido.","Los conos vienen en tres tipos, divididos por longitud de onda.","Los conos L responden a longitudes de onda largas, el extremo rojo.","Los conos M a longitudes de onda medias, los verdes.","Los conos S a longitudes de onda cortas, los azules.","Tres canales que se solapan: eso es la tricromía, la base del color humano."],
["Junta las tres respuestas de los conos y obtienes un espacio de color: LMS.","Cada color que has visto llegó como tres números, con qué fuerza respondió cada uno de tus conos L, M y S.","Pero no imagines un tipo de cono por canal RGB: no funciona así.","Los conos L y M se solapan enormemente, y ningún primario se dirige a un solo tipo de cono.","Lo que RGB te da es control: mezcla los tres primarios y puedes ajustar casi cualquier respuesta LMS que quieras.","Cada etapa de un pipeline gráfico habla su propio espacio de color.","Para el sistema visual al final de ese pipeline, LMS es el espacio de color de entrada."],
["Entonces, ¿qué es la luz en sí?","La luz visible es radiación electromagnética que tu ojo puede percibir, nada más.","Es una fina franja del espectro electromagnético, longitudes de onda de unos cuatrocientos a setecientos nanómetros.","A un lado está el infrarrojo, longitudes de onda más largas, frecuencias más bajas.","Al otro, el ultravioleta, más cortas y más altas.","Todo lo que has visto vive dentro de esa banda estrecha."],
["Una luz tiene un color, y la temperatura de color lo nombra.","Imagina un cuerpo negro ideal, opaco y no reflectante, y caliéntalo.","Brilla, y el color del brillo depende solo de su temperatura.","Empareja una luz con el cuerpo negro cuyo brillo se ve igual, y esa temperatura, en kelvin, es su temperatura de color.","Caliéntalo más y el brillo se desplaza, del rojo, pasando por el blanco, hacia el azul."],
["Por último, el contraste: la diferencia de luminancia, o de color, que permite a un objeto destacar sobre su fondo.","Y aquí está el dato clave.","Tu visión es mucho más sensible a las diferencias relativas que a la luminancia absoluta.","Duplica la luz de una habitación y la escena se ve casi igual.","La apariencia se mantiene estable a través de enormes cambios de iluminación, porque tu sistema visual lee proporciones, no cantidades brutas."]]
IT=[
["Tutto ciò che vedi inizia come luce, e il tuo sistema visivo la trasforma in un'immagine del mondo.","Funziona in due metà.","La metà ottica, la cornea e il cristallino, raccoglie la luce e la mette a fuoco dentro l'occhio.","La metà neurale, la retina e la corteccia visiva, rileva quella luce, la converte in segnali e li interpreta, costruendo un modello mentale di tutto ciò che ti circonda."],
["Dentro la retina ci sono due tipi di fotorecettori.","Il primo è il bastoncello.","I bastoncelli gestiscono la visione scotopica: vedere in poca luce e di notte.","Sono estremamente sensibili, captano il movimento e coprono la tua consapevolezza periferica, il movimento ai margini della vista.","Ma i bastoncelli riportano solo la luminosità.","Di notte il mondo ha ancora forma e movimento, ma non ha colore."],
["I coni sono il secondo fotorecettore, e fanno il lavoro opposto.","Gestiscono la visione fotopica: vedere in piena luce, con alta acutezza spaziale e dettagli nitidi.","I coni sono di tre tipi, divisi per lunghezza d'onda.","I coni L rispondono alle lunghezze d'onda lunghe, l'estremità rossa.","I coni M alle lunghezze d'onda medie, i verdi.","I coni S alle lunghezze d'onda corte, i blu.","Tre canali sovrapposti: questa è la tricromia, la base del colore umano."],
["Metti insieme le tre risposte dei coni e ottieni uno spazio colore: LMS.","Ogni colore che hai mai visto è arrivato come tre numeri, quanto fortemente ha risposto ciascuno dei tuoi coni L, M e S.","Ma non immaginare un tipo di cono per canale RGB: non funziona così.","I coni L e M si sovrappongono in larga misura, e nessun primario parla a un solo tipo di cono.","Quello che RGB ti dà è il controllo: mescola i tre primari e puoi comporre quasi qualsiasi risposta LMS tu voglia.","Ogni fase di una pipeline grafica parla il suo spazio colore.","Per il sistema visivo alla fine di quella pipeline, LMS è lo spazio colore in ingresso."],
["Allora, cos'è la luce stessa?","La luce visibile è radiazione elettromagnetica che il tuo occhio può percepire, niente di più.","È una sottile fetta dello spettro elettromagnetico, lunghezze d'onda da circa quattrocento a settecento nanometri.","Da un lato c'è l'infrarosso, lunghezze d'onda più lunghe, frequenze più basse.","Dall'altro, l'ultravioletto, più corte e più alte.","Tutto ciò che hai mai visto vive dentro quella banda stretta."],
["Una luce ha un colore, e la temperatura di colore lo nomina.","Immagina un corpo nero ideale, opaco e non riflettente, e riscaldalo.","Si illumina, e il colore del bagliore dipende solo dalla sua temperatura.","Abbina una luce al corpo nero il cui bagliore appare uguale, e quella temperatura, in kelvin, è la sua temperatura di colore.","Riscaldalo di più e il bagliore si sposta, dal rosso, attraverso il bianco, verso il blu."],
["Infine, il contrasto: la differenza di luminanza, o di colore, che permette a un oggetto di distinguersi dallo sfondo.","Ed ecco il fatto chiave.","La tua vista è molto più sensibile alle differenze relative che alla luminanza assoluta.","Raddoppia la luce in una stanza, e la scena sembra quasi invariata.","L'aspetto resta stabile attraverso enormi cambiamenti di illuminazione, perché il tuo sistema visivo legge rapporti, non quantità grezze."]]
PT=[
["Tudo o que você vê começa como luz, e o seu sistema visual a transforma numa imagem do mundo.","Ele funciona em duas metades.","A metade ótica, a córnea e o cristalino, recolhe a luz e a focaliza dentro do olho.","A metade neural, a retina e o córtex visual, detecta essa luz, converte-a em sinais e interpreta-os, construindo um modelo mental de tudo à sua volta."],
["Dentro da retina existem dois tipos de fotorreceptores.","O primeiro é o bastonete.","Os bastonetes tratam da visão escotópica: ver com pouca luz e à noite.","São extremamente sensíveis, captam o movimento e cobrem a sua consciência periférica, o movimento na borda da sua visão.","Mas os bastonetes só reportam o brilho.","À noite o mundo ainda tem forma e movimento, mas não tem cor."],
["Os cones são o segundo fotorreceptor, e fazem o trabalho oposto.","Tratam da visão fotópica: ver em luz brilhante, com alta acuidade espacial e detalhe nítido.","Os cones existem em três tipos, divididos por comprimento de onda.","Os cones L respondem a comprimentos de onda longos, a extremidade vermelha.","Os cones M a comprimentos de onda médios, os verdes.","Os cones S a comprimentos de onda curtos, os azuis.","Três canais sobrepostos: isso é a tricromacia, a base da cor humana."],
["Junte as três respostas dos cones e você obtém um espaço de cor: LMS.","Cada cor que você já viu chegou como três números, com que força cada um dos seus cones L, M e S respondeu.","Mas não imagine um tipo de cone por canal RGB: não funciona assim.","Os cones L e M se sobrepõem amplamente, e nenhum primário fala com um único tipo de cone.","O que o RGB te dá é controle: misture os três primários e você pode ajustar quase qualquer resposta LMS que quiser.","Cada etapa de um pipeline gráfico fala o seu próprio espaço de cor.","Para o sistema visual no fim desse pipeline, LMS é o espaço de cor de entrada."],
["Então, o que é a luz em si?","A luz visível é radiação eletromagnética que o seu olho consegue perceber, nada mais.","É uma fatia fina do espectro eletromagnético, comprimentos de onda de cerca de quatrocentos a setecentos nanômetros.","De um lado está o infravermelho, comprimentos de onda mais longos, frequências mais baixas.","Do outro, o ultravioleta, mais curtos e mais altas.","Tudo o que você já viu vive dentro dessa banda estreita."],
["Uma luz tem uma cor, e a temperatura de cor dá-lhe nome.","Imagine um corpo negro ideal, opaco e não refletor, e aqueça-o.","Ele brilha, e a cor do brilho depende apenas da sua temperatura.","Combine uma luz com o corpo negro cujo brilho parece igual, e essa temperatura, em kelvin, é a sua temperatura de cor.","Aqueça-o mais e o brilho muda, do vermelho, passando pelo branco, em direção ao azul."],
["Por fim, o contraste: a diferença de luminância, ou de cor, que permite a um objeto destacar-se do fundo.","E aqui está o fato-chave.","A sua visão é muito mais sensível a diferenças relativas do que à luminância absoluta.","Duplique a luz numa sala, e a cena parece quase inalterada.","A aparência mantém-se estável através de enormes mudanças de iluminação, porque o seu sistema visual lê razões, não quantidades brutas."]]
ZH=[
["你看到的一切都始于光，你的视觉系统把它变成一幅世界的图景。","它由两个部分协同工作。","光学部分，也就是角膜和晶状体，收集光线并把它聚焦到眼睛里。","神经部分，也就是视网膜和视觉皮层，探测那束光，把它转换成信号并加以解释，构建出你周围一切的心智模型。"],
["视网膜里有两种感光细胞。","第一种是视杆细胞。","视杆细胞负责暗视觉：在弱光和夜晚看东西。","它们极其敏感，能捕捉运动，还覆盖你的周边意识，也就是你视线边缘的动静。","但视杆细胞只报告亮度。","到了夜里，世界仍然有形状和运动，却没有颜色。"],
["视锥细胞是第二种感光细胞，做的是相反的工作。","它们负责明视觉：在明亮的光线下看东西，具有很高的空间敏锐度和清晰的细节。","视锥细胞按波长分为三种类型。","L 视锥响应长波长，也就是红色那一端。","M 视锥响应中等波长，也就是绿色。","S 视锥响应短波长，也就是蓝色。","三个相互重叠的通道：这就是三色视觉，是人类颜色的基础。"],
["把三种视锥的响应放在一起，你就得到一个色彩空间：LMS。","你见过的每一种颜色，都是以三个数字的形式到达的，也就是你的 L、M、S 视锥各自响应的强度。","但不要以为每个 RGB 通道对应一种视锥：不是这样的。","L 和 M 视锥的响应大量重叠，没有任何一个基色只作用于一种视锥。","RGB 给你的是控制力：混合三种基色，你几乎可以调出任何想要的 LMS 响应。","图形管线的每一个阶段都有它自己的色彩空间。","对于处在那条管线末端的视觉系统来说，LMS 就是它的输入色彩空间。"],
["那么，光本身到底是什么？","可见光是你的眼睛能够感知的电磁辐射，仅此而已。","它是电磁波谱中薄薄的一片，波长大约从四百到七百纳米。","一侧是红外线，波长更长，频率更低。","另一侧是紫外线，波长更短，频率更高。","你见过的一切都存在于这条狭窄的波段之内。"],
["光有它自己的颜色，而色温就是给它命名的方式。","想象一个理想的黑体，不透明、不反射，然后加热它。","它会发光，而光的颜色只取决于它的温度。","把一盏光与发光看起来相同的黑体相匹配，那个温度，以开尔文为单位，就是它的色温。","把它加热得更多，光就会移动，从红色，经过白色，向蓝色转变。"],
["最后是对比度：让一个物体能从背景中凸显出来的亮度或颜色上的差异。","而这里有一个关键事实。","你的视觉对相对差异的敏感度，远远高于对绝对亮度的敏感度。","把房间里的光加倍，场景看起来几乎没有变化。","即使照明发生巨大变化，外观依然保持稳定，因为你的视觉系统读取的是比值，而不是原始的数量。"]]
PA=[
["ਜੋ ਕੁਝ ਵੀ ਤੁਸੀਂ ਵੇਖਦੇ ਹੋ ਉਹ ਰੌਸ਼ਨੀ ਵਜੋਂ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਤੁਹਾਡਾ ਦ੍ਰਿਸ਼ਟੀ ਸਿਸਟਮ ਇਸਨੂੰ ਦੁਨੀਆ ਦੀ ਤਸਵੀਰ ਵਿੱਚ ਬਦਲ ਦਿੰਦਾ ਹੈ।","ਇਹ ਦੋ ਹਿੱਸਿਆਂ ਵਿੱਚ ਕੰਮ ਕਰਦਾ ਹੈ।","ਆਪਟੀਕਲ ਹਿੱਸਾ, ਕੌਰਨੀਆ ਅਤੇ ਲੈਂਸ, ਰੌਸ਼ਨੀ ਨੂੰ ਇਕੱਠਾ ਕਰਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ ਅੱਖ ਵਿੱਚ ਫੋਕਸ ਕਰਦਾ ਹੈ।","ਨਿਊਰਲ ਹਿੱਸਾ, ਰੈਟਿਨਾ ਅਤੇ ਵਿਜ਼ੂਅਲ ਕੌਰਟੈਕਸ, ਉਸ ਰੌਸ਼ਨੀ ਨੂੰ ਖੋਜਦਾ ਹੈ, ਇਸਨੂੰ ਸਿਗਨਲਾਂ ਵਿੱਚ ਬਦਲਦਾ ਹੈ ਅਤੇ ਉਨ੍ਹਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰਦਾ ਹੈ, ਤੁਹਾਡੇ ਆਲੇ-ਦੁਆਲੇ ਦੀ ਹਰ ਚੀਜ਼ ਦਾ ਮਾਨਸਿਕ ਮਾਡਲ ਬਣਾਉਂਦਾ ਹੈ।"],
["ਰੈਟਿਨਾ ਦੇ ਅੰਦਰ ਦੋ ਕਿਸਮਾਂ ਦੇ ਫੋਟੋਰੀਸੈਪਟਰ ਹੁੰਦੇ ਹਨ।","ਪਹਿਲਾ ਹੈ ਰੌਡ।","ਰੌਡ ਸਕੋਟੋਪਿਕ ਦ੍ਰਿਸ਼ਟੀ ਚਲਾਉਂਦੇ ਹਨ: ਘੱਟ ਰੌਸ਼ਨੀ ਅਤੇ ਰਾਤ ਨੂੰ ਵੇਖਣਾ।","ਉਹ ਬਹੁਤ ਹੀ ਸੰਵੇਦਨਸ਼ੀਲ ਹਨ, ਉਹ ਗਤੀ ਨੂੰ ਫੜਦੇ ਹਨ, ਅਤੇ ਉਹ ਤੁਹਾਡੀ ਪੈਰੀਫਿਰਲ ਜਾਗਰੂਕਤਾ ਨੂੰ ਕਵਰ ਕਰਦੇ ਹਨ, ਤੁਹਾਡੀ ਨਜ਼ਰ ਦੇ ਕਿਨਾਰੇ ਦੀ ਹਰਕਤ।","ਪਰ ਰੌਡ ਸਿਰਫ਼ ਚਮਕ ਦੀ ਰਿਪੋਰਟ ਕਰਦੇ ਹਨ।","ਰਾਤ ਨੂੰ ਦੁਨੀਆ ਕੋਲ ਅਜੇ ਵੀ ਆਕਾਰ ਅਤੇ ਗਤੀ ਹੁੰਦੀ ਹੈ, ਪਰ ਇਸ ਕੋਲ ਕੋਈ ਰੰਗ ਨਹੀਂ ਹੁੰਦਾ।"],
["ਕੋਨ ਦੂਜਾ ਫੋਟੋਰੀਸੈਪਟਰ ਹੈ, ਅਤੇ ਇਹ ਉਲਟਾ ਕੰਮ ਕਰਦਾ ਹੈ।","ਇਹ ਫੋਟੋਪਿਕ ਦ੍ਰਿਸ਼ਟੀ ਚਲਾਉਂਦਾ ਹੈ: ਚਮਕਦਾਰ ਰੌਸ਼ਨੀ ਵਿੱਚ ਵੇਖਣਾ, ਉੱਚ ਸਥਾਨਿਕ ਤਿੱਖਾਪਨ ਅਤੇ ਸਪਸ਼ਟ ਵੇਰਵੇ ਨਾਲ।","ਕੋਨ ਤਰੰਗ-ਲੰਬਾਈ ਅਨੁਸਾਰ ਤਿੰਨ ਕਿਸਮਾਂ ਵਿੱਚ ਆਉਂਦੇ ਹਨ।","L ਕੋਨ ਲੰਬੀਆਂ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਨੂੰ ਜਵਾਬ ਦਿੰਦੇ ਹਨ, ਲਾਲ ਸਿਰਾ।","M ਕੋਨ ਦਰਮਿਆਨੀਆਂ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਨੂੰ, ਹਰੇ।","S ਕੋਨ ਛੋਟੀਆਂ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਨੂੰ, ਨੀਲੇ।","ਤਿੰਨ ਓਵਰਲੈਪਿੰਗ ਚੈਨਲ: ਇਹੀ ਟ੍ਰਾਈਕ੍ਰੋਮੇਸੀ ਹੈ, ਮਨੁੱਖੀ ਰੰਗ ਦਾ ਆਧਾਰ।"],
["ਤਿੰਨਾਂ ਕੋਨ ਜਵਾਬਾਂ ਨੂੰ ਇਕੱਠੇ ਰੱਖੋ ਅਤੇ ਤੁਹਾਨੂੰ ਇੱਕ ਰੰਗ ਸਪੇਸ ਮਿਲਦੀ ਹੈ: LMS।","ਹਰ ਰੰਗ ਜੋ ਤੁਸੀਂ ਕਦੇ ਵੇਖਿਆ ਹੈ ਤਿੰਨ ਨੰਬਰਾਂ ਵਜੋਂ ਆਇਆ, ਤੁਹਾਡੇ L, M, ਅਤੇ S ਕੋਨਾਂ ਨੇ ਕਿੰਨੀ ਤਾਕਤ ਨਾਲ ਜਵਾਬ ਦਿੱਤਾ।","ਪਰ ਹਰ RGB ਚੈਨਲ ਲਈ ਇੱਕ ਕੋਨ ਕਿਸਮ ਦੀ ਕਲਪਨਾ ਨਾ ਕਰੋ: ਇਹ ਇਸ ਤਰ੍ਹਾਂ ਕੰਮ ਨਹੀਂ ਕਰਦਾ।","L ਅਤੇ M ਕੋਨ ਬਹੁਤ ਜ਼ਿਆਦਾ ਓਵਰਲੈਪ ਕਰਦੇ ਹਨ, ਅਤੇ ਕੋਈ ਵੀ ਪ੍ਰਾਇਮਰੀ ਸਿਰਫ਼ ਇੱਕ ਕੋਨ ਕਿਸਮ ਨਾਲ ਗੱਲ ਨਹੀਂ ਕਰਦਾ।","RGB ਤੁਹਾਨੂੰ ਜੋ ਦਿੰਦਾ ਹੈ ਉਹ ਹੈ ਨਿਯੰਤਰਣ: ਤਿੰਨਾਂ ਪ੍ਰਾਇਮਰੀਆਂ ਨੂੰ ਮਿਲਾਓ, ਅਤੇ ਤੁਸੀਂ ਲਗਭਗ ਕੋਈ ਵੀ LMS ਜਵਾਬ ਡਾਇਲ ਕਰ ਸਕਦੇ ਹੋ ਜੋ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ।","ਗ੍ਰਾਫਿਕਸ ਪਾਈਪਲਾਈਨ ਦਾ ਹਰ ਪੜਾਅ ਆਪਣੀ ਰੰਗ ਸਪੇਸ ਬੋਲਦਾ ਹੈ।","ਉਸ ਪਾਈਪਲਾਈਨ ਦੇ ਅੰਤ ਵਿੱਚ ਦ੍ਰਿਸ਼ਟੀ ਸਿਸਟਮ ਲਈ, LMS ਇਸਦੀ ਇਨਪੁੱਟ ਰੰਗ ਸਪੇਸ ਹੈ।"],
["ਤਾਂ ਫਿਰ ਰੌਸ਼ਨੀ ਆਪ ਕੀ ਹੈ?","ਦਿਖਾਈ ਦੇਣ ਵਾਲੀ ਰੌਸ਼ਨੀ ਇਲੈਕਟ੍ਰੋਮੈਗਨੈਟਿਕ ਰੇਡੀਏਸ਼ਨ ਹੈ ਜੋ ਤੁਹਾਡੀ ਅੱਖ ਸਮਝ ਸਕਦੀ ਹੈ, ਇਸ ਤੋਂ ਵੱਧ ਕੁਝ ਨਹੀਂ।","ਇਹ ਇਲੈਕਟ੍ਰੋਮੈਗਨੈਟਿਕ ਸਪੈਕਟ੍ਰਮ ਦਾ ਇੱਕ ਪਤਲਾ ਟੁਕੜਾ ਹੈ, ਤਰੰਗ-ਲੰਬਾਈਆਂ ਲਗਭਗ ਚਾਰ ਸੌ ਤੋਂ ਸੱਤ ਸੌ ਨੈਨੋਮੀਟਰ ਤੱਕ।","ਇੱਕ ਪਾਸੇ ਇਨਫਰਾਰੈੱਡ ਹੈ, ਲੰਬੀਆਂ ਤਰੰਗ-ਲੰਬਾਈਆਂ, ਘੱਟ ਬਾਰੰਬਾਰਤਾਵਾਂ।","ਦੂਜੇ ਪਾਸੇ ਅਲਟਰਾਵਾਇਲਟ ਹੈ, ਛੋਟੀਆਂ ਅਤੇ ਉੱਚੀਆਂ।","ਜੋ ਕੁਝ ਵੀ ਤੁਸੀਂ ਕਦੇ ਵੇਖਿਆ ਹੈ ਉਹ ਉਸ ਤੰਗ ਬੈਂਡ ਦੇ ਅੰਦਰ ਰਹਿੰਦਾ ਹੈ।"],
["ਰੌਸ਼ਨੀ ਦਾ ਇੱਕ ਰੰਗ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਰੰਗ ਤਾਪਮਾਨ ਇਸਨੂੰ ਨਾਮ ਦਿੰਦਾ ਹੈ।","ਇੱਕ ਆਦਰਸ਼ ਬਲੈਕ ਬਾਡੀ ਦੀ ਕਲਪਨਾ ਕਰੋ, ਅਪਾਰਦਰਸ਼ੀ ਅਤੇ ਗੈਰ-ਪ੍ਰਤੀਬਿੰਬਤ, ਅਤੇ ਇਸਨੂੰ ਗਰਮ ਕਰੋ।","ਇਹ ਚਮਕਦੀ ਹੈ, ਅਤੇ ਚਮਕ ਦਾ ਰੰਗ ਸਿਰਫ਼ ਇਸਦੇ ਤਾਪਮਾਨ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ।","ਇੱਕ ਰੌਸ਼ਨੀ ਨੂੰ ਉਸ ਬਲੈਕ ਬਾਡੀ ਨਾਲ ਮਿਲਾਓ ਜਿਸਦੀ ਚਮਕ ਇੱਕੋ ਜਿਹੀ ਦਿਖਦੀ ਹੈ, ਅਤੇ ਉਹ ਤਾਪਮਾਨ, ਕੈਲਵਿਨ ਵਿੱਚ, ਇਸਦਾ ਰੰਗ ਤਾਪਮਾਨ ਹੈ।","ਇਸਨੂੰ ਹੋਰ ਗਰਮ ਕਰੋ ਅਤੇ ਚਮਕ ਬਦਲਦੀ ਹੈ, ਲਾਲ ਤੋਂ, ਚਿੱਟੇ ਵਿੱਚੋਂ, ਨੀਲੇ ਵੱਲ।"],
["ਅੰਤ ਵਿੱਚ, ਕੰਟ੍ਰਾਸਟ: ਲੂਮੀਨੈਂਸ, ਜਾਂ ਰੰਗ ਵਿੱਚ ਫ਼ਰਕ, ਜੋ ਕਿਸੇ ਵਸਤੂ ਨੂੰ ਇਸਦੇ ਪਿਛੋਕੜ ਤੋਂ ਵੱਖਰਾ ਖੜ੍ਹਾ ਹੋਣ ਦਿੰਦਾ ਹੈ।","ਅਤੇ ਇੱਥੇ ਮੁੱਖ ਤੱਥ ਹੈ।","ਤੁਹਾਡੀ ਦ੍ਰਿਸ਼ਟੀ ਪੂਰਨ ਲੂਮੀਨੈਂਸ ਦੇ ਮੁਕਾਬਲੇ ਸਾਪੇਖਿਕ ਫ਼ਰਕਾਂ ਪ੍ਰਤੀ ਕਿਤੇ ਜ਼ਿਆਦਾ ਸੰਵੇਦਨਸ਼ੀਲ ਹੈ।","ਕਿਸੇ ਕਮਰੇ ਵਿੱਚ ਰੌਸ਼ਨੀ ਦੁੱਗਣੀ ਕਰ ਦਿਓ, ਅਤੇ ਦ੍ਰਿਸ਼ ਲਗਭਗ ਬਦਲਿਆ ਨਹੀਂ ਦਿਖਦਾ।","ਰੌਸ਼ਨੀ ਵਿੱਚ ਵੱਡੀਆਂ ਤਬਦੀਲੀਆਂ ਦੇ ਬਾਵਜੂਦ ਦਿੱਖ ਸਥਿਰ ਰਹਿੰਦੀ ਹੈ, ਕਿਉਂਕਿ ਤੁਹਾਡਾ ਦ੍ਰਿਸ਼ਟੀ ਸਿਸਟਮ ਅਨੁਪਾਤ ਪੜ੍ਹਦਾ ਹੈ, ਕੱਚੀਆਂ ਮਾਤਰਾਵਾਂ ਨਹੀਂ।"]]
LANGS={"en":EN,"fr":FR,"es":ES,"it":IT,"pt":PT,"zh":ZH,"pa":PA}
NAMES={"fr":"Français","es":"Español","it":"Italiano","pt":"Português","zh":"中文（简体）","pa":"ਪੰਜਾਬੀ"}
def dur(p):
    o=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",p],capture_output=True,text=True)
    return float(json.loads(o.stdout)["format"]["duration"])
def seg_durs():
    ds=[]
    for b in range(1,8):
        seg=os.path.join(HERE,"out","seg",f"seg{b}.mp4")
        ds.append(dur(seg) if os.path.exists(seg) else dur(os.path.join(HERE,"audio",f"beat{b}.mp3"))/ATEMPO)
    return ds
def weight(s): return len(s.split()) if " " in s else len(s)
def srt_time(t):
    ms=int(round(t*1000)); h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
def beat_chunks(beat, lang):
    """Cues for one beat: every sentence chunked by panels.cue_chunks.
    English uses the PIL line measure too, so its cues are identical
    to the burned portrait .ass cues."""
    measure = (lambda t: len(panels.cap_lines(t))) if lang == "en" else None
    return [c for s in beat for c in panels.cue_chunks(s, lang, measure)]


def write_srt(lang,beats,ds):
    lines,n,offset=[],0,0.0
    for beat,d in zip(beats,ds):
        chunks = beat_chunks(beat, lang)
        total=sum(weight(c) for c in chunks); t=offset
        for s in chunks:
            sd=d*weight(s)/total; n+=1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t+sd)}\n{s}\n"); t+=sd
        offset+=d
    p=os.path.join(SUBS,f"ep13-light-perception.{lang}.srt")
    open(p,"w",encoding="utf-8").write("\n".join(lines)); return p,n
def write_md(lang,beats):
    out=[f"# Episode 13 \u2014 Light and Perception \u2014 script ({NAMES[lang]})\n","Machine draft \u2014 native review recommended before publishing.\n","Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.\n"]
    for i,beat in enumerate(beats):
        out.append(f"## Beat {i+1} \u2014 {panels.TITLES[i]}"); out.append('"'+' '.join(beat)+'"\n')
    p=os.path.join(HERE,f"script.{lang}.md"); open(p,"w",encoding="utf-8").write("\n".join(out)); return p
def main():
    ds=seg_durs(); print("seg durs",[round(d,2) for d in ds],"total",round(sum(ds),2))
    counts={}
    for lang,beats in LANGS.items():
        assert len(beats)==7,lang
        for b,(tb,eb) in enumerate(zip(beats,EN)): assert len(tb)==len(eb),f"{lang} beat {b+1}: {len(tb)}!={len(eb)}"
        p,n=write_srt(lang,beats,ds); counts[lang]=n; print("srt",p,n)
        if lang!="en": print("script",write_md(lang,beats))
    print("cue counts per language (differ by design):", counts)
if __name__=="__main__": main()
