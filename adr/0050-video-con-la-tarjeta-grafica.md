# 0050 — Video más rápido con la tarjeta gráfica

- Estado: Aceptado
- Fecha: 2026-12-31
- Origen: propuesta [007](../propuestas/007-codificacion-de-video-por-hardware.md), aprobada por el usuario
- Amplía: [0019](0019-exportacion-de-video-render-por-fotograma-y-worker-pyav.md) §2, §4 y §11

## Medidas (Windows 11, Ryzen 5 7600, RTX 4070, PyAV 19.0.2)
**Codificadores probados con fotogramas de verdad:** funciona `av1_nvenc` (de 640 × 480 a 3840 × 2160). No funcionan `av1_amf` (la Radeon integrada no codifica AV1), `av1_qsv`, `vp9_qsv` (no hay Intel), `av1_mf` ni `av1_d3d12va`. VP9 solo existe en Intel.

**La codificación no es el cuello de botella.** El worker pasa casi todo el tiempo esperando fotogramas:

| Perfil | Espera de fotogramas | Conversión | Codificación |
|---|---|---|---|
| MKV 1080p30 | 92 % | 6 % | 1 % |
| MKV 2160p30 | 92 % | 5 % | 2 % |
| WebM 1080p30 | 85 % | 5 % | 9 % |
| WebM 2160p30 | 67 % | 10 % | 23 % |

La espera es sobre todo la captura: cada fotograma se capturaba al menos dos veces, para comprobar que no era el anterior.

**Resultado de cambiar las dos cosas** (canción de prueba, de principio a fin; medido sin fotogramas B, que después se dejaron como los elige la tarjeta):

| MKV | Antes | Con la tarjeta | Tiempo | Procesador del worker |
|---|---|---|---|---|
| 1080p30, 20 s | 20,8 s | 12,2 s | −42 % | 18,7 → 4,0 s |
| 1080p60, 20 s | 40,7 s | 26,7 s | −34 % | 38,8 → 8,2 s |
| 2160p30, 10 s | 33,3 s | 18,6 s | −44 % | 27,4 → 8,0 s |
| 2160p60, 10 s | 65,3 s | 36,4 s | −44 % | 51,8 → 15,7 s |

Con solo la franja del §5 y el codificador de siempre, el tiempo ya baja entre un 28 y un 32 %.

## Decisión
1. **Codificadores:** AV1 con `av1_nvenc`, `av1_amf` o `av1_qsv`; VP9 con `vp9_qsv`. El contenedor y el sonido no cambian. Nunca H.264 ni HEVC en estos formatos.
2. **Detección por prueba real,** en un comando aparte del worker (`codificadores-graficos`): si el controlador se cae o se cuelga, no afecta a nada más. Codifica 6 fotogramas a 1080 y a 2160 líneas, los vuelve a leer y exige que estén todos, a su medida y con 35 dB o más. El resultado se guarda en `exportacion/graficos.json` y se repite al cambiar la tarjeta, su controlador, PyAV o la propia prueba.
3. **Vuelta automática:** si falla al abrir, a mitad o al terminar, el proceso muere o pasan 60 s sin avanzar, main borra el temporal y repite el video entero con el codificador de siempre. Un archivo AV1 no puede cambiar de codificador a mitad. El error `CODIFICADOR_GRAFICO` es interno y no llega a la interfaz. La tarjeta no se vuelve a ofrecer hasta reiniciar, salvo que sin ella también falle.
4. **Calidad constante** equivalente: en NVIDIA, `cq` = CRF + 5. Las equivalencias de AMD e Intel **no están medidas**; por eso ahí la casilla viene sin marcar.
5. **Franja de control en la captura:** la ventana de exportación mide 8 líneas más, con el número de fotograma en blanco y negro. Main lee el número, recorta la franja y sabe con certeza qué fotograma tiene: basta una captura. Si la franja no se puede leer, se vuelve al método de siempre. No se usa con un video de fondo, que llega a la pantalla aparte de la letra.
6. **La franja se usa en todos los videos,** con o sin tarjeta gráfica, salvo con video de fondo o un karaoke tal cual. Con el equipo saturado, el método anterior entregó fotogramas atrasados o negros en 10 de 10 videos, porque dos capturas seguidas pueden traer el mismo cuadro viejo; con franja, en 0 de 10 (640 × 480, 6 exportaciones a la vez y 8 procesos ocupando el procesador). Se espera el número hasta 3 s antes de volver al método anterior. En Mac y Linux no se ha medido.
7. **Estimación:** factor propio (`factor_graficos`), que se aprende aparte. Un video repetido no cuenta.
8. **Mac:** no se prueba ni se ofrece. VideoToolbox no codifica AV1 ni VP9.

## Calidad y tamaño
Mismos fotogramas de origen, sin pérdida; solo la pista de video:

| Contenido | Codificador | Tamaño | PSNR-Y medio | Peor fotograma | SSIM |
|---|---|---|---|---|---|
| 1080p30, fondo en movimiento | SVT-AV1 | 867 kB | 51,4 dB | 45,1 dB | 0,9970 |
| | `av1_nvenc` | 933 kB (+8 %) | 52,2 dB | 49,7 dB | 0,9973 |
| 1080p60, fondo fijo | SVT-AV1 | 993 kB | 53,6 dB | 45,0 dB | 0,9980 |
| | `av1_nvenc` | 1137 kB (+14 %) | 52,9 dB | 50,0 dB | 0,9974 |
| 2160p30, fondo fijo | SVT-AV1 | 565 kB | 52,5 dB | 46,7 dB | 0,9974 |
| | `av1_nvenc` (`cq` 41) | 569 kB (+1 %) | 52,5 dB | 50,3 dB | 0,9974 |

A 2160 líneas se midió con `cq` 41 y la app usa 40.

Los fotogramas capturados con franja se compararon con los de una captura lenta (100 ms de reposo por fotograma): 930 de 930 iguales, en tres perfiles (se comparó uno de cada 16 píxeles, solo el canal verde). A 640 × 480 se compararon enteros en ese canal: 72 de 72, en 6 exportaciones con y sin la tarjeta.

## Límites
- AMD e Intel no se han probado. La prueba del §2 decide en cada equipo si funcionan, pero no dice si el tamaño es bueno.
- El CI no tiene tarjeta gráfica: las pruebas la simulan. Con una de verdad: `uv run pytest -m grafica`.
- En Linux la clave del controlador es el núcleo y la versión de NVIDIA.
