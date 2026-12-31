# 0411 — Video con la tarjeta gráfica: valores provisionales
- Para: usuario
- Estado: Abierta
- Tarea: sin crear (propuesta 007, ADR 0050)

## Pregunta
¿Te parecen bien estos valores?

## Decisión provisional
1. «Usar la tarjeta gráfica» viene marcada con NVIDIA, que es lo medido. Con AMD o Intel se ofrece sin marcar, porque no se ha podido comprobar el tamaño ni la calidad.
2. El archivo pesa algo más con la tarjeta: entre un 1 y un 14 % más de video, según la canción y la resolución.
3. Si la tarjeta falla, el video se repite entero sin ella y no se vuelve a ofrecer hasta reiniciar.
4. La captura nueva (una por fotograma, comprobada) se usa en todos los videos, también sin tarjeta gráfica: ahorra en torno a un 30 % y corrige un fallo anterior, fotogramas atrasados o negros al exportar con el equipo muy ocupado. No está medida en Mac ni en Linux.

## Respuesta
