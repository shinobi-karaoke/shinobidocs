# 0046 — La cola sobrevive al cierre de la app

- Estado: Aceptado
- Fecha: 2026-12-27
- Origen: propuestas [005](../propuestas/005-cola-persistente-entre-sesiones.md) y [031](../propuestas/031-listas-guardadas-y-cola-que-no-se-pierde.md); se comunicó al usuario junto con las listas (2026-12-27)
- Cambia: la decisión [0049](../preguntas/0049-politica-cola-de-reproduccion.md) («al salir de la app, se vacía»)
- Relacionados: [0017](0017-ventana-secundaria-sesion-en-vivo-y-cola-de-reproduccion.md)

## Decisión
1. **Las pendientes se guardan** en `biblioteca/cola.json` cada vez que cambian, con quién canta. La que sonaba no se guarda.
2. **No vuelven solas:** la app ofrece «Recuperar la cola» o «Descartar». La cola sigue vacía al abrir, así que lo decidido en el ADR 0017 no cambia.
3. **Una cola nueva sustituye a la anterior,** y vaciarla no deja nada que recuperar.
4. **Al recuperar se revalida cada canción;** las que ya no se pueden cantar se omiten y se dice cuántas.
5. No viaja en las copias de seguridad.
