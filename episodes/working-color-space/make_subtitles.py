"""Subtitles for the Working Color Space episode — What is a Working Color Space?

Created Dec 30, 2026, with the episode (Ep159 of the 172-episode
order). Eight languages: the English track plus sentence-aligned
translations in French, Spanish, Italian, Brazilian Portuguese,
European Portuguese, Chinese and Punjabi (one label per language,
Portuguese split as the sole exception — the series pattern).
Translations are machine drafts (see the script.<lang>.md
headers). The European Portuguese table is written independently
(European constructions and vocabulary), not derived from the
Brazilian one.

Timing model (identical to the neighbours): segment durations are
computed ANALYTICALLY from the fitted Umbrella takes plus
TAIL_PAD — exactly the way build_umbrella derives them. Sentence
windows come from panels.sentence_windows (ASR word onsets).
English chunks are timed by the measured onset of the first word
of each chunk (panels.chunk_bounds), so the English SRT cues are
identical to the burned portrait .ass cues; other languages split
each sentence window by word share (character share for Chinese).

Outputs: subtitles/working-color-space.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/working-color-space.en.studio.srt (English, pre-shifted by
the card, for YouTube Studio upload), and the translated script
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


# Working Color Space (Ep159) subtitle translations — sentence-aligned
# to the English beats (6/7/6/5). Machine drafts for owner review.
FR = [['Un seul plan, dans une production moderne, reste rarement dans un seul programme.', 'Il est filmé ou rendu dans un outil, peint dans un autre, étalonné dans un troisième, composé dans un quatrième et livré depuis un cinquième.', 'Chaque programme conserve les mêmes pixels sous forme de nombres, et chacun peut discrètement avoir une idée différente de ce que ces nombres signifient.', "Ouvrez le plan dans l'outil suivant sans accord partagé, et les couleurs dérivent — non parce que quelqu'un les a changées, mais parce que personne n'a dit ce qu'elles étaient.", "Cette dérive est le problème discret dont parle tout cet appendice, dans chaque outil qu'il visite.", 'La solution commence par une décision prise une fois, avant tout travail : un espace déclaré où tout le travail de la couleur aura lieu.'], ["Cet espace s'appelle l'espace de couleur de travail.", "C'est le seul espace où les mathématiques ont lieu — où les lumières s'ajoutent, où les images se mélangent et où les étalonnages s'appliquent — quelle que soit la forme d'arrivée de chaque élément.", "Un espace de travail est linéaire, donc doubler la lumière double les nombres, et l'arithmétique reste honnête.", "Il est large, construit pour contenir les couleurs que caméras et moteurs de rendu peuvent produire sans les comprimer dans la boîte d'un écran plus petit.", 'Et il est choisi une fois pour toute la production, parce que chaque décision ultérieure repose sur lui.', "Changez-le en cours de route, et chaque résultat construit sur l'ancien choix doit être compris à nouveau.", "Le cadre Aces est l'exemple pratique le plus connu de cette conception : une production déclare son espace de travail dès le départ, et tout le reste découle de cette déclaration."], ["Rien n'entre dans cet espace inchangé, sauf ce qui y vit déjà.", "Chaque fichier de caméra, texture et image rendue arrive à la porte avec son propre espace, et une transformée d'entrée le convertit dans l'espace de travail.", 'Cette conversion est déclarée, non devinée : la signification du fichier est nommée, et la transformée découle du nom.', "Mais tout, dans une production, n'est pas couleur.", 'Les masques, les cartes de normales, les valeurs de rugosité et les autres données décrivent les surfaces et le contrôle, non la lumière — ils franchissent donc la porte sans conversion, exactement comme ils ont été écrits.', 'Convertissez la couleur, épargnez les données : cette seule règle garde les deux côtés honnêtes et le travail reproductible.'], ["Dans l'espace de travail, personne ne rend pour un écran.", "Le travail reste dans l'espace de travail jusqu'à la toute fin, et ce n'est qu'alors qu'il est transformé — une fois — pour l'affichage qu'il rencontrera réellement, dans une transformée d'affichage construite pour cet écran seul.", 'Un téléviseur, un téléphone et un projecteur demandent chacun un rendu différent des mêmes nombres finis, et chacun reçoit le sien, depuis la même source.', "C'est l'architecture que cet appendice va maintenant parcourir : d'abord les concepts, puis cinq outils — DaVinci Resolve, Blender, Unreal Engine, Unity et Substance Painter — en paires SDR et HDR, et enfin la machinerie qui transporte ces réponses entre les outils, où OpenColorIO attend comme dernière étape.", "Ensuite, le type d'espace qui vaut la peine d'y travailler : Qu'est-ce qu'un espace de couleur référencé à la scène ?"]]

ES = [['Un solo plano, en una producción moderna, rara vez permanece en un solo programa.', 'Se filma o se renderiza en una herramienta, se pinta en otra, se etalona en una tercera, se compone en una cuarta y se entrega desde una quinta.', 'Cada programa guarda los mismos píxeles como números, y cada uno puede guardar discretamente una idea distinta de lo que esos números significan.', 'Abre el plano en la siguiente herramienta sin un acuerdo compartido y los colores se desvían — no porque alguien los haya cambiado, sino porque nadie dijo lo que eran.', 'Esa desviación es el problema discreto del que trata todo este apéndice, en cada herramienta que visita.', 'La solución empieza con una decisión tomada una vez, antes de que empiece cualquier trabajo: un espacio declarado donde ocurrirá todo el trabajo de color.'], ['Ese espacio se llama espacio de color de trabajo.', 'Es el único espacio donde ocurren las matemáticas — donde se suman luces, se mezclan imágenes y se aplican correcciones — sea cual sea la forma en que llegó cada recurso.', 'Un espacio de trabajo es lineal, así que duplicar la luz duplica los números, y la aritmética se mantiene honesta.', 'Es amplio, construido para contener los colores que las cámaras y los renderizadores pueden producir sin apretarlos en la caja de una pantalla más pequeña.', 'Y se elige una vez para toda la producción, porque cada decisión posterior se apoya en él.', 'Cámbialo a mitad de camino, y cada resultado construido sobre la elección anterior tiene que entenderse de nuevo.', 'El marco Aces es el ejemplo práctico más conocido de este diseño: una producción declara su espacio de trabajo desde el principio, y todo lo demás se sigue de esa declaración.'], ['Nada entra en ese espacio sin cambios, a menos que ya viva allí.', 'Cada archivo de cámara, textura e imagen renderizada llega a la puerta con su propio espacio, y una transformada de entrada lo convierte al espacio de trabajo.', 'Esa conversión se declara, no se adivina: el significado del archivo se nombra, y la transformada se sigue del nombre.', 'Pero no todo en una producción es color.', 'Las máscaras, los mapas de normales, los valores de rugosidad y otros datos describen superficies y control, no luz — así que pasan por la puerta sin conversión, exactamente como fueron escritos.', 'Convierte el color, perdona los datos: esa única regla mantiene honestos ambos lados y repetible el trabajo.'], ['Dentro del espacio de trabajo, nadie renderiza para una pantalla.', 'El trabajo permanece en el espacio de trabajo hasta el final mismo, y solo entonces se transforma — una vez — para la pantalla que realmente encontrará, en una transformada de visualización construida solo para esa pantalla.', 'Un televisor, un teléfono y un proyector piden cada uno una renderización distinta de los mismos números terminados, y cada uno recibe la suya, desde la misma fuente.', 'Esa es la arquitectura que este apéndice recorrerá ahora: primero los conceptos, luego cinco herramientas — DaVinci Resolve, Blender, Unreal Engine, Unity y Substance Painter — en pares SDR y HDR, y por último la maquinaria que lleva estas respuestas entre herramientas, donde OpenColorIO espera como última parada.', 'A continuación, el tipo de espacio en el que vale la pena trabajar: ¿Qué es un espacio de color referido a la escena?']]

IT = [['Una singola inquadratura, in una produzione moderna, resta raramente in un solo programma.', 'Viene filmata o renderizzata in uno strumento, dipinta in un altro, corretta in un terzo, composta in un quarto e consegnata da un quinto.', "Ogni programma conserva gli stessi pixel come numeri, e ognuno può conservare discretamente un'idea diversa di ciò che quei numeri significano.", "Apri l'inquadratura nello strumento successivo senza un accordo condiviso e i colori deviano — non perché qualcuno li abbia cambiati, ma perché nessuno ha detto che cosa fossero.", 'Quella deviazione è il problema discreto di cui tratta tutta questa appendice, in ogni strumento che visita.', 'La soluzione inizia con una decisione presa una volta, prima che inizi qualsiasi lavoro: uno spazio dichiarato in cui avverrà tutto il lavoro sul colore.'], ['Quello spazio si chiama spazio di colore di lavoro.', "È l'unico spazio in cui avviene la matematica — in cui le luci si sommano, le immagini si fondono e le correzioni si applicano — qualunque sia la forma in cui è arrivato ogni elemento.", "Uno spazio di lavoro è lineare, quindi raddoppiare la luce raddoppia i numeri, e l'aritmetica resta onesta.", 'È ampio, costruito per contenere i colori che fotocamere e renderer possono produrre senza comprimerli nella scatola di uno schermo più piccolo.', "Ed è scelto una volta per l'intera produzione, perché ogni decisione successiva poggia su di esso.", 'Cambialo a metà strada, e ogni risultato costruito sulla vecchia scelta deve essere compreso di nuovo.', "Il framework Aces è l'esempio pratico più noto di questo progetto: una produzione dichiara il suo spazio di lavoro fin dall'inizio, e tutto il resto segue da quella dichiarazione."], ['Nulla entra in quello spazio invariato, a meno che non vi viva già.', 'Ogni file di fotocamera, texture e immagine renderizzata arriva alla porta con il proprio spazio, e una trasformata di ingresso lo converte nello spazio di lavoro.', 'Quella conversione è dichiarata, non indovinata: il significato del file viene nominato, e la trasformata segue dal nome.', 'Ma non tutto, in una produzione, è colore.', 'Maschere, mappe delle normali, valori di rugosità e altri dati descrivono superfici e controllo, non luce — quindi attraversano la porta senza conversione, esattamente come sono stati scritti.', 'Converti il colore, risparmia i dati: quella singola regola mantiene onesti entrambi i lati e ripetibile il lavoro.'], ['Dentro lo spazio di lavoro, nessuno renderizza per uno schermo.', 'Il lavoro resta nello spazio di lavoro fino alla fine stessa, e solo allora viene trasformato — una volta — per il display che incontrerà davvero, in una trasformata di visualizzazione costruita solo per quello schermo.', 'Un televisore, un telefono e un proiettore chiedono ciascuno un rendering diverso degli stessi numeri finiti, e ognuno riceve il proprio, dalla stessa sorgente.', "Questa è l'architettura che questa appendice percorrerà ora: prima i concetti, poi cinque strumenti — DaVinci Resolve, Blender, Unreal Engine, Unity e Substance Painter — in coppie SDR e HDR, e infine il macchinario che trasporta queste risposte tra gli strumenti, dove OpenColorIO attende come ultima tappa.", "Poi, il tipo di spazio in cui vale la pena lavorare: Che cos'è uno spazio di colore riferito alla scena?"]]

PT_BR = [['Um único plano, numa produção moderna, raramente fica em um só programa.', 'Ele é filmado ou renderizado em uma ferramenta, pintado em outra, corrigido em uma terceira, composto em uma quarta e entregue a partir de uma quinta.', 'Cada programa guarda os mesmos pixels como números, e cada um pode guardar discretamente uma ideia diferente do que esses números significam.', 'Abra o plano na ferramenta seguinte sem um acordo compartilhado e as cores desviam — não porque alguém as mudou, mas porque ninguém disse o que elas eram.', 'Esse desvio é o problema discreto de que trata todo este apêndice, em cada ferramenta que ele visita.', 'A solução começa com uma decisão tomada uma vez, antes de qualquer trabalho começar: um espaço declarado onde todo o trabalho de cor vai acontecer.'], ['Esse espaço é chamado de espaço de cor de trabalho.', 'É o único espaço onde a matemática acontece — onde luzes são somadas, imagens são mescladas e correções são aplicadas — seja qual for a forma como cada recurso chegou.', 'Um espaço de trabalho é linear, então dobrar a luz dobra os números, e a aritmética continua honesta.', 'Ele é amplo, feito para conter as cores que câmeras e renderizadores conseguem produzir sem apertá-las na caixa de uma tela menor.', 'E ele é escolhido uma vez para toda a produção, porque cada decisão posterior se apoia nele.', 'Mude-o no meio do caminho, e cada resultado construído sobre a escolha antiga precisa ser entendido de novo.', 'A estrutura Aces é o exemplo prático mais conhecido desse desenho: uma produção declara seu espaço de trabalho logo no começo, e tudo o mais decorre dessa declaração.'], ['Nada entra nesse espaço sem mudanças, a menos que já viva nele.', 'Cada arquivo de câmera, textura e imagem renderizada chega à porta com seu próprio espaço, e uma transformada de entrada o converte para o espaço de trabalho.', 'Essa conversão é declarada, não adivinhada: o significado do arquivo é nomeado, e a transformada decorre do nome.', 'Mas nem tudo numa produção é cor.', 'Máscaras, mapas de normais, valores de rugosidade e outros dados descrevem superfícies e controle, não luz — então eles passam pela porta sem conversão, exatamente como foram escritos.', 'Converta a cor, poupe os dados: essa única regra mantém os dois lados honestos e o trabalho repetível.'], ['Dentro do espaço de trabalho, ninguém renderiza para uma tela.', 'O trabalho fica no espaço de trabalho até o fim mesmo, e só então é transformado — uma vez — para a tela que ele realmente vai encontrar, numa transformada de exibição feita só para aquela tela.', 'Uma televisão, um telefone e um projetor pedem cada um uma renderização diferente dos mesmos números prontos, e cada um recebe a sua, da mesma fonte.', 'Essa é a arquitetura que este apêndice vai percorrer agora: primeiro os conceitos, depois cinco ferramentas — DaVinci Resolve, Blender, Unreal Engine, Unity e Substance Painter — em pares SDR e HDR, e por fim a maquinaria que leva essas respostas entre as ferramentas, onde o OpenColorIO espera como última parada.', 'A seguir, o tipo de espaço em que vale a pena trabalhar: O que é um espaço de cor referido à cena?']]

PT_PT = [['Um único plano, numa produção moderna, raramente fica num só programa.', 'É filmado ou renderizado numa ferramenta, pintado noutra, corrigido numa terceira, composto numa quarta e entregue a partir de uma quinta.', 'Cada programa guarda os mesmos pixels como números, e cada um pode guardar discretamente uma ideia diferente daquilo que esses números significam.', 'Abra-se o plano na ferramenta seguinte sem um acordo partilhado e as cores desviam-se — não porque alguém as tenha alterado, mas porque ninguém disse o que elas eram.', 'Esse desvio é o problema discreto de que trata todo este apêndice, em cada ferramenta que visita.', 'A solução começa com uma decisão tomada uma vez, antes de qualquer trabalho começar: um espaço declarado onde todo o trabalho de cor irá acontecer.'], ['Esse espaço chama-se espaço de cor de trabalho.', 'É o único espaço onde a matemática acontece — onde as luzes se somam, as imagens se fundem e as correcções se aplicam — seja qual for a forma como cada recurso chegou.', 'Um espaço de trabalho é linear, logo dobrar a luz dobra os números, e a aritmética mantém-se honesta.', 'É amplo, construído para conter as cores que as câmaras e os renderizadores conseguem produzir sem as apertar na caixa de um ecrã mais pequeno.', 'E é escolhido uma vez para toda a produção, porque cada decisão posterior assenta nele.', 'Mude-se a meio do caminho, e cada resultado construído sobre a escolha antiga tem de ser compreendido de novo.', 'A estrutura Aces é o exemplo prático mais conhecido deste desenho: uma produção declara o seu espaço de trabalho logo no início, e tudo o resto decorre dessa declaração.'], ['Nada entra nesse espaço inalterado, a menos que já lá viva.', 'Cada ficheiro de câmara, textura e imagem renderizada chega à porta com o seu próprio espaço, e uma transformada de entrada converte-o para o espaço de trabalho.', 'Essa conversão é declarada, não adivinhada: o significado do ficheiro é nomeado, e a transformada decorre do nome.', 'Mas nem tudo, numa produção, é cor.', 'Máscaras, mapas de normais, valores de rugosidade e outros dados descrevem superfícies e controlo, não luz — pelo que atravessam a porta sem conversão, exactamente como foram escritos.', 'Converta-se a cor, poupem-se os dados: essa única regra mantém os dois lados honestos e o trabalho repetível.'], ['Dentro do espaço de trabalho, ninguém renderiza para um ecrã.', 'O trabalho fica no espaço de trabalho até ao fim, e só então é transformado — uma vez — para o ecrã que realmente vai encontrar, numa transformada de visualização construída só para esse ecrã.', 'Uma televisão, um telemóvel e um projector pedem cada um uma renderização diferente dos mesmos números acabados, e cada um recebe a sua, a partir da mesma fonte.', 'É essa a arquitectura que este apêndice vai percorrer agora: primeiro os conceitos, depois cinco ferramentas — DaVinci Resolve, Blender, Unreal Engine, Unity e Substance Painter — em pares SDR e HDR, e por fim a maquinaria que transporta estas respostas entre as ferramentas, onde o OpenColorIO aguarda como última paragem.', 'Segue-se o tipo de espaço em que vale a pena trabalhar: O que é um espaço de cor referido à cena?']]

ZH = [['在现代制作中，单个镜头很少只停留在一个程序里。', '它在一个工具中拍摄或渲染，在另一个工具中绘制，在第三个工具中调色，在第四个工具中合成，再从第五个工具交付。', '每个程序都把相同的像素保存为数字，而每个程序都可能悄悄对这些数字的含义抱有不同的理解。', '在没有共同约定的情况下，在下一个工具中打开这个镜头，颜色就会漂移——不是因为有人改动了它们，而是因为没有人说清它们是什么。', '这种漂移就是本附录要讨论的那个安静的问题，在它造访的每个工具中都是如此。', '解决办法始于在任何工作开始之前做出的一次决定：一个声明好的空间，所有颜色工作都将在其中进行。'], ['那个空间被称为工作颜色空间。', '它是数学运算发生的唯一空间——无论每个素材以何种形式到达，光线在这里相加，图像在这里混合，调色在这里应用。', '工作空间是线性的，所以光线加倍，数字也加倍，算术保持诚实。', '它很宽广，其构建目的就是容纳相机和渲染器能产生的颜色，而不把它们挤进更小屏幕的盒子里。', '而且它为整个制作只选择一次，因为之后的每个决定都建立在它之上。', '中途改变它，建立在旧选择之上的每个结果都必须重新理解。', 'Aces 框架是这一设计最著名的实际范例：制作在开始时声明其工作空间，其余一切都源于那份声明。'], ['除非某个东西已经生活在那个空间里，否则它进入时不会保持不变。', '每个相机文件、纹理和渲染图像到达门口时都带着自己的空间，而输入变换会把它转换到工作空间中。', '这种转换是声明出来的，不是猜出来的：文件的含义被命名，变换随名称而定。', '但制作中的一切并不都是颜色。', '遮罩、法线贴图、粗糙度值和其他数据描述的是表面和控制，而不是光线——所以它们不经转换地穿过那扇门，与写入时完全一样。', '转换颜色，放过数据：这一条规则让两边都保持诚实，也让工作可以重复。'], ['在工作空间内部，没有人会为某个屏幕渲染。', '工作一直停留在工作空间中，直到最后才被变换——只变换一次——以适应它真正会遇到的显示设备，使用专为那个屏幕构建的显示变换。', '电视、手机和投影仪各自要求对同一组完成数字进行不同的渲染，而每一个都从同一来源得到属于自己的那一份。', '这就是本附录接下来要走过的架构：先是概念，然后是五个工具——DaVinci Resolve、Blender、Unreal Engine、Unity 和 Substance Painter——以 SDR 和 HDR 成对出现，最后是把这些答案在工具之间传递的机制，而 OpenColorIO 在那里作为最后一站等待着。', '接下来，值得在其中工作的那类空间：什么是场景参照颜色空间？']]

PA = [['ਆਧੁਨਿਕ ਪ੍ਰੋਡਕਸ਼ਨ ਵਿੱਚ ਇੱਕ ਸਿੰਗਲ ਸ਼ਾਟ ਘੱਟ ਹੀ ਇੱਕੋ ਪ੍ਰੋਗਰਾਮ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ।', 'ਇਹ ਇੱਕ ਟੂਲ ਵਿੱਚ ਫਿਲਮਾਇਆ ਜਾਂ ਰੈਂਡਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਦੂਜੇ ਵਿੱਚ ਪੇਂਟ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਤੀਜੇ ਵਿੱਚ ਗ੍ਰੇਡ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਚੌਥੇ ਵਿੱਚ ਕੰਪੋਜ਼ਿਟ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਪੰਜਵੇਂ ਤੋਂ ਡਿਲਿਵਰ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।', 'ਹਰ ਪ੍ਰੋਗਰਾਮ ਇੱਕੋ ਪਿਕਸਲਾਂ ਨੂੰ ਨੰਬਰਾਂ ਵਜੋਂ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਹਰ ਇੱਕ ਚੁੱਪਚਾਪ ਇਹਨਾਂ ਨੰਬਰਾਂ ਦੇ ਅਰਥ ਬਾਰੇ ਵੱਖਰਾ ਵਿਚਾਰ ਰੱਖ ਸਕਦਾ ਹੈ।', "ਕੋਈ ਸਾਂਝਾ ਸਮਝੌਤਾ ਨਾ ਹੋਣ 'ਤੇ ਸ਼ਾਟ ਨੂੰ ਅਗਲੇ ਟੂਲ ਵਿੱਚ ਖੋਲ੍ਹੋ, ਅਤੇ ਰੰਗ ਖਿਸਕ ਜਾਂਦੇ ਹਨ — ਇਸ ਲਈ ਨਹੀਂ ਕਿ ਕਿਸੇ ਨੇ ਉਹਨਾਂ ਨੂੰ ਬਦਲਿਆ, ਸਗੋਂ ਇਸ ਲਈ ਕਿ ਕਿਸੇ ਨੇ ਦੱਸਿਆ ਹੀ ਨਹੀਂ ਕਿ ਉਹ ਕੀ ਸਨ।", 'ਉਹ ਖਿਸਕਾਅ ਇਸ ਪੂਰੇ ਅੰਤਿਕਾ ਦਾ ਚੁੱਪ ਸਮੱਸਿਆ ਹੈ, ਹਰ ਟੂਲ ਵਿੱਚ ਜਿਸ ਵਿੱਚ ਇਹ ਜਾਂਦਾ ਹੈ।', 'ਹੱਲ ਕਿਸੇ ਵੀ ਕੰਮ ਦੇ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ, ਇੱਕ ਵਾਰ ਲਏ ਗਏ ਫੈਸਲੇ ਨਾਲ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ: ਇੱਕ ਘੋਸ਼ਿਤ ਸਪੇਸ ਜਿੱਥੇ ਸਾਰਾ ਰੰਗ ਦਾ ਕੰਮ ਹੋਵੇਗਾ।'], ['ਉਸ ਸਪੇਸ ਨੂੰ ਵਰਕਿੰਗ ਕਲਰ ਸਪੇਸ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।', 'ਇਹ ਉਹ ਇੱਕੋ ਸਪੇਸ ਹੈ ਜਿੱਥੇ ਗਣਿਤ ਹੁੰਦਾ ਹੈ — ਜਿੱਥੇ ਰੌਸ਼ਨੀਆਂ ਜੋੜੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਤਸਵੀਰਾਂ ਰਲਾਈਆਂ ਜਾਂਦੀਆਂ ਹਨ ਅਤੇ ਗ੍ਰੇਡ ਲਾਗੂ ਕੀਤੇ ਜਾਂਦੇ ਹਨ — ਭਾਵੇਂ ਹਰ ਸੰਪਤੀ ਕਿਸੇ ਵੀ ਰੂਪ ਵਿੱਚ ਆਈ ਹੋਵੇ।', 'ਵਰਕਿੰਗ ਸਪੇਸ ਲੀਨੀਅਰ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਰੌਸ਼ਨੀ ਦੁੱਗਣੀ ਕਰਨ ਨਾਲ ਨੰਬਰ ਦੁੱਗਣੇ ਹੋ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਗਣਿਤ ਇਮਾਨਦਾਰ ਰਹਿੰਦਾ ਹੈ।', 'ਇਹ ਚੌੜੀ ਹੁੰਦੀ ਹੈ, ਉਹਨਾਂ ਰੰਗਾਂ ਨੂੰ ਰੱਖਣ ਲਈ ਬਣਾਈ ਗਈ ਜੋ ਕੈਮਰੇ ਅਤੇ ਰੈਂਡਰਰ ਪੈਦਾ ਕਰ ਸਕਦੇ ਹਨ, ਉਹਨਾਂ ਨੂੰ ਛੋਟੀ ਸਕ੍ਰੀਨ ਦੇ ਡੱਬੇ ਵਿੱਚ ਨਿਚੋੜੇ ਬਿਨਾਂ।', "ਅਤੇ ਇਹ ਪੂਰੇ ਪ੍ਰੋਡਕਸ਼ਨ ਲਈ ਇੱਕ ਵਾਰ ਚੁਣੀ ਜਾਂਦੀ ਹੈ, ਕਿਉਂਕਿ ਬਾਅਦ ਦਾ ਹਰ ਫੈਸਲਾ ਇਸ 'ਤੇ ਖੜ੍ਹਾ ਹੁੰਦਾ ਹੈ।", "ਇਸ ਨੂੰ ਵਿਚਕਾਰ ਬਦਲ ਦਿਓ, ਅਤੇ ਪੁਰਾਣੀ ਚੋਣ 'ਤੇ ਬਣੇ ਹਰ ਨਤੀਜੇ ਨੂੰ ਦੁਬਾਰਾ ਸਮਝਣਾ ਪਵੇਗਾ।", 'Aces ਫਰੇਮਵਰਕ ਇਸ ਡਿਜ਼ਾਈਨ ਦੀ ਸਭ ਤੋਂ ਜਾਣੀ-ਪਛਾਣੀ ਵਿਹਾਰਕ ਉਦਾਹਰਨ ਹੈ: ਇੱਕ ਪ੍ਰੋਡਕਸ਼ਨ ਸ਼ੁਰੂ ਵਿੱਚ ਹੀ ਆਪਣੀ ਵਰਕਿੰਗ ਸਪੇਸ ਘੋਸ਼ਿਤ ਕਰਦਾ ਹੈ, ਅਤੇ ਬਾਕੀ ਸਭ ਕੁਝ ਉਸ ਘੋਸ਼ਣਾ ਤੋਂ ਨਿਕਲਦਾ ਹੈ।'], ['ਉਸ ਸਪੇਸ ਵਿੱਚ ਕੁਝ ਵੀ ਬਿਨਾਂ ਬਦਲੇ ਦਾਖਲ ਨਹੀਂ ਹੁੰਦਾ, ਜਦ ਤੱਕ ਉਹ ਪਹਿਲਾਂ ਹੀ ਉੱਥੇ ਨਾ ਰਹਿੰਦਾ ਹੋਵੇ।', "ਹਰ ਕੈਮਰਾ ਫਾਈਲ, ਟੈਕਸਚਰ ਅਤੇ ਰੈਂਡਰ ਕੀਤੀ ਤਸਵੀਰ ਦਰਵਾਜ਼ੇ 'ਤੇ ਆਪਣੀ ਸਪੇਸ ਲੈ ਕੇ ਆਉਂਦੀ ਹੈ, ਅਤੇ ਇੱਕ ਇਨਪੁਟ ਟ੍ਰਾਂਸਫਾਰਮ ਇਸ ਨੂੰ ਵਰਕਿੰਗ ਸਪੇਸ ਵਿੱਚ ਬਦਲ ਦਿੰਦਾ ਹੈ।", 'ਉਹ ਬਦਲਾਅ ਘੋਸ਼ਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਅੰਦਾਜ਼ਾ ਨਹੀਂ ਲਾਇਆ ਜਾਂਦਾ: ਫਾਈਲ ਦੇ ਅਰਥ ਦਾ ਨਾਮ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਟ੍ਰਾਂਸਫਾਰਮ ਉਸ ਨਾਮ ਤੋਂ ਨਿਕਲਦਾ ਹੈ।', 'ਪਰ ਪ੍ਰੋਡਕਸ਼ਨ ਵਿੱਚ ਸਭ ਕੁਝ ਰੰਗ ਨਹੀਂ ਹੁੰਦਾ।', 'ਮਾਸਕ, ਨਾਰਮਲ ਮੈਪ, ਰਫ਼ਨੈੱਸ ਮੁੱਲ ਅਤੇ ਹੋਰ ਡੇਟਾ ਸਤਹਾਂ ਅਤੇ ਕੰਟਰੋਲ ਦਾ ਵਰਣਨ ਕਰਦੇ ਹਨ, ਰੌਸ਼ਨੀ ਦਾ ਨਹੀਂ — ਇਸ ਲਈ ਉਹ ਦਰਵਾਜ਼ੇ ਵਿੱਚੋਂ ਬਿਨਾਂ ਬਦਲੇ ਲੰਘ ਜਾਂਦੇ ਹਨ, ਬਿਲਕੁਲ ਜਿਵੇਂ ਉਹ ਲਿਖੇ ਗਏ ਸਨ।', 'ਰੰਗ ਨੂੰ ਬਦਲੋ, ਡੇਟਾ ਨੂੰ ਬਖਸ਼ੋ: ਇਹ ਇੱਕੋ ਨਿਯਮ ਦੋਵਾਂ ਪਾਸਿਆਂ ਨੂੰ ਇਮਾਨਦਾਰ ਅਤੇ ਕੰਮ ਨੂੰ ਦੁਹਰਾਉਣਯੋਗ ਰੱਖਦਾ ਹੈ।'], ['ਵਰਕਿੰਗ ਸਪੇਸ ਦੇ ਅੰਦਰ, ਕੋਈ ਵੀ ਕਿਸੇ ਸਕ੍ਰੀਨ ਲਈ ਰੈਂਡਰ ਨਹੀਂ ਕਰਦਾ।', 'ਕੰਮ ਅਖੀਰ ਤੱਕ ਵਰਕਿੰਗ ਸਪੇਸ ਵਿੱਚ ਹੀ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਤਦ ਹੀ ਇਹ ਬਦਲਿਆ ਜਾਂਦਾ ਹੈ — ਇੱਕ ਵਾਰ — ਉਸ ਡਿਸਪਲੇ ਲਈ ਜਿਸ ਨੂੰ ਇਹ ਸੱਚਮੁੱਚ ਮਿਲੇਗਾ, ਸਿਰਫ਼ ਉਸ ਸਕ੍ਰੀਨ ਲਈ ਬਣੇ ਡਿਸਪਲੇ ਟ੍ਰਾਂਸਫਾਰਮ ਵਿੱਚ।', 'ਇੱਕ ਟੈਲੀਵਿਜ਼ਨ, ਇੱਕ ਫੋਨ ਅਤੇ ਇੱਕ ਪ੍ਰੋਜੈਕਟਰ ਹਰ ਇੱਕ ਇੱਕੋ ਮੁਕੰਮਲ ਨੰਬਰਾਂ ਦੀ ਵੱਖਰੀ ਰੈਂਡਰਿੰਗ ਮੰਗਦੇ ਹਨ, ਅਤੇ ਹਰ ਇੱਕ ਨੂੰ ਇੱਕੋ ਸਰੋਤ ਤੋਂ ਆਪਣੀ ਮਿਲਦੀ ਹੈ।', 'ਇਹੀ ਉਹ ਢਾਂਚਾ ਹੈ ਜਿਸ ਵਿੱਚੋਂ ਇਹ ਅੰਤਿਕਾ ਹੁਣ ਲੰਘੇਗਾ: ਪਹਿਲਾਂ ਧਾਰਨਾਵਾਂ, ਫਿਰ ਪੰਜ ਟੂਲ — DaVinci Resolve, Blender, Unreal Engine, Unity ਅਤੇ Substance Painter — SDR ਅਤੇ HDR ਜੋੜਿਆਂ ਵਿੱਚ, ਅਤੇ ਅੰਤ ਵਿੱਚ ਉਹ ਮਸ਼ੀਨਰੀ ਜੋ ਇਹਨਾਂ ਜਵਾਬਾਂ ਨੂੰ ਟੂਲਾਂ ਵਿਚਕਾਰ ਲੈ ਜਾਂਦੀ ਹੈ, ਜਿੱਥੇ OpenColorIO ਆਖਰੀ ਪੜਾਅ ਵਜੋਂ ਉਡੀਕ ਕਰਦਾ ਹੈ।', 'ਅੱਗੇ, ਉਸ ਕਿਸਮ ਦੀ ਸਪੇਸ ਜਿਸ ਵਿੱਚ ਕੰਮ ਕਰਨਾ ਸਾਰਥਕ ਹੈ: ਸੀਨ-ਰੈਫਰਡ ਕਲਰ ਸਪੇਸ ਕੀ ਹੈ?']]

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
        with open(os.path.join(SUBS, f"working-color-space.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "working-color-space.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'One Shot, Five Tools', 2: 'One Space to Work In', 3: 'Everything Converts at the Door', 4: 'The Rendering Is the Last Step'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is a Working Color Space? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 30, 2026) — native-speaker review recommended before publishing.",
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
