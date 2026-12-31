# 069 — Elegir la letra por lo que se oye

- Estado: Hecha
- Origen: Prueba del proceso automático con 68 canciones (2026-12-30), encargada por el usuario
- Fecha: 2026-12-30
- Relacionadas: 053, 068; [ADR 0047](../adr/0047-funciones-opcionales-e-instalacion-por-piezas.md)

## Problema
La preparación automática se detuvo en «elige la letra» en 32 de 68 canciones (47 %). En 26 de esas 32, la mejor letra tenía un 20 % o menos de palabras distintas de las que se oyen. La comprobación actual compara los tiempos de la letra con el volumen de la voz, así que una letra correcta con tiempos desfasados parece equivocada. En 29 de las 68, además, todas las candidatas tenían el mismo texto.

## Propuesta
1. Tratar como una sola las candidatas con el mismo texto.
2. Si está «Escribir la letra desde la voz», elegir la candidata cuyo texto más se parece a lo que se oye. Si solo está «Sincronizar», elegir la que mejor encaja al alinearla.
3. Preguntar solo si ninguna se parece lo suficiente, y decir por qué.
4. Los tiempos de la letra dejan de decidir cuando la app puede poner los suyos.

## Valor y coste
- Valor: muy alto. Con este criterio, 31 de esas 32 habrían quedado con nota A o B.
- Coste estimado: M. Reutiliza los dos modelos.
- Dudas abiertas: el umbral de parecido, y qué hacer con canciones en idiomas sin soporte.

## Decisión
Aprobada por el usuario (2026-12-31). Hecha: spec 05, «Elegir la letra por lo que se oye», y [ADR 0051](../adr/0051-preparar-la-letra-por-lo-que-se-oye.md).
