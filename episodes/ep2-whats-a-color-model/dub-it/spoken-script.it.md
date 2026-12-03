# Episode 2 — What is a Color Model? — spoken script (Italiano, dub)

Voice: Affectionate Suitcase (avocado_v2:vd2_r8_rep1k_0447_v068_28k_g5k), Italian audition #1, picked
by delegation from the owner (Nov 30, 2026 — see
ep1-intro/dub-it/casting-it.md). Adapted from script.it.md to spoken
form, following the dub-fr/dub-es conventions exactly: acronyms as
spaced letter names, em dashes turned into colons/commas, digits
written as words.
Six chapters, aligned 1:1 with the English audio-umbrella ch1–ch6 files.
"Y C b C r" follows the dub-fr spelling, ASR-verified to read as the
acronym name.

## Chapter 1 — A color model is math
"Un modello di colore è un modo matematico di scrivere un colore. Invece di indicare un colore, lo descrivi con una breve lista di numeri, chiamata tupla: tre numeri, o a volte quattro. Questo è tutto ciò che è un modello. Una ricetta per trasformare un colore in numeri, e i numeri di nuovo in un colore. E il modello da solo non è assoluto. Quei numeri non indicano un colore reale esatto finché uno spazio colore non li mappa su uno."

## Chapter 2 — RGB Color Model
"Il modello dietro ogni schermo è R G B: rosso, verde e blu, i tre colori primari additivi della luce. Ogni colore è solo una miscela: quanto rosso, quanto verde, quanto blu. Tutto zero è nero. Tutto al massimo è bianco. Il rosso è il primario a lunghezza d'onda lunga, il verde si trova al centro dello spettro e il blu è l'estremità a lunghezza d'onda corta. Tre numeri, milioni di colori."

## Chapter 3 — Many kinds of models
"Esistono tantissimi modelli di colore diversi. H S V: tonalità, saturazione e valore. Y C b C r separa la luminosità dal colore, per il video. L M S copia i tuoi occhi: un numero per ogni tipo di cono. Alcuni sono additivi: parti dal nero, aggiungi luce. R G B è uno di questi. Altri sono sottrattivi: partono dal bianco, e ogni strato di inchiostro, colorante o vernice toglie luce. Questo è C M Y K: ciano, magenta, giallo e nero, gli inchiostri dello stampatore. La vernice reale è più disordinata del modello, ed è per questo che la vernice blu e quella gialla producono il verde, non il grigio."

## Chapter 4 — Color Depth
"Ma quali numeri sono consentiti? In un computer, ogni componente è un numero intero con un insieme limitato di valori. Quel limite è la profondità di colore. Un bit per componente dà due valori: zero o uno. Otto bit danno duecentocinquantasei valori, da zero a duecentocinquantacinque. Sedici bit ne danno oltre sessantacinquemila. Somma tutte e tre le componenti, e otto bit ciascuna danno il famoso colore a ventiquattro bit: circa sedici virgola sette milioni di colori possibili."

## Chapter 5 — Quantization: the staircase
"Limitare i valori in questo modo si chiama quantizzazione. Il mondo reale è continuo: un tramonto cambia in modo graduale, senza gradini. La quantizzazione forza quel cambiamento graduale su una scala. Ogni colore intermedio viene arrotondato al gradino consentito più vicino. La profondità di colore è la dimensione di quella scala. Più bit, gradini più fini. Meno bit, gradini più grossolani."

## Chapter 6 — Banding: when steps show
"E si vede. A otto bit per canale, un gradiente del cielo ha duecentocinquantasei gradini e appare liscio. Scendi a sette bit, poi sei, poi cinque, poi quattro: appena sedici gradini, e il cielo liscio si spezza lentamente in bande visibili. Questo è il banding, o posterizzazione. Quindi ricorda: un modello di colore scrive il colore come numeri. La profondità di colore quantizza quei numeri. Ed è quella quantizzazione a decidere quanto possono essere lisci i tuoi colori."
