# 0034 — Publicar los instaladores del ensayo

- Estado: Aceptado (plan aprobado por el usuario, 2026-12-26)
- Fecha: 2026-12-26
- Revisa: [0013](0013-workflow-de-empaquetado-y-prueba-de-la-app-empaquetada.md) y [0020](0020-publicacion-en-github-releases-y-politica-de-versiones.md), en cómo se construye lo que se publica

## Contexto
La etiqueta volvía a construir y a probar los instaladores que el usuario ya había probado en el ensayo. Lo publicado no era exactamente lo probado, y cada versión necesitaba dos veces los Mac de GitHub, que en diciembre tardaron días.

## Decisión
1. **La etiqueta no construye.** Busca el último ensayo en verde de `develop` con los mismos archivos y publica sus instaladores, tras comprobar sus sumas. Sin un ensayo que sirva, falla sin publicar.
2. **«Los mismos archivos» se decide por el árbol de git,** no por el commit: la etiqueta va sobre la fusión en `main` y el ensayo se hizo en `develop`. Valen el commit de la etiqueta y sus padres con el árbol idéntico (`app/scripts/ensayo.mjs`).
3. **El número y el commit visibles son los del ensayo,** en «Acerca de» y en las notas. El enlace «esta ejecución» lleva al ensayo.
4. **Los instaladores del ensayo se guardan 30 días,** el plazo para etiquetar.
5. **Certificado de procedencia** con `actions/attest`, oficial de GitHub, en un trabajo sin código del repositorio y solo en ensayos de `develop`. `publicar` lo comprueba antes de crear la *Release*. No sustituye a la firma de código: Windows y macOS siguen avisando.
6. **E2E críticos en Windows y Mac en cada PR.** La suite completa sigue en Linux.
7. **Dependabot mensual y agrupado** para las acciones y npm; en el worker, solo avisos de seguridad, porque sus requisitos por perfil se regeneran a mano ([ADR 0009](0009-gestor-de-runtime-y-dobles-de-prueba.md)).

## Consecuencias
- Una versión necesita los Mac una sola vez.
- Cualquier cambio en `develop` o `main` después del ensayo, también en las notas, obliga a repetirlo.
- Cualquiera puede comprobar un instalador con `gh attestation verify <archivo> --repo shinobi-karaoke/shinobi-karaoke`.
- Dependabot y el workflow nuevo solo cuentan cuando lleguen a `main`, en el próximo corte.
