# Backlog

Lista única de features desde el 2026-12-24. Una feature, una rama y un PR a `develop` ([flujo](workflow.md)). El orden es el recomendado; lo decide el usuario. Los backlogs de `versiones/` quedan como historial.

## En curso
- **«Añadir canción» nueva**: maqueta en revisión; spec [03](ux/03-anadir-cancion.md).

## Orden pedido por el usuario (2026-12-31)
1. Editor más rápido: [039](propuestas/039-mover-una-linea-en-el-editor.md) mover una línea, asignar cantante mientras suena, mismo cantante en versos repetidos, [003](propuestas/003-calibrar-el-ajuste-de-silencios-por-cancion.md) sensibilidad y [015](propuestas/015-comodin-de-espera-hueco-a-hueco.md) comodín por hueco. Hecho.
2. Letra y calidad: [066](propuestas/066-coros-de-apoyo-con-un-solo-cantante.md) coros de apoyo, [068](propuestas/068-completar-la-letra-con-lo-que-se-oye.md) completar la letra, [072](propuestas/072-nota-de-calidad-del-karaoke.md) nota de calidad y [052](propuestas/052-estructura-de-la-cancion.md) partes de la canción; con la preparación automática: [069](propuestas/069-elegir-la-letra-por-lo-que-se-oye.md), [070](propuestas/070-letras-junto-al-archivo-de-audio.md), [071](propuestas/071-tema-de-cada-disco-desde-su-portada.md) y [073](propuestas/073-mejoras-de-la-preparacion-por-lotes.md). Hecho.
3. [002](propuestas/002-selector-de-dispositivo-de-audio.md) Elegir la salida de audio, con salida fija en la sala y otra para editar. Hecho.
4. [007](propuestas/007-codificacion-de-video-por-hardware.md) Exportar con la tarjeta gráfica. Hecho.

## Orden pedido por el usuario (2026-12-29)
1. [063](propuestas/063-elegir-funciones-y-modelos.md) Elegir funciones y modelos al instalar y en Ajustes, con la [064](propuestas/064-pantalla-de-novedades.md) pantalla de novedades. Hecho.
2. [019](propuestas/019-sincronia-automatica-por-alineacion-forzada.md) Sincronizar con la voz, en español, inglés y portugués. Hecho.
3. [053](propuestas/053-transcribir-la-letra.md) Transcribir la letra desde la voz. Hecho.
4. [065](propuestas/065-usar-la-app-sin-modelos.md) Usar la app sin modelos. Hecho.

Todo en la misma rama. Hecho y fusionado en `develop` (2026-12-31). «Atenuar la voz sin modelo», descartada.

## Orden pedido por el usuario (2026-12-27)
Todo hecho: arreglos y publicación, imagen de la app, quién canta, QR temporal, listas de reproducción, favoritos e historial, y música entre canciones ([ADR 0043](adr/0043-listas-de-reproduccion.md) a [0046](adr/0046-la-cola-sobrevive-al-cierre.md)). Publicado en la 0.3.0.

## Pendientes

### Features nuevas
[Funciones exploradas](propuestas/funciones-exploradas.md), lista iniciada el 2026-12-24. Orden de trabajo hasta el 10 (usuario, 2026-12-26); de estas, están aprobadas para empezar el logo y la 046.
1. ~~Logo nuevo y marca de agua~~. Hecho.
2. ~~[046](propuestas/046-cancion-que-ya-es-instrumental.md) Con voz / Instrumental~~. Hecho; el formulario ampliado sigue pendiente.
3. ~~[047](propuestas/047-editor-de-estilos-aparte.md) Editor de estilos aparte~~. Hecho.
4. ~~[048](propuestas/048-imagen-o-video-de-fondo.md) Imagen o video de fondo~~. Hecho.
5. ~~[049](propuestas/049-karaoke-en-video.md) Karaoke que ya viene en video~~. Hecho, también sin descargar ([ADR 0042](adr/0042-karaokes-de-youtube-sin-descargar.md)).
6. ~~[050](propuestas/050-buscar-en-youtube.md) Buscar en YouTube~~. Hecho.
7. ~~[034](propuestas/034-cantantes-en-la-cola-y-mando-desde-el-movil.md) Pedir canciones desde el celular, en red local~~. Hecho; falta la [sala en línea](propuestas/055-salas-en-linea-y-en-red-local.md).
8. ~~[033](propuestas/033-legibilidad-y-resaltado-accesible.md) Fondo de lectura y contorno de la letra~~. Hecho.
9. ~~[029](propuestas/029-letra-pegada-lista-para-alinear.md) Limpiar la letra pegada~~. Hecho.
10. ~~[061](propuestas/061-portada-propia-genero-y-etiquetas.md) Portada propia, género y etiquetas~~. Hecho; falta proponer la portada incrustada en un archivo de audio.

Rumbo decidido, sin fecha: [060](propuestas/060-ingles-e-idiomas.md) app en varios idiomas y proyecto en inglés; con él, [062](propuestas/062-rust-y-tauri-en-lugar-de-electron.md) pasar de Electron a Rust con Tauri, conservando React y TypeScript.

Pedida por el usuario el 2026-12-30, sin orden: [067](propuestas/067-recortar-partes-de-la-cancion.md) recortar partes de la canción, también del video.

Sin orden: [030](propuestas/030-tono-y-tempo.md) tono y tempo, [051](propuestas/051-juegos-de-fiesta.md) juegos de fiesta, [054](propuestas/054-separar-voz-principal-y-coros.md) separar los coros, [056](propuestas/056-cantar-a-duo-con-la-voz-original.md) dúo con la voz original, [057](propuestas/057-microfono-y-afinacion.md) micrófono y afinación y [058](propuestas/058-compartir-karaokes-con-la-comunidad.md) compartir con la comunidad, con [059](propuestas/059-licencias-marca-y-organizacion.md) licencias, marca y organización.

### Imagen
Decidido por el usuario el 2026-12-24.
1. **Logo nuevo** «3B · Aro» (las dos «O» son un aro con un shuriken rojo) en el encabezado, la pantalla de espera, Acerca de, la bienvenida y la pantalla de error. El emblema SK sigue como icono de la app.
2. **Marca de agua** de los videos con la versión mínima del logo, en un color, y en la muestra del diálogo de exportar.
3. **Color y títulos**: menos rojo para que destaque; más carácter en los títulos grandes.
4. **Motivo del shuriken** en portadas sin imagen, separadores y pantallas vacías.
5. **Movimiento**: barrido del logo al arrancar y shuriken como indicador de carga, con «reducir movimiento».
7. **Imagen del instalador de Mac, botones de descarga y GitHub.**
8. **Material para YouTube**, por confirmar.

### Plataforma y publicación
Decidido por el usuario el 2026-12-23 y 24, para después de la 0.2.3.
- Probar la publicación desde el ensayo en el próximo corte ([ADR 0034](adr/0034-publicar-los-instaladores-del-ensayo.md)).

### Arreglos y dudas anteriores
- Un aviso puede tapar botones en ventanas bajas ([0.2.3.2](versiones/0.2.3.2/backlog.md)).
- Botón «Abrir la carpeta de registros», pruebas intermitentes, guías sin ejecutar y preguntas abiertas: [0.2.3.1](versiones/0.2.3.1/backlog.md).

## Hecho desde el último corte
- Funciones opcionales ([ADR 0047](adr/0047-funciones-opcionales-e-instalacion-por-piezas.md)): elegir funciones, sincronizar y escribir la letra desde la voz, novedades y uso sin modelos.
- Editor más rápido: mover líneas, asignar cantante mientras suena, versos repetidos, sensibilidad de los silencios y comodín por hueco.
- Salida de audio de la sala, del reproductor y del editor ([spec 15](ux/15-salida-de-audio.md)).
- Video con la tarjeta gráfica y captura comprobada ([ADR 0050](adr/0050-video-con-la-tarjeta-grafica.md)).
- Letra y calidad: coros de apoyo, completar la letra, nota de calidad y partes ([ADR 0049](adr/0049-coros-de-apoyo-voz-sin-letra-y-nota-de-calidad.md)); preparación automática por lo que se oye y tema con la portada ([ADR 0051](adr/0051-preparar-la-letra-por-lo-que-se-oye.md)).
- **Arreglo: el reproductor de la biblioteca mostraba el tema anterior** tras editarlo. Ahora usa siempre el tema vigente, se cambie desde el editor, el álbum, el artista o el menú de la canción.


Último corte: 0.3.0 (2026-12-27).
