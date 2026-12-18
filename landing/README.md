# Cuadra · landing de preinscripción

Página estática (sin build) con:

- La landing no muestra comisiones, envíos ni pagos: eso se comunica a los seleccionados.
- Formularios de preinscripción para **comercios**, **repartidores** y **vecinos** (pestañas, validación, anti-spam y consentimiento de datos).
- Sección propia de **comentarios** con puntaje: se publican después de aprobarlos en el panel.
- **Panel** en `#panel` (por ejemplo `cuadra.com.ar/#panel`): totales, avance hacia la meta del piloto (10 comercios y 20 repartidores, editable en `config.js`), gráficos por día, localidad, rubro, vehículo, opciones especiales, disponibilidad de repartidores por día y franja, interés en el piloto y lo que quieren pedir los vecinos. Tabla con búsqueda, estados (nuevo, contactado, seleccionado, descartado), notas internas, botón de WhatsApp y exportación CSV.

## Archivos

| Archivo | Qué es |
|---|---|
| `index.html` | Landing + panel |
| `config.js` | URL y clave pública de Supabase, metas del piloto |
| `schema.sql` | Tablas y reglas de seguridad (RLS) para Supabase |
| `supabase/functions/confirmar/index.ts` | Envía el correo de confirmación y verifica el enlace |

## Publicarla en cuadra.com.ar

1. **Supabase**: creá un proyecto (región São Paulo, la más cercana). En *SQL Editor* pegá y corré `schema.sql`.
2. **Tu usuario del panel**: en *Authentication → Users* creá tu usuario con correo y contraseña. Después corré la última línea de `schema.sql` con tu correo para hacerte admin. En *Authentication → Sign In / Providers* desactivá "Allow new users to sign up", así nadie más puede crearse cuenta.
3. **config.js**: copiá *Project URL* y la clave *anon / publishable* (Project Settings → API). Nunca la `service_role`.
4. **Hosting**: subí la carpeta a Vercel, Netlify o Cloudflare Pages (arrastrar la carpeta alcanza, no hay build).
5. **Correo de confirmación** (cada preinscripto recibe un mail con un botón para confirmar su correo):
   - Creá una cuenta en Resend (resend.com), verificá el dominio `cuadra.com.ar` y copiá la API key.
   - Con la CLI de Supabase: `supabase functions deploy confirmar --no-verify-jwt` y
     `supabase secrets set RESEND_API_KEY=... WEBHOOK_SECRET=<una clave larga inventada> SITE_URL=https://cuadra.com.ar MAIL_FROM="Cuadra <hola@cuadra.com.ar>"`.
   - En *Database → Webhooks* creá uno para INSERT en `preinscripciones`, tipo *Supabase Edge Function* → `confirmar`, con el header `x-webhook-secret` igual a tu WEBHOOK_SECRET.
   - El panel marca "verificado" a quien tocó el botón.
6. **Dominio**: registrá `cuadra.com.ar` en NIC Argentina (nic.ar) si todavía está libre, y apuntá sus DNS al hosting.

Sin Supabase configurado, la página funciona igual en modo demo (guarda en el navegador) o en la vista previa de Claude.

## Pendientes antes de difundirla

- Política de privacidad propia (Ley 25.326 de Protección de Datos Personales). Consultar con el contador o abogado si corresponde inscribir la base ante la AAIP.
- Un WhatsApp o correo de contacto visible en el pie.
- Cuando exista el login (cuadra.com.ar/login), limitar los comentarios a cuentas verificadas.
