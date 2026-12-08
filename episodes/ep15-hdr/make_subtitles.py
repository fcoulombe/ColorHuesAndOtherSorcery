#!/usr/bin/env python3
"""Sentence-level subtitles for Episode 13 — What is HDR?, in 7 languages.

English sentences come from panels.DISPLAY. Translations are sentence-aligned
1:1 with the English (same sentences, same order, same beat structure), using
i18n/glossary.md renderings for core terms (color space, bit depth, banding,
display/screen). Timing: within each beat, every sentence gets a share of the
beat's final segment duration proportional to its word count (character count
for zh) — the word-share method of panels.write_ass. Beat offsets are
cumulative segment durations from the plain episode build.

Outputs: script.<lang>.md for fr/es/it/pt/zh/pa and
subtitles/ep15-hdr.<lang>.srt for all 7 languages (en included).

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
import panels  # noqa: E402

SUBS = os.path.join(HERE, "subtitles")
os.makedirs(SUBS, exist_ok=True)
ATEMPO = 0.92


EN = [panels.split_sentences(t) for t in panels.DISPLAY]

FR = [
    ["Qu'est-ce que le HDR ?",
     "La vidéo à grande plage dynamique n'est pas un seul truc.",
     "C'est un ensemble.",
     "De nouvelles fonctions de transfert, PQ ou HLG, remplacent l'ancienne courbe gamma.",
     "Le gamut de couleurs s'élargit, jusqu'à Rec.2020.",
     "Et la profondeur de couleur passe à dix ou douze bits, pour que la plage élargie ne se désagrège pas en bandes.",
     "Tout cet ensemble, c'est ce que Rec.2100 standardise, et nous détaillons cette norme dans l'épisode dix."],
    ["Commençons par la couleur.",
     "Mesurez un gamut par rapport à toutes les couleurs qu'un humain peut voir, le diagramme CIE 1931, et les écarts sont frappants.",
     "Rec.2020 couvre soixante-quinze virgule huit pour cent de toutes les couleurs visibles.",
     "DCI-P3 en couvre cinquante-trois virgule six pour cent.",
     "Rec.709, l'ancien standard SDR, n'en couvre que trente-cinq virgule neuf pour cent.",
     "Un gamut plus large étire davantage les mêmes bits — c'est pourquoi la livraison HDR utilise dix ou douze bits, et pourquoi des formats de production comme ACES stockent l'image en flottants demi-précision de seize bits, pour garder des dégradés lisses.",
     "Et ACES, le système d'encodage de l'Academy, a été conçu exactement pour ce travail."],
    ["Passons à la fonction de transfert.",
     "PQ, le Perceptual Quantizer, publié sous le nom SMPTE ST 2084, remplace complètement le gamma.",
     "Ses valeurs, de zéro à un, correspondent à zéro à dix mille candelas par mètre carré : dix mille nits.",
     "Il est construit autour de notre perception réelle du banding.",
     "Douze bits de PQ ne montrent aucun banding visible, là où une simple courbe de puissance étirée à la même plage en exigerait quinze.",
     "PQ est le moteur au cœur de HDR10, HDR10+ et Dolby Vision."],
    ["HLG, Hybrid Log-Gamma, prend une autre route.",
     "Il a été développé conjointement par la BBC et la NHK.",
     "Dans les ombres, il se comporte comme la courbe gamma familière.",
     "Dans les hautes lumières, il passe à une courbe logarithmique, d'où son nom hybride.",
     "Parce que sa moitié d'ombre suit la courbe gamma familière, HLG est rétrocompatible : un écran SDR qui peut traiter le conteneur Rec. 2020 peut quand même afficher une image regardable.",
     "Le format HLG lui-même associe les primaires BT.2020 à une profondeur de dix bits."],
    ["Une luminosité aussi extrême a besoin d'instructions.",
     "HDR10 transporte des métadonnées statiques : une seule description pour tout le film.",
     "ST 2086 enregistre le volume de couleur de l'écran d'étalonnage, tandis que MaxCLL et MaxFALL enregistrent le pixel le plus lumineux et l'image moyenne la plus lumineuse.",
     "Utile, mais fixe.",
     "HDR10+ rend ces métadonnées dynamiques : elles se mettent à jour scène par scène, voire image par image, pour que chaque écran fasse son tone mapping avec l'image complète, pas avec une moyenne devinée."],
    ["Dolby Vision est arrivé en premier.",
     "Lancé en deux mille quatorze, ce fut le premier format HDR disponible.",
     "Il utilise aussi des métadonnées dynamiques, ajustant l'image plan par plan ou image par image, selon ce que votre écran peut réellement faire.",
     "Certains profils livrent deux couches : une couche de base, plus une couche d'amélioration qui reconstruit l'image en pleine qualité par-dessus.",
     "Et ses écrans d'étalonnage doivent couvrir au moins quatre-vingt-dix-neuf pour cent de DCI-P3.",
     "Le HDR, au fond, c'est la plage, la couleur et les instructions, qui travaillent ensemble."],
]

ES = [
    ["¿Qué es el HDR?",
     "El vídeo de alto rango dinámico no es un solo truco.",
     "Es un paquete.",
     "Nuevas funciones de transferencia, PQ o HLG, sustituyen a la antigua curva gamma.",
     "La gama de colores se amplía, hasta Rec.2020.",
     "Y la profundidad de color crece a diez o doce bits, para que el rango mayor no se deshaga en bandas.",
     "Todo ese paquete es lo que Rec.2100 estandariza, y el episodio diez desglosa ese estándar."],
    ["Empecemos por el color.",
     "Mide una gama frente a todos los colores que un humano puede ver, el diagrama CIE 1931, y las diferencias son enormes.",
     "Rec.2020 cubre el setenta y cinco coma ocho por ciento de todos los colores visibles.",
     "DCI-P3 cubre el cincuenta y tres coma seis por ciento.",
     "Rec.709, el antiguo estándar SDR, cubre solo el treinta y cinco coma nueve por ciento.",
     "Una gama más amplia estira más los mismos bits — por eso la entrega HDR usa diez o doce bits, y por eso formatos de producción como ACES almacenan la imagen como flotantes de dieciséis bits en media precisión, para mantener degradados suaves.",
     "Y ACES, el sistema de codificación de la Academia, fue creado exactamente para ese trabajo."],
    ["Ahora, la función de transferencia.",
     "PQ, el Perceptual Quantizer, publicado como SMPTE ST 2084, sustituye por completo al gamma.",
     "Sus valores, de cero a uno, corresponden a cero a diez mil candelas por metro cuadrado: diez mil nits.",
     "Está construido en torno a cómo percibimos realmente las bandas.",
     "Doce bits de PQ no muestran ninguna banda visible, donde una simple curva de potencia estirada al mismo rango necesitaría quince bits.",
     "PQ es el motor dentro de HDR10, HDR10+ y Dolby Vision."],
    ["HLG, Hybrid Log-Gamma, toma otro camino.",
     "Fue desarrollado conjuntamente por la BBC y la NHK.",
     "En las sombras se comporta como la familiar curva gamma.",
     "En las luces altas cambia a una curva logarítmica, de donde viene su nombre híbrido.",
     "Como su mitad de sombra sigue la curva gamma familiar, HLG es retrocompatible: una pantalla SDR que puede manejar el contenedor Rec. 2020 aún puede mostrar una imagen aceptable.",
     "El propio formato HLG combina primarios BT.2020 con una profundidad de diez bits."],
    ["Un brillo tan extremo necesita instrucciones.",
     "HDR10 lleva metadatos estáticos: una sola descripción para toda la película.",
     "ST 2086 registra el volumen de color de la pantalla de masterización, mientras que MaxCLL y MaxFALL registran el píxel más brillante y el fotograma medio más brillante.",
     "Útil, pero fijo.",
     "HDR10+ hace esos metadatos dinámicos: se actualizan escena a escena, o incluso fotograma a fotograma, para que cada pantalla haga el mapeo tonal con la imagen completa, no con una media aproximada."],
    ["Dolby Vision llegó primero.",
     "Lanzado en dos mil catorce, fue el primer formato HDR disponible.",
     "También usa metadatos dinámicos, ajustando la imagen plano a plano o fotograma a fotograma, según lo que tu pantalla puede hacer realmente.",
     "Algunos perfiles entregan dos capas: una capa base, más una capa de mejora que reconstruye la imagen a plena calidad encima.",
     "Y sus pantallas de masterización deben cubrir al menos el noventa y nueve por ciento de DCI-P3.",
     "El HDR, al final, es rango, color e instrucciones, trabajando juntos."],
]

IT = [
    ["Che cos'è l'HDR?",
     "Il video ad alta gamma dinamica non è un solo trucco.",
     "È un pacchetto.",
     "Nuove funzioni di trasferimento, PQ o HLG, sostituiscono la vecchia curva gamma.",
     "Il gamut dei colori si allarga, fino a Rec.2020.",
     "E la profondità di colore cresce a dieci o dodici bit, così l'intervallo più grande non si sfalda in bande.",
     "Tutto quel pacchetto è ciò che Rec.2100 standardizza, e l'episodio dieci scompone quello standard."],
    ["Partiamo dal colore.",
     "Misura un gamut rispetto a ogni colore che un umano può vedere, il diagramma CIE 1931, e i divari sono netti.",
     "Rec.2020 copre il settantacinque virgola otto per cento di tutti i colori visibili.",
     "DCI-P3 copre il cinquantatré virgola sei per cento.",
     "Rec.709, il vecchio standard SDR, copre solo il trentacinque virgola nove per cento.",
     "Un gamut più ampio allunga di più gli stessi bit — ecco perché la consegna HDR usa dieci o dodici bit, e perché formati di produzione come ACES memorizzano l'immagine come float a sedici bit in mezza precisione, per mantenere i gradienti lisci.",
     "E ACES, il sistema di codifica dell'Academy, è stato creato esattamente per questo lavoro."],
    ["Ora la funzione di trasferimento.",
     "PQ, il Perceptual Quantizer, pubblicato come SMPTE ST 2084, sostituisce completamente il gamma.",
     "I suoi valori, da zero a uno, corrispondono a zero a diecimila candele per metro quadrato: diecimila nit.",
     "È costruito attorno a come percepiamo davvero il banding.",
     "Dodici bit di PQ non mostrano alcun banding visibile, dove una semplice curva di potenza allungata allo stesso intervallo ne richiederebbe quindici.",
     "PQ è il motore dentro HDR10, HDR10+ e Dolby Vision."],
    ["HLG, Hybrid Log-Gamma, prende un'altra strada.",
     "È stato sviluppato congiuntamente da BBC e NHK.",
     "Nelle ombre si comporta come la familiare curva gamma.",
     "Nelle alte luci passa a una curva logaritmica, da cui viene il suo nome ibrido.",
     "Poiché la sua metà d'ombra segue la familiare curva gamma, HLG è retrocompatibile: uno schermo SDR che può gestire il contenitore Rec. 2020 può comunque mostrare un'immagine guardabile.",
     "Il formato HLG stesso abbina i primari BT.2020 a una profondità di dieci bit."],
    ["Una luminosità così estrema ha bisogno di istruzioni.",
     "HDR10 trasporta metadati statici: una sola descrizione per l'intero film.",
     "ST 2086 registra il volume di colore dello schermo di mastering, mentre MaxCLL e MaxFALL registrano il pixel più luminoso e il fotogramma medio più luminoso.",
     "Utile, ma fisso.",
     "HDR10+ rende quei metadati dinamici: si aggiornano scena per scena, o persino fotogramma per fotogramma, così ogni schermo fa la mappatura tonale con l'immagine completa, non con una media indovinata."],
    ["Dolby Vision è arrivato per primo.",
     "Lanciato nel duemilaquattordici, è stato il primo formato HDR disponibile.",
     "Usa anch'esso metadati dinamici, regolando l'immagine inquadratura per inquadratura o fotogramma per fotogramma, in base a ciò che il tuo schermo può davvero fare.",
     "Alcuni profili consegnano due strati: uno strato base, più uno strato di miglioramento che ricostruisce sopra l'immagine a piena qualità.",
     "E i suoi schermi di mastering devono coprire almeno il novantanove per cento di DCI-P3.",
     "L'HDR, alla fine, è intervallo, colore e istruzioni, che lavorano insieme."],
]

PT = [
    ["O que é o HDR?",
     "O vídeo de alto alcance dinâmico não é um só truque.",
     "É um pacote.",
     "Novas funções de transferência, PQ ou HLG, substituem a antiga curva gama.",
     "A gama de cores alarga-se, até Rec.2020.",
     "E a profundidade de cor cresce para dez ou doze bits, para que o intervalo maior não se desfaça em bandas.",
     "Todo esse pacote é o que Rec.2100 padroniza, e o episódio dez decompõe esse padrão."],
    ["Comecemos pela cor.",
     "Meça uma gama contra todas as cores que um humano consegue ver, o diagrama CIE 1931, e as diferenças são gritantes.",
     "Rec.2020 cobre setenta e cinco vírgula oito por cento de todas as cores visíveis.",
     "DCI-P3 cobre cinquenta e três vírgula seis por cento.",
     "Rec.709, o antigo padrão SDR, cobre apenas trinta e cinco vírgula nove por cento.",
     "Uma gama mais ampla estica mais os mesmos bits — é por isso que a entrega HDR usa dez ou doze bits, e por isso formatos de produção como o ACES armazenam a imagem como floats de dezesseis bits em meia precisão, para manter gradientes suaves.",
     "E o ACES, o sistema de codificação da Academia, foi criado exatamente para esse trabalho."],
    ["Agora a função de transferência.",
     "O PQ, Perceptual Quantizer, publicado como SMPTE ST 2084, substitui completamente o gama.",
     "Os seus valores, de zero a um, correspondem a zero a dez mil candelas por metro quadrado: dez mil nits.",
     "Ele é construído em torno de como percebemos realmente o banding.",
     "Doze bits de PQ não mostram nenhum banding visível, onde uma simples curva de potência esticada ao mesmo intervalo precisaria de quinze bits.",
     "O PQ é o motor dentro de HDR10, HDR10+ e Dolby Vision."],
    ["O HLG, Hybrid Log-Gamma, segue outro caminho.",
     "Foi desenvolvido conjuntamente pela BBC e pela NHK.",
     "Nas sombras, comporta-se como a familiar curva gama.",
     "Nos realces, muda para uma curva logarítmica, de onde vem o seu nome híbrido.",
     "Como a sua metade de sombra segue a familiar curva gama, o HLG é retrocompatível: uma tela SDR que consegue lidar com o contêiner Rec. 2020 ainda consegue mostrar uma imagem assistível.",
     "O próprio formato HLG combina primárias BT.2020 com profundidade de dez bits."],
    ["Um brilho tão extremo precisa de instruções.",
     "O HDR10 transporta metadados estáticos: uma só descrição para o filme inteiro.",
     "O ST 2086 regista o volume de cor da tela de masterização, enquanto MaxCLL e MaxFALL registam o pixel mais brilhante e o quadro médio mais brilhante.",
     "Útil, mas fixo.",
     "O HDR10+ torna esses metadados dinâmicos: atualizam cena a cena, ou até quadro a quadro, para que cada tela faça o mapeamento tonal com a imagem completa, não com uma média chutada."],
    ["O Dolby Vision chegou primeiro.",
     "Lançado em dois mil e catorze, foi o primeiro formato HDR disponível.",
     "Também usa metadados dinâmicos, ajustando a imagem plano a plano ou quadro a quadro, conforme o que a sua tela realmente consegue fazer.",
     "Alguns perfis entregam duas camadas: uma camada base, mais uma camada de melhoria que reconstrói a imagem em plena qualidade por cima.",
     "E as suas telas de masterização têm de cobrir pelo menos noventa e nove por cento de DCI-P3.",
     "O HDR, no fim, é intervalo, cor e instruções, a trabalhar juntos."],
]

ZH = [
    ["什么是 HDR？",
     "高动态范围视频不是单一的技巧。",
     "它是一个整体方案。",
     "新的传递函数 PQ 或 HLG 取代了旧的伽马曲线。",
     "色域随之扩大，一直到 Rec.2020。",
     "位深也增长到十位或十二位，这样更大的范围就不会碎成色带。",
     "这一整套方案，正是 Rec.2100 所标准化的内容，我们将在第十集中拆解这一标准。"],
    ["先从颜色说起。",
     "拿一个色域去对照人类能看到的全部颜色，也就是 CIE 1931 色度图，差距非常明显。",
     "Rec.2020 覆盖了全部可见颜色的百分之七十五点八。",
     "DCI-P3 覆盖百分之五十三点六。",
     "Rec.709，也就是旧的 SDR 标准，只覆盖百分之三十五点九。",
     "更宽的色域会把同样的比特拉得更开——这就是为什么 HDR 交付使用十位或十二位，也是为什么 ACES 等制作格式把画面存为十六位半浮点数，以保持渐变平滑。",
     "而 ACES，学院的编码系统，正是为这项工作而建的。"],
    ["现在看传递函数。",
     "PQ，即感知量化器，以 SMPTE ST 2084 的名义发布，它彻底取代了伽马。",
     "它的数值从零到一，对应每平方米零到一万坎德拉：一万尼特。",
     "它围绕我们对色带的真实感知而设计。",
     "十二位的 PQ 完全看不到色带，而一条简单的幂曲线拉伸到同样的范围则需要十五位。",
     "PQ 是 HDR10、HDR10+ 和杜比视界内部的引擎。"],
    ["HLG，混合对数伽马，走的是另一条路。",
     "它由 BBC 和 NHK 联合开发。",
     "在阴影部分，它的行为就像熟悉的伽马曲线。",
     "在高光部分，它切换到对数曲线，这正是它混合之名的由来。",
     "因为它的阴影一半遵循熟悉的伽马曲线，HLG 具有向后兼容性：能处理 Rec. 2020 容器的 SDR 显示器仍然能显示出可以观看的画面。",
     "HLG 格式本身将 BT.2020 原色与十位位深搭配在一起。"],
    ["如此极端的亮度需要说明书。",
     "HDR10 携带静态元数据：对整部影片只有一份描述。",
     "ST 2086 记录母带显示器的色量，而 MaxCLL 和 MaxFALL 分别记录最亮的像素和最亮的平均帧。",
     "有用，但却是固定的。",
     "HDR10+ 让元数据变成动态的：逐个场景、甚至逐帧更新，这样每台显示器都用完整的画面信息做色调映射，而不是一个平均的猜测。"],
    ["杜比视界是最早出现的。",
     "它在二零一四年推出，是第一个可用的 HDR 格式。",
     "它同样使用动态元数据，逐镜或逐帧调整画面，以匹配你的显示器真正能做到的程度。",
     "某些档次会交付两层：一个基础层，再加一个增强层，在上面重建出全质量的图像。",
     "它的母带显示器必须覆盖至少百分之九十九的 DCI-P3。",
     "HDR 归根结底，是范围、颜色和说明书三者协同工作。"],
]

PA = [
    ["HDR ਕੀ ਹੈ?",
     "ਉੱਚ ਡਾਇਨਾਮਿਕ ਰੇਂਜ ਵੀਡੀਓ ਕੋਈ ਇੱਕ ਚਾਲ ਨਹੀਂ ਹੈ।",
     "ਇਹ ਇੱਕ ਪੈਕੇਜ ਹੈ।",
     "ਨਵੇਂ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ, PQ ਜਾਂ HLG, ਪੁਰਾਣੀ ਗਾਮਾ ਕਰਵ ਦੀ ਥਾਂ ਲੈਂਦੇ ਹਨ।",
     "ਰੰਗ ਗੈਮਟ ਚੌੜਾ ਹੋ ਜਾਂਦਾ ਹੈ, Rec.2020 ਤੱਕ।",
     "ਅਤੇ ਬਿੱਟ ਡੂੰਘਾਈ ਦਸ ਜਾਂ ਬਾਰਾਂ ਬਿੱਟ ਤੱਕ ਵਧ ਜਾਂਦੀ ਹੈ, ਤਾਂ ਜੋ ਵੱਡੀ ਰੇਂਜ ਪੱਟੀਆਂ ਵਿੱਚ ਨਾ ਟੁੱਟੇ।",
     "ਉਹ ਸਾਰਾ ਪੈਕੇਜ ਉਹੀ ਹੈ ਜਿਸਨੂੰ Rec.2100 ਮਿਆਰੀ ਬਣਾਉਂਦਾ ਹੈ, ਅਤੇ ਐਪੀਸੋਡ ਦਸ ਉਸ ਮਿਆਰ ਨੂੰ ਵਿਸਥਾਰ ਨਾਲ ਸਮਝਾਉਂਦਾ ਹੈ।"],
    ["ਰੰਗ ਤੋਂ ਸ਼ੁਰੂ ਕਰੋ।",
     "ਕਿਸੇ ਗੈਮਟ ਨੂੰ ਹਰ ਉਸ ਰੰਗ ਨਾਲ ਮਾਪੋ ਜੋ ਮਨੁੱਖ ਵੇਖ ਸਕਦਾ ਹੈ, CIE 1931 ਡਾਇਆਗ੍ਰਾਮ, ਅਤੇ ਫ਼ਰਕ ਬਹੁਤ ਸਪਸ਼ਟ ਹਨ।",
     "Rec.2020 ਸਾਰੇ ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਰੰਗਾਂ ਦਾ ਪਚੱਤਰ ਪੁਆਇੰਟ ਅੱਠ ਪ੍ਰਤੀਸ਼ਤ ਕਵਰ ਕਰਦਾ ਹੈ।",
     "DCI-P3 ਤਰਵੰਜਾ ਪੁਆਇੰਟ ਛੇ ਪ੍ਰਤੀਸ਼ਤ ਕਵਰ ਕਰਦਾ ਹੈ।",
     "Rec.709, ਪੁਰਾਣਾ SDR ਮਿਆਰ, ਸਿਰਫ਼ ਪੈਂਤੀ ਪੁਆਇੰਟ ਨੌਂ ਪ੍ਰਤੀਸ਼ਤ ਕਵਰ ਕਰਦਾ ਹੈ।",
     "ਚੌੜਾ ਗੈਮਟ ਉਹਨਾਂ ਹੀ ਬਿੱਟਾਂ ਨੂੰ ਹੋਰ ਫੈਲਾਉਂਦਾ ਹੈ — ਇਸੇ ਲਈ HDR ਡਿਲਿਵਰੀ ਦਸ ਜਾਂ ਬਾਰਾਂ ਬਿੱਟ ਵਰਤਦੀ ਹੈ, ਅਤੇ ਇਸੇ ਲਈ ACES ਵਰਗੇ ਉਤਪਾਦਨ ਫਾਰਮੈਟ ਤਸਵੀਰ ਨੂੰ ਸੋਲਾਂ-ਬਿੱਟ ਅੱਧ-ਫਲੋਟਾਂ ਵਜੋਂ ਸਟੋਰ ਕਰਦੇ ਹਨ, ਤਾਂ ਜੋ ਗਰੇਡੀਐਂਟ ਨਿਰਵਿਘਨ ਰਹਿਣ।",
     "ਅਤੇ ACES, ਅਕੈਡਮੀ ਦਾ ਏਨਕੋਡਿੰਗ ਸਿਸਟਮ, ਠੀਕ ਇਸੇ ਕੰਮ ਲਈ ਬਣਾਇਆ ਗਿਆ ਸੀ।"],
    ["ਹੁਣ ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ।",
     "PQ, ਪਰਸੈਪਚੁਅਲ ਕੁਆਂਟਾਈਜ਼ਰ, SMPTE ST 2084 ਵਜੋਂ ਪ੍ਰਕਾਸ਼ਿਤ, ਗਾਮਾ ਦੀ ਪੂਰੀ ਤਰ੍ਹਾਂ ਥਾਂ ਲੈਂਦਾ ਹੈ।",
     "ਇਸਦੇ ਮੁੱਲ, ਜ਼ੀਰੋ ਤੋਂ ਇੱਕ ਤੱਕ, ਜ਼ੀਰੋ ਤੋਂ ਦਸ ਹਜ਼ਾਰ ਕੈਂਡੇਲਾ ਪ੍ਰਤੀ ਵਰਗ ਮੀਟਰ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ: ਦਸ ਹਜ਼ਾਰ ਨਿਟਸ।",
     "ਇਹ ਇਸ ਗੱਲ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਬਣਾਇਆ ਗਿਆ ਹੈ ਕਿ ਅਸੀਂ ਅਸਲ ਵਿੱਚ ਬੈਂਡਿੰਗ ਨੂੰ ਕਿਵੇਂ ਵੇਖਦੇ ਹਾਂ।",
     "PQ ਦੇ ਬਾਰਾਂ ਬਿੱਟ ਕੋਈ ਦਿਖਾਈ ਦੇਣ ਵਾਲੀ ਬੈਂਡਿੰਗ ਨਹੀਂ ਦਿਖਾਉਂਦੇ, ਜਦਕਿ ਉਸੇ ਰੇਂਜ ਤੱਕ ਖਿੱਚੀ ਇੱਕ ਸਧਾਰਨ ਪਾਵਰ ਕਰਵ ਨੂੰ ਪੰਦਰਾਂ ਬਿੱਟ ਚਾਹੀਦੇ ਹੋਣਗੇ।",
     "PQ HDR10, HDR10+ ਅਤੇ Dolby Vision ਦੇ ਅੰਦਰ ਦਾ ਇੰਜਣ ਹੈ।"],
    ["HLG, ਹਾਈਬ੍ਰਿਡ ਲੌਗ-ਗਾਮਾ, ਇੱਕ ਹੋਰ ਰਾਹ ਲੈਂਦਾ ਹੈ।",
     "ਇਹ BBC ਅਤੇ NHK ਵੱਲੋਂ ਸਾਂਝੇ ਤੌਰ 'ਤੇ ਵਿਕਸਿਤ ਕੀਤਾ ਗਿਆ ਸੀ।",
     "ਛਾਵਾਂ ਵਿੱਚ ਇਹ ਜਾਣੀ-ਪਛਾਣੀ ਗਾਮਾ ਕਰਵ ਵਾਂਗ ਵਿਵਹਾਰ ਕਰਦਾ ਹੈ।",
     "ਹਾਈਲਾਈਟਸ ਵਿੱਚ ਇਹ ਲਘੂਗਣਕ ਕਰਵ ਵੱਲ ਬਦਲ ਜਾਂਦਾ ਹੈ, ਜਿੱਥੋਂ ਇਸਦਾ ਹਾਈਬ੍ਰਿਡ ਨਾਂ ਆਉਂਦਾ ਹੈ।",
     "ਕਿਉਂਕਿ ਇਸਦਾ ਛਾਂ ਵਾਲਾ ਅੱਧ ਜਾਣੀ-ਪਛਾਣੀ ਗਾਮਾ ਵਕਰ ਦੀ ਪਾਲਣਾ ਕਰਦਾ ਹੈ, HLG ਪਿਛੇ ਵੱਲ ਅਨੁਕੂਲ ਹੈ: ਇੱਕ SDR ਡਿਸਪਲੇ ਜੋ Rec. 2020 ਕੰਟੇਨਰ ਨੂੰ ਸੰਭਾਲ ਸਕਦੀ ਹੈ, ਅਜੇ ਵੀ ਵੇਖਣਯੋਗ ਤਸਵੀਰ ਦਿਖਾ ਸਕਦੀ ਹੈ।",
     "HLG ਫਾਰਮੈਟ ਖੁਦ BT.2020 ਪ੍ਰਾਇਮਰੀਆਂ ਨੂੰ ਦਸ-ਬਿੱਟ ਡੂੰਘਾਈ ਨਾਲ ਜੋੜਦਾ ਹੈ।"],
    ["ਇੰਨੀ ਅਤਿ ਚਮਕ ਨੂੰ ਹਦਾਇਤਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।",
     "HDR10 ਸਥਿਰ ਮੈਟਾਡਾਟਾ ਰੱਖਦਾ ਹੈ: ਸਾਰੀ ਫ਼ਿਲਮ ਲਈ ਇੱਕ ਵਰਣਨ।",
     "ST 2086 ਮਾਸਟਰਿੰਗ ਡਿਸਪਲੇ ਦਾ ਰੰਗ ਵਾਲੀਅਮ ਦਰਜ ਕਰਦਾ ਹੈ, ਜਦਕਿ MaxCLL ਅਤੇ MaxFALL ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਪਿਕਸਲ ਅਤੇ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਔਸਤ ਫ੍ਰੇਮ ਦਰਜ ਕਰਦੇ ਹਨ।",
     "ਫਾਇਦੇਮੰਦ ਹੈ, ਪਰ ਸਥਿਰ ਹੈ।",
     "HDR10+ ਉਸ ਮੈਟਾਡਾਟਾ ਨੂੰ ਗਤੀਸ਼ੀਲ ਬਣਾਉਂਦਾ ਹੈ: ਇਹ ਦ੍ਰਿਸ਼ ਦਰ ਦ੍ਰਿਸ਼, ਜਾਂ ਫ੍ਰੇਮ ਦਰ ਫ੍ਰੇਮ ਵੀ ਅਪਡੇਟ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਜੋ ਹਰ ਡਿਸਪਲੇ ਪੂਰੀ ਤਸਵੀਰ ਨਾਲ ਟੋਨ-ਮੈਪ ਕਰੇ, ਇੱਕ ਔਸਤ ਅੰਦਾਜ਼ੇ ਨਾਲ ਨਹੀਂ।"],
    ["Dolby Vision ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਆਇਆ।",
     "ਦੋ ਹਜ਼ਾਰ ਚੌਦਾਂ ਵਿੱਚ ਲਾਂਚ ਹੋਇਆ, ਇਹ ਪਹਿਲਾ ਉਪਲਬਧ HDR ਫਾਰਮੈਟ ਸੀ।",
     "ਇਹ ਵੀ ਗਤੀਸ਼ੀਲ ਮੈਟਾਡਾਟਾ ਵਰਤਦਾ ਹੈ, ਤਸਵੀਰ ਨੂੰ ਸ਼ਾਟ ਦਰ ਸ਼ਾਟ ਜਾਂ ਫ੍ਰੇਮ ਦਰ ਫ੍ਰੇਮ ਐਡਜਸਟ ਕਰਦਾ ਹੈ, ਤਾਂ ਜੋ ਤੁਹਾਡੀ ਡਿਸਪਲੇ ਅਸਲ ਵਿੱਚ ਜੋ ਕਰ ਸਕਦੀ ਹੈ ਉਸ ਨਾਲ ਮੇਲ ਖਾਵੇ।",
     "ਕੁਝ ਪ੍ਰੋਫਾਈਲ ਦੋ ਪਰਤਾਂ ਦਿੰਦੇ ਹਨ: ਇੱਕ ਬੇਸ ਪਰਤ, ਅਤੇ ਇੱਕ ਸੁਧਾਰ ਪਰਤ ਜੋ ਉੱਪਰ ਪੂਰੀ-ਗੁਣਵੱਤਾ ਵਾਲੀ ਤਸਵੀਰ ਮੁੜ ਬਣਾਉਂਦੀ ਹੈ।",
     "ਅਤੇ ਇਸਦੀਆਂ ਮਾਸਟਰਿੰਗ ਡਿਸਪਲੇਆਂ ਨੂੰ DCI-P3 ਦਾ ਘੱਟੋ-ਘੱਟ ਨੜਿਨਵੇਂ ਪ੍ਰਤੀਸ਼ਤ ਕਵਰ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ।",
     "HDR, ਅੰਤ ਵਿੱਚ, ਰੇਂਜ, ਰੰਗ ਅਤੇ ਹਦਾਇਤਾਂ ਹਨ, ਜੋ ਇਕੱਠੇ ਕੰਮ ਕਰਦੇ ਹਨ।"],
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
    path = os.path.join(SUBS, f"ep15-hdr.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path, n


def write_script_md(lang, beats):
    titles = panels.TITLES
    out = [f"# Episode 12 — What is HDR? (High Dynamic Range) — script ({LANG_NAMES[lang]})\n",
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
