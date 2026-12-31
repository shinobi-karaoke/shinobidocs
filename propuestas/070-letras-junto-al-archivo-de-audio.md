# 070 — Usar la letra `.lrc` que está junto al audio

- Estado: Hecha
- Origen: Prueba del proceso automático con 68 canciones (2026-12-30), encargada por el usuario
- Fecha: 2026-12-30
- Relacionadas: 069

## Problema
Al añadir archivos, la app no mira si hay un `.lrc` con el mismo nombre en la carpeta. En la prueba había 18, y en 13 canciones fue la fuente elegida.

## Propuesta
Al leer un archivo o una carpeta, tomar como candidata el `.lrc` del mismo nombre. Compite con las demás según 069 y sirve sin conexión.

## Valor y coste
- Valor: alto para quien ya tiene su música organizada.
- Coste estimado: S.
- Dudas abiertas: si también se lee la letra guardada en las etiquetas del audio.

## Decisión
Aprobada por el usuario (2026-12-31). Hecha: spec 03, «Letra junto al archivo», y [ADR 0051](../adr/0051-preparar-la-letra-por-lo-que-se-oye.md).
