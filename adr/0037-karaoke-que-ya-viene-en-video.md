# 0037 — Karaoke que ya viene en video

- Estado: Aceptado
- Fecha: 2026-12-26
- Origen: propuesta [049](../propuestas/049-karaoke-en-video.md), quinta de la lista de features del usuario
- Relacionados: [0003](0003-fuente-de-audio.md), [0035](0035-canciones-instrumentales.md) y [0036](0036-imagen-o-video-de-fondo.md)

## Contexto
Un karaoke en video trae la letra dibujada. Hay que reproducirlo tal cual en la Biblioteca, la cola, la segunda pantalla y las copias, sin otro reproductor que mantener.

## Decisión
1. **Es una canción instrumental con su video de fondo.** `fuente.instrumental: true`, `fuente.tal_cual: true` y `estilo.fondo_medio` con el video, en «Ajustar» y sin oscurecer. La letra queda vacía.
2. **Está lista sin letra.** `tal_cual` quita `SIN_LETRA` de los motivos para no estar lista, y la canción nace lista.
3. **Nada encima del video:** ni título, ni letra, ni indicadores.
4. **El audio suena aparte.** El video va mudo y sigue al audio de la canción, como cualquier fondo (ADR 0036 §5). El volumen, la ganancia y la cola no cambian.
5. **El video se prepara en el mismo trabajo que el audio**, en segundo plano. De YouTube se descarga además la imagen, hasta 1080p. `fuente.video_pendiente` guarda para qué se quiere, por si hay que reintentar. El video resultante dura lo mismo que el audio y se guarda en `fondos/`.
6. **«Usar como fondo».** Quitar `tal_cual` deja una canción instrumental normal con el video detrás: se le puede poner letra.
7. **Límite** de 20 minutos por video.

## Pendiente: reproducir YouTube sin descargar
Necesita su propia prueba técnica y otro ADR: carga contenido externo (ADR 0008), exige conexión y hay videos que no se dejan incrustar. No bloquea lo anterior.

## Alternativas descartadas
- **Un tipo de canción nuevo con su reproductor:** duplica la cola, la segunda pantalla, la exportación y las copias.
- **Reproducir el archivo original:** hay códecs que la app no admite.

## Consecuencias
- Una versión anterior ve la canción sin pistas, como las instrumentales (ADR 0035).
- El audio y el video ocupan espacio por separado; el video, unos 60 MB cada 4 minutos, y más si hay mucho movimiento. Medido con 25 s de un video real a 1080p: con 2,5 Mb/s y CRF 33 eran 85 MB (PSNR 40,2); con 1,5 Mb/s y CRF 38, 62 MB (PSNR 40,0) en el mismo tiempo. `maxrate` no limita en este modo.
