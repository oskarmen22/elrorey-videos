import sys; sys.path.insert(0, '/home/user/elrorey-videos/guias/3d/biblioteca'); from elrorey3d import *
import math
a = sys.argv[sys.argv.index('--') + 1:]; OUT, t, ANCHO = a[0], float(a[1]), int(a[2])
nueva_escena(); set_cuarto('#5B3A4A', '#7A4E3A')
caja((0, 3.3, 4.6), (2.6, 0.1, 0.9), '#FFE6A6', 0, emit=2.5)   # lámpara de pared
mesa((0, -0.2, 0), 3.2, 1.3, 1.0)
copa((-0.55, -0.4, 1.05), 1.1); copa((0.55, -0.4, 1.05), 1.1); racimo((0, -0.3, 1.55), 0.08)
b = abs(math.sin(t * 2.2)) * 0.04
muneco('rico', (-1.25, 0.6, 0), piel=PIELES[0], ropa='#26324F', prenda='saco', chaleco='#B03040', gorro='copa', gorro_color='#1A1A1A', bigote=True,
       cara='feliz', brazos=('abajo', 'frente'), salto=b, inclina=math.sin(t * 1.4) * 0.04)
muneco('rica', (1.25, 0.6, 0), piel=PIELES[1], ropa='#8E3B6B', prenda='vestido', peinado='chongo', pelo='#5A3A28',
       cara='feliz', brazos=('frente', 'abajo'), salto=abs(math.sin(t * 2.2 + 1)) * 0.04, inclina=-math.sin(t * 1.3) * 0.04)
camara((0.2 * math.sin(t * 0.5), -6.8, 2.4), (0, 0.4, 1.55), 32)
render(OUT, ANCHO)
