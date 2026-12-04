# Episode 11 — What is YCbCr? — script (Italiano)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"L'RGB memorizza la luminosità tre volte, una per ogni canale. Per il video, è uno spreco. Y′CbCr è una famiglia di spazi colore usati nelle pipeline video e fotografiche, in JPEG, MPEG, DVB e Blu-ray. Separa la luminosità dal colore, in un canale di luminosità e due canali di colore. Una volta separati, il colore può essere memorizzato a minor costo, e l'immagine resta corretta."

## Beat 2 — Television roots
"Y′CbCr non è stato inventato per i computer. È stato inventato per la televisione, e la televisione aveva un problema. Milioni di apparecchi in bianco e nero erano già nelle case, e le nuove trasmissioni a colori dovevano comunque funzionare su di essi. Così gli ingegneri hanno diviso l'immagine in due: un segnale che portava solo la luminosità, che i vecchi apparecchi potevano mostrare, e un secondo segnale, molto più stretto, che portava solo il colore. Le onde radio erano preziose, e l'occhio tiene molto più ai dettagli di luminosità che ai dettagli di colore, quindi il colore ha avuto gli scarti. Il PAL ha chiamato la sua divisione YUV. L'NTSC ha chiamato la sua YIQ. Quando il video è diventato digitale, quella stessa divisione è stata digitalizzata. Quello è Y′CbCr."

## Beat 3 — Luma vs luminance
"Quel canale di luminosità si chiama luma, e l'apice conta. Y primo non è Y. La Y semplice è la luminanza, una misura lineare della luce. Y primo è una luminosità codificata in gamma, calcolata da un RGB corretto in gamma. Nel BT.601, è una somma pesata: zero virgola due nove nove per il rosso, più zero virgola cinque otto sette per il verde, più zero virgola uno uno quattro per il blu. Cb è il segnale di differenza del blu, e Cr è il segnale di differenza del rosso. Il verde non viene mai memorizzato. Torna per sottrazione."
