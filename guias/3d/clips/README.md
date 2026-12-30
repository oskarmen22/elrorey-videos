# Clips 3D cortos para complementar los videos (30 dic 2026, pedido por Oscar)

Clips de 2 a 4 s hechos en Blender (bpy 4.5, ver `../README.md`) que se meten en una escena del video.

| Script | Qué hace | Tiempo en la nube |
|---|---|---|
| `vainilla3d.py salida 0 48` | Juguete 3D: mata de vainilla (`vainilla()` de la biblioteca) en una islita y una abejita con cara que vuela alrededor; cielo rosa-morado de la saga. 48 cuadros 540x960, Cycles 20 muestras | ~9 s por cuadro solo, ~20 s con otro render en paralelo |
| `xvfb-run -a env LIBGL_ALWAYS_SOFTWARE=1 python templo3d.py salida` | Pizarrón 3D: templo romano con líneas Freestyle que tiemblan como gis sobre verde pizarrón (Workbench). 18 cuadros de ida y vuelta, 720x1280 | ~30-45 s por cuadro (Freestyle) |

Cómo se usan:
- En `componer.py` (estilo Gemini/juguete): en la escena, `"clip": "carpeta/f%03d.png", "clip_n": 48, "clip_fps": 12, "clip_modo": "corrido"`.
- En animation-studio: se cargan en `init()` con `Studio.loadImage` y se dibujan con `ctx.drawImage`; con
  `globalCompositeOperation = 'lighten'` las líneas de gis se mezclan con el pizarrón del estilo `chalk`
  (ver `../../2d/ejemplo-pizarron-ano-nuevo/film.js`, función `templo3d`).
- Animación 2D corta para un clip de `componer.py`: hacer el proyecto de animation-studio, `render.js video`
  y sacar cuadros con ffmpeg (numerar desde 000). Ejemplo: `../../2d/ejemplo-polinizacion/` (6.4 s, estilo flat).
