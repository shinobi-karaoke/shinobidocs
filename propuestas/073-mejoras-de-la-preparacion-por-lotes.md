# 073 — Mejoras de la preparación por lotes

- Estado: Hecha
- Origen: Prueba del proceso automático con 68 canciones (2026-12-30), encargada por el usuario
- Fecha: 2026-12-30
- Relacionadas: 066, 069

## Problema
Cosas menores vistas al preparar 68 canciones seguidas:
- La sincronía espera a que termine **toda** la separación: la primera canción esperó más de 30 minutos ya separada.
- Tras un cierre brusco justo después de abrir, 36 canciones a medias quedaron «detenidas» y la app no las retomó en la apertura siguiente. Falta reproducirlo.
- La escritura de la letra inventa frases en los tramos sin letra («¡Suscríbete al canal!», «¡Gracias por ver el video!»).
- El primer tiempo de cada verso que da la transcripción se adelanta cerca de un segundo; los finales no.
- Una canción en sueco quedó mal: la sincronía solo admite tres idiomas.

## Propuesta
1. Sincronizar cada canción en cuanto se separa.
2. Guardar lo pendiente hasta que termine de verdad, no al retomarlo.
3. Descartar lo oído que no encaja con la voz al alinearlo.
4. Usar los finales de palabra, no los inicios, al comparar con la transcripción.
5. Marcar como coro las líneas enteras entre paréntesis (ver 066).
6. Partir en dos los versos de más de 50 letras por la pausa más larga.
7. Estudiar más idiomas: el conversor de letra a sonidos ya los trae.

## Valor y coste
- Valor: medio; la 1 y la 2 se notan en cada lote.
- Coste estimado: S cada una, salvo la 7 (M).
- Dudas abiertas: ninguna bloquea a las demás.

## Decisión
Aprobada por el usuario (2026-12-31). Hechos los puntos 1, 2, 3, 5 y 6: spec 04, «Preparar por lo que se oye», y [ADR 0051](../adr/0051-preparar-la-letra-por-lo-que-se-oye.md). El 4 no hizo falta: la letra se compara por sus palabras, no por sus tiempos. El 7 queda pendiente.
