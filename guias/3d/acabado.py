"""Brochazos, polvo en la luz, tarjeta final y coro propio.

acabado.py carpeta_cuadros salida.mp4 ["línea 1 de la tarjeta" "línea 2" ...]

Pide cuadros PNG de 1080x1920 a 12 por segundo.
"""
import glob
import os
import shutil
import subprocess
import sys
import tempfile
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFont

cuadros, salida = sys.argv[1:3]
TARJETA = sys.argv[3:] or ["Para los que nos", "enseñaron a trabajar"]
FPS, SR = 12, 48000
files = sorted(glob.glob(f"{cuadros}/*.png"))
N = len(files)
COLA = 30  # cuadros de la tarjeta final
DUR = (N + COLA) / FPS
W, H = 1080, 1920
rng = np.random.default_rng(3)
TMP = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(salida)))

# ---------- brochazos ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
ang = np.radians(62)
largo = xx * np.cos(ang) + yy * np.sin(ang)  # dirección en que corre el pincel
ancho = -xx * np.sin(ang) + yy * np.cos(ang)
largo = (largo - largo.min()) / np.ptp(largo)


def rayas(paso, amp):
    """Orilla de cerdas: cada franja del pincel llega a distinta distancia."""
    n = int(np.ptp(ancho) / paso) + 3
    v = rng.uniform(-amp, amp, n)
    pos = (ancho - ancho.min()) / paso
    i = pos.astype(np.int32)
    k = pos - i
    return v[i] * (1 - k) + v[i + 1] * k


borde = rayas(230, 0.085) + rayas(60, 0.022) + rayas(8, 0.009)
grano = rayas(11, 1.0)
campo = largo + borde
LO, HI = float(campo.min()), float(campo.max())


def pincel(img, k, color_fondo, revela=True):
    """k de 0 a 1. revela=True: el brochazo destapa `img`; False: la tapa."""
    frente = LO - 0.02 + k * (HI - LO + 0.30)
    pintura = np.clip(1.0 - (campo - frente) / 0.02, 0, 1) if not revela else np.clip((campo - frente) / 0.008, 0, 1)
    a = np.asarray(img, np.float32)
    fondo = np.array(color_fondo, np.float32)
    naranja = np.array((232, 122, 34), np.float32) + grano[..., None] * np.array((22, 18, 10), np.float32)
    if revela:
        tapa = pintura[..., None]
        banda = (np.clip((campo - frente) / 0.008, 0, 1) * np.clip((frente + 0.16 - campo) / 0.008, 0, 1))[..., None]
        out = a * (1 - tapa) + fondo * tapa
    else:
        tapa = pintura[..., None]
        banda = (np.clip((campo - frente + 0.16) / 0.008, 0, 1) * tapa[..., 0])[..., None]
        out = a * (1 - tapa) + fondo * tapa
    out = out * (1 - banda) + naranja * banda
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


# ---------- polvo ----------
P = 90
px = rng.uniform(80, 1000, P)
py = rng.uniform(150, 1400, P)
pr = rng.uniform(1.2, 3.6, P)
pa = rng.uniform(30, 120, P)
fase = rng.uniform(0, 6.28, P)


def polvo(img, t):
    capa = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    for i in range(P):
        x = px[i] + 26 * np.sin(t * 0.5 + fase[i]) + 7 * t
        y = py[i] - 11 * t * (0.4 + pr[i] / 4) + 10 * np.sin(t * 0.8 + 2 * fase[i])
        cerca = max(0.0, 1 - ((x - 330) ** 2 + (y - 620) ** 2) ** 0.5 / 850)  # brilla junto a la lámpara
        a = int(pa[i] * cerca * (0.65 + 0.35 * np.sin(t * 2 + fase[i])))
        if a > 4:
            d.ellipse((x - pr[i], y - pr[i], x + pr[i], y + pr[i]), fill=(255, 214, 150, a))
    return Image.alpha_composite(img.convert("RGBA"), capa).convert("RGB")


# ---------- cuadros ----------
FN = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
marca, frase, firma = ImageFont.truetype(FB, 40), ImageFont.truetype(FN, 62), ImageFont.truetype(FB, 46)
NEGRO = (12, 8, 8)
final_escena = None
for i, f in enumerate(files):
    im = polvo(Image.open(f).convert("RGB"), i / FPS)
    final_escena = im
    if i < 15:
        im = pincel(im, (i / 15) ** 1.3, (20, 10, 8), revela=True)
    im = im.convert("RGBA")
    capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(capa).text((1040, 1850), "@ElRorey", font=marca, anchor="rm", fill=(255, 226, 190, 170), stroke_width=3, stroke_fill=(20, 10, 8, 170))
    Image.alpha_composite(im, capa).convert("RGB").save(f"{TMP}/{i:04d}.png")

tarjeta = Image.new("RGB", (W, H), NEGRO)
for j in range(COLA):
    if j < 10:
        im = pincel(final_escena, ((j + 1) / 10) ** 1.1, NEGRO, revela=False)
    else:
        k = min(1.0, (j - 9) / 9)
        im = tarjeta.copy()
        d = ImageDraw.Draw(im)
        for n, texto in enumerate(TARJETA):
            d.text((540, 860 + n * 96), texto, font=frase, anchor="mm", fill=tuple(int(12 + (c - 12) * k) for c in (240, 222, 196)))
        d.text((540, 1120), "@ElRorey", font=firma, anchor="mm", fill=tuple(int(12 + (c - 12) * k) for c in (232, 122, 34)))
    im.save(f"{TMP}/{N + j:04d}.png")

# ---------- sonido: coro sin palabras hecho aquí ----------
t = np.arange(int(DUR * SR)) / SR
L = len(t)


def nota(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def voz(freq, ini, fin):
    out = np.zeros(L)
    a, b = int(ini * SR), min(L, int((fin + 0.9) * SR))
    x = np.arange(b - a) / SR
    env = np.clip(x / 0.9, 0, 1) ** 1.5 * np.clip((fin + 0.9 - ini - x) / 1.1, 0, 1)
    for _ in range(5):  # cinco cantantes, cada quien un poco distinto
        f = freq * (1 + rng.uniform(-0.004, 0.004))
        vib = 1 + 0.006 * np.sin(2 * np.pi * rng.uniform(4.6, 5.8) * x + rng.uniform(0, 6.28)) * np.clip((x - 0.4) / 0.8, 0, 1)
        ph = 2 * np.pi * np.cumsum(f * vib) / SR + rng.uniform(0, 6.28)
        s = np.zeros_like(x)
        for h in range(1, 22):
            if h * f > 5000:
                break
            s += np.sin(h * ph) / h ** 1.15
        out[a:b] += s * env
    return out


coro = np.zeros(L)
for ini, fin, notas, gan in [(0.0, 2.6, (45, 57, 64, 72), 0.8), (2.6, 5.0, (41, 57, 65, 69), 0.9), (5.0, 7.2, (48, 55, 64, 76), 1.0),
                             (7.2, 8.8, (40, 56, 64, 71), 0.95), (8.8, DUR - 0.9, (45, 57, 64, 72), 0.85)]:
    for m in notas:
        coro += voz(nota(m), ini, fin) * gan


def filtra(x, curva):
    return np.fft.irfft(np.fft.rfft(x, 2 ** 20) * curva, 2 ** 20)[:L]


fr = np.fft.rfftfreq(2 ** 20, 1 / SR)
vocal = sum(g * np.exp(-((fr - f) / bw) ** 2) for f, bw, g in ((650, 260, 1.0), (1080, 220, 0.55), (2650, 320, 0.18), (220, 200, 0.55)))
coro = filtra(coro, vocal + 0.02)
# eco de iglesia
n_rev = int(2.4 * SR)
ir = rng.standard_normal(n_rev) * np.exp(-np.arange(n_rev) / SR / 0.55)
ir /= np.sqrt(np.sum(ir ** 2))
mojado = np.fft.irfft(np.fft.rfft(coro, 2 ** 20) * np.fft.rfft(ir, 2 ** 20), 2 ** 20)[:L]
mezcla = 0.55 * coro / np.max(np.abs(coro)) + 0.55 * mojado / np.max(np.abs(mojado))


def roce(cuando, dur, gan):
    """Sonido del brochazo."""
    n = int(dur * SR)
    x = np.arange(n) / n
    r = rng.standard_normal(n)
    r = r - np.convolve(r, np.ones(24) / 24, mode="same")
    r = np.convolve(r, np.ones(5) / 5, mode="same")
    a = int(cuando * SR)
    mezcla[a:a + n] += r * np.sin(np.pi * x) ** 2 * gan


roce(0.02, 1.15, 0.22)
roce(N / FPS - 0.02, 0.85, 0.24)
mezcla += 0.004 * np.sin(2 * np.pi * 120 * t) * (t < N / FPS)  # zumbido de la lámpara
mezcla *= np.clip(t / 0.05, 0, 1) * np.clip((DUR - t) / 0.7, 0, 1)
mezcla *= 0.82 / np.max(np.abs(mezcla))
with wave.open(f"{TMP}/s.wav", "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((mezcla * 32767).astype(np.int16).tobytes())

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{TMP}/%04d.png", "-i", f"{TMP}/s.wav",
                "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-r", "24",
                "-af", "loudnorm=I=-16:TP=-1.5", "-ar", str(SR), "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", salida], check=True)
shutil.rmtree(TMP)
print("LISTO", salida, N + COLA, "cuadros")
