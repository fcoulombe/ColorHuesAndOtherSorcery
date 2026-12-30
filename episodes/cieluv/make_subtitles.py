"""Subtitles for the CIELUV episode — What is CIELUV? (Ep121)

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

Outputs: subtitles/cieluv.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/cieluv.en.studio.srt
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





FR = [["CIELAB, dans l'épisode précédent, a reconstruit XYZ pour que la distance veuille dire quelque chose — pour la peinture, l'impression et les surfaces qui reflètent la lumière.", 'Mais la CIE a publié un frère la même année, en 1976 : CIELUV, conçu pour les couleurs qui produisent leur propre lumière.', 'Les deux espaces partagent le même L étoile — une clarté identique, issue de la même courbure en racine cubique de Y par rapport à son blanc de référence.', 'Connaissez la clarté de Lab et vous connaissez déjà celle de Luv.', "Ce qui diffère, c'est tout ce qui est latéral : là où Lab courbe des axes d'opposition à partir de rapports, Luv construit son plan à partir de la chromaticité — la couleur d'une lumière, sa luminosité mise de côté.", 'Il a aussi mis au rebut une tentative plus ancienne, le CIEUVW de 1964, dont le diagramme déformait trop les mélanges de couleurs pour être fiable.'], ['Partez de XYZ et divisez : u prime vaut quatre X sur X plus quinze Y plus trois Z, et v prime vaut neuf Y sur la même somme.', "Une fois tracés, ces deux nombres forment le diagramme d'échelle de chromaticité uniforme CIE 1976 — une remise à l'échelle projective de l'ancien diagramme x y de 1931, étirée pour que des pas égaux aient l'air presque égaux.", 'Les coordonnées se mesurent ensuite à partir du blanc : u étoile vaut treize L étoile fois u prime moins le u prime du blanc, et v étoile fonctionne de la même façon.', "Le treize est délibéré : un pas de chromaticité d'un treizième est censé correspondre à un pas de L étoile.", 'Et voici le prix : parce que le diagramme est projectif, mélanger deux lumières suit une ligne droite entre elles.', "C'est la géométrie que suit réellement le mélange additif — et le plan d'opposition de Lab ne peut pas la promettre.", "Un avertissement : dans l'espace complet, la ligne ne reste droite qu'à L étoile constant, quand les deux lumières partagent la même clarté ; mélangez des lumières de clartés différentes et le trajet se courbe."], ['Changez le blanc et les deux frères se séparent à nouveau.', "Lab s'adapte par rapport, en divisant X, Y et Z par les valeurs propres du blanc — une mise à l'échelle dans l'esprit de von Kries.", "Luv s'adapte par translation, en soustrayant la chromaticité du blanc et en faisant glisser tout le diagramme jusqu'à ce que le nouveau blanc soit à l'origine — un décalage dans l'esprit de Judd.", 'Les distances gardent la forme familière : Delta E dans Luv est la distance en ligne droite entre deux points, la formule de 1976 portant les coordonnées de Luv.', "Le conseil suit donc la géométrie : Luv pour les couleurs auto-lumineuses — écrans, télévision et éclairage, partout où les lumières s'additionnent — et Lab pour les surfaces et l'impression."], ["Luv n'est pas plus uniforme que Lab ; il est uniforme autrement.", "Ses lignes de teinte se courbent aussi, et dans aucun des deux espaces de 1976 les pas égaux n'ont l'air parfaitement égaux partout.", "Et ses fameuses lignes droites ne gouvernent que le diagramme plat ; soulevez un mélange dans l'espace avec une clarté changeante et le trajet se courbe, exactement comme averti.", "Pendant des décennies, le duo s'est partagé le monde : Lab pour les surfaces que l'on tient, Luv pour les lumières que l'on regarde.", "Puis en 2020, un nouvel espace a visé les deux — construit sur des données modernes, gardant la forme d'opposition, abandonnant les pires courbures.", "Cet espace, c'est OKLab, et c'est le prochain."]]


ES = [['El CIELAB del episodio anterior reconstruyó XYZ para que la distancia significara algo: para pintura, impresión y superficies que reflejan la luz.', 'Pero la CIE publicó un hermano el mismo año, en 1976: CIELUV, construido para colores que producen su propia luz.', 'Los dos espacios comparten el mismo L estrella: una luminosidad idéntica, de la misma curva de raíz cúbica de Y sobre su blanco de referencia.', 'Conoce la luminosidad de Lab y ya conoces la de Luv.', 'Lo que difiere es todo lo lateral: donde Lab curva ejes oponentes a partir de razones, Luv construye su plano desde la cromaticidad: el color de una luz con su brillo factorizado fuera.', 'También jubiló un intento anterior, el CIEUVW de 1964, cuyo diagrama deformaba demasiado las mezclas de color para fiarse de él.'], ['Parte de XYZ y divide: u prima es cuatro X sobre X más quince Y más tres Z, y v prima es nueve Y sobre la misma suma.', 'Trazados, esos dos números forman el diagrama de escala de cromaticidad uniforme CIE 1976: un reescalado proyectivo del diagrama x y de 1931, estirado para que los pasos iguales se vean casi iguales.', 'Las coordenadas se miden entonces desde el blanco: u estrella es trece L estrella por u prima menos la u prima del blanco, y v estrella funciona igual.', 'El trece es deliberado: un paso de cromaticidad de un treceavo pretende equivaler a un paso de L estrella.', 'Y aquí está el premio: como el diagrama es proyectivo, mezclar dos luces viaja en línea recta entre ellas.', 'Esa es la geometría que sigue realmente la mezcla aditiva, y el plano oponente de Lab no puede prometerla.', 'Una advertencia: en el espacio completo, la línea solo se mantiene recta con L estrella constante, cuando ambas luces comparten una luminosidad; mezcla luces de distinta luminosidad y el camino se curva.'], ['Cambia el blanco y los hermanos se separan de nuevo.', 'Lab se adapta por razón, dividiendo X, Y y Z por los valores propios del blanco: una escala en el espíritu de von Kries.', 'Luv se adapta por traslación, restando la cromaticidad del blanco y deslizando todo el diagrama hasta que el nuevo blanco queda en el origen: un desplazamiento en el espíritu de Judd.', 'Las distancias mantienen la forma familiar: Delta E en Luv es la distancia en línea recta entre dos puntos, la fórmula de 1976 con las coordenadas de Luv.', 'Así que la guía sigue a la geometría: Luv para el color autoluminoso —pantallas, televisión e iluminación, donde las luces se suman— y Lab para superficies e impresión.'], ['Luv no es más uniforme que Lab; es uniforme de otra manera.', 'Sus líneas de tono también se curvan, y en ninguno de los dos espacios de 1976 los pasos iguales se ven perfectamente iguales en todas partes.', 'Y sus famosas líneas rectas gobiernan el diagrama plano; eleva una mezcla a través del espacio con luminosidad cambiante y el camino se curva, tal como se advirtió.', 'Durante décadas, la pareja se repartió el mundo: Lab para las superficies que sostienes, Luv para las luces que miras.', 'Luego, en 2020, un nuevo espacio apuntó a ambos: construido con datos modernos, conservando la forma oponente, deshaciéndose de las peores curvas.', 'Ese espacio es OKLab, y es el siguiente.']]


IT = [["Il CIELAB dell'episodio precedente ha ricostruito XYZ in modo che la distanza significasse qualcosa — per vernice, stampa e superfici che riflettono la luce.", 'Ma la CIE pubblicò un fratello lo stesso anno, nel 1976: CIELUV, costruito per i colori che producono la propria luce.', 'I due spazi condividono lo stesso L stella — una luminosità identica, dalla stessa piega a radice cubica di Y sul suo bianco di riferimento.', 'Conosci la luminosità di Lab e conosci già quella di Luv.', 'Ciò che differisce è tutto ciò che sta di lato: dove Lab piega assi opponenti a partire da rapporti, Luv costruisce il suo piano dalla cromaticità — il colore di una luce con la sua luminosità fattorizzata via.', 'Ha anche pensionato un tentativo più vecchio, il CIEUVW del 1964, il cui diagramma deformava troppo le miscele di colore per potersene fidare.'], ['Parti da XYZ e dividi: u primo è quattro X su X più quindici Y più tre Z, e v primo è nove Y sulla stessa somma.', 'Tracciati, quei due numeri formano il diagramma di scala di cromaticità uniforme CIE 1976 — un riscalamento proiettivo del diagramma x y del 1931, allungato in modo che passi uguali sembrino quasi uguali.', "Le coordinate si misurano poi dal bianco: u stella è tredici L stella per u primo meno l'u primo del bianco, e v stella funziona allo stesso modo.", 'Il tredici è deliberato: un passo di cromaticità di un tredicesimo dovrebbe corrispondere a un passo di L stella.', 'Ed ecco il premio: poiché il diagramma è proiettivo, mescolare due luci viaggia in linea retta tra di loro.', 'Questa è la geometria che la miscelazione additiva segue davvero — e il piano opponente di Lab non può prometterla.', 'Un avvertimento: nello spazio completo la linea resta dritta solo a L stella costante, quando entrambe le luci condividono una luminosità; mescola luci di luminosità diversa e il percorso si curva.'], ['Cambia il bianco e i due fratelli si separano di nuovo.', 'Lab si adatta per rapporto, dividendo X, Y e Z per i valori propri del bianco — un riscalamento nello spirito di von Kries.', "Luv si adatta per traslazione, sottraendo la cromaticità del bianco e facendo scorrere tutto il diagramma finché il nuovo bianco non siede all'origine — uno spostamento nello spirito di Judd.", 'Le distanze mantengono la forma familiare: Delta E in Luv è la distanza in linea retta tra due punti, la formula del 1976 che indossa le coordinate di Luv.', 'Così la guida segue la geometria: Luv per il colore autoluminoso — schermi, televisione e illuminazione, ovunque le luci si sommino — e Lab per superfici e stampa.'], ['Luv non è più uniforme di Lab; è uniforme in modo diverso.', 'Anche le sue linee di tonalità si piegano, e in nessuno dei due spazi del 1976 i passi uguali sembrano perfettamente uguali ovunque.', 'E le sue famose linee rette governano il diagramma piatto; solleva una miscela attraverso lo spazio con luminosità variabile e il percorso si curva, esattamente come avvertito.', 'Per decenni la coppia si è divisa il mondo: Lab per le superfici che tieni in mano, Luv per le luci che guardi.', 'Poi nel 2020 un nuovo spazio ha preso di mira entrambi — costruito su dati moderni, mantenendo la forma opponente, liberandosi delle pieghe peggiori.', 'Quello spazio è OKLab, ed è il prossimo.']]


PT_BR = [['O CIELAB do episódio anterior reconstruiu o XYZ para que a distância significasse algo — para tinta, impressão e superfícies que refletem a luz.', 'Mas a CIE publicou um irmão no mesmo ano, em 1976: o CIELUV, construído para cores que produzem a própria luz.', 'Os dois espaços compartilham o mesmo L estrela — uma luminosidade idêntica, da mesma dobra de raiz cúbica de Y sobre o seu branco de referência.', 'Conheça a luminosidade do Lab e você já conhece a do Luv.', 'O que difere é tudo o que fica de lado: onde o Lab dobra eixos oponentes a partir de razões, o Luv constrói o seu plano a partir da cromaticidade — a cor de uma luz com o seu brilho fatorado para fora.', 'Ele também aposentou uma tentativa mais antiga, o CIEUVW de 1964, cujo diagrama deformava demais as misturas de cores para ser confiável.'], ['Comece do XYZ e divida: u primo é quatro X sobre X mais quinze Y mais três Z, e v primo é nove Y sobre a mesma soma.', 'Traçados, esses dois números formam o diagrama de escala de cromaticidade uniforme CIE 1976 — um reescalonamento projetivo do diagrama x y de 1931, esticado para que passos iguais pareçam quase iguais.', 'As coordenadas então se medem a partir do branco: u estrela é treze L estrela vezes u primo menos o u primo do branco, e v estrela funciona da mesma forma.', 'O treze é deliberado: um passo de cromaticidade de um treze avos deve corresponder a um passo de L estrela.', 'E aqui está o prêmio: como o diagrama é projetivo, misturar duas luzes viaja em linha reta entre elas.', 'Essa é a geometria que a mistura aditiva realmente segue — e o plano oponente do Lab não pode prometê-la.', 'Um aviso: no espaço completo, a linha só permanece reta com L estrela constante, quando as duas luzes compartilham uma luminosidade; misture luzes de luminosidades diferentes e o caminho se curva.'], ['Mude o branco e os irmãos se separam de novo.', 'O Lab se adapta por razão, dividindo X, Y e Z pelos valores do próprio branco — um escalonamento no espírito de von Kries.', 'O Luv se adapta por translação, subtraindo a cromaticidade do branco e deslizando todo o diagrama até o novo branco ficar na origem — um deslocamento no espírito de Judd.', 'As distâncias mantêm a forma familiar: Delta E no Luv é a distância em linha reta entre dois pontos, a fórmula de 1976 vestindo as coordenadas do Luv.', 'Então a orientação segue a geometria: Luv para cor autoluminosa — telas, televisão e iluminação, onde as luzes se somam — e Lab para superfícies e impressão.'], ['O Luv não é mais uniforme que o Lab; ele é uniforme de outro jeito.', 'Suas linhas de matiz também se dobram, e em nenhum dos dois espaços de 1976 passos iguais parecem perfeitamente iguais em todo lugar.', 'E suas famosas linhas retas governam o diagrama plano; levante uma mistura através do espaço com luminosidade variável e o caminho se curva, exatamente como avisado.', 'Por décadas, a dupla dividiu o mundo: Lab para as superfícies que você segura, Luv para as luzes que você assiste.', 'Então, em 2020, um novo espaço mirou nos dois — construído sobre dados modernos, mantendo a forma oponente, livrando-se das piores dobras.', 'Esse espaço é o OKLab, e é o próximo.']]


PT_PT = [['O CIELAB do episódio anterior reconstruiu o XYZ para que a distância significasse alguma coisa — para tinta, impressão e superfícies que refletem a luz.', 'Mas a CIE publicou um irmão no mesmo ano, em 1976: o CIELUV, construído para cores que produzem a própria luz.', 'Os dois espaços partilham o mesmo L estrela — uma luminosidade idêntica, da mesma curva de raiz cúbica de Y sobre o seu branco de referência.', 'Conheça a luminosidade do Lab e já conhece a do Luv.', 'O que difere é tudo o que fica de lado: onde o Lab curva eixos oponentes a partir de razões, o Luv constrói o seu plano a partir da cromaticidade — a cor de uma luz com o seu brilho fatorizado para fora.', 'Também reformou uma tentativa mais antiga, o CIEUVW de 1964, cujo diagrama deformava demasiado as misturas de cores para ser de confiança.'], ['Comece do XYZ e divida: u primo é quatro X sobre X mais quinze Y mais três Z, e v primo é nove Y sobre a mesma soma.', 'Traçados, esses dois números formam o diagrama de escala de cromaticidade uniforme CIE 1976 — um reescalonamento projetivo do diagrama x y de 1931, esticado para que passos iguais pareçam quase iguais.', 'As coordenadas medem-se então a partir do branco: u estrela é treze L estrela vezes u primo menos o u primo do branco, e v estrela funciona da mesma forma.', 'O treze é deliberado: um passo de cromaticidade de um treze avos deve corresponder a um passo de L estrela.', 'E aqui está o prémio: como o diagrama é projetivo, misturar duas luzes viaja em linha reta entre elas.', 'Essa é a geometria que a mistura aditiva realmente segue — e o plano oponente do Lab não pode prometê-la.', 'Um aviso: no espaço completo, a linha só se mantém reta com L estrela constante, quando as duas luzes partilham uma luminosidade; misture luzes de luminosidades diferentes e o caminho curva-se.'], ['Mude o branco e os irmãos separam-se outra vez.', 'O Lab adapta-se por razão, dividindo X, Y e Z pelos valores do próprio branco — um escalonamento no espírito de von Kries.', 'O Luv adapta-se por translação, subtraindo a cromaticidade do branco e deslizando todo o diagrama até o novo branco ficar na origem — um deslocamento no espírito de Judd.', 'As distâncias mantêm a forma familiar: Delta E no Luv é a distância em linha reta entre dois pontos, a fórmula de 1976 a vestir as coordenadas do Luv.', 'Logo, a orientação segue a geometria: Luv para cor autoluminosa — ecrãs, televisão e iluminação, onde as luzes se somam — e Lab para superfícies e impressão.'], ['O Luv não é mais uniforme do que o Lab; é uniforme de outra maneira.', 'As suas linhas de matiz também se dobram, e em nenhum dos dois espaços de 1976 passos iguais parecem perfeitamente iguais em todo o lado.', 'E as suas famosas linhas retas governam o diagrama plano; levante uma mistura através do espaço com luminosidade variável e o caminho curva-se, exatamente como avisado.', 'Durante décadas, a dupla dividiu o mundo: Lab para as superfícies que segura, Luv para as luzes que vê.', 'Então, em 2020, um novo espaço mirou nos dois — construído sobre dados modernos, mantendo a forma oponente, livrando-se das piores curvas.', 'Esse espaço é o OKLab, e é o próximo.']]


ZH = [['上一集的CIELAB重建了XYZ,让距离本身具有意义——用于油漆、印刷和反射光的表面。', '但CIE在同一年,也就是1976年,发布了一个兄弟空间:CIELUV,专为自己发光的颜色而建。', '两个空间共享同一个L星——完全相同的明度,来自Y相对于其参考白的同一立方根弯曲。', '知道了Lab的明度,你就已经知道了Luv的明度。', '不同之处在于侧向的一切:Lab从比值中弯曲出对立轴,而Luv从色度构建其平面——一种光在去除亮度后的颜色。', '它还淘汰了一个更早的尝试,即1964年的CIEUVW,其图把颜色混合扭曲得太多,无法信任。'], ['从XYZ出发做除法:u撇是四X除以X加十五Y加三Z,v撇是九Y除以同一个和。', '把这两个数字绘制出来,就得到CIE 1976均匀色度标尺图——它是1931年x y图的一个投影重缩放,被拉伸得让相等步长看起来几乎相等。', '然后坐标从白点量起:u星是十三乘以L星再乘以u撇减去白点的u撇,v星的计算方式相同。', '十三是刻意选的:色度上十三分之一的步长,意在对应L星的一个步长。', '而这正是奖赏所在:因为该图是投影性的,混合两种光会沿着它们之间的直线移动。', '这正是加色混合实际遵循的几何——而Lab的对立平面无法承诺这一点。', '一个警告:在完整的空间中,只有在L星恒定时,也就是两种光共享同一明度时,这条线才保持笔直;混合明度不同的光,路径就会弯曲。'], ['改变白点,两个兄弟空间再次分道扬镳。', 'Lab通过比值来适应,将X、Y和Z除以白点自身的值——一种带有von Kries精神的缩放。', 'Luv通过平移来适应,减去白点的色度,把整个图滑动到新的白点位于原点为止——一种带有Judd精神的位移。', '距离保持熟悉的形式:Luv中的德尔塔E是两点之间的直线距离,是穿着Luv坐标的1976年公式。', '所以指导原则遵循几何:Luv用于自发光颜色——屏幕、电视和照明,凡是光相加的地方——Lab用于表面和印刷。'], ['Luv并不比Lab更均匀;它只是以不同的方式均匀。', '它的色调线也会弯曲,而且在两个1976年空间中,相等步长在任何地方看起来都不是完美相等的。', '它著名的直线只支配着平面图;把混合物以变化的明度提升穿过空间,路径就会弯曲,正如所警告的那样。', '几十年来,这一对空间瓜分了世界:Lab用于你拿在手里的表面,Luv用于你观看的光。', '然后在2020年,一个新空间同时瞄准了两者——建立在现代数据之上,保留对立的形状,摆脱最严重的弯曲。', '那个空间就是OKLab,它就是下一个。']]


PA = [['ਪਿਛਲੇ ਐਪੀਸੋਡ ਦੇ CIELAB ਨੇ XYZ ਨੂੰ ਮੁੜ ਬਣਾਇਆ ਤਾਂ ਜੋ ਦੂਰੀ ਦਾ ਕੋਈ ਮਤਲਬ ਹੋਵੇ — ਪੇਂਟ, ਛਪਾਈ ਅਤੇ ਰੋਸ਼ਨੀ ਨੂੰ ਪ੍ਰਤੀਬਿੰਬਤ ਕਰਨ ਵਾਲੀਆਂ ਸਤਹਾਂ ਲਈ।', 'ਪਰ CIE ਨੇ ਉਸੇ ਸਾਲ, 1976 ਵਿੱਚ, ਇੱਕ ਭਰਾ ਪ੍ਰਕਾਸ਼ਿਤ ਕੀਤਾ: CIELUV, ਉਨ੍ਹਾਂ ਰੰਗਾਂ ਲਈ ਬਣਾਇਆ ਜੋ ਆਪਣੀ ਰੋਸ਼ਨੀ ਖੁਦ ਬਣਾਉਂਦੇ ਹਨ।', 'ਦੋਵੇਂ ਸਪੇਸ ਇੱਕੋ L ਸਟਾਰ ਸਾਂਝਾ ਕਰਦੇ ਹਨ — ਬਿਲਕੁਲ ਇੱਕੋ ਹਲਕਾਪਨ, Y ਦੇ ਉਸੇ ਘਣ-ਮੂਲ ਮੋੜ ਤੋਂ, ਇਸ ਦੇ ਹਵਾਲਾ ਸਫ਼ੈਦ ਉੱਤੇ।', 'Lab ਦਾ ਹਲਕਾਪਨ ਜਾਣੋ ਅਤੇ ਤੁਸੀਂ Luv ਦਾ ਪਹਿਲਾਂ ਹੀ ਜਾਣਦੇ ਹੋ।', 'ਜੋ ਵੱਖਰਾ ਹੈ ਉਹ ਇਸ ਦੇ ਪਾਸੇ ਵਾਲਾ ਸਭ ਕੁਝ ਹੈ: ਜਿੱਥੇ Lab ਅਨੁਪਾਤਾਂ ਵਿੱਚੋਂ ਵਿਰੋਧੀ ਧੁਰੇ ਮੋੜਦਾ ਹੈ, Luv ਆਪਣਾ ਤਲ ਰੰਗਤਤਾ ਤੋਂ ਬਣਾਉਂਦਾ ਹੈ — ਇੱਕ ਰੋਸ਼ਨੀ ਦਾ ਰੰਗ, ਇਸ ਦੀ ਚਮਕ ਨੂੰ ਬਾਹਰ ਕੱਢ ਕੇ।', 'ਇਸ ਨੇ ਇੱਕ ਪੁਰਾਣੀ ਕੋਸ਼ਿਸ਼ ਨੂੰ ਵੀ ਸੇਵਾਮੁਕਤ ਕਰ ਦਿੱਤਾ, 1964 ਦਾ CIEUVW, ਜਿਸ ਦਾ ਚਿੱਤਰ ਰੰਗ ਮਿਸ਼ਰਣਾਂ ਨੂੰ ਇੰਨਾ ਵਿਗਾੜਦਾ ਸੀ ਕਿ ਭਰੋਸਾ ਨਹੀਂ ਸੀ ਹੁੰਦਾ।'], ['XYZ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਵੰਡੋ: u ਪ੍ਰਾਈਮ ਚਾਰ X ਹੈ X ਜੋੜ ਪੰਦਰਾਂ Y ਜੋੜ ਤਿੰਨ Z ਉੱਤੇ, ਅਤੇ v ਪ੍ਰਾਈਮ ਉਸੇ ਜੋੜ ਉੱਤੇ ਨੌਂ Y ਹੈ।', "ਪਲਾਟ ਕੀਤੇ ਜਾਣ 'ਤੇ, ਉਹ ਦੋ ਨੰਬਰ CIE 1976 ਇਕਸਾਰ ਰੰਗਤਤਾ ਪੈਮਾਨਾ ਚਿੱਤਰ ਬਣਾਉਂਦੇ ਹਨ — 1931 ਦੇ x y ਚਿੱਤਰ ਦਾ ਇੱਕ ਪ੍ਰੋਜੈਕਟਿਵ ਮੁੜ-ਪੈਮਾਨਾ, ਇੰਨਾ ਖਿੱਚਿਆ ਗਿਆ ਕਿ ਬਰਾਬਰ ਕਦਮ ਲਗਭਗ ਬਰਾਬਰ ਦਿਖਾਈ ਦੇਣ।", 'ਨਿਰਦੇਸ਼ ਅੰਕ ਫਿਰ ਸਫ਼ੈਦ ਤੋਂ ਮਾਪਦੇ ਹਨ: u ਸਟਾਰ ਤੇਰਾਂ L ਸਟਾਰ ਗੁਣਾ u ਪ੍ਰਾਈਮ ਘਟਾਓ ਸਫ਼ੈਦ ਦਾ u ਪ੍ਰਾਈਮ ਹੈ, ਅਤੇ v ਸਟਾਰ ਵੀ ਉਸੇ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦਾ ਹੈ।', 'ਤੇਰਾਂ ਜਾਣਬੁੱਝ ਕੇ ਚੁਣਿਆ ਗਿਆ ਹੈ: ਰੰਗਤਤਾ ਦਾ ਇੱਕ ਤੇਰ੍ਹਵਾਂ ਹਿੱਸਾ ਕਦਮ L ਸਟਾਰ ਦੇ ਇੱਕ ਕਦਮ ਨਾਲ ਮੇਲ ਖਾਣ ਲਈ ਹੈ।', 'ਅਤੇ ਇੱਥੇ ਇਨਾਮ ਹੈ: ਕਿਉਂਕਿ ਚਿੱਤਰ ਪ੍ਰੋਜੈਕਟਿਵ ਹੈ, ਦੋ ਰੋਸ਼ਨੀਆਂ ਨੂੰ ਮਿਲਾਉਣਾ ਉਨ੍ਹਾਂ ਵਿਚਕਾਰ ਇੱਕ ਸਿੱਧੀ ਲਕੀਰ ਵਿੱਚ ਚੱਲਦਾ ਹੈ।', 'ਇਹੀ ਉਹ ਜਿਓਮੈਟਰੀ ਹੈ ਜਿਸ ਦੀ ਪਾਲਣਾ ਐਡਿਟਿਵ ਮਿਸ਼ਰਣ ਅਸਲ ਵਿੱਚ ਕਰਦਾ ਹੈ — ਅਤੇ Lab ਦਾ ਵਿਰੋਧੀ ਤਲ ਇਸ ਦਾ ਵਾਅਦਾ ਨਹੀਂ ਕਰ ਸਕਦਾ।', "ਇੱਕ ਚੇਤਾਵਨੀ: ਪੂਰੇ ਸਪੇਸ ਵਿੱਚ ਲਕੀਰ ਸਿਰਫ਼ ਸਥਿਰ L ਸਟਾਰ 'ਤੇ ਸਿੱਧੀ ਰਹਿੰਦੀ ਹੈ, ਜਦੋਂ ਦੋਵੇਂ ਰੋਸ਼ਨੀਆਂ ਇੱਕ ਹਲਕਾਪਨ ਸਾਂਝਾ ਕਰਦੀਆਂ ਹਨ; ਵੱਖਰੇ ਹਲਕੇਪਨ ਵਾਲੀਆਂ ਰੋਸ਼ਨੀਆਂ ਮਿਲਾਓ ਅਤੇ ਰਸਤਾ ਮੁੜ ਜਾਂਦਾ ਹੈ।"], ['ਸਫ਼ੈਦ ਬਦਲੋ ਅਤੇ ਭਰਾ ਫਿਰ ਵੱਖ ਹੋ ਜਾਂਦੇ ਹਨ।', 'Lab ਅਨੁਪਾਤ ਨਾਲ ਅਨੁਕੂਲ ਹੁੰਦਾ ਹੈ, X, Y ਅਤੇ Z ਨੂੰ ਸਫ਼ੈਦ ਦੇ ਆਪਣੇ ਮੁੱਲਾਂ ਨਾਲ ਵੰਡ ਕੇ — von Kries ਦੀ ਭਾਵਨਾ ਵਿੱਚ ਇੱਕ ਪੈਮਾਨਾ।', "Luv ਅਨੁਵਾਦ ਨਾਲ ਅਨੁਕੂਲ ਹੁੰਦਾ ਹੈ, ਸਫ਼ੈਦ ਦੀ ਰੰਗਤਤਾ ਨੂੰ ਘਟਾ ਕੇ ਅਤੇ ਸਾਰੇ ਚਿੱਤਰ ਨੂੰ ਉਦੋਂ ਤੱਕ ਖਿਸਕਾ ਕੇ ਜਦੋਂ ਤੱਕ ਨਵਾਂ ਸਫ਼ੈਦ ਮੂਲ 'ਤੇ ਨਾ ਬੈਠ ਜਾਵੇ — Judd ਦੀ ਭਾਵਨਾ ਵਿੱਚ ਇੱਕ ਤਬਦੀਲੀ।", 'ਦੂਰੀਆਂ ਜਾਣੀ-ਪਛਾਣੀ ਸ਼ਕਲ ਰੱਖਦੀਆਂ ਹਨ: Luv ਵਿੱਚ ਡੈਲਟਾ E ਦੋ ਬਿੰਦੂਆਂ ਵਿਚਕਾਰ ਸਿੱਧੀ-ਲਕੀਰ ਦੂਰੀ ਹੈ, 1976 ਦਾ ਫਾਰਮੂਲਾ Luv ਦੇ ਨਿਰਦੇਸ਼ ਅੰਕ ਪਹਿਨੇ ਹੋਏ।', 'ਇਸ ਲਈ ਮਾਰਗਦਰਸ਼ਨ ਜਿਓਮੈਟਰੀ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ: ਸਵੈ-ਚਮਕਦਾਰ ਰੰਗ ਲਈ Luv — ਸਕ੍ਰੀਨਾਂ, ਟੈਲੀਵਿਜ਼ਨ ਅਤੇ ਰੋਸ਼ਨੀ, ਜਿੱਥੇ ਵੀ ਰੋਸ਼ਨੀਆਂ ਜੁੜਦੀਆਂ ਹਨ — ਅਤੇ ਸਤਹਾਂ ਅਤੇ ਛਪਾਈ ਲਈ Lab।'], ['Luv Lab ਨਾਲੋਂ ਵੱਧ ਇਕਸਾਰ ਨਹੀਂ ਹੈ; ਇਹ ਵੱਖਰੇ ਤਰੀਕੇ ਨਾਲ ਇਕਸਾਰ ਹੈ।', 'ਇਸ ਦੀਆਂ ਰੰਗਤ ਲਕੀਰਾਂ ਵੀ ਮੁੜਦੀਆਂ ਹਨ, ਅਤੇ 1976 ਦੇ ਦੋਵਾਂ ਸਪੇਸਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਵਿੱਚ ਵੀ ਬਰਾਬਰ ਕਦਮ ਹਰ ਥਾਂ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬਰਾਬਰ ਨਹੀਂ ਦਿਖਾਈ ਦਿੰਦੇ।', 'ਅਤੇ ਇਸ ਦੀਆਂ ਮਸ਼ਹੂਰ ਸਿੱਧੀਆਂ ਲਕੀਰਾਂ ਫਲੈਟ ਚਿੱਤਰ ਨੂੰ ਨਿਯੰਤਰਿਤ ਕਰਦੀਆਂ ਹਨ; ਇੱਕ ਮਿਸ਼ਰਣ ਨੂੰ ਬਦਲਦੇ ਹਲਕੇਪਨ ਨਾਲ ਸਪੇਸ ਵਿੱਚੋਂ ਚੁੱਕੋ ਅਤੇ ਰਸਤਾ ਮੁੜ ਜਾਂਦਾ ਹੈ, ਬਿਲਕੁਲ ਜਿਵੇਂ ਚੇਤਾਵਨੀ ਦਿੱਤੀ ਗਈ ਸੀ।', 'ਦਹਾਕਿਆਂ ਤੱਕ ਇਸ ਜੋੜੀ ਨੇ ਦੁਨੀਆ ਵੰਡ ਲਈ: Lab ਉਨ੍ਹਾਂ ਸਤਹਾਂ ਲਈ ਜੋ ਤੁਸੀਂ ਫੜਦੇ ਹੋ, Luv ਉਨ੍ਹਾਂ ਰੋਸ਼ਨੀਆਂ ਲਈ ਜੋ ਤੁਸੀਂ ਦੇਖਦੇ ਹੋ।', "ਫਿਰ 2020 ਵਿੱਚ ਇੱਕ ਨਵੇਂ ਸਪੇਸ ਨੇ ਦੋਵਾਂ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਇਆ — ਆਧੁਨਿਕ ਡੇਟਾ 'ਤੇ ਬਣਾਇਆ, ਵਿਰੋਧੀ ਸ਼ਕਲ ਨੂੰ ਰੱਖਦਿਆਂ, ਸਭ ਤੋਂ ਮਾੜੇ ਮੋੜਾਂ ਨੂੰ ਛੱਡਦਿਆਂ।", 'ਉਹ ਸਪੇਸ OKLab ਹੈ, ਅਤੇ ਇਹ ਅਗਲਾ ਹੈ।']]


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
        with open(os.path.join(SUBS, f"cieluv.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "cieluv.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Sibling Built for Light', 2: 'Straight Lines for Mixtures', 3: 'Adaptation by Translation', 4: 'Differently Uniform'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is CIELUV? ({NAMES[lang]})",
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
