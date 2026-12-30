"""Subtitles for the ProPhoto RGB episode — What is ProPhoto RGB? (Ep130)

Authored Dec 30, 2026. Eight languages: the English track plus
sentence-aligned translations in French, Spanish, Italian, Brazilian
Portuguese, European Portuguese, Chinese and Punjabi (one label per
language, Portuguese split as the sole exception — the series
pattern). Translations are machine drafts (see the script.<lang>.md
headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus TAIL_PAD —
exactly the way build_umbrella derives them. Sentence windows come
from panels.sentence_windows (ASR word onsets). English chunks are
timed by the measured onset of the first word of each chunk
(panels.chunk_bounds), so the English SRT cues are identical to the
burned portrait .ass cues; other languages split each sentence
window by word share (character share for Chinese).

Outputs: subtitles/prophoto-rgb.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/prophoto-rgb.en.studio.srt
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






FR = [['Adobe RGB était le compromis : assez large pour la presse, assez petit pour que huit bits survivent.', "Les ingénieurs de Kodak ont reçu la consigne inverse : construire un espace de travail si large que pratiquement toutes les couleurs qu'un appareil photo peut capturer, et toutes les couleurs de surface réelles, tiennent dedans — avec de la marge.", "L'espace construit par Kodak a été normalisé sous le nom de ROMM RGB — Reference Output Medium Metric — et les produits Adobe l'ont popularisé sous un nom plus convivial : ProPhoto RGB.", "Rien en lui n'est adapté à un écran ni à une presse.", "C'est d'abord un conteneur d'édition et d'archivage : tout garder maintenant, et décider plus tard ce qu'une sortie peut montrer."], ['Trois primaires et un point blanc le définissent — et deux des nombres devraient vous arrêter.', 'Le rouge se situe à 0,7347, 0,2653 — pratiquement sur le lieu spectral lui-même.', 'Le vert, à 0,1596, 0,8404, longe le bord de la région visible.', "Le bleu est le choc : 0,0366, 0,0001 — entièrement en dehors du lieu, une couleur qu'aucune lumière réelle ne peut être.", "Le point blanc est D50, le blanc du monde de l'impression — pas le D65 des écrans.", 'Le transfert est un gamma 1,8, avec un court segment droit près du noir, là où une loi de puissance pure écraserait les ombres.'], ["Un triangle aussi grand achète sa couverture avec des couleurs qui n'existent pas.", "Environ un huitième de tout ce que ProPhoto peut encoder — environ 13 % de sa gamme — est constitué de couleurs imaginaires : des valeurs de code qu'aucun œil ne verra jamais.", 'Cette place vide est le but : le triangle couvre environ 90 % des couleurs de surface réelles — la classe des couleurs que les objets réels réfléchissent.', 'Mais cette place a un prix, et le prix, ce sont les bits.', "Étalez huit bits par canal sur autant d'espace, et les pas entre codes voisins deviennent visibles : les ciels lisses et les fonds de studio se brisent en bandes.", "Seize bits par canal sont en pratique obligatoires — le conseil d'Adobe est direct : ne modifiez jamais ProPhoto en huit bits."], ["ProPhoto vit donc là où vivent les originaux : au sommet de la chaîne d'édition, pas à sa fin.", "Les éditeurs raw y gardent leur espace de travail — l'espace de développement interne de Lightroom, par exemple, partage les primaires de ProPhoto et son blanc D50, avec une courbe de tonalité linéaire.", "Rien de ce que vous possédez ne peut afficher la majeure partie de cet espace : chaque moniteur et chaque imprimante montre un espace plus petit, donc la livraison signifie toujours convertir vers le bas — vers sRGB pour le web, ou vers un profil de presse pour l'impression.", 'Traitez-le comme le négatif, pas comme le tirage : le conteneur le plus large que vous gardez, à partir duquel chaque version plus petite est fabriquée.', 'La photographie a répondu à « tout garder » en allant au large — au-delà du bord de la vision elle-même.', 'Ensuite, la réponse du cinéma au même instinct : ACEScg, qui garde tout en devenant référencé à la scène.']]

ES = [['Adobe RGB era el compromiso: lo bastante amplio para la prensa, lo bastante pequeño para que ocho bits sobrevivieran.', 'Los ingenieros de Kodak recibieron el encargo opuesto: construir un espacio de trabajo tan amplio que prácticamente todos los colores que una cámara puede capturar, y todos los colores de superficie reales, quepan dentro — con espacio de sobra.', 'El espacio que construyó Kodak se estandarizó como ROMM RGB —Reference Output Medium Metric— y los productos de Adobe lo popularizaron con un nombre más amable: ProPhoto RGB.', 'Nada en él está ajustado a una pantalla ni a una prensa.', 'Es primero un contenedor de edición y archivo: guardarlo todo ahora, y decidir después qué puede mostrar cada salida.'], ['Tres primarios y un punto blanco lo definen — y dos de los números deberían detenerte.', 'El rojo está en 0,7347, 0,2653 — esencialmente sobre el propio locus espectral.', 'El verde, en 0,1596, 0,8404, roza el borde de la región visible.', 'El azul es el golpe: 0,0366, 0,0001 — fuera del locus por completo, un color que ninguna luz real puede ser.', 'El punto blanco es D50, el blanco del mundo de la impresión — no el D65 de las pantallas.', 'La transferencia es un gamma 1,8, con un corto tramo recto cerca del negro, donde una ley de potencia pura aplastaría las sombras.'], ['Un triángulo tan grande compra su cobertura con colores que no existen.', 'Aproximadamente una octava parte de todo lo que ProPhoto puede codificar —alrededor del 13 % de su gama— son colores imaginarios: valores de código que ningún ojo verá jamás.', 'Ese espacio vacío es el objetivo: el triángulo cubre alrededor del 90 % de los colores de superficie reales — la clase de colores que los objetos reales reflejan.', 'Pero el espacio tiene un precio, y el precio son los bits.', 'Reparte ocho bits por canal sobre tanto espacio, y los pasos entre códigos vecinos se hacen visibles: los cielos suaves y los fondos de estudio se rompen en bandas.', 'Dieciséis bits por canal son en la práctica obligatorios — la guía de Adobe es tajante: nunca edites ProPhoto en ocho bits.'], ['Así que ProPhoto vive donde viven los másteres: en lo alto de la cadena de edición, no al final.', 'Los editores de raw mantienen en él su espacio de trabajo — el espacio interno de revelado de Lightroom, por ejemplo, comparte los primarios de ProPhoto y su blanco D50, con una curva tonal lineal.', 'Nada de lo que tienes puede mostrar la mayor parte de este espacio: cada monitor y cada impresora muestra un espacio más pequeño, así que entregar siempre significa convertir hacia abajo — a sRGB para la web, o a un perfil de prensa para imprimir.', 'Trátalo como el negativo, no como la copia: el contenedor más amplio que guardas, del que se fabrica cada versión más pequeña.', 'La fotografía fija respondió a «guardarlo todo» yendo a lo ancho — más allá del borde de la propia visión.', 'A continuación, la respuesta del cine al mismo instinto: ACEScg, que lo guarda todo volviéndose referido a la escena.']]

IT = [['Adobe RGB era il compromesso: abbastanza ampio per la stampa, abbastanza piccolo perché otto bit sopravvivessero.', "Gli ingegneri Kodak ricevettero l'incarico opposto: costruire uno spazio di lavoro così ampio che praticamente tutti i colori che una fotocamera può catturare, e tutti i colori di superficie reali, ci stiano dentro — con spazio in più.", 'Lo spazio costruito da Kodak fu standardizzato come ROMM RGB — Reference Output Medium Metric — e i prodotti Adobe lo resero popolare con un nome più amichevole: ProPhoto RGB.', 'Niente in esso è adattato a uno schermo o a una stampa.', 'È prima di tutto un contenitore di editing e archiviazione: tenere tutto adesso, e decidere dopo cosa ogni uscita può mostrare.'], ['Tre primari e un punto di bianco lo definiscono — e due dei numeri dovrebbero fermarti.', 'Il rosso sta a 0,7347, 0,2653 — essenzialmente sul luogo spettrale stesso.', 'Il verde, a 0,1596, 0,8404, sfiora il bordo della regione visibile.', 'Il blu è lo shock: 0,0366, 0,0001 — interamente fuori dal luogo, un colore che nessuna luce reale può essere.', 'Il punto di bianco è D50, il bianco del mondo della stampa — non il D65 degli schermi.', 'Il trasferimento è un gamma 1,8, con un breve tratto rettilineo vicino al nero, dove una pura legge di potenza schiaccerebbe le ombre.'], ['Un triangolo così grande compra la sua copertura con colori che non esistono.', 'Circa un ottavo di tutto ciò che ProPhoto può codificare — circa il 13% della sua gamma — sono colori immaginari: valori di codice che nessun occhio vedrà mai.', 'Quello spazio vuoto è lo scopo: il triangolo copre circa il 90% dei colori di superficie reali — la classe di colori che gli oggetti reali riflettono.', 'Ma lo spazio ha un prezzo, e il prezzo sono i bit.', 'Distribuisci otto bit per canale su tanto spazio, e i passi tra codici vicini diventano visibili: cieli lisci e fondali da studio si spezzano in bande.', 'Sedici bit per canale sono in pratica obbligatori — la guida di Adobe è netta: non modificare mai ProPhoto a otto bit.'], ['Così ProPhoto vive dove vivono i master: in cima alla catena di editing, non alla fine.', 'Gli editor di raw vi mantengono il loro spazio di lavoro — lo spazio di sviluppo interno di Lightroom, per esempio, condivide i primari di ProPhoto e il suo bianco D50, con una curva tonale lineare.', 'Niente di ciò che possiedi può mostrare la maggior parte di questo spazio: ogni monitor e ogni stampante mostra uno spazio più piccolo, quindi la consegna significa sempre convertire verso il basso — in sRGB per il web, o in un profilo di stampa per la stampa.', 'Trattalo come il negativo, non come la stampa: il contenitore più ampio che conservi, dal quale viene prodotta ogni versione più piccola.', 'La fotografia fissa ha risposto a «tenere tutto» andando in larghezza — oltre il bordo della visione stessa.', 'Poi, la risposta del cinema allo stesso istinto: ACEScg, che tiene tutto diventando riferito alla scena.']]

PT_BR = [['O Adobe RGB era o compromisso: largo o bastante para a imprensa, pequeno o bastante para oito bits sobreviverem.', 'Os engenheiros da Kodak receberam a tarefa oposta: construir um espaço de trabalho tão largo que praticamente todas as cores que uma câmera pode capturar, e todas as cores de superfície reais, caibam dentro dele — com espaço de sobra.', 'O espaço que a Kodak construiu foi padronizado como ROMM RGB — Reference Output Medium Metric — e os produtos da Adobe o popularizaram com um nome mais amigável: ProPhoto RGB.', 'Nada nele é ajustado a uma tela ou a uma prensa.', 'Ele é, antes de tudo, um contêiner de edição e arquivamento: guardar tudo agora, e decidir depois o que cada saída pode mostrar.'], ['Três primárias e um ponto de branco o definem — e dois dos números deveriam fazer você parar.', 'O vermelho está em 0,7347, 0,2653 — essencialmente sobre o próprio locus espectral.', 'O verde, em 0,1596, 0,8404, roça a borda da região visível.', 'O azul é o choque: 0,0366, 0,0001 — inteiramente fora do locus, uma cor que nenhuma luz real pode ser.', 'O ponto de branco é D50, o branco do mundo da impressão — não o D65 das telas.', 'A transferência é um gama 1,8, com um trecho reto curto perto do preto, onde uma lei de potência pura esmagaria as sombras.'], ['Um triângulo tão grande compra sua cobertura com cores que não existem.', 'Aproximadamente um oitavo de tudo o que o ProPhoto pode codificar — cerca de 13% de sua gama — são cores imaginárias: valores de código que nenhum olho jamais verá.', 'Esse espaço vazio é o objetivo: o triângulo cobre cerca de 90% das cores de superfície reais — a classe de cores que os objetos reais refletem.', 'Mas o espaço tem um preço, e o preço são os bits.', 'Espalhe oito bits por canal por tanto espaço, e os degraus entre códigos vizinhos ficam visíveis: céus suaves e fundos de estúdio se quebram em faixas.', 'Dezesseis bits por canal são, na prática, obrigatórios — a orientação da Adobe é direta: nunca edite o ProPhoto em oito bits.'], ['Então o ProPhoto vive onde vivem os masters: no topo da cadeia de edição, não no fim dela.', 'Os editores de raw mantêm nele seu espaço de trabalho — o espaço interno de revelação do Lightroom, por exemplo, compartilha as primárias do ProPhoto e seu branco D50, com uma curva tonal linear.', 'Nada do que você possui pode exibir a maior parte desse espaço: cada monitor e cada impressora mostra um espaço menor, então a entrega sempre significa converter para baixo — para sRGB na web, ou para um perfil de prensa na impressão.', 'Trate-o como o negativo, não como a cópia: o contêiner mais largo que você guarda, do qual cada versão menor é feita.', "A fotografia fixa respondeu a 'guardar tudo' indo para o largo — além da borda da própria visão.", 'A seguir, a resposta do cinema ao mesmo instinto: o ACEScg, que guarda tudo ao se tornar referido à cena.']]

PT_PT = [['O Adobe RGB era o compromisso: suficientemente amplo para a imprensa, suficientemente pequeno para que oito bits sobrevivessem.', 'Os engenheiros da Kodak receberam a tarefa oposta: construir um espaço de trabalho tão amplo que praticamente todas as cores que uma câmara pode captar, e todas as cores de superfície reais, caibam dentro dele — com margem de sobra.', 'O espaço construído pela Kodak foi normalizado como ROMM RGB — Reference Output Medium Metric — e os produtos da Adobe popularizaram-no com um nome mais amigável: ProPhoto RGB.', 'Nada nele está ajustado a um ecrã nem a uma prensa.', 'É, antes de mais, um contentor de edição e arquivo: guardar tudo agora, e decidir depois o que cada saída pode mostrar.'], ['Três primárias e um ponto de branco definem-no — e dois dos números deveriam fazê-lo parar.', 'O vermelho está em 0,7347, 0,2653 — essencialmente sobre o próprio locus espectral.', 'O verde, em 0,1596, 0,8404, roça o bordo da região visível.', 'O azul é o choque: 0,0366, 0,0001 — inteiramente fora do locus, uma cor que nenhuma luz real pode ser.', 'O ponto de branco é D50, o branco do mundo da impressão — não o D65 dos ecrãs.', 'A transferência é um gama 1,8, com um troço reto curto perto do preto, onde uma lei de potência pura esmagaria as sombras.'], ['Um triângulo tão grande compra a sua cobertura com cores que não existem.', 'Aproximadamente um oitavo de tudo o que o ProPhoto pode codificar — cerca de 13% da sua gama — são cores imaginárias: valores de código que nenhum olho verá jamais.', 'Esse espaço vazio é o objetivo: o triângulo cobre cerca de 90% das cores de superfície reais — a classe de cores que os objetos reais refletem.', 'Mas o espaço tem um preço, e o preço são os bits.', 'Distribua oito bits por canal por tanto espaço, e os degraus entre códigos vizinhos tornam-se visíveis: céus suaves e fundos de estúdio partem-se em bandas.', 'Dezasseis bits por canal são, na prática, obrigatórios — a orientação da Adobe é direta: nunca edite o ProPhoto em oito bits.'], ['Assim, o ProPhoto vive onde vivem os masters: no topo da cadeia de edição, não no fim dela.', 'Os editores de raw mantêm nele o seu espaço de trabalho — o espaço interno de revelação do Lightroom, por exemplo, partilha as primárias do ProPhoto e o seu branco D50, com uma curva tonal linear.', 'Nada do que possui pode apresentar a maior parte deste espaço: cada monitor e cada impressora mostra um espaço mais pequeno, pelo que a entrega significa sempre converter para baixo — para sRGB na web, ou para um perfil de prensa na impressão.', 'Trate-o como o negativo, não como a cópia: o contentor mais amplo que guarda, a partir do qual cada versão mais pequena é feita.', "A fotografia fixa respondeu a 'guardar tudo' indo para o amplo — para lá do bordo da própria visão.", 'A seguir, a resposta do cinema ao mesmo instinto: o ACEScg, que guarda tudo ao tornar-se referido à cena.']]

ZH = [['Adobe RGB是妥协:足够宽以容纳印刷,又足够小让八位存活下来。', '柯达的工程师接到的任务正相反:构建一个如此宽广的工作空间,让相机能捕捉到的几乎所有颜色、以及所有真实的表面颜色,都能装在里面——还有余量。', '柯达构建的这个空间被标准化为ROMM RGB——参考输出介质度量——Adobe的产品用一个更友好的名字推广了它:ProPhoto RGB。', '它的一切都不与任何屏幕或印刷机匹配。', '它首先是一个编辑和存档容器:现在把一切都保存下来,以后再决定每种输出能显示什么。'], ['三个原色和一个白点定义了它——其中两个数字应该让你停下来。', '红色位于0.7347,0.2653——基本上就在光谱轨迹本身上。', '绿色位于0.1596,0.8404,紧贴可见区域的边缘。', '蓝色才是震撼:0.0366,0.0001——完全在轨迹之外,一种任何真实光线都不可能呈现的颜色。', '白点是D50,印刷世界的白——不是屏幕的D65。', '传递函数是伽马1.8,在接近黑色处有一小段直线段,在那里纯幂律会压碎阴影。'], ['这么大的三角形,是用不存在的颜色买来的覆盖范围。', 'ProPhoto能编码的一切中,大约八分之一——约13%的色域——是虚构颜色:任何眼睛永远看不到的代码值。', '这片空房间正是目的所在:这个三角形覆盖了约90%的真实表面颜色——真实物体反射的那一类颜色。', '但房间是有代价的,代价就是比特。', '把每通道八位摊到这么大的空间上,相邻代码之间的步长变得可见:平滑的天空和影棚背景会断裂成条带。', '每通道十六位实际上是强制性的——Adobe自己的指南直截了当:绝不要用八位编辑ProPhoto。'], ['所以ProPhoto生活在母版生活的地方:在编辑链的顶端,而不是末端。', 'Raw编辑器把它们的工作空间放在里面——例如Lightroom的内部冲洗空间与ProPhoto共享原色和D50白点,只是使用线性色调曲线。', '你拥有的任何设备都显示不了它的大部分:每台显示器和打印机显示的都是更小的空间,所以交付总是意味着向下转换——为网络转到sRGB,或为印刷转到印刷配置文件。', '把它当作底片,而不是照片:你保留的最宽的容器,每一个更小的版本都由它制成。', "静态摄影对'保留一切'的回答是走向宽广——越过视觉本身的边缘。", '接下来是电影对同一直觉的回答:ACEScg,它通过成为场景参照来保留一切。']]

PA = [['Adobe RGB ਸਮਝੌਤਾ ਸੀ: ਪ੍ਰੈਸ ਲਈ ਕਾਫ਼ੀ ਚੌੜਾ, ਅੱਠ ਬਿੱਟਾਂ ਦੇ ਬਚਣ ਲਈ ਕਾਫ਼ੀ ਛੋਟਾ।', 'Kodak ਦੇ ਇੰਜੀਨੀਅਰਾਂ ਨੂੰ ਉਲਟਾ ਕੰਮ ਮਿਲਿਆ: ਇੱਕ ਇੰਨਾ ਚੌੜਾ ਵਰਕਿੰਗ ਸਪੇਸ ਬਣਾਓ ਕਿ ਲਗਭਗ ਹਰ ਰੰਗ ਜੋ ਕੈਮਰਾ ਫੜ ਸਕਦਾ ਹੈ, ਅਤੇ ਹਰ ਅਸਲੀ ਸਤਹ ਰੰਗ, ਇਸ ਵਿੱਚ ਸਮਾ ਜਾਵੇ — ਥਾਂ ਬਚੀ ਰਹੇ।', 'Kodak ਨੇ ਜੋ ਸਪੇਸ ਬਣਾਇਆ ਉਹ ROMM RGB — Reference Output Medium Metric — ਵਜੋਂ ਮਾਨਕੀਕ੍ਰਿਤ ਹੋਇਆ, ਅਤੇ Adobe ਦੇ ਉਤਪਾਦਾਂ ਨੇ ਇਸ ਨੂੰ ਇੱਕ ਦੋਸਤਾਨਾ ਨਾਮ ਹੇਠ ਪ੍ਰਸਿੱਧ ਕੀਤਾ: ProPhoto RGB।', 'ਇਸ ਵਿੱਚ ਕੁਝ ਵੀ ਕਿਸੇ ਸਕ੍ਰੀਨ ਜਾਂ ਪ੍ਰੈਸ ਨਾਲ ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ।', 'ਇਹ ਪਹਿਲਾਂ ਇੱਕ ਸੰਪਾਦਨ ਅਤੇ ਪੁਰਾਲੇਖ ਕੰਟੇਨਰ ਹੈ: ਸਭ ਕੁਝ ਹੁਣੇ ਰੱਖੋ, ਅਤੇ ਬਾਅਦ ਵਿੱਚ ਫੈਸਲਾ ਕਰੋ ਕਿ ਹਰ ਆਉਟਪੁੱਟ ਕੀ ਦਿਖਾ ਸਕਦੀ ਹੈ।'], ['ਤਿੰਨ ਪ੍ਰਾਇਮਰੀ ਅਤੇ ਇੱਕ ਸਫ਼ੈਦ ਬਿੰਦੂ ਇਸ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੇ ਹਨ — ਅਤੇ ਦੋ ਨੰਬਰ ਤੁਹਾਨੂੰ ਰੋਕ ਦੇਣੇ ਚਾਹੀਦੇ ਹਨ।', "ਲਾਲ 0.7347, 0.2653 'ਤੇ ਬੈਠਾ ਹੈ — ਅਸਲ ਵਿੱਚ ਸਪੈਕਟ੍ਰਲ ਲੋਕਸ 'ਤੇ ਹੀ।", "ਹਰਾ, 0.1596, 0.8404 'ਤੇ, ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਖੇਤਰ ਦੇ ਕਿਨਾਰੇ ਨੂੰ ਛੂਹਦਾ ਹੈ।", 'ਨੀਲਾ ਝਟਕਾ ਹੈ: 0.0366, 0.0001 — ਲੋਕਸ ਤੋਂ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬਾਹਰ, ਇੱਕ ਰੰਗ ਜੋ ਕੋਈ ਅਸਲੀ ਰੋਸ਼ਨੀ ਨਹੀਂ ਹੋ ਸਕਦੀ।', 'ਸਫ਼ੈਦ ਬਿੰਦੂ D50 ਹੈ, ਛਪਾਈ ਦੀ ਦੁਨੀਆ ਦਾ ਸਫ਼ੈਦ — ਸਕ੍ਰੀਨਾਂ ਦਾ D65 ਨਹੀਂ।', 'ਟ੍ਰਾਂਸਫਰ ਗਾਮਾ 1.8 ਹੈ, ਕਾਲੇ ਦੇ ਨੇੜੇ ਇੱਕ ਛੋਟੀ ਸਿੱਧੀ ਪੂਛ ਨਾਲ, ਜਿੱਥੇ ਸ਼ੁੱਧ ਪਾਵਰ ਨਿਯਮ ਪਰਛਾਵਿਆਂ ਨੂੰ ਕੁਚਲ ਦੇਵੇਗਾ।'], ['ਇੰਨਾ ਵੱਡਾ ਤਿਕੋਣ ਆਪਣੀ ਕਵਰੇਜ ਉਨ੍ਹਾਂ ਰੰਗਾਂ ਨਾਲ ਖਰੀਦਦਾ ਹੈ ਜੋ ਮੌਜੂਦ ਨਹੀਂ ਹਨ।', 'ProPhoto ਜੋ ਕੁਝ ਵੀ ਏਨਕੋਡ ਕਰ ਸਕਦਾ ਹੈ ਉਸ ਦਾ ਲਗਭਗ ਅੱਠਵਾਂ ਹਿੱਸਾ — ਇਸ ਦੇ ਗੈਮਟ ਦਾ ਲਗਭਗ 13 ਪ੍ਰਤੀਸ਼ਤ — ਕਾਲਪਨਿਕ ਰੰਗ ਹਨ: ਕੋਡ ਮੁੱਲ ਜੋ ਕੋਈ ਅੱਖ ਕਦੇ ਨਹੀਂ ਦੇਖੇਗੀ।', 'ਉਹ ਖਾਲੀ ਥਾਂ ਹੀ ਮਕਸਦ ਹੈ: ਤਿਕੋਣ ਅਸਲੀ ਸਤਹ ਰੰਗਾਂ ਦਾ ਲਗਭਗ 90 ਪ੍ਰਤੀਸ਼ਤ ਕਵਰ ਕਰਦਾ ਹੈ — ਰੰਗਾਂ ਦੀ ਉਹ ਸ਼੍ਰੇਣੀ ਜੋ ਅਸਲੀ ਵਸਤੂਆਂ ਪਰਤਾਉਂਦੀਆਂ ਹਨ।', 'ਪਰ ਥਾਂ ਦੀ ਕੀਮਤ ਹੈ, ਅਤੇ ਕੀਮਤ ਬਿੱਟ ਹਨ।', "ਇੰਨੀ ਥਾਂ 'ਤੇ ਪ੍ਰਤੀ ਚੈਨਲ ਅੱਠ ਬਿੱਟ ਫੈਲਾਓ, ਅਤੇ ਗੁਆਂਢੀ ਕੋਡਾਂ ਵਿਚਕਾਰ ਕਦਮ ਦਿਖਾਈ ਦੇਣ ਲੱਗਦੇ ਹਨ: ਮੁਲਾਇਮ ਅਸਮਾਨ ਅਤੇ ਸਟੂਡੀਓ ਪਿਛੋਕੜ ਪੱਟੀਆਂ ਵਿੱਚ ਟੁੱਟ ਜਾਂਦੇ ਹਨ।", 'ਪ੍ਰਤੀ ਚੈਨਲ ਸੋਲਾਂ ਬਿੱਟ ਅਸਲ ਵਿੱਚ ਲਾਜ਼ਮੀ ਹਨ — Adobe ਦੀ ਆਪਣੀ ਹਦਾਇਤ ਸਪਸ਼ਟ ਹੈ: ProPhoto ਨੂੰ ਕਦੇ ਅੱਠ ਬਿੱਟਾਂ ਵਿੱਚ ਸੰਪਾਦਿਤ ਨਾ ਕਰੋ।'], ["ਇਸ ਲਈ ProPhoto ਉੱਥੇ ਰਹਿੰਦਾ ਹੈ ਜਿੱਥੇ ਮਾਸਟਰ ਰਹਿੰਦੇ ਹਨ: ਸੰਪਾਦਨ ਲੜੀ ਦੇ ਸਿਖਰ 'ਤੇ, ਇਸ ਦੇ ਅੰਤ 'ਤੇ ਨਹੀਂ।", 'Raw ਸੰਪਾਦਕ ਆਪਣੀ ਵਰਕਿੰਗ ਥਾਂ ਇਸ ਵਿੱਚ ਰੱਖਦੇ ਹਨ — Lightroom ਦੀ ਅੰਦਰੂਨੀ ਡਿਵੈਲਪ ਸਪੇਸ, ਉਦਾਹਰਣ ਲਈ, ProPhoto ਦੇ ਪ੍ਰਾਇਮਰੀ ਅਤੇ ਇਸ ਦਾ D50 ਸਫ਼ੈਦ ਸਾਂਝਾ ਕਰਦੀ ਹੈ, ਇੱਕ ਲੀਨੀਅਰ ਟੋਨ ਕਰਵ ਨਾਲ।', 'ਤੁਹਾਡੇ ਕੋਲ ਜੋ ਕੁਝ ਹੈ ਉਹ ਇਸ ਦਾ ਜ਼ਿਆਦਾਤਰ ਹਿੱਸਾ ਨਹੀਂ ਦਿਖਾ ਸਕਦਾ: ਹਰ ਮਾਨੀਟਰ ਅਤੇ ਪ੍ਰਿੰਟਰ ਇੱਕ ਛੋਟਾ ਸਪੇਸ ਦਿਖਾਉਂਦਾ ਹੈ, ਇਸ ਲਈ ਡਿਲਿਵਰੀ ਦਾ ਮਤਲਬ ਹਮੇਸ਼ਾ ਹੇਠਾਂ ਬਦਲਣਾ ਹੈ — ਵੈੱਬ ਲਈ sRGB ਵਿੱਚ, ਜਾਂ ਛਪਾਈ ਲਈ ਪ੍ਰੈਸ ਪ੍ਰੋਫਾਈਲ ਵਿੱਚ।', 'ਇਸ ਨੂੰ ਨੈਗੇਟਿਵ ਸਮਝੋ, ਪ੍ਰਿੰਟ ਨਹੀਂ: ਸਭ ਤੋਂ ਚੌੜਾ ਕੰਟੇਨਰ ਜੋ ਤੁਸੀਂ ਰੱਖਦੇ ਹੋ, ਜਿਸ ਤੋਂ ਹਰ ਛੋਟਾ ਸੰਸਕਰਣ ਬਣਦਾ ਹੈ।', "ਸਟਿੱਲ ਫੋਟੋਗ੍ਰਾਫੀ ਨੇ 'ਸਭ ਕੁਝ ਰੱਖੋ' ਦਾ ਜਵਾਬ ਚੌੜਾ ਜਾ ਕੇ ਦਿੱਤਾ — ਨਜ਼ਰ ਦੇ ਕਿਨਾਰੇ ਤੋਂ ਵੀ ਪਾਰ।", 'ਅੱਗੇ, ਉਸੇ ਸਹਿਜ ਦਾ ਸਿਨੇਮਾ ਦਾ ਜਵਾਬ: ACEScg, ਜੋ ਸੀਨ-ਰੈਫਰੈਂਸਡ ਹੋ ਕੇ ਸਭ ਕੁਝ ਰੱਖਦਾ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"prophoto-rgb.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "prophoto-rgb.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Lose Nothing the Camera Sees', 2: 'Primaries Past the Edge of Vision', 3: 'The Tax: Imaginary Colors, Sixteen Bits', 4: 'A Master Space, Never a Delivery Space'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is ProPhoto RGB? ({NAMES[lang]})",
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
