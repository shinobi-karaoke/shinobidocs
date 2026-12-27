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
La lista de temas enseña los cinco primeros y, además, el predeterminado y el que está abierto o borrándose. Con siete temas o más, debajo sale «Ver los N temas», que la despliega entera, y «Ver menos», que la recoge. Si el foco va a un tema escondido, se despliega sola.
