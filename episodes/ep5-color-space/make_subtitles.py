#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 5 — Color Space, 8 languages.
English from panels.DISPLAY; translations sentence-aligned 1:1, glossary terms
(color space = espace de couleur / espacio de color / spazio colore /
espaço de cor / 色彩空间 / ਰੰਗ ਸਪੇਸ; primary colors per glossary).
Timing: word-share within each beat, beat offsets from out/seg durations."""
import json, os, re, subprocess, sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import panels
SUBS=os.path.join(HERE,"subtitles"); os.makedirs(SUBS,exist_ok=True)
ATEMPO=0.92
EN = [panels.split_sentences(t) for t in panels.DISPLAY]
FR=[
["Un modèle de couleur n'est qu'une idée : une façon d'écrire une couleur comme un tuple de nombres.","Trois nombres pour RGB.","Mais les nombres seuls ne disent pas à un écran quoi afficher.","Un espace de couleur fixe ce modèle.","Il définit les primaires exactes, et le blanc exact, pour que les mêmes nombres signifient la même couleur sur un appareil réel, à chaque fois.","Certains espaces sont même physiques : un livre d'échantillons imprimés, chacun avec un nom et un numéro, que l'on compare à l'œil."],
["Une fois un espace défini, il ne peut atteindre que certaines couleurs, pas toutes.","Cet ensemble atteignable, c'est son gamut.","Pour un système à trois primaires, on dessine le gamut comme un triangle.","Chaque point à l'intérieur du triangle est une couleur que l'espace peut reproduire, en mélangeant ses trois primaires en quantités différentes.","Chaque point à l'extérieur est hors d'atteinte.","Deux coordonnées suffisent pour situer toute couleur contenue dans le triangle : ses x et y sur le diagramme."],
["Voici maintenant la carte sous chaque gamut : le diagramme de chromaticité.","Chaque couleur qu'un œil humain peut voir y a sa place, fixée par deux coordonnées : son x et son y.","Tracez-les toutes, et elles remplissent cette étrange forme de chausse-pied.","Son bord courbe est le lieu spectral : la lumière spectrale pure, une longueur d'onde à la fois.","Le bord droit est la ligne des pourpres : les deux extrémités mélangées, qu'aucune longueur d'onde unique ne peut produire.","Chaque triangle de gamut vit à l'intérieur de ce chausse-pied, et aucun ne peut jamais le remplir."],
["Les primaires sont les ingrédients : les trois lumières, ou colorants, à partir desquels tout le reste est mélangé.","Changez une primaire, et vous changez tout le triangle.","sRGB et Adobe RGB utilisent le même modèle RGB, et partagent leurs primaires rouge et bleue.","Mais Adobe RGB choisit une primaire verte plus verte, plus saturée.","Ce seul coin tire vers l'extérieur, le triangle grandit, et l'espace peut reproduire des verts et des cyans vifs que sRGB ne peut tout simplement pas atteindre."],
["Déplacer une couleur d'un espace de couleur à un autre semble abstrait, mais imaginez-le comme de la géométrie.","Une couleur est un point dans un espace en trois dimensions, et un gamut est un volume — sur un diagramme de chromaticité, son ombre est un triangle.","Le remapping soulève tout le volume et le transporte dans le nouvel espace : étiré, tourné, cisaillé.","Entre deux espaces RGB, ce déplacement est une matrice trois par trois.","Les points qui atterrissent hors du nouveau volume n'ont pas de place : ils sont écrêtés, ou recompressés à l'intérieur.","Et il y a un piège quand le nouveau gamut est plus grand.","Vos valeurs de code forment une grille : à huit bits, deux cent cinquante-six pas par axe.","Étalez cette grille sur un volume plus grand, et chaque pas couvre plus de couleur.","Les couleurs du petit espace finissent par n'utiliser qu'une fraction des codes — effectivement moins de bits par couleur, une quantification plus grossière, un banding plus proche qu'on ne le pense.","C'est pourquoi les conversions vers un large gamut ont leur place en seize bits, ou en virgule flottante."],
["Le blanc semble évident, jusqu'à ce qu'il faille le définir.","Dans un espace de couleur, le blanc est un point choisi, pas un fait de la nature.","D65 signifie un blanc comme la lumière moyenne du jour, à six mille cinq cents kelvins.","D50 est plus chaud, à cinq mille kelvins.","Ces nombres sont des températures de couleur : la couleur d'un corps noir chauffé jusqu'à briller.","Choisissez la lumière du jour comme blanc, puis corrigez une photo prise sous une lumière intérieure orange, et toute l'image se rebelle contre vous.","Mauvais blanc, mauvaises couleurs."],
["Enfin, un espace a besoin d'une fonction de transfert : comment la lumière devient un signal, et inversement.","Dans l'appareil photo, l'OETF, la fonction de transfert opto-électronique, transforme la lumière de la scène en signal d'image.","Dans l'écran, l'EOTF fait l'inverse, transformant le signal en lumière.","Combinez les deux et vous obtenez l'OOTF, de la lumière de la scène jusqu'à la lumière affichée, habituellement non linéaire par conception.","La prochaine fois, nous plongerons dans les fonctions de transfert."]]
ES=[
["Un modelo de color es solo una idea: una forma de escribir un color como una tupla de números.","Tres números para RGB.","Pero los números solos no le dicen a una pantalla qué mostrar.","Un espacio de color fija ese modelo.","Define los primarios exactos, y el blanco exacto, para que los mismos números signifiquen el mismo color en un dispositivo real, cada vez.","Algunos espacios son incluso físicos: un libro de muestras impresas, cada una con un nombre y un número, que comparas a ojo."],
["Una vez definido un espacio, solo puede alcanzar algunos colores, no todos.","Ese conjunto alcanzable es su gamut.","Para un sistema de tres primarios, dibujamos el gamut como un triángulo.","Cada punto dentro del triángulo es un color que el espacio puede reproducir, mezclando sus tres primarios en cantidades diferentes.","Cada punto fuera está fuera de alcance.","Dos coordenadas bastan para ubicar cualquier color que contiene el triángulo: su x y su y en el diagrama."],
["Ahora conoce el mapa debajo de cada gamut: el diagrama de cromaticidad.","Cada color que un ojo humano puede ver tiene su lugar en él, fijado por dos coordenadas: su x y su y.","Trázalos todos, y llenan esa extraña forma de calzador.","Su borde curvo es el lugar espectral: luz espectral pura, una longitud de onda a la vez.","El borde recto es la línea de púrpuras: los dos extremos mezclados, que ninguna longitud de onda única puede producir.","Cada triángulo de gamut vive dentro de este calzador, y ninguno puede llenarla jamás."],
["Los primarios son los ingredientes: las tres luces, o colorantes, desde los que se mezcla todo lo demás.","Cambia un primario, y cambias todo el triángulo.","sRGB y Adobe RGB usan el mismo modelo RGB, y comparten sus primarios rojo y azul.","Pero Adobe RGB elige un primario verde más verde, más saturado.","Esa única esquina se estira hacia afuera, el triángulo crece, y el espacio puede reproducir verdes y cianes vivos que sRGB simplemente no puede alcanzar."],
["Mover un color de un espacio de color a otro suena abstracto, pero imagínalo como geometría.","Un color es un punto en un espacio tridimensional, y un gamut es un volumen: en un diagrama de cromaticidad, su sombra es un triángulo.","El remapeo levanta todo el volumen y lo traslada al nuevo espacio: estirado, rotado, cizallado.","Entre dos espacios RGB, ese movimiento es una matriz de tres por tres.","Los puntos que caen fuera del nuevo volumen no tienen hogar: se recortan, o se comprimen de nuevo hacia adentro.","Y hay una trampa cuando el nuevo gamut es más grande.","Tus valores de código son una cuadrícula: a ocho bits, doscientos cincuenta y seis pasos por eje.","Extiende esa cuadrícula sobre un volumen mayor, y cada paso cubre más color.","Los colores del espacio menor terminan usando solo una fracción de los códigos: efectivamente menos bits por color, una cuantización más gruesa, un banding más cerca de lo que crees.","Por eso las conversiones a gamut amplio pertenecen a los dieciséis bits, o al punto flotante."],
["El blanco parece obvio, hasta que tienes que definirlo.","En un espacio de color, el blanco es un punto elegido, no un hecho de la naturaleza.","D65 significa un blanco como la luz diurna promedio, a seis mil quinientos kelvin.","D50 es más cálido, a cinco mil kelvin.","Esos números son temperaturas de color: el color de un cuerpo negro calentado hasta brillar.","Elige la luz diurna como tu blanco, luego corrige una foto tomada bajo luz interior naranja, y toda la imagen pelea contigo.","Blanco equivocado, colores equivocados."],
["Por último, un espacio necesita una función de transferencia: cómo la luz se convierte en señal, y de vuelta.","En la cámara, la OETF, la función de transferencia optoelectrónica, convierte la luz de la escena en una señal de imagen.","En la pantalla, la EOTF hace lo inverso, convirtiendo la señal de nuevo en luz.","Une las dos y obtienes la OOTF, desde la luz de la escena hasta la luz mostrada, normalmente no lineal por diseño.","La próxima vez, profundizaremos en las funciones de transferencia."]]
IT=[
["Un modello di colore è solo un'idea: un modo per scrivere un colore come una tupla di numeri.","Tre numeri per RGB.","Ma i numeri da soli non dicono a uno schermo cosa mostrare.","Uno spazio colore fissa quel modello.","Definisce i primari esatti, e il bianco esatto, così che gli stessi numeri significhino lo stesso colore su un dispositivo reale, ogni volta.","Alcuni spazi sono persino fisici: un libro di campioni stampati, ciascuno con un nome e un numero, che abbini a occhio."],
["Una volta definito uno spazio, può raggiungere solo alcuni colori, non tutti.","Quell'insieme raggiungibile è il suo gamut.","Per un sistema a tre primari, disegniamo il gamut come un triangolo.","Ogni punto dentro il triangolo è un colore che lo spazio può riprodurre, mescolando i suoi tre primari in quantità diverse.","Ogni punto fuori è irraggiungibile.","Due coordinate bastano per localizzare qualsiasi colore contenuto nel triangolo: la sua x e la sua y sul diagramma."],
["Ora incontra la mappa sotto ogni gamut: il diagramma di cromaticità.","Ogni colore che un occhio umano può vedere ha il suo posto su di esso, fissato da due coordinate: la sua x e la sua y.","Tracciali tutti, e riempiono quella strana forma a corno da scarpe.","Il suo bordo curvo è il luogo spettrale: luce spettrale pura, una lunghezza d'onda alla volta.","Il bordo dritto è la linea dei viola: le due estremità mescolate, che nessuna singola lunghezza d'onda può produrre.","Ogni triangolo di gamut vive dentro questo corno da scarpe, e nessuno potrà mai riempirlo."],
["I primari sono gli ingredienti: le tre luci, o coloranti, da cui si mescola tutto il resto.","Cambia un primario, e cambi l'intero triangolo.","sRGB e Adobe RGB usano lo stesso modello RGB, e condividono i primari rosso e blu.","Ma Adobe RGB sceglie un primario verde più verde, più saturo.","Quell'unico angolo si allunga verso l'esterno, il triangolo cresce, e lo spazio può riprodurre verdi e ciani vividi che sRGB semplicemente non può raggiungere."],
["Spostare un colore da uno spazio colore a un altro suona astratto, ma immaginalo come geometria.","Un colore è un punto in uno spazio tridimensionale, e un gamut è un volume: in un diagramma di cromaticità, la sua ombra è un triangolo.","La rimappatura solleva l'intero volume e lo trasporta nel nuovo spazio: allungato, ruotato, deformato.","Tra due spazi RGB, quel movimento è una matrice tre per tre.","I punti che cadono fuori dal nuovo volume non hanno casa: vengono tagliati, o ricompressi all'interno.","E c'è un problema quando il nuovo gamut è più grande.","I tuoi valori di codice sono una griglia: a otto bit, duecentocinquantasei passi per asse.","Distendi quella griglia su un volume più grande, e ogni passo copre più colore.","I colori dello spazio più piccolo finiscono per usare solo una frazione dei codici: effettivamente meno bit per colore, una quantizzazione più grossolana, un banding più vicino di quanto pensi.","Ecco perché le conversioni verso un gamut ampio appartengono ai sedici bit, o alla virgola mobile."],
["Il bianco sembra ovvio, finché non devi definirlo.","In uno spazio colore, il bianco è un punto scelto, non un fatto della natura.","D65 significa un bianco come la luce diurna media, a seimilacinquecento kelvin.","D50 è più caldo, a cinquemila kelvin.","Quei numeri sono temperature di colore: il colore di un corpo nero riscaldato fino a brillare.","Scegli la luce diurna come bianco, poi correggi una foto scattata sotto una luce interna arancione, e l'intera immagine ti combatte.","Bianco sbagliato, colori sbagliati."],
["Infine, uno spazio ha bisogno di una funzione di trasferimento: come la luce diventa un segnale, e viceversa.","Nella fotocamera, l'OETF, la funzione di trasferimento optoelettronica, trasforma la luce della scena in un segnale immagine.","Nello schermo, l'EOTF fa l'inverso, trasformando il segnale di nuovo in luce.","Unisci le due e ottieni l'OOTF, dalla luce della scena alla luce visualizzata, di solito non lineare per progetto.","La prossima volta, approfondiremo le funzioni di trasferimento."]]
PT_BR = [
 [
  "Um modelo de cor é apenas uma ideia: uma forma de escrever uma cor como uma tupla de números.",
  "Três números para RGB.",
  "Mas os números sozinhos não dizem a uma tela o que mostrar.",
  "Um espaço de cor fixa esse modelo.",
  "Ele define os primários exatos, e o branco exato, para que os mesmos números signifiquem a mesma cor em um dispositivo real, todas as vezes.",
  "Alguns espaços são até físicos: um livro de amostras impressas, cada uma com um nome e um número, que você compara a olho."
 ],
 [
  "Depois que um espaço é definido, ele só pode alcançar algumas cores, não todas.",
  "Esse conjunto alcançável é o seu gamut.",
  "Para um sistema de três primários, desenhamos o gamut como um triângulo.",
  "Cada ponto dentro do triângulo é uma cor que o espaço pode reproduzir, misturando seus três primários em quantidades diferentes.",
  "Cada ponto fora está fora de alcance.",
  "Duas coordenadas bastam para localizar qualquer cor contida no triângulo: o seu x e o seu y no diagrama."
 ],
 [
  "Agora conheça o mapa por baixo de cada gamut: o diagrama de cromaticidade.",
  "Cada cor que um olho humano pode ver tem o seu lugar nele, fixado por duas coordenadas: o seu x e o seu y.",
  "Trace todas elas, e elas preenchem essa estranha forma de calçadeira.",
  "A sua borda curva é o lócus espectral: luz espectral pura, um comprimento de onda por vez.",
  "A borda reta é a linha dos roxos: as duas pontas misturadas, que nenhum comprimento de onda único pode produzir.",
  "Cada triângulo de gamut vive dentro dessa calçadeira, e nenhum pode jamais preenchê-la."
 ],
 [
  "Os primários são os ingredientes: as três luzes, ou corantes, a partir dos quais tudo o resto é misturado.",
  "Mude um primário, e você muda o triângulo inteiro.",
  "sRGB e Adobe RGB usam o mesmo modelo RGB, e compartilham seus primários vermelho e azul.",
  "Mas o Adobe RGB escolhe um primário verde mais verde, mais saturado.",
  "Esse único canto se estica para fora, o triângulo cresce, e o espaço pode reproduzir verdes e cianos vivos que o sRGB simplesmente não consegue alcançar."
 ],
 [
  "Mover uma cor de um espaço de cor para outro soa abstrato, mas imagine isso como geometria.",
  "Uma cor é um ponto em um espaço tridimensional, e um gamut é um volume: em um diagrama de cromaticidade, a sua sombra é um triângulo.",
  "O remapeamento levanta o volume inteiro e o carrega para o novo espaço: esticado, girado, cisalhado.",
  "Entre dois espaços RGB, esse movimento é uma matriz de três por três.",
  "Os pontos que caem fora do novo volume não têm casa: são cortados, ou comprimidos de volta para dentro.",
  "E há uma armadilha quando o novo gamut é maior.",
  "Seus valores de código são uma grade: a oito bits, duzentos e cinquenta e seis passos por eixo.",
  "Espalhe essa grade sobre um volume maior, e cada passo cobre mais cor.",
  "As cores do espaço menor acabam usando apenas uma fração dos códigos: efetivamente menos bits por cor, uma quantização mais grosseira, um banding mais perto do que você pensa.",
  "É por isso que as conversões para gamut amplo pertencem aos dezesseis bits, ou ao ponto flutuante."
 ],
 [
  "O branco parece óbvio, até você precisar defini-lo.",
  "Em um espaço de cor, o branco é um ponto escolhido, não um fato da natureza.",
  "D65 significa um branco como a luz do dia média, a seis mil e quinhentos kelvin.",
  "D50 é mais quente, a cinco mil kelvin.",
  "Esses números são temperaturas de cor: a cor de um corpo negro aquecido até brilhar.",
  "Escolha a luz do dia como seu branco, depois corrija uma foto tirada sob luz interna laranja, e a imagem inteira briga com você.",
  "Branco errado, cores erradas."
 ],
 [
  "Por fim, um espaço precisa de uma função de transferência: como a luz vira um sinal, e de volta.",
  "Na câmera, a OETF, a função de transferência optoeletrônica, transforma a luz da cena em um sinal de imagem.",
  "Na tela, a EOTF faz o inverso, transformando o sinal de volta em luz.",
  "Junte as duas e você obtém a OOTF, da luz da cena até a luz exibida, geralmente não linear por projeto.",
  "Da próxima vez, vamos nos aprofundar nas funções de transferência."
 ]
]

PT_PT = [
 [
  "Um modelo de cor é apenas uma ideia: uma forma de escrever uma cor como um tuplo de números.",
  "Três números para RGB.",
  "Mas os números sozinhos não dizem a um ecrã o que mostrar.",
  "Um espaço de cor fixa esse modelo.",
  "Ele define os primários exatos, e o branco exato, para que os mesmos números signifiquem a mesma cor num dispositivo real, todas as vezes.",
  "Alguns espaços são até físicos: um livro de amostras impressas, cada uma com um nome e um número, que se compara a olho."
 ],
 [
  "Depois de um espaço ser definido, ele só pode alcançar algumas cores, não todas.",
  "Esse conjunto alcançável é o seu gamut.",
  "Para um sistema de três primários, desenhamos o gamut como um triângulo.",
  "Cada ponto dentro do triângulo é uma cor que o espaço pode reproduzir, misturando os seus três primários em quantidades diferentes.",
  "Cada ponto fora está fora de alcance.",
  "Duas coordenadas bastam para localizar qualquer cor contida no triângulo: o seu x e o seu y no diagrama."
 ],
 [
  "Agora conheça o mapa por baixo de cada gamut: o diagrama de cromaticidade.",
  "Cada cor que um olho humano pode ver tem o seu lugar nele, fixado por duas coordenadas: o seu x e o seu y.",
  "Trace-as todas, e preenchem essa estranha forma de calçadeira.",
  "A sua borda curva é o lócus espectral: luz espectral pura, um comprimento de onda por vez.",
  "A borda reta é a linha dos roxos: as duas pontas misturadas, que nenhum comprimento de onda único pode produzir.",
  "Cada triângulo de gamut vive dentro dessa calçadeira, e nenhum pode jamais preenchê-la."
 ],
 [
  "Os primários são os ingredientes: as três luzes, ou corantes, a partir dos quais tudo o resto é misturado.",
  "Mude-se um primário, e o triângulo inteiro muda.",
  "sRGB e Adobe RGB usam o mesmo modelo RGB, e partilham os seus primários vermelho e azul.",
  "Mas o Adobe RGB escolhe um primário verde mais verde, mais saturado.",
  "Esse único canto estica-se para fora, o triângulo cresce, e o espaço pode reproduzir verdes e cianos vivos que o sRGB simplesmente não consegue alcançar."
 ],
 [
  "Mover uma cor de um espaço de cor para outro soa abstrato, mas imagine isto como geometria.",
  "Uma cor é um ponto num espaço tridimensional, e um gamut é um volume: num diagrama de cromaticidade, a sua sombra é um triângulo.",
  "O remapeamento levanta o volume inteiro e transporta-o para o novo espaço: esticado, girado, cisalhado.",
  "Entre dois espaços RGB, esse movimento é uma matriz de três por três.",
  "Os pontos que caem fora do novo volume não têm casa: são cortados, ou comprimidos de volta para dentro.",
  "E há uma armadilha quando o novo gamut é maior.",
  "Os seus valores de código são uma grelha: a oito bits, duzentos e cinquenta e seis passos por eixo.",
  "Espalhe essa grelha sobre um volume maior, e cada passo cobre mais cor.",
  "As cores do espaço menor acabam por usar apenas uma fração dos códigos: efetivamente menos bits por cor, uma quantização mais grosseira, um banding mais perto do que se pensa.",
  "É por isso que as conversões para gamut amplo pertencem aos dezesseis bits, ou ao ponto flutuante."
 ],
 [
  "O branco parece óbvio, até ser preciso defini-lo.",
  "Num espaço de cor, o branco é um ponto escolhido, não um facto da natureza.",
  "D65 significa um branco como a luz do dia média, a seis mil e quinhentos kelvin.",
  "D50 é mais quente, a cinco mil kelvin.",
  "Esses números são temperaturas de cor: a cor de um corpo negro aquecido até brilhar.",
  "Escolha a luz do dia como branco, depois corrija uma foto tirada sob luz interior laranja, e a imagem inteira entra em conflito consigo.",
  "Branco errado, cores erradas."
 ],
 [
  "Por fim, um espaço precisa de uma função de transferência: como a luz se transforma num sinal, e de volta.",
  "Na câmara, a OETF, a função de transferência optoeletrónica, transforma a luz da cena num sinal de imagem.",
  "No ecrã, a EOTF faz o inverso, transformando o sinal de volta em luz.",
  "Juntem-se as duas e obtém-se a OOTF, da luz da cena até à luz exibida, geralmente não linear por projeto.",
  "Da próxima vez, vamos aprofundar-nos nas funções de transferência."
 ]
]
ZH=[
["颜色模型只是一个想法：一种把颜色写成一组数字元组的方法。","RGB 需要三个数字。","但光有数字并不能告诉屏幕要显示什么。","色彩空间把那个模型固定下来。","它定义了确切的三原色和确切的白色，让相同的数字在真实设备上每次都表示相同的颜色。","有些空间甚至是实物的：一本印刷色卡册，每张色卡都有名称和编号，你用眼睛来匹配。"],
["一个空间被定义之后，它只能到达一部分颜色，而不是全部。","那个可到达的集合就是它的色域。","对于三原色系统，我们把色域画成一个三角形。","三角形内的每一个点都是这个空间能够再现的颜色，通过以不同比例混合它的三原色得到。","三角形外的每一个点都无法到达。","两个坐标就足以定位三角形所包含的任何颜色：它在图上的 x 和 y。"],
["现在来认识每个色域之下的那张地图：色度图。","人眼能看到的每一种颜色在图上都有自己的位置，由两个坐标确定：它的 x 和 y。","把它们全部绘制出来，就填满了那个奇怪的鞋拔子形状。","它的弯曲边缘就是光谱轨迹：纯光谱光，一次一个波长。","笔直的边缘是紫色线：两个端点混合的颜色，任何单一波长都产生不了。","每个色域三角形都位于这个鞋拔子形状之内，而且没有一个能填满它。"],
["三原色就是原料：三种光，或者着色剂，其他一切都由它们混合而成。","改变一个原色，你就改变了整个三角形。","sRGB 和 Adobe RGB 使用同一个 RGB 模型，并共享它们的红色和蓝色原色。","但 Adobe RGB 选择了一个更绿、更饱和的绿色原色。","仅仅那一个角向外拉伸，三角形就变大了，这个空间就能再现 sRGB 根本无法到达的鲜艳绿色和青色。"],
["把一种颜色从一个色彩空间移到另一个，听起来很抽象，但把它想象成几何就好了。","一个颜色是三维空间中的一个点，而一个色域是一个体积——在色度图上，它的影子是一个三角形。","重映射会把整个体积拿起来，搬进新的空间：拉伸、旋转、剪切。","在两个 RGB 空间之间，这个移动是一个三乘三的矩阵。","落在新体积之外的点无处容身：它们会被裁剪，或者被压缩回里面。","而当新色域更大的时候，这里有个陷阱。","你的码值是一个网格：在八位时，每个轴有二百五十六个步阶。","把这个网格铺到一个更大的体积上，每一步覆盖的颜色就更多。","较小空间的颜色最终只用到了码值的一小部分——实际上每个颜色的位数更少，量化更粗糙，色带比你想的更近。","这就是为什么宽色域转换应该用十六位，或者浮点数。"],
["白色听起来很显然，直到你必须定义它的时候。","在色彩空间中，白色是一个被选定的点，而不是自然事实。","D65 表示像平均日光一样的白色，色温为六千五百开尔文。","D50 更暖，为五千开尔文。","这些数字是色温：一个黑体被加热到发光时的颜色。","把日光选作你的白色，然后去校正在橙色室内光下拍摄的照片，整张图像都会跟你作对。","白色错了，颜色就错了。"],
["最后，一个空间还需要一个传递函数：光如何变成信号，又如何变回来。","在相机中，OETF，即光电传递函数，把场景光转换成图像信号。","在显示器中，EOTF 做相反的事情，把信号变回光。","把两者合在一起，你就得到 OOTF，从场景光一直到显示光，通常在设计上就是非线性的。","下一次，我们将深入探讨传递函数。"]]
PA=[
["ਰੰਗ ਮਾਡਲ ਸਿਰਫ਼ ਇੱਕ ਵਿਚਾਰ ਹੈ: ਕਿਸੇ ਰੰਗ ਨੂੰ ਨੰਬਰਾਂ ਦੇ ਟਿਊਪਲ ਵਜੋਂ ਲਿਖਣ ਦਾ ਇੱਕ ਤਰੀਕਾ।","RGB ਲਈ ਤਿੰਨ ਨੰਬਰ।","ਪਰ ਨੰਬਰ ਇਕੱਲੇ ਕਿਸੇ ਸਕ੍ਰੀਨ ਨੂੰ ਨਹੀਂ ਦੱਸਦੇ ਕਿ ਕੀ ਦਿਖਾਉਣਾ ਹੈ।","ਇੱਕ ਰੰਗ ਸਪੇਸ ਉਸ ਮਾਡਲ ਨੂੰ ਪੱਕਾ ਕਰ ਦਿੰਦੀ ਹੈ।","ਇਹ ਸਹੀ ਮੁੱਢਲੇ ਰੰਗਾਂ ਨੂੰ, ਅਤੇ ਸਹੀ ਚਿੱਟੇ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੀ ਹੈ, ਤਾਂ ਜੋ ਉਹੀ ਨੰਬਰ ਹਰ ਵਾਰ ਕਿਸੇ ਅਸਲ ਡਿਸਪਲੇ 'ਤੇ ਉਹੀ ਰੰਗ ਦੱਸਣ।","ਕੁਝ ਸਪੇਸਾਂ ਤਾਂ ਭੌਤਿਕ ਵੀ ਹੁੰਦੀਆਂ ਹਨ: ਛਪੀਆਂ ਸਵੈਚਾਂ ਦੀ ਇੱਕ ਕਿਤਾਬ, ਹਰ ਇੱਕ ਦਾ ਨਾਂ ਅਤੇ ਨੰਬਰ, ਜਿਨ੍ਹਾਂ ਨੂੰ ਤੁਸੀਂ ਅੱਖ ਨਾਲ ਮਿਲਾਉਂਦੇ ਹੋ।"],
["ਇੱਕ ਵਾਰ ਸਪੇਸ ਪਰਿਭਾਸ਼ਿਤ ਹੋ ਜਾਵੇ, ਇਹ ਸਿਰਫ਼ ਕੁਝ ਰੰਗਾਂ ਤੱਕ ਪਹੁੰਚ ਸਕਦੀ ਹੈ, ਸਾਰਿਆਂ ਤੱਕ ਨਹੀਂ।","ਉਹ ਪਹੁੰਚਯੋਗ ਸਮੂਹ ਹੀ ਇਸਦਾ ਗੈਮਟ ਹੈ।","ਤਿੰਨ ਮੁੱਢਲੇ ਰੰਗਾਂ ਵਾਲੇ ਸਿਸਟਮ ਲਈ, ਅਸੀਂ ਗੈਮਟ ਨੂੰ ਇੱਕ ਤਿਕੋਣ ਵਜੋਂ ਬਣਾਉਂਦੇ ਹਾਂ।","ਤਿਕੋਣ ਦੇ ਅੰਦਰ ਹਰ ਬਿੰਦੂ ਇੱਕ ਅਜਿਹਾ ਰੰਗ ਹੈ ਜੋ ਸਪੇਸ ਦੁਬਾਰਾ ਬਣਾ ਸਕਦੀ ਹੈ, ਆਪਣੇ ਤਿੰਨ ਮੁੱਢਲੇ ਰੰਗਾਂ ਨੂੰ ਵੱਖ-ਵੱਖ ਮਾਤਰਾਵਾਂ ਵਿੱਚ ਮਿਲਾ ਕੇ।","ਬਾਹਰ ਦਾ ਹਰ ਬਿੰਦੂ ਪਹੁੰਚ ਤੋਂ ਬਾਹਰ ਹੈ।","ਦੋ ਨਿਰਦੇਸ਼ਾਂਕ ਤਿਕੋਣ ਵਿੱਚ ਸ਼ਾਮਲ ਕਿਸੇ ਵੀ ਰੰਗ ਨੂੰ ਲੱਭਣ ਲਈ ਕਾਫ਼ੀ ਹਨ: ਚਿੱਤਰ 'ਤੇ ਇਸਦੇ x ਅਤੇ y।"],
["ਹੁਣ ਹਰ ਗੈਮਟ ਦੇ ਹੇਠਾਂ ਵਾਲੇ ਨਕਸ਼ੇ ਨੂੰ ਮਿਲੋ: ਕ੍ਰੋਮੈਟੀਸਿਟੀ ਚਿੱਤਰ ਨੂੰ।","ਹਰ ਰੰਗ ਜੋ ਮਨੁੱਖੀ ਅੱਖ ਵੇਖ ਸਕਦੀ ਹੈ, ਉਸਦਾ ਇਸ 'ਤੇ ਇੱਕ ਸਥਾਨ ਹੈ, ਦੋ ਨਿਰਦੇਸ਼ਾਂਕਾਂ ਨਾਲ ਤੈਅ: ਇਸਦੇ x ਅਤੇ y।","ਉਹਨਾਂ ਸਾਰਿਆਂ ਨੂੰ ਬਣਾਓ, ਅਤੇ ਉਹ ਉਸ ਅਜੀਬ ਜੁੱਤੀ-ਸਿੰਗ ਵਾਲੀ ਸ਼ਕਲ ਨੂੰ ਭਰ ਦਿੰਦੇ ਹਨ।","ਇਸਦਾ ਵਕਰ ਕਿਨਾਰਾ ਸਪੈਕਟ੍ਰਲ ਲੋਕਸ ਹੈ: ਸ਼ੁੱਧ ਸਪੈਕਟ੍ਰਲ ਰੌਸ਼ਨੀ, ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਤਰੰਗ-ਲੰਬਾਈ।","ਸਿੱਧਾ ਕਿਨਾਰਾ ਜਾਮਣੀ ਰੰਗਾਂ ਦੀ ਲਕੀਰ ਹੈ: ਦੋਵੇਂ ਸਿਰੇ ਮਿਲਾਏ ਹੋਏ, ਜੋ ਕੋਈ ਇੱਕ ਤਰੰਗ-ਲੰਬਾਈ ਨਹੀਂ ਬਣਾ ਸਕਦੀ।","ਹਰ ਗੈਮਟ ਤਿਕੋਣ ਇਸ ਜੁੱਤੀ-ਸਿੰਗ ਦੇ ਅੰਦਰ ਰਹਿੰਦੀ ਹੈ, ਅਤੇ ਕੋਈ ਵੀ ਇਸਨੂੰ ਕਦੇ ਨਹੀਂ ਭਰ ਸਕਦੀ।"],
["ਮੁੱਢਲੇ ਰੰਗ ਸਮੱਗਰੀ ਹਨ: ਤਿੰਨ ਰੌਸ਼ਨੀਆਂ, ਜਾਂ ਰੰਗਦਾਰ ਪਦਾਰਥ, ਜਿਨ੍ਹਾਂ ਤੋਂ ਬਾਕੀ ਸਭ ਕੁਝ ਮਿਲਾਇਆ ਜਾਂਦਾ ਹੈ।","ਇੱਕ ਮੁੱਢਲਾ ਰੰਗ ਬਦਲੋ, ਅਤੇ ਤੁਸੀਂ ਪੂਰੀ ਤਿਕੋਣ ਬਦਲ ਦਿੰਦੇ ਹੋ।","sRGB ਅਤੇ Adobe RGB ਉਹੀ RGB ਮਾਡਲ ਵਰਤਦੇ ਹਨ, ਅਤੇ ਆਪਣੇ ਲਾਲ ਅਤੇ ਨੀਲੇ ਮੁੱਢਲੇ ਰੰਗ ਸਾਂਝੇ ਕਰਦੇ ਹਨ।","ਪਰ Adobe RGB ਇੱਕ ਹਰਾ, ਵਧੇਰੇ ਸੰਤ੍ਰਿਪਤ ਹਰਾ ਮੁੱਢਲਾ ਰੰਗ ਚੁਣਦਾ ਹੈ।","ਉਹ ਇੱਕ ਕੋਨਾ ਬਾਹਰ ਵੱਲ ਖਿੱਚਿਆ ਜਾਂਦਾ ਹੈ, ਤਿਕੋਣ ਵੱਡੀ ਹੋ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਸਪੇਸ ਉਹ ਚਮਕਦਾਰ ਹਰੇ ਅਤੇ ਸਿਆਨ ਬਣਾ ਸਕਦੀ ਹੈ ਜਿਨ੍ਹਾਂ ਤੱਕ sRGB ਸਿੱਧੇ ਤੌਰ 'ਤੇ ਪਹੁੰਚ ਹੀ ਨਹੀਂ ਸਕਦਾ।"],
["ਕਿਸੇ ਰੰਗ ਨੂੰ ਇੱਕ ਰੰਗ ਸਪੇਸ ਤੋਂ ਦੂਜੀ ਵਿੱਚ ਲਿਜਾਣਾ ਅਮੂਰਤ ਲੱਗਦਾ ਹੈ, ਪਰ ਇਸਨੂੰ ਜਿਓਮੈਟਰੀ ਵਾਂਗ ਕਲਪਨਾ ਕਰੋ।","ਇੱਕ ਰੰਗ ਤਿੰਨ-ਅਯਾਮੀ ਸਪੇਸ ਵਿੱਚ ਇੱਕ ਬਿੰਦੂ ਹੈ, ਅਤੇ ਇੱਕ ਗੈਮਟ ਇੱਕ ਆਇਤਨ ਹੈ — ਇੱਕ ਕ੍ਰੋਮੈਟੀਸਿਟੀ ਚਿੱਤਰ 'ਤੇ, ਇਸਦਾ ਪਰਛਾਵਾਂ ਇੱਕ ਤਿਕੋਣ ਹੈ।","ਰੀਮੈਪਿੰਗ ਪੂਰੇ ਆਇਤਨ ਨੂੰ ਚੁੱਕ ਕੇ ਨਵੀਂ ਸਪੇਸ ਵਿੱਚ ਲੈ ਜਾਂਦੀ ਹੈ: ਖਿੱਚਿਆ, ਘੁੰਮਾਇਆ, ਤਿਰਛਾ ਕੀਤਾ।","ਦੋ RGB ਸਪੇਸਾਂ ਵਿਚਕਾਰ, ਉਹ ਹਿੱਲਜੁੱਲ ਇੱਕ ਤਿੰਨ ਗੁਣਾ ਤਿੰਨ ਮੈਟ੍ਰਿਕਸ ਹੈ।","ਜਿਹੜੇ ਬਿੰਦੂ ਨਵੇਂ ਆਇਤਨ ਤੋਂ ਬਾਹਰ ਡਿੱਗਦੇ ਹਨ, ਉਨ੍ਹਾਂ ਦਾ ਕੋਈ ਘਰ ਨਹੀਂ: ਉਹ ਕੱਟ ਦਿੱਤੇ ਜਾਂਦੇ ਹਨ, ਜਾਂ ਵਾਪਸ ਅੰਦਰ ਦਬਾ ਦਿੱਤੇ ਜਾਂਦੇ ਹਨ।","ਅਤੇ ਜਦੋਂ ਨਵਾਂ ਗੈਮਟ ਵੱਡਾ ਹੁੰਦਾ ਹੈ ਤਾਂ ਇੱਕ ਫਸਾਵਟ ਹੈ।","ਤੁਹਾਡੇ ਕੋਡ ਮੁੱਲ ਇੱਕ ਗਰਿੱਡ ਹਨ: ਅੱਠ ਬਿੱਟਾਂ 'ਤੇ, ਹਰ ਧੁਰੇ 'ਤੇ ਦੋ ਸੌ ਛਪੰਜਾ ਕਦਮ।","ਉਸ ਗਰਿੱਡ ਨੂੰ ਇੱਕ ਵੱਡੇ ਆਇਤਨ 'ਤੇ ਫੈਲਾਓ, ਅਤੇ ਹਰ ਕਦਮ ਵੱਧ ਰੰਗ ਢੱਕਦਾ ਹੈ।","ਛੋਟੀ ਸਪੇਸ ਦੇ ਰੰਗ ਕੋਡਾਂ ਦਾ ਸਿਰਫ਼ ਇੱਕ ਹਿੱਸਾ ਹੀ ਵਰਤਦੇ ਹਨ — ਅਸਲ ਵਿੱਚ ਹਰ ਰੰਗ ਲਈ ਘੱਟ ਬਿੱਟ, ਮੋਟੀ ਕੁਆਂਟਾਈਜ਼ੇਸ਼ਨ, ਬੈਂਡਿੰਗ ਤੁਹਾਡੀ ਸੋਚ ਤੋਂ ਵੀ ਨੇੜੇ।","ਇਸੇ ਲਈ ਵੱਡੇ-ਗੈਮਟ ਤਬਦੀਲੀਆਂ ਸੋਲਾਂ ਬਿੱਟ, ਜਾਂ ਫਲੋਟਿੰਗ ਪੁਆਇੰਟ ਵਿੱਚ ਹੋਣੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ।"],
["ਚਿੱਟਾ ਸਪੱਸ਼ਟ ਲੱਗਦਾ ਹੈ, ਜਦੋਂ ਤੱਕ ਤੁਹਾਨੂੰ ਇਸਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਨਾ ਕਰਨਾ ਪਵੇ।","ਇੱਕ ਰੰਗ ਸਪੇਸ ਵਿੱਚ, ਚਿੱਟਾ ਇੱਕ ਚੁਣਿਆ ਹੋਇਆ ਬਿੰਦੂ ਹੈ, ਕੁਦਰਤ ਦਾ ਤੱਥ ਨਹੀਂ।","D65 ਦਾ ਮਤਲਬ ਹੈ ਔਸਤ ਦਿਨ ਦੀ ਰੌਸ਼ਨੀ ਵਰਗਾ ਚਿੱਟਾ, ਛੇ ਹਜ਼ਾਰ ਪੰਜ ਸੌ ਕੈਲਵਿਨ 'ਤੇ।","D50 ਗਰਮ ਹੈ, ਪੰਜ ਹਜ਼ਾਰ ਕੈਲਵਿਨ 'ਤੇ।","ਉਹ ਨੰਬਰ ਰੰਗ ਤਾਪਮਾਨ ਹਨ: ਕਿਸੇ ਕਾਲੇ ਪਿੰਡ ਦਾ ਰੰਗ ਜਦੋਂ ਉਸਨੂੰ ਚਮਕਣ ਤੱਕ ਗਰਮ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।","ਦਿਨ ਦੀ ਰੌਸ਼ਨੀ ਨੂੰ ਆਪਣਾ ਚਿੱਟਾ ਚੁਣੋ, ਫਿਰ ਸੰਤਰੀ ਅੰਦਰੂਨੀ ਰੌਸ਼ਨੀ ਹੇਠ ਲਈ ਗਈ ਫੋਟੋ ਨੂੰ ਠੀਕ ਕਰੋ, ਅਤੇ ਪੂਰੀ ਤਸਵੀਰ ਤੁਹਾਡੇ ਨਾਲ ਲੜਦੀ ਹੈ।","ਗਲਤ ਚਿੱਟਾ, ਗਲਤ ਰੰਗ।"],
["ਅੰਤ ਵਿੱਚ, ਇੱਕ ਸਪੇਸ ਨੂੰ ਇੱਕ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ: ਰੌਸ਼ਨੀ ਕਿਵੇਂ ਸਿਗਨਲ ਬਣਦੀ ਹੈ, ਅਤੇ ਵਾਪਸ।","ਕੈਮਰੇ ਵਿੱਚ, OETF, ਓਪਟੋ-ਇਲੈਕਟ੍ਰਾਨਿਕ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ, ਸੀਨ ਦੀ ਰੌਸ਼ਨੀ ਨੂੰ ਤਸਵੀਰ ਦੇ ਸਿਗਨਲ ਵਿੱਚ ਬਦਲਦਾ ਹੈ।","ਡਿਸਪਲੇ ਵਿੱਚ, EOTF ਉਲਟਾ ਕਰਦਾ ਹੈ, ਸਿਗਨਲ ਨੂੰ ਵਾਪਸ ਰੌਸ਼ਨੀ ਵਿੱਚ ਬਦਲਦਾ ਹੈ।","ਦੋਵਾਂ ਨੂੰ ਮਿਲਾਓ ਅਤੇ ਤੁਹਾਨੂੰ OOTF ਮਿਲਦਾ ਹੈ, ਸੀਨ ਦੀ ਰੌਸ਼ਨੀ ਤੋਂ ਡਿਸਪਲੇ ਕੀਤੀ ਰੌਸ਼ਨੀ ਤੱਕ, ਆਮ ਤੌਰ 'ਤੇ ਡਿਜ਼ਾਈਨ ਕਰਕੇ ਗੈਰ-ਰੇਖਿਕ।","ਅਗਲੀ ਵਾਰ, ਅਸੀਂ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨਾਂ ਵਿੱਚ ਡੂੰਘਾਈ ਨਾਲ ਜਾਵਾਂਗੇ।"]]
LANGS={"en":EN,"fr":FR,"es":ES,"it":IT,"pt-br":PT_BR,"pt-pt":PT_PT,"zh":ZH,"pa":PA}
NAMES={"fr":"Français","es":"Español","it":"Italiano","pt-br": "Português (Brasil)", "pt-pt": "Português (Portugal)","zh":"中文（简体）","pa":"ਪੰਜਾਬੀ"}
def dur(p):
    o=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",p],capture_output=True,text=True); return float(json.loads(o.stdout)["format"]["duration"])
def seg_durs():
    ds=[]
    for b in range(1,8):
        seg=os.path.join(HERE,"out","seg",f"seg{b}.mp4")
        ds.append(dur(seg) if os.path.exists(seg) else dur(os.path.join(HERE,"audio",f"beat{b}.mp3"))/ATEMPO)
    return ds
def weight(s): return len(s.split()) if " " in s else len(s)
def srt_time(t):
    ms=int(round(t*1000)); h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000); return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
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
            sd=d*weight(s)/total; n+=1; lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t+sd)}\n{s}\n"); t+=sd
        offset+=d
    p=os.path.join(SUBS,f"ep5-color-space.{lang}.srt"); open(p,"w",encoding="utf-8").write("\n".join(lines)); return p,n
def write_md(lang,beats):
    out=[f"# Episode 5 — What is a Color Space? — script ({NAMES[lang]})\n","Machine draft — native review recommended before publishing.\n","Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.\n"]
    for i,beat in enumerate(beats):
        out.append(f"## Beat {i+1} — {panels.TITLES[i]}"); out.append('"'+ " ".join(beat) +'"\n')
    p=os.path.join(HERE,f"script.{lang}.md"); open(p,"w",encoding="utf-8").write("\n".join(out)); return p
def main():
    ds=seg_durs(); print("segs",[round(d,2) for d in ds],"total",round(sum(ds),2)); counts={}
    for lang,beats in LANGS.items():
        assert len(beats)==7
        for b,(tb,eb) in enumerate(zip(beats,EN)): assert len(tb)==len(eb), f"{lang} beat{b+1} {len(tb)}!={len(eb)}"
        p,n=write_srt(lang,beats,ds); counts[lang]=n; print("srt",p,n)
        if lang!="en": print("script",write_md(lang,beats))
if __name__=="__main__": main()
