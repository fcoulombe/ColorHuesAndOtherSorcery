#!/usr/bin/env python3
"""Episode 18 subtitles — What is HDR10 and HDR10+?

Sentence timings come from timings.json (ASR-measured word onsets,
make_timings.py); each sentence's interval is split into cues of at
most ~16 words (character-weighted for Chinese). English text is the
display form of panels.py's narration (numbers the narrator spells
out stay spelled out, as in the sibling episodes; product and
standard names use their written forms: Ultra HD Blu-ray,
Rec. 2020, 20th Century Fox). Translations are sentence-aligned
with the English (the script asserts the counts match, beat by
beat) in the series' established machine-draft style; Spanish is
neutral (no voseo), pt-br and pt-pt are genuinely distinct tracks.

Outputs: subtitles/ep18-hdr10-hdr10plus.<lang>.srt (timed to the
plain cut, for the join's mov_text streams), subtitles/
hdr10.<lang>.studio.srt for ALL eight languages (the same cues
shifted by the 10 s intro card, for YouTube Studio), and the
script.<lang>.md files (regenerated here, as in the siblings).
NO Hindi track (owner's call, standing)."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
import sys
sys.path.insert(0, HERE)
import panels

TITLE = "What is HDR10 and HDR10+?"
INTRO = 10.0

EN = {
    1: ["The HDR episode left two names sharing a single beat: HDR10 and HDR10+.",
        "This episode gives them their own.",
        "Start with HDR10.",
        "In twenty fifteen, the Consumer Electronics Association — the body now called the Consumer Technology Association — announced it — not a new technology, but a profile: a fixed recipe assembled from parts this series has already met.",
        "The PQ curve, ST 2084, from the PQ episode.",
        "Rec. 2020 colour.",
        "Ten bits.",
        "And one new ingredient: metadata — a small block of numbers that travels with the picture and describes it.",
        "The recipe was open, and free for anyone to build to.",
        "It became the floor of the whole industry: the mandatory baseline of Ultra HD Blu-ray — every HDR disc carries it, and every player has to play it — and the one HDR format every HDR display is expected to play.",
        "Whatever else a screen supports, it supports this."],
    2: ["The new ingredient is the metadata, so take it apart.",
        "It comes in two parts.",
        "The first, standardised as ST 2086, describes the mastering display — the screen the film was finished on: its red, green and blue primaries, its white point, and the brightest and darkest light it could show.",
        "The second part describes the film itself: MaxCLL, the single brightest pixel anywhere in it, and MaxFALL, the brightest frame average in it.",
        "Now the key point: none of this touches the pixels.",
        "A PQ picture is absolute — every value is a real brightness, up to ten thousand nits.",
        "Your television almost certainly cannot reach the brightness the master used, so before it can show anything, it has to re-plan the picture for its own, smaller range.",
        "That re-planning is tone mapping, and the metadata is its input.",
        "Knowing where the mastering display topped out, and where the film itself actually tops out, the television draws its curve between those numbers and its own peak: faithful where it can be, rolling off smoothly where it cannot.",
        "Without the metadata, it would be guessing — clipping everything above its own peak, or squashing the whole picture down and making everything dim.",
        "The metadata changes no pixel.",
        "It steers the calculation every pixel passes through."],
    3: ["But one description has to serve the whole film, and films are not uniform.",
        "Picture a film mastered at four thousand nits for the sake of one explosion, and otherwise lit by candlelight.",
        "The static curve is planned around the explosion.",
        "Scene after scene of candlelight is then squeezed into the bottom of a range it never uses — dimmer and flatter than it was mastered.",
        "The description is true.",
        "It is just true about the wrong scene.",
        "In twenty seventeen, Samsung, Panasonic and 20th Century Fox formed an alliance around the fix: HDR10+, its dynamic metadata standardised as ST 2094-40 — open and royalty-free, like HDR10 itself.",
        "The fix is to stop describing the film once, and start describing it scene by scene.",
        "At mastering, every scene is measured and given metadata of its own: its brightest pixel, its average brightness, how its light is spread between dark and bright, and parameters for the tone curve itself.",
        "The metadata now updates at every cut, and the display re-draws its curve for the scene it is actually showing.",
        "The candlelit scene is planned as a candlelit scene.",
        "The explosion is planned as an explosion."],
    4: ["And here is the part that let it spread: HDR10+ is HDR10, plus a layer.",
        "Underneath the dynamic metadata sits the same PQ picture, carrying the same static metadata as always.",
        "A display that only speaks HDR10 never sees the extra layer at all.",
        "It reads the static numbers and tone-maps the way it always did — the same stream plays, correctly, on the older screen.",
        "A display that speaks HDR10+ reads the layer too, and re-plans at every scene.",
        "Nothing about the picture changed.",
        "What changed is how much of the plan travels with it: one description for the whole film, or a fresh one at every cut.",
        "One dynamic-metadata system remains — the one that came before all of this, and the one that is not open.",
        "That is the next episode."],
}

TRANS = {
"fr": {
    1: ["L'épisode HDR a laissé deux noms se partager un seul passage : HDR10 et HDR10+.",
        "Cet épisode leur donne le leur.",
        "Commençons par HDR10.",
        "En 2015, la Consumer Electronics Association — l'organisme aujourd'hui appelé Consumer Technology Association — l'a annoncé — pas une technologie nouvelle, mais un profil : une recette fixe assemblée à partir d'éléments que cette série a déjà rencontrés.",
        "La courbe PQ, ST 2084, de l'épisode PQ.",
        "La couleur Rec. 2020.",
        "Dix bits.",
        "Et un ingrédient nouveau : les métadonnées — un petit bloc de chiffres qui voyage avec l'image et la décrit.",
        "La recette était ouverte, et libre pour quiconque voulait construire dessus.",
        "Elle est devenue le plancher de toute l'industrie : la base obligatoire du Blu-ray Ultra HD — chaque disque HDR le transporte, et chaque lecteur doit le lire — et le seul format HDR que chaque écran HDR est censé lire.",
        "Quoi d'autre qu'un écran prenne en charge, il prend en charge celui-ci."],
    2: ["Le nouvel ingrédient, ce sont les métadonnées — alors démontons-les.",
        "Elles viennent en deux parties.",
        "La première, normalisée sous le nom de ST 2086, décrit l'écran de mastering — l'écran sur lequel le film a été finalisé : ses primaires rouge, verte et bleue, son point blanc, et la lumière la plus forte et la plus faible qu'il pouvait montrer.",
        "La seconde partie décrit le film lui-même : MaxCLL, le pixel le plus lumineux de tout le film, et MaxFALL, la moyenne d'image la plus lumineuse.",
        "Maintenant, le point clé : rien de tout cela ne touche les pixels.",
        "Une image PQ est absolue — chaque valeur est une luminosité réelle, jusqu'à dix mille nits.",
        "Votre téléviseur ne peut presque certainement pas atteindre la luminosité du master, alors avant de pouvoir montrer quoi que ce soit, il doit replanifier l'image pour sa propre plage, plus petite.",
        "Cette replanification, c'est le tone mapping, et les métadonnées en sont l'entrée.",
        "Sachant où l'écran de mastering plafonnait, et où le film lui-même plafonne vraiment, le téléviseur trace sa courbe entre ces chiffres et son propre pic : fidèle là où il peut l'être, en atténuation douce là où il ne peut pas.",
        "Sans les métadonnées, il devinerait — écrêtant tout ce qui dépasse son propre pic, ou écrasant toute l'image vers le bas en rendant tout plus sombre.",
        "Les métadonnées ne changent aucun pixel.",
        "Elles orientent le calcul que traverse chaque pixel."],
    3: ["Mais une seule description doit servir tout le film, et les films ne sont pas uniformes.",
        "Imaginez un film masterisé à quatre mille nits pour une seule explosion, et éclairé à la bougie partout ailleurs.",
        "La courbe statique est planifiée autour de l'explosion.",
        "Scène après scène à la bougie se retrouve alors comprimée dans le bas d'une plage qu'elle n'utilise jamais — plus sombre et plus plate qu'au mastering.",
        "La description est vraie.",
        "Elle est juste vraie pour la mauvaise scène.",
        "En 2017, Samsung, Panasonic et 20th Century Fox ont formé une alliance autour de la solution : HDR10+, ses métadonnées dynamiques normalisées sous le nom de ST 2094-40 — ouvert et libre de redevances, comme HDR10 lui-même.",
        "La solution : arrêter de décrire le film une seule fois, et commencer à le décrire scène par scène.",
        "Au mastering, chaque scène est mesurée et reçoit ses propres métadonnées : son pixel le plus lumineux, sa luminosité moyenne, la façon dont sa lumière se répartit entre le sombre et le clair, et des paramètres pour la courbe de tonalité elle-même.",
        "Les métadonnées se mettent maintenant à jour à chaque changement de plan, et l'écran retrace sa courbe pour la scène qu'il montre réellement.",
        "La scène à la bougie est planifiée comme une scène à la bougie.",
        "L'explosion est planifiée comme une explosion."],
    4: ["Et voici ce qui lui a permis de se répandre : HDR10+, c'est HDR10, plus une couche.",
        "Sous les métadonnées dynamiques se trouve la même image PQ, portant les mêmes métadonnées statiques que toujours.",
        "Un écran qui ne parle que HDR10 ne voit jamais la couche supplémentaire.",
        "Il lit les chiffres statiques et fait son tone mapping comme il l'a toujours fait — le même flux se lit, correctement, sur l'écran plus ancien.",
        "Un écran qui parle HDR10+ lit aussi la couche, et replanifie à chaque scène.",
        "Rien dans l'image n'a changé.",
        "Ce qui a changé, c'est la part du plan qui voyage avec elle : une description pour tout le film, ou une nouvelle à chaque changement de plan.",
        "Il reste un système à métadonnées dynamiques — celui qui est venu avant tout cela, et celui qui n'est pas ouvert.",
        "C'est le prochain épisode."],
},
"es": {
    1: ["El episodio HDR dejó dos nombres compartiendo un solo pasaje: HDR10 y HDR10+.",
        "Este episodio les da el suyo propio.",
        "Empecemos por HDR10.",
        "En 2015, la Consumer Electronics Association — el organismo hoy llamado Consumer Technology Association — lo anunció: no una tecnología nueva, sino un perfil, una receta fija armada con piezas que esta serie ya ha conocido.",
        "La curva PQ, ST 2084, del episodio PQ.",
        "El color Rec. 2020.",
        "Diez bits.",
        "Y un ingrediente nuevo: los metadatos, un pequeño bloque de números que viaja con la imagen y la describe.",
        "La receta era abierta, y gratuita para cualquiera que quisiera construir sobre ella.",
        "Se convirtió en el piso de toda la industria: la base obligatoria del Blu-ray Ultra HD — cada disco HDR lo lleva, y cada reproductor tiene que reproducirlo — y el único formato HDR que toda pantalla HDR debe reproducir.",
        "Sea lo que sea lo demás que una pantalla admita, admite esto."],
    2: ["El ingrediente nuevo son los metadatos, así que desarmémoslos.",
        "Vienen en dos partes.",
        "La primera, estandarizada como ST 2086, describe la pantalla de masterización, la pantalla en la que se terminó la película: sus primarios rojo, verde y azul, su punto blanco, y la luz más brillante y más tenue que podía mostrar.",
        "La segunda parte describe la película misma: MaxCLL, el píxel más brillante de toda la película, y MaxFALL, el promedio de cuadro más brillante.",
        "Ahora el punto clave: nada de esto toca los píxeles.",
        "Una imagen PQ es absoluta: cada valor es un brillo real, hasta diez mil nits.",
        "Tu televisor casi seguro no puede alcanzar el brillo que usó el máster, así que antes de poder mostrar algo, tiene que replanificar la imagen para su propio rango, más pequeño.",
        "Esa replanificación es el tone mapping, y los metadatos son su entrada.",
        "Sabiendo dónde llegaba la pantalla de masterización, y dónde llega realmente la película, el televisor traza su curva entre esos números y su propio pico: fiel donde puede serlo, atenuando con suavidad donde no puede.",
        "Sin los metadatos, estaría adivinando: recortando todo lo que supera su propio pico, o aplastando toda la imagen hacia abajo y oscureciéndolo todo.",
        "Los metadatos no cambian ningún píxel.",
        "Orientan el cálculo por el que pasa cada píxel."],
    3: ["Pero una sola descripción tiene que servir para toda la película, y las películas no son uniformes.",
        "Imagina una película masterizada a cuatro mil nits por una sola explosión, e iluminada a la luz de las velas en todo lo demás.",
        "La curva estática se planifica alrededor de la explosión.",
        "Escena tras escena a la luz de las velas queda entonces comprimida en la parte baja de un rango que nunca usa: más tenue y más plana de lo que fue masterizada.",
        "La descripción es verdadera.",
        "Solo que es verdadera para la escena equivocada.",
        "En 2017, Samsung, Panasonic y 20th Century Fox formaron una alianza en torno a la solución: HDR10+, sus metadatos dinámicos estandarizados como ST 2094-40, abierto y libre de regalías, como el propio HDR10.",
        "La solución es dejar de describir la película una sola vez, y empezar a describirla escena por escena.",
        "En la masterización, cada escena se mide y recibe sus propios metadatos: su píxel más brillante, su brillo promedio, cómo se reparte su luz entre lo oscuro y lo claro, y parámetros para la propia curva de tonos.",
        "Los metadatos se actualizan ahora en cada corte, y la pantalla vuelve a trazar su curva para la escena que está mostrando de verdad.",
        "La escena a la luz de las velas se planifica como una escena a la luz de las velas.",
        "La explosión se planifica como una explosión."],
    4: ["Y aquí está lo que le permitió extenderse: HDR10+ es HDR10, más una capa.",
        "Debajo de los metadatos dinámicos está la misma imagen PQ, con los mismos metadatos estáticos de siempre.",
        "Una pantalla que solo habla HDR10 nunca ve la capa extra.",
        "Lee los números estáticos y hace el tone mapping como siempre lo hizo: el mismo flujo se reproduce, correctamente, en la pantalla más antigua.",
        "Una pantalla que habla HDR10+ lee también la capa, y replanifica en cada escena.",
        "Nada en la imagen cambió.",
        "Lo que cambió es cuánto del plan viaja con ella: una descripción para toda la película, o una nueva en cada corte.",
        "Queda un sistema de metadatos dinámicos: el que vino antes que todo esto, y el que no es abierto.",
        "Ese es el próximo episodio."],
},
}

TRANS["it"] = {
    1: ["L'episodio HDR ha lasciato due nomi a condividere un solo passaggio: HDR10 e HDR10+.",
        "Questo episodio dà loro il proprio spazio.",
        "Cominciamo da HDR10.",
        "Nel 2015, la Consumer Electronics Association — l'organismo oggi chiamato Consumer Technology Association — lo annunciò — non una tecnologia nuova, ma un profilo: una ricetta fissa assemblata da pezzi che questa serie ha già incontrato.",
        "La curva PQ, ST 2084, dall'episodio PQ.",
        "Il colore Rec. 2020.",
        "Dieci bit.",
        "E un ingrediente nuovo: i metadati — un piccolo blocco di numeri che viaggia con l'immagine e la descrive.",
        "La ricetta era aperta, e gratuita per chiunque volesse costruirci sopra.",
        "È diventata la base dell'intera industria: la base obbligatoria dell'Ultra HD Blu-ray — ogni disco HDR lo contiene, e ogni lettore deve saperlo riprodurre — e l'unico formato HDR che ogni display HDR deve saper riprodurre.",
        "Qualunque altra cosa uno schermo supporti, supporta questa."],
    2: ["Il nuovo ingrediente sono i metadati, quindi smontiamoli.",
        "Arrivano in due parti.",
        "La prima, standardizzata come ST 2086, descrive il display di mastering — lo schermo su cui il film è stato finalizzato: i suoi primari rosso, verde e blu, il suo punto di bianco, e la luce più intensa e più debole che poteva mostrare.",
        "La seconda parte descrive il film stesso: MaxCLL, il singolo pixel più luminoso dell'intero film, e MaxFALL, la media di fotogramma più luminosa.",
        "Ora il punto chiave: niente di tutto questo tocca i pixel.",
        "Un'immagine PQ è assoluta — ogni valore è una luminosità reale, fino a diecimila nit.",
        "Il tuo televisore quasi certamente non può raggiungere la luminosità usata dal master, quindi prima di poter mostrare qualsiasi cosa deve ripianificare l'immagine per la sua gamma, più piccola.",
        "Quella ripianificazione è il tone mapping, e i metadati ne sono l'ingresso.",
        "Sapendo dove arrivava il display di mastering, e dove arriva davvero il film stesso, il televisore disegna la sua curva tra quei numeri e il suo picco: fedele dove può esserlo, con un roll-off morbido dove non può.",
        "Senza i metadati, tirerebbe a indovinare — tagliando tutto ciò che supera il suo picco, o schiacciando l'intera immagine verso il basso rendendo tutto più scuro.",
        "I metadati non cambiano nessun pixel.",
        "Orientano il calcolo che ogni pixel attraversa."],
    3: ["Ma una sola descrizione deve servire l'intero film, e i film non sono uniformi.",
        "Immaginate un film masterizzato a quattromila nit per una sola esplosione, e per il resto illuminato a lume di candela.",
        "La curva statica è pianificata attorno all'esplosione.",
        "Scena dopo scena a lume di candela viene poi compressa in fondo a una gamma che non usa mai — più scura e più piatta di come è stata masterizzata.",
        "La descrizione è vera.",
        "È solo vera per la scena sbagliata.",
        "Nel 2017, Samsung, Panasonic e 20th Century Fox formarono un'alleanza attorno alla soluzione: HDR10+, i suoi metadati dinamici standardizzati come ST 2094-40 — aperto e senza royalty, come lo stesso HDR10.",
        "La soluzione è smettere di descrivere il film una volta sola, e iniziare a descriverlo scena per scena.",
        "Al mastering, ogni scena viene misurata e riceve i propri metadati: il suo pixel più luminoso, la sua luminosità media, come la sua luce si distribuisce tra scuro e chiaro, e parametri per la curva tonale stessa.",
        "I metadati ora si aggiornano a ogni taglio, e il display ridisegna la sua curva per la scena che sta effettivamente mostrando.",
        "La scena a lume di candela è pianificata come una scena a lume di candela.",
        "L'esplosione è pianificata come un'esplosione."],
    4: ["Ed ecco la parte che gli ha permesso di diffondersi: HDR10+ è HDR10, più uno strato.",
        "Sotto i metadati dinamici c'è la stessa immagine PQ, con gli stessi metadati statici di sempre.",
        "Un display che parla solo HDR10 non vede mai lo strato extra.",
        "Legge i numeri statici e fa il tone mapping come ha sempre fatto — lo stesso flusso si riproduce, correttamente, sullo schermo più vecchio.",
        "Un display che parla HDR10+ legge anche lo strato, e ripianifica a ogni scena.",
        "Niente nell'immagine è cambiato.",
        "Ciò che è cambiato è quanto del piano viaggia con essa: una descrizione per l'intero film, o una nuova a ogni taglio.",
        "Resta un sistema a metadati dinamici — quello venuto prima di tutto questo, e quello che non è aperto.",
        "È il prossimo episodio."],
}

TRANS["pa"] = {
    1: ["HDR ਐਪੀਸੋਡ ਨੇ ਦੋ ਨਾਂ ਇੱਕੋ ਹਿੱਸੇ ਵਿੱਚ ਸਾਂਝੇ ਛੱਡ ਦਿੱਤੇ: HDR10 ਅਤੇ HDR10+।",
        "ਇਹ ਐਪੀਸੋਡ ਉਹਨਾਂ ਨੂੰ ਉਹਨਾਂ ਦਾ ਆਪਣਾ ਹਿੱਸਾ ਦਿੰਦਾ ਹੈ।",
        "HDR10 ਨਾਲ ਸ਼ੁਰੂ ਕਰਦੇ ਹਾਂ।",
        "2015 ਵਿੱਚ, Consumer Electronics Association — ਉਹ ਸੰਸਥਾ ਜਿਸਨੂੰ ਹੁਣ Consumer Technology Association ਕਿਹਾ ਜਾਂਦਾ ਹੈ — ਨੇ ਇਸਦਾ ਐਲਾਨ ਕੀਤਾ — ਕੋਈ ਨਵੀਂ ਤਕਨਾਲੋਜੀ ਨਹੀਂ, ਸਗੋਂ ਇੱਕ ਪ੍ਰੋਫ਼ਾਈਲ: ਇੱਕ ਤੈਅ ਵਿਧੀ, ਉਹਨਾਂ ਹਿੱਸਿਆਂ ਤੋਂ ਬਣੀ ਜੋ ਇਸ ਸੀਰੀਜ਼ ਪਹਿਲਾਂ ਹੀ ਮਿਲ ਚੁੱਕੀ ਹੈ।",
        "PQ ਕਰਵ, ST 2084, PQ ਐਪੀਸੋਡ ਤੋਂ।",
        "Rec. 2020 ਰੰਗ।",
        "ਦਸ ਬਿੱਟ।",
        "ਅਤੇ ਇੱਕ ਨਵੀਂ ਸਮੱਗਰੀ: ਮੈਟਾਡਾਟਾ — ਅੰਕਾਂ ਦਾ ਇੱਕ ਛੋਟਾ ਜਿਹਾ ਬਲਾਕ ਜੋ ਤਸਵੀਰ ਨਾਲ ਸਫ਼ਰ ਕਰਦਾ ਹੈ ਅਤੇ ਉਸਦਾ ਵਰਣਨ ਕਰਦਾ ਹੈ।",
        "ਇਹ ਵਿਧੀ ਖੁੱਲ੍ਹੀ ਸੀ, ਅਤੇ ਇਸ ਉੱਤੇ ਬਣਾਉਣ ਵਾਲੇ ਕਿਸੇ ਲਈ ਵੀ ਮੁਫ਼ਤ।",
        "ਇਹ ਪੂਰੇ ਉਦਯੋਗ ਦੀ ਨੀਂਹ ਬਣ ਗਈ: Ultra HD Blu-ray ਦਾ ਲਾਜ਼ਮੀ ਅਧਾਰ — ਹਰ HDR ਡਿਸਕ ਇਸਨੂੰ ਲੈ ਕੇ ਆਉਂਦੀ ਹੈ, ਅਤੇ ਹਰ ਪਲੇਅਰ ਨੂੰ ਇਸਨੂੰ ਚਲਾਉਣਾ ਪੈਂਦਾ ਹੈ — ਅਤੇ ਇੱਕੋ ਇੱਕ HDR ਫਾਰਮੈਟ ਜੋ ਹਰ HDR ਡਿਸਪਲੇਅ ਤੋਂ ਚਲਾਉਣ ਦੀ ਉਮੀਦ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।",
        "ਕੋਈ ਸਕ੍ਰੀਨ ਹੋਰ ਜੋ ਵੀ ਸਮਰਥਨ ਕਰੇ, ਇਹ ਉਹ ਸਮਰਥਨ ਕਰਦੀ ਹੈ।"],
    2: ["ਨਵੀਂ ਸਮੱਗਰੀ ਮੈਟਾਡਾਟਾ ਹੈ, ਤਾਂ ਇਸਨੂੰ ਖੋਲ੍ਹ ਕੇ ਵੇਖਦੇ ਹਾਂ।",
        "ਇਹ ਦੋ ਹਿੱਸਿਆਂ ਵਿੱਚ ਆਉਂਦਾ ਹੈ।",
        "ਪਹਿਲਾ, ST 2086 ਵਜੋਂ ਮਿਆਰੀ, ਮਾਸਟਰਿੰਗ ਡਿਸਪਲੇਅ ਦਾ ਵਰਣਨ ਕਰਦਾ ਹੈ — ਉਹ ਸਕ੍ਰੀਨ ਜਿਸ ਉੱਤੇ ਫ਼ਿਲਮ ਮੁਕੰਮਲ ਹੋਈ: ਇਸਦੇ ਲਾਲ, ਹਰੇ ਅਤੇ ਨੀਲੇ ਪ੍ਰਾਈਮਰੀ, ਇਸਦਾ ਵ੍ਹਾਈਟ ਪੁਆਇੰਟ, ਅਤੇ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਅਤੇ ਸਭ ਤੋਂ ਹਨੇਰੀ ਰੋਸ਼ਨੀ ਜੋ ਇਹ ਵਿਖਾ ਸਕਦਾ ਸੀ।",
        "ਦੂਜਾ ਹਿੱਸਾ ਫ਼ਿਲਮ ਦਾ ਆਪਣਾ ਵਰਣਨ ਕਰਦਾ ਹੈ: MaxCLL, ਪੂਰੀ ਫ਼ਿਲਮ ਦਾ ਇੱਕੋ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਪਿਕਸਲ, ਅਤੇ MaxFALL, ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਫ਼ਰੇਮ ਔਸਤ।",
        "ਹੁਣ ਮੁੱਖ ਗੱਲ: ਇਸ ਵਿੱਚੋਂ ਕੁਝ ਵੀ ਪਿਕਸਲਾਂ ਨੂੰ ਨਹੀਂ ਛੂਹਦਾ।",
        "PQ ਤਸਵੀਰ ਪੂਰਨ ਹੁੰਦੀ ਹੈ — ਹਰ ਮੁੱਲ ਇੱਕ ਅਸਲ ਚਮਕ ਹੈ, ਦਸ ਹਜ਼ਾਰ ਨਿਟ ਤੱਕ।",
        "ਤੁਹਾਡਾ ਟੈਲੀਵਿਜ਼ਨ ਲਗਭਗ ਨਿਸ਼ਚਤ ਤੌਰ 'ਤੇ ਉਸ ਚਮਕ ਤੱਕ ਨਹੀਂ ਪਹੁੰਚ ਸਕਦਾ ਜੋ ਮਾਸਟਰ ਨੇ ਵਰਤੀ, ਇਸ ਲਈ ਕੁਝ ਵੀ ਵਿਖਾਉਣ ਤੋਂ ਪਹਿਲਾਂ, ਇਸਨੂੰ ਤਸਵੀਰ ਨੂੰ ਆਪਣੀ ਛੋਟੀ ਰੇਂਜ ਲਈ ਮੁੜ ਯੋਜਨਾ ਬਣਾਉਣੀ ਪੈਂਦੀ ਹੈ।",
        "ਉਹ ਮੁੜ-ਯੋਜਨਾ ਟੋਨ ਮੈਪਿੰਗ ਹੈ, ਅਤੇ ਮੈਟਾਡਾਟਾ ਇਸਦਾ ਇਨਪੁਟ ਹੈ।",
        "ਇਹ ਜਾਣਦੇ ਹੋਏ ਕਿ ਮਾਸਟਰਿੰਗ ਡਿਸਪਲੇਅ ਕਿੱਥੇ ਸਿਖਰ 'ਤੇ ਸੀ, ਅਤੇ ਫ਼ਿਲਮ ਆਪ ਕਿੱਥੇ ਸੱਚਮੁੱਚ ਸਿਖਰ 'ਤੇ ਹੈ, ਟੈਲੀਵਿਜ਼ਨ ਉਹਨਾਂ ਅੰਕਾਂ ਅਤੇ ਆਪਣੇ ਸਿਖਰ ਵਿਚਕਾਰ ਆਪਣੀ ਕਰਵ ਖਿੱਚਦਾ ਹੈ: ਜਿੱਥੇ ਹੋ ਸਕੇ ਵਫ਼ਾਦਾਰ, ਜਿੱਥੇ ਨਾ ਹੋ ਸਕੇ ਸੁਚੱਜੀ ਢਲਾਨ ਨਾਲ।",
        "ਮੈਟਾਡਾਟਾ ਤੋਂ ਬਿਨਾਂ, ਇਹ ਅੰਦਾਜ਼ਾ ਲਗਾ ਰਿਹਾ ਹੁੰਦਾ — ਆਪਣੇ ਸਿਖਰ ਤੋਂ ਉੱਪਰ ਦੀ ਹਰ ਚੀਜ਼ ਨੂੰ ਕੱਟਦਾ ਹੋਇਆ, ਜਾਂ ਪੂਰੀ ਤਸਵੀਰ ਨੂੰ ਹੇਠਾਂ ਦਬਾ ਕੇ ਸਭ ਕੁਝ ਹਨੇਰਾ ਕਰਦਾ ਹੋਇਆ।",
        "ਮੈਟਾਡਾਟਾ ਕੋਈ ਪਿਕਸਲ ਨਹੀਂ ਬਦਲਦਾ।",
        "ਇਹ ਉਸ ਗਣਨਾ ਨੂੰ ਦਿਸ਼ਾ ਦਿੰਦਾ ਹੈ ਜਿਸ ਵਿੱਚੋਂ ਹਰ ਪਿਕਸਲ ਲੰਘਦਾ ਹੈ।"],
    3: ["ਪਰ ਇੱਕੋ ਵਰਣਨ ਨੂੰ ਪੂਰੀ ਫ਼ਿਲਮ ਦੀ ਸੇਵਾ ਕਰਨੀ ਪੈਂਦੀ ਹੈ, ਅਤੇ ਫ਼ਿਲਮਾਂ ਇੱਕਸਾਰ ਨਹੀਂ ਹੁੰਦੀਆਂ।",
        "ਇੱਕ ਫ਼ਿਲਮ ਦੀ ਕਲਪਨਾ ਕਰੋ ਜੋ ਇੱਕੋ ਧਮਾਕੇ ਲਈ ਚਾਰ ਹਜ਼ਾਰ ਨਿਟ 'ਤੇ ਮਾਸਟਰ ਹੋਈ ਹੋਵੇ, ਅਤੇ ਬਾਕੀ ਸਾਰੀ ਮੋਮਬੱਤੀ ਦੀ ਰੋਸ਼ਨੀ ਵਿੱਚ ਹੋਵੇ।",
        "ਸਥਿਰ ਕਰਵ ਧਮਾਕੇ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਯੋਜਨਾਬੱਧ ਹੁੰਦੀ ਹੈ।",
        "ਮੋਮਬੱਤੀ ਵਾਲਾ ਦ੍ਰਿਸ਼ ਦਰ ਦ੍ਰਿਸ਼ ਫਿਰ ਇੱਕ ਅਜਿਹੀ ਰੇਂਜ ਦੇ ਤਲ ਵਿੱਚ ਦਬਾ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ ਜੋ ਇਹ ਕਦੇ ਵਰਤਦਾ ਹੀ ਨਹੀਂ — ਜਿੰਨਾ ਮਾਸਟਰ ਹੋਇਆ ਸੀ ਉਸ ਤੋਂ ਹਨੇਰਾ ਅਤੇ ਚਪਟਾ।",
        "ਵਰਣਨ ਸੱਚ ਹੈ।",
        "ਇਹ ਬੱਸ ਗਲਤ ਦ੍ਰਿਸ਼ ਬਾਰੇ ਸੱਚ ਹੈ।",
        "2017 ਵਿੱਚ, Samsung, Panasonic ਅਤੇ 20th Century Fox ਨੇ ਹੱਲ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਇੱਕ ਗਠਜੋੜ ਬਣਾਇਆ: HDR10+, ਇਸਦਾ ਗਤੀਸ਼ੀਲ ਮੈਟਾਡਾਟਾ ST 2094-40 ਵਜੋਂ ਮਿਆਰੀ — ਖੁੱਲ੍ਹਾ ਅਤੇ ਰਾਇਲਟੀ-ਮੁਕਤ, HDR10 ਵਾਂਗ ਹੀ।",
        "ਹੱਲ ਇਹ ਹੈ ਕਿ ਫ਼ਿਲਮ ਦਾ ਵਰਣਨ ਇੱਕ ਵਾਰ ਕਰਨਾ ਬੰਦ ਕਰੋ, ਅਤੇ ਦ੍ਰਿਸ਼ ਦਰ ਦ੍ਰਿਸ਼ ਵਰਣਨ ਸ਼ੁਰੂ ਕਰੋ।",
        "ਮਾਸਟਰਿੰਗ ਵੇਲੇ, ਹਰ ਦ੍ਰਿਸ਼ ਮਾਪਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਉਸਨੂੰ ਉਸਦਾ ਆਪਣਾ ਮੈਟਾਡਾਟਾ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ: ਇਸਦਾ ਸਭ ਤੋਂ ਚਮਕਦਾਰ ਪਿਕਸਲ, ਇਸਦੀ ਔਸਤ ਚਮਕ, ਇਸਦੀ ਰੋਸ਼ਨੀ ਹਨੇਰੇ ਅਤੇ ਚਮਕ ਵਿਚਕਾਰ ਕਿਵੇਂ ਫੈਲੀ ਹੈ, ਅਤੇ ਟੋਨ ਕਰਵ ਲਈ ਮਾਪਦੰਡ।",
        "ਮੈਟਾਡਾਟਾ ਹੁਣ ਹਰ ਕੱਟ 'ਤੇ ਅੱਪਡੇਟ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਡਿਸਪਲੇਅ ਉਸ ਦ੍ਰਿਸ਼ ਲਈ ਆਪਣੀ ਕਰਵ ਮੁੜ ਖਿੱਚਦਾ ਹੈ ਜੋ ਇਹ ਸੱਚਮੁੱਚ ਵਿਖਾ ਰਿਹਾ ਹੈ।",
        "ਮੋਮਬੱਤੀ ਵਾਲਾ ਦ੍ਰਿਸ਼ ਮੋਮਬੱਤੀ ਵਾਲੇ ਦ੍ਰਿਸ਼ ਵਜੋਂ ਯੋਜਨਾਬੱਧ ਹੁੰਦਾ ਹੈ।",
        "ਧਮਾਕਾ ਧਮਾਕੇ ਵਜੋਂ ਯੋਜਨਾਬੱਧ ਹੁੰਦਾ ਹੈ।"],
    4: ["ਅਤੇ ਇਹ ਉਹ ਹਿੱਸਾ ਹੈ ਜਿਸਨੇ ਇਸਨੂੰ ਫੈਲਣ ਦਿੱਤਾ: HDR10+ ਮਤਲਬ HDR10, ਜਮ੍ਹਾਂ ਇੱਕ ਪਰਤ।",
        "ਗਤੀਸ਼ੀਲ ਮੈਟਾਡਾਟਾ ਦੇ ਹੇਠਾਂ ਉਹੀ PQ ਤਸਵੀਰ ਬੈਠੀ ਹੈ, ਹਮੇਸ਼ਾ ਵਾਂਗ ਉਹੀ ਸਥਿਰ ਮੈਟਾਡਾਟਾ ਲੈ ਕੇ।",
        "ਜੋ ਡਿਸਪਲੇਅ ਸਿਰਫ਼ HDR10 ਬੋਲਦਾ ਹੈ ਉਹ ਵਾਧੂ ਪਰਤ ਨੂੰ ਕਦੇ ਵੇਖਦਾ ਹੀ ਨਹੀਂ।",
        "ਇਹ ਸਥਿਰ ਅੰਕ ਪੜ੍ਹਦਾ ਹੈ ਅਤੇ ਟੋਨ ਮੈਪਿੰਗ ਉਵੇਂ ਕਰਦਾ ਹੈ ਜਿਵੇਂ ਹਮੇਸ਼ਾ ਕੀਤੀ — ਉਹੀ ਸਟ੍ਰੀਮ, ਸਹੀ ਤਰੀਕੇ ਨਾਲ, ਪੁਰਾਣੀ ਸਕ੍ਰੀਨ 'ਤੇ ਚੱਲਦੀ ਹੈ।",
        "ਜੋ ਡਿਸਪਲੇਅ HDR10+ ਬੋਲਦਾ ਹੈ ਉਹ ਪਰਤ ਵੀ ਪੜ੍ਹਦਾ ਹੈ, ਅਤੇ ਹਰ ਦ੍ਰਿਸ਼ 'ਤੇ ਮੁੜ ਯੋਜਨਾ ਬਣਾਉਂਦਾ ਹੈ।",
        "ਤਸਵੀਰ ਬਾਰੇ ਕੁਝ ਨਹੀਂ ਬਦਲਿਆ।",
        "ਜੋ ਬਦਲਿਆ ਉਹ ਇਹ ਹੈ ਕਿ ਯੋਜਨਾ ਦਾ ਕਿੰਨਾ ਹਿੱਸਾ ਇਸ ਨਾਲ ਸਫ਼ਰ ਕਰਦਾ ਹੈ: ਪੂਰੀ ਫ਼ਿਲਮ ਲਈ ਇੱਕ ਵਰਣਨ, ਜਾਂ ਹਰ ਕੱਟ 'ਤੇ ਇੱਕ ਤਾਜ਼ਾ।",
        "ਇੱਕ ਗਤੀਸ਼ੀਲ-ਮੈਟਾਡਾਟਾ ਸਿਸਟਮ ਬਾਕੀ ਰਹਿੰਦਾ ਹੈ — ਉਹ ਜੋ ਇਸ ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਆਇਆ, ਅਤੇ ਉਹ ਜੋ ਖੁੱਲ੍ਹਾ ਨਹੀਂ ਹੈ।",
        "ਉਹ ਅਗਲਾ ਐਪੀਸੋਡ ਹੈ।"],
}

TRANS["pt-br"] = {
    1: ["O episódio HDR deixou dois nomes dividindo um único trecho: HDR10 e HDR10+.",
        "Este episódio dá a eles um trecho próprio.",
        "Comece pelo HDR10.",
        "Em 2015, a Consumer Electronics Association — o órgão hoje chamado Consumer Technology Association — o anunciou — não uma tecnologia nova, mas um perfil: uma receita fixa montada com peças que esta série já conheceu.",
        "A curva PQ, ST 2084, do episódio PQ.",
        "A cor Rec. 2020.",
        "Dez bits.",
        "E um ingrediente novo: metadados — um pequeno bloco de números que viaja com a imagem e a descreve.",
        "A receita era aberta, e gratuita para quem quisesse construir sobre ela.",
        "Ela virou o piso de toda a indústria: a base obrigatória do Blu-ray Ultra HD — todo disco HDR o carrega, e todo reprodutor tem que reproduzi-lo — e o único formato HDR que todo display HDR deve reproduzir.",
        "Seja o que mais uma tela suporte, ela suporta isto."],
    2: ["O ingrediente novo são os metadados, então vamos desmontá-los.",
        "Eles vêm em duas partes.",
        "A primeira, padronizada como ST 2086, descreve o display de masterização — a tela em que o filme foi finalizado: seus primários vermelho, verde e azul, seu ponto de branco, e a luz mais brilhante e mais escura que ele podia mostrar.",
        "A segunda parte descreve o próprio filme: MaxCLL, o pixel mais brilhante de todo o filme, e MaxFALL, a média de quadro mais brilhante.",
        "Agora o ponto-chave: nada disso toca os pixels.",
        "Uma imagem PQ é absoluta — cada valor é um brilho real, até dez mil nits.",
        "Sua televisão quase certamente não alcança o brilho que o master usou, então, antes de poder mostrar qualquer coisa, ela precisa replanejar a imagem para a sua própria faixa, menor.",
        "Esse replanejamento é o tone mapping, e os metadados são a entrada dele.",
        "Sabendo onde o display de masterização chegava, e onde o próprio filme realmente chega, a televisão desenha sua curva entre esses números e o seu próprio pico: fiel onde pode ser, com roll-off suave onde não pode.",
        "Sem os metadados, ela estaria adivinhando — cortando tudo o que passa do seu próprio pico, ou esmagando a imagem inteira para baixo e deixando tudo mais escuro.",
        "Os metadados não mudam nenhum pixel.",
        "Eles orientam o cálculo pelo qual cada pixel passa."],
    3: ["Mas uma única descrição tem que servir ao filme inteiro, e filmes não são uniformes.",
        "Imagine um filme masterizado a quatro mil nits por causa de uma única explosão, e iluminado a luz de velas no resto.",
        "A curva estática é planejada em torno da explosão.",
        "Cena após cena a luz de velas é então espremida no fundo de uma faixa que ela nunca usa — mais escura e mais plana do que foi masterizada.",
        "A descrição é verdadeira.",
        "Ela só é verdadeira sobre a cena errada.",
        "Em 2017, Samsung, Panasonic e 20th Century Fox formaram uma aliança em torno da correção: HDR10+, seus metadados dinâmicos padronizados como ST 2094-40 — aberto e livre de royalties, como o próprio HDR10.",
        "A correção é parar de descrever o filme uma vez só, e começar a descrevê-lo cena por cena.",
        "Na masterização, cada cena é medida e recebe metadados próprios: seu pixel mais brilhante, seu brilho médio, como sua luz se distribui entre o escuro e o claro, e parâmetros para a própria curva de tons.",
        "Os metadados agora se atualizam a cada corte, e o display redesenha sua curva para a cena que está realmente mostrando.",
        "A cena a luz de velas é planejada como uma cena a luz de velas.",
        "A explosão é planejada como uma explosão."],
    4: ["E aqui está a parte que o deixou se espalhar: HDR10+ é HDR10, mais uma camada.",
        "Embaixo dos metadados dinâmicos está a mesma imagem PQ, com os mesmos metadados estáticos de sempre.",
        "Um display que só fala HDR10 nunca vê a camada extra.",
        "Ele lê os números estáticos e faz o tone mapping como sempre fez — o mesmo fluxo toca, corretamente, na tela mais antiga.",
        "Um display que fala HDR10+ lê a camada também, e replaneja a cada cena.",
        "Nada na imagem mudou.",
        "O que mudou é quanto do plano viaja com ela: uma descrição para o filme inteiro, ou uma nova a cada corte.",
        "Resta um sistema de metadados dinâmicos — o que veio antes de tudo isso, e o que não é aberto.",
        "Esse é o próximo episódio."],
}

TRANS["pt-pt"] = {
    1: ["O episódio HDR deixou dois nomes a partilhar um único trecho: HDR10 e HDR10+.",
        "Este episódio dá-lhes um trecho próprio.",
        "Comecemos pelo HDR10.",
        "Em 2015, a Consumer Electronics Association — o órgão hoje chamado Consumer Technology Association — anunciou-o — não uma tecnologia nova, mas um perfil: uma receita fixa montada a partir de peças que esta série já conheceu.",
        "A curva PQ, ST 2084, do episódio PQ.",
        "A cor Rec. 2020.",
        "Dez bits.",
        "E um ingrediente novo: metadados — um pequeno bloco de números que viaja com a imagem e a descreve.",
        "A receita era aberta, e grátis para quem quisesse construir sobre ela.",
        "Tornou-se o piso de toda a indústria: a base obrigatória do Blu-ray Ultra HD — cada disco HDR o transporta, e cada leitor tem de o reproduzir — e o único formato HDR que cada ecrã HDR deve reproduzir.",
        "Seja o que for que um ecrã suporte mais, suporta isto."],
    2: ["O ingrediente novo são os metadados, por isso vamos desmontá-los.",
        "Vêm em duas partes.",
        "A primeira, normalizada como ST 2086, descreve o ecrã de masterização — o ecrã em que o filme foi finalizado: os seus primários vermelho, verde e azul, o seu ponto de branco, e a luz mais brilhante e mais escura que podia mostrar.",
        "A segunda parte descreve o próprio filme: MaxCLL, o pixel mais brilhante de todo o filme, e MaxFALL, a média de fotograma mais brilhante.",
        "Agora o ponto-chave: nada disto toca os pixels.",
        "Uma imagem PQ é absoluta — cada valor é um brilho real, até dez mil nits.",
        "O seu televisor quase de certeza não alcança o brilho que o master usou, por isso, antes de poder mostrar o que quer que seja, tem de replanear a imagem para a sua própria gama, mais pequena.",
        "Esse replaneamento é o tone mapping, e os metadados são a sua entrada.",
        "Sabendo onde o ecrã de masterização chegava ao topo, e onde o próprio filme chega realmente ao topo, o televisor desenha a sua curva entre esses números e o seu próprio pico: fiel onde pode sê-lo, com roll-off suave onde não pode.",
        "Sem os metadados, estaria a adivinhar — a cortar tudo o que passa do seu próprio pico, ou a esmagar a imagem inteira para baixo, tornando tudo mais escuro.",
        "Os metadados não mudam pixel nenhum.",
        "Orientam o cálculo por onde cada pixel passa."],
    3: ["Mas uma única descrição tem de servir o filme inteiro, e os filmes não são uniformes.",
        "Imaginem um filme masterizado a quatro mil nits por causa de uma única explosão, e iluminado a luz de velas no resto.",
        "A curva estática é planeada em torno da explosão.",
        "Cena após cena a luz de velas fica então espremida no fundo de uma gama que nunca usa — mais escura e mais plana do que foi masterizada.",
        "A descrição é verdadeira.",
        "Só é verdadeira sobre a cena errada.",
        "Em 2017, a Samsung, a Panasonic e a 20th Century Fox formaram uma aliança em torno da correcção: HDR10+, os seus metadados dinâmicos normalizados como ST 2094-40 — aberto e livre de royalties, como o próprio HDR10.",
        "A correcção é deixar de descrever o filme uma vez só, e começar a descrevê-lo cena a cena.",
        "Na masterização, cada cena é medida e recebe metadados próprios: o seu pixel mais brilhante, o seu brilho médio, como a sua luz se distribui entre o escuro e o claro, e parâmetros para a própria curva de tons.",
        "Os metadados actualizam-se agora a cada corte, e o ecrã redesenha a sua curva para a cena que está realmente a mostrar.",
        "A cena a luz de velas é planeada como uma cena a luz de velas.",
        "A explosão é planeada como uma explosão."],
    4: ["E aqui está a parte que o deixou espalhar-se: HDR10+ é HDR10, mais uma camada.",
        "Por baixo dos metadados dinâmicos está a mesma imagem PQ, com os mesmos metadados estáticos de sempre.",
        "Um ecrã que só fala HDR10 nunca vê a camada extra.",
        "Lê os números estáticos e faz o tone mapping como sempre fez — o mesmo fluxo corre, correctamente, no ecrã mais antigo.",
        "Um ecrã que fala HDR10+ lê a camada também, e replaneia a cada cena.",
        "Nada na imagem mudou.",
        "O que mudou é quanto do plano viaja com ela: uma descrição para o filme inteiro, ou uma nova a cada corte.",
        "Resta um sistema de metadados dinâmicos — o que veio antes de tudo isto, e o que não é aberto.",
        "É o próximo episódio."],
}

TRANS["zh"] = {
    1: ["HDR 那一集让两个名字共用了一小段：HDR10 和 HDR10+。",
        "这一集给它们各自一段。",
        "先从 HDR10 开始。",
        "2015 年，消费者电子协会——如今改称消费者技术协会——宣布了它——它不是一项新技术，而是一个规范：一份固定的配方，由这套系列已经见过的部件组装而成。",
        "PQ 曲线，ST 2084，来自 PQ 那一集。",
        "Rec.2020 色彩。",
        "10 位。",
        "还有一个新成分：元数据——一小块随画面一起传输、用来描述画面的数字。",
        "这份配方是开放的，任何人都可以免费用它来开发。",
        "它成了整个行业的地板：Ultra HD 蓝光的强制性基础——每张 HDR 光盘都带有它，每台播放机都必须能播放它——也是每台 HDR 显示设备都被期望能播放的那一种 HDR 格式。",
        "一块屏幕无论还支持什么，它都支持这个。"],
    2: ["新成分就是元数据，那就把它拆开看看。",
        "它分为两部分。",
        "第一部分被标准化为 ST 2086，描述的是母版显示设备——也就是完成这部影片的那块屏幕：它的红、绿、蓝三原色，它的白点，以及它能显示的最亮和最暗的光。",
        "第二部分描述影片本身：MaxCLL，整部影片中最亮的单个像素；以及 MaxFALL，最亮的一帧的平均亮度。",
        "现在是关键一点：这些都不触碰像素本身。",
        "PQ 画面是绝对的——每个值都是真实的亮度，最高可达一万尼特。",
        "你的电视几乎肯定达不到母版使用的亮度，所以在显示任何内容之前，它必须为自己更小的范围重新规划画面。",
        "这种重新规划就是色调映射，而元数据就是它的输入。",
        "知道了母版显示设备的上限，也知道了影片本身实际上限在哪里，电视就在这些数字和它自己的峰值之间画出它的曲线：能忠实的地方忠实，不能的地方平滑地滚降。",
        "没有元数据，它只能靠猜——把超过自身峰值的一切都剪平，或者把整幅画面压下去，让一切都变暗。",
        "元数据不改变任何像素。",
        "它引导着每个像素都要经过的那道计算。"],
    3: ["但一份描述必须服务于整部影片，而影片并不均匀。",
        "想象一部影片：为了一场爆炸而以四千尼特做母版，其余部分全靠烛光照明。",
        "静态曲线是围绕那场爆炸来规划的。",
        "于是一个又一个烛光场景被挤进它从不使用的那段范围的底部——比母版时更暗、更平。",
        "这份描述是真实的。",
        "它只是对错误的场景真实。",
        "2017 年，三星、松下和二十世纪福克斯围绕这个修正方案结成联盟：HDR10+，它的动态元数据被标准化为 ST 2094-40——像 HDR10 本身一样开放且免版税。",
        "修正办法是：不再只描述影片一次，而是逐个场景地描述它。",
        "在母版阶段，每个场景都会被测量，并被赋予它自己的元数据：它最亮的像素、它的平均亮度、它的光在明暗之间如何分布，以及色调曲线本身的参数。",
        "现在，元数据在每次剪辑时更新，显示设备为它真正在显示的那个场景重新绘制曲线。",
        "烛光场景按烛光场景来规划。",
        "爆炸按爆炸来规划。"],
    4: ["而让它得以传播开来的，正是这一点：HDR10+ 就是 HDR10，再加一层。",
        "在动态元数据之下，是同一幅 PQ 画面，带着和以往一样的静态元数据。",
        "只懂 HDR10 的显示设备根本看不到这额外的一层。",
        "它读取静态数字，像以往一样做色调映射——同一份流在较旧的屏幕上也能正确播放。",
        "懂 HDR10+ 的显示设备也会读取这一层，并在每个场景重新规划。",
        "画面本身什么都没变。",
        "变的是计划中有多少随它一起传输：一份描述管整部影片，还是每次剪辑一份新的。",
        "还剩一个动态元数据系统——那个比这一切都来得更早的，也是那个不开放的。",
        "那就是下一集。"],
}

LANG_NAME = {"en": "English", "fr": "Français", "es": "Español",
             "it": "Italiano", "pa": "ਪੰਜਾਬੀ",
             "pt-br": "Português (Brasil)",
             "pt-pt": "Português (Portugal)", "zh": "简体中文"}

def ts(sec):
    h = int(sec // 3600); m = int(sec // 60) % 60
    s = int(sec) % 60; ms = int(round((sec - int(sec)) * 1000))
    if ms == 1000:
        s += 1; ms = 0
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def _probe(path):
    import subprocess
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True)
    return float(out.stdout.strip())

def write_srt(path, beats, shift=0.0, zh=False):
    with open(os.path.join(HERE, "timings.json")) as f:
        tim = json.load(f)
    cues = []
    base = 0.0
    for b in (1, 2, 3, 4):
        sents = [(s["start"], s["end"] - s["start"])
                 for s in tim["beats"][b - 1]["sentences"]]
        texts = beats[b]
        assert len(texts) == len(sents), (b, len(texts), len(sents))
        for (w0, dur), text in zip(sents, texts):
            start = base + w0
            words = list(text) if zh else text.split()
            weights = [1] * len(words)
            total_w = sum(weights)
            maxc = 16 if zh else 12
            chunks, cur, curw = [], [], 0
            for w, wt in zip(words, weights):
                if cur and curw + wt > maxc:
                    chunks.append(cur); cur, curw = [], 0
                cur.append(w); curw += wt
            if cur:
                chunks.append(cur)
            acc = 0
            for ch in chunks:
                cw = sum(weights[acc:acc + len(ch)])
                cs = start + dur * acc / total_w
                ce = start + dur * (acc + len(ch)) / total_w
                cues.append((cs, ce, ("" if zh else " ").join(ch)))
                acc += len(ch)
        base += _probe(os.path.join(HERE, "audio-umbrella",
                                     f"beat{b}.mp3")) / panels.SPEED \
            + panels.TAIL_PAD.get(b, 0.0)
    lines = []
    for i, (s, e, text) in enumerate(cues, 1):
        lines.append(f"{i}\n{ts(s + shift)} --> {ts(e + shift)}\n"
                     f"{text}\n")
    with open(path, "w") as f:
        f.write("\n".join(lines))
    return len(cues)

def write_script(lang, beats):
    lines = [f"# {TITLE} — {LANG_NAME[lang]}",
             "",
             "Machine-draft subtitles text (sentence-aligned with the "
             "English narration). The recorded narration is English "
             "only; these are the published subtitle tracks.",
             ""]
    for b in (1, 2, 3, 4):
        lines.append(f"## Beat {b} — {panels.TITLES[b - 1]}")
        lines.append("")
        for s in beats[b]:
            lines.append(s)
            lines.append("")
    with open(os.path.join(HERE, f"script.{lang}.md"), "w") as f:
        f.write("\n".join(lines))

def main():
    os.makedirs(os.path.join(HERE, "subtitles"), exist_ok=True)
    counts = {}
    write_script("en", EN)
    counts["en"] = write_srt(os.path.join(
        HERE, "subtitles", "ep18-hdr10-hdr10plus.en.srt"), EN)
    write_srt(os.path.join(HERE, "subtitles", "hdr10.en.studio.srt"),
              EN, shift=INTRO)
    for lang, beats in TRANS.items():
        write_script(lang, beats)
        counts[lang] = write_srt(os.path.join(
            HERE, "subtitles", f"ep18-hdr10-hdr10plus.{lang}.srt"),
            beats, zh=(lang == "zh"))
        write_srt(os.path.join(
            HERE, "subtitles", f"hdr10.{lang}.studio.srt"),
            beats, shift=INTRO, zh=(lang == "zh"))
    print("cue counts:", counts)

if __name__ == "__main__":
    main()
