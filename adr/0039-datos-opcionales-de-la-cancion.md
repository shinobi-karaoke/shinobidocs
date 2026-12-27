# 0039 — Datos opcionales de la canción: invitados, año, género y etiquetas

- Estado: Aceptado
- Fecha: 2026-12-26
- Origen: propuesta [061](../propuestas/061-portada-propia-genero-y-etiquetas.md) y spec [03](../ux/03-anadir-cancion.md)
- Relacionados: [0006](0006-persistencia-y-modelo-de-datos.md) y [0016](0016-temas-y-apariencia-resuelta.md)

## Decisión
`metadatos` de `cancion.json` admite, sin cambiar `esquema`:

| Campo | Forma |
|---|---|
| `invitados` | hasta 10 nombres |
| `anio` | entero de 1000 a 2100, o `null` |
| `genero` | un texto de hasta 60 caracteres, o `null` |
| `etiquetas` | hasta 20, de 40 caracteres como máximo |

- **Tolerantes:** ausentes o ilegibles, la canción se lee igual. Una versión anterior los ignora y, si guarda la canción, los pierde.
- **Al editar, lo que no se envía no se toca.** Cambiar el audio de una canción los conserva.
- **El artista principal sigue siendo la identidad:** agrupa, hereda el tema y se usa para buscar la letra. Los invitados solo se muestran y se buscan.
- El género y las etiquetas son texto libre, con las ya usadas como sugerencia. No hay un catálogo cerrado.

## Descartado
- **Guardar «Nombre ft. Otro» en el artista,** como hasta ahora: parte en dos al mismo artista.
- **Idioma:** la alineación ya lo detecta de la letra; se añadirá si hace falta corregirlo.
