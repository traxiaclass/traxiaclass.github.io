from lib import *


def sv_crumbs(*tail):
    return crumbs(('/servicios/', 'Servicios'), *tail)


def price_table(rows, note=''):
    t = ('<div class="table-wrap"><table><thead><tr><th>Servicio</th><th>Desde</th><th>Qué incluye</th></tr></thead><tbody>'
         + ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in rows) + '</tbody></table></div>')
    return t + ('<p class="small muted" style="margin-top:12px">%s</p>' % note if note else '')


NOTE = 'Precios de referencia. La cotización final depende del alcance. Dominio y hosting de pago no están incluidos.'
PROCESO = [('Brief', 'Nos cuentas objetivo, público, estilo y plazo.'), ('Propuesta', 'Te enviamos alcance, tiempo y precio antes de empezar.'),
           ('Producción', 'Trabajamos y te mostramos avances. Hasta dos rondas de revisión incluidas.'), ('Entrega', 'Recibes los archivos finales organizados en una carpeta.')]


def proceso():
    return '<div class="grid-4">' + ''.join('<div class="step"><span class="n">0%d</span><h3>%s</h3><p>%s</p></div>' % (i + 1, t, d) for i, (t, d) in enumerate(PROCESO)) + '</div>'


def hub():
    cards = section(head('Qué hacemos', 'Tres servicios, cada uno con su propia página.', 'Elige el que necesitas y verás qué incluye, cuánto cuesta de referencia y cómo trabajamos.')
                    + '<div class="grid-3">' + ''.join(service_card(SERVICES[k]) for k in ('videos', 'web', 'agentes')) + '</div>')
    paquete = section(band('Paquete de entrada para marcas nuevas', 'Una página de presencia más 10 videos cortos, desde US$ 140 de referencia. Una forma accesible de empezar.',
                           '<a class="btn" href="/servicios/cotizar/?interes=web">Quiero este paquete</a>'), pad_top=False)
    como = section(head('Cómo trabajamos', 'Cuatro pasos, con entregables claros.') + proceso(), alt=True)
    tabla = section(head('Precios de referencia', 'Para que sepas por dónde partir.') + price_table([
        ('Video corto (5–15 s)', 'US$ 10 por video', 'Mínimo 10 videos por pedido. Ideal para productos, reels y campañas.'),
        ('Página de presencia', 'US$ 40 – 80', 'Una página, WhatsApp, redes y formulario a Google Sheets.'),
        ('Catálogo', 'US$ 120 – 250', 'Hasta unos 20 productos, WhatsApp y Sheets.'),
        ('Tienda simple', 'US$ 200 – 400', 'Catálogo con pedidos y seguimiento básico.'),
        ('Agente de IA', 'US$ 60 – 150', 'Respuestas automáticas en tu web o WhatsApp.'),
        ('Vínculo con Excel / Sheets', 'US$ 30 – 80', 'Los datos de tu web llegan a una hoja.')], NOTE))
    aprender = section(band('¿Prefieres aprender a hacerlo tú?', 'La Academia te enseña a producir videos y páginas web con IA, empezando por una masterclass gratuita.',
                            '<a class="btn ghost" href="/academia/">Ir a la Academia</a>'), pad_top=False)
    write('servicios/index.html', 'Servicios: videos, webs y agentes con IA',
          'Servicios de Trax IA Class para empresas y startups: videos con IA, páginas web, agentes de IA y automatización. Propuesta según tu proyecto.',
          page_hero(sv_crumbs(('', 'Resumen')), 'Servicios para empresas y startups', 'Videos, páginas web y automatización para marcas que están empezando.',
                    'Contenido visual y presencia digital de forma rápida y accesible, con el mismo método que enseñamos en la Academia.',
                    '<div class="actions"><a class="btn" href="/servicios/cotizar/">Pedir una propuesta</a><a class="btn ghost" href="/resultados/">Ver resultados</a></div>')
          + cards + paquete + como + tabla + aprender, 'servicios')


def service_page(slug, title, desc, eyebrow, h1, lead, incl_head, incl_items, rows, ejemplos, interes, cta, cross):
    hero = page_hero(sv_crumbs(('', title)), eyebrow, h1, lead,
                     '<div class="actions"><a class="btn" href="/servicios/cotizar/?interes=%s">%s</a><a class="btn ghost" href="#precios">Ver precios de referencia</a></div>' % (interes, cta))
    incl = section('<div class="split top"><div>' + incl_head + '</div><div class="card">' + ticks(incl_items) + '</div></div>')
    pr = section(head('Precios de referencia', 'Cuánto cuesta, de forma orientativa.') + price_table(rows, NOTE), 'precios', alt=True)
    ej = section(head('Ejemplos', 'Así se ve el resultado.') + ejemplos + '<p style="margin-top:20px"><a class="link" href="/resultados/">Ver todos los resultados →</a></p>')
    pro = section(head('Cómo trabajamos', 'Cuatro pasos, con entregables claros.') + proceso(), alt=True)
    cz = section(band('¿Tienes un proyecto en mente?', 'Cuéntanos qué necesitas y te respondemos con una propuesta, sin compromiso.',
                      '<a class="btn" href="/servicios/cotizar/?interes=%s">%s</a>' % (interes, cta)))
    crossb = section(cross, pad_top=False)
    write('servicios/%s/index.html' % slug, title, desc, hero + incl + pr + ej + pro + cz + crossb, 'servicios')


def build():
    hub()
    vid_tiles = ('<div class="grid-2">' + ''.join('<div class="vtile">%s<h3>%s</h3><p>%s</p></div>' % (video(k, t), t, d) for k, t, d in [
        ('hiperrealista', 'Historia hiperrealista', 'Narración con personajes y escenarios consistentes.'), ('otro', 'Producto y publicidad', 'Piezas cortas para redes y campañas.')]) + '</div>')
    service_page('videos', 'Videos con IA', 'Videos cortos en lote, anuncios y proyectos narrativos hechos con IA para marcas, creadores y startups.',
                 'Servicio · Videos', 'Videos con IA para vender, mostrar y contar.',
                 'Desde piezas breves en lote hasta anuncios y proyectos narrativos con guion, personajes y edición.',
                 head('Qué incluye', 'Del guion al archivo final.', 'Trabajamos con el flujo que enseñamos en la Academia: guion, personajes, generación, corrección y montaje.'),
                 ['Videos cortos de 5 a 15 segundos, desde US$ 10 cada uno (mínimo 10)', 'Anuncios y promociones, según brief', 'Cortometrajes y episodios, por evaluación de alcance', 'Proyectos de 60 a 90 minutos: se evalúan caso por caso'],
                 [('Video corto (5–15 s)', 'US$ 10 por video', 'Mínimo 10 videos por pedido. Ideal para productos, reels y campañas.'),
                  ('Anuncio o promoción', 'Por cotización', 'Según duración, estilo y materiales disponibles.'),
                  ('Cortometraje o episodio', 'Por cotización', 'Se evalúa el alcance: duración, personajes y estilo.')],
                 vid_tiles, 'videos', 'Pedir una propuesta de video',
                 '<div class="band"><div><h2>¿Quieres aprender a producir tus propios videos?</h2><p>El programa de la Academia enseña el flujo completo, con notebook y plantillas.</p></div><a class="btn gold" href="/academia/video-ia/">Ver el programa</a></div>')
    service_page('web', 'Páginas web', 'Páginas de presencia, catálogos y tiendas simples para marcas nuevas, con WhatsApp y formularios conectados a una hoja.',
                 'Servicio · Webs', 'Presencia digital clara y lista para crecer.',
                 'Páginas para marcas y emprendimientos nuevos, optimizadas para celular y conectadas a WhatsApp.',
                 head('Qué incluye', 'Tres niveles, según lo que necesites.', 'Empezamos por lo esencial y puedes crecer después.'),
                 ['Presencia: una página con WhatsApp, redes y formulario (desde US$ 40)', 'Catálogo: hasta unos 20 productos (desde US$ 120)', 'Tienda simple: catálogo con pedidos y seguimiento básico (desde US$ 200)', 'Hosting gratuito posible; el dominio lo paga el cliente'],
                 [('Página de presencia', 'US$ 40 – 80', 'Una página, WhatsApp, redes y formulario a Google Sheets.'), ('Catálogo', 'US$ 120 – 250', 'Hasta unos 20 productos, WhatsApp y Sheets.'),
                  ('Tienda simple', 'US$ 200 – 400', 'Catálogo con pedidos y seguimiento básico.')],
                 '<div class="grid-3" data-webs></div>', 'web', 'Cotizar mi página web',
                 '<div class="band"><div><h2>¿Quieres aprender a crear páginas con IA?</h2><p>El curso de la Academia te enseña a planificar, construir y publicar una página real, paso a paso. Y el minicurso gratuito ya cubre dominios, agente y formularios.</p></div><a class="btn" href="/academia/web-ia/">Ver el curso</a></div>')
    service_page('agentes', 'Agentes y automatización', 'Agentes de IA que responden dudas en tu web o WhatsApp y formularios cuyos datos llegan solos a Google Sheets o Excel.',
                 'Servicio · Automatización', 'Que tus herramientas trabajen conectadas.',
                 'Reduce tareas repetitivas con un agente que responde dudas y datos que llegan solos a una hoja.',
                 head('Qué incluye', 'Menos tareas repetitivas.', 'Soluciones simples y prácticas para negocios que están empezando.'),
                 ['Agente de IA con preguntas frecuentes en tu web o WhatsApp (desde US$ 60)', 'Formularios que registran datos en Google Sheets o Excel (desde US$ 30)', 'Flujos de atención inicial y clasificación de solicitudes', 'Mantenimiento mensual, por cotización'],
                 [('Agente de IA', 'US$ 60 – 150', 'Respuestas automáticas en tu web o WhatsApp.'), ('Vínculo con Excel / Sheets', 'US$ 30 – 80', 'Los datos de tu web llegan a una hoja.'),
                  ('Flujo de atención', 'Por cotización', 'Clasificación de solicitudes según tu caso.')],
                 '<div class="card"><h3>Ejemplos disponibles pronto</h3><p>Mientras tanto, cuéntanos tu caso y te explicamos con un ejemplo concreto cómo quedaría.</p></div>', 'agente', 'Hablar de mi caso',
                 '<div class="band"><div><h2>¿Quieres probarlo tú primero?</h2><p>El minicurso gratuito enseña a añadir un agente a tu web y a conectar un formulario a una hoja.</p></div><a class="btn" href="/academia/minicurso/">Ir al minicurso</a></div>')

    est = ('<form class="card est" data-est><h3>Estimador de referencia</h3><p class="muted small">Marca lo que necesitas para ver un rango de partida. No es una cotización cerrada.</p><div class="opts" style="margin-top:12px">'
           '<label class="opt"><input type="checkbox" data-min="100" data-max="100"><span>Pack de 10 videos cortos</span><em>US$ 100</em></label>'
           '<label class="opt"><input type="radio" name="base" data-min="40" data-max="80"><span>Página de presencia</span><em>US$ 40–80</em></label>'
           '<label class="opt"><input type="radio" name="base" data-min="120" data-max="250"><span>Catálogo</span><em>US$ 120–250</em></label>'
           '<label class="opt"><input type="radio" name="base" data-min="200" data-max="400"><span>Tienda simple</span><em>US$ 200–400</em></label>'
           '<label class="opt"><input type="checkbox" data-min="60" data-max="150"><span>Agente de IA</span><em>US$ 60–150</em></label>'
           '<label class="opt"><input type="checkbox" data-min="30" data-max="80"><span>Vínculo con Excel / Sheets</span><em>US$ 30–80</em></label></div>'
           '<div class="est-out" aria-live="polite">US$ 0</div><p class="small muted">Sin dominio ni hosting de pago. Se confirma con el alcance real.</p></form>')
    brief = ('<form class="form-shell" data-form="Brief de empresa o startup"><div class="form-grid">' + field('nombre', 'Nombre', ac='name') + field('contacto', 'WhatsApp o correo') + field('empresa', 'Empresa o marca', req=False, full=True)
             + select('interes', 'Qué necesitas', ['Videos cortos en lote', 'Anuncio o proyecto audiovisual', 'Página web o catálogo', 'Agente de IA / automatización', 'Paquete de entrada (web + videos)', 'Otro']) + field('plazo', 'Fecha o plazo deseado', req=False, full=True)
             + textarea('detalle', 'Cuéntanos tu proyecto', 'Qué quieres lograr, para quién y con qué materiales cuentas.')
             + '<div class="field full"><button class="btn" type="submit">Enviar brief por WhatsApp</button><p class="form-status" role="status" aria-live="polite"></p></div></div></form>')
    write('servicios/cotizar/index.html', 'Pedir una propuesta', 'Cuéntanos tu proyecto de video, página web o automatización y te enviamos una propuesta por WhatsApp.',
          page_hero(sv_crumbs(('', 'Pedir propuesta')), 'Pedir propuesta', 'Cuéntanos tu proyecto.', 'Cuanto más claro sea el brief, más precisa será la propuesta. Respondemos por WhatsApp.')
          + split(head('Estimador', 'Un rango de partida.') + est, head('Brief', 'Tu proyecto, en pocas líneas.') + brief, top=True), 'servicios')
