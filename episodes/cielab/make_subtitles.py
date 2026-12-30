"""Subtitles for the CIELAB episode — What is CIELAB? (Ep120)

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

Outputs: subtitles/cielab.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/cielab.en.studio.srt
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





FR = [["XYZ, vu plus tôt dans cette série, compte la lumière comme le fait un compteur — mais un compteur ne peut pas vous dire à quel point deux couleurs ont l'air différentes.", "Deux échantillons de peinture peuvent être à la même distance l'un de l'autre dans XYZ et avoir l'air de jumeaux, ou d'étrangers.", "En 1976, la CIE — la Commission internationale de l'éclairage — a publié sa réponse : un espace reconstruit à partir de XYZ pour que la distance elle-même veuille dire quelque chose.", "Des pas égaux, n'importe où dans l'espace, devaient avoir l'air également différents.", "Cet espace, c'est CIELAB — presque toujours raccourci en Lab.", "Il n'a pas remplacé XYZ.", "Il a courbé XYZ — délibérément — jusqu'à ce que la géométrie corresponde à l'œil."], ['La recette commence par un blanc de référence : le XYZ de la lumière que vous appelez blanche — la lumière du jour D65 pour les écrans, D50 en imprimerie.', 'Divisez chaque valeur par son équivalent dans le blanc, puis faites passer les trois rapports par la même courbure : une racine cubique.', 'La racine cubique écrase les grands rapports et étire les petits, imitant la façon dont la perception de la clarté se comprime elle-même.', 'Près du noir, la racine cubique devient trop raide, alors sous un certain seuil la courbure passe le relais à une droite — les deux morceaux se rejoignent exactement.', 'Des trois rapports courbés viennent les coordonnées.', 'L étoile, la clarté, va de zéro pour le noir à cent pour le blanc de référence.', 'A étoile va du vert à son extrémité négative au rouge à sa positive.', 'B étoile va du bleu au jaune.', "Deux axes d'opposition — aucune couleur n'est jamais rougeâtre-verte, ni bleuâtre-jaune, et les axes de Lab sont construits sur exactement ce fait de la vision."], ['Parce que les axes partagent la même échelle courbée, une différence dans Lab est un seul nombre : la distance en ligne droite entre les deux points — Delta E.', "Une unité de ce nombre a été conçue pour être environ la plus petite différence qu'un œil attentif puisse saisir ; deux ou trois unités, c'est là qu'un client commence à se plaindre.", 'Lab est ainsi devenu la règle de travail des industries de la couleur.', "Une usine de peinture, un atelier textile et une imprimerie peuvent tous débattre d'un lot dans les mêmes nombres, mesurés sur instruments, sans s'expédier des échantillons autour du monde.", "La gestion des couleurs passe aussi par lui : Lab est l'espace de connexion de profils au centre du système ICC — le terrain neutre par lequel chaque profil traduit."], ['La règle se courbe, pourtant.', "L'uniformité de Lab est approximative, et elle échoue de la façon la plus visible dans les bleus : en 1995, Hung et Berns ont mesuré des lignes de teinte perçue constante à l'intérieur de Lab et les ont vues se courber — maintenez l'angle de teinte fixe dans la région bleue et la couleur que vous voyez dérive vers le violet à mesure qu'elle devient plus saturée.", "Les nombres ne veulent aussi rien dire sans leur blanc : le même échantillon donne des valeurs Lab différentes sous D65 et D50, alors une valeur Lab citée seule n'est que la moitié d'une spécification.", "Les correctifs sont venus sous forme de meilleures formules de différence — CIEDE2000 évalue les différences à l'intérieur de Lab tout en pardonnant ses pires courbures.", 'Et la CIE a publié un frère la même année, pour les couleurs faites de lumière plutôt que de peinture.', 'Ce frère est le prochain.']]


ES = [['XYZ, de antes en esta serie, cuenta la luz como lo hace un medidor, pero un medidor no puede decirte qué tan diferentes se ven dos colores.', 'Dos muestras de pintura pueden estar a la misma distancia entre sí en XYZ y parecer gemelas, o extrañas.', 'En 1976, la CIE —la Comisión Internacional de Iluminación— publicó su respuesta: un espacio reconstruido desde XYZ para que la distancia misma significara algo.', 'Los pasos iguales, en cualquier parte del espacio, debían verse igualmente diferentes.', 'Ese espacio es CIELAB, casi siempre abreviado como Lab.', 'No reemplazó a XYZ.', 'Dobló a XYZ —deliberadamente— hasta que la geometría coincidió con el ojo.'], ['La receta empieza con un blanco de referencia: el XYZ de la luz que llamas blanca —luz diurna D65 para pantallas, D50 en impresión.', 'Divide cada valor por su contraparte en el blanco, y luego pasa las tres razones por la misma curva: una raíz cúbica.', 'La raíz cúbica comprime las razones grandes y estira las pequeñas, imitando cómo la propia percepción de la luminosidad se comprime.', 'Cerca del negro, la raíz cúbica se vuelve demasiado empinada, así que por debajo de un umbral la curva cede el paso a una línea recta: las dos piezas se encuentran exactamente.', 'De las tres razones curvadas vienen las coordenadas.', 'L estrella, la luminosidad, va de cero para el negro a cien para el blanco de referencia.', 'A estrella va del verde en su extremo negativo al rojo en el positivo.', 'B estrella va del azul al amarillo.', 'Dos ejes oponentes: ningún color es jamás rojizo-verdoso ni azulado-amarillento, y los ejes de Lab están construidos sobre exactamente ese hecho de la visión.'], ['Como los ejes comparten una misma escala curvada, una diferencia en Lab es un solo número: la distancia en línea recta entre los dos puntos —Delta E.', 'Una unidad suya fue diseñada para ser aproximadamente la diferencia más pequeña que un ojo atento puede captar; dos o tres unidades es donde un cliente empieza a quejarse.', 'Así, Lab se convirtió en la regla de trabajo de las industrias del color.', 'Una planta de pintura, un taller textil y una imprenta pueden discutir sobre un lote en los mismos números, medidos con instrumentos, sin enviarse muestras por todo el mundo.', 'La gestión del color también pasa por él: Lab es el espacio de conexión de perfiles en el centro del sistema ICC —el terreno neutral por el que traduce cada perfil.'], ['Sin embargo, la regla se dobla.', 'La uniformidad de Lab es aproximada, y falla de la manera más visible en los azules: en 1995, Hung y Berns midieron líneas de tono percibido constante dentro de Lab y las vieron curvarse: mantén fijo el ángulo de tono en la región azul y el color que ves deriva hacia el púrpura a medida que se satura más.', 'Los números tampoco significan nada sin su blanco: la misma muestra calcula valores Lab diferentes bajo D65 y D50, así que un valor Lab citado solo es la mitad de una especificación.', 'Los parches llegaron como mejores fórmulas de diferencia: CIEDE2000 puntúa las diferencias dentro de Lab perdonando sus peores curvas.', 'Y la CIE publicó un hermano el mismo año, para colores hechos de luz en vez de pintura.', 'Ese hermano es el siguiente.']]


IT = [['XYZ, visto in precedenza in questa serie, conta la luce come fa un misuratore — ma un misuratore non può dirti quanto due colori appaiano diversi.', "Due campioni di vernice possono trovarsi alla stessa distanza l'uno dall'altro in XYZ e sembrare gemelli, o estranei.", "Nel 1976 la CIE — la Commissione Internazionale per l'Illuminazione — pubblicò la sua risposta: uno spazio ricostruito da XYZ in modo che la distanza stessa significasse qualcosa.", 'Passi uguali, ovunque nello spazio, dovevano apparire ugualmente diversi.', 'Quello spazio è CIELAB — quasi sempre abbreviato in Lab.', 'Non ha sostituito XYZ.', "Ha piegato XYZ — deliberatamente — finché la geometria non ha coinciso con l'occhio."], ["La ricetta inizia con un bianco di riferimento: l'XYZ della luce che chiami bianca — luce diurna D65 per gli schermi, D50 in stampa.", 'Dividi ogni valore per la sua controparte nel bianco, poi fai passare tutti e tre i rapporti attraverso la stessa piega: una radice cubica.', 'La radice cubica schiaccia i rapporti grandi e allunga quelli piccoli, imitando il modo in cui la percezione della luminosità stessa si comprime.', 'Vicino al nero la radice cubica diventa troppo ripida, così sotto una soglia la piega passa il testimone a una linea retta — i due pezzi si incontrano esattamente.', 'Dai tre rapporti piegati arrivano le coordinate.', 'L stella, la luminosità, va da zero per il nero a cento per il bianco di riferimento.', 'A stella va dal verde alla sua estremità negativa al rosso alla positiva.', 'B stella va dal blu al giallo.', 'Due assi opponenti — nessun colore è mai rossastro-verde, o bluastro-giallo, e gli assi di Lab sono costruiti esattamente su questo fatto della visione.'], ["Poiché gli assi condividono un'unica scala piegata, una differenza in Lab è un solo numero: la distanza in linea retta tra i due punti — Delta E.", "Un'unità di esso fu progettata per essere circa la più piccola differenza che un occhio attento possa cogliere; due o tre unità è dove un cliente inizia a lamentarsi.", 'Così Lab è diventato il righello di lavoro delle industrie del colore.', "Una fabbrica di vernici, un'azienda tessile e una tipografia possono discutere di un lotto negli stessi numeri, misurati con strumenti, senza spedirsi campioni in giro per il mondo.", 'Anche la gestione del colore passa di lì: Lab è lo spazio di connessione dei profili al centro del sistema ICC — il terreno neutrale attraverso cui ogni profilo traduce.'], ['Il righello, però, si piega.', "L'uniformità di Lab è approssimativa, e fallisce nel modo più visibile nei blu: nel 1995, Hung e Berns misurarono linee di tonalità percepita costante dentro Lab e le videro curvare — tieni fisso l'angolo di tonalità nella regione blu e il colore che vedi deriva verso il viola man mano che diventa più saturo.", 'I numeri non significano nulla nemmeno senza il loro bianco: lo stesso campione calcola valori Lab diversi sotto D65 e D50, quindi un valore Lab citato da solo è solo metà di una specifica.', 'Le toppe sono arrivate come formule di differenza migliori — CIEDE2000 assegna un punteggio alle differenze dentro Lab perdonandone le pieghe peggiori.', 'E la CIE pubblicò un fratello lo stesso anno, per colori fatti di luce invece che di vernice.', 'Quel fratello è il prossimo.']]


PT_BR = [['O XYZ, de antes nesta série, conta a luz como um medidor faz — mas um medidor não consegue dizer o quanto duas cores parecem diferentes.', 'Duas amostras de tinta podem estar à mesma distância uma da outra em XYZ e parecer gêmeas, ou estranhas.', 'Em 1976, a CIE — a Comissão Internacional de Iluminação — publicou sua resposta: um espaço reconstruído a partir do XYZ para que a distância em si significasse algo.', 'Passos iguais, em qualquer lugar do espaço, deveriam parecer igualmente diferentes.', 'Esse espaço é o CIELAB — quase sempre abreviado para Lab.', 'Ele não substituiu o XYZ.', 'Ele dobrou o XYZ — deliberadamente — até a geometria coincidir com o olho.'], ['A receita começa com um branco de referência: o XYZ da luz que você chama de branca — luz do dia D65 para telas, D50 na impressão.', 'Divida cada valor pela sua contraparte no branco e depois passe as três razões pela mesma dobra: uma raiz cúbica.', 'A raiz cúbica comprime as razões grandes e estica as pequenas, imitando como a própria percepção de luminosidade se comprime.', 'Perto do preto, a raiz cúbica fica íngreme demais, então abaixo de um limiar a dobra passa o bastão para uma linha reta — as duas peças se encontram exatamente.', 'Das três razões dobradas vêm as coordenadas.', 'L estrela, a luminosidade, vai de zero para o preto a cem para o branco de referência.', 'A estrela vai do verde na sua extremidade negativa ao vermelho na positiva.', 'B estrela vai do azul ao amarelo.', 'Dois eixos oponentes — nenhuma cor é jamais avermelhada-esverdeada, ou azulada-amarelada, e os eixos do Lab são construídos exatamente sobre esse fato da visão.'], ['Como os eixos compartilham uma única escala dobrada, uma diferença em Lab é um único número: a distância em linha reta entre os dois pontos — Delta E.', 'Uma unidade dele foi projetada para ser aproximadamente a menor diferença que um olho atento consegue perceber; duas ou três unidades é onde um cliente começa a reclamar.', 'Assim, o Lab se tornou a régua de trabalho das indústrias da cor.', 'Uma fábrica de tintas, uma indústria têxtil e uma gráfica podem discutir um lote nos mesmos números, medidos em instrumentos, sem enviar amostras ao redor do mundo.', 'O gerenciamento de cores também passa por ele: o Lab é o espaço de conexão de perfis no centro do sistema ICC — o terreno neutro pelo qual cada perfil traduz.'], ['A régua, porém, se dobra.', 'A uniformidade do Lab é aproximada, e ela falha da maneira mais visível nos azuis: em 1995, Hung e Berns mediram linhas de matiz percebido constante dentro do Lab e as viram se curvar — mantenha o ângulo de matiz fixo na região azul e a cor que você vê deriva para o roxo conforme fica mais saturada.', 'Os números também não significam nada sem o seu branco: a mesma amostra calcula valores Lab diferentes sob D65 e D50, então um valor Lab citado sozinho é só metade de uma especificação.', 'Os remendos vieram como fórmulas de diferença melhores — o CIEDE2000 pontua as diferenças dentro do Lab perdoando suas piores dobras.', 'E a CIE publicou um irmão no mesmo ano, para cores feitas de luz em vez de tinta.', 'Esse irmão é o próximo.']]


PT_PT = [['O XYZ, de antes nesta série, conta a luz como um medidor faz — mas um medidor não consegue dizer o quanto duas cores parecem diferentes.', 'Duas amostras de tinta podem estar à mesma distância uma da outra em XYZ e parecer gémeas, ou estranhos.', 'Em 1976, a CIE — a Comissão Internacional de Iluminação — publicou a sua resposta: um espaço reconstruído a partir do XYZ para que a distância em si significasse algo.', 'Passos iguais, em qualquer lugar do espaço, deveriam parecer igualmente diferentes.', 'Esse espaço é o CIELAB — quase sempre abreviado para Lab.', 'Ele não substituiu o XYZ.', 'Ele dobrou o XYZ — deliberadamente — até a geometria coincidir com o olho.'], ['A receita começa com um branco de referência: o XYZ da luz a que chama branca — luz do dia D65 para ecrãs, D50 na impressão.', 'Divida cada valor pela sua contraparte no branco e depois passe as três razões pela mesma dobra: uma raiz cúbica.', 'A raiz cúbica comprime as razões grandes e estica as pequenas, imitando como a própria perceção de luminosidade se comprime.', 'Perto do preto, a raiz cúbica fica demasiado íngreme, então abaixo de um limiar a dobra passa o testemunho para uma linha reta — as duas peças encontram-se exatamente.', 'Das três razões dobradas vêm as coordenadas.', 'L estrela, a luminosidade, vai de zero para o preto a cem para o branco de referência.', 'A estrela vai do verde na sua extremidade negativa ao vermelho na positiva.', 'B estrela vai do azul ao amarelo.', 'Dois eixos oponentes — nenhuma cor é jamais avermelhada-esverdeada, ou azulada-amarelada, e os eixos do Lab são construídos exatamente sobre esse facto da visão.'], ['Como os eixos partilham uma única escala dobrada, uma diferença em Lab é um único número: a distância em linha reta entre os dois pontos — Delta E.', 'Uma unidade dele foi projetada para ser aproximadamente a menor diferença que um olho atento consegue perceber; duas ou três unidades é onde um cliente começa a reclamar.', 'Assim, o Lab tornou-se a régua de trabalho das indústrias da cor.', 'Uma fábrica de tintas, uma indústria têxtil e uma gráfica podem discutir um lote nos mesmos números, medidos em instrumentos, sem enviar amostras ao redor do mundo.', 'A gestão de cores também passa por ele: o Lab é o espaço de ligação de perfis no centro do sistema ICC — o terreno neutro pelo qual cada perfil traduz.'], ['A régua, porém, dobra-se.', 'A uniformidade do Lab é aproximada, e falha da maneira mais visível nos azuis: em 1995, Hung e Berns mediram linhas de matiz percebido constante dentro do Lab e viram-nas curvar-se — mantenha o ângulo de matiz fixo na região azul e a cor que vê deriva para o roxo conforme fica mais saturada.', 'Os números também não significam nada sem o seu branco: a mesma amostra calcula valores Lab diferentes sob D65 e D50, logo um valor Lab citado sozinho é só metade de uma especificação.', 'Os remendos vieram como fórmulas de diferença melhores — o CIEDE2000 pontua as diferenças dentro do Lab perdoando as suas piores dobras.', 'E a CIE publicou um irmão no mesmo ano, para cores feitas de luz em vez de tinta.', 'Esse irmão é o próximo.']]


ZH = [['XYZ,在本系列前面出现过,它像仪表一样计量光——但仪表无法告诉你两种颜色看起来有多不同。', '两个油漆样品在XYZ中可以相距相同的距离,看起来却像双胞胎,或者像陌生人。', '一九七六年,CIE——国际照明委员会——公布了它的答案:一个从XYZ重建的空间,让距离本身具有意义。', '空间中任何位置的相等步长,都应该看起来同样不同。', '这个空间就是CIELAB——几乎总是缩写为Lab。', '它没有取代XYZ。', '它把XYZ弯曲了——刻意地——直到几何与眼睛相匹配。'], ['配方从一个参考白开始:你称之为白色的那种光的XYZ——屏幕用日光D65,印刷用D50。', '把每个值除以它在白点中的对应值,然后让三个比值都通过同一种弯曲:立方根。', '立方根压缩大的比值、拉伸小的比值,模仿亮度感知本身的压缩方式。', '在接近黑色时,立方根变得太陡峭,所以在某个阈值以下,弯曲会交棒给一条直线——两段恰好精确相接。', '三个弯曲后的比值产生出坐标。', 'L星,即明度,从黑色的零到参考白的一百。', 'a星从负端的绿色到正端的红色。', 'b星从蓝色到黄色。', '两条对立轴——没有颜色会既红又绿,或既蓝又黄,Lab的轴正是建立在这一视觉事实上。'], ['因为这些轴共享同一个弯曲尺度,Lab中的差异是一个单一的数字:两点之间的直线距离——德尔塔E。', '它的一单位被设计为大约是一个细心的眼睛能察觉的最小差异;两到三个单位,是客户开始抱怨的地方。', '于是Lab成为了色彩工业的工作标尺。', '一家油漆厂、一家纺织厂和一家印刷厂可以用相同的数字争论一批货,用仪器测量,而不用把样品寄往世界各地。', '色彩管理也经过它:Lab是ICC系统中心的配置文件连接空间——每个配置文件都要通过的中立地带。'], ['然而,这把标尺会弯曲。', 'Lab的均匀性是近似的,而且在蓝色区域失败得最明显:一九九五年,Hung和Berns测量了Lab内部的恒定感知色调线,看着它们弯曲——在蓝色区域保持色调角不变,你看到的颜色会随着饱和度增加而漂向紫色。', '这些数字离开它们的白点也毫无意义:同一个样品在D65和D50下会算出不同的Lab值,所以单独引用的Lab值只是半个规格。', '补丁以更好的色差公式的形式出现——CIEDE2000在Lab内部为差异打分,同时宽容它最严重的弯曲。', '同一年,CIE还发布了一个兄弟空间,用于由光而非油漆构成的颜色。', '那个兄弟就是下一个。']]


PA = [['XYZ, ਇਸ ਲੜੀ ਵਿੱਚ ਪਹਿਲਾਂ ਆਇਆ, ਰੋਸ਼ਨੀ ਨੂੰ ਇੱਕ ਮੀਟਰ ਵਾਂਗ ਗਿਣਦਾ ਹੈ — ਪਰ ਇੱਕ ਮੀਟਰ ਤੁਹਾਨੂੰ ਨਹੀਂ ਦੱਸ ਸਕਦਾ ਕਿ ਦੋ ਰੰਗ ਕਿੰਨੇ ਵੱਖਰੇ ਦਿਖਾਈ ਦਿੰਦੇ ਹਨ।', "ਦੋ ਪੇਂਟ ਨਮੂਨੇ XYZ ਵਿੱਚ ਇੱਕ ਦੂਜੇ ਤੋਂ ਇੱਕੋ ਦੂਰੀ 'ਤੇ ਹੋ ਸਕਦੇ ਹਨ ਅਤੇ ਜੁੜਵਾਂ ਵਰਗੇ ਲੱਗ ਸਕਦੇ ਹਨ, ਜਾਂ ਅਜਨਬੀਆਂ ਵਰਗੇ।", '1976 ਵਿੱਚ CIE — ਅੰਤਰਰਾਸ਼ਟਰੀ ਰੋਸ਼ਨੀ ਕਮਿਸ਼ਨ — ਨੇ ਆਪਣਾ ਜਵਾਬ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ: XYZ ਤੋਂ ਮੁੜ ਬਣਾਇਆ ਇੱਕ ਸਪੇਸ ਤਾਂ ਜੋ ਦੂਰੀ ਦਾ ਆਪਣਾ ਹੀ ਕੋਈ ਮਤਲਬ ਹੋਵੇ।', 'ਸਪੇਸ ਵਿੱਚ ਕਿਤੇ ਵੀ ਬਰਾਬਰ ਕਦਮ, ਬਰਾਬਰ ਵੱਖਰੇ ਦਿਖਾਈ ਦੇਣ ਲਈ ਸਨ।', 'ਉਹ ਸਪੇਸ CIELAB ਹੈ — ਲਗਭਗ ਹਮੇਸ਼ਾ Lab ਵਿੱਚ ਛੋਟਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।', 'ਇਸ ਨੇ XYZ ਦੀ ਥਾਂ ਨਹੀਂ ਲਈ।', 'ਇਸ ਨੇ XYZ ਨੂੰ ਮੋੜਿਆ — ਜਾਣਬੁੱਝ ਕੇ — ਜਦ ਤੱਕ ਜਿਓਮੈਟਰੀ ਅੱਖ ਨਾਲ ਮੇਲ ਨਹੀਂ ਖਾ ਗਈ।'], ['ਵਿਧੀ ਇੱਕ ਹਵਾਲਾ ਸਫ਼ੈਦ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ: ਉਸ ਰੋਸ਼ਨੀ ਦਾ XYZ ਜਿਸ ਨੂੰ ਤੁਸੀਂ ਸਫ਼ੈਦ ਕਹਿੰਦੇ ਹੋ — ਸਕ੍ਰੀਨਾਂ ਲਈ ਦਿਨ ਦੀ ਰੋਸ਼ਨੀ D65, ਛਪਾਈ ਵਿੱਚ D50।', 'ਹਰ ਮੁੱਲ ਨੂੰ ਸਫ਼ੈਦ ਵਿੱਚ ਉਸ ਦੇ ਹਮਰੁਤਬਾ ਨਾਲ ਵੰਡੋ, ਫਿਰ ਤਿੰਨਾਂ ਅਨੁਪਾਤਾਂ ਨੂੰ ਇੱਕੋ ਮੋੜ ਵਿੱਚੋਂ ਲੰਘਾਓ: ਇੱਕ ਘਣ ਮੂਲ।', 'ਘਣ ਮੂਲ ਵੱਡੇ ਅਨੁਪਾਤਾਂ ਨੂੰ ਨਿਚੋੜਦਾ ਹੈ ਅਤੇ ਛੋਟਿਆਂ ਨੂੰ ਖਿੱਚਦਾ ਹੈ, ਇਹ ਨਕਲ ਕਰਦਿਆਂ ਕਿ ਹਲਕੇਪਨ ਦੀ ਧਾਰਨਾ ਖੁਦ ਕਿਵੇਂ ਸੰਘਣੀ ਹੁੰਦੀ ਹੈ।', 'ਕਾਲੇ ਦੇ ਨੇੜੇ ਘਣ ਮੂਲ ਬਹੁਤ ਢਲਾਣਵਾਂ ਹੋ ਜਾਂਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਸੀਮਾ ਤੋਂ ਹੇਠਾਂ ਮੋੜ ਇੱਕ ਸਿੱਧੀ ਲਕੀਰ ਨੂੰ ਸੌਂਪ ਦਿੰਦਾ ਹੈ — ਦੋਵੇਂ ਟੁਕੜੇ ਬਿਲਕੁਲ ਮਿਲਦੇ ਹਨ।', 'ਤਿੰਨਾਂ ਮੁੜੇ ਅਨੁਪਾਤਾਂ ਤੋਂ ਨਿਰਦੇਸ਼ ਅੰਕ ਆਉਂਦੇ ਹਨ।', 'L ਸਟਾਰ, ਹਲਕਾਪਨ, ਕਾਲੇ ਲਈ ਜ਼ੀਰੋ ਤੋਂ ਹਵਾਲਾ ਸਫ਼ੈਦ ਲਈ ਸੌ ਤੱਕ ਜਾਂਦਾ ਹੈ।', "A ਸਟਾਰ ਆਪਣੇ ਨਕਾਰਾਤਮਕ ਸਿਰੇ 'ਤੇ ਹਰੇ ਤੋਂ ਸਕਾਰਾਤਮਕ ਸਿਰੇ 'ਤੇ ਲਾਲ ਤੱਕ ਜਾਂਦਾ ਹੈ।", 'B ਸਟਾਰ ਨੀਲੇ ਤੋਂ ਪੀਲੇ ਤੱਕ ਜਾਂਦਾ ਹੈ।', "ਦੋ ਵਿਰੋਧੀ ਧੁਰੇ — ਕੋਈ ਰੰਗ ਕਦੇ ਲਾਲ-ਹਰਾ, ਜਾਂ ਨੀਲਾ-ਪੀਲਾ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ Lab ਦੇ ਧੁਰੇ ਬਿਲਕੁਲ ਇਸੇ ਦ੍ਰਿਸ਼ਟੀ ਤੱਥ 'ਤੇ ਬਣੇ ਹਨ।"], ['ਕਿਉਂਕਿ ਧੁਰੇ ਇੱਕੋ ਮੁੜਿਆ ਪੈਮਾਨਾ ਸਾਂਝਾ ਕਰਦੇ ਹਨ, Lab ਵਿੱਚ ਫ਼ਰਕ ਇੱਕੋ ਨੰਬਰ ਹੈ: ਦੋ ਬਿੰਦੂਆਂ ਵਿਚਕਾਰ ਸਿੱਧੀ-ਲਕੀਰ ਦੂਰੀ — ਡੈਲਟਾ E।', 'ਇਸ ਦੀ ਇੱਕ ਇਕਾਈ ਲਗਭਗ ਸਭ ਤੋਂ ਛੋਟੇ ਫ਼ਰਕ ਵਜੋਂ ਬਣਾਈ ਗਈ ਸੀ ਜੋ ਇੱਕ ਸਾਵਧਾਨ ਅੱਖ ਫੜ ਸਕਦੀ ਹੈ; ਦੋ ਜਾਂ ਤਿੰਨ ਇਕਾਈਆਂ ਉਹ ਥਾਂ ਹਨ ਜਿੱਥੇ ਗਾਹਕ ਸ਼ਿਕਾਇਤ ਕਰਨ ਲੱਗਦਾ ਹੈ।', 'ਇਸ ਲਈ Lab ਰੰਗ ਉਦਯੋਗਾਂ ਦਾ ਕੰਮਕਾਜੀ ਪੈਮਾਨਾ ਬਣ ਗਿਆ।', "ਇੱਕ ਪੇਂਟ ਫੈਕਟਰੀ, ਇੱਕ ਕੱਪੜਾ ਮਿੱਲ ਅਤੇ ਇੱਕ ਛਾਪਾਖਾਨਾ ਇੱਕੋ ਨੰਬਰਾਂ ਵਿੱਚ ਇੱਕ ਬੈਚ ਬਾਰੇ ਬਹਿਸ ਕਰ ਸਕਦੇ ਹਨ, ਯੰਤਰਾਂ 'ਤੇ ਮਾਪਿਆ ਹੋਇਆ, ਦੁਨੀਆ ਭਰ ਵਿੱਚ ਨਮੂਨੇ ਭੇਜੇ ਬਿਨਾਂ।", 'ਰੰਗ ਪ੍ਰਬੰਧਨ ਵੀ ਇਸ ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ: Lab ICC ਸਿਸਟਮ ਦੇ ਕੇਂਦਰ ਵਿੱਚ ਪ੍ਰੋਫਾਈਲ ਕਨੈਕਸ਼ਨ ਸਪੇਸ ਹੈ — ਉਹ ਨਿਰਪੱਖ ਜ਼ਮੀਨ ਜਿਸ ਵਿੱਚੋਂ ਹਰ ਪ੍ਰੋਫਾਈਲ ਅਨੁਵਾਦ ਕਰਦਾ ਹੈ।'], ['ਪਰ ਪੈਮਾਨਾ ਮੁੜਦਾ ਹੈ।', 'Lab ਦੀ ਇਕਸਾਰਤਾ ਅੰਦਾਜ਼ਨ ਹੈ, ਅਤੇ ਇਹ ਨੀਲਿਆਂ ਵਿੱਚ ਸਭ ਤੋਂ ਸਪਸ਼ਟ ਰੂਪ ਵਿੱਚ ਅਸਫਲ ਹੁੰਦੀ ਹੈ: 1995 ਵਿੱਚ, Hung ਅਤੇ Berns ਨੇ Lab ਅੰਦਰ ਸਥਿਰ ਮਹਿਸੂਸ ਕੀਤੇ ਰੰਗ ਦੀਆਂ ਲਕੀਰਾਂ ਮਾਪੀਆਂ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਮੁੜਦਿਆਂ ਦੇਖਿਆ — ਨੀਲੇ ਖੇਤਰ ਵਿੱਚ ਰੰਗ ਕੋਣ ਨੂੰ ਸਥਿਰ ਰੱਖੋ ਅਤੇ ਜੋ ਰੰਗ ਤੁਸੀਂ ਦੇਖਦੇ ਹੋ ਉਹ ਜਾਮਣੀ ਵੱਲ ਖਿਸਕਦਾ ਹੈ ਜਿਵੇਂ ਇਹ ਵਧੇਰੇ ਸੰਤ੍ਰਿਪਤ ਹੁੰਦਾ ਹੈ।', 'ਨੰਬਰਾਂ ਦਾ ਆਪਣੇ ਸਫ਼ੈਦ ਤੋਂ ਬਿਨਾਂ ਵੀ ਕੋਈ ਮਤਲਬ ਨਹੀਂ: ਇੱਕੋ ਨਮੂਨਾ D65 ਅਤੇ D50 ਹੇਠ ਵੱਖਰੇ Lab ਮੁੱਲ ਗਿਣਦਾ ਹੈ, ਇਸ ਲਈ ਇਕੱਲਾ ਦਿੱਤਾ Lab ਮੁੱਲ ਸਿਰਫ਼ ਅੱਧੀ ਵਿਸ਼ੇਸ਼ਤਾ ਹੈ।', 'ਪੈਚ ਬਿਹਤਰ ਫ਼ਰਕ ਫਾਰਮੂਲਿਆਂ ਵਜੋਂ ਆਏ — CIEDE2000 Lab ਅੰਦਰ ਫ਼ਰਕਾਂ ਨੂੰ ਸਕੋਰ ਕਰਦਾ ਹੈ ਜਦੋਂ ਕਿ ਇਸ ਦੇ ਸਭ ਤੋਂ ਮਾੜੇ ਮੋੜਾਂ ਨੂੰ ਮਾਫ਼ ਕਰਦਾ ਹੈ।', 'ਅਤੇ CIE ਨੇ ਉਸੇ ਸਾਲ ਇੱਕ ਭਰਾ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ, ਪੇਂਟ ਦੀ ਬਜਾਏ ਰੋਸ਼ਨੀ ਤੋਂ ਬਣੇ ਰੰਗਾਂ ਲਈ।', 'ਉਹ ਭਰਾ ਅਗਲਾ ਹੈ।']]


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
        with open(os.path.join(SUBS, f"cielab.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "cielab.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'A Ruler for Color Difference', 2: 'Three Numbers, One White', 3: 'Distance You Can Spend', 4: 'Where the Ruler Bends'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is CIELAB? ({NAMES[lang]})",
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
