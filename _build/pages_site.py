from lib import *


def resultados():
    tiles = ''.join('<div class="vtile">%s<h3>%s</h3><p>%s</p></div>' % (video(k, t), t, d) for k, t, d in [
        ('hiperrealista', 'Historia hiperrealista', 'Narración con personajes y escenarios consistentes, producida con el flujo del programa.'),
        ('storytelling', 'Storytelling', 'Una historia contada con voz, música y montaje.'),
        ('anime', 'Anime 2D', 'Estilo anime con personajes propios.'),
        ('otro', 'Otros estilos', 'Producto, publicidad y formatos cortos.')])
    body = (page_hero(crumbs(('', 'Resultados')), 'Resultados', 'Lo que se puede crear con IA.',
                      'Videos y páginas web producidos con las herramientas y el flujo que usamos. Mira el resultado antes de decidir.',
                      tabs([('videos', 'Videos'), ('webs', 'Páginas web')]))
            + section(head('Videos', 'Producidos con el flujo del programa.') + '<div class="grid-2">' + tiles + '</div>', 'videos')
            + section(head('Páginas web', 'Ejemplos de sitios creados con IA.', 'Páginas publicadas que puedes visitar. Así se ve lo que podemos hacer para tu marca, y lo que aprenderás a construir.')
                      + '<div class="grid-3" data-webs></div>', 'webs', alt=True)
            + section('<div class="note"><strong>Sobre los resultados.</strong> Cada proyecto requiere guion, revisión y corrección. Los videos mostrados son ejemplos de lo que se puede lograr con el método; el resultado de cada alumno depende de su proyecto y de su práctica.</div>'
                      '<div class="grid-2" style="margin-top:32px">'
                      '<div class="card"><h3>¿Quieres aprender a hacerlo?</h3><p>Empieza con la masterclass gratuita y sigue con el programa de video o el curso de páginas web.</p><a class="btn ghost push" href="/academia/" style="align-self:flex-start">Ir a la Academia</a></div>'
                      '<div class="card"><h3>¿Quieres algo así para tu marca?</h3><p>Cuéntanos tu proyecto y te enviamos una propuesta.</p><a class="btn push" href="/servicios/cotizar/" style="align-self:flex-start">Pedir una propuesta</a></div></div>'))
    write('resultados/index.html', 'Resultados', 'Videos y páginas web creados con IA mediante el método de Trax IA Class.', body, 'resultados')


def nosotros():
    photo = '<img src="/assets/eliot.jpg" alt="Eliot Brayan Ttito Carrion">' if (OUT / 'assets' / 'eliot.jpg').exists() else 'EB'
    body = (page_hero(crumbs(('', 'Nosotros')), 'Nosotros', 'Detrás de Trax IA Class hay una persona que prueba y enseña.', 'Un proyecto de aprendizaje y creación con IA, hecho para que cualquiera pueda empezar.')
            + '<section class="section"><div class="container split"><div class="avatar lg">' + photo + '</div><div>' + head('Fundador', 'Eliot Brayan Ttito Carrion')
            + '<p class="muted" style="font-size:1.05rem">Tengo 22 años y me apasiona la inteligencia artificial: la producción de video con IA, la creación de páginas web con IA y descubrir qué se puede hacer con cada herramienta nueva.</p>'
            '<p class="muted" style="font-size:1.05rem;margin-top:14px">Soy estudiante de Administración en la Universidad Continental (Cusco) y de Marketing en el Instituto Superior Khipu. Esa combinación de tecnología, gestión y marketing es la base de cómo diseño las clases y los servicios.</p>'
            '<div class="actions"><a class="btn" data-wa="Hola Eliot, quiero conversar sobre Trax IA Class" href="/contacto/">Escríbeme por WhatsApp</a><a class="btn ghost" data-mail href="/contacto/"></a></div></div></div></section>'
            + section(head('Qué hacemos', 'Dos áreas, separadas a propósito.', 'La Academia enseña. Los Servicios producen por encargo. Cada una tiene su propia página y su propia forma de trabajar.')
                      + '<div class="grid-2">'
                      '<div class="card"><div class="icon">A</div><h3>Academia</h3><p>Masterclass y minicurso gratuitos, programa de video con IA y curso de páginas web con IA.</p><a class="link push" href="/academia/">Ir a la Academia →</a></div>'
                      '<div class="card"><div class="icon">S</div><h3>Servicios</h3><p>Videos con IA, páginas web, agentes y automatización por encargo, para marcas, creadores y startups.</p><a class="link push" href="/servicios/">Ver servicios →</a></div></div>', alt=True)
            + section('<div class="split top"><div>' + head('Cómo trabajamos', 'Tres principios.') + '</div><div class="grid-2" style="grid-template-columns:1fr">'
                      '<div class="card"><h3>Probar antes de enseñar</h3><p>Lo que se enseña sale de proyectos reales y de un flujo que se usa en la práctica.</p></div>'
                      '<div class="card"><h3>Decir qué funciona y qué no</h3><p>Explicamos los límites de las herramientas y los tiempos reales. Sin promesas infladas.</p></div>'
                      '<div class="card"><h3>Empezar fácil</h3><p>Lo básico es gratis y está en español, para que dar el primer paso no cueste nada.</p></div></div></div>')
            + section(band('Estamos en etapa de lanzamiento.', 'Los primeros alumnos y clientes tendrán trato cercano y voz en cómo evoluciona el programa.', '<a class="btn" href="/contacto/">Hablemos</a>'), alt=True))
    write('nosotros/index.html', 'Nosotros', 'Conoce a Eliot Brayan Ttito Carrion, fundador de Trax IA Class: creador de videos y páginas web con IA.', body, 'nosotros')


def contacto():
    form = ('<form class="form-shell" data-form="Contacto Trax IA Class"><div class="form-grid">' + field('nombre', 'Nombre', ac='name') + field('contacto', 'WhatsApp o correo')
            + select('interes', 'Me interesa', INTERESES) + textarea('detalle', 'Cuéntanos un poco más', '¿Qué quieres aprender o crear?')
            + '<div class="field full"><button class="btn" type="submit">Enviar por WhatsApp</button><p class="form-status" role="status" aria-live="polite"></p></div></div></form>')
    izq = (head('Escríbenos', 'Hablemos de tu idea.', 'Respondemos por WhatsApp. Si prefieres correo, también puedes escribirnos.')
           + '<div class="card"><h3>Canales directos</h3><div class="actions" style="margin:10px 0 0"><a class="btn" data-wa="Hola, quiero información sobre Trax IA Class" href="#">WhatsApp</a><a class="btn ghost" data-mail href="#"></a></div></div>'
           '<div class="card" style="margin-top:18px"><h3>Para agilizar la respuesta</h3>' + ticks(['Cuéntanos tu objetivo en pocas líneas', 'Indica fechas o plazos importantes', 'Si es un video, menciona duración y estilo', 'Si es una web, el tipo de negocio y lo que necesitas']) + '</div>'
           '<p class="small muted" style="margin-top:16px">¿Un proyecto para tu empresa? Usa mejor <a class="link" href="/servicios/cotizar/">Pedir propuesta</a>.</p>')
    write('contacto/index.html', 'Contacto', 'Contacta con Trax IA Class por WhatsApp o correo para cursos, videos con IA y páginas web.',
          page_hero(crumbs(('', 'Contacto')), 'Contacto', 'Toda buena colaboración empieza con una conversación.', 'Cuéntanos si quieres aprender, producir un video o crear una página web')
          + '<section class="section"><div class="container grid-2" style="align-items:start"><div>' + izq + '</div>' + form + '</div></section>', '')


def legal():
    upd = '<p class="muted small">Última actualización: 9 de diciembre de 2026.</p>'
    terminos = ('<h2>1. Quiénes somos</h2><p>Trax IA Class es un proyecto de formación y servicios creativos con IA a cargo de Eliot Brayan Ttito Carrion (en adelante, «el titular»), en Perú. Contacto: <span data-email-text></span>.</p>'
                '<h2>2. Uso del sitio</h2><p>Al usar este sitio aceptas estos términos. Los contenidos tienen fines educativos e informativos.</p>'
                '<h2>3. Cursos y materiales</h2><p>La masterclass y el minicurso son gratuitos. El programa de video es de pago único. Los materiales (clases, plantillas, notebook) son de uso personal: no está permitido revenderlos, compartirlos públicamente ni redistribuirlos sin autorización por escrito.</p>'
                '<h2>4. Sin garantía de resultados</h2><p>Los resultados dependen de cada alumno, su proyecto y su práctica. No garantizamos resultados específicos, ingresos ni continuidad visual perfecta en los videos generados.</p>'
                '<h2>5. Herramientas de terceros</h2><p>El programa enseña a usar servicios de terceros (por ejemplo, Kaggle, Google Drive o Flow). Cada alumno es responsable de leer y cumplir los términos y límites de esos servicios, que pueden cambiar. Trax IA Class no revende acceso a esas herramientas.</p>'
                '<h2>6. Precios, pagos y acceso</h2><p>Los precios se muestran en soles y en dólares y pueden cambiar; el precio aplicable es el confirmado por escrito antes del pago. Los datos de pago se envían únicamente por los canales oficiales de Trax IA Class. El acceso privado se entrega tras confirmar el pago.</p>'
                '<h2>7. Devoluciones</h2><p>Al tratarse de contenido digital con acceso inmediato, las condiciones de devolución se acuerdan por escrito antes del pago.</p>'
                '<h2>8. Servicios a medida</h2><p>Los videos, páginas web y automatizaciones por encargo se rigen por la propuesta aceptada: alcance, plazo, precio y número de revisiones (hasta dos rondas incluidas, salvo que se indique otra cosa). El cliente garantiza contar con derechos sobre los materiales que entregue. Trax IA Class no incluye licencias de música u obras de terceros que el cliente no posea.</p>'
                '<h2>9. Propiedad intelectual</h2><p>Los contenidos del sitio y de los programas pertenecen al titular, salvo indicación contraria. Los entregables de un encargo se ceden al cliente según lo acordado en la propuesta.</p>'
                '<h2>10. Ley aplicable</h2><p>Estos términos se rigen por las leyes de la República del Perú.</p>')
    priv = ('<h2>1. Responsable</h2><p>Eliot Brayan Ttito Carrion, titular de Trax IA Class. Contacto: <span data-email-text></span>.</p>'
            '<h2>2. Datos que recopilamos</h2><p>Los que tú nos das al usar los formularios: nombre, correo o WhatsApp, interés y el mensaje que escribas. Si usas el formulario de reclamos, también tu documento de identidad.</p>'
            '<h2>3. Para qué los usamos</h2><ul><li>Responder tus consultas y propuestas.</li><li>Enviarte la guía y avisos sobre clases de Trax IA Class, si lo aceptas.</li><li>Gestionar tu acceso y tus pagos.</li><li>Atender reclamos.</li></ul>'
            '<h2>4. Servicios de terceros</h2><p>Usamos WhatsApp, Google (por ejemplo, Google Sheets para guardar registros) y YouTube para mostrar videos. Cada uno tiene su propia política de privacidad. Los videos de YouTube se cargan solo cuando pulsas reproducir.</p>'
            '<h2>5. Conservación</h2><p>Conservamos tus datos mientras sean necesarios para las finalidades indicadas o hasta que solicites su eliminación.</p>'
            '<h2>6. Tus derechos</h2><p>Puedes solicitar acceso, rectificación, cancelación u oposición respecto de tus datos personales, conforme a la Ley N.º 29733 de Protección de Datos Personales del Perú, escribiendo a <span data-email-text></span>.</p>'
            '<h2>7. Cambios</h2><p>Podemos actualizar esta política. La fecha de última actualización figura arriba.</p>')
    for slug, title, desc, content in [('terminos', 'Términos y condiciones', 'Términos y condiciones de uso de Trax IA Class.', terminos), ('privacidad', 'Política de privacidad', 'Cómo trata Trax IA Class tus datos personales.', priv)]:
        write('legal/%s/index.html' % slug, title, desc,
              page_hero(crumbs(('', title)), 'Legal', title, '').replace('<p class="lead"></p>', '') + '<section class="section"><div class="container"><div class="prose">' + upd + content + '</div></div></section>', '')
    rec = ('<section class="section"><div class="container split top"><div class="prose"><p class="muted">Si tienes un reclamo (disconformidad con el servicio) o una queja (malestar en la atención), regístralo aquí. Responderemos por el medio que indiques, en el menor plazo posible y dentro de los plazos legales.</p>'
           '<h2>Datos del proveedor</h2><p>Trax IA Class · Titular: Eliot Brayan Ttito Carrion · Correo: <span data-email-text></span></p></div>'
           '<form class="form-shell" data-form="Reclamo o queja" data-via="mail"><div class="form-grid">' + field('nombre', 'Nombre completo', ac='name') + field('documento', 'DNI o documento') + field('contacto', 'Correo o teléfono', full=True)
           + select('tipo', 'Tipo', ['Reclamo', 'Queja', 'Sugerencia']) + textarea('detalle', 'Detalle', 'Describe lo ocurrido y qué solución esperas.')
           + '<div class="field full"><button class="btn" type="submit">Preparar correo</button><p class="form-status" role="status" aria-live="polite"></p></div></div></form></div></section>')
    write('legal/reclamos/index.html', 'Reclamos y sugerencias', 'Registra un reclamo, queja o sugerencia sobre Trax IA Class.',
          page_hero(crumbs(('', 'Reclamos y sugerencias')), 'Atención al cliente', 'Reclamos y sugerencias.', 'Tu opinión nos ayuda a mejorar.') + rec, '')


def notfound():
    write('404.html', 'Página no encontrada', 'La página que buscas no existe.',
          '<section class="section"><div class="container" style="text-align:center;padding:60px 0"><span class="eyebrow">Error 404</span><h1 style="margin:14px 0 16px">No encontramos esa página.</h1><p class="lead" style="margin:0 auto 28px">Puede que el enlace haya cambiado.</p><a class="btn" href="/">Volver al inicio</a></div></section>', '', 'noindex')


def build():
    resultados(); nosotros(); contacto(); legal(); notfound()
