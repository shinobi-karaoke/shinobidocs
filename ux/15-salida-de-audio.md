# 15 — Elegir la salida de audio

- Origen: [propuesta 002](../propuestas/002-selector-de-dispositivo-de-audio.md) y [0048](../preguntas/0048-escucha-editor-durante-evento.md)
- Decisión técnica: [ADR 0048](../adr/0048-salida-de-audio-y-editar-durante-la-sesion.md)
- Valores provisionales: [0408](../preguntas/0408-salida-de-audio-valores-provisionales.md)
- Fecha: 2026-12-31

## Dos salidas
| Salida | Qué suena por ella | Dónde se elige | De fábrica |
|---|---|---|---|
| **Del karaoke** | La otra pantalla, la música entre canciones y el reproductor de esta ventana | Panel de la cola, «Pedir canciones desde el celular», «Abrir el reproductor en otra pantalla» y Ajustes › Reproductor | Predeterminada del sistema |
| **Del editor** | El editor, «Probar a pantalla completa» y «Escuchar» de la vista de progreso | El transporte del editor, el aviso de edición bloqueada y Ajustes › Reproductor | La misma del karaoke |

Las dos se recuerdan entre reinicios y se aplican al momento, también con una canción sonando. Quien no toque nada no nota ningún cambio.

## Selectores
Son listas desplegables. Ejemplo del panel de la cola:
```
Salida del karaoke
[ Predeterminada del sistema (Altavoces)   ▾ ]
```
- **Karaoke:** «Predeterminada del sistema», con el nombre del dispositivo entre paréntesis si se conoce, y cada dispositivo.
- **Editor:** «La misma del karaoke», cada dispositivo y «Silencio».
- Un dispositivo guardado que no está conectado sigue en la lista, elegido, como «{nombre} (no conectado)». Debajo se lee qué suena mientras tanto.
- En el editor es un botón de auriculares junto al volumen; abre un cuadro con la lista. En «Silencio», el icono cambia a un altavoz tachado.

## Silencio
El cabezal, los bucles, las velocidades y «Sincronizar al ritmo» funcionan igual, sin sonido. Sirve de guía la onda de la voz. Si no hay onda, se avisa bajo el transporte y no se impide nada.

## Editar mientras suena el karaoke
Sustituye al bloqueo total de la [spec 06, fase 4](06-editor.md#fase-4-de-020--ventana-secundaria-y-cola).

| Salida del editor | Con la otra pantalla abierta |
|---|---|
| La misma del karaoke | Letra, Editor y escucha bloqueados, como hasta ahora. El aviso deja elegir otra salida ahí mismo |
| Otro dispositivo o «Silencio» | Se puede editar cualquier canción **menos la que está sonando** |

- **Aviso de bloqueo.** Conserva su título. El cuerpo cambia y añade una lista con los demás dispositivos y «Silencio». «Editar con esta salida» guarda la elección y abre lo que se había pulsado. El foco inicial sigue en «Entendido».
- **La canción que suena.** Lleva candado. Al pulsarla, un aviso dice que se podrá editar cuando termine.
- **Empieza a sonar una canción que ya estaba abierta en el editor.** Se puede seguir: la otra pantalla usa la copia que cargó al empezar. Un aviso lo cuenta sobre el transporte.
- **Nunca se mezclan.** Si la salida del editor acaba siendo la misma por la que suena el karaoke, el editor queda en silencio y lo dice.
- Con la otra pantalla abierta, «La misma del karaoke» no se puede elegir en el editor, y «Probar a pantalla completa» sigue inactivo.

## Dispositivos que se van y vuelven
| Qué pasa | Karaoke | Editor |
|---|---|---|
| Se desconecta | Sigue por la predeterminada del sistema | Sin otra pantalla abierta, por la predeterminada; con ella, en silencio |
| Vuelve | Retoma la elegida | Retoma la elegida |

Cada cambio se anuncia en la ventana principal, nunca en la pantalla del público.

## Microcopy
| Clave | Texto |
|---|---|
| `sal.karaoke` | Salida del karaoke |
| `sal.editor` | Salida del editor |
| `sal.predeterminada` | Predeterminada del sistema · Predeterminada del sistema ({nombre}) |
| `sal.misma` | La misma del karaoke |
| `sal.silencio` | Silencio |
| `sal.sinConectar` | {nombre} (no conectado) |
| `sal.karaoke.ayuda` | Por aquí suenan la otra pantalla, la música entre canciones y el reproductor. |
| `sal.editor.ayuda` | Con otra salida o en silencio, puedes editar mientras suena el karaoke. |
| `sal.karaoke.falta` | No está conectado. Mientras tanto suena por la predeterminada del sistema. |
| `sal.editor.falta` | No está conectado. Mientras tanto el editor suena por la predeterminada del sistema. |
| `sal.editor.faltaSesion` | No está conectado. El editor está en silencio para no mezclarse con el karaoke. |
| `sal.editor.coincide` | El karaoke suena por esa misma salida: el editor está en silencio. |
| `sal.editor.fallo` | No se pudo usar esa salida: el editor está en silencio. Elige otra. |
| `sal.editor.sinOnda` | Estás en silencio y no hay onda de la voz: guíate por el tiempo y la línea de tiempo. |
| `sal.editor.boton` | Salida del editor: {salida} |
| `sal.toast.karaokeFuera` | Se desconectó «{nombre}». El karaoke suena por la predeterminada del sistema. |
| `sal.toast.karaokeVuelve` | «{nombre}» volvió. El karaoke suena otra vez por ahí. |
| `sal.toast.editorFuera` | Se desconectó «{nombre}». El editor suena por la predeterminada del sistema. |
| `sal.toast.editorFueraSesion` | Se desconectó «{nombre}». El editor queda en silencio mientras el karaoke esté abierto. |
| `sal.toast.editorVuelve` | «{nombre}» volvió. El editor suena otra vez por ahí. |
| `sal.errorGuardar` | No se pudo guardar la salida de audio. |
| `edi.bloqueo.cuerpo` | El editor suena por la misma salida que el karaoke. Elige otra para editar mientras se canta, o sigue usando la biblioteca y la cola. |
| `edi.bloqueo.elegir` | Elige una salida… |
| `edi.bloqueo.editar` | Editar con esta salida |
| `edi.sonando.titulo` | Esta canción está sonando en la otra pantalla |
| `edi.sonando.cuerpo` | Podrás editarla cuando termine. Mientras tanto puedes editar las demás. |
| `edi.sonando.aria` | (se añade al nombre) , no disponible mientras suena en la otra pantalla |
| `edi.sonando.aviso` | Esta canción está sonando en la otra pantalla. Tus cambios se guardan, y allí se verán la próxima vez que suene. |
| `edi.probar.sesion` | No se puede probar con el reproductor abierto en otra pantalla. |
| `ses.bloqueoNota` | Mientras el reproductor esté abierto no se podrán editar canciones. · Con otra salida para el editor: Podrás editar las demás canciones mientras suena. |

`ses.audio` («El sonido sale por la salida de audio de tu equipo…») pasa a ser: «El sonido no sale por la pantalla elegida, sino por esta salida.»

## Criterios de aceptación
- SA-1. Sin tocar nada, ninguna ventana cambia de salida y la edición se bloquea durante la sesión, como antes.
- SA-2. La salida del karaoke elegida en el panel se aplica en la otra pantalla sin reiniciar la canción, llega también a la música entre canciones y sigue ahí al reiniciar.
- SA-3. Con «Silencio», el cabezal avanza, un bucle da la vuelta y «Sincronizar al ritmo» marca.
- SA-4. Con otra salida o «Silencio», durante una sesión se edita y se guarda una canción que no suena; la que suena lleva candado.
- SA-5. Si se desconecta el dispositivo del karaoke, suena por la predeterminada con aviso; al volver, lo retoma con aviso.
- SA-6. Editor y karaoke nunca suenan por el mismo dispositivo con la otra pantalla abierta.
