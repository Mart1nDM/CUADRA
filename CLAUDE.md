# Cuadra · instrucciones para Claude

Leé esto al empezar cada sesión. Resume lo que ya se habló y decidió con Martín, y qué sigue.

## Con quién trabajás

- El dueño del proyecto es **Martín**. Llamalo así y hablale **en español rioplatense** (vos, tenés, hacé).
- No es desarrollador de tiempo completo: explicá los pasos de forma concreta (dónde hacer clic, qué copiar), uno por vez, y decile cómo darse cuenta de que salió bien.
- Antes de algo que no se puede deshacer (borrar datos, tocar producción, mandar mails reales, pagar), preguntale.

## Qué es Cuadra

PWA de delivery de comida para **Marcos Juárez, Leones y General Roca** (Córdoba). Conecta clientes, comercios y repartidores en un mismo pedido.

- Especificación completa (SRS): https://claude.ai/artifact/PKiZFvMSA6TuuBjruJTz85
- Documento de liquidaciones para el contador: https://claude.ai/artifact/XSfFwfeSonTfe91NwSPoU5
- Brand board: https://claude.ai/artifact/9kUXuomamKhUaFpRo6BnAn

### Plan de lanzamiento

| Etapa | Cuándo | Qué pasa |
|---|---|---|
| Preinscripción | **Ahora** (dic 2026) | Landing que junta comercios, repartidores y vecinos interesados, con panel de métricas |
| Selección | Con los datos de la landing | 5–10 comercios y 10–20 repartidores, dados de alta a mano por el staff |
| Piloto | 2.ª quincena de enero 2027 | 1–2 semanas con datos reales |
| Versión 1.0 | Después del piloto | Registro abierto |

### Decisiones tomadas (no re-discutir salvo que Martín lo pida)

- Un pedido = un comercio. Pago en **efectivo o transferencia** al recibir (Mercado Pago queda para fase 2).
- Envío: **precio fijo por localidad**, sin zonas ni barrios: Marcos Juárez $2.000, Leones $1.800, General Roca $1.500. 90 % repartidor, 10 % Cuadra.
- Comisión: **0 % en el piloto**, después 8 % sobre productos por un período promocional. Plan único.
- El comercio tiene 3 min para aceptar. Búsqueda de repartidor desde 500 m, +500 m por minuto, hasta 3 km.
- Dos códigos por pedido: **retiro** (en el local) y **entrega** (lo da el cliente).
- Cuenta corriente con **liquidación semanal** (lunes 12:00 a lunes 11:59:59, hora Argentina). Saldos = suma de movimientos inmutables, montos en centavos (bigint).
- Verificación de identidad de clientes con servicio externo (propuesto: Didit). Solo cuentas verificadas reseñan.
- Mapas: Google Maps Platform.
- **Stack de la app**: Next.js + TypeScript, Supabase (Postgres, Auth, Storage, RLS, pg_cron), Tailwind + shadcn/ui, Vercel.
- La landing **no muestra comisiones, envíos ni pagos**: eso se comunica a los seleccionados.

## Marca

- Colores: berenjena `#3A1846` · mostaza `#F4B42A` · crema `#FFF4E2` · tinta `#1D1022`.
- Fuentes: **Gabarito** (títulos y logo, en minúscula) y **Figtree** (texto).
- Modo claro (morado + crema) por defecto, modo oscuro (morado más oscuro); mostaza siempre como acento, nunca texto mostaza sobre crema.
- Archivos en `marca/` (logos, favicons, íconos PWA, fuente, `generar.py`). Ver `marca/LEEME.md`.

## Estructura de esta carpeta

```
CUADRA/
├── CLAUDE.md              ← este archivo
├── GUIA-PUBLICAR.md       ← pasos para publicar la landing (para Martín)
├── .env.example           ← qué claves existen (copiar a .env, que NO se sube)
├── landing/               ← sitio estático, sin build: se sube tal cual al hosting
│   ├── index.html         ← landing + panel (cuadra.com.ar/#panel)
│   ├── config.js          ← URL y clave PUBLICABLE de Supabase, metas del piloto
│   ├── schema.sql         ← tablas + RLS (correr una vez en Supabase)
│   ├── supabase/functions/confirmar/index.ts  ← mail de confirmación vía Resend
│   └── favicon.*, apple-touch-icon.png, logo-berenjena.png
└── marca/                 ← kit de marca
```

Más adelante la app Next.js va en su propia carpeta (por ejemplo `app/`), no mezclada con `landing/`.

## Claves y secretos

- `landing/config.js` lleva la URL y la clave **publishable/anon** de Supabase. Son públicas por diseño (la seguridad la da RLS), así que sí se suben al repo.
- Todo lo demás va en `.env`, que **está en `.gitignore`**. `.env.example` lista los nombres sin valores.
- Los secretos de la función de mail (`RESEND_API_KEY`, `WEBHOOK_SECRET`, `SITE_URL`, `MAIL_FROM`) se cargan en **Supabase → Edge Functions → Secrets**. El `.env` local es solo para tener una copia y para la CLI.
- **Nunca** pongas la `service_role` / secret key de Supabase en `config.js` ni en código del navegador, ni la escribas en el chat o en commits.

## Estado actual (actualizar al avanzar)

- [x] Landing, schema, función de mail y marca listos en esta carpeta (17/12/2026).
- [x] Íconos de marca y metadatos para compartir agregados a `landing/index.html`.
- [ ] Repo en GitHub creado y conectado (Martín lo está creando).
- [ ] Paso 1: proyecto Supabase "cuadra" (región São Paulo) + correr `schema.sql`.
- [ ] Paso 2: usuario admin del panel + desactivar registro abierto.
- [ ] Paso 3: completar `landing/config.js` y probar una preinscripción.
- [ ] Paso 4: registrar `cuadra.com.ar` en nic.ar (clave fiscal ARCA nivel 2).
- [ ] Paso 5: publicar en Netlify o Vercel y apuntar DNS. Si se conecta el repo de GitHub, configurar la carpeta publicada como `landing`.
- [ ] Paso 6: Resend (verificar dominio) + Edge Function `confirmar` (Verify JWT apagado) + secrets + Database Webhook con header `x-webhook-secret`.
- [ ] Antes de difundir: política de privacidad (Ley 25.326, consultar AAIP), contacto visible en el pie, prueba en celular.

Detalle de cada paso: `GUIA-PUBLICAR.md`.

## Cómo trabajar acá

- La landing es HTML + JS sin build. Para probar, abrir `landing/index.html` (modo demo sin Supabase) o servir la carpeta: `python -m http.server 8000 -d landing`.
- Si cambiás `schema.sql`, que siga siendo re-ejecutable (`if not exists`, `drop policy if exists`).
- Textos de la web en español rioplatense, cortos y claros.
- Commits y push solo cuando Martín lo pida.
