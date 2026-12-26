"""Mide en un .blend las reglas de animación que se pueden medir y saca las siluetas.

revisa_3d.py escena.blend carpeta_siluetas [cuadro ...]
Mide el ranchero de escena_ranchero.py: Cabeza, Ojo-1/Ojo1, Ceja, Mano-1/Mano1 y el Grupo que lo gira.
"""
import sys

import bpy
from mathutils import Vector

blend, out, *clave = sys.argv[1:]
bpy.ops.wm.open_mainfile(filepath=blend)
sc = bpy.context.scene
fps = sc.render.fps
cuadros = range(sc.frame_start, sc.frame_end + 1)
obj = bpy.data.objects
FONDO = ("Tabla", "Fondo", "Travesano", "Poste", "Duela", "BajoPiso", "Tripie", "Brazo_luz", "Plato", "Foco", "Corte_")
piezas = [o for o in sc.collection.objects if o.type == "MESH" and not o.name.startswith(FONDO)]

cabeza, ojo, mundo = [], [], {}
for f in cuadros:
    sc.frame_set(f)
    cabeza.append(Vector(obj["Cabeza"].rotation_euler))
    ojo.append(obj["Ojo1"].scale.z)
    for o in piezas:
        m = o.matrix_world
        mundo.setdefault(o.name, []).append([m @ Vector(c) for c in o.bound_box])


def seg(n):
    return f"{n / fps:.2f} s"


# 1. qué piezas se mueven alguna vez
movidas = [n for n, v in mundo.items() if any((a - b).length > 1e-4 for q in v[1:] for a, b in zip(q, v[0]))]
print("PIEZAS", len(piezas), "se mueven", len(movidas), "| quietas:", sorted({n.split('.')[0].rstrip('-0123456789') for n in mundo if n not in movidas}))

# 2. giro de la cabeza: cuándo, con impulso o no, y cómo sale y llega
paso = [(cabeza[i + 1] - cabeza[i]).length for i in range(len(cabeza) - 1)]
mov = [i for i, p in enumerate(paso) if p > 1e-4]
ini, fin = mov[0], mov[-1] + 1
total = cabeza[fin] - cabeza[ini]
avance = [(cabeza[i] - cabeza[ini]).dot(total) / total.length_squared for i in range(ini, fin + 1)]
mitad = next(i for i, a in enumerate(avance) if a >= 0.5) / (len(avance) - 1)
print(f"CABEZA cuadros {ini + 1}-{fin + 1} ({seg(fin - ini)}) | impulso contrario: {'sí' if min(avance) < -0.02 else 'no'} |"
      f" se pasa y vuelve: {'sí' if max(avance) > 1.02 else 'no'} | la primera mitad del camino ocupa {mitad:.0%} del tiempo")

# 3. ojos contra cabeza, y parpadeo
abre = next(i for i, v in enumerate(ojo) if v > ojo[0] + 0.02)
print(f"OJOS empiezan a abrir en el cuadro {abre + 1}; la cabeza empieza en el {ini + 1}: diferencia {abre - ini} cuadros ({seg(abs(abre - ini))})")
base = max(ojo)
bajo = [i for i in range(fin, len(ojo)) if ojo[i] < base * 0.98]
if bajo:
    a, b = bajo[0] - 1, bajo[-1] + 1
    c = min(range(a, b + 1), key=lambda i: ojo[i])
    print(f"PARPADEO cierra en {c - a} cuadros ({seg(c - a)}), abre en {b - c} ({seg(b - c)})")

# 4. cejas: ¿se mueven solas respecto a la cabeza?
def local(o, f):
    sc.frame_set(f)
    return obj["Cabeza"].matrix_world.inverted() @ o.matrix_world


ceja = next(o for o in piezas if o.name.startswith("Ceja"))
m0 = local(ceja, 1)
print("CEJAS se mueven en la cara:", "sí" if any(max(abs(x) for r in (local(ceja, f) - m0) for x in r) > 1e-4 for f in cuadros) else "no")

# 5. brazos y manos: ¿son espejo?
sc.frame_set(sc.frame_end)
g = obj["Grupo"].matrix_world.inverted()
izq = [g @ (obj["Mano-1"].matrix_world @ v.co) for v in obj["Mano-1"].data.vertices]
der = [g @ (obj["Mano1"].matrix_world @ v.co) for v in obj["Mano1"].data.vertices]
ci, cd = sum(izq, Vector()) / len(izq), sum(der, Vector()) / len(der)
print(f"MANOS espejo: diferencia de {((Vector((-ci.x, ci.y, ci.z)) - cd).length) * 1000:.0f} mm entre una y el reflejo de la otra")

# 6. siluetas: todo el personaje en negro sobre blanco
negro = bpy.data.materials.new("Silueta")
negro.use_nodes = True
nt = negro.node_tree
nt.nodes.clear()
em, salida = nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeOutputMaterial")
em.inputs["Color"].default_value = (0, 0, 0, 1)
nt.links.new(em.outputs[0], salida.inputs["Surface"])
for o in sc.collection.objects:
    if o.type != "MESH":
        continue
    if o in piezas:
        o.data.materials.clear()
        o.data.materials.append(negro)
    else:
        o.hide_render = True
sc.world.node_tree.nodes["Background"].inputs["Color"].default_value = (1, 1, 1, 1)
sc.render.resolution_percentage = 30
sc.eevee.taa_render_samples = 4
for f in map(int, clave):
    sc.frame_set(f)
    sc.render.filepath = f"{out}/sil_{f:04d}.png"
    bpy.ops.render.render(write_still=True)
