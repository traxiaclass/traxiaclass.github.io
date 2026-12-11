# Activar cuentas y compras (Supabase + Apps Script)

1. supabase.com > New project (plan gratis). SQL Editor > pega `supabase/schema.sql` > Run (se puede repetir sin error).
2. Project Settings > API: copia *Project URL* y *anon public* en `assets/config.js` > `supabase: { url, anonKey }`.
   (Tu Yape y titular ya salen de `config.js`; si tu Plin es otro número, completa `plin`.)
3. Authentication > Providers: Email activo. Google: crea credenciales OAuth en Google Cloud con URI de redirección
   `https://TU-PROYECTO.supabase.co/auth/v1/callback` y pega Client ID/Secret en Supabase.
4. Authentication > URL Configuration: Site URL `https://traxiaclass.github.io` y Redirect URLs `https://traxiaclass.github.io/cuenta/**`.
5. Entra una vez en `/cuenta/` y vuelve al SQL Editor: `update profiles set is_admin = true where email = 'TU_CORREO';`
6. Carga clases en Table Editor > `lessons` (course_id, title, video_url, position). Slugs de tus programas actuales: `video-ia`, `web-ia`.
7. Opcional: `apps-script-pedidos.gs` envía correos y anota ventas en una hoja (pasos en su cabecera y en el README del esqueleto anterior).
   Es un script distinto de `apps-script-leads.gs` (el de contactos): crea otro proyecto de Apps Script.

Precios: el servidor cobra el precio de la tabla `courses`/`packs`, no el de `config.js`. Si cambias el precio de lanzamiento
en `config.js`, cambia también la columna `price` en Supabase.
