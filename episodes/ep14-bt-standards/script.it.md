# Episode 14 — What is ITU Recommendations BT Standards? — script (Italiano)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — ITU-R Recommendations
"Questi standard hanno un autore, e vale la pena conoscerlo per primo. L'ITU è l'Unione Internazionale delle Telecomunicazioni, l'agenzia delle Nazioni Unite per le tecnologie della comunicazione. Il suo settore delle radiocomunicazioni, l'ITU-R, pubblica le Raccomandazioni: documenti formali, ciascuno con una serie e un numero, che definiscono come la radiodiffusione dovrebbe funzionare. La serie BT è la serie della televisione. Rec.709, la Raccomandazione BT.709, è il documento che ha fissato i colori dell'HDTV. Rec.2020 è il suo successore per l'ultra alta definizione, con una gamma molto più ampia. Quindi un numero BT non è uno spazio colore di per sé: è l'indirizzo del documento che ne definisce uno. E questi documenti non sono suggerimenti vaghi: fissano i numeri su cui tutti devono concordare, così che un programma realizzato ovunque si riproduca correttamente ovunque."

## Beat 2 — One picture: the triangle
"Ogni standard qui può essere disegnato come un'unica immagine. Prendi la mappa di tutti i colori visibili: il diagramma di cromaticità. Uno standard sceglie tre primari, un rosso, un verde e un blu, e li unisce in un triangolo. Quel triangolo è la gamma: tutti i colori che il sistema può riprodurre vivono al suo interno. E una cosa non cambia mai: il punto bianco, D65, il bianco della luce del giorno, seduto nel mezzo. Gli standard differiscono perché i loro triangoli differiscono."

## Beat 3 — Rec.601 and Rec.709
"Ma uno standard è più del suo triangolo: ogni documento è un pacchetto completo. Fissa i primari e il punto di bianco, e anche la risoluzione, le frequenze dei fotogrammi, la scansione, la profondità di bit e il modo in cui i colori diventano numeri. Rec.601, del 1982, ha trasformato la televisione analogica in video digitale: 720 campioni per riga, 486 o 576 righe, interlacciato, 25 fotogrammi al secondo o poco meno di 30. Rec.709, negli anni Novanta, lo ha ricostruito per l'alta definizione: 1920 per 1080, in 16:9, progressivo, frequenze dei fotogrammi da 24 a 60. Il suo triangolo cresce leggermente, sullo stesso D65. E la svolta: sRGB usa esattamente gli stessi primari e lo stesso punto di bianco, quindi i colori HD sono anche i colori del web."

## Beat 4 — Rec.2020 and Rec.2100
"Rec.2020, del 2012, porta il pacchetto all'ultra alta definizione: immagini 4K e 8K, solo progressivo, 10 o 12 bit di profondità, frequenze dei fotogrammi fino a 120. E il triangolo fa un balzo: i suoi tre primari siedono sul bordo stesso della mappa visibile, singole lunghezze d'onda di colore puro. Rec.2100, del 2016, mantiene quella gamma ampia e quell'intervallo di frequenze, e cambia l'unica cosa rimasta: il modo in cui la luminosità viene codificata. Fuori la vecchia curva gamma; dentro PQ e HLG, due funzioni di trasferimento costruite per l'alta gamma dinamica. Questa è la televisione HDR, e lo schema è il punto: ogni generazione mantiene la forma del pacchetto e allarga ogni numero che contiene."

## Beat 5 — BT.1886 — the SDR display curve
"Un pezzo che Rec.709 aveva lasciato aperto: cosa fa il display stesso con il segnale. BT.1886, del 2011, ha colmato quel vuoto: è la curva di visualizzazione di riferimento per la gamma dinamica standard. All'incirca un gamma di 2,4, con un piccolo scostamento sul nero: la risposta dei vecchi monitor da studio CRT, messa per iscritto perché ogni schermo punti allo stesso obiettivo. Non dice nulla sul colore: puramente come la luminosità in entrata diventa luminosità in uscita."

## Beat 6 — H.273 / CICP — code points
"L'ultimo documento non è un modo per creare immagini: è il dizionario per etichettarle. H.273, noto come CICP, assegna un numero a ogni scelta di colore: quali primari, quale trasferimento, quale matrice. Quei tre numeri viaggiano dentro il flusso e il file, in H.264, in H.265 e nei codec che sono seguiti. Così un lettore sa se i numeri significano 601, 709 o 2020, e mostra l'immagine come doveva apparire."
