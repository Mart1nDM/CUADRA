# Quadra

Delivery local para Marcos Juárez, Leones y General Roca (Córdoba).

| Carpeta | Qué es |
|---|---|
| `landing/` | Landing de preinscripción (HTML estático, sin build). Es lo único que se publica. |
| `supabase/` | Esquema de la base (`schema.sql`) y función de correo de confirmación (`functions/confirmar`). |
| `marca/` | Logos, íconos y tipografía. |

Para probar la landing en local: `python -m http.server 8000 -d landing` y abrir http://localhost:8000.
