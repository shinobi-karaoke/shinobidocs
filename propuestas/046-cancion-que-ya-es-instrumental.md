# 046 — Añadir una canción que ya es instrumental

- Estado: Aceptada (2026-12-24)
- Origen: Usuario (2026-12-24)
- Fecha: 2026-12-24
- Relacionadas: spec [03](../ux/03-anadir-cancion.md#ya-es-instrumental), [ADR 0004](../adr/0004-separacion-voz-instrumental.md), 049 y 050

## Problema
Toda canción nueva pasa por la separación. Quien ya tiene la pista sin voz (propia, comprada o de un video de karaoke) espera minutos para quitar una voz que no existe, y el resultado puede sonar peor.

## Propuesta
Al añadir, elegir «Tiene voz» o «Ya es instrumental». La segunda usa el audio como pista instrumental, se salta la separación y pasa a la letra. Vale para archivos y para YouTube.

## Valor y coste
- Valor: alto: ahorra la espera más larga y abre la app a equipos modestos.
- Coste estimado: M. Datos de la canción (la voz pasa a ser opcional), cola, preparación automática, editor, reproductor, exportación y copias.
- Riesgos o dudas abiertas:
  - Sin voz separada no hay voz guía, voz en los coros, «Ajustar los silencios», forma de onda de la voz ni comprobación automática de la letra.
  - Hoy el esquema exige las dos pistas: las versiones anteriores no abrirían estas canciones. Necesita ADR.

## Decisión
2026-12-24: el usuario la pide y aprueba empezar por ella.
