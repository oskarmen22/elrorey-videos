# Imágenes de referencia con Gemini (decidido por Oscar el 27 dic 2026)

Gemini no se puede usar desde la sesión en la nube: no hay clave y la red bloquea su servidor (403).
El puente es **Google Drive**: Oscar genera las imágenes en Gemini (PC o celular) y las guarda en Drive;
Claude las descarga con el conector de Drive (`search_files` + `download_file_content`) y modela con ellas.

## Carpeta en Drive

`ElRorey referencias` con 3 subcarpetas: `personajes`, `escenarios`, `objetos`.
Nombre de cada imagen: `AAAA-MM-DD tema - qué es` (por ejemplo `2026-12-28 chocolate - vendedora de cacao`).
Así Claude las encuentra con `title contains 'chocolate'`.

## Qué se pide a Gemini

1. **Personajes y objetos para modelar en 3D** (los que se reutilizan): lo que se quiere, seguido de este texto tal cual
   (regla de CLAUDE.md, videos 3D):

   > Estilo render 3D limpio para videojuegos (mid-poly), con sombreado suave (smooth shading) sin facetas ni polígonos visibles. Superficies lisas y materiales semi-mate sin microtexturas ni pelaje hiperrealista. Proporciones estilizadas y formas redondeadas. Iluminación suave de estudio, fondo gris claro liso, pose neutra en A-pose, hoja de referencia con vista frontal y lateral.

2. **Escenarios** (para copiar colores, composición y luz del diorama): lo que se quiere, seguido de:

   > Diorama 3D estilo juguete de vinilo, formas redondeadas y materiales semi-mate, iluminación suave cinematográfica, colores vivos, vista ligeramente desde arriba, formato vertical 9:16, sin texto, sin logotipos, sin personas reales.

## Reglas

- Nada de personas reales (ni parecidas), logos, marcas ni personajes con derechos. Personajes inventados.
- Las imágenes de Gemini son **referencia**: se modela encima en Blender con `guias/3d/biblioteca/`.
  Un fondo de Gemini puede usarse directo en un video solo si Oscar lo dice.
- Si para el video de un día no hay referencias en Drive, se modela con la biblioteca sin esperar.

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
2. Mar 29 chicle: árbol de chicozapote con cortes en zigzag en el tronco y una cubeta, selva.
3. Mié 30 vainilla: planta de vainilla trepadora con flor amarilla y vainas, Papantla.
4. Jue 31 jitomate: mata de jitomate con frutos rojos en una milpa; canasta de jitomates.
5. Vie 1 ene píldora: laboratorio de química de los años 50 con matraces y pizarrón (sin personas reales).
6. Sáb 2 ene TV a color: taller de electrónica de los años 40 con una tele de madera y bulbos.
