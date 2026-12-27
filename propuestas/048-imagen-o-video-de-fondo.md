# 048 — Imagen o video de fondo

- Estado: Aceptada (2026-12-26)
- Origen: Usuario (2026-12-24)
- Fecha: 2026-12-24
- Relacionadas: [ADR 0008](../adr/0008-seguridad-de-electron-y-protocolos-propios.md), [ADR 0019](../adr/0019-exportacion-de-video-render-por-fotograma-y-worker-pyav.md), 047 y 049

## Problema
El fondo solo puede ser un color o un degradado. A muchas personas les gusta cantar con una imagen o un video concretos detrás.

## Propuesta
Elegir una imagen o un video, desde un archivo o un enlace, que se guarda en el equipo. Se recomienda 16:9. Encuadre a gusto: llenar, ajustar, mover y acercar; y un control para oscurecer, de modo que la letra se lea.

## Valor y coste
- Valor: alto: es lo que más personaliza un karaoke.
- Coste estimado: L. Estilo y temas, medios locales, reproductor, segunda pantalla, exportación, copias y espacio en disco.
- Riesgos o dudas abiertas:
  - Exportar con video de fondo: cada fotograma debe coincidir. Requiere prueba técnica.
  - Contraste de la letra sobre una imagen: la comprobación actual solo conoce colores.
  - Un video corto debería repetirse; decidir también si sigue el tiempo de la canción al pausar y buscar.
  - Peso: decenas de MB por video, frente a unos 14 MB por canción.
  - La visión del MVP excluía imagen y video de fondo: hay que ampliarla.

## Decisión
2026-12-26: el usuario la aprueba como cuarta de la lista. Resuelta en el [ADR 0036](../adr/0036-imagen-o-video-de-fondo.md); los fondos desde un enlace quedan para la 050.
