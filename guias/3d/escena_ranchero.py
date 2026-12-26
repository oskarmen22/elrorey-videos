"""Prueba del estilo pintado y solemne: ranchero inventado sentado junto a una lámpara.

escena_ranchero.py salida.blend
"""
import math
import random
import sys

import bpy
from mathutils import Euler, Vector
from mathutils.bvhtree import BVHTree

OUT = sys.argv[1]
FPS, N = 12, 96
random.seed(11)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

LAMPARA = Vector((-0.40, 0.04, 1.88))  # el foco


def lin(h):
    def f(c):
        c = int(c, 16) / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (f(h[0:2]), f(h[2:4]), f(h[4:6]), 1)


def nodo(nt, tipo, **kw):
    n = nt.nodes.new(tipo)
    for k, v in kw.items():
        setattr(n, k, v)
    return n


def mate(nt, op, a, b=None):
    n = nodo(nt, "ShaderNodeMath", operation=op)
    for i, v in enumerate((a, b)):
        if v is None:
            continue
        if isinstance(v, (int, float)):
            n.inputs[i].default_value = v
        else:
            nt.links.new(v, n.inputs[i])
    return n.outputs[0]


def plano(name, h, fuerza=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out, em = nodo(nt, "ShaderNodeOutputMaterial"), nodo(nt, "ShaderNodeEmission")
    em.inputs["Color"].default_value = lin(h)
    em.inputs["Strength"].default_value = fuerza
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    return m


def pintado(name, colores, cortes, filo="FF9A3C", filo_min=0.72, escala=(14, 14, 14), ruido=0.5):
    """Tonos por bandas con orillas irregulares, como pinceladas, y filo de luz del lado de la lámpara."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out, em = nodo(nt, "ShaderNodeOutputMaterial"), nodo(nt, "ShaderNodeEmission")
    d, s, bw = nodo(nt, "ShaderNodeBsdfDiffuse"), nodo(nt, "ShaderNodeShaderToRGB"), nodo(nt, "ShaderNodeRGBToBW")
    nt.links.new(d.outputs[0], s.inputs[0])
    nt.links.new(s.outputs["Color"], bw.inputs[0])
    tc, mp, nz = nodo(nt, "ShaderNodeTexCoord"), nodo(nt, "ShaderNodeMapping"), nodo(nt, "ShaderNodeTexNoise")
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    mp.inputs["Scale"].default_value = escala
    nz.inputs["Scale"].default_value = 1.0
    nz.inputs["Detail"].default_value = 3.0
    nt.links.new(mp.outputs[0], nz.inputs["Vector"])
    # el ruido multiplica la luz: mueve las orillas de cada tono sin ensuciar las sombras
    factor = mate(nt, "ADD", mate(nt, "MULTIPLY", mate(nt, "SUBTRACT", nz.outputs["Fac"], 0.5), ruido * 2), 1.0)
    valor = mate(nt, "MULTIPLY", bw.outputs[0], factor)
    r = nodo(nt, "ShaderNodeValToRGB")
    pasos = [(0.0, colores[0])]
    for c0, c1, t in zip(colores, colores[1:], cortes):
        pasos += [(t * 0.92, c0), (min(1.0, t * 1.08), c1)]
    els = r.color_ramp.elements
    while len(els) < len(pasos):
        els.new(1.0)
    for e, (pos, h) in zip(els, pasos):
        e.position, e.color = pos, lin(h)
    nt.links.new(valor, r.inputs["Fac"])
    color = r.outputs["Color"]
    if filo:
        lw = nodo(nt, "ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.5
        geo = nodo(nt, "ShaderNodeNewGeometry")
        dot = nodo(nt, "ShaderNodeVectorMath", operation="DOT_PRODUCT")
        nt.links.new(geo.outputs["Normal"], dot.inputs[0])
        dot.inputs[1].default_value = Vector((-0.80, 0.05, 0.60)).normalized()
        f = mate(nt, "MULTIPLY", mate(nt, "GREATER_THAN", lw.outputs["Facing"], filo_min), mate(nt, "GREATER_THAN", dot.outputs["Value"], 0.25))
        mix = nodo(nt, "ShaderNodeMix", data_type="RGBA")
        nt.links.new(f, mix.inputs["Factor"])
        nt.links.new(color, mix.inputs["A"])
        mix.inputs["B"].default_value = lin(filo)
        color = mix.outputs["Result"]
    nt.links.new(color, em.inputs["Color"])
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    return m


def objeto(name, verts, faces, mat, sub=0, grosor=0.0, liso=True, sombra=True):
    m = bpy.data.meshes.new(name)
    m.from_pydata(verts, [], faces)
    for p in m.polygons:
        p.use_smooth = liso
    m.materials.append(mat)
    o = bpy.data.objects.new(name, m)
    scene.collection.objects.link(o)
    if sub:
        md = o.modifiers.new("Suave", "SUBSURF")
        md.levels = md.render_levels = sub
    if grosor:
        md = o.modifiers.new("Grosor", "SOLIDIFY")
        md.thickness, md.offset = grosor, 0
    o.visible_shadow = sombra
    return o


def loft(name, anillos, mat, n=20, tapas=True, **kw):
    """anillos: (z, cx, cy, a, b)."""
    ths = [2 * math.pi * k / n for k in range(n)]
    verts = [(cx + a * math.cos(t), cy + b * math.sin(t), z) for z, cx, cy, a, b in anillos for t in ths]
    faces = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k)
             for i in range(len(anillos) - 1) for k in range(n)]
    if tapas:
        faces.append(tuple(reversed(range(n))))
        faces.append(tuple(range((len(anillos) - 1) * n, len(anillos) * n)))
    return objeto(name, verts, faces, mat, **kw)


def tubo(name, puntos, radios, mat, n=10, **kw):
    pts = [Vector(p) for p in puntos]
    verts, lado = [], None
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        u = d.orthogonal().normalized() if lado is None else (lado - d * lado.dot(d)).normalized()
        lado = u
        v = d.cross(u).normalized()
        verts += [p + (u * math.cos(2 * math.pi * k / n) + v * math.sin(2 * math.pi * k / n)) * radios[i] for k in range(n)]
    faces = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k)
             for i in range(len(pts) - 1) for k in range(n)]
    faces.append(tuple(reversed(range(n))))
    faces.append(tuple(range((len(pts) - 1) * n, len(pts) * n)))
    return objeto(name, verts, faces, mat, **kw)


def bola(name, c, r, mat, n=14, **kw):
    anillos = []
    for i in range(9):
        ph = -math.pi / 2 + math.pi * (i + 0.15) / 8.3
        anillos.append((c[2] + r[2] * math.sin(ph), c[0], c[1], r[0] * math.cos(ph), r[1] * math.cos(ph)))
    return loft(name, anillos, mat, n=n, **kw)


def caja(name, c, t, mat, **kw):
    x, y, z = c
    a, b, h = t[0] / 2, t[1] / 2, t[2] / 2
    v = [(x + i * a, y + j * b, z + k * h) for k in (-1, 1) for j in (-1, 1) for i in (-1, 1)]
    f = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]
    return objeto(name, v, f, mat, liso=False, **kw)


def funde(nombre, piezas, voxel=0.009, alisa=8):
    dg = bpy.context.evaluated_depsgraph_get()
    verts, faces = [], []
    for o in piezas:
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        base = len(verts)
        verts += [v.co.copy() for v in me.vertices]
        faces += [[base + i for i in p.vertices] for p in me.polygons]
        ev.to_mesh_clear()
    mat = piezas[0].data.materials[0]
    for o in piezas:
        bpy.data.objects.remove(o)
    o = objeto(nombre, verts, faces, mat)
    md = o.modifiers.new("Funde", "REMESH")
    md.mode, md.voxel_size, md.use_smooth_shade = "VOXEL", voxel, True
    md = o.modifiers.new("Alisa", "SMOOTH")
    md.factor, md.iterations = 0.5, alisa
    return o


def despega(o, lamina, hueco):
    """Saca de una lámina los vértices que quedaron a menos de `hueco` de su centro, sin cambiarlos de lado."""
    grosor = lamina.modifiers["Grosor"]
    grosor.show_viewport = False
    dg = bpy.context.evaluated_depsgraph_get()
    centro = BVHTree.FromObject(lamina, dg)
    me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
    grosor.show_viewport = True
    o.modifiers.clear()
    o.data = me
    normales = [v.normal.copy() for v in me.vertices]
    for _ in range(3):
        for v, nv in zip(me.vertices, normales):
            donde, n, _i, d = centro.find_nearest(v.co)
            if d >= hueco:
                continue
            if d < 0.0025:  # casi en el centro: el grueso de la mano está al lado contrario de su normal
                v.co = donde + n * (-hueco if nv.dot(n) > 0 else hueco)
            else:
                v.co = donde + (v.co - donde).normalized() * hueco


def suave(a, b, x):
    k = min(1.0, max(0.0, (x - a) / (b - a)))
    return k * k * (3 - 2 * k)


# ---------- colores ----------
piel = pintado("Piel", ["46201F", "7E3826", "B45A33", "DE8248"], [0.13, 0.36, 0.80], filo_min=0.70, escala=(22, 22, 9), ruido=0.3)
saco = pintado("Saco", ["1D1208", "37270E", "584314", "80621F"], [0.10, 0.28, 0.70], escala=(26, 26, 7))
camisa = pintado("Camisa", ["4A2A36", "84545A", "BE8F80", "E8C29C"], [0.10, 0.28, 0.72], filo=None)
pantalon = pintado("Pantalon", ["160A0C", "2F1716", "4E271E", "753C25"], [0.06, 0.15, 0.40], escala=(20, 20, 6))
zapato = pintado("Zapato", ["100708", "24100C", "3E1D12", "6A3218"], [0.08, 0.2, 0.5])
pelo = pintado("Pelo", ["5A3A56", "8E687C", "CBA5A2", "F8DCC4"], [0.12, 0.30, 0.70], filo="FFC27A", filo_min=0.62, escala=(60, 60, 14))
paja = pintado("Paja", ["43230F", "7C481B", "B4762B", "E6A84A"], [0.11, 0.30, 0.72], escala=(8, 8, 60))
cinta = pintado("Cinta", ["14090A", "2B1210", "4A2016"], [0.12, 0.4], filo=None)
madera = pintado("Madera", ["180907", "2C100A", "47190C", "67290F", "8A3D13", "AC561A"], [0.035, 0.085, 0.19, 0.40, 0.80], filo=None, escala=(9, 9, 2.2), ruido=0.22)
piso = pintado("Piso", ["110706", "210D09", "371509", "54230C", "76340F"], [0.04, 0.11, 0.26, 0.55], filo=None, escala=(1.0, 14, 14))
silla = pintado("Silla", ["110605", "220D09", "35150B", "4E230F"], [0.28, 0.75, 1.0], escala=(20, 20, 3))
metal = pintado("Metal", ["0E0807", "1C100C", "33201A"], [0.12, 0.45], filo="B85A20", filo_min=0.8)
OSCURO = plano("Oscuro", "1E0C0C")
RANURA = plano("Ranura", "120605")

# ---------- escenario ----------
x = -2.2
i = 0
while x < 2.2:
    w = random.uniform(0.20, 0.30)
    caja(f"Tabla{i}", (x + w / 2, 1.0 + random.uniform(-0.006, 0.006), 1.55), (w - 0.012, 0.05, 3.3), madera)
    x += w
    i += 1
caja("Fondo", (0, 1.06, 1.55), (4.6, 0.02, 3.4), RANURA)
for z in (0.28, 2.62):
    caja("Travesano", (0, 0.955, z), (4.4, 0.05, 0.11), madera)
for xx in (-0.98, 0.72):
    caja("Poste", (xx, 0.945, 1.55), (0.10, 0.05, 3.2), madera)
j = 0
y = -2.4
while y < 0.96:
    caja(f"Duela{j}", (0, y + 0.11, -0.03), (4.6, 0.212, 0.04), piso)
    y += 0.22
    j += 1
caja("BajoPiso", (0, -0.7, -0.08), (4.6, 3.6, 0.02), RANURA)

# ---------- lámpara ----------
pie = Vector((-0.62, 0.28, 0))
for ang in (0.5, 2.6, 4.6):
    tubo("Tripie", [pie + Vector((0, 0, 0.42)), pie + Vector((0.24 * math.cos(ang), 0.2 * math.sin(ang), 0.012))], [0.013, 0.011], metal)
tubo("Poste_luz", [pie + Vector((0, 0, 0.02)), pie + Vector((0, 0, 1.9))], [0.017, 0.015], metal)
EJE = Vector((0.55, -0.66, -0.50)).normalized()  # hacia dónde alumbra
tubo("Brazo_luz", [pie + Vector((0, 0, 1.9)), LAMPARA - EJE * 0.17], [0.02, 0.02], metal)
giro = EJE.to_track_quat("Z", "Y")


def plato(name, perfil, mat, **kw):
    n = 40
    verts, faces = [], []
    for z, r in perfil:
        for k in range(n):
            t = 2 * math.pi * k / n
            verts.append(LAMPARA + giro @ Vector((r * math.cos(t), r * math.sin(t), z)))
    for i in range(len(perfil) - 1):
        faces += [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for k in range(n)]
    return objeto(name, verts, faces, mat, sombra=False, **kw)


def reflector(name, h0, h1, desde, hasta):
    """Interior del plato: degradado naranja que no depende de las luces."""
    m = plano(name, h0)
    nt = m.node_tree
    em = next(n for n in nt.nodes if n.type == "EMISSION")
    lw = nodo(nt, "ShaderNodeLayerWeight")
    mix = nodo(nt, "ShaderNodeMix", data_type="RGBA")
    nt.links.new(lw.outputs["Facing"], mix.inputs["Factor"])
    mix.inputs["A"].default_value, mix.inputs["B"].default_value = lin(desde), lin(hasta)
    nt.links.new(mix.outputs["Result"], em.inputs["Color"])
    return m


plato("Plato_dentro", [(-0.15, 0.035), (-0.10, 0.115), (-0.02, 0.165), (0.07, 0.19)], reflector("Dentro", "E8751E", "D4641A", "FFA43A", "B4480F"))
plato("Plato_fuera", [(-0.17, 0.045), (-0.115, 0.128), (-0.03, 0.182), (0.07, 0.205)], metal)
plato("Plato_tapa", [(-0.172, 0.001), (-0.168, 0.048)], metal)
plato("Plato_orilla", [(0.07, 0.188), (0.078, 0.197), (0.07, 0.207)], plano("Orilla", "FFC367"))
bola("Foco", LAMPARA - EJE * 0.03, (0.055, 0.055, 0.06), plano("Foco", "FFF0B8", 2.0), sombra=False)

# ---------- silla ----------
for sx in (-0.19, 0.19):
    tubo("Pata", [(sx, -0.10, 0.012), (sx, -0.08, 0.44)], [0.017, 0.022], silla)
    tubo("Respaldo_p", [(sx, 0.27, 0.012), (sx, 0.23, 0.46), (sx, 0.27, 0.98)], [0.019, 0.024, 0.018], silla)
caja("Asiento", (0, 0.07, 0.455), (0.45, 0.40, 0.045), silla)
for z in (0.80, 0.93):
    caja("Barrote", (0, 0.275, z), (0.37, 0.022, 0.065), silla)

# ---------- el ranchero ----------
piernas = [bola("p0", (0, 0.07, 0.585), (0.185, 0.13, 0.10), pantalon)]
for s in (-1, 1):
    piernas.append(tubo(f"p{s}", [(s * 0.095, 0.07, 0.575), (s * 0.145, -0.17, 0.578), (s * 0.172, -0.34, 0.57), (s * 0.172, -0.375, 0.50),
                                  (s * 0.166, -0.37, 0.30), (s * 0.162, -0.365, 0.10)],
                        [0.098, 0.082, 0.072, 0.066, 0.055, 0.047], pantalon, n=14, sub=1))
funde("Pantalon", piernas, voxel=0.008)
for s in (-1, 1):
    funde(f"Zapato{s}", [tubo("z", [(s * 0.16, -0.345, 0.085), (s * 0.165, -0.43, 0.062), (s * 0.17, -0.515, 0.048)], [0.058, 0.056, 0.036], zapato, n=14, sub=1),
                         tubo("z2", [(s * 0.16, -0.362, 0.135), (s * 0.161, -0.36, 0.07)], [0.052, 0.058], zapato, n=14)], voxel=0.007, alisa=4)

loft("Camisa", [(0.60, 0, 0.075, 0.155, 0.105), (0.78, 0, 0.065, 0.150, 0.100), (0.95, 0, 0.055, 0.175, 0.110), (1.09, 0, 0.055, 0.185, 0.100), (1.165, 0, 0.055, 0.075, 0.065)], camisa, sub=1)


def chaleco():
    """Suéter abierto en V: la abertura es ancha arriba y se cierra abajo."""
    niveles = [(0.60, 0.075, 0.178, 0.128, 0.05), (0.70, 0.070, 0.172, 0.122, 0.04), (0.80, 0.065, 0.175, 0.124, 0.07),
               (0.95, 0.055, 0.203, 0.134, 0.30), (1.07, 0.055, 0.224, 0.128, 0.46), (1.135, 0.055, 0.195, 0.110, 0.58), (1.175, 0.055, 0.100, 0.082, 0.75)]
    n = 36
    verts = []
    for z, cy, a, b, ab in niveles:
        for k in range(n):
            t = -math.pi / 2 + ab + (2 * math.pi - 2 * ab) * k / (n - 1)
            verts.append((a * math.cos(t), cy + b * math.sin(t), z))
    faces = [(i * n + k, i * n + k + 1, (i + 1) * n + k + 1, (i + 1) * n + k) for i in range(len(niveles) - 1) for k in range(n - 1)]
    return objeto("Saco_b", verts, faces, saco, sub=1, grosor=0.014)


torso = chaleco()
mangas = []
for k, z in enumerate((0.66, 0.735)):
    bola(f"Boton{k}", (0.008, -0.062 + 0.004 * k, z), (0.013, 0.007, 0.013), OSCURO)
for s in (-1, 1):
    objeto(f"Cuello_camisa{s}", [(s * 0.012, -0.020, 1.135), (s * 0.052, 0.0, 1.195), (s * 0.105, -0.035, 1.125), (s * 0.055, -0.062, 1.085)],
           [(0, 1, 2, 3)], camisa, grosor=0.008, liso=False)
    mangas.append(tubo(f"Manga{s}", [(s * 0.15, 0.06, 1.07), (s * 0.232, 0.05, 1.035), (s * 0.30, 0.03, 0.90), (s * 0.315, 0.005, 0.815),
                       (s * 0.292, -0.11, 0.765), (s * 0.248, -0.238, 0.747)], [0.055, 0.064, 0.058, 0.054, 0.046, 0.038], saco, n=14, sub=1))
    tubo(f"Puno{s}", [(s * 0.252, -0.222, 0.752), (s * 0.235, -0.262, 0.741)], [0.040, 0.037], camisa, n=14)

funde("Saco", [torso] + mangas, voxel=0.006, alisa=6)

# sombrero en el regazo
SOMB = Vector((0, -0.255, 0.688))
loft("Copa", [(0.698, 0, SOMB.y, 0.105, 0.11), (0.75, 0, SOMB.y, 0.095, 0.10), (0.81, 0, SOMB.y, 0.082, 0.086), (0.835, 0, SOMB.y, 0.05, 0.056), (0.825, 0, SOMB.y, 0.015, 0.02)], paja, sub=1)
loft("Toquilla", [(0.704, 0, SOMB.y, 0.109, 0.114), (0.736, 0, SOMB.y, 0.103, 0.108)], cinta, tapas=False, grosor=0.006)
nA = 40
ala = []
for q in (0.0, 0.5, 1.0):
    for k in range(nA):
        t = 2 * math.pi * k / nA
        rx, ry = 0.098 + q * 0.102, 0.103 + q * 0.085
        ala.append((rx * math.cos(t), SOMB.y + ry * math.sin(t), SOMB.z + 0.008 + 0.038 * abs(math.cos(t)) ** 4 * q ** 2))
sombrero_ala = objeto("Ala", ala, [(i * nA + k, i * nA + (k + 1) % nA, (i + 1) * nA + (k + 1) % nA, (i + 1) * nA + k) for i in range(2) for k in range(nA)],
       paja, sub=1, grosor=0.012)

# manos que sujetan el ala: palma por fuera, pulgar encima, dedos por debajo
for s in (-1, 1):
    piezas = [tubo("m0", [(s * 0.243, -0.245, 0.746), (s * 0.238, -0.285, 0.737), (s * 0.232, -0.318, 0.727)], [0.030, 0.034, 0.028], piel, n=12, sub=1),
              tubo("m1", [(s * 0.236, -0.265, 0.750), (s * 0.208, -0.288, 0.754), (s * 0.172, -0.310, 0.736)], [0.020, 0.015, 0.010], piel, sub=1)]
    for k in range(4):
        yy = -0.272 - 0.021 * k
        piezas.append(tubo("m2", [(s * 0.238, yy, 0.732), (s * 0.224, yy - 0.006, 0.710), (s * 0.196, yy - 0.010, 0.707), (s * 0.170, yy - 0.010, 0.697)],
                           [0.016, 0.0125, 0.0105, 0.008], piel, sub=1))
    mano = funde(f"Mano{s}", piezas, voxel=0.004, alisa=3)
    despega(mano, sombrero_ala, 0.0088)

# ---------- cabeza ----------
tubo("Cuello", [(0, 0.055, 1.14), (0, 0.035, 1.215), (0, 0.02, 1.27)], [0.052, 0.047, 0.047], piel, n=12, sub=1)
cabeza = bpy.data.objects.new("Cabeza", None)
scene.collection.objects.link(cabeza)
CY, CZ = 0.012, 1.245
cabeza.location = (0, CY + 0.02, CZ)
partes = []


def cara():
    """Cráneo de planos marcados: (z, ancho, fondo adelante, fondo atrás)."""
    perfil = [(1.236, 0.026, 0.074, 0.010), (1.250, 0.050, 0.092, 0.035), (1.280, 0.072, 0.090, 0.055), (1.315, 0.080, 0.094, 0.078),
              (1.350, 0.092, 0.092, 0.092), (1.378, 0.090, 0.078, 0.098), (1.398, 0.093, 0.104, 0.100), (1.440, 0.090, 0.092, 0.102),
              (1.478, 0.074, 0.066, 0.090), (1.500, 0.040, 0.032, 0.060)]
    n = 16
    verts = []
    for z, a, bf, bb in perfil:
        for k in range(n):
            t = 2 * math.pi * k / n
            c, s_ = math.cos(t), math.sin(t)
            px = a * math.copysign(abs(s_) ** 0.82, s_)
            py = -bf * math.copysign(abs(c) ** 0.7, c) if c > 0 else -bb * c
            verts.append((px, CY + py, z))
    faces = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(perfil) - 1) for k in range(n)]
    faces.append(tuple(reversed(range(n))))
    faces.append(tuple(range((len(perfil) - 1) * n, len(perfil) * n)))
    return objeto("Cara", verts, faces, piel, liso=False)


partes.append(cara())
nariz = [(0, CY - 0.099, 1.392), (-0.014, CY - 0.086, 1.384), (0.014, CY - 0.086, 1.384), (0, CY - 0.134, 1.335),
         (-0.027, CY - 0.090, 1.326), (0.027, CY - 0.090, 1.326), (0, CY - 0.100, 1.314)]
partes.append(objeto("Nariz", nariz, [(0, 1, 3), (0, 3, 2), (1, 4, 3), (2, 3, 5), (3, 4, 6), (3, 6, 5), (0, 2, 5, 6, 4, 1)], piel, liso=False))
ojos = []
for s in (-1, 1):
    ojo = bola(f"Ojo{s}", (0, 0, 0), (0.017, 0.006, 0.0058), plano("Iris", "1A0A0C"))
    ojo.location = (s * 0.037, CY - 0.0815, 1.376)
    ojos.append(ojo)
    partes.append(ojo)
    partes.append(tubo(f"Parpado{s}", [(s * 0.014, CY - 0.087, 1.385), (s * 0.038, CY - 0.093, 1.388), (s * 0.062, CY - 0.080, 1.383)], [0.0028, 0.0048, 0.0028], OSCURO))
    partes.append(tubo(f"Ojera{s}", [(s * 0.020, CY - 0.086, 1.364), (s * 0.050, CY - 0.087, 1.362)], [0.0018, 0.0022], cinta))
    partes.append(tubo(f"Ceja{s}", [(s * 0.010, CY - 0.104, 1.396), (s * 0.042, CY - 0.108, 1.408), (s * 0.082, CY - 0.080, 1.400)], [0.0085, 0.011, 0.004], pelo))
    partes.append(tubo(f"Bigote{s}", [(s * 0.004, CY - 0.112, 1.308), (s * 0.038, CY - 0.110, 1.301), (s * 0.066, CY - 0.092, 1.282), (s * 0.078, CY - 0.078, 1.252)],
                       [0.0125, 0.0135, 0.010, 0.002], pelo, sub=1))
    partes.append(tubo(f"Surco{s}", [(s * 0.034, CY - 0.094, 1.335), (s * 0.064, CY - 0.083, 1.308), (s * 0.072, CY - 0.070, 1.285)], [0.0025, 0.0032, 0.0012], cinta))
    partes.append(bola(f"Oreja{s}", (s * 0.096, CY + 0.012, 1.352), (0.016, 0.022, 0.036), piel))
partes.append(tubo("Boca", [(-0.026, CY - 0.094, 1.285), (0, CY - 0.096, 1.287), (0.026, CY - 0.094, 1.285)], [0.002, 0.0032, 0.002], OSCURO))
for k, (z, w) in enumerate(((1.428, 0.046), (1.447, 0.036))):
    fy = {1.428: -0.0975, 1.447: -0.0915}[z]
    partes.append(tubo(f"Arruga{k}", [(-w, CY + fy + 0.013, z - 0.002), (0, CY + fy - 0.001, z), (w, CY + fy + 0.013, z - 0.002)], [0.001, 0.002, 0.001], cinta))


def casquete():
    perfil = [(1.33, 0.094, 0.098), (1.38, 0.098, 0.106), (1.44, 0.097, 0.110), (1.48, 0.083, 0.098), (1.506, 0.050, 0.070), (1.514, 0.010, 0.030)]
    n = 24
    verts = [(a * math.sin(t), CY - b * math.cos(t), z) for z, a, b in perfil
             for t in [math.radians(78) + math.radians(204) * k / (n - 1) for k in range(n)]]
    faces = [(i * n + k, i * n + k + 1, (i + 1) * n + k + 1, (i + 1) * n + k) for i in range(len(perfil) - 1) for k in range(n - 1)]
    partes.append(objeto("Casquete", verts, faces, pelo, sub=1, grosor=0.012))


casquete()


def mechon(i, raiz, direccion, largo, radio):
    d = Vector(direccion).normalized()
    p0 = Vector(raiz)
    lado = d.orthogonal().normalized()
    lado.rotate(Euler((random.uniform(-3, 3), random.uniform(-3, 3), random.uniform(-3, 3))))
    lado = (lado - d * lado.dot(d)).normalized()
    p1 = p0 + d * largo * 0.36 + lado * largo * 0.20
    p2 = p0 + d * largo * 0.72 - lado * largo * 0.06
    p3 = p0 + d * largo + lado * largo * 0.16 + Vector((0, 0, largo * 0.12))
    partes.append(tubo(f"Mechon{i}", [p0, p1, p2, p3], [radio, radio * 0.85, radio * 0.5, 0.0008], pelo, n=6, sub=1))


def cabello(n, largo, radio):
    hechos = 0
    while hechos < n:
        u, v = random.uniform(-math.pi, math.pi), random.uniform(-0.15, 1.5)
        d = Vector((math.sin(u) * math.cos(v), -math.cos(u) * math.cos(v), math.sin(v)))  # u=0 es la cara
        if d.y < -0.55 and d.z < 0.80:   # frente despejada
            continue
        if d.y < -0.15 and d.z < 0.35:   # nada sobre las mejillas
            continue
        raiz = Vector((0, CY + 0.008, 1.385)) + Vector((d.x * 0.090, d.y * 0.096, d.z * 0.106))
        peinado = d * 0.30 + Vector((math.copysign(0.30, d.x), 0.90, 0.28 if d.z > 0.6 else -0.30))
        mechon(cabello.i, raiz, peinado, random.uniform(*largo), random.uniform(*radio))
        cabello.i += 1
        hechos += 1


cabello.i = 0
antes = len(partes)
cabello(170, (0.065, 0.110), (0.019, 0.029))
masa = partes[antes:] + [o for o in partes if o.name.startswith("Casquete")]
for o in masa:
    partes.remove(o)
bpy.context.view_layer.update()
partes.append(funde("Melena", masa, voxel=0.0055, alisa=5))
cabello(40, (0.075, 0.125), (0.004, 0.007))

bpy.context.view_layer.update()
for o in partes:
    o.parent = cabeza
    o.matrix_parent_inverse = cabeza.matrix_world.inverted()

# mira hacia abajo, al sombrero, y poco a poco levanta la vista
for f in range(1, N + 1):
    k = suave(22, 58, f)
    cabeza.rotation_euler = (math.radians(17 * (1 - k) - 1.5 * k), 0, math.radians(-13 * (1 - k)))
    cabeza.keyframe_insert("rotation_euler", frame=f)
    abre = 0.12 + 0.88 * suave(40, 55, f)
    abre *= 1 - 0.9 * max(0.0, 1 - abs(f - 76) / 2.0)  # un parpadeo
    for ojo in ojos:
        ojo.scale = (1, 1, abre)
        ojo.keyframe_insert("scale", frame=f)

grupo = bpy.data.objects.new("Grupo", None)
scene.collection.objects.link(grupo)
bpy.context.view_layer.update()
FIJOS = ("Tabla", "Fondo", "Travesano", "Poste", "Duela", "BajoPiso", "Tripie", "Brazo_luz", "Plato", "Foco")
for o in list(scene.collection.objects):
    if o is not grupo and o.parent is None and not o.name.startswith(FIJOS):
        o.parent = grupo
grupo.rotation_euler = (0, 0, math.radians(-17))

# ---------- luces y cámara ----------
mundo = bpy.data.worlds.new("Mundo")
scene.world = mundo
mundo.use_nodes = True
bg = mundo.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.010, 0.006, 0.008, 1)


def luz(nombre, tipo, pos, mira, energia, **kw):
    l = bpy.data.lights.new(nombre, tipo)
    l.energy = energia
    for k, v in kw.items():
        setattr(l, k, v)
    o = bpy.data.objects.new(nombre, l)
    scene.collection.objects.link(o)
    o.location = pos
    o.rotation_euler = (Vector(mira) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    return o


foco = luz("Foco_luz", "POINT", LAMPARA, (0, 0, 1), 22, shadow_soft_size=0.06)
halo = luz("Halo_pared", "AREA", (-0.45, 0.30, 1.88), (-0.25, 1.0, 1.50), 8, size=0.5)
llave = luz("Llave", "SPOT", (-1.05, -1.35, 1.95), (0, -0.05, 1.0), 85, spot_size=math.radians(46), spot_blend=0.85, shadow_soft_size=0.12)
relleno = luz("Relleno", "AREA", (1.3, -1.0, 1.0), (0, 0, 0.9), 3.2, size=1.0)
halo.data.use_shadow = relleno.data.use_shadow = False  # renderiza más rápido
for f in range(1, N + 1):
    t = f / FPS
    parpadeo = 1 + 0.025 * math.sin(t * 11.0) + 0.018 * math.sin(t * 27.0 + 1.7)
    for o, e in ((foco, 22), (halo, 8), (llave, 85)):
        o.data.energy = e * parpadeo
        o.data.keyframe_insert("energy", frame=f)

cam = bpy.data.cameras.new("Camara")
cam.lens = 55
co = bpy.data.objects.new("Camara", cam)
scene.collection.objects.link(co)
scene.camera = co
for f in range(1, N + 1):
    k = suave(1, N + 6, f)
    objetivo = Vector((-0.10, 0, 1.08)).lerp(Vector((-0.045, 0, 1.08)), k)
    co.location = Vector((0.16, -4.35, 1.58)).lerp(Vector((0.02, -3.40, 1.48)), k)
    co.rotation_euler = (objetivo - co.location).to_track_quat("-Z", "Y").to_euler()
    co.keyframe_insert("location", frame=f)
    co.keyframe_insert("rotation_euler", frame=f)

rd = scene.render
rd.engine = "BLENDER_EEVEE_NEXT"
rd.resolution_x, rd.resolution_y, rd.fps = 1080, 1920, FPS
rd.image_settings.file_format = "PNG"
scene.eevee.taa_render_samples = 16
scene.view_settings.view_transform = "Standard"
scene.view_settings.look = "None"
scene.frame_start, scene.frame_end = 1, N
scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True)
print("GUARDADO", OUT)
