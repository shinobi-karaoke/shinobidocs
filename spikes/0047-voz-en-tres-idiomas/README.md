# Prueba técnica: sincronizar y transcribir en español, inglés y portugués

Código desechable del 2026-12-29 para el [ADR 0047](../../adr/0047-funciones-opcionales-e-instalacion-por-piezas.md) y la revisión del [0028](../../adr/0028-sincronia-automatica-por-alineacion-forzada-prueba-tecnica-y-etapa-1.md). Aquí no hay letras ni audio. Las rutas suponen la carpeta de trabajo de la prueba, así que los scripts sirven de referencia, no para ejecutarlos tal cual.

## Material
- 32 canciones Creative Commons: 8 en español y 12 en inglés de JamendoLyrics MultiLang, con cada palabra marcada a mano; 12 en portugués de `Felipehonorato/pt_it_jamendolyrics`, solo con texto.
- 7 canciones del usuario. Dos tienen tiempos hechos a mano: una con 26 finales y un dúo con 36 líneas y 167 palabras.
- Equipo: RTX 4070, Ryzen 5 7600. Voz separada con el modelo Calidad.

## Sincronizar, sin dar ningún tiempo
| Idioma | Un modelo por idioma | Modelo único de sonidos |
|---|---|---|
| Español, 2199 palabras | 99 % a ≤ 200 ms, mediana 31 ms | 99 %, 29 ms |
| Inglés, 3439 palabras | 89 %, 42 ms | 94 %, 34 ms |
| Portugués, 2322 palabras | sin verdad | coincide con el del idioma en el 95 % |
| Dúo del usuario | 92 %, 40 ms | 92 %, 37 ms |

Final de línea (`finales.py`, con el modelo español): se alarga hasta que la voz cae 18 dB, y un silencio de 400 ms dentro de la última palabra la cierra. Error mediano de 50 ms (26 finales) y 68 ms (36 finales). La segunda regla salió del propio dúo: falta confirmarla con otra canción.

## Transcribir (Whisper large-v3-turbo)
Palabras con error, mediana y media: español 8 y 11 %, portugués 11 y 17 %, inglés 16 y 21 %. Idioma detectado en 30 de 32.

## Mezcla de idiomas
Una canción con 34 de 101 líneas en inglés: tratar cada línea en su idioma sube las inglesas del 76 al 83 % a ≤ 200 ms. Para transcribir, fijar el idioma principal da 21 % de error frente al 32 % del modo multilingüe.

## Descartados
Qwen3-ForcedAligner (32 % de inicios a ≤ 300 ms), Qwen3-ASR 1.7B (29 % de error) y Whisper large-v3 (no mejora a turbo y pesa el doble).
