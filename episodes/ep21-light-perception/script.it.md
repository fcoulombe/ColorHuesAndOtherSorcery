# Episode 13 — Light and Perception — script (Italiano)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — The Human Visual System
"Tutto ciò che vedi inizia come luce, e il tuo sistema visivo la trasforma in un'immagine del mondo. Funziona in due metà. La metà ottica, la cornea e il cristallino, raccoglie la luce e la mette a fuoco dentro l'occhio. La metà neurale, la retina e la corteccia visiva, rileva quella luce, la converte in segnali e li interpreta, costruendo un modello mentale di tutto ciò che ti circonda."

## Beat 2 — Rods — night vision
"Dentro la retina ci sono due tipi di fotorecettori. Il primo è il bastoncello. I bastoncelli gestiscono la visione scotopica: vedere in poca luce e di notte. Sono estremamente sensibili, captano il movimento e coprono la tua consapevolezza periferica, il movimento ai margini della vista. Ma i bastoncelli riportano solo la luminosità. Di notte il mondo ha ancora forma e movimento, ma non ha colore."

## Beat 3 — Cones — daylight detail
"I coni sono il secondo fotorecettore, e fanno il lavoro opposto. Gestiscono la visione fotopica: vedere in piena luce, con alta acutezza spaziale e dettagli nitidi. I coni sono di tre tipi, divisi per lunghezza d'onda. I coni L rispondono alle lunghezze d'onda lunghe, l'estremità rossa. I coni M alle lunghezze d'onda medie, i verdi. I coni S alle lunghezze d'onda corte, i blu. Tre canali sovrapposti: questa è la tricromia, la base del colore umano."

## Beat 4 — LMS — your input color space
"Metti insieme le tre risposte dei coni e ottieni uno spazio colore: LMS. Ogni colore che hai mai visto è arrivato come tre numeri, quanto fortemente ha risposto ciascuno dei tuoi coni L, M e S. Ma non immaginare un tipo di cono per canale RGB: non funziona così. I coni L e M si sovrappongono in larga misura, e nessun primario parla a un solo tipo di cono. Quello che RGB ti dà è il controllo: mescola i tre primari e puoi comporre quasi qualsiasi risposta LMS tu voglia. Ogni fase di una pipeline grafica parla il suo spazio colore. Per il sistema visivo alla fine di quella pipeline, LMS è lo spazio colore in ingresso."

## Beat 5 — Light
"Allora, cos'è la luce stessa? La luce visibile è radiazione elettromagnetica che il tuo occhio può percepire, niente di più. È una sottile fetta dello spettro elettromagnetico, lunghezze d'onda da circa quattrocento a settecento nanometri. Da un lato c'è l'infrarosso, lunghezze d'onda più lunghe, frequenze più basse. Dall'altro, l'ultravioletto, più corte e più alte. Tutto ciò che hai mai visto vive dentro quella banda stretta."

## Beat 6 — Color Temperature
"Una luce ha un colore, e la temperatura di colore lo nomina. Immagina un corpo nero ideale, opaco e non riflettente, e riscaldalo. Si illumina, e il colore del bagliore dipende solo dalla sua temperatura. Abbina una luce al corpo nero il cui bagliore appare uguale, e quella temperatura, in kelvin, è la sua temperatura di colore. Riscaldalo di più e il bagliore si sposta, dal rosso, attraverso il bianco, verso il blu."

## Beat 7 — Contrast
"Infine, il contrasto: la differenza di luminanza, o di colore, che permette a un oggetto di distinguersi dallo sfondo. Ed ecco il fatto chiave. La tua vista è molto più sensibile alle differenze relative che alla luminanza assoluta. Raddoppia la luce in una stanza, e la scena sembra quasi invariata. L'aspetto resta stabile attraverso enormi cambiamenti di illuminazione, perché il tuo sistema visivo legge rapporti, non quantità grezze."
