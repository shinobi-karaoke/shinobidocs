# 12 — Sala para pedir desde el celular

Decisión técnica: [ADR 0038](../adr/0038-sala-en-red-local.md). Textos: `app/src/renderer/src/sala/textos.ts`.

## Quien organiza
- **Entrada:** botón «Pedir desde el celular…» en el panel de la cola, siempre visible. Con la sala abierta dice «Sala abierta · {n}» y, si hay peticiones, «{n} peticiones por aprobar».
- **Cerrada:** el diálogo explica qué es, qué ven los invitados y el permiso del sistema. Acción: «Abrir la sala».
- **Abierta:** QR, dirección (elegible si el equipo tiene varias), código, «Aceptar canciones» (marcada), «Aprobar cada canción antes de que entre en la cola» (sin marcar), peticiones con «Aceptar» y «Rechazar», y personas con «Sacar».
- «Listo» cierra el diálogo y la sala sigue. «Cerrar la sala» la termina; lo que está en la cola se queda.
- **Sin red:** se dice, sin QR.

## Celular
1. **Entrar:** nombre (1 a 24 letras). El código llega con el QR; si se escribe la dirección a mano, se pide.
2. **Canciones:** buscador por título o artista y «Pedir». Solo salen las listas para cantar.
3. **Cola:** la que suena, las propias que esperan aprobación y las siguientes, con «Canta: {nombre}». Solo se pueden retirar las propias.
- Sin conexión se avisa y se reintenta. Si la sala se cierra o sacan a la persona, vuelve a «Entrar» con el motivo.
- Botones de 44 px como mínimo y campos de 16 px, para que iOS no amplíe la página.

## Pantalla del público
- Entre canciones, en la espera y al final de la cola: QR y código arriba a la derecha. Nunca durante una canción. Se oculta si no se aceptan canciones.
- «A continuación» añade «Canta: {nombre}».

## Fuera de esta entrega
Sala en línea, votos y juegos.

## Karaokes de YouTube (2026-12-27)
- **Quien organiza:** casilla «Dejar pedir karaokes de YouTube», marcada, con lo que implica: se descargan en este equipo, ocupan espacio y se quedan en la biblioteca. Si falta aceptar el aviso de YouTube, en su lugar se dice cómo. «Descargando de YouTube» lista lo que está en marcha y quién lo pidió.
- **Celular:** pestaña «YouTube» entre «Canciones» y «Cola», solo si está permitido. Se busca al pulsar «Buscar»; la app añade «karaoke» al texto. Cada resultado lleva miniatura, título, canal, duración y «Pedir».
- **Tras pedir:** aparece en «Cola» como «Descargando» y pasa sola a la cola al terminar, con «Canta: {nombre}». Se puede retirar. Si falla, lo dice en la misma fila.
- Con «Aprobar cada canción», no se descarga nada hasta aceptarla.
- El video se reproduce tal cual, sin letra encima. Si ya estaba en la biblioteca, no se descarga otra vez.

## Prueba con un celular real (2026-12-27)
En Android, el navegador pidió permiso para conectarse a dispositivos cercanos; al aceptarlo, todo funcionó. El diálogo de quien organiza lo avisa junto a «¿No abre en el celular?».

## Qué se puede pedir y cómo se reproduce (2026-12-27)
Se elige **antes de abrir la sala** y se puede cambiar con ella abierta. Se recuerda para la próxima.
- **«Qué pueden pedir»:** «Solo mis canciones listas» o «También karaokes de YouTube». Sustituye a la casilla de YouTube. En los dos casos, de la biblioteca solo salen las canciones listas.
- **«Los karaokes de YouTube»:** «Solo reproducirlos» (por defecto: no ocupan espacio y necesitan internet) o «Descargarlos» (ocupan espacio y se pueden ver sin conexión).
- Los que solo se reproducen quedan en la biblioteca con la etiqueta «Sin descargar», para saber qué pide el público. Su menú ofrece «Descargar».
- Con «Solo reproducirlos», el celular dice «Preparando» en lugar de «Descargando».

## Panel de control (2026-12-27)
El panel de la cola pasa a ser el puesto de control de quien organiza.
- **Ocupa todo el alto** de la ventana, bajo la cabecera.
- **Se estira** arrastrando su borde izquierdo o con las flechas, hasta la mitad del ancho de la ventana. Doble clic vuelve al ancho inicial. Se recuerda.
- **Mover la canción:** la barra de progreso se puede arrastrar o usar con el teclado, y hay botones de 10 s atrás y adelante.
- **Sonido de la otra pantalla:** volumen y silencio; voz guía con su silencio, solo si la canción la tiene.

## Quién canta y QR a la vista (2026-12-27)
**Quién canta.** El menú ⋯ de una canción de la cola, y el de la que suena, tiene «Quién canta…». Abre «¿Quién canta «{título}»?», con un campo de 40 caracteres y hasta ocho nombres para elegir de un toque: los escritos hace poco, los invitados de la sala y los que ya están en la cola. «Quitar el nombre» lo borra. Funciona sin sala.

En la otra pantalla sale entre canciones, como los pedidos desde el celular, y además arriba a la izquierda durante los primeros 12 segundos de la canción (al menos 10 se leen enteros) («Canta: Ana»). Los nombres recientes no se guardan al cerrar la app.

**QR a la vista.** Con la sala abierta, aceptando peticiones y el reproductor en otra pantalla, el panel ofrece «Mostrar el QR en pantalla». Lo enseña arriba a la derecha durante 20 segundos, también sobre la canción, y se quita solo; «Quitar el QR» lo hace antes. Es la única excepción a «nunca sobre la letra» y siempre la pide quien organiza.
