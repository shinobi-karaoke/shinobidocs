# 0047 — Funciones opcionales e instalación por piezas

- Estado: Aceptado
- Fecha: 2026-12-29
- Origen: propuestas [063](../propuestas/063-elegir-funciones-y-modelos.md), [019](../propuestas/019-sincronia-automatica-por-alineacion-forzada.md) y [053](../propuestas/053-transcribir-la-letra.md); maqueta aprobada por el usuario (2026-12-29)
- Cambia: [0009](0009-gestor-de-runtime-y-dobles-de-prueba.md) (fases de instalación) y [0028](0028-sincronia-automatica-por-alineacion-forzada-prueba-tecnica-y-etapa-1.md) (modelo de alineación)

## Contexto
La primera vez se instala todo, varios GB, también para quien solo canta karaokes en video o usa instrumentales. La app solo distingue «motor completo» o «incompleto». Con dos funciones nuevas, cada una con su modelo, eso no se sostiene.

## Decisión
1. **Tres funciones opcionales**: separar la voz, sincronizar la letra con la voz y escribir la letra desde la voz. Las dos últimas necesitan la primera. `shared/funciones.ts` es la única fuente de requisitos, tamaños y aptitud del equipo.
2. **Motor básico**: Python, lectura de audio y video, YouTube y exportación. Sus requisitos (`<plataforma>-basico.txt`) son un subconjunto exacto, en versión y huella, de los completos. Lo comprueba una prueba.
3. **Aptitud del equipo**: menos de 8 GB de memoria, no recomendado; sin NVIDIA, lento o justo. Avisa y nunca impide. Umbrales provisionales.
4. **Dos etapas**. `instalar` deja listo el motor básico y la app se puede usar. `InstaladorFunciones` añade después los componentes de IA y los modelos, con la app en marcha:
   - instala solo los paquetes que faltan (`--no-deps`), así que no toca lo que está en uso ni baja de versión yt-dlp;
   - un fallo o una cancelación dejan el motor como estaba.
   - `instalacion.nivel` vale `ia` si no está guardado, y la versión del manifiesto **no sube**: quien ya tiene la app no repara ni descarga nada.
5. **Plan de preparación** (`shared/planPreparacion.ts`): los pasos de una canción según su tipo, lo elegido y lo instalado. Lo enseña «Añadir canción» y lo ejecuta la preparación.
6. **Idiomas de voz**: español, inglés y portugués. El idioma principal es opcional; con «Mezcla varios idiomas», la sincronía elige el de cada línea.
7. **Modelos**, con revisión y huella fijadas en el manifiesto:
   - Sincronizar: `facebook/wav2vec2-xlsr-53-espeak-cv-ft` (Apache-2.0, 1,26 GB), uno para los tres idiomas. Compara sonidos; la letra se convierte con **eSpeak NG** (GPL-3.0-or-later).
   - Escribir la letra: Whisper large-v3-turbo (MIT, 1,62 GB) con **faster-whisper** (MIT) y CTranslate2 (MIT).

   La alineación es código propio sobre PyTorch, sin `transformers`: repite las cifras de la prueba (mediana de 37 ms por palabra).

   Sus paquetes van en una lista aparte (`<plataforma>-voz.txt`, 21 a 51 MB), que se instala encima de los componentes de IA. Meterlos en la lista completa cambiaría su huella y obligaría a reparar. Una marca dentro del entorno avisa si una reparación los borró, y entonces se reponen solos.

   **Voz que no está en la letra** (2026-12-30, prueba del usuario): entre líneas y al final cabe voz sin asignar, con un coste. Quitando versos a 7 canciones, las líneas a más de 1 s bajan del 4,9 al 2,0 % si falta el principio, del 10,2 al 3,0 % si falta el medio y del 8,9 al 5,3 % si falta el final. Lo que queda son estribillos repetidos.

   **Inicios a mano**: mover un inicio lo anota (`origen_inicio: "manual"`). Ese inicio no cambia y la sincronía ciñe la línea a él. Marcar al ritmo no cuenta, porque es aproximado.

   Medidas en la [prueba técnica](../spikes/0047-voz-en-tres-idiomas/README.md).

## Alternativas
- **Un modelo de alineación por idioma**: 3,8 GB en vez de 1,26, y peor en inglés.
- **Reinstalar la lista completa al añadir una función**: más simple, pero toca paquetes en uso y puede devolver yt-dlp a una versión anterior.
- **Subir la versión del manifiesto**: obligaría a todos a reparar el motor.

## Consecuencias
- Sin funciones, la descarga baja de varios GB a unos 150 MB en Windows.
- Quitar una función borra su modelo. Los componentes de IA siguen instalados; recuperar ese espacio queda por resolver.
- El portugués no tiene tiempos de referencia: hay que revisarlo de oído antes de anunciarlo sin reservas.
- eSpeak NG, faster-whisper y CTranslate2 están en los avisos de terceros.
- Una canción añadida mientras se descarga «Separar la voz» espera y se prepara sola al terminar.
