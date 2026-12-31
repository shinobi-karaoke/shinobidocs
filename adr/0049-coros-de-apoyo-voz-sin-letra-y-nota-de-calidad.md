# 0049 — Coros de apoyo por palabras, voz sin letra, nota de calidad y partes

- Estado: Aceptado
- Fecha: 2026-12-31
- Origen: propuestas [068](../propuestas/068-completar-la-letra-con-lo-que-se-oye.md), [066](../propuestas/066-coros-de-apoyo-con-un-solo-cantante.md), [072](../propuestas/072-nota-de-calidad-del-karaoke.md) y [052](../propuestas/052-estructura-de-la-cancion.md)
- Amplía: [0006](0006-persistencia-y-modelo-de-datos.md) (modelo de la letra), [0029](0029-reparto-de-la-letra-entre-cantantes-y-coro.md), [0030](0030-voz-original-en-las-lineas-de-coro.md) y [0047](0047-funciones-opcionales-e-instalacion-por-piezas.md) (protocolo del worker)

## Contexto
- Un eco al final de un verso lo canta el coro, pero hasta ahora solo se podía marcar una línea entera.
- La sincronía ya sabía qué voz quedaba sin asignar y no lo decía.
- Tras preparar muchas canciones no se sabe cuáles escuchar primero.
- La letra no sabe qué es el estribillo.

## Decisión

### 1. Datos nuevos
Todos opcionales y con lectura tolerante. El esquema de la canción no sube: lo guardado abre igual.

```jsonc
"letra": {
  "voz_sin_letra": [ { "desde_ms": 72100, "hasta_ms": 76000,          // tiempo de audio
                       "propuestas": [ { "texto", "inicio_ms", "fin_ms", "confianza", "palabras": [ { "inicio_ms", "fin_ms" } | null ] } ] } ],
  "lineas": [ { …, "palabras_coro": [[3, 5]],                          // palabras 3 y 4
                   "seccion": "estribillo" } ]                         // aquí empieza
},
"calidad": { "nota": "buena | repasar | revisar", "tramos": [ { "desde_ms", "hasta_ms", "motivo": "inicio" } ], "palabras": [ { "ms", "escrita", "oida" } ], "segunda_escucha": true, "huella": "…", "fecha": "…" },
"fuente": { "eleccion": { "coros": true } }
```

Una versión anterior los descarta al guardar: se pierden las marcas, no la letra.

### 2. Palabras de coro: por posición, en la línea

| Opción | Pros | Contras |
|---|---|---|
| **A. `palabras_coro` en la línea, por posición** | Vale sin sincronía por palabra; sobrevive a volver a sincronizar, que rehace `palabras` | Hay que moverla al corregir el texto |
| B. `palabras[].parte` (la puerta que dejó el ADR 0029) | Va con la palabra | Sin tiempos por palabra no hay dónde guardarla, y cada sincronía la borra |
| C. Los paréntesis del texto mandan | Sin datos nuevos | Marca sin preguntar, y no todo paréntesis es un coro |

Se elige **A** (`shared/apoyo.ts`):
- Forma canónica al escribir: tramos ordenados y dentro del texto. Con todas las palabras, la línea pasa a `parte: "coro"`; en una línea de coro no se guardan.
- Al corregir el texto, cada palabra que sigue conserva su marca; una añadida la hereda si sus dos vecinas son de coro. Vale en el editor preciso, en `letras.editarTextoLinea` y en la vista Letra, donde la línea corregida es nueva y se empareja con la que sustituye.
- Al mover una línea, la marca va con el texto.
- Sola no es «reparto»: no crea zonas, carriles ni insignias. Sí cuenta para el color del Coro, el nivel de la voz y la casilla del video.
- La envolvente del ADR 0030 toma los tiempos de esas palabras; sin tiempos por palabra, la parte de la línea que les toca por su largo, que es como avanza el barrido.

### 3. Sincronizar sin que el coro mueva a la voz principal
`alinear-letra` recibe por línea `coro: [índices]`. El camino puede **saltarse** un tramo de coro pagando 4 por sonido: si suena, se alinea; si no cabe o no se oye, se salta y la voz principal queda donde estaba. Una línea de coro saltada se busca sola entre sus vecinas, porque suena a la vez. La confianza de una línea es la de sus palabras principales.

Medido con 4 canciones reales y 66 palabras de coro, comparando los inicios de 804 palabras principales:

| Letra | Principales movidas > 1 s | Coros saltados |
|---|---|---|
| Con el coro correcto | 0 | 17 |
| Con un coro que no suena, saltable | 2 | 36 |

Con un coste menor se saltan coros que sí suenan (hasta 39 de 66) y dos palabras principales se van más de 2 s. Con un coste mayor (6) se salta menos el que no suena: 24.

«Tiene coros de apoyo» (`fuente.eleccion.coros`) trata como coro, solo al escuchar, lo que va entre paréntesis y no está marcado. No escribe nada en la letra.

### 4. Voz sin letra
- `alinear-letra` devuelve `sin_letra`: voz fuera de las líneas (±200 ms), uniendo huecos de menos de 600 ms, con 800 ms de voz o más. Además debe **articular**: 6 sonidos o más, o al menos 2 a menos de 7 dB del nivel fuerte. Eso descarta los ecos y respiraciones medidos (0 a 2 sonidos, 9 a 20 dB por debajo).
- `transcribir-voz` acepta `tramos` y escucha solo esos. Descarta las despedidas y créditos que el modelo inventa en los silencios. Con `palabras: true` devuelve cada palabra oída.
- Cada propuesta se alinea **dentro de su tramo** (`ventana`). Por debajo de 0,35 de confianza no se enseña: pasan 32 de 35 versos reales y 15 de 175 frases inventadas puestas sobre voz de verdad; sobre ecos, ninguna de 25 (máximo 0,16).
- `letras.guardarTiempos` admite `nuevas` y `quitadas`: el editor puede añadir líneas y quitar solo las que añadió en esa visita. Así añadir y deshacer usan el guardado de siempre.

### 5. Nota de calidad
`shared/calidad.ts`, pura. Compara el **final** de cada palabra de la letra con el de la segunda escucha: el transcriptor adelanta cerca de 1 s el inicio de la primera palabra de cada verso, y el final no.

- Una línea está en duda si la mediana de sus palabras se separa más de 800 ms, si la sincronía no la entendió (< 0,2) y la otra escucha no lo desmiente, o si la sincronía, con confianza de 0,4 o más, la pondría a más de 800 ms.
- **Primera palabra estirada.** La confianza no la ve: una línea con 0,74 empezaba casi 8 s antes. Una primera palabra de 1,5 s o más está en duda si la segunda escucha, o el `.lrc` de origen, la empieza 700 ms después o más. Sin otra fuente, si dura 3 s o más con 1 s de silencio dentro (`alinear-letra` devuelve `silencios`). El `.lrc` solo se conoce en la preparación: sincronizar sustituye sus tiempos.
- **Palabra oída distinta**, con seguridad de 0,9 o más. Cuenta 0,1 líneas, o 0,25 si otra versión de la letra coincide con lo oído. Se enseña como «comprueba», aparte de los minutos. La app no guarda otras versiones de la letra: `calcularCalidad` las admite, pero hoy nadie se las pasa.
- No se juzgan los coros, las líneas que suenan a la vez ni las dadas por buenas.
- **Buena**: hasta un 4 % de líneas en duda (o una) y el 93 % de las palabras a menos de 500 ms, sin voz sin letra que parezca letra. **Para repasar**: hasta el 16 % (o dos) y el 85 %. **Para revisar**: el resto.
- Con varias voces no cuenta el porcentaje de palabras sueltas: el transcriptor salta de una voz a otra. Un dúo hecho a mano pasa así de «para revisar» a «buena».
- `huella` resume texto, tiempos, desfase y lo que canta el coro. Si no coincide con la letra de ahora, la nota no se enseña; nadie tiene que acordarse de borrarla.
- En la preparación, la segunda escucha solo se hace con tarjeta gráfica. Un fallo no detiene la preparación.

Comprobado con 68 canciones (2244 líneas): señala 25 inicios adelantados y 64 palabras; coincide en 56 con la nota del método de la prueba, y ninguna pasa de «revisar» a «buena». El usuario escuchó 13 y las aprobó todas, con 0 a 4 fallas: 6 salen «buena», 7 «para repasar» y ninguna «para revisar». Mover 1,2 s una de cada tres líneas, o la letra entera, da «para revisar» en las 4 canciones probadas.

### 6. Partes de la canción
`lineas[].seccion` marca dónde empieza una parte. Es del sitio, no del texto: al intercambiar dos líneas se queda. Las sugerencias salen del grupo de versos seguidos que más canción cubre al repetirse.

## Consecuencias
- El protocolo del worker cambia de forma aditiva: sin los argumentos nuevos se comporta igual.
- La respuesta de `voz:sincronizar` pasa de una lista a `{ lineas, sin_letra }`. Es interna.
- Límites conocidos: un coro que suena **encima** de la voz principal no se puede situar con precisión, y sus palabras se reparten en el sitio que queda. La nota no ve errores de texto que suenen parecido. Un «oh» aislado puede señalarse como voz sin letra.
- Una segunda escucha errónea puede bajar la nota de una canción bien hecha: por eso dice «conviene escuchar» y no impide nada.
