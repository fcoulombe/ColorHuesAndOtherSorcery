#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 11 — What is a YCbCr texture?, in 8 languages.

English sentences come from panels.DISPLAY. Translations below are
sentence-aligned 1:1 with the English (same sentences, same order, same beat
structure), keeping YCbCr / sRGB / Vulkan / Metal / Direct3D as standard
terms. Timing: sentence windows come from panels.sentence_windows() —
ASR-anchored onsets from timings.json (make_timings.py) when it exists,
else word share over the beat's SPEECH duration (segment minus
TAIL_PAD). English chunks start at their first word's measured onset;
other languages share their sentence's window by word count (character
count for zh), since the audio is the English take in every track. Beat
offsets are cumulative segment durations from the plain episode build.
The Studio SRT (subtitles/ycbcr-texture.en.studio.srt) is the English
track shifted by the intro card's duration, regenerated here so it can
never go stale against the embedded track.

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa (machine-draft
header) and subtitles/ep13-ycbcr-texture.<lang>.srt for all 8 languages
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

FR = [
    [
     "Dans l'épisode précédent, nous avons démonté YCbCr: luma et différence de couleur, la matrice de conversion, la plage complète et la plage étroite, le sous-échantillonnage de chroma, et la disposition en plans.",
     "Maintenant, la question pratique.",
     "Un décodeur vidéo, ou une caméra, vous remet une image, et elle n'arrive pas comme une seule texture RGB bien rangée.",
     "Elle arrive en plans: un plan de luma en pleine résolution, avec des plans de chroma plus petits à côté, peut-être même dans une mémoire entièrement séparée.",
     "Votre shader veut une seule texture qu'il peut échantillonner pour obtenir la couleur.",
     "Quelque chose doit rassembler les plans, reconstruire les échantillons de chroma manquants, et appliquer la matrice de conversion, à chaque échantillon, avant que votre shader voie la moindre valeur.",
     "Vous pourriez écrire tout cela vous-même, dans chaque shader qui touche à la vidéo.",
     "Ou le matériel peut le faire, comme il le fait pour sRGB.",
     "C'est ce qu'est une texture YCbCr."],
    [
     "Vulkan répond avec un objet dédié: une conversion YCbCr de sampler.",
     "Vous le créez une fois, et il porte chaque choix dont la conversion a besoin.",
     "Le format vient en premier: un format multi-planaire.",
     "Deux plans pour la disposition 4:2:0 bien connue — un plan de luma, un plan qui contient les deux canaux de chrominance — ou trois plans, chaque composante dans le sien.",
     "Ensuite le modèle: quelle matrice de conversion appliquer — 601, 709, ou 2020 — ou aucune matrice du tout, pour des données déjà en RGB, ou déjà séparées.",
     "Ensuite la plage: complète, ou la plage étroite de studio, pour que le matériel étende les valeurs correctement.",
     "Un mapping des composantes, au cas où les canaux sont stockés dans un ordre différent.",
     "Où les échantillons de chroma se situent par rapport au luma — centrés sur l'échantillon du coin, ou à mi-chemin entre les deux — et comment les reconstruire, au plus proche ou en linéaire.",
     "Et un interrupteur pour le cas rare où vous voulez que la reconstruction soit explicitée, au lieu de faire confiance au chemin propre du sampler.",
     "Un seul objet, tous les modes de décodage.",
     "Réglez les paramètres, et le sampler remet à votre shader du RGB fini."],
    [
     "C'est là que cela devient délicat.",
     "L'objet de conversion ne fait rien tout seul.",
     "Il doit être chaîné dans deux autres objets avant de fonctionner.",
     "Il entre dans la création du sampler, pour que le sampler sache comment convertir ce qu'il va chercher.",
     "Et il entre dans la création de la vue d'image, pour que la vue sache que l'image est multi-planaire, et quel plan est lequel.",
     "Oubliez l'un des deux, et la configuration est invalide.",
     "Et il y a une règle plus forte.",
     "Un sampler portant une conversion ne peut pas être un sampler ordinaire, lié à la volée.",
     "Il doit être figé dans le layout de descripteurs comme sampler immuable: fixé à la création du layout, impossible à changer ensuite.",
     "Donc la conversion n'est pas un choix d'exécution.",
     "Elle fait partie de la forme de votre pipeline.",
     "Un layout, un sampler immuable, un mode de décodage.",
     "Vous voulez une autre matrice, ou une autre plage?",
     "C'est un autre sampler, dans un autre layout.",
     "Tout est décidé à l'avance."],
    [
     "Encore un piège, et c'est le plus agaçant.",
     "La conversion s'arrête au RGB encodé.",
     "Il n'existe aucune variante sRGB de ces formats multi-planaires, et l'objet de conversion ne contient aucun décodage de transfert: ce que votre shader reçoit est du RGB non linéaire, portant encore sa courbe de transfert.",
     "Si l'image ne fait qu'être affichée, c'est peut-être exactement ce que vous voulez.",
     "Mais branchez-la dans un pipeline de rendu linéaire — éclairez-la, mélangez-la, compositez-la — et vous devez une étape de plus: décoder la fonction de transfert vous-même, dans le shader, à la main.",
     "Exactement ce que les formats sRGB existent pour vous épargner, de retour dans votre assiette.",
     "Et remarquez: Vulkan est le seul à avoir l'objet, tout court.",
     "Metal n'a aucun équivalent: deux textures de plan issues de l'image de la caméra, et la matrice de conversion écrite à la main dans le fragment shader.",
     "Direct3D n'a pas d'objet sampler non plus: des vues séparées par plan et une conversion dans le shader, ou un passage de processeur vidéo séparé qui convertit l'image entière comme sa propre opération.",
     "La voie de Vulkan est la plus délicate.",
     "C'est aussi la seule où la conversion n'est qu'un échantillonnage."],
]
ES = [
    [
     "En el episodio anterior, desarmamos YCbCr: luma y diferencia de color, la matriz de conversión, el rango completo y el rango estrecho, el submuestreo de croma y la disposición en planos.",
     "Ahora, la pregunta práctica.",
     "Un decodificador de video, o una cámara, te entrega un cuadro, y no llega como una sola textura RGB ordenada.",
     "Llega como planos: un plano de luma a resolución completa, con planos de croma más pequeños al lado, quizá en una memoria completamente separada.",
     "Tu shader quiere una sola textura que pueda muestrear y obtener color.",
     "Algo tiene que reunir los planos, reconstruir las muestras de croma que faltan y aplicar la matriz de conversión, en cada muestra, antes de que tu shader vea un solo valor.",
     "Podrías escribir todo eso tú mismo, en cada shader que toque video.",
     "O el hardware puede hacerlo, como lo hace con sRGB.",
     "Eso es lo que es una textura YCbCr."],
    [
     "Vulkan responde con un objeto dedicado: una conversión YCbCr de sampler.",
     "Lo creas una vez, y lleva cada elección que la conversión necesita.",
     "El formato va primero: un formato multiplanar.",
     "Dos planos para la conocida disposición 4:2:0 — un plano de luma, un plano con ambos canales de croma — o tres planos, cada componente en el suyo.",
     "Luego el modelo: qué matriz de conversión aplicar — 601, 709 o 2020 — o ninguna matriz, para datos que ya están en RGB, o ya separados.",
     "Luego el rango: completo, o el rango estrecho de estudio, para que el hardware expanda los valores correctamente.",
     "Una asignación de componentes, por si los canales están guardados en un orden distinto.",
     "Dónde se sitúan las muestras de croma respecto al luma — centradas en la muestra de la esquina, o a mitad de camino — y cómo reconstruirlas, por vecino más cercano o lineal.",
     "Y un interruptor para el caso raro en que quieres que la reconstrucción se indique explícitamente en lugar de confiar en la ruta propia del sampler.",
     "Un solo objeto, todos los modos de decodificación.",
     "Ajusta los parámetros, y el sampler entrega a tu shader RGB terminado."],
    [
     "Aquí es donde se pone intrincado.",
     "El objeto de conversión no hace nada por sí solo.",
     "Tiene que encadenarse en otros dos objetos antes de funcionar.",
     "Va en la creación del sampler, para que el sampler sepa cómo convertir lo que lee.",
     "Y va en la creación de la vista de imagen, para que la vista sepa que la imagen es multiplanar, y qué plano es cuál.",
     "Olvida uno de los dos, y la configuración no es válida.",
     "Y hay una regla más fuerte.",
     "Un sampler con una conversión no puede ser un sampler ordinario, enlazado al vuelo.",
     "Tiene que estar fijado en el layout de descriptores como un sampler inmutable: fijo cuando se crea el layout, imposible de cambiar después.",
     "Así que la conversión no es una elección en tiempo de ejecución.",
     "Es parte de la forma de tu pipeline.",
     "Un layout, un sampler inmutable, un modo de decodificación.",
     "¿Quieres otra matriz, u otro rango?",
     "Eso es otro sampler, en otro layout.",
     "Todo se decide por adelantado."],
    [
     "Un detalle más, y es el molesto.",
     "La conversión se detiene en el RGB codificado.",
     "No hay variantes sRGB de estos formatos multiplanares, y el objeto de conversión no contiene ninguna decodificación de transferencia: lo que recibe tu shader es RGB no lineal, todavía con su curva de transferencia.",
     "Si el cuadro solo se va a mostrar, puede que eso sea exactamente lo que quieres.",
     "Pero conéctalo a un pipeline de renderizado lineal — ilumínalo, mézclalo, compónlo — y debes un paso más: decodificar la función de transferencia tú mismo, en el shader, a mano.",
     "Justo lo que los formatos sRGB existen para ahorrarte, de vuelta en tu plato.",
     "Y fíjate: Vulkan es el único que tiene el objeto, siquiera.",
     "Metal no tiene equivalente: dos texturas de plano desde el cuadro de la cámara, y la matriz de conversión escrita a mano en el fragment shader.",
     "Direct3D tampoco tiene un objeto sampler: vistas separadas por plano y conversión en el shader, o un pase de procesador de video aparte que convierte el cuadro entero como su propia operación.",
     "La vía de Vulkan es la intrincada.",
     "También es la única en la que la conversión es simplemente muestrear."],
]
IT = [
    [
     "Nell'episodio precedente, abbiamo smontato YCbCr: luma e differenza di colore, la matrice di conversione, l'intervallo completo e quello ristretto, il sottocampionamento della crominanza e la disposizione in piani.",
     "Ora la domanda pratica.",
     "Un decoder video, o una fotocamera, ti consegna un fotogramma, e non arriva come un'unica texture RGB ordinata.",
     "Arriva come piani: un piano di luma a piena risoluzione, con piani di crominanza più piccoli accanto, magari in una memoria del tutto separata.",
     "Il tuo shader vuole un'unica texture da campionare per ottenere il colore.",
     "Qualcosa deve raccogliere i piani, ricostruire i campioni di crominanza mancanti e applicare la matrice di conversione, a ogni campione, prima che il tuo shader veda un solo valore.",
     "Potresti scrivere tutto questo da te, in ogni shader che tocca il video.",
     "Oppure l'hardware può farlo, come fa per sRGB.",
     "Questo è ciò che è una texture YCbCr."],
    [
     "Vulkan risponde con un oggetto dedicato: una conversione YCbCr del sampler.",
     "Lo crei una volta, e porta con sé ogni scelta di cui la conversione ha bisogno.",
     "Il formato viene per primo: un formato multiplanare.",
     "Due piani per la familiare disposizione 4:2:0 — un piano di luma, un piano con entrambi i canali di crominanza — o tre piani, ogni componente sul proprio.",
     "Poi il modello: quale matrice di conversione applicare — 601, 709 o 2020 — o nessuna matrice, per dati già in RGB, o già separati.",
     "Poi l'intervallo: completo, o il ristretto intervallo da studio, così l'hardware espande i valori correttamente.",
     "Una mappatura dei componenti, nel caso i canali siano memorizzati in un ordine diverso.",
     "Dove si trovano i campioni di crominanza rispetto al luma — centrati sul campione d'angolo, o a metà strada — e come ricostruirli, nearest o lineare.",
     "E un interruttore per il caso raro in cui vuoi che la ricostruzione sia indicata esplicitamente invece di fidarti del percorso interno del sampler.",
     "Un solo oggetto, ogni modalità di decodifica.",
     "Imposta i parametri, e il sampler consegna al tuo shader RGB finito."],
    [
     "Qui è dove la cosa si fa intricata.",
     "L'oggetto di conversione non fa nulla da solo.",
     "Deve essere concatenato in altri due oggetti prima di funzionare.",
     "Entra nella creazione del sampler, così il sampler sa come convertire ciò che legge.",
     "Ed entra nella creazione della vista dell'immagine, così la vista sa che l'immagine è multiplanare, e quale piano è quale.",
     "Dimentica uno dei due, e la configurazione non è valida.",
     "E c'è una regola più forte.",
     "Un sampler con una conversione non può essere un sampler ordinario, associato al volo.",
     "Deve essere fissato nel layout dei descrittori come sampler immutabile: fissato alla creazione del layout, non più modificabile dopo.",
     "Quindi la conversione non è una scelta a runtime.",
     "Fa parte della forma della tua pipeline.",
     "Un layout, un sampler immutabile, una modalità di decodifica.",
     "Vuoi una matrice diversa, o un intervallo diverso?",
     "È un altro sampler, in un altro layout.",
     "Tutto viene deciso in anticipo."],
    [
     "Un altro dettaglio, ed è quello fastidioso.",
     "La conversione si ferma all'RGB codificato.",
     "Non esistono varianti sRGB di questi formati multiplanari, e l'oggetto di conversione non contiene nessuna decodifica di trasferimento: ciò che il tuo shader riceve è RGB non lineare, con ancora la sua curva di trasferimento.",
     "Se il fotogramma deve solo essere mostrato, potrebbe essere esattamente ciò che vuoi.",
     "Ma collegalo a una pipeline di rendering lineare — illuminalo, fondilo, componilo — e devi un passaggio in più: decodificare la funzione di trasferimento da te, nello shader, a mano.",
     "Proprio ciò che i formati sRGB esistono per risparmiarti, di nuovo nel tuo piatto.",
     "E nota: Vulkan è l'unico ad avere l'oggetto, punto.",
     "Metal non ha equivalenti: due texture di piano dal fotogramma della fotocamera, e la matrice di conversione scritta a mano nel fragment shader.",
     "Nemmeno Direct3D ha un oggetto sampler: viste separate per piano e conversione nello shader, oppure un passaggio di video processor separato che converte l'intero fotogramma come operazione a sé.",
     "La via di Vulkan è quella intricata.",
     "È anche l'unica in cui la conversione è semplicemente campionamento."],
]
PT_BR = [
    [
     "No episódio anterior, desmontamos o YCbCr: luma e diferença de cor, a matriz de conversão, a faixa completa e a faixa estreita, a subamostragem de croma e a disposição em planos.",
     "Agora, a pergunta prática.",
     "Um decodificador de vídeo, ou uma câmera, entrega a você um quadro, e ele não chega como uma única textura RGB arrumada.",
     "Ele chega como planos: um plano de luma em resolução total, com planos de croma menores ao lado, talvez em uma memória totalmente separada.",
     "Seu shader quer uma única textura que ele possa amostrar e obter cor.",
     "Algo precisa reunir os planos, reconstruir as amostras de croma que faltam e aplicar a matriz de conversão, em cada amostra, antes que seu shader veja um único valor.",
     "Você poderia escrever tudo isso você mesmo, em todo shader que toca em vídeo.",
     "Ou o hardware pode fazer isso, do jeito que faz com sRGB.",
     "É isso que é uma textura YCbCr."],
    [
     "O Vulkan responde com um objeto dedicado: uma conversão YCbCr de sampler.",
     "Você o cria uma vez, e ele carrega cada escolha de que a conversão precisa.",
     "O formato vem primeiro: um formato multiplanar.",
     "Dois planos para o familiar layout 4:2:0 — um plano de luma, um plano com os dois canais de croma — ou três planos, cada componente no seu próprio.",
     "Depois o modelo: qual matriz de conversão aplicar — 601, 709 ou 2020 — ou nenhuma matriz, para dados já em RGB, ou já separados.",
     "Depois a faixa: completa, ou a faixa estreita de estúdio, para o hardware expandir os valores corretamente.",
     "Um mapeamento de componentes, caso os canais estejam guardados em uma ordem diferente.",
     "Onde as amostras de croma ficam em relação ao luma — centradas na amostra do canto, ou no meio do caminho — e como reconstruí-las, por vizinho mais próximo ou linear.",
     "E uma chave para o caso raro em que você quer a reconstrução indicada explicitamente em vez de confiar no caminho interno do sampler.",
     "Um único objeto, todos os modos de decodificação.",
     "Ajuste os parâmetros, e o sampler entrega ao seu shader RGB pronto."],
    [
     "É aqui que a coisa fica intrincada.",
     "O objeto de conversão não faz nada sozinho.",
     "Ele precisa ser encadeado em outros dois objetos antes de funcionar.",
     "Ele entra na criação do sampler, para o sampler saber como converter o que ele busca.",
     "E entra na criação da view da imagem, para a view saber que a imagem é multiplanar, e qual plano é qual.",
     "Esqueça um dos dois, e a configuração é inválida.",
     "E há uma regra mais forte.",
     "Um sampler com uma conversão não pode ser um sampler comum, vinculado na hora.",
     "Ele precisa estar embutido no layout de descritores como um sampler imutável: fixo quando o layout é criado, imutável depois.",
     "Então a conversão não é uma escolha de tempo de execução.",
     "Ela faz parte do formato do seu pipeline.",
     "Um layout, um sampler imutável, um modo de decodificação.",
     "Quer uma matriz diferente, ou uma faixa diferente?",
     "Isso é outro sampler, em outro layout.",
     "Tudo é decidido de antemão."],
    [
     "Mais um detalhe, e é o irritante.",
     "A conversão para no RGB codificado.",
     "Não há variantes sRGB desses formatos multiplanares, e o objeto de conversão não tem nenhuma decodificação de transferência: o que seu shader recebe é RGB não linear, ainda carregando sua curva de transferência.",
     "Se o quadro vai só ser exibido, pode ser exatamente o que você quer.",
     "Mas ligue-o a um pipeline de renderização linear — ilumine-o, misture-o, componha-o — e você deve um passo a mais: decodificar a função de transferência você mesmo, no shader, à mão.",
     "Justo o que os formatos sRGB existem para poupar você, de volta ao seu prato.",
     "E repare: o Vulkan é o único que tem o objeto, para começar.",
     "O Metal não tem equivalente: duas texturas de plano vindas do quadro da câmera, e a matriz de conversão escrita à mão no fragment shader.",
     "O Direct3D também não tem um objeto sampler: views separadas por plano e conversão no shader, ou um passe de processador de vídeo separado que converte o quadro inteiro como sua própria operação.",
     "O caminho do Vulkan é o intrincado.",
     "É também o único em que a conversão é simplesmente amostragem."],
]
PT_PT = [
    [
     "No episódio anterior, desmontámos o YCbCr: luma e diferença de cor, a matriz de conversão, a gama completa e a gama estreita, a subamostragem de croma e a disposição em planos.",
     "Agora, a pergunta prática.",
     "Um descodificador de vídeo, ou uma câmara, entrega-lhe um fotograma, e ele não chega como uma única textura RGB arrumada.",
     "Chega como planos: um plano de luma em resolução total, com planos de croma mais pequenos ao lado, talvez numa memória totalmente separada.",
     "O seu shader quer uma única textura que possa amostrar e obter cor.",
     "Algo tem de reunir os planos, reconstruir as amostras de croma em falta e aplicar a matriz de conversão, em cada amostra, antes de o seu shader ver um único valor.",
     "Podia escrever tudo isso você mesmo, em cada shader que toca em vídeo.",
     "Ou o hardware pode fazê-lo, da forma como faz com o sRGB.",
     "É isso que é uma textura YCbCr."],
    [
     "O Vulkan responde com um objeto dedicado: uma conversão YCbCr de sampler.",
     "Cria-o uma vez, e ele transporta cada escolha de que a conversão precisa.",
     "O formato vem primeiro: um formato multiplanar.",
     "Dois planos para o familiar esquema 4:2:0 — um plano de luma, um plano com os dois canais de croma — ou três planos, cada componente no seu próprio.",
     "Depois o modelo: que matriz de conversão aplicar — 601, 709 ou 2020 — ou nenhuma matriz, para dados já em RGB, ou já separados.",
     "Depois a gama: completa, ou a gama estreita de estúdio, para o hardware expandir os valores corretamente.",
     "Um mapeamento de componentes, caso os canais estejam guardados numa ordem diferente.",
     "Onde as amostras de croma ficam em relação ao luma — centradas na amostra do canto, ou a meio caminho — e como reconstruí-las, por vizinho mais próximo ou linear.",
     "E um interruptor para o caso raro em que quer que a reconstrução seja indicada explicitamente em vez de confiar no caminho interno do sampler.",
     "Um único objeto, todos os modos de descodificação.",
     "Ajuste os parâmetros, e o sampler entrega ao seu shader RGB acabado."],
    [
     "É aqui que a coisa se torna intricada.",
     "O objeto de conversão não faz nada sozinho.",
     "Tem de ser encadeado noutros dois objetos antes de funcionar.",
     "Entra na criação do sampler, para o sampler saber como converter aquilo que vai buscar.",
     "E entra na criação da vista da imagem, para a vista saber que a imagem é multiplanar, e qual plano é qual.",
     "Esqueça um dos dois, e a configuração é inválida.",
     "E há uma regra mais forte.",
     "Um sampler com uma conversão não pode ser um sampler comum, associado em tempo de execução.",
     "Tem de estar embutido no layout de descritores como um sampler imutável: fixo quando o layout é criado, impossível de alterar depois.",
     "Portanto a conversão não é uma escolha em tempo de execução.",
     "Faz parte da forma do seu pipeline.",
     "Um layout, um sampler imutável, um modo de descodificação.",
     "Quer uma matriz diferente, ou uma gama diferente?",
     "Isso é outro sampler, noutro layout.",
     "Tudo é decidido antecipadamente."],
    [
     "Mais um detalhe, e é o irritante.",
     "A conversão para no RGB codificado.",
     "Não há variantes sRGB destes formatos multiplanares, e o objeto de conversão não contém nenhuma descodificação de transferência: aquilo que o seu shader recebe é RGB não linear, ainda com a sua curva de transferência.",
     "Se o fotograma for apenas para ser mostrado, pode ser exatamente aquilo que quer.",
     "Mas ligue-o a um pipeline de renderização linear — ilumine-o, misture-o, componha-o — e fica a dever um passo extra: descodificar a função de transferência você mesmo, no shader, à mão.",
     "Precisamente aquilo que os formatos sRGB existem para lhe poupar, de volta ao seu prato.",
     "E repare: o Vulkan é o único que tem o objeto, para começar.",
     "O Metal não tem equivalente: duas texturas de plano a partir do fotograma da câmara, e a matriz de conversão escrita à mão no fragment shader.",
     "O Direct3D também não tem um objeto sampler: vistas separadas por plano e conversão no shader, ou uma passagem de processador de vídeo separada que converte o fotograma inteiro como a sua própria operação.",
     "O caminho do Vulkan é o intricado.",
     "É também o único em que a conversão é simplesmente amostragem."],
]
ZH = [
    [
     "在上一集中,我们把 YCbCr 拆开讲了:亮度与色差、转换矩阵、完整与窄范围、色度子采样,还有平面布局。",
     "现在来看实际问题。",
     "视频解码器或摄像机交给你一帧画面时,它并不是一张整齐的 RGB 纹理。",
     "它以平面形式到达:一张全分辨率的亮度平面,旁边是较小的色度平面,甚至可能位于完全独立的内存中。",
     "你的着色器想要的是一张可以采样并得到颜色的纹理。",
     "必须有什么东西在你的着色器看到任何数值之前,在每一次采样时汇集这些平面、重建缺失的色度样本,并运行转换矩阵。",
     "你可以自己在每个处理视频的着色器里写下这一切。",
     "或者让硬件来做,就像它处理 sRGB 那样。",
     "这就是 YCbCr 纹理。"],
    [
     "Vulkan 用一个专门的对象来回答:采样器 YCbCr 转换。",
     "你只需创建它一次,它就携带转换所需的全部选择。",
     "首先是格式:一种多平面格式。",
     "熟悉的 4:2:0 布局使用两个平面——一个亮度平面,一个同时装着两个色度通道的平面——或者三个平面,每个分量各占一个。",
     "然后是模型:应用哪一个转换矩阵——601、709 还是 2020——或者完全不用矩阵,适用于已经是 RGB 或已经分离的数据。",
     "然后是范围:完整范围,或窄的演播室范围,让硬件正确地扩展数值。",
     "一个分量映射,以防通道以不同的顺序存储。",
     "色度样本相对于亮度的位置——居于角点样本之上,还是位于两者之间——以及如何重建它们,最近邻还是线性。",
     "还有一个开关,用于极少数情况下你希望显式写明重建方式,而不是信任采样器自己的路径。",
     "一个对象,涵盖每一种解码模式。",
     "设置好参数,采样器就会把完成转换的 RGB 交给你的着色器。"],
    [
     "从这里开始,事情变得错综复杂。",
     "转换对象本身什么也不做。",
     "它必须先链入另外两个对象才能工作。",
     "它进入采样器的创建过程,让采样器知道如何转换它读取的数据。",
     "它也进入图像视图的创建过程,让视图知道图像是多平面的,以及哪个平面是哪一个。",
     "漏掉任何一个,整个设置就是无效的。",
     "还有一条更强的规则。",
     "带有转换的采样器不能是普通采样器,不能在绑定时临时决定。",
     "它必须作为不可变采样器烘焙进描述符集布局:在布局创建时固定,之后无法更改。",
     "所以转换不是运行时可以做的选择。",
     "它是你的管线形态的一部分。",
     "一个布局,一个不可变采样器,一种解码模式。",
     "想要不同的矩阵,或者不同的范围?",
     "那就是另一个采样器,位于另一个布局中。",
     "一切都在一开始就决定好了。"],
    [
     "还有一个问题,而且是最烦人的一个。",
     "转换止步于编码后的 RGB。",
     "这些多平面格式没有 sRGB 变体,转换对象也不包含传输解码:你的着色器收到的仍是非线性 RGB,带着它的传输曲线。",
     "如果这一帧只是用来显示,那可能正是你想要的。",
     "但把它接入线性渲染管线——给它打光、混合、合成——你就多欠一步:自己在着色器里手动解码传输函数。",
     "这正是 sRGB 格式的存在意义所要替你省去的事,如今又回到了你的盘子里。",
     "而且请注意:只有 Vulkan 才有这个对象。",
     "Metal 没有等价物:从摄像机帧得到两张平面纹理,再在片段着色器里手写转换矩阵。",
     "Direct3D 也没有采样器对象:每个平面单独的视图加上着色器转换,或者用一个单独的视频处理器通道把整帧作为独立操作来转换。",
     "Vulkan 的方式是最错综复杂的。",
     "但它也是唯一一个把转换变成简单采样的。"],
]
PA = [
    [
     "ਪਿਛਲੇ ਐਪੀਸੋਡ ਵਿੱਚ, ਅਸੀਂ YCbCr ਨੂੰ ਖੋਲ੍ਹਿਆ: ਲੂਮਾ ਅਤੇ ਰੰਗ ਅੰਤਰ, ਪਰਿਵਰਤਨ ਮੈਟਰਿਕਸ, ਪੂਰੀ ਅਤੇ ਤੰਗ ਰੇਂਜ, ਕਰੋਮਾ ਸਬਸੈਂਪਲਿੰਗ, ਅਤੇ ਪਲੇਨ ਲੇਆਉਟ।",
     "ਹੁਣ ਅਮਲੀ ਸਵਾਲ।",
     "ਇੱਕ ਵੀਡੀਓ ਡੀਕੋਡਰ, ਜਾਂ ਇੱਕ ਕੈਮਰਾ, ਤੁਹਾਨੂੰ ਇੱਕ ਫਰੇਮ ਦਿੰਦਾ ਹੈ, ਅਤੇ ਇਹ ਇੱਕ ਸਾਫ਼-ਸੁਥਰੀ RGB ਟੈਕਸਚਰ ਵਾਂਗ ਨਹੀਂ ਆਉਂਦਾ।",
     "ਇਹ ਪਲੇਨਾਂ ਵਜੋਂ ਆਉਂਦਾ ਹੈ: ਇੱਕ ਪੂਰੇ ਰੈਜ਼ੋਲਿਊਸ਼ਨ ਵਾਲਾ ਲੂਮਾ ਪਲੇਨ, ਉਸਦੇ ਨਾਲ ਛੋਟੇ ਕਰੋਮਾ ਪਲੇਨ, ਸ਼ਾਇਦ ਬਿਲਕੁਲ ਵੱਖਰੀ ਮੈਮੋਰੀ ਵਿੱਚ।",
     "ਤੁਹਾਡਾ ਸ਼ੇਡਰ ਇੱਕ ਅਜਿਹੀ ਟੈਕਸਚਰ ਚਾਹੁੰਦਾ ਹੈ ਜਿਸਨੂੰ ਉਹ ਸੈਂਪਲ ਕਰਕੇ ਰੰਗ ਲੈ ਸਕੇ।",
     "ਕਿਸੇ ਚੀਜ਼ ਨੂੰ ਪਲੇਨਾਂ ਨੂੰ ਇਕੱਠਾ ਕਰਨਾ ਪੈਂਦਾ ਹੈ, ਗੁਆਚੇ ਕਰੋਮਾ ਸੈਂਪਲ ਮੁੜ ਬਣਾਉਣੇ ਪੈਂਦੇ ਹਨ, ਅਤੇ ਪਰਿਵਰਤਨ ਮੈਟਰਿਕਸ ਚਲਾਉਣਾ ਪੈਂਦਾ ਹੈ, ਹਰ ਸੈਂਪਲ 'ਤੇ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਤੁਹਾਡਾ ਸ਼ੇਡਰ ਇੱਕ ਵੀ ਮੁੱਲ ਦੇਖੇ।",
     "ਤੁਸੀਂ ਇਹ ਸਭ ਖੁਦ ਲਿਖ ਸਕਦੇ ਹੋ, ਹਰ ਉਸ ਸ਼ੇਡਰ ਵਿੱਚ ਜੋ ਵੀਡੀਓ ਨੂੰ ਛੂਹਦਾ ਹੈ।",
     "ਜਾਂ ਹਾਰਡਵੇਅਰ ਇਹ ਕਰ ਸਕਦਾ ਹੈ, ਜਿਵੇਂ ਉਹ sRGB ਲਈ ਕਰਦਾ ਹੈ।",
     "ਇਹੀ ਹੈ ਜੋ ਇੱਕ YCbCr ਟੈਕਸਚਰ ਹੁੰਦੀ ਹੈ।"],
    [
     "Vulkan ਇੱਕ ਸਮਰਪਿਤ ਵਸਤੂ ਨਾਲ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: ਇੱਕ ਸੈਂਪਲਰ YCbCr ਪਰਿਵਰਤਨ।",
     "ਤੁਸੀਂ ਇਸਨੂੰ ਇੱਕ ਵਾਰ ਬਣਾਉਂਦੇ ਹੋ, ਅਤੇ ਇਹ ਪਰਿਵਰਤਨ ਦੀ ਹਰ ਚੋਣ ਨੂੰ ਆਪਣੇ ਨਾਲ ਰੱਖਦਾ ਹੈ।",
     "ਫਾਰਮੈਟ ਪਹਿਲਾਂ ਆਉਂਦਾ ਹੈ: ਇੱਕ ਮਲਟੀ-ਪਲੇਨਰ ਫਾਰਮੈਟ।",
     "ਜਾਣੀ-ਪਛਾਣੀ 4:2:0 ਵਿਵਸਥਾ ਲਈ ਦੋ ਪਲੇਨ — ਇੱਕ ਲੂਮਾ ਪਲੇਨ, ਇੱਕ ਪਲੇਨ ਜਿਸ ਵਿੱਚ ਦੋਵੇਂ ਕਰੋਮਾ ਚੈਨਲ ਹਨ — ਜਾਂ ਤਿੰਨ ਪਲੇਨ, ਹਰ ਹਿੱਸਾ ਆਪਣੇ ਪਲੇਨ 'ਤੇ।",
     "ਫਿਰ ਮਾਡਲ: ਕਿਹੜਾ ਪਰਿਵਰਤਨ ਮੈਟਰਿਕਸ ਲਾਗੂ ਕਰਨਾ ਹੈ — 601, 709, ਜਾਂ 2020 — ਜਾਂ ਕੋਈ ਮੈਟਰਿਕਸ ਹੀ ਨਹੀਂ, ਉਸ ਡਾਟੇ ਲਈ ਜੋ ਪਹਿਲਾਂ ਹੀ RGB ਵਿੱਚ ਹੈ, ਜਾਂ ਪਹਿਲਾਂ ਹੀ ਵੱਖ ਕੀਤਾ ਹੋਇਆ ਹੈ।",
     "ਫਿਰ ਰੇਂਜ: ਪੂਰੀ, ਜਾਂ ਤੰਗ ਸਟੂਡੀਓ ਰੇਂਜ, ਤਾਂ ਜੋ ਹਾਰਡਵੇਅਰ ਮੁੱਲਾਂ ਨੂੰ ਸਹੀ ਢੰਗ ਨਾਲ ਫੈਲਾਏ।",
     "ਇੱਕ ਕੰਪੋਨੈਂਟ ਮੈਪਿੰਗ, ਜੇ ਚੈਨਲ ਕਿਸੇ ਵੱਖਰੇ ਕ੍ਰਮ ਵਿੱਚ ਸਟੋਰ ਕੀਤੇ ਗਏ ਹੋਣ।",
     "ਕਰੋਮਾ ਸੈਂਪਲ ਲੂਮਾ ਦੇ ਮੁਕਾਬਲੇ ਕਿੱਥੇ ਬੈਠਦੇ ਹਨ — ਕੋਨੇ ਵਾਲੇ ਸੈਂਪਲ 'ਤੇ ਕੇਂਦਰਿਤ, ਜਾਂ ਅੱਧੇ ਰਸਤੇ 'ਤੇ — ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਕਿਵੇਂ ਮੁੜ ਬਣਾਉਣਾ ਹੈ, ਨਜ਼ਦੀਕੀ ਜਾਂ ਲੀਨੀਅਰ।",
     "ਅਤੇ ਇੱਕ ਸਵਿੱਚ ਉਸ ਦੁਰਲੱਭ ਕੇਸ ਲਈ ਜਿੱਥੇ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ ਕਿ ਮੁੜ-ਨਿਰਮਾਣ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਲਿਖਿਆ ਜਾਵੇ, ਸੈਂਪਲਰ ਦੇ ਆਪਣੇ ਰਸਤੇ 'ਤੇ ਭਰੋਸਾ ਕਰਨ ਦੀ ਬਜਾਏ।",
     "ਇੱਕ ਵਸਤੂ, ਹਰ ਡੀਕੋਡਿੰਗ ਮੋਡ।",
     "ਪੈਰਾਮੀਟਰ ਸੈੱਟ ਕਰੋ, ਅਤੇ ਸੈਂਪਲਰ ਤੁਹਾਡੇ ਸ਼ੇਡਰ ਨੂੰ ਤਿਆਰ RGB ਸੌਂਪਦਾ ਹੈ।"],
    [
     "ਇੱਥੋਂ ਗੱਲ ਗੁੰਝਲਦਾਰ ਹੋ ਜਾਂਦੀ ਹੈ।",
     "ਪਰਿਵਰਤਨ ਵਸਤੂ ਆਪਣੇ ਆਪ ਕੁਝ ਨਹੀਂ ਕਰਦੀ।",
     "ਕੰਮ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇਸਨੂੰ ਦੋ ਹੋਰ ਵਸਤੂਆਂ ਵਿੱਚ ਜੋੜਨਾ ਪੈਂਦਾ ਹੈ।",
     "ਇਹ ਸੈਂਪਲਰ ਦੀ ਰਚਨਾ ਵਿੱਚ ਜਾਂਦੀ ਹੈ, ਤਾਂ ਜੋ ਸੈਂਪਲਰ ਜਾਣੇ ਕਿ ਉਹ ਜੋ ਲਿਆਉਂਦਾ ਹੈ ਉਸਨੂੰ ਕਿਵੇਂ ਬਦਲਣਾ ਹੈ।",
     "ਅਤੇ ਇਹ ਚਿੱਤਰ ਵਿਊ ਦੀ ਰਚਨਾ ਵਿੱਚ ਜਾਂਦੀ ਹੈ, ਤਾਂ ਜੋ ਵਿਊ ਜਾਣੇ ਕਿ ਚਿੱਤਰ ਮਲਟੀ-ਪਲੇਨਰ ਹੈ, ਅਤੇ ਕਿਹੜਾ ਪਲੇਨ ਕਿਹੜਾ ਹੈ।",
     "ਦੋਵਾਂ ਵਿੱਚੋਂ ਇੱਕ ਵੀ ਛੁੱਟ ਜਾਵੇ, ਤਾਂ ਸੈੱਟਅੱਪ ਅਵੈਧ ਹੈ।",
     "ਅਤੇ ਇੱਕ ਹੋਰ ਸਖ਼ਤ ਨਿਯਮ ਹੈ।",
     "ਪਰਿਵਰਤਨ ਵਾਲਾ ਸੈਂਪਲਰ ਕੋਈ ਆਮ ਸੈਂਪਲਰ ਨਹੀਂ ਹੋ ਸਕਦਾ, ਜੋ ਮੌਕੇ 'ਤੇ ਬੰਨ੍ਹਿਆ ਜਾਵੇ।",
     "ਇਸਨੂੰ ਡਿਸਕ੍ਰਿਪਟਰ ਸੈੱਟ ਲੇਆਉਟ ਵਿੱਚ ਇੱਕ ਅਟੱਲ ਸੈਂਪਲਰ ਵਜੋਂ ਪੱਕਾ ਕਰਨਾ ਪੈਂਦਾ ਹੈ: ਲੇਆਉਟ ਬਣਨ ਵੇਲੇ ਤੈਅ, ਉਸ ਤੋਂ ਬਾਅਦ ਨਾ ਬਦਲਣਯੋਗ।",
     "ਇਸ ਲਈ ਪਰਿਵਰਤਨ ਕੋਈ ਰਨਟਾਈਮ ਚੋਣ ਨਹੀਂ ਹੈ।",
     "ਇਹ ਤੁਹਾਡੀ ਪਾਈਪਲਾਈਨ ਦੀ ਸ਼ਕਲ ਦਾ ਹਿੱਸਾ ਹੈ।",
     "ਇੱਕ ਲੇਆਉਟ, ਇੱਕ ਅਟੱਲ ਸੈਂਪਲਰ, ਇੱਕ ਡੀਕੋਡਿੰਗ ਮੋਡ।",
     "ਵੱਖਰਾ ਮੈਟਰਿਕਸ ਚਾਹੀਦਾ ਹੈ, ਜਾਂ ਵੱਖਰੀ ਰੇਂਜ?",
     "ਉਹ ਇੱਕ ਵੱਖਰਾ ਸੈਂਪਲਰ ਹੈ, ਇੱਕ ਵੱਖਰੇ ਲੇਆਉਟ ਵਿੱਚ।",
     "ਸਭ ਕੁਝ ਪਹਿਲਾਂ ਤੋਂ ਤੈਅ ਹੈ।"],
    [
     "ਇੱਕ ਹੋਰ ਪੇਚ, ਅਤੇ ਇਹ ਤੰਗ ਕਰਨ ਵਾਲਾ ਹੈ।",
     "ਪਰਿਵਰਤਨ ਏਨਕੋਡ ਕੀਤੇ RGB 'ਤੇ ਰੁਕ ਜਾਂਦਾ ਹੈ।",
     "ਇਹਨਾਂ ਮਲਟੀ-ਪਲੇਨਰ ਫਾਰਮੈਟਾਂ ਦੇ ਕੋਈ sRGB ਰੂਪ ਨਹੀਂ ਹਨ, ਅਤੇ ਪਰਿਵਰਤਨ ਵਸਤੂ ਵਿੱਚ ਕੋਈ ਟ੍ਰਾਂਸਫਰ ਡੀਕੋਡ ਨਹੀਂ ਹੈ: ਤੁਹਾਡਾ ਸ਼ੇਡਰ ਜੋ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ ਉਹ ਗੈਰ-ਲੀਨੀਅਰ RGB ਹੈ, ਅਜੇ ਵੀ ਆਪਣੀ ਟ੍ਰਾਂਸਫਰ ਕਰਵ ਲਈ ਹੋਇਆ।",
     "ਜੇ ਫਰੇਮ ਨੂੰ ਸਿਰਫ਼ ਦਿਖਾਉਣਾ ਹੀ ਹੈ, ਤਾਂ ਸ਼ਾਇਦ ਇਹੀ ਉਹ ਹੈ ਜੋ ਤੁਸੀਂ ਚਾਹੁੰਦੇ ਹੋ।",
     "ਪਰ ਇਸਨੂੰ ਇੱਕ ਲੀਨੀਅਰ ਰੈਂਡਰਿੰਗ ਪਾਈਪਲਾਈਨ ਵਿੱਚ ਲਗਾਓ — ਇਸਨੂੰ ਰੌਸ਼ਨੀ ਦਿਓ, ਮਿਲਾਓ, ਕੰਪੋਜ਼ਿਟ ਕਰੋ — ਅਤੇ ਤੁਹਾਨੂੰ ਇੱਕ ਹੋਰ ਕਦਮ ਦੇਣਾ ਪਵੇਗਾ: ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ ਨੂੰ ਖੁਦ, ਸ਼ੇਡਰ ਵਿੱਚ, ਹੱਥੀਂ ਡੀਕੋਡ ਕਰਨਾ।",
     "ਉਹੀ ਚੀਜ਼ ਜਿਸ ਤੋਂ ਬਚਾਉਣ ਲਈ sRGB ਫਾਰਮੈਟ ਮੌਜੂਦ ਹਨ, ਮੁੜ ਤੁਹਾਡੀ ਥਾਲੀ ਵਿੱਚ।",
     "ਅਤੇ ਧਿਆਨ ਦਿਓ: Vulkan ਹੀ ਉਹ ਹੈ ਜਿਸ ਕੋਲ ਇਹ ਵਸਤੂ ਹੈ।",
     "Metal ਕੋਲ ਕੋਈ ਬਰਾਬਰ ਦੀ ਚੀਜ਼ ਨਹੀਂ: ਕੈਮਰਾ ਫਰੇਮ ਤੋਂ ਦੋ ਪਲੇਨ ਟੈਕਸਚਰ, ਅਤੇ ਪਰਿਵਰਤਨ ਮੈਟਰਿਕਸ ਫਰੈਗਮੈਂਟ ਸ਼ੇਡਰ ਵਿੱਚ ਹੱਥੀਂ ਲਿਖਿਆ ਹੋਇਆ।",
     "Direct3D ਕੋਲ ਵੀ ਕੋਈ ਸੈਂਪਲਰ ਵਸਤੂ ਨਹੀਂ: ਹਰ ਪਲੇਨ ਲਈ ਵੱਖਰੇ ਵਿਊ ਅਤੇ ਸ਼ੇਡਰ ਪਰਿਵਰਤਨ, ਜਾਂ ਇੱਕ ਵੱਖਰਾ ਵੀਡੀਓ ਪ੍ਰੋਸੈਸਰ ਪਾਸ ਜੋ ਪੂਰੇ ਫਰੇਮ ਨੂੰ ਆਪਣੇ ਵੱਖਰੇ ਕੰਮ ਵਜੋਂ ਬਦਲਦਾ ਹੈ।",
     "Vulkan ਦਾ ਰਸਤਾ ਗੁੰਝਲਦਾਰ ਵਾਲਾ ਹੈ।",
     "ਇਹ ਉਹ ਇਕੱਲਾ ਰਸਤਾ ਵੀ ਹੈ ਜਿੱਥੇ ਪਰਿਵਰਤਨ ਬਸ ਸੈਂਪਲਿੰਗ ਹੈ।"],
]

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
        with open(os.path.join(SUBS, f"ep13-ycbcr-texture.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "ycbcr-texture.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "Not just a texture",
              2: "The conversion object",
              3: "The catch: immutable samplers",
              4: "The other catch: no sRGB decode"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Episode 10 — What is a YCbCr texture? ({NAMES[lang]})",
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
