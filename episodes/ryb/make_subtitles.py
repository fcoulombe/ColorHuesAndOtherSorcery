"""Subtitles for the What is RYB? episode — What is RYB?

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

Outputs: subtitles/ryb.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/ryb.en.studio.srt (English, pre-shifted by the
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




FR = [
    [
        "Avant qu'il y ait un système d'impression, il y avait une affiche sur le mur de la classe.",
        "R J B — rouge, jaune, bleu — les couleurs primaires de la peinture, telles que des générations d'élèves en art les ont apprises.",
        "Mélangez du rouge et du bleu et vous obtenez du violet ; du rouge et du jaune, de l'orange ; du bleu et du jaune, du vert — la triade secondaire, violet, orange, vert, disposée autour de la roue.",
        'Le blanc et le noir se joignent pour éclaircir et assombrir.',
        "Cette roue a organisé l'enseignement de l'art pendant des siècles, et dans beaucoup de classes elle le fait encore.",
        "Elle est aussi, selon les normes des deux derniers épisodes, fausse — ou du moins, elle n'est pas le système qu'elle prétend être.",
        'Le cyan et le magenta font le travail que cette roue assigne au bleu et au rouge, et ils le font mesurablement mieux.',
        "Alors la question intéressante à propos de R J B n'est pas de savoir si c'est le meilleur ensemble de primaires.",
        "C'est comment une réponse à peu près fausse a survécu à trois cents ans de peintres qui n'étaient manifestement pas des sots — et ce qu'elle faisait réellement de bien.",
    ],
    [
        'R J B est plus vieux que la science qui finit par le noter.',
        "Il précède la théorie des couleurs : le rouge, le jaune et le bleu étaient la matière même de la couleur avant que quiconque puisse dire ce qu'était une longueur d'onde.",
        "Au dix-huitième siècle, il est devenu théorie : les trois primaires ont été distribuées comme les qualités sensorielles à partir desquelles les couleurs se mélangent, soutenues par les preuves de la perception : images consécutives, teintes complémentaires, ombres colorées.",
        'La Théorie des couleurs de Goethe, en dix-huit cent dix, et la Loi du contraste simultané des couleurs de Chevreul, en dix-huit cent trente-neuf, les ont portées dans le siècle suivant.',
        "R J B n'a jamais été dérivé de la physique de la lumière.",
        "Il a été généralisé à partir de l'expérience : ce que les pigments faisaient dans la main, et ce que les couleurs faisaient dans l'œil.",
        "Cela explique sa durabilité et ses limites : une phénoménologie, une carte de ce que la couleur fait ressentir, portant les vêtements d'un système de mélange.",
    ],
    [
        "Voici le secret que la roue n'a jamais raconté.",
        "Les peintures qui faisaient paraître R J B juste n'étaient pas les couleurs de l'affiche.",
        "Regardez les vieux guides de mélange, ceux dont les planches livrent réellement les verts et les violets promis : leur bleu est un bleu paon, un bleu-vert — c'est-à-dire un cyan en tout sauf le nom.",
        'Leur rouge est un carmin, un cramoisi — un rouge penchant vers le magenta.',
        "Le commerce de l'impression l'admettait dans son propre vocabulaire : jusque bien avant dans le vingtième siècle, les imprimeurs appelaient leur encre cyan bleu de processus et leur encre magenta rouge de processus.",
        'Le système traditionnel fonctionnait exactement dans la mesure où ses peintures étaient secrètement les primaires modernes, portant des noms plus anciens.',
        'Et quand les peintures étaient honnêtement ce que les étiquettes disaient, les promesses de la roue échouaient à point nommé : prenez un bleu profond et véritable comme le bleu de Prusse et mélangez-le avec du jaune, et le vert que vous obtenez est boueux et désaturé — les deux absorptions se chevauchent aux mauvais endroits, et la bande partagée qui devrait revenir brillante revient terne.',
        'Les succès de R J B étaient réels.',
        'Ils étaient simplement empruntés — des preuves pour C M J, classées sous les mauvais noms.',
    ],
    [
        "L'impression a réglé l'argument comme l'industrie règle la plupart des arguments : en livrant.",
        "À mesure que la science des couleurs et la presse convergeaient, les couleurs de processus ont reçu leurs noms — cyan, magenta, jaune — et le système de l'épisode 79 a pris le commerce.",
        "Mais R J B n'est pas mort ; il a changé de travail.",
        "Dans les années vingt, au Bauhaus, Johannes Itten a construit son enseignement sur la roue ; son livre de dix-neuf cent soixante et un l'a portée dans les écoles d'art, et sur le mur de la classe.",
        "Ce qu'elle enseigne est sa force : pas la physique du mélange, mais les relations entre les couleurs — la phénoménologie qu'elle était au départ.",
        "Et le système moderne a aussi besoin d'un peu d'humilité : aucun ensemble de primaires réelles ne mélange toutes les couleurs qui existent.",
        "La roue de la classe d'art et la feuille de presse sont une même idée à deux niveaux de franchise : l'une nomme les couleurs par leur apparence, l'autre par ce qu'elles font.",
    ],
]

ES = [
    [
        'Antes de que hubiera un sistema de impresión, había un póster en la pared del aula.',
        'R A A —rojo, amarillo, azul— los colores primarios de la pintura, tal como generaciones de estudiantes de arte los han aprendido.',
        'Mezcla rojo y azul y obtienes violeta; rojo y amarillo, naranja; azul y amarillo, verde —la tríada secundaria, violeta, naranja, verde, dispuesta alrededor de la rueda.',
        'El blanco y el negro se unen para aclarar y oscurecer.',
        'Esa rueda organizó la enseñanza del arte durante siglos, y en muchas aulas todavía lo hace.',
        'También es, según los estándares de los últimos dos episodios, incorrecta —o al menos, no es el sistema que afirma ser.',
        'El cian y el magenta hacen el trabajo que esta rueda asigna al azul y al rojo, y lo hacen mediblemente mejor.',
        'Así que la pregunta interesante sobre R A A no es si es el mejor conjunto de primarias.',
        'Es cómo una respuesta medio incorrecta sobrevivió a trescientos años de pintores que demostrablemente no eran tontos —y qué estaba haciendo bien en realidad.',
    ],
    [
        'R A A es más viejo que la ciencia que eventualmente lo calificaría.',
        'Es anterior a la teoría del color: el rojo, el amarillo y el azul eran la materia misma del color antes de que nadie pudiera decir qué era una longitud de onda.',
        'En el siglo dieciocho se convirtió en teoría: las tres primarias fueron repartidas como las cualidades sensoriales de las que se mezclan los colores, respaldadas por la evidencia de la percepción: postimágenes, matices complementarios, sombras coloreadas.',
        'La Teoría de los colores de Goethe, en mil ochocientos diez, y la Ley del contraste simultáneo de los colores de Chevreul, en mil ochocientos treinta y nueve, las llevaron al siglo siguiente.',
        'R A A nunca se derivó de la física de la luz.',
        'Se generalizó desde la experiencia: lo que los pigmentos hacían en la mano, y lo que los colores hacían en el ojo.',
        'Eso explica su durabilidad y sus límites: una fenomenología, un mapa de cómo se siente el color, vistiendo la ropa de un sistema de mezcla.',
    ],
    [
        'Aquí está el secreto que la rueda nunca contó.',
        'Las pinturas que hacían que R A A pareciera correcto no eran los colores del póster.',
        'Mira las viejas guías de mezcla, las cuyas láminas realmente entregan los verdes y violetas prometidos: su azul es un azul pavo real, un azul verdoso —es decir, un cian en todo menos en el nombre.',
        'Su rojo es un carmín, un carmesí —un rojo que se inclina hacia el magenta.',
        'El comercio de la impresión lo admitía en su propio vocabulario: bien entrado el siglo veinte, los impresores llamaban a su tinta cian azul de proceso y a su tinta magenta rojo de proceso.',
        'El sistema tradicional funcionaba exactamente en la medida en que sus pinturas eran secretamente las primarias modernas, con nombres más antiguos.',
        'Y cuando las pinturas eran honestamente lo que decían las etiquetas, las promesas de la rueda fallaban puntualmente: toma un azul profundo y verdadero como el azul de Prusia y mézclalo con amarillo, y el verde que obtienes es turbio y desaturado —las dos absorciones se solapan en los lugares equivocados, y la banda compartida que debería volver brillante vuelve apagada.',
        'Los éxitos de R A A eran reales.',
        'Solo eran prestados —evidencia para C M A, archivada bajo los nombres equivocados.',
    ],
    [
        'La impresión zanjó el argumento como la industria zanja la mayoría de los argumentos: entregando.',
        'A medida que la ciencia del color y la prensa convergían, los colores de proceso obtuvieron sus nombres —cian, magenta, amarillo— y el sistema del episodio 79 se quedó con el comercio.',
        'Pero R A A no murió; cambió de trabajo.',
        'En los años veinte, en la Bauhaus, Johannes Itten construyó su enseñanza sobre la vieja rueda, y su libro de mil novecientos sesenta y uno la llevó a las escuelas de arte, y a la pared del aula.',
        'Lo que enseña es su fortaleza: no la física de la mezcla, sino las relaciones entre colores —la fenomenología que fue desde el principio.',
        'Y el sistema moderno también necesita un poco de humildad: ningún conjunto de primarias reales mezcla todos los colores que existen.',
        'La rueda de la clase de arte y la hoja de prensa son una misma idea en dos niveles de franqueza: una nombra los colores por cómo se ven, la otra por lo que hacen.',
    ],
]

IT = [
    [
        "Prima che ci fosse un sistema di stampa, c'era un poster sul muro dell'aula.",
        "RYB — rosso, giallo, blu — i colori primari della pittura, come generazioni di studenti d'arte li hanno imparati.",
        "Mescolate il rosso e il blu e ottenete il violetto; il rosso e il giallo, l'arancione; il blu e il giallo, il verde — la triade secondaria, violetto, arancione, verde, disposta attorno alla ruota.",
        'Il bianco e il nero si uniscono per schiarire e scurire.',
        "Quella ruota ha organizzato l'insegnamento dell'arte per secoli, e in molte aule lo fa ancora.",
        'È anche, secondo gli standard degli ultimi due episodi, sbagliata — o almeno, non è il sistema che afferma di essere.',
        'Il ciano e il magenta fanno il lavoro che questa ruota assegna al blu e al rosso, e lo fanno misurabilmente meglio.',
        'Allora la domanda interessante su RYB non è se sia il migliore insieme di primari.',
        'È come una risposta più o meno sbagliata sia sopravvissuta a trecento anni di pittori che dimostrabilmente non erano sciocchi — e che cosa stava realmente facendo bene.',
    ],
    [
        'RYB è più vecchio della scienza che alla fine lo avrebbe giudicato.',
        "Precede la teoria del colore: il rosso, il giallo e il blu erano la materia stessa del colore prima che chiunque potesse dire che cosa fosse una lunghezza d'onda.",
        'Nel diciottesimo secolo divenne teoria: i tre primari furono distribuiti come le qualità sensoriali da cui i colori sono mescolati, sostenuti dalle prove della percezione: immagini residue, tonalità complementari, ombre colorate.',
        'La Teoria dei colori di Goethe, nel milleottocentodieci, e la Legge del contrasto simultaneo dei colori di Chevreul, nel milleottocentotrentanove, le portarono nel secolo successivo.',
        'RYB non è mai stato derivato dalla fisica della luce.',
        "È stato generalizzato dall'esperienza: ciò che i pigmenti facevano nella mano, e ciò che i colori facevano nell'occhio.",
        'Questo spiega la sua durata e i suoi limiti: una fenomenologia, una mappa di come il colore si sente, che indossa i vestiti di un sistema di mescolanza.',
    ],
    [
        'Ecco il segreto che la ruota non ha mai raccontato.',
        'Le pitture che facevano sembrare giusto RYB non erano i colori del poster.',
        'Guardate le vecchie guide alla mescolanza, quelle le cui tavole consegnano davvero i verdi e i violetti promessi: il loro blu è un blu pavone, un blu-verde — cioè un ciano in tutto tranne che nel nome.',
        'Il loro rosso è un carminio, un cremisi — un rosso che pende verso il magenta.',
        'Il commercio della stampa lo ammetteva nel suo stesso vocabolario: ben dentro il ventesimo secolo, gli stampatori chiamavano il loro inchiostro ciano blu di processo e il loro inchiostro magenta rosso di processo.',
        'Il sistema tradizionale funzionava esattamente nella misura in cui le sue pitture erano segretamente i primari moderni, con nomi più antichi.',
        'E quando le pitture erano onestamente ciò che le etichette dicevano, le promesse della ruota fallivano puntualmente: prendete un blu profondo e vero come il blu di Prussia e mescolatelo con il giallo, e il verde che ottenete è fangoso e desaturato — i due assorbimenti si sovrappongono nei posti sbagliati, e la banda condivisa che dovrebbe tornare brillante torna spenta.',
        'I successi di R G B erano reali.',
        'Erano solo presi in prestito — prove per CMY, archiviate sotto i nomi sbagliati.',
    ],
    [
        "La stampa ha chiuso l'argomento come l'industria chiude la maggior parte degli argomenti: consegnando.",
        "Man mano che la scienza del colore e la stampa convergevano, i colori di processo ottennero i loro nomi — ciano, magenta, giallo — e il sistema dell'episodio 79 prese il commercio.",
        'Ma RYB non è morto; ha cambiato lavoro.',
        "Negli anni venti, alla Bauhaus, Johannes Itten costruì il suo insegnamento sulla vecchia ruota, e il suo libro del millenovecentosessantuno la portò nelle scuole d'arte, e sul muro dell'aula.",
        "Ciò che insegna è la sua forza: non la fisica della mescolanza, ma le relazioni tra i colori — la fenomenologia che era fin dall'inizio.",
        "E anche il sistema moderno ha bisogno di un po' di umiltà: nessun insieme di primari reali mescola ogni colore che esiste.",
        "La ruota della classe d'arte e il foglio di stampa sono la stessa idea a due livelli di franchezza: una nomina i colori da come appaiono, l'altra da ciò che fanno.",
    ],
]

PT_BR = [
    [
        'Antes de existir um sistema de impressão, havia um pôster na parede da sala de aula.',
        'R Y B — vermelho, amarelo, azul — as cores primárias da pintura, como gerações de estudantes de arte as aprenderam.',
        'Misture vermelho e azul e você obtém violeta; vermelho e amarelo, laranja; azul e amarelo, verde — a tríade secundária, violeta, laranja, verde, disposta ao redor da roda.',
        'O branco e o preto entram para clarear e escurecer.',
        'Essa roda organizou o ensino de arte por séculos, e em muitas salas de aula ainda organiza.',
        'Ela também é, pelos padrões dos últimos dois episódios, errada — ou pelo menos, não é o sistema que afirma ser.',
        'O ciano e o magenta fazem o trabalho que esta roda atribui ao azul e ao vermelho, e o fazem mensuravelmente melhor.',
        'Então a pergunta interessante sobre R Y B não é se ele é o melhor conjunto de primários.',
        'É como uma resposta meio errada sobreviveu a trezentos anos de pintores que comprovadamente não eram tolos — e o que ela estava realmente fazendo de certo.',
    ],
    [
        'R Y B é mais velho que a ciência que eventualmente o avaliaria.',
        'Ele antecede a teoria das cores: vermelho, amarelo e azul eram a matéria mesma da cor antes que qualquer um pudesse dizer o que era um comprimento de onda.',
        'No século dezoito, ele virou teoria: os três primários foram escalados como as qualidades sensoriais a partir das quais as cores são misturadas, apoiados pelas evidências da percepção: pós-imagens, matizes complementares, sombras coloridas.',
        'A Teoria das Cores de Goethe, em mil oitocentos e dez, e a Lei do Contraste Simultâneo das Cores de Chevreul, em mil oitocentos e trinta e nove, os levaram para o século seguinte.',
        'R Y B nunca foi derivado da física da luz.',
        'Ele foi generalizado a partir da experiência: do que os pigmentos faziam na mão, e do que as cores faziam no olho.',
        'Isso explica a sua durabilidade e os seus limites: uma fenomenologia, um mapa de como a cor se sente, vestindo as roupas de um sistema de mistura.',
    ],
    [
        'Aqui está o segredo que a roda nunca contou.',
        'As tintas que faziam R Y B parecer certo não eram as cores do pôster.',
        'Olhe os guias antigos de mistura, aqueles cujas pranchas realmente entregam os verdes e violetas prometidos: o azul deles é um azul-pavão, um azul-esverdeado — isto é, um ciano em tudo menos no nome.',
        'O vermelho deles é um carmim, um carmesim — um vermelho pendendo para o magenta.',
        'O comércio da impressão admitia isso no seu próprio vocabulário: bem dentro do século vinte, os impressores chamavam sua tinta ciano de azul de processo e sua tinta magenta de vermelho de processo.',
        'O sistema tradicional funcionava exatamente na medida em que suas tintas eram secretamente os primários modernos, usando nomes mais antigos.',
        'E quando as tintas eram honestamente o que os rótulos diziam, as promessas da roda falhavam na hora certa: pegue um azul profundo e verdadeiro como o azul da Prússia e misture-o com amarelo, e o verde que você obtém é lamacento e dessaturado — as duas absorções se sobrepõem nos lugares errados, e a banda compartilhada que deveria voltar brilhante volta apagada.',
        'Os sucessos de R Y B eram reais.',
        'Eles eram apenas emprestados — evidência para C M Y, arquivada sob os nomes errados.',
    ],
    [
        'A impressão encerrou o argumento do jeito que a indústria encerra a maioria dos argumentos: entregando.',
        'À medida que a ciência das cores e a prensa convergiam, as cores de processo ganharam seus nomes — ciano, magenta, amarelo — e o sistema do episódio 79 ficou com o comércio.',
        'Mas R Y B não morreu; ele mudou de emprego.',
        'Nos anos vinte, na Bauhaus, Johannes Itten construiu seu ensino sobre a velha roda, e seu livro de mil novecentos e sessenta e um a levou para escolas de arte, e para a parede da sala de aula.',
        'O que ela ensina é a sua força: não a física da mistura, mas as relações entre as cores — a fenomenologia que ela era desde o começo.',
        'E o sistema moderno também precisa de um pouco de humildade: nenhum conjunto de primários reais mistura todas as cores que existem.',
        'A roda da aula de arte e a folha da prensa são a mesma ideia em dois níveis de franqueza: uma nomeia as cores por como elas parecem, a outra pelo que elas fazem.',
    ],
]

PT_PT = [
    [
        'Antes de existir um sistema de impressão, havia um póster na parede da sala de aula.',
        'RYB — vermelho, amarelo, azul — as cores primárias da pintura, como gerações de estudantes de arte as aprenderam.',
        'Misture vermelho e azul e obtém violeta; vermelho e amarelo, laranja; azul e amarelo, verde — a tríade secundária, violeta, laranja, verde, disposta à volta da roda.',
        'O branco e o preto juntam-se para clarear e escurecer.',
        'Essa roda organizou o ensino da arte durante séculos, e em muitas salas de aula ainda organiza.',
        'Também é, pelos padrões dos últimos dois episódios, errada — ou pelo menos, não é o sistema que afirma ser.',
        'O ciano e o magenta fazem o trabalho que esta roda atribui ao azul e ao vermelho, e fazem-no mensuravelmente melhor.',
        'Então a pergunta interessante sobre RYB não é se é o melhor conjunto de primários.',
        'É como uma resposta meio errada sobreviveu a trezentos anos de pintores que comprovadamente não eram tolos — e o que ela estava realmente a fazer bem.',
    ],
    [
        'RYB é mais velho do que a ciência que acabaria por o avaliar.',
        'Antecede a teoria das cores: o vermelho, o amarelo e o azul eram a matéria mesma da cor antes de alguém poder dizer o que era um comprimento de onda.',
        'No século dezoito, tornou-se teoria: os três primários foram escalados como as qualidades sensoriais a partir das quais as cores são misturadas, apoiados pelas evidências da perceção: pós-imagens, matizes complementares, sombras coloridas.',
        'A Teoria das Cores de Goethe, em mil oitocentos e dez, e a Lei do Contraste Simultâneo das Cores de Chevreul, em mil oitocentos e trinta e nove, levaram-nos para o século seguinte.',
        'RYB nunca foi derivado da física da luz.',
        'Foi generalizado a partir da experiência: do que os pigmentos faziam na mão, e do que as cores faziam no olho.',
        'Isso explica a sua durabilidade e os seus limites: uma fenomenologia, um mapa de como a cor se sente, a vestir as roupas de um sistema de mistura.',
    ],
    [
        'Aqui está o segredo que a roda nunca contou.',
        'As tintas que faziam RYB parecer certo não eram as cores do póster.',
        'Olhe para os guias antigos de mistura, aqueles cujas pranchas realmente entregam os verdes e violetas prometidos: o azul deles é um azul-pavão, um azul-esverdeado — isto é, um ciano em tudo menos no nome.',
        'O vermelho deles é um carmim, um carmesim — um vermelho a pender para o magenta.',
        'O comércio da impressão admitia-o no seu próprio vocabulário: bem dentro do século vinte, os impressores chamavam à sua tinta ciano azul de processo e à sua tinta magenta vermelho de processo.',
        'O sistema tradicional funcionava exatamente na medida em que as suas tintas eram secretamente os primários modernos, a usar nomes mais antigos.',
        'E quando as tintas eram honestamente o que os rótulos diziam, as promessas da roda falhavam na hora certa: pegue num azul profundo e verdadeiro como o azul da Prússia e misture-o com amarelo, e o verde que obtém é lamacento e dessaturado — as duas absorções sobrepõem-se nos lugares errados, e a banda partilhada que devia voltar brilhante volta baça.',
        'Os sucessos de RYB eram reais.',
        'Eram apenas emprestados — evidência para CMY, arquivada sob os nomes errados.',
    ],
    [
        'A impressão encerrou o argumento da maneira que a indústria encerra a maioria dos argumentos: a entregar.',
        'À medida que a ciência das cores e a prensa convergiam, as cores de processo ganharam os seus nomes — ciano, magenta, amarelo — e o sistema do episódio 79 ficou com o comércio.',
        'Mas RYB não morreu; mudou de emprego.',
        'Nos anos vinte, na Bauhaus, Johannes Itten construiu o seu ensino sobre a velha roda, e o seu livro de mil novecentos e sessenta e um levou-a a escolas de arte, e à parede da sala de aula.',
        'O que ela ensina é a sua força: não a física da mistura, mas as relações entre as cores — a fenomenologia que ela era desde o início.',
        'E o sistema moderno também precisa de um pouco de humildade: nenhum conjunto de primários reais mistura todas as cores que existem.',
        'A roda da aula de arte e a folha da prensa são a mesma ideia em dois níveis de franqueza: uma nomeia as cores por como parecem, a outra pelo que fazem.',
    ],
]

ZH = [
    [
        '在印刷系统出现之前，教室的墙上有一张海报。',
        'RYB——红、黄、蓝——绘画的三原色，一代代美术学生都是这样学的。',
        '红加蓝得到紫；红加黄得到橙；蓝加黄得到绿——二次色的三元组，紫、橙、绿，围绕色轮排开。',
        '白色和黑色加入进来，负责提亮和压暗。',
        '这张色轮组织了几个世纪的美术教学，在许多教室里它至今如此。',
        '而按最近两集的标准，它也是错的——或者至少，它不是它声称自己是的那个系统。',
        '青和品红做的是这张色轮分派给蓝和红的工作，而且做得可测量地更好。',
        '所以关于 RYB 真正有趣的问题，不是它是不是最好的一组原色。',
        '而是一个半错的答案，如何在三百年显然并不愚蠢的画家手里存活下来——以及它实际上做对了什么。',
    ],
    [
        'RYB 比最终给它打分的那门科学还要古老。',
        '它早于色彩理论：在任何人能说清波长是什么之前，红、黄、蓝就是颜色的物质本身。',
        '在十八世纪，它变成了理论：三种原色被指派为感觉性质，颜色由它们混合而成，并得到知觉证据的支持：后像、互补色、彩色阴影。',
        '歌德的《色彩论》，一八一零年，和谢弗勒尔的《色彩同时对比规律》，一八三九年，把它们带进了下一个世纪。',
        'RYB 从来不是从光的物理学推导出来的。',
        '它是从经验概括出来的：颜料在手里的表现，和颜色在眼睛里的表现。',
        '这解释了它的持久和它的局限：一门现象学，一张关于颜色给人何种感受的地图，穿着混合系统的外衣。',
    ],
    [
        '这里有一个色轮从未说出的秘密。',
        '让 RYB 看起来正确的那些颜料，并不是海报上的颜色。',
        '看看那些老混合指南，就是图版真正兑现了所承诺的绿和紫的那些：它们的蓝是孔雀蓝，一种蓝绿色——也就是说，除了名字之外就是青。',
        '它们的红是胭脂红、深红——一种向品红倾斜的红。',
        '印刷行业在自己的词汇里也承认了这一点：一直到二十世纪，印刷工人都把他们的青墨叫作工艺蓝，把品红墨叫作工艺红。',
        '传统系统之所以有效，恰恰在于它的颜料秘密地就是现代原色，只是戴着更老的名字。',
        '而当颜料诚实地名副其实时，色轮的承诺便如期落空：拿一种深邃真实的蓝，比如普鲁士蓝，与黄混合，你得到的绿浑浊而去饱和——两种吸收在错误的地方重叠，本该明亮返回的共享波段暗淡地回来。',
        'RYB 的成功是真实的。',
        '它们只是借来的——属于 CMY 的证据，被归档到了错误的名字之下。',
    ],
    [
        '印刷以行业解决大多数争论的方式结束了这场争论：靠交付产品。',
        '随着色彩科学和印刷机走到一起，工艺色得到了它们的名字——青、品红、黄——第 79 集的系统接管了这个行业。',
        '但 RYB 没有死；它换了工作。',
        '在二十世纪二十年代，在包豪斯，约翰内斯·伊顿把他的教学建立在老色轮之上，他一九六一年的书把它带进了美术学校，也带上了教室的墙。',
        '它所教的正是它的力量所在：不是混合的物理学，而是颜色之间的关系——它一开始就是的那门现象学。',
        '而现代系统同样需要一点谦逊：没有任何一组真实原色能混合出存在的一切颜色。',
        '美术课的色轮和印刷的纸页，是同一个想法在两个坦率层级上的版本：一个按颜色看起来如何来命名它们，另一个按颜色做什么来命名它们。',
    ],
]

PA = [
    [
        'ਇੱਕ ਛਪਾਈ ਪ੍ਰਣਾਲੀ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ, ਜਮਾਤ ਦੀ ਕੰਧ ਉੱਤੇ ਇੱਕ ਪੋਸਟਰ ਸੀ।',
        'RYB — ਲਾਲ, ਪੀਲਾ, ਨੀਲਾ — ਪੇਂਟ ਦੇ ਪ੍ਰਾਇਮਰੀ ਰੰਗ, ਜਿਵੇਂ ਕਲਾ ਦੇ ਵਿਦਿਆਰਥੀਆਂ ਦੀਆਂ ਪੀੜ੍ਹੀਆਂ ਨੇ ਇਹਨਾਂ ਨੂੰ ਸਿੱਖਿਆ ਹੈ।',
        'ਲਾਲ ਅਤੇ ਨੀਲਾ ਮਿਲਾਓ ਅਤੇ ਤੁਹਾਨੂੰ ਬੈਂਗਣੀ ਮਿਲਦਾ ਹੈ; ਲਾਲ ਅਤੇ ਪੀਲਾ, ਸੰਤਰੀ; ਨੀਲਾ ਅਤੇ ਪੀਲਾ, ਹਰਾ — ਸੈਕੰਡਰੀ ਤਿੱਕੜੀ, ਬੈਂਗਣੀ, ਸੰਤਰੀ, ਹਰਾ, ਚੱਕਰ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਸਜੀ ਹੋਈ।',
        'ਚਿੱਟਾ ਅਤੇ ਕਾਲਾ ਹਲਕਾ ਅਤੇ ਗੂੜ੍ਹਾ ਕਰਨ ਲਈ ਸ਼ਾਮਲ ਹੁੰਦੇ ਹਨ।',
        'ਉਸ ਚੱਕਰ ਨੇ ਸਦੀਆਂ ਤੱਕ ਕਲਾ ਦੀ ਪੜ੍ਹਾਈ ਨੂੰ ਸੰਗਠਿਤ ਕੀਤਾ, ਅਤੇ ਬਹੁਤ ਸਾਰੀਆਂ ਜਮਾਤਾਂ ਵਿੱਚ ਇਹ ਅਜੇ ਵੀ ਕਰਦਾ ਹੈ।',
        'ਇਹ ਪਿਛਲੇ ਦੋ ਐਪੀਸੋਡਾਂ ਦੇ ਮਿਆਰਾਂ ਅਨੁਸਾਰ ਗਲਤ ਵੀ ਹੈ — ਜਾਂ ਘੱਟੋ-ਘੱਟ, ਇਹ ਉਹ ਪ੍ਰਣਾਲੀ ਨਹੀਂ ਹੈ ਜੋ ਇਹ ਹੋਣ ਦਾ ਦਾਅਵਾ ਕਰਦੀ ਹੈ।',
        'ਸਿਆਨ ਅਤੇ ਮੈਜੈਂਟਾ ਉਹ ਕੰਮ ਕਰਦੇ ਹਨ ਜੋ ਇਹ ਚੱਕਰ ਨੀਲੇ ਅਤੇ ਲਾਲ ਨੂੰ ਸੌਂਪਦਾ ਹੈ, ਅਤੇ ਉਹ ਇਹ ਮਾਪਣਯੋਗ ਤੌਰ ਉੱਤੇ ਵਧੀਆ ਕਰਦੇ ਹਨ।',
        'ਇਸ ਲਈ RYB ਬਾਰੇ ਦਿਲਚਸਪ ਸਵਾਲ ਇਹ ਨਹੀਂ ਹੈ ਕਿ ਕੀ ਇਹ ਪ੍ਰਾਇਮਰੀਆਂ ਦਾ ਸਭ ਤੋਂ ਵਧੀਆ ਸਮੂਹ ਹੈ।',
        'ਇਹ ਇਹ ਹੈ ਕਿ ਇੱਕ ਅੱਧ-ਗਲਤ ਜਵਾਬ ਤਿੰਨ ਸੌ ਸਾਲਾਂ ਤੱਕ ਉਹਨਾਂ ਪੇਂਟਰਾਂ ਵਿੱਚ ਕਿਵੇਂ ਬਚਿਆ ਜੋ ਸਪੱਸ਼ਟ ਤੌਰ ਉੱਤੇ ਮੂਰਖ ਨਹੀਂ ਸਨ — ਅਤੇ ਇਹ ਅਸਲ ਵਿੱਚ ਕੀ ਸਹੀ ਕਰ ਰਿਹਾ ਸੀ।',
    ],
    [
        'RYB ਉਸ ਵਿਗਿਆਨ ਤੋਂ ਪੁਰਾਣਾ ਹੈ ਜੋ ਅੰਤ ਵਿੱਚ ਇਸ ਨੂੰ ਗਰੇਡ ਦੇਵੇਗਾ।',
        'ਇਹ ਰੰਗ ਸਿਧਾਂਤ ਤੋਂ ਪਹਿਲਾਂ ਦਾ ਹੈ: ਲਾਲ, ਪੀਲਾ ਅਤੇ ਨੀਲਾ ਰੰਗ ਦੀ ਸਮੱਗਰੀ ਹੀ ਸਨ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਕੋਈ ਕਹਿ ਸਕਦਾ ਕਿ ਤਰੰਗ-ਲੰਬਾਈ ਕੀ ਹੁੰਦੀ ਹੈ।',
        'ਅਠਾਰਵੀਂ ਸਦੀ ਵਿੱਚ ਇਹ ਸਿਧਾਂਤ ਬਣ ਗਿਆ: ਤਿੰਨਾਂ ਪ੍ਰਾਇਮਰੀਆਂ ਨੂੰ ਸੰਵੇਦੀ ਗੁਣਾਂ ਵਜੋਂ ਪੇਸ਼ ਕੀਤਾ ਗਿਆ ਜਿਨ੍ਹਾਂ ਵਿੱਚੋਂ ਰੰਗ ਮਿਲਾਏ ਜਾਂਦੇ ਹਨ, ਧਾਰਨਾ ਦੇ ਸਬੂਤ ਦੇ ਸਮਰਥਨ ਨਾਲ: ਪਸ਼ਚ-ਬਿੰਬ, ਪੂਰਕ ਰੰਗ, ਰੰਗਦਾਰ ਪਰਛਾਵੇਂ।',
        'ਗੋਏਥੇ ਦੀ ਰੰਗਾਂ ਦੀ ਥਿਊਰੀ, ਅਠਾਰਾਂ ਸੌ ਦਸ ਵਿੱਚ, ਅਤੇ ਸ਼ੇਵਰੇਲ ਦਾ ਸਮਕਾਲੀ ਰੰਗ ਵਿਪਰੀਤਤਾ ਦਾ ਕਾਨੂੰਨ, ਅਠਾਰਾਂ ਸੌ ਉਨਤਾਲੀ ਵਿੱਚ, ਇਹਨਾਂ ਨੂੰ ਅਗਲੀ ਸਦੀ ਵਿੱਚ ਲੈ ਗਏ।',
        'RYB ਕਦੇ ਰੌਸ਼ਨੀ ਦੇ ਭੌਤਿਕ ਵਿਗਿਆਨ ਤੋਂ ਨਹੀਂ ਕੱਢਿਆ ਗਿਆ।',
        'ਇਹ ਤਜਰਬੇ ਤੋਂ ਆਮ ਬਣਾਇਆ ਗਿਆ ਸੀ: ਪਿਗਮੈਂਟ ਹੱਥ ਵਿੱਚ ਕੀ ਕਰਦੇ ਸਨ, ਅਤੇ ਰੰਗ ਅੱਖ ਵਿੱਚ ਕੀ ਕਰਦੇ ਸਨ।',
        'ਇਹ ਇਸ ਦੀ ਟਿਕਾਊਤਾ ਅਤੇ ਇਸ ਦੀਆਂ ਸੀਮਾਵਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰਦਾ ਹੈ: ਇੱਕ ਵਰਤਾਰਾ-ਵਿਗਿਆਨ, ਰੰਗ ਕਿਵੇਂ ਮਹਿਸੂਸ ਹੁੰਦਾ ਹੈ ਇਸ ਦਾ ਨਕਸ਼ਾ, ਇੱਕ ਮਿਕਸਿੰਗ ਪ੍ਰਣਾਲੀ ਦੇ ਕੱਪੜੇ ਪਹਿਨੇ ਹੋਏ।',
    ],
    [
        'ਇੱਥੇ ਉਹ ਰਾਜ਼ ਹੈ ਜੋ ਚੱਕਰ ਨੇ ਕਦੇ ਨਹੀਂ ਦੱਸਿਆ।',
        'ਜਿਨ੍ਹਾਂ ਪੇਂਟਾਂ ਨੇ RYB ਨੂੰ ਸਹੀ ਦਿਖਾਇਆ ਉਹ ਪੋਸਟਰ ਦੇ ਰੰਗ ਨਹੀਂ ਸਨ।',
        'ਪੁਰਾਣੀਆਂ ਮਿਕਸਿੰਗ ਗਾਈਡਾਂ ਵੱਲ ਵੇਖੋ, ਉਹ ਜਿਨ੍ਹਾਂ ਦੀਆਂ ਪਲੇਟਾਂ ਸੱਚਮੁੱਚ ਵਾਅਦਾ ਕੀਤੇ ਹਰੇ ਅਤੇ ਬੈਂਗਣੀ ਦਿੰਦੀਆਂ ਹਨ: ਉਹਨਾਂ ਦਾ ਨੀਲਾ ਇੱਕ ਮੋਰ-ਨੀਲਾ ਹੈ, ਇੱਕ ਨੀਲਾ-ਹਰਾ — ਯਾਨੀ ਨਾਂ ਨੂੰ ਛੱਡ ਕੇ ਹਰ ਤਰ੍ਹਾਂ ਸਿਆਨ।',
        'ਉਹਨਾਂ ਦਾ ਲਾਲ ਇੱਕ ਕਾਰਮਾਈਨ ਹੈ, ਇੱਕ ਕਿਰਮਚੀ — ਮੈਜੈਂਟਾ ਵੱਲ ਝੁਕਦਾ ਇੱਕ ਲਾਲ।',
        'ਛਪਾਈ ਵਪਾਰ ਨੇ ਆਪਣੀ ਸ਼ਬਦਾਵਲੀ ਵਿੱਚ ਇਹ ਮੰਨਿਆ: ਵੀਹਵੀਂ ਸਦੀ ਵਿੱਚ ਕਾਫ਼ੀ ਅੰਦਰ ਤੱਕ, ਛਾਪਣ ਵਾਲੇ ਆਪਣੀ ਸਿਆਨ ਸਿਆਹੀ ਨੂੰ ਪ੍ਰੋਸੈੱਸ ਬਲੂ ਅਤੇ ਆਪਣੀ ਮੈਜੈਂਟਾ ਸਿਆਹੀ ਨੂੰ ਪ੍ਰੋਸੈੱਸ ਰੈੱਡ ਕਹਿੰਦੇ ਸਨ।',
        'ਰਵਾਇਤੀ ਪ੍ਰਣਾਲੀ ਬਿਲਕੁਲ ਉਸ ਹੱਦ ਤੱਕ ਕੰਮ ਕਰਦੀ ਸੀ ਜਿਸ ਹੱਦ ਤੱਕ ਇਸ ਦੇ ਪੇਂਟ ਗੁਪਤ ਰੂਪ ਵਿੱਚ ਆਧੁਨਿਕ ਪ੍ਰਾਇਮਰੀ ਸਨ, ਪੁਰਾਣੇ ਨਾਂ ਪਹਿਨੇ ਹੋਏ।',
        'ਅਤੇ ਜਦੋਂ ਪੇਂਟ ਇਮਾਨਦਾਰੀ ਨਾਲ ਉਹ ਸਨ ਜੋ ਲੇਬਲ ਕਹਿੰਦੇ ਸਨ, ਚੱਕਰ ਦੇ ਵਾਅਦੇ ਸਮੇਂ ਸਿਰ ਅਸਫਲ ਹੋਏ: ਇੱਕ ਡੂੰਘਾ, ਸੱਚਾ ਨੀਲਾ ਜਿਵੇਂ ਪ੍ਰਸ਼ੀਅਨ ਬਲੂ ਲਓ ਅਤੇ ਇਸ ਨੂੰ ਪੀਲੇ ਨਾਲ ਮਿਲਾਓ, ਅਤੇ ਜੋ ਹਰਾ ਤੁਹਾਨੂੰ ਮਿਲਦਾ ਹੈ ਉਹ ਮੈਲਾ ਅਤੇ ਅਸੰਤ੍ਰਿਪਤ ਹੈ — ਦੋਵੇਂ ਸੋਖ ਗਲਤ ਥਾਵਾਂ ਉੱਤੇ ਓਵਰਲੈਪ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਸਾਂਝੀ ਬੈਂਡ ਜੋ ਚਮਕਦਾਰ ਵਾਪਸ ਆਉਣੀ ਚਾਹੀਦੀ ਸੀ ਮੱਧਮ ਵਾਪਸ ਆਉਂਦੀ ਹੈ।',
        'RYB ਦੀਆਂ ਸਫਲਤਾਵਾਂ ਅਸਲੀ ਸਨ।',
        'ਉਹ ਬੱਸ ਉਧਾਰ ਲਈਆਂ ਸਨ — CMY ਲਈ ਸਬੂਤ, ਗਲਤ ਨਾਵਾਂ ਹੇਠ ਦਰਜ।',
    ],
    [
        'ਛਪਾਈ ਨੇ ਬਹਿਸ ਦਾ ਫ਼ੈਸਲਾ ਉਸ ਤਰ੍ਹਾਂ ਕੀਤਾ ਜਿਵੇਂ ਉਦਯੋਗ ਜ਼ਿਆਦਾਤਰ ਬਹਿਸਾਂ ਦਾ ਕਰਦਾ ਹੈ: ਸਪੁਰਦਗੀ ਕਰਕੇ।',
        'ਜਿਵੇਂ ਰੰਗ ਵਿਗਿਆਨ ਅਤੇ ਪ੍ਰੈੱਸ ਇਕੱਠੇ ਹੋਏ, ਪ੍ਰੋਸੈੱਸ ਰੰਗਾਂ ਨੂੰ ਉਹਨਾਂ ਦੇ ਨਾਂ ਮਿਲੇ — ਸਿਆਨ, ਮੈਜੈਂਟਾ, ਪੀਲਾ — ਅਤੇ ਐਪੀਸੋਡ 79 ਦੀ ਪ੍ਰਣਾਲੀ ਨੇ ਵਪਾਰ ਲੈ ਲਿਆ।',
        'ਪਰ RYB ਨਹੀਂ ਮਰਿਆ; ਇਸ ਨੇ ਨੌਕਰੀ ਬਦਲ ਲਈ।',
        'ਉਨੀ ਸੌ ਵੀਹ ਦੇ ਦਹਾਕੇ ਵਿੱਚ, ਬਾਊਹਾਊਸ ਵਿਖੇ, ਜੋਹਾਨਸ ਇਟਨ ਨੇ ਆਪਣੀ ਸਿੱਖਿਆ ਪੁਰਾਣੇ ਚੱਕਰ ਉੱਤੇ ਬਣਾਈ, ਅਤੇ ਉਸ ਦੀ ਉਨੀ ਸੌ ਇਕਾਹਟ ਦੀ ਕਿਤਾਬ ਇਸ ਨੂੰ ਕਲਾ ਸਕੂਲਾਂ ਵਿੱਚ, ਅਤੇ ਜਮਾਤ ਦੀ ਕੰਧ ਉੱਤੇ ਲੈ ਗਈ।',
        'ਜੋ ਇਹ ਸਿਖਾਉਂਦਾ ਹੈ ਉਹ ਇਸ ਦੀ ਤਾਕਤ ਹੈ: ਮਿਕਸਿੰਗ ਦਾ ਭੌਤਿਕ ਵਿਗਿਆਨ ਨਹੀਂ, ਸਗੋਂ ਰੰਗਾਂ ਵਿਚਕਾਰ ਸਬੰਧ — ਉਹ ਵਰਤਾਰਾ-ਵਿਗਿਆਨ ਜੋ ਇਹ ਸ਼ੁਰੂ ਤੋਂ ਸੀ।',
        'ਅਤੇ ਆਧੁਨਿਕ ਪ੍ਰਣਾਲੀ ਨੂੰ ਵੀ ਥੋੜ੍ਹੀ ਨਿਮਰਤਾ ਦੀ ਲੋੜ ਹੈ: ਅਸਲੀ ਪ੍ਰਾਇਮਰੀਆਂ ਦਾ ਕੋਈ ਸਮੂਹ ਹਰ ਉਹ ਰੰਗ ਨਹੀਂ ਮਿਲਾ ਸਕਦਾ ਜੋ ਮੌਜੂਦ ਹੈ।',
        'ਕਲਾ ਜਮਾਤ ਦਾ ਚੱਕਰ ਅਤੇ ਪ੍ਰੈੱਸ ਸ਼ੀਟ ਇੱਕੋ ਵਿਚਾਰ ਹਨ, ਸਪੱਸ਼ਟਤਾ ਦੇ ਦੋ ਪੱਧਰਾਂ ਉੱਤੇ: ਇੱਕ ਆਪਣੇ ਰੰਗਾਂ ਦਾ ਨਾਂ ਇਸ ਨਾਲ ਰੱਖਦਾ ਹੈ ਕਿ ਉਹ ਕਿਵੇਂ ਦਿਖਦੇ ਹਨ, ਦੂਜਾ ਇਸ ਨਾਲ ਕਿ ਉਹ ਕੀ ਕਰਦੇ ਹਨ।',
    ],
]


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
        with open(os.path.join(SUBS, f"ryb.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "ryb.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: 'The Wheel from Art Class',
              2: 'Older than the Science',
              3: 'Why It Sort of Worked',
              4: 'Displaced, Not Disgraced'}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# What is RYB? ({NAMES[lang]})",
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
