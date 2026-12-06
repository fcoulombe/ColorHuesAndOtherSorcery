# Episode 11 — What is DCI-P3? — script (Italiano)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — Pointer's gamut
"Questo episodio parla di P3 — l'ampio triangolo in cui i film vengono confezionati. Ma perché quel triangolo ha esattamente quella dimensione? Non è stato scelto a caso. Nel 1980, Michael Pointer misurò i colori che le superfici reali riflettono — vernici, tessuti, pelle, foglie — sotto una luce diffusa. Quell'insieme misurato, il gamut di Pointer, riempie il 47,9% del diagramma xy CIE 1931. E da allora è il metro con cui ogni spazio colore viene valutato: quanto del gamut di Pointer può coprire il tuo triangolo? sRGB ne copre il 69,4%. P3 ne copre l'86,9%. Rec. 2020 ne copre il 99,9%. Così, quando questo episodio chiama P3 il metro di misura del gamut ampio, si appoggia su una misura."

## Beat 2 — DCI-P3
"DCI-P3 è un gamut di colori nato nel cinema. È stato introdotto nel 2005 da Digital Cinema Initiatives, come parte della specifica DCDM che definisce come i film vengono confezionati per la distribuzione nelle sale. Sul diagramma di cromaticità, il suo triangolo arriva ben oltre sRGB."

## Beat 3 — Display P3
"Display P3 prende gli stessi primari e li reimpacchetta come un normale spazio di visualizzazione RGB. Il punto di bianco passa a D65, il bianco standard degli schermi di tutti i giorni, e la curva di trasferimento è la familiare curva sRGB. Apple lo ha introdotto nel 2015, su iMac e iPhone, ed è descritto nel documento SMPTE EG 432-1. Quando un telefono o un monitor vanta P3 oggi, è di questo P3 che parla."

## Beat 4 — Same triangle, different white
"Disegna entrambi gli spazi, e i due triangoli si sovrappongono esattamente — stessi primari, stesso contorno. Le vere differenze si nascondono nei dettagli. Primo, il punto di bianco. DCI-P3 punta a uno speciale bianco da sala, nettamente più verde della luce diurna, mentre Display P3 usa il semplice D65. Secondo, il trasferimento. La versione cinematografica è una gamma pura di 2,6, masterizzata per una sala buia a 48 candele per metro quadrato, e i film viaggiano in un DCP come X′Y′Z′ a 12 bit. Display P3 funziona alla normale luminosità di uno schermo, con la curva sRGB. Confondi i due — correggi il colore in uno, mostralo come l'altro — e i bianchi slittano, e i mezzitoni cambiano contrasto. È lo stesso P3, e non è la stessa immagine."

## Beat 5 — The wide-gamut yardstick
"E hai già incontrato P3 in questa serie, come metro di misura del gamut ampio. Si colloca tra i due triangoli che già conosci: un bel passo più ampio di sRGB, e ancora ben dentro Rec. 2020. Quando qualcosa vanta colori ampi, P3 è l'asticella con cui viene misurato."
