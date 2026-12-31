# 066 — Coros de apoyo con un solo cantante

- Estado: Idea, pedida por el usuario
- Origen: Usuario (2026-12-30)
- Fecha: 2026-12-30
- Relacionadas: 053, 054; [ADR 0029](../adr/0029-reparto-de-la-letra-entre-cantantes-y-coro.md), [ADR 0030](../adr/0030-voz-original-en-las-lineas-de-coro.md), [ADR 0047](../adr/0047-funciones-opcionales-e-instalacion-por-piezas.md)

## Problema
Muchas canciones tienen un solo cantante y coros de apoyo: ecos, respuestas o una segunda voz al final del verso. No son un dúo.

Hoy se puede marcar una **línea entera** como «Coro» con un solo cantante, pero hay que saberlo y hacerlo a mano. Falta:
- marcar como coro solo **unas palabras** de una línea;
- que «Añadir canción», escribir la letra y sincronizar tengan en cuenta los coros. El modelo oye todas las voces juntas y puede mezclar el coro con la voz principal.

## Propuesta
Por concretar con el usuario. Punto de partida:
1. Al añadir una canción, una casilla «Tiene coros de apoyo», sin hablar de cantantes.
2. Proponer como coro lo que venga entre paréntesis en la letra, también dentro de una línea. Nada cambia sin confirmarlo.
3. Que el coro se vea distinto y no cuente como algo que el cantante deba seguir.
4. Al sincronizar, tratar el coro aparte para que no mueva los tiempos de la voz principal.

Separar los coros en su propia pista de audio es la 054.

## Valor y coste
- Valor: alto; es habitual en canciones de un solo cantante.
- Coste estimado: M a L. Marcar palabras sueltas cambia el formato de la letra.
- Dudas abiertas:
  - Medir cuánto estropean los coros la sincronía y la letra escrita desde la voz.
  - Qué hacer cuando el coro suena a la vez que la voz principal.

## Decisión
Anotada para tenerla en cuenta (usuario, 2026-12-30). Sin orden ni fecha.

## Nota de la prueba con 68 canciones (2026-12-30)
Casi todas las líneas dudosas eran coros de apoyo («Oh-oh, oh-oh»). Las letras suelen traerlos entre paréntesis: marcar como coro las líneas enteras entre paréntesis bastó para 16 líneas.
