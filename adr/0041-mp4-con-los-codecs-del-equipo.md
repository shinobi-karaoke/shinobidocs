# 0041 — MP4 con los códecs del equipo

- Estado: Aceptado
- Fecha: 2026-12-26
- Origen: propuesta [008](../propuestas/008-formato-de-video-de-maxima-compatibilidad.md) y petición del usuario: el códec lo pone el equipo, no la app
- Amplía: [0019](0019-exportacion-de-video-render-por-fotograma-y-worker-pyav.md) §5

## Decisión
1. **Tercer formato, `mp4_h264`:** H.264 y AAC en MP4. MKV sigue siendo el predeterminado.
2. **La app no codifica H.264 ni AAC por su cuenta.** Prueba, por orden, `h264_nvenc` y `h264_amf` (la tarjeta gráfica, con el controlador de su fabricante) y `h264_mf` (Windows). El sonido es siempre `aac_mf`, de Windows.
3. **`libx264` y el AAC de FFmpeg no se usan nunca,** aunque la rueda de PyAV los traiga. Si el equipo no aporta los suyos, el formato sale como no disponible.
4. **La comprobación codifica un fotograma de verdad** a la medida máxima de cada proporción, y otra vez a la medida pedida al exportar. Que el codificador exista no dice que el equipo lo tenga.
5. **Calidad constante,** sin fotogramas B, con perfil High en las tarjetas gráficas, y con el índice al principio del archivo.

## Medidas (Windows 11, NVIDIA y AMD)
- Los tres codificadores devuelven todos los fotogramas en orden, y un clic en el segundo 1 suena en su sitio (menos de 10 ms).
- 1080p a 30 FPS: 6,1 MB por minuto, frente a 2,4 MB en MKV. Tarda parecido.

## Límites
- **Solo Windows.** La rueda de Mac no trae la conexión con el códec del sistema. Allí haría falta codificar en la ventana de exportación.
- **Las gráficas Intel** usan el codificador de Windows; no se han probado aparte.
- Las ediciones «N» de Windows no traen códecs: hay que instalar su paquete de medios.
