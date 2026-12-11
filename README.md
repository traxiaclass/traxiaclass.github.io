# Trax IA Class — sitio web (v8)

Sitio estático de 20 páginas (lógica de la v6 + estilo oscuro de la v4), sin dependencias, organizado por áreas (ver `docs/ESTRUCTURA.md`).
Para verlo abierto con doble clic usa `index.html`. Se sube a GitHub Pages, Cloudflare Pages o Netlify.

## Lo que editas normalmente: `assets/config.js`
WhatsApp, correo, precios, enlace de pago (`checkout.programa`), guía descargable (`guiaUrl`), videos públicos y webs de ejemplo.
**Este archivo es público: no pongas enlaces de videos de pago.**

## Regenerar páginas
Textos en `_build/pages_*.py`. Después de editar: `python3 _build/build_pages.py`.

## Antes de publicar
- Configura `leadsEndpoint` (ver `apps-script-leads.gs`): sin eso, el registro de la masterclass abre WhatsApp en vez de guardar el contacto.
- Temario del curso de web: es un borrador mío, ajústalo a lo que realmente enseñarás. El precio está "por definir".
- Confirma devoluciones y que las páginas legales las revise alguien con criterio legal.
- Con dominio: completa `SITE_URL` en `_build/lib.py` para generar sitemap.xml.
- Tu foto: `assets/eliot.jpg` y vuelve a generar.

## Novedades de la v7
- Piel visual de la v4 (oscuro violeta, vidrio, Space Grotesk + Plus Jakarta Sans). Sin fondo de universo.
- **Curso de páginas web con IA ya habilitado como producto de pago** (antes: lista de espera). Precio provisional en `config.js` → `precios.web` (S/ 129 / US$ 49): **cámbialo por el real**.
- **Pack video + web** (`precios.pack`) con ahorro calculado solo.
- Pago por producto: `checkout.programa`, `checkout.web`, `checkout.pack`.
- Oferta de lanzamiento honesta (`lanzamiento.hasta`, `lanzamiento.cupos`): solo aparece si la configuras; no hay cuentas regresivas falsas.
- Más rutas a la compra: masterclass, minicurso, "¿Y ahora qué?", hub de la Academia e inicio llevan a los programas con precio; barra de compra fija en móvil en las páginas de venta.
- Temario del curso de web: borrador mío, ajústalo a lo que realmente enseñarás.

## Novedades de la v8 (patrones de plataforma de clases)
- **Catálogo** (`/academia/clases/`) con filtros por tema, nivel y precio; carruseles de pósters en el inicio.
- **Explorar** (menú grande), **buscador** (tecla `/` o Ctrl/⌘ + K; índice en `assets/search-index.js`, se genera solo) y **Mi lista** (marcador en cada clase; se guarda en el navegador del alumno).
- **Tu ruta**: lista de avance con barra de progreso en Acceso alumnos.
- Páginas de clase con pestañas fijas al bajar, bloque de instructor y "Qué incluye".
- Aviso superior con precios de lanzamiento (se puede cerrar).
- Foto del instructor: pon `assets/eliot.jpg` y vuelve a generar con `python3 _build/build_pages.py`.

## Novedades de la v9
- **Precios nuevos** (en `assets/config.js` → `precios`): programa de video US$ 29 primeros alumnos (luego 39) · curso de páginas web US$ 20 primeros alumnos (luego 25) · pack US$ 39 (luego 49). Soles estimados a ~3.45 por dólar (S/ 99 / 69 / 135 para primeros alumnos; S/ 135 / 85 / 169 regular). El precio regular aparece tachado. Para terminar la oferta pon `lanzamiento.activa: false` (o una fecha en `hasta`) y todo el sitio pasa al precio regular.
- **CTA bajo el video** en Masterclass y Minicurso: lleva al programa de video y al curso de web con sus precios.
- **Bordes laterales**: cuadrícula de puntos, regla con marcas y un pulso lento (solo en pantallas anchas; respeta "reducir movimiento").
- **Ritmo más compacto**: menos espacio entre secciones, fondos que se funden en lugar de cortes duros, portadas más bajas.
- Los precios de **Servicios** (US$ 40 – 80 para páginas de presencia, etc.) no se tocaron.

## Novedades de la v10 (cuentas, compras y cursos especializados)
- **Cuentas con Supabase**: `/cuenta/` (login Google/correo), `panel`, `comprar`, `curso` y `admin`, con el mismo diseño del sitio. Lógica en `assets/cuenta.js`; base de datos en `supabase/schema.sql`; pasos en `supabase/LEEME-SUPABASE.md`.
- Los botones "Reservar mi cupo" y "Quiero el pack" ahora llevan a la compra con cuenta (pedido, Yape/Plin, comprobante). Si `config.js > supabase` está vacío, esas páginas ofrecen WhatsApp, así que el sitio sigue funcionando.
- **Cursos especializados** (`/academia/especializados/`), con comparación de mercado y packs. La lista vive en `_build/pages_cuenta.py` y debe coincidir con `supabase/schema.sql`.
- "Acceso alumnos" del menú ahora entra a `/cuenta/`. La página `academia/alumnos/` se conserva (Mi lista y Tu ruta).
- `apps-script-pedidos.gs`: avisos por correo y hoja de ventas. `apps-script-leads.gs` (contactos) no se tocó.
- Slogan en el pie de página y en la página de especializados.
