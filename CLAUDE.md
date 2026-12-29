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

- **Estilo principal: depende del tema y rota** (decidido por Oscar el 28 dic 2026). El material base son las imágenes y GIF
  de Gemini que Oscar deja en Drive, usados tal cual (`guias/gemini.md`, `guias/3d/biblioteca/gemini_personajes.py` y
  `componer.py`). Reglas de estilo (mandan sobre todo lo demás de esta sección y de `guias/` si fijan un solo estilo):
  1. Guía por tema (se puede elegir otro si queda mejor): Navidad, fiestas y temas tiernos → plastilina; historia dramática,
     tragedias, misterios → película dramática; leyendas y terror → suspenso nocturno o neón oscuro; historia de México ligera →
     papel antiguo, lotería o cómic; videojuegos → pixel art o 3D retro de los 90; curiosidades y ciencia → juguete 3D, pizarrón
     o vector con luz; Culiacán → acuarela cálida o diorama miniatura; religión → acuarela luminosa o vitral, con respeto;
     chistes → caricatura toon o plastilina.
  2. Rotación: el tema normal no repite el estilo del tema normal anterior (revisa historial.md). La saga lleva un solo estilo en
     sus 6 episodios (la del 28 dic al 2 ene sigue en juguete 3D).
  3. Mínimo 4 rasgos claros del estilo en cada video (plastilina: huellas de dedos, superficie irregular, utilería de plastilina,
     12 fps, luz de maqueta; película dramática: luces y sombras fuertes, polvo/humo/lluvia, fondo desenfocado, grano, franjas
     negras, cámara lenta, música tensa; pixel art: una sola cuadrícula, pocos colores, letra pixelada legible, sonidos retro;
     toon: contorno grueso, aplastar y estirar, caras exageradas, líneas de movimiento). Títulos, transiciones y música en el
     mismo estilo; subtítulos y marca siempre legibles.
  4. Con qué se hace: a) imágenes y GIF de Gemini en Drive que ya tengan ese estilo; b) si no hay, créalo ese día (Blender para
     plastilina, juguete, diorama, 3D retro o película dramática; animation-studio o `guias/estilos/` para toon, papel, acuarela,
     pizarrón, pixel, neón, lotería, cómic o vector); c) para mañana, en `proximos.md` va el estilo de cada tema y el prompt
     COMPLETO de cada imagen (reemplazan el texto "juguete de vinilo" de `guias/gemini.md`, pero conservan fondo, formato y
     márgenes), con "Usa estos prompts tal cual" al inicio. Los paquetes que ya están en Drive se usan con el estilo que traen.
     No mezclar estilos que choquen.
  5. Revisión: cuadros de cada escena; si el estilo no se reconoce a simple vista, agrega detalles antes del video completo.
  6. Registro: en historial.md "ESTILO: nombre" y con qué se hizo; decirle a Oscar qué estilo llevó cada video y por qué.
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
