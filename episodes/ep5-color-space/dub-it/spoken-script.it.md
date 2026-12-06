# Episode 5 — What is a Color Space? — spoken script (Italiano, dub)

Voice: Affectionate Suitcase (avocado_v2:vd2_r8_rep1k_0447_v068_28k_g5k), Italian audition #1, picked
by delegation from the owner (Nov 30, 2026 — see
ep1-intro/dub-it/casting-it.md). Adapted from script.it.md to spoken
form, following the dub-fr/dub-es conventions exactly: acronyms as
spaced letter names, em dashes turned into colons/commas, digits
written as words.
Seven beats, aligned 1:1 with the English audio-umbrella beat1–beat7
files. D65 / D50 spoken as "D sessantacinque" / "D cinquanta",
mirroring the dub-es convention; "O E T F", "E O T F", "O O T F" as
spaced letter names.

## Beat 1 — Model vs space
"Un modello di colore è solo un'idea: un modo per scrivere un colore come una tupla di numeri. Tre numeri per R G B. Ma i numeri da soli non dicono a uno schermo cosa mostrare. Uno spazio colore fissa quel modello. Definisce i primari esatti, e il bianco esatto, così che gli stessi numeri significhino lo stesso colore su un dispositivo reale, ogni volta. Alcuni spazi sono persino fisici: un libro di campioni stampati, ciascuno con un nome e un numero, che abbini a occhio."

## Beat 2 — Color Gamut
"Una volta definito uno spazio, può raggiungere solo alcuni colori, non tutti. Quell'insieme raggiungibile è il suo gamut. Per un sistema a tre primari, disegniamo il gamut come un triangolo. Ogni punto dentro il triangolo è un colore che lo spazio può riprodurre, mescolando i suoi tre primari in quantità diverse. Ogni punto fuori è irraggiungibile. Due coordinate bastano per localizzare qualsiasi colore contenuto nel triangolo: la sua x e la sua y sul diagramma."

## Beat 3 — The chromaticity diagram
"Ora incontra la mappa sotto ogni gamut: il diagramma di cromaticità. Ogni colore che un occhio umano può vedere ha il suo posto su di esso, fissato da due coordinate: la sua x e la sua y. Tracciali tutti, e riempiono quella strana forma a corno da scarpe. Il suo bordo curvo è il luogo spettrale: luce spettrale pura, una lunghezza d'onda alla volta. Il bordo dritto è la linea dei viola: le due estremità mescolate, che nessuna singola lunghezza d'onda può produrre. Ogni triangolo di gamut vive dentro questo corno da scarpe, e nessuno potrà mai riempirlo."

## Beat 4 — Primary Colors
"I primari sono gli ingredienti: le tre luci, o coloranti, da cui si mescola tutto il resto. Cambia un primario, e cambi l'intero triangolo. S R G B e Adobe R G B usano lo stesso modello R G B, e condividono i primari rosso e blu. Ma Adobe R G B sceglie un primario verde più verde, più saturo. Quell'unico angolo si allunga verso l'esterno, il triangolo cresce, e lo spazio può riprodurre verdi e ciani vividi che S R G B semplicemente non può raggiungere."

## Beat 5 — Remapping is geometry
"Spostare un colore da uno spazio colore a un altro suona astratto, ma immaginalo come geometria. Un colore è un punto in uno spazio tridimensionale, e un gamut è un volume: in un diagramma di cromaticità, la sua ombra è un triangolo. La rimappatura solleva l'intero volume e lo trasporta nel nuovo spazio: allungato, ruotato, deformato. Tra due spazi R G B, quel movimento è una matrice tre per tre. I punti che cadono fuori dal nuovo volume non hanno casa: vengono tagliati, o ricompressi all'interno. E c'è un problema quando il nuovo gamut è più grande. I tuoi valori di codice sono una griglia: a otto bit, duecentocinquantasei passi per asse. Distendi quella griglia su un volume più grande, e ogni passo copre più colore. I colori dello spazio più piccolo finiscono per usare solo una frazione dei codici: effettivamente meno bit per colore, una quantizzazione più grossolana, un banding più vicino di quanto pensi. Ecco perché le conversioni verso un gamut ampio appartengono ai sedici bit, o alla virgola mobile."

## Beat 6 — White points: white is a definition
"Il bianco sembra ovvio, finché non devi definirlo. In uno spazio colore, il bianco è un punto scelto, non un fatto della natura. D sessantacinque significa un bianco come la luce diurna media, a seimilacinquecento kelvin. D cinquanta è più caldo, a cinquemila kelvin. Quei numeri sono temperature di colore: il colore di un corpo nero riscaldato fino a brillare. Scegli la luce diurna come bianco, poi correggi una foto scattata sotto una luce interna arancione, e l'intera immagine ti combatte. Bianco sbagliato, colori sbagliati."

## Beat 7 — Transfer function
"Infine, uno spazio ha bisogno di una funzione di trasferimento: come la luce diventa un segnale, e viceversa. Nella fotocamera, l'O E T F, la funzione di trasferimento optoelettronica, trasforma la luce della scena in un segnale immagine. Nello schermo, l'E O T F fa l'inverso, trasformando il segnale di nuovo in luce. Unisci le due e ottieni l'O O T F, dalla luce della scena alla luce visualizzata, di solito non lineare per progetto. La prossima volta, approfondiremo le funzioni di trasferimento."
