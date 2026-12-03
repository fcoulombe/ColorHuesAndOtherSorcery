# Episode 2 — What is a Color Model? — spoken script (Español, dub)

Voice: Determined Lighthouse (avocado_v2:vd2_r8_rep5k_2735_v068_28k_g5k),
the settled series Spanish voice (owner's pick, Nov 29, 2026 — see
ep1-intro/dub-es/casting-es.md). Adapted from script.es.md to spoken
form, mirroring the Ep1 dub-es conventions: acronyms as spaced letter
names ("R G B", "H S V", "Y C b C r", "L M S", "C M Y K"), em dashes
turned into commas, digits already written as words in the source.
Register: neutral tú, as in the source script. Six chapters, aligned
1:1 with the English audio-umbrella ch1–ch6 files.

## Chapter 1 — A color model is math
"Un modelo de color es una forma matemática de escribir un color. En lugar de señalar un color, lo describes con una lista corta de números, llamada tupla: tres números, o a veces cuatro. Eso es todo lo que es un modelo. Una receta para convertir un color en números, y los números de nuevo en un color. Y el modelo por sí solo no es absoluto. Esos números no nombran un color real exacto hasta que un espacio de color los asigna a uno."

## Chapter 2 — RGB Color Model
"El modelo detrás de cada pantalla es R G B: rojo, verde y azul, los tres colores primarios aditivos de la luz. Cada color es solo una mezcla: cuánto rojo, cuánto verde, cuánto azul. Todo cero es negro. Todo al máximo es blanco. El rojo es el primario de longitud de onda larga, el verde está en el medio del espectro y el azul es el extremo de longitud de onda corta. Tres números, millones de colores."

## Chapter 3 — Many kinds of models
"Hay muchos modelos de color diferentes. H S V: tono, saturación y valor. Y C b C r separa el brillo del color, para video. L M S copia tus ojos: un número por cada tipo de cono. Algunos son aditivos: partes del negro, sumas luz. R G B es uno. Otros son sustractivos: parten del blanco, y cada capa de tinta, tinte o pintura quita luz. Eso es C M Y K: cian, magenta, amarillo y negro, las tintas de la imprenta. La pintura real es más desordenada que el modelo, por eso la pintura azul y la amarilla producen verde, no gris."

## Chapter 4 — Color Depth
"Pero ¿qué números están permitidos? En una computadora, cada componente es un número entero con un conjunto limitado de valores. Ese límite es la profundidad de color. Un bit por componente da dos valores: cero o uno. Ocho bits dan doscientos cincuenta y seis valores, de cero a doscientos cincuenta y cinco. Dieciséis bits dan más de sesenta y cinco mil. Suma los tres componentes, y ocho bits cada uno es el famoso color de veinticuatro bits: unos dieciséis coma siete millones de colores posibles."

## Chapter 5 — Quantization: the staircase
"Limitar los valores así se llama cuantización. El mundo real es continuo: una puesta de sol cambia suavemente, sin escalones. La cuantización fuerza ese cambio suave a una escalera. Cada color intermedio se redondea al escalón permitido más cercano. La profundidad de color es el tamaño de esa escalera. Más bits, escalones más finos. Menos bits, escalones más gruesos."

## Chapter 6 — Banding: when steps show
"Y se puede ver. Con ocho bits por canal, un degradado de cielo tiene doscientos cincuenta y seis escalones y se ve suave. Baja a siete bits, luego seis, luego cinco, luego cuatro, solo dieciséis escalones, y el cielo suave se rompe lentamente en bandas visibles. Eso es banding, o posterización. Así que recuerda: un modelo de color escribe el color como números. La profundidad de color cuantiza esos números. Y esa cuantización es lo que decide qué tan suaves pueden ser tus colores."
