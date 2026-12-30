"""Subtitles for the ACEScg episode — What is ACEScg? (Ep131)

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

Outputs: subtitles/acescg.<lang>.srt for the eight languages (timed
against the PLAIN cut; join_umbrella shifts them by the intro-card
duration when embedding) plus subtitles/acescg.en.studio.srt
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





FR = [["ProPhoto RGB, vu dans l'épisode précédent, était la réponse de la photographie à un problème familier : chaque appareil inventait ses propres nombres.", "Le cinéma avait le même problème, en plus grand — caméras, moteurs de rendu et laboratoires de finition parlaient tous des langages de couleur différents, et l'aspect d'un film restait prisonnier du pipeline qui l'avait construit.", "L'Academy of Motion Picture Arts and Sciences a répondu avec ACES — le Academy Color Encoding System : un système ouvert, neutre vis-à-vis des fabricants, construit autour d'une seule idée.", "Ses nombres sont référés à la scène : chaque valeur est proportionnelle à la lumière de la scène elle-même, et non à la luminosité d'un écran.", "N'importe quelle source peut y entrer, le travail se fait dans un seul foyer commun, et le résultat peut être rendu plus tard pour n'importe quel écran — y compris des écrans qui n'existent pas encore."], ["Au centre se trouve ACES2065-1, le codage d'échange et d'archivage, inscrit comme la norme SMPTE ST 2065-1.", "Ses primaires, appelées AP0, sont imaginaires — aucune lumière réelle ne les produit — et leur triangle englobe tout le lieu visible, de sorte qu'aucune couleur visible n'a jamais besoin d'une valeur négative.", 'Son blanc se situe près de D60, et il voyage sous forme de fichiers OpenEXR en demi-flottants.', 'ACEScg garde ce même blanc mais adopte un second jeu de primaires, AP1 : un triangle plus petit, plus proche des écrans réels, qui englobe encore bien plus que ce que tout écran peut montrer.', 'Un triangle est fait pour tout garder, pour toujours.', "L'autre est fait pour qu'on y travaille."], ['ACEScg est cet espace de travail — le foyer du rendu et du compositing — et il reste linéaire : des valeurs toujours proportionnelles à la lumière de la scène.', "C'est pourquoi les mathématiques s'y comportent bien.", 'Additionner deux lumières additionne.', 'Le flou mélange la lumière comme la lumière elle-même se mélange.', "Les calques se composent sans les bords courbés qu'un espace codé en gamma produirait.", "Les primaires extrêmes d'AP0 peuvent rendre certaines de ces opérations étranges ; AP1 les maintient correctes.", "La famille a aussi des sœurs pour l'étalonnage : ACEScc est un logarithme pur sur AP1, et ACEScct ajoute un pied linéaire sous 0,0078125, pour que les commandes de l'étalonneur se ressentent comme un log de film.", "D'où la règle de travail : archiver et échanger en ACES2065-1, rendre et composer en ACEScg, étalonner en ACEScct."], ["Convertir entre AP0 et AP1 n'est qu'un changement de primaires par matrice — le blanc est le même — donc l'aller-retour ne perd rien.", 'Mais les trois mêmes nombres signifient des couleurs différentes dans les deux codages, et réétiqueter des valeurs sans les convertir est une erreur de pipeline classique : les nombres survivent, la couleur non.', "Les valeurs sont en virgule flottante et sans borne : un diffuseur parfait dans la lumière de référence vaut un, et les éléments lumineux de la scène montent bien au-dessus de un, sans plafond d'écrêtage par conception.", 'Là où ProPhoto était la réponse « tout garder » de la photographie, ACES est celle du cinéma.', 'Ensuite, un autre format de travail linéaire à la scène, conçu pour la haute dynamique — celui-ci venu du monde Windows et DirectX : scRGB.']]


ES = [['ProPhoto RGB, del episodio anterior, fue la respuesta de la fotografía fija a un problema familiar: cada dispositivo inventaba sus propios números.', 'El cine tenía el mismo problema, más grande: cámaras, renderizadores y casas de acabado hablaban lenguajes de color distintos, y el aspecto de una película quedaba atrapado en el pipeline que la había construido.', 'La Academy of Motion Picture Arts and Sciences respondió con ACES —el Academy Color Encoding System—: un sistema abierto, neutral respecto a los fabricantes, construido alrededor de una sola idea.', 'Sus números están referidos a la escena: cada valor es proporcional a la luz de la propia escena, no al brillo de una pantalla.', 'Cualquier fuente puede entrar, el trabajo ocurre en un único hogar común, y el resultado puede renderizarse después para cualquier pantalla, incluidas pantallas que aún no existen.'], ['En el centro está ACES2065-1, la codificación de intercambio y archivo, escrita como el estándar SMPTE ST 2065-1.', 'Sus primarios, llamados AP0, son imaginarios —ninguna luz real los produce— y su triángulo encierra todo el locus visible, de modo que ningún color visible necesita jamás un valor negativo.', 'Su blanco se sitúa cerca de D60, y viaja como archivos OpenEXR de coma flotante de media precisión.', 'ACEScg mantiene ese mismo blanco pero cambia a un segundo conjunto de primarios, AP1: un triángulo más pequeño, más cercano a las pantallas reales, que aún encierra mucho más de lo que cualquier pantalla puede mostrar.', 'Un triángulo está hecho para guardarlo todo, para siempre.', 'El otro está hecho para trabajar en él.'], ['ACEScg es ese espacio de trabajo —el hogar del renderizado y la composición— y se mantiene lineal: valores todavía proporcionales a la luz de la escena.', 'Por eso las matemáticas se comportan allí.', 'Sumar dos luces suma.', 'El desenfoque mezcla la luz como la luz se mezcla.', 'Las capas se componen sin los bordes torcidos que daría un espacio codificado en gamma.', 'Los primarios extremos de AP0 pueden hacer que algunas de esas operaciones produzcan resultados extraños; AP1 las mantiene bajo control.', 'La familia también tiene hermanos de etalonaje: ACEScc es un logaritmo puro sobre AP1, y ACEScct añade un pie lineal por debajo de 0,0078125, para que los controles del colorista se sientan como el log de película.', 'De ahí la regla de trabajo: archivar e intercambiar en ACES2065-1, renderizar y componer en ACEScg, etalonar en ACEScct.'], ['Convertir entre AP0 y AP1 es solo un cambio de primarios por matriz —el blanco es el mismo—, así que el viaje de ida y vuelta no pierde nada.', 'Pero los mismos tres números significan colores diferentes en las dos codificaciones, y reetiquetar valores sin convertirlos es un error clásico de pipeline: los números sobreviven, el color no.', 'Los valores son de coma flotante y sin límites: un difusor perfecto en la luz de referencia se asigna a uno, y los elementos brillantes de la escena llegan muy por encima de uno, sin techo de recorte por diseño.', 'Donde ProPhoto fue la respuesta de «guardarlo todo» de la fotografía fija, ACES es la del cine.', 'A continuación, otro formato de trabajo lineal a la escena construido para el alto rango dinámico —este del mundo de Windows y DirectX—: scRGB.']]


IT = [["ProPhoto RGB, dall'episodio precedente, era la risposta della fotografia a un problema familiare: ogni dispositivo inventava i propri numeri.", "Il cinema aveva lo stesso problema, più grande — fotocamere, renderer e case di finitura parlavano tutti linguaggi del colore diversi, e l'aspetto di un film restava intrappolato nella pipeline che lo aveva costruito.", "L'Academy of Motion Picture Arts and Sciences ha risposto con ACES — l'Academy Color Encoding System: un sistema aperto, neutrale rispetto ai produttori, costruito intorno a un'unica idea.", 'I suoi numeri sono riferiti alla scena: ogni valore è proporzionale alla luce della scena stessa, non alla luminosità di un display.', "Qualsiasi sorgente può entrare, il lavoro avviene in un'unica casa comune, e il risultato può essere renderizzato in seguito per qualsiasi schermo — compresi schermi che non esistono ancora."], ['Al centro si trova ACES2065-1, la codifica di interscambio e archivio, scritta come standard SMPTE ST 2065-1.', "I suoi primari, chiamati AP0, sono immaginari — nessuna luce reale li produce — e il loro triangolo racchiude l'intero luogo visibile, così nessun colore visibile ha mai bisogno di un valore negativo.", 'Il suo bianco si trova vicino a D60, e viaggia come file OpenEXR in virgola mobile a mezza precisione.', 'ACEScg mantiene lo stesso bianco ma adotta un secondo insieme di primari, AP1: un triangolo più piccolo, più vicino ai display reali, che racchiude ancora molto più di quanto qualsiasi schermo possa mostrare.', 'Un triangolo è fatto per conservare tutto, per sempre.', "L'altro è fatto per lavorarci dentro."], ['ACEScg è quello spazio di lavoro — la casa del rendering e del compositing — e resta lineare: valori ancora proporzionali alla luce della scena.', 'Ecco perché lì la matematica si comporta bene.', 'Sommare due luci somma.', 'La sfocatura mescola la luce come la luce si mescola.', 'I livelli si compongono senza i bordi piegati che darebbe uno spazio codificato in gamma.', 'I primari estremi di AP0 possono far produrre a certe operazioni risultati strani; AP1 le mantiene corrette.', 'La famiglia ha anche fratelli per la correzione colore: ACEScc è un logaritmo puro su AP1, e ACEScct aggiunge un piede lineare sotto 0,0078125, così i controlli del colorista si sentono come il log della pellicola.', 'Da qui la regola di lavoro: archiviare e scambiare in ACES2065-1, renderizzare e comporre in ACEScg, correggere in ACEScct.'], ['Convertire tra AP0 e AP1 è solo un cambio di primari tramite matrice — il bianco è lo stesso — quindi il viaggio di andata e ritorno non perde nulla.', 'Ma gli stessi tre numeri significano colori diversi nelle due codifiche, e rietichettare valori senza convertirli è un classico errore di pipeline: i numeri sopravvivono, il colore no.', 'I valori sono in virgola mobile e senza limiti: un diffusore perfetto nella luce di riferimento corrisponde a uno, e gli elementi luminosi della scena arrivano molto sopra uno, senza un tetto di clipping per progetto.', 'Dove ProPhoto era la risposta «conserva tutto» della fotografia, ACES è quella del cinema.', "Poi, un altro formato di lavoro lineare alla scena costruito per l'alta gamma dinamica — questo dal mondo Windows e DirectX: scRGB."]]


PT_BR = [['O ProPhoto RGB, do episódio anterior, foi a resposta da fotografia a um problema familiar: cada dispositivo inventava os seus próprios números.', 'O cinema tinha o mesmo problema, maior — câmeras, renderizadores e casas de finalização falavam línguas de cor diferentes, e o visual de um filme ficava preso ao pipeline que o construiu.', 'A Academy of Motion Picture Arts and Sciences respondeu com o ACES — o Academy Color Encoding System: um sistema aberto, neutro em relação aos fabricantes, construído em torno de uma única ideia.', 'Os seus números são referidos à cena: cada valor é proporcional à luz da própria cena, não ao brilho de uma tela.', 'Qualquer fonte pode entrar, o trabalho acontece em um único lar comum, e o resultado pode ser renderizado depois para qualquer tela — incluindo telas que ainda não existem.'], ['No centro está o ACES2065-1, a codificação de intercâmbio e arquivo, registrada como o padrão SMPTE ST 2065-1.', 'Os seus primários, chamados AP0, são imaginários — nenhuma luz real os produz — e o seu triângulo envolve todo o locus visível, de modo que nenhuma cor visível precisa de um valor negativo.', 'O seu branco fica perto de D60, e ele viaja como arquivos OpenEXR de ponto flutuante de meia precisão.', 'O ACEScg mantém esse mesmo branco, mas troca por um segundo conjunto de primários, AP1: um triângulo menor, mais próximo das telas reais, que ainda envolve muito mais do que qualquer tela pode mostrar.', 'Um triângulo foi feito para guardar tudo, para sempre.', 'O outro foi feito para se trabalhar nele.'], ['O ACEScg é esse espaço de trabalho — o lar da renderização e da composição — e continua linear: valores ainda proporcionais à luz da cena.', 'É por isso que a matemática se comporta lá.', 'Somar duas luzes soma.', 'O desfoque mistura a luz como a luz se mistura.', 'As camadas se compõem sem as bordas tortas que um espaço codificado em gama daria.', 'Os primários extremos do AP0 podem fazer algumas dessas operações produzirem resultados estranhos; o AP1 as mantém bem-comportadas.', 'A família também tem irmãos de gradação: o ACEScc é um logaritmo puro sobre o AP1, e o ACEScct adiciona um pé linear abaixo de 0,0078125, para que os controles do colorista pareçam o log do filme.', 'Daí a regra de trabalho: arquivar e intercambiar em ACES2065-1, renderizar e compor em ACEScg, gradar em ACEScct.'], ['Converter entre AP0 e AP1 é apenas uma mudança de primários por matriz — o branco é o mesmo —, então a ida e volta não perde nada.', 'Mas os mesmos três números significam cores diferentes nas duas codificações, e rotular valores de novo sem convertê-los é um erro clássico de pipeline: os números sobrevivem, a cor não.', 'Os valores são de ponto flutuante e ilimitados: um difusor perfeito na luz de referência corresponde a um, e os elementos brilhantes da cena vão muito acima de um, sem teto de corte por projeto.', 'Onde o ProPhoto foi a resposta «guarde tudo» da fotografia, o ACES é a do cinema.', 'A seguir, outro formato de trabalho linear à cena feito para a alta faixa dinâmica — este do mundo Windows e DirectX: scRGB.']]


PT_PT = [['O ProPhoto RGB, do episódio anterior, foi a resposta da fotografia a um problema familiar: cada dispositivo inventava os seus próprios números.', 'O cinema tinha o mesmo problema, maior — câmaras, renderizadores e casas de finalização falavam línguas de cor diferentes, e o aspeto de um filme ficava preso ao pipeline que o construiu.', 'A Academy of Motion Picture Arts and Sciences respondeu com o ACES — o Academy Color Encoding System: um sistema aberto, neutro em relação aos fabricantes, construído em torno de uma única ideia.', 'Os seus números são referidos à cena: cada valor é proporcional à luz da própria cena, não ao brilho de um ecrã.', 'Qualquer fonte pode entrar, o trabalho acontece num único lar comum, e o resultado pode ser renderizado depois para qualquer ecrã — incluindo ecrãs que ainda não existem.'], ['No centro está o ACES2065-1, a codificação de intercâmbio e arquivo, registada como a norma SMPTE ST 2065-1.', 'Os seus primários, chamados AP0, são imaginários — nenhuma luz real os produz — e o seu triângulo envolve todo o locus visível, de modo que nenhuma cor visível precisa de um valor negativo.', 'O seu branco fica perto de D60, e ele viaja como ficheiros OpenEXR de vírgula flutuante de meia precisão.', 'O ACEScg mantém esse mesmo branco, mas troca por um segundo conjunto de primários, AP1: um triângulo menor, mais próximo dos ecrãs reais, que ainda envolve muito mais do que qualquer ecrã pode mostrar.', 'Um triângulo foi feito para guardar tudo, para sempre.', 'O outro foi feito para se trabalhar nele.'], ['O ACEScg é esse espaço de trabalho — o lar da renderização e da composição — e continua linear: valores ainda proporcionais à luz da cena.', 'É por isso que a matemática se comporta lá.', 'Somar duas luzes soma.', 'O desfoque mistura a luz como a luz se mistura.', 'As camadas compõem-se sem as arestas tortas que um espaço codificado em gama daria.', 'Os primários extremos do AP0 podem fazer algumas dessas operações produzirem resultados estranhos; o AP1 mantém-nas bem comportadas.', 'A família também tem irmãos de gradação: o ACEScc é um logaritmo puro sobre o AP1, e o ACEScct acrescenta um pé linear abaixo de 0,0078125, para que os controlos do colorista pareçam o log do filme.', 'Daí a regra de trabalho: arquivar e trocar em ACES2065-1, renderizar e compor em ACEScg, gradar em ACEScct.'], ['Converter entre AP0 e AP1 é apenas uma mudança de primários por matriz — o branco é o mesmo —, logo a ida e volta não perde nada.', 'Mas os mesmos três números significam cores diferentes nas duas codificações, e rotular valores de novo sem os converter é um erro clássico de pipeline: os números sobrevivem, a cor não.', 'Os valores são de vírgula flutuante e ilimitados: um difusor perfeito na luz de referência corresponde a um, e os elementos brilhantes da cena vão muito acima de um, sem teto de corte por conceção.', 'Onde o ProPhoto foi a resposta «guarde tudo» da fotografia, o ACES é a do cinema.', 'A seguir, outro formato de trabalho linear à cena feito para a alta gama dinâmica — este do mundo Windows e DirectX: scRGB.']]


ZH = [['上一集的ProPhoto RGB,是静态摄影对一个熟悉问题的回答:每个设备都发明自己的数字。', '电影有同样的问题,而且更大——摄影机、渲染器和后期公司都说着不同的颜色语言,一部电影的外观被困在构建它的流程里。', '美国电影艺术与科学学院用ACES作答——学院颜色编码系统:一个开放的、不偏向任何厂商的系统,围绕一个理念构建。', '它的数字是场景参照的:每个值都与场景本身的光成正比,而不是与任何显示器的亮度成正比。', '任何来源都可以进入,工作在一个共同的家里进行,结果可以在以后为任何屏幕渲染——包括尚不存在的屏幕。'], ['核心是ACES2065-1,即交换与归档编码,被写为SMPTE标准ST 2065-1。', '它的基色称为AP0,是虚构的——没有真实的光能产生它们——它们的三角形包围了整个可见轨迹,所以任何可见颜色都不需要负值。', '它的白点接近D60,并以半精度浮点OpenEXR文件的形式传递。', 'ACEScg保留同一个白点,但换上第二组基色AP1:一个更小的三角形,更接近真实显示器,仍然包围着远超任何屏幕所能显示的范围。', '一个三角形是为了永远保存一切。', '另一个是为了在其中工作。'], ['ACEScg就是那个工作空间——渲染与合成的家——并且保持线性:数值仍与场景光成正比。', '这就是为什么数学在那里表现正常。', '两束光相加就是相加。', '模糊像光本身混合那样混合光。', '图层合成时不会出现伽马编码空间会带来的弯曲边缘。', 'AP0的极端基色会让其中一些操作产生奇怪的结果;AP1让它们保持良好。', '这个家族还有调色兄弟:ACEScc是AP1上的纯对数,ACEScct在0.0078125以下加了一个线性趾部,让调色师的控制感觉像电影对数。', '于是有了这个系统的工作规则:用ACES2065-1归档和交换,用ACEScg渲染和合成,用ACEScct调色。'], ['在AP0和AP1之间转换只是基色的矩阵变换——白点相同——所以往返不会丢失任何东西。', '但同样的三个数字在两种编码中意味着不同的颜色,不转换就重新标记数值是经典的流程错误:数字活了下来,颜色没有。', '这些数值是浮点的、无界的:参考光下的完美漫反射体映射为一,场景中的明亮元素远高于一,按设计没有裁剪上限。', 'ProPhoto是静态摄影的「保留一切」答案,而ACES是电影的。', '接下来是另一个为高动态范围构建的场景线性工作格式——这个来自Windows和DirectX的世界:scRGB。']]


PA = [['ਪਿਛਲੇ ਐਪੀਸੋਡ ਦਾ ProPhoto RGB, ਸਥਿਰ ਫੋਟੋਗ੍ਰਾਫੀ ਦਾ ਇੱਕ ਜਾਣੇ-ਪਛਾਣੇ ਮਸਲੇ ਦਾ ਜਵਾਬ ਸੀ: ਹਰ ਡਿਵਾਈਸ ਆਪਣੇ ਨੰਬਰ ਘੜਦਾ ਸੀ।', 'ਸਿਨੇਮਾ ਨੂੰ ਉਹੀ ਸਮੱਸਿਆ ਸੀ, ਵੱਡੀ — ਕੈਮਰੇ, ਰੈਂਡਰਰ ਅਤੇ ਫਿਨਿਸ਼ਿੰਗ ਘਰ ਸਭ ਵੱਖ-ਵੱਖ ਰੰਗ ਭਾਸ਼ਾਵਾਂ ਬੋਲਦੇ ਸਨ, ਅਤੇ ਇੱਕ ਫਿਲਮ ਦਾ ਲੁੱਕ ਉਸੇ ਪਾਈਪਲਾਈਨ ਵਿੱਚ ਫਸਿਆ ਰਹਿੰਦਾ ਸੀ ਜਿਸ ਨੇ ਉਸ ਨੂੰ ਬਣਾਇਆ ਸੀ।', 'ਅਕੈਡਮੀ ਆਫ਼ ਮੋਸ਼ਨ ਪਿਕਚਰ ਆਰਟਸ ਐਂਡ ਸਾਇੰਸਜ਼ ਨੇ ACES ਨਾਲ ਜਵਾਬ ਦਿੱਤਾ — ਅਕੈਡਮੀ ਕਲਰ ਏਨਕੋਡਿੰਗ ਸਿਸਟਮ: ਇੱਕ ਖੁੱਲ੍ਹਾ, ਨਿਰਮਾਤਾ-ਨਿਰਪੱਖ ਸਿਸਟਮ, ਇੱਕੋ ਵਿਚਾਰ ਦੁਆਲੇ ਬਣਿਆ।', 'ਇਸ ਦੇ ਨੰਬਰ ਸੀਨ-ਰੈਫਰਡ ਹਨ: ਹਰ ਮੁੱਲ ਸੀਨ ਦੀ ਆਪਣੀ ਰੋਸ਼ਨੀ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ ਹੈ, ਕਿਸੇ ਡਿਸਪਲੇ ਦੀ ਚਮਕ ਦੇ ਨਹੀਂ।', 'ਕੋਈ ਵੀ ਸਰੋਤ ਅੰਦਰ ਆ ਸਕਦਾ ਹੈ, ਕੰਮ ਇੱਕ ਸਾਂਝੇ ਘਰ ਵਿੱਚ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਨਤੀਜਾ ਬਾਅਦ ਵਿੱਚ ਕਿਸੇ ਵੀ ਸਕ੍ਰੀਨ ਲਈ ਰੈਂਡਰ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ — ਉਨ੍ਹਾਂ ਸਕ੍ਰੀਨਾਂ ਸਮੇਤ ਜੋ ਅਜੇ ਮੌਜੂਦ ਨਹੀਂ ਹਨ।'], ['ਕੇਂਦਰ ਵਿੱਚ ACES2065-1 ਹੈ, ਇੰਟਰਚੇਂਜ ਅਤੇ ਆਰਕਾਈਵ ਏਨਕੋਡਿੰਗ, SMPTE ਮਿਆਰ ST 2065-1 ਵਜੋਂ ਲਿਖੀ ਗਈ।', 'ਇਸ ਦੇ ਪ੍ਰਾਇਮਰੀ, AP0 ਕਹੇ ਜਾਂਦੇ ਹਨ, ਕਾਲਪਨਿਕ ਹਨ — ਕੋਈ ਅਸਲ ਰੋਸ਼ਨੀ ਉਨ੍ਹਾਂ ਨੂੰ ਨਹੀਂ ਬਣਾਉਂਦੀ — ਅਤੇ ਉਨ੍ਹਾਂ ਦਾ ਤਿਕੋਣ ਪੂਰੇ ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਲੋਕਸ ਨੂੰ ਘੇਰਦਾ ਹੈ, ਇਸ ਲਈ ਕਿਸੇ ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਰੰਗ ਨੂੰ ਕਦੇ ਨਕਾਰਾਤਮਕ ਮੁੱਲ ਦੀ ਲੋੜ ਨਹੀਂ ਪੈਂਦੀ।', 'ਇਸ ਦਾ ਸਫ਼ੈਦ D60 ਦੇ ਨੇੜੇ ਬੈਠਦਾ ਹੈ, ਅਤੇ ਇਹ ਅੱਧ-ਫਲੋਟ OpenEXR ਫਾਈਲਾਂ ਵਜੋਂ ਯਾਤਰਾ ਕਰਦਾ ਹੈ।', 'ACEScg ਉਹੀ ਸਫ਼ੈਦ ਰੱਖਦਾ ਹੈ ਪਰ ਪ੍ਰਾਇਮਰੀਆਂ ਦਾ ਦੂਜਾ ਸੈੱਟ, AP1, ਵਰਤਦਾ ਹੈ: ਇੱਕ ਛੋਟਾ ਤਿਕੋਣ, ਅਸਲ ਡਿਸਪਲੇਆਂ ਦੇ ਨੇੜੇ, ਫਿਰ ਵੀ ਕਿਸੇ ਵੀ ਸਕ੍ਰੀਨ ਦੇ ਦਿਖਾ ਸਕਣ ਤੋਂ ਕਿਤੇ ਵੱਧ ਘੇਰਦਾ ਹੋਇਆ।', 'ਇੱਕ ਤਿਕੋਣ ਸਭ ਕੁਝ ਹਮੇਸ਼ਾ ਲਈ ਰੱਖਣ ਲਈ ਬਣਿਆ ਹੈ।', 'ਦੂਜਾ ਇਸ ਵਿੱਚ ਕੰਮ ਕਰਨ ਲਈ ਬਣਿਆ ਹੈ।'], ['ACEScg ਉਹੀ ਕਾਰਜ ਸਪੇਸ ਹੈ — ਰੈਂਡਰਿੰਗ ਅਤੇ ਕੰਪੋਜ਼ਿਟਿੰਗ ਦਾ ਘਰ — ਅਤੇ ਇਹ ਲੀਨੀਅਰ ਰਹਿੰਦਾ ਹੈ: ਮੁੱਲ ਅਜੇ ਵੀ ਸੀਨ ਦੀ ਰੋਸ਼ਨੀ ਦੇ ਅਨੁਪਾਤ ਵਿੱਚ।', 'ਇਸੇ ਲਈ ਉੱਥੇ ਗਣਿਤ ਠੀਕ ਵਿਵਹਾਰ ਕਰਦਾ ਹੈ।', 'ਦੋ ਰੋਸ਼ਨੀਆਂ ਜੋੜਨਾ ਜੋੜਦਾ ਹੈ।', 'ਧੁੰਦਲਾਪਣ ਰੋਸ਼ਨੀ ਨੂੰ ਉਸੇ ਤਰ੍ਹਾਂ ਮਿਲਾਉਂਦਾ ਹੈ ਜਿਵੇਂ ਰੋਸ਼ਨੀ ਮਿਲਦੀ ਹੈ।', 'ਪਰਤਾਂ ਗਾਮਾ-ਏਨਕੋਡਡ ਸਪੇਸ ਦੇ ਦੇਣ ਵਾਲੇ ਮੁੜੇ ਕਿਨਾਰਿਆਂ ਤੋਂ ਬਿਨਾਂ ਮਿਲਦੀਆਂ ਹਨ।', 'AP0 ਦੇ ਅਤਿਅੰਤ ਪ੍ਰਾਇਮਰੀ ਕੁਝ ਕਾਰਜਾਂ ਤੋਂ ਅਜੀਬ ਨਤੀਜੇ ਦਿਵਾ ਸਕਦੇ ਹਨ; AP1 ਉਨ੍ਹਾਂ ਨੂੰ ਠੀਕ ਰੱਖਦਾ ਹੈ।', 'ਪਰਿਵਾਰ ਦੇ ਗ੍ਰੇਡਿੰਗ ਭਰਾ ਵੀ ਹਨ: ACEScc AP1 ਉੱਤੇ ਸ਼ੁੱਧ ਲਘੁਗਣਕ ਹੈ, ਅਤੇ ACEScct 0.0078125 ਤੋਂ ਹੇਠਾਂ ਇੱਕ ਲੀਨੀਅਰ ਟੋ ਜੋੜਦਾ ਹੈ, ਤਾਂ ਜੋ ਰੰਗਕਾਰ ਦੇ ਨਿਯੰਤਰਣ ਫਿਲਮ ਲੌਗ ਵਰਗੇ ਲੱਗਣ।', 'ਇਸ ਲਈ ਸਿਸਟਮ ਦਾ ਕਾਰਜ ਨਿਯਮ: ACES2065-1 ਵਿੱਚ ਆਰਕਾਈਵ ਅਤੇ ਵਟਾਂਦਰਾ ਕਰੋ, ACEScg ਵਿੱਚ ਰੈਂਡਰ ਅਤੇ ਕੰਪੋਜ਼ਿਟ ਕਰੋ, ACEScct ਵਿੱਚ ਗ੍ਰੇਡ ਕਰੋ।'], ['AP0 ਅਤੇ AP1 ਵਿਚਕਾਰ ਬਦਲਣਾ ਸਿਰਫ਼ ਪ੍ਰਾਇਮਰੀਆਂ ਦੀ ਮੈਟ੍ਰਿਕਸ ਤਬਦੀਲੀ ਹੈ — ਸਫ਼ੈਦ ਉਹੀ ਹੈ — ਇਸ ਲਈ ਆਉਣ-ਜਾਣ ਵਿੱਚ ਕੁਝ ਨਹੀਂ ਗੁਆਚਦਾ।', 'ਪਰ ਉਹੀ ਤਿੰਨ ਨੰਬਰ ਦੋ ਏਨਕੋਡਿੰਗਾਂ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਰੰਗਾਂ ਦਾ ਮਤਲਬ ਰੱਖਦੇ ਹਨ, ਅਤੇ ਮੁੱਲਾਂ ਨੂੰ ਬਦਲੇ ਬਿਨਾਂ ਮੁੜ ਲੇਬਲ ਕਰਨਾ ਇੱਕ ਕਲਾਸਿਕ ਪਾਈਪਲਾਈਨ ਗਲਤੀ ਹੈ: ਨੰਬਰ ਬਚ ਜਾਂਦੇ ਹਨ, ਰੰਗ ਨਹੀਂ।', 'ਮੁੱਲ ਫਲੋਟਿੰਗ ਪੁਆਇੰਟ ਅਤੇ ਅਸੀਮਤ ਹਨ: ਹਵਾਲਾ ਰੋਸ਼ਨੀ ਵਿੱਚ ਇੱਕ ਸੰਪੂਰਨ ਡਿਫਿਊਜ਼ਰ ਇੱਕ ਉੱਤੇ ਮੈਪ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਸੀਨ ਦੇ ਚਮਕਦਾਰ ਤੱਤ ਇੱਕ ਤੋਂ ਕਿਤੇ ਉੱਪਰ ਜਾਂਦੇ ਹਨ, ਡਿਜ਼ਾਈਨ ਕਰਕੇ ਕੋਈ ਕਲਿੱਪਿੰਗ ਛੱਤ ਨਹੀਂ।', 'ਜਿੱਥੇ ProPhoto ਸਥਿਰ ਫੋਟੋਗ੍ਰਾਫੀ ਦਾ ਸਭ-ਕੁਝ-ਰੱਖੋ ਜਵਾਬ ਸੀ, ACES ਸਿਨੇਮਾ ਦਾ ਹੈ।', 'ਅੱਗੇ, ਉੱਚ ਗਤੀਸ਼ੀਲ ਰੇਂਜ ਲਈ ਬਣਿਆ ਇੱਕ ਹੋਰ ਸੀਨ-ਲੀਨੀਅਰ ਕਾਰਜ ਫਾਰਮੈਟ — ਇਹ Windows ਅਤੇ DirectX ਦੀ ਦੁਨੀਆ ਤੋਂ: scRGB।']]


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
        with open(os.path.join(SUBS, f"acescg.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "acescg.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Cinema Needed One Home', 2: 'Two Triangles, Two Jobs', 3: 'Working in ACEScg', 4: 'Float, With No Ceiling'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is ACEScg? ({NAMES[lang]})",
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
