import sys; sys.path.insert(0, '/home/user/elrorey-videos/guias/3d/biblioteca'); from elrorey3d import *
a = sys.argv[sys.argv.index('--') + 1:]; OUT, cual, ANCHO = a[0], a[1], int(a[2])
nueva_escena()
if cual == 'reloj':
    set_plaza_noche(); edificio_reloj(); foquitos((-3.6, 2.9, 3.3), (3.6, 2.9, 3.3), 16, 0.6)
    luz((0, 1.5, 4.6), 120, '#FFD9A0', tipo='POINT')
    camara((0.6, -3.5, 3.2), (0, 3.2, 4.4), 34)
else:
    set_cuarto('#F2D7B6', '#B98A63'); tele_vieja((0, 0.6, 0.6), 1.4); caja((0, 0.6, 0.3), (2.6, 1.2, 0.6), '#8A5530', 0.04)
    reloj((-0.28, -0.12, 1.86), 0.42, 11, 59, '#2E4650')
    muneco('nino', (-1.8, -1.0, 0), alto=0.75, piel=PIELES[2], ropa='#E0703E', peinado='rizado', cara='sorpresa', brazos=('arriba', 'cadera'), giro=-0.5)
    camara((0.5, -6.0, 2.0), (0, 0.4, 1.4), 30)
render(OUT, ANCHO, muestras=40)
