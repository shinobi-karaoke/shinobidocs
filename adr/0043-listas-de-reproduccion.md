# 0043 — Listas de reproducción y favoritos

- Estado: Aceptado
- Fecha: 2026-12-27
- Origen: petición del usuario (2026-12-27); propuesta [031](../propuestas/031-listas-guardadas-y-cola-que-no-se-pierde.md)
- Relacionados: [0006](0006-formato-de-datos-y-almacenamiento.md), [0016](0016-catalogo-de-temas-e-identidad-de-artista-y-album.md), [0017](0017-ventana-secundaria-sesion-en-vivo-y-cola-de-reproduccion.md) y [0027](0027-copia-de-seguridad-paquete-de-cancion-y-exportar-lrc.md)

## Decisión
1. **Un archivo, `biblioteca/listas.json`** (con `.bak`), con un único escritor en main. Contiene `esquema: 1` y las listas: id, nombre e ids de canciones en orden. No cambia `cancion.json`.
2. **«Favoritos» es una lista más,** con el id fijo `favoritos`. Siempre existe, va la primera y no se renombra ni se elimina. Así el historial y la música entre canciones podrán usar cualquier lista sin distinguirla.
3. **Una canción está una sola vez en cada lista,** y puede estar en varias.
4. **Los ids de canciones que ya no están se conservan** y no se muestran: si la canción vuelve de la papelera, vuelve a su sitio.
5. **Un solo canal de escritura,** `listas:cambiar`, con una operación por llamada. Devuelve todas las listas y las difunde.
6. **Un archivo de un esquema más nuevo no se escribe nunca.** Uno ilegible, también desde `.bak`, se aparta como `listas.json.danado`.
7. **La copia de seguridad las lleva en `manifiesto.listas`,** un campo nuevo que las versiones anteriores ignoran. Un archivo más en `extras` haría que rechazaran la copia. Al restaurar, las canciones se añaden a la lista con el mismo nombre o se crea.

## Alternativas descartadas
- **Una opción de «Agrupar por»** (propuesta 031): una canción en dos listas saldría dos veces en la rejilla, que supone una tarjeta por canción para el foco y la selección.
- **Un campo en cada canción:** no guarda el orden y obliga a escribir muchas canciones.
