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

Outputs: subtitles/metamerism.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/metamerism.en.studio.srt (English, pre-shifted by the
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




FR = [['Deux échantillons de tissu quittent la teinturerie comme une paire assortie.',
  'Sous la lampe lumière du jour du magasin, ils correspondent — mesurés pareil, delta E de zéro.',
  "Le client les ramène chez lui, sous la lumière d'une ampoule de couloir, et un échantillon est "
  'visiblement plus vert.',
  "Rien n'a déteint.",
  'La correspondance était conditionnelle, et la condition a expiré.',
  'La paire sont des métamères : deux couleurs avec des spectres différents — des empreintes de '
  "lumière différentes, longueur d'onde par longueur d'onde — qui produisent exactement la même "
  "réponse dans l'œil et les mêmes trois nombres sur la feuille de mesure.",
  "Elles n'ont jamais été la même couleur au sens physique.",
  'Elles étaient la même réponse à une question, sous une lumière, par un observateur.',
  "Cet épisode explique pourquoi cela peut arriver — c'est intégré dans la machinerie de la vision "
  "— et les deux façons dont une correspondance s'effondre : changez la lumière, ou changez les "
  'yeux.'],
 ["C'est l'arithmétique que la série a rencontrée au début.",
  "Un spectre est une longue liste : énergie à chaque longueur d'onde, des centaines de valeurs.",
  'Un œil — et chaque mesure qui en imite un — écrase cette liste en trois nombres.',
  'Trois types de cônes, trois sommes pondérées, trois valeurs tristimulus.',
  'Et un tel écrasement ne peut pas être inversé ni rendu unique : une infinité de spectres '
  'atterrissent sur les mêmes trois sommes.',
  'Les métamères sont ces collisions.',
  "Ce ne sont pas des défauts rares ; c'est le sous-produit garanti de la vision en trois canaux, "
  'et la reproduction des couleurs est construite par-dessus.',
  "Un écran ne reproduit jamais le spectre du coucher de soleil qu'il vous montre — il ne le peut "
  'pas.',
  "Il fabrique un métamère : trois lampes, rouge, verte et bleue, mélangées jusqu'à ce que leurs "
  'trois nombres correspondent à ceux du coucher de soleil, et votre œil, qui ne lit jamais que '
  'les trois nombres, accepte la contrefaçon complètement.',
  'Chaque photographie, chaque écran, chaque impression est une correspondance métamérique avec '
  'son original.',
  'Il fonctionne — tant que personne ne change la question.'],
 ['La contrefaçon échoue avec les échantillons.',
  "La couleur d'une surface est sa courbe de réflectance multipliée par le spectre de la lumière "
  'qui tombe dessus.',
  'Deux surfaces avec des courbes de réflectance différentes peuvent donner les mêmes trois '
  "nombres sous une lampe, parce que son spectre pondère les longueurs d'onde, cachant leurs "
  'différences.',
  'Changez la lampe — lumière du jour contre tungstène, ou une LED avec des trous dans son spectre '
  '— et la pondération change ; les différences cachées sont multipliées par de la lumière qui est '
  'là ; la correspondance se fend.',
  "C'est le métamérisme d'illuminant, l'ennemi de quiconque assortit des matériaux : la peinture "
  "qui correspondait à l'usine.",
  "On peut le mesurer avant qu'il morde.",
  'La CIE définit un indice de métamérisme spécial : prenez la paire correspondante sous la '
  'lumière de référence, recalculez sous une lumière test, et rapportez la différence de couleur '
  "qui apparaît — le delta E qu'elle cachait.",
  'Un indice bas est une correspondance avec de la marge.',
  'Un indice élevé est une correspondance en liberté conditionnelle.',
  "Et une condition qu'aucun indice ne peut réparer, parce qu'elle n'est pas dans la lumière.",
  'Elle est dans le spectateur.'],
 ['Aucune deux personnes ne portent les mêmes trois sensibilités de cônes.',
  "Les pigments, le jaunissement du cristallin et l'équilibre des cônes varient d'une personne à "
  "l'autre.",
  "Des spectres réglés pour entrer en collision dans les trois nombres d'une personne peuvent "
  "rater dans ceux d'une autre — le métamérisme d'observateur.",
  "L'épisode sur la mesure a présenté l'observateur standard : le système mesure les couleurs pour "
  'cette personne fictive.',
  'Vos yeux ne sont pas lui.',
  "Une correspondance parfaite pour l'observateur standard peut être un écart pour vous — aucun de "
  "vous deux n'a tort : vous êtes des instruments différents, et la correspondance n'a été faite "
  "que dans l'un d'eux.",
  "Le standard est en désaccord avec lui-même : l'observateur à deux degrés de 1931 et "
  "l'observateur à dix degrés de 1964 peuvent noter la même paire différemment — le métamérisme de "
  'taille de champ, le même effet.',
  "La morale n'est pas que la mesure des couleurs est cassée.",
  'Chaque correspondance est un contrat à trois — spectre, lumière, observateur — qui ne tient que '
  'tant que les trois signatures y restent.',
  'La section Peinture a mélangé des pigments pour assortir.',
  "Maintenant vous savez ce qu'une correspondance vaut, et ce qui peut l'annuler."]]

ES = [['Dos muestras de tela salen de la tintorería como una pareja igualada.',
  'Bajo la lámpara de luz diurna de la tienda coinciden — medidos igual, delta E de cero.',
  'El cliente se las lleva a casa, bajo la luz de una bombilla de pasillo, y una muestra es '
  'visiblemente más verde.',
  'Nada se destiñó.',
  'La coincidencia era condicional, y la condición expiró.',
  'La pareja son metámeros: dos colores con espectros diferentes — huellas de luz diferentes, '
  'longitud de onda a longitud de onda — que producen exactamente la misma respuesta en el ojo y '
  'los mismos tres números en la hoja de medición.',
  'Nunca fueron el mismo color en el sentido físico.',
  'Fueron la misma respuesta a una pregunta, bajo una luz, por un observador.',
  'Este episodio trata de por qué eso puede pasar — está integrado en la maquinaria de la visión — '
  'y de las dos maneras en que una coincidencia se desmorona: cambia la luz, o cambia los ojos.'],
 ['Es la aritmética que la serie conoció al principio.',
  'Un espectro es una lista larga: energía en cada longitud de onda, cientos de valores.',
  'Un ojo — y cada medición que imita uno — aplasta esa lista hasta tres números.',
  'Tres tipos de conos, tres sumas ponderadas, tres valores triestímulo.',
  'Y un aplastamiento así no puede revertirse ni hacerse único: infinitos espectros aterrizan en '
  'las mismas tres sumas.',
  'Los metámeros son esas colisiones.',
  'No son defectos raros; son el subproducto garantizado de ver en tres canales, y la reproducción '
  'del color está construida sobre ellos.',
  'Una pantalla nunca reproduce el espectro de la puesta de sol que te muestra — no puede.',
  'Fabrica un metámero: tres lámparas, roja, verde y azul, mezcladas hasta que sus tres números '
  'coinciden con los de la puesta de sol, y tu ojo, que solo lee los tres números, acepta la '
  'falsificación por completo.',
  'Cada fotografía, cada pantalla, cada impresión es una coincidencia metamérica con su original.',
  'Funciona — mientras nadie cambie la pregunta.'],
 ['La falsificación falla con las muestras.',
  'El color de una superficie es su curva de reflectancia multiplicada por el espectro de la luz '
  'que cae sobre ella.',
  'Dos superficies con curvas de reflectancia diferentes pueden dar los mismos tres números bajo '
  'una lámpara, porque su espectro pondera las longitudes de onda, escondiendo sus diferencias.',
  'Cambia la lámpara — luz diurna por tungsteno, o un LED con huecos en su espectro — y la '
  'ponderación cambia; las diferencias escondidas se multiplican por luz que está ahí; la '
  'coincidencia se parte.',
  'Esto es el metamerismo de iluminante, el enemigo de cualquiera que iguala materiales: la '
  'pintura que coincidía en la fábrica.',
  'Puede medirse antes de que muerda.',
  'La CIE define un índice de metamerismo especial: toma la pareja correspondiente bajo la luz de '
  'referencia, recalcula bajo una luz de prueba, e informa de la diferencia de color que aparece — '
  'el delta E que escondía.',
  'Un índice bajo es una coincidencia con margen.',
  'Uno alto es una coincidencia en libertad condicional.',
  'Y una condición que ningún índice puede arreglar, porque no está en la luz.',
  'Está en el espectador.'],
 ['No hay dos personas que lleven las mismas tres sensibilidades de conos.',
  'Los pigmentos, el amarilleo del cristalino y el equilibrio de conos varían de persona a '
  'persona.',
  'Espectros ajustados para colisionar en los tres números de una persona pueden fallar en los de '
  'otra — metamerismo de observador.',
  'El episodio de medición presentó al observador estándar: el sistema mide los colores para esa '
  'persona ficticia.',
  'Tus ojos no son él.',
  'Una coincidencia perfecta para el observador estándar puede ser un fallo para ti — ninguno de '
  'los dos está equivocado: sois instrumentos diferentes, y la coincidencia solo se hizo en uno de '
  'ellos.',
  'El estándar discrepa consigo mismo: el observador de dos grados de 1931 y el observador de diez '
  'grados de 1964 pueden puntuar la misma pareja de forma diferente — metamerismo de tamaño de '
  'campo, el mismo efecto.',
  'La moraleja no es que la medición del color esté rota.',
  'Cada coincidencia es un contrato de tres vías — espectro, luz, observador — que se mantiene '
  'solo mientras las tres firmas permanezcan en él.',
  'La sección de Pintura mezcló pigmentos para igualar.',
  'Ahora sabes lo que vale una coincidencia, y qué puede anularla.']]

IT = [['Due campioni di tessuto lasciano la tintoria come una coppia abbinata.',
  'Sotto la lampada a luce diurna del negozio corrispondono — misurati uguali, delta E di zero.',
  'Il cliente li porta a casa, sotto la luce di una lampadina del corridoio, e un campione è '
  'visibilmente più verde.',
  'Niente è sbiadito.',
  'La corrispondenza era condizionale, e la condizione è scaduta.',
  'La coppia sono metameri: due colori con spettri diversi — impronte di luce diverse, lunghezza '
  "d'onda per lunghezza d'onda — che producono esattamente la stessa risposta nell'occhio e gli "
  'stessi tre numeri sul foglio di misurazione.',
  'Non sono mai stati lo stesso colore in senso fisico.',
  'Erano la stessa risposta a una domanda, sotto una luce, da un osservatore.',
  'Questo episodio parla del perché ciò possa accadere — è integrato nel macchinario della visione '
  '— e dei due modi in cui una corrispondenza crolla: cambi la luce, o cambi gli occhi.'],
 ["È l'aritmetica che la serie ha incontrato all'inizio.",
  "Uno spettro è una lunga lista: energia a ogni lunghezza d'onda, centinaia di valori.",
  'Un occhio — e ogni misurazione che ne imita uno — schiaccia quella lista in tre numeri.',
  'Tre tipi di coni, tre somme ponderate, tre valori tristimolo.',
  'E uno schiacciamento così non può essere invertito né reso unico: infiniti spettri atterrano '
  'sulle stesse tre somme.',
  'I metameri sono quelle collisioni.',
  'Non sono difetti rari; sono il sottoprodotto garantito del vedere in tre canali, e la '
  'riproduzione del colore è costruita sopra di essi.',
  'Uno schermo non riproduce mai lo spettro del tramonto che ti mostra — non può.',
  'Fabbrica un metamero: tre lampade, rossa, verde e blu, mescolate finché i loro tre numeri non '
  'corrispondono a quelli del tramonto, e il tuo occhio, che legge sempre e solo i tre numeri, '
  'accetta la contraffazione completamente.',
  'Ogni fotografia, ogni schermo, ogni stampa è una corrispondenza metamerica con il suo '
  'originale.',
  'Funziona — finché nessuno cambia la domanda.'],
 ['La contraffazione fallisce con i campioni.',
  'Il colore di una superficie è la sua curva di riflettanza moltiplicata per lo spettro della '
  'luce che vi cade sopra.',
  'Due superfici con curve di riflettanza diverse possono dare gli stessi tre numeri sotto una '
  "lampada, perché il suo spettro pesa le lunghezze d'onda, nascondendo le loro differenze.",
  'Cambia la lampada — luce diurna per tungsteno, o un LED con buchi nel suo spettro — e la '
  "ponderazione cambia; le differenze nascoste vengono moltiplicate per luce che c'è; la "
  'corrispondenza si spacca.',
  'Questo è il metamerismo da illuminante, il nemico di chiunque abbini materiali: la vernice che '
  'corrispondeva in fabbrica.',
  'Può essere misurato prima che morda.',
  'La CIE definisce un indice di metamerismo speciale: prendi la coppia corrispondente sotto la '
  'luce di riferimento, ricalcola sotto una luce di prova, e riporta la differenza di colore che '
  'appare — il delta E che nascondeva.',
  'Un indice basso è una corrispondenza con margine.',
  'Uno alto è una corrispondenza in libertà vigilata.',
  'E una condizione che nessun indice può sistemare, perché non è nella luce.',
  'È nello spettatore.'],
 ['Non esistono due persone con le stesse tre sensibilità dei coni.',
  "I pigmenti, l'ingiallimento del cristallino e l'equilibrio dei coni variano da persona a "
  'persona.',
  'Spettri tarati per collidere nei tre numeri di una persona possono mancare in quelli di '
  "un'altra — metamerismo da osservatore.",
  "L'episodio sulla misurazione ha introdotto l'osservatore standard: il sistema misura i colori "
  'per quella persona fittizia.',
  'I tuoi occhi non sono lui.',
  "Una corrispondenza perfetta per l'osservatore standard può essere un errore per te — nessuno "
  'dei due ha torto: siete strumenti diversi, e la corrispondenza è stata fatta solo in uno di '
  'essi.',
  "Lo standard è in disaccordo con se stesso: l'osservatore a due gradi del 1931 e l'osservatore a "
  'dieci gradi del 1964 possono valutare la stessa coppia in modo diverso — metamerismo da '
  'dimensione del campo, lo stesso effetto.',
  'La morale non è che la misurazione del colore sia rotta.',
  'Ogni corrispondenza è un contratto a tre vie — spettro, luce, osservatore — e regge solo finché '
  'tutte e tre le firme restano su di esso.',
  'La sezione Vernice ha mescolato pigmenti per abbinare.',
  'Ora sai quanto vale una corrispondenza, e cosa può annullarla.']]

PT_BR = [['Duas amostras de tecido saem da tinturaria como um par combinado.',
  'Sob a lâmpada de luz do dia da loja, elas combinam — medidas iguais, delta E de zero.',
  'O cliente as leva para casa, sob a luz de uma lâmpada de corredor, e uma amostra está '
  'visivelmente mais verde.',
  'Nada desbotou.',
  'A combinação era condicional, e a condição expirou.',
  'O par são metâmeros: duas cores com espectros diferentes — impressões digitais de luz '
  'diferentes, comprimento de onda por comprimento de onda — que produzem exatamente a mesma '
  'resposta no olho e os mesmos três números na folha de medição.',
  'Elas nunca foram a mesma cor no sentido físico.',
  'Elas eram a mesma resposta a uma pergunta, sob uma luz, por um observador.',
  'Este episódio é sobre por que isso pode acontecer — está embutido na maquinaria da visão — e '
  'sobre as duas maneiras como uma combinação desmorona: mude a luz, ou mude os olhos.'],
 ['É a aritmética que a série encontrou no começo.',
  'Um espectro é uma lista longa: energia em cada comprimento de onda, centenas de valores.',
  'Um olho — e cada medição que imita um — esmaga essa lista em três números.',
  'Três tipos de cones, três somas ponderadas, três valores triestímulo.',
  'E um esmagamento assim não pode ser revertido nem tornado único: infinitos espectros pousam nas '
  'mesmas três somas.',
  'Metâmeros são essas colisões.',
  'Eles não são defeitos raros; são o subproduto garantido de ver em três canais, e a reprodução '
  'de cor é construída sobre eles.',
  'Uma tela nunca reproduz o espectro do pôr do sol que ela mostra — ela não pode.',
  'Ela fabrica um metâmero: três lâmpadas, vermelha, verde e azul, misturadas até seus três '
  'números corresponderem aos do pôr do sol, e seu olho, que só lê os três números, aceita a '
  'falsificação completamente.',
  'Cada fotografia, cada tela, cada impressão é uma combinação metamérica com seu original.',
  'Funciona — desde que ninguém mude a pergunta.'],
 ['A falsificação falha com as amostras.',
  'A cor de uma superfície é sua curva de refletância multiplicada pelo espectro da luz que cai '
  'sobre ela.',
  'Duas superfícies com curvas de refletância diferentes podem dar os mesmos três números sob uma '
  'lâmpada, porque seu espectro pondera os comprimentos de onda, escondendo suas diferenças.',
  'Troque a lâmpada — luz do dia por tungstênio, ou um LED com buracos em seu espectro — e a '
  'ponderação muda; as diferenças escondidas são multiplicadas por luz que está lá; a combinação '
  'se parte.',
  'Isso é o metamerismo de iluminante, o inimigo de quem combina materiais: a tinta que combinava '
  'na fábrica.',
  'Ele pode ser medido antes de morder.',
  'A CIE define um índice de metamerismo especial: pegue o par correspondente sob a luz de '
  'referência, recalcule sob uma luz de teste, e relate a diferença de cor que aparece — o delta E '
  'que ela escondia.',
  'Um índice baixo é uma combinação com margem.',
  'Um alto é uma combinação em liberdade condicional.',
  'E uma condição que nenhum índice pode consertar, porque ela não está na luz.',
  'Ela está no espectador.'],
 ['Nenhuma duas pessoas carregam as mesmas três sensibilidades de cones.',
  'Os pigmentos, o amarelamento do cristalino e o equilíbrio dos cones variam de pessoa para '
  'pessoa.',
  'Espectros ajustados para colidir nos três números de uma pessoa podem errar nos de outra — '
  'metamerismo de observador.',
  'O episódio de medição apresentou o observador padrão: o sistema mede cores para essa pessoa '
  'fictícia.',
  'Seus olhos não são ele.',
  'Uma combinação perfeita para o observador padrão pode ser um erro para você — nenhum dos dois '
  'está errado: vocês são instrumentos diferentes, e a combinação só foi feita em um deles.',
  'O padrão discorda de si mesmo: o observador de dois graus de 1931 e o observador de dez graus '
  'de 1964 podem pontuar o mesmo par de forma diferente — metamerismo de tamanho de campo, o mesmo '
  'efeito.',
  'A moral não é que a medição de cor está quebrada.',
  'Cada combinação é um contrato de três vias — espectro, luz, observador — e ele se mantém apenas '
  'enquanto as três assinaturas permanecerem nele.',
  'A seção de Tintas misturou pigmentos para combinar.',
  'Agora você sabe o que uma combinação vale, e o que pode anulá-la.']]

PT_PT = [['Duas amostras de tecido saem da tinturaria como um par combinado.',
  'Sob a lâmpada de luz do dia da loja, elas combinam — medidas iguais, delta E de zero.',
  'O cliente leva-as para casa, sob a luz de uma lâmpada de corredor, e uma amostra está '
  'visivelmente mais verde.',
  'Nada desbotou.',
  'A combinação era condicional, e a condição expirou.',
  'O par são metâmeros: duas cores com espectros diferentes — impressões digitais de luz '
  'diferentes, comprimento de onda por comprimento de onda — que produzem exatamente a mesma '
  'resposta no olho e os mesmos três números na folha de medição.',
  'Elas nunca foram a mesma cor no sentido físico.',
  'Elas eram a mesma resposta a uma pergunta, sob uma luz, por um observador.',
  'Este episódio é sobre por que isso pode acontecer — está embutido na maquinaria da visão — e '
  'sobre as duas maneiras como uma combinação assim desmorona: mude a luz, ou mude os olhos.'],
 ['É a aritmética que a série encontrou no começo.',
  'Um espectro é uma lista longa: energia em cada comprimento de onda, centenas de valores.',
  'Um olho — e cada medição que imita um — esmaga essa lista em três números.',
  'Três tipos de cones, três somas ponderadas, três valores triestímulo.',
  'E um esmagamento assim não pode ser revertido nem tornado único: infinitos espectros pousam nas '
  'mesmas três somas.',
  'Metâmeros são essas colisões.',
  'Eles não são defeitos raros; são o subproduto garantido de ver em três canais, e a reprodução '
  'de cor é construída sobre eles.',
  'Um ecrã nunca reproduz o espectro do pôr do sol que ele mostra — ele não pode.',
  'Ele fabrica um metâmero: três lâmpadas, vermelha, verde e azul, misturadas até os seus três '
  'números corresponderem aos do pôr do sol, e o seu olho, que só lê os três números, aceita a '
  'falsificação completamente.',
  'Cada fotografia, cada ecrã, cada impressão é uma combinação metamérica com o seu original.',
  'Funciona — desde que ninguém mude a pergunta.'],
 ['A falsificação falha com as amostras.',
  'A cor de uma superfície é a sua curva de refletância multiplicada pelo espectro da luz que cai '
  'sobre ela.',
  'Duas superfícies com curvas de refletância diferentes podem dar os mesmos três números sob uma '
  'lâmpada, porque o seu espectro pondera os comprimentos de onda, escondendo as suas diferenças.',
  'Troque a lâmpada — luz do dia por tungsténio, ou um LED com buracos no seu espectro — e a '
  'ponderação muda; as diferenças escondidas são multiplicadas por luz que está lá; a combinação '
  'parte-se.',
  'Isso é o metamerismo de iluminante, o inimigo de quem combina materiais: a tinta que combinava '
  'na fábrica.',
  'Ele pode ser medido antes de morder.',
  'A CIE define um índice de metamerismo especial: pegue o par correspondente sob a luz de '
  'referência, recalcule sob uma luz de teste, e relate a diferença de cor que aparece — o delta E '
  'que ela escondia.',
  'Um índice baixo é uma combinação com margem.',
  'Um alto é uma combinação em liberdade condicional.',
  'E uma condição que nenhum índice pode consertar, porque ela não está na luz.',
  'Ela está no espectador.'],
 ['Nenhuma duas pessoas carregam as mesmas três sensibilidades de cones.',
  'Os pigmentos, o amarelamento do cristalino e o equilíbrio dos cones variam de pessoa para '
  'pessoa.',
  'Espectros ajustados para colidir nos três números de uma pessoa podem errar nos de outra — '
  'metamerismo de observador.',
  'O episódio de medição apresentou o observador padrão: o sistema mede cores para essa pessoa '
  'fictícia.',
  'Os seus olhos não são ele.',
  'Uma combinação perfeita para o observador padrão pode ser um erro para si — nenhum dos dois '
  'está errado: vocês são instrumentos diferentes, e a combinação só foi feita num deles.',
  'O padrão discorda de si mesmo: o observador de dois graus de 1931 e o observador de dez graus '
  'de 1964 podem pontuar o mesmo par de forma diferente — metamerismo de tamanho de campo, o mesmo '
  'efeito.',
  'A moral não é que a medição de cor está quebrada.',
  'Cada combinação é um contrato de três vias — espectro, luz, observador — e ele mantém-se apenas '
  'enquanto as três assinaturas permanecerem nele.',
  'A secção de Tintas misturou pigmentos para combinar.',
  'Agora sabe o que uma combinação vale, e o que pode anulá-la.']]

ZH = [['两块布样作为一对匹配的样品离开染厂。',
  '在商店的日光灯下，它们匹配——测出来相同，delta E 为零。',
  '顾客把它们带回家，在走廊灯泡的光下，一块布样明显更绿。',
  '什么都没有褪色。',
  '匹配是有条件的，而条件过期了。',
  '这对样品是同色异谱体：两种具有不同光谱的颜色——逐个波长都不同的光的指纹——却在眼睛中产生完全相同的响应，在测量表上产生相同的三个数字。',
  '它们在物理意义上从来就不是同一种颜色。',
  '它们是对同一个问题的同一种回答，在一种光下、由一个观察者。',
  '这一集讲的是为什么这可能发生——它内置于视觉的机制之中——以及这种匹配瓦解的两种方式：换光，或者换眼睛。'],
 ['这是本系列在开始就遇到的算术。',
  '光谱是一份长长的清单：每个波长上的能量，数百个值。',
  '眼睛——以及每一个模仿眼睛的测量——把这份清单压缩成三个数字。',
  '三种视锥细胞，三个加权和，三个三刺激值。',
  '而这样的压缩无法逆转，也无法唯一：无限多光谱会落在同样的三个总和上。',
  '同色异谱体就是这些碰撞。',
  '它们不是罕见的缺陷；它们是三通道视觉的必然副产品，而颜色再现建立在它们之上。',
  '屏幕从不复制它向你展示的日落的光谱——它做不到。',
  '它制造一个同色异谱体：三盏灯，红、绿、蓝，混合直到它们的三个数字与日落的相符，而你的眼睛只读那三个数字，于是完全接受了这件赝品。',
  '每一张照片、每一块显示屏、每一份印刷品，都是与其原件的同色异谱匹配。',
  '它运转良好——只要没有人改变问题。'],
 ['赝品在布样上失效。',
  '一个表面的颜色是它的反射率曲线乘以落在它上面的光的光谱。',
  '两个具有不同反射率曲线的表面在一盏灯下可以给出同样的三个数字，因为它的光谱对波长加权，掩盖了它们的差异。',
  '换掉灯——日光换钨丝灯，或光谱有缺口的 LED——权重就变了；隐藏的差异被真实存在的光放大；匹配随之破裂。',
  '这就是光源同色异谱，它是任何做材料匹配的人的敌人：在工厂里匹配的油漆。',
  '它可以在咬人之前被测量出来。',
  'CIE 定义了一个特殊的同色异谱指数：取在参考光下对应的那一对，在测试光下重新计算，并报告出现的色差——它所隐藏的那个 delta E。',
  '低指数是留有余地的匹配。',
  '高指数是假释中的匹配。',
  '还有一个条件是任何指数都修不了的，因为它不在光里。',
  '它在观看者身上。'],
 ['没有两个人的三种视锥敏感度是相同的。',
  '色素、晶状体变黄和视锥平衡因人而异。',
  '被调校为在某个人三个数字中碰撞的光谱，可能在另一个人的数字中错过——观察者同色异谱。',
  '测量那一集介绍了标准观察者：系统为那个虚构的人测量颜色。',
  '你的眼睛不是他。',
  '为标准观察者完美的匹配，对你来说可能是偏差——你们都没有错：你们是不同的仪器，而匹配只在其中一个仪器中成立过。',
  '标准自身与自己意见不一：1931 年的两度观察者和 1964 年的十度观察者可以给同一对样品打出不同的分数——视场大小同色异谱，同一个效应。',
  '寓意不是颜色测量坏了。',
  '每一次匹配都是一份三方合同——光谱、光、观察者——只有当三个签名都留在上面时，它才成立。',
  '油漆那一节混合颜料来做匹配。',
  '现在你知道一次匹配值多少了，也知道什么能让它作废。']]

PA = [['ਦੋ ਕੱਪੜੇ ਦੇ ਨਮੂਨੇ ਰੰਗਾਈ ਵਾਲੀ ਥਾਂ ਤੋਂ ਮੇਲ ਖਾਂਦੀ ਜੋੜੀ ਵਜੋਂ ਨਿਕਲਦੇ ਹਨ।',
  'ਦੁਕਾਨ ਦੇ ਦਿਨ-ਰੋਸ਼ਨੀ ਲੈਂਪ ਹੇਠਾਂ ਉਹ ਮੇਲ ਖਾਂਦੇ ਹਨ — ਇੱਕੋ ਜਿਹੇ ਮਾਪੇ ਗਏ, ਜ਼ੀਰੋ ਦਾ ਡੈਲਟਾ E।',
  "ਗਾਹਕ ਉਹਨਾਂ ਨੂੰ ਘਰ ਲੈ ਜਾਂਦਾ ਹੈ, ਇੱਕ ਹਾਲਵੇ ਬਲਬ ਦੀ ਰੋਸ਼ਨੀ ਹੇਠਾਂ, ਅਤੇ ਇੱਕ ਨਮੂਨਾ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ ਹਰਾ "
  'ਹੈ।',
  'ਕੁਝ ਫਿੱਕਾ ਨਹੀਂ ਪਿਆ।',
  'ਮੇਲ ਸ਼ਰਤੀਆ ਸੀ, ਅਤੇ ਸ਼ਰਤ ਖਤਮ ਹੋ ਗਈ।',
  'ਜੋੜੀ ਮੈਟਾਮਰ ਹਨ: ਵੱਖ-ਵੱਖ ਸਪੈਕਟ੍ਰਾ ਵਾਲੇ ਦੋ ਰੰਗ — ਤਰੰਗ-ਲੰਬਾਈ ਦਰ ਤਰੰਗ-ਲੰਬਾਈ, ਰੋਸ਼ਨੀ ਦੇ ਵੱਖ-ਵੱਖ '
  "ਅੰਗੂਠਾ-ਨਿਸ਼ਾਨ — ਜੋ ਅੱਖ ਵਿੱਚ ਬਿਲਕੁਲ ਇੱਕੋ ਪ੍ਰਤੀਕਿਰਿਆ ਅਤੇ ਮਾਪ ਸ਼ੀਟ 'ਤੇ ਇੱਕੋ ਤਿੰਨ ਨੰਬਰ ਪੈਦਾ ਕਰਦੇ "
  'ਹਨ।',
  'ਉਹ ਭੌਤਿਕ ਅਰਥ ਵਿੱਚ ਕਦੇ ਇੱਕੋ ਰੰਗ ਨਹੀਂ ਸਨ।',
  'ਉਹ ਇੱਕ ਸਵਾਲ ਦਾ ਇੱਕੋ ਜਵਾਬ ਸਨ, ਇੱਕ ਰੋਸ਼ਨੀ ਹੇਠਾਂ, ਇੱਕ ਨਿਰੀਖਕ ਦੁਆਰਾ।',
  'ਇਹ ਐਪੀਸੋਡ ਇਸ ਬਾਰੇ ਹੈ ਕਿ ਇਹ ਕਿਉਂ ਹੋ ਸਕਦਾ ਹੈ — ਇਹ ਦ੍ਰਿਸ਼ਟੀ ਦੀ ਮਸ਼ੀਨਰੀ ਵਿੱਚ ਬਣਿਆ ਹੈ — ਅਤੇ ਉਹਨਾਂ ਦੋ '
  'ਤਰੀਕਿਆਂ ਬਾਰੇ ਜਿਨ੍ਹਾਂ ਨਾਲ ਮੇਲ ਢਹਿ ਜਾਂਦਾ ਹੈ: ਰੋਸ਼ਨੀ ਬਦਲੋ, ਜਾਂ ਅੱਖਾਂ ਬਦਲੋ।'],
 ['ਇਹ ਉਹ ਗਣਿਤ ਹੈ ਜੋ ਲੜੀ ਨੇ ਸ਼ੁਰੂ ਵਿੱਚ ਮਿਲਿਆ ਸੀ।',
  "ਇੱਕ ਸਪੈਕਟ੍ਰਮ ਇੱਕ ਲੰਬੀ ਸੂਚੀ ਹੈ: ਹਰ ਤਰੰਗ-ਲੰਬਾਈ 'ਤੇ ਊਰਜਾ, ਸੈਂਕੜੇ ਮੁੱਲ।",
  'ਇੱਕ ਅੱਖ — ਅਤੇ ਹਰ ਮਾਪ ਜੋ ਇੱਕ ਦੀ ਨਕਲ ਕਰਦਾ ਹੈ — ਉਸ ਸੂਚੀ ਨੂੰ ਤਿੰਨ ਨੰਬਰਾਂ ਵਿੱਚ ਕੁਚਲ ਦਿੰਦਾ ਹੈ।',
  'ਤਿੰਨ ਕੋਨ ਕਿਸਮਾਂ, ਤਿੰਨ ਭਾਰ ਵਾਲੇ ਜੋੜ, ਤਿੰਨ ਟ੍ਰਾਈਸਟਿਮੂਲਸ ਮੁੱਲ।',
  'ਅਤੇ ਅਜਿਹਾ ਕੁਚਲਣਾ ਉਲਟਾਇਆ ਨਹੀਂ ਜਾ ਸਕਦਾ ਅਤੇ ਨਾ ਹੀ ਵਿਲੱਖਣ ਬਣਾਇਆ ਜਾ ਸਕਦਾ ਹੈ: ਅਨੰਤ ਸਪੈਕਟ੍ਰਾ ਇੱਕੋ ਤਿੰਨ '
  "ਜੋੜਾਂ 'ਤੇ ਆਉਂਦੇ ਹਨ।",
  'ਮੈਟਾਮਰ ਉਹ ਟੱਕਰਾਂ ਹਨ।',
  'ਉਹ ਦੁਰਲੱਭ ਨੁਕਸ ਨਹੀਂ ਹਨ; ਉਹ ਤਿੰਨ-ਚੈਨਲ ਦੇਖਣ ਦਾ ਗਾਰੰਟੀਸ਼ੁਦਾ ਉਪ-ਉਤਪਾਦ ਹਨ, ਅਤੇ ਰੰਗ ਪ੍ਰਜਨਨ ਉਹਨਾਂ ਦੇ '
  'ਉੱਪਰ ਬਣਿਆ ਹੈ।',
  'ਇੱਕ ਸਕ੍ਰੀਨ ਕਦੇ ਵੀ ਉਸ ਸੂਰਜ ਡੁੱਬਣ ਦੇ ਸਪੈਕਟ੍ਰਮ ਨੂੰ ਦੁਬਾਰਾ ਨਹੀਂ ਬਣਾਉਂਦੀ ਜੋ ਇਹ ਤੁਹਾਨੂੰ ਦਿਖਾਉਂਦੀ ਹੈ — '
  'ਇਹ ਨਹੀਂ ਕਰ ਸਕਦੀ।',
  'ਇਹ ਇੱਕ ਮੈਟਾਮਰ ਬਣਾਉਂਦੀ ਹੈ: ਤਿੰਨ ਲੈਂਪ, ਲਾਲ, ਹਰਾ ਅਤੇ ਨੀਲਾ, ਜਦੋਂ ਤੱਕ ਉਹਨਾਂ ਦੇ ਤਿੰਨ ਨੰਬਰ ਸੂਰਜ ਡੁੱਬਣ '
  'ਦੇ ਨੰਬਰਾਂ ਨਾਲ ਮੇਲ ਨਹੀਂ ਖਾਂਦੇ, ਮਿਲਾਏ ਗਏ, ਅਤੇ ਤੁਹਾਡੀ ਅੱਖ, ਜੋ ਸਿਰਫ਼ ਤਿੰਨ ਨੰਬਰ ਹੀ ਪੜ੍ਹਦੀ ਹੈ, ਜਾਅਲੀ '
  'ਨੂੰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਸਵੀਕਾਰ ਕਰਦੀ ਹੈ।',
  'ਹਰ ਤਸਵੀਰ, ਹਰ ਡਿਸਪਲੇ, ਹਰ ਛਾਪਾ ਇਸਦੇ ਅਸਲੀ ਨਾਲ ਇੱਕ ਮੈਟਾਮਰਿਕ ਮੇਲ ਹੈ।',
  'ਇਹ ਕੰਮ ਕਰਦਾ ਹੈ — ਜਦੋਂ ਤੱਕ ਕੋਈ ਸਵਾਲ ਨਹੀਂ ਬਦਲਦਾ।'],
 ['ਜਾਅਲੀ ਨਮੂਨਿਆਂ ਨਾਲ ਫੇਲ੍ਹ ਹੁੰਦੀ ਹੈ।',
  "ਇੱਕ ਸਤਹ ਦਾ ਰੰਗ ਇਸਦੀ ਪ੍ਰਤੀਬਿੰਬ ਵਕਰ ਨੂੰ ਇਸ 'ਤੇ ਪੈਣ ਵਾਲੀ ਰੋਸ਼ਨੀ ਦੇ ਸਪੈਕਟ੍ਰਮ ਨਾਲ ਗੁਣਾ ਕੀਤਾ ਜਾਂਦਾ "
  'ਹੈ।',
  'ਵੱਖ-ਵੱਖ ਪ੍ਰਤੀਬਿੰਬ ਵਕਰਾਂ ਵਾਲੀਆਂ ਦੋ ਸਤਹਾਂ ਇੱਕ ਲੈਂਪ ਹੇਠਾਂ ਇੱਕੋ ਤਿੰਨ ਨੰਬਰ ਦੇ ਸਕਦੀਆਂ ਹਨ, ਕਿਉਂਕਿ ਇਸਦਾ '
  'ਸਪੈਕਟ੍ਰਮ ਤਰੰਗ-ਲੰਬਾਈਆਂ ਨੂੰ ਭਾਰ ਦਿੰਦਾ ਹੈ, ਉਹਨਾਂ ਦੇ ਫਰਕਾਂ ਨੂੰ ਲੁਕਾਉਂਦਾ ਹੈ।',
  'ਲੈਂਪ ਬਦਲੋ — ਦਿਨ ਦੀ ਰੋਸ਼ਨੀ ਟੰਗਸਟਨ ਲਈ, ਜਾਂ ਆਪਣੇ ਸਪੈਕਟ੍ਰਮ ਵਿੱਚ ਪਾੜੇ ਵਾਲਾ LED — ਅਤੇ ਭਾਰ ਬਦਲ ਜਾਂਦਾ '
  'ਹੈ; ਲੁਕੇ ਫਰਕ ਉਸ ਰੋਸ਼ਨੀ ਨਾਲ ਗੁਣਾ ਹੋ ਜਾਂਦੇ ਹਨ ਜੋ ਉੱਥੇ ਹੈ; ਮੇਲ ਟੁੱਟ ਜਾਂਦਾ ਹੈ।',
  'ਇਹ ਇਲੂਮੀਨੈਂਟ ਮੈਟਾਮਰਿਜ਼ਮ ਹੈ, ਸਮੱਗਰੀ ਮਿਲਾਉਣ ਵਾਲੇ ਕਿਸੇ ਵੀ ਵਿਅਕਤੀ ਦਾ ਦੁਸ਼ਮਣ: ਉਹ ਰੰਗ ਜੋ ਫੈਕਟਰੀ ਵਿੱਚ '
  'ਮੇਲ ਖਾਂਦਾ ਸੀ।',
  'ਇਸਨੂੰ ਕੱਟਣ ਤੋਂ ਪਹਿਲਾਂ ਮਾਪਿਆ ਜਾ ਸਕਦਾ ਹੈ।',
  'CIE ਇੱਕ ਵਿਸ਼ੇਸ਼ ਮੈਟਾਮਰਿਜ਼ਮ ਇੰਡੈਕਸ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦਾ ਹੈ: ਉਹ ਜੋੜੀ ਲਓ ਜੋ ਹਵਾਲਾ ਰੋਸ਼ਨੀ ਹੇਠਾਂ ਮੇਲ ਖਾਂਦੀ '
  'ਹੈ, ਟੈਸਟ ਰੋਸ਼ਨੀ ਹੇਠਾਂ ਦੁਬਾਰਾ ਗਿਣੋ, ਅਤੇ ਦਿਖਾਈ ਦੇਣ ਵਾਲੇ ਰੰਗ ਫਰਕ ਦੀ ਰਿਪੋਰਟ ਕਰੋ — ਉਹ ਡੈਲਟਾ E ਜੋ ਇਹ '
  'ਲੁਕਾ ਰਿਹਾ ਸੀ।',
  'ਘੱਟ ਇੰਡੈਕਸ ਹਾਸ਼ੀਏ ਵਾਲਾ ਮੇਲ ਹੈ।',
  "ਉੱਚਾ ਇੱਕ ਪੈਰੋਲ 'ਤੇ ਮੇਲ ਹੈ।",
  'ਅਤੇ ਇੱਕ ਸ਼ਰਤ ਹੈ ਜੋ ਕੋਈ ਇੰਡੈਕਸ ਠੀਕ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਕਿਉਂਕਿ ਇਹ ਰੋਸ਼ਨੀ ਵਿੱਚ ਨਹੀਂ ਹੈ।',
  'ਇਹ ਦਰਸ਼ਕ ਵਿੱਚ ਹੈ।'],
 ['ਕੋਈ ਵੀ ਦੋ ਲੋਕ ਇੱਕੋ ਤਿੰਨ ਕੋਨ ਸੰਵੇਦਨਸ਼ੀਲਤਾਵਾਂ ਨਹੀਂ ਰੱਖਦੇ।',
  'ਰੰਗਦਾਰ ਪਦਾਰਥ, ਲੈਂਸ ਦਾ ਪੀਲਾ ਹੋਣਾ ਅਤੇ ਕੋਨ ਸੰਤੁਲਨ ਵਿਅਕਤੀ ਅਨੁਸਾਰ ਬਦਲਦੇ ਹਨ।',
  'ਇੱਕ ਵਿਅਕਤੀ ਦੇ ਤਿੰਨ ਨੰਬਰਾਂ ਵਿੱਚ ਟਕਰਾਉਣ ਲਈ ਟਿਊਨ ਕੀਤੇ ਸਪੈਕਟ੍ਰਾ ਦੂਜੇ ਦੇ ਨੰਬਰਾਂ ਵਿੱਚ ਖੁੰਝ ਸਕਦੇ ਹਨ — '
  'ਨਿਰੀਖਕ ਮੈਟਾਮਰਿਜ਼ਮ।',
  'ਮਾਪ ਐਪੀਸੋਡ ਨੇ ਮਿਆਰੀ ਨਿਰੀਖਕ ਨੂੰ ਪੇਸ਼ ਕੀਤਾ: ਸਿਸਟਮ ਉਸ ਕਾਲਪਨਿਕ ਵਿਅਕਤੀ ਲਈ ਰੰਗ ਮਾਪਦਾ ਹੈ।',
  'ਤੁਹਾਡੀਆਂ ਅੱਖਾਂ ਉਹ ਨਹੀਂ ਹਨ।',
  'ਮਿਆਰੀ ਨਿਰੀਖਕ ਲਈ ਸੰਪੂਰਨ ਮੇਲ ਤੁਹਾਡੇ ਲਈ ਇੱਕ ਗਲਤੀ ਹੋ ਸਕਦਾ ਹੈ — ਤੁਹਾਡੇ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਗਲਤ ਨਹੀਂ ਹੈ: '
  'ਤੁਸੀਂ ਵੱਖਰੇ ਯੰਤਰ ਹੋ, ਅਤੇ ਮੇਲ ਸਿਰਫ਼ ਉਹਨਾਂ ਵਿੱਚੋਂ ਇੱਕ ਵਿੱਚ ਹੀ ਬਣਿਆ ਸੀ।',
  'ਮਿਆਰ ਖੁਦ ਆਪਣੇ ਆਪ ਨਾਲ ਅਸਹਿਮਤ ਹੈ: 1931 ਦਾ ਦੋ-ਡਿਗਰੀ ਨਿਰੀਖਕ ਅਤੇ 1964 ਦਾ ਦਸ-ਡਿਗਰੀ ਨਿਰੀਖਕ ਇੱਕੋ ਜੋੜੀ '
  "ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਸਕੋਰ ਕਰ ਸਕਦੇ ਹਨ — ਫੀਲਡ-ਸਾਈਜ਼ ਮੈਟਾਮਰਿਜ਼ਮ, ਉਹੀ ਪ੍ਰਭਾਵ।",
  'ਸਿੱਖਿਆ ਇਹ ਨਹੀਂ ਹੈ ਕਿ ਰੰਗ ਮਾਪ ਟੁੱਟਿਆ ਹੋਇਆ ਹੈ।',
  'ਹਰ ਮੇਲ ਇੱਕ ਤਿੰਨ-ਪੱਖੀ ਇਕਰਾਰਨਾਮਾ ਹੈ — ਸਪੈਕਟ੍ਰਮ, ਰੋਸ਼ਨੀ, ਨਿਰੀਖਕ — ਅਤੇ ਇਹ ਸਿਰਫ਼ ਉਦੋਂ ਤੱਕ ਰਹਿੰਦਾ ਹੈ '
  "ਜਦੋਂ ਤੱਕ ਤਿੰਨੇ ਦਸਤਖਤ ਇਸ 'ਤੇ ਰਹਿੰਦੇ ਹਨ।",
  'ਪੇਂਟ ਭਾਗ ਨੇ ਮੇਲ ਕਰਨ ਲਈ ਰੰਗਦਾਰ ਪਦਾਰਥ ਮਿਲਾਏ।',
  'ਹੁਣ ਤੁਸੀਂ ਜਾਣਦੇ ਹੋ ਕਿ ਇੱਕ ਮੇਲ ਦੀ ਕੀਮਤ ਕੀ ਹੈ, ਅਤੇ ਕੀ ਇਸਨੂੰ ਰੱਦ ਕਰ ਸਕਦਾ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"metamerism.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "metamerism.en.studio.srt"), "w") as f:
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
