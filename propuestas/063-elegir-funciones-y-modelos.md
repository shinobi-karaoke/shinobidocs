# 063 — Elegir funciones y modelos al instalar y en Ajustes

- Estado: Aceptada (2026-12-29), en curso
- Origen: Usuario (2026-12-29)
- Fecha: 2026-12-29
- Relacionadas: 019, 053, 064, 065; spec [01](../ux/01-primer-arranque.md) y [08](../ux/08-ajustes-y-acerca.md); [ADR 0009](../adr/0009-gestor-de-runtime-y-dobles-de-prueba.md), [ADR 0028](../adr/0028-sincronia-automatica-por-alineacion-forzada-prueba-tecnica-y-etapa-1.md)

## Problema
La primera vez se instala todo, también para quien solo canta karaokes de YouTube o usa instrumentales. Con las funciones 019 y 053 la descarga crecería varios GB.

## Propuesta
1. **Primera pantalla**: para qué se usará la app, con varias respuestas posibles.
2. **Segunda pantalla**: una casilla por función, con su tamaño, un aviso según el equipo, el total y el espacio necesario. Lo que una función necesita se marca solo.
3. **Motor básico** siempre, y componentes de IA solo con la primera función que los use.
4. **Entrar mientras se descarga**, en cuanto el motor básico esté listo.
5. **Ajustes → Funciones y modelos**: añadir y quitar lo mismo, con los mismos avisos.

## Tamaños de descarga en Windows
| Pieza | Tamaño |
|---|---|
| Motor básico | unos 150 MB |
| Componentes de IA | 2,9 GB con NVIDIA; unos 240 MB con procesador |
| Quitar la voz | 913 MB |
| Sincronizar con la voz | 1,26 GB; español, inglés y portugués con un solo modelo (provisional) |
| Escribir la letra | unos 1,7 GB |

## Valor y coste
- Valor: alto. Sin modelos se pasa de varios GB a unos 150 MB.
- Coste estimado: L. Requisitos separados en el manifiesto, estado de instalación por función, dos vistas y la migración.
- Riesgos:
  - Quien ya tiene la app no debe pasar por «Reparar el motor» ni volver a descargar nada.
  - Los avisos por memoria y los tiempos sin tarjeta gráfica son provisionales.
  - Necesita ADR: cambia las fases de instalación del ADR 0009.

## Decisión
Usuario, 2026-12-29: aprobada con la maqueta. Una sola rama, `feature/funciones-opcionales`, con la 019, la 053, la 064 y la 065. [ADR 0047](../adr/0047-funciones-opcionales-e-instalacion-por-piezas.md).
