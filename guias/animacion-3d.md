# Guía para animar en 3D

Reglas para animar personajes en 3D con Blender, para los videos que se publican en las redes de ElRorey. Salen de la guía 2D de la gatita, de tus videos y de lo probado al hacer el ranchero. La letra entre corchetes dice la fuente; la lista está al final.

## Qué falla hoy en la prueba del ranchero

Solo se mueve la cabeza, y el sombrero se pierde en la silueta. Medido con `revisa_3d.py` sobre la prueba de 10 segundos, a 12 cuadros por segundo. Los cambios son propuesta y **no se han aplicado**.

| # | Regla | Cómo está | Cambio propuesto |
| --- | --- | --- | --- |
| 1 | La pose se entiende en silueta [C1, G, S, T, W] | En negro, el sombrero se funde con el cuerpo y las manos no se distinguen | Sostener el sombrero a un lado o levantarlo, con hueco alrededor |
| 2 | Una pose sostenida necesita vida [S, T] | De 84 piezas se mueven 60, todas de la cabeza. Cuerpo, brazos y sombrero están congelados | Respiración en pecho y hombros, dedos que aprietan el ala, sombrero que gira un poco |
| 3 | Los ojos cambian antes que la cabeza [C2, W] | La cabeza arranca en el cuadro 22 y los ojos abren en el 42: 1.67 s tarde | Ojos 2 cuadros antes que la cabeza |
| 4 | Impulso contrario antes de la acción [L, C4, W] | No hay | Bajar 2 o 3° más antes de levantar la cara |
| 5 | Salir rápido y asentar despacio [G, T] | La primera mitad del camino ocupa el 50 % del tiempo: sale y llega igual | Que ocupe del 35 al 40 % |
| 6 | El parpadeo cierra rápido y abre lento [C2, B, S] | Cierra en 0.17 s y abre en 0.17 s | Cerrar en 1 cuadro, abrir en 3, y la ceja baja con el párpado |
| 7 | La cara también actúa [T, W] | Cejas y boca no se mueven nunca | Cejas que suben al mirar a la cámara y un cambio leve en la boca |
| 8 | Nada simétrico [C1, L] | Las manos son espejo exacto (0 mm de diferencia); la cara también | Una mano más alta y girada, una ceja más alta |
| 9 | Pelo y bigote llegan después [B, G, L, S, T, W] | Van pegados a la cabeza como una sola pieza | Retrasarlos 1 o 2 cuadros |
| 10 | Línea de acción y cabeza ladeada [L, G, B] | Torso vertical y cabeza sin ladeo | Inclinar el torso de 5 a 8° y ladear la cabeza unos 5° |

![Siluetas del ranchero en el cuadro 14 y en el 96: el sombrero no se distingue del cuerpo](3d/siluetas.png)

**Lo que ya cumple:** ninguna pieza atraviesa a otra en los 96 cuadros [P]; una sola luz cálida sobre el personaje [V]; cámara que se acerca despacio en una escena tranquila [T]; nada importante pasa en los primeros cuadros [B].

## Antes de animar

Cada escena se decide en palabras antes de tocar Blender.

- Contestar para qué sirve la escena, qué quiere el personaje, por qué, qué siente, qué pasó antes y qué viene después [L, W].
- Una sola idea por toma. La historia del video cabe en una o dos frases [C1, T, W].
- Que el personaje quiera algo y tenga un estorbo. Quitar toda toma que solo explique [T].
- Hacer una ficha del personaje: edad, peso, qué lo alegra, qué lo enoja y cómo se mueve contento o triste. Sus gestos salen de ahí [G, T].
- Escribir el gesto con verbo y cómo: «levanta la vista con calma» [S].
- Actuar la escena y cronometrarla antes de poner tiempos [W].
- Saber quién lo va a ver, dónde se publica y qué quieres que sienta [V].

## Orden de trabajo en Blender

1. **Referencia:** la imagen en Gemini en la PC, como dice tu regla. Sin PC, se entrega el texto listo para pegar.
2. **Modelo y esqueleto.**
3. **Poses clave** con interpolación *Constante*, para verlas sin que la computadora rellene [C4, BL].
4. **Silueta** de cada pose clave, vista desde la cámara [C1, L].
5. **Tiempos:** mover las claves en el *Dope Sheet* hasta que el ritmo se entienda [BL, G].
6. **Suavizar:** pasar a *Bezier* y corregir las curvas en el *Graph Editor* [C4, BL].
7. **Arcos:** revisarlos con *Motion Paths* [C3, BL].
8. **Pasadas por partes:** pies y cadera, torso, cabeza y brazos, y al final cara, dedos, pelo y ropa [C4, L, W].
9. **Choques:** ninguna pieza debe atravesar a otra [P].
10. **Un cuadro de prueba** para calcular el tiempo, y después el render completo [P].

## Esqueleto del personaje

Rigify, que viene gratis con Blender, cubre la mayor parte de las 7 cosas que pide un buen esqueleto. Aquí lo probé: de su plantilla humana de 159 huesos genera un control de 706, con manos y pies que se quedan plantados (IK), rodado del talón, cadera, torso, mandíbula, cejas y párpados [P].

| Pieza [R] | Para qué sirve | En Blender |
| --- | --- | --- |
| Cara expresiva | Mover cejas, ojos y boca | Huesos de cara de Rigify o *Shape Keys* [P, BL] |
| Brazos y piernas flexibles | Doblarlos en curva y estirarlos | Ajuste *IK Stretch* y huesos de ajuste de Rigify [P, BL] |
| Articulaciones correctoras | Que la piel no se hunda al doblarse | *Shape Keys* correctoras que se activan al doblar [BL] |
| Sin torcedura | Que el antebrazo no se retuerza | Segmentos de torsión de Rigify o *Preserve Volume* [BL] |
| Columna mixta | Doblar la espalda por partes o de un jalón | Controles de torso, pecho y cadera [P] |
| Rodado del pie | Pisar de talón a punta | Control de talón de Rigify [P] |
| Escala global | Agrandar el personaje sin romperlo | Hueso raíz; probarlo antes de animar [P, BL] |

- **IK** para lo que se apoya (pies, manos en una mesa) y **FK** para brazos que se columpian. Rigify deja cambiar entre los dos [P, BL].
- La ropa y el cuerpo van como mallas continuas y unidas al esqueleto con *Automatic Weights*; después se corrige a mano el peso de hombros, codos y cadera [BL].
- Probar el esqueleto doblando cada articulación al extremo antes de animar [R].
- El ranchero actual **no tiene esqueleto**: son piezas sueltas, y por eso solo se le mueve la cabeza.

## Poses

La pose se juzga desde la cámara y en negro, no desde la vista libre de Blender.

- Empezar por la línea de acción, una curva o diagonal. La vertical detiene el movimiento [L].
- La emoción se entiende con el cuerpo, sin ver la cara [L, W].
- El peso se reparte a los lados del centro. Hombros y cadera se inclinan al revés [C1, S, W].
- Nada simétrico: brazos, cejas y boca distintos en cada lado [C1, L].
- Huecos entre brazos y cuerpo: se abren al preparar y se cierran al actuar [S].
- Se vale hacer trampa para la cámara: separar un codo o alargar un dedo [S].
- Ladear la cabeza unos 5° ya cambia lo que siente [B].
- Dedos separados de forma desigual; una mano de plano parece recortada [B, S].
- Guardar la pose más extrema para el momento que cuenta la escena [S].

## Movimiento

En 3D la computadora rellena parejo y todo parece flotar; hay que salir más de golpe y acercarse más a la pose [G].

- **Arcos:** con solo dos poses traza una recta. Poner una intermedia fuera de la línea [C3, W].
- **Impulso** contrario antes de cada acción, del tamaño de la acción y más lento que ella [C4, L, W].
- **Estirar y aplastar** sin cambiar el volumen [L].
- **Cadera primero** en los movimientos grandes; codo, muñeca y dedos uno tras otro [L, T, W, Z1].
- **Arrastre:** pelo, tela y barbas cambian de dirección después que el cuerpo [G, L, S].
- **No todo a la vez:** correr las claves en el *Dope Sheet* para que unas partes salgan antes que otras [T, W, BL].
- **Pausas:** necesitan 6 cuadros de 24 para notarse, y el cuerpo sigue derivando un poco. Se puede dar con claves pequeñas o el modificador *Noise* de las curvas [C4, G, L, BL].
- **Final del gesto:** un gesto seco se pasa y regresa; uno suave sigue un poco de largo [B, W].
- **Peso:** el personaje pesado se queda más abajo y le cuesta arrancar y frenar [B, T].
- **Sorpresa:** mira, se encoge, se estira 1 a 3 cuadros y se asienta; 14 a 20 cuadros [W].

| Tiempo | A 24 cuadros | A 12 cuadros (estilo dibujo) |
| --- | --- | --- |
| Parpadeo: cerrar, cerrado, abrir | 2, 1, 5 | 1, 1, 3 |
| Cara que se alcanza a leer | 12 a 16 | 6 a 8 |
| Los ojos antes que la cabeza | 3 o 4 | 2 |
| Un brazo después del otro | 4 a 6 | 2 o 3 |

La primera columna viene de la guía 2D [C2, G, T, W]; la segunda es la mitad, redondeada.

## Caminar y correr

Primero se fija el ritmo, en cuadros por paso de 24: 8 de caricatura, 12 natural, 16 de paseo, 20 o más si va cansado [W].

- Poses en orden: contacto, bajada, cruce, subida y contacto [L, W].
- El peso se siente en la bajada; el carácter lo da la pose de cruce [W].
- El brazo va con la pierna contraria y llega a su extremo en la bajada [B, L, W].
- El pie que pisa no patina: con pies en IK, avanzar el cuerpo la misma distancia en cada paso [G, BL].
- Correr: 6 a 8 cuadros por paso, los dos pies en el aire 1 o 2, más inclinado cuanto más rápido [W].

## Cara y voz

Primero cuerpo y cabeza; la boca va al final [W].

- Los ojos cambian primero, luego la cara y al final el cuerpo [C2, W].
- La boca nunca llega tarde: con el sonido o hasta 3 cuadros antes [B, C2, G, W].
- M, P, B y F se ven cerradas 2 cuadros [C2, G, T, W].
- Animar la frase, no las letras. La abertura más grande va en la sílaba fuerte [C2, S, W].
- Un acento de cabeza 3 o 4 cuadros antes de la palabra fuerte [T, W].
- Cejas, ojos, párpados y boca trabajan juntos; la sonrisa sube las mejillas [B, S, T].
- Parpadear al girar la cabeza, al cambiar la mirada y al cambiar de idea [C2, W].
- Con emoción fuerte: moverse menos, sostener la pose y parpadear lento [T].
- En Blender, las bocas se hacen con *Shape Keys* y se animan escuchando la voz en la línea de tiempo [BL].
- La voz CHIMERA no se usa.

## Cámara y luz

Una sola luz cálida sobre el personaje y la cámara casi quieta dan el tono solemne que te gustó [V].

- Cada toma se entiende de un vistazo, como un cartel. Cerca para la cara, lejos para un salto [T].
- La cámara se mueve solo si ayuda a contar. Tranquilo o triste: tomas largas y lentas [G, T].
- Al cortar, cambiar claramente de tamaño y de ángulo [G].
- Luz principal de un lado y un filo de color en la silueta, para despegarlo del fondo [V, P].
- Dos o tres capas de fondo a distinta velocidad dan profundidad [Z1, B].

## Estilo dibujado, materiales y pelo

- **Se ve 2D pero con volumen:** motor EEVEE, *Shader to RGB* con una rampa de tonos planos, ruido para romper las bandas como pinceladas y *Layer Weight* para el filo de luz [P].
- **Contorno negro:** copia de la malla un poco más grande con las caras volteadas (*Solidify*) [P].
- **Texturas gratis:** *Paint System* para pintado a mano y *Ucupaint* para capas y máscaras [V].
- **Óxido:** pintura de base, óxido solo en bordes y partes bajas, más áspero y menos metálico, y polvo encima [V].
- **Pelo:** el de Blender (*Empty Hair*, pinceles *Add* y *Comb*, *Set Hair Curve Profile*). Para caricatura, pocos mechones grandes [V]. En el ranchero funcionó mejor una masa unida con algunos mechones sueltos [P].

## Sonido e historia

- Un efecto de sonido en cada gesto; pocos, o da risa [V, T].
- Lo solemne: sin narrador, coro sin palabras, brochazos entre escenas, abrir y cerrar en el mismo lugar y tarjeta final [V].
- La historia se entiende sin sonido; primero la mímica [W, Z1].
- El humor necesita pausas: una después de cada chiste [Z1].
- No decir lo que ya se ve [T].
- Personajes inventados y música propia; nada de personas reales ni personajes con derechos (reglas de ElRorey).

## Para los videos de ElRorey

El gancho va en los primeros 3 segundos, y el 3D completo se reserva para las escenas clave.

- Vertical de 1080x1920, con @ElRorey arriba a la derecha.
- La gente ve en promedio 9 o 10 segundos: el movimiento y el dato fuerte van desde el primer instante. No se abre con 2 segundos quietos.
- Los videos diarios duran más de 61 segundos. Un minuto entero en este 3D pintado son unas 3 horas de render en la nube [P]. Conviene 3D en el gancho y en una o dos escenas, y 2D en el resto.
- Los videos diarios van a 30 cuadros por segundo: multiplicar la columna de 24 cuadros por 1.25.
- Un personaje propio se modela y se le pone esqueleto una sola vez, y se reutiliza en muchos videos.

## Revisión antes de entregar

1. Silueta de cada pose clave: se entiende en negro.
2. Sin sonido: se entiende la historia.
3. Ojos, cara y cuerpo, en ese orden, en cada cambio de emoción.
4. Brazos que no lleguen juntos ni en espejo.
5. Pie en el aire: la cadera ya está sobre el otro.
6. Pies que no patinen ni atraviesen el piso.
7. Ninguna pieza atraviesa a otra, en todos los cuadros.
8. Manos, cabeza y pelo siguen arcos.
9. En cada pose, las partes no arrancan a la vez.
10. Nunca todo congelado.
11. Impulso antes de cada acción y salida rápida con llegada suave.
12. Parpadeo que cierra rápido y abre lento.
13. Boca nunca tarde; la abertura grande en la sílaba fuerte.
14. Cabeza ladeada y torso fuera de la vertical.
15. Pelo y ropa llegan después que el cuerpo.
16. Cada cara dura lo suficiente para leerse.
17. ¿El gesto es de este personaje o de cualquiera?

**Scripts:** `revisa_3d.py` mide varios puntos y saca las siluetas; `choques.py` busca piezas atravesadas. Los dos están hechos para el ranchero y hay que cambiar los nombres de piezas para otra escena. Están en el repositorio elrorey-videos, en la carpeta guias/3d.

**Tiempo de render** aquí, sin tarjeta de video, en 1080x1920 [P]: con un proceso y 8 muestras, unos 15 segundos por cuadro; con dos procesos y 16 muestras, unos 78. Si se usa SheepIt desde la PC: empacar las texturas en el archivo y no subir trabajos de clientes [V].

## Videos de referencia

Ideas vistas en videos; sirven de inspiración y no son obligatorias.

- [Demo de zapatos en Unity](https://www.facebook.com/share/v/1EQYS34k4S/), de Sakura Rabbit, compartida por 80 Level:
    - Las cosas llegan por partes: primero el pie y después la correa, que se mece antes de acomodarse.
    - Cámara quieta, fondo liso y reflejo en el piso: la atención va al movimiento y los pies no flotan.
    - Tela delgada: de frente deja ver más y en las orillas se oscurece. En Blender se podría imitar; no está probado.

## Fuentes

Las reglas con las letras de abajo se toman de la guía «Guía para animar a la gatita», del chat «Conectores MCP para software de animación». Son las notas de ese chat: **yo no leí esos libros**.

| Letra | Fuente |
| --- | --- |
| W | Richard Williams, *The Animator's Survival Kit* (leído en parte) |
| B | Preston Blair, *Cartoon Animation* (leído en parte) |
| G | Eric Goldberg, *Character Animation Crash Course!* |
| T | Frank Thomas y Ollie Johnston, *The Illusion of Life* (leído en parte) |
| S | Walt Stanchfield, *Drawn to Life*, tomo 1 |
| L | Larry Lauria, [Toon Institute](https://www.awn.com/tooninstitute/lessonplan/lesson.htm) |
| Z1, Z2, Z3 | [Lutz](https://www.gutenberg.org/ebooks/73455), [Lederer](https://archive.org/details/cartooningmadeea00lede) y [Zimmerman](https://archive.org/details/cartoonscaricatu00zimm) |
| C1 a C4 | *Inspired 3D Character Animation*: [poses](https://www.awn.com/vfxworld/inspired-3d-character-animation-posing-and-staging), [cara](https://www.awn.com/print/vfxworld/inspired-3d-lip-sync-and-facial-animation-part-2), [arcos](https://www.awn.com/vfxworld/inspired-3d-character-animation-arcs-and-betweens) y [bloqueo](https://www.awn.com/vfxworld/inspired-3d-blocking-your-animation-part-2) |

Las demás son mías:

| Letra | Fuente |
| --- | --- |
| R | [Video de rigging.pro](https://www.facebook.com/share/r/14ydLKcBTu9/) sobre las 7 piezas de un buen esqueleto |
| V | Los videos que me mandaste: prompt de la carpa, pelo, texturas, SheepIt, la plática sobre criterio y el [homenaje solemne](https://www.instagram.com/reel/DhTEeDZIBCu/) |
| P | Probado en la nube al hacer el vaquero y el ranchero |
| BL | Funciones de Blender que conozco; no probé cada una |
