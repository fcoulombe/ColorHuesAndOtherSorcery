# Episode 6 — Dynamic Range, Transfer Function and Tone Mapping — spoken script (Italiano, dub)

Voice: Affectionate Suitcase (avocado_v2:vd2_r8_rep1k_0447_v068_28k_g5k), Italian audition #1, picked
by delegation from the owner (Nov 30, 2026 — see
ep1-intro/dub-it/casting-it.md). Adapted from script.it.md to spoken
form, following the dub-fr/dub-es conventions exactly: acronyms as
spaced letter names, em dashes turned into colons/commas, digits
written as words.
Seven beats, aligned 1:1 with the English audio-umbrella beat1–beat7
files. "S D R" and "C R T" as spaced letter names; BT.1886 spoken as
"B T milleottocentottantasei", mirroring the English "B T eighteen
eighty-six"; gamma 2.4 stays "due virgola quattro" as in the source.

## Beat 1 — Dynamic range: count in stops
"La gamma dinamica è un rapporto: il valore più grande che un sistema può gestire, diviso per il più piccolo. Per la luce, di solito la contiamo in stop. Uno stop è un raddoppio della luce. Due stop, quattro volte tanto. Dieci stop, circa mille volte tanto. Una scena reale al tramonto può contenere quattordici stop o più, dall'ombra profonda al cielo luminoso. Quel divario, tra il più luminoso e il più scuro, è l'intervallo in cui tutto il resto deve entrare."

## Beat 2 — The squeeze
"Ecco il problema. Le fotocamere possono catturare tutto questo, e i file possono conservarlo, ma uno schermo S D R non può mostrarlo tutto. Un buon schermo S D R arriva a malapena a otto o nove stop. La scena ne ha quattordici. Quindi, da qualche parte tra il mondo e il tuo schermo, l'intervallo deve restringersi. Quel restringimento si chiama compressione della gamma dinamica. Fatta male, le ombre si schiacciano sul nero e le alte luci bruciano sul bianco. Fatta bene, tutto sopravvive, solo più ravvicinato."

## Beat 3 — Gamma: a deliberate bend
"Lo strumento più antico per quella compressione è il gamma. Il gamma è una legge di potenza: V uscita uguale A per V ingresso, elevato alla potenza gamma. Con A uguale a uno, ingresso e uscita vivono entrambi tra zero e uno. Alza la potenza e i toni medi e le ombre salgono o scendono, mentre il nero resta nero e il bianco resta bianco. Il gamma non è un difetto dei vecchi schermi. È una curvatura deliberata, applicata di proposito."

## Beat 4 — Why gamma works: your eyes
"Perché curvare il segnale, in fondo? Perché i tuoi occhi fanno qualcosa di simile. La percezione umana della luminosità segue approssimativamente una funzione di potenza. Sei molto più sensibile alle piccole differenze nel buio che nella luce. Nell'ombra, un passo minuscolo è evidente. In piena luce, lo stesso passo è invisibile. Quindi la codifica gamma spende i bit limitati dove i tuoi occhi notano, e li risparmia dove non notano. Senza di essa, le alte luci accaparrano bit che nessuno può vedere, e le ombre si sfaldano in bande visibili."

## Beat 5 — BT.1886: gamma as transfer function
"Nell'episodio scorso abbiamo incontrato le funzioni di trasferimento che trasformano la luce in numeri e viceversa. Il gamma è la funzione di trasferimento del mondo S D R. Lo standard di riferimento per gli schermi, B T milleottocentottantasei, definisce il lato schermo come una pura legge di potenza, con un gamma di due virgola quattro. Quel numero non è un caso: approssima la risposta dei vecchi tubi C R T attorno ai quali fu costruito ogni primo schermo. Ogni schermo S D R che possiedi è calibrato su di esso."

## Beat 6 — Tone mapping
"La mappatura tonale è la compressione moderna, più intelligente. Invece di una curva fissa per tutto, mappa una scena ad alta gamma dinamica nell'intervallo limitato di uno schermo, scena per scena. L'obiettivo non è solo far entrare i numeri. È preservare il dettaglio e l'aspetto dei colori dell'originale: la texture nelle nuvole, i volti nell'ombra. E protegge il margine delle alte luci, la parte più luminosa della scena, attenuandola dolcemente invece di tagliarla piatta sul bianco."

## Beat 7 — The toe and the shoulder
"Quell'attenuazione dolce ha un nome, e anche la sua gemella in basso. Le curve filmiche prendono la loro anatomia dalla pellicola. L'estremità alta della curva è la spalla: invece di correre dritta verso il soffitto e tagliare, si piega e comprime le alte luci più luminose. L'estremità bassa è il piede: si appiattisce gradualmente e comprime le ombre più profonde invece di farle cadere da una scogliera. Il centro resta dritto, così i toni medi mantengono il loro contrasto normale. Ed è così che si raggiungono più stop. Gli stop oltre l'intervallo dello schermo non vengono buttati via: vengono compressi nel piede e nella spalla, diversi stop di alte luci piegati nell'attenuazione. Portano meno separazione dei toni medi, ma sopravvivono. La dolcezza batte la scomparsa."
