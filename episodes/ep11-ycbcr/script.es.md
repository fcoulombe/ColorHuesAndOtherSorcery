# Episode 9 — What is Y'CbCr / YUV? — script (Español)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Y'CbCr family
"El RGB almacena el brillo tres veces, una en cada canal. Para el vídeo, eso es un desperdicio. Y′CbCr es una familia de espacios de color usados en las cadenas de vídeo y fotografía, en JPEG, MPEG, DVB y Blu-ray. Separa el brillo del color, en un canal de brillo y dos canales de color. Una vez separados, el color puede almacenarse más barato, y la imagen sigue viéndose bien."

## Beat 2 — Luma vs luminance
"Ese canal de brillo se llama luma, y el símbolo prima importa. Y prima no es Y. La Y simple es la luminancia, una medida lineal de la luz. Y prima es un brillo codificado en gamma, calculado a partir de un RGB corregido en gamma. En BT.601, es una suma ponderada: cero punto dos nueve nueve por el rojo, más cero punto cinco ocho siete por el verde, más cero punto uno uno cuatro por el azul. Cb es la señal de diferencia de azul, y Cr es la señal de diferencia de rojo. El verde nunca se almacena. Vuelve por resta."

## Beat 3 — Conversion sRGB to Y'CbCr
"Así que la conversión es solo una matriz. Multiplica el píxel RGB por una matriz de tres por tres, y salen Y′, Cb y Cr. La primera fila son esos pesos de luma: cero punto dos nueve nueve, cero punto cinco ocho siete, cero punto uno uno cuatro. Las demás filas mezclan los canales en las dos señales de diferencia. El camino de vuelta usa la matriz inversa. Pero los coeficientes vienen de los primarios del estándar, seis cero uno, siete cero nueve o dos mil veinte. Decodifica con el equivocado, y cada color se desplaza."

## Beat 4 — Range — full vs TV
"Siguiente, el rango. En rango limitado, también llamado rango de TV, la luma de ocho bits usa solo los valores de código dieciséis a doscientos treinta y cinco, y la croma dieciséis a doscientos cuarenta. Los valores por debajo y por encima son margen superior e inferior, una convención de la era de la difusión que dejaba espacio para el sobreimpulso. El rango completo lo usa todo, de cero a doscientos cincuenta y cinco. Si un reproductor lee limitado como completo, o al revés, la imagen se ve lavada, o sus sombras se aplastan al negro."

## Beat 5 — Chroma subsampling
"Aquí ocurre el ahorro real: el submuestreo de croma. Tus ojos resuelven el detalle de brillo mucho mejor que el detalle de color, así que el color puede muestrearse a una resolución menor que la luma. La notación cuenta muestras en un bloque de cuatro por dos. El 4:4:4 mantiene el color completo en cada píxel. El 4:2:2 mantiene la mitad de la resolución horizontal de color. El 4:2:0 mantiene solo una cuarta parte de las muestras de color. Pero la proporción no dice dónde se sitúa la muestra conservada. En vídeo, se sitúa en el borde izquierdo de su bloque, a media altura. En una imagen fija JPEG, se sitúa justo en el centro. Media muestra de diferencia. Reconstruye la imagen con la posición equivocada, y el color se desplaza de los bordes a los que pertenece. Eso es el fringing cromático. Los bordes se mantienen nítidos, porque la luma nunca baja."

## Beat 6 — Plane layout
"Por último, cómo se almacena. En los formatos packed, todos los componentes están juntos en una sola matriz, píxel tras píxel. En los formatos planar, cada componente tiene su propia matriz: toda la luma primero, luego toda la croma. El YUV420 planar es la disposición de vídeo más común de todas. Estrictamente, YUV significa la antigua codificación analógica PAL. Al Y′CbCr digital se le llama YUV de todos modos, y los códigos FourCC existen para matar esa ambigüedad."
