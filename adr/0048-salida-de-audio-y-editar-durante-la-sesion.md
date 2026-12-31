# 0048 — Salida de audio y editar durante la sesión

- Estado: Aceptado
- Fecha: 2026-12-31
- Origen: [propuesta 002](../propuestas/002-selector-de-dispositivo-de-audio.md), aprobada por el usuario el 2026-12-31
- Relacionados: [0008](0008-seguridad-de-electron-y-protocolos-propios.md) (permisos), [0010](0010-editor-motor-de-audio-reloj-y-guardado.md), [0011](0011-reproductor-pantalla-completa-y-reutilizacion-del-motor.md), [0017](0017-ventana-secundaria-sesion-en-vivo-y-cola-de-reproduccion.md) §9 (lo cambia) y [0045](0045-musica-entre-canciones.md)
- Spec: [15](../ux/15-salida-de-audio.md)

## Decisión
1. **Dos salidas en la configuración.** `reproductor.salida` es `null` (predeterminada) o `{ id, etiqueta }`. `editor.salida` es `{ tipo: 'karaoke' | 'dispositivo' | 'silencio', id, etiqueta }`. Son opcionales, con lectura tolerante. La secundaria ya recibe `config.reproductor`, así que no hay canales nuevos.
2. **`setSinkId`** en el `AudioContext` de los dos motores y en el `<audio>` de la música. «Silencio» es `{ type: 'none' }`: el contexto sigue contando el tiempo sin abrir ningún dispositivo. Con la salida predeterminada no se llama nunca.
3. **Un solo permiso nuevo: `speaker-selection`**, para el origen propio. Basta para leer los nombres de las salidas. No se concede `media`: los micrófonos siguen sin nombre ni identificador y `getUserMedia` se rechaza.
4. **El dispositivo se busca por id y, si no está, por nombre.** El id depende del origen y del perfil de Chromium.
5. **Cada ventana mira sus dispositivos** al recibir `devicechange` y, si hay uno elegido, también cada 5 s. La principal da los avisos; la pantalla del público no.
6. **Editar durante la sesión** (cambia el ADR 0017 §9). Con `editor.salida` distinta de `karaoke`, main acepta abrir y guardar cualquier canción menos la activa. Si la activa ya estaba abierta en el editor, se sigue guardando: la secundaria usa la copia que cargó. `edicionBloqueada()` sigue diciendo «hay sesión» para el reproductor local, los lotes y la preparación.
7. **Un solo audio por dispositivo.** Main solo quita el silencio de la principal si el editor tiene un dispositivo elegido. Además, si ese dispositivo es el mismo por el que suena el karaoke, no está conectado o falla, el editor pasa a silencio mientras dure la sesión.

## Comprobado en Electron 45 (Windows)
| Prueba | Resultado |
|---|---|
| Sin permisos | `enumerateDevices` no da nombres ni ids |
| Solo `speaker-selection` | Nombres e ids de las salidas; entradas vacías; `getUserMedia` → `NotAllowedError` |
| Cambiar de salida sonando | De 7 a 16 ms. `currentTime` no salta ni retrocede |
| `{ type: 'none' }` | El contexto avanza en tiempo real y `getOutputTimestamp` responde |
| Reiniciar la app | Los ids de dispositivo se mantienen; los de grupo cambian |

**Reloj de la letra.** No cambia: usa `getOutputTimestamp`, que descuenta la latencia de la salida en uso. Al cambiar de salida la fuente sigue en el mismo contexto, así que no hay que volver a anclar.

## Alternativas descartadas
- **Conceder `media` solo como comprobación:** también da los nombres, pero destapa los micrófonos.
- **Contexto nuevo al cambiar de salida:** obliga a parar, volver a crear las fuentes y anclar otra vez el reloj.
- **Retener los guardados de una canción que empieza a sonar con el editor abierto:** deja cambios sin escribir durante minutos y no protege nada, porque la secundaria no relee el archivo.

## Límites
- Saber si «predeterminada» y un dispositivo elegido son el mismo depende del nombre que da el sistema (en Windows, «Default - {nombre}»). Si no se puede saber, se toman por distintos: conviene elegir un dispositivo concreto para el karaoke.
- La desconexión física no se ha probado con hardware; se simula en las pruebas.
- Solo se ha medido en Windows.
