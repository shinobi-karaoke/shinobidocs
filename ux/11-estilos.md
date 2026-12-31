# 11 — Estilos

- Origen: propuesta [047](../propuestas/047-editor-de-estilos-aparte.md), pedida por el usuario el 2026-12-24.
- Datos y escritura: [ADR 0016](../adr/0016-catalogo-de-temas-e-identidad-de-artista-y-album.md). Controles del aspecto: [06 · panel Estilo](06-editor.md#estilo-panel-d).

## Objetivo
Crear y cambiar el aspecto de los temas con una letra de ejemplo, sin abrir una canción.

Las reglas son las del editor: los cambios quedan en un borrador, y guardar enseña antes a qué canciones afecta. El panel y los diálogos son los mismos componentes.

## Entradas y salidas
- Barra superior: botón de icono «Estilos», a la izquierda de Ajustes.
- Ajustes › Temas: «Editar aspecto» en el menú ⋯ de cada tema, y [Abrir Estilos].
- «Biblioteca» y Esc vuelven a la Biblioteca. Con cambios sin guardar se pregunta antes (`tema.dialogo.salir`), también al cerrar la ventana.

## Wireframe
```
│ ‹ Biblioteca   Estilos                          [↶] [↷]                   │
│ ┌ Tus temas ─────┐ ┌ Vista previa ───────────────┐ ┌ Neón        [⋯] ───┐ │
│ │ [+ Nuevo tema…]│ │                             │ │ Lo usan 14…        │ │
│ │ ▣ Neón     14  │ │      Letra de ejemplo       │ │ Fondo · Letra ·    │ │
│ │ ▢ Noche     9  │ │                             │ │ Pantalla · Espera  │ │
│ │ ▢ Papel     0  │ └─────────────────────────────┘ │ …                  │ │
│ │                │ [⏸ Pausar]  [Uno | Dúo y coro]  │ [Guardar] [Descart.]│ │
│ └────────────────┘                                └────────────────────┘ │
```
A menos de 1100 px, la lista pasa arriba en una fila que se desplaza.

## Componentes
| Elemento | Comportamiento |
|---|---|
| **Tus temas** | Orden alfabético, con muestra, nombre y número de canciones. Al entrar se abre el predeterminado o, si no hay, el primero. Con cambios sin guardar, elegir otro pregunta antes. |
| **Nuevo tema…** | Pide el nombre y crea el tema con el estilo incluido. |
| **Vista previa** | Letra de ejemplo en bucle, sin sonido. «Uno» o «Dúo y coro» cambia quién canta. Con movimiento reducido empieza en pausa. |
| **Panel** | El del editor al editar un tema, sin la sección «Tema». [Guardar en el tema…] y [Descartar cambios], apagados sin cambios. |
| **Menú ⋯** | Renombrar, duplicar y eliminar. Con cambios sin guardar no están disponibles y se dice por qué. |
| **Deshacer y rehacer** | Botones y Ctrl/Cmd + Z, Ctrl/Cmd + Mayús + Z. Solo recorren el borrador. |

## Estados
| Estado | Presentación |
|---|---|
| Cargando | `est.cargando` |
| Error | `aj.temas.errorCarga` con [Reintentar] |
| Sin temas | `est.vacio` con [Nuevo tema…] |
| Solo lectura | Aviso `tema.soloLectura`; vista previa sin panel |
| Borrado a medias | Aviso `tema.borradoPendiente` con [Abrir Ajustes]; sin panel |

## Microcopy
| Clave | Texto |
|---|---|
| `est.titulo` | Estilos |
| `est.intro` | Cambia el aspecto de tus temas con una letra de ejemplo. |
| `est.lista` | Tus temas |
| `est.nuevo` | Nuevo tema… |
| `est.nuevo.ayuda` | Empieza con el estilo incluido. Después lo cambias a tu gusto. |
| `est.nuevo.propuesta` | Mi tema |
| `est.vacio` | Aún no tienes temas. Crea el primero y úsalo en tus canciones. |
| `est.cargando` | Cargando tus temas… |
| `est.previa` | Vista previa |
| `est.pausar` / `est.reproducir` | Pausar la vista previa / Reproducir la vista previa |
| `est.voces` | Quién canta en el ejemplo |
| `est.voces.uno` / `est.voces.duo` | Uno / Dúo y coro |
| `est.pendiente` | Guarda o descarta antes los cambios. |
| `est.sinCambios` | No hay cambios que guardar. |
| `est.ajustes` | Abrir Ajustes |
| `aj.temas.menu.aspecto` | Editar aspecto |
| `aj.temas.abrirEstilos` | Abrir Estilos |

## Criterios de aceptación
- EST-1. Se crea un tema y se cambia su aspecto sin abrir ninguna canción.
- EST-2. Guardar un tema con canciones enseña cuáles cambian y, tras confirmar, cambian como desde el editor.
- EST-3. Con cambios sin guardar, cambiar de tema, salir o cerrar la ventana pregunta antes.
- EST-4. «Dúo y coro» enseña el color de cada cantante, de «Todos» y del coro.
- EST-5. Deshacer y rehacer recorren los cambios del borrador.
- EST-6. Todo se usa con el teclado; a 1024 × 640 no hay scroll horizontal.

## Temas a la vista (2026-12-27)
«Tus temas» enseña todos los temas en su columna, que ocupa todo el alto de la vista; si no caben, se desplaza. El recorte a cinco es solo de Ajustes.

## Crear tema con la portada (2026-12-31)
Origen: propuesta [071](../propuestas/071-tema-de-cada-disco-desde-su-portada.md), aprobada por el usuario. Decisión técnica: [ADR 0051](../adr/0051-preparar-la-letra-por-lo-que-se-oye.md) §6.

**Entrada**: menú ⋯ de una canción en la Biblioteca, bajo «Cambiar la portada…».

**Imagen de partida**: la portada propia de la canción (sin recortar) o la miniatura del video. Sin ninguna, o para usar otra, «Elegir una imagen…».

```
┌ Crear tema con la portada ─────────────────────────────────────┐
│ ┌ 16:9 ──────────────────────────────────────────────────────┐ │
│ │        (portada teñida)   Aquí empieza tu canción          │ │
│ │                           y la noche se ilumina            │ │
│ └────────────────────────────────────────────────────────────┘ │
│ Arrastra para que el texto de la portada no quede detrás…      │
│ Acercar ──●──────  [Restablecer]   [Elegir otra imagen…]       │
│ Combinación   (■■) (■■) (■■) (■■)                              │
│ Sombras [#…]   Luces [#…]   Color del barrido [#…]             │
│ Oscurecer ────●───  45 %     ✓ Se lee bien: contraste 7,2 a 1  │
│ Nombre [ … ]                                                   │
│ Usarlo en  (•) Todo el disco «…»  ( ) Solo esta canción        │
│            ( ) Ninguna, solo guardar el tema                   │
│                                      [Cancelar] [Crear tema]   │
└────────────────────────────────────────────────────────────────┘
```

- **Vista previa**: es la imagen que se guarda, con la letra de ejemplo encima en su sitio real.
- **Encuadre**: se propone el trozo con menos detalle donde va la letra. Se mueve con el ratón, la rueda o las flechas, + y −, como en «Portada».
- **Combinación**: hasta cuatro parejas de sombra y luz sacadas de la portada. Los dos colores se pueden cambiar.
- **Oscurecer**: de 0 a 80 %. Se propone lo justo para que la letra blanca se lea (7 a 1). Si se mueve a mano, manda lo elegido.
- **Color del barrido**: se propone uno de la portada con 4,5 a 1 (AA) o más que se distinga de la letra. Se vuelve a proponer al cambiar los colores, salvo que se elija a mano.
- **Contraste**: se mide con la zona más clara de la imagen. Por debajo de 4,5 a 1 avisa y deja guardar.
- **Todo el disco**: el tema queda asignado al álbum, también para las canciones que se añadan. Las que tienen un aspecto elegido a mano lo conservan. Sin álbum o artista no se ofrece.
- El tema conserva la fuente y la pantalla de la canción.
- Con el catálogo en solo lectura, el diálogo lo dice y no deja crear.

| Clave | Texto |
|---|---|
| `tpor.menu` | Crear tema con la portada… |
| `tpor.titulo` | Crear tema con la portada |
| `tpor.sinImagen` | Esta canción no tiene portada. Elige una imagen para empezar. |
| `tpor.elegir` / `tpor.otra` | Elegir una imagen… / Elegir otra imagen… |
| `tpor.ayuda` | Arrastra la imagen para que su texto no quede detrás de la letra. |
| `tpor.mesa` | Encuadre del fondo. Muévelo con las flechas y acércalo con más y menos. |
| `tpor.combinacion` / `tpor.pareja` | Combinación de colores / Combinación {n}: sombras {a}, luces {b} |
| `tpor.sombras` / `tpor.luces` / `tpor.barrido` | Sombras / Luces / Color del barrido |
| `tpor.oscurecer` | Oscurecer |
| `tpor.bien` | Se lee bien: contraste {r} a 1. |
| `tpor.mal` | Cuesta leerla: contraste {r} a 1. Oscurece más el fondo o cambia el color del barrido. |
| `tpor.nombre` | Nombre del tema |
| `tpor.usar` | Usarlo en |
| `tpor.disco` / `tpor.cancion` / `tpor.nada` | Todo el disco «{álbum}» / Solo esta canción / Ninguna, solo guardar el tema |
| `tpor.disco.ayuda` | Las canciones con un aspecto elegido a mano lo conservan. |
| `tpor.crear` / `tpor.creando` | Crear tema / Creando el tema… |
| `tpor.hecho` | Tema «{tema}» creado. · Tema «{tema}» creado y puesto en {n} canciones. |
| `tpor.errorCrear` | No se pudo crear el tema. |
| `tpor.errorAplicar` | El tema «{tema}» está creado, pero no se pudo poner. Aplícalo desde la Biblioteca. |

- TPO-1. Con portada, el diálogo enseña el fondo teñido con la letra encima antes de guardar nada.
- TPO-2. «Todo el disco» asigna el tema al álbum y sus canciones pasan a verlo.
- TPO-3. El barrido propuesto cumple 4,5 a 1 con el fondo más claro, sea cual sea la portada.
- TPO-4. Todo se maneja con el teclado; a 1024 × 640 el diálogo se desplaza por dentro.
