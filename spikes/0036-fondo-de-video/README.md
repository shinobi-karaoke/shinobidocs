# Fondo de video: ¿se exporta el fotograma exacto?

- Fecha: 2026-12-26. Equipo: Windows 11, RTX 4070, Electron 45.
- Decisión: [ADR 0036](../../adr/0036-imagen-o-video-de-fondo.md)

## Método
`generar.py` crea videos de 1080p con su número de fotograma dibujado en barras. `medir.cjs` los busca uno a uno en un `<video>` dentro de una ventana offscreen como la de exportación, captura y lee las barras.

## Resultado
| Video | Fotograma completo cada | Exportar a | Mal | Buscar | Capturar |
|---|---|---|---|---|---|
| H.264, 24 FPS | 48 | 30 | 0 de 180 | 16 ms | 51 ms |
| H.264, 24 FPS | 48 | 24 | 0 de 180 | 17 ms | 55 ms |
| H.264, 30 FPS | 250 | 30 | 0 de 180 | 96 ms | 56 ms |
| H.264, 30 FPS | 250 | 24 | 0 de 180 | 124 ms | 57 ms |
| VP9, 30 FPS | 128 | 30 | 0 de 180 | 30 ms | 44 ms |
| VP9, 30 FPS | 128 | 24 | 0 de 180 | 33 ms | 42 ms |

- El fotograma siempre es el pedido si se busca en su centro: `(fotograma + 0,5) / fps`.
- Buscar cuesta más cuanto más separados están los fotogramas completos.

## Sin medir
macOS, Linux, 4K, videos de FPS variable y equipos sin tarjeta gráfica.
