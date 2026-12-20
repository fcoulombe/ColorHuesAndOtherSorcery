# Episode 21 — What is H.273 / CICP? (Italiano)

> Machine-drafted translation (Dec 8, 2026) — native-speaker review recommended before publishing.

## Beat 1 — Il problema dell'etichetta
"Finora ogni episodio ha parlato di significato. I primari dicono cosa sono i colori. Una funzione di trasferimento dice come la luce è diventata numeri. Una matrice dice come quei numeri si mescolano. Ma un'immagine che viaggia — un file video, uno stream, una foto — è solo numeri in una scatola. Niente nella scatola dice quali primari, quale curva, quale matrice. L'episodio scorso ha mostrato il display informato in diretta, allo swapchain. I file non possono negoziare. Quindi il significato va scritto una volta, in una forma che ogni lettore sulla terra legga allo stesso modo. Quella forma è un dizionario di numeri, e si chiama H.273 — CICP. Indovina male, e l'immagine viene riprodotta comunque. Viene solo riprodotta male: il rosso sbagliato, la luminosità sbagliata, e nessun errore da nessuna parte. I numeri erano a posto. Mancava l'etichetta."

## Beat 2 — Tre numeri
"H.273 non è affatto un modo per creare immagini: è il dizionario per etichettarle. Assegna un numero a ogni scelta di colore — tre numeri che viaggiano insieme. Il primo nomina i primari: 1 è BT.709, 9 è BT.2020, 12 è Display P3. Il secondo nomina il trasferimento: 13 è sRGB, 16 è PQ, 18 è HLG. Il terzo nomina la matrice: 1 per BT.709, 9 per BT.2020 — e 0 quando non c'è nessuna matrice, semplice RGB. Mettili insieme e un'intera pipeline del colore sta in tre cifre. 9, 16, 9 è HDR10. 1, 13, 0 è sRGB."

## Beat 3 — Dove viaggiano i numeri
"Quei tre numeri viaggiano dentro lo stream e il file. In H.264 e H.265 stanno nel VUI, le informazioni di usabilità video nascoste nell'intestazione dello stream. In un MP4 stanno nel box colr, nella forma chiamata nclx. AV1 li porta nella sua configurazione colore, e persino un PNG può portarli ora, in un chunk chiamato cICP. Un quarto valore li accompagna: un flag per la gamma completa o limitata, perché gli stessi numeri possono coprire l'intera scala o restare al suo interno. E poi c'è il valore che causa tutti i guai: 2. In tutte e tre le tabelle, 2 significa non specificato. Nessuna etichetta."

## Beat 4 — Quando l'etichetta è sbagliata
"Non specificato è dove le immagini vanno a essere fraintese. Un lettore senza etichetta fa quello che i lettori hanno sempre fatto: indovina in base alla dimensione — BT.601 per la definizione standard, BT.709 per l'alta definizione. Mostragli numeri BT.2020 e li riproduce comunque — attraverso i primari sbagliati, la curva sbagliata, la matrice sbagliata. L'HDR arriva piatto e slavato. Il colore saturo cade smorzato. Niente si rompe. L'immagine è solo silenziosamente sbagliata, e il file non può difendersi. Ecco perché contano tre piccoli numeri. Non convertono niente — la lezione dello swapchain, un livello più sotto. Testimoniano. 9, 16, 9: questo è ciò che sono. Riproducimi come dovevo apparire."
