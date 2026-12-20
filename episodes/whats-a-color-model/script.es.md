# Episode 2 — What's a Color Model — script (Español)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Chapter 1 — A color model is math
"Un modelo de color es una forma matemática de escribir un color. En lugar de señalar un color, lo describes con una lista corta de números, llamada tupla: tres números, o a veces cuatro. Eso es todo lo que es un modelo. Una receta para convertir un color en números, y los números de nuevo en un color. Y el modelo por sí solo no es absoluto. Esos números no nombran un color real exacto hasta que un espacio de color los asigna a uno."

## Chapter 2 — RGB Color Model
"El modelo detrás de cada pantalla es RGB: rojo, verde y azul, los tres colores primarios aditivos de la luz. Cada color es solo una mezcla: cuánto rojo, cuánto verde, cuánto azul. Todo cero es negro. Todo al máximo es blanco. El rojo es el primario de longitud de onda larga, el verde está en el medio del espectro y el azul es el extremo de longitud de onda corta. Tres números, millones de colores."

## Chapter 3 — Many kinds of models
"Hay muchos modelos de color diferentes. HSV: tono, saturación y valor. YCbCr separa el brillo del color, para video. LMS copia tus ojos: un número por cada tipo de cono. Algunos son aditivos: partes del negro, sumas luz. RGB es uno. Otros son sustractivos: parten del blanco, y cada capa de tinta, tinte o pintura quita luz. Eso es CMYK: cian, magenta, amarillo y negro, las tintas de la imprenta. La pintura real es más desordenada que el modelo, por eso la pintura azul y la amarilla producen verde, no gris."

## Chapter 4 — Color Depth
"Pero ¿qué números están permitidos? En una computadora, cada componente es un número entero con un conjunto limitado de valores. Ese límite es la profundidad de color. Un bit por componente da dos valores: cero o uno. Ocho bits dan doscientos cincuenta y seis valores, de cero a doscientos cincuenta y cinco. Dieciséis bits dan más de sesenta y cinco mil. Suma los tres componentes, y ocho bits cada uno es el famoso color de veinticuatro bits: unos dieciséis coma siete millones de colores posibles."

## Chapter 5 — Quantization: the staircase
"Limitar los valores así se llama cuantización. El mundo real es continuo: una puesta de sol cambia suavemente, sin escalones. La cuantización fuerza ese cambio suave a una escalera. Cada color intermedio se redondea al escalón permitido más cercano. La profundidad de color es el tamaño de esa escalera. Más bits, escalones más finos. Menos bits, escalones más gruesos."

## Chapter 6 — Banding: when steps show
"Y se puede ver. Con ocho bits por canal, un degradado de cielo tiene doscientos cincuenta y seis escalones y se ve suave. Baja a siete bits, luego seis, luego cinco, luego cuatro — solo dieciséis escalones — y el cielo suave se rompe lentamente en bandas visibles. Eso es banding, o posterización. Así que recuerda: un modelo de color escribe el color como números. La profundidad de color cuantiza esos números. Y esa cuantización es lo que decide qué tan suaves pueden ser tus colores."
