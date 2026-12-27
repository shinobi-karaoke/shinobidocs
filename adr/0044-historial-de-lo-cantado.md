# 0044 — Historial de lo cantado

- Estado: Aceptado
- Fecha: 2026-12-27
- Origen: petición del usuario (2026-12-27)
- Relacionados: [0006](0006-formato-de-datos-y-almacenamiento.md), [0017](0017-ventana-secundaria-sesion-en-vivo-y-cola-de-reproduccion.md) y [0043](0043-listas-de-reproduccion.md)

## Decisión
1. **Un archivo, `biblioteca/historial.json`**, con un único escritor en main: canción, fecha y, si se escribió, quién cantó. Guarda las últimas 2000 veces.
2. **Cuenta como cantada** al llegar a los 30 segundos o al terminar, una vez por entrada de la cola. Pasar una canción enseguida no la anota.
3. **La otra pantalla la anota main,** con los informes de la sesión. El reproductor de la ventana principal avisa por `historial:anotar`; probar un borrador también cuenta si llega a los 30 segundos.
4. **Se enseña como una lista más,** «Cantadas hace poco»: una tarjeta por canción, de la más reciente a la más antigua.
5. **Solo vive en el equipo.** No viaja en las copias de seguridad, porque puede llevar nombres de invitados, y se puede borrar entero.
