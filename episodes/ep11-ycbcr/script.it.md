# Episode 9 — What is Y'CbCr / YUV? — script (Italiano)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"L'RGB memorizza la luminosità tre volte, una per ogni canale. Per il video, è uno spreco. Y′CbCr è una famiglia di spazi colore usati nelle pipeline video e fotografiche, in JPEG, MPEG, DVB e Blu-ray. Separa la luminosità dal colore, in un canale di luminosità e due canali di colore. Una volta separati, il colore può essere memorizzato a minor costo, e l'immagine resta corretta."

## Beat 2 — Luma vs luminance
"Quel canale di luminosità si chiama luma, e l'apice conta. Y primo non è Y. La Y semplice è la luminanza, una misura lineare della luce. Y primo è una luminosità codificata in gamma, calcolata da un RGB corretto in gamma. Nel BT.601, è una somma pesata: zero virgola due nove nove per il rosso, più zero virgola cinque otto sette per il verde, più zero virgola uno uno quattro per il blu. Cb è il segnale di differenza del blu, e Cr è il segnale di differenza del rosso. Il verde non viene mai memorizzato. Torna per sottrazione."

## Beat 3 — Conversion sRGB to Y'CbCr
"Quindi la conversione è solo una matrice. Moltiplica il pixel RGB per una matrice tre per tre, e ne escono Y′, Cb e Cr. La prima riga contiene quei pesi di luma: zero virgola due nove nove, zero virgola cinque otto sette, zero virgola uno uno quattro. Le altre righe mescolano i canali nei due segnali di differenza. Il ritorno usa la matrice inversa. Ma i coefficienti vengono dai primari dello standard, sei zero uno, sette zero nove o duemilaventi. Decodifica con quello sbagliato, e ogni colore si sposta."

## Beat 4 — Range — full vs TV
"Poi, l'intervallo. Nell'intervallo limitato, detto anche intervallo TV, la luma a otto bit usa solo i valori di codice da sedici a duecentotrentacinque, e la croma da sedici a duecentoquaranta. I valori sotto e sopra sono il margine superiore e inferiore, una convenzione dell'era broadcast che lasciava spazio al superamento. L'intervallo completo usa tutto, da zero a duecentocinquantacinque. Se un lettore legge il limitato come completo, o il contrario, l'immagine sembra sbiadita, o le sue ombre si schiacciano sul nero."

## Beat 5 — Chroma subsampling
"Qui avviene il vero risparmio: il sottocampionamento della croma. I tuoi occhi risolvono i dettagli di luminosità molto meglio dei dettagli di colore, quindi il colore può essere campionato a una risoluzione più bassa della luma. La notazione conta i campioni in un blocco di quattro per due. Il 4:4:4 mantiene il colore completo a ogni pixel. Il 4:2:2 mantiene metà della risoluzione orizzontale del colore. Il 4:2:0 mantiene solo un quarto dei campioni di colore. Ma il rapporto non dice dove si trova il campione conservato. Nel video, si trova sul bordo sinistro del suo blocco, a metà altezza. In un'immagine fissa JPEG, si trova esattamente al centro. Mezzo campione di distanza. Ricostruisci l'immagine con la posizione sbagliata, e il colore si sposta dai bordi a cui appartiene. È il fringing cromatico. I bordi restano nitidi, perché la luma non scende mai."

## Beat 6 — Plane layout
"Infine, come viene memorizzato. Nei formati packed, tutti i componenti stanno insieme in un unico array, pixel dopo pixel. Nei formati planar, ogni componente ha il suo array: tutta la luma prima, poi tutta la croma. Lo YUV420 planar è il layout video più comune di tutti. Rigorosamente, YUV significa la vecchia codifica analogica PAL. Lo Y′CbCr digitale viene chiamato YUV comunque, e i codici FourCC esistono per eliminare quell'ambiguità."
