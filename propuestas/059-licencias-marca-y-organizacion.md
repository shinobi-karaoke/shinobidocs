# 059 — Licencias, marca y organización del proyecto

- Estado: En discusión
- Origen: Usuario (2026-12-24)
- Fecha: 2026-12-24
- Relacionadas: 055 y 058; [ADR 0002](../adr/0002-licencia-del-proyecto.md)

## Problema
El proyecto quiere ser de la comunidad y sin ánimo de lucro, pero sin que otros exploten su nombre. Hoy todo es GPL-3.0-or-later y no se dice nada de la marca, del contenido de usuarios ni de quién responde por un servidor.

## Propuesta
| Pieza | Propuesta |
|---|---|
| App | GPL-3.0-or-later, como ahora |
| Servidor y web | AGPL-3.0-or-later: quien ofrezca una copia modificada debe publicar sus cambios |
| Nombre y logo | Fuera de las licencias, con una política de marca |
| Temas de la comunidad | Licencia libre elegida al subir, por ejemplo CC BY |
| Tiempos y reparto | CC0 o CC BY, por decidir |
| Letra, audio y video | De sus titulares; quien sube da solo el permiso para alojarlos y mostrarlos |

La GPL y la AGPL permiten el uso comercial del código. Lo que impide presentarse como Shinobi Karaoke es la marca.

**Organización.** Dos fases:
1. Un anfitrión fiscal para recibir donaciones con cuentas públicas, sin crear una entidad. No se debe suponer que responda por el contenido alojado: hay que preguntarlo.
2. Una asociación sin fines de lucro que tenga el servidor, la marca y los mantenedores, **antes** de abrir las subidas al público.

## Mudanza a una organización propia en GitHub
Gomonsoft es una empresa con fines de lucro (usuario, 2026-12-24). La mudanza no es obligatoria, pero separa el proyecto de la empresa. Una organización de GitHub no es una entidad legal: la titularidad y la marca se ceden por escrito aparte.

Hecha el 2026-12-24: `shinobi-karaoke` y `shinobidocs` se transfirieron a [shinobi-karaoke](https://github.com/shinobi-karaoke) con su historial. No crear nada con esos nombres en Gomonsoft: se perderían las redirecciones. La 0.2.3 es la primera versión publicada allí, con la dirección nueva; las anteriores rechazan la redirección y no avisan de versiones nuevas. Falta crear allí el repositorio del sitio.

Permisos: el usuario es dueño de Gomonsoft e indica que tiene el permiso de Gilberto Monroy. Decide no pedir autorizaciones por escrito (2026-12-24).

## Valor y coste
- Valor: alto; hace falta antes de alojar contenido.
- Coste estimado: S en documentos; trámites, dinero y tiempo del usuario.
- Riesgos o dudas abiertas:
  - Sin entidad, quien opera el servidor responde en persona.
  - No tener ánimo de lucro ayuda, pero no sustituye a un permiso.
  - Registro de marca: país, coste y si el nombre está libre.
  - Quienes contribuyeron conservan sus derechos; conviene un acuerdo de contribución sencillo.
  - Consulta legal pendiente.

## Decisión
2026-12-24: el usuario crea la organización y pide la mudanza sin versión intermedia. Pendiente: país, licencias del servidor y del contenido, y entidad legal.
