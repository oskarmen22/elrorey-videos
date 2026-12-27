import bpy, math, sys, time
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = argv[0] if argv else '/tmp/d.png'; FRAME = float(argv[1]) if len(argv) > 1 else 0.0; RES = int(argv[2]) if len(argv) > 2 else 540
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
def mat(name, col, rough=0.55, emit=None, strength=0.0, sss=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    if sss: b.inputs['Subsurface Weight'].default_value = sss
    if emit: b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = strength
    return m
def hexc(h): h = h.lstrip('#'); return tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (0, 2, 4))
def smooth(o, bevel=0.0, seg=4, sub=0):
    if bevel: m = o.modifiers.new('b', 'BEVEL'); m.width = bevel; m.segments = seg
    if sub: m = o.modifiers.new('s', 'SUBSURF'); m.levels = sub; m.render_levels = sub
    for p in o.data.polygons: p.use_smooth = True
    return o
def box(name, loc, size, m, bevel=0.06):
    bpy.ops.mesh.primitive_cube_add(location=loc); o = bpy.context.object; o.name = name; o.scale = (size[0]/2, size[1]/2, size[2]/2)
    bpy.ops.object.transform_apply(scale=True); o.data.materials.append(m); return smooth(o, bevel)
def sphere(name, loc, r, m, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=48, ring_count=24); o = bpy.context.object; o.name = name; o.scale = scale; o.data.materials.append(m); return smooth(o)
def cyl(name, loc, r, d, m, rot=(0, 0, 0), bevel=0.02, verts=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d, location=loc, rotation=rot, vertices=verts); o = bpy.context.object; o.name = name; o.data.materials.append(m); return smooth(o, bevel, 3)
def capsule(name, a, b, r, m):
    a, b = Vector(a), Vector(b); d = (b - a); L = d.length
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=L, location=(a + b) / 2, vertices=32); o = bpy.context.object
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.data.materials.append(m); smooth(o)
    sphere(name + 'a', a, r, m); sphere(name + 'b', b, r, m); return o
# ---------- materials ----------
M = {k: mat(k, hexc(v), r) for k, v, r in [
    ('pared', '#D9805F', 0.7), ('pared2', '#C46C52', 0.7), ('corn', '#8A4434', 0.6), ('techo', '#5C5A8C', 0.5), ('suelo', '#8C7A68', 0.85),
    ('piedra', '#9E8C78', 0.85), ('reloj', '#FFF6E0', 0.4), ('negro', '#1A1412', 0.35), ('oro', '#E8B23C', 0.3),
    ('uva', '#8DC63F', 0.25), ('mejilla', '#F28B8B', 0.6), ('boca', '#6A1E2A', 0.4), ('blanco', '#FFFFFF', 0.2),
]}
M['ventana'] = mat('ventana', hexc('#FFD98A'), 0.5, emit=hexc('#FFC46A'), strength=8.0)
M['uva'].node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value = 0.3
# ---------- building (Puerta del Sol style, generic) ----------
box('suelo', (0, 0, -0.05), (30, 30, 0.1), M['suelo'], 0)
for i in range(-7, 8):
    for j in range(-2, 9):
        if (i + j) % 2: box(f'adoq{i}_{j}', (i * 0.62, j * 0.62 - 1.0, 0.005), (0.56, 0.56, 0.04), M['piedra'], 0.08)
B = (0, 4.2, 0)
box('cuerpo', (0, 4.2, 1.6), (7.2, 2.4, 3.2), M['pared'])
box('cornisa', (0, 4.0, 3.25), (7.6, 2.8, 0.25), M['corn'])
box('zocalo', (0, 3.9, 0.15), (7.4, 2.6, 0.3), M['corn'])
for i in range(5):
    x = -2.8 + i * 1.4
    for z, h in ((1.0, 1.1), (2.35, 0.8)):
        box(f'marco{i}{z}', (x, 2.98, z), (0.8, 0.1, h + 0.2), M['corn'], 0.04)
        box(f'vent{i}{z}', (x, 2.93, z), (0.6, 0.06, h), M['ventana'] if (i + int(z)) % 2 == 0 or i == 2 else M['negro'], 0.02)
    box(f'balcon{i}', (x, 2.85, 1.85), (0.9, 0.35, 0.08), M['negro'], 0.02)
box('torre', (0, 4.2, 4.45), (2.0, 1.8, 2.4), M['pared2'])
box('torrecor', (0, 4.2, 5.7), (2.3, 2.1, 0.2), M['corn'])
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1.6, depth=1.2, location=(0, 4.2, 6.4), rotation=(0, 0, math.pi / 4)); o = bpy.context.object; o.data.materials.append(M['techo']); smooth(o, 0.03)
cyl('mastil', (0, 4.2, 7.3), 0.04, 0.8, M['negro'])
sphere('bola', (0, 4.2, 7.75), 0.22, M['oro'])
# clock
cyl('relojaro', (0, 3.25, 4.55), 0.78, 0.12, M['corn'], rot=(math.pi / 2, 0, 0))
cyl('relojcara', (0, 3.18, 4.55), 0.68, 0.06, M['reloj'], rot=(math.pi / 2, 0, 0))
for h in range(12):
    a = h / 12 * 2 * math.pi; box(f'h{h}', (math.sin(a) * 0.56, 3.13, 4.55 + math.cos(a) * 0.56), (0.05, 0.03, 0.14 if h % 3 else 0.2), M['negro'], 0.01)
box('aguja_m', (0, 3.1, 4.55 + 0.25), (0.06, 0.03, 0.5), M['negro'], 0.01)
box('aguja_h', (0, 3.09, 4.55 + 0.17), (0.09, 0.03, 0.34), M['negro'], 0.01)
sphere('eje', (0, 3.08, 4.55), 0.06, M['negro'])
# ---------- characters (toy style) ----------
def persona(n, x, y, skin, ropa, pant, pelo, gorro=None, gorroc=None, bigote=False, mujer=False, brazo_arriba=1, giro=0.0, salto=0.0, lado=1, risa=True):
    sk = mat('piel' + n, hexc(skin), 0.5, sss=0.15); rp = mat('ropa' + n, hexc(ropa), 0.75); pt = mat('pant' + n, hexc(pant), 0.7); pl = mat('pelo' + n, hexc(pelo), 0.6)
    z = salto
    capsule('pierna1' + n, (x - 0.14, y, 0.12 + z), (x - 0.14, y, 0.55 + z), 0.11, pt); capsule('pierna2' + n, (x + 0.14, y, 0.12 + z), (x + 0.14, y, 0.55 + z), 0.11, pt)
    sphere('zap1' + n, (x - 0.14, y - 0.06, 0.08 + z), 0.13, M['negro'], (1, 1.4, 0.6)); sphere('zap2' + n, (x + 0.14, y - 0.06, 0.08 + z), 0.13, M['negro'], (1, 1.4, 0.6))
    if mujer:
        bpy.ops.mesh.primitive_cone_add(radius1=0.5, radius2=0.26, depth=1.0, location=(x, y, 0.95 + z), vertices=48); o = bpy.context.object; o.data.materials.append(rp); smooth(o, 0.05)
    else:
        capsule('cuerpo' + n, (x, y, 0.8 + z), (x, y, 1.25 + z), 0.34, rp)
    # arms
    hx = x + 0.48 * lado
    capsule('brazo1' + n, (x - 0.34 * lado, y, 1.35 + z), (x - 0.55 * lado, y - 0.1, 1.9 + z) if brazo_arriba else (x - 0.5 * lado, y, 0.95 + z), 0.08, rp)
    sphere('mano1' + n, (x - 0.58 * lado, y - 0.12, 2.0 + z) if brazo_arriba else (x - 0.52 * lado, y, 0.88 + z), 0.1, sk)
    if brazo_arriba: sphere('uvamano' + n, (x - 0.6 * lado, y - 0.2, 2.15 + z), 0.09, M['uva'])
    capsule('brazo2' + n, (x + 0.34 * lado, y, 1.35 + z), (x + 0.2 * lado, y - 0.3, 1.0 + z), 0.08, rp)
    sphere('mano2' + n, (x + 0.15 * lado, y - 0.35, 0.98 + z), 0.1, sk)
    # head
    hz = 1.95 + z
    head = sphere('cabeza' + n, (x, y, hz), 0.42, sk, (1, 0.95, 0.98)); head.rotation_euler = (0, giro, 0)
    sphere('pelo' + n, (x, y + 0.05, hz + 0.12), 0.43, pl, (1.0, 0.95, 0.8))
    if gorro == 'gorra':
        gm = mat('gorro' + n, hexc(gorroc), 0.7); sphere('gorra' + n, (x, y, hz + 0.28), 0.44, gm, (1.05, 1.05, 0.5)); cyl('visera' + n, (x, y - 0.32, hz + 0.25), 0.3, 0.04, gm, rot=(0.25, 0, 0))
    if gorro == 'panuelo':
        gm = mat('pan' + n, hexc(gorroc), 0.7); sphere('panu' + n, (x, y + 0.02, hz + 0.18), 0.455, gm, (1.02, 1.02, 0.75))
        for k in range(7): sphere(f'lun{n}{k}', (x - 0.3 + k * 0.1, y - 0.36, hz + 0.32 + (k % 2) * 0.05), 0.03, M['boca'])
    # face: happy closed eyes as small torus arcs -> use flattened black spheres; laughing mouth
    for s in (-1, 1):
        if risa:
            bpy.ops.mesh.primitive_torus_add(major_radius=0.07, minor_radius=0.018, location=(x + s * 0.15, y - 0.39, hz + 0.02), rotation=(math.pi / 2, 0, 0))
            o = bpy.context.object; o.data.materials.append(M['negro']); smooth(o)
            bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')
            for v in o.data.vertices: v.select = (o.matrix_world @ v.co).z < hz + 0.02
            bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.delete(type='VERT'); bpy.ops.object.mode_set(mode='OBJECT')
        else:
            sphere(f'ojob{n}{s}', (x + s * 0.15, y - 0.36, hz + 0.05), 0.085, M['blanco'], (1, 0.5, 1.15))
            sphere(f'ojo{n}{s}', (x + s * 0.15, y - 0.4, hz + 0.04), 0.05, M['negro'], (1, 0.5, 1.1))
            sphere(f'brillo{n}{s}', (x + s * 0.15 + 0.02, y - 0.425, hz + 0.07), 0.016, M['blanco'])
        sphere(f'mej{n}{s}', (x + s * 0.25, y - 0.33, hz - 0.09), 0.075, M['mejilla'], (1.2, 0.5, 0.8))
    sphere('boca' + n, (x, y - 0.37, hz - 0.17), 0.13, M['boca'], (1.15, 0.45, 0.8))
    sphere('lengua' + n, (x, y - 0.405, hz - 0.22), 0.06, M['mejilla'], (1.2, 0.4, 0.6))
    box('dientes' + n, (x, y - 0.415, hz - 0.12), (0.18, 0.02, 0.04), M['blanco'], 0.01)
    sphere('nariz' + n, (x, y - 0.43, hz - 0.02), 0.06, sk)
    if bigote:
        sphere('big1' + n, (x - 0.08, y - 0.41, hz - 0.08), 0.07, pl, (1.5, 0.5, 0.5)); sphere('big2' + n, (x + 0.08, y - 0.41, hz - 0.08), 0.07, pl, (1.5, 0.5, 0.5))
t = FRAME
def hop(ph): return abs(math.sin(t * 5 + ph)) * 0.12
persona('a', -2.0, 0.6, '#E9B48A', '#F2ECE0', '#2F3B52', '#2A1C14', 'gorra', '#3A3A3A', bigote=False, salto=hop(0), lado=1)
persona('b', -0.7, 0.2, '#F0C29C', '#C93A3A', '#C93A3A', '#1E1410', 'panuelo', '#F4F0E8', mujer=True, salto=hop(1.3), lado=-1)
persona('c', 0.75, 0.3, '#D9A57A', '#2F7A70', '#3A2E24', '#4A2E1C', None, None, salto=hop(2.1), lado=1)
persona('d', 2.05, 0.7, '#E3B48C', '#E9DCC0', '#6B3A2A', '#2A1C14', 'gorra', '#5A4636', bigote=True, salto=hop(0.7), lado=-1)
# grapes bunch on a crate front
for k, (gx, gz) in enumerate([(-0.15, 0), (0, 0), (0.15, 0), (-0.08, -0.13), (0.08, -0.13), (0, -0.26)]):
    sphere(f'uvas{k}', (3.2 + gx, -0.6, 0.75 + gz), 0.09, M['uva'])
box('caja', (3.2, -0.6, 0.3), (0.9, 0.6, 0.6), mat('madera', hexc('#B9824A'), 0.8), 0.04)
# ---------- world, lights, camera ----------
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']
nt = w.node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); ramp = nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], ramp.inputs[0]); nt.links.new(ramp.outputs[0], bg.inputs[0])
ramp.color_ramp.elements[0].color = (*hexc('#6B3D8A'), 1); ramp.color_ramp.elements[0].position = 0.45; ramp.color_ramp.elements[1].color = (*hexc('#0B1034'), 1); ramp.color_ramp.elements[1].position = 0.75
bg.inputs['Strength'].default_value = 0.35
def light(name, kind, loc, energy, col, size=2, rot=None, target=None):
    d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = col
    if kind == 'AREA': d.size = size
    o = bpy.data.objects.new(name, d); sc.collection.objects.link(o); o.location = loc
    if target: o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o
light('key', 'AREA', (-5, -6, 7), 1300, (1.0, 0.78, 0.55), 4, target=(0, 0.5, 1.2))
light('rim', 'AREA', (6, 3, 4), 1400, (0.55, 0.6, 1.0), 4, target=(0, 0.5, 1.5))
light('fill', 'AREA', (0, -8, 2), 250, (0.6, 0.65, 1.0), 6, target=(0, 0.5, 1.5))
moon = mat('luna', hexc('#FFF4D6'), 0.5, emit=hexc('#FFF4D6'), strength=6.0); sphere('luna', (4.5, 12, 9.5), 0.9, moon)
star = mat('estrella', hexc('#FFFFFF'), 0.5, emit=hexc('#FFF8E0'), strength=12.0)
import random; random.seed(3)
for k in range(70): sphere(f'est{k}', (random.uniform(-14, 14), 16, random.uniform(5.5, 18)), random.uniform(0.03, 0.08), star)
bul = [mat(f'foco{c}', hexc(c), 0.3, emit=hexc(c), strength=10.0) for c in ('#FFD45A', '#FF7AA2', '#7FE3FF', '#B6FF8A')]
for side in (-1, 1):
    for k in range(9):
        u = k / 8; x0 = side * (0.6 + u * 3.0); z0 = 3.3 - math.sin(u * math.pi) * 0.5 + u * 0.0
        sphere(f'foco{side}{k}', (x0, 2.7, z0 + 0.0 - u * 1.2), 0.07, bul[k % 4])
cmat = [mat(f'conf{c}', hexc(c), 0.5) for c in ('#FFD45A', '#FF7AA2', '#7FE3FF', '#B6FF8A', '#FFFFFF')]
for k in range(60):
    x0, y0, z0 = random.uniform(-4, 4), random.uniform(-2.5, 2.5), random.uniform(0.5, 6.5)
    z0 = (z0 - t * random.uniform(0.6, 1.2)) % 6.5 + 0.3
    box(f'cf{k}', (x0, y0, z0), (0.12, 0.02, 0.07), cmat[k % 5], 0.0).rotation_euler = (random.uniform(0, 6) + t * 3, random.uniform(0, 6), random.uniform(0, 6) + t * 2)
light('reloj', 'POINT', (0, 2.6, 4.6), 80, (1.0, 0.85, 0.6))
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 30; cam.location = (0.4 * math.sin(t * 0.4), -9.2 + t * 0.25, 2.2); cam.rotation_euler = (Vector((0, 1.5, 3.3)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 9.8; cam.data.dof.aperture_fstop = 4.0
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 32; sc.cycles.use_denoising = True
try: sc.cycles.denoiser = 'OPENIMAGEDENOISE'
except Exception: pass
sc.render.resolution_x = RES; sc.render.resolution_y = int(RES * 16 / 9); sc.render.film_transparent = False
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'
sc.render.filepath = OUT; t0 = time.time(); bpy.ops.render.render(write_still=True); print('RENDER', round(time.time() - t0, 1), 's')
