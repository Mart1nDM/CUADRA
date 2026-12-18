"""Vectoriza el logo de Quadra a partir de las imágenes originales (crema = Q y palabra, mostaza = punto).
Uso:  python vectorizar.py originales/isotipo-q-original.jpg originales/logo-quadra-original.jpg fuente/trazos-logo.json
Requiere: pip install pillow numpy potracer
Solo hace falta correrlo si cambia el dibujo del logo (imágenes nuevas en originales/)."""
import sys, json
import numpy as np
from PIL import Image, ImageFilter
import potrace

def mascaras(path, escala):
    im = Image.open(path).convert("RGB")
    if escala != 1:
        im = im.resize((im.width * escala, im.height * escala), Image.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(1.2 * escala))
    a = np.asarray(im).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    crema = (r > 180) & (g > 170) & (b > 140) & (r - b < 70)
    mostaza = (r > 170) & (g > 120) & (g < 215) & (b < 120) & (r - b > 100)
    return crema, mostaza, im.size

def trazar(mask):
    bm = potrace.Bitmap(~mask)  # potracer traza lo oscuro: le paso la forma en "negro"
    pl = bm.trace(turdsize=50, turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,
                  alphamax=1.0, opticurve=True, opttolerance=0.25)
    f = lambda p: f"{p.x:.1f} {p.y:.1f}"
    d = []
    for c in pl:
        d.append("M" + f(c.start_point))
        for s in c.segments:
            if s.is_corner:
                d.append("L" + f(s.c) + "L" + f(s.end_point))
            else:
                d.append("C" + f(s.c1) + " " + f(s.c2) + " " + f(s.end_point))
        d.append("Z")
    return "".join(d)

def circulo(mask):
    ys, xs = np.nonzero(mask)
    return float(xs.mean()), float(ys.mean()), float(np.sqrt(len(xs) / np.pi))

def bbox(mask):
    ys, xs = np.nonzero(mask)
    return [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]

out = {}
# 1) isotipo solo (Q + punto)
c, m, size = mascaras(sys.argv[1], 2)
out["iso"] = dict(q=trazar(c), dot=circulo(m), qbox=bbox(c), size=size)
# 2) logo completo: separar Q (arriba) de la palabra (abajo) por la franja vacía entre ambos
c2, m2, size2 = mascaras(sys.argv[2], 1)
filas = c2.any(axis=1)
ys = np.nonzero(filas)[0]
huecos = [y for y in range(ys.min(), ys.max()) if not filas[y]]
corte = int(np.median(huecos)) if huecos else size2[1] // 2
qmask = c2.copy(); qmask[corte:] = False
wmask = c2.copy(); wmask[:corte] = False
out["full"] = dict(q=trazar(qmask), word=trazar(wmask), dot=circulo(m2), qbox=bbox(qmask), wbox=bbox(wmask), size=size2, corte=corte)
json.dump(out, open(sys.argv[3], "w"))
print("iso qbox", out["iso"]["qbox"], "dot", [round(v, 1) for v in out["iso"]["dot"]], "size", size)
print("full corte", corte, "qbox", out["full"]["qbox"], "wbox", out["full"]["wbox"], "dot", [round(v, 1) for v in out["full"]["dot"]])
print("largo de trazos:", len(out["iso"]["q"]), len(out["full"]["q"]), len(out["full"]["word"]))
