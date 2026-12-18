# Marca Cuadra: logo, favicon e ícono

Todo sale del concepto del [brand board](https://claude.ai/artifact/9kUXuomamKhUaFpRo6BnAn): una **cuadra** (cuadrado redondeado), la **manzana** vista desde arriba (borde interior) y el **pedido** doblando la esquina (punto).

Colores: berenjena `#3A1846` · mostaza `#F4B42A` · crema `#FFF4E2` · tinta `#1D1022`. Letra del logo: **Gabarito Black (900)**, en minúscula.

## Qué hay en `archivos/`

| Archivo | Para qué |
|---|---|
| `logo-crema.svg/.png` | Logo principal sobre fondo claro |
| `logo-berenjena.svg/.png` | Sobre fondo oscuro (barra superior, modo oscuro) |
| `logo-mostaza.svg/.png` | Cajas, calcos, stickers |
| `logo-*-transparente.svg/.png` | Igual, sin fondo, para poner sobre fotos o colores propios |
| `isotipo.svg`, `isotipo-1024.png` | Solo el símbolo (avatar de Instagram, WhatsApp) |
| `favicon.svg`, `favicon.ico`, `favicon-32.png` | Pestaña del navegador |
| `icono-app.svg`, `icon-192.png`, `icon-512.png` | Ícono de la PWA / app |
| `icon-maskable-512.png` | Android (el sistema recorta en círculo o gota; tiene más margen) |
| `apple-touch-icon.png` | iPhone, "Agregar a inicio" (180 px) |
| `logo-EDITABLE-texto-vivo.svg` | El logo con la palabra como texto, para cambiarla fácil |

Los SVG de logo tienen la palabra **convertida a trazos**: se ven igual en cualquier compu, aunque no tenga la fuente.

## Cómo usarlos en la web (Next.js)

Copiá los archivos a `public/` y en el `<head>`:

```html
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#3A1846">
```

Y en `manifest.webmanifest`:

```json
{ "name": "Cuadra", "short_name": "Cuadra", "theme_color": "#3A1846", "background_color": "#FFF4E2",
  "display": "standalone", "start_url": "/",
  "icons": [
    { "src": "/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "/icon-512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ] }
```

## Cómo editarlo

**Opción A: a mano, con un programa de diseño (lo más fácil).**
1. Instalá la fuente: doble clic en `fuente/Gabarito-Black.ttf` → Instalar (o bajala de Google Fonts, es gratis).
2. Abrí `archivos/logo-EDITABLE-texto-vivo.svg` en **Figma** (arrastrás el archivo), **Inkscape** (gratis) o Illustrator. Cada pieza es una capa: el cuadrado, el borde interior, el punto y el texto.
3. Cambiá colores, radios o la palabra. Antes de exportar, convertí el texto a contornos (Figma: *Outline stroke / Flatten*; Inkscape: *Trayecto → Objeto a trayecto*), así no depende de la fuente.
4. Exportá SVG y PNG. Para íconos, exportá cuadrados de 512, 192 y 180 px con fondo berenjena lleno (el teléfono redondea las esquinas solo).

**Opción B: regenerar todo con el script (rápido si solo cambiás colores o medidas).**
1. Instalá Python 3 y luego: `pip install cairosvg fonttools pillow`
2. Abrí `generar.py` y cambiá la sección `CONFIG` (colores, la palabra, tamaño del cuadrado, grosor del borde, posición y tamaño del punto).
3. Corré: `python3 generar.py fuente/Gabarito-Black.ttf archivos` y se rearman los 23 archivos de una.

**Opción C: pedímelo.** Decime qué querés cambiar ("el punto más grande", "probá con la C como símbolo", "otra letra") y te armo las variantes.

## Reglas para no romper la marca
- Dejá alrededor del logo un aire de al menos la mitad del alto del símbolo.
- No achiques el logo completo a menos de 100 px de ancho; por debajo, usá solo el isotipo.
- La mostaza es acento: nunca la palabra en mostaza sobre crema (no se lee).
