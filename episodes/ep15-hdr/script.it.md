# Episode 12 — What is HDR? (High Dynamic Range) — script (Italiano)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — High Dynamic Range
"Che cos'è l'HDR? Il video ad alta gamma dinamica non è un solo trucco. È un pacchetto. Nuove funzioni di trasferimento, PQ o HLG, sostituiscono la vecchia curva gamma. Il gamut dei colori si allarga, fino a Rec.2020. E la profondità di colore cresce a dieci o dodici bit, così l'intervallo più grande non si sfalda in bande. Tutto quel pacchetto è ciò che Rec.2100 standardizza, e l'episodio dieci scompone quello standard."

## Beat 2 — Wide Color Gamut
"Partiamo dal colore. Misura un gamut rispetto a ogni colore che un umano può vedere, il diagramma CIE 1931, e i divari sono netti. Rec.2020 copre il settantacinque virgola otto per cento di tutti i colori visibili. DCI-P3 copre il cinquantatré virgola sei per cento. Rec.709, il vecchio standard SDR, copre solo il trentacinque virgola nove per cento. Un gamut più ampio allunga di più gli stessi bit — ecco perché la consegna HDR usa dieci o dodici bit, e perché formati di produzione come ACES memorizzano l'immagine come float a sedici bit in mezza precisione, per mantenere i gradienti lisci. E ACES, il sistema di codifica dell'Academy, è stato creato esattamente per questo lavoro."

## Beat 3 — Transfer: PQ/HLG
"Ora la funzione di trasferimento. PQ, il Perceptual Quantizer, pubblicato come SMPTE ST 2084, sostituisce completamente il gamma. I suoi valori, da zero a uno, corrispondono a zero a diecimila candele per metro quadrato: diecimila nit. È costruito attorno a come percepiamo davvero il banding. Dodici bit di PQ non mostrano alcun banding visibile, dove una semplice curva di potenza allungata allo stesso intervallo ne richiederebbe quindici. PQ è il motore dentro HDR10, HDR10+ e Dolby Vision."

## Beat 4 — HLG
"HLG, Hybrid Log-Gamma, prende un'altra strada. È stato sviluppato congiuntamente da BBC e NHK. Nelle ombre si comporta come la familiare curva gamma. Nelle alte luci passa a una curva logaritmica, da cui viene il suo nome ibrido. Poiché la sua metà d'ombra segue la familiare curva gamma, HLG è retrocompatibile: uno schermo SDR che può gestire il contenitore Rec. 2020 può comunque mostrare un'immagine guardabile. Il formato HLG stesso abbina i primari BT.2020 a una profondità di dieci bit."

## Beat 5 — HDR10 / HDR10+
"Una luminosità così estrema ha bisogno di istruzioni. HDR10 trasporta metadati statici: una sola descrizione per l'intero film. ST 2086 registra il volume di colore dello schermo di mastering, mentre MaxCLL e MaxFALL registrano il pixel più luminoso e il fotogramma medio più luminoso. Utile, ma fisso. HDR10+ rende quei metadati dinamici: si aggiornano scena per scena, o persino fotogramma per fotogramma, così ogni schermo fa la mappatura tonale con l'immagine completa, non con una media indovinata."

## Beat 6 — Dolby Vision
"Dolby Vision è arrivato per primo. Lanciato nel duemilaquattordici, è stato il primo formato HDR disponibile. Usa anch'esso metadati dinamici, regolando l'immagine inquadratura per inquadratura o fotogramma per fotogramma, in base a ciò che il tuo schermo può davvero fare. Alcuni profili consegnano due strati: uno strato base, più uno strato di miglioramento che ricostruisce sopra l'immagine a piena qualità. E i suoi schermi di mastering devono coprire almeno il novantanove per cento di DCI-P3. L'HDR, alla fine, è intervallo, colore e istruzioni, che lavorano insieme."
