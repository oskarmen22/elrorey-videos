# Clip 3D en gis: templo romano que gira, dibujado con líneas Freestyle sobre pizarrón verde. Uso: python templo3d.py salida_dir
import sys, math, bpy; sys.path.insert(0, '/home/user/elrorey-videos/guias/3d/biblioteca')
from elrorey3d import *
out = sys.argv[1]; N = 18
nueva_escena(); sc = bpy.context.scene
sc.render.engine = 'BLENDER_WORKBENCH'; sh = sc.display.shading; sh.light = 'FLAT'; sh.color_type = 'MATERIAL'
sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
w = bpy.data.worlds.new('w'); sc.world = w; w.color = hexc('#2E4638')
def M(col):
    m = bpy.data.materials.new(col); m.diffuse_color = (*hexc(col), 1); return m
G = M('#33503F'); O = M('#7A6A3E'); Y = M('#6E6A3A')
def obj(): return bpy.context.object
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0.15)); o = obj(); o.scale = (3.4, 2.0, 0.15); o.data.materials.append(G)
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 0.42)); o = obj(); o.scale = (3.1, 1.75, 0.12); o.data.materials.append(G)
for i in range(6):
    for j in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.22, depth=3.0, location=(-2.5 + i, j * 1.3, 2.04)); obj().data.materials.append(G)
for i in range(6):
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.22, depth=3.0, location=(-2.5 + i, 0, 2.04)) if False else None
bpy.ops.mesh.primitive_cube_add(location=(0, 0, 3.7)); o = obj(); o.scale = (3.1, 1.75, 0.18); o.data.materials.append(G)
bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=1, depth=1, location=(0, 0, 4.25)); o = obj(); o.scale = (3.3 * 1.414, 1.9 * 1.414, 0.85); o.rotation_euler = (0, 0, math.pi / 4); o.data.materials.append(O)
bpy.ops.object.transform_apply(rotation=True, scale=True)
# sol de gis
bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=6, radius=0.7, location=(3.6, 4, 6.3)); obj().data.materials.append(Y)
sc.render.use_freestyle = True; sc.render.line_thickness_mode = 'ABSOLUTE'; sc.render.line_thickness = 2.0
ls = sc.view_layers[0].freestyle_settings.linesets[0]; ls.select_by_visibility = True; ls.select_silhouette = True; ls.select_border = True; ls.select_crease = True
lst = ls.linestyle or bpy.data.linestyles.new('gis'); ls.linestyle = lst; lst.color = (0.95, 0.93, 0.86); lst.thickness = 2.0
m = lst.geometry_modifiers.new('ruido', 'PERLIN_NOISE_1D'); m.amplitude = 0.9; m.frequency = 12
m2 = lst.thickness_modifiers.new('var', 'NOISE'); m2.amplitude = 1.6; m2.period = 18
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920; sc.render.resolution_percentage = 67
for f in (range(N) if len(sys.argv) < 3 else [int(sys.argv[2])]):
    t = f / (N - 1); a = -0.55 + 0.6 * math.sin((t - 0.5) * math.pi)
    if 'cam' in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects['cam'])
    camara((math.sin(a) * 13, -math.cos(a) * 13, 3.2), (0, 0, 2.6), 30)
    m.seed = f % 4  # el gis "hierve" como el resto del video
    sc.render.filepath = f'{out}/t{f:03d}.png'; bpy.ops.render.render(write_still=True)
