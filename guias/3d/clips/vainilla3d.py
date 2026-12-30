# Clip 3D juguete: mata de vainilla en una islita y una abejita que vuela alrededor. Uso: python vainilla3d.py salida_dir f0 f1
import sys, math; sys.path.insert(0, '/home/user/elrorey-videos/guias/3d/biblioteca')
from elrorey3d import *
from elrorey3d import _cielo
out, f0, f1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); N = 48
def abeja(t):
    a = t * math.tau; x, y, z = math.cos(a) * 1.15, math.sin(a) * 0.8 - 0.2, 2.6 + math.sin(a * 2) * 0.4
    rot = -math.pi / 2 + 0.35 * math.sin(a)
    cuerpo = esfera((x, y, z), 0.26, '#F2B705', (1.35, 1, 1), rough=0.45)
    for k, dx in enumerate((-0.12, 0.12)):
        o = cilindro((x + dx * math.cos(rot), y + dx * math.sin(rot), z), 0.262, 0.07, '#4A2A14', rot=(0, math.pi / 2, rot), bevel=0.01)
    esfera((x + 0.3 * math.cos(rot), y + 0.3 * math.sin(rot), z + 0.05), 0.17, '#F2B705', rough=0.45)
    for s in (-1, 1):
        ex = x + 0.44 * math.cos(rot) + s * 0.07 * math.sin(rot); ey = y + 0.44 * math.sin(rot) - s * 0.07 * math.cos(rot)
        esfera((ex, ey, z + 0.1), 0.06, '#FFFFFF'); esfera((ex + 0.04 * math.cos(rot), ey + 0.04 * math.sin(rot), z + 0.1), 0.035, '#1A1A1A')
    aleteo = math.sin(t * N * 2.2) * 0.6
    for s in (-1, 1):
        w = esfera((x - s * 0.18 * math.sin(rot), y + s * 0.18 * math.cos(rot), z + 0.28), 0.2, '#EAF6FF', (0.5, 1, 0.12), rough=0.1)
        w.rotation_euler = (s * (0.5 + aleteo), 0, rot)
        w.active_material = mat('#EAF6FF', 0.1, emit=0.6)
for f in range(f0, f1):
    t = f / N
    nueva_escena(); _cielo('#F06AA8', '#6A2FA8', 1.1); luces_estudio()
    cilindro((0, 0, -0.25), 2.3, 0.5, '#7BBE4A', bevel=0.12); cilindro((0, 0, -0.75), 2.2, 0.6, '#8A5A3A', bevel=0.08, r2=1.9)
    for k, (px, py) in enumerate([(-1.4, -0.6), (1.5, -0.3), (-0.9, 1.2), (1.1, 1.3)]): esfera((px, py, 0.15), 0.35, '#4E9A3A', (1, 1, 0.7))
    vainilla((0, 0.1, 0), 1.25)
    for k in range(4): capsula((0.7 + k * 0.12, -1.0, 0.06), (0.95 + k * 0.12, -1.5, 0.06), 0.05, '#3A2414')
    abeja(t)
    a = 0.35 * math.sin(t * math.tau)
    camara((math.sin(a) * 8.5, -math.cos(a) * 8.5, 3.4), (0, 0, 1.9), 44)
    render(f'{out}/f{f:03d}.png', 540, muestras=20)
