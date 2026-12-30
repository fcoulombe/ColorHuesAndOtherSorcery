"""Subtitles for the Reflection episode — What is Reflection?

Created Dec 20, 2026, with the episode (Ep36 of the 101-episode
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

Outputs: subtitles/gamut-coverage.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/gamut-coverage.en.studio.srt (English, pre-shifted by the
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




FR = [["Une boîte d'écran dit : 100 % DCI-P3.", 'Ça sonne comme une mesure — un score parfait.', 'Mais 100 % de quoi, mesuré comment, et comparé à quelle forme ?', "La couverture de gamut est la dernière mesure de cette section, et celle qu'on cite souvent avec le moins de justificatifs.", "Un gamut est l'ensemble des couleurs qu'un appareil peut produire — sur le diagramme de chromaticité, le triangle de ses primaires rouge, verte et bleue.", "La couverture demande quelle part d'une forme de référence ce triangle englobe.", "La référence peut être le triangle d'un autre standard.", "Elle peut être l'ensemble des couleurs qui apparaissent sur les surfaces réelles.", "La réponse est un pourcentage — mais il change selon le diagramme sur lequel on le dessine, selon qu'on compte une surface ou un volume, et selon une confusion entre couvrir une forme et la chevaucher.", "Le nombre sur la boîte n'est pas un mensonge.", "C'est un résumé dont on a retiré les conditions — et cette section les remet."], ["La forme honnête n'est pas un autre triangle.", "En 1980, Michael Pointer a mesuré les surfaces — des milliers d'échantillons de peinture, de tissu, de peau et de feuillage — et a tracé la frontière de tout ce qui est apparu.", "Le résultat, le gamut de Pointer, n'est pas un triangle.", "C'est une tache irrégulière, large dans les cyans et les verts, pincée dans les rouges, parce que le monde n'est pas obligé d'être triangulaire.", "Contre cette forme, les triangles marquent — dans le diagramme xy CIE 1931, d'après l'étude de TFTCentral : sRGB couvre 69,4 % du gamut de Pointer.", 'DCI-P3 couvre 86,9 %.', 'Et Rec.', '2020, le triangle le plus large, couvre 99,9 — presque toutes les couleurs de surface.', "Relisez-les avec la référence nommée : près d'un tiers des couleurs du monde se trouve hors de sRGB, pas parce qu'elles sont exotiques, mais parce que le triangle est petit.", "C'est à ça que sert la couverture.", 'Maintenant, les trois façons dont il peut tromper.'], ['Premièrement : le diagramme ment par omission.', 'Le diagramme xy montre la chromaticité seulement — la couleur avec la luminosité retirée.', 'Un gamut est un solide en trois dimensions qui grandit et rétrécit avec la clarté : des écrans avec des triangles identiques peuvent enfermer des volumes différents.', 'Comptez le volume, pas la surface, et les nombres changent.', "Deuxièmement : le diagramme n'est pas neutre.", "Le diagramme xy étire les verts et écrase les bleus, alors les surfaces pèsent les couleurs inégalement ; redessinés dans le diagramme u'v', régulier, les pourcentages bougent — DCI-P3 sur Pointer se lit 86,9 % en xy, et 85,5 en u'v'.", 'Même écran, même référence, des nombres honnêtes, qui diffèrent par la projection de la carte.', "Troisièmement — celui sur la boîte — la couverture n'est pas le chevauchement.", "Un triangle peut couvrir 90 % d'un gamut de référence tout en débordant, dépensant des couleurs que personne n'a demandées ; et une couverture de 100 % ne dit rien sur le territoire au-delà du bord de la référence.", 'La couverture compte ce qui est dedans.', 'Elle est silencieuse sur ce qui est dehors.'], ['Lisez « 100 % DCI-P3 » comme une affirmation dont les justificatifs manquent pour la plupart.', 'Cent pour cent de la surface du triangle P3, dans le diagramme xy, par le test du fabricant — un triangle, pas les couleurs du monde ; contre les surfaces de Pointer, ce score est 86,9.', 'Rien de tout cela ne rend la couverture inutile.', 'Ça la rend conditionnelle, comme chaque mesure : un delta E sous une lumière, un PSNR sur une image, une correspondance pour un observateur.', 'Le nombre honnête voyage avec sa référence, son diagramme et sa méthode ; sans eux, le pourcentage est un résumé non vérifié.', 'Cette série laisse la mesure avec une habitude : demander ce qui a été mesuré, dans quel espace, sous la lumière de qui, pour les yeux de qui.', 'La couleur est compliquée.', 'Mesurée avec soin, lue avec méfiance, elle est au moins honnêtement compliquée.']]

ES = [['La caja de una pantalla dice: 100% DCI-P3.', 'Suena como una medición — una puntuación perfecta.', 'Pero ¿100% de qué, medido cómo, y comparado contra qué forma?', 'La cobertura de gama es la última medición de esta sección, y la que a menudo se cita con menos documentación.', 'Una gama es el conjunto de colores que un dispositivo puede producir — en el diagrama de cromaticidad, el triángulo de sus primarios rojo, verde y azul.', 'La cobertura pregunta cuánto de alguna forma de referencia abarca ese triángulo.', 'La referencia podría ser el triángulo de otro estándar.', 'Podría ser el conjunto de colores que aparecen en superficies reales.', 'La respuesta es un porcentaje — pero cambia con el diagrama en el que lo dibujes, con si cuentas área o volumen, y con una confusión entre cubrir una forma y solaparla.', 'El número de la caja no es una mentira.', 'Es un resumen con las condiciones retiradas — y esta sección las vuelve a poner.'], ['La forma honesta no es otro triángulo.', 'En 1980, Michael Pointer midió superficies — miles de muestras de pintura, tela, piel y follaje — y trazó el límite de todo lo aparecido.', 'El resultado, la gama de Pointer, no es un triángulo.', 'Es una mancha irregular, ancha en los cianes y verdes, pinzada en los rojos, porque el mundo no está obligado a ser triangular.', 'Contra esa forma, los triángulos puntúan — en el diagrama xy CIE 1931, según el estudio de TFTCentral: sRGB cubre el 69,4% de la gama de Pointer.', 'DCI-P3 cubre el 86,9%.', 'Y Rec.', '2020, el triángulo más amplio, cubre 99,9 — casi todos los colores de superficie.', 'Léelos con la referencia nombrada: casi un tercio de los colores del mundo se sienta fuera de sRGB, no porque sean exóticos, sino porque el triángulo es pequeño.', 'Para eso sirve la cobertura.', 'Ahora, las tres maneras en que puede engañar.'], ['Primero: el diagrama miente por omisión.', 'El gráfico xy muestra solo cromaticidad — color con el brillo retirado.', 'Una gama es un sólido tridimensional que crece y se encoge con la luminosidad: pantallas con triángulos idénticos pueden encerrar volúmenes diferentes.', 'Cuenta volumen, no área, y los números cambian.', 'Segundo: el diagrama no es neutral.', "El gráfico xy estira los verdes y aplasta los azules, así que las áreas ponderan los colores desigualmente; redibujados en el diagrama u'v', uniforme, los porcentajes se mueven — DCI-P3 sobre Pointer se lee 86,9% en xy, y 85,5 en u'v'.", 'La misma pantalla, la misma referencia, números honestos, que difieren por la proyección del mapa.', 'Tercero — el de la caja — la cobertura no es solapamiento.', 'Un triángulo puede cubrir el 90% de una gama de referencia mientras sobresale, gastando colores que nadie pidió; y una cobertura del 100% no dice nada sobre el territorio más allá del borde de la referencia.', 'La cobertura cuenta lo que está dentro.', 'Es silenciosa sobre lo que está fuera.'], ['Lee «100% DCI-P3» como una afirmación cuya documentación falta en su mayor parte.', 'Cien por ciento del área del triángulo P3, en el diagrama xy, por la prueba del fabricante — un triángulo, no los colores del mundo; contra las superficies de Pointer, esa puntuación es 86,9.', 'Nada de esto hace inútil la cobertura.', 'La hace condicional, como cada medición: un delta E bajo una luz, un PSNR en una imagen, una coincidencia para un observador.', 'El número honesto viaja con su referencia, su diagrama y su método; sin ellos, el porcentaje es un resumen no comprobado.', 'Esta serie deja la medición con un hábito: preguntar qué se midió, en qué espacio, bajo la luz de quién, para los ojos de quién.', 'El color es complicado.', 'Medido con cuidado, leído con sospecha, es al menos honestamente complicado.']]

IT = [['La scatola di uno schermo dice: 100% DCI-P3.', 'Sembra una misurazione — un punteggio perfetto.', 'Ma 100% di cosa, misurato come, e confrontato con quale forma?', "La copertura di gamut è l'ultima misurazione di questa sezione, e quella citata spesso con meno carte.", "Un gamut è l'insieme dei colori che un dispositivo può produrre — sul diagramma di cromaticità, il triangolo dei suoi primari rosso, verde e blu.", 'La copertura chiede quanto di una qualche forma di riferimento quel triangolo racchiude.', 'Il riferimento potrebbe essere il triangolo di un altro standard.', "Potrebbe essere l'insieme dei colori che appaiono sulle superfici reali.", "La risposta è una percentuale — ma cambia con il diagramma su cui la disegni, con il contare l'area o il volume, e con una confusione tra coprire una forma e sovrapporla.", 'Il numero sulla scatola non è una bugia.', 'È un riassunto con le condizioni tolte — e questa sezione le rimette.'], ['La forma onesta non è un altro triangolo.', 'Nel 1980, Michael Pointer misurò le superfici — migliaia di campioni di vernice, tessuto, pelle e fogliame — e tracciò il confine di tutto ciò che è apparso.', 'Il risultato, il gamut di Pointer, non è un triangolo.', 'È una macchia irregolare, larga nei ciani e nei verdi, pizzicata nei rossi, perché il mondo non è obbligato a essere triangolare.', 'Contro quella forma, i triangoli segnano — nel diagramma xy CIE 1931, secondo lo studio di TFTCentral: sRGB copre il 69,4% del gamut di Pointer.', "DCI-P3 copre l'86,9%.", 'E Rec.', '2020, il triangolo più largo, copre 99,9 — quasi ogni colore di superficie.', 'Rileggili con il riferimento nominato: quasi un terzo dei colori del mondo sta fuori da sRGB, non perché siano esotici, ma perché il triangolo è piccolo.', 'È a questo che serve la copertura.', 'Ora, i tre modi in cui può ingannare.'], ['Primo: il diagramma mente per omissione.', 'Il grafico xy mostra solo la cromaticità — il colore con la luminosità tolta.', 'Un gamut è un solido tridimensionale che cresce e si restringe con la luminosità: schermi con triangoli identici possono racchiudere volumi diversi.', "Conta il volume, non l'area, e i numeri cambiano.", 'Secondo: il diagramma non è neutrale.', "Il grafico xy allunga i verdi e schiaccia i blu, così le aree pesano i colori in modo irregolare; ridisegnati nel diagramma u'v', uniforme, le percentuali si muovono — DCI-P3 su Pointer si legge 86,9% in xy, e 85,5 in u'v'.", 'Stesso schermo, stesso riferimento, numeri onesti, che differiscono per la proiezione della mappa.', 'Terzo — quello sulla scatola — la copertura non è sovrapposizione.', 'Un triangolo può coprire il 90% di un gamut di riferimento mentre sporge, spendendo colori che nessuno ha chiesto; e una copertura al 100% non dice nulla sul territorio oltre il bordo del riferimento.', 'La copertura conta ciò che è dentro.', 'È silenziosa su ciò che è fuori.'], ["Leggi «100% DCI-P3» come un'affermazione le cui carte mancano per lo più.", "Cento per cento dell'area del triangolo P3, nel diagramma xy, dal test del produttore — un triangolo, non i colori del mondo; contro le superfici di Pointer, quel punteggio è 86,9.", 'Niente di tutto ciò rende inutile la copertura.', "La rende condizionale, come ogni misurazione: un delta E sotto una luce, un PSNR su un'immagine, una corrispondenza per un osservatore.", 'Il numero onesto viaggia con il suo riferimento, il suo diagramma e il suo metodo; senza di essi, la percentuale è un riassunto non controllato.', "Questa serie lascia la misurazione con un'abitudine: chiedere cosa è stato misurato, in quale spazio, sotto la luce di chi, per gli occhi di chi.", 'Il colore è complicato.', 'Misurato con cura, letto con sospetto, è almeno onestamente complicato.']]

PT_BR = [['A caixa de um monitor diz: 100% DCI-P3.', 'Parece uma medição — uma pontuação perfeita.', 'Mas 100% de quê, medido como, e comparado a qual forma?', 'A cobertura de gama é a última medição desta seção, e a frequentemente citada com menos documentação.', 'Uma gama é o conjunto de cores que um dispositivo pode produzir — no diagrama de cromaticidade, o triângulo de seus primários vermelho, verde e azul.', 'A cobertura pergunta quanto de alguma forma de referência esse triângulo engloba.', 'A referência pode ser o triângulo de outro padrão.', 'Pode ser o conjunto de cores que ocorrem em superfícies reais.', 'A resposta é uma porcentagem — mas ela muda com o diagrama em que você a desenha, com contar área ou volume, e com uma confusão entre cobrir uma forma e sobrepor-se a ela.', 'O número na caixa não é uma mentira.', 'É um resumo com as condições removidas — e esta seção as coloca de volta.'], ['A forma honesta não é outro triângulo.', 'Em 1980, Michael Pointer mediu superfícies — milhares de amostras de tinta, tecido, pele e folhagem — e traçou a fronteira de tudo o que apareceu.', 'O resultado, a gama de Pointer, não é um triângulo.', 'É uma mancha irregular, larga nos cianos e verdes, apertada nos vermelhos, porque o mundo não é obrigado a ser triangular.', 'Contra essa forma, os triângulos pontuam — no diagrama xy CIE 1931, segundo o estudo da TFTCentral: o sRGB cobre 69,4% da gama de Pointer.', 'O DCI-P3 cobre 86,9%.', 'E Rec.', '2020, o triângulo mais largo, cobre 99,9 — quase todas as cores de superfície.', 'Leia-os com a referência nomeada: quase um terço das cores do mundo fica fora do sRGB, não porque são exóticas, mas porque o triângulo é pequeno.', 'É para isso que serve a cobertura.', 'Agora, as três maneiras como ele pode enganar.'], ['Primeiro: o diagrama mente por omissão.', 'O gráfico xy mostra apenas cromaticidade — cor com o brilho removido.', 'Uma gama é um sólido tridimensional que cresce e encolhe com a luminosidade: monitores com triângulos idênticos podem encerrar volumes diferentes.', 'Conte volume, não área, e os números mudam.', 'Segundo: o diagrama não é neutro.', "O gráfico xy estica os verdes e esmaga os azuis, então as áreas pesam as cores de forma desigual; redesenhados no diagrama u'v', uniforme, as porcentagens se movem — o DCI-P3 sobre Pointer lê 86,9% em xy, e 85,5 em u'v'.", 'O mesmo monitor, a mesma referência, números honestos, diferindo pela projeção do mapa.', 'Terceiro — o da caixa — cobertura não é sobreposição.', 'Um triângulo pode cobrir 90% de uma gama de referência enquanto se projeta, gastando cores que ninguém pediu; e uma cobertura de 100% não diz nada sobre o território além da borda da referência.', 'A cobertura conta o que está dentro.', 'Ela é silenciosa sobre o que está fora.'], ['Leia “100% DCI-P3” como uma alegação cuja documentação falta em sua maior parte.', 'Cem por cento da área do triângulo P3, no diagrama xy, pelo teste do fabricante — um triângulo, não as cores do mundo; contra as superfícies de Pointer, essa pontuação é 86,9.', 'Nada disso torna a cobertura inútil.', 'Isso a torna condicional, como cada medição: um delta E sob uma luz, um PSNR sobre uma imagem, uma combinação para um observador.', 'O número honesto viaja com sua referência, seu diagrama e seu método; sem eles, a porcentagem é um resumo não verificado.', 'Esta série deixa a medição com um hábito: perguntar o que foi medido, em que espaço, sob a luz de quem, para os olhos de quem.', 'A cor é complicada.', 'Medida com cuidado, lida com desconfiança, ela é pelo menos honestamente complicada.']]

PT_PT = [['A caixa de um monitor diz: 100% DCI-P3.', 'Parece uma medição — uma pontuação perfeita.', 'Mas 100% de quê, medido como, e comparado a qual forma?', 'A cobertura de gama é a última medição desta secção, e a frequentemente citada com menos documentação.', 'Uma gama é o conjunto de cores que um dispositivo pode produzir — no diagrama de cromaticidade, o triângulo dos seus primários vermelho, verde e azul.', 'A cobertura pergunta quanto de alguma forma de referência esse triângulo engloba.', 'A referência pode ser o triângulo de outro padrão.', 'Pode ser o conjunto de cores que ocorrem em superfícies reais.', 'A resposta é uma percentagem — mas muda com o diagrama em que a desenha, com contar área ou volume, e com uma confusão entre cobrir uma forma e sobrepor-se a ela.', 'O número na caixa não é uma mentira.', 'É um resumo com as condições removidas — e esta secção coloca-as de volta.'], ['A forma honesta não é outro triângulo.', 'Em 1980, Michael Pointer mediu superfícies — milhares de amostras de tinta, tecido, pele e folhagem — e traçou a fronteira de tudo o que apareceu.', 'O resultado, a gama de Pointer, não é um triângulo.', 'É uma mancha irregular, larga nos cianos e verdes, apertada nos vermelhos, porque o mundo não é obrigado a ser triangular.', 'Contra essa forma, os triângulos pontuam — no diagrama xy CIE 1931, segundo o estudo da TFTCentral: o sRGB cobre 69,4% da gama de Pointer.', 'O DCI-P3 cobre 86,9%.', 'E Rec.', '2020, o triângulo mais largo, cobre 99,9 — quase todas as cores de superfície.', 'Leia-os com a referência nomeada: quase um terço das cores do mundo fica fora do sRGB, não porque são exóticas, mas porque o triângulo é pequeno.', 'É para isso que serve a cobertura.', 'Agora, as três maneiras como ele pode enganar.'], ['Primeiro: o diagrama mente por omissão.', 'O gráfico xy mostra apenas cromaticidade — cor com o brilho removido.', 'Uma gama é um sólido tridimensional que cresce e encolhe com a luminosidade: monitores com triângulos idênticos podem encerrar volumes diferentes.', 'Conte volume, não área, e os números mudam.', 'Segundo: o diagrama não é neutro.', "O gráfico xy estica os verdes e esmaga os azuis, então as áreas pesam as cores de forma desigual; redesenhados no diagrama u'v', uniforme, as percentagens movem-se — o DCI-P3 sobre Pointer lê 86,9% em xy, e 85,5 em u'v'.", 'O mesmo monitor, a mesma referência, números honestos, diferindo pela projeção do mapa.', 'Terceiro — o da caixa — cobertura não é sobreposição.', 'Um triângulo pode cobrir 90% de uma gama de referência enquanto se projeta, gastando cores que ninguém pediu; e uma cobertura de 100% não diz nada sobre o território além da borda da referência.', 'A cobertura conta o que está dentro.', 'Ela é silenciosa sobre o que está fora.'], ['Leia “100% DCI-P3” como uma alegação cuja documentação está em falta na maior parte.', 'Cem por cento da área do triângulo P3, no diagrama xy, pelo teste do fabricante — um triângulo, não as cores do mundo; contra as superfícies de Pointer, essa pontuação é 86,9.', 'Nada disto torna a cobertura inútil.', 'Isso torna-a condicional, como cada medição: um delta E sob uma luz, um PSNR sobre uma imagem, uma combinação para um observador.', 'O número honesto viaja com a sua referência, o seu diagrama e o seu método; sem eles, a percentagem é um resumo não verificado.', 'Esta série deixa a medição com um hábito: perguntar o que foi medido, em que espaço, sob a luz de quem, para os olhos de quem.', 'A cor é complicada.', 'Medida com cuidado, lida com desconfiança, ela é pelo menos honestamente complicada.']]

ZH = [['一个显示器包装盒上写着：100% DCI-P3。', '它听起来像一次测量——一个完美的分数。', '但是，100% 是什么的 100%，怎么测量的，又是与哪个形状相比？', '色域覆盖是本节的最后一个测量，也是常被引用、却附带最少文书的那一个。', '色域是一个设备能产生的颜色集合——在色度图上，就是它的红、绿、蓝三原色的三角形。', '覆盖问的是，这个三角形包含了某个参考形状的多少。', '参考可能是另一个标准的三角形。', '它可能是真实表面上出现的颜色集合。', '答案是一个百分比——但它会随你绘制它的图而变，随你数的是面积还是体积而变，还会随一种混淆而变：覆盖一个形状和与它重叠不是一回事。', '盒子上的数字不是谎言。', '它是一份被剥掉条件的摘要——而本节把它们放回去。'], ['诚实的形状不是另一个三角形。', '1980 年，Michael Pointer 测量了表面——数千个油漆、织物、皮肤和树叶的样本——并绘制了一切出现的边界。', '其结果，Pointer 色域，不是一个三角形。', '它是一个不规则的斑块，在青色和绿色处宽，在红色处收窄，因为世界没有义务是三角形的。', '对照这个形状，三角形得分——在 CIE 1931 xy 图中，根据 TFTCentral 的研究：sRGB 覆盖 Pointer 色域的 69.4%。', 'DCI-P3 覆盖 86.9%。', '而 Rec.', '2020，最宽的三角形，覆盖 99.9——几乎是所有表面颜色。', '把参考名读出来：世界的颜色有近三分之一落在 sRGB 之外，不是因为它们奇异，而是因为三角形小。', '覆盖就是为此而用的。', '现在讲它可能误导人的三种方式。'], ['第一：图因遗漏而说谎。', 'xy 图只显示色度——剥掉了亮度的颜色。', '色域是一个随明度增长和收缩的三维实体：三角形相同的显示器可以包围不同的体积。', '数体积，不数面积，数字就会改变。', '第二：图并不中立。', "xy 图拉伸绿色、压缩蓝色，所以那里的面积对颜色的权重不均匀；重绘到均匀的 u'v' 图中，百分比都会移动——DCI-P3 在 Pointer 上读作 xy 中 86.9%，u'v' 中 85.5。", '同一台显示器，同一个参考，诚实的数字，因地图投影而不同。', '第三——盒子上的那一个——覆盖不是重叠。', '一个三角形可以覆盖参考色域的 90%，同时鼓出，花费没有人要求过的颜色；而 100% 覆盖对参考边缘之外的领土只字不提。', '覆盖数的是里面的东西。', '它对面外面的东西保持沉默。'], ['把“100% DCI-P3”当作一项文书大多缺失的宣称来读。', 'P3 三角形面积的百分之百，在 xy 图中，由制造商的测试得出——一个三角形，不是世界的颜色；对照 Pointer 的表面，那个分数是 86.9。', '这一切都不会让覆盖变得无用。', '它让它成为有条件的，就像每一次测量一样：在一种光下的 delta E、在一幅图像上的 PSNR、为一个观察者做的匹配。', '诚实的数字带着它的参考、图和方法一起出行；没有它们，百分比是一份未经核查的摘要。', '本系列离开测量时带着一个习惯：问测量了什么、在什么空间里、在谁的光下、为谁的眼睛。', '颜色是复杂的。', '仔细测量，带着怀疑去读，它至少是诚实地复杂。']]

PA = [['ਇੱਕ ਡਿਸਪਲੇ ਡੱਬਾ ਕਹਿੰਦਾ ਹੈ: 100% DCI-P3।', 'ਇਹ ਇੱਕ ਮਾਪ ਵਾਂਗ ਲੱਗਦਾ ਹੈ — ਇੱਕ ਸੰਪੂਰਨ ਸਕੋਰ।', 'ਪਰ ਕਿਸਦਾ 100%, ਕਿਵੇਂ ਮਾਪਿਆ ਗਿਆ, ਅਤੇ ਕਿਸ ਆਕਾਰ ਨਾਲ ਤੁਲਨਾ ਕੀਤੀ ਗਈ?', 'ਗੈਮਟ ਕਵਰੇਜ ਇਸ ਭਾਗ ਦਾ ਆਖਰੀ ਮਾਪ ਹੈ, ਅਤੇ ਇਹ ਉਹ ਹੈ ਜੋ ਘੱਟ ਕਾਗਜ਼ਾਤ ਨਾਲ ਅਕਸਰ ਹਵਾਲਾ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ।', "ਇੱਕ ਗੈਮਟ ਰੰਗਾਂ ਦਾ ਸੈੱਟ ਹੈ ਜੋ ਇੱਕ ਡਿਵਾਈਸ ਪੈਦਾ ਕਰ ਸਕਦਾ ਹੈ — ਕ੍ਰੋਮੈਟਿਸਿਟੀ ਡਾਇਗ੍ਰਾਮ 'ਤੇ, ਇਸਦੇ ਲਾਲ, ਹਰੇ ਅਤੇ ਨੀਲੇ ਪ੍ਰਾਇਮਰੀ ਦਾ ਤਿਕੋਣ।", 'ਕਵਰੇਜ ਪੁੱਛਦਾ ਹੈ ਕਿ ਉਹ ਤਿਕੋਣ ਕਿਸੇ ਹਵਾਲਾ ਆਕਾਰ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਲੈਂਦਾ ਹੈ।', 'ਹਵਾਲਾ ਕਿਸੇ ਹੋਰ ਮਿਆਰ ਦਾ ਤਿਕੋਣ ਹੋ ਸਕਦਾ ਹੈ।', "ਇਹ ਰੰਗਾਂ ਦਾ ਉਹ ਸੈੱਟ ਹੋ ਸਕਦਾ ਹੈ ਜੋ ਅਸਲੀ ਸਤਹਾਂ 'ਤੇ ਹੁੰਦੇ ਹਨ।", "ਜਵਾਬ ਇੱਕ ਪ੍ਰਤੀਸ਼ਤ ਹੈ — ਪਰ ਇਹ ਉਸ ਡਾਇਗ੍ਰਾਮ ਨਾਲ ਬਦਲਦਾ ਹੈ ਜਿਸ 'ਤੇ ਤੁਸੀਂ ਇਸਨੂੰ ਖਿੱਚਦੇ ਹੋ, ਇਸ ਨਾਲ ਕਿ ਤੁਸੀਂ ਖੇਤਰ ਜਾਂ ਆਇਤਨ ਗਿਣਦੇ ਹੋ, ਅਤੇ ਇੱਕ ਆਕਾਰ ਨੂੰ ਢੱਕਣ ਅਤੇ ਇਸਨੂੰ ਓਵਰਲੈਪ ਕਰਨ ਵਿਚਕਾਰ ਇੱਕ ਉਲਝਣ ਨਾਲ।", "ਡੱਬੇ 'ਤੇ ਨੰਬਰ ਝੂਠ ਨਹੀਂ ਹੈ।", 'ਇਹ ਸ਼ਰਤਾਂ ਹਟਾਈਆਂ ਇੱਕ ਸੰਖੇਪ ਹੈ — ਅਤੇ ਇਹ ਭਾਗ ਉਹਨਾਂ ਨੂੰ ਵਾਪਸ ਲਗਾਉਂਦਾ ਹੈ।'], ['ਇਮਾਨਦਾਰ ਆਕਾਰ ਇੱਕ ਹੋਰ ਤਿਕੋਣ ਨਹੀਂ ਹੈ।', '1980 ਵਿੱਚ, ਮਾਈਕਲ ਪੁਆਇੰਟਰ ਨੇ ਸਤਹਾਂ ਮਾਪੀਆਂ — ਰੰਗ, ਕੱਪੜੇ, ਚਮੜੀ ਅਤੇ ਪੱਤਿਆਂ ਦੇ ਹਜ਼ਾਰਾਂ ਨਮੂਨੇ — ਅਤੇ ਦਿਖਾਈ ਦੇਣ ਵਾਲੀ ਹਰ ਚੀਜ਼ ਦੀ ਸੀਮਾ ਬਣਾਈ।', 'ਨਤੀਜਾ, ਪੁਆਇੰਟਰ ਦਾ ਗੈਮਟ, ਇੱਕ ਤਿਕੋਣ ਨਹੀਂ ਹੈ।', 'ਇਹ ਇੱਕ ਅਨਿਯਮਿਤ ਧੱਬਾ ਹੈ, ਸਿਆਨ ਅਤੇ ਹਰੇ ਵਿੱਚ ਚੌੜਾ, ਲਾਲਾਂ ਵਿੱਚ ਸੁੰਗੜਿਆ, ਕਿਉਂਕਿ ਦੁਨੀਆ ਤਿਕੋਣੀ ਹੋਣ ਲਈ ਮਜਬੂਰ ਨਹੀਂ ਹੈ।', 'ਉਸ ਆਕਾਰ ਦੇ ਵਿਰੁੱਧ, ਤਿਕੋਣ ਸਕੋਰ ਕਰਦੇ ਹਨ — CIE 1931 xy ਡਾਇਗ੍ਰਾਮ ਵਿੱਚ, TFTCentral ਦੇ ਅਧਿਐਨ ਅਨੁਸਾਰ: sRGB ਪੁਆਇੰਟਰ ਦੇ ਗੈਮਟ ਦਾ 69.4% ਕਵਰ ਕਰਦਾ ਹੈ।', 'DCI-P3 86.9% ਕਵਰ ਕਰਦਾ ਹੈ।', 'ਅਤੇ Rec.', '2020, ਸਭ ਤੋਂ ਚੌੜਾ ਤਿਕੋਣ, 99.9 ਕਵਰ ਕਰਦਾ ਹੈ — ਲਗਭਗ ਹਰ ਸਤਹ ਰੰਗ।', 'ਉਹਨਾਂ ਨੂੰ ਹਵਾਲੇ ਦੇ ਨਾਮ ਨਾਲ ਪੜ੍ਹੋ: ਦੁਨੀਆ ਦੇ ਰੰਗਾਂ ਦਾ ਲਗਭਗ ਇੱਕ ਤਿਹਾਈ ਹਿੱਸਾ sRGB ਤੋਂ ਬਾਹਰ ਬੈਠਦਾ ਹੈ, ਇਸ ਲਈ ਨਹੀਂ ਕਿ ਉਹ ਵਿਦੇਸ਼ੀ ਹਨ, ਪਰ ਕਿਉਂਕਿ ਤਿਕੋਣ ਛੋਟਾ ਹੈ।', 'ਕਵਰੇਜ ਇਸੇ ਲਈ ਹੁੰਦੀ ਹੈ।', 'ਹੁਣ ਉਹ ਤਿੰਨ ਤਰੀਕੇ ਜਿਨ੍ਹਾਂ ਨਾਲ ਇਹ ਗੁੰਮਰਾਹ ਕਰ ਸਕਦਾ ਹੈ।'], ['ਪਹਿਲਾ: ਡਾਇਗ੍ਰਾਮ ਛੱਡ ਕੇ ਝੂਠ ਬੋਲਦਾ ਹੈ।', 'xy ਚਾਰਟ ਸਿਰਫ਼ ਕ੍ਰੋਮੈਟਿਸਿਟੀ ਦਿਖਾਉਂਦਾ ਹੈ — ਚਮਕ ਹਟਾਇਆ ਰੰਗ।', 'ਇੱਕ ਗੈਮਟ ਇੱਕ ਤਿੰਨ-ਅਯਾਮੀ ਠੋਸ ਹੈ ਜੋ ਹਲਕਾਪਨ ਨਾਲ ਵਧਦਾ ਅਤੇ ਸੁੰਗੜਦਾ ਹੈ: ਇੱਕੋ ਜਿਹੇ ਤਿਕੋਣਾਂ ਵਾਲੇ ਡਿਸਪਲੇ ਵੱਖਰੇ ਆਇਤਨ ਬੰਦ ਕਰ ਸਕਦੇ ਹਨ।', 'ਆਇਤਨ ਗਿਣੋ, ਖੇਤਰ ਨਹੀਂ, ਅਤੇ ਨੰਬਰ ਬਦਲ ਜਾਂਦੇ ਹਨ।', 'ਦੂਜਾ: ਡਾਇਗ੍ਰਾਮ ਨਿਰਪੱਖ ਨਹੀਂ ਹੈ।', "xy ਚਾਰਟ ਹਰੇ ਨੂੰ ਖਿੱਚਦਾ ਹੈ ਅਤੇ ਨੀਲੇ ਨੂੰ ਕੁਚਲਦਾ ਹੈ, ਇਸ ਲਈ ਉੱਥੇ ਖੇਤਰ ਰੰਗਾਂ ਨੂੰ ਅਸਮਾਨ ਤੌਰ 'ਤੇ ਭਾਰ ਦਿੰਦੇ ਹਨ; ਵਧੇਰੇ ਬਰਾਬਰ u'v' ਡਾਇਗ੍ਰਾਮ ਵਿੱਚ ਦੁਬਾਰਾ ਖਿੱਚਣ 'ਤੇ, ਪ੍ਰਤੀਸ਼ਤ ਹਿੱਲਦੇ ਹਨ — ਪੁਆਇੰਟਰ ਉੱਤੇ DCI-P3 xy ਵਿੱਚ 86.9% ਪੜ੍ਹਦਾ ਹੈ, ਅਤੇ u'v' ਵਿੱਚ 85.5।", 'ਉਹੀ ਡਿਸਪਲੇ, ਉਹੀ ਹਵਾਲਾ, ਇਮਾਨਦਾਰ ਨੰਬਰ, ਨਕਸ਼ੇ ਦੇ ਪ੍ਰੋਜੈਕਸ਼ਨ ਨਾਲ ਵੱਖਰੇ।', 'ਤੀਜਾ — ਡੱਬੇ ਵਾਲਾ — ਕਵਰੇਜ ਓਵਰਲੈਪ ਨਹੀਂ ਹੈ।', 'ਇੱਕ ਤਿਕੋਣ ਇੱਕ ਹਵਾਲਾ ਗੈਮਟ ਦਾ 90% ਕਵਰ ਕਰ ਸਕਦਾ ਹੈ ਜਦੋਂ ਕਿ ਇਹ ਉੱਭਰਦਾ ਹੈ, ਉਹ ਰੰਗ ਖਰਚ ਕਰਦਾ ਹੈ ਜੋ ਕਿਸੇ ਨੇ ਨਹੀਂ ਮੰਗੇ; ਅਤੇ 100% ਕਵਰੇਜ ਹਵਾਲੇ ਦੇ ਕਿਨਾਰੇ ਤੋਂ ਪਰੇ ਖੇਤਰ ਬਾਰੇ ਕੁਝ ਨਹੀਂ ਕਹਿੰਦੀ।', 'ਕਵਰੇਜ ਅੰਦਰ ਕੀ ਹੈ ਉਹ ਗਿਣਦਾ ਹੈ।', 'ਇਹ ਬਾਹਰ ਕੀ ਹੈ ਇਸ ਬਾਰੇ ਚੁੱਪ ਹੈ।'], ["'100% DCI-P3' ਨੂੰ ਇੱਕ ਦਾਅਵੇ ਵਜੋਂ ਪੜ੍ਹੋ ਜਿਸਦੇ ਕਾਗਜ਼ਾਤ ਜ਼ਿਆਦਾਤਰ ਗਾਇਬ ਹਨ।", 'P3 ਤਿਕੋਣ ਦੇ ਖੇਤਰ ਦਾ ਸੌ ਪ੍ਰਤੀਸ਼ਤ, xy ਡਾਇਗ੍ਰਾਮ ਵਿੱਚ, ਨਿਰਮਾਤਾ ਦੇ ਟੈਸਟ ਦੁਆਰਾ — ਇੱਕ ਤਿਕੋਣ, ਦੁਨੀਆ ਦੇ ਰੰਗ ਨਹੀਂ; ਪੁਆਇੰਟਰ ਦੀਆਂ ਸਤਹਾਂ ਦੇ ਵਿਰੁੱਧ, ਉਹ ਸਕੋਰ 86.9 ਹੈ।', 'ਇਸ ਵਿੱਚੋਂ ਕੁਝ ਵੀ ਕਵਰੇਜ ਨੂੰ ਬੇਕਾਰ ਨਹੀਂ ਬਣਾਉਂਦਾ।', "ਇਹ ਇਸਨੂੰ ਸ਼ਰਤੀਆ ਬਣਾਉਂਦਾ ਹੈ, ਹਰ ਮਾਪ ਵਾਂਗ: ਇੱਕ ਰੋਸ਼ਨੀ ਹੇਠਾਂ ਇੱਕ ਡੈਲਟਾ E, ਇੱਕ ਤਸਵੀਰ 'ਤੇ ਇੱਕ PSNR, ਇੱਕ ਨਿਰੀਖਕ ਲਈ ਇੱਕ ਮੇਲ।", 'ਇਮਾਨਦਾਰ ਨੰਬਰ ਆਪਣੇ ਹਵਾਲੇ, ਡਾਇਗ੍ਰਾਮ ਅਤੇ ਢੰਗ ਨਾਲ ਸਫ਼ਰ ਕਰਦਾ ਹੈ; ਉਹਨਾਂ ਤੋਂ ਬਿਨਾਂ, ਪ੍ਰਤੀਸ਼ਤ ਇੱਕ ਅਣਜਾਂਚਿਆ ਸੰਖੇਪ ਹੈ।', 'ਇਹ ਲੜੀ ਮਾਪ ਨੂੰ ਇੱਕ ਆਦਤ ਨਾਲ ਛੱਡਦੀ ਹੈ: ਪੁੱਛੋ ਕੀ ਮਾਪਿਆ ਗਿਆ, ਕਿਸ ਸਪੇਸ ਵਿੱਚ, ਕਿਸਦੀ ਰੋਸ਼ਨੀ ਹੇਠਾਂ, ਕਿਸਦੀਆਂ ਅੱਖਾਂ ਲਈ।', 'ਰੰਗ ਗੁੰਝਲਦਾਰ ਹੈ।', 'ਧਿਆਨ ਨਾਲ ਮਾਪਿਆ, ਸ਼ੱਕ ਨਾਲ ਪੜ੍ਹਿਆ, ਇਹ ਘੱਟੋ-ਘੱਟ ਇਮਾਨਦਾਰੀ ਨਾਲ ਗੁੰਝਲਦਾਰ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"gamut-coverage.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "gamut-coverage.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "The Bounce, and Its One Law",
              2: "The Untidy Bounce That Shows Us Everything",
              3: "Fresnel: How Much Bounces at All",
              4: "Why Metal Shines Colored and Plastic Shines White"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is Reflection? ({NAMES[lang]})",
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
