# 0038 — Sala en red local para pedir canciones desde el celular

- Estado: Aceptado
- Fecha: 2026-12-26
- Origen: propuestas [034](../propuestas/034-cantantes-en-la-cola-y-mando-desde-el-movil.md) y [055](../propuestas/055-salas-en-linea-y-en-red-local.md), séptima de la lista de features del usuario
- Relacionados: [0008](0008-seguridad-de-electron-y-protocolos-propios.md) y [0017](0017-ventana-secundaria-sesion-en-vivo-y-cola-de-reproduccion.md)

## Contexto
Los invitados deben poder pedir canciones desde su celular sin instalar nada. Hay dos tipos de sala: en red local, servida por la app, y en línea, con un servidor nuestro. Esta decisión cubre la primera y deja lista la pieza común.

## Decisión
1. **Reglas en `shared/sala.ts`,** en TypeScript y Zod, sin nada de Node, Electron ni el navegador. El servidor en línea usará el mismo archivo.
2. **Servidor con `node:http`,** en el proceso principal. Sin marco web ni WebSocket: la página consulta el estado cada 2 s.
3. **Página propia** (`sala.html`), una entrada más de la compilación del renderer. El servidor solo entrega esa página y los archivos de `assets/`.
4. **QR** con [`uqr`](https://github.com/unjs/uqr) 0.1.3 (MIT, sin dependencias).
5. **La cola sigue siendo la de siempre** (ADR 0017). Cada entrada puede llevar `canta`, el nombre de quien la pidió.

## Seguridad (amplía el ADR 0008)
- El puerto solo está abierto mientras hay sala. Está apagada por defecto, no se recuerda al reiniciar y se cierra al salir de la app.
- Se entra con un código de 6 caracteres. Diez fallos por minuto desde una dirección la bloquean ese minuto. Cada invitado recibe un token aleatorio.
- Un invitado ve títulos, artistas, duración y la cola; pide canciones y retira las suyas. No controla la reproducción ni recibe audio, video, letra o rutas.
- Toda petición se valida con Zod y se limita a 2 KB. Se exige que `Host` sea una dirección IP y que `Origin` coincida, contra páginas externas que apunten a la red local.
- Topes: 60 invitados, 5 canciones en espera por persona y 100 peticiones sin aprobar.
- La conexión no va cifrada: en una red ajena, otros podrían ver nombres y peticiones. Se dice en la pantalla.

## Alternativas descartadas
- **WebSocket o eventos del servidor:** más inmediatos, pero con más estados de reconexión y, el primero, otra dependencia. Consultar cada 2 s basta para 60 celulares en una red local.
- **Hono en la app:** se reserva para el servicio en línea.

## Consecuencias
- Windows y macOS pueden preguntar si la app acepta conexiones la primera vez. Hay redes que aíslan los equipos: ahí no funciona.
- Falta la sala en línea, y pedir canciones que no están en la biblioteca.

## Revisión 2026-12-27: karaokes de YouTube
1. **Busca y descarga la app, nunca el celular.** El invitado envía un texto y recibe título, canal, duración y una miniatura; no recibe enlaces ni puede dar uno. Solo puede pedir un id que haya salido en una búsqueda de esa sala.
2. **Entra como karaoke en video** (ADR 0037): instrumental, tal cual, y a la cola al quedar lista. `PuertoSala.youtube` lo aísla de las reglas; el servicio en línea podrá no ofrecerlo.
3. **Condiciones:** quien organiza aceptó el aviso de YouTube y no lo ha apagado en la sala.
4. **Topes:** videos de hasta 15 minutos, 10 descargas a la vez, una búsqueda por persona y tres en total. Cuentan en las 5 canciones por persona.
5. Las búsquedas de la sala no cancelan la consulta que tenga abierta quien usa la app.
