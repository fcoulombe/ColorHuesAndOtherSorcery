# What is ICtCp? (Italiano)

> Machine-drafted translation (Dec 21, 2026) — native-speaker review recommended before publishing.

## Beat 1 — When HDR Broke YCbCr
"Da decenni il video viaggia come YCbCr: un segnale di luminosità, chiamato luma, più due differenze di colore. Quel patto fu costruito per la gamma dinamica standard, dove il luma è ricavato da rosso, verde e blu codificati in gamma. Alla luminosità HDR, nell’ampio gamut BT.2020, il patto perde: cambia solo il colore di un pixel, e anche il suo luma si muove. Così, quando un codec sottocampiona o comprime il colore, gli errori di luminosità lo seguono — i bordi tremolano, e i colori saturi si spengono o si accendono. Dolby Laboratories ha ricostruito la divisione per la televisione HDR, partendo da uno spazio progettato intorno all’occhio. Il risultato, adottato in BT.2100 nel 2016, è ICtCp."

## Beat 2 — Cones First, Then the Curve
"La trasformazione inizia dove inizia la visione: l’RGB lineare, con primari BT.2020, passa attraverso una matrice in LMS — segnali modellati sui tre tipi di coni. Quella matrice mescola una diafonia deliberata del quattro per cento, regolata per mantenere più dritte le linee di tinta costante. Poi PQ — SMPTE ST 2084 — o HLG viene applicato a ogni segnale di cono, non a R, G e B. Una seconda matrice li ruota in I, per l’intensità; CT, l’asse tritano blu-giallo; e CP, l’asse protano rosso-verde. I è esattamente una metà di L′ più una metà di M′. I va da zero a uno; CT e CP vanno da meno un mezzo a più un mezzo — gli intervalli che i codec già si aspettano."

## Beat 3 — Intensity That Stays Put
"Poiché l’intensità è costruita dai segnali dei coni, trattiene quasi tutta la luminosità: cambia un colore tenendo I fisso, e la luminosità si muove appena. È la luminanza quasi costante — la proprietà che il luma non ha mai avuto, perché il luma è una somma pesata presa dopo la codifica gamma. Il vantaggio appare dove il video viene schiacciato: sottocampiona CT e CP fino al 4:2:0, e la struttura di luminosità sopravvive mentre solo il colore si ammorbidisce. La compressione riceve lo stesso aiuto, perché i bit spesi sull’intensità comprano dettaglio vero invece di riparare colore filtrato nella luminosità. E la forma è familiare: come YCbCr, supporta il campionamento 4:4:4, 4:2:2 e 4:2:0, così i codec esistenti possono trasportarlo."

## Beat 4 — A Ruler Built In
"La stessa separazione crea un righello: Delta E ITP, da BT.2124. Scala CT di un mezzo — lo spazio scalato è ITP — prendi la distanza in linea retta e moltiplica per settecentoventi. Su quella scala, un valore intorno a uno è circa una differenza appena percettibile. In pratica lo incontrerai raramente come formato di trasmissione: non ha sostituito YCbCr in onda. Vive dentro le pipeline e la misurazione — e in famiglia: Dolby Vision Profile 5 trasporta un suo parente, IPTPQc2. Non è un caso: ICtCp è IPT ricostruito per la televisione HDR — il prossimo episodio torna all’originale."
