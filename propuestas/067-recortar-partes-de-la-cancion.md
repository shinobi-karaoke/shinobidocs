# 067 — Recortar partes de la canción

- Estado: Idea, pedida por el usuario
- Origen: Usuario (2026-12-30)
- Fecha: 2026-12-30
- Relacionadas: 048, 049, 052; [ADR 0037](../adr/0037-karaoke-que-ya-viene-en-video.md)

## Problema
Algunas canciones traen partes que sobran al cantar: una introducción hablada, un silencio largo, un solo o el final de un video de YouTube. Hoy la canción se usa entera.

## Propuesta
Por concretar con el usuario. Punto de partida:
1. En el editor, marcar uno o varios tramos en la línea de tiempo y quitarlos: al principio, en medio o al final. Se escucha el resultado antes de aceptar.
2. El recorte vale para todo lo que suena: original, voz e instrumental.
3. Si la canción tiene video, se quita **el mismo tramo del video**, para que imagen y sonido sigan a la par.
4. La letra se ajusta sola: lo que va después se adelanta y las líneas del tramo quitado se avisan antes de borrarlas.
5. **Sin tocar los archivos originales**: el recorte se guarda como una lista de tramos y se puede deshacer siempre.
6. Se respeta al cantar, en la sala y al exportar el video.

## Valor y coste
- Valor: alto con canciones de YouTube y para fiestas.
- Coste estimado: L. Toca reproducción, editor, sincronía y exportación.
- Dudas abiertas:
  - Saltar los tramos al reproducir o crear archivos ya recortados. Lo primero ocupa menos y se deshace; hay que probar que el salto no se note, sobre todo en el video.
  - Un corte en medio de la música puede sonar brusco: quizá haga falta un fundido corto.
  - Los karaokes de YouTube que se ven sin descargar no se pueden recortar igual.

## Decisión
Anotada para tenerla en cuenta (usuario, 2026-12-30). Sin orden ni fecha.
