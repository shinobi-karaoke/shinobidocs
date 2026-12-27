# 050 — Buscar en YouTube al añadir una canción

- Estado: Aceptada (2026-12-26)
- Origen: Usuario (2026-12-24)
- Fecha: 2026-12-24
- Relacionadas: [ADR 0003](../adr/0003-fuente-de-audio.md), 034, 046 y 049

## Problema
Hay que salir al navegador, buscar el video, copiar el enlace y volver.

## Propuesta
Un buscador en «Añadir canción» con miniatura, canal y duración. Un interruptor «Buscar versión karaoke» añade esa palabra a la búsqueda.

## Valor y coste
- Valor: alto por comodidad, y necesario para pedir canciones nuevas desde el celular.
- Coste estimado: M. Comando del worker, resultados y selección en la vista de añadir.
- Riesgos o dudas abiertas:
  - **Cambia una decisión.** El ADR 0003 lista como mitigación legal que la app no incluye buscador ni catálogo de YouTube. Aceptarla exige revisar ese ADR con el usuario.

## Decisión
2026-12-26: el usuario la pone sexta en la lista de features y pide hacerlas en orden, sabiendo que cambia la mitigación del ADR 0003. Ese ADR lleva la revisión.
