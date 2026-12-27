# 049 — Reproducir un karaoke que ya viene en video

- Estado: Aceptada en parte (2026-12-26)
- Origen: Usuario (2026-12-24)
- Fecha: 2026-12-24
- Relacionadas: [ADR 0003](../adr/0003-fuente-de-audio.md), 046, 048 y 050

## Problema
Hay muchos karaokes ya hechos en video, con la letra incrustada. Hoy la app solo aprovecha su audio y hay que rehacer la letra.

## Propuesta
Añadir un video, desde un archivo o un enlace, que se guarda en el equipo y se reproduce tal cual, a pantalla completa y en la cola, sin separación, letra ni editor.

Con YouTube, tres tratamientos (usuario, 2026-12-26): reproducirlo sin descargar, descargar el video o descargar solo el audio.

Reproducir sin descargar exige una **prueba técnica** del reproductor incrustado de YouTube dentro de Electron: hay videos que no permiten incrustarse, la app hoy no carga contenido web externo (ADR 0008) y falta comprobar la segunda pantalla, la cola y si sus condiciones permiten poner algo encima.

## Valor y coste
- Valor: alto para fiestas: la canción queda disponible en lo que tarda la descarga.
- Coste estimado: M. Tipo de canción nuevo, descarga con imagen, reproductor, segunda pantalla y cola.
- Riesgos o dudas abiertas:
  - Convivencia en la Biblioteca: distinguir estas canciones de las hechas en la app.
  - No se pueden cambiar estilo, letra ni cantantes.
  - Descargar video aumenta el espacio y la exposición legal frente a descargar solo audio.
  - Alternativa sin descarga: el reproductor incrustado de YouTube, con anuncios y conexión obligatoria.

## Decisión
2026-12-26: el usuario la aprueba como quinta de la lista. Hecho descargar el video o solo el audio, y usar un video del equipo ([ADR 0037](../adr/0037-karaoke-que-ya-viene-en-video.md)). Pendiente reproducir desde YouTube sin descargar, con su prueba técnica.
