# Episode 14 — What is ITU Recommendations BT Standards? — script (Español)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — ITU-R Recommendations
"Estos estándares tienen un autor, y conviene conocerlo primero. La ITU es la Unión Internacional de Telecomunicaciones, la agencia de las Naciones Unidas para la tecnología de la comunicación. Su sector de radiocomunicaciones, el ITU-R, publica las Recomendaciones: documentos formales, cada uno con una serie y un número, que definen cómo se supone que debe funcionar la radiodifusión. La serie BT es la serie de la televisión. Rec.709, la Recomendación BT.709, es el documento que fijó los colores de la HDTV. Rec.2020 es su sucesor para la ultra alta definición, con una gama mucho más amplia. Así que un número BT no es un espacio de color por sí mismo: es la dirección del documento que define uno. Y estos documentos no son sugerencias vagas: fijan los números en los que todos deben ponerse de acuerdo, para que un programa hecho en cualquier lugar se reproduzca correctamente en todas partes."

## Beat 2 — One picture: the triangle
"Cada estándar aquí puede dibujarse como una sola imagen. Toma el mapa de todos los colores visibles: el diagrama de cromaticidad. Un estándar elige tres primarios, un rojo, un verde y un azul, y los une en un triángulo. Ese triángulo es la gama: todos los colores que el sistema puede reproducir viven dentro de él. Y una cosa nunca cambia: el punto blanco, D65, el blanco de la luz del día, situado en el centro. Los estándares difieren porque sus triángulos difieren."

## Beat 3 — Rec.601 and Rec.709
"Pero un estándar es más que su triángulo: cada documento es un paquete completo. Fija los primarios y el punto blanco, y también la resolución, las frecuencias de imagen, el barrido, la profundidad de bits y cómo los colores se convierten en números. Rec.601, de 1982, convirtió la televisión analógica en vídeo digital: 720 muestras por línea, 486 o 576 líneas, entrelazado, 25 fotogramas por segundo o algo menos de 30. Rec.709, en los años noventa, lo reconstruyó para la alta definición: 1920 por 1080, en 16:9, progresivo, frecuencias de imagen de 24 a 60. Su triángulo crece ligeramente, sobre el mismo D65. Y el giro: sRGB usa exactamente los mismos primarios y el mismo punto blanco, así que los colores HD son también los colores de la web."

## Beat 4 — Rec.2020 and Rec.2100
"Rec.2020, de 2012, lleva el paquete a la ultra alta definición: imágenes 4K y 8K, solo progresivo, 10 o 12 bits de profundidad, frecuencias de imagen de hasta 120. Y el triángulo da un salto: sus tres primarios se sientan en el borde mismo del mapa visible, longitudes de onda únicas de color puro. Rec.2100, de 2016, mantiene esa gama amplia y ese rango de frecuencias, y cambia lo único que quedaba: cómo se codifica el brillo. Fuera la vieja curva gamma; entran PQ y HLG, dos funciones de transferencia creadas para el alto rango dinámico. Eso es la televisión HDR, y el patrón es el punto: cada generación mantiene la forma del paquete y ensancha cada número que contiene."

## Beat 5 — BT.1886 — the SDR display curve
"Una pieza que Rec.709 dejó abierta: qué hace la pantalla misma con la señal. BT.1886, de 2011, llenó ese hueco: es la curva de pantalla de referencia para el rango dinámico estándar. Aproximadamente un gamma de 2,4, con un pequeño desplazamiento en el negro: la respuesta de los viejos monitores de estudio CRT, escrita para que cada pantalla apunte al mismo objetivo. No dice nada sobre el color: puramente cómo el brillo que entra se convierte en el brillo que sale."

## Beat 6 — H.273 / CICP — code points
"El último documento no es una forma de hacer imágenes: es el diccionario para etiquetarlas. H.273, conocido como CICP, da un número a cada elección de color: qué primarios, qué transferencia, qué matriz. Esos tres números viajan dentro del flujo y del archivo, en H.264, en H.265 y en los códecs que siguieron. Así, un reproductor sabe si los números significan 601, 709 o 2020, y muestra la imagen como debía verse."
