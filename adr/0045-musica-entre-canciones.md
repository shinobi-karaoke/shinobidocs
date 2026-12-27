# 0045 — Música entre canciones

- Estado: Aceptado
- Fecha: 2026-12-27
- Origen: petición del usuario (2026-12-27)
- Relacionados: [0017](0017-ventana-secundaria-sesion-en-vivo-y-cola-de-reproduccion.md) y [0043](0043-listas-de-reproduccion.md)

## Decisión
1. **La elección es global** y vive en `config.musica`: nada, una lista (también Favoritos) o una canción, y su volumen propio, que se multiplica por el general.
2. **Suena en la otra pantalla** en la cuenta atrás, en espera y en el fin de la cola. Main manda las canciones solo en esas fases; al cantar, el campo falta y la música se funde en 0,9 s.
3. **Se reproduce la grabación original** con un `<audio>` en streaming, aparte del motor del karaoke: no hace falta sincronía ni cargar la canción entera.
4. **Las listas van al azar** y siguen por donde iban en la pausa siguiente.
5. **Se omiten** las canciones dañadas y las que no están descargadas. Una pista que no se abre pasa a la siguiente; con todas rotas, se calla.

## Límites
- Hasta 500 canciones por lista.
- El volumen de cada grabación no se iguala.
