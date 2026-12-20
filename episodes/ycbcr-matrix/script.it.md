# Episode 12 — What is YCbCr matrix? — script (Italiano)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — The conversion is a matrix
"L'ultima volta, abbiamo diviso l'immagine: un canale di luminosità e due canali di colore che portano solo le differenze. Ma come si calcola davvero Y′CbCr da un pixel RGB? Moltiplichi il pixel per una matrice: tre formule, una per ogni uscita. Quella in alto somma i tre canali in proporzione, e questo dà la luma. Le altre due prendono un canale, sottraggono la luma e scalano ciò che resta: il blu meno la luminosità dà Cb, il rosso meno la luminosità dà Cr. Due costanti dei primari dello standard fissano ogni numero della griglia. Per il sei zero uno, si presenta così. Nove numeri: è tutta la conversione."

## Beat 2 — Conversion sRGB to Y'CbCr
"Parti dalla prima riga, perché è quella che ha scritto il tuo occhio. I pesi sono zero virgola due nove nove per il rosso, zero virgola cinque otto sette per il verde e zero virgola uno uno quattro per il blu. Non sono arbitrari: seguono la sensibilità dell'occhio. Il verde domina perché la visione umana è più sensibile al verde. Il blu si registra appena, quindi riceve la parte più piccola. Somma i canali pesati, e ottieni la luma. Quindi la conversione è solo una matrice. Moltiplica il pixel RGB per una matrice tre per tre, e ne escono Y′, Cb e Cr. La prima riga contiene quei pesi di luma: zero virgola due nove nove, zero virgola cinque otto sette, zero virgola uno uno quattro. Le altre righe mescolano i canali nei due segnali di differenza. Il ritorno usa la matrice inversa. Ma i coefficienti vengono dai primari dello standard, sei zero uno, sette zero nove o duemilaventi. Decodifica con quello sbagliato, e ogni colore si sposta."

## Beat 3 — Range — full vs TV
"Poi, l'intervallo. Nell'intervallo limitato, detto anche intervallo TV, la luma a otto bit usa solo i valori di codice da sedici a duecentotrentacinque, e la croma da sedici a duecentoquaranta. I valori sotto e sopra sono il margine superiore e inferiore, una convenzione dell'era broadcast che lasciava spazio al superamento. L'intervallo completo usa tutto, da zero a duecentocinquantacinque. Se un lettore legge il limitato come completo, o il contrario, l'immagine sembra sbiadita, o le sue ombre si schiacciano sul nero."

## Beat 4 — Chroma subsampling
"Qui avviene il vero risparmio: il sottocampionamento della croma. I tuoi occhi risolvono i dettagli di luminosità molto meglio dei dettagli di colore, quindi il colore può essere campionato a una risoluzione più bassa della luma. La notazione conta i campioni in un blocco di quattro per due. Il 4:4:4 mantiene il colore completo a ogni pixel. Il 4:2:2 mantiene metà della risoluzione orizzontale del colore. Il 4:2:0 mantiene solo un quarto dei campioni di colore. Ma il rapporto non dice dove si trova il campione conservato. Nel video, si trova sul bordo sinistro del suo blocco, a metà altezza. In un'immagine fissa JPEG, si trova esattamente al centro. Mezzo campione di distanza. Ricostruisci l'immagine con la posizione sbagliata, e il colore si sposta dai bordi a cui appartiene. È il fringing cromatico. I bordi restano nitidi, perché la luma non scende mai."

## Beat 5 — Plane layout
"Infine, come viene memorizzato. Nei formati packed, tutti i componenti stanno insieme in un unico array, pixel dopo pixel. Nei formati planar, ogni componente ha il suo array: tutta la luma prima, poi tutta la croma. Lo YUV420 planar è il layout video più comune di tutti. Rigorosamente, YUV significa la vecchia codifica analogica PAL. Lo Y′CbCr digitale viene chiamato YUV comunque, e i codici FourCC esistono per eliminare quell'ambiguità."
