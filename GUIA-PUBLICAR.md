# Cuadra · guía para publicar la landing en cuadra.com.ar

Carpetas:
- `landing/` → lo que se sube al hosting (index.html, config.js, íconos) + `schema.sql` y la función de mail.
- `marca/` → logos, íconos y la fuente Gabarito.

Hoy la página ya funciona abriendo `landing/index.html` (modo demo: guarda en tu navegador).
Seguí los pasos en orden. Cada uno termina con un ✅ para saber que salió bien.

---

## Paso 1 · Supabase (la base de datos)

1. Entrá a https://supabase.com → **Start your project** → creá cuenta (con GitHub o correo).
2. **New project**:
   - Nombre: `cuadra`
   - Database password: inventá una larga y guardala.
   - Region: **South America (São Paulo)**.
3. Esperá 1–2 minutos a que se cree.
4. Menú izquierdo → **SQL Editor** → **New query**. Abrí `landing/schema.sql`, copiá todo, pegalo y tocá **Run**.

✅ En **Table Editor** tenés que ver las tablas `preinscripciones`, `comentarios` y `admins`.

## Paso 2 · Tu usuario para el panel

1. **Authentication → Users → Add user → Create new user**: tu correo + una contraseña. Marcá "Auto confirm user".
2. Volvé al **SQL Editor** y corré (con tu correo):
   ```sql
   insert into public.admins (user_id) select id from auth.users where email = 'TU_CORREO';
   ```
3. **Authentication → Sign In / Providers** → desactivá **Allow new users to sign up** → Save.

✅ La tabla `admins` tiene una fila.

## Paso 3 · Conectar la página con Supabase (config.js)

1. **Project Settings → API Keys** (o el botón **Connect** arriba).
2. Copiá la **Project URL** (`https://xxxx.supabase.co`) y la clave **publishable** (`sb_publishable_...`) o la **anon** (legacy). **Nunca** la `service_role` / `secret`.
3. Abrí `landing/config.js` y completá:
   ```js
   supabaseUrl: "https://xxxx.supabase.co",
   supabaseAnonKey: "sb_publishable_...",
   ```

✅ Abrí `landing/index.html`, hacé una preinscripción de prueba y fijate que aparezca en **Table Editor → preinscripciones**.
Entrá a `index.html#panel` con tu usuario del paso 2 y la tenés que ver ahí.

## Paso 4 · Dominio cuadra.com.ar

1. Entrá a https://nic.ar con tu **clave fiscal de ARCA (ex AFIP), nivel 2 o más**.
2. Buscá `cuadra.com.ar`. Si está libre, registralo y pagá el arancel anual.
3. Todavía no toques las DNS: las cargamos en el paso 5.

✅ El dominio figura en "Mis dominios" de NIC.

## Paso 5 · Publicar (Netlify, lo más simple)

1. Entrá a https://app.netlify.com/drop, creá cuenta y **arrastrá la carpeta `landing`**. En segundos te da una dirección tipo `algo.netlify.app`.
   (Para actualizar después: Site → Deploys → arrastrás la carpeta de nuevo.)
2. **Domain management → Add a domain** → `cuadra.com.ar` → elegí **Netlify DNS**. Te va a dar 4 servidores (`dns1.p0x.nsone.net`, etc.).
3. En **nic.ar → tu dominio → Delegaciones**, cargá esos 4 servidores.
4. La propagación tarda de minutos a 24 h. Netlify activa HTTPS solo.

✅ `https://cuadra.com.ar` abre la landing con el candado.

## Paso 6 · Correo de confirmación (Resend)

**6a. Resend**
1. https://resend.com → creá cuenta → **Domains → Add domain** → `cuadra.com.ar`.
2. Resend te muestra registros DNS (MX, TXT de SPF y DKIM). Cargalos en **Netlify → Domains → cuadra.com.ar → DNS records**.
3. Tocá **Verify** en Resend (puede tardar un rato).
4. **API Keys → Create API key** (permiso "Sending access"). Copiala, se muestra una sola vez.

**6b. La función en Supabase (sin instalar nada)**
1. Supabase → **Edge Functions → Deploy a new function → Via Editor**.
2. Nombre: `confirmar`. Borrá el código de ejemplo y pegá el de `landing/supabase/functions/confirmar/index.ts` → **Deploy**.
3. En la función → **Details / Settings** → desactivá **Verify JWT** (o "Enforce JWT verification") → Save. Es necesario porque el link del mail se abre sin sesión.
4. **Edge Functions → Secrets** → agregá:
   - `RESEND_API_KEY` = la key de Resend
   - `WEBHOOK_SECRET` = una clave larga inventada (ej. 40 letras y números al azar)
   - `SITE_URL` = `https://cuadra.com.ar`
   - `MAIL_FROM` = `Cuadra <hola@cuadra.com.ar>`

**6c. El disparador**
1. **Database → Webhooks → Create a new hook** (si pide, "Enable webhooks").
2. Tabla `preinscripciones`, evento **Insert**, tipo **Supabase Edge Functions** → `confirmar`, método POST.
3. **HTTP Headers → Add header**: `x-webhook-secret` = el mismo valor que pusiste en WEBHOOK_SECRET.

✅ Hacé una preinscripción con tu correo: te llega el mail, tocás el botón y en el panel figura como **verificado**.

---

## Antes de difundirla

- Política de privacidad (Ley 25.326). Consultá con contador/abogado si hay que inscribir la base en la AAIP.
- Un WhatsApp o correo de contacto visible en el pie.
- Probá en el celular: los tres formularios y los comentarios.
