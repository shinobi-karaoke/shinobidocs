# 053 — Transcribir la letra desde la voz

- Estado: Idea
- Origen: Exploración de funciones (2026-12-24)
- Fecha: 2026-12-24
- Relacionadas: 019, 022, [ADR 0028](../adr/0028-sincronia-automatica-por-alineacion-forzada-prueba-tecnica-y-etapa-1.md)

## Problema
Si LRCLIB no tiene la canción, hay que encontrar la letra por fuera y pegarla.

## Propuesta
Escuchar la voz separada y proponer un borrador de letra con tiempos para revisar.

## Valor y coste
- Valor: alto en canciones poco conocidas o propias.
- Coste estimado: L. Modelo descargable, worker y revisión de la letra.
- Riesgos o dudas abiertas:
  - La voz cantada se transcribe peor que la hablada: prueba técnica antes de comprometer nada.
  - Licencia de los modelos y tamaño de la descarga.
  - No sirve en canciones que ya son instrumentales (046).

## Decisión
(pendiente del usuario)
