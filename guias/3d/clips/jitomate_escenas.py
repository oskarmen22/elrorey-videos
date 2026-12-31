import sys; sys.path.insert(0, '/home/user/elrorey-videos/guias/3d/biblioteca'); from elrorey3d import *
import math
a = sys.argv[sys.argv.index('--') + 1:]; ESC, OUT, t, ANCHO, MU = a[0], a[1], float(a[2]), int(a[3]), int(a[4])
nueva_escena()
b = math.sin(t * math.tau / 1.0)  # un ciclo en el clip
if ESC == 'A':  # huerto de jitomates en Mesoamérica
    set_dia('#8FCBEF', '#8CC063'); caja((0, 12, 4), (40, 0.2, 14), '#9FD3F0', 0, emit=0.6)
    for i, x in enumerate([-2.2, -1.1, 1.1, 2.2]):
        for j, y in enumerate([1.2, 2.6, 4.0]): mata_jitomate((x, y, 0), 0.95)
    canasta((1.0, -0.6, 0), 0.8); canasta((-1.3, -0.9, 0), 0.6)
    casa((-3.6, 7.5, 0), 1.2, '#E8C890', '#8A6A3A'); nopal((3.4, 0.2, 0), 0.9); arbol((4.2, 6, 0), 1.4)
    for k in range(5): jitomate((0.2 + k * 0.28, -1.5 + (k % 2) * 0.15, 0.13), 0.13)
    camara((0, -6.2, 2.2), (0, 1.8, 1.1), 28)
elif ESC == 'B':  # estudio de un médico italiano, 1544
    set_cuarto('#C9B48A', '#7A5A3A'); caja((0, 3.5, 9), (16, 0.2, 5), '#C9B48A', 0, 0.9)
    caja((0, 3.3, 4.3), (2.4, 0.1, 1.2), '#FFE6A6', 0, emit=2.5)
    mesa((0.4, 0, 0), 2.6, 1.2, 1.0, '#EDE3CC', '#6A4A8A')
    for k, c in enumerate(['#8A3A2A', '#2A4A6A', '#6A5A2A']): caja((1.1 + k * 0.05, 0.1, 1.15 + k * 0.16), (0.7, 0.5, 0.15), c, 0.02)
    jitomate((-0.1, -0.2, 1.22), 0.17); jitomate((0.25, -0.15, 1.2), 0.14)
    cilindro((-0.55, 0.0, 1.3), 0.12, 0.35, '#B07A40'); esfera((-0.55, 0.0, 1.55), 0.22, '#4E8A3A', (1, 1, 0.7))  # maceta (mandrágora)
    muneco('medico', (-1.5, 0.5, 0), piel=PIELES[0], ropa='#3A2A4A', prenda='saco', chaleco='#EDE3CC', barba=True, pelo='#4A3A2A',
           gorro='panuelo', gorro_color='#1A1418', cara='pensando', brazos=('abajo', 'señala'), inclina=b * 0.05, salto=abs(b) * 0.02, giro=0.35)
    camara((0.2 * b, -6.6, 2.5), (-0.2, 0.3, 1.4), 32)
elif ESC == 'C':  # comedor de un palacio europeo: jitomates de adorno
    set_cuarto('#7A3A4A', '#5A3A2A'); caja((0, 3.5, 9), (16, 0.2, 5), '#7A3A4A', 0, 0.9)
    for x in (-2.5, 2.5): caja((x, 3.3, 4.2), (1.0, 0.1, 1.6), '#FFD98A', 0, emit=2.0)
    mesa((0, 0, 0), 3.4, 1.4, 1.0, '#F4F0E6', '#C9A040')
    canasta((0, 0.1, 1.05), 0.55)
    for x in (-1.2, 1.2): cilindro((x, 0.1, 1.35), 0.05, 0.6, '#E8C860', rough=0.3); esfera((x, 0.1, 1.72), 0.06, '#FFD27A', emit=12)
    muneco('noble', (-1.9, 0.7, 0), piel=PIELES[0], ropa='#5A2A7A', prenda='saco', chaleco='#F2EEE6', bigote=True, pelo='#3A2A1A',
           gorro='copa', gorro_color='#2A1A3A', cara='sorpresa', brazos=('frente', 'arriba'), salto=abs(b) * 0.05, inclina=-0.06 + b * 0.04, giro=0.3)
    muneco('noble2', (1.9, 0.7, 0), piel=PIELES[1], ropa='#2A5A4A', prenda='vestido', peinado='chongo', pelo='#5A3A28',
           cara='sorpresa', brazos=('cadera', 'frente'), salto=abs(math.sin(t * math.tau + 1)) * 0.04, inclina=0.05 - b * 0.04, giro=-0.3)
    camara((0.25 * b, -7.4, 2.6), (0, 0.4, 1.45), 32)
elif ESC == 'P':  # platos de peltre
    set_cuarto('#7A3A4A', '#5A3A2A'); caja((0, 3.5, 9), (16, 0.2, 5), '#7A3A4A', 0, 0.9)
    mesa((0, 0, 0), 3.0, 1.4, 1.0, '#F4F0E6', '#C9A040')
    for x in (-0.8, 0.0, 0.8):
        cilindro((x, -0.1, 1.08), 0.32, 0.04, '#9AA0A8', rough=0.25, metal=0.6) if False else cilindro((x, -0.1, 1.08), 0.32, 0.05, '#A4A9B0', rough=0.3)
        jitomate((x, -0.1, 1.22), 0.13)
    muneco('rico', (0, 1.0, 0), piel=PIELES[0], ropa='#5A2A7A', prenda='saco', chaleco='#F2EEE6', bigote=True, pelo='#3A2A1A',
           cara='triste', brazos=('frente', 'frente'), inclina=b * 0.05)
    camara((0, -4.6, 2.4), (0, 0.2, 1.35), 38)
elif ESC == 'D':  # cocina de Nápoles, 1692
    set_cuarto('#F2D29B', '#B98A63'); caja((0, 3.5, 9), (16, 0.2, 5), '#F2D29B', 0, 0.9)
    caja((2.6, 3.0, 1.2), (2.0, 0.9, 2.4), '#C8743A', 0.15)  # horno de leña
    caja((2.6, 2.54, 0.9), (0.9, 0.05, 0.7), '#FF8A2A', 0.1, emit=6.0)
    caja((-2.8, 3.38, 3.0), (1.4, 0.05, 1.0), '#9FD3F0', 0.02, emit=1.2)  # ventana al mar
    mesa((0, 0, 0), 2.8, 1.2, 1.0, '#F4F0E6', '#3E8A3A')
    cilindro((0.6, 0.0, 1.25), 0.3, 0.4, '#8A5A3A', bevel=0.03); cilindro((0.6, 0.0, 1.46), 0.27, 0.03, '#C8261E', rough=0.3)  # olla con salsa
    cilindro((-0.5, -0.1, 1.08), 0.42, 0.04, '#F2D8A0'); cilindro((-0.5, -0.1, 1.11), 0.36, 0.02, '#D23A2A', rough=0.35)  # masa con salsa
    for k in range(4): jitomate((-1.15 + k * 0.12, 0.35, 1.18), 0.11)
    for k in range(5): esfera((-0.55 + (k % 3) * 0.15 - 0.1, -0.1 + (k // 3) * 0.15, 1.14), 0.05, '#3E9A3A', (1, 0.6, 0.3))  # albahaca
    muneco('cocinero', (-1.7, 0.6, 0), piel=PIELES[0], ropa='#F4F0E6', prenda='camisa', bigote=True, pelo='#2A1C14',
           gorro='panuelo', gorro_color='#F4F0E6', cara='risa', brazos=('frente', 'saludo'), salto=abs(b) * 0.06, inclina=b * 0.04, giro=0.3)
    camara((0.2 * b, -6.6, 2.5), (-0.1, 0.4, 1.4), 32)
render(OUT, ANCHO, muestras=MU)
