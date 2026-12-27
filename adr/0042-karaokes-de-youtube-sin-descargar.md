# 0042 — Karaokes de YouTube sin descargar

- Estado: Aceptado
- Fecha: 2026-12-27
- Origen: petición del usuario (2026-12-27); resuelve el pendiente del ADR [0037](0037-karaoke-que-ya-viene-en-video.md)
- Relacionados: [0003](0003-fuente-de-audio.md), [0008](0008-seguridad-de-electron-y-protocolos-propios.md), [0017](0017-ventana-secundaria-sesion-en-vivo-y-cola-de-reproduccion.md) y [0038](0038-sala-en-red-local.md)

## Contexto
Descargar cada karaoke ocupa decenas de MB. En una sala con invitados conviene poder reproducir sin guardar, y conservar qué se pidió para descargarlo después.

Prueba (2026-12-27, un video público, una conexión): resolver las direcciones tarda unos 3 s; después el primer byte llega en 0,1 s, a más de 60 Mb/s, también a mitad del archivo. Caducan a las 6 h. Imagen y sonido vienen en archivos separados.

## Decisión
1. **La app lee el video directamente,** sin el reproductor de YouTube ni contenido web externo en la ventana.
2. **Es un karaoke en video** (ADR 0037) con `fuente.directo: true` y sin archivos: nace listo y no necesita audio en disco. Se guarda el enlace, nunca las direcciones directas.
3. **El worker resuelve las direcciones** (`resolver-youtube`) cada vez que hace falta. Main las guarda en memoria hasta poco antes de que caduquen.
4. **Las sirve main** por `shinobi-media://<id>/`, con las mismas rutas lógicas del audio y `directo/video`. El renderer no recibe direcciones externas y la CSP no cambia.
5. **Sincronía:** el audio se carga entero en memoria, como en cualquier canción, y lleva el reloj. El video va mudo y lo sigue (ADR 0036 §5).
6. **La siguiente de la cola se resuelve con antelación.**
7. **«Descargar»** convierte la canción en un karaoke en video normal.

## Seguridad
Main solo pide direcciones `https` de `googlevideo.com` devueltas por el worker, sin seguir redirecciones a otros dominios. Solo se sirven canciones con `fuente.directo`.

## Límites
- Exige conexión y depende de YouTube, igual que la descarga. No se exporta, ni se separa la voz, ni se incluye el video en las copias.
- Hasta 1080p.

## Alternativas descartadas
- **Reproductor incrustado:** anuncios, videos que no se dejan incrustar y contenido web externo en la app.
- **Descarga temporal que se borra:** ocupa el disco durante la sala y tarda más en empezar.

## Consecuencias
- Una versión anterior ve la canción sin pistas.
