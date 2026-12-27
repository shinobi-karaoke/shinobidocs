# 0040 — Portada propia de una canción

- Estado: Aceptado
- Fecha: 2026-12-26
- Origen: propuesta [061](../propuestas/061-portada-propia-genero-y-etiquetas.md) y spec [03](../ux/03-anadir-cancion.md) («Ajustar la portada»)
- Relacionados: [0008](0008-seguridad-de-electron-y-protocolos-propios.md) y [0036](0036-imagen-o-video-de-fondo.md)

## Decisión
1. **La interfaz lee, recorta y compone la imagen** en un lienzo y manda dos JPEG: la compuesta (960 × 540) y la de partida (1600 px de lado como mucho). La vista previa usa la misma función, así que se guarda lo que se ve.
2. **Las dos se guardan en `fondos/`,** por el hash de su contenido, como cualquier fondo ([0036](0036-imagen-o-video-de-fondo.md)). Heredan la URL servible, la limpieza al arrancar y el viaje en paquetes y copias.
3. **`cancion.json` admite `portada`:** `imagen`, `original`, `formato` (`cuadrada` o `panoramica`), `x`, `y`, `zoom` (1 a 4) y `fondo` (`difuminado` o un color). Es tolerante: si no se entiende, se ve la tarjeta de siempre. Una versión anterior la ignora.
4. **Con portada propia, la tarjeta no escribe el título encima.** Sin ella, todo sigue igual.

## Seguridad
El proceso principal solo acepta `null` o dos JPEG de 8 MB como máximo, comprobados por su cabecera. El renderer nunca recibe ni envía rutas.

## Descartado
- **Guardarla en la carpeta de la canción:** las versiones anteriores rechazan un paquete con archivos que no conocen.
- **Componerla en el worker:** duplicaría el encuadre en dos lenguajes y podría no coincidir con la vista previa.

## Pendiente
La portada incrustada en el archivo de audio no se propone todavía: necesita que el worker la extraiga.
