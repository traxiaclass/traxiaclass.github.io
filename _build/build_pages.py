"""Genera todo el sitio. Uso (desde cualquier carpeta):  python3 _build/build_pages.py
Contenido: pages_home.py, pages_academia.py, pages_servicios.py, pages_site.py.
Contacto, precios, enlaces de pago y videos: assets/config.js (no hace falta tocar el HTML)."""
import shutil
import lib, pages_home, pages_academia, pages_servicios, pages_site, pages_cuenta
from lib import OUT

# limpia las carpetas generadas (no toca assets, docs ni _build)
for d in ('cuenta', 'academia', 'servicios', 'resultados', 'nosotros', 'contacto', 'legal'):
    shutil.rmtree(OUT / d, ignore_errors=True)
for f in OUT.glob('*.html'):
    f.unlink()

lib.search_index(); pages_home.home(); pages_academia.build(); pages_servicios.build(); pages_site.build(); pages_cuenta.build()

pages = sorted(p.relative_to(OUT).as_posix() for p in OUT.rglob('*.html') if p.name != '404.html')
noindex = ['academia/masterclass/siguiente/']
if lib.SITE_URL:
    base = lib.SITE_URL.rstrip('/')
    urls = ''.join('<url><loc>%s/%s</loc></url>' % (base, p.replace('index.html', '')) for p in pages if not p.startswith('cuenta/') and p.replace('index.html', '').rstrip('/') not in [n.rstrip('/') for n in noindex])
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>' % urls, encoding='utf-8')
    (OUT / 'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /academia/masterclass/siguiente/\nDisallow: /cuenta/\nSitemap: %s/sitemap.xml\n' % base)
else:
    (OUT / 'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /academia/masterclass/siguiente/\nDisallow: /cuenta/\n')
(OUT / 'assets' / 'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#7c6cf5"/><text x="16" y="23" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="20" fill="#fff">T</text></svg>')
(OUT / '.nojekyll').write_text('')
print('OK:', len(pages), 'páginas + 404')
