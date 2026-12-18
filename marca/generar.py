"""Arma todos los SVG del logo de Quadra a partir de los trazos vectorizados (fuente/trazos-logo.json).
Uso:  python generar.py fuente/trazos-logo.json archivos fuente/simbolos-web.html
Sin dependencias. Los PNG se exportan desde los SVG (Inkscape, Figma, o pedíselo a Claude).
Colores, márgenes del ícono y proporciones del logo horizontal/vertical: editalos acá abajo."""
import json, sys, os
T = json.load(open(sys.argv[1]))
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
BER, MOS, CRE, TIN = "#3A1846", "#F4B42A", "#FFF4E2", "#1D1022"

iso, full = T["iso"], T["full"]
# --- isotipo: Q + punto (de la imagen 1, más detalle) ---
cx, cy, r = iso["dot"]
PAD = 12
ix0, iy0 = iso["qbox"][0] - PAD, iso["qbox"][1] - PAD
ix1 = max(iso["qbox"][2], cx + r) + PAD; iy1 = max(iso["qbox"][3], cy + r) + PAD
IW, IH = ix1 - ix0, iy1 - iy0
def iso_g(q, dot, x, y, h):
    s = h / IH
    return (f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.6f}) translate({-ix0} {-iy0})">'
            f'<path fill="{q}" d="{iso["q"]}"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{dot}"/></g>')
# --- palabra "Quadra" (de la imagen 2) ---
wx0, wy0, wx1, wy1 = full["wbox"]; WW, WH = wx1 - wx0, wy1 - wy0
def word_g(fill, x, y, h):
    s = h / WH
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({s:.6f}) translate({-wx0} {-wy0})"><path fill="{fill}" d="{full["word"]}"/></g>'

def svg(w, h, body, bg=None, rx=0):
    fondo = f'<rect width="{w}" height="{h}" rx="{rx}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:g}" height="{h:g}" viewBox="0 0 {w:g} {h:g}">{fondo}{body}</svg>\n'

def guardar(nombre, contenido):
    open(os.path.join(OUT, nombre), "w", encoding="utf-8").write(contenido)

# Isotipo suelto (sin fondo): alto 100
ih = 100; iw = IW * ih / IH
guardar("isotipo.svg", svg(iw, ih, iso_g(CRE, MOS, 0, 0, ih)))
guardar("isotipo-berenjena.svg", svg(iw, ih, iso_g(BER, MOS, 0, 0, ih)))

# Ícono cuadrado: fondo berenjena, isotipo centrado (Q centrada, el punto sobresale a la derecha)
def icono(lado, margen, rx):
    h = lado * (1 - 2 * margen) * IH / max(IW, IH)
    w = IW * h / IH
    return svg(lado, lado, iso_g(CRE, MOS, (lado - w) / 2, (lado - h) / 2, h), bg=BER, rx=rx)
guardar("icono-app.svg", icono(512, 0.16, 0))
guardar("icono-maskable.svg", icono(512, 0.26, 0))
guardar("favicon.svg", icono(64, 0.10, 14))

# Logo horizontal: isotipo + palabra
def horizontal(q, dot, word, bg=None):
    H = 120; m = 24
    hq = H - 2 * m; wq = IW * hq / IH
    hw = hq * 0.62; ww = WW * hw / WH
    gap = hq * 0.22
    W = m + wq + gap + ww + m
    body = iso_g(q, dot, m, m, hq) + word_g(word, m + wq + gap, m + (hq - hw) / 2 + hq * 0.04, hw)
    return svg(W, H, body, bg=bg, rx=16 if bg else 0)
for nombre, bg, q, dot in [("crema", CRE, BER, MOS), ("berenjena", BER, CRE, MOS), ("mostaza", MOS, BER, CRE)]:
    guardar(f"logo-{nombre}.svg", horizontal(q, dot, q, bg))
    guardar(f"logo-{nombre}-transparente.svg", horizontal(q, dot, q))

# Logo vertical (como la imagen original): isotipo arriba, palabra abajo
def vertical(q, dot, word, bg=None):
    W = 1000; hq = 420; wq = IW * hq / IH
    ww = 640; hw = WH * ww / WW
    gap = 70; H = 140 + hq + gap + hw + 140
    body = iso_g(q, dot, (W - wq) / 2 + hq * 0.06, 140, hq) + word_g(word, (W - ww) / 2, 140 + hq + gap, hw)
    return svg(W, H, body, bg=bg)
guardar("logo-vertical-berenjena.svg", vertical(CRE, MOS, CRE, BER))
guardar("logo-vertical-crema.svg", vertical(BER, MOS, BER, CRE))

# Símbolos para la web (currentColor = color del texto donde se usa)
sym = (f'<symbol id="logo-q" viewBox="{ix0} {iy0} {IW:.1f} {IH:.1f}"><path fill="currentColor" d="{iso["q"]}"/>'
       f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="#F4B42A"/></symbol>\n'
       f' <symbol id="logo-palabra" viewBox="{wx0} {wy0} {WW} {WH}"><path fill="currentColor" d="{full["word"]}"/></symbol>')
open(os.path.join(sys.argv[3]), "w", encoding="utf-8").write(sym)
print(f"isotipo {IW:.0f}x{IH:.0f} (proporción {IW/IH:.3f}) · palabra {WW}x{WH} (proporción {WW/WH:.3f})")
print(os.listdir(OUT))
