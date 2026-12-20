# Episode 11 — What is YCbCr? — script (Italiano)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"L'RGB memorizza la luminosità tre volte, una per ogni canale. Per il video, è uno spreco. Y′CbCr è una famiglia di spazi colore usati nelle pipeline video e fotografiche, in JPEG, MPEG, DVB e Blu-ray. Separa la luminosità dal colore, in un canale di luminosità e due canali di colore. Una volta separati, il colore può essere memorizzato a minor costo, e l'immagine resta corretta."

## Beat 2 — Television roots
"Y′CbCr non è stato inventato per i computer. È stato inventato per la televisione, e la televisione aveva un problema. Milioni di apparecchi in bianco e nero erano già nelle case, e le nuove trasmissioni a colori dovevano comunque funzionare su di essi. Così gli ingegneri hanno diviso l'immagine in due: un segnale che portava solo la luminosità, che i vecchi apparecchi potevano mostrare, e un secondo segnale, molto più stretto, che portava solo il colore. Le onde radio erano preziose, e l'occhio tiene molto più ai dettagli di luminosità che ai dettagli di colore, quindi il colore ha avuto gli scarti. Il PAL ha chiamato la sua divisione YUV. L'NTSC ha chiamato la sua YIQ. Quando il video è diventato digitale, quella stessa divisione è stata digitalizzata. Quello è Y′CbCr."

## Beat 3 — The remap is the saving
"Allora, perché questa rimappatura permette un simile risparmio? In RGB, i tre canali sono fortemente correlati: quasi tutto ciò che dice il verde, il rosso e il blu lo stanno già dicendo. La luminosità viene memorizzata tre volte, e quella ripetizione è la ridondanza. La rimappatura spende i bit in modo diseguale. La luminosità viene concentrata nella Y primo, una sola volta, a piena precisione, e Cb e Cr portano solo ciò che resta: le differenze di colore. È nel dettaglio del colore che si nasconde il risparmio. L'occhio non può separare il dettaglio fine del colore, né gli angoli estremi saturi su cui l'RGB spendeva i suoi codici. Riconverti in RGB, e il viaggio di andata e ritorno mostra il suo costo in un solo punto: i bordi tra i colori. Ventiquattro bit per pixel diventano circa dodici. La prossima volta, smonteremo la conversione stessa."
