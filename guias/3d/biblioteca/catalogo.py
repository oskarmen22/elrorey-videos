# Catálogo de la biblioteca: muñecos con caras y poses distintas + utilería. Uso:
#   /tmp/venv3d/bin/python catalogo.py -- salida.png 720
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from elrorey3d import *
argv = sys.argv[sys.argv.index('--') + 1:]; OUT = argv[0]; ANCHO = int(argv[1]) if len(argv) > 1 else 540
nueva_escena(); set_estudio('#E9E2D4')
caras = ['risa', 'sorpresa', 'triste', 'enojo', 'pensando', 'feliz']
gente = [
    dict(piel=PIELES[1], ropa='#C93A3A', prenda='vestido', peinado='largo', brazos=('arriba', 'cadera')),
    dict(piel=PIELES[3], ropa='#E9DCC0', gorro='vaquero', gorro_color='#C8A060', bigote=True, brazos=('cadera', 'saludo')),
    dict(piel=PIELES[0], ropa='#2F3B52', prenda='saco', chaleco='#1E2638', gorro='copa', gorro_color='#1A1A1A', brazos=('cruzados', 'abajo')),
    dict(piel=PIELES[4], ropa='#3D7A74', prenda='overol', chaleco='#4D6FA8', gorro='gorra', gorro_color='#D84A4A', brazos=('señala', 'abajo')),
    dict(piel=PIELES[2], ropa='#7B4B94', peinado='chongo', lentes=True, brazos=('frente', 'abajo')),
    dict(piel=PIELES[5], ropa='#F2B84B', peinado='rizado', barba=True, brazos=('arriba', 'arriba')),
]
for i, (c, g) in enumerate(zip(caras, gente)):
    x = (i - 2.5) * 2.0; y = 0
    muneco(f'p{i}', (x, y, 0), cara=c, **g)
# utilería al frente
racimo((-3.6, -2.0, 0.75)); reloj((-2.2, -1.8, 0.75), 0.45, 11, 59); jitomate((-0.9, -2.0, 0.22)); cacao((0.0, -2.0, 0.35), 0.8)
copa((0.9, -2.0, 0)); caja_madera((2.0, -2.0, 0)); nopal((3.4, -1.6, 0), 0.8); arbol((-6.6, 1.5, 0), 1.0); casa((6.8, 2.5, 0), 0.9); tele_vieja((4.6, -1.2, 0), 0.5)
camara((0, -12.5, 3.4), (0, 0, 1.4), 30)
render(OUT, ANCHO, muestras=40, alto=int(ANCHO * 9 / 16))
