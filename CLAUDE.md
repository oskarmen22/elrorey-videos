# Reglas de ElRorey (decididas por Oscar — tienen prioridad)

## Duración mínima: MÁS DE 1 MINUTO (actualizado 8 dic 2026)

TikTok solo paga (Programa Creator Rewards) videos de 1 minuto o más. Oscar decidió que
TODOS los videos duren más de 61 segundos. Estas reglas REEMPLAZAN las duraciones que diga
el prompt de la tarea programada ("45 a 60 segundos", "30 a 45 segundos", "35 a 50 segundos"):

| Tipo de video | Duración |
|---|---|
| Tema normal del día | 65 a 75 s (meta ~70 s; con rate '+13%' ≈ 190-220 palabras) |
| Conmemoración | 62 a 70 s (origen + 2-3 datos curiosos verificados + felicitación) |
| Chistes (sábado) | 62 a 75 s, con 5 chistes (6 si no alcanza). Gancho: "Cinco chistes para mandarle a tu compa. El último es el mejor" |

Mínimo absoluto: 62.0 s. Máximo: 90 s.

### Cómo llegar a la duración
- Con CONTENIDO real: otro dato verificado, más contexto, un giro más, un chiste más.
- NUNCA con silencio, pantallas congeladas, voz más lenta (no bajes el rate '+13%') ni relleno vacío.
- Estructura del tema normal: gancho (0-3 s) → contexto (hasta ~15 s) → 3-4 datos o giros, cada uno
  con su escena → remate sorprendente → cierre "Sígueme en ElRorey".
- Antes de grabar, cuenta las palabras del guion: si son menos de 190, agrega otro dato verificado.
- Cambia de escena o de elemento visual cada 4-6 s para que el minuto no se sienta lento.
- La música de fondo debe durar todo el video.

### Comprobaciones obligatorias
1. Después de generar el audio: suma la duración. Si narración + cierre < 62 s, no renderices:
   agrega contenido, genera solo el audio nuevo con la misma voz y vuelve a medir.
2. Antes de subir a GitHub/Buffer: mide el MP4 final con
   `ffprobe -v error -show_entries format=duration -of csv=p=0 VIDEO.mp4`.
   Si da menos de 62.0 o más de 90, NO lo subas ni lo programes: corrige y vuelve a renderizar.
   Revisa también que voz y música lleguen hasta el final.
3. En historial.md anota también la duración en segundos de cada video.
4. En el mensaje final a Oscar, di la duración final de cada video.

## Saga semanal (decidido por Oscar el 11 dic 2026)

Cada semana hay una SAGA: una serie de 6 episodios sobre un mismo tema, uno diario de lunes a sábado.

- Es un video EXTRA: no reemplaza el tema normal del día. Se programa a las **8:30 pm** en TikTok y Facebook.
- Duración: 62 a 70 s, como todo lo demás (reglas de arriba). Cada episodio: 3-4 datos curiosos verificados de su tema.
- Cada episodio empieza diciendo "Saga de [tema], episodio N: [nombre]" y termina con un adelanto del siguiente
  ("Mañana, …") y "Sígueme en ElRorey para el siguiente episodio". El sábado es el episodio final: pregunta
  "¿Qué saga quieren la próxima semana?".
- Misma estética en los 6 episodios (que se note que son serie): mismo título "SAGA DE …" arriba y el número de episodio.
- El archivo `sagas.md` guarda la saga en curso con sus 6 episodios y la lista de sagas ya hechas (no repetir).

### Qué hacer cada día
- **Domingo** (después de los videos del día): elige la saga de la semana que empieza mañana y escríbela en `sagas.md`
  (tema y los 6 episodios con el dato principal de cada uno). Si en Buffer hay una idea cuyo título empiece con
  "SAGA:", usa ese tema. Si no, elige tú uno variado y atractivo (inventores, misterios del mundo, animales
  increíbles, consolas, historia de Sinaloa, mitos, etc.), apoyándote en las métricas de Buffer y en lo que la gente
  pidió en comentarios si lo sabes. En el mensaje final a Oscar dile cuál es la saga y sus 6 episodios para que
  pueda cambiarla.
- **Lunes a sábado**: lee `sagas.md` y haz el episodio del día además del video normal. Si en Buffer hay una idea
  "TEMA: Saga …" con fecha de hoy, esa manda (como la Saga de pintores del 14-19 dic).
- Las mismas prohibiciones de siempre: nada de fotos o retratos de personas reales, obras de arte con derechos,
  violencia gráfica; temas políticos neutrales; un episodio religioso cuenta para el límite de 2 por semana.
- Cada episodio se anota en `historial.md` con su duración, y al final de la semana se marca la saga como hecha en `sagas.md`.
- Hay más publicaciones por día: si Buffer llega a su límite de 10 programadas, avísale a Oscar.

## Videos 3D en Blender (decidido por Oscar el 25 dic 2026)

Aplica cuando Oscar PIDA un video 3D hecho en Blender. No cambia los videos diarios automáticos.

1. Primero se hace la imagen de referencia en **Gemini, en la PC de Oscar**.
2. El prompt para Gemini lleva lo que Oscar quiere hacer, seguido de este texto tal cual:

   > Estilo render 3D limpio para videojuegos (mid-poly), con sombreado suave (smooth shading) sin facetas ni polígonos visibles. Superficies lisas y materiales semi-mate sin microtexturas ni pelaje hiperrealista. Proporciones estilizadas y formas redondeadas. Iluminación suave de estudio, fondo gris claro liso, pose neutra en A-pose, hoja de referencia con vista frontal y lateral.

3. Con esa imagen se modela y se anima en Blender.
4. Si la sesión no tiene acceso a la PC (por ejemplo, en la nube), dale a Oscar el prompt completo, listo para pegar en Gemini, y espera a que mande la imagen.
5. Antes de entregar, revisa cuadro por cuadro que al animar ninguna pieza atraviese a otra que no deba.

## Guía de animación (decidido por Oscar el 26 dic 2026)

`guias/animacion-3d.md` es para hacer los videos que se publican en las redes de ElRorey.

- **En todo video con personajes animados** (diarios, saga y los que pida Oscar, en 2D o 3D): antes de animar, lee de la guía
  "Poses", "Movimiento", "Cara y voz" y "Para los videos de ElRorey", y al terminar pasa lo que aplique de "Revisión antes de entregar".
- **Si la escena es 3D en Blender**: sigue la guía completa y usa las herramientas de `guias/3d/` (ver su `README.md`),
  además de las reglas de la sección anterior.
- La guía no cambia la duración, el formato ni el estilo de los videos diarios.

## Animación nueva y estilos variados (decidido por Oscar el 27 dic 2026)

Oscar pidió usar las herramientas de animación nuevas en los videos, variar el estilo y mejorar animaciones y dibujos.
Aplica a TODOS los videos diarios (tema normal, saga, conmemoración y chistes).

- **Estilo principal: 3D juguete** (elegido por Oscar el 27 dic 2026, ver `guias/estilos.md`). Se hace con la biblioteca
  `guias/3d/biblioteca/` (muñecos con caras y poses, utilería, escenarios) y el compositor `componer.py` (ver su README).
  Híbrido: fondos 3D fijos con cámara que se mueve + clips 3D animados a 12 fps en el gancho y en 1-2 momentos clave.
  Referencias: imágenes de Gemini que Oscar deja en Drive (`guias/gemini.md`). Lo que modeles nuevo, agrégalo a la
  biblioteca para reutilizarlo.
- **Estilos 2D de apoyo:** `animation-studio` (`guias/2d/README.md`) y las muestras de `guias/estilos/` (lotería, cómic,
  vector con luz), para variar algún día o si el render 3D no alcanza. Ya no se hacen los videos con dibujos planos de PIL.
- **La voz no cambia:** edge-tts con Jorge y las reglas de voz del prompt (`guias/2d/tts.py` y `audio.py`). El audio
  mezclado va como `out/music.wav` del proyecto. NUNCA uses las voces del engine (espeak, kokoro, piper, say).
- **Variar dentro del 3D:** cambia escenario, paleta de luz y elenco cada día; anota en historial.md el estilo y escenario.
  Si usas un estilo 2D, no repitas el mismo dos días seguidos. Guía 2D por categoría (se puede variar):
  | Categoría | Estilos |
  |---|---|
  | Historia de México | `paper` con tonos sepia, `watercolor` |
  | Videojuegos | `pixel` |
  | Curiosidades | `chalk` (pizarrón), `flat`, `paper` |
  | Leyendas y misterios | `neon` oscuro, `paper` nocturno con luz de vela |
  | Culiacán | `watercolor` cálido, `paper` |
  | Religión | `watercolor` suave y luminoso |
  | Chistes | `paper` o `flat` festivo, con personajes que actúan cada chiste |
  | Saga | un solo estilo para los 6 episodios, elegido el domingo y anotado en `sagas.md` |
- **Mejores dibujos y animación:**
  - Personajes inventados que actúan (`Ch.person`, animales, objetos con cara), con las reglas de `guias/animacion-3d.md`
    ("Poses", "Movimiento", "Cara y voz"): poses asimétricas, impulso antes de cada acción, aplastar y estirar,
    parpadeo, nunca todo congelado.
  - Cambio de escena o de elemento cada 4-6 s, con transiciones de `Shots` y movimientos de cámara.
  - El gancho se mueve desde el primer cuadro.
- **Revisión:** antes del render completo saca `stills` de cada escena y míralos (texto legible, nada tapado,
  nada en el 22 % de abajo salvo subtítulos). Al terminar pasa lo que aplique de "Revisión antes de entregar".
- **3D en Blender (`guias/3d/`):** opcional, solo para un gancho corto (3-4 s), si da el tiempo y hay modelo listo
  (unos 15 s por cuadro en la nube). Los videos 3D completos siguen siendo solo cuando Oscar los pida.
- Siguen todas las prohibiciones de siempre: nada de personas reales, logos, personajes o arte con derechos,
  ni documentos o titulares inventados que parezcan reales.
