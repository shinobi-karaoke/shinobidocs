# Flujo de Git

`develop` reúne y prueba las features. `main` es la rama de publicación: solo recibe un PR de `develop` cuando el usuario decide publicar.

Cada commit, push, PR, fusión y etiqueta se pregunta antes al usuario, en los dos repositorios. Los pasos de este documento dicen cómo y en qué orden se hacen, no dan permiso para hacerlos.

1. **Trabajar.** Una rama `feature/<nombre>` por feature, creada desde `develop`, y otra con el mismo nombre en `docs/` si cambia la documentación. No hay fases ni versiones planeadas: la lista está en [backlog.md](backlog.md).
2. **Integrar.** Un PR por feature hacia `develop`. Con «CI listo» en verde, fusiona la rama de `docs/` en su `main` y después el PR de la feature. Se puede abrir antes como borrador para que el CI pruebe la rama.
3. **Acumular.** `develop` reúne features hasta que el usuario decide hacer un corte. Mientras hay un ensayo o una publicación en marcha, no se fusiona nada más en `develop`: lo publicado tiene que ser lo probado.
4. **Cortar y ensayar.** Se elige el número y se escriben las notas a partir de «Hecho desde el último corte»; se generan los instaladores desde `develop` y el usuario los prueba.
5. **Publicar.** PR de `develop` a `main`, fusión y etiqueta sobre el commit de `main`. Después se vacía «Hecho desde el último corte».

Los pasos 4 y 5 se detallan en [Publicar una versión](#publicar-una-versión).

## Dos repositorios

La app y su documentación viven separadas desde el 2026-11-22:

| Repositorio | Contenido |
|---|---|
| `shinobi-karaoke/shinobi-karaoke` | Código (`app/`, `worker/`), CI y `lanzamientos/` (notas de versión, botones de descarga e imágenes del README). |
| `shinobi-karaoke/shinobidocs` | Esta documentación y `docs/spikes/`. Se monta en la app como submódulo en `docs/`. |

Un cambio que toca documentación son dos commits:

1. En `docs/` (este repositorio): confirma y sube a la rama `feature/<nombre>`. Se fusiona en `main` al integrar la feature.
   ```sh
   cd docs
   git add -A && git commit -m "…" && git push
   ```
2. En la app: confirma el puntero nuevo junto con el código al que acompaña.
   ```sh
   cd ..
   git add docs && git commit -m "…"
   ```

El puntero de `develop` y de `main` de la app debe apuntar siempre a un commit ya subido de `main` de este repositorio. El CI de la app no descarga el submódulo: nada de lo que construye o prueba puede leer de `docs/`.

## Versiones y publicación

Cada versión publicada tiene su *Release* en GitHub, creada por el workflow `empaquetado.yml` al subir una etiqueta `v*` ([ADR 0020](adr/0020-publicacion-en-github-releases-y-politica-de-versiones.md)).

**Número de versión** (provisional mientras [0036](preguntas/0036-numero-de-version-y-politica-de-versiones.md) siga abierta): uno solo para app y worker, en SemVer. Las versiones preliminares llevan sufijo numerado: `0.2.0-alpha.1`, `0.2.0-alpha.2`, `0.2.0-beta.1`, `0.2.0-rc.1`. Con sufijo, la *Release* es *pre-release* y no pasa a "Latest". Un número publicado no se reutiliza: un error se corrige con el siguiente.

### Publicar una versión
1. En una rama `corte/<versión>` creada desde `develop`, sube el número y revisa el cambio:
   ```sh
   cd app
   npm run version:subir -- 0.2.0-alpha.1
   npm run version:comprobar
   ```
   Cambia `app/package.json`, `app/package-lock.json`, `worker/pyproject.toml`, `worker/shinobi_worker/__init__.py` y `worker/uv.lock` (en el worker con la forma PEP 440: `0.2.0a1`).
2. Escribe las novedades en `lanzamientos/notas/<X.Y.Z>/<versión>.md` (plantilla de la [spec 09 §3](ux/09-descarga-e-instalacion.md#3-notas-de-cada-release), con "Sin probar en esta versión"). Son **obligatorias**: con una etiqueta, el workflow falla si no existen o si conservan una línea `> Borrador`. «Qué cambió», «Todos los cambios» y «Compilación» los añade el workflow debajo.
   Si la versión trae novedades importantes, pon su número y sus puntos en `app/src/shared/novedades.ts` ([spec 14](ux/14-novedades.md)). Si solo corrige errores, no lo toques.
3. Con todo en `develop`, ensaya con `gh workflow run empaquetado.yml --ref develop`: genera los instaladores sin crear la *Release* de la versión. El resumen de la ejecución muestra los instaladores, `SHA256SUMS.txt` y las notas tal como saldrán; el artefacto `publicacion-<versión>` los contiene. El usuario prueba los instaladores; si algo falla, se corrige en una rama, se integra en `develop` y se repite el ensayo. **Son los mismos archivos que se publicarán** ([ADR 0034](adr/0034-publicar-los-instaladores-del-ensayo.md)): se guardan 30 días, y cualquier cambio posterior en `develop` o `main`, también en las notas, obliga a repetir el ensayo.
4. Con el ensayo aprobado por el usuario, abre el PR de `develop` a `main` y fusiónalo. La etiqueta tiene que apuntar a un commit contenido en `main`; si no, el workflow falla sin construir.
5. Crea y sube la etiqueta anotada sobre ese commit:
   ```sh
   git switch main && git pull
   git tag -a v0.2.0-alpha.1 -m "Shinobi Karaoke 0.2.0-alpha.1"
   git push origin v0.2.0-alpha.1
   ```
6. Sigue la ejecución (`gh run watch`). No construye nada: busca el ensayo de ese código, comprueba sus sumas y su certificado, y crea la *Release* con los 2 instaladores, `SHA256SUMS.txt`, las notas y los archivos de código fuente. Si falla antes de `publicar`, no se ha publicado nada. Sin ensayo válido, ensaya en `develop` y relanza la ejecución; si hay que cambiar código, corrige y etiqueta de nuevo (no muevas la etiqueta si ya hay *Release*).

7. Justo después de publicar `vX.Y.Z-pre.N`, sube `develop` a la siguiente previa (`-pre.N+1`) con `npm run version:subir` y abre un PR propio hacia `develop` ([ADR 0020](adr/0020-publicacion-en-github-releases-y-politica-de-versiones.md), fase 10 §2). Así ningún ensayo lleva el número de una versión ya publicada.

### Ajustes del repositorio (los hace el usuario)
- Variable `PUBLICACION_BORRADOR` (Settings → Secrets and variables → Actions → Variables): con `true`, la *Release* se queda en borrador hasta publicarla a mano. Sin la variable, se publica sola ([0140](preguntas/0140-publicar-las-alfas-como-pre-release-publica.md)).
- Recomendado: protección de `develop` contra *force push* y borrado (Settings → Rules → Rulesets).
- Recomendado: *immutable releases* (Settings → General → Releases) y una regla de etiquetas `v*` que solo permita a administradores crearlas, moverlas o borrarlas (Settings → Rules → Rulesets).

### Sin firma de código
Los instaladores no llevan firma comercial ([0001](preguntas/0001-firma-de-codigo-instaladores.md), ADR 0012): Windows muestra SmartScreen y no permite instalar con el Control inteligente de aplicaciones activo ([0044](preguntas/0044-control-inteligente-de-aplicaciones-en-windows.md)); macOS muestra el aviso de Gatekeeper para el DMG con firma *ad hoc*. La cabecera de las notas remite a `INSTALAR.md` ([spec 09](ux/09-descarga-e-instalacion.md)).
