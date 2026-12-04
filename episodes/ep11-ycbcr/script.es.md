# Episode 11 — What is YCbCr? — script (Español)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"El RGB almacena el brillo tres veces, una en cada canal. Para el vídeo, eso es un desperdicio. Y′CbCr es una familia de espacios de color usados en las cadenas de vídeo y fotografía, en JPEG, MPEG, DVB y Blu-ray. Separa el brillo del color, en un canal de brillo y dos canales de color. Una vez separados, el color puede almacenarse más barato, y la imagen sigue viéndose bien."

## Beat 2 — Television roots
"Y′CbCr no se inventó para los ordenadores. Se inventó para la televisión, y la televisión tenía un problema. Millones de aparatos en blanco y negro ya estaban en los hogares, y las nuevas emisiones en color aún tenían que funcionar en ellos. Así que los ingenieros dividieron la imagen en dos: una señal que llevaba solo el brillo, que los aparatos antiguos podían mostrar, y una segunda señal, mucho más estrecha, que llevaba solo el color. Las ondas eran preciosas, y el ojo se preocupa mucho más por el detalle de brillo que por el detalle de color, así que el color se quedó con las sobras. PAL llamó a su división YUV. NTSC llamó a la suya YIQ. Cuando el vídeo se hizo digital, esa misma división se digitalizó. Eso es Y′CbCr."

## Beat 3 — The remap is the saving
"¿Y por qué ahorra algo esta transformación? En RGB, los tres canales están fuertemente correlacionados: casi todo lo que dice el verde, el rojo y el azul ya lo están diciendo. El brillo se almacena tres veces, y esa repetición es la redundancia. La transformación gasta los bits de forma desigual. El brillo se concentra en la Y prima, una sola vez, con precisión completa, y Cb y Cr llevan solo lo que queda: las diferencias de color. El detalle de color es donde se esconde el ahorro. El ojo no puede separar el detalle fino de color, ni las esquinas extremas saturadas en las que RGB gastaba códigos. Convierte de vuelta a RGB, y el viaje de ida y vuelta muestra su coste en un solo lugar: los bordes entre colores. Veinticuatro bits por píxel se convierten en unos doce. La próxima vez, desarmaremos la conversión misma."
