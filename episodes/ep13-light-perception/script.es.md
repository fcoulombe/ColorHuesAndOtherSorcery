# Episode 13 — Light and Perception — script (Español)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — The Human Visual System
"Todo lo que ves empieza como luz, y tu sistema visual la convierte en una imagen del mundo. Funciona en dos mitades. La mitad óptica, la córnea y el cristalino, recoge la luz y la enfoca dentro del ojo. La mitad neural, la retina y la corteza visual, detecta esa luz, la convierte en señales y las interpreta, construyendo un modelo mental de todo lo que te rodea."

## Beat 2 — Rods — night vision
"Dentro de la retina hay dos tipos de fotorreceptores. El primero es el bastón. Los bastones se encargan de la visión escotópica: ver con poca luz y de noche. Son extremadamente sensibles, captan el movimiento y cubren tu conciencia periférica, el movimiento al borde de tu visión. Pero los bastones solo informan del brillo. De noche el mundo sigue teniendo forma y movimiento, pero no tiene color."

## Beat 3 — Cones — daylight detail
"Los conos son el segundo fotorreceptor, y hacen el trabajo contrario. Se encargan de la visión fotópica: ver con luz brillante, con gran agudeza espacial y detalle nítido. Los conos vienen en tres tipos, divididos por longitud de onda. Los conos L responden a longitudes de onda largas, el extremo rojo. Los conos M a longitudes de onda medias, los verdes. Los conos S a longitudes de onda cortas, los azules. Tres canales que se solapan: eso es la tricromía, la base del color humano."

## Beat 4 — LMS — your input color space
"Junta las tres respuestas de los conos y obtienes un espacio de color: LMS. Cada color que has visto llegó como tres números, con qué fuerza respondió cada uno de tus conos L, M y S. Pero no imagines un tipo de cono por canal RGB: no funciona así. Los conos L y M se solapan enormemente, y ningún primario se dirige a un solo tipo de cono. Lo que RGB te da es control: mezcla los tres primarios y puedes ajustar casi cualquier respuesta LMS que quieras. Cada etapa de un pipeline gráfico habla su propio espacio de color. Para el sistema visual al final de ese pipeline, LMS es el espacio de color de entrada."

## Beat 5 — Light
"Entonces, ¿qué es la luz en sí? La luz visible es radiación electromagnética que tu ojo puede percibir, nada más. Es una fina franja del espectro electromagnético, longitudes de onda de unos cuatrocientos a setecientos nanómetros. A un lado está el infrarrojo, longitudes de onda más largas, frecuencias más bajas. Al otro, el ultravioleta, más cortas y más altas. Todo lo que has visto vive dentro de esa banda estrecha."

## Beat 6 — Color Temperature
"Una luz tiene un color, y la temperatura de color lo nombra. Imagina un cuerpo negro ideal, opaco y no reflectante, y caliéntalo. Brilla, y el color del brillo depende solo de su temperatura. Empareja una luz con el cuerpo negro cuyo brillo se ve igual, y esa temperatura, en kelvin, es su temperatura de color. Caliéntalo más y el brillo se desplaza, del rojo, pasando por el blanco, hacia el azul."

## Beat 7 — Contrast
"Por último, el contraste: la diferencia de luminancia, o de color, que permite a un objeto destacar sobre su fondo. Y aquí está el dato clave. Tu visión es mucho más sensible a las diferencias relativas que a la luminancia absoluta. Duplica la luz de una habitación y la escena se ve casi igual. La apariencia se mantiene estable a través de enormes cambios de iluminación, porque tu sistema visual lee proporciones, no cantidades brutas."
