"""Páginas de cuenta (login, panel, compra, curso, admin) y catálogo de cursos especializados.
La lógica vive en assets/cuenta.js; la base de datos en supabase/schema.sql.
CATALOGO debe coincidir con los cursos del schema.sql (mismos slugs y precios)."""
from lib import *

# slug, línea, título, descripción, precio en soles
CATALOGO = [
    ('base-prompts-personajes', 'base', 'Prompts y consistencia de personajes', 'La base de todo el video: fichas de personaje, prompts y control de ambientes.', 39),
    ('video-ia', 'video', 'Programa: Genera videos con IA', 'Programa estrella: 8 módulos + 2 extras, de la idea al video publicado.', 99),
    ('video-pelicula', 'video', 'Video con IA: película hiperrealista', 'Una historia larga con personajes y escenarios consistentes.', 79),
    ('video-anime', 'video', 'Video con IA: anime e historieta', 'Estilo anime con Google Flow Labs y personajes propios.', 69),
    ('video-empresa', 'video', 'Video con IA: para una empresa', 'Videos institucionales y de producto.', 69),
    ('video-marketing', 'video', 'Video con IA: campaña de marketing', 'Anuncios cortos y piezas para redes.', 69),
    ('video-voz-audio', 'video', 'Voz y audio: EdgeTTS y ElevenLabs', 'Narración, voces y mejora de calidad local.', 39),
    ('web-ia', 'web', 'Curso: Crea páginas web con IA', '8 módulos para publicar una página real.', 69),
    ('web-landing', 'web', 'Web con IA: landing para vender', 'Una página que convierte, publicada y lista.', 49),
    ('web-negocio-local', 'web', 'Web con IA: negocio local con WhatsApp', 'Web para tu negocio con botón de contacto directo.', 49),
    ('web-excel', 'web', 'Web con IA: formularios y hojas de cálculo', 'Envía los datos de tu web a Excel o Google Sheets.', 39),
    ('web-agente', 'web', 'Web con IA: agente de atención', 'Agrega un agente que responde preguntas en tu web.', 69),
    ('excel-drive-ia', 'excel', 'Excel y Google Drive con IA', 'Automatiza reportes, formularios y archivos de tu negocio.', 49),
]
LINEAS = [('base', 'Tronco común', 'Empieza aquí si vas a hacer video.'), ('video', 'Video con IA', 'Un curso por tipo de proyecto: elige el tuyo.'),
          ('web', 'Páginas web con IA', 'De una landing a un negocio local con WhatsApp.'), ('excel', 'Excel y Drive con IA', 'Ordena y automatiza tu trabajo diario.')]
PACKS = [('pack-video-web', 'Pack: video + páginas web', 'El programa de video y el curso de web.', 135, lambda c: c[0] in ('video-ia', 'web-ia')),
         ('pack-video', 'Pack Creador de Video', 'Tronco común y todos los cursos de video.', 249, lambda c: c[1] in ('base', 'video')),
         ('pack-web', 'Pack Creador Web', 'Todos los cursos de páginas web con IA.', 149, lambda c: c[1] == 'web'),
         ('pack-todo', 'Pack Todo Trax', 'Todos los cursos de pago, hoy y los que vengan.', 349, lambda c: True)]
PAGE = {'video-ia': '/academia/video-ia/', 'web-ia': '/academia/web-ia/'}


def card(c):
    slug, _, title, desc, price = c
    href = '/cuenta/comprar/?t=course&amp;s=%s' % slug
    more = '<a class="link" href="%s">Ver el temario →</a>' % PAGE[slug] if slug in PAGE else ''
    return ('<div class="card"><span class="badge paid">Pago único</span><h3>%s</h3><p>%s</p>%s<div class="price"><span class="amt">S/ %d</span></div>'
            '<a class="btn gold push" href="%s">Comprar</a></div>') % (title, desc, more, price, href)


def especializados():
    secs = ''
    for key, name, sub in LINEAS:
        cs = [c for c in CATALOGO if c[1] == key]
        secs += section(head(name, sub) + '<div class="grid-3">' + ''.join(card(c) for c in cs) + '</div>', alt=(key in ('video', 'excel')))
    pk = ''
    for slug, name, desc, price, f in PACKS:
        suelto = sum(c[4] for c in CATALOGO if f(c))
        pk += ('<div class="plan%s"><span class="badge paid">Pack</span><h3>%s</h3><p class="muted">%s</p><div class="price"><span class="amt">S/ %d</span>'
               '<span class="per">suelto: S/ %d · ahorras S/ %d</span></div><a class="btn gold push" href="/cuenta/comprar/?t=pack&amp;s=%s">Quiero el pack</a></div>'
               ) % (' featured' if slug == 'pack-todo' else '', name, desc, price, suelto, suelto - price, slug)
    rows = [('Landing page hecha por una agencia en Perú', 'S/ 800 – 4,000', 'Curso de landing: <b>S/ 49</b> y la publicas tú'),
            ('Web pequeña con freelancer en EE. UU.', 'US$ 1,000 – 5,000', 'Curso de web con IA: <b>S/ 69</b>'),
            ('Corto de 3 min con IA, producción documentada (equipo y reintentos)', 'US$ 750 – 5,000', 'Programa de video: <b>S/ 99</b> + tus herramientas gratuitas')]
    tabla = ('<div class="table-wrap"><table><thead><tr><th>Lo que suele costar</th><th>Mercado</th><th>Con Trax IA Class</th></tr></thead><tbody>'
             + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows) + '</tbody></table></div>'
             '<p class="small muted" style="margin-top:12px">Referencias de artículos de precios publicados en 2026; no son cotizaciones. Con las herramientas gratuitas '
             'pagas el curso una sola vez y produces dentro de la cuota gratuita de cada herramienta. Si prefieres que lo hagamos por ti, mira <a class="link" href="/servicios/">Servicios</a>.</p>')
    body = (page_hero(crumbs(('/academia/', 'Academia'), ('', 'Cursos especializados')), 'Cursos especializados',
                      'Aprende sin gastar de más: tú pones el tiempo, nosotros el camino.',
                      'No hay cursos generales: eliges el proyecto que quieres crear. Cada curso se paga una sola vez y se combina con los demás en packs.')
            + section(head('Comparación', 'Lo que pagarías en el mercado, frente a lo que pagas aquí.') + tabla)
            + secs
            + section(head('Packs', 'Cada curso extra te sale más barato.', 'Si ya compraste un curso de pago, el siguiente tiene 20% de descuento automático dentro de tu cuenta.') + '<div class="grid-3">' + pk + '</div>', alt=True)
            + section(band('¿Aún no sabes por dónde empezar?', 'La masterclass y el minicurso son gratis y no piden tarjeta.', '<a class="btn gold" href="/academia/masterclass/">Ver la masterclass gratis</a>')))
    write('academia/especializados/index.html', 'Cursos especializados', 'Cursos de video con IA, páginas web y Excel con IA, uno por proyecto. Pago único, packs con ahorro y cuenta para tus accesos.', body, 'academia')


VISTAS = [('', 'login', 'Entra a tu cuenta', 'Crea tu cuenta o entra', 'Con tu cuenta de Google o con tu correo. Aquí ves tus cursos, pedidos y accesos.'),
          ('panel/', 'panel', 'Mis cursos', 'Tu panel', 'Tus cursos, tus pedidos y lo que te conviene después.'),
          ('comprar/', 'comprar', 'Comprar', 'Tu pedido', 'Pago único. Pagas con Yape o Plin y subes tu comprobante.'),
          ('curso/', 'curso', 'Curso', 'Tu curso', 'Tus clases.'),
          ('admin/', 'admin', 'Pedidos', 'Administración', 'Pedidos por revisar.')]


def cuenta():
    for path, view, title, eyebrow, lead in VISTAS:
        app = ('<div class="cuenta"><div id="cuenta-app" data-view="%s"><p class="muted" id="cargando">Cargando…</p></div></div>'
               '<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.75.0/dist/umd/supabase.js"></script><script src="/assets/cuenta.js"></script>') % view
        body = page_hero(crumbs(('', 'Mi cuenta')), eyebrow, title, lead) + section(app, pad_top=False)
        write('cuenta/%sindex.html' % path, title, lead, body, '', robots='noindex')


def build():
    especializados(); cuenta()
