# 14 — Novedades de la versión

- Decisión: [propuesta 064](../propuestas/064-pantalla-de-novedades.md), aprobada por el usuario (2026-12-29)
- Código: `shared/novedades.ts` (contenido) y `vistas/novedades/`

## Cuándo sale
Una vez, al abrir por primera vez una versión con novedades importantes. No sale en una instalación nueva ni en versiones que solo corrigen errores. Se vuelve a ver en Ajustes → «Novedades» → «Ver las novedades».

## Qué enseña
Un diálogo «Novedades de la versión {versión}» con cuatro puntos como máximo. Primero: «Lo que ya usabas sigue igual. Las funciones nuevas con modelo no se descargan hasta que tú lo pidas.»

- Una función con modelo dice si el equipo la soporta y tiene su botón «Descargar · {tamaño}», o «Instalado».
- «Elige qué ocupa espacio» lleva a Ajustes con «Abrir Funciones y modelos».
- «Ver todos los cambios» abre en el navegador las notas completas de esa versión. «Entendido» cierra.

El texto va dentro de la app y se lee sin conexión.

## En el corte
`version` vale `null` mientras no haya número, y entonces la pantalla no se abre sola. El corte pone el número y revisa los puntos. Un corte que solo corrige errores no lo cambia.
