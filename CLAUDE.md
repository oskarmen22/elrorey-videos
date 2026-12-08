# Reglas de ElRorey (decididas por Oscar — tienen prioridad)

## Duración mínima: MÁS DE 1 MINUTO (actualizado 8 dic 2026)

TikTok solo paga (Programa Creator Rewards) videos de 1 minuto o más. Oscar decidió que
TODOS los videos duren más de 61 segundos. Estas reglas REEMPLAZAN las duraciones que diga
el prompt de la tarea programada ("45 a 60 segundos", "30 a 45 segundos", "35 a 50 segundos"):

| Tipo de video | Duración |
|---|---|
| Tema normal del día | 65 a 75 s (meta ~70 s; con rate '+13%' ≈ 190-220 palabras) |
| Conmemoración | 62 a 70 s (origen + 2-3 datos curiosos verificados + felicitación) |
| Chistes (sábado) | 62 a 75 s, con 5 chistes (6 si no alcanza). Gancho: "Cinco chistes para mandarle a tu compa. El último es el mejor" |

Mínimo absoluto: 62.0 s. Máximo: 90 s.

### Cómo llegar a la duración
- Con CONTENIDO real: otro dato verificado, más contexto, un giro más, un chiste más.
- NUNCA con silencio, pantallas congeladas, voz más lenta (no bajes el rate '+13%') ni relleno vacío.
- Estructura del tema normal: gancho (0-3 s) → contexto (hasta ~15 s) → 3-4 datos o giros, cada uno
  con su escena → remate sorprendente → cierre "Sígueme en ElRorey".
- Antes de grabar, cuenta las palabras del guion: si son menos de 190, agrega otro dato verificado.
- Cambia de escena o de elemento visual cada 4-6 s para que el minuto no se sienta lento.
- La música de fondo debe durar todo el video.

### Comprobaciones obligatorias
1. Después de generar el audio: suma la duración. Si narración + cierre < 62 s, no renderices:
   agrega contenido, genera solo el audio nuevo con la misma voz y vuelve a medir.
2. Antes de subir a GitHub/Buffer: mide el MP4 final con
   `ffprobe -v error -show_entries format=duration -of csv=p=0 VIDEO.mp4`.
   Si da menos de 62.0 o más de 90, NO lo subas ni lo programes: corrige y vuelve a renderizar.
   Revisa también que voz y música lleguen hasta el final.
3. En historial.md anota también la duración en segundos de cada video.
4. En el mensaje final a Oscar, di la duración final de cada video.
