"""Subtitles for the CIELAB episode — What is the Natural Color System? (Ep125)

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

Outputs: subtitles/natural-color-system.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/natural-color-system.en.studio.srt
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





FR = [["Le système Munsell, la dernière fois, ordonne la couleur avec des échantillons de peinture mesurés, appariés à l'œil.", 'Le Natural Color System, venu de Suède, se passe des échantillons : il décrit une couleur par son apparence.', "Il repose sur l'idée du physiologiste Ewald Hering, des années 1870 : la vision part de six couleurs élémentaires.", 'Blanc, noir, jaune, rouge, vert et bleu — W, S, Y, R, G et B dans les lettres du système, où S signifie svart, noir en suédois.', 'Les six forment trois paires opposées : blanc contre noir, vert contre rouge, et jaune contre bleu.', "Opposé veut dire exclusif : aucune couleur n'appartient aux deux membres d'une paire à la fois — rien n'a l'air rougeâtre-vert, ni bleuâtre-jaune.", 'Chaque couleur se décrit par ressemblance : combien de chaque couleur élémentaire on voit en elle.'], ['Cette description devient un code court : NCS S 2030-Y90R.', "Le premier S marque la deuxième édition — l'atlas standard de 1 950 couleurs.", 'Les deux premiers chiffres sont la noirceur : vingt, sur une échelle de zéro à cent — à quel point la couleur ressemble au noir.', 'Les deux suivants sont la chromaticité : trente — quelle part de la couleur pleine, la plus forte de cette teinte, elle contient.', 'Ce qui reste est la blancheur : cent moins vingt moins trente laisse cinquante — moitié blanc, par ressemblance.', 'Après le tiret, la teinte : Y90R se situe entre jaune et rouge, quatre-vingt-dix pour cent vers le rouge, dix vers le jaune.', 'Relu, le code est un petit portrait : un rouge orangé clair et atténué, moitié blanc et un cinquième noir.'], ['Le système a aussi une forme : un double cône.', 'Le blanc pointe en haut, le noir en bas, et les teintes tournent autour du large milieu, à pleine force.', 'Autour de ce cercle, les quatre couleurs élémentaires chromatiques se tiennent aux quarts : jaune, rouge, bleu et vert.', 'Entre voisins, les teintes se mélangent en pourcentage, comme la notation les partage : Y90R se trouve aux neuf dixièmes du jaune vers le rouge.', 'Coupez le cône à une seule teinte, et la tranche est un triangle : blanc à un coin, noir à un autre, la couleur pleine au troisième.', 'Chaque couleur de cette teinte vit dans ce triangle, placée par sa noirceur et sa chromaticité — la couleur 2030 y est un point.', "Deux nombres placent le point ; la place de la tranche sur le cercle nomme la teinte — trois coordonnées, toutes lues à l'œil."], ['Le système a été développé en Suède à partir de 1964, par Anders Hård, Lars Sivik et Gunnar Tonnquist.', 'Il est devenu la norme nationale suédoise, SS 19102, et en 1997 Hård a reçu le prix Judd.', "Son terrain de prédilection est l'architecture et la peinture : dans toute la Scandinavie, murs et intérieurs sont spécifiés en notation NCS.", "Aucun instrument n'est nécessaire : décrivez la couleur que vous voyez, et l'échantillon d'atlas correspondant porte la même notation.", 'Le contraste avec Munsell est net : Munsell dispose des échantillons mesurés, tandis que NCS décrit la ressemblance elle-même.', 'Le drapeau de la Suède y est spécifié : le jaune est 0580-Y10R, le bleu 4055-R95B.', "Ensuite, l'atlas passe de la description des couleurs à l'œil aux espaces construits pour les signaux, en commençant par ICtCp."]]


ES = [['El sistema Munsell, la vez pasada, ordena el color con muestras de pintura medidas, comparadas a ojo.', 'El Natural Color System, de Suecia, prescinde de las muestras: describe un color por cómo se ve.', 'Se apoya en la idea del fisiólogo Ewald Hering, de la década de 1870: la visión parte de seis colores elementales.', 'Blanco, negro, amarillo, rojo, verde y azul — W, S, Y, R, G y B en las letras del sistema, donde S significa svart, negro en sueco.', 'Los seis forman tres pares oponentes: blanco contra negro, verde contra rojo y amarillo contra azul.', 'Oponente significa excluyente: ningún color es miembro de ambos lados de un par a la vez — nada se ve rojizo-verdoso, ni azulado-amarillento.', 'Todo color se describe por semejanza: cuánto de cada color elemental ves en él.'], ['Esa descripción se vuelve un código corto: NCS S 2030-Y90R.', 'La primera S marca la segunda edición: el conjunto estándar del atlas, de 1950 colores.', 'Los dos primeros dígitos son la negrura: veinte, en una escala de cero a cien — cuánto se parece el color al negro.', 'Los dos siguientes son la cromaticidad: treinta — cuánta parte del color pleno, el más fuerte de ese tono, contiene.', 'Lo que queda es la blancura: cien menos veinte menos treinta deja cincuenta — mitad blanco, por semejanza.', 'Después del guion, el tono: Y90R se sitúa entre amarillo y rojo, noventa por ciento hacia el rojo, diez hacia el amarillo.', 'Leído de vuelta, el código es un pequeño retrato: un rojo anaranjado claro y apagado, mitad blanco y un quinto negro.'], ['El sistema también tiene una forma: un doble cono.', 'El blanco apunta arriba, el negro abajo, y los tonos rodean el centro ancho a plena fuerza.', 'Alrededor de ese círculo, los cuatro colores elementales cromáticos están en los cuartos: amarillo, rojo, azul y verde.', 'Entre vecinos, los tonos se mezclan por porcentaje, como los divide la notación: Y90R está a nueve décimos del amarillo hacia el rojo.', 'Corta el cono en un solo tono y la rebanada es un triángulo: blanco en una esquina, negro en otra, el color pleno en la tercera.', 'Todo color de ese tono vive en ese triángulo, ubicado por su negrura y su cromaticidad — el color 2030 es un punto en él.', 'Dos números ubican el punto; el lugar de la rebanada en el círculo nombra el tono — tres coordenadas, todas leídas a ojo.'], ['El sistema fue desarrollado en Suecia desde 1964, por Anders Hård, Lars Sivik y Gunnar Tonnquist.', 'Se convirtió en la norma nacional sueca, SS 19102, y en 1997 Hård recibió el Premio Judd.', 'Su terreno propio es la arquitectura y la pintura: en toda Escandinavia, paredes e interiores se especifican con notación NCS.', 'No hace falta ningún instrumento: describe el color que ves, y la muestra del atlas correspondiente lleva la misma notación.', 'El contraste con Munsell es marcado: Munsell ordena muestras medidas, mientras que NCS describe la semejanza misma.', 'La bandera de Suecia está especificada en él: el amarillo es 0580-Y10R, el azul 4055-R95B.', 'A continuación, el atlas pasa de describir colores a ojo a espacios construidos para señales, empezando por ICtCp.']]


IT = [['Il sistema Munsell, la volta scorsa, ordina il colore con campioni di vernice misurati, confrontati a occhio.', 'Il Natural Color System, dalla Svezia, fa a meno dei campioni: descrive un colore da come appare.', "Poggia sull'idea del fisiologo Ewald Hering, degli anni Settanta dell'Ottocento: la visione parte da sei colori elementari.", 'Bianco, nero, giallo, rosso, verde e blu — W, S, Y, R, G e B nelle lettere del sistema, dove S sta per svart, nero in svedese.', 'I sei formano tre coppie opponenti: bianco contro nero, verde contro rosso e giallo contro blu.', 'Opponente significa esclusivo: nessun colore appartiene a entrambi i membri di una coppia — nulla appare rossastro-verde, né bluastro-giallo.', 'Ogni colore è descritto per somiglianza: quanto di ciascun colore elementare vedi in esso.'], ['Quella descrizione diventa un codice breve: NCS S 2030-Y90R.', "La prima S indica la seconda edizione — l'insieme standard dell'atlante, di 1950 colori.", 'Le prime due cifre sono la nerezza: venti, su una scala da zero a cento — quanto il colore somiglia al nero.', 'Le due successive sono la cromaticità: trenta — quanta parte del colore pieno, il più forte di quella tonalità, contiene.', 'Ciò che resta è la bianchezza: cento meno venti meno trenta lascia cinquanta — metà bianco, per somiglianza.', 'Dopo il trattino, la tonalità: Y90R si trova tra giallo e rosso, novanta per cento verso il rosso, dieci verso il giallo.', 'Riletto, il codice è un piccolo ritratto: un rosso aranciato chiaro e smorzato, metà bianco e un quinto nero.'], ['Il sistema ha anche una forma: un doppio cono.', "Il bianco punta in alto, il nero in basso, e le tonalità girano intorno all'ampio centro a piena forza.", 'Intorno a quel cerchio, i quattro colori elementari cromatici stanno ai quarti: giallo, rosso, blu e verde.', 'Tra vicini, le tonalità si mescolano in percentuale, come le divide la notazione: Y90R si trova a nove decimi dal giallo verso il rosso.', 'Taglia il cono a una sola tonalità e la fetta è un triangolo: bianco a un angolo, nero a un altro, il colore pieno al terzo.', 'Ogni colore di quella tonalità vive in quel triangolo, posizionato da nerezza e cromaticità — il colore 2030 ne è un punto.', 'Due numeri posizionano il punto; il posto della fetta sul cerchio nomina la tonalità — tre coordinate, tutte lette a occhio.'], ['Il sistema fu sviluppato in Svezia dal 1964, da Anders Hård, Lars Sivik e Gunnar Tonnquist.', 'Divenne la norma nazionale svedese, SS 19102, e nel 1997 Hård ricevette il Premio Judd.', "Il suo terreno di casa è l'architettura e la vernice: in tutta la Scandinavia, pareti e interni sono specificati in notazione NCS.", "Non serve alcuno strumento: descrivi il colore che vedi, e il campione d'atlante corrispondente porta la stessa notazione.", 'Il contrasto con Munsell è netto: Munsell dispone campioni misurati, mentre NCS descrive la somiglianza stessa.', 'La bandiera della Svezia è specificata in esso: il giallo è 0580-Y10R, il blu 4055-R95B.', "Poi l'atlante passa dal descrivere i colori a occhio agli spazi costruiti per i segnali, a partire da ICtCp."]]


PT_BR = [['O sistema Munsell, da última vez, ordena a cor com amostras de tinta medidas, comparadas a olho.', 'O Natural Color System, da Suécia, dispensa as amostras: descreve uma cor pela sua aparência.', 'Ele se apoia na ideia do fisiologista Ewald Hering, da década de 1870: a visão parte de seis cores elementares.', 'Branco, preto, amarelo, vermelho, verde e azul — W, S, Y, R, G e B nas letras do sistema, onde S significa svart, preto em sueco.', 'As seis formam três pares oponentes: branco contra preto, verde contra vermelho e amarelo contra azul.', 'Oponente significa exclusivo: nenhuma cor é jamais membro dos dois lados de um par ao mesmo tempo — nada parece avermelhado-esverdeado, nem azulado-amarelado.', 'Toda cor é descrita por semelhança: quanto de cada cor elementar você vê nela.'], ['Essa descrição vira um código curto: NCS S 2030-Y90R.', 'O primeiro S marca a segunda edição — o conjunto padrão do atlas, de 1.950 cores.', 'Os dois primeiros dígitos são o pretume: vinte, numa escala de zero a cem — o quanto a cor se parece com o preto.', 'Os dois seguintes são a cromaticidade: trinta — quanto da cor plena, a mais forte daquele matiz, ela contém.', 'O que sobra é a brancura: cem menos vinte menos trinta deixa cinquenta — metade branco, por semelhança.', 'Depois do traço, o matiz: Y90R fica entre amarelo e vermelho, noventa por cento para o vermelho, dez para o amarelo.', 'Relido, o código é um pequeno retrato: um vermelho alaranjado claro e suave, metade branco e um quinto preto.'], ['O sistema também tem uma forma: um cone duplo.', 'O branco aponta para cima, o preto para baixo, e os matizes circulam pelo meio largo com força total.', 'Ao redor desse círculo, as quatro cores elementares cromáticas ficam nos quartos: amarelo, vermelho, azul e verde.', 'Entre vizinhos, os matizes se misturam em porcentagem, como a notação os divide: Y90R fica a nove décimos do amarelo para o vermelho.', 'Corte o cone em um único matiz e a fatia é um triângulo: branco num canto, preto em outro, a cor plena no terceiro.', 'Toda cor daquele matiz vive nesse triângulo, posicionada pelo pretume e pela cromaticidade — a cor 2030 é um ponto nele.', 'Dois números posicionam o ponto; o lugar da fatia no círculo nomeia o matiz — três coordenadas, todas lidas a olho.'], ['O sistema foi desenvolvido na Suécia a partir de 1964, por Anders Hård, Lars Sivik e Gunnar Tonnquist.', 'Ele se tornou o padrão nacional sueco, SS 19102, e em 1997 Hård recebeu o Prêmio Judd.', 'Seu terreno é a arquitetura e a tinta: em toda a Escandinávia, paredes e interiores são especificados em notação NCS.', 'Nenhum instrumento é necessário: descreva a cor que você vê, e a amostra do atlas correspondente traz a mesma notação.', 'O contraste com Munsell é nítido: Munsell organiza amostras medidas, enquanto o NCS descreve a própria semelhança.', 'A bandeira da Suécia é especificada nele: o amarelo é 0580-Y10R, o azul é 4055-R95B.', 'Em seguida, o atlas passa de descrever cores a olho para espaços construídos para sinais, começando pelo ICtCp.']]


PT_PT = [['O sistema Munsell, da última vez, ordena a cor com amostras de tinta medidas, comparadas a olho.', 'O Natural Color System, da Suécia, dispensa as amostras: descreve uma cor pelo seu aspeto.', 'Apoia-se na ideia do fisiologista Ewald Hering, da década de 1870: a visão parte de seis cores elementares.', 'Branco, preto, amarelo, vermelho, verde e azul — W, S, Y, R, G e B nas letras do sistema, onde S significa svart, preto em sueco.', 'As seis formam três pares oponentes: branco contra preto, verde contra vermelho e amarelo contra azul.', 'Oponente significa exclusivo: nenhuma cor pertence aos dois membros de um par ao mesmo tempo — nada parece avermelhado-esverdeado, nem azulado-amarelado.', 'Toda a cor é descrita por semelhança: quanto de cada cor elementar se vê nela.'], ['Essa descrição torna-se um código curto: NCS S 2030-Y90R.', 'O primeiro S marca a segunda edição — o conjunto padrão do atlas, de 1950 cores.', 'Os dois primeiros dígitos são a negritude: vinte, numa escala de zero a cem — o quanto a cor se assemelha ao preto.', 'Os dois seguintes são a cromaticidade: trinta — quanto da cor plena, a mais forte daquele matiz, ela contém.', 'O que resta é a brancura: cem menos vinte menos trinta deixa cinquenta — metade branco, por semelhança.', 'Depois do traço, o matiz: Y90R situa-se entre o amarelo e o vermelho, noventa por cento para o vermelho, dez para o amarelo.', 'Relido, o código é um pequeno retrato: um vermelho alaranjado claro e suave, metade branco e um quinto preto.'], ['O sistema também tem uma forma: um cone duplo.', 'O branco aponta para cima, o preto para baixo, e os matizes circulam pelo meio largo com força total.', 'Ao redor desse círculo, as quatro cores elementares cromáticas ficam nos quartos: amarelo, vermelho, azul e verde.', 'Entre vizinhos, os matizes misturam-se em percentagem, como a notação os divide: Y90R fica a nove décimos do amarelo para o vermelho.', 'Corte-se o cone por um único matiz e a fatia é um triângulo: branco num canto, preto noutro, a cor plena no terceiro.', 'Toda a cor daquele matiz vive nesse triângulo, posicionada pela negritude e pela cromaticidade — a cor 2030 é um ponto nele.', 'Dois números posicionam o ponto; o lugar da fatia no círculo nomeia o matiz — três coordenadas, todas lidas a olho.'], ['O sistema foi desenvolvido na Suécia a partir de 1964, por Anders Hård, Lars Sivik e Gunnar Tonnquist.', 'Tornou-se a norma nacional sueca, SS 19102, e em 1997 Hård recebeu o Prémio Judd.', 'O seu terreno é a arquitetura e a tinta: em toda a Escandinávia, paredes e interiores são especificados em notação NCS.', 'Não é necessário nenhum instrumento: descreva a cor que vê, e a amostra do atlas correspondente traz a mesma notação.', 'O contraste com Munsell é nítido: Munsell organiza amostras medidas, ao passo que o NCS descreve a própria semelhança.', 'A bandeira da Suécia está nele especificada: o amarelo é 0580-Y10R, o azul é 4055-R95B.', 'De seguida, o atlas passa de descrever cores a olho para espaços construídos para sinais, a começar pelo ICtCp.']]


ZH = [['上一次的孟塞尔系统,用测量的油漆色片来排列颜色,靠眼睛比对。', '来自瑞典的自然色彩系统不用色片:它按颜色看起来的样子来描述颜色。', '它建立在生理学家埃瓦尔德·赫林1870年代的想法上:视觉从六种基本色开始。', '白、黑、黄、红、绿、蓝——在系统的字母里是W、S、Y、R、G、B,其中S代表svart,瑞典语的黑。', '这六种颜色构成三组对立色对:白对黑,绿对红,黄对蓝。', '对立意味着排斥:没有颜色能同时是一组色对的两个成员——没有什么看起来又红又绿,也没有什么又蓝又黄。', '每种颜色都按相似度来描述:你在它里面看到每种基本色的多少。'], ['这种描述变成一个短代码:NCS S 2030-Y90R。', '第一个S标记第二版——标准图册集,共1950种颜色。', '前两位数字是黑度:二十,在零到一百的尺度上——颜色与黑色的相似程度。', '后两位是彩度:三十——它含有该色调最强、最饱满颜色的多少。', '剩下的就是白度:一百减二十减三十,余下五十——按相似度,一半是白。', '连字符之后是色调:Y90R位于黄与红之间,九成偏红,一成偏黄。', '读回来,这个代码是一幅小肖像:一种浅淡柔和的橙红色,一半白,五分之一黑。'], ['这个系统还有一个形状:一个双锥体。', '白在顶部尖端,黑在底部尖端,色调以全强度绕着宽阔的中部成圈。', '在这个圆圈上,四种彩色基本色站在四个四分点:黄、红、蓝、绿。', '相邻色调之间按百分比混合,正如标记所划分的:Y90R位于从黄到红的十分之九处。', '在单一色调处切开锥体,切面是一个三角形:一角是白,一角是黑,第三角是饱满色。', '该色调的每种颜色都住在这个三角形里,由黑度和彩度定位——2030色就是其中的一个点。', '两个数字定位这个点;切面在圆圈上的位置命名色调——三个坐标,全部用眼睛读出。'], ['该系统自1964年起在瑞典开发,作者是安德斯·霍尔德、拉尔斯·西维克和贡纳尔·通奎斯特。', '它成为瑞典国家标准SS 19102,1997年霍尔德因此获得贾德奖。', '它的主场是建筑与油漆:在整个斯堪的纳维亚,墙壁和室内都用NCS标记来指定。', '不需要任何仪器:描述你看到的颜色,图册中对应的样本就带有同样的标记。', '与孟塞尔的对比很鲜明:孟塞尔排列测量的色片,而NCS描述的是相似度本身。', '连瑞典国旗也用它来指定:黄色是0580-Y10R,蓝色是4055-R95B。', '接下来,本图册从用眼睛描述颜色,转向为信号构建的空间,从ICtCp开始。']]


PA = [['ਮੁਨਸੇਲ ਪ੍ਰਣਾਲੀ, ਪਿਛਲੀ ਵਾਰ, ਰੰਗ ਨੂੰ ਮਾਪੇ ਹੋਏ ਪੇਂਟ ਨਮੂਨਿਆਂ ਨਾਲ ਕ੍ਰਮਬੱਧ ਕਰਦੀ ਹੈ, ਅੱਖ ਨਾਲ ਮਿਲਾਏ ਹੋਏ।', 'ਸਵੀਡਨ ਤੋਂ ਕੁਦਰਤੀ ਰੰਗ ਪ੍ਰਣਾਲੀ ਨਮੂਨਿਆਂ ਤੋਂ ਬਿਨਾਂ ਚੱਲਦੀ ਹੈ: ਇਹ ਰੰਗ ਨੂੰ ਉਸ ਦੇ ਦਿੱਖਣ ਅਨੁਸਾਰ ਵਰਣਨ ਕਰਦੀ ਹੈ।', "ਇਹ ਸਰੀਰ-ਵਿਗਿਆਨੀ ਏਵਾਲਡ ਹੇਰਿੰਗ ਦੇ 1870ਵਿਆਂ ਦੇ ਵਿਚਾਰ 'ਤੇ ਟਿਕੀ ਹੈ: ਦ੍ਰਿਸ਼ਟੀ ਛੇ ਮੁੱਢਲੇ ਰੰਗਾਂ ਤੋਂ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ।", 'ਸਫ਼ੈਦ, ਕਾਲਾ, ਪੀਲਾ, ਲਾਲ, ਹਰਾ ਅਤੇ ਨੀਲਾ — ਪ੍ਰਣਾਲੀ ਦੇ ਅੱਖਰਾਂ ਵਿੱਚ W, S, Y, R, G ਅਤੇ B, ਜਿੱਥੇ S ਦਾ ਮਤਲਬ ਹੈ svart, ਸਵੀਡਿਸ਼ ਵਿੱਚ ਕਾਲਾ।', 'ਛੇਵੇਂ ਤਿੰਨ ਵਿਰੋਧੀ ਜੋੜੇ ਬਣਾਉਂਦੇ ਹਨ: ਸਫ਼ੈਦ ਵਿਰੁੱਧ ਕਾਲਾ, ਹਰਾ ਵਿਰੁੱਧ ਲਾਲ, ਅਤੇ ਪੀਲਾ ਵਿਰੁੱਧ ਨੀਲਾ।', 'ਵਿਰੋਧੀ ਦਾ ਮਤਲਬ ਹੈ ਵੱਖਰਾ: ਕੋਈ ਰੰਗ ਇੱਕੋ ਵੇਲੇ ਜੋੜੇ ਦੇ ਦੋਵੇਂ ਮੈਂਬਰ ਨਹੀਂ ਹੋ ਸਕਦਾ — ਕੁਝ ਵੀ ਲਾਲ-ਹਰਾ ਨਹੀਂ ਦਿਖਦਾ, ਨਾ ਹੀ ਨੀਲਾ-ਪੀਲਾ।', 'ਹਰ ਰੰਗ ਸਮਾਨਤਾ ਨਾਲ ਵਰਣਨ ਕੀਤਾ ਜਾਂਦਾ ਹੈ: ਤੁਸੀਂ ਉਸ ਵਿੱਚ ਹਰ ਮੁੱਢਲੇ ਰੰਗ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਦੇਖਦੇ ਹੋ।'], ['ਉਹ ਵਰਣਨ ਇੱਕ ਛੋਟਾ ਕੋਡ ਬਣ ਜਾਂਦਾ ਹੈ: NCS S 2030-Y90R।', 'ਪਹਿਲਾ S ਦੂਜੇ ਸੰਸਕਰਣ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ — ਮਿਆਰੀ ਐਟਲਸ ਸੈੱਟ, 1,950 ਰੰਗਾਂ ਦਾ।', "ਪਹਿਲੇ ਦੋ ਅੰਕ ਕਾਲਾਪਣ ਹਨ: ਵੀਹ, ਜ਼ੀਰੋ ਤੋਂ ਸੌ ਦੇ ਪੈਮਾਨੇ 'ਤੇ — ਰੰਗ ਕਾਲੇ ਨਾਲ ਕਿੰਨਾ ਮਿਲਦਾ ਹੈ।", 'ਅਗਲੇ ਦੋ ਰੰਗਤਪਣ ਹਨ: ਤੀਹ — ਉਸ ਰੰਗਤ ਦੇ ਪੂਰੇ, ਸਭ ਤੋਂ ਤਾਕਤਵਰ ਰੰਗ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਇਸ ਵਿੱਚ ਹੈ।', 'ਜੋ ਬਚਦਾ ਹੈ ਉਹ ਸਫ਼ੈਦਪਣ ਹੈ: ਸੌ ਘਟਾਓ ਵੀਹ ਘਟਾਓ ਤੀਹ, ਪੰਜਾਹ ਬਚਦਾ ਹੈ — ਸਮਾਨਤਾ ਨਾਲ, ਅੱਧਾ ਸਫ਼ੈਦ।', 'ਡੈਸ਼ ਤੋਂ ਬਾਅਦ, ਰੰਗਤ: Y90R ਪੀਲੇ ਅਤੇ ਲਾਲ ਦੇ ਵਿਚਕਾਰ ਹੈ, ਨੱਬੇ ਪ੍ਰਤੀਸ਼ਤ ਲਾਲ ਵੱਲ, ਦਸ ਪੀਲੇ ਵੱਲ।', 'ਵਾਪਸ ਪੜ੍ਹਿਆ, ਕੋਡ ਇੱਕ ਛੋਟੀ ਤਸਵੀਰ ਹੈ: ਇੱਕ ਹਲਕਾ, ਮੱਧਮ ਸੰਤਰੀ-ਲਾਲ, ਅੱਧਾ ਸਫ਼ੈਦ ਅਤੇ ਪੰਜਵਾਂ ਹਿੱਸਾ ਕਾਲਾ।'], ['ਪ੍ਰਣਾਲੀ ਦੀ ਇੱਕ ਸ਼ਕਲ ਵੀ ਹੈ: ਇੱਕ ਦੋਹਰਾ ਸ਼ੰਕੂ।', "ਸਫ਼ੈਦ ਉੱਪਰਲੇ ਸਿਰੇ 'ਤੇ, ਕਾਲਾ ਹੇਠਲੇ ਸਿਰੇ 'ਤੇ, ਅਤੇ ਰੰਗਤਾਂ ਪੂਰੀ ਤਾਕਤ ਨਾਲ ਚੌੜੇ ਵਿਚਕਾਰਲੇ ਹਿੱਸੇ ਦੁਆਲੇ ਘੁੰਮਦੀਆਂ ਹਨ।", "ਉਸ ਘੇਰੇ ਦੁਆਲੇ, ਚਾਰ ਰੰਗਦਾਰ ਮੁੱਢਲੇ ਰੰਗ ਚੌਥਾਈਆਂ 'ਤੇ ਖੜ੍ਹੇ ਹਨ: ਪੀਲਾ, ਲਾਲ, ਨੀਲਾ ਅਤੇ ਹਰਾ।", "ਗੁਆਂਢੀਆਂ ਵਿਚਕਾਰ, ਰੰਗਤਾਂ ਪ੍ਰਤੀਸ਼ਤ ਨਾਲ ਮਿਲਦੀਆਂ ਹਨ, ਜਿਵੇਂ ਨੋਟੇਸ਼ਨ ਉਨ੍ਹਾਂ ਨੂੰ ਵੰਡਦੀ ਹੈ: Y90R ਪੀਲੇ ਤੋਂ ਲਾਲ ਵੱਲ ਦਸਾਂ ਵਿੱਚੋਂ ਨੌਂ ਹਿੱਸੇ 'ਤੇ ਹੈ।", "ਸ਼ੰਕੂ ਨੂੰ ਇੱਕੋ ਰੰਗਤ 'ਤੇ ਕੱਟੋ, ਅਤੇ ਟੁਕੜਾ ਇੱਕ ਤਿਕੋਣ ਹੈ: ਇੱਕ ਕੋਨੇ 'ਤੇ ਸਫ਼ੈਦ, ਦੂਜੇ 'ਤੇ ਕਾਲਾ, ਤੀਜੇ 'ਤੇ ਪੂਰਾ ਰੰਗ।", 'ਉਸ ਰੰਗਤ ਦਾ ਹਰ ਰੰਗ ਉਸ ਤਿਕੋਣ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ, ਕਾਲੇਪਣ ਅਤੇ ਰੰਗਤਪਣ ਨਾਲ ਸਥਿਤ — 2030 ਰੰਗ ਉਸ ਵਿੱਚ ਇੱਕ ਬਿੰਦੂ ਹੈ।', "ਦੋ ਨੰਬਰ ਬਿੰਦੂ ਨੂੰ ਰੱਖਦੇ ਹਨ; ਘੇਰੇ 'ਤੇ ਟੁਕੜੇ ਦੀ ਥਾਂ ਰੰਗਤ ਦਾ ਨਾਮ ਦਿੰਦੀ ਹੈ — ਤਿੰਨ ਨਿਰਦੇਸ਼ ਅੰਕ, ਸਭ ਅੱਖ ਨਾਲ ਪੜ੍ਹੇ ਹੋਏ।"], ['ਪ੍ਰਣਾਲੀ 1964 ਤੋਂ ਸਵੀਡਨ ਵਿੱਚ ਵਿਕਸਿਤ ਕੀਤੀ ਗਈ, ਐਂਡਰਸ ਹਾਰਡ, ਲਾਰਸ ਸਿਵਿਕ ਅਤੇ ਗੁੰਨਾਰ ਟੋਨਕਵਿਸਟ ਦੁਆਰਾ।', 'ਇਹ ਸਵੀਡਨ ਦਾ ਰਾਸ਼ਟਰੀ ਮਿਆਰ ਬਣ ਗਈ, SS 19102, ਅਤੇ 1997 ਵਿੱਚ ਹਾਰਡ ਨੂੰ ਜੱਡ ਪੁਰਸਕਾਰ ਮਿਲਿਆ।', 'ਇਸ ਦਾ ਘਰੇਲੂ ਮੈਦਾਨ ਆਰਕੀਟੈਕਚਰ ਅਤੇ ਪੇਂਟ ਹੈ: ਸਾਰੇ ਸਕੈਂਡੀਨੇਵੀਆ ਵਿੱਚ, ਕੰਧਾਂ ਅਤੇ ਅੰਦਰੂਨੀ ਹਿੱਸੇ NCS ਨੋਟੇਸ਼ਨ ਨਾਲ ਨਿਰਧਾਰਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।', 'ਕਿਸੇ ਯੰਤਰ ਦੀ ਲੋੜ ਨਹੀਂ: ਜੋ ਰੰਗ ਤੁਸੀਂ ਦੇਖਦੇ ਹੋ ਉਸ ਦਾ ਵਰਣਨ ਕਰੋ, ਅਤੇ ਮੇਲ ਖਾਂਦਾ ਐਟਲਸ ਨਮੂਨਾ ਉਹੀ ਨੋਟੇਸ਼ਨ ਰੱਖਦਾ ਹੈ।', 'ਮੁਨਸੇਲ ਨਾਲ ਤੁਲਨਾ ਤਿੱਖੀ ਹੈ: ਮੁਨਸੇਲ ਮਾਪੇ ਨਮੂਨੇ ਕ੍ਰਮਬੱਧ ਕਰਦਾ ਹੈ, ਜਦਕਿ NCS ਸਮਾਨਤਾ ਨੂੰ ਹੀ ਵਰਣਨ ਕਰਦਾ ਹੈ।', 'ਸਵੀਡਨ ਦਾ ਝੰਡਾ ਵੀ ਇਸ ਵਿੱਚ ਨਿਰਧਾਰਤ ਹੈ: ਪੀਲਾ 0580-Y10R ਹੈ, ਨੀਲਾ 4055-R95B।', 'ਅੱਗੇ, ਐਟਲਸ ਅੱਖ ਨਾਲ ਰੰਗ ਵਰਣਨ ਕਰਨ ਤੋਂ ਸਿਗਨਲਾਂ ਲਈ ਬਣੀਆਂ ਥਾਵਾਂ ਵੱਲ ਮੁੜਦਾ ਹੈ, ICtCp ਤੋਂ ਸ਼ੁਰੂ ਕਰਕੇ।']]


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
        with open(os.path.join(SUBS, f"natural-color-system.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "natural-color-system.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Six Elementary Colors', 2: 'Reading a Notation', 3: 'The Double Cone', 4: 'Where It Lives'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is the Natural Color System? ({NAMES[lang]})",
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
