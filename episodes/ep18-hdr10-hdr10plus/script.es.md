# What is HDR10 and HDR10+? — Español

Machine-draft subtitles text (sentence-aligned with the English narration). The recorded narration is English only; these are the published subtitle tracks.

## Beat 1 — The Open Baseline

El episodio HDR dejó dos nombres compartiendo un solo pasaje: HDR10 y HDR10+.

Este episodio les da el suyo propio.

Empecemos por HDR10.

En 2015, la Consumer Electronics Association — el organismo hoy llamado Consumer Technology Association — lo anunció: no una tecnología nueva, sino un perfil, una receta fija armada con piezas que esta serie ya ha conocido.

La curva PQ, ST 2084, del episodio PQ.

El color Rec. 2020.

Diez bits.

Y un ingrediente nuevo: los metadatos, un pequeño bloque de números que viaja con la imagen y la describe.

La receta era abierta, y gratuita para cualquiera que quisiera construir sobre ella.

Se convirtió en el piso de toda la industria: la base obligatoria del Blu-ray Ultra HD — cada disco HDR lo lleva, y cada reproductor tiene que reproducirlo — y el único formato HDR que toda pantalla HDR debe reproducir.

Sea lo que sea lo demás que una pantalla admita, admite esto.

## Beat 2 — Metadata Steers the Curve

El ingrediente nuevo son los metadatos, así que desarmémoslos.

Vienen en dos partes.

La primera, estandarizada como ST 2086, describe la pantalla de masterización, la pantalla en la que se terminó la película: sus primarios rojo, verde y azul, su punto blanco, y la luz más brillante y más tenue que podía mostrar.

La segunda parte describe la película misma: MaxCLL, el píxel más brillante de toda la película, y MaxFALL, el promedio de cuadro más brillante.

Ahora el punto clave: nada de esto toca los píxeles.

Una imagen PQ es absoluta: cada valor es un brillo real, hasta diez mil nits.

Tu televisor casi seguro no puede alcanzar el brillo que usó el máster, así que antes de poder mostrar algo, tiene que replanificar la imagen para su propio rango, más pequeño.

Esa replanificación es el tone mapping, y los metadatos son su entrada.

Sabiendo dónde llegaba la pantalla de masterización, y dónde llega realmente la película, el televisor traza su curva entre esos números y su propio pico: fiel donde puede serlo, atenuando con suavidad donde no puede.

Sin los metadatos, estaría adivinando: recortando todo lo que supera su propio pico, o aplastando toda la imagen hacia abajo y oscureciéndolo todo.

Los metadatos no cambian ningún píxel.

Orientan el cálculo por el que pasa cada píxel.

## Beat 3 — Scene by Scene

Pero una sola descripción tiene que servir para toda la película, y las películas no son uniformes.

Imagina una película masterizada a cuatro mil nits por una sola explosión, e iluminada a la luz de las velas en todo lo demás.

La curva estática se planifica alrededor de la explosión.

Escena tras escena a la luz de las velas queda entonces comprimida en la parte baja de un rango que nunca usa: más tenue y más plana de lo que fue masterizada.

La descripción es verdadera.

Solo que es verdadera para la escena equivocada.

En 2017, Samsung, Panasonic y 20th Century Fox formaron una alianza en torno a la solución: HDR10+, sus metadatos dinámicos estandarizados como ST 2094-40, abierto y libre de regalías, como el propio HDR10.

La solución es dejar de describir la película una sola vez, y empezar a describirla escena por escena.

En la masterización, cada escena se mide y recibe sus propios metadatos: su píxel más brillante, su brillo promedio, cómo se reparte su luz entre lo oscuro y lo claro, y parámetros para la propia curva de tonos.

Los metadatos se actualizan ahora en cada corte, y la pantalla vuelve a trazar su curva para la escena que está mostrando de verdad.

La escena a la luz de las velas se planifica como una escena a la luz de las velas.

La explosión se planifica como una explosión.

## Beat 4 — An Extra Layer

Y aquí está lo que le permitió extenderse: HDR10+ es HDR10, más una capa.

Debajo de los metadatos dinámicos está la misma imagen PQ, con los mismos metadatos estáticos de siempre.

Una pantalla que solo habla HDR10 nunca ve la capa extra.

Lee los números estáticos y hace el tone mapping como siempre lo hizo: el mismo flujo se reproduce, correctamente, en la pantalla más antigua.

Una pantalla que habla HDR10+ lee también la capa, y replanifica en cada escena.

Nada en la imagen cambió.

Lo que cambió es cuánto del plan viaja con ella: una descripción para toda la película, o una nueva en cada corte.

Queda un sistema de metadatos dinámicos: el que vino antes que todo esto, y el que no es abierto.

Ese es el próximo episodio.
