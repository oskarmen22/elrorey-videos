"""Compositor del estilo 3D juguete (híbrido). Arma el video final con:
fondos 3D fijos + movimiento de cámara, clips 3D animados (12 fps), personajes recortados que rebotan,
títulos en tarjeta, subtítulos karaoke (caja negra, palabra en amarillo), marca @ElRorey y el audio de edge-tts.

Uso: python3 componer.py plan.json
plan.json:
{ "audio": "mix.wav", "timeline": "timeline.json", "guion": "guion.json", "salida": "video.mp4",
  "escenas": [ { "desde": 0.0,                      # segundo donde empieza (opcional: si no, inicio de la escena i del guion)
                 "fondo": "bg0.png",                # imagen fija 1080x1920 o mayor
                 "clip": "frames/f%03d.png", "clip_n": 48, "clip_fps": 12, "clip_modo": "ida_vuelta",  # opcional
                 "cam": {"zoom": [1.0, 1.1], "x": [0, 0], "y": [0, -40]},
                 "sprites": [{"png": "p.png", "x": 540, "y": 1300, "alto": 600, "anim": "rebote", "t0": 0.3}],
                 "titulos": [{"texto": "1882 · MADRID", "t0": 0.2, "t1": 99, "y": 300, "fondo": "#F2B84B", "color": "#2A2320", "tam": 90}] } ] }
Muñecos de Gemini en "sprites": {"personaje": "carpeta o png", "x": 540, "y": 1330, "alto": 620} (ver gemini_personajes.py).
Los tiempos t0/t1 de sprites y títulos son relativos al inicio de la escena.
"""
import json, math, subprocess, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import gemini_personajes
W, H, FPS = 1080, 1920, 30
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
def F(n): return ImageFont.truetype(FB, n)
def outback(x, c=1.7):
    x = max(0.0, min(1.0, x)); return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, k): return a + (b - a) * k
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

plan = json.load(open(sys.argv[1])); base = os.path.dirname(os.path.abspath(sys.argv[1]))
P = lambda p: p if os.path.isabs(p) else os.path.join(base, p)
TL = json.load(open(P(plan['timeline']))); G = json.load(open(P(plan['guion'])))
TOTAL = TL['total']; starts = [s['start'] for s in TL['segs']]
esc = plan['escenas']
for i, e in enumerate(esc):
    if 'desde' not in e: e['desde'] = starts[i] - 0.15 if i else 0.0
for i, e in enumerate(esc): e['hasta'] = esc[i + 1]['desde'] if i + 1 < len(esc) else TOTAL
# subtítulos (bloques de máx. 5 palabras, cortando en la puntuación)
SUBS = []
for i, s in enumerate(TL['segs']):
    toks = G[i].split(); ws = s['words']; blk = []
    for k, (tok, w) in enumerate(zip(toks, ws)):
        blk.append((tok, w[0], w[0] + w[1]))
        if len(blk) >= 5 or tok[-1] in ',.?!:;' or k == len(toks) - 1: SUBS.append(blk); blk = []
SUBS = [(b, b[0][1] - 0.05, min((SUBS[j + 1][0][1] if j + 1 < len(SUBS) else TOTAL) - 0.02, b[-1][2] + 0.6)) for j, b in enumerate(SUBS)]
# carga de imágenes
cache = {}
def img(p):
    if p not in cache: cache[p] = Image.open(P(p)).convert('RGBA')
    return cache[p]
def fondo_de(e, tl):
    if 'clip' in e:
        n = e.get('clip_n'); fps = e.get('clip_fps', 12); k = int(tl * fps)
        if e.get('clip_modo', 'ida_vuelta') == 'ida_vuelta': per = 2 * n - 2; k %= per; k = k if k < n else per - k
        else: k %= n
        return img(e['clip'] % k)
    return img(e['fondo'])
def camara(im, e, u):
    c = e.get('cam', {}); z = lerp(*c.get('zoom', [1.0, 1.06]), ease(u)); dx = lerp(*c.get('x', [0, 0]), ease(u)); dy = lerp(*c.get('y', [0, 0]), ease(u))
    iw, ih = im.size; k = max(W / iw, H / ih) * z
    cw, ch = W / k, H / k; cx = iw / 2 + dx / k; cy = ih / 2 + dy / k
    cx = min(max(cx, cw / 2), iw - cw / 2); cy = min(max(cy, ch / 2), ih - ch / 2)
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return im.resize((W, H), Image.BICUBIC, box=box)
def sprite(fr, s, tl):
    t0 = s.get('t0', 0); a = tl - t0
    if a < 0 or tl > s.get('t1', 1e9): return
    im = img(s['png']); alto = s.get('alto', 600); k = alto / im.size[1]
    sx = sy = 1.0; y = s['y']; x = s['x']; rot = 0
    anim = s.get('anim', 'pop'); pop = outback(a / 0.35)
    if anim == 'rebote':
        ph = (a * s.get('vel', 2.2)) % 1.0; h = abs(math.sin(ph * math.pi)); y -= h * s.get('amp', 60)
        sq = max(0, 1 - ph * 6) + max(0, (ph - 0.85) * 6); sx = 1 + 0.12 * sq; sy = 1 - 0.12 * sq
    elif anim == 'flota': y += math.sin(a * 2) * 15; rot = math.sin(a * 1.5) * 3
    elif anim == 'risa': sy = 1 + 0.04 * math.sin(a * 18); sx = 2 - sy; rot = math.sin(a * 9) * 2.5
    sc = k * (pop if anim != 'entra' else 1)
    if anim == 'entra': x = lerp(s.get('x0', -300), x, outback(a / 0.6))
    w = max(1, int(im.size[0] * sc * sx)); h = max(1, int(im.size[1] * sc * sy))
    r = im.resize((w, h), Image.BICUBIC)
    if rot: r = r.rotate(rot, Image.BICUBIC, expand=True)
    fr.alpha_composite(r, (int(x - r.size[0] / 2), int(y - r.size[1])))
def titulo(fr, t, tl):
    t0 = t.get('t0', 0); a = tl - t0
    if a < 0 or tl > t.get('t1', 1e9): return
    s = outback(a / 0.3); tam = t.get('tam', 90); f = F(tam)
    l, tp, r, b = f.getbbox(t['texto']); tw, th = r - l, b - tp
    pad = int(tam * 0.4); card = Image.new('RGBA', (tw + 2 * pad, th + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle([6, 10, card.size[0] - 1, card.size[1] - 1], radius=int(tam * 0.3), fill=(0, 0, 0, 90))
    d.rounded_rectangle([0, 0, card.size[0] - 7, card.size[1] - 11], radius=int(tam * 0.3), fill=t.get('fondo', '#F6F0E2'))
    d.text((pad - 3 - l, pad - 5 - tp), t['texto'], font=f, fill=t.get('color', '#2A2320'))
    card = card.rotate(t.get('rot', -2), Image.BICUBIC, expand=True)
    card = card.resize((max(1, int(card.size[0] * s)), max(1, int(card.size[1] * s))), Image.BICUBIC)
    fr.alpha_composite(card, (int(t.get('x', W / 2) - card.size[0] / 2), int(t.get('y', 300) - card.size[1] / 2)))
FS = F(58)
def subtitulos(fr, t):
    for blk, a0, a1 in SUBS:
        if a0 <= t < a1:
            d = ImageDraw.Draw(fr); sp = FS.getlength(' '); ws = [FS.getlength(w) for w, _, _ in blk]; tw = sum(ws) + sp * (len(blk) - 1)
            f = FS if tw <= 960 else F(int(58 * 960 / tw)); ws = [f.getlength(w) for w, _, _ in blk]; sp = f.getlength(' '); tw = sum(ws) + sp * (len(blk) - 1)
            y = 1420; x = W / 2 - tw / 2; d.rounded_rectangle([x - 30, y - 50, x + tw + 30, y + 50], 30, fill=(0, 0, 0, 210))
            cur = max([k for k, (_, w0, _) in enumerate(blk) if t >= w0] or [0])
            for k, (w, _, _) in enumerate(blk): d.text((x, y), w, font=f, fill='#FFD84A' if k == cur else '#FFFFFF', anchor='lm'); x += ws[k] + sp
            return
WM = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dw = ImageDraw.Draw(WM)
dw.text((W - 40, 60), '@ElRorey', font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 34), fill=(255, 255, 255, 153), anchor='ra')
SH = WM.split()[3].filter(ImageFilter.GaussianBlur(4)); SHI = Image.new('RGBA', (W, H), (0, 0, 0, 0)); SHI.putalpha(SH.point(lambda v: v * 0.8))
def cuadro(t):
    i = max(k for k, e in enumerate(esc) if t >= e['desde'] or k == 0); e = esc[i]; tl = t - e['desde']; u = tl / max(0.1, e['hasta'] - e['desde'])
    fr = camara(fondo_de(e, tl), e, u).convert('RGBA')
    for s in e.get('sprites', []): gemini_personajes.pega(fr, s, tl, base) if 'personaje' in s else sprite(fr, s, tl)
    for ti in e.get('titulos', []): titulo(fr, ti, tl)
    if i > 0 and tl < 0.18: fr = Image.blend(fr, Image.new('RGBA', (W, H), (255, 255, 255, 255)), (1 - tl / 0.18) * 0.7)  # destello en el corte
    subtitulos(fr, t); fr.alpha_composite(SHI); fr.alpha_composite(WM)
    return fr.convert('RGB')
if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[2] == 'cuadros':
        for t in map(float, sys.argv[3:]): cuadro(t).save(os.path.join(base, f'chk_{t:05.1f}.png'))
        sys.exit()
    N = int(TOTAL * FPS) + 1; out = P(plan['salida'])
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', P(plan['audio']),
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '22', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for k in range(N): p.stdin.write(cuadro(k / FPS).tobytes())
    p.stdin.close(); p.wait(); print('listo', out)
