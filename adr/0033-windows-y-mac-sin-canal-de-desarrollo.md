# 0033 — Solo Windows y Mac, sin canal de desarrollo

- Estado: Aceptado (decisiones del usuario, 2026-12-24 y 26)
- Fecha: 2026-12-26
- Revisa: [0012](0012-empaquetado-con-electron-builder-fuses-uv-y-licencias.md), [0013](0013-workflow-de-empaquetado-y-prueba-de-la-app-empaquetada.md), [0020](0020-publicacion-en-github-releases-y-politica-de-versiones.md) y [0023](0023-aviso-de-version-nueva.md), solo en lo que dicen de Linux y del canal de desarrollo

## Contexto
Los instaladores de Linux tenían una descarga por versión y costaban dos formatos, tres pruebas de instalación y código propio. El canal de compilaciones de desarrollo nunca se configuró.

## Decisión
1. **Sistemas soportados:** Windows 10/11 x64 y Mac con chip Apple y macOS 14 o posterior. La 0.2.3 es la última versión con instaladores para Linux.
2. **Linux queda como perfil interno.** El CI recorre allí la app completa, porque es la única máquina donde la suite E2E entera es estable. Por eso siguen el perfil `linux-x64` del manifiesto, sus requisitos y la detección del sistema. No se empaqueta ni se ofrece a nadie.
3. **Sin canal de desarrollo.** Desaparecen sus trabajos, el secreto y la variable, y el canal `desarrollo` de la app. Quedan `publicada` y `local`.
4. **El ensayo compila con el canal `publicada`,** porque sus instaladores deben poder ser los que se publiquen. Un ensayo se reconoce por su número de compilación y su commit, que salen en «Acerca de».

## Consecuencias
- Una versión lleva dos instaladores y `SHA256SUMS.txt`.
- La 0.2.3 de Linux avisará de versiones nuevas, pero sin instalador para ella: abre la página de la versión.
- Volver a soportar Linux exige recuperar el empaquetado y sus pruebas desde la etiqueta `v0.2.3`.
