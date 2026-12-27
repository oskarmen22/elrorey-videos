# Biblioteca 3D de ElRorey (estilo juguete)

Instalar Blender como módulo de Python (fuera del repositorio): ver `../README.md`
(`python3.11 -m venv /tmp/venv3d && /tmp/venv3d/bin/pip install bpy==4.5.18 numpy pillow`).

## Piezas (`elrorey3d.py`)

- **Muñecos:** `muneco(nombre, pos, piel, ropa, pantalon, pelo, peinado, gorro, prenda, chaleco, bigote, barba, lentes, cara, brazos, giro, salto, inclina, mira, alto)`
  - caras: `feliz`, `risa`, `sorpresa`, `triste`, `enojo`, `pensando`, `normal`
  - brazos (izquierdo, derecho): `abajo`, `arriba`, `saludo`, `cadera`, `señala`, `frente`, `cruzados`
  - prendas: `camisa`, `vestido`, `saco`, `overol`; gorros: `gorra`, `sombrero`, `vaquero`, `panuelo`, `copa`
  - peinados: `corto`, `largo`, `chongo`, `rizado`, `calvo`; pieles en `PIELES`
- **Utilería:** `uva`, `racimo`, `reloj`, `mesa`, `copa`, `tele_vieja`, `caja_madera`, `jitomate`, `cacao`, `arbol`, `nopal`, `casa`,
  `edificio_reloj`, `confeti`, `foquitos`
- **Escenarios:** `set_plaza_noche`, `set_estudio`, `set_dia`, `set_cuarto`; luces con `luz` y `luces_estudio`
- **Cámara y render:** `camara(pos, mira, lente)`, `render(ruta, ancho, transparente, muestras, alto)`

`catalogo.png` muestra los 6 tipos de cara y la utilería (se genera con `catalogo.py`).

## Tiempos de render (CPU de la nube, Cycles)

- Cuadro de 540x960 con 32 muestras: 15-60 s según la escena (los cuartos cerrados tardan más).
- Imagen fija de 1080x1920 con 40 muestras: 1-4 min.

## Armar un video (`componer.py`)

1. Voz y música como siempre: `guias/2d/tts.py` y `audio.py` → `mix.wav`, `timeline.json`, `guion.json`.
2. Por escena: un render fijo (`fondo`) o un clip 3D (`clip`, cuadros a 12 fps que se repiten de ida y vuelta).
   Las escenas animadas se hacen pasando el tiempo al script de la escena y moviendo `salto`, `inclina`, `giro`, la cámara o el confeti.
3. Escribe `plan.json` (formato en el encabezado de `componer.py`) con cámara, títulos y personajes recortados.
4. Revisa cuadros: `python3 componer.py plan.json cuadros 1 5 9`. Después el video: `python3 componer.py plan.json`.

La prueba de esta técnica es la escena de 1882 de las 12 uvas (27 dic 2026), en `guias/estilos/`.
