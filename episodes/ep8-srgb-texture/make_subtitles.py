#!/usr/bin/env python3
# Translations in this file are an AI-assisted, file-in/file-out step:
# sentence-aligned text produced with an LLM (manual paste in/out by
# default; optional endpoint config in build-tools/llm_config.py).
"""Sentence-level subtitles for Episode 8 — What is an sRGB Texture?, in 8 languages.

English sentences come from panels.DISPLAY. Translations below are
sentence-aligned 1:1 with the English (same sentences, same order, same beat
structure), using i18n/glossary.md renderings for core terms (color space)
and keeping SDR / sRGB / BT.1886 / gamma as standard terms. Timing
(Nov 30, 2026 — replaces the word-share method, which drifted seconds
off the narration on the long beats): sentence windows come from
panels.sentence_windows() — ASR-anchored onsets from timings.json
(make_timings.py) when it exists, else word share over the beat's
SPEECH duration (segment minus TAIL_PAD; the pad tail is silence and
no longer stretches cues). English chunks start at their first word's
measured onset; other languages share their sentence's window by word
count (character count for zh), since the audio is the English take in
every track. Beat offsets are cumulative segment durations from the
plain episode build (no sting/title offsets). The Studio SRT
(subtitles/srgb-hardware.en.studio.srt) is the English track shifted by the
intro card's duration, regenerated here so it can never go stale
against the embedded track.

Outputs: script.<lang>.md for fr/es/it/pt-br/pt-pt/zh/pa (machine-draft header) and
subtitles/ep8-srgb-texture.<lang>.srt for all 8 languages (en included).
Run AFTER build.py (segment durations are read from out/seg/).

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
SEG = os.path.join(HERE, "out", "seg")


EN = [panels.split_sentences(t) for t in panels.DISPLAY]

FR = [
    [
     "Dans l'épisode précédent, nous avons démonté la fonction de transfert sRGB : la courbe de puissance, le pied linéaire, les constantes exactes.",
     "Alors, quand l'utilise-t-on en pratique ?",
     "La règle est courte.",
     "Quand vous voulez rendre dans l'espace linéaire, vous utilisez des textures sRGB à l'entrée et un framebuffer sRGB à la sortie — et il vous faut habituellement les deux : la vue de la texture décode vos couleurs en linéaire à mesure qu'elles sont échantillonnées, la vue du framebuffer encode l'image finie à mesure qu'elle est écrite, et tout ce qui se trouve entre les deux reste linéaire.",
     "Et vous voulez l'espace linéaire dès l'instant où vous commencez à faire le moindre ombrage 3D, la moindre illumination, parce que la lumière ne s'additionne pas en valeurs encodées.",
     "Prenez une sphère éclairée par une seule lumière.",
     "Ombrée en lumière linéaire, sa luminosité décroît en douceur, et là où la surface s'est détournée de la lumière à moitié, l'ombrage est exactement la moitié.",
     "Faites le même calcul dans l'espace gamma, sur les valeurs encodées, et à ce même point de mi-course la sphère n'est pas moitié aussi lumineuse — elle tombe à près d'un cinquième.",
     "La décroissance ment."],
    [
     "Rien de tout cela n'est que de la théorie.",
     "Les GPU modernes implémentent la courbe sRGB dans le matériel, et chaque API graphique l'expose à travers des formats de pixel sRGB.",
     "Ces formats existent pour que vous n'ayez jamais à écrire la conversion à la main.",
     "Sinon, il faut écrire cette fonction par morceaux dans le code du shader, à chaque lecture de texture et à chaque sortie : cela coûte des instructions, et les conversions écrites à la main trichent habituellement, remplaçant la vraie fonction par une simple courbe de puissance, deux virgule deux ou deux virgule quatre.",
     "Ce n'est pas la fonction sRGB exacte, et elle dérive près du noir, exactement là où le pied linéaire fait son travail.",
     "La voie matérielle fait la vraie conversion, exactement, et gratuitement.",
     "Et dans la plupart des API, sRGB n'est pas vraiment une propriété de l'image elle-même.",
     "L'image est créée dans un format simple, et ses octets sont des valeurs sRGB encodées ordinaires.",
     "La conversion vit dans la vue : échantillonnez à travers une vue sRGB, et le matériel décode chaque texel en lumière linéaire, avant que la valeur atteigne votre shader.",
     "Ce décodage est aussi ce qui rend le filtrage correct.",
     "Le filtrage bilinéaire, trilinéaire et anisotrope moyenne les texels voisins, et une moyenne ne fonctionne qu'en lumière linéaire.",
     "Filtrez plutôt les valeurs encodées, et les moyennes sortent fausses : les bords et les dégradés deviennent visiblement trop sombres.",
     "C'est l'un des bogues de couleur les plus courants en graphisme temps réel.",
     "Donc la règle : les textures de couleur, albedo, cartes diffuses, photos, sont créées en sRGB et échantillonnées à travers une vue sRGB, décodées exactement une fois, à l'échantillonnage.",
     "Les textures de données ne sont pas des couleurs.",
     "Cartes de normales, rugosité, métallicité, masques : celles-ci sont échantillonnées à travers des vues simples.",
     "Faites-en passer une à travers une vue sRGB, et le matériel la décodera obligeamment, et corrompra vos données."],
    ["La même astuce attend à l'autre bout du pipeline : le framebuffer.",
     "Et là aussi, c'est la vue qui fait le travail.",
     "La plupart des images de framebuffer et de swapchain sont créées dans un format simple, dans Vulkan, dans Metal, dans Direct3D également, et rendues à travers une vue sRGB.",
     "Là où l'image est créée mutable, les mêmes octets peuvent aussi porter une vue simple : choisissez la vue sRGB et la conversion est active, choisissez la vue simple et elle est inactive.",
     "Rendez à travers la vue sRGB, et chaque calcul d'ombrage reste en lumière linéaire ; le matériel encode chaque couleur finie en sRGB au moment de l'écrire.",
     "C'est au mélange que cela compte le plus.",
     "Quand un fragment translucide atterrit sur la cible, le GPU décode le pixel stocké en linéaire, le mélange avec la couleur entrante, et ré-encode le résultat à l'écriture.",
     "Le mélange lui-même se fait dans l'espace linéaire, là où additionner et moyenner la lumière a vraiment un sens.",
     "Mélangez plutôt dans l'espace encodé, et les chevauchements translucides sortent trop sombres, avec une frange visible là où ils se rejoignent.",
     "La résolution multisample suit la même règle : sur une vue sRGB, elle moyenne aussi en linéaire, et c'est pourquoi les bords sur fond clair cessent de s'assombrir.",
     "Le compute est la brèche dans ce système.",
     "Un shader de compute n'écrit pas à travers une vue : il écrit dans une image de stockage, et les écritures en image de stockage ne font aucune conversion sRGB.",
     "Donc un passage de compute qui produit une couleur affichable tend à contourner entièrement la conversion matérielle.",
     "Il doit soit effectuer l'encodage sRGB lui-même, à la main, avec le coût et le risque d'approximation vus plus tôt, soit passer son résultat linéaire à un passage ultérieur qui écrit à travers une vue sRGB.",
     "Tout le reste est du matériel à fonction fixe.",
     "La conversion ne coûte rien."],
]
ES = [
    [
     "En el episodio anterior, desmontamos la función de transferencia sRGB: la curva de potencia, el pie lineal, las constantes exactas.",
     "Entonces, ¿cuándo la usas realmente?",
     "La regla es corta.",
     "Cuando quieres renderizar en el espacio lineal, usas texturas sRGB en la entrada y un framebuffer sRGB en la salida — y normalmente necesitas ambos: la vista de la textura decodifica tus colores a lineal a medida que se muestrean, la vista del framebuffer codifica la imagen terminada a medida que se escribe, y todo lo que queda en medio permanece lineal.",
     "Y quieres el espacio lineal en el momento en que empiezas a hacer cualquier sombreado 3D, cualquier iluminación, porque la luz no se suma en valores codificados.",
     "Toma una esfera iluminada por una sola luz.",
     "Sombreada en luz lineal, su brillo cae suavemente, y donde la superficie se ha girado hasta la mitad alejándose de la luz, el sombreado es exactamente la mitad.",
     "Haz el mismo cálculo en el espacio gamma, sobre los valores codificados, y en ese mismo punto medio la esfera no tiene la mitad de brillo — baja hasta cerca de un quinto.",
     "La caída miente."],
    [
     "Nada de esto es solo teoría.",
     "Las GPU modernas implementan la curva sRGB en hardware, y cada API gráfica la expone a través de formatos de píxel sRGB.",
     "Esos formatos existen para que nunca tengas que escribir la conversión a mano.",
     "La alternativa es escribir a mano esa función por tramos en el código del shader, en cada lectura de textura y en cada salida: cuesta instrucciones, y las conversiones hechas a mano suelen hacer trampa, cambiando la función real por una simple curva de potencia, dos coma dos o dos coma cuatro.",
     "Esa no es la función sRGB exacta, y se desvía cerca del negro, exactamente donde el pie lineal hace su trabajo.",
     "La vía del hardware hace la conversión verdadera, exactamente, y gratis.",
     "Y en la mayoría de las API, sRGB no es realmente una propiedad de la propia imagen.",
     "La imagen se crea en un formato simple, y sus bytes son valores sRGB codificados ordinarios.",
     "La conversión vive en la vista: muestrea a través de una vista sRGB, y el hardware decodifica cada texel a luz lineal, antes de que el valor llegue a tu shader.",
     "Esa decodificación es también lo que hace correcto el filtrado.",
     "El filtrado bilineal, trilineal y anisotrópico promedia los texeles vecinos, y promediar solo funciona en luz lineal.",
     "Filtra en cambio los valores codificados, y los promedios salen mal: los bordes y los degradados se vuelven visiblemente demasiado oscuros.",
     "Es uno de los errores de color más comunes en gráficos en tiempo real.",
     "Así que la regla: las texturas de color, albedo, mapas difusos, fotos, se crean en sRGB y se muestrean a través de una vista sRGB, decodificadas exactamente una vez, al muestrear.",
     "Las texturas de datos no son colores.",
     "Mapas de normales, rugosidad, metalicidad, máscaras: esos se muestrean a través de vistas simples.",
     "Pasa uno a través de una vista sRGB, y el hardware lo decodificará servicialmente, y corromperá tus datos."],
    ["El mismo truco espera al otro extremo del pipeline: el framebuffer.",
     "Y aquí también, la vista hace el trabajo.",
     "La mayoría de las imágenes de framebuffer y swapchain se crean en un formato simple, en Vulkan, en Metal, en Direct3D por igual, y se renderizan a través de una vista sRGB.",
     "Donde la imagen se crea mutable, los mismos bytes también pueden llevar una vista simple: elige la vista sRGB y la conversión está activa, elige la vista simple y está desactivada.",
     "Renderiza a través de la vista sRGB, y cada cálculo de sombreado se queda en luz lineal; el hardware codifica cada color terminado a sRGB al escribirlo.",
     "La mezcla es donde más importa.",
     "Cuando un fragmento translúcido cae sobre el destino, la GPU decodifica el píxel guardado a lineal, lo mezcla con el color entrante, y recodifica el resultado al guardar.",
     "La mezcla en sí ocurre en el espacio lineal, donde sumar y promediar luz realmente significa algo.",
     "Mezcla en cambio en el espacio codificado, y los solapamientos translúcidos salen demasiado oscuros, con una franja visible donde se encuentran.",
     "La resolución multisample sigue la misma regla: en una vista sRGB también promedia en lineal, y por eso los bordes contra fondos brillantes dejan de oscurecerse.",
     "El cómputo es el hueco en este sistema.",
     "Un shader de cómputo no escribe a través de una vista: escribe en una imagen de almacenamiento, y las escrituras en imágenes de almacenamiento no hacen ninguna conversión sRGB.",
     "Así que un pase de cómputo que produce color mostrable tiende a saltarse por completo la conversión del hardware.",
     "Debe o bien hacer la codificación sRGB él mismo, a mano, con el coste y el riesgo de aproximación de antes, o bien entregar su resultado lineal a un pase posterior que escriba a través de una vista sRGB.",
     "Todo lo demás es hardware de función fija.",
     "La conversión no cuesta nada."],
]
IT = [
    [
     "Nell'episodio precedente, abbiamo smontato la funzione di trasferimento sRGB: la curva di potenza, il piede lineare, le costanti esatte.",
     "Quindi quando la usi davvero?",
     "La regola è breve.",
     "Quando vuoi renderizzare nello spazio lineare, usi texture sRGB in entrata e un framebuffer sRGB in uscita — e di solito ti servono entrambi: la vista della texture decodifica i tuoi colori in lineare mentre vengono campionati, la vista del framebuffer codifica l'immagine finita mentre viene scritta, e tutto ciò che sta in mezzo resta lineare.",
     "E vuoi lo spazio lineare nel momento in cui inizi a fare qualsiasi ombreggiatura 3D, qualsiasi illuminazione, perché la luce non si somma nei valori codificati.",
     "Prendi una sfera illuminata da una sola luce.",
     "Ombreggiata in luce lineare, la sua luminosità cala dolcemente, e dove la superficie si è girata a metà lontano dalla luce, l'ombreggiatura è esattamente la metà.",
     "Fai lo stesso calcolo nello spazio gamma, sui valori codificati, e in quello stesso punto di metà la sfera non è luminosa la metà — scende vicino a un quinto.",
     "La caduta mente."],
    [
     "Niente di tutto questo è solo teoria.",
     "Le GPU moderne implementano la curva sRGB nell'hardware, e ogni API grafica la espone attraverso formati di pixel sRGB.",
     "Quei formati esistono perché tu non debba mai scrivere la conversione a mano.",
     "L'alternativa è scrivere a mano quella funzione a tratti nel codice dello shader, a ogni lettura di texture e a ogni uscita: costa istruzioni, e le conversioni scritte a mano di solito barano, sostituendo la vera funzione con una semplice curva di potenza, due virgola due o due virgola quattro.",
     "Non è la funzione sRGB esatta, e devia vicino al nero, esattamente dove il piede lineare fa il suo lavoro.",
     "La via hardware fa la vera conversione, esattamente, e gratis.",
     "E nella maggior parte delle API, sRGB non è davvero una proprietà dell'immagine stessa.",
     "L'immagine viene creata in un formato semplice, e i suoi byte sono ordinari valori sRGB codificati.",
     "La conversione vive nella vista: campiona attraverso una vista sRGB, e l'hardware decodifica ogni texel in luce lineare, prima che il valore raggiunga il tuo shader.",
     "Quella decodifica è anche ciò che rende corretto il filtraggio.",
     "Il filtraggio bilineare, trilineare e anisotropico media i texel vicini, e la media funziona solo in luce lineare.",
     "Filtra invece i valori codificati, e le medie escono sbagliate: bordi e gradienti diventano visibilmente troppo scuri.",
     "È uno dei bug di colore più comuni nella grafica in tempo reale.",
     "Quindi la regola: le texture di colore, albedo, mappe diffuse, foto, sono create in sRGB e campionate attraverso una vista sRGB, decodificate esattamente una volta, al campionamento.",
     "Le texture di dati non sono colori.",
     "Mappe delle normali, rugosità, metallicità, maschere: quelle vengono campionate attraverso viste semplici.",
     "Fanne passare una attraverso una vista sRGB, e l'hardware la decodificherà premurosamente, e corromperà i tuoi dati."],
    ["Lo stesso trucco attende all'altra estremità della pipeline: il framebuffer.",
     "E anche qui, è la vista a fare il lavoro.",
     "La maggior parte delle immagini di framebuffer e swapchain viene creata in un formato semplice, in Vulkan, in Metal, in Direct3D allo stesso modo, e renderizzata attraverso una vista sRGB.",
     "Dove l'immagine viene creata mutable, gli stessi byte possono portare anche una vista semplice: scegli la vista sRGB e la conversione è attiva, scegli la vista semplice ed è disattiva.",
     "Renderizza attraverso la vista sRGB, e ogni calcolo di shading resta in luce lineare; l'hardware codifica ogni colore finito in sRGB mentre lo scrive.",
     "È nella fusione che conta di più.",
     "Quando un frammento traslucido atterra sul bersaglio, la GPU decodifica il pixel memorizzato in lineare, lo fonde con il colore in arrivo, e ricodifica il risultato alla scrittura.",
     "La fusione stessa avviene nello spazio lineare, dove sommare e mediare la luce significa davvero qualcosa.",
     "Fondi invece nello spazio codificato, e le sovrapposizioni traslucide escono troppo scure, con una frangia visibile dove si incontrano.",
     "La risoluzione multisample segue la stessa regola: su una vista sRGB media anche in lineare, ed è per questo che i bordi contro sfondi luminosi smettono di scurirsi.",
     "Il compute è la falla in questo sistema.",
     "Uno shader di compute non scrive attraverso una vista: scrive in una storage image, e le scritture su storage image non eseguono nessuna conversione sRGB.",
     "Quindi un passaggio di compute che produce colore visualizzabile tende a bypassare del tutto la conversione hardware.",
     "Deve o eseguire la codifica sRGB da sé, a mano, con il costo e il rischio di approssimazione di prima, oppure consegnare il suo risultato lineare a un passaggio successivo che scriva attraverso una vista sRGB.",
     "Tutto il resto è hardware a funzione fissa.",
     "La conversione non costa nulla."],
]
PT_PT = [
 [
  "No episódio anterior, desmontámos a função de transferência sRGB: a curva de potência, o pé linear, as constantes exatas.",
  "Então quando é que você a usa, na prática?",
  "A regra é curta.",
  "Quando você quer renderizar no espaço linear, você usa texturas sRGB na entrada e um framebuffer sRGB na saída — e normalmente precisa dos dois: a vista da textura descodifica as suas cores para linear à medida que são amostradas, a vista do framebuffer codifica a imagem acabada à medida que é escrita, e tudo o que fica entre elas permanece linear.",
  "E você quer o espaço linear no momento em que começa a fazer qualquer sombreamento 3D, qualquer iluminação, porque a luz não se soma em valores codificados.",
  "Pegue numa esfera iluminada por uma única luz.",
  "Sombreada em luz linear, o seu brilho cai suavemente, e onde a superfície já se virou metade para longe da luz, o sombreamento é exatamente metade.",
  "Faça a mesma conta no espaço gama, sobre os valores codificados, e nesse mesmo ponto de metade a esfera não está metade tão brilhante — cai para perto de um quinto.",
  "A queda mente."
 ],
 [
  "Nada disto é apenas teoria.",
  "As GPUs modernas implementam a curva sRGB em hardware, e cada API gráfica a expõe através de formatos de pixel sRGB.",
  "Esses formatos existem para que você nunca precise escrever a conversão à mão.",
  "A alternativa é escrever à mão essa função por troços no código do shader, em cada leitura de textura e em cada saída: custa instruções, e as conversões escritas à mão costumam fazer batota, trocando a função real por uma simples curva de potência, dois vírgula dois ou dois vírgula quatro.",
  "Essa não é a função sRGB exata, e ela desvia-se perto do preto, exatamente onde o pé linear faz o seu trabalho.",
  "A via do hardware faz a conversão verdadeira, exatamente, e de graça.",
  "E na maioria das APIs, sRGB não é realmente uma propriedade da própria imagem.",
  "A imagem é criada num formato simples, e os seus bytes são valores sRGB codificados comuns.",
  "A conversão vive na vista: amostre através de uma vista sRGB, e o hardware descodifica cada texel para luz linear, antes de o valor chegar ao seu shader.",
  "Essa descodificação é também o que torna a filtragem correta.",
  "A filtragem bilinear, trilinear e anisotrópica faz a média dos texels vizinhos, e fazer médias só funciona em luz linear.",
  "Filtre antes os valores codificados, e as médias saem erradas: bordas e gradientes ficam visivelmente demasiado escuros.",
  "É um dos bugs de cor mais comuns em gráficos em tempo real.",
  "Então a regra: texturas de cor, albedo, mapas difusos, fotos, são criadas em sRGB e amostradas através de uma vista sRGB, descodificadas exatamente uma vez, na amostragem.",
  "Texturas de dados não são cores.",
  "Mapas de normais, rugosidade, metalicidade, máscaras: esses são amostrados através de vistas simples.",
  "Passe um através de uma vista sRGB, e o hardware irá descodificá-lo prestativamente, e corromper os seus dados."
 ],
 [
  "O mesmo truque espera na outra extremidade do pipeline: o framebuffer.",
  "E aqui também, a vista faz o trabalho.",
  "A maioria das imagens de framebuffer e swapchain é criada num formato simples, em Vulkan, em Metal, em Direct3D igualmente, e renderizada através de uma vista sRGB.",
  "Onde a imagem é criada mutável, os mesmos bytes também podem ter uma vista simples: escolha a vista sRGB e a conversão está ligada, escolha a vista simples e está desligada.",
  "Renderize através da vista sRGB, e cada cálculo de sombreamento fica em luz linear; o hardware codifica cada cor acabada para sRGB ao escrevê-la.",
  "É na mistura que mais importa.",
  "Quando um fragmento translúcido cai sobre o alvo, a GPU descodifica o pixel guardado para linear, mistura-o com a cor que chega, e recodifica o resultado ao guardar.",
  "A mistura em si acontece no espaço linear, onde somar e fazer médias da luz realmente significa algo.",
  "Misture antes no espaço codificado, e as sobreposições translúcidas saem demasiado escuras, com uma franja visível onde se encontram.",
  "A resolução multisample segue a mesma regra: numa vista sRGB também faz a média em linear, e é por isso que as bordas contra fundos brilhantes param de escurecer.",
  "O compute é a lacuna neste sistema.",
  "Um shader de compute não escreve através de uma vista: escreve numa imagem de armazenamento, e escritas em imagens de armazenamento não fazem nenhuma conversão sRGB.",
  "Então um passe de compute que produz cor apresentável tende a contornar por completo a conversão do hardware.",
  "Ele deve ou fazer a codificação sRGB ele mesmo, à mão, com o custo e o risco de aproximação de antes, ou entregar o seu resultado linear a um passe posterior que escreva através de uma vista sRGB.",
  "Tudo o resto é hardware de função fixa.",
  "A conversão não custa nada."
 ]
]

PT_BR = [
 [
  "No episódio anterior, desmontamos a função de transferência sRGB: a curva de potência, o pé linear, as constantes exatas.",
  "Então quando você a usa, na prática?",
  "A regra é curta.",
  "Quando você quer renderizar no espaço linear, você usa texturas sRGB na entrada e um framebuffer sRGB na saída — e normalmente precisa dos dois: a vista da textura descodifica suas cores para linear à medida que são amostradas, a vista do framebuffer codifica a imagem acabada à medida que é escrita, e tudo o que fica entre elas permanece linear.",
  "E você quer o espaço linear no momento em que começa a fazer qualquer sombreamento 3D, qualquer iluminação, porque a luz não se soma em valores codificados.",
  "Pegue uma esfera iluminada por uma única luz.",
  "Sombreada em luz linear, seu brilho cai suavemente, e onde a superfície já virou metade para longe da luz, o sombreamento é exatamente metade.",
  "Faça a mesma conta no espaço gama, sobre os valores codificados, e nesse mesmo ponto de metade a esfera não está metade tão brilhante — cai para perto de um quinto.",
  "A queda mente."
 ],
 [
  "Nada disso é apenas teoria.",
  "As GPUs modernas implementam a curva sRGB em hardware, e cada API gráfica a expõe por meio de formatos de pixel sRGB.",
  "Esses formatos existem para que você nunca precise escrever a conversão à mão.",
  "A alternativa é escrever à mão essa função por trechos no código do shader, em cada leitura de textura e em cada saída: custa instruções, e as conversões escritas à mão costumam trapacear, trocando a função real por uma simples curva de potência, dois vírgula dois ou dois vírgula quatro.",
  "Essa não é a função sRGB exata, e ela se desvia perto do preto, exatamente onde o pé linear faz seu trabalho.",
  "A via do hardware faz a conversão verdadeira, exatamente, e de graça.",
  "E na maioria das APIs, sRGB não é realmente uma propriedade da própria imagem.",
  "A imagem é criada em um formato simples, e seus bytes são valores sRGB codificados comuns.",
  "A conversão vive na vista: amostre por meio de uma vista sRGB, e o hardware descodifica cada texel para luz linear, antes que o valor chegue ao seu shader.",
  "Essa descodificação é também o que torna a filtragem correta.",
  "A filtragem bilinear, trilinear e anisotrópica faz a média dos texels vizinhos, e fazer médias só funciona em luz linear.",
  "Filtre os valores codificados antes, e as médias saem erradas: bordas e gradientes ficam visivelmente escuros demais.",
  "É um dos bugs de cor mais comuns em gráficos em tempo real.",
  "Então a regra: texturas de cor, albedo, mapas difusos, fotos, são criadas em sRGB e amostradas por meio de uma vista sRGB, descodificadas exatamente uma vez, na amostragem.",
  "Texturas de dados não são cores.",
  "Mapas de normais, rugosidade, metalicidade, máscaras: esses são amostrados por meio de vistas simples.",
  "Passe um por meio de uma vista sRGB, e o hardware vai descodificá-lo direitinho, e vai corromper seus dados."
 ],
 [
  "O mesmo truque espera na outra ponta do pipeline: o framebuffer.",
  "E aqui também, a vista faz o trabalho.",
  "A maioria das imagens de framebuffer e swapchain é criada em um formato simples, em Vulkan, em Metal, em Direct3D da mesma forma, e renderizada por meio de uma vista sRGB.",
  "Quando a imagem é criada como mutável, os mesmos bytes também podem ter uma vista simples: escolha a vista sRGB e a conversão está ligada, escolha a vista simples e está desligada.",
  "Renderize por meio da vista sRGB, e cada cálculo de sombreamento fica em luz linear; o hardware codifica cada cor acabada para sRGB à medida que a escreve.",
  "É na mistura que mais importa.",
  "Quando um fragmento translúcido cai sobre o alvo, a GPU descodifica o pixel armazenado para linear, o mistura com a cor que chega, e recodifica o resultado ao armazenar.",
  "A mistura em si acontece no espaço linear, onde somar e fazer médias da luz realmente significa algo.",
  "Misture no espaço codificado antes, e as sobreposições translúcidas saem escuras demais, com uma franja visível onde se encontram.",
  "A resolução multisample segue a mesma regra: em uma vista sRGB também faz a média em linear, e é por isso que as bordas contra fundos brilhantes param de escurecer.",
  "O compute é a lacuna neste sistema.",
  "Um shader de compute não escreve por meio de uma vista: escreve em uma imagem de armazenamento, e escritas em imagens de armazenamento não fazem nenhuma conversão sRGB.",
  "Então um passe de compute que produz cor apresentável tende a contornar por completo a conversão do hardware.",
  "Ele deve ou fazer a codificação sRGB ele mesmo, à mão, com o custo e o risco de aproximação de antes, ou entregar seu resultado linear a um passe posterior que escreva por meio de uma vista sRGB.",
  "Todo o resto é hardware de função fixa.",
  "A conversão não custa nada."
 ]
]
ZH = [
    [
     "在上一集里，我们把 sRGB 传递函数拆开来看了：幂曲线、线性趾部、精确的常数。",
     "那么你到底什么时候才真正用它？",
     "规则很短。",
     "当你想在线性空间中渲染时，你在输入端使用 sRGB 纹理，在输出端使用 sRGB 帧缓冲 — 而且通常两者都需要：纹理视图在采样时把你的颜色解码为线性，帧缓冲视图在写入时把完成的图像编码，而介于两者之间的一切都保持线性。",
     "而且从你开始做任何 3D 着色、任何光照的那一刻起，你就需要线性空间，因为光并不会在编码值中相加。",
     "拿一个被单盏灯照亮的球体来看。",
     "在线性光中着色时，它的亮度平滑地下降，而在表面已经转离光源一半的地方，着色恰好是一半。",
     "在伽马空间中对编码值做同样的计算，在同样的半程点上，球体并没有一半那么亮 — 而是降到了接近五分之一。",
     "这种衰减是骗人的。"],
    [
     "这一切都不只是理论。",
     "现代 GPU 在硬件中实现 sRGB 曲线，每种图形 API 都通过 sRGB 像素格式将其暴露出来。",
     "这些格式的存在，就是为了让你永远不必亲手编写转换。",
     "另一种做法是在着色器代码中亲手编写那条分段函数，在每一次纹理读取和每一次输出时都执行：这会消耗指令，而且手写的转换通常会偷工减料，把真正的函数换成一条简单的幂曲线，二点二或二点四。",
     "那不是精确的 sRGB 函数，而且它在接近黑色处会发生漂移，而那正是线性趾部发挥作用的地方。",
     "硬件路径完成的是真正的转换，精确，而且免费。",
     "而在大多数 API 中，sRGB 其实并不是图像本身的属性。",
     "图像以普通格式创建，它的字节就是普通的 sRGB 编码值。",
     "转换存在于视图之中：通过 sRGB 视图采样，硬件会在数值到达你的着色器之前，把每个纹素解码为线性光。",
     "正是这种解码让过滤变得正确。",
     "双线性、三线性和各向异性过滤会对相邻纹素取平均，而取平均只有在线性光中才正确。",
     "若改为过滤编码后的数值，平均结果就会出错：边缘和渐变会明显变暗。",
     "这是实时图形中最常见的颜色错误之一。",
     "所以规则是：颜色纹理、反照率、漫反射贴图、照片，以 sRGB 创作，并通过 sRGB 视图采样，只在采样时解码一次。",
     "数据纹理不是颜色。",
     "法线贴图、粗糙度、金属度、遮罩：这些通过普通视图采样。",
     "把其中任何一张通过 sRGB 视图，硬件都会热心地把它解码，并损坏你的数据。"],
    ["同样的技巧在管线的另一端等着：帧缓冲。",
     "在这里，同样是视图在起作用。",
     "大多数帧缓冲和交换链图像都以普通格式创建，在 Vulkan、Metal、Direct3D 中都一样，并通过 sRGB 视图进行渲染。",
     "在图像以可变方式创建的地方，同样的字节也可以拥有一个普通视图：选择 sRGB 视图，转换开启；选择普通视图，转换关闭。",
     "通过 sRGB 视图渲染，所有着色计算都保持在线性光中；硬件在写出每个最终颜色时将其编码为 sRGB。",
     "混合是它最关键的地方。",
     "当一个半透明片元落到目标上时，GPU 会把已存储的像素解码回线性光，与传入的颜色混合，再把结果重新编码后存储。",
     "混合本身发生在线性空间中，在那里光的加法和平均才真正有意义。",
     "若改为在编码空间中混合，半透明重叠会变得过暗，并在交界处出现可见的条纹。",
     "多重采样解析也遵循同样的规则：在 sRGB 视图上它也在线性空间中取平均，这就是为什么明亮背景前的边缘不再变暗。",
     "计算是这个系统中的缺口。",
     "计算着色器不通过视图写入：它写入存储图像，而存储图像写入不执行任何 sRGB 转换。",
     "所以，一个产生可显示颜色的计算通道，往往会完全绕过硬件转换。",
     "它必须自己亲手完成 sRGB 编码，承担前面的成本和近似风险，或者把它的线性结果交给后续一个通过 sRGB 视图写入的通道。",
     "其余的一切都是固定功能硬件。",
     "转换不花费任何代价。"],
]
PA = [
    [
     "ਪਿਛਲੇ ਐਪੀਸੋਡ ਵਿੱਚ, ਅਸੀਂ sRGB ਟ੍ਰਾਂਸਫਰ ਫੰਕਸ਼ਨ ਨੂੰ ਖੋਲ੍ਹ ਕੇ ਵੇਖਿਆ: ਪਾਵਰ ਕਰਵ, ਲੀਨੀਅਰ ਪੈਰ, ਸਹੀ ਸਥਿਰਾਂਕ।",
     "ਤਾਂ ਤੁਸੀਂ ਅਸਲ ਵਿੱਚ ਇਸਨੂੰ ਕਦੋਂ ਵਰਤਦੇ ਹੋ?",
     "ਨਿਯਮ ਛੋਟਾ ਹੈ।",
     "ਜਦੋਂ ਤੁਸੀਂ ਲੀਨੀਅਰ ਸਪੇਸ ਵਿੱਚ ਰੈਂਡਰ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹੋ, ਤੁਸੀਂ ਅੰਦਰ ਆਉਂਦੇ ਸਮੇਂ sRGB ਟੈਕਸਚਰ ਅਤੇ ਬਾਹਰ ਜਾਂਦੇ ਸਮੇਂ ਇੱਕ sRGB ਫਰੇਮਬਫਰ ਵਰਤਦੇ ਹੋ — ਅਤੇ ਆਮ ਤੌਰ 'ਤੇ ਤੁਹਾਨੂੰ ਦੋਵਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ: ਟੈਕਸਚਰ ਵਿਊ ਤੁਹਾਡੇ ਰੰਗਾਂ ਨੂੰ ਸੈਂਪਲ ਕੀਤੇ ਜਾਂਦੇ ਸਮੇਂ ਲੀਨੀਅਰ ਵਿੱਚ ਡੀਕੋਡ ਕਰਦਾ ਹੈ, ਫਰੇਮਬਫਰ ਵਿਊ ਤਿਆਰ ਚਿੱਤਰ ਨੂੰ ਲਿਖੇ ਜਾਂਦੇ ਸਮੇਂ ਏਨਕੋਡ ਕਰਦਾ ਹੈ, ਅਤੇ ਵਿਚਕਾਰਲੀ ਹਰ ਚੀਜ਼ ਲੀਨੀਅਰ ਰਹਿੰਦੀ ਹੈ।",
     "ਅਤੇ ਤੁਸੀਂ ਲੀਨੀਅਰ ਸਪੇਸ ਉਸੇ ਪਲ ਚਾਹੁੰਦੇ ਹੋ ਜਦੋਂ ਤੁਸੀਂ ਕੋਈ ਵੀ 3D ਸ਼ੇਡਿੰਗ, ਕੋਈ ਵੀ ਰੋਸ਼ਨੀ ਕਰਨਾ ਸ਼ੁਰੂ ਕਰਦੇ ਹੋ, ਕਿਉਂਕਿ ਰੌਸ਼ਨੀ ਏਨਕੋਡ ਕੀਤੇ ਮੁੱਲਾਂ ਵਿੱਚ ਨਹੀਂ ਜੁੜਦੀ।",
     "ਇੱਕ ਸਿੰਗਲ ਰੌਸ਼ਨੀ ਨਾਲ ਰੌਸ਼ਨ ਇੱਕ ਗੋਲਾ ਲਓ।",
     "ਲੀਨੀਅਰ ਰੌਸ਼ਨੀ ਵਿੱਚ ਸ਼ੇਡ ਕੀਤਾ ਹੋਇਆ, ਇਸਦੀ ਚਮਕ ਸੁਚਾਰੂ ਢੰਗ ਨਾਲ ਘਟਦੀ ਹੈ, ਅਤੇ ਜਿੱਥੇ ਸਤਹ ਰੌਸ਼ਨੀ ਤੋਂ ਅੱਧੀ ਮੁੜ ਗਈ ਹੈ, ਸ਼ੇਡਿੰਗ ਬਿਲਕੁਲ ਅੱਧੀ ਹੈ।",
     "ਓਹੀ ਹਿਸਾਬ ਗਾਮਾ ਸਪੇਸ ਵਿੱਚ, ਏਨਕੋਡ ਕੀਤੇ ਮੁੱਲਾਂ ਉੱਤੇ ਕਰੋ, ਅਤੇ ਉਸੇ ਅੱਧੇ ਬਿੰਦੂ ਉੱਤੇ ਗੋਲਾ ਅੱਧਾ ਚਮਕਦਾਰ ਨਹੀਂ ਹੈ — ਇਹ ਪੰਜਵੇਂ ਹਿੱਸੇ ਦੇ ਨੇੜੇ ਹੇਠਾਂ ਆ ਜਾਂਦਾ ਹੈ।",
     "ਢਲਾਣ ਝੂਠ ਬੋਲਦੀ ਹੈ।"],
    [
     "ਇਸ ਵਿੱਚੋਂ ਕੁਝ ਵੀ ਸਿਰਫ਼ ਸਿਧਾਂਤ ਨਹੀਂ ਹੈ।",
     "ਆਧੁਨਿਕ GPU ਹਾਰਡਵੇਅਰ ਵਿੱਚ sRGB ਕਰਵ ਨੂੰ ਲਾਗੂ ਕਰਦੇ ਹਨ, ਅਤੇ ਹਰ ਗ੍ਰਾਫਿਕਸ API ਇਸਨੂੰ sRGB ਪਿਕਸਲ ਫਾਰਮੈਟਾਂ ਰਾਹੀਂ ਪੇਸ਼ ਕਰਦਾ ਹੈ।",
     "ਇਹ ਫਾਰਮੈਟ ਇਸ ਲਈ ਹਨ ਤਾਂ ਜੋ ਤੁਹਾਨੂੰ ਕਦੇ ਵੀ ਪਰਿਵਰਤਨ ਹੱਥੀਂ ਨਾ ਲਿਖਣਾ ਪਵੇ।",
     "ਦੂਜਾ ਤਰੀਕਾ ਹੈ ਉਸ ਟੁਕੜਿਆਂ ਵਾਲੇ ਫੰਕਸ਼ਨ ਨੂੰ ਸ਼ੇਡਰ ਕੋਡ ਵਿੱਚ ਹੱਥੀਂ ਲਿਖਣਾ, ਹਰ ਟੈਕਸਚਰ ਰੀਡ ਅਤੇ ਹਰ ਆਉਟਪੁੱਟ 'ਤੇ: ਇਸ ਨਾਲ ਹਦਾਇਤਾਂ ਖਰਚ ਹੁੰਦੀਆਂ ਹਨ, ਅਤੇ ਹੱਥੀਂ ਲਿਖੇ ਪਰਿਵਰਤਨ ਆਮ ਤੌਰ 'ਤੇ ਧੋਖਾ ਕਰਦੇ ਹਨ, ਅਸਲ ਫੰਕਸ਼ਨ ਦੀ ਥਾਂ ਸਾਦੀ ਪਾਵਰ ਕਰਵ ਲਗਾ ਕੇ, ਦੋ ਦਸ਼ਮਲਵ ਦੋ ਜਾਂ ਦੋ ਦਸ਼ਮਲਵ ਚਾਰ।",
     "ਉਹ ਸਹੀ sRGB ਫੰਕਸ਼ਨ ਨਹੀਂ ਹੈ, ਅਤੇ ਇਹ ਕਾਲੇ ਦੇ ਨੇੜੇ ਭਟਕਦਾ ਹੈ, ਬਿਲਕੁਲ ਉੱਥੇ ਜਿੱਥੇ ਲੀਨੀਅਰ ਪੈਰ ਆਪਣਾ ਕੰਮ ਕਰਦਾ ਹੈ।",
     "ਹਾਰਡਵੇਅਰ ਰਸਤਾ ਅਸਲ ਪਰਿਵਰਤਨ ਕਰਦਾ ਹੈ, ਬਿਲਕੁਲ ਸਹੀ, ਅਤੇ ਮੁਫ਼ਤ।",
     "ਅਤੇ ਜ਼ਿਆਦਾਤਰ APIਆਂ ਵਿੱਚ, sRGB ਅਸਲ ਵਿੱਚ ਖੁਦ ਚਿੱਤਰ ਦੀ ਵਿਸ਼ੇਸ਼ਤਾ ਨਹੀਂ ਹੈ।",
     "ਚਿੱਤਰ ਇੱਕ ਸਾਦੇ ਫਾਰਮੈਟ ਵਿੱਚ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਇਸ ਦੇ ਬਾਈਟ ਆਮ sRGB ਏਨਕੋਡ ਕੀਤੇ ਮੁੱਲ ਹਨ।",
     "ਪਰਿਵਰਤਨ ਵਿਊ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ: sRGB ਵਿਊ ਰਾਹੀਂ ਸੈਂਪਲ ਕਰੋ, ਅਤੇ ਹਾਰਡਵੇਅਰ ਹਰ ਟੈਕਸਲ ਨੂੰ ਲੀਨੀਅਰ ਰੌਸ਼ਨੀ ਵਿੱਚ ਡੀਕੋਡ ਕਰ ਦਿੰਦਾ ਹੈ, ਮੁੱਲ ਤੁਹਾਡੇ ਸ਼ੇਡਰ ਤੱਕ ਪਹੁੰਚਣ ਤੋਂ ਪਹਿਲਾਂ।",
     "ਉਹ ਡੀਕੋਡ ਹੀ ਫਿਲਟਰਿੰਗ ਨੂੰ ਸਹੀ ਬਣਾਉਂਦਾ ਹੈ।",
     "ਬਾਈਲੀਨੀਅਰ, ਟ੍ਰਾਈਲੀਨੀਅਰ ਅਤੇ ਐਨਿਸੋਟ੍ਰੋਪਿਕ ਫਿਲਟਰਿੰਗ ਗੁਆਂਢੀ ਟੈਕਸਲਾਂ ਦੀ ਔਸਤ ਕੱਢਦੀ ਹੈ, ਅਤੇ ਔਸਤ ਸਿਰਫ਼ ਲੀਨੀਅਰ ਰੌਸ਼ਨੀ ਵਿੱਚ ਹੀ ਕੰਮ ਕਰਦੀ ਹੈ।",
     "ਇਸ ਦੀ ਬਜਾਏ ਏਨਕੋਡ ਕੀਤੇ ਮੁੱਲਾਂ ਨੂੰ ਫਿਲਟਰ ਕਰੋ, ਅਤੇ ਔਸਤਾਂ ਗਲਤ ਨਿਕਲਦੀਆਂ ਹਨ: ਕਿਨਾਰੇ ਅਤੇ ਗਰੇਡੀਐਂਟ ਦਿਖਾਈ ਦੇਣ ਯੋਗ ਤੌਰ 'ਤੇ ਬਹੁਤ ਹਨੇਰੇ ਹੋ ਜਾਂਦੇ ਹਨ।",
     "ਇਹ ਰੀਅਲ-ਟਾਈਮ ਗ੍ਰਾਫਿਕਸ ਵਿੱਚ ਸਭ ਤੋਂ ਆਮ ਰੰਗ ਬੱਗਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ।",
     "ਇਸ ਲਈ ਨਿਯਮ: ਰੰਗ ਟੈਕਸਚਰ, ਐਲਬੇਡੋ, ਡਿਫਿਊਜ਼ ਮੈਪ, ਫੋਟੋਆਂ, sRGB ਵਿੱਚ ਬਣਾਏ ਜਾਂਦੇ ਹਨ ਅਤੇ sRGB ਵਿਊ ਰਾਹੀਂ ਸੈਂਪਲ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਬਿਲਕੁਲ ਇੱਕ ਵਾਰ ਡੀਕੋਡ ਕੀਤੇ ਜਾਂਦੇ ਹਨ, ਸੈਂਪਲਿੰਗ 'ਤੇ।",
     "ਡਾਟਾ ਟੈਕਸਚਰ ਰੰਗ ਨਹੀਂ ਹਨ।",
     "ਨਾਰਮਲ ਮੈਪ, ਰਫਨੈੱਸ, ਮੈਟਲਨੈੱਸ, ਮਾਸਕ: ਇਹ ਸਾਦੇ ਵਿਊਆਂ ਰਾਹੀਂ ਸੈਂਪਲ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।",
     "ਕਿਸੇ ਇੱਕ ਨੂੰ sRGB ਵਿਊ ਰਾਹੀਂ ਲੰਘਾਓ, ਅਤੇ ਹਾਰਡਵੇਅਰ ਸਹਾਇਤਾ ਨਾਲ ਇਸਨੂੰ ਡੀਕੋਡ ਕਰੇਗਾ, ਅਤੇ ਤੁਹਾਡਾ ਡਾਟਾ ਖਰਾਬ ਕਰ ਦੇਵੇਗਾ।"],
    ["ਉਹੀ ਤਰੀਕਾ ਪਾਈਪਲਾਈਨ ਦੇ ਦੂਜੇ ਸਿਰੇ 'ਤੇ ਉਡੀਕਦਾ ਹੈ: ਫਰੇਮਬਫਰ।",
     "ਅਤੇ ਇੱਥੇ ਵੀ, ਵਿਊ ਹੀ ਕੰਮ ਕਰਦਾ ਹੈ।",
     "ਜ਼ਿਆਦਾਤਰ ਫਰੇਮਬਫਰ ਅਤੇ ਸਵੈਪਚੇਨ ਚਿੱਤਰ ਇੱਕ ਸਾਦੇ ਫਾਰਮੈਟ ਵਿੱਚ ਬਣਾਏ ਜਾਂਦੇ ਹਨ, Vulkan ਵਿੱਚ, Metal ਵਿੱਚ, Direct3D ਵਿੱਚ ਇੱਕੋ ਜਿਹੇ, ਅਤੇ sRGB ਵਿਊ ਰਾਹੀਂ ਰੈਂਡਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।",
     "ਜਿੱਥੇ ਚਿੱਤਰ ਮਿਊਟੇਬਲ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ, ਉਹੀ ਬਾਈਟ ਇੱਕ ਸਾਦਾ ਵਿਊ ਵੀ ਰੱਖ ਸਕਦੇ ਹਨ: sRGB ਵਿਊ ਚੁਣੋ ਅਤੇ ਪਰਿਵਰਤਨ ਚਾਲੂ ਹੈ, ਸਾਦਾ ਵਿਊ ਚੁਣੋ ਅਤੇ ਇਹ ਬੰਦ ਹੈ।",
     "sRGB ਵਿਊ ਰਾਹੀਂ ਰੈਂਡਰ ਕਰੋ, ਅਤੇ ਹਰ ਸ਼ੇਡਿੰਗ ਗਣਨਾ ਲੀਨੀਅਰ ਰੌਸ਼ਨੀ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ; ਹਾਰਡਵੇਅਰ ਹਰ ਮੁਕੰਮਲ ਰੰਗ ਨੂੰ ਲਿਖਦੇ ਸਮੇਂ sRGB ਵਿੱਚ ਏਨਕੋਡ ਕਰਦਾ ਹੈ।",
     "ਬਲੈਂਡਿੰਗ ਉਹ ਥਾਂ ਹੈ ਜਿੱਥੇ ਇਹ ਸਭ ਤੋਂ ਵੱਧ ਮਹੱਤਵ ਰੱਖਦਾ ਹੈ।",
     "ਜਦੋਂ ਕੋਈ ਪਾਰਦਰਸ਼ੀ ਫਰੈਗਮੈਂਟ ਟੀਚੇ 'ਤੇ ਆਉਂਦਾ ਹੈ, GPU ਸਟੋਰ ਕੀਤੇ ਪਿਕਸਲ ਨੂੰ ਲੀਨੀਅਰ ਵਿੱਚ ਵਾਪਸ ਡੀਕੋਡ ਕਰਦਾ ਹੈ, ਇਸਨੂੰ ਆਉਣ ਵਾਲੇ ਰੰਗ ਨਾਲ ਮਿਲਾਉਂਦਾ ਹੈ, ਅਤੇ ਨਤੀਜੇ ਨੂੰ ਸਟੋਰ 'ਤੇ ਮੁੜ ਏਨਕੋਡ ਕਰਦਾ ਹੈ।",
     "ਬਲੈਂਡ ਖੁਦ ਲੀਨੀਅਰ ਸਪੇਸ ਵਿੱਚ ਹੁੰਦਾ ਹੈ, ਜਿੱਥੇ ਰੌਸ਼ਨੀ ਨੂੰ ਜੋੜਨਾ ਅਤੇ ਔਸਤ ਕੱਢਣਾ ਅਸਲ ਵਿੱਚ ਅਰਥ ਰੱਖਦਾ ਹੈ।",
     "ਇਸ ਦੀ ਬਜਾਏ ਏਨਕੋਡ ਕੀਤੀ ਸਪੇਸ ਵਿੱਚ ਮਿਲਾਓ, ਅਤੇ ਪਾਰਦਰਸ਼ੀ ਓਵਰਲੈਪ ਬਹੁਤ ਹਨੇਰੇ ਨਿਕਲਦੇ ਹਨ, ਜਿੱਥੇ ਉਹ ਮਿਲਦੇ ਹਨ ਉੱਥੇ ਦਿਖਾਈ ਦੇਣ ਵਾਲੀ ਫਰਿੰਜ ਨਾਲ।",
     "ਮਲਟੀਸੈਂਪਲ ਰਿਜ਼ੋਲਵ ਵੀ ਉਹੀ ਨਿਯਮ ਖੇਡਦਾ ਹੈ: sRGB ਵਿਊ 'ਤੇ ਇਹ ਵੀ ਲੀਨੀਅਰ ਵਿੱਚ ਔਸਤ ਕੱਢਦਾ ਹੈ, ਅਤੇ ਇਸੇ ਲਈ ਚਮਕਦਾਰ ਪਿਛੋਕੜਾਂ ਦੇ ਵਿਰੁੱਧ ਕਿਨਾਰੇ ਹਨੇਰੇ ਹੋਣੇ ਬੰਦ ਹੋ ਜਾਂਦੇ ਹਨ।",
     "ਕੰਪਿਊਟ ਇਸ ਸਿਸਟਮ ਵਿੱਚ ਖਾਲੀ ਥਾਂ ਹੈ।",
     "ਕੰਪਿਊਟ ਸ਼ੇਡਰ ਕਿਸੇ ਵਿਊ ਰਾਹੀਂ ਨਹੀਂ ਲਿਖਦਾ: ਇਹ ਸਟੋਰੇਜ ਚਿੱਤਰ ਵਿੱਚ ਲਿਖਦਾ ਹੈ, ਅਤੇ ਸਟੋਰੇਜ ਚਿੱਤਰ ਲਿਖਤਾਂ ਕੋਈ sRGB ਪਰਿਵਰਤਨ ਨਹੀਂ ਕਰਦੀਆਂ।",
     "ਇਸ ਲਈ ਇੱਕ ਕੰਪਿਊਟ ਪਾਸ ਜੋ ਦਿਖਾਈ ਦੇਣ ਯੋਗ ਰੰਗ ਬਣਾਉਂਦਾ ਹੈ, ਆਮ ਤੌਰ 'ਤੇ ਹਾਰਡਵੇਅਰ ਪਰਿਵਰਤਨ ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਬਾਈਪਾਸ ਕਰ ਦਿੰਦਾ ਹੈ।",
     "ਇਸਨੂੰ ਜਾਂ ਤਾਂ ਖੁਦ sRGB ਏਨਕੋਡਿੰਗ ਹੱਥੀਂ ਕਰਨੀ ਪਵੇਗੀ, ਪਹਿਲਾਂ ਵਾਲੀ ਲਾਗਤ ਅਤੇ ਅਨੁਮਾਨ ਦੇ ਜੋਖਮ ਨਾਲ, ਜਾਂ ਆਪਣਾ ਲੀਨੀਅਰ ਨਤੀਜਾ ਬਾਅਦ ਵਾਲੇ ਪਾਸ ਨੂੰ ਦੇਣਾ ਪਵੇਗਾ ਜੋ sRGB ਵਿਊ ਰਾਹੀਂ ਲਿਖਦਾ ਹੈ।",
     "ਬਾਕੀ ਸਭ ਕੁਝ ਫਿਕਸਡ-ਫੰਕਸ਼ਨ ਹਾਰਡਵੇਅਰ ਹੈ।",
     "ਪਰਿਵਰਤਨ ਦੀ ਕੋਈ ਕੀਮਤ ਨਹੀਂ ਹੈ।"],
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
    segment, when present, is only a cross-check: out/seg can hold a
    STALE segment from an older cut (the VM carried a 67.1 s seg4 from
    an intermediate rework build against the current 99.5 s beat), and
    probing it silently corrupted every later beat's offsets."""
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
                continue  # translation pending for this beat (Dec 2, 2026)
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
        with open(os.path.join(SUBS, f"ep8-srgb-texture.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "srgb-hardware.en.studio.srt"), "w") as f:
        f.write("\n".join(
            f"{i}\n{srt_time(a + off)} --> {srt_time(b + off)}\n{c}\n"
            for i, (a, b, c) in enumerate(en_timed, 1)))
    print("studio srt cues", len(en_timed), "offset", off)
    # translated script files (machine-draft header)
    titles = {1: "When do you use an sRGB texture?",
              2: "sRGB Texture Sampling", 3: "sRGB Framebuffer Blending"}
    for lang in ("fr", "es", "it", "pt-br", "pt-pt", "zh", "pa"):
        lines = [f"# Episode 8 — What is an sRGB Texture? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Nov 25, 2026) — native-speaker review recommended before publishing.",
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
