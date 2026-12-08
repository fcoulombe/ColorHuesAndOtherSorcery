# Episode 12 — What is HDR? (High Dynamic Range) — script (Español)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — High Dynamic Range
"¿Qué es el HDR? El vídeo de alto rango dinámico no es un solo truco. Es un paquete. Nuevas funciones de transferencia, PQ o HLG, sustituyen a la antigua curva gamma. La gama de colores se amplía, hasta Rec.2020. Y la profundidad de color crece a diez o doce bits, para que el rango mayor no se deshaga en bandas. Todo ese paquete es lo que Rec.2100 estandariza, y el episodio diez desglosa ese estándar."

## Beat 2 — Wide Color Gamut
"Empecemos por el color. Mide una gama frente a todos los colores que un humano puede ver, el diagrama CIE 1931, y las diferencias son enormes. Rec.2020 cubre el setenta y cinco coma ocho por ciento de todos los colores visibles. DCI-P3 cubre el cincuenta y tres coma seis por ciento. Rec.709, el antiguo estándar SDR, cubre solo el treinta y cinco coma nueve por ciento. Una gama más amplia estira más los mismos bits — por eso la entrega HDR usa diez o doce bits, y por eso formatos de producción como ACES almacenan la imagen como flotantes de dieciséis bits en media precisión, para mantener degradados suaves. Y ACES, el sistema de codificación de la Academia, fue creado exactamente para ese trabajo."

## Beat 3 — Transfer: PQ/HLG
"Ahora, la función de transferencia. PQ, el Perceptual Quantizer, publicado como SMPTE ST 2084, sustituye por completo al gamma. Sus valores, de cero a uno, corresponden a cero a diez mil candelas por metro cuadrado: diez mil nits. Está construido en torno a cómo percibimos realmente las bandas. Doce bits de PQ no muestran ninguna banda visible, donde una simple curva de potencia estirada al mismo rango necesitaría quince bits. PQ es el motor dentro de HDR10, HDR10+ y Dolby Vision."

## Beat 4 — HLG
"HLG, Hybrid Log-Gamma, toma otro camino. Fue desarrollado conjuntamente por la BBC y la NHK. En las sombras se comporta como la familiar curva gamma. En las luces altas cambia a una curva logarítmica, de donde viene su nombre híbrido. Como su mitad de sombra sigue la curva gamma familiar, HLG es retrocompatible: una pantalla SDR que puede manejar el contenedor Rec. 2020 aún puede mostrar una imagen aceptable. El propio formato HLG combina primarios BT.2020 con una profundidad de diez bits."

## Beat 5 — HDR10 / HDR10+
"Un brillo tan extremo necesita instrucciones. HDR10 lleva metadatos estáticos: una sola descripción para toda la película. ST 2086 registra el volumen de color de la pantalla de masterización, mientras que MaxCLL y MaxFALL registran el píxel más brillante y el fotograma medio más brillante. Útil, pero fijo. HDR10+ hace esos metadatos dinámicos: se actualizan escena a escena, o incluso fotograma a fotograma, para que cada pantalla haga el mapeo tonal con la imagen completa, no con una media aproximada."

## Beat 6 — Dolby Vision
"Dolby Vision llegó primero. Lanzado en dos mil catorce, fue el primer formato HDR disponible. También usa metadatos dinámicos, ajustando la imagen plano a plano o fotograma a fotograma, según lo que tu pantalla puede hacer realmente. Algunos perfiles entregan dos capas: una capa base, más una capa de mejora que reconstruye la imagen a plena calidad encima. Y sus pantallas de masterización deben cubrir al menos el noventa y nueve por ciento de DCI-P3. El HDR, al final, es rango, color e instrucciones, trabajando juntos."
