# Marca Quadra: logo, favicon e íconos

Logo: una **Q cuadrada** crema con la cola que dobla la esquina y un **punto mostaza** (el pedido llegando), y la palabra **Quadra**.
Las imágenes originales están en `originales/`. Todo lo de `archivos/` sale de ellas, pasadas a vector: se ve nítido en cualquier tamaño.

Colores: berenjena `#3A1846` · mostaza `#F4B42A` · crema `#FFF4E2` · tinta `#1D1022`.
La palabra del logo es un dibujo (no hace falta instalar ninguna fuente). Los títulos de la web siguen en **Gabarito** y el texto en **Figtree**.

## Qué hay en `archivos/`

| Archivo | Para qué |
|---|---|
| `logo-berenjena.svg/.png` | Logo horizontal crema sobre berenjena (fondo oscuro, la barra de la web) |
| `logo-crema.svg/.png` | Logo horizontal berenjena sobre crema (fondo claro) |
| `logo-mostaza.svg/.png` | Sobre mostaza (cajas, calcos, stickers); el punto pasa a crema |
| `logo-*-transparente.svg/.png` | Igual, sin fondo, para poner sobre fotos o colores propios |
| `logo-vertical-berenjena.svg/.png`, `logo-vertical-crema.svg/.png` | Q arriba y la palabra abajo, como el original (posteos, flyers) |
| `isotipo.svg`, `isotipo-transparente.png` | Solo la Q con el punto, en crema, sin fondo |
| `isotipo-berenjena.svg`, `isotipo-berenjena-transparente.png` | Solo la Q en berenjena, para fondos claros |
| `isotipo-1024.png` | Q sobre berenjena, cuadrado: foto de perfil de Instagram y WhatsApp |
| `favicon.svg`, `favicon.ico`, `favicon-32.png` | Pestaña del navegador |
| `icono-app.svg`, `icon-192.png`, `icon-512.png` | Ícono de la PWA / app |
| `icono-maskable.svg`, `icon-maskable-512.png` | Android (el sistema recorta en círculo o gota; tiene más margen) |
| `apple-touch-icon.png` | iPhone, "Agregar a inicio" (180 px) |

## Cómo se regenera

- `vectorizar.py`: pasa las imágenes de `originales/` a trazos (`fuente/trazos-logo.json`). Solo si cambia el dibujo.
- `generar.py`: arma todos los SVG de `archivos/` y los símbolos para la web (`fuente/simbolos-web.html`). Ahí se cambian colores, márgenes de los íconos y proporciones de los logos.
- Los PNG se exportan desde los SVG (Inkscape, Figma, o pedíselo a Claude).
- En la web (`landing/index.html`) el logo son dos símbolos, `logo-q` y `logo-palabra`: para cambiar el logo se cambian solo esos dos.

## Reglas para no romper la marca

- Dejá alrededor del logo un aire de al menos la mitad del alto de la Q.
- No achiques el logo horizontal a menos de 110 px de ancho; por debajo, usá solo la Q.
- La mostaza es acento: nunca la palabra en mostaza sobre crema (no se lee).
- El punto va siempre en mostaza, salvo sobre fondo mostaza (ahí va crema).
