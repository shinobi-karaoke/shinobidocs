# 0036 — Imagen o video de fondo

- Estado: Aceptado
- Fecha: 2026-12-26
- Origen: propuesta [048](../propuestas/048-imagen-o-video-de-fondo.md), cuarta de la lista de features del usuario
- Relacionados: [0008](0008-seguridad-de-electron-y-protocolos-propios.md), [0016](0016-catalogo-de-temas-e-identidad-de-artista-y-album.md), [0019](0019-exportacion-de-video-render-por-fotograma-y-worker-pyav.md) y [0027](0027-copia-de-seguridad-paquete-de-cancion-y-exportar-lrc.md)

## Contexto
El fondo es un color o un degradado. Hay que admitir archivos sin perder el fotograma exacto al exportar y sin que una versión anterior dé por dañadas las canciones.

La [prueba técnica](../spikes/0036-fondo-de-video/README.md) no dio ningún fotograma equivocado en 1080. Buscar es más lento si el video tiene los fotogramas completos muy separados.

## Decisión
1. **Datos.** `estilo.fondo` no cambia. Se añade `estilo.fondo_medio`, opcional y de lectura tolerante: `{ id, tipo: 'imagen' | 'video', ajuste: 'llenar' | 'ajustar', x, y, zoom, oscurecer }`. El color o degradado se ve en las franjas, si falta el archivo y en versiones anteriores, que ignoran el campo.
2. **Archivos.** Se guardan una vez en `fondos/` de la carpeta de datos, con el hash del archivo original como `id`: elegirlo otra vez no lo convierte de nuevo. Los temas y las canciones comparten el archivo.
3. **Importación en el worker.** La imagen pasa a JPEG de 3840 × 2160 como máximo, ya enderezada. El video se convierte siempre a WebM VP9: 1080p, 30 FPS y 10 minutos como máximo, 1,5 Mb/s como objetivo, sin audio, a ritmo constante y con un fotograma completo cada segundo. Así ocupa menos y se busca rápido.
4. **Acceso.** Main elige el archivo con su diálogo y lo sirve por `shinobi-media://fondos/<id>`, con lista blanca. El renderer no recibe rutas.
5. **Tiempo.** El video sigue el reloj de la canción (`tiempo % duración`): pausa y búsquedas incluidas. Se repite si es más corto. Con movimiento reducido se ve su primer fotograma.
6. **Exportación.** Antes de confirmar cada fotograma se busca el centro del que toca y se espera a `seeked`.
7. **Legibilidad.** `oscurecer` va de 0 a 80 % y empieza en 40 %. El aviso de contraste no se calcula sobre un medio; la propuesta 033 añade fondo de lectura y contorno.
8. **Copias y paquetes.** Incluyen los fondos que usan sus canciones y temas. Un paquete sin audio lleva las imágenes, pero no los videos. Los fondos sin uso se borran al arrancar, salvo que haya canciones o temas ilegibles.

## Alternativas descartadas
- **Un tipo nuevo en `estilo.fondo`:** las versiones anteriores rechazarían la canción entera.
- **Copiar el archivo en cada canción:** un tema con video se repetiría decenas de veces.
- **Componer el video en el worker:** duplica el encuadre y puede no coincidir con el reproductor.
- **H.264:** no es un formato libre y en Mac las ruedas de PyAV no traen `libx264`; en Windows sí (ADR 0019).
- **Guardar el video original:** admite códecs que la app no reproduce y archivos lentos de buscar.

## Consecuencias
- Importar un video tarda, porque se convierte: necesita progreso y cancelar.
- Un fondo de internet queda para la propuesta 050; aquí solo entran archivos del equipo.
- Falta medir macOS, 4K y equipos sin tarjeta gráfica.

## Revisión 2026-12-27: oscurecer el color o degradado
`estilo.oscurecer` (0 a 0,8, opcional) oscurece `estilo.fondo`; `fondo_medio` conserva el suyo. Ausente vale 0,4 con letra clara y 0 con letra oscura, también en canciones y temas de antes, por petición del usuario. Se aplica a los colores (`fondoVisible` en `shared/estilo.ts`), no con otra capa, así que el contraste, las muestras, el reproductor y la exportación usan lo mismo. Las versiones anteriores ignoran el campo. Ver la pregunta 0405.
