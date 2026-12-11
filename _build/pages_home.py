from lib import *
from pages_cuenta import CATALOGO


def home():
    stage = ('<div class="stage"><div class="player reel" data-reel><div class="player-bar"><i></i><i></i><i></i><span>Trabajos hechos con IA</span></div>'
             '<div class="screen reel-screen"><div class="reel-media" data-reel-media></div><span class="rec">Hecho con IA</span>'
             '<div class="reel-cap"><b data-reel-title>Mis videos</b><span data-reel-type></span></div>'
             '<button type="button" class="reel-play" data-reel-play aria-label="Reproducir video" hidden>▶</button>'
             '<a class="reel-open" data-reel-open href="#" target="_blank" rel="noopener" hidden>Ver completo ↗</a>'
             '<div class="reel-prog" aria-hidden="true"><i data-reel-prog></i></div></div>'
             '<div class="reel-thumbs" data-reel-thumbs role="list" aria-label="Videos"></div>'
             '<div class="player-foot"><span data-reel-count>Videos hechos con IA</span><button type="button" class="reel-next" data-reel-next>Otro video ↻</button></div></div>'
             '<div class="float f1"><i>✓</i>Clases en español</div><div class="float f2"><i>★</i>Empieza gratis</div></div>')
    hero = ('<section class="hero"><div class="container hero-grid"><div><span class="eyebrow">Academia de inteligencia artificial en español</span>'
            '<h1>Aprende IA desde cero y <span class="gradient-text">crea tus propios videos y páginas web.</span></h1>'
            '<p class="lead">Empieza con una masterclass gratuita y avanza, a tu ritmo, hasta producir videos y sitios web con IA. Clases grabadas, plantillas listas y una ruta clara.</p>'
            '<div class="actions"><a class="btn" href="/academia/masterclass/">Ver la masterclass gratis</a><a class="btn ghost" href="/academia/precios/">Ver programas y precios</a></div>'
            '<ul class="points"><li>Gratis para empezar</li><li>Clases grabadas, a tu ritmo</li><li>Plantillas descargables</li></ul></div>' + stage + '</div></section>')
    strip = ('<div class="strip"><div class="container"><div><b>En español</b>Explicado paso a paso</div><div><b>A tu ritmo</b>Clases grabadas, sin horarios</div>'
             '<div><b>Material incluido</b>Guías, plantillas y notebook</div><div><b>Empiezas gratis</b>Sin tarjeta para la masterclass</div></div></div>')

    doors = section(
        head('Elige tu camino', 'Dos formas de trabajar con Trax IA Class.', 'Aprender a hacerlo tú, o encargarlo a nuestro estudio. Son áreas separadas, cada una con su propio recorrido.')
        + '<div class="grid-2">'
        '<div class="card door"><span class="badge free">Academia</span><h3>Quiero aprender</h3><p>Cursos en español para usar IA, producir videos y crear páginas web por tu cuenta.</p>'
        + ticks(['Masterclass y minicurso gratuitos', 'Programa de video con IA (de pago)', 'Curso de páginas web con IA (de pago)'])
        + '<a class="btn push" href="/academia/">Ir a la Academia</a></div>'
        '<div class="card door"><span class="badge">Servicios</span><h3>Quiero que lo hagan por mí</h3><p>Producimos videos, páginas web y automatizaciones para marcas, creadores y startups.</p>'
        + ticks(['Videos con IA, desde piezas cortas hasta proyectos narrativos', 'Páginas de presencia, catálogos y tiendas simples', 'Agentes de IA y formularios conectados a Excel'])
        + '<a class="btn ghost push" href="/servicios/">Ver servicios</a></div></div>', alt=False)

    ruta = section(head('Academia', 'Una ruta clara, de la primera pregunta al primer proyecto.',
                        'Empieza por lo gratuito. Cuando quieras producir por tu cuenta, eliges tu especialidad.')
                   + '<div class="grid-2">' + ''.join(course_card(COURSES[k]) for k in ('masterclass', 'minicurso', 'video', 'web')) + '</div>'
                   '<p style="margin-top:24px"><a class="link" href="/academia/">Ver la ruta completa →</a></p>', alt=True)

    estrella = section(
        '<div class="card gold star"><div class="split"><div><span class="badge paid">Programa estrella</span><h2 style="margin:12px 0 12px">Genera videos con IA con un flujo que puedes repetir.</h2>'
        '<p class="muted" style="font-size:1.05rem">De la idea al video publicado, en siete etapas guiadas. Trabajas con tu propia cuenta gratuita, sin comprar GPU, y corriges solo lo que no te convence.</p>'
        '<div class="actions"><a class="btn gold" href="/academia/video-ia/">Conocer el programa</a><a class="btn ghost" href="/academia/masterclass/">Primero la masterclass gratis</a></div></div>'
        '<div><div class="price"><span class="amt" data-price="programa">S/ 99</span><span class="per">pago único · primeros alumnos</span></div>'
        + ticks(['8 módulos paso a paso, más 2 extras', 'Notebook, plantillas y checklist de calidad', 'Acceso privado y consultas por WhatsApp'])
        + '<p class="launch hide" data-launch></p><p class="small muted" style="margin-top:10px">¿Prefieres páginas web? El <a class="link" href="/academia/web-ia/">curso de web</a> cuesta <b data-price="web">S/ 69</b>. Los dos juntos: <a class="link" href="/academia/precios/#pack">pack con ahorro</a>.</p></div></div></div>')

    tiles = ''.join('<div class="vtile">%s<h3>%s</h3><p>%s</p></div>' % (video(k, t), t, d) for k, t, d in [
        ('hiperrealista', 'Historia hiperrealista', 'Una narración con personajes y escenarios consistentes.'),
        ('storytelling', 'Storytelling', 'Una historia contada con voz, música y montaje.'),
        ('anime', 'Anime 2D', 'Estilo anime con personajes propios.'),
        ('otro', 'Otros estilos', 'Producto, publicidad y formatos cortos.')])
    resultados = section(head('Resultados', 'Hecho con IA, de principio a fin.',
                              'Mira lo que se puede producir y decide si es lo que quieres aprender a crear, o encargar.')
                         + '<div class="grid-2">' + tiles + '</div><p style="margin-top:24px"><a class="link" href="/resultados/">Ver todos los resultados →</a></p>')

    benef = section(head('Por qué Trax IA Class', 'Aprendes un proceso completo, no solo herramientas sueltas.') + '<div class="grid-3">' + ''.join(
        '<div class="card"><div class="icon">%s</div><h3>%s</h3><p>%s</p></div>' % x for x in [
            ('01', 'Paso a paso, en español', 'Cada clase termina en un entregable que puedes usar: un guion, una tabla de prompts, un clip.'),
            ('02', 'Empiezas sin pagar', 'La masterclass y el minicurso son gratuitos. Pagas solo si decides ir más lejos.'),
            ('03', 'Un flujo, no solo herramientas', 'Idea, guion, personajes, generación, corrección y montaje en un orden que funciona.'),
            ('04', 'Tu propia cuenta, sin costo de GPU', 'Trabajas con tu cuenta gratuita de Kaggle y tu Drive. La GPU tiene cuota semanal gratuita, por eso no se promete como ilimitada.'),
            ('05', 'Plantillas y notebook incluidos', 'Guion por escenas, fichas de personajes, plantillas de prompts y checklist de calidad.'),
            ('06', 'Transparencia sobre los límites', 'Te explicamos qué funciona, cuánto tiempo toma y qué no prometemos. Los resultados requieren revisión.')]) + '</div>', alt=True)

    servicios = section(head('Servicios', '¿Prefieres que lo hagamos por ti?',
                             'El estudio produce videos, páginas web y automatizaciones con el mismo método que enseñamos en la Academia.')
                        + '<div class="grid-3">' + ''.join(service_card(SERVICES[k]) for k in ('videos', 'web', 'agentes')) + '</div>'
                        '<div class="actions"><a class="btn" href="/servicios/cotizar/">Pedir una propuesta</a><a class="btn ghost" href="/servicios/">Ver todos los servicios</a></div>')

    creador = section('<div class="card" style="flex-direction:row;gap:24px;align-items:center;flex-wrap:wrap"><div class="avatar">' + ('<img src="/assets/eliot.jpg" alt="Eliot Brayan Ttito Carrion">' if (OUT / 'assets' / 'eliot.jpg').exists() else 'EB') + '</div>'
                      '<div style="flex:1;min-width:260px"><h3>Detrás de Trax IA Class: Eliot Brayan Ttito Carrion</h3><p>Creo videos y páginas web con IA, y enseño lo que voy descubriendo. Soy estudiante de Administración y de Marketing, y me gusta probar, aprender y compartir el proceso.</p></div>'
                      '<a class="btn ghost" href="/nosotros/">Conocer más</a></div>', alt=True)

    faqs = section('<div class="split top"><div>' + head('Preguntas frecuentes', 'Lo que más nos preguntan.', 'Si tu duda no está aquí, escríbenos y te respondemos.') + '</div>' + faq([
        ('¿Las clases iniciales tienen costo?', 'No. La masterclass y el minicurso son gratuitos. El programa de video y el curso de web son de pago único.'),
        ('¿Necesito una computadora potente?', 'No. El programa usa tu propia cuenta gratuita de Kaggle y tu Drive, que trabajan en la nube. Necesitas una computadora con navegador e internet.'),
        ('¿Entregan certificado?', 'No emitimos certificados. Te llevas conocimiento aplicado: un proyecto terminado y plantillas para repetir el proceso.'),
        ('¿Cómo pago el programa?', 'Desde Perú con Yape, Plin o transferencia bancaria; desde el extranjero con un medio de pago internacional. Te enviamos los datos por WhatsApp. Es un pago único por programa.'),
        ('¿Cómo accedo a las clases del programa?', 'Después de confirmar tu pago recibes el acceso privado por WhatsApp o correo. Puedes ver las clases cuando quieras.'),
        ('¿Hacen videos o páginas web para mi empresa?', 'Sí. Entra a Servicios y cuéntanos tu proyecto; te respondemos con una propuesta.')]) + '</div>')

    cierre = section(band('Empieza hoy con la masterclass gratuita.', 'Una hora para entender qué puedes crear con IA y cuál es tu siguiente paso.',
                          '<div class="actions" style="margin:0"><a class="btn" href="/academia/masterclass/">Ver la masterclass gratis</a><a class="btn gold" href="/academia/precios/">Ver programas y precios</a></div>'), pad_top=False)


    topics = ('<section class="section" style="padding:30px 0 6px"><div class="container"><p class="topics-label">Explora por tema</p>' + topic_chips() + '</div></section>')
    pack_poster = ('<article class="poster tone-sun gold" data-tags="video web pago"><div class="pcover"><span class="glyph" aria-hidden="true">+</span><span class="badge paid">Ahorra</span></div>'
                   '<div class="pbody"><h3><a class="stretch" href="/academia/precios/#pack">Pack: video + páginas web</a></h3><p class="pmeta">Los dos programas · pago único</p><p class="pprice"><span data-price="pack"></span> <small>ahorras <span data-ahorro></span></small></p></div></article>')
    row_free = row('Empieza gratis', 'Sin tarjeta. Una clase para entender la IA y cinco clases cortas para practicar.',
                   [poster('masterclass'), poster('minicurso')] + [lesson_poster(l) for l in LESSONS], '<a class="link" href="/academia/clases/?tema=gratis">Ver todo →</a>')
    TONO = {'base': ('ink', '1'), 'video': ('sun', '▶'), 'web': ('pink', 'W'), 'excel': ('mint', 'X')}
    espec_posters = ['<article class="poster tone-%s" data-tags="%s pago"><div class="pcover"><span class="glyph" aria-hidden="true">%s</span><span class="badge paid">Especializado</span></div>'
                     '<div class="pbody"><h3><a class="stretch" href="/academia/especializados/#%s">%s</a></h3><p class="pmeta">Pago único</p><p class="pprice">S/ %d</p></div></article>'
                     % (TONO[c[1]][0], c[1] if c[1] != 'base' else 'video', TONO[c[1]][1], c[0], c[2], c[4]) for c in CATALOGO if c[0] not in ('video-ia', 'web-ia')]
    row_paid = row('Programas para crear', 'Un video, una página web o un curso especializado por proyecto, incluido el tronco común.',
                   [poster('video'), poster('web'), pack_poster] + espec_posters, '<a class="link" href="/academia/especializados/">Todos los cursos →</a>')
    como = section(head('Cómo funciona', 'De mirar una clase a publicar tu proyecto.', 'Un recorrido claro, con lo gratuito primero.')
                   + how_steps([('Mira la masterclass gratis', 'Una hora para entender qué puedes hacer hoy con IA y aprender a pedir bien.'),
                                ('Practica con el minicurso', 'Cinco clases cortas con ejercicio y descargable. También gratis.'),
                                ('Elige tu especialidad', 'Video con IA o páginas web: un programa guiado, con entregable por módulo.'),
                                ('Crea y publica', 'Terminas con un video o una página real, y consultas por WhatsApp si te atascas.')]), alt=True)
    mini = lambda name, tag, price, items, href, btn, gold=False: ('<div class="plan%s"><span class="badge%s">%s</span><h3>%s</h3><div class="price">%s</div>%s<a class="btn%s block push" href="%s">%s</a></div>' % (
        ' featured' if gold else '', ' paid' if gold else ' free', tag, name, price, ticks(items), ' gold' if gold else ' ghost', href, btn))
    planes = section(head('Planes', 'Empieza gratis. Paga solo si quieres crear.', 'Sin suscripciones: cada programa es un pago único.')
                     + '<div class="grid-3">'
                     + mini('Para empezar', 'Gratis', '<span class="amt" data-zero>S/ 0</span>', ['Masterclass: IA desde cero', 'Minicurso de 5 clases', 'Guía de prompts'], '/academia/masterclass/', 'Empezar gratis')
                     + mini('Genera videos con IA', 'Programa estrella', '<span class="amt" data-price="programa">S/ 99</span><span class="per">pago único</span>', ['8 módulos + 2 extras', 'Notebook y plantillas', 'Consultas por WhatsApp'], '/academia/video-ia/#precio', 'Reservar mi cupo', True)
                     + mini('Crea páginas web con IA', 'Ya disponible', '<span class="amt" data-price="web">S/ 69</span><span class="per">pago único</span>', ['8 módulos', 'Página real publicada', 'Consultas por WhatsApp'], '/academia/web-ia/#precio', 'Reservar mi cupo', True)
                     + '</div><p class="note gold" style="margin-top:22px"><strong>¿Los dos?</strong> El pack cuesta <b data-price="pack">S/ 135</b> y ahorras <b data-ahorro>S/ 33</b>. <a class="link" href="/academia/precios/#pack">Ver el pack →</a></p><p class="launch hide" data-launch style="margin-top:12px"></p>')
    empresas = section(band('¿Eres empresa, marca o startup?', 'Producimos videos con IA, páginas web y agentes por encargo, con el mismo método que enseñamos.',
                            '<a class="btn" href="/servicios/">Ver servicios para empresas</a>'), pad_top=False)

    write('index.html', 'Trax IA Class | Aprende IA y crea videos y páginas web',
          'Academia de IA en español: masterclass gratuita, minicurso, programa para producir videos con IA y curso de páginas web. También creamos videos y webs para empresas.',
          hero + strip + topics + row_free + row_paid + como + instructor_block() + estrella + planes + resultados + benef + empresas + faqs + cierre, '')
