# 13 — Funciones opcionales

- Estado: aceptada (maqueta aprobada por el usuario, 2026-12-29)
- ADR: [0047](../adr/0047-funciones-opcionales-e-instalacion-por-piezas.md). Propuestas: [063](../propuestas/063-elegir-funciones-y-modelos.md), [064](../propuestas/064-pantalla-de-novedades.md), [065](../propuestas/065-usar-la-app-sin-modelos.md)
- Sustituye a B1 y B3 de [01](01-primer-arranque.md) en una instalación nueva. B0, B2, B4, B5 y B6 siguen, con los cambios de abajo.

## Objetivo
Que cada persona descargue solo lo que va a usar, sepa cuánto ocupa y si su equipo lo soporta, y pueda cambiar de idea después.

## 1. Bienvenida (B1)
Una sola pantalla con scroll, columna de 720 px:
1. **Para qué sirve**: lista de cinco usos, sin controles.
2. **Motor básico**: qué es y cuánto pesa. Siempre se instala.
3. **Funciones opcionales**: una casilla por función, numeradas, con explicación, tamaño y aptitud del equipo. Solo salen las que esta versión sabe ejecutar. **Ninguna viene marcada**; la 1 lleva la etiqueta «Recomendada».
4. **Resumen**: motor básico, funciones elegidas, componentes de IA (una sola vez), descarga total y espacio.
5. Botón principal.

| Situación | Qué pasa |
|---|---|
| Marcar la 2 o la 3 | Marca también la 1 |
| Desmarcar la 1 | Desmarca la 2 y la 3 |
| Falta espacio en disco | Aviso de error y botón «Comprobar de nuevo»; no se puede instalar |
| Menos de 8 GB de memoria con algo elegido | Aviso; el botón dice «Descargar de todos modos» |
| Nada elegido | El botón dice «Instalar solo el motor básico» |

## 2. Instalación (B2, B3)
B2 instala solo el motor básico: dos fases, sin mensaje de modelo. B3 dice «Todo listo» y ya deja entrar. Si hay funciones elegidas, se descargan con la app en marcha y B3 enseña su avance.

## 3. Ajustes → Funciones y modelos
Primera sección de Ajustes. Una fila por función con «Descargar · {tamaño}», «Cancelar» o «Quitar…». Quitar pide confirmación y dice cuánto se libera. Con la 1 instalada, sigue debajo «Separación de voz» (spec 08).

Quitar una función borra su modelo. Los componentes de IA se quedan y la app lo dice.

## 4. Aptitud del equipo
| Valor | Texto |
|---|---|
| `bien` | ✓ Tu equipo va bien. |
| `lento` | ⚠ Funciona, pero lento: no hay tarjeta gráfica compatible. |
| `justo` | ⚠ Tu equipo va justo de memoria. Cierra otros programas mientras trabaja. |
| `no_recomendado` | ✕ No recomendado: pide 8 GB de memoria y tu equipo tiene {n} GB. Puede fallar o bloquearse. |

Un chip Apple cuenta como `lento` solo por falta de medidas: umbral provisional.

## Accesibilidad
- El símbolo de aptitud siempre va con texto. Cada casilla se describe con su explicación, su aptitud y su tamaño.
- Los cambios de avance no se anuncian uno a uno: solo el fin y los errores, con `role="status"`.

## Criterios de aceptación
- FO-1. Sin elegir nada, la instalación no descarga ningún modelo ni componente de IA y la app abre.
- FO-2. Elegir la 2 descarga la 1 y la 2, y se puede entrar mientras tanto.
- FO-3. Cancelar o perder la conexión no afecta a lo que ya funcionaba. «Reintentar» continúa.
- FO-4. Quien actualiza desde una versión anterior no ve la bienvenida ni descarga nada, y encuentra su función instalada en Ajustes.
- FO-5. Quitar una función en uso se rechaza con un aviso.
