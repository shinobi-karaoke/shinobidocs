# 0051 — Preparar la letra por lo que se oye

- Estado: Aceptado
- Fecha: 2026-12-31
- Origen: propuestas [069](../propuestas/069-elegir-la-letra-por-lo-que-se-oye.md), [070](../propuestas/070-letras-junto-al-archivo-de-audio.md), [071](../propuestas/071-tema-de-cada-disco-desde-su-portada.md) y [073](../propuestas/073-mejoras-de-la-preparacion-por-lotes.md)
- Cambia: [0025](0025-preparacion-desatendida-y-datos-de-la-cancion-automaticos.md) (elección de la letra y orden de la cola)

## Contexto
La preparación comparaba los tiempos de cada letra con el volumen de la voz. Una letra correcta con tiempos de otra versión parecía equivocada: se detuvo en 32 de 68 canciones, y 26 de ellas tenían una letra que coincidía en un 80 % o más con lo cantado.

## Decisión
1. **Elegir la letra.** Las candidatas con el mismo texto cuentan como una.
   - Con «Escribir la letra», gana la que más se parece a lo oído, desde un parecido de 0,5.
   - Solo con «Sincronizar», se alinean hasta cuatro y gana la que mejor encaja: confianza media de 0,35 o más y, como mucho, un 35 % de líneas sin encontrar.
   - Si ninguna llega, la app pregunta y dice por qué. Sin esas funciones, vale la regla de 0025.
   - Si solo hay un texto y sus tiempos ya encajan, no se escucha: ahorra minutos.
2. **`.lrc` junto al audio.** Se busca por el mismo nombre en la misma carpeta y se copia a `<canción>/fuente/letra.lrc`. No se siguen enlaces, el tope es el de la importación (512 KB) y tiene que ser un LRC válido. La interfaz recibe el nombre, nunca la ruta. La copia no viaja en los paquetes.
3. **Pulir la letra que puso la app.** Las líneas enteras entre paréntesis quedan como coro, los versos de más de 50 letras se parten por la pausa más larga y se descarta lo escrito que no aparece en la voz (confianza menor de 0,1). A las muletillas de video («Gracias por ver el video», «Suscríbete al canal») se les pide 0,5, porque en los solos se alinean con el ruido. La letra del usuario no se toca.
4. **Cola.** La siguiente separación espera mientras se escucha la canción recién separada. En el diario solo consta «en curso» lo que se está procesando, y lo heredado se vuelve a guardar en una sola escritura.
5. **Primera palabra de cada línea** (`alineacion.py`). Si dura 1,5 s o más y tiene dentro un silencio de 400 ms, empieza donde vuelve la voz por última vez. Las sílabas sueltas («oh-oh») necesitan 1 s de silencio, porque callan de verdad entre una y otra. Un instante de hasta 40 ms sobre la cola del verso anterior, a 600 ms o más de la palabra siguiente, se corrige igual. Los inicios puestos a mano no se mueven. No se usan los tiempos de la escucha ni del `.lrc`: solo mejorarían unas tres líneas más de 2244 y cambiarían el protocolo.
6. **Tema con la portada.** La interfaz compone el fondo (1920 × 1080, dos tintas) y lo manda como JPEG por `fondos:guardarImagen`, con la misma validación que la portada. Es un `fondo_medio` normal: el formato de los temas no cambia.

## Cifras
| Medida | Resultado |
|---|---|
| Parecido de la mejor letra con lo oído | ≥ 0,8 en 58 de 68; la peor, 0,51, está en un idioma sin soporte |
| Parecido de una letra ajena (4556 pruebas) | 0,116 como máximo |
| Confianza al alinear la letra propia | 0,41 o más; 0,32 en el idioma sin soporte |
| Confianza al alinear una ajena (4 canciones, 12 letras cada una) | de 0,13 a 0,31 |
| Muletillas de video descartadas | 95 de 95 (con el mínimo general de 0,1 se quedaba casi la mitad) |
| Primeras palabras estiradas que otra fuente delata | de 27, quedan a 500 ms o menos 18 (antes, 0) y a 1 s o menos 24 (antes, 5); error mediano de 2230 a 330 ms |
| Otras primeras palabras de 1,5 s o más | cambian 8 de 45, todas con un silencio dentro |
| Tres canciones sincronizadas a mano | cambia un inicio, a mejor; el resto, igual |

Descartar por debajo de 0,1 tiene un coste: en canciones con buena letra, 22 de las 94 líneas descartadas sí se cantaban.

## Alternativas
- **Seguir con los tiempos y bajar el umbral**: aceptaría letras de otras versiones.
- **Preguntar siempre que haya varias**: es lo que detenía casi la mitad del lote.
- **Leer el `.lrc` en su sitio cada vez**: el archivo puede moverse o cambiar, y obligaría a guardar una ruta.

## Consecuencias
- Un lote separa algo más despacio, a cambio de tener canciones terminadas desde el principio.
- El margen entre la peor letra propia (0,32) y la mejor ajena (0,31) es pequeño y la muestra de ajenas, de 4 canciones. Hay que revisarlo con más casos.
- `preparacion.eleccion.metodo` es opcional: las canciones guardadas se abren igual.

## Comprobado con audio real (2026-12-31)
El alineador corregido, sobre 9 canciones con primeras palabras estiradas: las 7 líneas que otra fuente delataba por 4 s o más quedan a menos de 0,5 s del `.lrc`. Una canción que el usuario dio por perfecta no cambia.
