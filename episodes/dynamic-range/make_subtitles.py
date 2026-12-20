#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 6 — Dynamic Range, in 9 languages.

English sentences come from panels.DISPLAY (the caption text). Translations
below are sentence-aligned 1:1 with the English (same sentences, same order,
same beat structure), using i18n/glossary.md renderings for core terms
(display/screen, banding) and loanwords where the glossary notes allow
(gamma, tone mapping, dynamic range in pa). Timing: within each beat, every
sentence gets a share of the beat's final segment duration proportional to
its word count (character count for zh) — the word-share method of
panels.write_ass, one cue per sentence. Beat offsets are cumulative segment
durations from the plain episode build (no sting/title offsets).

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa/hi and
subtitles/dynamic-range.<lang>.srt for all 9 languages (en included).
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
ATEMPO = 0.92




EN = [panels.split_sentences(t) for t in panels.DISPLAY]

FR = [
    ["La plage dynamique est un rapport : la plus grande valeur qu'un système peut traiter, divisée par la plus petite.",
     "Pour la lumière, on la compte habituellement en stops.",
     "Un stop, c'est un doublement de la lumière.",
     "Deux stops, quatre fois plus.",
     "Dix stops, environ mille fois plus.",
     "Une scène réelle au coucher du soleil peut contenir quatorze stops ou plus, de l'ombre profonde au ciel éclatant.",
     "Cet écart, entre le plus lumineux et le plus sombre, c'est la plage dans laquelle tout le reste doit entrer."],
    ["Voici le problème.",
     "Les appareils photo peuvent tout capturer, et les fichiers peuvent tout conserver — mais un écran SDR ne peut pas tout afficher.",
     "Un bon écran SDR arrive à peine à huit ou neuf stops.",
     "La scène en a quatorze.",
     "Donc, quelque part entre le monde et votre écran, la plage doit rétrécir.",
     "Ce rétrécissement s'appelle la compression de plage dynamique.",
     "Mal faite, les ombres s'écrasent vers le noir et les hautes lumières brûlent vers le blanc.",
     "Bien faite, tout survit, simplement plus rapproché."],
    ["L'outil le plus ancien pour cette compression, c'est le gamma.",
     "Le gamma est une loi de puissance : V sortie égale A fois V entrée, élevé à la puissance gamma.",
     "Avec A égal à un, l'entrée et la sortie vivent toutes deux entre zéro et un.",
     "Augmentez la puissance, et les tons moyens et les ombres montent ou descendent, pendant que le noir reste noir et le blanc reste blanc.",
     "Le gamma n'est pas un défaut des anciens écrans.",
     "C'est une courbure délibérée, appliquée exprès."],
    ["Pourquoi courber le signal, au fond ?",
     "Parce que vos yeux font quelque chose de semblable.",
     "La perception humaine de la luminosité suit à peu près une fonction de puissance.",
     "Vous êtes bien plus sensible aux petites différences dans le noir que dans le clair.",
     "Dans l'ombre, un pas minuscule est évident.",
     "En pleine lumière, le même pas est invisible.",
     "L'encodage gamma dépense donc les bits limités là où vos yeux remarquent, et les économise là où ils ne remarquent pas.",
     "Sans lui, les hautes lumières accaparent des bits que personne ne peut voir, et les ombres se désagrègent en bandes visibles."],
    ["Dans l'épisode précédent, nous avons rencontré les fonctions de transfert qui font passer la lumière en nombres, puis en sens inverse.",
     "Le gamma est la fonction de transfert du monde SDR.",
     "La norme d'affichage de référence, BT.1886, définit le côté écran comme une loi de puissance pure, avec un gamma de deux virgule quatre.",
     "Ce nombre n'est pas un hasard : il approxime la réponse des anciens tubes CRT autour desquels tous les premiers écrans ont été construits.",
     "Chaque écran SDR que vous possédez est étalonné par rapport à elle."],
    ["Le tone mapping est la compression moderne, plus intelligente.",
     "Au lieu d'une seule courbe fixe pour tout, il fait correspondre une scène à grande plage dynamique à la plage limitée d'un écran, scène par scène.",
     "Le but n'est pas seulement de faire entrer les nombres.",
     "C'est de préserver le détail et l'apparence des couleurs de l'original : la texture dans les nuages, les visages dans l'ombre.",
     "Et il protège la marge des hautes lumières, la partie la plus lumineuse de la scène, en l'arrondissant en douceur au lieu de l'écrêter à plat vers le blanc."],
    ["Ce roulement en douceur a un nom, et son jumeau du bas aussi.",
     "Les courbes filmiques empruntent leur anatomie au film.",
     "L'extrémité haute de la courbe, c'est l'épaule : au lieu de filer droit vers le plafond et d'écrêter, elle s'incurve et comprime les hautes lumières les plus éclatantes.",
     "L'extrémité basse, c'est le pied : il s'aplatit graduellement et comprime les ombres les plus profondes au lieu de les faire tomber d'une falaise.",
     "Le milieu reste droit, donc les tons moyens gardent leur contraste normal.",
     "Et c'est ainsi qu'on atteint plus de stops.",
     "Les stops au-delà de la plage de l'écran ne sont pas jetés — ils sont compressés dans le pied et dans l'épaule, plusieurs stops de hautes lumières pliés dans le roulement.",
     "Ils gardent moins de séparation que les tons moyens, mais ils survivent.",
     "La douceur plutôt que la disparition."],
]

ES = [
    ["El rango dinámico es una proporción: el valor más grande que un sistema puede manejar, dividido por el más pequeño.",
     "Para la luz, solemos contarlo en pasos.",
     "Un paso es una duplicación de la luz.",
     "Dos pasos, cuatro veces más.",
     "Diez pasos, unas mil veces más.",
     "Una escena real al atardecer puede contener catorce pasos o más, desde la sombra profunda hasta el cielo brillante.",
     "Esa brecha, entre lo más brillante y lo más oscuro, es el rango en el que todo lo demás tiene que caber."],
    ["Aquí está el problema.",
     "Las cámaras pueden capturar todo eso, y los archivos pueden guardarlo — pero una pantalla SDR no puede mostrarlo todo.",
     "Una buena pantalla SDR apenas llega a ocho o nueve pasos.",
     "La escena tiene catorce.",
     "Así que, en algún punto entre el mundo y tu pantalla, el rango tiene que encogerse.",
     "Ese encogimiento se llama compresión de rango dinámico.",
     "Mal hecha, las sombras se aplastan al negro y las luces altas se queman al blanco.",
     "Bien hecha, todo sobrevive, solo que más junto."],
    ["La herramienta más antigua para esa compresión es el gamma.",
     "El gamma es una ley de potencia: V salida es igual a A por V entrada, elevado a la potencia gamma.",
     "Con A igual a uno, la entrada y la salida viven ambas entre cero y uno.",
     "Sube la potencia y los tonos medios y las sombras se levantan o se hunden, mientras el negro sigue negro y el blanco sigue blanco.",
     "El gamma no es un defecto de las pantallas antiguas.",
     "Es una curvatura deliberada, aplicada a propósito."],
    ["¿Por qué curvar la señal, en primer lugar?",
     "Porque tus ojos hacen algo parecido.",
     "La percepción humana del brillo sigue aproximadamente una función de potencia.",
     "Eres mucho más sensible a las pequeñas diferencias en la oscuridad que en la claridad.",
     "En la sombra, un paso diminuto es evidente.",
     "En luz brillante, el mismo paso es invisible.",
     "Así que la codificación gamma gasta los bits limitados donde tus ojos notan, y los ahorra donde no notan.",
     "Sin ella, las luces altas acaparan bits que nadie puede ver, y las sombras se deshacen en bandas visibles."],
    ["En el episodio anterior conocimos las funciones de transferencia que convierten la luz en números y de vuelta.",
     "El gamma es la función de transferencia del mundo SDR.",
     "El estándar de pantalla de referencia, BT.1886, define el lado de la pantalla como una ley de potencia pura, con un gamma de dos coma cuatro.",
     "Ese número no es casualidad: aproxima la respuesta de los viejos tubos CRT alrededor de los cuales se construyó cada pantalla temprana.",
     "Cada pantalla SDR que tienes se calibra contra él."],
    ["El mapeo tonal es la compresión moderna, más inteligente.",
     "En lugar de una curva fija para todo, asigna una escena de alto rango dinámico al rango limitado de una pantalla, escena por escena.",
     "El objetivo no es solo hacer caber los números.",
     "Es preservar el detalle y la apariencia del color del original: textura en las nubes, rostros en la sombra.",
     "Y protege el margen de las luces altas, la parte más brillante de la escena, atenuándola con suavidad en lugar de recortarla plana al blanco."],
    ["Esa atenuación suave tiene un nombre, y su gemela de abajo también.",
     "Las curvas fílmicas toman su anatomía del cine.",
     "El extremo alto de la curva es el hombro: en lugar de correr recto hacia el techo y recortar, se dobla y comprime las luces altas más brillantes.",
     "El extremo bajo es el pie: se aplana gradualmente y comprime las sombras más profundas en lugar de dejarlas caer por un precipicio.",
     "El centro permanece recto, así que los tonos medios mantienen su contraste normal.",
     "Y así es como se alcanzan más stops.",
     "Los stops más allá del rango de la pantalla no se tiran — se comprimen dentro del pie y del hombro, varios stops de luz alta plegados en la atenuación.",
     "Llevan menos separación que los tonos medios, pero sobreviven.",
     "Lo suave vence a lo perdido."],
]

IT = [
    ["La gamma dinamica è un rapporto: il valore più grande che un sistema può gestire, diviso per il più piccolo.",
     "Per la luce, di solito la contiamo in stop.",
     "Uno stop è un raddoppio della luce.",
     "Due stop, quattro volte tanto.",
     "Dieci stop, circa mille volte tanto.",
     "Una scena reale al tramonto può contenere quattordici stop o più, dall'ombra profonda al cielo luminoso.",
     "Quel divario, tra il più luminoso e il più scuro, è l'intervallo in cui tutto il resto deve entrare."],
    ["Ecco il problema.",
     "Le fotocamere possono catturare tutto questo, e i file possono conservarlo — ma uno schermo SDR non può mostrarlo tutto.",
     "Un buon schermo SDR arriva a malapena a otto o nove stop.",
     "La scena ne ha quattordici.",
     "Quindi, da qualche parte tra il mondo e il tuo schermo, l'intervallo deve restringersi.",
     "Quel restringimento si chiama compressione della gamma dinamica.",
     "Fatta male, le ombre si schiacciano sul nero e le alte luci bruciano sul bianco.",
     "Fatta bene, tutto sopravvive, solo più ravvicinato."],
    ["Lo strumento più antico per quella compressione è il gamma.",
     "Il gamma è una legge di potenza: V uscita uguale A per V ingresso, elevato alla potenza gamma.",
     "Con A uguale a uno, ingresso e uscita vivono entrambi tra zero e uno.",
     "Alza la potenza e i toni medi e le ombre salgono o scendono, mentre il nero resta nero e il bianco resta bianco.",
     "Il gamma non è un difetto dei vecchi schermi.",
     "È una curvatura deliberata, applicata di proposito."],
    ["Perché curvare il segnale, in fondo?",
     "Perché i tuoi occhi fanno qualcosa di simile.",
     "La percezione umana della luminosità segue approssimativamente una funzione di potenza.",
     "Sei molto più sensibile alle piccole differenze nel buio che nella luce.",
     "Nell'ombra, un passo minuscolo è evidente.",
     "In piena luce, lo stesso passo è invisibile.",
     "Quindi la codifica gamma spende i bit limitati dove i tuoi occhi notano, e li risparmia dove non notano.",
     "Senza di essa, le alte luci accaparrano bit che nessuno può vedere, e le ombre si sfaldano in bande visibili."],
    ["Nell'episodio scorso abbiamo incontrato le funzioni di trasferimento che trasformano la luce in numeri e viceversa.",
     "Il gamma è la funzione di trasferimento del mondo SDR.",
     "Lo standard di riferimento per gli schermi, BT.1886, definisce il lato schermo come una pura legge di potenza, con un gamma di due virgola quattro.",
     "Quel numero non è un caso: approssima la risposta dei vecchi tubi CRT attorno ai quali fu costruito ogni primo schermo.",
     "Ogni schermo SDR che possiedi è calibrato su di esso."],
    ["La mappatura tonale è la compressione moderna, più intelligente.",
     "Invece di una curva fissa per tutto, mappa una scena ad alta gamma dinamica nell'intervallo limitato di uno schermo, scena per scena.",
     "L'obiettivo non è solo far entrare i numeri.",
     "È preservare il dettaglio e l'aspetto dei colori dell'originale: la texture nelle nuvole, i volti nell'ombra.",
     "E protegge il margine delle alte luci, la parte più luminosa della scena, attenuandola dolcemente invece di tagliarla piatta sul bianco."],
    ["Quell'attenuazione dolce ha un nome, e anche la sua gemella in basso.",
     "Le curve filmiche prendono la loro anatomia dalla pellicola.",
     "L'estremità alta della curva è la spalla: invece di correre dritta verso il soffitto e tagliare, si piega e comprime le alte luci più luminose.",
     "L'estremità bassa è il piede: si appiattisce gradualmente e comprime le ombre più profonde invece di farle cadere da una scogliera.",
     "Il centro resta dritto, così i toni medi mantengono il loro contrasto normale.",
     "Ed è così che si raggiungono più stop.",
     "Gli stop oltre l'intervallo dello schermo non vengono buttati via — vengono compressi nel piede e nella spalla, diversi stop di alte luci piegati nell'attenuazione.",
     "Portano meno separazione dei toni medi, ma sopravvivono.",
     "La dolcezza batte la scomparsa."],
]

PT_BR = [
 [
  "O alcance dinâmico é uma razão: o maior valor que um sistema consegue tratar, dividido pelo menor.",
  "Para a luz, costumamos contá-lo em stops.",
  "Um stop é uma duplicação da luz.",
  "Dois stops, quatro vezes mais.",
  "Dez stops, cerca de mil vezes mais.",
  "Uma cena real ao pôr do sol pode conter catorze stops ou mais, da sombra profunda ao céu brilhante.",
  "Essa distância, entre o mais brilhante e o mais escuro, é o intervalo onde tudo o resto tem de caber."
 ],
 [
  "Aqui está o problema.",
  "As câmeras podem capturar tudo isso, e os arquivos podem guardá-lo — mas uma tela SDR não pode mostrar tudo isso.",
  "Uma boa tela SDR chega, no máximo, a oito ou nove stops.",
  "A cena tem catorze.",
  "Então, em algum ponto entre o mundo e a sua tela, o intervalo tem de encolher.",
  "Esse encolhimento chama-se compressão de alcance dinâmico.",
  "Mal feita, as sombras esmagam para o preto e os realces estouram para o branco.",
  "Bem feita, tudo sobrevive, apenas mais próximo."
 ],
 [
  "A ferramenta mais antiga para essa compressão é o gama.",
  "O gama é uma lei de potência: V saída igual a A vezes V entrada, elevado à potência gama.",
  "Com A igual a um, a entrada e a saída vivem ambas entre zero e um.",
  "Aumente a potência e os tons médios e as sombras sobem ou descem, enquanto o preto continua preto e o branco continua branco.",
  "O gama não é um defeito das telas antigas.",
  "É uma curvatura deliberada, aplicada de propósito."
 ],
 [
  "Por que curvar o sinal, afinal?",
  "Porque os seus olhos fazem algo parecido.",
  "A percepção humana do brilho segue aproximadamente uma função de potência.",
  "Você é muito mais sensível a pequenas diferenças no escuro do que no claro.",
  "Na sombra, um passo minúsculo é óbvio.",
  "Em luz brilhante, o mesmo passo é invisível.",
  "Então a codificação gama gasta os bits limitados onde os seus olhos reparam, e poupa-os onde não reparam.",
  "Sem ela, os realces acumulam bits que ninguém consegue ver, e as sombras desfazem-se em bandas visíveis."
 ],
 [
  "No episódio anterior, conhecemos as funções de transferência que transformam luz em números e de volta.",
  "O gama é a função de transferência do mundo SDR.",
  "O padrão de exibição de referência, BT.1886, define o lado da tela como uma lei de potência pura, com um gama de dois vírgula quatro.",
  "Esse número não é acidente: ele aproxima a resposta dos antigos tubos CRT em torno dos quais cada tela inicial foi construída.",
  "Cada tela SDR que você tem é calibrada em relação a ele."
 ],
 [
  "O mapeamento tonal é a compressão moderna, mais inteligente.",
  "Em vez de uma curva fixa para tudo, ele mapeia uma cena de alto alcance dinâmico para o intervalo limitado de uma tela, cena por cena.",
  "O objetivo não é apenas fazer caber os números.",
  "É preservar o detalhe e a aparência da cor do original: textura nas nuvens, rostos na sombra.",
  "E ele protege a margem dos realces, a parte mais brilhante da cena, suavizando-a em vez de a cortar plana para o branco."
 ],
 [
  "Essa suavização delicada tem um nome, e a sua gêmea de baixo também.",
  "As curvas fílmicas tomam a sua anatomia do filme.",
  "A extremidade alta da curva é o ombro: em vez de correr reta até o teto e cortar, ela se dobra e comprime os realces mais brilhantes.",
  "A extremidade baixa é o pé: ele se achata gradualmente e comprime as sombras mais profundas em vez de as deixar cair de um penhasco.",
  "O meio permanece reto, então os tons médios mantêm o seu contraste normal.",
  "E é assim que se alcançam mais stops.",
  "Os stops além do intervalo da tela não são jogados fora — são comprimidos para dentro do pé e do ombro, vários stops de realce dobrados na suavização.",
  "Eles carregam menos separação do que os tons médios, mas sobrevivem.",
  "O suave vence o perdido."
 ]
]

PT_PT = [
 [
  "O alcance dinâmico é uma razão: o maior valor que um sistema consegue tratar, dividido pelo menor.",
  "Para a luz, costumamos contá-lo em stops.",
  "Um stop é uma duplicação da luz.",
  "Dois stops, quatro vezes mais.",
  "Dez stops, cerca de mil vezes mais.",
  "Uma cena real ao pôr do sol pode conter catorze stops ou mais, da sombra profunda ao céu brilhante.",
  "Essa distância, entre o mais brilhante e o mais escuro, é o intervalo onde tudo o resto tem de caber."
 ],
 [
  "Aqui está o problema.",
  "As câmaras podem capturar tudo isso, e os ficheiros podem guardá-lo — mas um ecrã SDR não pode mostrar tudo isso.",
  "Um bom ecrã SDR chega, no máximo, a oito ou nove stops.",
  "A cena tem catorze.",
  "Então, em algum ponto entre o mundo e o ecrã, o intervalo tem de encolher.",
  "Esse encolhimento chama-se compressão de alcance dinâmico.",
  "Mal feita, as sombras esmagam para o preto e os realces estouram para o branco.",
  "Bem feita, tudo sobrevive, apenas mais próximo."
 ],
 [
  "A ferramenta mais antiga para essa compressão é o gama.",
  "O gama é uma lei de potência: V saída igual a A vezes V entrada, elevado à potência gama.",
  "Com A igual a um, a entrada e a saída vivem ambas entre zero e um.",
  "Aumente a potência e os tons médios e as sombras sobem ou descem, enquanto o preto continua preto e o branco continua branco.",
  "O gama não é um defeito dos ecrãs antigos.",
  "É uma curvatura deliberada, aplicada de propósito."
 ],
 [
  "Porque curvar o sinal, afinal?",
  "Porque os nossos olhos fazem algo parecido.",
  "A perceção humana do brilho segue aproximadamente uma função de potência.",
  "Somos muito mais sensíveis a pequenas diferenças no escuro do que no claro.",
  "Na sombra, um passo minúsculo é óbvio.",
  "Em luz brilhante, o mesmo passo é invisível.",
  "Então a codificação gama gasta os bits limitados onde os nossos olhos reparam, e poupa-os onde não reparam.",
  "Sem ela, os realces acumulam bits que ninguém consegue ver, e as sombras desfazem-se em bandas visíveis."
 ],
 [
  "No episódio anterior, conhecemos as funções de transferência que transformam luz em números e de volta.",
  "O gama é a função de transferência do mundo SDR.",
  "O padrão de exibição de referência, BT.1886, define o lado do ecrã como uma lei de potência pura, com um gama de dois vírgula quatro.",
  "Esse número não é um acidente: ele aproxima a resposta dos antigos tubos CRT em torno dos quais cada ecrã inicial foi construído.",
  "Cada ecrã SDR é calibrado em relação a ele."
 ],
 [
  "O mapeamento tonal é a compressão moderna, mais inteligente.",
  "Em vez de uma curva fixa para tudo, ele mapeia uma cena de alto alcance dinâmico para o intervalo limitado de um ecrã, cena por cena.",
  "O objetivo não é apenas fazer caber os números.",
  "É preservar o detalhe e a aparência da cor do original: textura nas nuvens, rostos na sombra.",
  "E ele protege a margem dos realces, a parte mais brilhante da cena, ao suavizá-la em vez de a cortar plana para o branco."
 ],
 [
  "Essa suavização delicada tem um nome, e a sua gémea de baixo também.",
  "As curvas fílmicas tomam a sua anatomia do filme.",
  "A extremidade alta da curva é o ombro: em vez de correr reta até ao teto e cortar, ela dobra-se e comprime os realces mais brilhantes.",
  "A extremidade baixa é o pé: ele achata-se gradualmente e comprime as sombras mais profundas em vez de as deixar cair de um penhasco.",
  "O meio permanece reto, então os tons médios mantêm o seu contraste normal.",
  "E é assim que se alcançam mais stops.",
  "Os stops além do intervalo do ecrã não são deitados fora — são comprimidos para dentro do pé e do ombro, vários stops de realce dobrados na suavização.",
  "Eles carregam menos separação do que os tons médios, mas sobrevivem.",
  "O suave vence o perdido."
 ]
]

ZH = [
    ["动态范围是一个比值：一个系统能处理的最大值，除以最小值。",
     "对于光，我们通常用档来数它。",
     "一档就是光线翻一倍。",
     "两档，就是四倍。",
     "十档，大约是一千倍。",
     "日落时分的一个真实场景可以包含十四档甚至更多，从深深的阴影一直到明亮的天空。",
     "最亮和最暗之间的这个差距，就是其他一切都必须装进去的范围。"],
    ["问题就在这里。",
     "相机可以捕捉这一切，文件可以保存这一切 — 但 SDR 屏幕无法全部显示这一切。",
     "一块好的 SDR 显示器最多也就能做到八档或九档。",
     "而场景有十四档。",
     "所以，在世界和你的屏幕之间的某个地方，这个范围必须缩小。",
     "这种缩小就叫做动态范围压缩。",
     "做得不好，阴影会压成一片黑，高光会冲成一片白。",
     "做得好，一切都保留下来，只是靠得更近了。"],
    ["实现这种压缩最古老的工具就是伽马。",
     "伽马是一条幂律：V 输出等于 A 乘以 V 输入，再取伽马次幂。",
     "当 A 等于一时，输入和输出都位于零到一之间。",
     "提高幂次，中间调和阴影就会上升或下沉，而黑色仍然是黑色，白色仍然是白色。",
     "伽马不是老式屏幕的缺陷。",
     "它是一种刻意的弯曲，是有意施加的。"],
    ["为什么要弯曲信号呢？",
     "因为你的眼睛做的正是类似的事情。",
     "人类对亮度的感知大致遵循一条幂函数。",
     "你对暗处微小差别的敏感度，远远高于亮处。",
     "在阴影里，一个微小的台阶非常明显。",
     "在明亮的光线下，同样的台阶却看不见。",
     "所以伽马编码把有限的比特花在你的眼睛能察觉的地方，在察觉不到的地方节省下来。",
     "没有它，高光会霸占没人能看见的比特，而阴影会碎成看得见的色带。"],
    ["上一集我们认识了传递函数，它把光变成数字，再变回来。",
     "伽马就是 SDR 世界的传递函数。",
     "参考显示标准 BT.1886 把显示端定义为一条纯粹的幂律，伽马值为二点四。",
     "这个数字并非偶然：它近似于老式 CRT 电子管的响应，而最早的每一块显示器都是围绕它建造的。",
     "你拥有的每一块 SDR 屏幕都是按它来校准的。"],
    ["色调映射是现代的、更聪明的压缩方式。",
     "它不为一切使用一条固定的曲线，而是逐个场景地把高动态范围场景映射到显示器有限的范围内。",
     "目标不仅仅是把数字装进去。",
     "而是要保留原始画面的细节和色彩外观：云层中的纹理，阴影中的面孔。",
     "它还保护高光余量，也就是场景中最亮的部分，让它平缓地滚降，而不是平平地剪切成白色。"],
    ["那个平缓的滚降有一个名字，它在底部的孪生兄弟也有。",
     "胶片曲线的解剖结构借自胶片本身。",
     "曲线的顶端是肩部：它不再笔直地冲向天花板然后剪切，而是弯曲下来，压缩最亮的高光。",
     "曲线的底端是趾部：它逐渐变平，压缩最深的阴影，而不是让它们掉下悬崖。",
     "中间保持笔直，所以中间调保持正常的对比度。",
     "这就是我们能达到更多档位的方法。",
     "显示范围之外的档位没有被丢弃——它们被挤进趾部和肩部，好几档高光被折进滚降之中。",
     "它们的分离度不如中间调，但它们活了下来。",
     "温柔胜过消失。"],
]

PA = [
    ["ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਇੱਕ ਅਨੁਪਾਤ ਹੈ: ਸਭ ਤੋਂ ਵੱਡਾ ਮੁੱਲ ਜੋ ਕੋਈ ਸਿਸਟਮ ਸੰਭਾਲ ਸਕਦਾ ਹੈ, ਸਭ ਤੋਂ ਛੋਟੇ ਨਾਲ ਵੰਡਿਆ ਹੋਇਆ।",
     "ਰੌਸ਼ਨੀ ਲਈ, ਅਸੀਂ ਆਮ ਤੌਰ 'ਤੇ ਇਸਨੂੰ ਸਟਾਪਾਂ ਵਿੱਚ ਗਿਣਦੇ ਹਾਂ।",
     "ਇੱਕ ਸਟਾਪ ਰੌਸ਼ਨੀ ਦਾ ਦੁੱਗਣਾ ਹੋਣਾ ਹੈ।",
     "ਦੋ ਸਟਾਪ, ਚਾਰ ਗੁਣਾ ਜ਼ਿਆਦਾ।",
     "ਦਸ ਸਟਾਪ, ਲਗਭਗ ਹਜ਼ਾਰ ਗੁਣਾ।",
     "ਸੂਰਜ ਡੁੱਬਣ ਵੇਲੇ ਇੱਕ ਅਸਲੀ ਦ੍ਰਿਸ਼ ਚੌਦਾਂ ਸਟਾਪ ਜਾਂ ਵੱਧ ਰੱਖ ਸਕਦਾ ਹੈ, ਗੂੜ੍ਹੀ ਛਾਂ ਤੋਂ ਲੈ ਕੇ ਚਮਕਦਾਰ ਅਸਮਾਨ ਤੱਕ।",
     "ਉਹ ਪਾੜਾ, ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਅਤੇ ਸਭ ਤੋਂ ਹਨੇਰੇ ਵਿਚਕਾਰ, ਉਹੀ ਰੇਂਜ ਹੈ ਜਿਸ ਵਿੱਚ ਬਾਕੀ ਸਭ ਕੁਝ ਫਿੱਟ ਹੋਣਾ ਹੈ।"],
    ["ਸਮੱਸਿਆ ਇਹ ਹੈ।",
     "ਕੈਮਰੇ ਇਹ ਸਭ ਕੁਝ ਕੈਪਚਰ ਕਰ ਸਕਦੇ ਹਨ, ਅਤੇ ਫ਼ਾਈਲਾਂ ਇਸਨੂੰ ਸੰਭਾਲ ਸਕਦੀਆਂ ਹਨ — ਪਰ ਇੱਕ SDR ਸਕ੍ਰੀਨ ਇਹ ਸਭ ਕੁਝ ਨਹੀਂ ਦਿਖਾ ਸਕਦੀ।",
     "ਇੱਕ ਚੰਗੀ SDR ਡਿਸਪਲੇ ਵੱਧ ਤੋਂ ਵੱਧ ਅੱਠ ਜਾਂ ਨੌਂ ਸਟਾਪ ਸੰਭਾਲ ਸਕਦੀ ਹੈ।",
     "ਦ੍ਰਿਸ਼ ਕੋਲ ਚੌਦਾਂ ਹਨ।",
     "ਇਸ ਲਈ ਦੁਨੀਆ ਅਤੇ ਤੁਹਾਡੀ ਸਕ੍ਰੀਨ ਵਿਚਕਾਰ ਕਿਤੇ ਨਾ ਕਿਤੇ, ਰੇਂਜ ਨੂੰ ਸੁੰਗੜਨਾ ਪੈਂਦਾ ਹੈ।",
     "ਉਸ ਸੁੰਗੜਨ ਨੂੰ ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਕੰਪ੍ਰੈਸ਼ਨ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।",
     "ਮਾੜੇ ਤਰੀਕੇ ਨਾਲ ਕੀਤਾ ਜਾਵੇ ਤਾਂ ਛਾਵਾਂ ਕਾਲੇ ਵਿੱਚ ਕੁਚਲ ਜਾਂਦੀਆਂ ਹਨ ਅਤੇ ਹਾਈਲਾਈਟਸ ਚਿੱਟੇ ਵਿੱਚ ਉੱਡ ਜਾਂਦੀਆਂ ਹਨ।",
     "ਚੰਗੇ ਤਰੀਕੇ ਨਾਲ ਕੀਤਾ ਜਾਵੇ ਤਾਂ ਸਭ ਕੁਝ ਬਚ ਜਾਂਦਾ ਹੈ, ਬਸ ਇੱਕ ਦੂਜੇ ਦੇ ਨੇੜੇ।"],
    ["ਉਸ ਸੁੰਗੜਨ ਲਈ ਸਭ ਤੋਂ ਪੁਰਾਣਾ ਸਾਧਨ ਗਾਮਾ ਹੈ।",
     "ਗਾਮਾ ਇੱਕ ਪਾਵਰ ਲਾਅ ਹੈ: V ਆਊਟ ਬਰਾਬਰ A ਗੁਣਾ V ਇਨ, ਗਾਮਾ ਦੀ ਪਾਵਰ ਤੱਕ ਚੁੱਕਿਆ ਹੋਇਆ।",
     "A ਦੇ ਇੱਕ ਬਰਾਬਰ ਹੋਣ ਨਾਲ, ਇਨਪੁੱਟ ਅਤੇ ਆਊਟਪੁੱਟ ਦੋਵੇਂ ਜ਼ੀਰੋ ਅਤੇ ਇੱਕ ਵਿਚਕਾਰ ਰਹਿੰਦੇ ਹਨ।",
     "ਪਾਵਰ ਵਧਾਓ, ਅਤੇ ਮਿਡਟੋਨ ਅਤੇ ਛਾਵਾਂ ਉੱਠਦੀਆਂ ਜਾਂ ਡੁੱਬਦੀਆਂ ਹਨ, ਜਦਕਿ ਕਾਲਾ ਕਾਲਾ ਹੀ ਰਹਿੰਦਾ ਹੈ ਅਤੇ ਚਿੱਟਾ ਚਿੱਟਾ ਹੀ।",
     "ਗਾਮਾ ਪੁਰਾਣੀਆਂ ਸਕ੍ਰੀਨਾਂ ਦੀ ਕੋਈ ਖ਼ਾਮੀ ਨਹੀਂ ਹੈ।",
     "ਇਹ ਇੱਕ ਜਾਣ-ਬੁੱਝ ਕੇ ਕੀਤਾ ਮੋੜ ਹੈ, ਮਕਸਦ ਨਾਲ ਲਾਗੂ ਕੀਤਾ ਗਿਆ।"],
    ["ਸਿਗਨਲ ਨੂੰ ਮੋੜਨਾ ਹੀ ਕਿਉਂ?",
     "ਕਿਉਂਕਿ ਤੁਹਾਡੀਆਂ ਅੱਖਾਂ ਵੀ ਕੁਝ ਅਜਿਹਾ ਹੀ ਕਰਦੀਆਂ ਹਨ।",
     "ਮਨੁੱਖੀ ਚਮਕ ਧਾਰਨਾ ਲਗਭਗ ਇੱਕ ਪਾਵਰ ਫੰਕਸ਼ਨ ਦੀ ਪਾਲਣਾ ਕਰਦੀ ਹੈ।",
     "ਤੁਸੀਂ ਚਮਕਦਾਰ ਹਿੱਸੇ ਦੇ ਮੁਕਾਬਲੇ ਹਨੇਰੇ ਵਿੱਚ ਛੋਟੇ ਫ਼ਰਕਾਂ ਪ੍ਰਤੀ ਕਿਤੇ ਜ਼ਿਆਦਾ ਸੰਵੇਦਨਸ਼ੀਲ ਹੋ।",
     "ਛਾਂ ਵਿੱਚ, ਇੱਕ ਛੋਟਾ ਜਿਹਾ ਕਦਮ ਸਪਸ਼ਟ ਦਿਖਦਾ ਹੈ।",
     "ਚਮਕਦਾਰ ਰੌਸ਼ਨੀ ਵਿੱਚ, ਉਹੀ ਕਦਮ ਅਦਿੱਖ ਹੁੰਦਾ ਹੈ।",
     "ਇਸ ਲਈ ਗਾਮਾ ਏਨਕੋਡਿੰਗ ਸੀਮਤ ਬਿੱਟ ਉੱਥੇ ਖਰਚ ਕਰਦੀ ਹੈ ਜਿੱਥੇ ਤੁਹਾਡੀਆਂ ਅੱਖਾਂ ਧਿਆਨ ਦਿੰਦੀਆਂ ਹਨ, ਅਤੇ ਉੱਥੇ ਬਚਾਉਂਦੀ ਹੈ ਜਿੱਥੇ ਨਹੀਂ ਦਿੰਦੀਆਂ।",
     "ਇਸ ਤੋਂ ਬਿਨਾਂ, ਹਾਈਲਾਈਟਸ ਉਹ ਬਿੱਟ ਹੜੱਪ ਜਾਂਦੀਆਂ ਹਨ ਜੋ ਕੋਈ ਵੇਖ ਨਹੀਂ ਸਕਦਾ, ਅਤੇ ਛਾਵਾਂ ਦਿਖਾਈ ਦੇਣ ਵਾਲੀਆਂ ਪੱਟੀਆਂ ਵਿੱਚ ਟੁੱਟ ਜਾਂਦੀਆਂ ਹਨ।"],
    ["ਪਿਛਲੇ ਐਪੀਸੋਡ ਵਿੱਚ ਅਸੀਂ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨਾਂ ਨੂੰ ਮਿਲੇ ਸੀ ਜੋ ਰੌਸ਼ਨੀ ਨੂੰ ਨੰਬਰਾਂ ਵਿੱਚ ਅਤੇ ਵਾਪਸ ਲੈ ਜਾਂਦੇ ਹਨ।",
     "ਗਾਮਾ SDR ਦੁਨੀਆ ਦਾ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ ਹੈ।",
     "ਹਵਾਲਾ ਡਿਸਪਲੇ ਮਿਆਰ, BT.1886, ਡਿਸਪਲੇ ਵਾਲੇ ਪਾਸੇ ਨੂੰ ਇੱਕ ਸ਼ੁੱਧ ਪਾਵਰ ਲਾਅ ਵਜੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ, ਜਿਸਦਾ ਗਾਮਾ ਦੋ ਪੁਆਇੰਟ ਚਾਰ ਹੈ।",
     "ਉਹ ਨੰਬਰ ਕੋਈ ਇਤਫ਼ਾਕ ਨਹੀਂ ਹੈ: ਇਹ ਪੁਰਾਣੀਆਂ CRT ਟਿਊਬਾਂ ਦੇ ਜਵਾਬ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਉਂਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਹਰ ਸ਼ੁਰੂਆਤੀ ਡਿਸਪਲੇ ਬਣਾਈ ਗਈ ਸੀ।",
     "ਤੁਹਾਡੀ ਹਰ SDR ਸਕ੍ਰੀਨ ਇਸਦੇ ਮੁਕਾਬਲੇ ਗ੍ਰੇਡ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।"],
    ["ਟੋਨ ਮੈਪਿੰਗ ਆਧੁਨਿਕ, ਹੋਰ ਸਮਾਰਟ ਸੁੰਗੜਨ ਹੈ।",
     "ਹਰ ਚੀਜ਼ ਲਈ ਇੱਕ ਸਥਿਰ ਕਰਵ ਦੀ ਬਜਾਏ, ਇਹ ਇੱਕ ਉੱਚ ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਦ੍ਰਿਸ਼ ਨੂੰ ਡਿਸਪਲੇ ਦੀ ਸੀਮਤ ਰੇਂਜ ਵਿੱਚ ਮੈਪ ਕਰਦੀ ਹੈ, ਦ੍ਰਿਸ਼ ਦਰ ਦ੍ਰਿਸ਼।",
     "ਟੀਚਾ ਸਿਰਫ਼ ਨੰਬਰਾਂ ਨੂੰ ਫਿੱਟ ਕਰਨਾ ਨਹੀਂ ਹੈ।",
     "ਇਹ ਮੂਲ ਦੇ ਵੇਰਵੇ ਅਤੇ ਰੰਗ ਦਿੱਖ ਨੂੰ ਸੰਭਾਲਣਾ ਹੈ: ਬੱਦਲਾਂ ਵਿੱਚ ਬਣਤਰ, ਛਾਂ ਵਿੱਚ ਚਿਹਰੇ।",
     "ਅਤੇ ਇਹ ਹਾਈਲਾਈਟ ਹੈੱਡਰੂਮ ਦੀ ਰੱਖਿਆ ਕਰਦੀ ਹੈ, ਦ੍ਰਿਸ਼ ਦਾ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਹਿੱਸਾ, ਇਸਨੂੰ ਚਿੱਟੇ ਵਿੱਚ ਸਮਤਲ ਕਲਿੱਪ ਕਰਨ ਦੀ ਬਜਾਏ ਨਰਮੀ ਨਾਲ ਰੋਲ ਕਰਦੀ ਹੈ।"],
    ["ਉਸ ਨਰਮ ਰੋਲ-ਆਫ਼ ਦਾ ਇੱਕ ਨਾਮ ਹੈ, ਅਤੇ ਹੇਠਾਂ ਵਾਲੇ ਉਸਦੇ ਜੁੜਵਾਂ ਦਾ ਵੀ।",
     "ਫ਼ਿਲਮਿਕ ਕਰਵ ਆਪਣੀ ਬਣਤਰ ਫ਼ਿਲਮ ਤੋਂ ਉਧਾਰ ਲੈਂਦੀਆਂ ਹਨ।",
     "ਕਰਵ ਦਾ ਉੱਪਰਲਾ ਸਿਰਾ ਸ਼ੋਲਡਰ ਹੈ: ਛੱਤ ਵੱਲ ਸਿੱਧਾ ਦੌੜ ਕੇ ਕਲਿੱਪ ਹੋਣ ਦੀ ਬਜਾਏ, ਇਹ ਮੁੜਦੀ ਹੈ ਅਤੇ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਹਾਈਲਾਈਟਾਂ ਨੂੰ ਸੰਕੁਚਿਤ ਕਰਦੀ ਹੈ।",
     "ਹੇਠਲਾ ਸਿਰਾ ਟੋ ਹੈ: ਇਹ ਹੌਲੀ-ਹੌਲੀ ਸਮਤਲ ਹੁੰਦਾ ਹੈ ਅਤੇ ਸਭ ਤੋਂ ਡੂੰਘੀਆਂ ਛਾਂਵਾਂ ਨੂੰ ਖੜੀ ਚਟਾਨ ਤੋਂ ਸੁੱਟਣ ਦੀ ਬਜਾਏ ਸੰਕੁਚਿਤ ਕਰਦਾ ਹੈ।",
     "ਵਿਚਕਾਰਲਾ ਹਿੱਸਾ ਸਿੱਧਾ ਰਹਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਮਿਡ-ਟੋਨ ਆਪਣਾ ਆਮ ਕੰਟਰਾਸਟ ਬਣਾਈ ਰੱਖਦੇ ਹਨ।",
     "ਅਤੇ ਇਸੇ ਤਰ੍ਹਾਂ ਤੁਸੀਂ ਹੋਰ ਸਟਾਪਾਂ ਤੱਕ ਪਹੁੰਚਦੇ ਹੋ।",
     "ਡਿਸਪਲੇ ਦੀ ਰੇਂਜ ਤੋਂ ਪਰੇ ਦੇ ਸਟਾਪ ਸੁੱਟੇ ਨਹੀਂ ਜਾਂਦੇ — ਉਹ ਟੋ ਅਤੇ ਸ਼ੋਲਡਰ ਵਿੱਚ ਨਿਚੋੜੇ ਜਾਂਦੇ ਹਨ, ਹਾਈਲਾਈਟ ਦੇ ਕਈ ਸਟਾਪ ਰੋਲ-ਆਫ਼ ਵਿੱਚ ਮੁੜੇ ਹੋਏ।",
     "ਉਹ ਮਿਡ-ਟੋਨਾਂ ਨਾਲੋਂ ਘੱਟ ਵੱਖਰਾਪਣ ਰੱਖਦੇ ਹਨ, ਪਰ ਉਹ ਬਚ ਜਾਂਦੇ ਹਨ।",
     "ਨਰਮੀ, ਖ਼ਤਮ ਹੋਣ ਨੂੰ ਹਰਾਉਂਦੀ ਹੈ।"],
]

HI = [
    ["डायनामिक रेंज एक अनुपात है: सबसे बड़ा मान जो कोई सिस्टम संभाल सकता है, सबसे छोटे से विभाजित।",
     "प्रकाश के लिए, हम आमतौर पर इसे स्टॉप्स में गिनते हैं।",
     "एक स्टॉप प्रकाश का दोगुना होना है।",
     "दो स्टॉप, चार गुना अधिक।",
     "दस स्टॉप, लगभग एक हज़ार गुना।",
     "सूर्यास्त के समय का एक वास्तविक दृश्य चौदह स्टॉप या उससे अधिक समेट सकता है, गहरी छाया से लेकर चमकीले आकाश तक।",
     "वह अंतर, सबसे चमकीले और सबसे अंधेरे के बीच, वह रेंज है जिसमें बाकी सब कुछ समाना होता है।"],
    ["समस्या यह है।",
     "कैमरे वह सब कैप्चर कर सकते हैं, और फ़ाइलें उसे रख सकती हैं — लेकिन एक SDR स्क्रीन वह सब नहीं दिखा सकती।",
     "एक अच्छा SDR डिस्प्ले आठ या नौ स्टॉप तक संभाल सकता है।",
     "दृश्य में चौदह हैं।",
     "तो दुनिया और आपकी स्क्रीन के बीच कहीं न कहीं, रेंज को सिकुड़ना पड़ता है।",
     "उस सिकुड़न को डायनामिक रेंज कंप्रेशन कहते हैं।",
     "बुरी तरह किया जाए, तो छायाएँ काले में कुचल जाती हैं और हाइलाइट्स सफ़ेद में उड़ जाते हैं।",
     "अच्छी तरह किया जाए, तो सब कुछ बच जाता है, बस एक-दूसरे के और पास।"],
    ["उस संकुचन के लिए सबसे पुराना साधन गैमा है।",
     "गैमा एक घात नियम है: V आउट बराबर A गुना V इन, गैमा की घात तक उठाया हुआ।",
     "A के एक के बराबर होने पर, इनपुट और आउटपुट दोनों शून्य और एक के बीच रहते हैं।",
     "घात बढ़ाइए, और मिडटोन व छायाएँ उठती या धँसती हैं, जबकि काला काला ही रहता है और सफ़ेद सफ़ेद ही।",
     "गैमा पुरानी स्क्रीनों की कोई ख़ामी नहीं है।",
     "यह एक जानबूझकर किया गया मोड़ है, उद्देश्य के साथ लगाया गया।"],
    ["सिग्नल को मोड़ना ही क्यों?",
     "क्योंकि आपकी आँखें भी कुछ ऐसा ही करती हैं।",
     "मानव चमक बोध लगभग एक घात फलन का अनुसरण करता है।",
     "आप उजाले की तुलना में अंधेरे के छोटे अंतरों के प्रति कहीं अधिक संवेदनशील हैं।",
     "छाया में, एक छोटा-सा कदम स्पष्ट दिखता है।",
     "तेज़ रोशनी में, वही कदम अदृश्य होता है।",
     "इसलिए गैमा एन्कोडिंग सीमित बिट्स वहाँ खर्च करती है जहाँ आपकी आँखें ध्यान देती हैं, और वहाँ बचाती है जहाँ वे नहीं देतीं।",
     "इसके बिना, हाइलाइट्स वे बिट्स जमा कर लेती हैं जिन्हें कोई देख नहीं सकता, और छायाएँ दिखाई देने वाले बैंडों में बिखर जाती हैं।"],
    ["पिछले एपिसोड में हम उन ट्रांसफ़र फ़ंक्शनों से मिले थे जो प्रकाश को संख्याओं में बदलते हैं और वापस लाते हैं।",
     "गैमा SDR दुनिया का ट्रांसफ़र फ़ंक्शन है।",
     "संदर्भ डिस्प्ले मानक, BT.1886, डिस्प्ले पक्ष को एक शुद्ध घात नियम के रूप में परिभाषित करता है, जिसका गैमा दो दशमलव चार है।",
     "वह संख्या कोई संयोग नहीं है: यह उन पुरानी CRT ट्यूबों की प्रतिक्रिया के निकट है जिनके इर्द-गिर्द हर शुरुआती डिस्प्ले बनाया गया था।",
     "आपकी हर SDR स्क्रीन उसी के आधार पर ग्रेड की जाती है।"],
    ["टोन मैपिंग आधुनिक, अधिक समझदार संकुचन है।",
     "हर चीज़ के लिए एक ही निश्चित वक्र के बजाय, यह एक उच्च डायनामिक रेंज दृश्य को एक डिस्प्ले की सीमित रेंज में बदलती है, दृश्य दर दृश्य।",
     "लक्ष्य केवल संख्याओं को समेटना नहीं है।",
     "लक्ष्य मूल की बारीकी और रंग-रूप को बनाए रखना है: बादलों में बनावट, छाया में चेहरे।",
     "और यह हाइलाइट हेडरूम की, दृश्य के सबसे चमकीले हिस्से की, रक्षा करती है, उसे सफ़ेद में सपाट काटने के बजाय धीरे-धीरे मोड़कर।"],
    ["उस कोमल मोड़ का एक नाम है, और नीचे वाले उसके जुड़वाँ का भी।",
     "फ़िल्मिक वक्र अपनी शारीरिक बनावट फ़िल्म से उधार लेते हैं।",
     "वक्र का ऊपरी सिरा शोल्डर है: छत की ओर सीधे दौड़कर कटने के बजाय, यह मुड़ता है और सबसे चमकीले हाइलाइट्स को संकुचित करता है।",
     "निचला सिरा टो है: यह धीरे-धीरे सपाट होता जाता है, सबसे गहरी छायाओं को किसी खड़ी चट्टान से गिराने के बजाय संकुचित करता है।",
     "बीच का हिस्सा सीधा रहता है, इसलिए मिड-टोन अपना सामान्य कंट्रास्ट बनाए रखते हैं।",
     "और इसी तरह आप अधिक स्टॉप्स तक पहुँचते हैं।",
     "डिस्प्ले की रेंज से परे के स्टॉप फेंके नहीं जाते — वे टो और शोल्डर में सिकोड़े जाते हैं, हाइलाइट के कई स्टॉप मोड़ में तह किए हुए।",
     "उनमें मिड-टोन की तुलना में कम अलगाव होता है, लेकिन वे बच जाते हैं।",
     "कोमलता, गायब होने पर जीत जाती है।"],
]

LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt-br": PT_BR, "pt-pt": PT_PT, "zh": ZH, "pa": PA, "hi": HI}
LANG_NAMES = {"fr": "Français", "es": "Español", "it": "Italiano",
              "pt-br": "Português (Brasil)", "pt-pt": "Português (Portugal)", "zh": "中文（简体）", "pa": "ਪੰਜਾਬੀ",
              "hi": "हिन्दी"}


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def seg_durs():
    ds = []
    for b in range(1, 8):
        seg = os.path.join(HERE, "out", "seg", f"seg{b}.mp4")
        if os.path.exists(seg):
            ds.append(dur(seg))
        else:
            ds.append(dur(os.path.join(HERE, "audio", f"beat{b}.mp3")) / ATEMPO)
    return ds


def weight(s):
    return len(s.split()) if " " in s else len(s)


def srt_time(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def beat_chunks(beat, lang):
    """Cues for one beat: every sentence chunked by panels.cue_chunks.
    English uses the PIL line measure too, so its cues are identical
    to the burned portrait .ass cues."""
    measure = (lambda t: len(panels.cap_lines(t))) if lang == "en" else None
    return [c for s in beat for c in panels.cue_chunks(s, lang, measure)]


def write_srt(lang, beats, ds):
    lines, n, offset = [], 0, 0.0
    for beat, d in zip(beats, ds):
        chunks = beat_chunks(beat, lang)
        total = sum(weight(c) for c in chunks)
        t = offset
        for s in chunks:
            sd = d * weight(s) / total
            n += 1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t + sd)}\n{s}\n")
            t += sd
        offset += d
    path = os.path.join(SUBS, f"dynamic-range.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path, n


def write_script_md(lang, beats):
    titles = panels.TITLES
    out = [f"# Episode 6 — Dynamic Range, Transfer Function and Tone Mapping — script ({LANG_NAMES[lang]})\n",
           "Machine draft — native review recommended before publishing.\n",
           "Sentence-aligned 1:1 with script.md (English). Core technical terms",
           "follow files/i18n/glossary.md.\n"]
    for i, beat in enumerate(beats):
        out.append(f"## Beat {i + 1} — {titles[i]}")
        out.append('"' + " ".join(beat) + '"\n')
    path = os.path.join(HERE, f"script.{lang}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    return path


def main():
    ds = seg_durs()
    print("segment durations:", [round(d, 2) for d in ds], "total", round(sum(ds), 2))
    counts = {}
    for lang, beats in LANGS.items():
        assert len(beats) == 7, lang
        for b, (tb, eb) in enumerate(zip(beats, EN)):
            assert len(tb) == len(eb), f"{lang} beat {b + 1}: {len(tb)} != {len(eb)} sentences"
        p, n = write_srt(lang, beats, ds)
        counts[lang] = n
        print("srt", p, n, "cues")
        if lang != "en":
            print("script", write_script_md(lang, beats))
    print("cue counts per language (differ by design):", counts)


if __name__ == "__main__":
    main()
