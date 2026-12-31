"""Subtitles for the HDR in Substance Painter episode — What is HDR in Substance Painter?

Created Dec 30, 2026, with the episode (Ep171 of the 172-episode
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

Outputs: subtitles/substance-painter-hdr.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/substance-painter-hdr.en.studio.srt (English, pre-shifted by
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


# Substance Painter HDR (Ep171) subtitle translations — sentence-aligned
# to the English beats (7/6/5/7). Machine drafts for owner review.
FR = [["Le blanc est censé être le sommet.", "Dans une texture ordinaire, un est le plafond : aucune valeur plus lumineuse ne peut être inscrite, parce que les nombres s'arrêtent simplement là.", "Mais certaines surfaces ne sont pas faites pour s'arrêter au blanc.", "Un panneau émissif, un filament incandescent, une porte de fournaise : ce sont des sources de lumière portant une texture, et dans la scène elles éclipsent tout ce qui les entoure.", "Une texture qui ne peut pas dépasser un ne peut pas les décrire honnêtement.", "Substance Painter donne à ces valeurs un endroit où vivre : le stockage en virgule flottante, où le plafond se soulève et où une valeur peut être deux, ou quatre, ou seize.", "Et le peintre travaille déjà sous une lumière vive : Painter éclaire sa fenêtre avec des cartes d'environnement HDR, dont l'espace de couleur peut être remplacé quand une carte en a besoin."], ["Une valeur au-delà de un ne signifie quelque chose que si tout le monde s'accorde sur ce que un signifie.", "Cet accord est l'espace de travail : l'espace déclaré où les nombres de la texture vivent pendant que le travail a lieu.", "Les réglages de Painter gardent les portes étiquetées séparément pour chaque type d'image : les fichiers huit bits, seize bits et en virgule flottante portent chacun leurs propres espaces de couleur par défaut, pour l'importation et pour l'exportation.", "Choisissez l'une des configurations Aces que Painter fournit, et l'espace de travail est ACEScg — référencé à la scène, au sens que cet appendice a établi : les valeurs sont proportionnelles à la lumière dans la scène, non à la luminosité sur un écran.", "Donc une valeur de quatre dans la texture n'est pas un artifice d'affichage.", "Les valeurs peintes sont des valeurs de scène, et quatre signifie quatre fois la lumière."], ["Le stockage n'est que la moitié de la promesse ; les valeurs doivent encore partir.", "Exportez la texture comme un fichier ordinaire de huit bits et la plage est coupée à la porte : tout ce qui dépasse un est aplati en blanc, et la luminosité que le peintre avait stockée a disparu.", "Exportez-la en virgule flottante — EXR fait partie des formats que Painter propose — et les valeurs linéaires de scène voyagent intactes, valeurs au-delà de un comprises, prêtes pour le moteur de rendu qui les dépensera.", "La signification voyage avec elles, aussi.", "Les réglages d'exportation de Painter portent un mot-clé d'espace de couleur qui écrit l'espace de couleur de l'exportation dans le nom du fichier lui-même, de sorte que le fichier arrive étiqueté : aucune devinette en aval sur ce que ses nombres signifient."], ["Painter est le dernier outil de cet appendice, et il a répondu aux mêmes trois questions auxquelles chaque outil avant lui a fait face.", "Qu'est-ce qui entre, et dans quel espace ?", "Où le travail a-t-il lieu ?", "Qu'est-ce qui sort, et dans quel espace ?", "Resolve y a répondu sur une page de réglages, Blender dans ses menus d'affichage, Unreal et Unity à l'intérieur de leurs moteurs, et Painter dans ses réglages de projet et d'exportation.", "Cinq interfaces, une architecture — et une bibliothèque qui peut transporter les réponses entre elles toutes, de sorte qu'une texture, un rendu et un étalonnage peuvent passer d'outil en outil sans que la signification ne se déplace pendant le transit.", "Cette bibliothèque est le sujet de l'épisode final de la série : Qu'est-ce qu'OpenColorIO ?"]]

ES = [["Se supone que el blanco es el techo.", "En una textura ordinaria, uno es el techo: no se puede escribir ningún valor más brillante, porque los números simplemente se detienen ahí.", "Pero algunas superficies no están hechas para detenerse en el blanco.", "Un letrero emisivo, un filamento incandescente, una puerta de horno: son fuentes de luz que llevan una textura, y en la escena eclipsan todo lo que las rodea.", "Una textura que no puede pasar de uno no puede describirlas con honestidad.", "Substance Painter da a esos valores un lugar donde vivir: el almacenamiento en coma flotante, donde el techo se levanta y un valor puede ser dos, o cuatro, o dieciséis.", "Y el pintor ya trabaja bajo una luz brillante: Painter ilumina su ventana con mapas de entorno HDR, cuyo espacio de color puede anularse cuando un mapa lo necesita."], ["Un valor más allá de uno solo significa algo si todos están de acuerdo en lo que uno significa.", "Ese acuerdo es el espacio de trabajo: el espacio declarado donde los números de la textura viven mientras ocurre el trabajo.", "Los ajustes de Painter mantienen las puertas etiquetadas por separado para cada tipo de imagen: los archivos de ocho bits, dieciséis bits y coma flotante llevan cada uno sus propios espacios de color predeterminados, para importar y para exportar.", "Elige una de las configuraciones Aces que Painter incluye, y el espacio de trabajo es ACEScg — referido a la escena, en el sentido que este apéndice estableció: los valores son proporcionales a la luz en la escena, no al brillo en una pantalla.", "Así que un valor de cuatro en la textura no es un truco de visualización.", "Los valores pintados son valores de escena, y cuatro significa cuatro veces la luz."], ["El almacenamiento es solo la mitad de la promesa; los valores todavía tienen que salir.", "Exporta la textura como un archivo ordinario de ocho bits y el rango se recorta en la puerta: todo lo que pasa de uno se aplana a blanco, y el brillo que el pintor almacenó desaparece.", "Expórtala en coma flotante — EXR está entre los formatos que Painter ofrece — y los valores lineales de escena viajan intactos, valores más allá de uno incluidos, listos para el renderizador que los gastará.", "El significado viaja con ellos, también.", "Los ajustes de exportación de Painter llevan una palabra clave de espacio de color que escribe el espacio de color de la exportación en el propio nombre del archivo, de modo que el archivo llega etiquetado: nada de adivinar aguas abajo lo que significan sus números."], ["Painter es la última herramienta de este apéndice, y respondió las mismas tres preguntas que enfrentó cada herramienta antes que ella.", "¿Qué entra, y en qué espacio?", "¿Dónde ocurre el trabajo?", "¿Qué sale, y en qué espacio?", "Resolve las respondió en una página de ajustes, Blender en sus menús de vista, Unreal y Unity dentro de sus motores, y Painter en sus ajustes de proyecto y exportación.", "Cinco interfaces, una arquitectura — y una biblioteca que puede llevar las respuestas entre todas ellas, de modo que una textura, un renderizado y una corrección pueden cruzar de herramienta en herramienta sin que el significado se desplace en tránsito.", "Esa biblioteca es el tema del episodio final de la serie: ¿Qué es OpenColorIO?"]]

IT = [["Il bianco dovrebbe essere il tetto.", "In una texture ordinaria, uno è il soffitto: nessun valore più luminoso può essere scritto, perché i numeri semplicemente si fermano lì.", "Ma alcune superfici non sono fatte per fermarsi al bianco.", "Un'insegna emissiva, un filamento incandescente, la porta di una fornace: sono sorgenti di luce che indossano una texture, e nella scena eclissano tutto ciò che le circonda.", "Una texture che non può superare uno non può descriverle onestamente.", "Substance Painter dà a quei valori un posto dove vivere: l'archiviazione in virgola mobile, dove il soffitto si solleva e un valore può essere due, o quattro, o sedici.", "E il pittore lavora già sotto una luce intensa: Painter illumina la sua finestra con mappe ambientali HDR, il cui spazio colore può essere sostituito quando una mappa ne ha bisogno."], ["Un valore oltre uno significa qualcosa solo se tutti concordano su che cosa significa uno.", "Quell'accordo è lo spazio di lavoro: lo spazio dichiarato in cui i numeri della texture vivono mentre il lavoro avviene.", "Le impostazioni di Painter mantengono le porte etichettate separatamente per ogni tipo di immagine: i file a otto bit, sedici bit e in virgola mobile portano ciascuno i propri spazi colore predefiniti, per l'importazione e per l'esportazione.", "Scegli una delle configurazioni Aces che Painter fornisce, e lo spazio di lavoro è ACEScg — riferito alla scena, nel senso che questa appendice ha stabilito: i valori sono proporzionali alla luce nella scena, non alla luminosità su uno schermo.", "Quindi un valore di quattro nella texture non è un trucco di visualizzazione.", "I valori dipinti sono valori di scena, e quattro significa quattro volte la luce."], ["L'archiviazione è solo metà della promessa; i valori devono ancora uscire.", "Esporta la texture come un ordinario file a otto bit e l'intervallo viene tagliato alla porta: tutto ciò che supera uno viene appiattito a bianco, e la luminosità che il pittore aveva archiviato è sparita.", "Esportala in virgola mobile — EXR è tra i formati che Painter offre — e i valori lineari di scena viaggiano intatti, valori oltre uno inclusi, pronti per il renderer che li spenderà.", "Anche il significato viaggia con loro.", "Le impostazioni di esportazione di Painter portano una parola chiave di spazio colore che scrive lo spazio colore dell'esportazione nel nome stesso del file, così il file arriva etichettato: niente congetture a valle su che cosa significhino i suoi numeri."], ["Painter è l'ultimo strumento di questa appendice, e ha risposto alle stesse tre domande che ogni strumento prima di lui ha affrontato.", "Che cosa entra, e in quale spazio?", "Dove avviene il lavoro?", "Che cosa esce, e in quale spazio?", "Resolve vi ha risposto su una pagina di impostazioni, Blender nei suoi menu di vista, Unreal e Unity dentro i loro motori, e Painter nelle sue impostazioni di progetto ed esportazione.", "Cinque interfacce, un'architettura — e una libreria che può trasportare le risposte tra tutte loro, così una texture, un rendering e una correzione possono passare da strumento a strumento senza che il significato si sposti in transito.", "Quella libreria è l'argomento dell'episodio finale della serie: Che cos'è OpenColorIO?"]]

PT_BR = [["O branco deveria ser o topo.", "Numa textura comum, um é o teto: nenhum valor mais brilhante pode ser escrito, porque os números simplesmente param ali.", "Mas algumas superfícies não foram feitas para parar no branco.", "Uma placa emissiva, um filamento incandescente, uma porta de fornalha: são fontes de luz vestindo uma textura, e na cena elas ofuscam tudo ao redor.", "Uma textura que não consegue passar de um não consegue descrevê-las com honestidade.", "O Substance Painter dá a esses valores um lugar para viver: o armazenamento em ponto flutuante, onde o teto se levanta e um valor pode ser dois, ou quatro, ou dezesseis.", "E o pintor já trabalha sob luz forte: o Painter ilumina sua janela de visualização com mapas de ambiente HDR, cujo espaço de cor pode ser substituído quando um mapa precisa."], ["Um valor além de um só significa algo se todo mundo concordar sobre o que um significa.", "Esse acordo é o espaço de trabalho: o espaço declarado onde os números da textura vivem enquanto o trabalho acontece.", "As configurações do Painter mantêm as portas rotuladas separadamente para cada tipo de imagem: arquivos de oito bits, dezesseis bits e ponto flutuante carregam cada um seus próprios espaços de cor padrão, para importação e para exportação.", "Escolha uma das configurações Aces que o Painter inclui, e o espaço de trabalho é ACEScg — referido à cena, no sentido que este apêndice estabeleceu: os valores são proporcionais à luz na cena, não ao brilho numa tela.", "Então um valor de quatro na textura não é um truque de exibição.", "Os valores pintados são valores de cena, e quatro significa quatro vezes a luz."], ["O armazenamento é só metade da promessa; os valores ainda precisam sair.", "Exporte a textura como um arquivo comum de oito bits e a faixa é cortada na porta: tudo que passa de um é achatado para branco, e o brilho que o pintor armazenou se foi.", "Exporte em ponto flutuante — o EXR está entre os formatos que o Painter oferece — e os valores lineares de cena viajam intactos, valores além de um incluídos, prontos para o renderizador que vai gastá-los.", "O significado viaja com eles, também.", "As configurações de exportação do Painter carregam uma palavra-chave de espaço de cor que escreve o espaço de cor da exportação no próprio nome do arquivo, de modo que o arquivo chega rotulado: nada de adivinhar depois o que seus números significam."], ["O Painter é a última ferramenta deste apêndice, e respondeu às mesmas três perguntas que cada ferramenta antes dele enfrentou.", "O que entra, e em que espaço?", "Onde o trabalho acontece?", "O que sai, e em que espaço?", "O Resolve respondeu numa página de configurações, o Blender em seus menus de exibição, o Unreal e o Unity dentro de seus motores, e o Painter em suas configurações de projeto e exportação.", "Cinco interfaces, uma arquitetura — e uma biblioteca que pode carregar as respostas entre todas elas, de modo que uma textura, uma renderização e uma gradação podem cruzar de ferramenta em ferramenta sem que o significado mude em trânsito.", "Essa biblioteca é o assunto do episódio final da série: O que é OpenColorIO?"]]

PT_PT = [["O branco devia ser o topo.", "Numa textura vulgar, um é o tecto: nenhum valor mais luminoso pode ser escrito, porque os números simplesmente param ali.", "Mas algumas superfícies não foram feitas para parar no branco.", "Um letreiro emissivo, um filamento incandescente, uma porta de fornalha: são fontes de luz a vestir uma textura, e na cena ofuscam tudo o que as rodeia.", "Uma textura que não consegue passar de um não consegue descrevê-las com honestidade.", "O Substance Painter dá a esses valores um sítio onde viver: o armazenamento em vírgula flutuante, onde o tecto se levanta e um valor pode ser dois, ou quatro, ou dezasseis.", "E o pintor já trabalha sob luz intensa: o Painter ilumina a sua janela de visualização com mapas de ambiente HDR, cujo espaço de cor pode ser sobreposto quando um mapa dele necessita."], ["Um valor para lá de um só significa alguma coisa se todos concordarem sobre o que um significa.", "Esse acordo é o espaço de trabalho: o espaço declarado onde os números da textura vivem enquanto o trabalho decorre.", "As definições do Painter mantêm as portas rotuladas separadamente para cada tipo de imagem: os ficheiros de oito bits, dezasseis bits e vírgula flutuante trazem cada um os seus próprios espaços de cor predefinidos, para importação e para exportação.", "Escolha-se uma das configurações Aces que o Painter inclui, e o espaço de trabalho é ACEScg — referido à cena, no sentido que este apêndice estabeleceu: os valores são proporcionais à luz na cena, não à luminosidade num ecrã.", "Logo, um valor de quatro na textura não é um truque de visualização.", "Os valores pintados são valores de cena, e quatro significa quatro vezes a luz."], ["O armazenamento é apenas metade da promessa; os valores ainda têm de sair.", "Exporte-se a textura como um ficheiro vulgar de oito bits e a gama é cortada à porta: tudo o que passa de um é achatado para branco, e a luminosidade que o pintor armazenara desapareceu.", "Exporte-se em vírgula flutuante — o EXR está entre os formatos que o Painter oferece — e os valores lineares de cena viajam intactos, valores para lá de um incluídos, prontos para o renderizador que os irá gastar.", "O significado viaja com eles, também.", "As definições de exportação do Painter trazem uma palavra-chave de espaço de cor que escreve o espaço de cor da exportação no próprio nome do ficheiro, de modo que o ficheiro chega rotulado: nada de adivinhações a jusante sobre o que os seus números significam."], ["O Painter é a última ferramenta deste apêndice, e respondeu às mesmas três perguntas que cada ferramenta antes dele enfrentou.", "O que entra, e em que espaço?", "Onde decorre o trabalho?", "O que sai, e em que espaço?", "O Resolve respondeu numa página de definições, o Blender nos seus menus de vista, o Unreal e o Unity dentro dos seus motores, e o Painter nas suas definições de projecto e exportação.", "Cinco interfaces, uma arquitectura — e uma biblioteca que pode transportar as respostas entre todas elas, de modo que uma textura, uma renderização e uma gradação podem cruzar de ferramenta em ferramenta sem que o significado se desloque em trânsito.", "Essa biblioteca é o assunto do episódio final da série: O que é OpenColorIO?"]]

ZH = [["白色本应是顶点。", "在普通纹理中，一就是天花板：无法写入更亮的值，因为数字就停在那里。", "但有些表面并不打算停在白色。", "发光招牌、发光灯丝、熔炉门：这些是穿着纹理的光源，在场景中它们比周围的一切都更耀眼。", "无法超过一的纹理无法诚实地描述它们。", "Substance Painter 给这些值一个安身之处：浮点存储，在那里天花板升起，一个值可以是二、四或十六。", "而画家已经在强光下工作：Painter 用 HDR 环境贴图照亮其视口，当贴图需要时，其颜色空间可以被覆盖。"], ["超过一的值只有在所有人都同意一的含义时才有意义。", "这种共识就是工作空间：纹理数字在工作进行时所居住的声明空间。", "Painter 的设置按每种图像类型分别标注各个入口：八位、十六位和浮点文件各自带有自己的默认颜色空间，用于导入和导出。", "选择 Painter 附带的 Aces 配置之一，工作空间就是 ACEScg——场景参照，正如本附录所确立的含义：这些值与场景中的光线成正比，而不是与屏幕上的亮度成正比。", "所以纹理中为四的值不是显示把戏。", "绘制的值就是场景值，四意味着四倍的光。"], ["存储只是承诺的一半；这些值仍然必须离开。", "将纹理导出为普通的八位文件，范围在门口就被裁剪：所有超过一的内容都被压平为白色，画家存储的亮度消失了。", "以浮点导出——EXR 是 Painter 提供的格式之一——场景线性值完好无损地传输，包括超过一的值，为将要使用它们的渲染器做好准备。", "含义也随之一起传输。", "Painter 的导出设置带有一个颜色空间关键字，它将导出的颜色空间写入文件名本身，因此文件到达时带有标签：下游无需猜测其数字的含义。"], ["Painter 是本附录中的最后一个工具，它回答了之前每个工具都面临的同样三个问题。", "什么进来，以什么空间？", "工作在哪里进行？", "什么出去，以什么空间？", "Resolve 在设置页面上回答了它们，Blender 在其视图菜单中，Unreal 和 Unity 在其引擎内部，而 Painter 在其项目和导出设置中。", "五个界面，一种架构——以及一个可以在所有工具之间传递答案的库，这样纹理、渲染和调色可以从一个工具穿越到另一个工具，而含义在传输过程中不会偏移。", "该库是本系列最后一集的主题：什么是 OpenColorIO？"]]

PA = [["ਚਿੱਟੇ ਨੂੰ ਸਿਖਰ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ।", "ਇੱਕ ਸਧਾਰਨ ਟੈਕਸਚਰ ਵਿੱਚ, ਇੱਕ ਛੱਤ ਹੈ: ਕੋਈ ਵੀ ਚਮਕਦਾਰ ਮੁੱਲ ਨਹੀਂ ਲਿਖਿਆ ਜਾ ਸਕਦਾ, ਕਿਉਂਕਿ ਨੰਬਰ ਬਸ ਉੱਥੇ ਹੀ ਰੁਕ ਜਾਂਦੇ ਹਨ।", "ਪਰ ਕੁਝ ਸਤਹਾਂ ਚਿੱਟੇ 'ਤੇ ਰੁਕਣ ਲਈ ਨਹੀਂ ਬਣੀਆਂ।", "ਇੱਕ ਨਿਕਾਸੀ ਸਾਈਨ, ਇੱਕ ਚਮਕਦਾ ਫਿਲਾਮੈਂਟ, ਇੱਕ ਭੱਠੀ ਦਾ ਦਰਵਾਜ਼ਾ: ਇਹ ਟੈਕਸਚਰ ਪਹਿਨੇ ਹੋਏ ਰੌਸ਼ਨੀ ਸਰੋਤ ਹਨ, ਅਤੇ ਸੀਨ ਵਿੱਚ ਇਹ ਆਪਣੇ ਆਲੇ-ਦੁਆਲੇ ਦੀ ਹਰ ਚੀਜ਼ ਨੂੰ ਮਾਤ ਪਾਉਂਦੇ ਹਨ।", "ਇੱਕ ਟੈਕਸਚਰ ਜੋ ਇੱਕ ਤੋਂ ਅੱਗੇ ਨਹੀਂ ਜਾ ਸਕਦਾ, ਉਹਨਾਂ ਦਾ ਇਮਾਨਦਾਰੀ ਨਾਲ ਵਰਣਨ ਨਹੀਂ ਕਰ ਸਕਦਾ।", "Substance Painter ਉਹਨਾਂ ਮੁੱਲਾਂ ਨੂੰ ਰਹਿਣ ਲਈ ਥਾਂ ਦਿੰਦਾ ਹੈ: ਫਲੋਟਿੰਗ-ਪੁਆਇੰਟ ਸਟੋਰੇਜ, ਜਿੱਥੇ ਛੱਤ ਉੱਠ ਜਾਂਦੀ ਹੈ ਅਤੇ ਇੱਕ ਮੁੱਲ ਦੋ, ਜਾਂ ਚਾਰ, ਜਾਂ ਸੋਲਾਂ ਹੋ ਸਕਦਾ ਹੈ।", "ਅਤੇ ਚਿੱਤਰਕਾਰ ਪਹਿਲਾਂ ਹੀ ਤੇਜ਼ ਰੌਸ਼ਨੀ ਹੇਠ ਕੰਮ ਕਰਦਾ ਹੈ: Painter ਆਪਣੇ ਵਿਊਪੋਰਟ ਨੂੰ HDR ਵਾਤਾਵਰਣ ਨਕਸ਼ਿਆਂ ਨਾਲ ਰੌਸ਼ਨ ਕਰਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਦੇ ਰੰਗ ਸਪੇਸ ਨੂੰ ਉਦੋਂ ਬਦਲਿਆ ਜਾ ਸਕਦਾ ਹੈ ਜਦੋਂ ਕਿਸੇ ਨਕਸ਼ੇ ਨੂੰ ਇਸ ਦੀ ਲੋੜ ਹੋਵੇ।"], ["ਇੱਕ ਤੋਂ ਅੱਗੇ ਦਾ ਮੁੱਲ ਤਾਂ ਹੀ ਕੁਝ ਮਾਅਨੇ ਰੱਖਦਾ ਹੈ ਜੇ ਹਰ ਕੋਈ ਸਹਿਮਤ ਹੋਵੇ ਕਿ ਇੱਕ ਦਾ ਕੀ ਮਤਲਬ ਹੈ।", "ਉਹ ਸਹਿਮਤੀ ਵਰਕਿੰਗ ਸਪੇਸ ਹੈ: ਉਹ ਘੋਸ਼ਿਤ ਸਪੇਸ ਜਿੱਥੇ ਟੈਕਸਚਰ ਦੇ ਨੰਬਰ ਕੰਮ ਹੁੰਦੇ ਸਮੇਂ ਰਹਿੰਦੇ ਹਨ।", "Painter ਦੀਆਂ ਸੈਟਿੰਗਾਂ ਹਰ ਕਿਸਮ ਦੀ ਤਸਵੀਰ ਲਈ ਦਰਵਾਜ਼ਿਆਂ ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਲੇਬਲ ਕਰਦੀਆਂ ਹਨ: ਅੱਠ-ਬਿਟ, ਸੋਲਾਂ-ਬਿਟ ਅਤੇ ਫਲੋਟਿੰਗ-ਪੁਆਇੰਟ ਫਾਈਲਾਂ ਹਰ ਇੱਕ ਆਯਾਤ ਅਤੇ ਨਿਰਯਾਤ ਲਈ ਆਪਣੇ ਖੁਦ ਦੇ ਡਿਫੌਲਟ ਰੰਗ ਸਪੇਸ ਲੈ ਕੇ ਆਉਂਦੀਆਂ ਹਨ।", "Painter ਦੁਆਰਾ ਭੇਜੀਆਂ Aces ਸੰਰਚਨਾਵਾਂ ਵਿੱਚੋਂ ਇੱਕ ਚੁਣੋ, ਅਤੇ ਵਰਕਿੰਗ ਸਪੇਸ ACEScg ਹੈ — ਸੀਨ-ਰੈਫਰਡ, ਉਸ ਅਰਥ ਵਿੱਚ ਜੋ ਇਸ ਅੰਤਿਕਾ ਨੇ ਸਥਾਪਿਤ ਕੀਤਾ: ਮੁੱਲ ਸੀਨ ਵਿੱਚ ਰੌਸ਼ਨੀ ਦੇ ਅਨੁਪਾਤੀ ਹਨ, ਸਕ੍ਰੀਨ 'ਤੇ ਚਮਕ ਦੇ ਨਹੀਂ।", "ਇਸ ਲਈ ਟੈਕਸਚਰ ਵਿੱਚ ਚਾਰ ਦਾ ਮੁੱਲ ਕੋਈ ਡਿਸਪਲੇ ਚਾਲ ਨਹੀਂ ਹੈ।", "ਪੇਂਟ ਕੀਤੇ ਮੁੱਲ ਸੀਨ ਮੁੱਲ ਹਨ, ਅਤੇ ਚਾਰ ਦਾ ਮਤਲਬ ਹੈ ਚਾਰ ਗੁਣਾ ਰੌਸ਼ਨੀ।"], ["ਸਟੋਰੇਜ ਵਾਅਦੇ ਦਾ ਸਿਰਫ਼ ਅੱਧਾ ਹਿੱਸਾ ਹੈ; ਮੁੱਲਾਂ ਨੂੰ ਅਜੇ ਵੀ ਬਾਹਰ ਜਾਣਾ ਪੈਂਦਾ ਹੈ।", "ਟੈਕਸਚਰ ਨੂੰ ਇੱਕ ਸਧਾਰਨ ਅੱਠ-ਬਿਟ ਫਾਈਲ ਵਜੋਂ ਨਿਰਯਾਤ ਕਰੋ ਅਤੇ ਰੇਂਜ ਦਰਵਾਜ਼ੇ 'ਤੇ ਕੱਟੀ ਜਾਂਦੀ ਹੈ: ਇੱਕ ਤੋਂ ਅੱਗੇ ਦੀ ਹਰ ਚੀਜ਼ ਚਿੱਟੇ ਵਿੱਚ ਸਮਤਲ ਹੋ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਚਿੱਤਰਕਾਰ ਦੁਆਰਾ ਸਟੋਰ ਕੀਤੀ ਚਮਕ ਖਤਮ ਹੋ ਜਾਂਦੀ ਹੈ।", "ਇਸ ਨੂੰ ਫਲੋਟਿੰਗ ਪੁਆਇੰਟ ਵਿੱਚ ਨਿਰਯਾਤ ਕਰੋ — EXR ਉਹਨਾਂ ਫਾਰਮੈਟਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ ਜੋ Painter ਪੇਸ਼ ਕਰਦਾ ਹੈ — ਅਤੇ ਸੀਨ-ਲੀਨੀਅਰ ਮੁੱਲ ਬਰਕਰਾਰ ਯਾਤਰਾ ਕਰਦੇ ਹਨ, ਇੱਕ ਤੋਂ ਅੱਗੇ ਦੇ ਮੁੱਲਾਂ ਸਮੇਤ, ਉਸ ਰੈਂਡਰਰ ਲਈ ਤਿਆਰ ਜੋ ਉਹਨਾਂ ਨੂੰ ਖਰਚ ਕਰੇਗਾ।", "ਅਰਥ ਵੀ ਉਹਨਾਂ ਦੇ ਨਾਲ ਯਾਤਰਾ ਕਰਦਾ ਹੈ।", "Painter ਦੀਆਂ ਨਿਰਯਾਤ ਸੈਟਿੰਗਾਂ ਵਿੱਚ ਇੱਕ ਰੰਗ ਸਪੇਸ ਕੀਵਰਡ ਹੁੰਦਾ ਹੈ ਜੋ ਨਿਰਯਾਤ ਦੇ ਰੰਗ ਸਪੇਸ ਨੂੰ ਫਾਈਲ ਦੇ ਨਾਮ ਵਿੱਚ ਹੀ ਲਿਖਦਾ ਹੈ, ਇਸ ਲਈ ਫਾਈਲ ਲੇਬਲ ਕੀਤੀ ਆਉਂਦੀ ਹੈ: ਹੇਠਾਂ ਵੱਲ ਇਸ ਬਾਰੇ ਕੋਈ ਅੰਦਾਜ਼ਾ ਨਹੀਂ ਕਿ ਇਸ ਦੇ ਨੰਬਰਾਂ ਦਾ ਕੀ ਮਤਲਬ ਹੈ।"], ["Painter ਇਸ ਅੰਤਿਕਾ ਦਾ ਆਖਰੀ ਟੂਲ ਹੈ, ਅਤੇ ਇਸ ਨੇ ਉਹੀ ਤਿੰਨ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦਿੱਤੇ ਜਿਨ੍ਹਾਂ ਦਾ ਸਾਹਮਣਾ ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਹਰ ਟੂਲ ਨੇ ਕੀਤਾ ਸੀ।", "ਕੀ ਆਉਂਦਾ ਹੈ, ਅਤੇ ਕਿਸ ਸਪੇਸ ਵਿੱਚ?", "ਕੰਮ ਕਿੱਥੇ ਹੁੰਦਾ ਹੈ?", "ਕੀ ਬਾਹਰ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਕਿਸ ਸਪੇਸ ਵਿੱਚ?", "Resolve ਨੇ ਉਹਨਾਂ ਦੇ ਜਵਾਬ ਇੱਕ ਸੈਟਿੰਗ ਪੇਜ 'ਤੇ ਦਿੱਤੇ, Blender ਨੇ ਆਪਣੇ ਵਿਊ ਮੈਨੂਆਂ ਵਿੱਚ, Unreal ਅਤੇ Unity ਨੇ ਆਪਣੇ ਇੰਜਣਾਂ ਦੇ ਅੰਦਰ, ਅਤੇ Painter ਨੇ ਆਪਣੀਆਂ ਪ੍ਰੋਜੈਕਟ ਅਤੇ ਨਿਰਯਾਤ ਸੈਟਿੰਗਾਂ ਵਿੱਚ।", "ਪੰਜ ਇੰਟਰਫੇਸ, ਇੱਕ ਢਾਂਚਾ — ਅਤੇ ਇੱਕ ਲਾਇਬ੍ਰੇਰੀ ਜੋ ਜਵਾਬਾਂ ਨੂੰ ਉਹਨਾਂ ਸਾਰਿਆਂ ਵਿਚਕਾਰ ਲੈ ਜਾ ਸਕਦੀ ਹੈ, ਤਾਂ ਜੋ ਇੱਕ ਟੈਕਸਚਰ, ਇੱਕ ਰੈਂਡਰ ਅਤੇ ਇੱਕ ਗ੍ਰੇਡ ਟੂਲ ਤੋਂ ਟੂਲ ਤੱਕ ਬਿਨਾਂ ਅਰਥ ਦੇ ਆਵਾਜਾਈ ਵਿੱਚ ਬਦਲੇ ਪਾਰ ਕਰ ਸਕਣ।", "ਉਹ ਲਾਇਬ੍ਰੇਰੀ ਇਸ ਲੜੀ ਦੇ ਆਖਰੀ ਐਪੀਸੋਡ ਦਾ ਵਿਸ਼ਾ ਹੈ: OpenColorIO ਕੀ ਹੈ?"]]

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
        with open(os.path.join(SUBS, f"substance-painter-hdr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "substance-painter-hdr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'Painting Past One', 2: 'The Working Space Decides What Bright Means', 3: 'Out in Float', 4: 'The Last Tool Hands to the Librarian'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is HDR in Substance Painter? ({NAMES[lang]})",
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
