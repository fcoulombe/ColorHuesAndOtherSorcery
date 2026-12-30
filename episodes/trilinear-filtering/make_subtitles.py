"""Subtitles for the What is Trilinear Filtering? episode — What is Trilinear Filtering?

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

Outputs: subtitles/trilinear-filtering.<lang>.srt for the eight languages
(timed against the PLAIN cut; join_umbrella shifts them by the
intro-card duration when embedding) plus
subtitles/trilinear-filtering.en.studio.srt (English, pre-shifted by the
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




FR = [["Le filtrage trilinéaire existe à cause d'un embarras précis : la bande.", 'Prenez le sol du dernier épisode — mipmapé, bilinéaire dans chaque niveau.', 'Près de la caméra, il est net.', 'Loin, il est doux, correctement.', "Mais entre les deux, exactement à la distance où le matériel passe d'un niveau de mip au suivant, la qualité change d'un coup : une ligne visible traverse la surface là où la texture perd un cran, et quand vous bougez, la ligne bouge avec vous, balayant le monde comme une ligne de marée.", "Rien n'est faux dans aucune des deux régions.", "L'artefact vit entièrement dans la transition.", "Les niveaux de mip sont un escalier ; la distance est une rampe ; et l'œil est très doué pour trouver le bord où un escalier prétend être une rampe.", "Chaque filtre jusqu'ici dans cette section a lissé un choix qui était autrefois un saut — de texel à texel, dans l'épisode 95.", 'Le niveau est le saut qui reste.', "Tenez-vous parfaitement immobile et la ligne peut se cacher dans le détail propre de la texture ; dès que la caméra respire — un lent travelling avant, une dérive panoramique — les bandes rampent, et un artefact qui rampe est un artefact que l'œil ne peut plus ignorer."],
    ['Le remède traite le niveau comme le bilinéaire traitait le texel : non comme un choix, mais comme un poids.', 'Le matériel calcule déjà un niveau continu pour chaque pixel — une position fractionnaire entre deux niveaux voisins ; appelons-le le niveau trois virgule six.', 'Le filtrage trilinéaire honore simplement la fraction.', 'Il exécute la consultation bilinéaire dans le niveau du dessous : niveau trois, quatre texels, pondérés par la distance.', 'Il exécute la consultation bilinéaire dans le niveau du dessus : niveau quatre, quatre texels de plus.', "Puis il mélange les deux résultats selon la fraction — trois virgule six se situe à soixante pour cent du chemin vers le niveau quatre, donc la couleur finale s'appuie sur les deux consultations dans cette proportion.", 'Huit texels par échantillon : deux consultations bilinéaires et un mélange.', "Parce que la fraction est honorée, une surface qui s'éloigne de la caméra s'adoucit désormais comme la distance elle-même adoucit les choses : continûment, sans adresse où le changement habite.", "C'est tout le mécanisme, et le nom est le compte de ses gentillesses — linéaire le long d'un axe, linéaire le long de l'autre, et maintenant linéaire à travers les niveaux.", 'Trois linéaires : trilinéaire.'],
    ["Vu du côté de l'échantillonneur, le trilinéaire est moins une invention que le coin éloigné d'un menu qui était là depuis le début.", "L'échantillonneur pose trois questions.", 'Le filtre de grossissement : le plus proche, ou linéaire ?', 'Le filtre de réduction : le plus proche, ou linéaire ?', 'Et une fois les mipmaps entrés, une troisième : quand un pixel tombe entre deux niveaux, sauter au niveau le plus proche, ou mélanger les deux plus proches ?', 'Le plus proche ou linéaire, trois fois — et les combinaisons épellent toute cette section.', "L'échantillonnage ponctuel avec un saut de niveau dur est un coin.", 'Bilinéaire dans un niveau, les niveaux sautant encore, est le milieu.', "Linéaire à l'intérieur, linéaire entre : c'est le trilinéaire, le coin lisse, et son nom complet dans OpenGL se lit comme la recette — linéaire mipmap linéaire.", 'Vulkan découpe le même menu en un filtre et un mode mipmap : mêmes choix, deux molettes.', 'Deux notes de bas de page accompagnent.', "Plus près que le niveau zéro, il n'y a rien au-dessus avec quoi mélanger, donc de près, le trilinéaire est tranquillement le bilinéaire.", "Et le coût est réel — huit texels là où le bilinéaire en lit quatre — c'est pourquoi les coins moins chers du menu ne sont jamais partis.", 'Pour une génération de jeux, le menu de qualité graphique était, en grande partie, ce menu : bilinéaire pour la vitesse, trilinéaire pour la qualité — le réglage que les joueurs ont appris à cocher.'],
    ["Et pourtant le sol n'en a pas fini avec nous.", "Chaque filtre de cette section suppose que l'empreinte du pixel sur la texture est à peu près un carré : un bloc de deux par deux texels, un niveau de mip carré, un mélange carré.", "Un sol en angle rasant n'offre aucun carré.", "La perspective écrase durement la texture le long de la direction du regard et à peine en travers, donc l'empreinte s'étire en une forme longue et fine — de nombreux texels de long, peu de texels de large.", 'Un filtre carré doit choisir son poison.', 'Prenez le niveau assez fin pour la direction large, et la direction longue scintille, affamée de moyenne.', 'Prenez le niveau assez grossier pour la direction longue, et la direction large se noie dans le flou.', "Sur une piste, le rapport entre les deux directions de l'empreinte n'est pas deux ou trois — il monte jusqu'à des dizaines, et pire vers l'horizon, au-delà de la capacité de compromis de tout carré.", 'Le trilinéaire, docilement isotrope — le même dans toutes les directions — choisit le compromis et paie les deux taxes à la fois : un peu de scintillement, échangé contre un peu de douceur, partout où la surface fuit la caméra.', "La sortie est de cesser d'exiger un carré : échantillonner l'empreinte que le pixel a réellement.", "C'est le dernier filtre de la section."]]

ES = [['El filtrado trilineal existe por una vergüenza específica: la banda.', 'Toma el suelo del episodio anterior: con mipmaps, bilineal dentro de cada nivel.', 'Cerca de la cámara es nítido.', 'Lejos es suave, correctamente.', 'Pero entre los dos, exactamente a la distancia donde el hardware entrega de un nivel mip al siguiente, la calidad cambia de golpe: una línea visible cruza la superficie donde la textura baja un peldaño, y cuando te mueves, la línea se mueve contigo, barriendo el mundo como una línea de marea.', 'Nada está mal en ninguna de las dos regiones.', 'El artefacto vive enteramente en la transición.', 'Los niveles mip son una escalera; la distancia es una rampa; y el ojo es muy bueno encontrando el borde donde una escalera finge ser una rampa.', 'Cada filtro hasta ahora en esta sección ha suavizado una elección que antes era un salto: de téxel a téxel, en el Episodio 95.', 'El nivel es el salto que queda.', 'Quédate perfectamente quieto y la línea puede esconderse dentro del propio detalle de la textura; en el momento en que la cámara respira —un lento avance, una deriva panorámica— las bandas reptan, y un artefacto que repta es uno que el ojo no puede dejar de ver.'],
    ['La solución trata el nivel como el bilineal trató el téxel: no como una elección, sino como un peso.', 'El hardware ya calcula un nivel continuo para cada píxel: una posición fraccionaria entre dos niveles vecinos; llámalo nivel tres punto seis.', 'El filtrado trilineal simplemente honra la fracción.', 'Ejecuta la consulta bilineal en el nivel inferior: nivel tres, cuatro téxeles, ponderados por distancia.', 'Ejecuta la consulta bilineal en el nivel superior: nivel cuatro, cuatro téxeles más.', 'Luego mezcla los dos resultados según la fracción: tres punto seis está al sesenta por ciento del camino hacia el nivel cuatro, así que el color final se apoya en las dos consultas en esa proporción.', 'Ocho téxeles por muestra: dos consultas bilineales y una mezcla.', 'Como la fracción se honra, una superficie que se aleja de la cámara ahora se suaviza como la distancia misma suaviza las cosas: continuamente, sin una dirección donde viva el cambio.', 'Ese es todo el mecanismo, y el nombre es la cuenta de sus amabilidades: lineal a lo largo de un eje, lineal a lo largo del otro, y ahora lineal a través de los niveles.', 'Tres lineales: trilineal.'],
    ['Visto desde el lado del muestreador, el trilineal es menos un invento que la esquina lejana de un menú que estuvo ahí todo el tiempo.', 'El muestreador hace tres preguntas.', 'El filtro de magnificación: ¿el más cercano, o lineal?', 'El filtro de minificación: ¿el más cercano, o lineal?', 'Y una vez que entran los mipmaps, una tercera: cuando un píxel cae entre niveles, ¿saltar al nivel más cercano, o mezclar los dos más cercanos?', 'El más cercano o lineal, tres veces, y las combinaciones deletrean toda esta sección.', 'El muestreo puntual con un salto de nivel duro es una esquina.', 'Bilineal dentro de un nivel, con los niveles aún saltando, es el medio.', 'Lineal por dentro, lineal entre: eso es el trilineal, la esquina suave, y su nombre completo en OpenGL se lee como la receta: lineal mipmap lineal.', 'Vulkan corta el mismo menú en un filtro y un modo mipmap: mismas elecciones, dos diales.', 'Dos notas al pie lo acompañan.', 'Más cerca que el nivel cero no hay nada arriba con qué mezclar, así que de cerca, el trilineal tranquilamente es bilineal.', 'Y el coste es real —ocho téxeles donde el bilineal lee cuatro— por lo que las esquinas más baratas del menú nunca desaparecieron.', 'Durante una generación de juegos, el menú de calidad gráfica fue, en gran parte, este menú: bilineal para velocidad, trilineal para calidad, el ajuste que los jugadores aprendieron a marcar.'],
    ['Y aun así el suelo no ha terminado con nosotros.', 'Cada filtro de esta sección supone que la huella del píxel sobre la textura es aproximadamente un cuadrado: un bloque de dos por dos téxeles, un nivel mip cuadrado, una mezcla cuadrada.', 'Un suelo en ángulo rasante no ofrece cuadrados.', 'La perspectiva aprieta la textura con fuerza a lo largo de la dirección de la vista y apenas a través de ella, así que la huella se estira en una forma larga y fina: muchos téxeles de largo, pocos de ancho.', 'Un filtro cuadrado debe elegir su veneno.', 'Toma el nivel suficientemente fino para la dirección ancha, y la dirección larga brilla, hambrienta de promedio.', 'Toma el nivel suficientemente grueso para la dirección larga, y la dirección ancha se ahoga en borrosidad.', 'En una pista, la proporción entre las dos direcciones de la huella no es dos o tres: llega a decenas, y peor hacia el horizonte, más allá de la capacidad de compromiso de cualquier cuadrado.', 'El trilineal, dócilmente isótropo —el mismo en todas direcciones— elige el compromiso y paga ambos impuestos a la vez: un poco de brillo, cambiado por un poco de suavidad, en todas partes donde la superficie huye de la cámara.', 'La salida es dejar de exigir un cuadrado: muestrear la huella que el píxel realmente tiene.', 'Ese es el último filtro de la sección.']]

IT = [['Il filtraggio trilineare esiste a causa di un imbarazzo specifico: la banda.', "Prendi il pavimento dell'ultimo episodio — con le mip, bilineare dentro ogni livello.", 'Vicino alla camera è nitido.', 'Lontano è morbido, correttamente.', "Ma tra i due, esattamente alla distanza in cui l'hardware passa da un livello mip al successivo, la qualità cambia tutta in una volta: una linea visibile attraversa la superficie dove la texture perde un gradino, e quando ti muovi, la linea si muove con te, spazzando il mondo come una linea di marea.", 'Nulla è sbagliato in nessuna delle due regioni.', "L'artefatto vive interamente nella transizione.", "I livelli mip sono una scala; la distanza è una rampa; e l'occhio è bravissimo a trovare il bordo dove una scala finge di essere una rampa.", "Ogni filtro finora in questa sezione ha ammorbidito una scelta che un tempo era un salto — da texel a texel, nell'Episodio 95.", 'Il livello è il salto che resta.', "Resta perfettamente fermo e la linea può nascondersi dentro il dettaglio proprio della texture; nel momento in cui la camera respira — un lento avvicinamento, una deriva panoramica — le bande strisciano, e un artefatto che striscia è uno che l'occhio non può più ignorare."],
    ['La correzione tratta il livello come il bilineare trattava il texel: non come una scelta, ma come un peso.', "L'hardware calcola già un livello continuo per ogni pixel — una posizione frazionaria tra due livelli vicini; chiamalo livello tre virgola sei.", 'Il filtraggio trilineare onora semplicemente la frazione.', 'Esegue la consultazione bilineare nel livello sotto: livello tre, quattro texel, pesati per distanza.', 'Esegue la consultazione bilineare nel livello sopra: livello quattro, altri quattro texel.', 'Poi miscela i due risultati secondo la frazione — tre virgola sei si trova al sessanta per cento del percorso verso il livello quattro, quindi il colore finale si appoggia sulle due consultazioni in quella proporzione.', 'Otto texel per campione: due consultazioni bilineari e una miscela.', 'Poiché la frazione è onorata, una superficie che si allontana dalla camera ora si ammorbidisce come la distanza stessa ammorbidisce le cose: con continuità, senza un indirizzo dove il cambiamento abiti.', "È tutto il meccanismo, e il nome è il conto delle sue gentilezze — lineare lungo un asse, lineare lungo l'altro, e ora lineare attraverso i livelli.", 'Tre lineari: trilineare.'],
    ["Visto dal lato del campionatore, il trilineare è meno un'invenzione che l'angolo lontano di un menu che c'era da sempre.", 'Il campionatore fa tre domande.', 'Il filtro di ingrandimento: il più vicino, o lineare?', 'Il filtro di riduzione: il più vicino, o lineare?', 'E una volta entrate le mip, una terza: quando un pixel cade tra due livelli, saltare al livello più vicino, o miscelare i due più vicini?', "Il più vicino o lineare, tre volte — e le combinazioni compongono l'intera sezione.", 'Il campionamento puntuale con un salto di livello duro è un angolo.', 'Bilineare dentro un livello, con i livelli che saltano ancora, è il centro.', "Lineare dentro, lineare tra: questo è il trilineare, l'angolo liscio, e il suo nome completo in OpenGL si legge come la ricetta — lineare mipmap lineare.", 'Vulkan taglia lo stesso menu in un filtro e una modalità mipmap: stesse scelte, due manopole.', 'Due note a piè di pagina lo accompagnano.', "Più vicino del livello zero non c'è nulla sopra con cui miscelare, quindi da vicino il trilineare è tranquillamente bilineare.", 'E il costo è reale — otto texel dove il bilineare ne legge quattro — ed è per questo che gli angoli più economici del menu non sono mai spariti.', "Per una generazione di giochi, il menu della qualità grafica è stato, in gran parte, questo menu: bilineare per la velocità, trilineare per la qualità — l'impostazione che i giocatori hanno imparato a spuntare."],
    ['Eppure il pavimento non ha finito con noi.', "Ogni filtro di questa sezione suppone che l'impronta del pixel sulla texture sia all'incirca un quadrato: un blocco due per due di texel, un livello mip quadrato, una miscela quadrata.", 'Un pavimento in angolo radente non offre quadrati.', "La prospettiva schiaccia forte la texture lungo la direzione della vista e appena attraverso, così l'impronta si allunga in una forma lunga e sottile — molti texel di lunghezza, pochi di larghezza.", 'Un filtro quadrato deve scegliere il suo veleno.', 'Prendi il livello abbastanza fine per la direzione larga, e la direzione lunga scintilla, affamata di media.', 'Prendi il livello abbastanza grossolano per la direzione lunga, e la direzione larga annega nella sfocatura.', "Su una pista, il rapporto tra le due direzioni dell'impronta non è due o tre — arriva a decine, e peggio verso l'orizzonte, oltre la capacità di compromesso di qualsiasi quadrato.", "Il trilineare, docilmente isotropo — lo stesso in tutte le direzioni — sceglie il compromesso e paga entrambe le tasse insieme: un po' di scintillio, scambiato con un po' di morbidezza, ovunque la superficie fugga dalla camera.", "La via d'uscita è smettere di esigere un quadrato: campionare l'impronta che il pixel ha davvero.", "È l'ultimo filtro della sezione."]]

PT_BR = [['A filtragem trilinear existe por causa de um constrangimento específico: a faixa.', 'Pegue o piso do episódio passado — com mipmaps, bilinear dentro de cada nível.', 'Perto da câmera, ele é nítido.', 'Longe, ele é suave, corretamente.', 'Mas entre os dois, exatamente na distância em que o hardware passa de um nível de mip para o próximo, a qualidade muda de uma vez: uma linha visível cruza a superfície onde a textura cai um degrau, e, quando você se move, a linha se move com você, varrendo o mundo como uma linha de maré.', 'Nada está errado em nenhuma das duas regiões.', 'O artefato vive inteiramente na transição.', 'Os níveis de mip são uma escada; a distância é uma rampa; e o olho é muito bom em encontrar a borda onde uma escada finge ser uma rampa.', 'Cada filtro até aqui nesta seção suavizou uma escolha que antes era um salto — de texel em texel, no Episódio 95.', 'O nível é o salto que resta.', 'Fique perfeitamente parado e a linha pode se esconder dentro do próprio detalhe da textura; no momento em que a câmera respira — um avanço lento, uma deriva panorâmica — as faixas rastejam, e um artefato que rasteja é um que o olho não consegue desver.'],
    ['A correção trata o nível como o bilinear tratava o texel: não como uma escolha, mas como um peso.', 'O hardware já calcula um nível contínuo para cada pixel — uma posição fracionária entre dois níveis vizinhos; chame-o de nível três ponto seis.', 'A filtragem trilinear simplesmente honra a fração.', 'Ela executa a consulta bilinear no nível abaixo: nível três, quatro texels, ponderados pela distância.', 'Ela executa a consulta bilinear no nível acima: nível quatro, mais quatro texels.', 'Depois mistura os dois resultados pela fração — três ponto seis está a sessenta por cento do caminho até o nível quatro, então a cor final se apoia nas duas consultas nessa proporção.', 'Oito texels por amostra: duas consultas bilineares e uma mistura.', 'Como a fração é honrada, uma superfície que se afasta da câmera agora suaviza do jeito que a própria distância suaviza as coisas: continuamente, sem um endereço onde a mudança mora.', 'Esse é todo o mecanismo, e o nome é a conta das suas gentilezas — linear ao longo de um eixo, linear ao longo do outro, e agora linear entre os níveis.', 'Três lineares: trilinear.'],
    ['Visto do lado do amostrador, o trilinear é menos uma invenção do que o canto distante de um menu que sempre esteve lá.', 'O amostrador faz três perguntas.', 'O filtro de ampliação: o mais próximo, ou linear?', 'O filtro de redução: o mais próximo, ou linear?', 'E, quando os mipmaps entram, uma terceira: quando um pixel cai entre níveis, saltar para o nível mais próximo, ou misturar os dois mais próximos?', 'O mais próximo ou linear, três vezes — e as combinações soletam esta seção inteira.', 'A amostragem pontual com um salto de nível duro é um canto.', 'Bilinear dentro de um nível, com os níveis ainda saltando, é o meio.', 'Linear por dentro, linear entre: isso é o trilinear, o canto liso, e o seu nome completo no OpenGL se lê como a receita — linear mipmap linear.', 'O Vulkan corta o mesmo menu em um filtro e um modo de mipmap: mesmas escolhas, dois botões.', 'Duas notas de rodapé acompanham.', 'Mais perto do que o nível zero não há nada acima com o que misturar, então, de perto, o trilinear é tranquilamente o bilinear.', 'E o custo é real — oito texels onde o bilinear lê quatro — e é por isso que os cantos mais baratos do menu nunca desapareceram.', 'Por uma geração de jogos, o menu de qualidade gráfica foi, em grande parte, este menu: bilinear para velocidade, trilinear para qualidade — a configuração que os jogadores aprenderam a marcar.'],
    ['E ainda assim o piso não terminou conosco.', 'Cada filtro nesta seção supõe que a pegada do pixel na textura é mais ou menos um quadrado: um bloco de dois por dois texels, um nível de mip quadrado, uma mistura quadrada.', 'Um piso em ângulo rasante não oferece quadrados.', 'A perspectiva aperta a textura com força ao longo da direção da vista e quase nada na transversal, então a pegada se estica numa forma longa e fina — muitos texels de comprimento, poucos de largura.', 'Um filtro quadrado precisa escolher o seu veneno.', 'Pegue o nível fino o bastante para a direção larga, e a direção longa cintila, faminta de média.', 'Pegue o nível grosseiro o bastante para a direção longa, e a direção larga se afoga em borrão.', 'Numa pista, a razão entre as duas direções da pegada não é dois ou três — ela chega às dezenas, e pior em direção ao horizonte, além da capacidade de compromisso de qualquer quadrado.', 'O trilinear, docilmente isotrópico — o mesmo em todas as direções — escolhe o compromisso e paga os dois impostos de uma vez: um pouco de cintilação, trocado por um pouco de suavidade, em toda parte onde a superfície foge da câmera.', 'A saída é parar de exigir um quadrado: amostrar a pegada que o pixel realmente tem.', 'Esse é o último filtro da seção.']]

PT_PT = [['A filtragem trilinear existe por causa de um constrangimento específico: a faixa.', 'Pegue no pavimento do episódio passado — com mipmaps, bilinear dentro de cada nível.', 'Perto da câmara, ele é nítido.', 'Longe, ele é suave, corretamente.', 'Mas entre os dois, exatamente à distância em que o hardware passa de um nível de mip para o seguinte, a qualidade muda de uma vez: uma linha visível cruza a superfície onde a textura cai um degrau, e, quando se move, a linha move-se consigo, varrendo o mundo como uma linha de maré.', 'Nada está errado em nenhuma das duas regiões.', 'O artefacto vive inteiramente na transição.', 'Os níveis de mip são uma escada; a distância é uma rampa; e o olho é muito bom a encontrar a aresta onde uma escada finge ser uma rampa.', 'Cada filtro até aqui nesta secção suavizou uma escolha que antes era um salto — de texel em texel, no Episódio 95.', 'O nível é o salto que resta.', 'Fique perfeitamente parado e a linha pode esconder-se dentro do próprio detalhe da textura; no momento em que a câmara respira — um avanço lento, uma deriva panorâmica — as faixas rastejam, e um artefacto que rasteja é um que o olho não consegue deixar de ver.'],
    ['A correção trata o nível como o bilinear tratava o texel: não como uma escolha, mas como um peso.', 'O hardware já calcula um nível contínuo para cada píxel — uma posição fracionária entre dois níveis vizinhos; chame-lhe nível três ponto seis.', 'A filtragem trilinear simplesmente honra a fração.', 'Executa a consulta bilinear no nível abaixo: nível três, quatro texels, ponderados pela distância.', 'Executa a consulta bilinear no nível acima: nível quatro, mais quatro texels.', 'Depois mistura os dois resultados pela fração — três ponto seis está a sessenta por cento do caminho até ao nível quatro, pelo que a cor final se apoia nas duas consultas nessa proporção.', 'Oito texels por amostra: duas consultas bilineares e uma mistura.', 'Como a fração é honrada, uma superfície que se afasta da câmara agora suaviza da forma como a própria distância suaviza as coisas: continuamente, sem um endereço onde a mudança mora.', 'Esse é todo o mecanismo, e o nome é a conta das suas gentilezas — linear ao longo de um eixo, linear ao longo do outro, e agora linear entre os níveis.', 'Três lineares: trilinear.'],
    ['Visto do lado do amostrador, o trilinear é menos uma invenção do que o canto distante de um menu que sempre lá esteve.', 'O amostrador faz três perguntas.', 'O filtro de ampliação: o mais próximo, ou linear?', 'O filtro de redução: o mais próximo, ou linear?', 'E, quando os mipmaps entram, uma terceira: quando um píxel cai entre níveis, saltar para o nível mais próximo, ou misturar os dois mais próximos?', 'O mais próximo ou linear, três vezes — e as combinações soletram esta secção inteira.', 'A amostragem pontual com um salto de nível duro é um canto.', 'Bilinear dentro de um nível, com os níveis ainda a saltar, é o meio.', 'Linear por dentro, linear entre: isso é o trilinear, o canto liso, e o seu nome completo no OpenGL lê-se como a receita — linear mipmap linear.', 'O Vulkan corta o mesmo menu num filtro e num modo de mipmap: mesmas escolhas, dois botões.', 'Duas notas de rodapé acompanham.', 'Mais perto do que o nível zero não há nada acima com que misturar, pelo que, de perto, o trilinear é tranquilamente o bilinear.', 'E o custo é real — oito texels onde o bilinear lê quatro — e é por isso que os cantos mais baratos do menu nunca desapareceram.', 'Durante uma geração de jogos, o menu de qualidade gráfica foi, em grande parte, este menu: bilinear para velocidade, trilinear para qualidade — a definição que os jogadores aprenderam a assinalar.'],
    ['E ainda assim o pavimento não terminou connosco.', 'Cada filtro nesta secção supõe que a pegada do píxel na textura é mais ou menos um quadrado: um bloco de dois por dois texels, um nível de mip quadrado, uma mistura quadrada.', 'Um pavimento em ângulo rasante não oferece quadrados.', 'A perspetiva aperta a textura com força ao longo da direção da vista e quase nada na transversal, pelo que a pegada se estica numa forma longa e fina — muitos texels de comprimento, poucos de largura.', 'Um filtro quadrado tem de escolher o seu veneno.', 'Pegue no nível fino o bastante para a direção larga, e a direção longa cintila, faminta de média.', 'Pegue no nível grosseiro o bastante para a direção longa, e a direção larga afoga-se em desfocagem.', 'Numa pista, a razão entre as duas direções da pegada não é dois ou três — chega às dezenas, e pior em direção ao horizonte, para lá da capacidade de compromisso de qualquer quadrado.', 'O trilinear, docilmente isotrópico — o mesmo em todas as direções — escolhe o compromisso e paga os dois impostos de uma vez: um pouco de cintilação, trocado por um pouco de suavidade, em toda a parte onde a superfície foge da câmara.', 'A saída é deixar de exigir um quadrado: amostrar a pegada que o píxel realmente tem.', 'Esse é o último filtro da secção.']]

ZH = [['三线性过滤的存在源于一个具体的尴尬：条带。', '拿上一集的地板来说——带 mip 的，每层内双线性。', '靠近相机时，它是锐利的。', '远处，它是柔和的，没错。', '但在两者之间，恰恰在硬件从一个 mip 层级交接到下一个层级的距离处，质量一下子改变：一条可见的线穿过表面，纹理在那里掉了一档，而当你移动时，这条线随你移动，像潮线一样扫过世界。', '两个区域本身都没有错。', '伪影完全活在过渡之中。', 'Mip 层级是楼梯；距离是斜坡；而眼睛非常善于找到楼梯假装成斜坡的那条边。', '本节迄今的每个过滤器都平滑了一个曾经是跳跃的选择——纹素到纹素，在第 95 集里。', '层级是剩下的那个跳跃。', '完全静止时，这条线可以藏在纹理自身的细节里；相机一呼吸——缓慢的推近、漂移的平移——条带就爬行，而爬行的伪影是眼睛无法视而不见的。'],
    ['修正的方法像双线性对待纹素那样对待层级：不是作为选择，而是作为权重。', '硬件已经为每个像素计算出一个连续层级——两个相邻层级之间的一个分数位置；称之为 3.6 层。', '三线性过滤只是兑现这个分数。', '它在下面的层级运行双线性查找：第三层，四个纹素，按距离加权。', '它在上面的层级运行双线性查找：第四层，再四个纹素。', '然后按分数混合两个结果——3.6 位于通往第四层路程的百分之六十处，所以最终颜色按那个比例倚重两次查找。', '每个样本八个纹素：两次双线性查找和一次混合。', '因为分数被兑现，一块远离相机的表面现在像距离本身柔化事物那样柔化：连续地，没有一个变化栖居的地址。', '这就是全部机制，而名字是它善意的计数——沿一个轴线性，沿另一个轴线性，现在跨层级线性。', '三个线性：三线性。'],
    ['从采样器一侧看，三线性与其说是一项发明，不如说是一个一直都在的菜单的远角。', '采样器问三个问题。', '放大过滤器：最近的，还是线性的？', '缩小过滤器：最近的，还是线性的？', '而一旦 mip 登场，还有第三个：当一个像素落在层级之间时，跳到最近的层级，还是混合最近的两个？', '最近的或线性的，问三次——而这些组合拼出了整个这一节。', '带硬层级跳跃的点采样是一个角。', '层内双线性、层级仍在跳跃，是中间。', '内里线性、之间线性：那就是三线性，那个平滑的角，它在 OpenGL 中的全名读起来像配方——线性 mip 线性。', 'Vulkan 把同一菜单切成一个过滤器和一个 mipmap 模式：同样的选择，两个旋钮。', '还有两个脚注随行。', '比第零层更近时，上面没有可混合的东西，所以近处，三线性悄悄地就是双线性。', '而代价是真实的——双线性读四个纹素的地方它读八个——这就是为什么菜单上更便宜的角落从未消失。', '对一代游戏来说，图形质量菜单在很大程度上就是这个菜单：双线性图速度，三线性图质量——玩家学会勾选的那个设置。'],
    ['然而地板还没跟我们完。', '本节的每个过滤器都假设像素在纹理上的足迹大致是一个正方形：一个二乘二的纹素块、一个方形 mip 层级、一次方形混合。', '以掠射角看的地板不提供正方形。', '透视沿视线方向狠狠挤压纹理，横向却几乎不挤，于是足迹拉伸成一个又长又薄的形状——长有许多纹素，宽只有几个纹素。', '方形过滤器必须选择它的毒药。', '取对宽方向足够细的层级，长方向就闪烁，缺乏平均。', '取对长方向足够粗的层级，宽方向就淹没在模糊里。', '在跑道上，足迹两个方向之间的比例不是二或三——它达到几十，越向地平线越糟，超出任何正方形的妥协能力。', '三线性，驯顺地各向同性——在所有方向上相同——选择了妥协，同时付两份税：一点闪烁，换一点柔和，在表面逃离相机的每一处。', '出路是停止要求正方形：采样像素实际拥有的足迹。', '那是本节的最后一个过滤器。']]

PA = [['ਟ੍ਰਾਈਲੀਨੀਅਰ ਫਿਲਟਰਿੰਗ ਇੱਕ ਖਾਸ ਸ਼ਰਮਿੰਦਗੀ ਕਰਕੇ ਮੌਜੂਦ ਹੈ: ਪੱਟੀ।', 'ਪਿਛਲੇ ਐਪੀਸੋਡ ਦੀ ਫਰਸ਼ ਲਓ — ਮਿਪਮੈਪ ਕੀਤੀ, ਹਰ ਪੱਧਰ ਦੇ ਅੰਦਰ ਬਾਈਲੀਨੀਅਰ।', 'ਕੈਮਰੇ ਦੇ ਨੇੜੇ ਇਹ ਤਿੱਖੀ ਹੈ।', "ਦੂਰ ਇਹ ਨਰਮ ਹੈ, ਸਹੀ ਤੌਰ 'ਤੇ।", "ਪਰ ਦੋਵਾਂ ਦੇ ਵਿਚਕਾਰ, ਬਿਲਕੁਲ ਉਸ ਦੂਰੀ 'ਤੇ ਜਿੱਥੇ ਹਾਰਡਵੇਅਰ ਇੱਕ ਮਿਪ ਪੱਧਰ ਤੋਂ ਅਗਲੇ ਨੂੰ ਸੌਂਪਦਾ ਹੈ, ਗੁਣਵੱਤਾ ਇੱਕੋ ਵਾਰ ਬਦਲ ਜਾਂਦੀ ਹੈ: ਇੱਕ ਦਿਖਾਈ ਦੇਣ ਵਾਲੀ ਲਕੀਰ ਸਤ੍ਹਾ ਨੂੰ ਪਾਰ ਕਰਦੀ ਹੈ ਜਿੱਥੇ ਟੈਕਸਚਰ ਇੱਕ ਦਰਜਾ ਡਿੱਗਦਾ ਹੈ, ਅਤੇ ਜਦੋਂ ਤੁਸੀਂ ਹਿੱਲਦੇ ਹੋ, ਲਕੀਰ ਤੁਹਾਡੇ ਨਾਲ ਹਿੱਲਦੀ ਹੈ, ਦੁਨੀਆ ਵਿੱਚੋਂ ਲੰਘਦੀ ਹੋਈ ਜਿਵੇਂ ਲਹਿਰ ਦੀ ਲਕੀਰ।", 'ਕਿਸੇ ਵੀ ਖੇਤਰ ਵਿੱਚ ਕੁਝ ਗਲਤ ਨਹੀਂ ਹੈ।', 'ਕਲਾਕ੍ਰਿਤੀ ਪੂਰੀ ਤਰ੍ਹਾਂ ਤਬਦੀਲੀ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ।', 'ਮਿਪ ਪੱਧਰ ਇੱਕ ਪੌੜੀ ਹਨ; ਦੂਰੀ ਇੱਕ ਢਲਾਨ ਹੈ; ਅਤੇ ਅੱਖ ਉਸ ਕਿਨਾਰੇ ਨੂੰ ਲੱਭਣ ਵਿੱਚ ਬਹੁਤ ਚੰਗੀ ਹੈ ਜਿੱਥੇ ਪੌੜੀ ਢਲਾਨ ਹੋਣ ਦਾ ਦਿਖਾਵਾ ਕਰਦੀ ਹੈ।', 'ਇਸ ਸੈਕਸ਼ਨ ਵਿੱਚ ਹੁਣ ਤੱਕ ਦੇ ਹਰ ਫਿਲਟਰ ਨੇ ਇੱਕ ਚੋਣ ਨੂੰ ਨਰਮ ਕੀਤਾ ਹੈ ਜੋ ਕਦੇ ਛਾਲ ਸੀ — ਟੈਕਸਲ ਤੋਂ ਟੈਕਸਲ, ਐਪੀਸੋਡ 95 ਵਿੱਚ।', 'ਪੱਧਰ ਉਹ ਛਾਲ ਹੈ ਜੋ ਰਹਿ ਗਈ ਹੈ।', 'ਬਿਲਕੁਲ ਸਥਿਰ ਖੜ੍ਹੋ ਅਤੇ ਲਕੀਰ ਟੈਕਸਚਰ ਦੇ ਆਪਣੇ ਵੇਰਵੇ ਅੰਦਰ ਲੁਕ ਸਕਦੀ ਹੈ; ਜਿਸ ਪਲ ਕੈਮਰਾ ਸਾਹ ਲੈਂਦਾ ਹੈ — ਇੱਕ ਹੌਲੀ ਧੱਕਾ-ਅੰਦਰ, ਇੱਕ ਵਹਿੰਦਾ ਪੈਨ — ਪੱਟੀਆਂ ਰੇਂਗਦੀਆਂ ਹਨ, ਅਤੇ ਰੇਂਗਣ ਵਾਲੀ ਕਲਾਕ੍ਰਿਤੀ ਉਹ ਹੈ ਜਿਸਨੂੰ ਅੱਖ ਅਣਦੇਖਾ ਨਹੀਂ ਕਰ ਸਕਦੀ।'],
    ['ਇਲਾਜ ਪੱਧਰ ਨਾਲ ਉਸੇ ਤਰ੍ਹਾਂ ਵਰਤਾਓ ਕਰਦਾ ਹੈ ਜਿਵੇਂ ਬਾਈਲੀਨੀਅਰ ਨੇ ਟੈਕਸਲ ਨਾਲ ਕੀਤਾ: ਇੱਕ ਚੋਣ ਵਜੋਂ ਨਹੀਂ, ਸਗੋਂ ਇੱਕ ਭਾਰ ਵਜੋਂ।', 'ਹਾਰਡਵੇਅਰ ਪਹਿਲਾਂ ਹੀ ਹਰ ਪਿਕਸਲ ਲਈ ਇੱਕ ਲਗਾਤਾਰ ਪੱਧਰ ਗਿਣਦਾ ਹੈ — ਦੋ ਗੁਆਂਢੀ ਪੱਧਰਾਂ ਵਿਚਕਾਰ ਇੱਕ ਅੰਸ਼ਕ ਸਥਿਤੀ; ਇਸਨੂੰ ਪੱਧਰ ਤਿੰਨ ਦਸ਼ਮਲਵ ਛੇ ਕਹੋ।', 'ਟ੍ਰਾਈਲੀਨੀਅਰ ਫਿਲਟਰਿੰਗ ਬਸ ਉਸ ਅੰਸ਼ ਦਾ ਸਤਕਾਰ ਕਰਦੀ ਹੈ।', 'ਇਹ ਹੇਠਲੇ ਪੱਧਰ ਵਿੱਚ ਬਾਈਲੀਨੀਅਰ ਲੁੱਕਅੱਪ ਚਲਾਉਂਦੀ ਹੈ: ਪੱਧਰ ਤਿੰਨ, ਚਾਰ ਟੈਕਸਲ, ਦੂਰੀ ਅਨੁਸਾਰ ਭਾਰਿਤ।', 'ਇਹ ਉੱਪਰਲੇ ਪੱਧਰ ਵਿੱਚ ਬਾਈਲੀਨੀਅਰ ਲੁੱਕਅੱਪ ਚਲਾਉਂਦੀ ਹੈ: ਪੱਧਰ ਚਾਰ, ਚਾਰ ਹੋਰ ਟੈਕਸਲ।', "ਫਿਰ ਇਹ ਦੋਵਾਂ ਨਤੀਜਿਆਂ ਨੂੰ ਅੰਸ਼ ਅਨੁਸਾਰ ਮਿਲਾਉਂਦੀ ਹੈ — ਤਿੰਨ ਦਸ਼ਮਲਵ ਛੇ ਪੱਧਰ ਚਾਰ ਵੱਲ ਦੇ ਰਸਤੇ ਦੇ ਸੱਠ ਫੀਸਦੀ 'ਤੇ ਬੈਠਦਾ ਹੈ, ਇਸ ਲਈ ਅੰਤਿਮ ਰੰਗ ਉਸ ਅਨੁਪਾਤ ਵਿੱਚ ਦੋਵਾਂ ਲੁੱਕਅੱਪਾਂ 'ਤੇ ਟਿਕਦਾ ਹੈ।", 'ਪ੍ਰਤੀ ਨਮੂਨਾ ਅੱਠ ਟੈਕਸਲ: ਦੋ ਬਾਈਲੀਨੀਅਰ ਲੁੱਕਅੱਪ ਅਤੇ ਇੱਕ ਮਿਸ਼ਰਣ।', 'ਕਿਉਂਕਿ ਅੰਸ਼ ਦਾ ਸਤਕਾਰ ਹੁੰਦਾ ਹੈ, ਕੈਮਰੇ ਤੋਂ ਦੂਰ ਜਾਂਦੀ ਸਤ੍ਹਾ ਹੁਣ ਉਸੇ ਤਰ੍ਹਾਂ ਨਰਮ ਹੁੰਦੀ ਹੈ ਜਿਵੇਂ ਦੂਰੀ ਆਪ ਚੀਜ਼ਾਂ ਨੂੰ ਨਰਮ ਕਰਦੀ ਹੈ: ਲਗਾਤਾਰ, ਬਿਨਾਂ ਕਿਸੇ ਪਤੇ ਦੇ ਜਿੱਥੇ ਬਦਲਾਅ ਰਹਿੰਦਾ ਹੈ।', 'ਇਹ ਸਾਰਾ ਤੰਤਰ ਹੈ, ਅਤੇ ਨਾਂ ਇਸਦੀਆਂ ਦਿਆਲਤਾਵਾਂ ਦੀ ਗਿਣਤੀ ਹੈ — ਇੱਕ ਧੁਰੇ ਦੇ ਨਾਲ ਲੀਨੀਅਰ, ਦੂਜੇ ਧੁਰੇ ਦੇ ਨਾਲ ਲੀਨੀਅਰ, ਅਤੇ ਹੁਣ ਪੱਧਰਾਂ ਦੇ ਪਾਰ ਲੀਨੀਅਰ।', 'ਤਿੰਨ ਲੀਨੀਅਰ: ਟ੍ਰਾਈਲੀਨੀਅਰ।'],
    ['ਸੈਂਪਲਰ ਦੇ ਪਾਸੇ ਤੋਂ ਵੇਖਿਆ ਜਾਵੇ, ਤਾਂ ਟ੍ਰਾਈਲੀਨੀਅਰ ਕਿਸੇ ਖੋਜ ਨਾਲੋਂ ਘੱਟ ਹੈ ਅਤੇ ਉਸ ਮੇਨੂ ਦਾ ਦੂਰ ਵਾਲਾ ਕੋਨਾ ਹੈ ਜੋ ਹਮੇਸ਼ਾ ਉੱਥੇ ਸੀ।', 'ਸੈਂਪਲਰ ਤਿੰਨ ਸਵਾਲ ਪੁੱਛਦਾ ਹੈ।', 'ਵੱਡਾਕਰਨ ਫਿਲਟਰ: ਸਭ ਤੋਂ ਨੇੜਲਾ, ਜਾਂ ਲੀਨੀਅਰ?', 'ਸੁੰਗਾੜਨ ਫਿਲਟਰ: ਸਭ ਤੋਂ ਨੇੜਲਾ, ਜਾਂ ਲੀਨੀਅਰ?', "ਅਤੇ ਇੱਕ ਵਾਰ ਮਿਪਮੈਪ ਆ ਜਾਣ, ਇੱਕ ਤੀਜਾ: ਜਦੋਂ ਕੋਈ ਪਿਕਸਲ ਪੱਧਰਾਂ ਵਿਚਕਾਰ ਡਿੱਗਦਾ ਹੈ, ਸਭ ਤੋਂ ਨੇੜਲੇ ਪੱਧਰ 'ਤੇ ਛਾਲ ਮਾਰਨੀ ਹੈ, ਜਾਂ ਦੋ ਸਭ ਤੋਂ ਨੇੜਲਿਆਂ ਨੂੰ ਮਿਲਾਉਣਾ ਹੈ?", 'ਸਭ ਤੋਂ ਨੇੜਲਾ ਜਾਂ ਲੀਨੀਅਰ, ਤਿੰਨ ਵਾਰ — ਅਤੇ ਸੰਯੋਗ ਇਸ ਪੂਰੇ ਸੈਕਸ਼ਨ ਨੂੰ ਸਪੈਲ ਕਰਦੇ ਹਨ।', 'ਸਖ਼ਤ ਪੱਧਰ ਛਾਲ ਵਾਲੀ ਪੁਆਇੰਟ ਸੈਂਪਲਿੰਗ ਇੱਕ ਕੋਨਾ ਹੈ।', 'ਇੱਕ ਪੱਧਰ ਦੇ ਅੰਦਰ ਬਾਈਲੀਨੀਅਰ, ਪੱਧਰ ਅਜੇ ਵੀ ਛਾਲਾਂ ਮਾਰਦੇ ਹੋਏ, ਵਿਚਕਾਰ ਹੈ।', 'ਅੰਦਰ ਲੀਨੀਅਰ, ਵਿਚਕਾਰ ਲੀਨੀਅਰ: ਇਹ ਟ੍ਰਾਈਲੀਨੀਅਰ ਹੈ, ਮੁਲਾਇਮ ਕੋਨਾ, ਅਤੇ OpenGL ਵਿੱਚ ਇਸਦਾ ਪੂਰਾ ਨਾਂ ਵਿਧੀ ਵਾਂਗ ਪੜ੍ਹਿਆ ਜਾਂਦਾ ਹੈ — ਲੀਨੀਅਰ ਮਿਪਮੈਪ ਲੀਨੀਅਰ।', 'Vulkan ਉਸੇ ਮੇਨੂ ਨੂੰ ਇੱਕ ਫਿਲਟਰ ਅਤੇ ਇੱਕ ਮਿਪਮੈਪ ਮੋਡ ਵਿੱਚ ਕੱਟਦਾ ਹੈ: ਉਹੀ ਚੋਣਾਂ, ਦੋ ਡਾਇਲ।', 'ਦੋ ਫੁੱਟਨੋਟ ਨਾਲ ਚਲਦੇ ਹਨ।', 'ਪੱਧਰ ਜ਼ੀਰੋ ਤੋਂ ਨੇੜੇ ਉੱਪਰ ਮਿਲਾਉਣ ਲਈ ਕੁਝ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਨੇੜੇ ਤੋਂ, ਟ੍ਰਾਈਲੀਨੀਅਰ ਚੁੱਪਚਾਪ ਬਾਈਲੀਨੀਅਰ ਹੈ।', 'ਅਤੇ ਲਾਗਤ ਅਸਲੀ ਹੈ — ਅੱਠ ਟੈਕਸਲ ਜਿੱਥੇ ਬਾਈਲੀਨੀਅਰ ਚਾਰ ਪੜ੍ਹਦਾ ਹੈ — ਇਸੇ ਲਈ ਮੇਨੂ ਦੇ ਸਸਤੇ ਕੋਨੇ ਕਦੇ ਗਏ ਨਹੀਂ।', "ਖੇਡਾਂ ਦੀ ਇੱਕ ਪੀੜ੍ਹੀ ਲਈ, ਗ੍ਰਾਫਿਕਸ ਗੁਣਵੱਤਾ ਮੇਨੂ, ਵੱਡੇ ਪੱਧਰ 'ਤੇ, ਇਹੀ ਮੇਨੂ ਸੀ: ਗਤੀ ਲਈ ਬਾਈਲੀਨੀਅਰ, ਗੁਣਵੱਤਾ ਲਈ ਟ੍ਰਾਈਲੀਨੀਅਰ — ਉਹ ਸੈਟਿੰਗ ਜੋ ਖਿਡਾਰੀਆਂ ਨੇ ਟਿੱਕ ਕਰਨੀ ਸਿੱਖੀ।"],
    ['ਅਤੇ ਫਿਰ ਵੀ ਫਰਸ਼ ਸਾਡੇ ਨਾਲ ਖ਼ਤਮ ਨਹੀਂ ਹੋਈ।', "ਇਸ ਸੈਕਸ਼ਨ ਦਾ ਹਰ ਫਿਲਟਰ ਮੰਨਦਾ ਹੈ ਕਿ ਟੈਕਸਚਰ 'ਤੇ ਪਿਕਸਲ ਦਾ ਪੈਰਾਂ ਦਾ ਨਿਸ਼ਾਨ ਲਗਭਗ ਇੱਕ ਵਰਗ ਹੈ: ਟੈਕਸਲਾਂ ਦਾ ਦੋ-ਗੁਣਾ-ਦੋ ਬਲਾਕ, ਇੱਕ ਵਰਗ ਮਿਪ ਪੱਧਰ, ਇੱਕ ਵਰਗ ਮਿਸ਼ਰਣ।", "ਚਰਾਗਾਹ ਕੋਣ 'ਤੇ ਫਰਸ਼ ਕੋਈ ਵਰਗ ਪੇਸ਼ ਨਹੀਂ ਕਰਦੀ।", 'ਪਰਸਪੈਕਟਿਵ ਟੈਕਸਚਰ ਨੂੰ ਦ੍ਰਿਸ਼ ਦੀ ਦਿਸ਼ਾ ਦੇ ਨਾਲ ਸਖ਼ਤੀ ਨਾਲ ਨਿਚੋੜਦਾ ਹੈ ਅਤੇ ਇਸ ਦੇ ਪਾਰ ਮਸਾਂ ਹੀ, ਇਸ ਲਈ ਪੈਰਾਂ ਦਾ ਨਿਸ਼ਾਨ ਇੱਕ ਲੰਮੀ, ਪਤਲੀ ਸ਼ਕਲ ਵਿੱਚ ਖਿੱਚਿਆ ਜਾਂਦਾ ਹੈ — ਕਈ ਟੈਕਸਲ ਲੰਮਾ, ਥੋੜ੍ਹੇ ਟੈਕਸਲ ਚੌੜਾ।', 'ਇੱਕ ਵਰਗ ਫਿਲਟਰ ਨੂੰ ਆਪਣਾ ਜ਼ਹਿਰ ਚੁਣਨਾ ਪੈਂਦਾ ਹੈ।', 'ਚੌੜੀ ਦਿਸ਼ਾ ਲਈ ਕਾਫ਼ੀ ਬਾਰੀਕ ਪੱਧਰ ਲਓ, ਅਤੇ ਲੰਮੀ ਦਿਸ਼ਾ ਝਿਲਮਿਲਾਉਂਦੀ ਹੈ, ਔਸਤ ਤੋਂ ਭੁੱਖੀ।', 'ਲੰਮੀ ਦਿਸ਼ਾ ਲਈ ਕਾਫ਼ੀ ਮੋਟਾ ਪੱਧਰ ਲਓ, ਅਤੇ ਚੌੜੀ ਦਿਸ਼ਾ ਧੁੰਦ ਵਿੱਚ ਡੁੱਬ ਜਾਂਦੀ ਹੈ।', "ਰਨਵੇ 'ਤੇ ਪੈਰਾਂ ਦੇ ਨਿਸ਼ਾਨ ਦੀਆਂ ਦੋ ਦਿਸ਼ਾਵਾਂ ਵਿਚਕਾਰ ਅਨੁਪਾਤ ਦੋ ਜਾਂ ਤਿੰਨ ਨਹੀਂ ਹੈ — ਇਹ ਦਹਾਕਿਆਂ ਤੱਕ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਹੋਰੀਜ਼ਨ ਵੱਲ ਹੋਰ ਮਾੜਾ, ਕਿਸੇ ਵੀ ਵਰਗ ਦੀ ਸਮਝੌਤਾ ਕਰਨ ਦੀ ਯੋਗਤਾ ਤੋਂ ਪਰੇ।", "ਟ੍ਰਾਈਲੀਨੀਅਰ, ਆਗਿਆਕਾਰੀ ਤੌਰ 'ਤੇ ਆਈਸੋਟ੍ਰੋਪਿਕ — ਸਾਰੀਆਂ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਇੱਕੋ ਜਿਹਾ — ਸਮਝੌਤਾ ਚੁਣਦਾ ਹੈ ਅਤੇ ਦੋਵੇਂ ਟੈਕਸ ਇੱਕੋ ਵਾਰ ਅਦਾ ਕਰਦਾ ਹੈ: ਥੋੜ੍ਹੀ ਝਿਲਮਿਲ, ਥੋੜ੍ਹੀ ਨਰਮਾਈ ਦੇ ਬਦਲੇ, ਹਰ ਥਾਂ ਜਿੱਥੇ ਸਤ੍ਹਾ ਕੈਮਰੇ ਤੋਂ ਭੱਜਦੀ ਹੈ।", 'ਬਾਹਰ ਨਿਕਲਣ ਦਾ ਰਾਹ ਵਰਗ ਦੀ ਮੰਗ ਬੰਦ ਕਰਨਾ ਹੈ: ਉਸ ਪੈਰਾਂ ਦੇ ਨਿਸ਼ਾਨ ਨੂੰ ਸੈਂਪਲ ਕਰੋ ਜੋ ਪਿਕਸਲ ਕੋਲ ਅਸਲ ਵਿੱਚ ਹੈ।', 'ਇਹ ਸੈਕਸ਼ਨ ਦਾ ਆਖਰੀ ਫਿਲਟਰ ਹੈ।']]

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
        with open(os.path.join(SUBS, f"trilinear-filtering.{lang}.srt"), "w") as f:
            f.write("\n".join(cues))
        stats[lang] = n
        print(lang, "cues", n, "last end", srt_time(t0))
    # Studio SRT: the English track shifted by the intro card, for
    # YouTube Studio upload (the embedded tracks above are plain-cut).
    card = os.path.join(HERE, "intro-card.mp4")
    off = _probe(card) if os.path.exists(card) else 10.0
    with open(os.path.join(SUBS, "trilinear-filtering.en.studio.srt"), "w") as f:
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
        lines = [f"# What is Trilinear Filtering? ({NAMES[lang]})",
                 "",
                 "> Machine-drafted translation (Dec 20, 2026) — native-speaker review recommended before publishing.",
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
