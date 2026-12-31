# 061 — Portada propia, género y etiquetas

- Estado: En la lista, orden 10 (usuario, 2026-12-26)
- Origen: usuario y [funciones exploradas](funciones-exploradas.md)
- Fecha: 2026-12-26
- Relacionadas: spec [03](../ux/03-anadir-cancion.md) («Segunda pantalla: datos de la canción») y [02](../ux/02-biblioteca.md); [045](045-buscador-y-cabecera-de-la-biblioteca.md)

## Problema
Una canción solo guarda título, artista y álbum. No se puede elegir su portada ni clasificarla, y en una biblioteca grande eso hace falta para encontrar qué cantar.

## Propuesta
1. **Portada propia**, cuadrada o 16:9, con su ajuste, y **género**: ya diseñados en la spec 03 para el momento de añadir una canción.
2. **Las canciones que ya están en la biblioteca**: cambiar su portada, su género y sus etiquetas desde el menú de la tarjeta, también a varias a la vez.
3. **Etiquetas** libres, varias por canción («fiesta», «para dúo»), con sugerencias de las ya usadas.
4. **Encontrar**: el buscador incluye género y etiquetas, y se puede filtrar y agrupar por ellos.

## Valor y coste
- Valor: medio; crece con el tamaño de la biblioteca.
- Coste estimado: M. Datos nuevos en `cancion.json` (necesitan ADR), la vista de datos, el buscador y los filtros.
- Duda abierta: si la portada y el género del punto 1 se construyen con «Añadir canción», aquí quedan los puntos 2, 3 y 4.

## Decisión
Usuario, 2026-12-26: entra en el orden de trabajo con el número 10. Falta su spec.
