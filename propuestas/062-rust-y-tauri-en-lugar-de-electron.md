# 062 — Rust y Tauri en lugar de Electron

- Estado: Aceptada en rumbo, sin fecha
- Origen: Usuario (2026-12-26)
- Fecha: 2026-12-26
- Relacionadas: 060, 057, [ADR 0008](../adr/0008-seguridad-de-electron-y-protocolos-propios.md) y [ADR 0019](../adr/0019-exportacion-de-video-render-por-fotograma-y-worker-pyav.md)

## Problema
Electron incluye un navegador completo: la app pesa más, tarda más en abrir y usa más memoria de lo necesario.

## Propuesta
Si el proyecto se reescribe en inglés (060), aprovechar para pasar a Tauri: lo que hoy hace Electron en Node se reescribe en Rust, y la interfaz sigue en React y TypeScript.

### Librerías propias en Rust
Idea del usuario (2026-12-26): lo que falte al dejar Electron se construye como librería propia, y así se depende de menos terceros. Candidatas, por valor:
1. **Dibujo de la letra**, el mismo código para cantar y para exportar. Quita la dependencia de Chromium y evita diferencias entre Windows y macOS.
2. **Separar la voz sin Python**, ejecutando el modelo desde Rust. Aligera la preparación inicial; hay que medir calidad y velocidad en cada equipo.
3. **Audio y picos** de la línea de tiempo.

No conviene escribir desde cero los códecs de video y audio, el aprendizaje automático ni las fuentes: se usan librerías mantenidas. Menos dependencias significa también más código propio que probar y corregir.

## Valor y coste
- Valor: app más ligera y con menos memoria, por medir.
- Coste: XL. Se conservan la interfaz y las reglas de `shared/`; se reescriben `main/`, `preload/`, los instaladores y buena parte de los E2E.
- Riesgos o dudas abiertas:
  - **Exportar video** captura una ventana oculta de Chromium. Tauri usa el navegador del sistema (WebView2 en Windows, WebKit en macOS), así que necesita otra forma de hacerlo.
  - La letra y los videos pueden verse distintos entre Windows y macOS.
  - Separar la voz no será más rápido: lo hace el worker de Python con la tarjeta gráfica.
  - Las reglas en TypeScript que hoy usa `main/` se traducen a Rust o se quedan en la interfaz.
  - Las canciones, los temas y los ajustes guardados deben seguir abriéndose.

## Decisión
2026-12-26: el usuario la quiere junto con la reescritura en inglés, conservando React y TypeScript. Recomendación: antes, una prueba técnica con tres medidas frente a Electron (memoria, arranque y tamaño) y un video exportado en Windows y macOS. Si la exportación no sale igual de exacta, no empezar la migración. Necesita su ADR.
