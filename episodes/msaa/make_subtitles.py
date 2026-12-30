"""Subtitles for the ISO episode — What is MSAA

Created Dec 20, 2026, with the episode (Ep55 of the 88-episode
order). Eight languages: the English track plus sentence-aligned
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

Outputs: subtitles/msaa.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/msaa.en.studio.srt (English, pre-shifted by the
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




# MSAA (Ep101) subtitle translations — sentence-aligned to the English
# beats (14/12/7/9). Machine drafts for owner review.
# NOTE: beat 4 sentence 4 carried the flagged "Episode eighty-eight"
# line; the owner ruled eighty-eight -> ninety-nine on Dec 21,
# 2026, and the fix is applied in every language below.
# RETARGET (Dec 21, 2026, 22:03 EST): the atlas structure shift
# (Cameras capture trio) moved Aliasing to Episode 102, so the
# line now reads "Episode One Hundred Two" in every language
# and the beat was re-recorded. See the episode manifest.

FR = [['Commencez par la question qui coupe en deux toute cette fin de série.', 'Le multi-échantillonnage est-il une sorte de filtrage ?', 'Non — et la différence est précisément le point.', 'Les épisodes sur le filtrage parlaient de la façon dont une texture est lue : beaucoup de texels sous un seul pixel, combinés en une couleur.', 'Le MSAA ne touche jamais à cela.', 'Il répond à une autre question : non pas, de quelle couleur est la surface ici, mais, quelle part de ce pixel elle couvre ?', 'Le suréchantillonnage, épisode précédent, payait le prix fort à chaque échantillon — ombrage compris.', "La géométrie est testée en plusieurs points à l'intérieur du pixel.", "L'ombrage — la partie coûteuse — est calculé une seule fois par pixel, comme si rien n'avait changé.", 'La couverture est suréchantillonnée.', "La couleur ne l'est pas.", 'Alors quand un menu de réglages vous propose deux, quatre, huit fois MSAA, le multiplicateur compte les questions de couverture ; les questions de couleur restent à une fois, toujours.'], ["Voici la machinerie, qui vit dans le matériel graphique et suit la spécification multi-échantillon d'OpenGL.", "Dispersez une poignée de points d'échantillonnage dans le pixel — deux, quatre, huit.", 'À mesure que chaque triangle est dessiné, le matériel demande à chaque point : es-tu dedans ?', 'Les échantillons qui passent sont marqués couverts, et chacun garde sa propre profondeur — si bien que deux triangles traversant un pixel se trient correctement, à une précision plus fine que le pixel.', "L'ombrage unique du pixel est ensuite écrit dans les seuls échantillons couverts.", 'Un pixel dans un triangle a tous ses échantillons couverts par la même surface, dans la même couleur — rien gagné, rien dépensé.', 'Un pixel sur la silhouette a cinq échantillons sur huit couverts : ces cinq portent la couleur de la surface, les trois autres ce qui se trouve derrière.', "À la fin, les échantillons sont moyennés — résolus — en la couleur que vous voyez : cinq huitièmes de surface, trois huitièmes d'arrière-plan.", "Une fois résolus, les échantillons supplémentaires disparaissent — tout ce qui suit voit la même grille plate que n'importe quelle autre image.", "Retenez cela ; c'est le monde pour lequel la méthode suivante est construite."], ["Voilà tout le tour, et remarquez où l'argent est passé.", "Les intérieurs — la majeure partie de l'écran, la plupart du temps — coûtent à peine plus que l'absence totale d'anti-crénelage : un ombrage, copié sur les échantillons.", "Ce que vous achetez est l'artefact qui criait le plus fort dans les deux épisodes précédents : l'arête géométrique — la silhouette, l'escalier sur chaque modèle.", "Même une géométrie plus fine qu'un pixel — le mât ou le fil de balustrade que le rendu ordinaire laisse tomber — peut survivre : si un point d'échantillonnage tombe dessus, il s'inscrit dans la moyenne finale au lieu de disparaître.", "Pour l'ère du rendu direct, c'était le point idéal : l'essentiel de la qualité d'arête du suréchantillonnage pour un petit multiple de son coût — le trafic supplémentaire modeste, car profondeur et couleur se compressent bien — intégré au matériel, pratiquement gratuit à activer.", 'Les arêtes géométriques, résolues — tant que le problème est la géométrie.'], ["Mais un ombrage par pixel est aussi l'aveu.", 'Tout ce qui cloche dans cet ombrage unique reste faux.', 'Un reflet spéculaire qui scintille et rampe quand la vue bouge — le crénelage de shader — est calculé une fois et écrit dans chaque échantillon couvert, sans filtrage.', "Une clôture grillagée, ou une branche dessinée comme une texture dont les trous sont découpés par un test alpha, s'en sort plus mal : la découpe se décide par pixel, donc soit tous les échantillons survivent, soit aucun, et le bord de la découpe ne reçoit aucun fondu.", "Et le miroitement de texture — le mur de briques minifié de l'épisode cent neuf — n'est pas du tout le domaine du MSAA.", "C'est une texture lue trop grossièrement, et cela appartient aux épisodes sur le filtrage et à leurs mipmaps.", "Le MSAA lisse les contours des choses ; il ne peut pas voir à l'intérieur.", "Puis l'industrie a changé sa façon de rendre : l'ombrage différé a rendu les tampons multi-échantillons maladroits et coûteux.", "Le remède suivant renonce entièrement aux échantillons — et répare simplement l'image terminée : le FXAA."]]

ES = [['Empieza por la pregunta que parte en dos todo este final de la serie.', '¿Es el multimuestreo una clase de filtrado?', 'No — y la diferencia es precisamente el punto.', 'Los episodios de filtrado trataban de cómo se lee una textura: muchos téxeles bajo un solo píxel, combinados en un color.', 'El MSAA nunca toca eso.', 'Responde a una pregunta distinta: no, qué color tiene la superficie aquí, sino, cuánto de este píxel cubre.', 'El supermuestreo, el episodio pasado, pagó el precio completo en cada muestra — sombreado incluido.', 'La geometría se comprueba en varios puntos dentro del píxel.', 'El sombreado — la parte cara — se calcula una vez por píxel, como si nada hubiera cambiado.', 'La cobertura se supermuestrea.', 'El color, no.', 'Así que cuando un menú de ajustes te ofrece dos, cuatro, ocho veces MSAA, el multiplicador cuenta las preguntas de cobertura; las preguntas de color se quedan en una vez, siempre.'], ['Aquí está la maquinaria, que vive en el hardware gráfico y sigue la especificación de multimuestreo de OpenGL.', 'Dispersa un puñado de puntos de muestra dentro del píxel — dos, cuatro, ocho.', 'A medida que se dibuja cada triángulo, el hardware pregunta a cada punto de muestra: ¿estás dentro?', 'Las muestras que pasan se marcan como cubiertas, y cada una guarda su propia profundidad — de modo que dos triángulos que cruzan un píxel se ordenan correctamente, con precisión más fina que el píxel.', 'El único sombreado del píxel se escribe entonces solo en las muestras cubiertas.', 'Un píxel en un triángulo tiene todas sus muestras cubiertas por la misma superficie, en el mismo color — nada ganado, nada gastado.', 'Un píxel en la silueta tiene cinco de ocho muestras cubiertas: esas cinco llevan el color de la superficie, las otras tres lo que haya detrás.', 'Al final, las muestras se promedian — se resuelven — en el color que ves: cinco octavos de superficie, tres octavos de fondo.', 'Una vez resueltas, las muestras extra desaparecen — todo lo que sigue ve la misma rejilla plana que cualquier otra imagen.', 'Recuerda eso; es el mundo para el que está construido el siguiente método.'], ['Ese es todo el truco, y fíjate adónde fue el dinero.', 'Los interiores — la mayor parte de la pantalla, la mayor parte del tiempo — cuestan apenas más que ningún antialiasing: un sombreado, copiado entre las muestras.', 'Lo que compras es el artefacto que más gritó en los dos episodios anteriores: el borde geométrico — la silueta, la escalera en cada modelo.', 'Incluso la geometría más fina que un píxel — el mástil o el alambre de barandilla que el renderizado simple descarta — puede sobrevivir: si un punto de muestra cae sobre ella, se registra en el promedio final en lugar de desaparecer.', 'Para la era del renderizado directo, este fue el punto dulce: la mayor parte de la calidad de borde del supermuestreo a un pequeño múltiplo de su coste — el tráfico extra modesto, porque la profundidad y el color se comprimen bien — integrado en el hardware, esencialmente gratis de activar.', 'Bordes geométricos, resueltos — mientras el problema sea la geometría.'], ['Pero un sombreado por píxel también es la confesión.', 'Todo lo que está mal dentro de ese único sombreado se queda mal.', 'Un brillo especular que centellea y se arrastra al moverse la vista — aliasing de shader — se calcula una vez y se escribe en cada muestra cubierta, sin filtrar.', 'Una valla de tela metálica, o una rama dibujada como textura con sus agujeros recortados por una prueba alfa, sale peor: el recorte se decide por píxel, así que o sobreviven todas las muestras o ninguna, y el borde del recorte no recibe ninguna mezcla.', 'Y el brillo de textura — la pared de ladrillos minificada del episodio ciento nueve — no es asunto del MSAA en absoluto.', 'Eso es una textura leída con demasiada tosquedad, y pertenece a los episodios de filtrado y sus mipmaps.', 'El MSAA suaviza los contornos de las cosas; no puede ver dentro de ellas.', 'Entonces la industria cambió su forma de renderizar: el sombreado diferido hizo que los búferes de multimuestreo fueran incómodos y caros.', 'La próxima cura renuncia por completo a las muestras — y simplemente arregla la imagen terminada: FXAA.']]

IT = [['Parti dalla domanda che divide in due tutto questo finale di serie.', 'Il multisampling è una specie di filtraggio?', 'No — e la differenza è proprio il punto.', 'Gli episodi sul filtraggio riguardavano come si legge una texture: molti texel sotto un solo pixel, combinati in un colore.', "L'MSAA non lo tocca mai.", 'Risponde a una domanda diversa: non, di che colore è la superficie qui, ma, quanto di questo pixel copre?', 'Il supersampling, episodio scorso, pagava prezzo pieno a ogni campione — ombreggiatura inclusa.', 'La geometria viene testata in diversi punti dentro il pixel.', "L'ombreggiatura — la parte costosa — viene calcolata una volta per pixel, come se nulla fosse cambiato.", 'La copertura è supercampionata.', 'Il colore no.', 'Quindi quando un menu di impostazioni ti offre due, quattro, otto volte MSAA, il moltiplicatore conta le domande di copertura; le domande di colore restano a una volta, sempre.'], ["Ecco la macchina, che vive nell'hardware grafico e segue la specifica multisample di OpenGL.", 'Spargi una manciata di punti campione dentro il pixel — due, quattro, otto.', "Mentre ogni triangolo viene disegnato, l'hardware chiede a ogni punto campione: sei dentro?", 'I campioni che passano sono marcati coperti, e ciascuno conserva la propria profondità — così due triangoli che attraversano un pixel si ordinano correttamente, con precisione più fine del pixel.', "L'unica ombreggiatura del pixel viene poi scritta solo nei campioni coperti.", 'Un pixel in un triangolo ha ogni campione coperto dalla stessa superficie, nello stesso colore — niente guadagnato, niente speso.', 'Un pixel sulla sagoma ha cinque campioni su otto coperti: quei cinque portano il colore della superficie, gli altri tre ciò che sta dietro.', 'Alla fine, i campioni vengono mediati — risolti — nel colore che vedi: cinque ottavi di superficie, tre ottavi di sfondo.', 'Una volta risolti, i campioni extra sono spariti — tutto ciò che segue vede la stessa griglia piatta di qualsiasi altra immagine.', 'Ricordalo; è il mondo per cui è costruito il metodo successivo.'], ['Questo è tutto il trucco, e nota dove sono andati i soldi.', "Gli interni — la maggior parte dello schermo, la maggior parte del tempo — costano appena più di nessun anti-aliasing: un'ombreggiatura, copiata tra i campioni.", "Ciò che compri è l'artefatto che ha gridato più forte negli ultimi due episodi: il bordo geometrico — la sagoma, la scala su ogni modello.", "Anche la geometria più sottile di un pixel — l'albero o il filo della ringhiera che il rendering semplice scarta — può sopravvivere: se un punto campione ci cade sopra, si registra nella media finale invece di svanire.", "Per l'era del rendering in avanti, questo era il punto dolce: la maggior parte della qualità di bordo del supersampling a un piccolo multiplo del suo costo — il traffico extra modesto, perché profondità e colore si comprimono bene — integrato nell'hardware, essenzialmente gratuito da attivare.", 'Bordi geometrici, risolti — finché il problema è la geometria.'], ["Ma un'ombreggiatura per pixel è anche la confessione.", "Qualsiasi cosa sia sbagliata dentro quell'unica ombreggiatura resta sbagliata.", 'Un riflesso speculare che scintilla e striscia mentre la vista si muove — aliasing da shader — viene calcolato una volta e scritto in ogni campione coperto, senza filtro.', 'Una recinzione a maglie, o un ramo disegnato come texture con i buchi ritagliati da un test alfa, se la passa peggio: il ritaglio si decide per pixel, quindi o sopravvivono tutti i campioni o nessuno, e il bordo del ritaglio non riceve alcuna fusione.', "E il tremolio di texture — il muro di mattoni minificato dell'episodio centonove — non è affatto compito dell'MSAA.", 'Quella è una texture letta troppo grossolanamente, e appartiene agli episodi sul filtraggio e alle loro mipmap.', "L'MSAA leviga i contorni delle cose; non può vedere dentro di esse.", "Poi l'industria ha cambiato il suo modo di renderizzare: l'ombreggiatura differita ha reso i buffer multisample scomodi e costosi.", "La prossima cura rinuncia del tutto ai campioni — e aggiusta semplicemente l'immagine finita: FXAA."]]

PT_BR = [['Comece com a pergunta que parte ao meio todo este fim de série.', 'A multissamostragem é um tipo de filtragem?', 'Não — e a diferença é exatamente o ponto.', 'Os episódios de filtragem tratavam de como uma textura é lida: muitos texels sob um único pixel, combinados em uma cor.', 'O MSAA nunca toca nisso.', 'Ele responde a uma pergunta diferente: não, qual é a cor da superfície aqui, mas, quanto deste pixel ela cobre?', 'A supersamostragem, no episódio passado, pagou o preço cheio em cada amostra — sombreamento incluído.', 'A geometria é testada em vários pontos dentro do pixel.', 'O sombreamento — a parte cara — é calculado uma vez por pixel, como se nada tivesse mudado.', 'A cobertura é supersamostrada.', 'A cor, não.', 'Então, quando um menu de configurações oferece duas, quatro, oito vezes MSAA, o multiplicador conta as perguntas de cobertura; as perguntas de cor ficam em uma vez, sempre.'], ['Aqui está a maquinaria, que vive no hardware gráfico e segue a especificação de multissamostragem do OpenGL.', 'Espalhe um punhado de pontos de amostra dentro do pixel — dois, quatro, oito.', 'À medida que cada triângulo é desenhado, o hardware pergunta a cada ponto de amostra: você está dentro?', 'As amostras que passam são marcadas como cobertas, e cada uma guarda sua própria profundidade — de modo que dois triângulos cruzando um pixel se ordenam corretamente, com precisão mais fina que o pixel.', 'O único sombreamento do pixel é então escrito apenas nas amostras cobertas.', 'Um pixel em um triângulo tem todas as amostras cobertas pela mesma superfície, na mesma cor — nada ganho, nada gasto.', 'Um pixel na silhueta tem cinco de oito amostras cobertas: essas cinco carregam a cor da superfície, as outras três o que estiver atrás.', 'No fim, as amostras são mediadas — resolvidas — na cor que você vê: cinco oitavos de superfície, três oitavos de fundo.', 'Uma vez resolvidas, as amostras extras somem — tudo o que vem depois vê a mesma grade plana de qualquer outra imagem.', 'Lembre-se disso; é o mundo para o qual o próximo método foi construído.'], ['Esse é todo o truque, e repare para onde foi o dinheiro.', 'Os interiores — a maior parte da tela, na maior parte do tempo — custam pouco mais que nenhum anti-aliasing: um sombreamento, copiado entre as amostras.', 'O que você compra é o artefato que mais gritou nos dois últimos episódios: a aresta geométrica — a silhueta, a escada em cada modelo.', 'Até a geometria mais fina que um pixel — o mastro ou o fio do corrimão que a renderização simples descarta — pode sobreviver: se um ponto de amostra cai sobre ela, ela se registra na média final em vez de desaparecer.', 'Para a era da renderização direta, este foi o ponto ideal: a maior parte da qualidade de aresta da supersamostragem por um pequeno múltiplo do seu custo — o tráfego extra modesto, porque profundidade e cor comprimem bem — embutido no hardware, essencialmente gratuito de ligar.', 'Arestas geométricas, resolvidas — enquanto o problema for geometria.'], ['Mas um sombreamento por pixel também é a confissão.', 'Qualquer coisa errada dentro desse único sombreamento continua errada.', 'Um destaque especular que cintila e rasteja conforme a vista se move — aliasing de shader — é calculado uma vez e escrito em cada amostra coberta, sem filtragem.', 'Uma cerca de tela, ou um galho desenhado como textura com seus buracos recortados por um teste alfa, se sai pior: o recorte é decidido por pixel, então ou todas as amostras sobrevivem ou nenhuma, e a borda do recorte não recebe mistura alguma.', 'E o tremor de textura — a parede de tijolos minificada do episódio cento e nove — não é assunto do MSAA de jeito nenhum.', 'Isso é uma textura lida grosseiramente demais, e pertence aos episódios de filtragem e seus mipmaps.', 'O MSAA suaviza os contornos das coisas; ele não consegue ver dentro delas.', 'Então a indústria mudou o jeito de renderizar: o sombreamento diferido tornou os buffers de multissamostragem desajeitados e caros.', 'A próxima cura desiste das amostras por completo — e simplesmente conserta a imagem pronta: FXAA.']]

ZH = [['从那个把本系列整个结尾一分为二的问题开始。', '多重采样是一种滤波吗？', '不是——而区别正是关键所在。', '滤波那几集讲的是纹理如何被读取：许多纹素位于一个像素之下，合并成一个颜色。', 'MSAA 从不碰那个。', '它回答的是另一个问题：不是，这里的表面是什么颜色，而是，它覆盖了这个像素的多少？', '上一集的超级采样在每个样本上都付了全价——包括着色。', '几何在像素内的几个点上被测试。', '着色——昂贵的那部分——每个像素只计算一次，就好像什么都没变。', '覆盖率被超级采样。', '颜色没有。', '所以当设置菜单给你两倍、四倍、八倍 MSAA 时，倍数数的是覆盖问题；颜色问题永远停留在一倍。'], ['这就是那套机械，它住在图形硬件里，遵循 OpenGL 的多重采样规范。', '在像素里散布一小把采样点——二、四、八个。', '每当一个三角形被绘制时，硬件都会问每个采样点：你在里面吗？', '通过的样本被标记为已覆盖，并且每个都保留自己的深度——所以两个穿过一个像素的三角形能以比像素更精细的精度正确排序。', '然后，像素的单一着色只写入被覆盖的样本。', '一个三角形内部的像素，其每个样本都被同一表面以同一颜色覆盖——无所获，无所费。', '一个位于轮廓上的像素，八个样本中有五个被覆盖：那五个携带表面的颜色，另外三个携带后面的东西。', '最后，样本被平均——解析——成你看到的颜色：八分之五的表面，八分之三的背景。', '一旦解析完成，额外的样本就消失了——下游的一切看到的都是与任何其他图像相同的平面网格。', '记住这一点；下一个方法就是为那个世界而建的。'], ['这就是全部的诀窍，注意钱花到哪里去了。', '内部——屏幕的大部分、大多数时候——成本几乎不比完全没有抗锯齿高：一次着色，复制到各个样本上。', '你买到的正是前两集里喊得最响的那个伪影：几何边缘——每个模型上的轮廓与阶梯。', '甚至比像素更细的几何——普通渲染会丢弃的桅杆或栏杆铁丝——也能存活下来：如果一个采样点落在它上面，它会在最终平均中登记，而不是消失。', '对于前向渲染的时代，这是甜蜜点：以其成本的一小倍，获得超级采样的大部分边缘质量——额外的流量适中，因为深度和颜色压缩得很好——内置于硬件之中，开启起来基本上免费。', '几何边缘，解决了——只要问题是几何。'], ['但每像素一次着色也是它的自白。', '那次单一着色里错了的任何东西，都会一直错下去。', '一个随着视角移动而闪烁爬行的镜面高光——着色器混叠——只计算一次，写入每个被覆盖的样本，未经滤波。', '一道铁丝网栅栏，或者一根以纹理绘制、孔洞由 alpha 测试切出的树枝，下场更糟：切割是按像素决定的，所以要么每个样本都存活，要么一个都不存活，切口的边缘得不到任何混合。', '而纹理闪烁——第一百零九集里那面被缩小的砖墙——根本不是 MSAA 的职责范围。', '那是纹理被读取得太粗糙了，它属于滤波那几集和它们的 mipmap。', 'MSAA 平滑事物的轮廓；它看不进事物的内部。', '然后行业改变了渲染方式：延迟着色使得多重采样缓冲变得笨拙而昂贵。', '下一个解法彻底放弃了样本——直接修复成品图：FXAA。']]

PA = [['ਉਸ ਸਵਾਲ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ ਜੋ ਇਸ ਪੂਰੀ ਲੜੀ ਦੇ ਅੰਤ ਨੂੰ ਦੋ ਹਿੱਸਿਆਂ ਵਿੱਚ ਵੰਡਦਾ ਹੈ।', 'ਕੀ ਮਲਟੀਸੈਂਪਲਿੰਗ ਇੱਕ ਕਿਸਮ ਦੀ ਫਿਲਟਰਿੰਗ ਹੈ?', 'ਨਹੀਂ — ਅਤੇ ਫਰਕ ਹੀ ਅਸਲ ਗੱਲ ਹੈ।', 'ਫਿਲਟਰਿੰਗ ਐਪੀਸੋਡ ਇਸ ਬਾਰੇ ਸਨ ਕਿ ਇੱਕ ਟੈਕਸਚਰ ਕਿਵੇਂ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ: ਇੱਕ ਪਿਕਸਲ ਹੇਠ ਕਈ ਟੈਕਸਲ, ਇੱਕ ਰੰਗ ਵਿੱਚ ਮਿਲਾਏ ਗਏ।', 'MSAA ਇਸ ਨੂੰ ਕਦੇ ਨਹੀਂ ਛੂਹਦਾ।', 'ਇਹ ਇੱਕ ਵੱਖਰੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦਿੰਦਾ ਹੈ: ਇਹ ਨਹੀਂ ਕਿ ਇੱਥੇ ਸਤ੍ਹਾ ਦਾ ਰੰਗ ਕੀ ਹੈ, ਸਗੋਂ ਇਹ ਕਿ ਇਹ ਇਸ ਪਿਕਸਲ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਢੱਕਦੀ ਹੈ?', "ਸੁਪਰਸੈਂਪਲਿੰਗ, ਪਿਛਲੇ ਐਪੀਸੋਡ, ਹਰ ਸੈਂਪਲ 'ਤੇ ਪੂਰੀ ਕੀਮਤ ਅਦਾ ਕਰਦੀ ਸੀ — ਸ਼ੇਡਿੰਗ ਸਮੇਤ।", "ਜਿਓਮੈਟਰੀ ਪਿਕਸਲ ਦੇ ਅੰਦਰ ਕਈ ਬਿੰਦੂਆਂ 'ਤੇ ਪਰਖੀ ਜਾਂਦੀ ਹੈ।", 'ਸ਼ੇਡਿੰਗ — ਮਹਿੰਗਾ ਹਿੱਸਾ — ਪ੍ਰਤੀ ਪਿਕਸਲ ਇੱਕ ਵਾਰ ਗਿਣੀ ਜਾਂਦੀ ਹੈ, ਜਿਵੇਂ ਕੁਝ ਬਦਲਿਆ ਹੀ ਨਾ ਹੋਵੇ।', 'ਕਵਰੇਜ ਸੁਪਰਸੈਂਪਲ ਹੁੰਦੀ ਹੈ।', 'ਰੰਗ ਨਹੀਂ ਹੁੰਦਾ।', "ਇਸ ਲਈ ਜਦੋਂ ਇੱਕ ਸੈਟਿੰਗ ਮੈਨੂ ਤੁਹਾਨੂੰ ਦੋ ਗੁਣਾ, ਚਾਰ ਗੁਣਾ, ਅੱਠ ਗੁਣਾ MSAA ਦਿੰਦਾ ਹੈ, ਤਾਂ ਗੁਣਕ ਕਵਰੇਜ ਸਵਾਲਾਂ ਨੂੰ ਗਿਣਦਾ ਹੈ; ਰੰਗ ਦੇ ਸਵਾਲ ਇੱਕ ਗੁਣਾ 'ਤੇ ਰਹਿੰਦੇ ਹਨ, ਹਮੇਸ਼ਾ।"], ['ਇਹ ਹੈ ਉਹ ਮਸ਼ੀਨਰੀ, ਜੋ ਗ੍ਰਾਫਿਕਸ ਹਾਰਡਵੇਅਰ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ ਅਤੇ OpenGL ਮਲਟੀਸੈਂਪਲ ਨਿਰਧਾਰਨ ਦੀ ਪਾਲਣਾ ਕਰਦੀ ਹੈ।', 'ਪਿਕਸਲ ਦੇ ਅੰਦਰ ਮੁੱਠੀ ਭਰ ਸੈਂਪਲ ਬਿੰਦੂ ਖਿਲਾਰੋ — ਦੋ, ਚਾਰ, ਅੱਠ।', 'ਜਿਵੇਂ ਹੀ ਹਰ ਤਿਕੋਣ ਖਿੱਚਿਆ ਜਾਂਦਾ ਹੈ, ਹਾਰਡਵੇਅਰ ਹਰ ਸੈਂਪਲ ਬਿੰਦੂ ਨੂੰ ਪੁੱਛਦਾ ਹੈ: ਕੀ ਤੂੰ ਅੰਦਰ ਹੈਂ?', "ਜੋ ਸੈਂਪਲ ਪਾਸ ਹੁੰਦੇ ਹਨ ਉਹ ਢੱਕੇ ਹੋਏ ਵਜੋਂ ਚਿੰਨ੍ਹਿਤ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਹਰ ਇੱਕ ਆਪਣੀ ਡੂੰਘਾਈ ਰੱਖਦਾ ਹੈ — ਇਸ ਲਈ ਇੱਕ ਪਿਕਸਲ ਨੂੰ ਪਾਰ ਕਰਨ ਵਾਲੇ ਦੋ ਤਿਕੋਣ ਸਹੀ ਤਰ੍ਹਾਂ ਛਾਂਟਦੇ ਹਨ, ਪਿਕਸਲ ਨਾਲੋਂ ਬਾਰੀਕ ਸ਼ੁੱਧਤਾ 'ਤੇ।", 'ਫਿਰ ਪਿਕਸਲ ਦੀ ਇੱਕੋ ਸ਼ੇਡਿੰਗ ਸਿਰਫ਼ ਢੱਕੇ ਹੋਏ ਸੈਂਪਲਾਂ ਵਿੱਚ ਲਿਖੀ ਜਾਂਦੀ ਹੈ।', 'ਇੱਕ ਤਿਕੋਣ ਅੰਦਰ ਇੱਕ ਪਿਕਸਲ ਦਾ ਹਰ ਸੈਂਪਲ ਇੱਕੋ ਸਤ੍ਹਾ ਨਾਲ, ਇੱਕੋ ਰੰਗ ਵਿੱਚ ਢੱਕਿਆ ਹੁੰਦਾ ਹੈ — ਨਾ ਕੁਝ ਹਾਸਲ, ਨਾ ਕੁਝ ਖਰਚ।', "ਰੂਪ-ਰੇਖਾ 'ਤੇ ਇੱਕ ਪਿਕਸਲ ਦੇ ਅੱਠ ਵਿੱਚੋਂ ਪੰਜ ਸੈਂਪਲ ਢੱਕੇ ਹੁੰਦੇ ਹਨ: ਉਹ ਪੰਜ ਸਤ੍ਹਾ ਦਾ ਰੰਗ ਲੈਂਦੇ ਹਨ, ਬਾਕੀ ਤਿੰਨ ਪਿੱਛੇ ਜੋ ਕੁਝ ਹੈ ਉਹ ਲੈਂਦੇ ਹਨ।", 'ਅੰਤ ਵਿੱਚ, ਸੈਂਪਲਾਂ ਦਾ ਔਸਤ — ਰੈਜ਼ੋਲਵ — ਉਸ ਰੰਗ ਵਿੱਚ ਕੱਢਿਆ ਜਾਂਦਾ ਹੈ ਜੋ ਤੁਸੀਂ ਵੇਖਦੇ ਹੋ: ਅੱਠਵਾਂ-ਪੰਜ ਸਤ੍ਹਾ, ਅੱਠਵਾਂ-ਤਿੰਨ ਪਿਛੋਕੜ।', 'ਇੱਕ ਵਾਰ ਰੈਜ਼ੋਲਵ ਹੋਣ ਤੋਂ ਬਾਅਦ, ਵਾਧੂ ਸੈਂਪਲ ਖਤਮ ਹੋ ਜਾਂਦੇ ਹਨ — ਥੱਲੇ ਵੱਲ ਸਭ ਕੁਝ ਉਹੀ ਸਮਤਲ ਗਰਿੱਡ ਵੇਖਦਾ ਹੈ ਜਿਵੇਂ ਕੋਈ ਹੋਰ ਤਸਵੀਰ।', 'ਇਹ ਯਾਦ ਰੱਖੋ; ਇਹ ਉਹ ਦੁਨੀਆ ਹੈ ਜਿਸ ਲਈ ਅਗਲਾ ਤਰੀਕਾ ਬਣਾਇਆ ਗਿਆ ਹੈ।'], ['ਇਹੀ ਪੂਰੀ ਚਾਲ ਹੈ, ਅਤੇ ਧਿਆਨ ਦਿਓ ਪੈਸਾ ਕਿੱਥੇ ਗਿਆ।', 'ਅੰਦਰਲੇ ਹਿੱਸੇ — ਜ਼ਿਆਦਾਤਰ ਸਕ੍ਰੀਨ, ਜ਼ਿਆਦਾਤਰ ਸਮਾਂ — ਬਿਨਾਂ ਕਿਸੇ ਐਂਟੀ-ਅਲਾਇਸਿੰਗ ਨਾਲੋਂ ਮੁਸ਼ਕਿਲ ਨਾਲ ਜ਼ਿਆਦਾ ਖਰਚ ਹੁੰਦੇ ਹਨ: ਇੱਕ ਸ਼ੇਡਿੰਗ, ਸੈਂਪਲਾਂ ਵਿੱਚ ਕਾਪੀ ਕੀਤੀ ਗਈ।', "ਤੁਸੀਂ ਜੋ ਖਰੀਦਦੇ ਹੋ ਉਹ ਉਹੀ ਕਲਾ-ਕਮਜ਼ੋਰੀ ਹੈ ਜੋ ਪਿਛਲੇ ਦੋ ਐਪੀਸੋਡਾਂ ਵਿੱਚ ਸਭ ਤੋਂ ਉੱਚੀ ਚੀਖੀ: ਜਿਓਮੈਟ੍ਰਿਕ ਕਿਨਾਰਾ — ਰੂਪ-ਰੇਖਾ, ਹਰ ਮਾਡਲ 'ਤੇ ਪੌੜੀ।", "ਇੱਕ ਪਿਕਸਲ ਨਾਲੋਂ ਪਤਲੀ ਜਿਓਮੈਟਰੀ ਵੀ — ਮਸਤੂਲ ਜਾਂ ਰੇਲਿੰਗ ਦੀ ਤਾਰ ਜਿਸ ਨੂੰ ਸਾਦਾ ਰੈਂਡਰਿੰਗ ਸੁੱਟ ਦਿੰਦੀ ਹੈ — ਬਚ ਸਕਦੀ ਹੈ: ਜੇ ਇੱਕ ਸੈਂਪਲ ਬਿੰਦੂ ਇਸ 'ਤੇ ਪੈਂਦਾ ਹੈ, ਤਾਂ ਇਹ ਗਾਇਬ ਹੋਣ ਦੀ ਬਜਾਏ ਅੰਤਿਮ ਔਸਤ ਵਿੱਚ ਦਰਜ ਹੋ ਜਾਂਦੀ ਹੈ।", "ਫਾਰਵਰਡ ਰੈਂਡਰਿੰਗ ਦੇ ਯੁੱਗ ਲਈ, ਇਹ ਸੁਨਹਿਰੀ ਬਿੰਦੂ ਸੀ: ਇਸਦੀ ਲਾਗਤ ਦੇ ਛੋਟੇ ਗੁਣਕ 'ਤੇ ਸੁਪਰਸੈਂਪਲਿੰਗ ਦੀ ਜ਼ਿਆਦਾਤਰ ਕਿਨਾਰਾ-ਗੁਣਵੱਤਾ — ਵਾਧੂ ਟ੍ਰੈਫਿਕ ਮਾਮੂਲੀ, ਕਿਉਂਕਿ ਡੂੰਘਾਈ ਅਤੇ ਰੰਗ ਚੰਗੀ ਤਰ੍ਹਾਂ ਸੁੰਗੜਦੇ ਹਨ — ਹਾਰਡਵੇਅਰ ਵਿੱਚ ਬਣਿਆ, ਚਾਲੂ ਕਰਨ ਲਈ ਅਸਲ ਵਿੱਚ ਮੁਫ਼ਤ।", 'ਜਿਓਮੈਟ੍ਰਿਕ ਕਿਨਾਰੇ, ਹੱਲ ਹੋ ਗਏ — ਜਦ ਤੱਕ ਸਮੱਸਿਆ ਜਿਓਮੈਟਰੀ ਹੈ।'], ['ਪਰ ਪ੍ਰਤੀ ਪਿਕਸਲ ਇੱਕ ਸ਼ੇਡਿੰਗ ਇਕਬਾਲੀਆ ਬਿਆਨ ਵੀ ਹੈ।', 'ਉਸ ਇੱਕੋ ਸ਼ੇਡਿੰਗ ਦੇ ਅੰਦਰ ਜੋ ਕੁਝ ਗਲਤ ਹੈ ਉਹ ਗਲਤ ਹੀ ਰਹਿੰਦਾ ਹੈ।', 'ਇੱਕ ਸਪੈਕਿਊਲਰ ਹਾਈਲਾਈਟ ਜੋ ਨਜ਼ਰ ਦੇ ਹਿੱਲਣ ਨਾਲ ਚਮਕਦੀ ਅਤੇ ਰੀਂਗਦੀ ਹੈ — ਸ਼ੇਡਰ ਅਲਾਇਸਿੰਗ — ਇੱਕ ਵਾਰ ਗਿਣੀ ਜਾਂਦੀ ਹੈ ਅਤੇ ਹਰ ਢੱਕੇ ਸੈਂਪਲ ਵਿੱਚ ਲਿਖੀ ਜਾਂਦੀ ਹੈ, ਬਿਨਾਂ ਫਿਲਟਰ।', 'ਇੱਕ ਚੇਨ-ਲਿੰਕ ਵਾੜ, ਜਾਂ ਇੱਕ ਟਾਹਣੀ ਜੋ ਇੱਕ ਟੈਕਸਚਰ ਵਜੋਂ ਖਿੱਚੀ ਗਈ ਹੈ ਜਿਸ ਦੇ ਛੇਕ ਅਲਫ਼ਾ ਟੈਸਟ ਨਾਲ ਕੱਟੇ ਗਏ ਹਨ, ਹੋਰ ਵੀ ਮਾੜੀ ਹਾਲਤ ਵਿੱਚ ਹੈ: ਕੱਟ ਪ੍ਰਤੀ ਪਿਕਸਲ ਤੈਅ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਜਾਂ ਤਾਂ ਹਰ ਸੈਂਪਲ ਬਚਦਾ ਹੈ ਜਾਂ ਕੋਈ ਨਹੀਂ, ਅਤੇ ਕਟਆਊਟ ਦੇ ਕਿਨਾਰੇ ਨੂੰ ਕੋਈ ਮਿਸ਼ਰਣ ਨਹੀਂ ਮਿਲਦਾ।', 'ਅਤੇ ਟੈਕਸਚਰ ਦੀ ਲਿਸ਼ਕ — ਇੱਕ ਸੌ ਨੌਵੇਂ ਐਪੀਸੋਡ ਦੀ ਛੋਟੀ ਕੀਤੀ ਇੱਟਾਂ ਵਾਲੀ ਕੰਧ — MSAA ਦਾ ਵਿਭਾਗ ਬਿਲਕੁਲ ਨਹੀਂ ਹੈ।', 'ਇਹ ਇੱਕ ਟੈਕਸਚਰ ਹੈ ਜੋ ਬਹੁਤ ਮੋਟੇ ਤਰੀਕੇ ਨਾਲ ਪੜ੍ਹਿਆ ਜਾ ਰਿਹਾ ਹੈ, ਅਤੇ ਇਹ ਫਿਲਟਰਿੰਗ ਐਪੀਸੋਡਾਂ ਅਤੇ ਉਹਨਾਂ ਦੇ ਮਿਪਮੈਪਾਂ ਨਾਲ ਸਬੰਧਤ ਹੈ।', 'MSAA ਚੀਜ਼ਾਂ ਦੀਆਂ ਰੂਪ-ਰੇਖਾਵਾਂ ਨੂੰ ਨਰਮ ਕਰਦਾ ਹੈ; ਇਹ ਉਹਨਾਂ ਦੇ ਅੰਦਰ ਨਹੀਂ ਵੇਖ ਸਕਦਾ।', 'ਫਿਰ ਉਦਯੋਗ ਨੇ ਆਪਣਾ ਰੈਂਡਰ ਕਰਨ ਦਾ ਤਰੀਕਾ ਬਦਲਿਆ: ਡੈਫਰਡ ਸ਼ੇਡਿੰਗ ਨੇ ਮਲਟੀਸੈਂਪਲ ਬਫ਼ਰਾਂ ਨੂੰ ਔਖਾ ਅਤੇ ਮਹਿੰਗਾ ਬਣਾ ਦਿੱਤਾ।', 'ਅਗਲਾ ਇਲਾਜ ਸੈਂਪਲਾਂ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਛੱਡ ਦਿੰਦਾ ਹੈ — ਅਤੇ ਬਸ ਮੁਕੰਮਲ ਤਸਵੀਰ ਨੂੰ ਠੀਕ ਕਰਦਾ ਹੈ: FXAA।']]
PT_PT = [[s.replace("elétrons", "eletrões").replace("eletrón", "eletrão").replace("fotômetro", "fotómetro") for s in beat] for beat in PT_BR]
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
        with open(os.path.join(SUBS, f"msaa.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "msaa.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Coverage Is Not Color', 2: 'Coverage, Depth, Resolve', 3: 'Edges for Almost Free', 4: 'The Blind Spots'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is MSAA ({NAMES[lang]})",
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
