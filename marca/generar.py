#!/usr/bin/env python3
"""Genera logo, favicon e íconos de Cuadra.
Uso: python3 generar.py RUTA_A_Gabarito-Black.ttf CARPETA_SALIDA
Requiere: pip install cairosvg fonttools pillow
Para cambiar colores o formas, editá la sección CONFIG y volvé a correrlo."""
import sys, os, io
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen
import cairosvg
from PIL import Image

# ---------------- CONFIG ----------------
BERENJENA = "#3A1846"; MOSTAZA = "#F4B42A"; CREMA = "#FFF4E2"; TINTA = "#1D1022"
PALABRA = "cuadra"
# Isotipo en una grilla de 40x40: cuadra (cuadrado), manzana interior (borde) y pedido (punto)
CUADRA = dict(x=2, y=2, lado=36, radio=10)
MANZANA = dict(x=9, y=9, lado=17, radio=5, grosor=3.2, opacidad=0.9)
PEDIDO = dict(cx=29, cy=29, r=6.5)
ICONO_ALTO = 48; LETRA = 44; SEPARACION = 10; MARGEN = 8
# ----------------------------------------

def isotipo(fondo, linea, punto, s=1.0, dx=0, dy=0, cuadra=True):
    c, m, p = CUADRA, MANZANA, PEDIDO
    g = f'<g transform="translate({dx} {dy}) scale({s})">'
    if cuadra:
        g += f'<rect x="{c["x"]}" y="{c["y"]}" width="{c["lado"]}" height="{c["lado"]}" rx="{c["radio"]}" fill="{fondo}"/>'
    g += (f'<rect x="{m["x"]}" y="{m["y"]}" width="{m["lado"]}" height="{m["lado"]}" rx="{m["radio"]}" fill="none" '
          f'stroke="{linea}" stroke-width="{m["grosor"]}" opacity="{m["opacidad"]}"/>'
          f'<circle cx="{p["cx"]}" cy="{p["cy"]}" r="{p["r"]}" fill="{punto}"/></g>')
    return g

def svg(w, h, body, bg=None, rx=0):
    fondo = f'<rect width="{w}" height="{h}" rx="{rx}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{fondo}{body}</svg>\n'

def palabra_en_trazos(font, texto, tam):
    gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font['head'].unitsPerEm
    k = tam / upm; x = 0; partes = []; bp = BoundsPen(gs)
    for ch in texto:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, 0)))
        gs[g].draw(TransformPen(bp, (k, 0, 0, -k, x, 0)))
        partes.append(pen.getCommands())
        x += font['hmtx'][g][0] * k
    return " ".join(partes), bp.bounds, x  # bounds: xmin,ymin,xmax,ymax (y hacia abajo)

def main(ttf, out):
    os.makedirs(out, exist_ok=True)
    font = TTFont(ttf)
    d, (x0, y0, x1, y1), avance = palabra_en_trazos(font, PALABRA, LETRA)
    s = ICONO_ALTO / 40
    ink_h = y1 - y0
    H = ICONO_ALTO + 2 * MARGEN
    base = MARGEN + ICONO_ALTO / 2 - (y0 + ink_h / 2)  # centra la palabra con el ícono
    tx = MARGEN + ICONO_ALTO + SEPARACION - x0
    W = round(tx + x1 + MARGEN)
    variantes = {
        "berenjena": (BERENJENA, CREMA, MOSTAZA, BERENJENA, CREMA),  # fondo, texto, cuadra, manzana, punto
        "crema":     (CREMA, BERENJENA, BERENJENA, CREMA, MOSTAZA),
        "mostaza":   (MOSTAZA, TINTA, BERENJENA, CREMA, CREMA),
    }
    for n, (bg, txt, cu, ma, pu) in variantes.items():
        body = isotipo(cu, ma, pu, s, MARGEN, MARGEN) + f'<path transform="translate({tx} {base})" fill="{txt}" d="{d}"/>'
        for con_fondo in (True, False):
            nombre = f"logo-{n}" + ("" if con_fondo else "-transparente")
            contenido = svg(W, H, body, bg if con_fondo else None, 12 if con_fondo else 0)
            open(f"{out}/{nombre}.svg", "w").write(contenido)
            cairosvg.svg2png(bytestring=contenido.encode(), write_to=f"{out}/{nombre}.png", output_width=W * 8)
        # versión editable con texto vivo (requiere la fuente Gabarito instalada)
        if n == "crema":
            editable = svg(W, H, isotipo(cu, ma, pu, s, MARGEN, MARGEN) +
                f'<text x="{MARGEN + ICONO_ALTO + SEPARACION}" y="{base:.2f}" font-family="Gabarito" font-weight="900" '
                f'font-size="{LETRA}" fill="{txt}">{PALABRA}</text>', bg, 12)
            open(f"{out}/logo-EDITABLE-texto-vivo.svg", "w").write(editable)

    # Isotipo suelto (40x40, esquinas transparentes)
    iso = svg(40, 40, isotipo(BERENJENA, CREMA, MOSTAZA))
    open(f"{out}/isotipo.svg", "w").write(iso)
    cairosvg.svg2png(bytestring=iso.encode(), write_to=f"{out}/isotipo-1024.png", output_width=1024)

    # Favicon: mismo isotipo. SVG para navegadores modernos + ICO 16/32/48 + PNG 32
    open(f"{out}/favicon.svg", "w").write(iso)
    png = lambda svgtxt, px: Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svgtxt.encode(), output_width=px)))
    png(iso, 32).save(f"{out}/favicon-32.png")
    png(iso, 256).save(f"{out}/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])

    # Ícono de app: fondo berenjena a sangre, la manzana y el punto centrados en la zona segura
    def app_svg(px, zona):
        # centra el conjunto manzana+punto (ocupa de x=7.4 a 35.5 en la grilla)
        k = px * zona / 28.1; c = (7.4 + 35.5) / 2
        return svg(px, px, isotipo(None, CREMA, MOSTAZA, k, px/2 - c*k, px/2 - c*k, cuadra=False), BERENJENA)
    icono = app_svg(512, 0.62)
    open(f"{out}/icono-app.svg", "w").write(icono)
    for px in (192, 512):
        cairosvg.svg2png(bytestring=app_svg(px, 0.62).encode(), write_to=f"{out}/icon-{px}.png")
    cairosvg.svg2png(bytestring=app_svg(512, 0.5).encode(), write_to=f"{out}/icon-maskable-512.png")
    cairosvg.svg2png(bytestring=app_svg(180, 0.62).encode(), write_to=f"{out}/apple-touch-icon.png")
    print("Listo:", sorted(os.listdir(out)))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
