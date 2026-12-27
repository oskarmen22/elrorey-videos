# Genera las imágenes de referencia de ElRorey (hojas de personaje y escenarios de la saga).
# Uso: /tmp/venv3d/bin/python referencias.py -- <carpeta_salida> <cual> [ancho]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from elrorey3d import *
import math
a = sys.argv[sys.argv.index('--') + 1:]; OUT, CUAL = a[0], a[1]; ANCHO = int(a[2]) if len(a) > 2 else 1080
os.makedirs(OUT, exist_ok=True); nueva_escena()
if CUAL in ELENCO:   # hoja de referencia: frente y perfil, fondo gris claro, luz de estudio
    set_estudio('#D9D9D6')
    personaje(CUAL, (-1.3, 0, 0), cara='feliz', nombre='frente')
    personaje(CUAL, (1.3, 0, 0), cara='normal', giro=math.pi / 2, nombre='perfil')
    camara((0, -9.0, 1.4), (0, 0, 1.15), 40)
    render(os.path.join(OUT, f'personaje-{CUAL}.png'), ANCHO, muestras=40, alto=int(ANCHO * 9 / 16))
else:
    if CUAL == 'chocolate':
        set_cuarto('#E9C9A0', '#9A6A44'); mesa((0, 0.2, 0), 3.2, 1.6, 1.0, '#F4E6CC', '#C0553A')
        jicara_chocolate((-0.4, 0.1, 1.05), 1.1); molinillo((0.5, 0.1, 1.05), 1.0, 0.6); mazorca_cacao_abierta((-1.0, -0.3, 1.05), 1.0); cacao((1.15, 0.2, 1.4), 0.9)
        personaje('senora', (1.6, 1.0, 0), cara='feliz', brazos=('frente', 'abajo'), giro=-0.4)
        camara((0, -6.0, 2.6), (0, 0.3, 1.35), 34)
    elif CUAL == 'chicle':
        set_dia('#7FC8D8', '#5E9E48'); chicozapote((0, 1.2, 0), 1.0); arbol((-2.6, 3.0, 0), 1.6, '#3A8A3A'); arbol((2.8, 3.4, 0), 1.8, '#2F7A3A')
        personaje('campesino', (1.3, 0.3, 0), cara='feliz', brazos=('señala', 'abajo'), giro=0.5)
        camara((0, -7.5, 2.4), (0, 1.0, 2.0), 30)
    elif CUAL == 'vainilla':
        set_dia('#9FD3F0', '#6FAE50'); vainilla((-0.6, 0.8, 0), 1.0); vainilla((1.4, 1.6, 0), 0.9); arbol((-2.8, 2.6, 0), 1.6)
        personaje('nina', (0.6, -0.3, 0), cara='sorpresa', brazos=('frente', 'abajo'), giro=0.4)
        camara((0, -6.5, 2.0), (0, 0.8, 1.6), 30)
    elif CUAL == 'jitomate':
        set_dia('#A8DCF0', '#8CC063'); mata_jitomate((-0.9, 0.8, 0), 1.0); mata_jitomate((0.9, 1.4, 0), 1.0); canasta((0.4, -0.5, 0), 0.9)
        personaje('abuelo', (-1.5, -0.6, 0), cara='feliz', brazos=('cadera', 'señala'), giro=0.35)
        camara((0, -6.5, 2.2), (0, 0.5, 1.3), 30)
    elif CUAL == 'laboratorio':
        set_cuarto('#D8E4E8', '#9AA8B0'); laboratorio((0, 1.2, 0))
        personaje('cientifica', (1.6, 0.0, 0), cara='pensando', brazos=('abajo', 'frente'), giro=-0.3)
        camara((0, -6.5, 2.4), (0, 1.0, 1.6), 30)
    elif CUAL == 'tele':
        set_cuarto('#E8D2B0', '#8A6A50'); taller_tele((0, 1.0, 0))
        personaje('nino', (1.6, -0.4, 0), cara='sorpresa', brazos=('arriba', 'abajo'), giro=-0.5)
        camara((0, -6.5, 2.2), (0, 0.8, 1.4), 30)
    render(os.path.join(OUT, f'escenario-{CUAL}.png'), ANCHO, muestras=40)
