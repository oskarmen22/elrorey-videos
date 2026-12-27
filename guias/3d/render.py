"""Renderiza cuadros de un .blend: render.py archivo.blend carpeta porcentaje muestras cuadro [cuadro ...] | todos"""
import os
import sys
import time

import bpy

blend, out, pct, samples, *cuadros = sys.argv[1:]
bpy.ops.wm.open_mainfile(filepath=blend)
s = bpy.context.scene
s.render.resolution_percentage = int(pct)
if s.render.engine.startswith("BLENDER_EEVEE"):
    s.eevee.taa_render_samples = int(samples)
lista = range(s.frame_start, s.frame_end + 1) if cuadros == ["todos"] else [int(c) for c in cuadros]
t0 = time.time()
for f in lista:
    path = os.path.join(out, f"{f:04d}.png")
    if cuadros == ["todos"] and os.path.exists(path):
        continue
    s.frame_set(f)
    s.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("CUADRO", f, round(time.time() - t0, 1), flush=True)
