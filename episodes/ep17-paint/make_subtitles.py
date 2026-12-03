#!/usr/bin/env python3
# Translations in this file are an AI-assisted, file-in/file-out step:
# sentence-aligned text produced with an LLM (manual paste in/out by
# default; optional endpoint config in build-tools/llm_config.py).
"""Sentence-level subtitles for Episode 17 — How does paint work?, in 7 languages.

English sentences come from panels.DISPLAY (the caption text). Translations
below are sentence-aligned 1:1 with the English (same sentences, same order,
same beat structure), using i18n/glossary.md renderings for core terms
(subtractive, primary colors). Timing: within each beat, every sentence
gets a share of the beat's final segment duration proportional to its word
count (character count for zh) — the word-share method of panels.write_ass,
one cue per sentence. Beat offsets are cumulative segment durations from
the plain episode build (no sting/title offsets).

Outputs: script.<lang>.md for fr/es/it/pt/zh/pa and
subtitles/ep17-paint.<lang>.srt for all 7 languages (en included).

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
    ["La peinture est soustractive.",
     "Un écran crée la couleur en ajoutant de la lumière.",
     "La peinture fait l'inverse : elle retire de la lumière.",
     "La lumière blanche tombe sur une couche de peinture, un milieu partiellement absorbant, et la couche la filtre.",
     "Certaines longueurs d'onde sont avalées.",
     "Ce qui atteint votre œil, c'est seulement ce qui reste.",
     "Ce filtrage est le principe essentiel derrière les colorants et les pigments : dans l'impression, la photographie et la peinture."],
    ["Prenez une seule couche.",
     "Son pigment absorbe certaines longueurs d'onde, et réfléchit le reste.",
     "Une peinture que nous appelons rouge est rouge parce qu'elle absorbe la majeure partie du spectre non rouge, et vous renvoie la bande rouge.",
     "La couleur que vous voyez n'est pas quelque chose que la peinture ajoute.",
     "C'est ce que la peinture épargne : les longueurs d'onde qu'elle n'a pas retirées."],
    ["Mélanger la peinture, c'est empiler ces filtres.",
     "Ajoutez une deuxième couche, et les absorptions se multiplient : chaque couche retire sa part de ce qui reste.",
     "Dans le modèle idéal des colorants en blocs, le bleu plus le jaune donne le vert.",
     "La couche bleue retire une partie du spectre.",
     "La couche jaune en retire une autre.",
     "La bande que les deux couches laissent passer, la bande qu'elles partagent, est le vert."],
    ["La vraie peinture est moins nette.",
     "Le modèle idéal ne peut pas, à lui seul, prédire des résultats réalistes, comme le bleu et le jaune produisant du vert au lieu du gris.",
     "Prédire la réflectance d'un mélange réel, à partir de ses composants, demande un modèle plus complexe : la théorie de Kubelka–Munk.",
     "Mélanger la peinture, autrement dit, ce n'est pas simplement multiplier des spectres."],
    ["L'impression a formalisé tout cela en CMYK : cyan, magenta, jaune et noir, la plaque clé.",
     "Les encres réduisent la lumière réfléchie par le papier blanc.",
     "Le blanc est le substrat, et le noir est ce dont les encres combinées s'approchent.",
     "Mais l'encre noire mérite sa place : elle réduit la consommation d'encre, produit des tons sombres plus réguliers, et imprime un texte net.",
     "Un noir construit à un pour un pour un en CMY serait coûteux, et boueux."],
    ["Rencontrez donc les trois filtres, en tant que couleurs.",
     "Le cyan absorbe le rouge, et réfléchit la bande bleu-vert, environ quatre cent quatre-vingt-dix à cinq cent vingt nanomètres.",
     "Le magenta absorbe le vert.",
     "Il se situe à mi-chemin entre le bleu et le rouge, et le magenta d'imprimerie tire davantage sur le rouge que le magenta d'écran.",
     "Le jaune absorbe le bleu, autour de cinq cent soixante-quinze à cinq cent quatre-vingt-cinq nanomètres.",
     "Et le noir est l'absorption totale : le point final achromatique, une couleur sans chroma du tout."],
]

ES = [
    ["La pintura es sustractiva.",
     "Una pantalla crea el color sumando luz.",
     "La pintura hace lo contrario: quita luz.",
     "La luz blanca cae sobre una capa de pintura, un medio parcialmente absorbente, y la capa la filtra.",
     "Algunas longitudes de onda son tragadas.",
     "Lo que llega a tu ojo es solo lo que queda.",
     "Ese filtrado es el principio esencial detrás de los tintes y pigmentos: en la impresión, la fotografía y la pintura."],
    ["Toma una sola capa.",
     "Su pigmento absorbe algunas longitudes de onda y refleja el resto.",
     "Una pintura que llamamos roja es roja porque absorbe la mayor parte del espectro no rojo y te devuelve la banda roja.",
     "El color que ves no es algo que la pintura añada.",
     "Es lo que la pintura perdona: las longitudes de onda que no se llevó."],
    ["Mezclar pintura es apilar esos filtros.",
     "Añade una segunda capa y las absorciones se multiplican: cada capa retira su parte de lo que queda.",
     "En el modelo ideal de tintes en bloque, azul más amarillo hace verde.",
     "La capa azul retira una parte del espectro.",
     "La capa amarilla retira otra.",
     "La banda que ambas capas dejan pasar, la banda que comparten, es el verde."],
    ["La pintura real es menos ordenada.",
     "El modelo ideal no puede, por sí solo, predecir resultados realistas, como que el azul y el amarillo produzcan verde en lugar de gris.",
     "Predecir la reflectancia de una mezcla real, a partir de sus componentes, requiere un modelo más complejo: la teoría de Kubelka–Munk.",
     "Mezclar pintura, en otras palabras, no es simplemente multiplicar espectros."],
    ["La impresión formalizó todo esto como CMYK: cian, magenta, amarillo y negro, la plancha clave.",
     "Las tintas reducen la luz reflejada desde el papel blanco.",
     "El blanco es el sustrato, y el negro es aquello a lo que se acercan las tintas combinadas.",
     "Pero la tinta negra se gana su lugar: reduce el consumo de tinta, produce tonos oscuros más consistentes e imprime texto nítido.",
     "Un negro construido de uno a uno a uno en CMY sería costoso, y turbio."],
    ["Conoce entonces los tres filtros, como colores.",
     "El cian absorbe el rojo y refleja la banda azul-verde, aproximadamente de cuatrocientos noventa a quinientos veinte nanómetros.",
     "El magenta absorbe el verde.",
     "Está a mitad de camino entre el azul y el rojo, y el magenta de imprenta es más rojizo que el magenta de pantalla.",
     "El amarillo absorbe el azul, alrededor de quinientos setenta y cinco a quinientos ochenta y cinco nanómetros.",
     "Y el negro es absorción total: el punto final acromático, un color sin croma en absoluto."],
]

IT = [
    ["La pittura è sottrattiva.",
     "Uno schermo crea il colore aggiungendo luce.",
     "La pittura fa l'opposto: toglie luce.",
     "La luce bianca cade su uno strato di pittura, un mezzo parzialmente assorbente, e lo strato la filtra.",
     "Alcune lunghezze d'onda vengono inghiottite.",
     "Ciò che raggiunge il tuo occhio è solo ciò che resta.",
     "Quel filtraggio è il principio essenziale dietro coloranti e pigmenti: nella stampa, nella fotografia e nella pittura."],
    ["Prendi un singolo strato.",
     "Il suo pigmento assorbe alcune lunghezze d'onda e riflette il resto.",
     "Una pittura che chiamiamo rossa è rossa perché assorbe la maggior parte dello spettro non rosso e ti rimanda la banda rossa.",
     "Il colore che vedi non è qualcosa che la pittura aggiunge.",
     "È ciò che la pittura risparmia: le lunghezze d'onda che non ha portato via."],
    ["Mescolare la pittura significa impilare quei filtri.",
     "Aggiungi un secondo strato e gli assorbimenti si moltiplicano: ogni strato rimuove la sua parte di ciò che resta.",
     "Nel modello ideale dei coloranti a blocchi, blu più giallo fa verde.",
     "Lo strato blu rimuove una parte dello spettro.",
     "Lo strato giallo ne rimuove un'altra.",
     "La banda che entrambi gli strati lasciano passare, la banda che condividono, è il verde."],
    ["La pittura reale è meno ordinata.",
     "Il modello ideale non può, da solo, prevedere risultati realistici, come il blu e il giallo che producono verde invece di grigio.",
     "Prevedere la riflettanza di una miscela reale, a partire dai suoi componenti, richiede un modello più complesso: la teoria di Kubelka–Munk.",
     "Mescolare la pittura, in altre parole, non è semplicemente moltiplicare spettri."],
    ["La stampa ha formalizzato tutto questo come CMYK: ciano, magenta, giallo e nero, la lastra chiave.",
     "Gli inchiostri riducono la luce riflessa dalla carta bianca.",
     "Il bianco è il substrato, e il nero è ciò a cui gli inchiostri combinati si avvicinano.",
     "Ma l'inchiostro nero si merita il suo posto: riduce il consumo di inchiostro, produce toni scuri più uniformi e stampa testo nitido.",
     "Un nero costruito da uno a uno a uno in CMY sarebbe costoso, e fangoso."],
    ["Incontra quindi i tre filtri, come colori.",
     "Il ciano assorbe il rosso e riflette la banda blu-verde, circa da quattrocentonovanta a cinquecentoventi nanometri.",
     "Il magenta assorbe il verde.",
     "Si trova a metà strada tra il blu e il rosso, e il magenta da stampa è più rosso del magenta da schermo.",
     "Il giallo assorbe il blu, intorno ai cinquecentosettantacinque-cinquecentottantacinque nanometri.",
     "E il nero è assorbimento totale: il punto finale acromatico, un colore senza croma affatto."],
]

PT = [
    ["A tinta é subtrativa.",
     "Uma tela cria a cor somando luz.",
     "A tinta faz o oposto: ela tira luz.",
     "A luz branca incide sobre uma camada de tinta, um meio parcialmente absorvente, e a camada filtra-a.",
     "Alguns comprimentos de onda são engolidos.",
     "O que chega ao seu olho é apenas o que resta.",
     "Essa filtragem é o princípio essencial por trás de corantes e pigmentos: na impressão, na fotografia e na pintura."],
    ["Pegue uma única camada.",
     "O seu pigmento absorve alguns comprimentos de onda e reflete o resto.",
     "Uma tinta que chamamos de vermelha é vermelha porque absorve a maior parte do espectro não-vermelho e devolve-lhe a banda vermelha.",
     "A cor que você vê não é algo que a tinta acrescente.",
     "É o que a tinta poupa: os comprimentos de onda que ela não levou."],
    ["Misturar tinta é empilhar esses filtros.",
     "Adicione uma segunda camada e as absorções multiplicam-se: cada camada remove a sua parte do que resta.",
     "No modelo ideal de corantes em bloco, azul mais amarelo faz verde.",
     "A camada azul remove uma parte do espectro.",
     "A camada amarela remove outra.",
     "A banda que ambas as camadas deixam passar, a banda que partilham, é o verde."],
    ["A tinta real é menos arrumada.",
     "O modelo ideal não consegue, sozinho, prever resultados realistas, como o azul e o amarelo produzirem verde em vez de cinzento.",
     "Prever a refletância de uma mistura real, a partir dos seus componentes, exige um modelo mais complexo: a teoria de Kubelka–Munk.",
     "Misturar tinta, noutras palavras, não é simplesmente multiplicar espectros."],
    ["A impressão formalizou tudo isto como CMYK: ciano, magenta, amarelo e preto, a chapa-chave.",
     "As tintas reduzem a luz refletida do papel branco.",
     "O branco é o substrato, e o preto é aquilo de que as tintas combinadas se aproximam.",
     "Mas a tinta preta merece o seu lugar: reduz o consumo de tinta, produz tons escuros mais consistentes e imprime texto nítido.",
     "Um preto construído de um para um para um em CMY seria caro, e lamacento."],
    ["Conheça então os três filtros, como cores.",
     "O ciano absorve o vermelho e reflete a banda azul-verde, aproximadamente de quatrocentos e noventa a quinhentos e vinte nanómetros.",
     "O magenta absorve o verde.",
     "Fica a meio caminho entre o azul e o vermelho, e o magenta de impressão é mais avermelhado do que o magenta de tela.",
     "O amarelo absorbe o azul, por volta dos quinhentos e setenta e cinco a quinhentos e oitenta e cinco nanómetros.",
     "E o preto é absorção total: o ponto final acromático, uma cor sem croma nenhum."],
]

ZH = [
    ["绘画是减色的。",
     "屏幕通过叠加光线来制造颜色。",
     "绘画正好相反：它把光拿走。",
     "白光落在了一层颜料上——一种部分吸收的介质——这层颜料把光过滤了一遍。",
     "有些波长被吞掉了。",
     "到达你眼睛的，只是剩下的部分。",
     "这种过滤，正是染料和颜料背后的基本原理：在印刷、摄影和绘画中都是如此。"],
    ["先看单独一层。",
     "它的颜料吸收某些波长，并反射其余的波长。",
     "我们称之为红色的颜料之所以是红色，是因为它吸收了大部分非红色的光谱，并把红色波段反射回给你。",
     "你看到的颜色不是颜料添加上去的什么东西。",
     "它是颜料放过的部分：那些它没有拿走的波长。"],
    ["混合颜料，就是把这些滤光层叠起来。",
     "再加一层，吸收就会相乘：每一层都拿走剩余部分中属于它的那一份。",
     "在理想的块状染料模型中，蓝色加黄色得到绿色。",
     "蓝色层去掉了光谱的一部分。",
     "黄色层去掉了另一部分。",
     "两层都让它通过的波段，也就是它们共同的波段，是绿色。"],
    ["真实的颜料没有这么整齐。",
     "理想模型本身无法预测现实的结果，比如蓝色和黄色产生绿色而不是灰色。",
     "要从一种真实混合物的成分预测它的反射率，需要一个更复杂的模型：库贝尔卡–蒙克理论。",
     "换句话说，混合颜料并不只是把光谱相乘。"],
    ["印刷把这一切形式化为 CMYK：青色、品红色、黄色和黑色，也就是关键版。",
     "油墨减少了从白纸反射回来的光。",
     "白色是承印物，而黑色是混合油墨所接近的结果。",
     "但黑色油墨有它存在的理由：它减少油墨消耗，产生更一致的深色调，并印出锐利的文字。",
     "用一比一比一的 CMY 拼出的黑色会既昂贵又浑浊。"],
    ["那么，来认识一下这三种作为颜色的滤光层。",
     "青色吸收红色，并反射蓝绿波段，大约在四百九十到五百二十纳米之间。",
     "品红色吸收绿色。",
     "它位于蓝色和红色正中间，而印刷用的品红色比屏幕上的品红色更偏红。",
     "黄色吸收蓝色，大约在五百七十五到五百八十五纳米附近。",
     "而黑色是完全吸收：无彩色的终点，一种完全没有彩度的颜色。"],
]

PA = [
    ["ਪੇਂਟ ਘਟਾਉਵਾਂ ਹੈ।",
     "ਸਕ੍ਰੀਨ ਰੌਸ਼ਨੀ ਜੋੜ ਕੇ ਰੰਗ ਬਣਾਉਂਦੀ ਹੈ।",
     "ਪੇਂਟ ਇਸਦੇ ਉਲਟ ਕਰਦਾ ਹੈ: ਇਹ ਰੌਸ਼ਨੀ ਖੋਹ ਲੈਂਦਾ ਹੈ।",
     "ਚਿੱਟੀ ਰੌਸ਼ਨੀ ਪੇਂਟ ਦੀ ਇੱਕ ਪਰਤ 'ਤੇ ਪੈਂਦੀ ਹੈ, ਜੋ ਅੰਸ਼ਕ ਤੌਰ 'ਤੇ ਸੋਖਣ ਵਾਲਾ ਮਾਧਿਅਮ ਹੈ, ਅਤੇ ਪਰਤ ਇਸਨੂੰ ਛਾਣਦੀ ਹੈ।",
     "ਕੁਝ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਨਿਗਲ ਲਈਆਂ ਜਾਂਦੀਆਂ ਹਨ।",
     "ਤੁਹਾਡੀ ਅੱਖ ਤੱਕ ਜੋ ਪਹੁੰਚਦਾ ਹੈ, ਉਹ ਸਿਰਫ਼ ਉਹੀ ਹੈ ਜੋ ਬਚਿਆ।",
     "ਇਹੀ ਛਾਣਨਾ ਰੰਗਾਂ ਅਤੇ ਰੰਗਦਾਰ ਪਦਾਰਥਾਂ ਪਿੱਛੇ ਦਾ ਮੂਲ ਸਿਧਾਂਤ ਹੈ: ਛਪਾਈ, ਫੋਟੋਗ੍ਰਾਫੀ ਅਤੇ ਪੇਂਟਿੰਗ ਵਿੱਚ।"],
    ["ਇੱਕ ਇਕੱਲੀ ਪਰਤ ਲਓ।",
     "ਇਸਦਾ ਰੰਗਦਾਰ ਪਦਾਰਥ ਕੁਝ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਸੋਖਦਾ ਹੈ, ਅਤੇ ਬਾਕੀ ਨੂੰ ਪਰਤਾਉਂਦਾ ਹੈ।",
     "ਜਿਸ ਪੇਂਟ ਨੂੰ ਅਸੀਂ ਲਾਲ ਕਹਿੰਦੇ ਹਾਂ, ਉਹ ਲਾਲ ਇਸ ਲਈ ਹੈ ਕਿਉਂਕਿ ਉਹ ਗੈਰ-ਲਾਲ ਸਪੈਕਟ੍ਰਮ ਦਾ ਜ਼ਿਆਦਾਤਰ ਹਿੱਸਾ ਸੋਖਦਾ ਹੈ, ਅਤੇ ਲਾਲ ਪੱਟੀ ਤੁਹਾਨੂੰ ਵਾਪਸ ਪਰਤਾਉਂਦਾ ਹੈ।",
     "ਜੋ ਰੰਗ ਤੁਸੀਂ ਵੇਖਦੇ ਹੋ, ਉਹ ਕੁਝ ਅਜਿਹਾ ਨਹੀਂ ਜੋ ਪੇਂਟ ਜੋੜਦਾ ਹੋਵੇ।",
     "ਇਹ ਉਹ ਹੈ ਜੋ ਪੇਂਟ ਬਖਸ਼ਦਾ ਹੈ: ਉਹ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਜੋ ਉਸਨੇ ਖੋਹੀਆਂ ਨਹੀਂ।"],
    ["ਪੇਂਟ ਮਿਲਾਉਣ ਦਾ ਮਤਲਬ ਹੈ ਉਹਨਾਂ ਛਾਣਨਿਆਂ ਨੂੰ ਇੱਕ ਉੱਤੇ ਇੱਕ ਰੱਖਣਾ।",
     "ਦੂਜੀ ਪਰਤ ਪਾਓ, ਅਤੇ ਸੋਖਣ ਗੁਣਾ ਹੋ ਜਾਂਦਾ ਹੈ: ਹਰ ਪਰਤ ਜੋ ਬਚਿਆ ਹੈ ਉਸ ਵਿੱਚੋਂ ਆਪਣਾ ਹਿੱਸਾ ਕੱਢਦੀ ਹੈ।",
     "ਆਦਰਸ਼ ਬਲਾਕ-ਰੰਗ ਮਾਡਲ ਵਿੱਚ, ਨੀਲਾ ਅਤੇ ਪੀਲਾ ਮਿਲ ਕੇ ਹਰਾ ਬਣਦਾ ਹੈ।",
     "ਨੀਲੀ ਪਰਤ ਸਪੈਕਟ੍ਰਮ ਦਾ ਇੱਕ ਹਿੱਸਾ ਕੱਢਦੀ ਹੈ।",
     "ਪੀਲੀ ਪਰਤ ਦੂਜਾ ਹਿੱਸਾ ਕੱਢਦੀ ਹੈ।",
     "ਜਿਹੜੀ ਪੱਟੀ ਦੋਵੇਂ ਪਰਤਾਂ ਲੰਘਣ ਦਿੰਦੀਆਂ ਹਨ, ਜਿਹੜੀ ਪੱਟੀ ਉਹਨਾਂ ਦੀ ਸਾਂਝੀ ਹੈ, ਉਹ ਹਰੀ ਹੈ।"],
    ["ਅਸਲੀ ਪੇਂਟ ਘੱਟ ਸਾਫ਼-ਸੁਥਰਾ ਹੁੰਦਾ ਹੈ।",
     "ਆਦਰਸ਼ ਮਾਡਲ ਆਪਣੇ ਆਪ ਅਸਲੀ ਨਤੀਜਿਆਂ ਦੀ ਭਵਿੱਖਬਾਣੀ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਜਿਵੇਂ ਨੀਲੇ ਅਤੇ ਪੀਲੇ ਦਾ ਸਲੇਟੀ ਦੀ ਬਜਾਏ ਹਰਾ ਬਣਨਾ।",
     "ਕਿਸੇ ਅਸਲੀ ਮਿਸ਼ਰਣ ਦੀ ਪਰਤਾਵਟ ਨੂੰ, ਉਸਦੇ ਹਿੱਸਿਆਂ ਤੋਂ, ਭਵਿੱਖਬਾਣੀ ਕਰਨ ਲਈ ਇੱਕ ਹੋਰ ਗੁੰਝਲਦਾਰ ਮਾਡਲ ਚਾਹੀਦਾ ਹੈ: ਕੁਬੇਲਕਾ–ਮੁੰਕ ਸਿਧਾਂਤ।",
     "ਦੂਜੇ ਸ਼ਬਦਾਂ ਵਿੱਚ, ਪੇਂਟ ਮਿਲਾਉਣਾ ਸਿਰਫ਼ ਸਪੈਕਟ੍ਰਮਾਂ ਨੂੰ ਗੁਣਾ ਕਰਨਾ ਨਹੀਂ ਹੈ।"],
    ["ਛਪਾਈ ਨੇ ਇਸ ਸਭ ਨੂੰ CMYK ਵਜੋਂ ਰੂਪ ਦਿੱਤਾ: ਸਿਆਨ, ਮੈਜੈਂਟਾ, ਪੀਲਾ, ਅਤੇ ਕਾਲਾ, ਕੁੰਜੀ ਪਲੇਟ।",
     "ਸਿਆਹੀਆਂ ਚਿੱਟੇ ਕਾਗਜ਼ ਤੋਂ ਪਰਤੀ ਰੌਸ਼ਨੀ ਨੂੰ ਘਟਾਉਂਦੀਆਂ ਹਨ।",
     "ਚਿੱਟਾ ਆਧਾਰ ਹੈ, ਅਤੇ ਕਾਲਾ ਉਹ ਹੈ ਜਿਸਦੇ ਨੇੜੇ ਮਿਲੀਆਂ ਸਿਆਹੀਆਂ ਪਹੁੰਚਦੀਆਂ ਹਨ।",
     "ਪਰ ਕਾਲੀ ਸਿਆਹੀ ਆਪਣੀ ਥਾਂ ਕਮਾਉਂਦੀ ਹੈ: ਇਹ ਸਿਆਹੀ ਦੀ ਖਪਤ ਘਟਾਉਂਦੀ ਹੈ, ਹੋਰ ਇਕਸਾਰ ਗੂੜ੍ਹੇ ਰੰਗ ਬਣਾਉਂਦੀ ਹੈ, ਅਤੇ ਤਿੱਖਾ ਲਿਖਿਆ ਛਾਪਦੀ ਹੈ।",
     "ਇੱਕ ਤੋਂ ਇੱਕ ਤੋਂ ਇੱਕ CMY ਨਾਲ ਬਣਿਆ ਕਾਲਾ ਮਹਿੰਗਾ ਹੋਵੇਗਾ, ਅਤੇ ਮੈਲਾ ਵੀ।"],
    ["ਤਾਂ ਮਿਲੋ ਤਿੰਨਾਂ ਛਾਣਨਿਆਂ ਨੂੰ, ਰੰਗਾਂ ਵਜੋਂ।",
     "ਸਿਆਨ ਲਾਲ ਨੂੰ ਸੋਖਦਾ ਹੈ, ਅਤੇ ਨੀਲੀ-ਹਰੀ ਪੱਟੀ ਨੂੰ ਪਰਤਾਉਂਦਾ ਹੈ, ਲਗਭਗ ਚਾਰ ਸੌ ਨੱਬੇ ਤੋਂ ਪੰਜ ਸੌ ਵੀਹ ਨੈਨੋਮੀਟਰ।",
     "ਮੈਜੈਂਟਾ ਹਰੇ ਨੂੰ ਸੋਖਦਾ ਹੈ।",
     "ਇਹ ਨੀਲੇ ਅਤੇ ਲਾਲ ਦੇ ਠੀਕ ਵਿਚਕਾਰ ਬੈਠਦਾ ਹੈ, ਅਤੇ ਛਪਾਈ ਵਾਲਾ ਮੈਜੈਂਟਾ ਸਕ੍ਰੀਨ ਵਾਲੇ ਮੈਜੈਂਟਾ ਨਾਲੋਂ ਲਾਲ ਵੱਲ ਜ਼ਿਆਦਾ ਹੁੰਦਾ ਹੈ।",
     "ਪੀਲਾ ਨੀਲੇ ਨੂੰ ਸੋਖਦਾ ਹੈ, ਲਗਭਗ ਪੰਜ ਸੌ ਪੰਝੱਤਰ ਤੋਂ ਪੰਜ ਸੌ ਪਚਾਸੀ ਨੈਨੋਮੀਟਰ ਦੇ ਆਸ-ਪਾਸ।",
     "ਅਤੇ ਕਾਲਾ ਪੂਰਾ ਸੋਖਣ ਹੈ: ਰੰਗਹੀਣ ਅੰਤਿਮ ਬਿੰਦੂ, ਇੱਕ ਰੰਗ ਜਿਸ ਵਿੱਚ ਕੋਈ ਰੰਗਤ ਨਹੀਂ।"],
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
    path = os.path.join(SUBS, f"ep17-paint.{lang}.srt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return path, n


def write_script_md(lang, beats):
    titles = panels.TITLES
    out = [f"# Episode 17 — How does paint work? — script ({LANG_NAMES[lang]})\n",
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
