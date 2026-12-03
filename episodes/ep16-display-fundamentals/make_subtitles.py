#!/usr/bin/env python3
# Translations in this file are an AI-assisted, file-in/file-out step:
# sentence-aligned text produced with an LLM (manual paste in/out by
# default; optional endpoint config in build-tools/llm_config.py).
"""Sentence-level subtitles for Episode 16 in 7 languages. English from
panels.DISPLAY; translations sentence-aligned 1:1, glossary renderings for
display/screen. Timing: word-share within each beat (char count for zh),
beat offsets from final segment durations (audio dur / 0.92). Outputs
script.<lang>.md + subtitles/ep16-display-fundamentals.<lang>.srt

Cue splitting is sentence-first (panels.split_sentences / panels.
cue_chunks — shared with the burned portrait .ass in panels.py, so both
caption forms carry identical cue texts): a cue never crosses a
sentence boundary, and a sentence too long for one cue (~84 chars /
2 lines; 36 chars for zh) breaks only at a clause boundary — comma,
semicolon, colon, em dash, conjunction as fallback — never mid-phrase.
Cue counts therefore differ per language (sentence lengths differ);
the 1:1 alignment that matters is at sentence level, asserted below.
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import panels
SUBS = os.path.join(HERE, "subtitles"); os.makedirs(SUBS, exist_ok=True)
ATEMPO = 0.92
EN = [panels.split_sentences(t) for t in panels.DISPLAY]
def dur(p):
    o = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",p],capture_output=True,text=True)
    return float(json.loads(o.stdout)["format"]["duration"])
SEG = [dur(os.path.join(HERE,"audio",f"beat{i}.mp3"))/ATEMPO for i in range(1,6)]

FR = [
 ["Le plus souvent, la couleur atteint vos yeux à travers un écran.",
  "Les écrans sont donc là où cette série aboutit.",
  "Et le premier chiffre qui définit un écran, c'est son rapport de contraste : le blanc le plus lumineux qu'il peut produire, divisé par le noir le plus sombre qu'il peut produire.",
  "Un rapport de mille pour un signifie que le blanc est mille fois plus lumineux que le noir.",
  "Poussez-le à un million pour un, et la même rampe de gris montre des marches que vous ne pouviez pas voir avant.",
  "Si cela vous semble familier, c'est normal : le rapport de contraste est un proche cousin de la plage dynamique rencontrée il y a quelques épisodes."],
 ["Le premier écran était le CRT : un tube à rayons cathodiques.",
  "Dans un tube sous vide, un canon à électrons tire un faisceau qui balaie un écran au phosphore, peignant l'image une ligne de balayage à la fois.",
  "Il a honnêtement mérité sa réputation : des noirs excellents, presque parfaits, une excellente couleur, et aucune résolution native fixe, parce que le faisceau peint simplement ce qu'on lui donne.",
  "Mais le tube était énorme et lourd, l'image était faible, sa résolution maximale était limitée, et la technologie a été abandonnée.",
  "Un début brillant, sans nulle part où aller."],
 ["Un projecteur fait l'inverse : il projette la lumière sur un écran vierge à l'autre bout de la pièce.",
  "Une source, une lampe, des LED ou des lasers, produit une lumière brute.",
  "La lumière frappe une puce d'imagerie qui la contrôle pixel par pixel : des millions de miroirs minuscules, chacun basculant pour laisser passer sa lumière ou la rejeter.",
  "Un objectif projette cette lumière façonnée sur l'écran.",
  "Quelle puce et quelle source changent tout : le contraste, la luminosité, la couleur et le prix.",
  "C'est toute une histoire à elle seule, alors le prochain épisode plongera dans les projecteurs."],
 ["La plupart des écrans modernes sont des écrans : une grille de pixels, construite à partir d'un panneau à cristaux liquides ou d'une technologie LED.",
  "La famille des cristaux liquides tord des cristaux pour bloquer un rétroéclairage, et ajoute la couleur avec des filtres.",
  "La famille émissive produit la lumière à chaque pixel même, donc le noir peut signifier vraiment éteint.",
  "Chaque variante échange quelque chose : des noirs plus profonds contre la luminosité, une couleur plus large contre le coût, des panneaux fins contre le risque de marquage.",
  "La technologie des pixels continue d'évoluer, et l'épisode d'après le prochain plongera dans les écrans."],
 ["Reculez, et un motif traverse chaque écran de cet épisode.",
  "Chaque technologie est un échange entre quatre choses : la profondeur de ses noirs, sa luminosité maximale, sa taille possible, et son coût.",
  "Le CRT gagnait sur les noirs et perdait sur la taille.",
  "Les projecteurs gagnent sur la taille et luttent contre la lumière de la pièce.",
  "Les écrans partagent la différence, d'une douzaine de façons.",
  "Il n'y a pas de repas gratuit, et il n'y a pas d'écran parfait.",
  "C'est exactement pourquoi les fondamentaux viennent d'abord : une fois que vous savez lire l'échange, la liste d'achats se lit toute seule."],
]
ES = [
 ["La mayoría de las veces, el color llega a tus ojos a través de una pantalla.",
  "Así que las pantallas son donde esta serie aterriza.",
  "Y el primer número que define una pantalla es su relación de contraste: el blanco más brillante que puede producir, dividido por el negro más oscuro que puede producir.",
  "Una relación de mil a uno significa que el blanco es mil veces más brillante que el negro.",
  "Llévala a un millón a uno, y la misma rampa de grises muestra escalones que antes no podías ver.",
  "Si te suena familiar, debería: la relación de contraste es prima cercana del rango dinámico que vimos hace unos episodios."],
 ["La pantalla original fue el CRT: un tubo de rayos catódicos.",
  "Dentro de un tubo al vacío, un cañón de electrones dispara un haz que barre una pantalla de fósforo, pintando la imagen una línea a la vez.",
  "Se ganó su reputación con honestidad: negros excelentes, casi perfectos, color excelente y ninguna resolución nativa fija, porque el haz simplemente pinta lo que se le da.",
  "Pero el tubo era enorme y pesado, la imagen era tenue, su resolución máxima era limitada y la tecnología fue discontinuada.",
  "Un comienzo brillante, sin ningún lugar adonde ir."],
 ["Un proyector hace lo contrario: arroja luz sobre una pantalla en blanco al otro lado de la sala.",
  "Una fuente, una lámpara, LED o láseres, produce luz cruda.",
  "La luz llega a un chip de imagen que la controla píxel a píxel: millones de espejos diminutos, cada uno inclinándose para dejar pasar su luz o descartarla.",
  "Una lente arroja esa luz moldeada sobre la pantalla.",
  "Qué chip y qué fuente lo cambian todo: el contraste, el brillo, el color y el precio.",
  "Esa es toda una historia en sí misma, así que el próximo episodio profundizará en los proyectores."],
 ["La mayoría de las pantallas modernas son pantallas: una cuadrícula de píxeles, construida con un panel de cristal líquido o con alguna tecnología LED.",
  "La familia de cristal líquido tuerce cristales para bloquear una retroiluminación y añade color con filtros.",
  "La familia emisiva produce luz en cada píxel mismo, así que el negro puede significar realmente apagado.",
  "Cada variante intercambia algo: negros más profundos contra brillo, color más amplio contra costo, paneles delgados contra riesgo de quemado.",
  "La tecnología de píxeles sigue evolucionando, y el episodio siguiente al próximo profundizará en las pantallas."],
 ["Da un paso atrás y un patrón recorre cada pantalla de este episodio.",
  "Cada tecnología es un intercambio entre cuatro cosas: qué tan profundos son sus negros, qué tan brillante puede ser, qué tan grande puede ser y cuánto cuesta.",
  "El CRT ganaba en negros y perdía en tamaño.",
  "Los proyectores ganan en tamaño y luchan contra la luz de la sala.",
  "Las pantallas reparten la diferencia, de una docena de maneras.",
  "No hay almuerzo gratis, y no hay pantalla perfecta.",
  "Por eso exactamente los fundamentos van primero: una vez que sabes leer el intercambio, la lista de compras se lee sola."],
]
IT = [
 ["Il più delle volte, il colore raggiunge i tuoi occhi attraverso uno schermo.",
  "Quindi gli schermi sono dove questa serie approda.",
  "E il primo numero che definisce uno schermo è il suo rapporto di contrasto: il bianco più luminoso che può produrre, diviso per il nero più scuro che può produrre.",
  "Un rapporto di mille a uno significa che il bianco è mille volte più luminoso del nero.",
  "Portalo a un milione a uno, e la stessa rampa di grigi mostra gradini che prima non potevi vedere.",
  "Se ti suona familiare, dovrebbe: il rapporto di contrasto è un cugino stretto della gamma dinamica incontrata qualche episodio fa."],
 ["Lo schermo originale era il CRT: un tubo a raggi catodici.",
  "Dentro un tubo a vuoto, un cannone elettronico spara un fascio che spazza uno schermo al fosforo, dipingendo l'immagine una linea di scansione alla volta.",
  "Si è guadagnato onestamente la sua reputazione: neri eccellenti, quasi perfetti, colore eccellente e nessuna risoluzione nativa fissa, perché il fascio dipinge semplicemente ciò che gli viene dato.",
  "Ma il tubo era enorme e pesante, l'immagine era fioca, la sua risoluzione massima era limitata e la tecnologia è stata dismessa.",
  "Un inizio brillante, senza nessun posto dove andare."],
 ["Un proiettore fa l'opposto: getta luce su uno schermo bianco dall'altra parte della stanza.",
  "Una sorgente, una lampada, LED o laser, produce luce grezza.",
  "La luce colpisce un chip di imaging che la controlla pixel per pixel: milioni di specchietti minuscoli, ciascuno inclinato per far passare la sua luce o scartarla.",
  "Una lente getta quella luce modellata sullo schermo.",
  "Quale chip e quale sorgente cambiano tutto: il contrasto, la luminosità, il colore e il prezzo.",
  "È tutta una storia a sé, quindi il prossimo episodio approfondirà i proiettori."],
 ["La maggior parte degli schermi moderni sono schermi: una griglia di pixel, costruita con un pannello a cristalli liquidi o con qualche tecnologia LED.",
  "La famiglia a cristalli liquidi torce cristalli per bloccare una retroilluminazione e aggiunge colore con filtri.",
  "La famiglia emissiva produce luce a ogni pixel stesso, quindi il nero può significare davvero spento.",
  "Ogni variante scambia qualcosa: neri più profondi contro luminosità, colore più ampio contro costo, pannelli sottili contro rischio di burn-in.",
  "La tecnologia dei pixel continua a evolvere, e l'episodio dopo il prossimo approfondirà gli schermi."],
 ["Fai un passo indietro, e un motivo attraversa ogni schermo di questo episodio.",
  "Ogni tecnologia è uno scambio tra quattro cose: quanto sono profondi i suoi neri, quanto può essere luminosa, quanto può essere grande e quanto costa.",
  "Il CRT vinceva sui neri e perdeva sulle dimensioni.",
  "I proiettori vincono sulle dimensioni e lottano contro la luce della stanza.",
  "Gli schermi si dividono la differenza, in una dozzina di modi.",
  "Non esiste un pranzo gratis, e non esiste uno schermo perfetto.",
  "È esattamente per questo che i fondamentali vengono prima: una volta che sai leggere lo scambio, la lista della spesa si legge da sola."],
]
PT = [
 ["Na maioria das vezes, a cor chega aos seus olhos através de uma tela.",
  "Então as telas são onde esta série pousa.",
  "E o primeiro número que define uma tela é sua razão de contraste: o branco mais brilhante que ela pode produzir, dividido pelo preto mais escuro que ela pode produzir.",
  "Uma razão de mil para um significa que o branco é mil vezes mais brilhante que o preto.",
  "Leve isso a um milhão para um, e a mesma rampa de cinza mostra degraus que você não conseguia ver antes.",
  "Se isso soa familiar, deveria: a razão de contraste é uma prima próxima da faixa dinâmica que vimos há alguns episódios."],
 ["A tela original foi o CRT: um tubo de raios catódicos.",
  "Dentro de um tubo a vácuo, um canhão de elétrons dispara um feixe que varre uma tela de fósforo, pintando a imagem uma linha de varredura por vez.",
  "Ela ganhou sua reputação honestamente: pretos excelentes, quase perfeitos, cor excelente e nenhuma resolução nativa fixa, porque o feixe simplesmente pinta o que recebe.",
  "Mas o tubo era enorme e pesado, a imagem era fraca, sua resolução máxima era limitada e a tecnologia foi descontinuada.",
  "Um começo brilhante, sem nenhum lugar para onde ir."],
 ["Um projetor faz o oposto: ele lança luz sobre uma tela em branco do outro lado da sala.",
  "Uma fonte, uma lâmpada, LEDs ou lasers, produz luz bruta.",
  "A luz atinge um chip de imagem que a controla pixel a pixel: milhões de espelhos minúsculos, cada um inclinando para deixar passar sua luz ou descartá-la.",
  "Uma lente lança essa luz moldada sobre a tela.",
  "Qual chip e qual fonte mudam tudo: o contraste, o brilho, a cor e o preço.",
  "Isso é toda uma história por si só, então o próximo episódio vai fundo nos projetores."],
 ["A maioria das telas modernas são telas: uma grade de pixels, construída com um painel de cristal líquido ou com alguma tecnologia LED.",
  "A família de cristal líquido torce cristais para bloquear uma luz de fundo e adiciona cor com filtros.",
  "A família emissiva produz luz em cada pixel, então o preto pode significar realmente desligado.",
  "Cada variante troca algo: pretos mais profundos contra brilho, cor mais ampla contra custo, painéis finos contra risco de burn-in.",
  "A tecnologia de pixels continua evoluindo, e o episódio depois do próximo vai fundo nas telas."],
 ["Dê um passo atrás, e um padrão percorre cada tela deste episódio.",
  "Cada tecnologia é uma troca entre quatro coisas: quão profundos são seus pretos, quão brilhante ela pode ser, quão grande ela pode ser e quanto custa.",
  "O CRT vencia nos pretos e perdia no tamanho.",
  "Os projetores vencem no tamanho e lutam contra a luz da sala.",
  "As telas dividem a diferença, de uma dúzia de maneiras.",
  "Não há almoço grátis, e não há tela perfeita.",
  "É exatamente por isso que os fundamentos vêm primeiro: uma vez que você sabe ler a troca, a lista de compras se lê sozinha."],
]
ZH = [
 ["大多数时候，颜色是通过显示器到达你的眼睛的。",
  "所以显示器是本系列反复落脚的地方。",
  "而定义一台显示器的第一个数字是它的对比度：它能产生的最亮白色，除以它能产生的最暗黑色。",
  "一千比一的比例意味着白色比黑色亮一千倍。",
  "把它推到一百万比一，同一条灰色渐变就会显露出你以前看不到的台阶。",
  "如果这听起来很熟悉，那应该如此：对比度是我们在几集前遇到的动态范围的近亲。"],
 ["最初的显示器是 CRT：阴极射线管。",
  "在真空管内，电子枪发射一束电子束，扫过荧光屏，一次一条扫描线地绘制画面。",
  "它的声誉是诚实赢得的：出色、近乎完美的黑色，出色的色彩，以及没有固定的原生分辨率，因为电子束只是绘制输入给它的内容。",
  "但这种管子又大又重，画面昏暗，最大分辨率有限，而且这项技术已经停产。",
  "一个辉煌的开端，却无处可去。"],
 ["投影仪采取相反的做法：它把光投射到房间另一边的空白屏幕上。",
  "光源——灯泡、LED 或激光——产生原始的光。",
  "光线照射到一块成像芯片上，芯片逐像素地控制光线：数百万个微小的镜片，每个镜片都倾斜着让自己的光通过或将其丢弃。",
  "镜头把塑形后的光投射到屏幕上。",
  "哪种芯片、哪种光源会改变一切：对比度、亮度、颜色和价格。",
  "这本身就是一个完整的故事，所以下一集将深入探讨投影仪。"],
 ["大多数现代显示器都是屏幕：一个像素网格，由液晶面板或某种 LED 技术构成。",
  "液晶家族扭转晶体来阻挡背光，并用滤光片添加颜色。",
  "自发光家族在每个像素本身产生光，所以黑色可以意味着真正关闭。",
  "每种变体都在交换某些东西：更深的黑色换亮度，更宽的色彩换成本，薄面板换烧屏风险。",
  "像素技术不断发展，下下集将深入探讨屏幕。"],
 ["退后一步，一个规律贯穿本集的每台显示器。",
  "每项技术都是四件事之间的权衡：黑色有多深、能有多亮、能做多大、以及成本多少。",
  "CRT 赢在黑色，输在尺寸。",
  "投影仪赢在尺寸，却要与房间光线斗争。",
  "屏幕以十几种不同的方式折中。",
  "没有免费的午餐，也没有完美的显示器。",
  "这正是为什么基础知识要先行：一旦你能读懂这笔权衡，购物清单就会自己读懂自己。"],
]
PA = [
 ["ਜ਼ਿਆਦਾਤਰ ਵਾਰ, ਰੰਗ ਇੱਕ ਡਿਸਪਲੇ ਰਾਹੀਂ ਤੁਹਾਡੀਆਂ ਅੱਖਾਂ ਤੱਕ ਪਹੁੰਚਦਾ ਹੈ।",
  "ਇਸ ਲਈ ਡਿਸਪਲੇ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਇਹ ਲੜੀ ਵਾਰ-ਵਾਰ ਆਉਂਦੀ ਹੈ।",
  "ਅਤੇ ਪਹਿਲਾ ਨੰਬਰ ਜੋ ਇੱਕ ਡਿਸਪਲੇ ਨੂੰ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ ਉਹ ਹੈ ਇਸਦਾ ਕੰਟ੍ਰਾਸਟ ਅਨੁਪਾਤ: ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਚਿੱਟਾ ਜੋ ਇਹ ਬਣਾ ਸਕਦਾ ਹੈ, ਸਭ ਤੋਂ ਗੂੜ੍ਹੇ ਕਾਲੇ ਨਾਲ ਵੰਡਿਆ ਜੋ ਇਹ ਬਣਾ ਸਕਦਾ ਹੈ।",
  "ਇੱਕ ਹਜ਼ਾਰ ਤੋਂ ਇੱਕ ਦੇ ਅਨੁਪਾਤ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਚਿੱਟਾ ਕਾਲੇ ਨਾਲੋਂ ਹਜ਼ਾਰ ਗੁਣਾ ਚਮਕਦਾਰ ਹੈ।",
  "ਇਸਨੂੰ ਇੱਕ ਮਿਲੀਅਨ ਤੋਂ ਇੱਕ ਤੱਕ ਲੈ ਜਾਓ, ਅਤੇ ਉਹੀ ਸਲੇਟੀ ਰੈਂਪ ਉਹ ਕਦਮ ਦਿਖਾਉਂਦਾ ਹੈ ਜੋ ਤੁਸੀਂ ਪਹਿਲਾਂ ਨਹੀਂ ਦੇਖ ਸਕਦੇ ਸੀ।",
  "ਜੇ ਇਹ ਜਾਣੂ ਲੱਗਦਾ ਹੈ, ਤਾਂ ਲੱਗਣਾ ਚਾਹੀਦਾ ਹੈ: ਕੰਟ੍ਰਾਸਟ ਅਨੁਪਾਤ ਕੁਝ ਐਪੀਸੋਡ ਪਹਿਲਾਂ ਮਿਲੀ ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਦਾ ਨੇੜਲਾ ਰਿਸ਼ਤੇਦਾਰ ਹੈ।"],
 ["ਅਸਲੀ ਡਿਸਪਲੇ CRT ਸੀ: ਇੱਕ ਕੈਥੋਡ ਰੇ ਟਿਊਬ।",
  "ਇੱਕ ਵੈਕਿਊਮ ਟਿਊਬ ਦੇ ਅੰਦਰ, ਇੱਕ ਇਲੈਕਟ੍ਰੋਨ ਗਨ ਇੱਕ ਬੀਮ ਚਲਾਉਂਦੀ ਹੈ ਜੋ ਫਾਸਫੋਰ ਸਕ੍ਰੀਨ ਉੱਤੇ ਸਵੀਪ ਕਰਦੀ ਹੈ, ਤਸਵੀਰ ਨੂੰ ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਸਕੈਨਲਾਈਨ ਪੇਂਟ ਕਰਦੀ ਹੈ।",
  "ਇਸਨੇ ਆਪਣੀ ਸਾਖ ਇਮਾਨਦਾਰੀ ਨਾਲ ਕਮਾਈ: ਸ਼ਾਨਦਾਰ, ਲਗਭਗ-ਸੰਪੂਰਨ ਕਾਲੇ, ਸ਼ਾਨਦਾਰ ਰੰਗ, ਅਤੇ ਕੋਈ ਸਥਿਰ ਮੂਲ ਰੈਜ਼ੋਲਿਊਸ਼ਨ ਨਹੀਂ, ਕਿਉਂਕਿ ਬੀਮ ਸਿਰਫ਼ ਉਹੀ ਪੇਂਟ ਕਰਦੀ ਹੈ ਜੋ ਇਸਨੂੰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ।",
  "ਪਰ ਟਿਊਬ ਵੱਡੀ ਅਤੇ ਭਾਰੀ ਸੀ, ਤਸਵੀਰ ਮੱਧਮ ਸੀ, ਇਸਦਾ ਵੱਧ ਤੋਂ ਵੱਧ ਰੈਜ਼ੋਲਿਊਸ਼ਨ ਸੀਮਤ ਸੀ, ਅਤੇ ਤਕਨਾਲੋਜੀ ਬੰਦ ਕਰ ਦਿੱਤੀ ਗਈ ਹੈ।",
  "ਇੱਕ ਸ਼ਾਨਦਾਰ ਸ਼ੁਰੂਆਤ, ਜਿਸ ਕੋਲ ਜਾਣ ਲਈ ਕੋਈ ਥਾਂ ਨਹੀਂ ਬਚੀ।"],
 ["ਇੱਕ ਪ੍ਰੋਜੈਕਟਰ ਉਲਟਾ ਤਰੀਕਾ ਅਪਣਾਉਂਦਾ ਹੈ: ਇਹ ਕਮਰੇ ਦੇ ਦੂਜੇ ਪਾਸੇ ਇੱਕ ਖਾਲੀ ਸਕ੍ਰੀਨ ਉੱਤੇ ਰੌਸ਼ਨੀ ਸੁੱਟਦਾ ਹੈ।",
  "ਇੱਕ ਸਰੋਤ, ਇੱਕ ਲੈਂਪ, LED, ਜਾਂ ਲੇਜ਼ਰ, ਕੱਚੀ ਰੌਸ਼ਨੀ ਬਣਾਉਂਦਾ ਹੈ।",
  "ਰੌਸ਼ਨੀ ਇੱਕ ਇਮੇਜਿੰਗ ਚਿੱਪ ਨਾਲ ਟਕਰਾਉਂਦੀ ਹੈ ਜੋ ਇਸਨੂੰ ਪਿਕਸਲ ਦਰ ਪਿਕਸਲ ਕਾਬੂ ਕਰਦੀ ਹੈ: ਲੱਖਾਂ ਛੋਟੇ ਸ਼ੀਸ਼ੇ, ਹਰ ਇੱਕ ਆਪਣੀ ਰੌਸ਼ਨੀ ਨੂੰ ਲੰਘਾਉਣ ਜਾਂ ਸੁੱਟਣ ਲਈ ਝੁਕਦਾ ਹੈ।",
  "ਇੱਕ ਲੈਂਜ਼ ਉਸ ਆਕਾਰ ਦਿੱਤੀ ਰੌਸ਼ਨੀ ਨੂੰ ਸਕ੍ਰੀਨ ਉੱਤੇ ਸੁੱਟਦਾ ਹੈ।",
  "ਕਿਹੜੀ ਚਿੱਪ ਅਤੇ ਕਿਹੜਾ ਸਰੋਤ ਸਭ ਕੁਝ ਬਦਲ ਦਿੰਦਾ ਹੈ: ਕੰਟ੍ਰਾਸਟ, ਚਮਕ, ਰੰਗ ਅਤੇ ਕੀਮਤ।",
  "ਇਹ ਆਪਣੇ ਆਪ ਵਿੱਚ ਇੱਕ ਪੂਰੀ ਕਹਾਣੀ ਹੈ, ਇਸ ਲਈ ਅਗਲਾ ਐਪੀਸੋਡ ਪ੍ਰੋਜੈਕਟਰਾਂ ਵਿੱਚ ਡੂੰਘਾਈ ਨਾਲ ਜਾਵੇਗਾ।"],
 ["ਜ਼ਿਆਦਾਤਰ ਆਧੁਨਿਕ ਡਿਸਪਲੇ ਸਕ੍ਰੀਨਾਂ ਹਨ: ਪਿਕਸਲਾਂ ਦਾ ਇੱਕ ਗਰਿੱਡ, ਜੋ ਤਰਲ ਕ੍ਰਿਸਟਲ ਪੈਨਲ ਜਾਂ ਕਿਸੇ ਕਿਸਮ ਦੀ LED ਤਕਨਾਲੋਜੀ ਨਾਲ ਬਣਿਆ ਹੈ।",
  "ਤਰਲ ਕ੍ਰਿਸਟਲ ਪਰਿਵਾਰ ਬੈਕਲਾਈਟ ਨੂੰ ਰੋਕਣ ਲਈ ਕ੍ਰਿਸਟਲਾਂ ਨੂੰ ਮਰੋੜਦਾ ਹੈ, ਅਤੇ ਫਿਲਟਰਾਂ ਨਾਲ ਰੰਗ ਜੋੜਦਾ ਹੈ।",
  "ਐਮਿਸਿਵ ਪਰਿਵਾਰ ਹਰ ਪਿਕਸਲ ਵਿੱਚ ਖੁਦ ਰੌਸ਼ਨੀ ਬਣਾਉਂਦਾ ਹੈ, ਇਸ ਲਈ ਕਾਲੇ ਦਾ ਮਤਲਬ ਸੱਚਮੁੱਚ ਬੰਦ ਹੋ ਸਕਦਾ ਹੈ।",
  "ਹਰ ਰੂਪ ਕੁਝ ਨਾ ਕੁਝ ਵਟਾਂਦਰਾ ਕਰਦਾ ਹੈ: ਚਮਕ ਦੇ ਵਿਰੁੱਧ ਡੂੰਘੇ ਕਾਲੇ, ਲਾਗਤ ਦੇ ਵਿਰੁੱਧ ਵਿਸ਼ਾਲ ਰੰਗ, ਬਰਨ-ਇਨ ਜੋਖਮ ਦੇ ਵਿਰੁੱਧ ਪਤਲੇ ਪੈਨਲ।",
  "ਪਿਕਸਲ ਤਕਨਾਲੋਜੀ ਵਿਕਸਤ ਹੁੰਦੀ ਰਹਿੰਦੀ ਹੈ, ਅਤੇ ਅਗਲੇ ਤੋਂ ਅਗਲਾ ਐਪੀਸੋਡ ਸਕ੍ਰੀਨਾਂ ਵਿੱਚ ਡੂੰਘਾਈ ਨਾਲ ਜਾਵੇਗਾ।"],
 ["ਪਿੱਛੇ ਹਟੋ, ਅਤੇ ਇੱਕ ਪੈਟਰਨ ਇਸ ਐਪੀਸੋਡ ਦੇ ਹਰ ਡਿਸਪਲੇ ਵਿੱਚੋਂ ਲੰਘਦਾ ਹੈ।",
  "ਹਰ ਤਕਨਾਲੋਜੀ ਚਾਰ ਚੀਜ਼ਾਂ ਵਿੱਚ ਇੱਕ ਵਪਾਰ ਹੈ: ਇਸਦੇ ਕਾਲੇ ਕਿੰਨੇ ਡੂੰਘੇ ਹਨ, ਇਹ ਕਿੰਨੀ ਚਮਕਦਾਰ ਹੋ ਸਕਦੀ ਹੈ, ਇਹ ਕਿੰਨੀ ਵੱਡੀ ਹੋ ਸਕਦੀ ਹੈ, ਅਤੇ ਇਸਦੀ ਕੀਮਤ ਕਿੰਨੀ ਹੈ।",
  "CRT ਕਾਲਿਆਂ ਉੱਤੇ ਜਿੱਤਿਆ ਅਤੇ ਆਕਾਰ ਉੱਤੇ ਹਾਰਿਆ।",
  "ਪ੍ਰੋਜੈਕਟਰ ਆਕਾਰ ਉੱਤੇ ਜਿੱਤਦੇ ਹਨ ਅਤੇ ਕਮਰੇ ਦੀ ਰੌਸ਼ਨੀ ਨਾਲ ਲੜਦੇ ਹਨ।",
  "ਸਕ੍ਰੀਨਾਂ ਇੱਕ ਦਰਜਨ ਵੱਖ-ਵੱਖ ਤਰੀਕਿਆਂ ਨਾਲ ਅੰਤਰ ਵੰਡਦੀਆਂ ਹਨ।",
  "ਕੋਈ ਮੁਫ਼ਤ ਲੰਚ ਨਹੀਂ ਹੈ, ਅਤੇ ਕੋਈ ਸੰਪੂਰਨ ਡਿਸਪਲੇ ਨਹੀਂ ਹੈ।",
  "ਇਹੀ ਕਾਰਨ ਹੈ ਕਿ ਬੁਨਿਆਦੀ ਗੱਲਾਂ ਪਹਿਲਾਂ ਆਉਂਦੀਆਂ ਹਨ: ਇੱਕ ਵਾਰ ਜਦੋਂ ਤੁਸੀਂ ਵਪਾਰ ਨੂੰ ਪੜ੍ਹ ਸਕਦੇ ਹੋ, ਤਾਂ ਖਰੀਦਦਾਰੀ ਸੂਚੀ ਆਪਣੇ ਆਪ ਨੂੰ ਪੜ੍ਹਦੀ ਹੈ।"],
]
LANGS = {"fr": FR, "es": ES, "it": IT, "pt": PT, "zh": ZH, "pa": PA}
def srt_time(t):
    h=int(t//3600); m=int((t%3600)//60); s=int(t%60); ms=int(round((t-int(t))*1000))
    if ms==1000: s+=1; ms=0
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
def weight(s, lang): return len(s) if lang=="zh" else len(s.split())
def beat_chunks(beat, lang):
    """Cues for one beat: every sentence chunked by panels.cue_chunks.
    English uses the PIL line measure too, so its cues are identical
    to the burned portrait .ass cues."""
    measure = (lambda t: len(panels.cap_lines(t))) if lang == "en" else None
    return [c for s in beat for c in panels.cue_chunks(s, lang, measure)]


def write_srt(lang, beats):
    cues=[]; off=0.0
    for bi, sents in enumerate(beats):
        d=SEG[bi]; chunks=beat_chunks(sents,lang); tot=sum(weight(c,lang) for c in chunks); t=off
        for c in chunks:
            dd=d*weight(c,lang)/tot
            cues.append((t,t+dd,c)); t+=dd
        off+=d
    lines=[]
    for i,(a,b,s) in enumerate(cues,1): lines.append(f"{i}\n{srt_time(a)} --> {srt_time(b)}\n{s}\n")
    path=os.path.join(SUBS,f"ep16-display-fundamentals.{lang}.srt")
    open(path,"w").write("\n".join(lines))
    return len(cues), cues[-1][1]
if __name__=="__main__":
    assert [len(b) for b in EN]==[len(b) for b in FR]==[len(b) for b in ES]==[len(b) for b in IT]==[len(b) for b in PT]==[len(b) for b in ZH]==[len(b) for b in PA], ([len(b) for b in EN],[len(b) for b in FR])
    names={"fr":"Français","es":"Español","it":"Italiano","pt":"Português","zh":"中文","pa":"ਪੰਜਾਬੀ"}
    for lang,beats in LANGS.items():
        md=f"# Episode 16 — Display Fundamentals — script ({lang})\n\nMachine draft — native review recommended before publishing.\n\n"
        for i,sents in enumerate(beats,1): md+=f"## Beat {i}\n\"{' '.join(sents)}\"\n\n"
        open(os.path.join(HERE,f"script.{lang}.md"),"w").write(md)
    for lang,beats in [("en",EN)]+list(LANGS.items()):
        n,last=write_srt(lang,beats); print(lang, n, f"last={last:.2f}")
