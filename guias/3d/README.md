# Herramientas para video 3D

Las reglas de animación están en [`../animacion-3d.md`](../animacion-3d.md). Aquí están las herramientas, probadas en la nube sin tarjeta de video.

## Instalar

Python 3.11, ffmpeg, xvfb, las fuentes DejaVu y:

    python3.11 -m venv /tmp/venv3d
    /tmp/venv3d/bin/pip install bpy==4.5.18 numpy pillow

El entorno de Python se crea fuera del repositorio. Los renders y archivos `.blend` tampoco se suben.

## Uso (desde esta carpeta)

`X` es `xvfb-run -a env LIBGL_ALWAYS_SOFTWARE=1 /tmp/venv3d/bin/python`.

| Paso | Comando |
| --- | --- |
| Armar la escena de ejemplo | `/tmp/venv3d/bin/python escena_ranchero.py /tmp/escena.blend` |
| Buscar piezas atravesadas | `/tmp/venv3d/bin/python choques.py /tmp/escena.blend 1` |
| Medir reglas y sacar siluetas | `X revisa_3d.py /tmp/escena.blend /tmp/sil 14 96` |
| Renderizar | `X render.py /tmp/escena.blend /tmp/cuadros 100 8 todos` |
| Brochazos, marca, tarjeta y sonido | `/tmp/venv3d/bin/python acabado.py /tmp/cuadros /tmp/salida.mp4 "línea 1" "línea 2"` |
| Comprobar Rigify | `/tmp/venv3d/bin/python probar_rigify.py` |

## Qué saber

- `escena_ranchero.py` es el ejemplo del estilo pintado y solemne: 96 cuadros a 12 por segundo, personaje inventado, sin esqueleto. Para otro video se toma como base.
- `choques.py` y `revisa_3d.py` usan los nombres de piezas del ranchero. Para otra escena hay que cambiar esos nombres.
- `acabado.py` pone el polvo junto a la lámpara del ejemplo. Sin texto, usa la tarjeta final del ejemplo.
- Render en 1080x1920 con 8 muestras: unos 15 segundos por cuadro. `todos` salta los cuadros que ya existen, así que se puede retomar.
- `ejemplo-ranchero.mp4` es la prueba entregada; `siluetas.png` son los cuadros 14 y 96 en negro.
