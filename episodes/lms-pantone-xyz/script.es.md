# Episodio 4 — ¿Qué es un modelo de color? LMS, Pantones, LUV, XYZ (Español)

> Machine draft — native review recommended before publishing.

Traducción del guion en inglés (script.md), frase por frase, misma
estructura de 6 tiempos. Términos técnicos según files/i18n/glossary.md.

## Tiempo 1 — LMS: un modelo construido desde el propio ojo
"Empecemos por el ojo mismo. El modelo de color LMS describe el color tal como lo detecta tu retina. Dentro del ojo hay tres tipos de células cono, y cada tipo responde con más fuerza a una parte distinta del espectro. Uno alcanza su pico en longitudes de onda largas, otro en las medias y otro en las cortas: L, M y S. Así que en este modelo, cualquier color son solo tres números: con qué intensidad se activa cada uno de tus tres tipos de conos."

## Tiempo 2 — LMS en acción: adaptación y daltonismo
"¿Por qué modelar el ojo directamente? Porque predice cosas que los números en una pantalla no pueden predecir. Primero: la adaptación cromática. Cambia la luz de una habitación y tu sistema visual reescala esas señales de los conos, de modo que una hoja de papel blanca sigue viéndose blanca. Trabajando en LMS, puedes estimar cómo se verá una muestra bajo una luz completamente diferente. Segundo: el daltonismo. Cuando un tipo de cono es defectuoso, el modelo muestra exactamente qué distinciones de color se pierden."

## Tiempo 3 — CIE 1931 XYZ: el observador estándar
"En 1931, la CIE —la Comisión Internacional de Iluminación— fue un paso más allá. En lugar de tu ojo o el mío, definió un observador estándar: un promedio idealizado de la visión humana del color, construido a partir de experimentos de igualación. El resultado es el espacio de color XYZ. Todo color que una persona puede ver se convierte en tres números. Y lleva el brillo; X y Z llevan el color. Por primera vez, el color tenía una definición matemática universal, independiente de los ojos de cualquier persona."

## Tiempo 4 — Mezcla en línea recta, y el defecto de XYZ
"XYZ tiene una propiedad hermosa: mezcla dos colores en cualquier proporción y el resultado queda exactamente sobre la línea recta entre ambos. Mezclar se convierte en geometría. Pero tiene un defecto. XYZ no es perceptualmente uniforme: pasos iguales en los números no se ven como pasos iguales para el ojo. Por eso, modelos posteriores, CIELUV y CIELAB, se construyeron sobre XYZ, estirando el espacio hasta que las distancias coincidieran con la percepción."

## Tiempo 5 — Pantone: la biblioteca física
"Pantone adopta el enfoque opuesto: nada de matemáticas. El Pantone Matching System es una biblioteca física: libros de muestras, cada una con una fórmula de tinta estandarizada. Actualmente cuenta con dos mil trescientos noventa colores. Un diseñador en un país elige una muestra; un fabricante en otro continente imprime con la misma fórmula. Nunca se conocen, nunca comparten una pantalla, y los colores coinciden, porque el estándar no es un número. Es la tinta misma."

## Tiempo 6 — Resumen: ojo, matemáticas, tinta
"Así que: tres filosofías de los modelos de color. LMS modela el ojo: el color como biología. XYZ modela al observador promedio: el color como matemáticas, y la base sobre la que se ha construido casi todo desde entonces. Y Pantone modela la tinta: el color como un estándar físico que puedes sostener en la mano. Tres respuestas distintas a la misma pregunta: ¿cómo fijar un color con tanta precisión que otra persona obtenga exactamente el mismo?"
