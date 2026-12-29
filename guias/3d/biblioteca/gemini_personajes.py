"""Personajes de Gemini para los videos: recorta los GIF y pega los muñecos encima del escenario.

1) Sacar los cuadros sin fondo de un GIF:   python3 gemini_personajes.py "inventor (animado).gif" inventor
2) En plan.json, dentro de "sprites" (componer.py llama a pega):
     {"personaje": "inventor", "x": 540, "y": 1330, "alto": 620}
   "personaje": carpeta con los cuadros del GIF (se anima solo) o un PNG sin fondo (respira y se mece).
   "alto": alto del muñeco en pantalla. x: su centro. y: el piso, donde apoya los pies.
   Opcionales: t0, t1, "anim" (respira, quieto, rebote, flota, risa, entra), x0 (desde dónde entra),
   "espejo": true, "sombra": false (si vuela), "cuadros_fps": 10, "modo": "corrido" (si no, va y regresa).
"""
import glob
import math
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageSequence

def _crece(m):
    r = m.copy()
    r[1:] |= m[:-1]
    r[:-1] |= m[1:]
    r[:, 1:] |= m[:, :-1]
    r[:, :-1] |= m[:, 1:]
    return r


def _llena(semilla, libre):
    """Extiende la semilla por todo lo que esta conectado en 'libre' (por tramos, muy rapido)."""
    h, w = libre.shape
    fila = np.cumsum(~libre, 1) + np.arange(h)[:, None] * (w + 1)
    col = np.cumsum(~libre, 0) + np.arange(w)[None] * (h + 1)
    r = semilla & libre
    antes = -1
    while r.sum() != antes:
        antes = r.sum()
        for tramo in (fila, col):
            r = (np.bincount(tramo.ravel(), r.ravel()) > 0)[tramo] & libre
    return r


def _liso(m, n):
    """Pixeles cuyo cuadro de (2n+1) alrededor cumple m completo."""
    for _ in range(n):
        m = ~_crece(~m)
    return m


def _fondo(rgb):
    """Superficie suave (degradado) ajustada a las orillas de la imagen."""
    h, w, _ = rgb.shape
    y, x = np.mgrid[0:h, 0:w]
    y, x = y / h - 0.5, x / w - 0.5
    base = np.stack([np.ones_like(x), x, y, x * x, y * y, x * y], -1)
    orilla = np.zeros((h, w), bool)
    orilla[: h // 20], orilla[-h // 20:] = True, True
    orilla[:, : w // 6], orilla[:, -w // 6:] = True, True
    usa = orilla.copy()
    for _ in range(3):  # descarta lo que no sea fondo (una mano o confeti en la orilla)
        coef, *_r = np.linalg.lstsq(base[usa][::7], rgb[usa][::7], rcond=None)
        modelo = base @ coef
        usa = orilla & (np.abs(rgb - modelo).max(-1) < 22)
    return modelo


def recorta(rgb, tol=20):
    """rgb uint8 (alto, ancho, 3) -> rgba uint8."""
    f = rgb.astype(np.float32)
    b = _fondo(f)
    d = np.abs(f - b).max(-1)
    igual = d < tol
    color = (b.max(-1) - b.min(-1)).mean() > 25  # fondo con color (verde o azul), no gris
    if color:  # la sombra del piso es el mismo color mas oscuro
        k = (f * b).sum(-1) / (b * b).sum(-1)
        igual |= (np.abs(f - k[..., None] * b).max(-1) < 9) & (k > 0.55) & (k < 1.2)
    else:  # fondo gris: la sombra solo se busca en el piso, para no borrar canas ni ropa gris
        gris = f.max(-1) - f.min(-1) < 14
        luz = f.mean(-1) / b.mean(-1)
        piso = np.arange(len(f))[:, None] > len(f) * 0.72
        igual |= _crece(_liso(gris & (luz > 0.6) & (luz < 1.25) & piso, 1))
    orilla = np.zeros(igual.shape, bool)
    orilla[0], orilla[-1], orilla[:, 0], orilla[:, -1] = True, True, True, True
    afuera = _llena(orilla, igual)
    if color:  # huecos encerrados, por ejemplo entre el brazo y el cuerpo
        afuera |= d < tol * 0.5
    else:  # en gris, solo huecos lisos y con espacio
        hueco = gris & (d < tol)
        afuera |= _llena(_liso(hueco, 6), hueco)  # mas chico podria ser el blanco de un ojo
    dentro = np.pad(~afuera, 2).astype(np.int32)  # quita puntitos sueltos del ruido del GIF
    vecinos = sum(np.roll(dentro, (i, j), (0, 1)) for i in range(-2, 3) for j in range(-2, 3))
    afuera |= vecinos[2:-2, 2:-2] < 9
    borde = _crece(_crece(afuera)) & ~afuera
    a = np.where(afuera, 0.0, 1.0)
    a[borde] = np.clip(d[borde] / (tol * 3), 0.15, 1)
    aa = np.maximum(a, 0.15)[..., None]
    limpio = np.where(borde[..., None], (f - (1 - aa) * b) / aa, f)  # quita el tinte del fondo
    return np.dstack([np.clip(limpio, 0, 255), a * 255]).astype(np.uint8)


_listos = {}


def _carga(ruta, alto):
    """Cuadros recortados al muñeco (misma caja para todos, así no brinca) y ya del tamaño de pantalla."""
    if (ruta, alto) not in _listos:
        fotos = sorted(glob.glob(os.path.join(ruta, "*.png"))) if os.path.isdir(ruta) else [ruta]
        ims = [Image.open(f).convert("RGBA") for f in fotos]
        g = max(1, ims[0].width // 320)  # se mide en chico para no contar puntitos sueltos
        cajas = [im.getchannel("A").reduce(g).point(lambda v: 255 if v > 50 else 0).getbbox() for im in ims]
        cajas = np.array([c for c in cajas if c])
        x0, y0 = (cajas[:, :2].min(0) - 1) * g
        x1, y1 = (cajas[:, 2:].max(0) + 1) * g
        caja = (max(0, int(x0)), max(0, int(y0)), min(ims[0].width, int(x1)), min(ims[0].height, int(y1)))
        k = alto / (caja[3] - caja[1])
        tam = (max(1, round((caja[2] - caja[0]) * k)), alto)
        _listos[ruta, alto] = [im.crop(caja).resize(tam, Image.LANCZOS) for im in ims]
    return _listos[ruta, alto]


def _encima(fr, im, x, y):
    """Pega aunque una parte quede fuera de la pantalla."""
    x, y = int(x), int(y)
    a, b = max(0, -x), max(0, -y)
    c, d = min(im.width, fr.width - x), min(im.height, fr.height - y)
    if c > a and d > b:
        fr.alpha_composite(im.crop((a, b, c, d)), (x + a, y + b))


def _rebasa(x, c=1.7):
    x = max(0.0, min(1.0, x))
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def pega(fr, s, tl, base=""):
    """Dibuja en el cuadro fr (RGBA) el personaje s en el segundo tl de la escena."""
    a = tl - s.get("t0", 0)
    if a < 0 or tl > s.get("t1", 1e9):
        return
    cuadros = _carga(os.path.join(base, s["personaje"]), int(s.get("alto", 620)))
    n, j = len(cuadros), 0
    if n > 1:
        j = int(a * s.get("cuadros_fps", 10))
        j = j % n if s.get("modo") == "corrido" else min(j % (2 * n - 2), 2 * n - 2 - j % (2 * n - 2))
    im = ImageOps.mirror(cuadros[j]) if s.get("espejo") else cuadros[j]
    anim = s.get("anim", "quieto" if n > 1 else "respira")
    x, piso, sube, rot, sx, sy = s["x"], s["y"], 0.0, 0.0, 1.0, 1.0
    if anim == "respira":
        sy = 1 + 0.015 * math.sin(a * 3)
        sx, rot = 2 - sy, math.sin(a * 1.3) * 1.2
    elif anim == "rebote":
        ph = (a * s.get("vel", 1.6)) % 1.0
        sube = math.sin(ph * math.pi) * s.get("amp", 50)
        q = max(0, 1 - ph * 6) + max(0, (ph - 0.85) * 6)
        sx, sy = 1 + 0.08 * q, 1 - 0.08 * q
    elif anim == "flota":
        sube, rot = 30 + math.sin(a * 2) * 15, math.sin(a * 1.5) * 3
    elif anim == "risa":
        sy = 1 + 0.03 * math.sin(a * 18)
        sx, rot = 2 - sy, math.sin(a * 9) * 2
    entra = 1.0
    if anim == "entra":
        x = s.get("x0", -300) + (x - s.get("x0", -300)) * _rebasa(a / 0.6)
    else:
        entra = max(0.02, _rebasa(a / 0.35))
    w, h = max(1, round(im.width * entra * sx)), max(1, round(im.height * entra * sy))
    if s.get("sombra", True):
        sw, sh = int(w * 0.72), max(8, int(w * 0.13))
        m = sh
        som = Image.new("L", (sw + 2 * m, sh + 2 * m), 0)
        ImageDraw.Draw(som).ellipse([m, m, m + sw, m + sh], fill=int(120 * max(0.4, 1 - sube / 200)))
        capa = Image.new("RGBA", som.size, (20, 12, 8, 0))
        capa.putalpha(som.filter(ImageFilter.GaussianBlur(sh * 0.4)))
        _encima(fr, capa, x - capa.width / 2, piso - sh * 0.25 - capa.height / 2)
    r = im if (w, h) == im.size else im.resize((w, h), Image.BICUBIC)
    if rot:  # gira apoyado en los pies
        lado = Image.new("RGBA", (w + h // 4, h), (0, 0, 0, 0))
        lado.paste(r, (h // 8, 0))
        r = lado.rotate(rot, Image.BICUBIC, center=(lado.width / 2, h))
    _encima(fr, r, x - r.width / 2, piso - sube - h)


if __name__ == "__main__":
    salida = Path(sys.argv[2])
    salida.mkdir(parents=True, exist_ok=True)
    with Image.open(sys.argv[1]) as gif:
        cuadros = [np.asarray(c.convert("RGB")) for c in ImageSequence.Iterator(gif)]
    for i, rgb in enumerate(cuadros):
        Image.fromarray(recorta(rgb)).save(salida / f"{i:03d}.png")
    print(len(cuadros), "cuadros en", salida)
