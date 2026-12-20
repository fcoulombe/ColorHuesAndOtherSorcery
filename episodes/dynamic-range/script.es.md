# Episode 6 — Dynamic Range, Transfer Function and Tone Mapping — script (Español)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms
follow files/i18n/glossary.md.

## Beat 1 — Dynamic range: count in stops
"El rango dinámico es una proporción: el valor más grande que un sistema puede manejar, dividido por el más pequeño. Para la luz, solemos contarlo en pasos. Un paso es una duplicación de la luz. Dos pasos, cuatro veces más. Diez pasos, unas mil veces más. Una escena real al atardecer puede contener catorce pasos o más, desde la sombra profunda hasta el cielo brillante. Esa brecha, entre lo más brillante y lo más oscuro, es el rango en el que todo lo demás tiene que caber."

## Beat 2 — The squeeze
"Aquí está el problema. Las cámaras pueden capturar todo eso, y los archivos pueden guardarlo — pero una pantalla SDR no puede mostrarlo todo. Una buena pantalla SDR apenas llega a ocho o nueve pasos. La escena tiene catorce. Así que, en algún punto entre el mundo y tu pantalla, el rango tiene que encogerse. Ese encogimiento se llama compresión de rango dinámico. Mal hecha, las sombras se aplastan al negro y las luces altas se queman al blanco. Bien hecha, todo sobrevive, solo que más junto."

## Beat 3 — Gamma: a deliberate bend
"La herramienta más antigua para esa compresión es el gamma. El gamma es una ley de potencia: V salida es igual a A por V entrada, elevado a la potencia gamma. Con A igual a uno, la entrada y la salida viven ambas entre cero y uno. Sube la potencia y los tonos medios y las sombras se levantan o se hunden, mientras el negro sigue negro y el blanco sigue blanco. El gamma no es un defecto de las pantallas antiguas. Es una curvatura deliberada, aplicada a propósito."

## Beat 4 — Why gamma works: your eyes
"¿Por qué curvar la señal, en primer lugar? Porque tus ojos hacen algo parecido. La percepción humana del brillo sigue aproximadamente una función de potencia. Eres mucho más sensible a las pequeñas diferencias en la oscuridad que en la claridad. En la sombra, un paso diminuto es evidente. En luz brillante, el mismo paso es invisible. Así que la codificación gamma gasta los bits limitados donde tus ojos notan, y los ahorra donde no notan. Sin ella, las luces altas acaparan bits que nadie puede ver, y las sombras se deshacen en bandas visibles."

## Beat 5 — BT.1886: gamma as transfer function
"En el episodio anterior conocimos las funciones de transferencia que convierten la luz en números y de vuelta. El gamma es la función de transferencia del mundo SDR. El estándar de pantalla de referencia, BT.1886, define el lado de la pantalla como una ley de potencia pura, con un gamma de dos coma cuatro. Ese número no es casualidad: aproxima la respuesta de los viejos tubos CRT alrededor de los cuales se construyó cada pantalla temprana. Cada pantalla SDR que tienes se calibra contra él."

## Beat 6 — Tone mapping
"El mapeo tonal es la compresión moderna, más inteligente. En lugar de una curva fija para todo, asigna una escena de alto rango dinámico al rango limitado de una pantalla, escena por escena. El objetivo no es solo hacer caber los números. Es preservar el detalle y la apariencia del color del original: textura en las nubes, rostros en la sombra. Y protege el margen de las luces altas, la parte más brillante de la escena, atenuándola con suavidad en lugar de recortarla plana al blanco."

## Beat 7 — The toe and the shoulder
"Esa atenuación suave tiene un nombre, y su gemela de abajo también. Las curvas fílmicas toman su anatomía del cine. El extremo alto de la curva es el hombro: en lugar de correr recto hacia el techo y recortar, se dobla y comprime las luces altas más brillantes. El extremo bajo es el pie: se aplana gradualmente y comprime las sombras más profundas en lugar de dejarlas caer por un precipicio. El centro permanece recto, así que los tonos medios mantienen su contraste normal. Y así es como se alcanzan más stops. Los stops más allá del rango de la pantalla no se tiran — se comprimen dentro del pie y del hombro, varios stops de luz alta plegados en la atenuación. Llevan menos separación que los tonos medios, pero sobreviven. Lo suave vence a lo perdido."
