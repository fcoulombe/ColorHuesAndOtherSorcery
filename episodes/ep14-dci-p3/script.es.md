# Episode 11 — What is DCI-P3? — script (Español)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — Pointer's gamut
"Este episodio trata de P3 — el triángulo amplio en el que se empaquetan las películas. Pero ¿por qué ese triángulo tiene exactamente ese tamaño? No fue elegido al azar. En 1980, Michael Pointer midió los colores que reflejan las superficies reales — pinturas, telas, piel, hojas — bajo luz difusa. Ese conjunto medido, la gama de Pointer, llena el 47,9 % del diagrama xy CIE 1931. Y desde entonces, es la vara con la que se califica cada espacio de color: ¿cuánto de la gama de Pointer puede cubrir tu triángulo? sRGB cubre el 69,4 %. P3 cubre el 86,9 %. Rec. 2020 cubre el 99,9 %. Así que cuando este episodio llama a P3 la vara de medir de la gama amplia, se apoya en una medición."

## Beat 2 — DCI-P3
"DCI-P3 es una gama de colores nacida en el cine. Fue introducido en 2005 por Digital Cinema Initiatives, como parte de la especificación DCDM que define cómo se empaquetan las películas para su distribución en salas. En el diagrama de cromaticidad, su triángulo llega mucho más allá de sRGB."

## Beat 3 — Display P3
"Display P3 toma esos mismos primarios y los reempaqueta como un espacio de visualización RGB ordinario. El punto blanco pasa a D65, el blanco estándar de las pantallas cotidianas, y la curva de transferencia es la familiar curva sRGB. Apple lo introdujo en 2015, en el iMac y el iPhone, y está recogido en el documento SMPTE EG 432-1. Cuando un teléfono o un monitor presume de P3 hoy, se refiere a este P3."

## Beat 4 — Same triangle, different white
"Dibuja ambos espacios y los dos triángulos caen exactamente uno sobre el otro: mismos primarios, mismo contorno. Las diferencias reales se esconden en la letra pequeña. Primero, el punto blanco. DCI-P3 apunta a un blanco de sala especial, notablemente más verde que la luz del día, mientras que Display P3 usa el simple D65. Segundo, la transferencia. La versión de cine es una gamma pura de 2,6, masterizada para una sala oscura a 48 candelas por metro cuadrado, y las películas viajan dentro de un DCP como X′Y′Z′ de 12 bits. Display P3 funciona con el brillo normal de una pantalla, con la curva sRGB. Confunde los dos — etalona en uno, muéstralo como el otro — y los blancos se desplazan, y los tonos medios cambian de contraste. Es el mismo P3, y no es la misma imagen."

## Beat 5 — The wide-gamut yardstick
"Y ya conociste P3 en esta serie, como la vara de medir de la gama amplia. Se sitúa entre los dos triángulos que ya conoces: un buen paso más ancho que sRGB, y todavía bien dentro de Rec. 2020. Cuando algo presume de color amplio, P3 es la vara con la que se mide."
