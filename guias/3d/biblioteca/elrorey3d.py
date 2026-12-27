"""Biblioteca 3D de ElRorey (estilo juguete). Se importa desde una escena de Blender (bpy).

    import sys; sys.path.insert(0, 'guias/3d/biblioteca'); from elrorey3d import *
    nueva_escena(); set_plaza_noche(); muneco('a', (0,0,0), ropa='#C93A3A', cara='risa', brazos=('arriba','cadera'))
    camara((0,-9,2.2), (0,1,1.6)); render('/tmp/x.png', 540)

Todo es geometría propia (nada con derechos). Unidades: 1 = ~50 cm; un muñeco adulto mide ~2.4.
"""
import bpy, math, random
from mathutils import Vector

# ---------------- básicos ----------------
def nueva_escena():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global _MATS; _MATS = {}
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 32; sc.cycles.use_denoising = True
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
    return sc

def hexc(h):
    h = h.lstrip('#'); return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))

_MATS = {}
def mat(col, rough=0.6, emit=0.0, sss=0.0, metal=0.0):
    key = (col, rough, emit, sss, metal)
    if key in _MATS: return _MATS[key]
    m = bpy.data.materials.new(f'm{len(_MATS)}'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    c = hexc(col); b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    if sss: b.inputs['Subsurface Weight'].default_value = sss
    if emit: b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = emit
    _MATS[key] = m; return m

def _fin(o, m, bevel=0.0, seg=3):
    if m: o.data.materials.append(m)
    if bevel: md = o.modifiers.new('b', 'BEVEL'); md.width = bevel; md.segments = seg
    for p in o.data.polygons: p.use_smooth = True
    return o

def caja(loc, size, col, bevel=0.05, rough=0.7, emit=0.0, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot); o = bpy.context.object
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2); bpy.ops.object.transform_apply(scale=True)
    return _fin(o, mat(col, rough, emit), bevel)

def esfera(loc, r, col, esc=(1, 1, 1), rough=0.5, emit=0.0, sss=0.0, m=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=40, ring_count=20); o = bpy.context.object
    o.scale = esc; return _fin(o, m or mat(col, rough, emit, sss))

def cilindro(loc, r, h, col, rot=(0, 0, 0), bevel=0.02, rough=0.6, emit=0.0, verts=40, r2=None):
    if r2 is None: bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=verts)
    else: bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r2, depth=h, location=loc, rotation=rot, vertices=verts)
    return _fin(bpy.context.object, mat(col, rough, emit), bevel)

def capsula(a, b, r, col, rough=0.65, m=None):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=max(d.length, 1e-3), location=(a + b) / 2, vertices=28); o = bpy.context.object
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y')
    mm = m or mat(col, rough); _fin(o, mm); esfera(a, r, col, m=mm); esfera(b, r, col, m=mm); return o

def arco(loc, r, grosor, col, desde=200, hasta=340, plano='xz'):
    """Línea curva (ceja, ojo feliz, sonrisa) hecha de esferitas."""
    n = 14; m = mat(col, 0.4)
    for i in range(n + 1):
        a = math.radians(desde + (hasta - desde) * i / n)
        p = (loc[0] + math.cos(a) * r, loc[1], loc[2] + math.sin(a) * r)
        esfera(p, grosor, col, m=m)

# ---------------- muñeco ----------------
PIELES = ['#F1C9A5', '#E9B48A', '#D9A57A', '#C68A5C', '#B97B50', '#8E5B3A']
def muneco(nombre, pos=(0, 0, 0), alto=1.0, piel='#E9B48A', ropa='#3D7A74', pantalon='#2E3550', pelo='#2A1C14',
           peinado='corto', gorro=None, gorro_color='#3A3A3A', prenda='camisa', chaleco=None, bigote=False, barba=False,
           lentes=False, cara='feliz', brazos=('abajo', 'abajo'), giro=0.0, salto=0.0, inclina=0.0, mira=(0, 0)):
    """cara: feliz | risa | sorpresa | triste | enojo | pensando | normal
    brazos (izq, der): abajo | arriba | saludo | cadera | señala | frente | cruzados
    prenda: camisa | vestido | saco | overol ; gorro: gorra | sombrero | vaquero | panuelo | copa | None
    peinado: corto | largo | chongo | rizado | calvo"""
    x0, y0, z0 = pos; s = alto; col = bpy.data.collections.new(nombre); bpy.context.scene.collection.children.link(col)
    objs_antes = set(bpy.data.objects)
    z = z0 + salto
    sk = mat(piel, 0.5, sss=0.15)
    # piernas y zapatos
    for sx in (-1, 1):
        capsula((x0 + sx * 0.14 * s, y0, z + 0.14 * s), (x0 + sx * 0.14 * s, y0, z + 0.55 * s), 0.11 * s, pantalon)
        esfera((x0 + sx * 0.14 * s, y0 - 0.06 * s, z + 0.08 * s), 0.13 * s, '#1A1412', (1, 1.45, 0.6), rough=0.35)
    # torso
    if prenda == 'vestido':
        cilindro((x0, y0, z + 0.95 * s), 0.52 * s, 1.0 * s, ropa, r2=0.27 * s, bevel=0.05)
    else:
        capsula((x0, y0, z + 0.82 * s), (x0, y0, z + 1.28 * s), 0.35 * s, ropa)
        if prenda == 'saco':
            caja((x0, y0 - 0.33 * s, z + 1.12 * s), (0.16 * s, 0.05 * s, 0.4 * s), '#F2ECE0', 0.02)
            caja((x0, y0 - 0.36 * s, z + 1.1 * s), (0.07 * s, 0.04 * s, 0.3 * s), chaleco or '#B03040', 0.01)
            for k in range(2): esfera((x0, y0 - 0.36 * s, z + 0.85 * s - k * 0.12 * s), 0.025 * s, '#E8B23C', rough=0.3)
        if prenda == 'overol':
            caja((x0, y0 - 0.33 * s, z + 0.95 * s), (0.5 * s, 0.06 * s, 0.5 * s), chaleco or '#4D6FA8', 0.03)
        if chaleco and prenda == 'camisa':
            for sx in (-1, 1): capsula((x0 + sx * 0.2 * s, y0 - 0.22 * s, z + 0.82 * s), (x0 + sx * 0.2 * s, y0 - 0.22 * s, z + 1.3 * s), 0.16 * s, chaleco)
    # brazos
    hombro_z = z + 1.38 * s
    POSES = {'abajo': (0.52, 0.0, 0.92), 'arriba': (0.62, -0.1, 2.05), 'saludo': (0.7, -0.15, 1.95), 'cadera': (0.5, -0.05, 1.0),
             'señala': (0.95, -0.55, 1.55), 'frente': (0.35, -0.6, 1.25), 'cruzados': (-0.15, -0.42, 1.12)}
    manos = []
    for lado, pose in zip((-1, 1), brazos):
        hx, hy, hz = POSES.get(pose, POSES['abajo'])
        sh = Vector((x0 + lado * 0.34 * s, y0, hombro_z))
        mano = Vector((x0 + lado * hx * s, y0 + hy * s, z + hz * s))
        if pose == 'cadera':
            codo = Vector((x0 + lado * 0.68 * s, y0 + 0.05 * s, z + 1.15 * s))
            capsula(sh, codo, 0.085 * s, ropa); capsula(codo, mano, 0.08 * s, ropa)
        else:
            capsula(sh, mano, 0.085 * s, ropa)
        esfera(mano, 0.1 * s, piel, m=sk); manos.append(tuple(mano))
    # cabeza
    hz = z + 1.98 * s; hx = x0; hy = y0
    esfera((hx, hy, hz), 0.44 * s, piel, (1, 0.95, 0.97), m=sk)
    for sx in (-1, 1): esfera((hx + sx * 0.43 * s, hy, hz), 0.08 * s, piel, (0.6, 1, 1.2), m=sk)
    pm = mat(pelo, 0.6)
    if peinado != 'calvo':
        esfera((hx, hy + 0.05 * s, hz + 0.12 * s), 0.45 * s, pelo, (1.0, 0.95, 0.8), m=pm)
    if peinado == 'largo':
        capsula((hx - 0.3 * s, hy + 0.15 * s, hz), (hx - 0.32 * s, hy + 0.2 * s, hz - 0.55 * s), 0.16 * s, pelo, m=pm)
        capsula((hx + 0.3 * s, hy + 0.15 * s, hz), (hx + 0.32 * s, hy + 0.2 * s, hz - 0.55 * s), 0.16 * s, pelo, m=pm)
    if peinado == 'chongo': esfera((hx, hy + 0.3 * s, hz + 0.42 * s), 0.2 * s, pelo, m=pm)
    if peinado == 'rizado':
        for k in range(10):
            a = k / 10 * math.tau; esfera((hx + math.cos(a) * 0.38 * s, hy + 0.1 * s, hz + 0.18 * s + math.sin(a) * 0.22 * s), 0.13 * s, pelo, m=pm)
    gm = mat(gorro_color, 0.7)
    if gorro == 'gorra':
        esfera((hx, hy, hz + 0.3 * s), 0.45 * s, gorro_color, (1.05, 1.05, 0.5), m=gm)
        cilindro((hx, hy - 0.33 * s, hz + 0.26 * s), 0.3 * s, 0.04 * s, gorro_color, rot=(0.25, 0, 0))
    elif gorro in ('sombrero', 'vaquero'):
        cilindro((hx, hy, hz + 0.32 * s), 0.78 * s if gorro == 'sombrero' else 0.62 * s, 0.05 * s, gorro_color, bevel=0.02)
        cilindro((hx, hy, hz + 0.5 * s), 0.36 * s, 0.36 * s, gorro_color, r2=0.3 * s, bevel=0.04)
        cilindro((hx, hy, hz + 0.38 * s), 0.37 * s, 0.07 * s, '#7A2E1E')
    elif gorro == 'copa':
        cilindro((hx, hy, hz + 0.34 * s), 0.6 * s, 0.04 * s, gorro_color); cilindro((hx, hy, hz + 0.68 * s), 0.34 * s, 0.68 * s, gorro_color)
    elif gorro == 'panuelo':
        esfera((hx, hy + 0.02 * s, hz + 0.18 * s), 0.465 * s, gorro_color, (1.02, 1.02, 0.75), m=gm)
    # cara (al frente es -Y)
    fy = hy - 0.41 * s; ex = 0.16 * s; ez = hz + 0.05 * s
    mx, mz = mira[0] * 0.025 * s, mira[1] * 0.02 * s
    if cara in ('risa', 'feliz'):
        for sx in (-1, 1): arco((hx + sx * ex, fy, ez - 0.02 * s), 0.065 * s, 0.02 * s, '#1A1412', 20, 160)
    elif cara == 'pensando':
        esfera((hx - ex, fy, ez), 0.05 * s, '#1A1412', (1, 0.5, 1.1)); arco((hx + ex, fy, ez - 0.02 * s), 0.065 * s, 0.02 * s, '#1A1412', 20, 160)
    else:
        big = 1.35 if cara == 'sorpresa' else 1.0
        for sx in (-1, 1):
            esfera((hx + sx * ex, fy + 0.03 * s, ez), 0.09 * s * big, '#FFFFFF', (1, 0.5, 1.15), rough=0.2)
            esfera((hx + sx * ex + mx, fy - 0.01 * s, ez + mz), 0.052 * s * big, '#1A1412', (1, 0.5, 1.1), rough=0.25)
            esfera((hx + sx * ex + mx + 0.02 * s, fy - 0.035 * s, ez + mz + 0.03 * s), 0.016 * s, '#FFFFFF', rough=0.1)
    # cejas
    cej = {'triste': (0.35, -1), 'enojo': (-0.4, 1), 'sorpresa': (0, 0), 'pensando': (0.2, 1)}.get(cara, (0, 0))
    for sx in (-1, 1):
        inc = cej[0] * sx
        a = Vector((hx + sx * (ex - 0.07 * s), fy + 0.02 * s, ez + (0.17 + (0.05 if cara == 'sorpresa' else 0)) * s + inc * 0.06 * s))
        b = Vector((hx + sx * (ex + 0.07 * s), fy + 0.02 * s, ez + (0.17 + (0.05 if cara == 'sorpresa' else 0)) * s - inc * 0.06 * s))
        capsula(a, b, 0.02 * s, pelo, m=pm)
    for sx in (-1, 1): esfera((hx + sx * 0.27 * s, fy + 0.06 * s, hz - 0.1 * s), 0.075 * s, '#F28B8B', (1.2, 0.5, 0.8))
    esfera((hx, fy - 0.03 * s, hz - 0.03 * s), 0.06 * s, piel, m=sk)
    bz = hz - 0.18 * s
    if cara == 'risa':
        esfera((hx, fy + 0.02 * s, bz), 0.13 * s, '#6A1E2A', (1.15, 0.45, 0.8)); esfera((hx, fy - 0.01 * s, bz - 0.05 * s), 0.06 * s, '#F28B8B', (1.2, 0.4, 0.6))
        caja((hx, fy - 0.025 * s, bz + 0.05 * s), (0.18 * s, 0.02 * s, 0.035 * s), '#FFFFFF', 0.01)
    elif cara == 'sorpresa': esfera((hx, fy + 0.02 * s, bz), 0.07 * s, '#6A1E2A', (1, 0.45, 1.2))
    elif cara in ('triste', 'enojo'): arco((hx, fy, bz - 0.09 * s), 0.09 * s, 0.022 * s, '#6A1E2A', 30, 150)
    elif cara == 'pensando': capsula((hx - 0.05 * s, fy, bz), (hx + 0.08 * s, fy, bz + 0.02 * s), 0.02 * s, '#6A1E2A')
    else: arco((hx, fy, bz + 0.06 * s), 0.1 * s, 0.022 * s, '#6A1E2A', 210, 330)
    if bigote:
        for sx in (-1, 1): esfera((hx + sx * 0.08 * s, fy - 0.01 * s, hz - 0.09 * s), 0.075 * s, pelo, (1.5, 0.5, 0.5), m=pm)
    if barba: esfera((hx, hy - 0.15 * s, hz - 0.28 * s), 0.3 * s, pelo, (1.1, 0.8, 0.7), m=pm)
    if lentes:
        for sx in (-1, 1):
            bpy.ops.mesh.primitive_torus_add(major_radius=0.1 * s, minor_radius=0.015 * s, location=(hx + sx * ex, fy - 0.04 * s, ez), rotation=(math.pi / 2, 0, 0)); _fin(bpy.context.object, mat('#1A1412', 0.3))
    # agrupar y girar/inclinar todo el muñeco
    nuevos = [o for o in bpy.data.objects if o not in objs_antes]
    piv = bpy.data.objects.new(nombre + '_raiz', None); bpy.context.scene.collection.objects.link(piv); piv.location = (x0, y0, z0)
    bpy.context.view_layer.update()
    for o in nuevos:
        for c in o.users_collection: c.objects.unlink(o)
        col.objects.link(o); o.parent = piv; o.matrix_parent_inverse = piv.matrix_world.inverted()
    piv.rotation_euler = (0, inclina, giro)
    return {'raiz': piv, 'manos': manos, 'cabeza': (hx, hy, hz)}

# ---------------- utilería ----------------
def uva(loc, r=0.09, col='#8DC63F'): return esfera(loc, r, col, rough=0.25, sss=0.3)
def racimo(loc, r=0.09, col='#8DC63F', n=12):
    filas = [4, 3, 3, 2]; k = 0; x, y, z = loc
    for fi, c in enumerate(filas):
        for j in range(c):
            if k < n: uva((x + (j - (c - 1) / 2) * r * 1.8, y + (fi % 2) * r * 0.4, z - fi * r * 1.5), r, col); k += 1
    cilindro((x, y, z + r * 1.6), r * 0.15, r * 1.6, '#7A4A22')
def reloj(loc, r=0.7, hora=0.0, minuto=0.0, marco='#8A4434'):
    x, y, z = loc
    cilindro((x, y + 0.07, z), r * 1.12, 0.12, marco, rot=(math.pi / 2, 0, 0)); cilindro((x, y, z), r, 0.06, '#FFF6E0', rot=(math.pi / 2, 0, 0), rough=0.4)
    for h in range(12):
        a = h / 12 * math.tau; caja((x + math.sin(a) * r * 0.82, y - 0.05, z + math.cos(a) * r * 0.82), (0.05, 0.03, 0.14 if h % 3 else 0.2), '#1A1412', 0.01)
    for ang, L, g in ((minuto / 60 * math.tau, r * 0.75, 0.06), ((hora % 12) / 12 * math.tau, r * 0.5, 0.09)):
        caja((x + math.sin(ang) * L / 2, y - 0.08, z + math.cos(ang) * L / 2), (g, 0.03, L), '#1A1412', 0.01, rot=(0, ang, 0))
    esfera((x, y - 0.09, z), 0.06, '#1A1412')
def mesa(loc, ancho=2.4, fondo=1.2, alto=1.0, mantel='#F4F0E6', raya='#D84A4A'):
    x, y, z = loc; caja((x, y, z + alto), (ancho, fondo, 0.1), '#B97A45', 0.03)
    caja((x, y - fondo / 2 + 0.02, z + alto - 0.22), (ancho + 0.05, 0.04, 0.4), mantel, 0.02)
    for k in range(int(ancho / 0.3)): caja((x - ancho / 2 + 0.15 + k * 0.3, y - fondo / 2 - 0.005, z + alto - 0.22), (0.1, 0.04, 0.4), raya, 0.0)
    for sx in (-1, 1):
        for sy in (-1, 1): cilindro((x + sx * (ancho / 2 - 0.15), y + sy * (fondo / 2 - 0.15), z + alto / 2), 0.07, alto, '#8A5530')
def copa(loc, s=1.0):
    x, y, z = loc; vidrio = mat('#FFE6A0', 0.1)
    cilindro((x, y, z + 0.02 * s), 0.12 * s, 0.03 * s, '#E8E8F0', rough=0.1); cilindro((x, y, z + 0.18 * s), 0.02 * s, 0.3 * s, '#E8E8F0', rough=0.1)
    cilindro((x, y, z + 0.45 * s), 0.05 * s, 0.25 * s, '#FFE6A0', r2=0.11 * s, rough=0.1)
def tele_vieja(loc, s=1.0):
    x, y, z = loc
    caja((x, y, z + 0.9 * s), (1.6 * s, 1.0 * s, 1.2 * s), '#9A6A44', 0.1 * s)
    caja((x - 0.2 * s, y - 0.5 * s, z + 0.9 * s), (1.0 * s, 0.05 * s, 0.85 * s), '#2E4650', 0.08 * s, emit=0.6)
    for k in range(2): cilindro((x + 0.55 * s, y - 0.52 * s, z + 1.15 * s - k * 0.35 * s), 0.08 * s, 0.06 * s, '#E7D3A7', rot=(math.pi / 2, 0, 0))
    for sx in (-1, 1): capsula((x + sx * 0.1 * s, y, z + 1.5 * s), (x + sx * 0.5 * s, y, z + 2.1 * s), 0.015 * s, '#C0C0C8')
    for sx in (-1, 1): cilindro((x + sx * 0.6 * s, y, z + 0.15 * s), 0.06 * s, 0.3 * s, '#6A4428')
def caja_madera(loc, size=(0.9, 0.6, 0.6)): return caja((loc[0], loc[1], loc[2] + size[2] / 2), size, '#B9824A', 0.04, 0.8)
def jitomate(loc, r=0.2):
    esfera(loc, r, '#E2342B', (1, 1, 0.85), rough=0.25, sss=0.2)
    for k in range(5):
        a = k / 5 * math.tau; capsula((loc[0], loc[1], loc[2] + r * 0.8), (loc[0] + math.cos(a) * r * 0.5, loc[1] + math.sin(a) * r * 0.5, loc[2] + r * 0.85), r * 0.06, '#3E8A3A')
def cacao(loc, s=1.0):
    o = esfera(loc, 0.3 * s, '#A4542C', (0.75, 0.75, 1.3), rough=0.6)
    for k in range(8):
        a = k / 8 * math.tau; capsula((loc[0] + math.cos(a) * 0.22 * s, loc[1] + math.sin(a) * 0.22 * s, loc[2] - 0.32 * s), (loc[0] + math.cos(a) * 0.22 * s, loc[1] + math.sin(a) * 0.22 * s, loc[2] + 0.32 * s), 0.03 * s, '#8A4220')
    return o
def arbol(loc, s=1.0, copa_col='#4E9A3A'):
    x, y, z = loc; cilindro((x, y, z + 0.6 * s), 0.12 * s, 1.2 * s, '#7A4A22')
    for k, (dx, dz, r) in enumerate([(0, 1.6, 0.6), (-0.35, 1.35, 0.42), (0.38, 1.4, 0.45)]): esfera((x + dx * s, y, z + dz * s), r * s, copa_col, rough=0.8)
def nopal(loc, s=1.0):
    x, y, z = loc
    for dx, dz, r, rot in ((0, 0.5, 0.42, 0), (-0.35, 1.05, 0.3, 0.4), (0.33, 1.1, 0.32, -0.35)):
        o = esfera((x + dx * s, y, z + dz * s), r * s, '#5FA04A', (1, 0.3, 1.25), rough=0.7); o.rotation_euler = (0, rot, 0)
def casa(loc, s=1.0, pared='#F2D29B', techo='#C0553A'):
    x, y, z = loc; caja((x, y, z + 0.8 * s), (2 * s, 1.6 * s, 1.6 * s), pared, 0.06)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.6 * s, depth=0.9 * s, location=(x, y, z + 2.05 * s), rotation=(0, 0, math.pi / 4)); _fin(bpy.context.object, mat(techo, 0.6), 0.03)
    caja((x, y - 0.8 * s, z + 0.45 * s), (0.45 * s, 0.06 * s, 0.9 * s), '#7A4A22', 0.02)
    for sx in (-1, 1): caja((x + sx * 0.6 * s, y - 0.8 * s, z + 1.0 * s), (0.4 * s, 0.05 * s, 0.4 * s), '#FFD98A', 0.02, emit=1.5)
def confeti(n=60, area=(4, 2.5, 6.5), t=0.0, seed=3):
    R = random.Random(seed); cols = ['#FFD45A', '#FF7AA2', '#7FE3FF', '#B6FF8A', '#FFFFFF']
    for k in range(n):
        x, y = R.uniform(-area[0], area[0]), R.uniform(-area[1], area[1]); z = (R.uniform(0, area[2]) - t * R.uniform(0.6, 1.2)) % area[2] + 0.3
        o = caja((x, y, z), (0.12, 0.02, 0.07), cols[k % 5], 0.0, 0.5); o.rotation_euler = (R.uniform(0, 6) + t * 3, R.uniform(0, 6), R.uniform(0, 6) + t * 2)
def foquitos(desde, hasta, n=10, caida=0.5):
    cols = ['#FFD45A', '#FF7AA2', '#7FE3FF', '#B6FF8A']
    a, b = Vector(desde), Vector(hasta)
    for k in range(n):
        u = k / (n - 1); p = a.lerp(b, u); p.z -= math.sin(u * math.pi) * caida; esfera(tuple(p), 0.07, cols[k % 4], emit=10)

# ---------------- escenarios ----------------
def _cielo(abajo, arriba, fuerza=0.4):
    sc = bpy.context.scene; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); rp = nt.nodes.new('ShaderNodeValToRGB')
    nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], rp.inputs[0]); nt.links.new(rp.outputs[0], bg.inputs[0])
    rp.color_ramp.elements[0].color = (*hexc(abajo), 1); rp.color_ramp.elements[0].position = 0.45
    rp.color_ramp.elements[1].color = (*hexc(arriba), 1); rp.color_ramp.elements[1].position = 0.75; bg.inputs['Strength'].default_value = fuerza
def luz(loc, energia, col='#FFE0C0', size=4, mira=(0, 0.5, 1.2), tipo='AREA'):
    d = bpy.data.lights.new('l', tipo); d.energy = energia; d.color = hexc(col)
    if tipo == 'AREA': d.size = size
    o = bpy.data.objects.new('l', d); bpy.context.scene.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(mira) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def luces_estudio(calida=True, noche=False):
    luz((-5, -6, 7), 1300 if noche else 2000, '#FFC890' if calida else '#FFFFFF', 4)
    luz((6, 3, 4), 1400, '#8C99FF' if noche else '#C8D4FF', 4, (0, 0.5, 1.5))
    luz((0, -8, 2), 250 if noche else 500, '#A0A8FF' if noche else '#FFF4E8', 6, (0, 0.5, 1.5))
def piso(col='#8C7A68', adoquin=None, tam=30):
    caja((0, 0, -0.05), (tam, tam, 0.1), col, 0, 0.85)
    if adoquin:
        for i in range(-7, 8):
            for j in range(-2, 9):
                if (i + j) % 2: caja((i * 0.62, j * 0.62 - 1.0, 0.005), (0.56, 0.56, 0.04), adoquin, 0.08, 0.85)
def estrellas(n=70, seed=3):
    R = random.Random(seed); m = mat('#FFF8E0', 0.5, emit=12)
    for k in range(n): esfera((R.uniform(-14, 14), 16, R.uniform(5.5, 18)), R.uniform(0.03, 0.08), '', m=m)
def set_plaza_noche():
    _cielo('#6B3D8A', '#0B1034', 0.35); luces_estudio(noche=True); piso('#8C7A68', '#9E8C78'); estrellas()
    esfera((4.5, 12, 9.5), 0.9, '#FFF4D6', emit=6)
def set_estudio(fondo='#E8E4DA'):
    _cielo(fondo, fondo, 0.8); luces_estudio(); caja((0, 6, 0), (30, 0.2, 30), fondo, 0, 0.9); piso(fondo)
def set_dia(cielo='#9FD3F0', pasto='#8CC063'):
    _cielo('#FFF1D6', cielo, 0.9); luces_estudio(); piso(pasto)
    esfera((-4, 14, 10), 1.1, '#FFE27A', emit=8)
def set_cuarto(pared='#F2D7B6', piso_col='#B98A63'):
    _cielo('#3A2A2A', '#2A1E1E', 0.3); caja((0, 3.5, 3), (16, 0.2, 7), pared, 0, 0.9); piso(piso_col)
    luz((-4, -5, 6), 1500, '#FFD2A0', 4); luz((5, 2, 4), 700, '#B0C0FF', 3, (0, 0.5, 1.5)); luz((0, -7, 2), 300, '#FFF0E0', 6)

# ---------------- cámara y render ----------------
def camara(loc, mira, lente=30, dof=None):
    sc = bpy.context.scene; c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(c); sc.camera = c
    c.data.lens = lente; c.location = loc; c.rotation_euler = (Vector(mira) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if dof: c.data.dof.use_dof = True; c.data.dof.focus_distance = dof; c.data.dof.aperture_fstop = 4.0
    return c
def render(ruta, ancho=540, transparente=False, muestras=32, alto=None):
    sc = bpy.context.scene; sc.render.resolution_x = ancho; sc.render.resolution_y = alto or int(ancho * 16 / 9)
    sc.render.film_transparent = transparente; sc.cycles.samples = muestras
    if transparente: sc.render.image_settings.color_mode = 'RGBA'
    sc.render.filepath = ruta; bpy.ops.render.render(write_still=True)

def edificio_reloj(loc=(0, 4.2, 0), hora=11.98, pared='#D9805F', pared2='#C46C52', cornisa='#8A4434', techo='#5C5A8C', ventanas_luz=6.0):
    """Edificio genérico con torre y reloj (inspirado en una plaza antigua, sin copiar ninguno real)."""
    x, y, z = loc
    caja((x, y, z + 1.6), (7.2, 2.4, 3.2), pared, 0.06); caja((x, y - 0.2, z + 3.25), (7.6, 2.8, 0.25), cornisa)
    caja((x, y - 0.3, z + 0.15), (7.4, 2.6, 0.3), cornisa)
    luzv = mat('#FFD98A', 0.5, emit=ventanas_luz)
    for i in range(5):
        xx = x - 2.8 + i * 1.4
        for zz, h in ((1.0, 1.1), (2.35, 0.8)):
            caja((xx, y - 1.22, z + zz), (0.8, 0.1, h + 0.2), cornisa, 0.04)
            o = caja((xx, y - 1.27, z + zz), (0.6, 0.06, h), '#1A1412', 0.02)
            if (i + int(zz)) % 2 == 0 or i == 2: o.data.materials[0] = luzv
        caja((xx, y - 1.35, z + 1.85), (0.9, 0.35, 0.08), '#1A1412', 0.02)
    caja((x, y, z + 4.45), (2.0, 1.8, 2.4), pared2); caja((x, y, z + 5.7), (2.3, 2.1, 0.2), cornisa)
    bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.6, depth=1.2, location=(x, y, z + 6.4), rotation=(0, 0, math.pi / 4)); _fin(bpy.context.object, mat(techo, 0.5), 0.03)
    cilindro((x, y, z + 7.3), 0.04, 0.8, '#1A1412'); esfera((x, y, z + 7.75), 0.22, '#E8B23C', rough=0.3)
    reloj((x, y - 1.02, z + 4.55), 0.68, int(hora), (hora % 1) * 60, cornisa)

# ---------------- elenco fijo de ElRorey (personajes inventados) ----------------
def _pegar(raiz, objs):
    bpy.context.view_layer.update()
    for o in objs: o.parent = raiz; o.matrix_parent_inverse = raiz.matrix_world.inverted()
def _nuevos(antes): return [o for o in bpy.data.objects if o not in antes]
ELENCO = {
    'abuelo': dict(piel='#C68A5C', ropa='#B5413A', chaleco='#7A2A24', pantalon='#5B4636', pelo='#EDEDED', bigote=True, gorro='sombrero', gorro_color='#E3C98A', alto=0.95),
    'senora': dict(piel='#C98E62', ropa='#3D7A74', prenda='vestido', pelo='#2A1A12', peinado='chongo', alto=0.92),
    'nino': dict(piel='#D9A57A', ropa='#D8433A', pantalon='#2E4A7A', pelo='#2A1C14', gorro='gorra', gorro_color='#2E6AB8', alto=0.7),
    'nina': dict(piel='#E3B48C', ropa='#F2ECE0', prenda='overol', chaleco='#4D6FA8', pantalon='#4D6FA8', pelo='#3A2214', peinado='largo', lentes=True, alto=0.72),
    'campesino': dict(piel='#B97B50', ropa='#EFE6D2', pantalon='#EFE6D2', pelo='#1E1410', bigote=True, gorro='sombrero', gorro_color='#D9BD7A', alto=1.0),
    'cientifica': dict(piel='#F1C9A5', ropa='#F7F7F4', prenda='vestido', pelo='#5A3A28', peinado='chongo', lentes=True, alto=0.95),
    'caballero': dict(piel='#F1C9A5', ropa='#26324F', prenda='saco', chaleco='#B03040', pantalon='#1E2638', pelo='#3B2A20', bigote=True, gorro='copa', gorro_color='#1A1A1A', alto=1.0),
}
def personaje(clave, pos=(0, 0, 0), cara='feliz', brazos=('abajo', 'abajo'), giro=0.0, salto=0.0, inclina=0.0, mira=(0, 0), nombre=None):
    """Un miembro del elenco fijo con sus accesorios (rebozo, delantal, mochila, paliacate, bata, tabla, trenzas)."""
    p = dict(ELENCO[clave]); s = p.pop('alto', 1.0); x0, y0, z0 = pos; z = z0 + salto
    antes = set(bpy.data.objects)
    r = muneco(nombre or clave, pos, alto=s, cara=cara, brazos=brazos, salto=salto, mira=mira, **p)
    raiz = r['raiz']; antes2 = set(bpy.data.objects)
    if clave == 'senora':
        capsula((x0 - 0.42 * s, y0 - 0.05 * s, z + 1.42 * s), (x0 + 0.42 * s, y0 - 0.05 * s, z + 1.42 * s), 0.16 * s, '#7B4B94')
        capsula((x0 + 0.38 * s, y0 - 0.1 * s, z + 1.4 * s), (x0 + 0.45 * s, y0 - 0.2 * s, z + 0.7 * s), 0.1 * s, '#7B4B94')
        caja((x0, y0 - 0.44 * s, z + 0.85 * s), (0.5 * s, 0.04 * s, 0.6 * s), '#FFFFFF', 0.04)
    if clave == 'nino':
        caja((x0, y0 + 0.42 * s, z + 1.1 * s), (0.55 * s, 0.3 * s, 0.65 * s), '#F2B84B', 0.08)
    if clave == 'nina':
        for sx in (-1, 1): capsula((x0 + sx * 0.36 * s, y0 + 0.05 * s, z + 1.85 * s), (x0 + sx * 0.42 * s, y0 - 0.05 * s, z + 1.2 * s), 0.07 * s, ELENCO['nina']['pelo'])
    if clave in ('campesino', 'abuelo'):
        bpy.ops.mesh.primitive_torus_add(major_radius=0.2 * s, minor_radius=0.05 * s, location=(x0, y0, z + 1.55 * s)); _fin(bpy.context.object, mat('#C8302C', 0.7))
    if clave == 'cientifica':
        caja((x0 + 0.5 * s, y0 - 0.25 * s, z + 1.0 * s), (0.3 * s, 0.04 * s, 0.4 * s), '#B9824A', 0.02)
        caja((x0, y0 - 0.38 * s, z + 1.2 * s), (0.12 * s, 0.03 * s, 0.2 * s), '#6FA8DC', 0.01)
    _pegar(raiz, _nuevos(antes2)); raiz.rotation_euler = (0, inclina, giro); return r

# ---------------- utilería de la saga "Lo que el mundo le debe a México" ----------------
def jicara_chocolate(loc, s=1.0):
    x, y, z = loc
    esfera((x, y, z + 0.25 * s), 0.45 * s, '#7A4A22', (1, 1, 0.55), rough=0.5)
    cilindro((x, y, z + 0.47 * s), 0.38 * s, 0.04 * s, '#5A2E14', bevel=0.01)
    for k in range(9):
        a = k / 9 * math.tau; esfera((x + math.cos(a) * 0.2 * s, y + math.sin(a) * 0.2 * s, z + 0.5 * s), 0.08 * s, '#C79A6B', (1, 1, 0.5))
def molinillo(loc, s=1.0, inclina=0.5):
    x, y, z = loc
    capsula((x, y, z), (x + math.sin(inclina) * 1.1 * s, y, z + math.cos(inclina) * 1.1 * s), 0.04 * s, '#B9824A')
    for k in range(3): cilindro((x + math.sin(inclina) * (0.1 + k * 0.12) * s, y, z + math.cos(inclina) * (0.1 + k * 0.12) * s), 0.12 * s, 0.07 * s, '#A06A38', rot=(0, inclina, 0))
def mazorca_cacao_abierta(loc, s=1.0):
    x, y, z = loc
    o = esfera((x - 0.2 * s, y, z + 0.25 * s), 0.3 * s, '#C46A28', (0.8, 0.8, 1.35), rough=0.6); o.rotation_euler = (0, 1.2, 0)
    o = esfera((x + 0.45 * s, y, z + 0.18 * s), 0.3 * s, '#D88A3C', (0.8, 0.8, 1.35), rough=0.6); o.rotation_euler = (0, 1.9, 0)
    for k in range(10): esfera((x + 0.1 * s + (k % 5) * 0.09 * s, y - 0.05 * s, z + 0.35 * s + (k // 5) * 0.08 * s), 0.06 * s, '#F2E4C8', (1, 1, 1.3))
def chicozapote(loc, s=1.0):
    x, y, z = loc
    cilindro((x, y, z + 1.6 * s), 0.35 * s, 3.2 * s, '#8A5A3A', bevel=0.05)
    for k in range(6):   # cortes en zigzag
        zz = z + 0.6 * s + k * 0.38 * s; sx = 1 if k % 2 else -1
        capsula((x - 0.33 * s, y - 0.22 * s, zz), (x + 0.33 * s, y - 0.22 * s, zz + sx * 0.2 * s), 0.035 * s, '#F4EEDC')
    caja((x, y - 0.5 * s, z + 0.2 * s), (0.4 * s, 0.4 * s, 0.4 * s), '#7A8A9A', 0.05)
    for dx, dz, r in ((0, 3.7, 1.3), (-1.0, 3.2, 0.9), (1.0, 3.3, 0.95), (0, 4.4, 0.8)): esfera((x + dx * s, y, z + dz * s), r * s, '#2F7A3A', rough=0.8)
def vainilla(loc, s=1.0):
    x, y, z = loc
    cilindro((x, y, z + 1.5 * s), 0.12 * s, 3.0 * s, '#8A6A4A')
    for k in range(9):
        a = k * 1.3; zz = z + 0.4 * s + k * 0.3 * s
        o = esfera((x + math.cos(a) * 0.3 * s, y + math.sin(a) * 0.3 * s, zz), 0.22 * s, '#3E8A3A', (1, 0.35, 0.6), rough=0.4); o.rotation_euler = (0, 0, a)
        if k % 3 == 1:
            for p in range(5):
                b = p / 5 * math.tau; esfera((x + math.cos(a) * 0.45 * s + math.cos(b) * 0.08 * s, y + math.sin(a) * 0.45 * s - 0.05 * s, zz + 0.1 * s + math.sin(b) * 0.08 * s), 0.07 * s, '#F2E27A', (1, 0.4, 1))
        if k % 3 == 2:
            for p in range(3): capsula((x + math.cos(a) * 0.4 * s + p * 0.06 * s, y + math.sin(a) * 0.4 * s, zz), (x + math.cos(a) * 0.4 * s + p * 0.06 * s, y + math.sin(a) * 0.4 * s, zz - 0.45 * s), 0.025 * s, '#4A7A2A' if p else '#3A2414')
def mata_jitomate(loc, s=1.0):
    x, y, z = loc
    for k in range(3): cilindro((x - 0.3 * s + k * 0.3 * s, y, z + 0.8 * s), 0.025 * s, 1.6 * s, '#B9824A')
    for k in range(14):
        a = k * 2.1; zz = z + 0.3 * s + (k % 7) * 0.2 * s
        esfera((x + math.cos(a) * 0.35 * s, y + math.sin(a) * 0.2 * s, zz), 0.2 * s, '#3E8A3A', (1, 0.6, 0.6), rough=0.7)
    for k in range(6): jitomate((x + math.cos(k * 1.7) * 0.3 * s, y - 0.25 * s, z + 0.4 * s + (k % 3) * 0.35 * s), 0.13 * s)
def canasta(loc, s=1.0, fruta='jitomate'):
    x, y, z = loc
    cilindro((x, y, z + 0.25 * s), 0.55 * s, 0.5 * s, '#C9A060', r2=0.65 * s, bevel=0.03)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.5 * s, minor_radius=0.04 * s, location=(x, y, z + 0.6 * s), rotation=(math.pi / 2, 0, 0)); _fin(bpy.context.object, mat('#A07A40', 0.7))
    for k in range(8):
        a = k / 8 * math.tau
        if fruta == 'jitomate': jitomate((x + math.cos(a) * 0.3 * s, y + math.sin(a) * 0.3 * s, z + 0.55 * s), 0.16 * s)
def laboratorio(loc=(0, 1.5, 0), s=1.0):
    x, y, z = loc
    caja((x, y + 1.5 * s, z + 2.4 * s), (4.0 * s, 0.1 * s, 1.6 * s), '#2E4A3A', 0.04)  # pizarrón
    for k in range(5): capsula((x - 1.5 * s + k * 0.7 * s, y + 1.43 * s, z + 2.2 * s + (k % 2) * 0.3 * s), (x - 1.2 * s + k * 0.7 * s, y + 1.43 * s, z + 2.4 * s), 0.02 * s, '#F4F0E6')
    caja((x, y, z + 1.0 * s), (3.6 * s, 1.0 * s, 0.1 * s), '#F2ECE0', 0.02); caja((x, y, z + 0.5 * s), (3.4 * s, 0.9 * s, 0.9 * s), '#7A5A44', 0.04)
    cols = ['#7FE3FF', '#B6FF8A', '#FF7AA2', '#FFD45A']
    for k in range(4):
        xx = x - 1.2 * s + k * 0.8 * s
        cilindro((xx, y, z + 1.25 * s), 0.18 * s, 0.4 * s, '#E8F4FF', r2=0.05 * s, rough=0.05)
        cilindro((xx, y, z + 1.15 * s), 0.16 * s, 0.15 * s, cols[k], r2=0.12 * s, emit=1.5)
def taller_tele(loc=(0, 1.2, 0), s=1.0):
    x, y, z = loc
    caja((x, y, z + 0.5 * s), (3.4 * s, 1.0 * s, 1.0 * s), '#8A5530', 0.04)
    tele_vieja((x - 0.5 * s, y, z + 1.0 * s), 0.8 * s)
    for k in range(4):
        xx = x + 0.7 * s + k * 0.22 * s; cilindro((xx, y - 0.2 * s, z + 1.12 * s), 0.07 * s, 0.25 * s, '#FFB45A', emit=2.0, rough=0.1); cilindro((xx, y - 0.2 * s, z + 1.02 * s), 0.08 * s, 0.05 * s, '#3A3A3A')
    caja((x + 1.2 * s, y + 0.2 * s, z + 1.25 * s), (0.5 * s, 0.4 * s, 0.5 * s), '#5A6A7A', 0.04)
