# Episode 5 — What is a Color Space? — script (Español)

Machine draft — native review recommended before publishing.

Sentence-aligned 1:1 with script.md (English). Core technical terms follow files/i18n/glossary.md.

## Beat 1 — Model vs space
"Un modelo de color es solo una idea: una forma de escribir un color como una tupla de números. Tres números para RGB. Pero los números solos no le dicen a una pantalla qué mostrar. Un espacio de color fija ese modelo. Define los primarios exactos, y el blanco exacto, para que los mismos números signifiquen el mismo color en un dispositivo real, cada vez. Algunos espacios son incluso físicos: un libro de muestras impresas, cada una con un nombre y un número, que comparas a ojo."

## Beat 2 — Color Gamut
"Una vez definido un espacio, solo puede alcanzar algunos colores, no todos. Ese conjunto alcanzable es su gamut. Para un sistema de tres primarios, dibujamos el gamut como un triángulo. Cada punto dentro del triángulo es un color que el espacio puede reproducir, mezclando sus tres primarios en cantidades diferentes. Cada punto fuera está fuera de alcance. Dos coordenadas bastan para ubicar cualquier color que contiene el triángulo: su x y su y en el diagrama."

## Beat 3 — The chromaticity diagram
"Ahora conoce el mapa debajo de cada gamut: el diagrama de cromaticidad. Cada color que un ojo humano puede ver tiene su lugar en él, fijado por dos coordenadas: su x y su y. Trázalos todos, y llenan esa extraña forma de calzador. Su borde curvo es el lugar espectral: luz espectral pura, una longitud de onda a la vez. El borde recto es la línea de púrpuras: los dos extremos mezclados, que ninguna longitud de onda única puede producir. Cada triángulo de gamut vive dentro de este calzador, y ninguno puede llenarla jamás."

## Beat 4 — Primary Colors
"Los primarios son los ingredientes: las tres luces, o colorantes, desde los que se mezcla todo lo demás. Cambia un primario, y cambias todo el triángulo. sRGB y Adobe RGB usan el mismo modelo RGB, y comparten sus primarios rojo y azul. Pero Adobe RGB elige un primario verde más verde, más saturado. Esa única esquina se estira hacia afuera, el triángulo crece, y el espacio puede reproducir verdes y cianes vivos que sRGB simplemente no puede alcanzar."

## Beat 5 — Remapping is geometry
"Mover un color de un espacio de color a otro suena abstracto, pero imagínalo como geometría. Un color es un punto en un espacio tridimensional, y un gamut es un volumen: en un diagrama de cromaticidad, su sombra es un triángulo. El remapeo levanta todo el volumen y lo traslada al nuevo espacio: estirado, rotado, cizallado. Entre dos espacios RGB, ese movimiento es una matriz de tres por tres. Los puntos que caen fuera del nuevo volumen no tienen hogar: se recortan, o se comprimen de nuevo hacia adentro. Y hay una trampa cuando el nuevo gamut es más grande. Tus valores de código son una cuadrícula: a ocho bits, doscientos cincuenta y seis pasos por eje. Extiende esa cuadrícula sobre un volumen mayor, y cada paso cubre más color. Los colores del espacio menor terminan usando solo una fracción de los códigos: efectivamente menos bits por color, una cuantización más gruesa, un banding más cerca de lo que crees. Por eso las conversiones a gamut amplio pertenecen a los dieciséis bits, o al punto flotante."

## Beat 6 — White points: white is a definition
"El blanco parece obvio, hasta que tienes que definirlo. En un espacio de color, el blanco es un punto elegido, no un hecho de la naturaleza. D65 significa un blanco como la luz diurna promedio, a seis mil quinientos kelvin. D50 es más cálido, a cinco mil kelvin. Esos números son temperaturas de color: el color de un cuerpo negro calentado hasta brillar. Elige la luz diurna como tu blanco, luego corrige una foto tomada bajo luz interior naranja, y toda la imagen pelea contigo. Blanco equivocado, colores equivocados."

## Beat 7 — Transfer function
"Por último, un espacio necesita una función de transferencia: cómo la luz se convierte en señal, y de vuelta. En la cámara, la OETF, la función de transferencia optoelectrónica, convierte la luz de la escena en una señal de imagen. En la pantalla, la EOTF hace lo inverso, convirtiendo la señal de nuevo en luz. Une las dos y obtienes la OOTF, desde la luz de la escena hasta la luz mostrada, normalmente no lineal por diseño. La próxima vez, profundizaremos en las funciones de transferencia."
