"""Subtitles for the Refraction episode — What is Refraction?

Created Dec 20, 2026, with the episode. Re-cut Dec 26, 2026
(Light and Perception split): beats 1–2 only; former beats 3–4 are
now Dispersion (Ep34) and Total Internal Reflection (Ep35). Eight languages: the English track plus sentence-aligned
translations in French, Spanish, Italian, Brazilian Portuguese,
European Portuguese, Chinese and Punjabi (one label per language,
Portuguese split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers).

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/refraction.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/refraction.en.studio.srt (English, pre-shifted by the
card, for YouTube Studio upload), and the translated script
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




FR = [['La réflexion gardait quelques pour cent de la lumière.', 'Le reste traverse la surface — et la traversée lui coûte de la vitesse.', "La lumière dans le vide court à la plus grande vitesse qui soit ; à l'intérieur d'un matériau, elle court plus lentement, et ce ralentissement est toute l'histoire de cet épisode.", "Sa mesure est l'indice de réfraction : la vitesse de la lumière dans le vide divisée par sa vitesse dans le matériau.", "L'air la ralentit à peine — un indice de presque exactement un.", 'Le diamant la ralentit à deux virgule quarante-deux, bien moins de la moitié de sa vitesse.', 'Envoyez maintenant un rayon à travers une frontière, sous un angle.', "La partie de l'onde qui traverse en premier ralentit en premier, et tout le front pivote, comme un chariot dévie quand une roue tombe dans la boue.", "Ce pivotement, c'est la réfraction : en entrant dans un matériau plus lent, le rayon plie vers la normale ; en entrant dans un plus rapide, il s'en éloigne.", "L'échange exact est la loi de Snell — l'indice multiplié par le sinus de l'angle est le même des deux côtés de la surface.", "Une chose ne change jamais à la frontière : la fréquence de l'onde, fixée par sa source, survit intacte à la traversée ; seule sa longueur d'onde se resserre, pour s'accorder à la vitesse plus lente."], ["L'échelle des indices vaut la peine d'être gravie lentement, parce que chaque barreau est un matériau dont une caméra se soucie.", "L'air à un virgule zéro zéro.", "L'eau à un virgule trente-trois.", 'Le verre crown des objectifs classiques à environ un virgule cinquante-deux.', 'Le verre flint, chargé de plomb, plus près de un virgule soixante-deux.', 'Et le diamant à deux virgule quarante-deux, le plus élevé des matériaux transparents courants.', "Le pli à chaque frontière est fixé par l'écart entre les barreaux : plus le pas est grand, plus le virage est dur.", "Vous avez regardé cette loi sans connaître son nom chaque fois que vous avez regardé dans l'eau.", "Le fond d'une piscine est toujours plus profond qu'il en a l'air.", "Les rayons qui quittent le fond plient en s'éloignant de la normale en sortant dans l'air, et votre œil — qui suppose que la lumière voyage droit — lit le fond le long de la ligne non pliée, relevé.", "Vu bien d'en haut, la profondeur apparente est la profondeur réelle divisée par l'indice : une piscine de deux mètres de profondeur se présente comme environ un mètre et demi.", "La réfraction n'est pas une subtile correction de la vision.", "C'est un mensonge systématique à l'intérieur duquel chaque œil, et chaque objectif, est construit."]]

ES = [['La reflexión se quedaba con unos pocos por ciento de la luz.', 'El resto cruza la superficie, y cruzar le cuesta velocidad.', 'La luz en el espacio vacío corre a la mayor velocidad que existe; dentro de un material corre más despacio, y esa desaceleración es toda la historia de este episodio.', 'Su medida es el índice de refracción: la velocidad de la luz en el vacío dividida por su velocidad en el material.', 'El aire apenas la frena: un índice de casi exactamente uno.', 'El diamante la frena a dos coma cuarenta y dos, muy por debajo de la mitad de su velocidad.', 'Ahora envía un rayo a través de una frontera, en ángulo.', 'La parte de la onda que cruza primero se frena primero, y todo el frente gira, como un carro que se desvía cuando una rueda cae en el barro.', 'Ese giro es la refracción: al entrar en un material más lento, el rayo se dobla hacia la normal; al entrar en uno más rápido, se aleja de ella.', 'El intercambio exacto es la ley de Snell: el índice por el seno del ángulo es el mismo a ambos lados de la superficie.', 'Una cosa nunca cambia en la frontera: la frecuencia de la onda, fijada por su fuente, sobrevive intacta al cruce; solo su longitud de onda se estrecha, para ajustarse a la velocidad más lenta.'], ['Vale la pena subir la escalera de índices despacio, porque cada peldaño es un material que le importa a una cámara.', 'El aire, a uno coma cero cero.', 'El agua, a uno coma treinta y tres.', 'El vidrio crown de los objetivos clásicos, a aproximadamente uno coma cincuenta y dos.', 'El vidrio flint, cargado de plomo, más cerca de uno coma sesenta y dos.', 'Y el diamante, a dos coma cuarenta y dos, el más alto de los materiales transparentes comunes.', 'El doblez en cada frontera lo fija la distancia entre peldaños: cuanto mayor el paso, más duro el giro.', 'Has contemplado esta ley sin conocer su nombre cada vez que has mirado dentro del agua.', 'El fondo de una piscina siempre es más profundo de lo que parece.', 'Los rayos que salen del fondo se doblan alejándose de la normal al salir al aire, y tu ojo —que supone que la luz viaja recta— lee el fondo a lo largo de la línea sin doblar, elevado.', 'Mirado desde justo arriba, la profundidad aparente es la profundidad real dividida por el índice: una piscina de dos metros de profundidad se presenta como aproximadamente uno y medio.', 'La refracción no es una sutil corrección de la visión.', 'Es una mentira sistemática dentro de la cual está construido cada ojo, y cada objetivo.']]

IT = [['La riflessione teneva per sé pochi per cento della luce.', "Il resto attraversa la superficie — e l'attraversamento gli costa velocità.", 'La luce nel vuoto corre alla massima velocità che esista; dentro un materiale corre più lenta, e quel rallentamento è tutta la storia di questo episodio.', "La sua misura è l'indice di rifrazione: la velocità della luce nel vuoto divisa per la sua velocità nel materiale.", "L'aria la rallenta appena — un indice di quasi esattamente uno.", 'Il diamante la rallenta a due virgola quarantadue, ben sotto la metà della velocità.', 'Ora manda un raggio attraverso un confine, in diagonale.', "La parte dell'onda che attraversa per prima rallenta per prima, e l'intero fronte sterza, come un carro che devia quando una ruota cade nel fango.", 'Quella sterzata è la rifrazione: entrando in un materiale più lento, il raggio si piega verso la normale; entrando in uno più veloce, se ne allontana.', "Lo scambio esatto è la legge di Snell — l'indice per il seno dell'angolo è lo stesso da entrambi i lati della superficie.", "Una cosa non cambia mai al confine: la frequenza dell'onda, fissata dalla sua sorgente, sopravvive intatta all'attraversamento; solo la sua lunghezza d'onda si restringe, per adattarsi alla velocità più lenta."], ['La scala degli indici vale la pena di essere salita lentamente, perché ogni gradino è un materiale di cui una fotocamera si preoccupa.', "L'aria a uno virgola zero zero.", "L'acqua a uno virgola trentatré.", 'Il vetro crown degli obiettivi classici a circa uno virgola cinquantadue.', 'Il vetro flint, caricato di piombo, più vicino a uno virgola sessantadue.', 'E il diamante a due virgola quarantadue, il più alto dei materiali trasparenti comuni.', 'La piega a ogni confine è fissata dal divario tra i gradini: più grande il passo, più dura la svolta.', "Hai guardato questa legge senza conoscerne il nome ogni volta che hai guardato dentro l'acqua.", 'Il fondo di una piscina è sempre più profondo di quanto sembra.', "I raggi che lasciano il fondo si piegano allontanandosi dalla normale mentre escono nell'aria, e il tuo occhio — che presume che la luce viaggi dritta — legge il fondo lungo la linea non piegata, sollevato.", "Guardata da proprio sopra, la profondità apparente è la profondità reale divisa per l'indice: una piscina profonda due metri si presenta come circa uno e mezzo.", 'La rifrazione non è una sottile correzione della visione.', 'È una menzogna sistematica dentro la quale è costruito ogni occhio, e ogni obiettivo.']]

PT_BR = [['A reflexão ficava com alguns por cento da luz.', 'O resto atravessa a superfície — e atravessar custa velocidade.', 'A luz no espaço vazio corre na maior velocidade que existe; dentro de um material, ela corre mais devagar, e essa desaceleração é a história inteira deste episódio.', 'A medida dela é o índice de refração: a velocidade da luz no vácuo dividida pela sua velocidade no material.', 'O ar mal a desacelera — um índice de quase exatamente um.', 'O diamante a desacelera para dois vírgula quarenta e dois, bem menos da metade da velocidade.', 'Agora envie um raio através de uma fronteira, em ângulo.', 'A parte da onda que atravessa primeiro desacelera primeiro, e toda a frente gira, do jeito que um carrinho desvia quando uma roda cai na lama.', 'Esse giro é a refração: ao entrar em um material mais lento, o raio se dobra em direção à normal; ao entrar em um mais rápido, para longe dela.', 'A troca exata é a lei de Snell — o índice vezes o seno do ângulo é o mesmo dos dois lados da superfície.', 'Uma coisa nunca muda na fronteira: a frequência da onda, fixada pela sua fonte, sobrevive intacta à travessia; apenas o seu comprimento de onda se aperta, para combinar com a velocidade mais lenta.'], ['Vale a pena subir a escada dos índices devagar, porque cada degrau é um material com o qual uma câmera se importa.', 'O ar em um vírgula zero zero.', 'A água em um vírgula trinta e três.', 'O vidro crown das lentes clássicas em cerca de um vírgula cinquenta e dois.', 'O vidro flint, carregado de chumbo, mais perto de um vírgula sessenta e dois.', 'E o diamante em dois vírgula quarenta e dois, o maior dos materiais transparentes comuns.', 'A dobra em cada fronteira é definida pelo intervalo entre os degraus: quanto maior o passo, mais dura a curva.', 'Você já contemplou esta lei sem saber o nome dela toda vez que olhou para dentro da água.', 'O fundo de uma piscina é sempre mais fundo do que parece.', 'Os raios que saem do fundo se dobram para longe da normal ao saírem para o ar, e o seu olho — que presume que a luz viaja em linha reta — lê o fundo ao longo da linha não dobrada, elevado.', 'Visto de bem de cima, a profundidade aparente é a profundidade real dividida pelo índice: uma piscina de dois metros de profundidade se apresenta como cerca de um metro e meio.', 'A refração não é uma correção sutil da visão.', 'É uma mentira sistemática dentro da qual todo olho, e toda lente, é construído.']]

PT_PT = [['A reflexão ficava com alguns por cento da luz.', 'O resto atravessa a superfície — e atravessar custa-lhe velocidade.', 'A luz no espaço vazio corre à maior velocidade que existe; dentro de um material, corre mais devagar, e essa desaceleração é a história inteira deste episódio.', 'A sua medida é o índice de refração: a velocidade da luz no vácuo dividida pela sua velocidade no material.', 'O ar mal a desacelera — um índice de quase exatamente um.', 'O diamante desacelera-a para dois vírgula quarenta e dois, bem menos de metade da velocidade.', 'Agora envie um raio através de uma fronteira, em ângulo.', 'A parte da onda que atravessa primeiro desacelera primeiro, e toda a frente roda, da maneira que um carrinho se desvia quando uma roda cai na lama.', 'Essa rotação é a refração: ao entrar num material mais lento, o raio dobra-se em direção à normal; ao entrar num mais rápido, para longe dela.', 'A troca exata é a lei de Snell — o índice vezes o seno do ângulo é o mesmo dos dois lados da superfície.', 'Uma coisa nunca muda na fronteira: a frequência da onda, fixada pela sua fonte, sobrevive intacta à travessia; apenas o seu comprimento de onda se aperta, para combinar com a velocidade mais lenta.'], ['Vale a pena subir a escada dos índices devagar, porque cada degrau é um material com o qual uma câmara se importa.', 'O ar em um vírgula zero zero.', 'A água em um vírgula trinta e três.', 'O vidro crown das objetivas clássicas em cerca de um vírgula cinquenta e dois.', 'O vidro flint, carregado de chumbo, mais perto de um vírgula sessenta e dois.', 'E o diamante em dois vírgula quarenta e dois, o maior dos materiais transparentes comuns.', 'A dobra em cada fronteira é definida pelo intervalo entre os degraus: quanto maior o passo, mais dura a curva.', 'Já contemplou esta lei sem saber o nome dela sempre que olhou para dentro de água.', 'O fundo de uma piscina é sempre mais profundo do que aparenta.', 'Os raios que saem do fundo dobram-se para longe da normal ao saírem para o ar, e o seu olho — que presume que a luz viaja em linha reta — lê o fundo ao longo da linha não dobrada, elevado.', 'Visto de bem de cima, a profundidade aparente é a profundidade real dividida pelo índice: uma piscina com dois metros de profundidade apresenta-se como cerca de um metro e meio.', 'A refração não é uma correção subtil da visão.', 'É uma mentira sistemática dentro da qual todo o olho, e toda a objetiva, é construído.']]

ZH = [['反射留下了百分之几的光。', '其余的光穿过表面——而穿过要付出速度的代价。', '光在真空中以最快的速度运行；在材料内部它运行得更慢，而这种减速就是本集的全部故事。', '它的量度是折射率：光在真空中的速度除以它在材料中的速度。', '空气几乎不减慢它——折射率几乎正好是一。', '钻石把它减慢到二点四二，远低于一半速度。', '现在让一条光线以一个角度穿过边界。', '波先穿过的部分先减速，整个波前随之转向，就像一辆小车的一只轮子掉进泥里时车身会偏转一样。', '这种转向就是折射：进入更慢的材料时，光线向法线弯曲；进入更快的材料时，则远离法线。', '确切的交换是斯涅尔定律——折射率乘以角度的正弦，在表面的两侧是相同的。', '有一件事在边界上从不改变：波的频率由它的源头决定，在穿越中完好无损；只有它的波长被压缩，以匹配更慢的速度。'], ['折射率的阶梯值得慢慢攀登，因为每一级都是一种相机在意的材料。', '空气，一点零零。', '水，一点三三。', '经典镜头的冕牌玻璃，约一点五二。', '掺了铅的火石玻璃，更接近一点六二。', '还有钻石，二点四二，是常见透明材料中最高的。', '每个边界上的弯曲由梯级之间的差距决定：步子越大，转弯越急。', '你每次看向水中时，都在无名地注视着这条定律。', '泳池的底部总是比看起来更深。', '从底部出发的光线在射入空气时远离法线弯曲，而你的眼睛——假设光走直线——沿着未弯曲的线读出底部，把它抬高了。', '从正上方看，表观深度是真实深度除以折射率：一个两米深的泳池呈现为约一米半。', '折射不是对视觉的微妙修正。', '它是一个系统性的谎言，每只眼睛、每支镜头都建造在其中。']]

PA = [['ਪਰਾਵਰਤਨ ਨੇ ਰੋਸ਼ਨੀ ਦਾ ਕੁਝ ਪ੍ਰਤੀਸ਼ਤ ਆਪਣੇ ਕੋਲ ਰੱਖ ਲਿਆ।', 'ਬਾਕੀ ਸਤਹ ਨੂੰ ਪਾਰ ਕਰ ਜਾਂਦੀ ਹੈ — ਅਤੇ ਪਾਰ ਕਰਨ ਦੀ ਕੀਮਤ ਇਸ ਨੂੰ ਗਤੀ ਨਾਲ ਚੁਕਾਉਣੀ ਪੈਂਦੀ ਹੈ।', "ਖਾਲੀ ਥਾਂ ਵਿੱਚ ਰੋਸ਼ਨੀ ਸਭ ਤੋਂ ਤੇਜ਼ ਗਤੀ 'ਤੇ ਦੌੜਦੀ ਹੈ ਜੋ ਮੌਜੂਦ ਹੈ; ਕਿਸੇ ਸਮੱਗਰੀ ਦੇ ਅੰਦਰ ਇਹ ਹੌਲੀ ਦੌੜਦੀ ਹੈ, ਅਤੇ ਇਹ ਮੰਦੀ ਹੀ ਇਸ ਐਪੀਸੋਡ ਦੀ ਸਾਰੀ ਕਹਾਣੀ ਹੈ।", 'ਇਸ ਦਾ ਮਾਪ ਅਪਵਰਤਨ ਸੂਚਕਾਂਕ ਹੈ: ਖ਼ਲਾਅ ਵਿੱਚ ਰੋਸ਼ਨੀ ਦੀ ਗਤੀ ਨੂੰ ਸਮੱਗਰੀ ਵਿੱਚ ਇਸ ਦੀ ਗਤੀ ਨਾਲ ਭਾਗ ਕੀਤਾ ਹੋਇਆ।', 'ਹਵਾ ਇਸ ਨੂੰ ਮੁਸ਼ਕਿਲ ਨਾਲ ਹੀ ਹੌਲੀ ਕਰਦੀ ਹੈ — ਲਗਭਗ ਬਿਲਕੁਲ ਇੱਕ ਦਾ ਸੂਚਕਾਂਕ।', 'ਹੀਰਾ ਇਸ ਨੂੰ ਦੋ ਦਸ਼ਮਲਵ ਚਾਰ ਦੋ ਤੱਕ ਹੌਲੀ ਕਰ ਦਿੰਦਾ ਹੈ, ਅੱਧੀ ਗਤੀ ਤੋਂ ਵੀ ਬਹੁਤ ਘੱਟ।', "ਹੁਣ ਇੱਕ ਕਿਰਨ ਨੂੰ ਕਿਸੇ ਸੀਮਾ ਪਾਰ, ਇੱਕ ਕੋਣ 'ਤੇ ਭੇਜੋ।", 'ਤਰੰਗ ਦਾ ਜੋ ਹਿੱਸਾ ਪਹਿਲਾਂ ਪਾਰ ਕਰਦਾ ਹੈ ਉਹ ਪਹਿਲਾਂ ਹੌਲੀ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਸਾਰਾ ਮੋਹਰਾ ਮੁੜ ਜਾਂਦਾ ਹੈ, ਜਿਵੇਂ ਕੋਈ ਗੱਡੀ ਮੁੜ ਜਾਂਦੀ ਹੈ ਜਦੋਂ ਇੱਕ ਪਹੀਆ ਚਿੱਕੜ ਵਿੱਚ ਡਿੱਗਦਾ ਹੈ।', "ਇਹ ਮੋੜ ਹੀ ਅਪਵਰਤਨ ਹੈ: ਹੌਲੀ ਸਮੱਗਰੀ ਵਿੱਚ ਦਾਖਲ ਹੋਣ 'ਤੇ, ਕਿਰਨ ਨਾਰਮਲ ਵੱਲ ਮੁੜਦੀ ਹੈ; ਤੇਜ਼ ਸਮੱਗਰੀ ਵਿੱਚ ਦਾਖਲ ਹੋਣ 'ਤੇ, ਇਸ ਤੋਂ ਦੂਰ।", 'ਸਹੀ ਵਟਾਂਦਰਾ ਸਨੈੱਲ ਦਾ ਨਿਯਮ ਹੈ — ਸੂਚਕਾਂਕ ਗੁਣਾ ਕੋਣ ਦੀ ਜਿਵਾ (ਸਾਈਨ) ਸਤਹ ਦੇ ਦੋਵਾਂ ਪਾਸੇ ਇੱਕੋ ਜਿਹੀ ਹੁੰਦੀ ਹੈ।', "ਇੱਕ ਚੀਜ਼ ਸੀਮਾ 'ਤੇ ਕਦੇ ਨਹੀਂ ਬਦਲਦੀ: ਤਰੰਗ ਦੀ ਬਾਰੰਬਾਰਤਾ, ਜੋ ਇਸ ਦੇ ਸਰੋਤ ਦੁਆਰਾ ਤੈਅ ਹੁੰਦੀ ਹੈ, ਪਾਰ ਕਰਦੇ ਸਮੇਂ ਅਛੂਤੀ ਬਚਦੀ ਹੈ; ਸਿਰਫ਼ ਇਸ ਦੀ ਤਰੰਗ-ਲੰਬਾਈ ਸੁੰਗੜਦੀ ਹੈ, ਹੌਲੀ ਗਤੀ ਨਾਲ ਮੇਲ ਖਾਣ ਲਈ।"], ['ਸੂਚਕਾਂਕ ਦੀ ਪੌੜੀ ਹੌਲੀ-ਹੌਲੀ ਚੜ੍ਹਨ ਯੋਗ ਹੈ, ਕਿਉਂਕਿ ਹਰ ਪੌੜੀ ਇੱਕ ਅਜਿਹੀ ਸਮੱਗਰੀ ਹੈ ਜਿਸ ਦੀ ਕੈਮਰੇ ਨੂੰ ਪਰਵਾਹ ਹੈ।', "ਹਵਾ ਇੱਕ ਦਸ਼ਮਲਵ ਸਿਫ਼ਰ ਸਿਫ਼ਰ 'ਤੇ।", "ਪਾਣੀ ਇੱਕ ਦਸ਼ਮਲਵ ਤਿੰਨ ਤਿੰਨ 'ਤੇ।", "ਕਲਾਸਿਕ ਲੈਂਜ਼ਾਂ ਦਾ ਕ੍ਰਾਊਨ ਸ਼ੀਸ਼ਾ ਲਗਭਗ ਇੱਕ ਦਸ਼ਮਲਵ ਪੰਜ ਦੋ 'ਤੇ।", 'ਸਿੱਕੇ ਨਾਲ ਭਰਿਆ ਫਲਿੰਟ ਸ਼ੀਸ਼ਾ, ਇੱਕ ਦਸ਼ਮਲਵ ਛੇ ਦੋ ਦੇ ਨੇੜੇ।', "ਅਤੇ ਹੀਰਾ ਦੋ ਦਸ਼ਮਲਵ ਚਾਰ ਦੋ 'ਤੇ, ਆਮ ਪਾਰਦਰਸ਼ੀ ਸਮੱਗਰੀਆਂ ਵਿੱਚ ਸਭ ਤੋਂ ਉੱਚਾ।", "ਹਰ ਸੀਮਾ 'ਤੇ ਮੋੜ ਪੌੜੀਆਂ ਵਿਚਕਾਰਲੇ ਫ਼ਾਸਲੇ ਦੁਆਰਾ ਤੈਅ ਹੁੰਦਾ ਹੈ: ਜਿੰਨਾ ਵੱਡਾ ਕਦਮ, ਉੱਨਾ ਔਖਾ ਮੋੜ।", 'ਤੁਸੀਂ ਇਸ ਨਿਯਮ ਨੂੰ ਇਸ ਦਾ ਨਾਂ ਜਾਣੇ ਬਿਨਾਂ ਵੇਖਿਆ ਹੈ ਹਰ ਵਾਰ ਜਦੋਂ ਤੁਸੀਂ ਪਾਣੀ ਵਿੱਚ ਵੇਖਿਆ ਹੈ।', 'ਤਲਾਅ ਦਾ ਤਲ ਹਮੇਸ਼ਾ ਉਸ ਤੋਂ ਡੂੰਘਾ ਹੁੰਦਾ ਹੈ ਜਿੰਨਾ ਇਹ ਦਿਸਦਾ ਹੈ।', 'ਤਲ ਤੋਂ ਨਿਕਲਣ ਵਾਲੀਆਂ ਕਿਰਨਾਂ ਹਵਾ ਵਿੱਚ ਨਿਕਲਦਿਆਂ ਨਾਰਮਲ ਤੋਂ ਦੂਰ ਮੁੜਦੀਆਂ ਹਨ, ਅਤੇ ਤੁਹਾਡੀ ਅੱਖ — ਜੋ ਮੰਨਦੀ ਹੈ ਕਿ ਰੋਸ਼ਨੀ ਸਿੱਧੀ ਚੱਲਦੀ ਹੈ — ਤਲ ਨੂੰ ਬਿਨਾਂ ਮੁੜੀ ਲਕੀਰ ਦੇ ਨਾਲ ਪੜ੍ਹਦੀ ਹੈ, ਉੱਚਾ ਚੁੱਕਿਆ ਹੋਇਆ।', 'ਸਿੱਧਾ ਉੱਪਰੋਂ ਵੇਖਿਆਂ, ਪ੍ਰਤੱਖ ਡੂੰਘਾਈ ਅਸਲ ਡੂੰਘਾਈ ਨੂੰ ਸੂਚਕਾਂਕ ਨਾਲ ਭਾਗ ਕੀਤੀ ਹੁੰਦੀ ਹੈ: ਦੋ ਮੀਟਰ ਡੂੰਘਾ ਤਲਾਅ ਆਪਣੇ ਆਪ ਨੂੰ ਲਗਭਗ ਡੇਢ ਮੀਟਰ ਵਜੋਂ ਪੇਸ਼ ਕਰਦਾ ਹੈ।', 'ਅਪਵਰਤਨ ਨਜ਼ਰ ਦੀ ਕੋਈ ਸੂਖਮ ਸੋਧ ਨਹੀਂ ਹੈ।', 'ਇਹ ਇੱਕ ਵਿਵਸਥਿਤ ਝੂਠ ਹੈ ਜਿਸ ਦੇ ਅੰਦਰ ਹਰ ਅੱਖ, ਅਤੇ ਹਰ ਲੈਂਜ਼, ਬਣਿਆ ਹੁੰਦਾ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"refraction.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "refraction.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Bend, and the Speed That Causes It', 2: 'A Ladder of Indices, and a Pool That Lies'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Refraction? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 20, 2026) — native-speaker review recommended before publishing.",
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
