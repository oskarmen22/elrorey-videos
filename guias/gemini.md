# Imágenes de Gemini para los videos (decidido por Oscar el 27 dic 2026, cambiado el 28 dic 2026)

Gemini no se puede usar desde la sesión en la nube: no hay clave y la red bloquea su servidor (403).
El puente es **Google Drive**: las imágenes se generan en Gemini (PC o celular) y se guardan en Drive;
Claude las descarga con el conector de Drive (`search_files` + `download_file_content`) y arma el video con ellas.

## Carpeta en Drive

`ElRorey referencias` con las subcarpetas `personajes`, `escenarios`, `objetos` y `metodo` (esta guía y el código).
Nombre de cada imagen: `AAAA-MM-DD tema - qué es` (por ejemplo `2026-12-28 chocolate - vendedora de cacao`).
Así Claude las encuentra con `title contains 'chocolate'`.

## Cómo se usan en el video (Oscar lo pidió para TODOS los videos el 28 dic 2026)

Los videos se arman con estas imágenes y GIF **tal cual**. No se vuelven a modelar en Blender.

1. Busca el paquete del día: `search_files` con `title contains 'AAAA-MM-DD'` (la fecha de hoy). Los nombres dicen el tema.
   Si hay un paquete con fecha de hoy que no es el de la saga, **ese es el tema normal de hoy**.
2. Lo que falte se toma de la biblioteca de Gemini: `title contains 'elenco'` (personajes que sirven para todo) y
   `title contains 'fondo'` (escenarios que sirven para todo). También se puede reutilizar cualquier imagen de otro día.
3. Descarga con `download_file_content`. La respuesta dice la ruta donde quedó guardado el archivo (`[Image: source: …]`):
   cópialo de ahí con `cp`. Llega completo, no hay que volver a pedirlo.
4. Saca los cuadros de cada GIF: `python3 guias/3d/biblioteca/gemini_personajes.py "inventor (animado).gif" inventor`
5. En `plan.json` (`componer.py`): el escenario va en `fondo` y cada muñeco en `sprites`:
   `{"personaje": "inventor", "x": 540, "y": 1330, "alto": 620}`. Sirve la carpeta de cuadros (se anima solo) o el PNG
   sin fondo (respira y se mece). Todas las opciones están en el encabezado de `gemini_personajes.py`.
   - `alto` entre 380 y 700; con GIF no más de 640 o se ve borroso. Para verlo más grande, usa el PNG.
   - `y` es el piso: máximo 1340, para que los pies no queden detrás de los subtítulos. Ponlo donde el escenario tenga suelo.
   - Uno o dos muñecos por escena. Cambia de escenario, de muñeco o de acercamiento cada 4-6 s; con 3 escenarios
     alcanza para un video completo si cambias la cámara y quién sale.
6. Saca cuadros de cada escena y míralos antes del video completo: pies en el suelo, nada tapa el texto, nadie flota.
7. En `historial.md` anota `ESTILO: Gemini` y qué imágenes usaste.

Blender y la biblioteca 3D quedan solo para un objeto que de verdad falte. Si no hay nada que sirva en Drive, dilo
claramente en el mensaje final a Oscar.

## El paquete de mañana

Gemini solo se puede usar desde la PC de Oscar, así que las imágenes se hacen un día antes. Al terminar los videos de hoy,
elige los temas de mañana (tema normal, conmemoración si hay, chistes si es sábado) y escríbelos en `proximos.md`:
fecha, tema, datos ya verificados, 3 personajes y 3 escenarios que harían falta. La PC lee ese archivo, hace las imágenes
y las deja en Drive con la fecha de mañana en el nombre.
## Qué se pide a Gemini

1. **Personajes**: quién es, qué trae en las manos y qué hace, seguido de:

   > Estilo juguete de vinilo 3D, formas redondeadas y materiales semi-mate, cabeza grande y cuerpo pequeño. Fondo azul cielo liso y uniforme, formato horizontal 16:9, cuerpo completo, centrado y con mucho margen, sin sombra en el fondo, sin texto ni logos.

   Si el personaje lleva azul, el fondo se pide verde salvia. Gris no: deja sombra y huecos al recortar.
   Después se pide la misma imagen en PNG con fondo transparente, y se anima la del fondo liso.

2. **Escenarios**: lo que se quiere, seguido de:

   > Diorama 3D estilo juguete de vinilo, formas redondeadas y materiales semi-mate, iluminación suave cinematográfica, colores vivos, vista ligeramente desde arriba, piso despejado al centro para poner un personaje encima, formato vertical 9:16, sin texto, sin logotipos, sin personas.

3. **Personajes u objetos para modelar en 3D** (solo si se van a reutilizar en Blender): lo que se quiere, seguido de
   este texto tal cual (regla de CLAUDE.md, videos 3D):

   > Estilo render 3D limpio para videojuegos (mid-poly), con sombreado suave (smooth shading) sin facetas ni polígonos visibles. Superficies lisas y materiales semi-mate sin microtexturas ni pelaje hiperrealista. Proporciones estilizadas y formas redondeadas. Iluminación suave de estudio, fondo gris claro liso, pose neutra en A-pose, hoja de referencia con vista frontal y lateral.

## Reglas

- Nada de personas reales (ni parecidas), logos, marcas ni personajes con derechos. Personajes inventados.
- Los datos se revisan antes de pedir la imagen (por ejemplo, el chicle rosa es de 1928: no va en un taller de 1870).

## Primer lote de prompts (elenco fijo + saga del 28 dic al 2 ene)

Elenco que se repite en muchos videos (personajes inventados):
1. Abuelo culichi de 70 años, bigote blanco, sombrero de palma, camisa a cuadros y huaraches, sonriente.
2. Señora sinaloense de 50 años con rebozo, delantal y chongo, cariñosa.
3. Niño de 9 años curioso, playera roja, gorra al revés, mochila.
4. Niña de 10 años con trenzas y lentes, overol de mezclilla, cuaderno en la mano.
5. Campesino de 40 años con sombrero, camisa de manta y paliacate, fuerte.
6. Científica genérica de bata blanca con lentes y tabla de notas (época años 50).
7. Caballero genérico del siglo XIX con saco, chaleco y sombrero de copa.

Saga "Lo que el mundo le debe a México" (escenarios u objetos, con el texto 2 o el 1 según el caso):
1. Lun 28 chocolate: mazorca de cacao abierta con granos, jícara con chocolate espumoso, molinillo de madera.
2. Mar 29 chicle: **paquete listo en Drive** (3 personajes con su GIF y 3 escenarios).
3. Mié 30 vainilla: **paquete listo en Drive** (3 personajes y 3 escenarios; con GIF la vainillera y el botánico, la abejita solo en PNG).
4. Jue 31 jitomate: mata de jitomate con frutos rojos en una milpa; canasta de jitomates.
5. Vie 1 ene píldora: laboratorio de química de los años 50 con matraces y pizarrón (sin personas reales).
6. Sáb 2 ene TV a color: taller de electrónica de los años 40 con una tele de madera y bulbos.
