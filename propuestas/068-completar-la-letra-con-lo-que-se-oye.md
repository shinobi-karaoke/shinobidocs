# 068 — Completar la letra con lo que se oye

- Estado: Idea, pedida por el usuario
- Origen: Usuario (2026-12-30), al probar «Sincronizar con la voz»
- Fecha: 2026-12-30
- Relacionadas: 053, 066; [ADR 0047](../adr/0047-funciones-opcionales-e-instalacion-por-piezas.md)

## Problema
A veces la letra no trae todo lo que se canta: falta el principio, un adorno o un coro suelto. Esos tramos quedan sin letra y hay que escribirlos a mano.

## Propuesta
Por concretar con el usuario. Punto de partida:
1. Después de sincronizar, la app señala los tramos con voz que no tienen letra.
2. Un botón los escribe con «Escribir la letra desde la voz», solo en esos huecos y sin tocar lo demás.
3. Cada propuesta se acepta, se corrige o se descarta. También se puede **poner como coro**, para que suene la voz original.

La sincronía ya sabe qué voz queda sin asignar entre líneas; falta devolver esos tramos.

## Valor y coste
- Valor: alto con letras pegadas o incompletas.
- Coste estimado: M. Reutiliza los dos modelos.
- Dudas abiertas: qué duración mínima merece aviso, y no proponer respiraciones ni ecos de la separación.

## Decisión
Anotada para tenerla en cuenta (usuario, 2026-12-30). Sin orden ni fecha.
