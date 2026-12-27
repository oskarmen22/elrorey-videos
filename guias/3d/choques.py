"""Busca, cuadro por cuadro, piezas del muñeco metidas dentro de otras.

choques.py escena.blend [paso]
Imprime cada par con la profundidad máxima (mm) y en qué cuadros pasa.
"""
import sys
from collections import defaultdict

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

bpy.ops.wm.open_mainfile(filepath=sys.argv[1])
PASO = int(sys.argv[2]) if len(sys.argv) > 2 else 1
scene = bpy.context.scene
FUERA = ("Cerro", "Suelo", "Sol", "Halo", "Trazo", "Pitayo", "Brazo.", "Hebilla")
objs = [o for o in scene.objects if o.type == "MESH" and not o.name.startswith(("Fondo", "BajoPiso", "Corte_"))]

DIRS = [Vector(d).normalized() for d in ((0.83, 0.41, 0.37), (-0.29, 0.91, -0.31), (0.17, -0.47, 0.87))]


def dentro(bvh, p):
    votos = 0
    for d in DIRS:
        n, o = 0, p
        while n < 40:
            hit = bvh.ray_cast(o, d)[0]
            if hit is None:
                break
            n += 1
            o = hit + d * 1e-5
        votos += n % 2
    return votos >= 2



def clase(n):
    return n.split(".")[0].rstrip("-0123456789")


# uniones que sí deben encimarse: así está armado el muñeco
def grupo(*n):
    return {frozenset((a, b)) for a in n for b in n}


CARA = ("Cara", "Nariz", "Ojo", "Parpado", "Ojera", "Ceja", "Bigote", "Surco", "Oreja", "Boca", "Arruga", "Melena", "Mechon")
UNIONES = grupo("Tabla", "Travesano", "Poste", "Duela") | grupo("Tripie", "Poste_luz", "Brazo_luz", "Plato_tapa", "Plato_dentro", "Plato_fuera", "Plato_orilla", "Foco")
UNIONES |= grupo("Pata", "Respaldo_p", "Asiento", "Barrote") | grupo("Copa", "Toquilla", "Ala") | grupo(*CARA)
UNIONES |= {frozenset(x.split()) for x in (
    "Pantalon Zapato", "Pantalon Camisa", "Pantalon Saco", "Camisa Saco", "Camisa Cuello_camisa", "Camisa Cuello", "Saco Boton",
    "Saco Puno", "Saco Cuello_camisa", "Puno Mano", "Saco Mano", "Cuello Cara", "Cuello Cuello_camisa", "Cuello Saco",
    "Cuello Melena", "Cuello Mechon", "Camisa Puno", "Tripie Duela", "Poste_luz Duela", "Pata Duela", "Respaldo_p Duela")}
POR_HOMBRO = set()

res, piso = defaultdict(dict), {}
for f in range(scene.frame_start, scene.frame_end + 1, PASO):
    scene.frame_set(f)
    dg = bpy.context.evaluated_depsgraph_get()
    datos = {}
    for o in objs:
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        mw = ev.matrix_world
        vs = [mw @ v.co for v in me.vertices]
        ps = [tuple(p.vertices) for p in me.polygons]
        ev.to_mesh_clear()
        lo = Vector(map(min, zip(*vs)))
        hi = Vector(map(max, zip(*vs)))
        datos[o.name] = (vs, ps, BVHTree.FromPolygons(vs, ps), lo, hi)
        if o.name.startswith(("Zapato", "Pantalon")) and lo.z < -0.012:
            piso[o.name] = min(piso.get(o.name, 0), lo.z)
    nombres = sorted(datos)
    for i, a in enumerate(nombres):
        va, pa, ta, la, ha = datos[a]
        for b in nombres[i + 1:]:
            vb, pb, tb, lb, hb = datos[b]
            par = frozenset((clase(a), clase(b)))
            if par in UNIONES:
                continue
            if any(la[k] > hb[k] or lb[k] > ha[k] for k in range(3)):
                continue
            cruces = ta.overlap(tb)
            puntos = [sum((va[v] for v in pa[x]), Vector()) / len(pa[x]) for x, _ in cruces]
            if par in POR_HOMBRO:
                puntos = [p for p in puntos if p.z < 1.29]
            if not puntos:
                continue
            res[(a, b)][f] = (len(puntos), sum(puntos, Vector()) / len(puntos))

for (a, b), cuadros in sorted(res.items(), key=lambda kv: -max(v[0] for v in kv[1].values())):
    fs = sorted(cuadros)
    pico = max(fs, key=lambda f: cuadros[f][0])
    n, p = cuadros[pico]
    print(f"{a:10s} x {b:10s} cruces {n:4d}  cuadros {fs[0]}-{fs[-1]} ({len(fs)})  en ({p.x:.2f},{p.y:.2f},{p.z:.2f})")
for n, z in piso.items():
    print(f"BAJO EL PISO {n}: {z * 1000:.1f} mm")
print("CHOQUES", len(res), "| bajo el piso", len(piso))
