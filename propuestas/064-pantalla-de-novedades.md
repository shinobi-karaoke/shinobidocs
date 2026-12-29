# 064 — Pantalla de novedades de cada versión

- Estado: Aceptada (2026-12-29), en curso
- Origen: Usuario (2026-12-29)
- Fecha: 2026-12-29
- Relacionadas: 026, 063; [ADR 0023](../adr/0023-aviso-de-version-nueva-con-github-releases.md)

## Problema
Al actualizar, nadie se entera de lo nuevo dentro de la app. Con la 063, además, las funciones nuevas pueden pedir una descarga grande.

## Propuesta
- Aparece **una vez** al abrir una versión nueva, con un máximo de tres o cuatro novedades importantes. No sale en una instalación nueva ni en versiones que solo corrigen errores.
- Si una novedad necesita un modelo, dice su tamaño, si el equipo lo soporta y ofrece descargarlo. Nunca descarga sola.
- **«Ver todos los cambios»** abre las notas completas de esa versión en la web.
- Se puede volver a ver desde Ajustes.
- El texto va dentro de la app, así que se lee sin conexión.

## En cada corte
Se escriben las novedades junto a las notas de la versión, en `lanzamientos/`. El ensayo comprueba que existen y que el enlace corresponde al número elegido.

## Valor y coste
- Valor: alto a partir de la próxima versión.
- Coste estimado: S a M. Una vista, la última versión vista en la configuración y un paso en el corte.

## Decisión
Usuario, 2026-12-29: aprobada, en la misma rama que la 063.
