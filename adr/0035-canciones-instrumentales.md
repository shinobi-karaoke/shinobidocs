# 0035 — Canciones que ya son instrumentales

- Estado: Aceptado (decisión técnica del agente sobre una función aprobada por el usuario)
- Fecha: 2026-12-26
- Paso del pipeline: 1-2
- Función: [propuesta 046](../propuestas/046-cancion-que-ya-es-instrumental.md)

## Contexto
Una canción puede llegar sin voz. Separarla gasta minutos, exige el motor y empeora el audio. Hay que guardarla sin romper lo que da por hecho que toda canción lista tiene dos pistas, ni la lectura desde versiones anteriores.

## Alternativas consideradas
| Opción | Pros | Contras |
|---|---|---|
| **A. Marca `fuente.instrumental` y `pistas: null`** | No duplica audio. Campo opcional, sin subir `version_esquema` | Quien use `pistas` debe pasar por una función común |
| B. `pistas.voz: null` | El dato queda donde se busca | Las versiones anteriores rechazan el archivo entero |
| C. Copiar la mezcla como pista instrumental y crear una voz en silencio | Nada más cambia | Duplica el espacio y muestra controles de voz que no hacen nada |

## Decisión
La opción A.
1. `cancion.json` lleva `fuente.instrumental: true`. La mezcla es lo que suena; `pistas` es `null`.
2. El paso `separacion` consta como `completado`: no se debe nada. `pistasParaCantar` y `esInstrumental` (`app/src/shared/cancion.ts`) son la única forma de saber qué suena.
3. El renderer recibe `sinVoz` en el resumen y en la entrada de la sesión, y quita los controles de voz.
4. «Tiene voz: separarla…» separa la mezcla guardada. Al terminar, se quita la marca; si se cancela, todo queda como estaba.
5. Al sustituir la fuente se conserva la marca.

## Consecuencias
- Una versión anterior a esta ignora la marca y muestra la canción como dañada, sin sus pistas. No pierde la letra ni el estilo, y allí se puede volver a separar.
- Sin voz no hay comprobación de la letra, ajuste de silencios, voz en los coros ni voz guía.
- Los paquetes y las copias de seguridad la llevan con su mezcla y no la tratan como «sin audio».
