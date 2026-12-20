# Episode 21 — What is H.273 / CICP? (Español)

> Machine-drafted translation (Dec 8, 2026) — native-speaker review recommended before publishing.

## Beat 1 — El problema de la etiqueta
"Hasta ahora, cada episodio de color ha tratado del significado. Los primarios dicen qué son los colores. Una función de transferencia dice cómo la luz se convirtió en números. Una matriz dice cómo se mezclan esos números. Pero una imagen que viaja — un archivo de vídeo, un flujo, una foto — no es más que números en una caja. Nada en la caja dice qué primarios, qué curva, qué matriz. El episodio del swapchain mostró la pantalla informada en vivo, en el swapchain. Los archivos no pueden negociar. Así que el significado tiene que escribirse una vez, en una forma que cada reproductor del planeta lea igual. Esa forma es un diccionario de números, y se llama H.273 — CICP. Adivina mal, y la imagen se reproduce igual. Solo se reproduce mal: el rojo equivocado, el brillo equivocado, y ningún error en ninguna parte. Los números estaban bien. Faltaba la etiqueta."

## Beat 2 — Tres números
"H.273 no es en absoluto una forma de hacer imágenes: es el diccionario para etiquetarlas. Da un número a cada elección de color: tres números que viajan juntos. El primero nombra los primarios: 1 es BT.709, 9 es BT.2020, 12 es Display P3. El segundo nombra la transferencia: 13 es sRGB, 16 es PQ y 18 es HLG. El tercero nombra la matriz: 1 para BT.709, 9 para BT.2020 — y 0 cuando no hay matriz alguna, RGB simple. Júntalos y todo un pipeline de color cabe en tres dígitos. 9, 16, 9 es HDR10. 1, 13, 0 es sRGB."

## Beat 3 — Dónde viajan los números
"Esos tres números viajan dentro del flujo y del archivo. En H.264 y H.265 están en el VUI, la información de usabilidad de vídeo escondida en la cabecera del flujo. En un MP4 están en la caja colr, en la forma llamada nclx. AV1 los lleva en su configuración de color, y hasta un PNG puede llevarlos ahora, en un chunk llamado cICP. Un cuarto valor los acompaña: una bandera de rango completo o rango limitado, porque los mismos números pueden abarcar toda la escala o quedarse dentro de ella. Y luego está el valor que causa todos los problemas: 2. En las tres tablas, 2 significa no especificado. Ninguna etiqueta."

## Beat 4 — Cuando la etiqueta está mal
"No especificado es donde las imágenes van a ser malinterpretadas. Un reproductor sin etiqueta hace lo que los reproductores han hecho siempre: adivina por el tamaño — BT.601 para la definición estándar, BT.709 para la alta definición. Muéstrale números BT.2020 y los reproduce igual — a través de los primarios equivocados, la curva equivocada, la matriz equivocada. El HDR llega plano y lavado. El color saturado cae apagado. Nada se rompe. La imagen simplemente está mal en silencio, y el archivo no puede defenderse. Por eso importan tres números pequeños. No convierten nada: la lección del swapchain, un nivel más abajo. Testifican. 9, 16, 9: esto es lo que soy. Reprodúceme como debía verme."
