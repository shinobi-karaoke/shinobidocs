# 058 — Compartir karaokes con la comunidad

- Estado: En discusión
- Origen: Usuario (2026-12-24)
- Fecha: 2026-12-24
- Relacionadas: 046, 049 y 055; [ADR 0003](../adr/0003-fuente-de-audio.md), [ADR 0005](../adr/0005-letras-y-formato-de-sincronia.md), [ADR 0027](../adr/0027-copia-de-seguridad-paquete-de-cancion-y-exportar-lrc.md)

## Problema
Cada persona rehace la sincronía de la misma canción, y la app depende de LRCLIB para las letras.

## Propuesta
Un sitio donde publicar y descargar karaokes hechos con la app, compatible con Lyricsfile para la letra y con el paquete de canción que ya existe.

Un paquete tiene piezas independientes: **temas**, **edición** (tiempos, reparto, estilo), **letra** y **audio**. Se publican por separado y el paquete puede ir sin alguna.

| Etapa | Qué se aloja |
|---|---|
| 1 | Temas, sin imágenes ajenas |
| 2 | Edición sin letra ni audio, con el enlace o la huella de la fuente |
| 3 | Letra sincronizada, en Lyricsfile |
| 4 | Paquete completo solo con música propia, Creative Commons o con permiso escrito que cubra grabación, composición, letra y sincronía |
| 5 | Subida abierta, después de la revisión legal |

**Sin alojar audio:** la edición guarda de qué fuente salió (por ejemplo, el video). Quien la descarga obtiene el audio por su cuenta desde la misma fuente, y los tiempos coinciden. Con otra versión, se comprueba la duración y se ofrece ajustar el desfase.

LRCLIB se conserva como otra fuente. Publicar allí debe ser una acción expresa.

## Valor y coste
- Valor: muy alto: es lo que hace crecer un catálogo y una comunidad.
- Coste estimado: XL. Servidor, cuentas, moderación, búsqueda y publicación desde la app.
- Riesgos o dudas abiertas:
  - La protección por retirada exige requisitos (agente registrado, retirar con rapidez, reincidentes) y es de EE. UU. Consultar con un abogado del país desde el que se opere **antes de la etapa 3**.
  - Publicar letras y audio cambia la premisa de uso personal y local del ADR 0003.
  - Costes de alojamiento: con unos 14 MB por canción, 10.000 canciones son unos 140 GB más la descarga.
  - La visión excluye compartir y publicar: hay que ampliarla.

Referencia: [Copyright Office de EE. UU., sección 512](https://www.copyright.gov/512/).

## Dirección del usuario (2026-12-24)
- Paquete completo: tiempos, letra, tema, audio y, si lo hay, video.
- Sin ánimo de lucro ni suscripciones. Proyecto de la comunidad.
- Autores e intérpretes pueden compartir su propia música.
- Las personas aportan de buena fe; hay moderación antes de publicar y baja cuando un titular reclama.
- Antes de abrirlo deben existir los mecanismos. Hoy el proyecto es pequeño: se diseña para crecer.

## Mecanismos antes de aceptar la primera subida
1. **Declarar el origen** de cada pieza al subir: obra propia, licencia libre (cuál), con permiso (de quién) u otra. Queda registrado.
2. **Paquete por piezas:** si el audio no se puede publicar o se retira, siguen disponibles los tiempos y el tema.
3. **Moderación previa**, con criterios escritos y registro de quién decidió y por qué. Lo que se vea claramente sin permiso no se publica.
4. **Reclamación** con formulario público y correo, aviso a quien subió, contranotificación y plazos.
5. **Que lo retirado no vuelva:** huella del archivo y de la grabación, y lista de artistas permitidos y vetados.
6. **Reincidentes:** avisos y cierre de la cuenta.
7. **Autores verificados:** perfil, permiso por escrito y crédito visible con enlaces a su música.
8. **Términos, privacidad y edad mínima**, y una persona u organización responsable.
9. Sin anuncios ni cobro por descargar.

Estados: borrador, en revisión, publicado, en reclamación y retirado.

## Orden
1. Paquete por piezas y origen en la app, sin servidor.
2. Catálogo con temas, tiempos y paquetes completos de obra propia o licencia libre. Sirve para probar todos los mecanismos.
3. Subida abierta del resto, después de la revisión legal.

## Marco legal
- México tiene su propio aviso y retirada (artículo 114 Octies de la Ley Federal del Derecho de Autor), con contra-aviso. Parte fue revisada por la Suprema Corte en 2024: confirmar el texto vigente.

## Decisión
Dirección marcada por el usuario. Falta aprobar el alcance de la primera entrega, el país y quién responde.
