#!/usr/bin/env python3
# Translations in this file are an AI-assisted, file-in/file-out step:
# sentence-aligned text produced with an LLM (manual paste in/out by
# default; optional endpoint config in build-tools/llm_config.py).
"""Sentence-level subtitles for Episode 17 — Projectors Technology, 7 languages.

English sentences come from panels.DISPLAY. Translations are sentence-aligned
1:1 with the English. Timing: word-share within each beat (character count
for zh), beat offsets = cumulative plain-build segment durations.
Outputs: script.<lang>.md (fr/es/it/pt/zh/pa) and
subtitles/ep17-projectors.<lang>.srt for all 7 languages.

Cue splitting is sentence-first (panels.split_sentences / panels.
cue_chunks — shared with the burned portrait .ass in panels.py, so both
caption forms carry identical cue texts): a cue never crosses a
sentence boundary, and a sentence too long for one cue (~84 chars /
2 lines; 36 chars for zh) breaks only at a clause boundary — comma,
semicolon, colon, em dash, conjunction as fallback — never mid-phrase.
Cue counts therefore differ per language (sentence lengths differ);
the 1:1 alignment that matters is at sentence level, asserted below.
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
    ["Un projecteur fait l'inverse d'un téléviseur.",
     "Au lieu de construire l'image sur son propre écran, il projette la lumière à travers la pièce sur un écran vierge, et l'image s'y forme.",
     "Deux questions décident de la couleur obtenue.",
     "D'abord, comment l'image est-elle fabriquée, dans la puce d'imagerie ?",
     "Et ensuite, d'où vient la couleur, de la source de lumière ?",
     "La puce d'abord, la lampe ensuite.",
     "Ces deux choix expliquent presque tout ce qui suit."],
    ["Le DLP construit l'image avec des miroirs.",
     "Sa puce, le DMD, porte des millions de miroirs minuscules, et chacun bascule des milliers de fois par seconde pour former un seul pixel.",
     "Un projecteur domestique n'a habituellement qu'une puce, plus une roue chromatique rotative.",
     "La couleur arrive donc en séquence : rouge, puis vert, puis bleu.",
     "Bougez vite les yeux, et les couleurs peuvent se séparer en franges arc-en-ciel fugaces.",
     "Les projecteurs de cinéma utilisent trois puces, une par couleur : pas de roue, pas d'arc-en-ciel."],
    ["Le 3LCD prend la route inverse.",
     "La lumière blanche est séparée en rouge, vert et bleu, et chaque couleur traverse son propre petit panneau LCD.",
     "Un prisme recombine les trois en une seule image en couleurs.",
     "Comme les trois couleurs sont produites en même temps, il n'y a aucun effet arc-en-ciel, et la luminosité couleur égale la luminosité blanche.",
     "Les compromis : des noirs natifs plus doux, et une fine grille de pixels visible si l'on s'assoit près."],
    ["Le LCoS est le cousin réflectif.",
     "Le cristal liquide repose sur un miroir de silicium, donc la lumière rebondit sur la puce au lieu de la traverser.",
     "C'est le favori du cinéma maison : le meilleur contraste natif et les noirs les plus profonds des trois, avec une image douce, d'aspect film, sans grille visible.",
     "Mais on le paie : le LCoS coûte plus cher, et il est habituellement moins lumineux que le DLP ou le 3LCD."],
    ["Passons à la lumière elle-même.",
     "L'ancienne lampe UHP est lumineuse et bon marché, mais elle faiblit et sa couleur dérive en vieillissant, jusqu'à devoir être remplacée.",
     "La lumière LED est d'une stabilité exemplaire et dure longtemps, mais elle est plus faible : elle convient surtout aux portables.",
     "Le laser-phosphore est le courant dominant aujourd'hui : lumineux, durable, mais son gamut plafonne autour du DCI-P3.",
     "Le laser RVB pur va plus loin, au-delà du P3 vers le Rec.2020, à un prix de vaisseau amiral, avec un défaut granuleux appelé speckle laser."],
    ["Enfin, lisez la fiche de luminosité avec soin.",
     "La luminosité blanche n'est pas la luminosité couleur.",
     "Certains modèles ajoutent un raccourci : un segment blanc dans la roue chromatique, ou un sous-pixel blanc, qui gonfle le chiffre blanc sans ajouter de couleur.",
     "Un projecteur peut donc annoncer trois mille lumens blancs, alors qu'une image entièrement colorée n'atteint que mille cinq cents.",
     "La mire blanche semble deux fois plus lumineuse que le film ne le sera.",
     "Quand vous comparez des projecteurs, demandez le chiffre couleur, pas seulement le blanc."],
]

ES = [
    ["Un proyector hace lo contrario que un televisor.",
     "En lugar de construir la imagen en su propia pantalla, lanza luz a través de la habitación sobre una pantalla en blanco, y la imagen se forma allí.",
     "Dos preguntas deciden el color que obtienes.",
     "Primero, ¿cómo se fabrica la imagen, dentro del chip de imagen?",
     "Y segundo, ¿de dónde viene el color, de la fuente de luz?",
     "Primero el chip, después la lámpara.",
     "Esas dos elecciones explican casi todo lo que sigue."],
    ["El DLP construye la imagen con espejos.",
     "Su chip, el DMD, lleva millones de espejos diminutos, y cada uno se inclina miles de veces por segundo para formar un solo píxel.",
     "Un proyector doméstico suele tener un solo chip, más una rueda de color giratoria.",
     "El color llega en secuencia: rojo, luego verde, luego azul.",
     "Mueve los ojos rápidamente y los colores pueden separarse en breves franjas arcoíris.",
     "Los proyectores de cine usan tres chips, uno por color: sin rueda y sin arcoíris."],
    ["El 3LCD toma la ruta opuesta.",
     "La luz blanca se divide en rojo, verde y azul, y cada color pasa por su propio panel LCD pequeño.",
     "Un prisma recombina los tres en una sola imagen a todo color.",
     "Como los tres colores se producen al mismo tiempo, no hay efecto arcoíris, y el brillo de color iguala al brillo blanco.",
     "Las contrapartidas son negros nativos más suaves y una tenue rejilla de píxeles que se ve si te sientas cerca."],
    ["El LCoS es el primo reflectante.",
     "El cristal líquido se asienta sobre un espejo de silicio, así que la luz rebota en el chip en lugar de atravesarlo.",
     "Es el favorito del cine en casa: el mejor contraste nativo y los negros más profundos de los tres, con una imagen suave, de aspecto cinematográfico y sin rejilla visible.",
     "Pero se paga: el LCoS cuesta más y suele ser menos brillante que el DLP o el 3LCD."],
    ["Ahora, la luz misma.",
     "La vieja lámpara UHP es brillante y barata, pero se atenúa y su color deriva al envejecer, hasta que hay que reemplazarla.",
     "La luz LED es totalmente estable y duradera, pero más tenue, así que conviene sobre todo a los portátiles.",
     "El láser de fósforo es lo dominante hoy: brillante y duradero, pero su gama se detiene alrededor del DCI-P3.",
     "El láser RGB puro va más lejos, más allá del P3 hacia el Rec.2020, a precio de buque insignia, con un defecto granuloso llamado speckle láser."],
    ["Por último, lee la especificación de brillo con cuidado.",
     "El brillo blanco no es el brillo de color.",
     "Algunos diseños añaden un atajo: un segmento blanco en la rueda de color, o un subpíxel blanco, que infla la cifra blanca sin añadir color.",
     "Así, un proyector puede anunciar tres mil lúmenes blancos, mientras una imagen totalmente coloreada solo llega a mil quinientos.",
     "El patrón de prueba blanco parece el doble de brillante de lo que será la película.",
     "Cuando compares proyectores, pide la cifra de color, no solo la blanca."],
]

IT = [
    ["Un proiettore fa l'opposto di un televisore.",
     "Invece di costruire l'immagine sul proprio schermo, lancia la luce attraverso la stanza su uno schermo bianco, e l'immagine si forma lì.",
     "Due domande decidono il colore che ottieni.",
     "Primo, come viene creata l'immagine, dentro il chip di imaging?",
     "E secondo, da dove viene il colore, dalla sorgente luminosa?",
     "Prima il chip, poi la lampada.",
     "Queste due scelte spiegano quasi tutto ciò che segue."],
    ["Il DLP costruisce l'immagine con gli specchi.",
     "Il suo chip, il DMD, porta milioni di specchietti minuscoli, e ciascuno si inclina migliaia di volte al secondo per formare un singolo pixel.",
     "Un proiettore domestico di solito ha un solo chip, più una ruota colore rotante.",
     "Il colore arriva in sequenza: rosso, poi verde, poi blu.",
     "Muovi gli occhi in fretta e i colori possono separarsi in brevi frange arcobaleno.",
     "I proiettori da cinema usano tre chip, uno per colore: niente ruota, niente arcobaleni."],
    ["Il 3LCD prende la strada opposta.",
     "La luce bianca viene divisa in rosso, verde e blu, e ogni colore passa attraverso il proprio piccolo pannello LCD.",
     "Un prisma ricombina i tre in un'unica immagine a colori.",
     "Poiché i tre colori sono prodotti contemporaneamente, non c'è effetto arcobaleno, e la luminosità colore eguaglia quella bianca.",
     "I compromessi sono neri nativi più morbidi e una lieve griglia di pixel visibile da vicino."],
    ["Il LCoS è il cugino riflettente.",
     "Il cristallo liquido poggia su uno specchio di silicio, così la luce rimbalza sul chip invece di attraversarlo.",
     "È il favorito del cinema in casa: il miglior contrasto nativo e i neri più profondi dei tre, con un'immagine morbida, dall'aspetto filmico e senza griglia visibile.",
     "Ma si paga: il LCoS costa di più ed è di solito meno luminoso del DLP o del 3LCD."],
    ["Ora, la luce stessa.",
     "La vecchia lampada UHP è luminosa ed economica, ma si attenua e il suo colore deriva con l'età, finché va sostituita.",
     "La luce LED è stabilissima e longeva, ma più tenue, quindi adatta soprattutto ai portatili.",
     "Il laser-fosforo è il mainstream di oggi: luminoso e longevo, ma il suo gamut si ferma intorno al DCI-P3.",
     "Il laser RGB puro va oltre, oltre il P3 verso il Rec.2020, a prezzo da ammiraglia, con un difetto granuloso chiamato speckle laser."],
    ["Infine, leggi la specifica di luminosità con attenzione.",
     "La luminosità bianca non è la luminosità colore.",
     "Alcuni progetti aggiungono una scorciatoia: un segmento bianco nella ruota colore, o un subpixel bianco, che gonfia il numero bianco senza aggiungere colore.",
     "Così un proiettore può dichiarare tremila lumen bianchi, mentre un'immagine interamente colorata arriva solo a millecinquecento.",
     "Il test pattern bianco sembra due volte più luminoso di quanto sarà il film.",
     "Quando confronti i proiettori, chiedi il numero colore, non solo quello bianco."],
]

PT = [
    ["Um projetor faz o oposto de uma televisão.",
     "Em vez de construir a imagem na sua própria tela, ele lança luz através da sala sobre uma tela em branco, e a imagem forma-se lá.",
     "Duas perguntas decidem a cor que você obtém.",
     "Primeiro, como a imagem é feita, dentro do chip de imagem?",
     "E segundo, de onde vem a cor, da fonte de luz?",
     "Primeiro o chip, depois a lâmpada.",
     "Essas duas escolhas explicam quase tudo o que se segue."],
    ["O DLP constrói a imagem com espelhos.",
     "O seu chip, o DMD, carrega milhões de espelhos minúsculos, e cada um inclina-se milhares de vezes por segundo para formar um único pixel.",
     "Um projetor doméstico costuma ter apenas um chip, mais uma roda de cores giratória.",
     "A cor chega em sequência: vermelho, depois verde, depois azul.",
     "Mova os olhos rapidamente e as cores podem separar-se em breves franjas arco-íris.",
     "Os projetores de cinema usam três chips, um por cor: sem roda, sem arco-íris."],
    ["O 3LCD segue a rota oposta.",
     "A luz branca é dividida em vermelho, verde e azul, e cada cor passa pelo seu próprio pequeno painel LCD.",
     "Um prisma recombina os três numa única imagem a cores.",
     "Como as três cores são produzidas ao mesmo tempo, não há efeito arco-íris, e o brilho de cor iguala o brilho branco.",
     "As contrapartidas são pretos nativos mais suaves e uma grade de pixels ténue que se vê de perto."],
    ["O LCoS é o primo refletivo.",
     "O cristal líquido assenta sobre um espelho de silício, por isso a luz reflete no chip em vez de o atravessar.",
     "É o favorito do cinema em casa: o melhor contraste nativo e os pretos mais profundos dos três, com uma imagem suave, de aspeto cinematográfico e sem grade visível.",
     "Mas paga-se por isso: o LCoS custa mais e costuma ser menos brilhante que o DLP ou o 3LCD."],
    ["Agora, a própria luz.",
     "A antiga lâmpada UHP é brilhante e barata, mas enfraquece e a sua cor desvia com a idade, até precisar de ser substituída.",
     "A luz LED é extremamente estável e duradoura, mas mais fraca, por isso serve sobretudo aos portáteis.",
     "O laser-fósforo é o padrão atual: brilhante e duradouro, mas o seu gamut para em torno do DCI-P3.",
     "O laser RGB puro vai mais longe, além do P3 em direção ao Rec.2020, a preço de topo de gama, com um defeito granuloso chamado speckle laser."],
    ["Por fim, leia a especificação de brilho com atenção.",
     "O brilho branco não é o brilho de cor.",
     "Alguns designs acrescentam um atalho: um segmento branco na roda de cores, ou um subpixel branco, que infla o número branco sem acrescentar cor.",
     "Assim, um projetor pode anunciar três mil lúmenes brancos, enquanto uma imagem totalmente colorida só chega a mil e quinhentos.",
     "O padrão de teste branco parece duas vezes mais brilhante do que o filme será.",
     "Quando comparar projetores, peça o número de cor, não apenas o branco."],
]

ZH = [
    ["投影机做的正好和电视相反。",
     "它不在自己的屏幕上构建画面，而是把光投过房间、打在一块空白屏幕上，画面在那里形成。",
     "两个问题决定你得到的颜色。",
     "第一，画面是怎样做出来的，在成像芯片内部？",
     "第二，颜色从哪里来，来自光源本身？",
     "先芯片，后光源。",
     "这两个选择几乎解释了后面的一切。"],
    ["DLP 用镜子构建画面。",
     "它的芯片 DMD 带有数百万面微小镜子，每一面每秒倾斜数千次，来塑造一个像素。",
     "家用投影机通常只有一块芯片，再加一个旋转的色轮。",
     "所以颜色是依次到来的：先红，再绿，然后蓝。",
     "快速移动眼睛，颜色可能会分离成短暂的彩虹条纹。",
     "影院投影机使用三块芯片，每种颜色一块：没有色轮，也没有彩虹。"],
    ["3LCD 走的是相反的路线。",
     "白光被分成红、绿、蓝，每种颜色穿过自己的一块小型 LCD 面板。",
     "然后一块棱镜把三者重新合成一幅全彩画面。",
     "因为三种颜色是同时产生的，所以没有彩虹效应，而且颜色亮度等于白色亮度。",
     "代价是原生黑色较弱，以及坐近了能看见的 faint 像素网格。".replace(" faint ", "淡淡的"),
     ],
    ["LCoS 是反射式的表亲。",
     "液晶位于硅镜面之上，所以光从芯片上反射回来，而不是穿过它。",
     "它是家庭影院的最爱：三者中最好的原生对比度和最深的黑色，画面平滑、有胶片感，看不见像素网格。",
     "但你要为此付出代价：LCoS 更贵，而且通常不如 DLP 或 3LCD 明亮。"],
    ["现在说光本身。",
     "老式的 UHP 灯泡明亮又便宜，但随着老化会变暗、颜色也会漂移，直到需要更换。",
     "LED 光源非常稳定、寿命长，但更暗，所以最适合便携投影机。",
     "激光荧光是当今的主流：明亮、长寿，但它的色域上限大约在 DCI-P3。",
     "纯 RGB 激光走得更远，越过 P3 迈向 Rec.2020，价格是旗舰级的，并带有一种颗粒状缺陷，叫做激光散斑。"],
    ["最后，仔细看亮度规格。",
     "白色亮度不是颜色亮度。",
     "有些设计会加一个捷径：色轮中的白色段，或者一个白色子像素，它抬高白色数字却不增加任何颜色。",
     "所以一台投影机可以宣称三千流明的白色亮度，而一幅全彩画面只能达到一千五百。",
     "白色测试图案看起来比电影实际效果亮一倍。",
     "比较投影机时，要问颜色数字，而不只是白色数字。"],
]

PA = [
    ["ਪ੍ਰੋਜੈਕਟਰ ਟੈਲੀਵਿਜ਼ਨ ਦਾ ਉਲਟ ਕਰਦਾ ਹੈ।",
     "ਆਪਣੀ ਸਕ੍ਰੀਨ 'ਤੇ ਤਸਵੀਰ ਬਣਾਉਣ ਦੀ ਬਜਾਏ, ਇਹ ਕਮਰੇ ਦੇ ਪਾਰ ਇੱਕ ਖਾਲੀ ਸਕ੍ਰੀਨ 'ਤੇ ਰੌਸ਼ਨੀ ਸੁੱਟਦਾ ਹੈ, ਅਤੇ ਤਸਵੀਰ ਉੱਥੇ ਬਣਦੀ ਹੈ।",
     "ਦੋ ਸਵਾਲ ਤੁਹਾਨੂੰ ਮਿਲਣ ਵਾਲਾ ਰੰਗ ਤੈਅ ਕਰਦੇ ਹਨ।",
     "ਪਹਿਲਾ, ਤਸਵੀਰ ਕਿਵੇਂ ਬਣਦੀ ਹੈ, ਇਮੇਜਿੰਗ ਚਿੱਪ ਦੇ ਅੰਦਰ?",
     "ਅਤੇ ਦੂਜਾ, ਰੰਗ ਕਿੱਥੋਂ ਆਉਂਦਾ ਹੈ, ਰੌਸ਼ਨੀ ਦੇ ਸਰੋਤ ਤੋਂ?",
     "ਪਹਿਲਾਂ ਚਿੱਪ, ਫਿਰ ਲੈਂਪ।",
     "ਇਹ ਦੋ ਚੋਣਾਂ ਅੱਗੇ ਆਉਣ ਵਾਲੀ ਲਗਭਗ ਹਰ ਚੀਜ਼ ਸਮਝਾਉਂਦੀਆਂ ਹਨ।"],
    ["DLP ਤਸਵੀਰ ਸ਼ੀਸ਼ਿਆਂ ਨਾਲ ਬਣਾਉਂਦਾ ਹੈ।",
     "ਇਸਦੀ ਚਿੱਪ, DMD, ਲੱਖਾਂ ਛੋਟੇ ਸ਼ੀਸ਼ੇ ਰੱਖਦੀ ਹੈ, ਅਤੇ ਹਰ ਇੱਕ ਇੱਕ ਪਿਕਸਲ ਬਣਾਉਣ ਲਈ ਪ੍ਰਤੀ ਸਕਿੰਟ ਹਜ਼ਾਰਾਂ ਵਾਰ ਝੁਕਦਾ ਹੈ।",
     "ਘਰੇਲੂ ਪ੍ਰੋਜੈਕਟਰ ਵਿੱਚ ਆਮ ਤੌਰ 'ਤੇ ਇੱਕ ਹੀ ਚਿੱਪ ਹੁੰਦੀ ਹੈ, ਨਾਲ ਇੱਕ ਘੁੰਮਦਾ ਰੰਗ ਪਹੀਆ।",
     "ਇਸ ਲਈ ਰੰਗ ਕ੍ਰਮ ਵਿੱਚ ਆਉਂਦਾ ਹੈ: ਲਾਲ, ਫਿਰ ਹਰਾ, ਫਿਰ ਨੀਲਾ।",
     "ਅੱਖਾਂ ਤੇਜ਼ੀ ਨਾਲ ਹਿਲਾਓ, ਅਤੇ ਰੰਗ ਛੋਟੀਆਂ ਸਤਰੰਗੀ ਧਾਰੀਆਂ ਵਿੱਚ ਵੱਖ ਹੋ ਸਕਦੇ ਹਨ।",
     "ਸਿਨੇਮਾ ਪ੍ਰੋਜੈਕਟਰ ਤਿੰਨ ਚਿੱਪਾਂ ਵਰਤਦੇ ਹਨ, ਹਰ ਰੰਗ ਲਈ ਇੱਕ: ਨਾ ਪਹੀਆ, ਨਾ ਸਤਰੰਗੀ।"],
    ["3LCD ਉਲਟ ਰਸਤਾ ਲੈਂਦਾ ਹੈ।",
     "ਚਿੱਟੀ ਰੌਸ਼ਨੀ ਲਾਲ, ਹਰੇ ਅਤੇ ਨੀਲੇ ਵਿੱਚ ਵੰਡੀ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਹਰ ਰੰਗ ਆਪਣੇ ਛੋਟੇ LCD ਪੈਨਲ ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ।",
     "ਫਿਰ ਇੱਕ ਪ੍ਰਿਜ਼ਮ ਤਿੰਨਾਂ ਨੂੰ ਇੱਕ ਪੂਰੀ ਰੰਗ ਤਸਵੀਰ ਵਿੱਚ ਮਿਲਾ ਦਿੰਦਾ ਹੈ।",
     "ਕਿਉਂਕਿ ਤਿੰਨੋਂ ਰੰਗ ਇੱਕੋ ਸਮੇਂ ਬਣਦੇ ਹਨ, ਕੋਈ ਸਤਰੰਗੀ ਪ੍ਰਭਾਵ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਰੰਗ ਚਮਕ ਚਿੱਟੀ ਚਮਕ ਦੇ ਬਰਾਬਰ ਹੁੰਦੀ ਹੈ।",
     "ਸਮਝੌਤੇ ਹਨ ਨਰਮ ਜੱਦੀ ਕਾਲੇ, ਅਤੇ ਇੱਕ ਹਲਕੀ ਪਿਕਸਲ ਗਰਿੱਡ ਜੋ ਨੇੜੇ ਬੈਠਣ 'ਤੇ ਦਿਖਦੀ ਹੈ।"],
    ["LCoS ਪ੍ਰਤੀਬਿੰਬਤ ਚਚੇਰਾ ਹੈ।",
     "ਤਰਲ ਕ੍ਰਿਸਟਲ ਸਿਲੀਕਾਨ ਸ਼ੀਸ਼ੇ 'ਤੇ ਬੈਠਦਾ ਹੈ, ਇਸ ਲਈ ਰੌਸ਼ਨੀ ਚਿੱਪ ਵਿੱਚੋਂ ਲੰਘਣ ਦੀ ਬਜਾਏ ਉਸ ਤੋਂ ਟਕਰਾ ਕੇ ਵਾਪਸ ਆਉਂਦੀ ਹੈ।",
     "ਇਹ ਘਰੇਲੂ ਸਿਨੇਮਾ ਦੀ ਪਸੰਦ ਹੈ: ਤਿੰਨਾਂ ਵਿੱਚ ਸਭ ਤੋਂ ਵਧੀਆ ਜੱਦੀ ਕੰਟ੍ਰਾਸਟ ਅਤੇ ਸਭ ਤੋਂ ਡੂੰਘੇ ਕਾਲੇ, ਇੱਕ ਨਿਰਵਿਘਨ, ਫ਼ਿਲਮ ਵਰਗੀ ਤਸਵੀਰ ਨਾਲ ਅਤੇ ਕੋਈ ਦਿਖਾਈ ਦੇਣ ਵਾਲੀ ਪਿਕਸਲ ਗਰਿੱਡ ਨਹੀਂ।",
     "ਪਰ ਇਸਦੀ ਕੀਮਤ ਚੁਕਾਉਣੀ ਪੈਂਦੀ ਹੈ: LCoS ਮਹਿੰਗਾ ਹੈ, ਅਤੇ ਆਮ ਤੌਰ 'ਤੇ DLP ਜਾਂ 3LCD ਨਾਲੋਂ ਘੱਟ ਚਮਕਦਾਰ ਹੁੰਦਾ ਹੈ।"],
    ["ਹੁਣ ਖੁਦ ਰੌਸ਼ਨੀ।",
     "ਪੁਰਾਣਾ UHP ਲੈਂਪ ਚਮਕਦਾਰ ਅਤੇ ਸਸਤਾ ਹੈ, ਪਰ ਉਮਰ ਨਾਲ ਇਹ ਮੱਧਮ ਪੈਂਦਾ ਹੈ ਅਤੇ ਇਸਦਾ ਰੰਗ ਖਿਸਕਦਾ ਹੈ, ਜਦ ਤੱਕ ਇਸਨੂੰ ਬਦਲਣਾ ਨਾ ਪਵੇ।",
     "LED ਰੌਸ਼ਨੀ ਬਹੁਤ ਸਥਿਰ ਅਤੇ ਲੰਮੀ ਉਮਰ ਵਾਲੀ ਹੈ, ਪਰ ਮੱਧਮ, ਇਸ ਲਈ ਇਹ ਪੋਰਟੇਬਲਾਂ ਲਈ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਹੈ।",
     "ਲੇਜ਼ਰ ਫਾਸਫੋਰ ਅੱਜ ਦਾ ਮੁੱਖ ਧਾਰਾ ਹੈ: ਚਮਕਦਾਰ, ਲੰਮੀ ਉਮਰ, ਪਰ ਇਸਦਾ ਗੈਮਟ ਲਗਭਗ DCI-P3 'ਤੇ ਰੁਕ ਜਾਂਦਾ ਹੈ।",
     "ਸ਼ੁੱਧ RGB ਲੇਜ਼ਰ ਹੋਰ ਅੱਗੇ ਜਾਂਦਾ ਹੈ, P3 ਤੋਂ ਪਾਰ Rec.2020 ਵੱਲ, ਫਲੈਗਸ਼ਿਪ ਕੀਮਤ 'ਤੇ, ਇੱਕ ਦਾਣੇਦਾਰ ਨੁਕਸ ਨਾਲ ਜਿਸਨੂੰ ਲੇਜ਼ਰ ਸਪੈਕਲ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।"],
    ["ਅੰਤ ਵਿੱਚ, ਚਮਕ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਧਿਆਨ ਨਾਲ ਪੜ੍ਹੋ।",
     "ਚਿੱਟੀ ਚਮਕ ਰੰਗ ਚਮਕ ਨਹੀਂ ਹੈ।",
     "ਕੁਝ ਡਿਜ਼ਾਈਨ ਇੱਕ ਸ਼ਾਰਟਕੱਟ ਜੋੜਦੇ ਹਨ: ਰੰਗ ਪਹੀਏ ਵਿੱਚ ਇੱਕ ਚਿੱਟਾ ਹਿੱਸਾ, ਜਾਂ ਇੱਕ ਚਿੱਟਾ ਸਬਪਿਕਸਲ, ਜੋ ਬਿਨਾਂ ਰੰਗ ਜੋੜੇ ਚਿੱਟਾ ਅੰਕੜਾ ਵਧਾ ਦਿੰਦਾ ਹੈ।",
     "ਇਸ ਲਈ ਇੱਕ ਪ੍ਰੋਜੈਕਟਰ ਤਿੰਨ ਹਜ਼ਾਰ ਚਿੱਟੇ ਲੂਮੇਨ ਦਾ ਦਾਅਵਾ ਕਰ ਸਕਦਾ ਹੈ, ਜਦਕਿ ਪੂਰੀ ਰੰਗੀ ਤਸਵੀਰ ਸਿਰਫ਼ ਪੰਦਰਾਂ ਸੌ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ।",
     "ਚਿੱਟਾ ਟੈਸਟ ਪੈਟਰਨ ਫ਼ਿਲਮ ਨਾਲੋਂ ਦੁੱਗਣਾ ਚਮਕਦਾਰ ਲੱਗਦਾ ਹੈ।",
     "ਜਦੋਂ ਤੁਸੀਂ ਪ੍ਰੋਜੈਕਟਰਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ, ਰੰਗ ਅੰਕੜਾ ਪੁੱਛੋ, ਸਿਰਫ਼ ਚਿੱਟਾ ਨਹੀਂ।"],
]

LANGS = {"en": EN, "fr": FR, "es": ES, "it": IT, "pt": PT, "zh": ZH, "pa": PA}
LANG_NAMES = {"fr": "Français", "es": "Español", "it": "Italiano",
              "pt": "Português", "zh": "中文（简体）", "pa": "ਪੰਜਾਬੀ"}


def dur(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "json", path], capture_output=True, text=True)
    return float(json.loads(out.stdout)["format"]["duration"])


def seg_durs():
    ds = []
    for b in range(1, 7):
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
        for c in chunks:
            sd = d * weight(c) / total
            n += 1
            lines.append(f"{n}\n{srt_time(t)} --> {srt_time(t + sd)}\n{c}\n")
            t += sd
        offset += d
    path = os.path.join(SUBS, f"ep17-projectors.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path, n


def write_script_md(lang, beats):
    titles = panels.TITLES
    out = [f"# Episode 17 — Projectors Technology — script ({LANG_NAMES[lang]})\n",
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
        assert len(beats) == 6, lang
        for b, (tb, eb) in enumerate(zip(beats, EN)):
            assert len(tb) == len(eb), f"{lang} beat {b + 1}: {len(tb)} != {len(eb)} sentences"
        p, n = write_srt(lang, beats, ds)
        counts[lang] = n
        print("srt", p, n, "cues")
        if lang != "en":
            print("script", write_script_md(lang, beats))
    print("cue counts per language (differ by design — clause splitting "
          "depends on each language's sentence lengths):", counts)


if __name__ == "__main__":
    main()
