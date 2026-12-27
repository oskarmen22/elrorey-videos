# Videos 2D con animation-studio

Así se hizo el video de las 12 uvas (27 dic 2026), el primero con la herramienta nueva. Se usa para todos los videos diarios (ver CLAUDE.md).

## Pasos

1. Escribe el guion en `guion.json`: una lista con una frase o párrafo por escena.
2. Voz (edge-tts, Jorge, +13%, con las comprobaciones de calidad): `python3 tts.py` → `raw*.mp3` y `words.json`.
3. Pulido, música y línea de tiempo: `python3 audio.py` → `mix.wav` y `timeline.json`. Revisa la duración (62-90 s).
4. Proyecto: carga la skill `animation-studio` (herramienta Skill) y crea la carpeta en el scratchpad:
   `node <skill-dir>/scripts/new-project.js <carpeta> --format 9:16`.
5. Copia `ejemplo-12-uvas/score.js`, `film.js` e `index.html` (que ya carga `tl.js`) a la carpeta y genera los tiempos:
   `python3 hacer_tl.py <carpeta_audio> <carpeta>`. Copia `mix.wav` a `<carpeta>/out/music.wav`.
6. Cambia las escenas de `film.js`. Cada escena empieza en `ev.s[i]` (inicio de la escena i del guion) y
   los cambios dentro de la escena se atan a palabras con `wt(i, 'palabra')` en `score.js`.
7. Revisa: `node engine/render.js stills 2 9 16 …` y mira los PNG. Corrige y vuelve a revisar.
8. Render: `node engine/render.js video` (en segundo plano, unos minutos) y `node engine/render.js mux`
   → `out/<carpeta>.mp4`. Mide con ffprobe.

## Qué trae el ejemplo

- `uva()` y `racimo()`: personaje propio con cara (ojos, risa, rubor) y aplastar/estirar al caer.
- Personas inventadas con `Ch.person` (estilos `RICO`, `CHULO1`, `CAMPE`, `MAMA`…), gestos (`point`, `clap`, `cheer`, `shrug`).
- Mapa con ruta y pines (`Data.map`, `Data.route`, `Data.pin`), reloj, tele vieja, periódico genérico, calendario, viñedo.
- Títulos en papel rasgado que entran rebotando, notas a mano (`G.caption`), confeti, rayos.
- Transiciones entre escenas (`paper`, `whip`, `iris`, `wipe`, `flash`) y empujes de cámara (`Shots.push`).
- `subs()`: subtítulos karaoke con fondo negro redondeado y la palabra actual en amarillo, en y = 1420.
- Marca `@ElRorey` arriba a la derecha, blanca al 60 %, bold 34 px.

## Estilos

`STYLE` en `score.js`: `paper` (lápiz que tiembla y papel), `watercolor`, `chalk` (pizarrón), `pixel`, `neon`, `flat`.
Prueba uno sin cambiar código: `node engine/render.js stills 5 --style chalk`.
