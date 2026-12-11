"""Utilidades compartidas para generar el sitio Trax IA Class (v5).

Todos los enlaces internos se escriben con ruta absoluta desde la raíz del sitio ("/academia/")
y `shell()` los convierte en rutas relativas, para que el sitio funcione igual abierto con doble clic,
en GitHub Pages dentro de un subdirectorio o en un dominio propio.
"""
import re
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parent.parent
SITE_URL = ''  # Ej.: 'https://tuusuario.github.io/trax'. Si lo completas, build_pages.py genera sitemap.xml

# --- Navegación -----------------------------------------------------------------------------
NAV = [('academia', '/academia/', 'Academia'), ('servicios', '/servicios/', 'Servicios'),
       ('resultados', '/resultados/', 'Resultados'), ('nosotros', '/nosotros/', 'Nosotros')]

AREA_NAV = {
    'academia': ('Academia', [
        ('/academia/', 'Tu ruta'), ('/academia/clases/', 'Explorar'), ('/academia/especializados/', 'Especializados'), ('/academia/masterclass/', 'Masterclass gratis'), ('/academia/minicurso/', 'Minicurso gratis'),
        ('/academia/video-ia/', 'Programa de video'), ('/academia/web-ia/', 'Curso de web'),
        ('/academia/precios/', 'Precios y pagos'), ('/academia/alumnos/', 'Acceso alumnos')]),
    'servicios': ('Servicios', [
        ('/servicios/', 'Resumen'), ('/servicios/videos/', 'Videos con IA'), ('/servicios/web/', 'Páginas web'),
        ('/servicios/agentes/', 'Agentes y automatización'), ('/servicios/cotizar/', 'Pedir propuesta')]),
}

PLAY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.5v5l4.5-2.5z" fill="currentColor"/></svg>'


def to_rel(html, path):
    """Convierte href/src/data-next absolutos ("/x/y/") en relativos al archivo `path`."""
    prefix = '../' * path.count('/')

    def fix(m):
        attr, url = m.group(1), m.group(2)
        frag = ''
        cut = re.search(r'[#?]', url)
        if cut:
            url, frag = url[:cut.start()], url[cut.start():]
        target = url.lstrip('/')
        if url.endswith('/') or target == '':
            target += 'index.html'
        return '%s="%s%s%s"' % (attr, prefix, target, frag)

    return re.sub(r'(href|src|data-next)="(/(?!/)[^"]*)"', fix, html)


def shell(path, title, desc, body, area='', robots=''):
    nav = ''.join('<a href="%s"%s>%s</a>' % (u, ' aria-current="page"' if k == area else '', n) for k, u, n in NAV)
    nav = '<a class="m-only" href="/academia/clases/">Explorar clases</a>' + nav
    nav += '<a class="m-only" href="/academia/precios/">Programas y precios</a><a class="m-only" href="/cuenta/">Acceso alumnos</a><a class="m-only" href="/academia/masterclass/">Empieza gratis</a>'
    mega = ('<div class="mega" id="mega" hidden><div class="container mega-grid"><div><strong>Explora por tema</strong>' + ''.join('<a href="/academia/clases/?tema=%s">%s</a>' % t for t in TOPICS) + '</div>'
            '<div><strong>Para empezar · gratis</strong><a href="/academia/masterclass/">Masterclass: IA desde cero</a><a href="/academia/minicurso/">Minicurso de 5 clases</a><a href="/academia/masterclass/#guia">Guía de prompts</a></div>'
            '<div><strong>Programas · para crear</strong><a href="/academia/video-ia/">Genera videos con IA <em data-price="programa"></em></a><a href="/academia/web-ia/">Crea páginas web con IA <em data-price="web"></em></a><a href="/academia/precios/#pack">Pack de los dos <em data-price="pack"></em></a><a href="/academia/especializados/">Cursos especializados y tronco común</a></div>'
            '<a class="mega-cta" href="/academia/clases/"><img class="mega-orb" src="/assets/esfera.webp" width="150" height="145" alt="" loading="lazy"><b>Ver todo el catálogo</b><span>Filtra por tema, nivel y precio →</span></a></div></div>')
    topbar = ('<div class="topbar" data-topbar hidden><p>Primeros alumnos: video <b data-price="programa"></b> · web <b data-price="web"></b> · pack <b data-price="pack"></b> <a href="/academia/precios/">Ver programas →</a></p>'
              '<button type="button" aria-label="Cerrar aviso">×</button></div>')
    search = ('<div class="ov" id="search" hidden role="dialog" aria-modal="true" aria-label="Buscar"><div class="ov-box"><div class="ov-in"><input type="search" placeholder="Busca una clase, un tema o un servicio" aria-label="Buscar" autocomplete="off"><button type="button" class="x" aria-label="Cerrar">×</button></div>'
              '<div class="ov-res" aria-live="polite"></div></div></div>')
    sub = ''
    if area in AREA_NAV:
        label, items = AREA_NAV[area]
        here = '/' + path.replace('index.html', '')
        sub = ('<div class="section-nav"><div class="container"><span class="sn-label">%s</span><nav aria-label="Secciones de %s">%s</nav></div></div>'
               % (label, label, ''.join('<a href="%s"%s>%s</a>' % (u, ' aria-current="page"' if u == here else '', n) for u, n in items)))
    full = title if path == 'index.html' else '%s | Trax IA Class' % title
    meta_robots = '<meta name="robots" content="%s">' % robots if robots else ''
    html = '''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="#07061f"><title>%(full)s</title><meta name="description" content="%(desc)s">
<meta property="og:title" content="%(full)s"><meta property="og:description" content="%(desc)s"><meta property="og:type" content="website"><meta property="og:locale" content="es_PE">
%(robots)s<link rel="icon" href="/assets/favicon.png" type="image/png"><link rel="stylesheet" href="/assets/styles.css"></head>
<body><div class="edges" aria-hidden="true"><div class="edge l"><i></i></div><div class="edge r"><i></i></div></div><a class="skip" href="#main">Saltar al contenido</a>%(topbar)s
<header class="site-header"><div class="container nav-wrap"><a class="brand" href="/"><img class="brand-logo" src="/assets/logo.png" width="40" height="40" alt="">Trax IA Class</a>
<button class="explore-btn" type="button" aria-expanded="false" aria-controls="mega">Explorar <svg viewBox="0 0 20 20" width="14" height="14" aria-hidden="true"><path d="M5 8l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
<nav class="nav-links" aria-label="Navegación principal">%(nav)s</nav>
<div class="nav-actions"><button class="icon-btn" type="button" data-search aria-label="Buscar"><svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
<a class="icon-btn" href="/academia/alumnos/#mi-lista" aria-label="Mi lista"><svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true"><path d="M7 4h10a1 1 0 011 1v15l-6-4-6 4V5a1 1 0 011-1z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg><b class="count" data-list-count hidden>0</b></a>
<a class="btn ghost small" href="/cuenta/">Acceso alumnos</a><a class="btn small" href="/academia/masterclass/">Empieza gratis</a></div>
<button class="menu-toggle" aria-expanded="false" aria-label="Abrir menú">☰</button></div>%(mega)s%(sub)s</header>
<main id="main">%(body)s</main>
<footer class="site-footer"><div class="container"><div class="footer-grid">
<div><a class="brand" href="/"><img class="brand-logo" src="/assets/logo.png" width="40" height="40" alt="">Trax IA Class</a><p>Academia de IA en español y estudio creativo: videos y páginas web hechos con inteligencia artificial.<br><em>Aprende sin gastar de más: tú pones el tiempo, nosotros el camino.</em></p></div>
<div><strong>Academia</strong><a href="/academia/masterclass/">Masterclass gratuita</a><a href="/academia/minicurso/">Minicurso gratuito</a><a href="/academia/video-ia/">Programa de video con IA</a><a href="/academia/web-ia/">Curso de páginas web con IA</a><a href="/academia/especializados/">Cursos especializados</a><a href="/academia/precios/">Precios y pagos</a><a href="/cuenta/">Mi cuenta</a></div>
<div><strong>Servicios</strong><a href="/servicios/videos/">Videos con IA</a><a href="/servicios/web/">Páginas web</a><a href="/servicios/agentes/">Agentes y automatización</a><a href="/servicios/cotizar/">Pedir propuesta</a></div>
<div><strong>Trax IA Class</strong><a href="/resultados/">Resultados</a><a href="/nosotros/">Nosotros</a><a href="/contacto/">Contacto</a><a data-yt-channel href="#">YouTube</a></div>
<div><strong>Legal y ayuda</strong><a href="/legal/terminos/">Términos y condiciones</a><a href="/legal/privacidad/">Política de privacidad</a><a href="/legal/reclamos/">Reclamos y sugerencias</a></div>
</div><div class="footer-bottom"><span>© <span data-year></span> Trax IA Class · Titular: Eliot Brayan Ttito Carrion</span><span>Perú</span></div></div></footer>
<div class="progress" aria-hidden="true"></div><a class="wa-float" data-wa="Hola, quiero información sobre Trax IA Class" href="/contacto/" aria-label="Escribir por WhatsApp">WhatsApp</a>
%(search)s<script src="/assets/config.js"></script><script src="/assets/asistente.js" defer></script><script src="/assets/search-index.js"></script><script src="/assets/app.js"></script></body></html>''' % dict(
        full=full, desc=escape(desc, quote=True), robots=meta_robots, nav=nav, sub=sub, body=body, mega=mega, topbar=topbar, search=search)
    return to_rel(html, path)


DIRECTO = {'academia/video-ia/index.html': 'video-ia', 'academia/web-ia/index.html': 'web-ia'}


def write(path, title, desc, body, area='', robots=''):
    if path in DIRECTO:   # los botones "Reservar mi cupo" llevan directo al pago, sin bajar a otra sección
        body = body.replace('href="#precio">Reservar mi cupo', 'href="/cuenta/comprar/?t=course&amp;s=%s">Reservar mi cupo' % DIRECTO[path])
    f = OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(shell(path, title, desc, body, area, robots), encoding='utf-8')


# --- Temas, etiquetas y buscador ------------------------------------------------------------
TOPICS = [('ia', 'IA desde cero'), ('prompts', 'Prompts y herramientas'), ('negocio', 'IA para tu negocio'), ('video', 'Video con IA'), ('web', 'Páginas web'), ('agentes', 'Agentes y automatización')]
TAGS = {'masterclass': 'ia negocio gratis principiante', 'minicurso': 'ia prompts web agentes gratis principiante', 'video': 'video pago intermedio', 'web': 'web agentes pago intermedio'}
PRICEKEY = {'video': 'programa', 'web': 'web'}
ART = {'masterclass': 'ia', 'minicurso': 'ias', 'video': 'video', 'web': 'web',
       'l1': 'ias', 'l2': 'prompts', 'l3': 'presentaciones', 'l5': 'agente', 'l6': 'excel',
       's-videos': 'video', 's-web': 'web', 's-agentes': 'servicio-agentes'}


APPS = {'masterclass': ['chatgpt', 'gemini', 'claude'], 'minicurso': ['chatgpt', 'gemini', 'canva'],
        'l1': ['chatgpt', 'gemini', 'canva'], 'l2': ['chatgpt', 'gemini'], 'l3': ['powerpoint', 'google-slides', 'canva'],
        'l5': ['whatsapp', 'chatgpt'], 'l6': ['excel', 'google-sheets', 'google-forms'],
        'video': ['kaggle', 'google-drive'], 'web': ['github', 'whatsapp'],
        's-web': ['github', 'whatsapp'], 's-agentes': ['whatsapp', 'google-sheets']}
APP_NAMES = {'chatgpt': 'ChatGPT', 'gemini': 'Gemini', 'claude': 'Claude', 'canva': 'Canva', 'powerpoint': 'PowerPoint',
             'google-slides': 'Google Slides', 'whatsapp': 'WhatsApp', 'excel': 'Excel', 'google-sheets': 'Google Sheets',
             'google-forms': 'Google Forms', 'kaggle': 'Kaggle', 'google-drive': 'Google Drive', 'github': 'GitHub'}


def apps(k):
    """Fichas de apps: usa el logo original de assets/apps/<app>.(svg|png|webp|jpg) si existe; si no, muestra el nombre."""
    out = []
    for a in APPS.get(k, []):
        f = next((p for e in ('svg', 'png', 'webp', 'jpg') for p in [OUT / 'assets' / 'apps' / ('%s.%s' % (a, e))] if p.exists()), None)
        n = APP_NAMES[a]
        out.append('<span class="app" title="%s"><img src="/assets/apps/%s" alt="%s"></span>' % (n, f.name, n) if f else '<span class="app txt">%s</span>' % n)
    return '<span class="apps">%s</span>' % ''.join(out) if out else ''


def has_photo(k):
    """True si hay una foto/ilustración real (JPG) para esta clase/servicio en assets/ilus/."""
    return (OUT / 'assets' / 'ilus' / ('%s.jpg' % ART[k])).exists()


def cover_cls(k):
    """Clase extra para .cover/.pcover cuando hay foto real (cambia el estilo: foto de fondo en vez de icono plano)."""
    return ' has-photo' if has_photo(k) else ''


def art(k):
    if has_photo(k):
        return '<img class="cover-photo" src="/assets/ilus/%s.jpg" alt="" loading="lazy">' % ART[k] + apps(k)
    return '<img class="art" src="/assets/ilus/%s.svg" alt="" loading="lazy">' % ART[k] + apps(k)

LESSONS = [('l1', '1. IAs gratuitas', 'Qué existe para texto, imagen, video y voz, y cómo elegir.', 'ia prompts gratis principiante'),
           ('l2', '2. Prompts para cada cosa', 'Estructura de un buen prompt y variantes para texto, imagen, video y guion.', 'prompts gratis principiante'),
           ('l3', '3. Presentaciones', 'De la idea a una presentación con IA.', 'negocio gratis principiante'),
           ('l5', '4. Agente de IA en tu web', 'Qué es, qué puede responder y cómo se añade.', 'agentes web gratis principiante'),
           ('l6', '5. Web con Excel', 'Enviar los datos de un formulario a una hoja de cálculo.', 'web agentes gratis principiante')]


def save_btn(k):
    return ('<button type="button" class="save" data-save="%s" aria-pressed="false" aria-label="Guardar en Mi lista"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">'
            '<path d="M7 4h10a1 1 0 011 1v15l-6-4-6 4V5a1 1 0 011-1z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg></button>' % k)


# --- Componentes ----------------------------------------------------------------------------
def crumbs(*items):
    """items: (href, texto) con el último sin enlace -> ('', 'Texto')."""
    parts = ['<a href="/">Inicio</a>']
    for h, t in items:
        parts.append('<a href="%s">%s</a>' % (h, t) if h else t)
    return '<div class="crumbs">' + ' / '.join(parts) + '</div>'


def page_hero(crumb_html, eyebrow, title, lead, extra='', gold=False, orb=False):
    orb = '<img class="hero-orb" src="/assets/esfera.webp" width="420" height="406" alt="" aria-hidden="true">' if orb else ''
    return (('<section class="page-hero%s"><div class="container">' + orb + '%s<span class="eyebrow">%s</span><h1>%s</h1><p class="lead">%s</p>%s</div></section>')
            % (' gold' if gold else '', crumb_html, eyebrow, title, lead, extra))


def head(eyebrow, title, text=''):
    return '<div class="section-head"><span class="eyebrow">%s</span><h2>%s</h2>%s</div>' % (eyebrow, title, '<p>%s</p>' % text if text else '')


def cta_after_video(title='¿Quieres crear, no solo aprender?', text='Pasa de ver la clase a producir tu propio proyecto, paso a paso.'):
    """Franja de venta bajo un video gratuito: lleva a los dos programas de pago."""
    return ('<div class="cta-video"><div class="cv-text"><span class="cv-tag" data-offer-only>Primeros alumnos</span><b>%s</b><span>%s</span></div>'
            '<div class="cv-opts">'
            '<a class="cv-opt" href="/academia/video-ia/#precio"><span class="cv-name">Programa de video</span><span class="cv-price"><b data-price="programa">S/ 99</b><s data-price-old="programa"></s></span></a>'
            '<a class="cv-opt" href="/academia/web-ia/#precio"><span class="cv-name">Curso de páginas web</span><span class="cv-price"><b data-price="web">S/ 69</b><s data-price-old="web"></s></span></a>'
            '</div><div class="cv-foot"><a class="btn gold" href="/academia/precios/">Ver programas y precios</a><span>Pago único · sin suscripción · lo gratis sigue gratis</span></div></div>') % (title, text)


def video(key, title, label='Video en edición', sub='Se publica pronto'):
    return '<div class="video" data-yt="%s" data-title="%s"><div class="ph">%s<b>%s</b><span>%s</span></div></div>' % (key, escape(title, quote=True), PLAY, label, sub)


def faq(items):
    return '<div class="faq">' + ''.join('<details><summary>%s</summary><p>%s</p></details>' % (q, a) for q, a in items) + '</div>'


def band(title, text, btn):
    return '<div class="band"><div><h2>%s</h2><p>%s</p></div>%s</div>' % (title, text, btn)


def ticks(items):
    return '<ul class="ticks">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'


def crosses(items):
    return '<ul class="ticks crosses">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'


def chips(items):
    return '<div class="chips">' + ''.join('<span class="badge">%s</span>' % i for i in items) + '</div>'


def tabs(items):
    """Apartados de una página de curso: [(id, texto)]."""
    return '<nav class="page-tabs" aria-label="Apartados de esta página">' + ''.join('<a href="#%s">%s</a>' % i for i in items) + '</nav>'


def section(inner, id_='', alt=False, pad_top=True):
    return '<section class="section%s"%s%s><div class="container">%s</div></section>' % (
        ' alt' if alt else '', ' id="%s"' % id_ if id_ else '', '' if pad_top else ' style="padding-top:0"', inner)


def split(left, right, top=True, id_='', alt=False):
    return section('<div class="split%s">%s%s</div>' % (' top' if top else '', left, right), id_, alt)


KEYSLUG = {'programa': ('course', 'video-ia'), 'web': ('course', 'web-ia'), 'pack': ('pack', 'pack-video-web')}


def checkout_btn(label='Reservar mi cupo', key='programa', msg='', cls='btn gold block push', interes='programa'):
    """Botón de compra: lleva a la cuenta (login + pedido + comprobante). Si en config.js hay enlace de pago, ese tiene prioridad."""
    t, slug = KEYSLUG[key]
    return '<a class="%s" data-checkout="%s" data-buy="Comprar ahora" href="/cuenta/comprar/?t=%s&amp;s=%s">%s</a>' % (cls, key, t, slug, label)


# --- Catálogo -------------------------------------------------------------------------------
COURSES = {
    'masterclass': dict(tone='blue', tipo='gratis', badge='<span class="badge free">Gratis</span>', icon='IA', gold=False,
                        title='Masterclass: IA desde cero',
                        desc='Entiende qué se puede hacer hoy con IA, aprende a pedir bien y descubre aplicaciones prácticas para tus tareas y tu negocio.',
                        meta=['45–60 min', 'Principiante', 'Clase grabada'], href='/academia/masterclass/', cta='Ver la masterclass'),
    'minicurso': dict(tone='mint', tipo='gratis', badge='<span class="badge free">Gratis</span>', icon='5', gold=False,
                      title='Minicurso: herramientas y prompts de IA',
                      desc='Cinco clases cortas para aplicar IA de inmediato: herramientas gratuitas, prompts, presentaciones con IA, un agente en tu web y formularios conectados a Excel.',
                      meta=['5 clases de 5–10 min', 'Principiante', 'Con plantillas'], href='/academia/minicurso/', cta='Ver el minicurso'),
    'video': dict(tone='sun', tipo='pago', badge='<span class="badge paid">Programa estrella</span>', icon='▶', gold=True,
                  title='Programa: Genera videos con IA',
                  desc='El flujo completo para producir tu propio video con IA: idea, guion, personajes, generación, corrección y montaje. Incluye notebook y plantillas.',
                  meta=['8 módulos + 2 extras', 'Intermedio', 'Notebook incluido'], href='/academia/video-ia/', cta='Ver el programa'),
    'web': dict(tone='pink', tipo='pago', badge='<span class="badge paid">Ya disponible</span>', icon='W', gold=False,
                title='Curso: Crea páginas web con IA',
                desc='Planifica, diseña, construye y publica una página real con ayuda de IA, con WhatsApp, formularios y un agente. Después, aprende a ofrecerla a marcas nuevas.',
                meta=['8 módulos', 'Intermedio', 'Página real publicada'], href='/academia/web-ia/', cta='Ver el curso'),
}

SERVICES = {
    'videos': dict(tone='sun', icon='▶', title='Videos con IA', desc='Videos cortos en lote, anuncios y proyectos narrativos para marcas, creadores y startups.',
                   meta=['Desde US$ 10 por video corto'], href='/servicios/videos/', cta='Ver el servicio'),
    'web': dict(tone='pink', icon='W', title='Páginas web', desc='Páginas de presencia, catálogos y tiendas simples para marcas nuevas, con WhatsApp y formularios.',
                meta=['Desde US$ 40'], href='/servicios/web/', cta='Ver el servicio'),
    'agentes': dict(tone='ink', icon='⌘', title='Agentes y automatización', desc='Un agente que responde dudas en tu web o WhatsApp y formularios cuyos datos llegan solos a una hoja.',
                    meta=['Desde US$ 30'], href='/servicios/agentes/', cta='Ver el servicio'),
}


def course_card(c):
    k = [x for x, v in COURSES.items() if v is c][0]
    return ('<article class="card course tone-%s%s"><div class="cover%s">%s<span class="glyph" aria-hidden="true">%s</span>%s%s</div>'
            '<div class="body"><h3>%s</h3><p>%s</p><div class="meta">%s</div><a class="link push stretch" href="%s">%s →</a></div></article>') % (
        c['tone'], ' gold' if c['gold'] else '', cover_cls(k), art(k), c['icon'], c['badge'], save_btn(k), c['title'], c['desc'],
        ''.join('<span>%s</span>' % m for m in c['meta']), c['href'], c['cta'])


def service_card(s):
    sk = 's-' + [x for x, v in SERVICES.items() if v is s][0]
    return ('<a class="card course tone-%s" href="%s"><div class="cover%s">' + art(sk) + '<span class="glyph" aria-hidden="true">%s</span><span class="badge">Servicio</span></div>'
            '<div class="body"><h3>%s</h3><p>%s</p><div class="meta">%s</div><span class="link push">%s →</span></div></a>') % (
        s['tone'], s['href'], cover_cls(sk), s['icon'], s['title'], s['desc'], ''.join('<span>%s</span>' % m for m in s['meta']), s['cta'])


def field(id_, label, type_='text', req=True, full=False, ph='', ac=''):
    return '<div class="field%s"><label for="%s">%s%s</label><input id="%s" name="%s" type="%s"%s%s%s></div>' % (
        ' full' if full else '', id_, label, ' *' if req else '', id_, id_, type_, ' required' if req else '',
        ' placeholder="%s"' % ph if ph else '', ' autocomplete="%s"' % ac if ac else '')


def textarea(id_, label, ph='', req=True):
    return '<div class="field full"><label for="%s">%s%s</label><textarea id="%s" name="%s"%s%s></textarea></div>' % (
        id_, label, ' *' if req else '', id_, id_, ' required' if req else '', ' placeholder="%s"' % ph if ph else '')


def select(id_, label, options, full=True, req=True):
    return '<div class="field%s"><label for="%s">%s%s</label><select id="%s" name="%s"%s><option value="">Selecciona una opción</option>%s</select></div>' % (
        ' full' if full else '', id_, label, ' *' if req else '', id_, id_, ' required' if req else '',
        ''.join('<option>%s</option>' % o for o in options))


def consent():
    return '<div class="field full"><label class="check"><input type="checkbox" name="acepta" required><span>Acepto recibir información y la <a class="link" href="/legal/privacidad/">política de privacidad</a>.</span></label></div>'


INTERESES = ['Masterclass gratuita', 'Minicurso de IA', 'Programa: Genera videos con IA', 'Curso: Crea páginas web con IA', 'Pack: video + páginas web',
             'Videos cortos en lote', 'Anuncio o proyecto audiovisual', 'Página web o catálogo', 'Agente de IA / automatización', 'Otro']


# --- Componentes estilo plataforma de clases (v8) ---------------------------------------------
def poster(k):
    """Tarjeta vertical tipo póster para carruseles y catálogo."""
    c = COURSES[k]
    price = '<span class="free">Gratis</span>' if c['tipo'] == 'gratis' else '<span data-price="%s"></span> <small>pago único</small>' % PRICEKEY[k]
    return ('<article class="poster tone-%s%s" data-tags="%s"><div class="pcover%s">%s<span class="glyph" aria-hidden="true">%s</span>%s%s</div>'
            '<div class="pbody"><h3><a class="stretch" href="%s">%s</a></h3><p class="pmeta">%s</p><p class="pprice">%s</p></div></article>') % (
        c['tone'], ' gold' if c['gold'] else '', TAGS[k], cover_cls(k), art(k), c['icon'], c['badge'], save_btn(k), c['href'], c['title'], ' · '.join(c['meta'][:2]), price)


def lesson_poster(l):
    k, t, d, tags = l
    return ('<article class="poster mini tone-mint" data-tags="%s"><div class="pcover%s">%s<span class="glyph" aria-hidden="true">%s</span><span class="badge free">Gratis</span>%s</div>'
            '<div class="pbody"><h3><a class="stretch" href="/academia/minicurso/#clases">%s</a></h3><p class="pmeta">%s</p></div></article>') % (tags, cover_cls(k), art(k), t[0], save_btn(k), t[3:], d)


def row(title, sub, items, link=''):
    """Fila horizontal desplazable con flechas, como en las plataformas de clases."""
    return ('<section class="rowsec"><div class="container"><div class="row-head"><div><h2>%s</h2>%s</div><div class="row-ctl">%s'
            '<button type="button" class="row-btn" data-dir="-1" aria-label="Anterior">‹</button><button type="button" class="row-btn" data-dir="1" aria-label="Siguiente">›</button></div></div>'
            '<div class="row" tabindex="0">%s</div></div></section>') % (title, '<p class="muted">%s</p>' % sub if sub else '', link, ''.join(items))


def topic_chips(base='/academia/clases/'):
    return '<div class="topics" aria-label="Explora por tema">' + ''.join('<a href="%s?tema=%s">%s</a>' % (base, a, b) for a, b in TOPICS) + '</div>'


def instructor_block():
    photo = '<img src="/assets/eliot.jpg" alt="Eliot Brayan Ttito Carrion">' if (OUT / 'assets' / 'eliot.jpg').exists() else 'EB'
    return section('<div class="instructor"><div class="avatar lg">' + photo + '</div><div><span class="eyebrow">Tu instructor</span><h2 style="margin:12px 0 14px">Eliot Brayan Ttito Carrion</h2>'
                   '<p class="lead">Creo videos y páginas web con IA, y enseño lo que voy descubriendo. Soy estudiante de Administración y de Marketing, y me gusta probar, aprender y compartir el proceso.</p>'
                   '<div class="actions"><a class="btn ghost" href="/nosotros/">Conocer más</a><a class="btn ghost" href="/resultados/">Ver resultados</a></div></div></div>', 'instructor', alt=True)


def includes(items):
    """Cuadrícula "qué incluye": [(icono, título, texto)]."""
    return '<div class="inc">' + ''.join('<div><i aria-hidden="true">%s</i><b>%s</b><span>%s</span></div>' % i for i in items) + '</div>'


def how_steps(steps):
    return '<ol class="how">' + ''.join('<li><span>%02d</span><h3>%s</h3><p>%s</p></li>' % (n, t, d) for n, (t, d) in enumerate(steps, 1)) + '</ol>'


def search_index():
    """Índice para el buscador (assets/search-index.js)."""
    import json
    it = []
    for k, c in COURSES.items():
        it.append({'id': k, 't': c['title'], 'u': c['href'], 'd': c['desc'], 'k': TAGS[k], 'g': c['tipo']})
    for k, t, d, tags in LESSONS:
        it.append({'id': k, 't': 'Clase ' + t, 'u': '/academia/minicurso/#clases', 'd': d, 'k': tags, 'g': 'gratis'})
    for u, t, d in [('/academia/precios/', 'Precios y pagos', 'Precios, pack, Yape, Plin, transferencia y PayPal'), ('/academia/clases/', 'Catálogo de clases', 'Todas las clases y programas por tema'),
                    ('/academia/alumnos/', 'Acceso alumnos', 'Cómo entrar a tus clases y tu lista'), ('/servicios/', 'Servicios', 'Videos, páginas web y agentes por encargo'),
                    ('/servicios/cotizar/', 'Pedir propuesta', 'Cotiza un video, una web o un agente'), ('/resultados/', 'Resultados', 'Videos y páginas web hechos con IA'),
                    ('/nosotros/', 'Nosotros', 'Quién está detrás de Trax IA Class'), ('/contacto/', 'Contacto', 'WhatsApp y correo')]:
        it.append({'t': t, 'u': u, 'd': d, 'k': '', 'g': 'pagina'})
    (OUT / 'assets' / 'search-index.js').write_text('window.TRAX_INDEX=' + json.dumps(it, ensure_ascii=False) + ';', encoding='utf-8')
