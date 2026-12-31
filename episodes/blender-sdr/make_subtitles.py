"""Subtitles for the SDR in Blender episode — What is SDR in Blender?

Created Dec 30, 2026, with the episode (Ep164 of the 172-episode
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

Outputs: subtitles/blender-sdr.<lang>.srt for the eight
languages (timed against the PLAIN cut; join_umbrella shifts them
by the intro-card duration when embedding) plus
subtitles/blender-sdr.en.studio.srt (English, pre-shifted by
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


# SDR in Blender (Ep164) subtitle translations — sentence-aligned
# to the English beats (8/7/9/7). Machine drafts for owner review.
FR = [["Blender est gratuit, open source, et — cela surprend — géré en couleur par la machinerie propre de l'industrie du cinéma.", 'Sa gestion des couleurs repose sur OpenColorIO : la bibliothèque qui clôt cet appendice est livrée en son sein.', 'Les images entrent par des espaces de couleur nommés.', 'Le rendu et la composition ont lieu dans un espace linéaire à la scène.', 'Ce que vous voyez sur le moniteur est une vue — un rendu de la scène, non la scène elle-même.', "L'espace de travail de Blender est le Rec. 709 linéaire : les primaires de la télévision dont la courbe d'encodage a été retirée, de sorte que la lumière se comporte comme la lumière dans le monde.", 'Doublez les photons, et les valeurs doublent.', "C'est l'architecture par laquelle cet appendice s'est ouvert, sur un portable — non un module externe, mais la façon dont le programme traite chaque rendu."], ['La discipline quotidienne est la discipline de studio.', "Une texture de couleur arrive encodée pour l'affichage, en sRGB, et Blender la convertit dans l'espace de travail avant qu'un seul rayon soit tracé ; laissez-la non convertie et le rendu est mathématiquement faux.", "Les données qui ne sont pas de la couleur — une carte de normales, une carte de rugosité, un masque — sont marquées non-couleur, de sorte qu'aucune transformée ne les touche : gérer la couleur, c'est aussi savoir ce qui n'est pas couleur.", 'Le rendu est conservé en virgule flottante, linéaire à la scène, et le fichier intermédiaire que le manuel recommande est OpenEXR : il stocke la scène, sans rien rendre au passage.', 'Enregistrez un PNG pour le web, et la vue est appliquée à la sortie.', "Gardez l'EXR, et la scène survit — prête à être composée, étalonnée ou rendue pour des écrans pas encore inventés.", "Le fichier survit à l'écran."], ['Pendant des années, la vue standard de Blender était une conversion simple — et cela se voyait.', "Un rendu linéaire à la scène contient plus de luminosité que n'importe quel moniteur, et la conversion simple l'écrêtait à plat : les ciels brillants devenaient blancs, les lampes explosaient en taches.", 'En 2017, un contributeur nommé Troy Sobotka a donné à Blender une autre transformée de vue : Filmic.', "Filmic traite la scène comme le film traite la lumière : les hautes lumières décroissent en douceur au lieu d'être amputées, le contraste tient dans les tons moyens, et les couleurs vives se désaturent comme les caméras les voient faire.", 'Elle est devenue la vue par défaut, et les rendus Blender ressemblaient à des photographies.', "Le moteur de rendu n'avait pas changé.", 'La vue, si.', "Le rendu n'est pas l'image.", "L'image est le rendu, rendu — à travers une transformée que quelqu'un a choisie à dessein."], ['Filmic gardait un défaut célèbre : poussez une couleur assez fort — un néon — et, en route vers le blanc, elle errait à travers des teintes jamais présentes dans la scène.', "En 2023, Blender 4 l'a remplacée par AgX, le successeur de Sobotka : quelque seize diaphragmes et demi de plage, et des couleurs surexposées qui se dirigent vers le blanc comme le film et les caméras se comportent.", 'Filmic demeure, marquée obsolète, de sorte que les anciens fichiers continuent de correspondre à eux-mêmes.', "Une vue neutre du Khronos Group sert le travail produit : un matériau rendu correspond à la couleur sRGB qu'on lui a fournie.", "La configuration peut être échangée contre celle d'un studio — la machinerie du finale de cet appendice.", "Toute cette machinerie de vues existe parce que le rendu contient plus que ce qu'un écran SDR peut montrer.", "Ensuite : Qu'est-ce que le HDR dans Blender ?"]]

ES = [['Blender es gratuito, de código abierto y — esto sorprende — gestiona el color con la maquinaria propia de la industria del cine.', 'Su gestión de color se basa en OpenColorIO: la biblioteca con la que cierra este apéndice viene dentro de él.', 'Las imágenes entran a través de espacios de color con nombre.', 'La renderización y la composición ocurren en un espacio lineal a la escena.', 'Lo que ves en el monitor es una vista — una renderización de la escena, no la escena misma.', 'El espacio de trabajo de Blender es Rec. 709 lineal: las primarias de la televisión con la curva de codificación eliminada, para que la luz se comporte como la luz en el mundo.', 'Duplica los fotones y los valores se duplican.', 'Es la arquitectura con la que abrió este apéndice, en un portátil — no un complemento, sino la forma en que el programa maneja cada render.'], ['La disciplina cotidiana es la disciplina del estudio.', 'Una textura de color llega codificada para visualización, en sRGB, y Blender la convierte al espacio de trabajo antes de trazar un solo rayo; déjala sin convertir y el render es matemáticamente incorrecto.', 'Los datos que no son color — un mapa de normales, un mapa de rugosidad, una máscara — se marcan como no-color, para que ninguna transformada los toque: gestionar el color significa saber qué no es color.', 'El render se mantiene en punto flotante, lineal a la escena, y el archivo intermedio que recomienda el manual es OpenEXR: almacena la escena, sin que nada se renderice en el camino.', 'Guarda un PNG para la web y la vista se aplica a la salida.', 'Guarda el EXR y la escena sobrevive — lista para componerse, etalonarse o renderizarse para pantallas aún no inventadas.', 'El archivo sobrevive a la pantalla.'], ['Durante años, la vista estándar de Blender fue una conversión simple — y se notaba.', 'Un render lineal a la escena contiene más brillo que cualquier monitor, y la conversión simple lo recortaba en plano: los cielos brillantes se volvían blancos, las lámparas reventaban en manchas.', 'En 2017, un colaborador llamado Troy Sobotka le dio a Blender una transformada de vista distinta: Filmic.', 'Filmic trata la escena como el cine trata la luz: los brillos caen suavemente en lugar de ser amputados, el contraste se mantiene en los tonos medios y los colores brillantes se desaturan como las cámaras los ven hacerlo.', 'Se convirtió en la vista predeterminada, y los renders de Blender parecían fotografías.', 'El renderizador no había cambiado.', 'La vista, sí.', 'El render no es la imagen.', 'La imagen es el render, renderizado — a través de una transformada que alguien eligió a propósito.'], ['Filmic conservaba un defecto famoso: empuja un color con suficiente fuerza — un letrero de neón — y, camino al blanco, vagaba por tonos que nunca estuvieron en la escena.', 'En 2023, Blender 4 lo reemplazó con AgX, el sucesor de Sobotka: unos dieciséis pasos y medio de rango, y colores sobreexpuestos que se dirigen hacia el blanco como se comportan el cine y las cámaras.', 'Filmic permanece, marcado como obsoleto, para que los archivos antiguos sigan coincidiendo consigo mismos.', 'Una vista neutra del Khronos Group sirve al trabajo de producto: un material renderizado coincide con el color sRGB que se le suministró.', 'La configuración puede intercambiarse por la propia de un estudio — la maquinaria del final de este apéndice.', 'Toda esta maquinaria de vistas existe porque el render contiene más de lo que una pantalla SDR puede mostrar.', 'A continuación: ¿Qué es HDR en Blender?']]

IT = [["Blender è gratuito, open source e — questo sorprende — gestisce il colore con il macchinario proprio dell'industria cinematografica.", 'La sua gestione del colore si basa su OpenColorIO: la libreria con cui si chiude questa appendice è inclusa al suo interno.', 'Le immagini entrano attraverso spazi colore denominati.', 'Il rendering e il compositing avvengono in uno spazio lineare alla scena.', 'Ciò che vedi sul monitor è una vista — un rendering della scena, non la scena stessa.', 'Lo spazio di lavoro di Blender è il Rec. 709 lineare: i primari della televisione con la curva di codifica rimossa, così la luce si comporta come la luce nel mondo.', 'Raddoppia i fotoni e i valori raddoppiano.', "È l'architettura con cui questa appendice si è aperta, su un portatile — non un plug-in, ma il modo in cui il programma gestisce ogni render."], ['La disciplina quotidiana è la disciplina da studio.', 'Una texture colore arriva codificata per la visualizzazione, in sRGB, e Blender la converte nello spazio di lavoro prima che un solo raggio venga tracciato; lasciala non convertita e il render è matematicamente sbagliato.', 'I dati che non sono colore — una mappa delle normali, una mappa di rugosità, una maschera — sono contrassegnati come non-colore, così nessuna trasformata li tocca: gestire il colore significa sapere che cosa non è colore.', 'Il render è mantenuto in virgola mobile, lineare alla scena, e il file intermedio raccomandato dal manuale è OpenEXR: conserva la scena, senza che nulla venga reso via.', 'Salva un PNG per il web e la vista viene applicata in uscita.', "Conserva l'EXR e la scena sopravvive — pronta per essere composta, corretta o renderizzata per schermi non ancora inventati.", 'Il file sopravvive al display.'], ['Per anni, la vista standard di Blender è stata una conversione semplice — e si vedeva.', 'Un render lineare alla scena contiene più luminosità di qualsiasi monitor, e la conversione semplice lo tagliava piatto: i cieli luminosi diventavano bianchi, le lampade esplodevano in macchie.', 'Nel 2017, un collaboratore di nome Troy Sobotka ha dato a Blender una trasformata di vista diversa: Filmic.', 'Filmic tratta la scena come la pellicola tratta la luce: le alte luci decadono dolcemente invece di essere amputate, il contrasto regge nei toni medi e i colori brillanti si desaturano come le fotocamere li vedono fare.', 'È diventata la vista predefinita, e i render di Blender sembravano fotografie.', 'Il renderer non era cambiato.', 'La vista, sì.', "Il render non è l'immagine.", "L'immagine è il render, reso — attraverso una trasformata che qualcuno ha scelto di proposito."], ["Filmic conservava un difetto famoso: spingi un colore abbastanza forte — un'insegna al neon — e, verso il bianco, vagava attraverso tonalità mai presenti nella scena.", "Nel 2023, Blender 4 l'ha sostituita con AgX, il successore di Sobotka: circa sedici stop e mezzo di gamma, e colori sovraesposti che si dirigono verso il bianco come si comportano pellicola e fotocamere.", 'Filmic rimane, contrassegnata come deprecata, così i vecchi file continuano a corrispondere a se stessi.', 'Una vista neutra del Khronos Group serve il lavoro di prodotto: un materiale renderizzato corrisponde al colore sRGB che gli è stato fornito.', 'La configurazione può essere scambiata con quella propria di uno studio — il macchinario del finale di questa appendice.', 'Tutto questo macchinario di viste esiste perché il render contiene più di quanto uno schermo SDR possa mostrare.', "Poi: Che cos'è l'HDR in Blender?"]]

PT_BR = [['O Blender é gratuito, de código aberto e — isto surpreende — gerencia cores com a maquinaria da própria indústria do cinema.', 'Seu gerenciamento de cor é baseado no OpenColorIO: a biblioteca que fecha este apêndice vem dentro dele.', 'As imagens entram por espaços de cor nomeados.', 'A renderização e a composição acontecem em um espaço linear à cena.', 'O que você vê no monitor é uma vista — uma renderização da cena, não a cena em si.', 'O espaço de trabalho do Blender é o Rec. 709 linear: as primárias da televisão com a curva de codificação removida, para que a luz se comporte como a luz no mundo.', 'Dobre os fótons e os valores dobram.', 'É a arquitetura com que este apêndice abriu, em um laptop — não um plug-in, mas o modo como o programa lida com cada render.'], ['A disciplina cotidiana é a disciplina de estúdio.', 'Uma textura de cor chega codificada para exibição, em sRGB, e o Blender a converte para o espaço de trabalho antes que um único raio seja traçado; deixe-a sem conversão e o render fica matematicamente errado.', 'Dados que não são cor — um mapa de normais, um mapa de rugosidade, uma máscara — são marcados como não-cor, para que nenhuma transformada os toque: gerenciar cor significa saber o que não é cor.', 'O render é mantido em ponto flutuante, linear à cena, e o arquivo intermediário que o manual recomenda é o OpenEXR: ele armazena a cena, sem que nada seja renderizado fora.', 'Salve um PNG para a web, e a vista é aplicada na saída.', 'Guarde o EXR, e a cena sobrevive — pronta para ser composta, corrigida ou renderizada para telas ainda não inventadas.', 'O arquivo sobrevive à tela.'], ['Por anos, a vista padrão do Blender foi uma conversão simples — e dava para perceber.', 'Um render linear à cena contém mais brilho do que qualquer monitor, e a conversão simples o cortava reto: céus brilhantes viravam branco, lâmpadas estouravam em manchas.', 'Em 2017, um colaborador chamado Troy Sobotka deu ao Blender uma transformada de vista diferente: Filmic.', 'O Filmic trata a cena como o filme trata a luz: os brilhos caem suavemente em vez de serem amputados, o contraste se mantém nos tons médios e as cores brilhantes dessaturam como as câmeras as veem fazer.', 'Ele se tornou a vista padrão, e os renders do Blender pareciam fotografias.', 'O renderizador não tinha mudado.', 'A vista, sim.', 'O render não é a imagem.', 'A imagem é o render, renderizado — através de uma transformada que alguém escolheu de propósito.'], ['O Filmic manteve um defeito famoso: empurre uma cor com força suficiente — um letreiro de néon — e, a caminho do branco, ela vagava por matizes que nunca estiveram na cena.', 'Em 2023, o Blender 4 o substituiu pelo AgX, o sucessor de Sobotka: cerca de dezesseis stops e meio de faixa, e cores superexpostas se dirigindo ao branco como o filme e as câmeras se comportam.', 'O Filmic permanece, marcado como obsoleto, para que arquivos antigos continuem combinando consigo mesmos.', 'Uma vista neutra do Khronos Group atende ao trabalho de produto: um material renderizado combina com a cor sRGB que lhe foi fornecida.', 'A configuração pode ser trocada pela própria de um estúdio — a maquinaria do final deste apêndice.', 'Toda essa maquinaria de vistas existe porque o render contém mais do que uma tela SDR pode mostrar.', 'A seguir: O que é HDR no Blender?']]

PT_PT = [['O Blender é gratuito, de código aberto e — isto surpreende — faz a gestão de cor com a maquinaria da própria indústria do cinema.', 'A sua gestão de cor assenta no OpenColorIO: a biblioteca que encerra este apêndice vem incluída nele.', 'As imagens entram através de espaços de cor nomeados.', 'A renderização e a composição têm lugar num espaço linear à cena.', 'Aquilo que se vê no monitor é uma vista — uma renderização da cena, não a própria cena.', 'O espaço de trabalho do Blender é o Rec. 709 linear: as primárias da televisão com a curva de codificação removida, para que a luz se comporte como a luz no mundo.', 'Dobre-se os fotões, e os valores dobram.', 'É a arquitectura com que este apêndice abriu, num portátil — não um plug-in, mas a forma como o programa trata cada render.'], ['A disciplina quotidiana é a disciplina de estúdio.', 'Uma textura de cor chega codificada para visualização, em sRGB, e o Blender converte-a para o espaço de trabalho antes de ser traçado um único raio; deixe-se sem conversão e o render fica matematicamente errado.', 'Os dados que não são cor — um mapa de normais, um mapa de rugosidade, uma máscara — são assinalados como não-cor, para que nenhuma transformada lhes toque: gerir a cor significa saber o que não é cor.', 'O render é mantido em vírgula flutuante, linear à cena, e o ficheiro intermédio que o manual recomenda é o OpenEXR: guarda a cena, sem que nada seja renderizado fora.', 'Guarde-se um PNG para a web, e a vista é aplicada à saída.', 'Guarde-se o EXR, e a cena sobrevive — pronta a ser composta, corrigida ou renderizada para ecrãs ainda não inventados.', 'O ficheiro sobrevive ao ecrã.'], ['Durante anos, a vista padrão do Blender foi uma conversão simples — e notava-se.', 'Um render linear à cena contém mais brilho do que qualquer monitor, e a conversão simples cortava-o a direito: céus brilhantes tornavam-se brancos, lâmpadas rebentavam em manchas.', 'Em 2017, um colaborador chamado Troy Sobotka deu ao Blender uma transformada de vista diferente: Filmic.', 'O Filmic trata a cena como a película trata a luz: os brilhos caem suavemente em vez de serem amputados, o contraste mantém-se nos tons médios e as cores brilhantes dessaturam como as câmaras as vêem fazer.', 'Tornou-se a vista predefinida, e os renders do Blender pareciam fotografias.', 'O renderizador não tinha mudado.', 'A vista, sim.', 'O render não é a imagem.', 'A imagem é o render, renderizado — através de uma transformada que alguém escolheu de propósito.'], ['O Filmic manteve um defeito famoso: empurre-se uma cor com força suficiente — um néon — e, a caminho do branco, ela vagueava por tonalidades que nunca estiveram na cena.', 'Em 2023, o Blender 4 substituiu-o pelo AgX, o sucessor de Sobotka: cerca de dezasseis stops e meio de gama, e cores sobre-expostas a dirigirem-se para o branco como a película e as câmaras se comportam.', 'O Filmic permanece, assinalado como obsoleto, para que os ficheiros antigos continuem a corresponder a si mesmos.', 'Uma vista neutra do Khronos Group serve o trabalho de produto: um material renderizado corresponde à cor sRGB que lhe foi fornecida.', 'A configuração pode ser trocada pela própria de um estúdio — a maquinaria do final deste apêndice.', 'Toda esta maquinaria de vistas existe porque o render contém mais do que um ecrã SDR consegue mostrar.', 'Segue-se: O que é o HDR no Blender?']]

ZH = [['Blender 免费、开源，而且——这一点让人意外——它由电影工业自己的机制管理颜色。', '它的颜色管理建立在 OpenColorIO 之上：本附录最后要讲的那座图书馆就装在它里面。', '图像通过命名的颜色空间进入。', '渲染与合成发生在一个场景线性的空间中。', '你在显示器上看到的是一种视图——是场景的一次渲染，而不是场景本身。', 'Blender 的工作空间是线性 Rec.709：电视的基色去掉了编码曲线，于是光的表现就像世界中的光一样。', '光子翻倍，数值也翻倍。', '这正是本附录开篇的那套架构，在一台笔记本电脑上——不是插件，而是这个程序处理每一次渲染的方式。'], ['日常的纪律就是工作室的纪律。', '一张颜色纹理以显示编码到达，采用 sRGB，而 Blender 在追踪任何一条光线之前就把它转换到工作空间；若不转换，渲染在数学上就是错的。', '不是颜色的数据——法线贴图、粗糙度贴图、遮罩——被标记为非颜色，于是没有任何变换会触碰它：管理颜色也意味着知道什么不是颜色。', '渲染以浮点数保持场景线性，而手册推荐的中间文件是 OpenEXR：它存储场景，不把任何东西渲染掉。', '为网络保存一张 PNG，视图就在输出时被应用。', '保留 EXR，场景就能存活——准备好被合成、调色，或为尚未发明的屏幕渲染。', '文件比显示设备活得更久。'], ['多年来，Blender 的标准视图只是一次朴素的转换——而且看得出来。', '场景线性的渲染包含比任何显示器都多的亮度，而朴素转换把它平平地剪掉：明亮的天空变白，灯泡爆成一团。', '2017 年，一位名叫 Troy Sobotka 的贡献者给了 Blender 一种不同的视图变换：Filmic。', 'Filmic 像胶片对待光那样对待场景：高光温和地滚落而不是被截断，对比度在中间调保持，鲜亮的颜色像相机所见那样去饱和。', '它成了默认视图，Blender 的渲染看起来像照片一样。', '渲染器并没有改变。', '改变的是视图。', '渲染不是画面。', '画面是被渲染的渲染——通过某个人有意选择的变换。'], ['Filmic 保留了一个著名的缺陷：把一种颜色推得足够狠——比如霓虹灯招牌——它在通往白色的路上会游走过场景中从未有过的色调。', '2023 年，Blender 4 用 AgX 取代了它，那是 Sobotka 的继任者：约十六档半的范围，过曝的颜色像胶片和真实相机那样朝白色而去。', 'Filmic 仍然保留，被标记为已弃用，这样旧文件仍能与自己相符。', 'Khronos Group 的一种中性视图服务于产品工作：渲染出的材质与喂给它的 sRGB 颜色相符。', '配置可以换成工作室自己的配置——那是本附录终章的机制。', '所有这些视图机制之所以存在，是因为渲染所包含的比一块 SDR 屏幕所能显示的更多。', '接下来：Blender 中的 HDR 是什么？']]

PA = [['Blender ਮੁਫ਼ਤ ਹੈ, ਓਪਨ ਸੋਰਸ ਹੈ, ਅਤੇ — ਇਹ ਲੋਕਾਂ ਨੂੰ ਹੈਰਾਨ ਕਰਦਾ ਹੈ — ਫ਼ਿਲਮ ਉਦਯੋਗ ਦੀ ਆਪਣੀ ਮਸ਼ੀਨਰੀ ਨਾਲ ਰੰਗ-ਪ੍ਰਬੰਧਿਤ ਹੈ।', "ਇਸ ਦਾ ਰੰਗ ਪ੍ਰਬੰਧਨ OpenColorIO 'ਤੇ ਬਣਿਆ ਹੈ: ਜਿਸ ਲਾਇਬ੍ਰੇਰੀ ਨਾਲ ਇਹ ਅੰਤਿਕਾ ਖਤਮ ਹੁੰਦੀ ਹੈ, ਉਹ ਇਸ ਦੇ ਅੰਦਰ ਹੀ ਆਉਂਦੀ ਹੈ।", 'ਤਸਵੀਰਾਂ ਨਾਮ ਵਾਲੇ ਰੰਗ ਸਪੇਸਾਂ ਰਾਹੀਂ ਦਾਖਲ ਹੁੰਦੀਆਂ ਹਨ।', 'ਰੈਂਡਰਿੰਗ ਅਤੇ ਕੰਪੋਜ਼ਿਟਿੰਗ ਇੱਕ ਸੀਨ-ਲੀਨੀਅਰ ਸਪੇਸ ਵਿੱਚ ਹੁੰਦੀ ਹੈ।', "ਜੋ ਤੁਸੀਂ ਮਾਨੀਟਰ 'ਤੇ ਦੇਖਦੇ ਹੋ ਉਹ ਇੱਕ ਵਿਊ ਹੈ — ਸੀਨ ਦੀ ਇੱਕ ਰੈਂਡਰਿੰਗ, ਸੀਨ ਖੁਦ ਨਹੀਂ।", 'Blender ਦੀ ਵਰਕਿੰਗ ਸਪੇਸ ਲੀਨੀਅਰ Rec.709 ਹੈ: ਟੈਲੀਵਿਜ਼ਨ ਦੀਆਂ ਪ੍ਰਾਇਮਰੀਆਂ, ਏਨਕੋਡਿੰਗ ਕਰਵ ਹਟਾ ਕੇ, ਤਾਂ ਜੋ ਰੌਸ਼ਨੀ ਦੁਨੀਆ ਦੀ ਰੌਸ਼ਨੀ ਵਾਂਗ ਵਿਵਹਾਰ ਕਰੇ।', 'ਫੋਟੋਨ ਦੁੱਗਣੇ ਕਰੋ, ਅਤੇ ਮੁੱਲ ਦੁੱਗਣੇ ਹੋ ਜਾਂਦੇ ਹਨ।', "ਇਹ ਉਹੀ ਢਾਂਚਾ ਹੈ ਜਿਸ ਨਾਲ ਇਹ ਅੰਤਿਕਾ ਖੁੱਲ੍ਹੀ ਸੀ, ਇੱਕ ਲੈਪਟਾਪ 'ਤੇ — ਕੋਈ ਪਲੱਗ-ਇਨ ਨਹੀਂ, ਸਗੋਂ ਇਹ ਕਿ ਪ੍ਰੋਗਰਾਮ ਹਰ ਰੈਂਡਰ ਨੂੰ ਕਿਵੇਂ ਸੰਭਾਲਦਾ ਹੈ।"], ['ਰੋਜ਼ਾਨਾ ਅਨੁਸ਼ਾਸਨ ਹੀ ਸਟੂਡੀਓ ਅਨੁਸ਼ਾਸਨ ਹੈ।', "ਇੱਕ ਰੰਗ ਟੈਕਸਚਰ ਡਿਸਪਲੇ ਲਈ ਏਨਕੋਡ ਹੋ ਕੇ ਆਉਂਦਾ ਹੈ, sRGB ਵਿੱਚ, ਅਤੇ Blender ਕਿਸੇ ਕਿਰਨ ਦੇ ਟ੍ਰੇਸ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਇਸ ਨੂੰ ਵਰਕਿੰਗ ਸਪੇਸ ਵਿੱਚ ਬਦਲ ਦਿੰਦਾ ਹੈ; ਇਸ ਨੂੰ ਬਿਨਾਂ ਬਦਲੇ ਛੱਡ ਦਿਓ ਅਤੇ ਰੈਂਡਰ ਗਣਿਤਿਕ ਤੌਰ 'ਤੇ ਗਲਤ ਹੁੰਦਾ ਹੈ।", 'ਉਹ ਡੇਟਾ ਜੋ ਰੰਗ ਨਹੀਂ ਹੈ — ਇੱਕ ਨਾਰਮਲ ਮੈਪ, ਇੱਕ ਰਫ਼ਨੈੱਸ ਮੈਪ, ਇੱਕ ਮਾਸਕ — ਨਾਨ-ਕਲਰ ਵਜੋਂ ਚਿੰਨ੍ਹਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਜੋ ਕੋਈ ਟ੍ਰਾਂਸਫਾਰਮ ਇਸ ਨੂੰ ਨਾ ਛੂਹੇ: ਰੰਗ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਨਾ ਮਤਲਬ ਇਹ ਜਾਣਨਾ ਕਿ ਕੀ ਰੰਗ ਨਹੀਂ ਹੈ।', 'ਰੈਂਡਰ ਫਲੋਟਿੰਗ ਪੁਆਇੰਟ ਵਿੱਚ, ਸੀਨ-ਲੀਨੀਅਰ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਮੈਨੂਅਲ ਜਿਸ ਵਿਚਕਾਰਲੀ ਫਾਈਲ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰਦਾ ਹੈ ਉਹ OpenEXR ਹੈ: ਇਹ ਸੀਨ ਨੂੰ ਸਟੋਰ ਕਰਦੀ ਹੈ, ਕੁਝ ਵੀ ਰੈਂਡਰ ਕਰਕੇ ਗੁਆਏ ਬਿਨਾਂ।', 'ਵੈੱਬ ਲਈ ਇੱਕ PNG ਸੇਵ ਕਰੋ, ਅਤੇ ਵਿਊ ਬਾਹਰ ਜਾਂਦੇ ਸਮੇਂ ਲਾਗੂ ਹੋ ਜਾਂਦਾ ਹੈ।', 'EXR ਰੱਖੋ, ਅਤੇ ਸੀਨ ਬਚਿਆ ਰਹਿੰਦਾ ਹੈ — ਕੰਪੋਜ਼ਿਟ, ਗ੍ਰੇਡ, ਜਾਂ ਅਜੇ ਨਾ ਖੋਜੀਆਂ ਸਕ੍ਰੀਨਾਂ ਲਈ ਰੈਂਡਰ ਹੋਣ ਲਈ ਤਿਆਰ।', 'ਫਾਈਲ ਡਿਸਪਲੇ ਤੋਂ ਵੱਧ ਜੀਉਂਦੀ ਹੈ।'], ['ਸਾਲਾਂ ਤੱਕ, Blender ਦਾ ਮਿਆਰੀ ਵਿਊ ਇੱਕ ਸਾਦਾ ਬਦਲਾਅ ਸੀ — ਅਤੇ ਇਹ ਦਿਖਦਾ ਸੀ।', 'ਇੱਕ ਸੀਨ-ਲੀਨੀਅਰ ਰੈਂਡਰ ਕਿਸੇ ਵੀ ਮਾਨੀਟਰ ਨਾਲੋਂ ਵੱਧ ਚਮਕ ਰੱਖਦਾ ਹੈ, ਅਤੇ ਸਾਦੇ ਬਦਲਾਅ ਨੇ ਇਸ ਨੂੰ ਸਪਾਟ ਕੱਟ ਦਿੱਤਾ: ਚਮਕਦਾਰ ਅਸਮਾਨ ਚਿੱਟੇ ਹੋ ਗਏ, ਲੈਂਪ ਧੱਬਿਆਂ ਵਿੱਚ ਫਟ ਗਏ।', '2017 ਵਿੱਚ, Troy Sobotka ਨਾਮ ਦੇ ਇੱਕ ਯੋਗਦਾਨੀ ਨੇ Blender ਨੂੰ ਇੱਕ ਵੱਖਰਾ ਵਿਊ ਟ੍ਰਾਂਸਫਾਰਮ ਦਿੱਤਾ: Filmic।', 'Filmic ਸੀਨ ਨਾਲ ਉਵੇਂ ਵਿਵਹਾਰ ਕਰਦਾ ਹੈ ਜਿਵੇਂ ਫ਼ਿਲਮ ਰੌਸ਼ਨੀ ਨਾਲ ਕਰਦੀ ਹੈ: ਹਾਈਲਾਈਟਸ ਕੱਟੇ ਜਾਣ ਦੀ ਬਜਾਏ ਨਰਮੀ ਨਾਲ ਢਲਦੀਆਂ ਹਨ, ਕੰਟ੍ਰਾਸਟ ਵਿਚਕਾਰਲੇ ਟੋਨਾਂ ਵਿੱਚ ਬਣਿਆ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਚਮਕਦਾਰ ਰੰਗ ਉਵੇਂ ਡੀਸੈਚੁਰੇਟ ਹੁੰਦੇ ਹਨ ਜਿਵੇਂ ਕੈਮਰੇ ਉਹਨਾਂ ਨੂੰ ਹੁੰਦੇ ਦੇਖਦੇ ਹਨ।', 'ਇਹ ਡਿਫਾਲਟ ਵਿਊ ਬਣ ਗਿਆ, ਅਤੇ Blender ਦੇ ਰੈਂਡਰ ਤਸਵੀਰਾਂ ਵਰਗੇ ਲੱਗਣ ਲੱਗੇ।', 'ਰੈਂਡਰਰ ਨਹੀਂ ਬਦਲਿਆ ਸੀ।', 'ਵਿਊ ਬਦਲਿਆ ਸੀ।', 'ਰੈਂਡਰ ਤਸਵੀਰ ਨਹੀਂ ਹੈ।', 'ਤਸਵੀਰ ਰੈਂਡਰ ਹੈ, ਰੈਂਡਰ ਕੀਤਾ ਹੋਇਆ — ਇੱਕ ਟ੍ਰਾਂਸਫਾਰਮ ਰਾਹੀਂ ਜੋ ਕਿਸੇ ਨੇ ਜਾਣ-ਬੁੱਝ ਕੇ ਚੁਣਿਆ ਸੀ।'], ['Filmic ਨੇ ਇੱਕ ਮਸ਼ਹੂਰ ਖਾਮੀ ਰੱਖੀ: ਇੱਕ ਰੰਗ ਨੂੰ ਕਾਫ਼ੀ ਜ਼ੋਰ ਨਾਲ ਧੱਕੋ — ਇੱਕ ਨਿਓਨ ਸਾਈਨ — ਅਤੇ ਚਿੱਟੇ ਵੱਲ ਜਾਂਦੇ ਸਮੇਂ ਇਹ ਉਹਨਾਂ ਰੰਗਤਾਂ ਵਿੱਚ ਭਟਕਦਾ ਸੀ ਜੋ ਸੀਨ ਵਿੱਚ ਕਦੇ ਸਨ ਹੀ ਨਹੀਂ।', '2023 ਵਿੱਚ, Blender 4 ਨੇ ਇਸ ਨੂੰ AgX ਨਾਲ ਬਦਲ ਦਿੱਤਾ, Sobotka ਦਾ ਉੱਤਰਾਧਿਕਾਰੀ: ਲਗਭਗ ਸਾਢੇ ਸੋਲਾਂ ਸਟਾਪ ਦੀ ਰੇਂਜ, ਅਤੇ ਓਵਰਐਕਸਪੋਜ਼ਡ ਰੰਗ ਚਿੱਟੇ ਵੱਲ ਜਾਂਦੇ ਹੋਏ ਜਿਵੇਂ ਫ਼ਿਲਮ ਅਤੇ ਕੈਮਰੇ ਵਿਵਹਾਰ ਕਰਦੇ ਹਨ।', 'Filmic ਬਣਿਆ ਰਹਿੰਦਾ ਹੈ, ਡਿਪ੍ਰੀਕੇਟਿਡ ਵਜੋਂ ਚਿੰਨ੍ਹਿਤ, ਤਾਂ ਜੋ ਪੁਰਾਣੀਆਂ ਫਾਈਲਾਂ ਆਪਣੇ ਆਪ ਨਾਲ ਮੇਲ ਖਾਂਦੀਆਂ ਰਹਿਣ।', 'Khronos Group ਦਾ ਇੱਕ ਨਿਰਪੱਖ ਵਿਊ ਉਤਪਾਦ ਕੰਮ ਦੀ ਸੇਵਾ ਕਰਦਾ ਹੈ: ਇੱਕ ਰੈਂਡਰ ਕੀਤੀ ਸਮੱਗਰੀ ਉਸ sRGB ਰੰਗ ਨਾਲ ਮੇਲ ਖਾਂਦੀ ਹੈ ਜੋ ਇਸ ਨੂੰ ਦਿੱਤਾ ਗਿਆ ਸੀ।', 'ਕੌਂਫਿਗਰੇਸ਼ਨ ਨੂੰ ਇੱਕ ਸਟੂਡੀਓ ਦੀ ਆਪਣੀ ਨਾਲ ਬਦਲਿਆ ਜਾ ਸਕਦਾ ਹੈ — ਇਸ ਅੰਤਿਕਾ ਦੇ ਅੰਤਿਮ ਭਾਗ ਦੀ ਮਸ਼ੀਨਰੀ।', 'ਇਹ ਸਾਰੀ ਵਿਊ ਮਸ਼ੀਨਰੀ ਇਸ ਲਈ ਮੌਜੂਦ ਹੈ ਕਿਉਂਕਿ ਰੈਂਡਰ ਉਸ ਤੋਂ ਵੱਧ ਰੱਖਦਾ ਹੈ ਜੋ ਇੱਕ SDR ਸਕ੍ਰੀਨ ਦਿਖਾ ਸਕਦੀ ਹੈ।', 'ਅੱਗੇ: Blender ਵਿੱਚ HDR ਕੀ ਹੈ?']]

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
        with open(os.path.join(SUBS, f"blender-sdr.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "blender-sdr.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Pipeline Hiding in the Free Tool', 2: 'Textures In, Renders Out', 3: 'Filmic: Teaching the View Manners', 4: 'AgX, the Current View'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is SDR in Blender? ({NAMES[lang]})",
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
