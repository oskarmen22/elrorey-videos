# Estilos de video para ElRorey

Investigados y probados el 27 dic 2026, cuando Oscar pidió que los videos dejaran de verse como figuras básicas.
Todos con la misma escena de prueba: la burla de 1882 en la Puerta del Sol.

## Resultado de las pruebas

| Estilo | Cómo se hace | Qué tal se ve | Tiempo de render (70 s) |
|---|---|---|---|
| **Diorama 3D de juguete** (tipo plastilina o figura de vinilo) | Blender (`guias/3d/`), Cycles, luz de estudio | El mejor: volumen, sombras suaves, luces de fiesta, caras que se ríen | ~19 s por cuadro a 540x960; híbrido ~1 h (ver abajo) |
| Vector con luz (tipo explicadores de ciencia) | Canvas: degradados, brillos, profundidad | Limpio, pero sigue pareciendo plano | minutos |
| Lotería mexicana | Canvas: carta con número, papel picado, colores de arte popular | Muy propio de México; bueno para portadas y fechas | minutos |
| Cómic con tramas | Canvas: viñetas, puntos, onomatopeyas | Bueno para historia y leyendas | minutos |
| Lápiz y papel (`animation-studio`, `paper`) | Usado en el video de las 12 uvas | Cálido pero de figuras simples | ~7 min |
| Papel recortado 2.5D | Capas con sombra | Pobre en código; se descartó | — |

## Cómo usar el 3D en los videos diarios (híbrido)

Un minuto entero en 3D a 12 cuadros por segundo serían unas 4 horas de render. Por eso se mezcla:

1. **Fondo de cada escena:** un render fijo de Blender a 1080x1920 (~1 min cada uno).
2. **Momentos clave** (gancho y 1 o 2 escenas): animación 3D real a 12 cuadros por segundo, 2-3 s cada uno.
3. **Lo demás:** se mueve en 2D sobre los renders (empuje de cámara, paralaje, personajes renderizados con fondo
   transparente que rebotan, aplastan y estiran) más títulos, subtítulos y marca.

Así un video de 70 s tarda alrededor de 1 hora de render. Los personajes y edificios se reutilizan de un video a otro.

## Archivos de la prueba

- `guias/3d/biblioteca/` (biblioteca y compositor) y `guias/estilos/muestra-hibrido-1882.mp4` (prueba del método híbrido).
- `guias/3d/diorama_1882.py`: escena 3D de juguete (edificio con reloj, adoquines, 4 personajes riéndose, luces, confeti, luna).
  Uso: `/tmp/venv3d/bin/python diorama_1882.py -- salida.png <tiempo_en_s> <ancho>`.
