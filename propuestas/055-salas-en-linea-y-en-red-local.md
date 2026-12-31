# 055 — Salas en línea y en red local para conectar los celulares

- Estado: En discusión
- Origen: Usuario (2026-12-24)
- Fecha: 2026-12-24
- Relacionadas: 034, 049, 050 y 051; [ADR 0008](../adr/0008-seguridad-de-electron-y-protocolos-propios.md), [ADR 0002](../adr/0002-licencia-del-proyecto.md)

## Problema
La propuesta 034 servía la página del celular desde la red local. No todas las personas están en la misma red: usan datos móviles, una red de invitados que aísla los equipos o un cortafuegos que bloquea la conexión.

## Propuesta
Dos tipos de sala, a elegir al abrirla. Para los invitados son iguales: QR, código y la misma página.

| | En línea | En red local |
|---|---|---|
| Quién la sirve | Nuestro servidor, como puente | La propia app |
| Quién puede entrar | Cualquiera con el código, desde cualquier red | Quien esté en la misma red |
| Internet | Necesario | No hace falta para la sala |
| Qué sale del equipo | Títulos, nombres, cola y votos | Nada sale de la red |
| Puede fallar por | Sin conexión o servidor caído | Cortafuegos o redes que aíslan los equipos |

Una sola pieza de sala (mensajes, página y reglas) para los dos tipos: el servidor y la app ejecutan el mismo código. No se mantienen dos sistemas.

**Etapa 1 · Salas.** En línea, la app de escritorio abre la sala y se conecta hacia fuera; el servidor da un código y un QR; los celulares abren una página web. La app sigue reproduciendo todo. Por el puente solo pasan mensajes: títulos y artistas de las canciones disponibles, cola, nombres, turnos y votos. Nunca audio, video ni letra. La sala se borra al cerrarse.

**Etapa 2 · Reproductor web.** Si crece, cantar desde el navegador con nuestros tiempos, cantantes y estilos. Depende de resolver de dónde sale el audio:
- la app de quien organiza lo transmite a su sala, sin guardarlo en el servidor;
- el video incrustado de YouTube con nuestra letra encima, por comprobar en sus condiciones y en la sincronía;
- alojar las canciones en el servidor: el riesgo legal más alto.

## Valor y coste
- Valor: alto; es la base de pedir desde el celular y de los juegos de fiesta.
- Coste estimado: etapa 1 L (servidor, página para celular, conexión en la app, moderación); etapa 2 XL.
- Riesgos o dudas abiertas:
  - Red local: abre un puerto en el equipo y cambia el ADR 0008. Solo con la sala abierta, con código y apagada por defecto.
  - Red local: el sistema puede pedir permiso de cortafuegos la primera vez; hay que explicarlo y detectar si los celulares no llegan.
  - Red local: la página va sin HTTPS, así que el navegador del celular no permite usar el micrófono. No afecta a pedir, pulsar ni votar.
  - Si una sala en línea no se puede abrir, ofrecer la local, sin cambiar sola.
  - Alojamiento y mantenimiento continuos; límites por sala y contra abusos.
  - Privacidad: los títulos de la biblioteca y los nombres pasan por el servidor. Hay que decirlo antes de abrir la primera sala.
  - Compatibilidad entre versiones de la app y del servidor.
  - La visión excluye la nube y las cuentas: hay que ampliarla. La etapa 1 no necesita cuentas.
  - Licencia propuesta para el servidor: AGPL-3.0, sin decidir.

## Decisión
2026-12-24: el usuario quiere los dos tipos de sala, en línea con un servidor nuestro y en red local, a elección de quien organiza. Falta aprobar el alcance de la etapa 1.
