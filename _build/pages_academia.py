from lib import *
from pages_cuenta import CATALOGO, LINEAS

AC = '/academia/'


def ac_crumbs(*tail):
    return crumbs(('/academia/', 'Academia'), *tail)


def launch_line():
    return '<p class="launch hide" data-launch></p>'


def dock_bar(name, key):
    """Barra de compra fija (solo móvil, aparece al bajar)."""
    return ('<div class="buy-dock"><div><small>%s</small><b data-price="%s"></b></div><a class="btn gold small" href="#precio">Reservar mi cupo</a></div>' % (name, key))


def pack_section(current=''):
    """Pack de los dos cursos: sube el valor de la compra. `current` = curso de la página que lo muestra."""
    otro = {'web': 'el programa de video', 'video': 'el curso de web', '': 'los dos programas'}[current]
    box = ('<div class="plan featured pack" data-buybox><span class="badge paid">Pack: video + páginas web</span><h3>Los dos programas, con ahorro</h3>'
           '<div class="price"><span class="amt" data-price="pack">S/ 135</span><span class="per">pago único · ahorras <b data-ahorro>S/ 33</b></span></div>'
           + ticks(['Programa: Genera videos con IA (8 módulos + 2 extras)', 'Curso: Crea páginas web con IA (8 módulos)', 'Plantillas, notebook y consultas por WhatsApp en ambos'])
           + checkout_btn('Quiero el pack', 'pack', 'Hola, quiero el Pack: video + páginas web', interes='pack')
           + '<p class="small muted" data-manual>Entras con Google, eliges Yape/QR o tarjeta y listo. Con tarjeta el acceso se activa solo.</p>'
           '<p class="small muted hide" data-auto>Pago seguro en la plataforma de pago. Recibes el acceso al confirmar.</p></div>')
    return split(head('Pack', 'Suma %s y paga menos.' % otro, 'Quien crea videos y páginas web con IA puede ofrecer más cosas a la vez. Con el pack pagas una sola vez y ahorras frente a comprarlos por separado.'),
                 box, id_='pack', alt=True)


def espec_grid():
    """Cursos especializados (y tronco común) en tarjetas compactas; llevan al temario y la comparación de cada uno."""
    out = ''
    for key, name, sub in LINEAS:
        cs = [c for c in CATALOGO if c[1] == key and c[0] not in ('video-ia', 'web-ia')]
        if not cs: continue
        out += '<h3 class="line-h">%s <span class="muted small">· %s</span></h3><div class="grid-3">' % (name, sub)
        out += ''.join('<a class="card minic" href="/academia/especializados/#%s"><b>%s</b><span class="muted small">%s</span><span class="price"><span class="amt" style="font-size:1.4rem">S/ %d</span> <small>pago único</small></span><span class="link">Ver temario y precio →</span></a>' % (c[0], c[2], c[3], c[4]) for c in cs)
        out += '</div>'
    return out


# ============================================================ HUB DE LA ACADEMIA
def hub():
    etapa1 = section(
        head('Etapa 1 · Gratis', 'Empieza aquí. No necesitas pagar nada.', 'Dos recursos gratuitos para entender la IA y practicar con herramientas reales. Sirven para las dos especialidades.')
        + '<div class="grid-2">' + course_card(COURSES['masterclass']) + course_card(COURSES['minicurso']) + '</div>', 'etapa1')

    video_track = ('<div class="card gold track"><span class="badge paid">Programa estrella · de pago</span><h3>Especialidad en video con IA</h3>'
                   '<p>Para quien quiere producir sus propios videos: historias, anuncios o contenido para redes.</p>'
                   + ticks(['Flujo completo, de la idea al archivo final', 'Notebook y plantillas incluidos', 'Resultado: un video de 1 minuto terminado'])
                   + '<div class="price"><span class="amt" data-price="programa" style="font-size:2rem">S/ 99</span><span class="per">pago único · primeros alumnos</span></div>'
                   '<a class="btn gold push" href="/academia/video-ia/">Ver el programa</a></div>')
    web_track = ('<div class="card gold track"><span class="badge paid">Ya disponible · de pago</span><h3>Especialidad en páginas web con IA</h3>'
                 '<p>Para quien quiere crear su propia página, o aprender a ofrecerla a marcas nuevas.</p>'
                 + ticks(['Planificar, diseñar, construir y publicar', 'WhatsApp, formularios y agente de IA', 'Resultado: una página real publicada'])
                 + '<div class="price"><span class="amt" data-price="web" style="font-size:2rem">S/ 69</span><span class="per">pago único · primeros alumnos</span></div>'
                 '<a class="btn gold push" href="/academia/web-ia/">Ver el curso</a></div>')
    etapa2 = section(head('Etapa 2 · Elige tu especialidad', 'Cuando quieras producir, no solo aprender.',
                          'Cada especialidad tiene su propia página y su temario. Puedes elegir una o llevarte las dos con ahorro.')
                     + '<div class="grid-2">' + video_track + web_track + '</div>'
                     '<p class="note gold" style="margin-top:22px"><strong>¿Las dos?</strong> El pack de video + páginas web cuesta <b data-price="pack">S/ 135</b> en pago único. <a class="link" href="/academia/precios/#pack">Ver el pack →</a></p>', 'etapa2', alt=True)

    espec = section(head('Etapa 3 · Cursos especializados', 'Un curso por proyecto, incluido el tronco común.',
                         'Cada uno tiene su temario, lo que obtienes y cuánto cuesta en el mercado frente a lo que pagas aquí. Pago único; si ya compraste uno, el siguiente tiene 20% de descuento.')
                    + espec_grid() + '<p style="margin-top:24px"><a class="btn gold" href="/academia/especializados/">Ver todos los cursos especializados</a></p>', 'especializados')

    guia = section(head('¿No sabes cuál elegir?', 'Una guía rápida.') + '<div class="grid-4">'
                   '<div class="card"><h3>Si recién empiezas</h3><p>Ve a la masterclass gratuita. En una hora tendrás una base sólida y ejemplos reales.</p><a class="link push" href="/academia/masterclass/">Ir a la masterclass →</a></div>'
                   '<div class="card"><h3>Si ya usas IA y quieres practicar</h3><p>El minicurso te da herramientas y plantillas para aplicar de inmediato en tu trabajo o negocio.</p><a class="link push" href="/academia/minicurso/">Ir al minicurso →</a></div>'
                   '<div class="card gold"><h3>Si quieres producir videos</h3><p>El programa te lleva de la idea al video terminado con un flujo completo.</p><a class="link push" href="/academia/video-ia/">Ver el programa →</a></div>'
                   '<div class="card gold"><h3>Si quieres crear páginas web</h3><p>El curso te lleva de la idea a una página publicada, con WhatsApp, formulario y agente.</p><a class="link push" href="/academia/web-ia/">Ver el curso →</a></div></div>')

    servicios = section(band('¿Prefieres que lo hagamos por ti?', 'El estudio produce videos, páginas web y automatizaciones por encargo, con el mismo método que enseñamos aquí.',
                             '<a class="btn" href="/servicios/">Ver servicios</a>'), pad_top=False)

    write('academia/index.html', 'Academia de IA: cursos gratis y programas',
          'La Academia de Trax IA Class: masterclass y minicurso gratuitos, programa para generar videos con IA y curso de páginas web con IA.',
          page_hero(ac_crumbs(('', 'Tu ruta')), 'Academia', 'Una ruta clara para aprender IA y crear con ella.',
                    'Primero lo gratuito, para entender y practicar. Después eliges una especialidad: producir videos o crear páginas web.',
                    '<div class="actions"><a class="btn" href="/academia/masterclass/">Empezar con la masterclass</a><a class="btn gold" href="/academia/precios/">Ver programas y precios</a></div>', orb=True)
          + etapa1 + etapa2 + espec + guia + servicios, 'academia')


# ============================================================ MASTERCLASS (landing gratis)
def masterclass():
    temario = [('0–5 min', 'Qué es la IA y qué puedes hacer hoy', 'Ejemplos reales para entender el panorama sin tecnicismos.'),
               ('5–20 min', 'Usar un asistente de IA', 'Cómo pedir bien. Dos ejercicios de prompts para practicar.'),
               ('20–35 min', 'Imágenes y video con IA', 'Herramientas gratuitas y primeras pruebas.'),
               ('35–45 min', 'IA para tu negocio o tus tareas', 'Presentaciones, textos y redes sociales.'),
               ('45–55 min', 'Qué se puede crear y cómo seguir', 'Resultados reales de producción con IA y las rutas para avanzar si quieres ir más lejos.')]
    tl = '<div class="table-wrap"><table><thead><tr><th>Tramo</th><th>Contenido</th></tr></thead><tbody>' + ''.join(
        '<tr><td>%s</td><td><b style="color:var(--ink)">%s</b><br><span class="muted">%s</span></td></tr>' % (t, a, b) for t, a, b in temario) + '</tbody></table></div>'
    hero = ('<section class="page-hero"><div class="container hero2"><div>' + ac_crumbs(('', 'Masterclass')) + '<span class="badge free">Gratis</span>'
            '<h1 style="margin:14px 0 16px">Masterclass: IA desde cero</h1><p class="lead">Una clase para entender qué se puede hacer hoy con inteligencia artificial, aprender a pedir mejor y aplicarla a tus tareas o tu negocio.</p>'
            + chips(['45–60 min', 'Principiante', 'Clase grabada', 'Sin registro para verla'])
            + '<div class="actions"><a class="btn" href="#video">Ver la masterclass</a><a class="btn ghost" href="#guia">Recibir la guía de prompts</a>' + save_btn('masterclass') + '</div>'
            + tabs([('temario', 'Temario'), ('llevas', 'Qué te llevas'), ('guia', 'Guía gratis')])
            + '</div><div class="hero-media"><div id="video">' + video('masterclass', 'Masterclass: IA desde cero', 'Masterclass disponible muy pronto', 'Déjanos tu contacto abajo y te avisamos') + '</div>' + cta_after_video() + '</div></div></section>')
    contenido = split('<div>' + head('Temario', 'Lo que vas a ver, minuto a minuto.') + tl + '</div>',
                      '<div><div class="card"><h3>Qué necesitas</h3>' + ticks(['Un celular o computadora con internet', 'Ganas de probar: no hace falta experiencia previa', 'Una cuenta de correo (para las herramientas gratuitas)']) + '</div>'
                      '<div class="card" id="llevas" style="margin-top:18px"><h3>Qué te llevas</h3>' + ticks(['Una guía de prompts básicos', 'Lista de herramientas gratuitas', 'Ejercicios para practicar con tus propios temas']) + '</div></div>', id_='temario')
    form = split(head('Material descargable', 'Recibe la guía de prompts y los siguientes pasos.',
                      'Déjanos tu nombre y correo. Al registrarte te mostramos qué puedes hacer después de la clase. Solo te escribiremos sobre las clases y materiales de Trax IA Class.'),
                 '<form class="form-shell" data-form="Registro masterclass gratuita" data-via="sheet" data-next="/academia/masterclass/siguiente/"><div class="form-grid">'
                 + field('nombre', 'Nombre', ac='name') + field('contacto', 'Correo', 'email', ac='email') + consent()
                 + '<div class="field full"><button class="btn" type="submit">Quiero la guía</button><p class="form-status" role="status" aria-live="polite"></p></div></div></form>',
                 id_='guia', alt=True)
    sell = section(head('Cuando quieras ir más lejos', 'Si prefieres crear, no solo aprender.', 'La masterclass es el punto de partida. Estos dos programas te llevan a un proyecto terminado, paso a paso.')
                   + '<div class="grid-2">' + course_card(COURSES['video']) + course_card(COURSES['web']) + '</div>'
                   '<p class="muted small" style="margin-top:18px">Desde <b style="color:var(--ink)" data-price="programa">S/ 99</b> · pago único · <a class="link" href="/academia/precios/">Ver precios y pack</a></p>')
    after = section('<p class="muted" style="text-align:center">¿Ya viste la clase? <a class="link" href="/academia/masterclass/siguiente/">Mira qué puedes hacer ahora →</a></p>', pad_top=False)
    write('academia/masterclass/index.html', 'Masterclass gratuita: IA desde cero',
          'Masterclass gratuita de 45 a 60 minutos para aprender IA desde cero: prompts, imágenes, video, presentaciones y aplicaciones para tu negocio.',
          hero + contenido + instructor_block() + form + sell + after, 'academia')


# ============================================================ ¿Y AHORA QUÉ? (después de la masterclass)
def siguiente():
    hero = page_hero(ac_crumbs(('/academia/masterclass/', 'Masterclass'), ('', '¿Y ahora qué?')), 'Después de la masterclass', '¿Y ahora qué?',
                     'Ya viste la clase. Estos son los siguientes pasos, en orden. Puedes quedarte solo con los gratuitos.',
                     '<div class="actions"><a class="btn" data-guia href="#">Descargar la guía de prompts</a></div>'
                     '<p class="small muted" data-guia-none>La guía te llegará a tu correo o por WhatsApp. Si no la recibes, escríbenos y te la enviamos.</p>')
    paso1 = section('<div class="split top"><div>' + head('Paso 1 · Esta semana', 'Practica con el minicurso.',
                    'Cinco clases cortas, cada una con un ejercicio y un descargable. Es gratuito y te deja listo para cualquiera de las dos especialidades.')
                    + '<div class="actions"><a class="btn" href="/academia/minicurso/">Ir al minicurso</a></div></div>'
                    '<div class="card">' + ticks(['Herramientas gratuitas y prompts que funcionan', 'Presentaciones con IA y un agente en tu web', 'Un formulario conectado a una hoja de cálculo']) + '</div></div>')
    paso2 = section(head('Paso 2 · Pasa de aprender a crear', 'Convierte lo que viste en un proyecto terminado.',
                         'La masterclass te mostró lo que se puede hacer. Estos programas te enseñan a hacerlo paso a paso, con plantillas, un entregable por módulo y consultas por WhatsApp.')
                    + '<div class="grid-2">' + course_card(COURSES['video']) + course_card(COURSES['web']) + '</div>'
                    '<div class="actions"><a class="btn gold" href="/academia/video-ia/#precio">Reservar programa de video · <span data-price="programa">S/ 99</span></a>'
                    '<a class="btn" href="/academia/web-ia/#precio">Reservar curso de web · <span data-price="web">S/ 69</span></a>'
                    '<a class="btn ghost" href="/academia/precios/#pack">Pack de los dos · <span data-price="pack">S/ 135</span></a></div>'
                    '<p class="muted small launch hide" data-launch></p>'
                    '<p class="muted small">Pago único, sin suscripción. Precio especial para los primeros alumnos. Lo gratuito sigue disponible aunque no compres nada.</p>', alt=True)
    paso3 = section('<div class="split top"><div>' + head('Si prefieres delegarlo', 'También podemos hacerlo por ti.',
                    'Videos, páginas web y agentes de IA por encargo, con propuesta antes de empezar.') + '<div class="actions"><a class="btn ghost" href="/servicios/">Ver servicios</a></div></div>'
                    '<div class="card"><h3>Qué sigue</h3><p>Uno o dos días después te escribiremos con un recurso útil y una línea sobre el programa. Nada más. Si tienes dudas antes, escríbenos.</p>'
                    '<a class="btn ghost push" data-wa="Hola, vi la masterclass y tengo una duda" href="/contacto/" style="align-self:flex-start">Escribir por WhatsApp</a></div></div>')
    write('academia/masterclass/siguiente/index.html', '¿Y ahora qué? Siguientes pasos tras la masterclass',
          'Qué hacer después de la masterclass: la guía, el minicurso gratuito y las especialidades de video y páginas web.', hero + paso1 + paso2 + paso3, 'academia', 'noindex')


# ============================================================ MINICURSO
def minicurso():
    clases = [('1. IAs gratuitas', 'Qué existe para texto, imagen, video y voz, y cómo elegir.', 'Comparar dos asistentes con la misma tarea', 'Lista de herramientas'),
              ('2. Prompts para cada cosa', 'Estructura de un buen prompt y variantes para texto, imagen, video y guion.', 'Escribir tres prompts propios', 'Banco de plantillas de prompts'),
              ('3. Presentaciones', 'De la idea a una presentación con IA.', 'Presentación de 6 diapositivas sobre tu negocio', 'Plantilla de presentación'),
              ('4. Agente de IA en tu web', 'Qué es, qué puede responder y cómo se añade.', 'Un agente con cinco preguntas frecuentes', 'Plantilla de preguntas y respuestas'),
              ('5. Web con Excel', 'Enviar los datos de un formulario a una hoja de cálculo.', 'Un registro que llega a una hoja', 'Plantilla de hoja')]
    tabla = '<div class="table-wrap"><table><thead><tr><th>Clase</th><th>Qué aprendes</th><th>Ejercicio</th><th>Descargable</th></tr></thead><tbody>' + ''.join(
        '<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % c for c in clases) + '</tbody></table></div>'
    hero = ('<section class="page-hero"><div class="container hero2"><div>' + ac_crumbs(('', 'Minicurso')) + '<span class="badge free">Gratis</span>'
            '<h1 style="margin:14px 0 16px">Minicurso: herramientas y prompts de IA</h1><p class="lead">Cinco clases cortas para aplicar IA desde hoy: herramientas gratuitas, prompts que funcionan, presentaciones y una web conectada a una hoja de cálculo.</p>'
            + chips(['5 clases de 5–10 min', 'Principiante', 'Con ejercicios y plantillas'])
            + '<div class="actions"><a class="btn" href="#clases">Ver las clases</a><a class="btn ghost" data-wa="Hola, quiero acceso al minicurso gratuito de IA" href="/contacto/">Pedir acceso</a>' + save_btn('minicurso') + '</div>'
            + tabs([('clases', 'Clases'), ('siguiente', 'Después del minicurso')])
            + '</div><div class="hero-media">' + video('minicurso', 'Minicurso de IA', 'Minicurso disponible muy pronto', 'Pide acceso y te avisamos') + cta_after_video('¿Listo para el siguiente nivel?', 'Con el minicurso ya practicas. Los programas te llevan a un proyecto terminado.') + '</div></div></section>')
    cuerpo = section(head('Contenido', 'Cinco clases, cada una con un ejercicio y un descargable.') + tabla
                     + '<div class="note" style="margin-top:20px"><strong>Cierre opcional:</strong> una página simple con un formulario conectado a una hoja de cálculo, para poner todo en práctica.</div>', 'clases')
    sig = section(head('Después del minicurso', 'Ya practicaste. Ahora crea un proyecto completo.', 'Estos programas llevan lo que viste a un resultado terminado: un video de 1 minuto o una página web publicada. Lo gratuito se queda aquí para que lo repitas.')
                  + '<div class="grid-2">' + course_card(COURSES['video']) + course_card(COURSES['web']) + '</div>'
                  '<div class="actions"><a class="btn gold" href="/academia/video-ia/#precio">Reservar programa de video</a><a class="btn" href="/academia/web-ia/#precio">Reservar curso de web</a><a class="btn ghost" href="/academia/precios/#pack">Pack de los dos con ahorro</a></div>', 'siguiente', alt=True)
    write('academia/minicurso/index.html', 'Minicurso gratuito de herramientas y prompts de IA',
          'Cinco clases cortas y gratuitas: IAs gratuitas, prompts, presentaciones, agente de IA en tu web y formularios conectados a Excel.', hero + cuerpo + instructor_block() + sig, 'academia')


# ============================================================ PROGRAMA DE VIDEO (landing de venta, producto estrella)
def programa_video():
    mods = [('0', 'Configuración', 'Cuenta de Kaggle, Drive, importar el notebook y activar la GPU.', 'Entregable: clip de prueba de 5 s'),
            ('1', 'Idea y guion', 'De la idea a la historia, escenas y tomas, con ayuda de IA.', 'Entregable: guion de 1 minuto'),
            ('2', 'Personajes e imágenes maestras', 'Diseño de personajes y escenarios, imágenes de referencia y consistencia.', 'Entregable: ficha y referencias aprobadas'),
            ('3', 'Prompts y unidades de 5 s', 'Dividir el proyecto en capítulos, escenas, tomas y unidades; escribir el prompt de cada una.', 'Entregable: tabla de unidades completa'),
            ('4', 'Lanzar el motor y dejarlo correr', 'Ejecutar el notebook, qué hacer mientras corre, cuota semanal y qué hacer si la sesión se corta.', 'Entregable: video de 1 minuto generado'),
            ('5', 'Revisar y corregir con IA', 'Revisar por escena, listar lo que no gusta, ajustar prompts y rehacer solo esas unidades.', 'Entregable: video corregido'),
            ('6', 'Voces, sonido y montaje', 'Voces, música y efectos con herramientas gratuitas; ensamblado y sincronización.', 'Entregable: video ensamblado'),
            ('7', 'Exportar y publicar', 'Formatos, publicación y organización del proyecto en Drive.', 'Entregable: archivo final publicado')]
    tl = '<div class="timeline">' + ''.join(
        '<div class="tl notn"><div class="icon" style="width:40px;height:40px;border-radius:12px">%s</div><div><h3>%s</h3><p>%s</p><span class="tm">%s</span></div></div>' % m for m in mods) + '</div>'
    extras = '<p class="small muted" style="margin-top:14px">Más 2 extras: Flow como herramienta independiente y videos de producto en lote.</p>'

    etapas = [('Idea y guion', 'Una historia clara, dividida en escenas y tomas.'),
              ('Personajes e imágenes maestras', 'Consistencia visual aprobada antes de generar.'),
              ('Prompts y unidades', 'El proyecto listo para producirse por partes.'),
              ('Lanzar el motor', 'Tu tiempo es preparar y revisar, no esperar.'),
              ('Revisar y corregir', 'Rehaces solo lo que no te convence.'),
              ('Voces, sonido y montaje', 'Un video completo y ensamblado.'),
              ('Exportar y publicar', 'Un archivo final y un proyecto que puedes repetir.')]
    flow = '<ol class="flow">' + ''.join('<li><div><b>%s</b><span>%s</span></div></li>' % e for e in etapas) + '</ol>'

    precio = ('<div class="plan featured" id="precio" data-buybox><span class="badge paid">Precio para los primeros alumnos · pago único</span>'
              '<div class="price"><span class="amt" data-price="programa">S/ 99</span><span class="per">pago único</span></div>' + launch_line() +
              '<div class="seg" role="group" aria-label="Moneda"><button type="button" data-cur="PEN" aria-pressed="true">Perú · S/</button><button type="button" data-cur="USD" aria-pressed="false">Internacional · US$</button></div>'
              + ticks(['8 módulos con clases paso a paso', 'Notebook de trabajo y guía de uso', 'Plantillas de guion, personajes, prompts y checklist',
                       'Extras: Flow como herramienta independiente y videos de producto en lote', 'Acceso privado a las clases, para verlas cuando quieras', 'Consultas por WhatsApp durante el programa'])
              + '<div data-cur-only="PEN"><p class="small muted" style="margin-bottom:8px">Paga con</p><div class="pay"><span>Yape</span><span>Plin</span><span>QR</span><span>Tarjeta (Mercado Pago)</span></div></div>'
              '<div data-cur-only="USD" class="hide"><p class="small muted" style="margin-bottom:8px">Paga con</p><div class="pay"><span>Tarjeta internacional (Mercado Pago)</span></div></div>'
              + checkout_btn() +
              '<p class="small muted" data-manual>Entras con Google, eliges Yape/QR o tarjeta y listo. Con tarjeta el acceso se activa solo.</p>'
              '<p class="small muted hide" data-auto>Pago seguro en la plataforma de pago. Recibes el acceso al confirmar.</p></div>')

    hero = ('<section class="page-hero gold"><div class="container hero2"><div>' + ac_crumbs(('', 'Programa de video con IA')) + '<span class="badge paid">Programa estrella</span>'
            '<h1 style="margin:14px 0 16px">Programa: Genera videos con IA</h1><p class="lead">Aprende un flujo de trabajo completo: preparas la idea, el guion y los personajes, lanzas el proceso, lo dejas correr y al final corriges solo lo que no te convence.</p>'
            + chips(['8 módulos + 2 extras', 'Intermedio', 'Notebook incluido', 'Resultado: un video de 1 minuto'])
            + '<div class="actions"><a class="btn gold" href="#precio">Reservar mi cupo</a><a class="btn ghost" href="/academia/masterclass/">Primero ver la masterclass gratis</a>' + save_btn('video') + '</div>'
            + tabs([('lograras', 'Qué lograrás'), ('metodo', 'El método'), ('temario', 'Temario'), ('para-quien', 'Para quién es'), ('precio', 'Precio'), ('preguntas', 'Preguntas')])
            + '</div><div>' + video('otro', 'Ejemplo de video hecho con el programa', 'Ejemplo de resultado', 'Se publica pronto') + '</div></div></section>')

    obj = split(head('Qué lograrás', 'Terminar un video de 1 minuto y saber escalar el proceso.',
                     'Al terminar sabrás pasar de un video de 1 minuto a episodios más largos, usando tu propia cuenta y tu propio ritmo.')
                + ticks(['Tener un flujo repetible, de la idea al archivo final', 'Crear personajes y escenarios consistentes', 'Escribir prompts por unidades de 5 segundos',
                         'Dejar correr el proceso y corregir solo lo necesario', 'Montar voces, música y efectos con herramientas gratuitas']), precio, id_='lograras')

    metodo = section(head('El método', 'Un flujo repetible de siete etapas, de la idea al video publicado.',
                          'No son herramientas sueltas: es un proceso que repites en cada proyecto. Aquí ves las etapas; el detalle de cada una está dentro del programa.')
                     + flow
                     + '<div class="note gold" style="margin-top:22px"><strong>Dentro del programa:</strong> las clases de cada etapa, el notebook de trabajo y su guía, las plantillas de guion, personajes y prompts, el checklist de calidad y cómo corregir con IA sin rehacerlo todo.</div>', 'metodo', alt=True)

    temario = section(head('Temario', 'Un proceso guiado, de la configuración a la publicación.') + tl + extras, 'temario')

    quien = section(head('Para quién es', 'Para ti si…, y no para ti si…', 'Preferimos que decidas con claridad antes de pagar.')
                    + '<div class="grid-2"><div class="card"><h3>Es para ti si</h3>' + ticks([
                        'Quieres producir tus propios videos con IA: historias, anuncios o contenido', 'Prefieres un proceso guiado a probar herramientas sueltas',
                        'Puedes dedicar entre 9 y 18 horas de trabajo en total, más una noche de proceso', 'Tienes una computadora con navegador e internet'])
                    + '</div><div class="card"><h3>No es para ti si</h3>' + crosses([
                        'Esperas videos perfectos sin revisarlos: el método reduce el trabajo, no lo elimina', 'Buscas producción ilimitada: la GPU gratuita tiene cuota semanal',
                        'Necesitas un certificado: no emitimos certificados',
                        'Prefieres que otra persona lo haga: mira los <a class="link" href="/servicios/videos/">servicios de video</a>']) + '</div></div>', 'para-quien', alt=True)

    req = section('<div class="grid-2"><div class="card"><h3>Requisitos</h3>' + ticks([
        'Computadora con navegador e internet', 'Una cuenta de Google (Drive) y una cuenta gratuita de Kaggle', 'No necesitas GPU propia ni experiencia previa en programación', 'Haber visto la masterclass ayuda, pero no es obligatorio'])
        + '<p class="small muted">Tiempo estimado de trabajo: de 9 a 18 horas en total, más una noche de proceso. Depende de tu ritmo.</p></div>'
        '<div class="card"><h3>Lo que conviene saber</h3><p>Kaggle ofrece unas 30 horas de GPU semanales gratuitas por cuenta, suficientes para unos 33 minutos de video terminado por semana. Es una estimación, no una garantía: la cuota es limitada y la disponibilidad no está garantizada a toda hora.</p>'
        '<p>Los resultados requieren revisión: en videos largos pueden cambiar rostros, ropa o color, y puede que debas rehacer algunas unidades. El programa te enseña a hacerlo de forma eficiente. Las herramientas de terceros pueden cambiar sus límites; el método se adapta.</p></div></div>')

    pre = split(head('Preguntas', 'Antes de decidir.'), faq([
        ('¿El precio es mensual?', 'No. Es un pago único por el programa. No hay suscripción ni cargos recurrentes.'),
        ('¿Hasta cuándo dura el precio de los primeros alumnos?', 'Es el precio del primer grupo de alumnos. Después pasa al precio regular, que ves tachado junto al monto.'),
        ('¿Tengo que pagar la GPU?', 'No. Trabajas con la cuota gratuita de tu propia cuenta de Kaggle. Si decides usar herramientas de pago, es opcional.'),
        ('¿Puedo probar antes?', 'Sí: la masterclass y el minicurso son gratuitos y te dan una base de cómo trabajamos.'),
        ('¿Cómo recibo el acceso?', 'Después de confirmar tu pago recibes el acceso privado por WhatsApp o correo.'),
        ('¿Y si tengo dudas durante el programa?', 'Puedes escribirnos por WhatsApp.'),
        ('¿Hay devolución?', 'Al ser contenido digital con acceso inmediato, las condiciones de devolución se acuerdan por escrito antes del pago. Consúltalas por WhatsApp.')]), id_='preguntas', alt=True)

    cierre = section(band('¿Listo para producir tu primer video?', 'Reserva tu cupo con el precio de primeros alumnos, o empieza antes con la masterclass gratuita.',
                          '<a class="btn gold" href="#precio">Reservar mi cupo</a>'), pad_top=False)
    write('academia/video-ia/index.html', 'Programa: Genera videos con IA',
          'Programa para producir tus propios videos con IA: guion, personajes, generación, corrección y montaje. Incluye notebook y plantillas. Pago único.',
          hero + obj + section(head('Qué incluye', 'Todo lo que recibes.') + includes([('▶', 'Clases en video', 'Paso a paso, para verlas cuando quieras'), ('⬇', 'Material descargable', 'Plantillas y recursos de trabajo'), ('✓', 'Un entregable por módulo', 'Terminas cada etapa con algo concreto'), ('☎', 'Consultas por WhatsApp', 'Resuelves dudas durante el curso')]), pad_top=False) + metodo + temario + quien + req + instructor_block() + pack_section('video') + pre + cierre + dock_bar('Programa de video', 'programa'), 'academia')


# ============================================================ CURSO DE WEB (landing de venta)
def curso_web():
    mods = [('1', 'Preparación y plan', 'Cuentas y herramientas gratuitas; objetivo, público y estructura de tu página.', 'Entregable: mapa de la página'),
            ('2', 'Textos con IA', 'Mensajes, secciones y llamadas a la acción que explican lo que ofreces.', 'Entregable: textos aprobados'),
            ('3', 'Diseño y estilo', 'Colores, tipografía e imágenes con una línea visual coherente.', 'Entregable: guía de estilo'),
            ('4', 'Construcción de la página', 'Armar la página con ayuda de IA, pensada para celular.', 'Entregable: página funcionando'),
            ('5', 'WhatsApp y formularios', 'Contacto directo y datos que llegan solos a una hoja de cálculo.', 'Entregable: formulario conectado'),
            ('6', 'Agente de IA en tu web', 'Un agente que responde preguntas frecuentes de tus visitantes.', 'Entregable: agente con 5 preguntas'),
            ('7', 'Dominio y publicación', 'Elegir un dominio, publicar y comprobar que todo funciona.', 'Entregable: página publicada'),
            ('8', 'Ofrecerla a marcas nuevas', 'Cómo presentar una propuesta, fijar un precio y conseguir tu primer cliente.', 'Entregable: propuesta modelo')]
    tl = '<div class="timeline">' + ''.join(
        '<div class="tl notn"><div class="icon" style="width:40px;height:40px;border-radius:12px">%s</div><div><h3>%s</h3><p>%s</p><span class="tm">%s</span></div></div>' % m for m in mods) + '</div>'
    lograras = ('<div class="card gold"><h3>Lo que construirás</h3>' + ticks([
        'Una página real, publicada y optimizada para celular', 'Botón de WhatsApp y formulario conectado a una hoja', 'Un agente que responde preguntas frecuentes',
        'Una propuesta para ofrecer páginas a marcas nuevas'])
        + '<div class="price"><span class="amt" data-price="web" style="font-size:2.2rem">S/ 69</span><span class="per">pago único</span></div>' + launch_line()
        + '<a class="btn gold" href="#precio" style="align-self:flex-start">Reservar mi cupo</a></div>')
    hero = ('<section class="page-hero"><div class="container hero2"><div>' + ac_crumbs(('', 'Curso de páginas web con IA')) + '<span class="badge paid">Ya disponible</span>'
            '<h1 style="margin:14px 0 16px">Crea y publica tu propia página web con IA.</h1><p class="lead">Un curso paso a paso para planificar, diseñar, construir y publicar una página real, con WhatsApp, formularios y un agente. Después, aprende a ofrecerla a marcas nuevas.</p>'
            + chips(['8 módulos', 'Intermedio', 'Página real publicada', 'Pago único'])
            + '<div class="actions"><a class="btn gold" href="#precio">Reservar mi cupo</a><a class="btn ghost" href="/academia/minicurso/">Probar el minicurso gratis</a>' + save_btn('web') + '</div>'
            + tabs([('lograras', 'Qué lograrás'), ('temario', 'Temario'), ('para-quien', 'Para quién es'), ('precio', 'Precio'), ('instructor', 'Instructor'), ('preguntas', 'Preguntas')])
            + '</div><div>' + lograras + '</div></div></section>')
    precio = ('<div class="plan featured" id="precio" data-buybox><span class="badge paid">Precio para los primeros alumnos · pago único</span>'
              '<div class="price"><span class="amt" data-price="web">S/ 69</span><span class="per">pago único</span></div>' + launch_line()
              + '<div class="seg" role="group" aria-label="Moneda"><button type="button" data-cur="PEN" aria-pressed="true">Perú · S/</button><button type="button" data-cur="USD" aria-pressed="false">Internacional · US$</button></div>'
              + ticks(['8 módulos con clases paso a paso', 'Un entregable al final de cada módulo', 'Plantillas de textos, estructura y propuesta', 'Acceso privado a las clases, para verlas cuando quieras', 'Consultas por WhatsApp durante el curso'])
              + '<div data-cur-only="PEN"><p class="small muted" style="margin-bottom:8px">Paga con</p><div class="pay"><span>Yape</span><span>Plin</span><span>QR</span><span>Tarjeta (Mercado Pago)</span></div></div>'
              '<div data-cur-only="USD" class="hide"><p class="small muted" style="margin-bottom:8px">Paga con</p><div class="pay"><span>Tarjeta internacional (Mercado Pago)</span></div></div>'
              + checkout_btn('Reservar mi cupo', 'web', 'Hola, quiero reservar mi cupo en el Curso: Crea páginas web con IA', interes='web-curso') +
              '<p class="small muted" data-manual>Entras con Google, eliges Yape/QR o tarjeta y listo. Con tarjeta el acceso se activa solo.</p>'
              '<p class="small muted hide" data-auto>Pago seguro en la plataforma de pago. Recibes el acceso al confirmar.</p></div>')
    obj = split(head('Qué lograrás', 'Terminar con una página tuya, publicada y funcionando.',
                     'No es teoría: cada módulo termina en algo que puedes ver y usar. Al final tienes una página real y sabes cómo repetir el proceso para otros.')
                + ticks(['Planificar una página con objetivo, público y estructura', 'Escribir textos claros con ayuda de IA', 'Construirla pensando primero en el celular',
                         'Conectar WhatsApp y un formulario que guarda los datos en una hoja', 'Añadir un agente que responde preguntas frecuentes', 'Elegir un dominio y publicarla']), precio, id_='lograras')
    temario = section(head('Temario', 'De la idea a una página publicada, en 8 módulos.') + tl, 'temario', alt=True)
    quien = section(head('Para quién es', 'Para ti si…, y no para ti si…', 'Preferimos que decidas con claridad antes de pagar.')
                    + '<div class="grid-2"><div class="card"><h3>Es para ti si</h3>' + ticks([
                        'Quieres una página para tu negocio, marca o proyecto', 'Quieres aprender a ofrecer páginas a marcas nuevas', 'Prefieres construir con ayuda de IA antes que partir de cero', 'Tienes una computadora con navegador e internet'])
                    + '</div><div class="card"><h3>No es para ti si</h3>' + crosses([
                        'Esperas clientes o ingresos asegurados: enseñamos el método, no lo garantizamos', 'Necesitas un certificado: no emitimos certificados',
                        'Prefieres que otra persona la haga: mira el servicio de <a class="link" href="/servicios/web/">páginas web</a>']) + '</div></div>', 'para-quien')
    req = section('<div class="grid-2"><div class="card"><h3>Requisitos</h3>' + ticks([
        'Computadora con navegador e internet', 'Una cuenta de correo para crear las cuentas gratuitas', 'No necesitas saber programar', 'Haber visto la masterclass o el minicurso ayuda, pero no es obligatorio'])
        + '</div><div class="card"><h3>Lo que conviene saber</h3><p>Trabajamos con herramientas gratuitas de terceros, que pueden cambiar sus límites; el método se adapta. Publicar con hosting gratuito es posible; el dominio es un gasto aparte, y en el curso aprendes a elegirlo.</p>'
        '<p>Aprender a ofrecer páginas a marcas nuevas es parte del curso, pero los resultados dependen de tu dedicación y de tu mercado. No prometemos clientes ni ingresos.</p></div></div>', alt=True)
    pre = split(head('Preguntas', 'Antes de decidir.'), faq([
        ('¿El precio es mensual?', 'No. Es un pago único por el curso. No hay suscripción ni cargos recurrentes.'),
        ('¿Hasta cuándo dura el precio de los primeros alumnos?', 'Es el precio del primer grupo de alumnos. Después pasa al precio regular, que ves tachado junto al monto.'),
        ('¿Necesito saber programar?', 'No. El curso está pensado para construir con ayuda de IA, sin partir de conocimientos de programación.'),
        ('¿Puedo probar antes?', 'Sí. El minicurso gratuito ya incluye dos temas de este curso: un agente en tu web y formularios conectados a una hoja.'),
        ('¿Cómo recibo el acceso?', 'Después de confirmar tu pago recibes el acceso privado por WhatsApp o correo.'),
        ('¿Y si tengo dudas durante el curso?', 'Puedes escribirnos por WhatsApp.'),
        ('¿Hay devolución?', 'Al ser contenido digital con acceso inmediato, las condiciones de devolución se acuerdan por escrito antes del pago. Consúltalas por WhatsApp.'),
        ('¿Y si prefiero que me hagan la página?', 'Mira el servicio de <a class="link" href="/servicios/web/">páginas web</a> y pide una propuesta.')]), id_='preguntas')
    cierre = section(band('¿Listo para publicar tu primera página?', 'Reserva tu cupo con el precio de primeros alumnos, o empieza antes con la masterclass gratuita.',
                          '<a class="btn gold" href="#precio">Reservar mi cupo</a>'), pad_top=False)
    dock = dock_bar('Curso de web', 'web')
    write('academia/web-ia/index.html', 'Curso: Crea páginas web con IA',
          'Curso para planificar, diseñar, construir y publicar una página web con ayuda de IA, con WhatsApp, formularios y un agente. Pago único.',
          hero + obj + section(head('Qué incluye', 'Todo lo que recibes.') + includes([('▶', 'Clases en video', 'Paso a paso, para verlas cuando quieras'), ('⬇', 'Material descargable', 'Plantillas y recursos de trabajo'), ('✓', 'Un entregable por módulo', 'Terminas cada etapa con algo concreto'), ('☎', 'Consultas por WhatsApp', 'Resuelves dudas durante el curso')]), pad_top=False) + temario + quien + req + instructor_block() + pack_section('web') + pre + cierre + dock, 'academia')


# ============================================================ PRECIOS Y PAGOS (solo Academia)
def precios():
    gratis = ('<div class="plan"><span class="badge free">Gratis</span><h3>Para empezar</h3><div class="price"><span class="amt" data-zero>S/ 0</span></div>'
              + ticks(['Masterclass: IA desde cero', 'Minicurso de 5 clases con ejercicios', 'Guía de prompts y lista de herramientas', 'Sin tarjeta ni compromiso'])
              + '<a class="btn ghost block push" href="/academia/masterclass/">Empezar gratis</a></div>')
    prog = ('<div class="plan featured"><span class="badge paid">Programa estrella</span><h3>Genera videos con IA</h3><div class="price"><span class="amt" data-price="programa">S/ 99</span><span class="per">pago único · primeros alumnos</span></div>'
            + ticks(['8 módulos paso a paso', 'Notebook y guía de uso', 'Plantillas y checklist de calidad', 'Extras: Flow y videos de producto en lote', 'Acceso privado y consultas por WhatsApp'])
            + '<a class="btn gold block push" href="/academia/video-ia/">Ver el programa</a></div>')
    web = ('<div class="plan"><span class="badge paid">Ya disponible</span><h3>Crea páginas web con IA</h3><div class="price"><span class="amt" data-price="web">S/ 69</span><span class="per">pago único · primeros alumnos</span></div>'
           + ticks(['8 módulos: de la idea a la página publicada', 'WhatsApp, formularios y agente de IA', 'Plantillas y propuesta modelo', 'Acceso privado y consultas por WhatsApp'])
           + '<a class="btn gold block push" href="/academia/web-ia/#precio">Ver el curso</a></div>')
    comp = ('<div class="table-wrap"><table><thead><tr><th>Incluye</th><th>Gratis</th><th>Programa de video</th><th>Curso de web</th></tr></thead><tbody>' + ''.join(
        '<tr><td>%s</td><td class="%s">%s</td><td class="%s">%s</td><td class="%s">%s</td></tr>' % (a, 'y' if b != '—' else 'n', b, 'y' if c != '—' else 'n', c, 'y' if d != '—' else 'n', d) for a, b, c, d in [
            ('Masterclass: IA desde cero', 'Incluido', 'Incluido', 'Incluido'), ('Minicurso de 5 clases', 'Incluido', 'Incluido', 'Incluido'), ('Guía de prompts', 'Incluido', 'Incluido', 'Incluido'),
            ('8 módulos de producción de video', '—', 'Incluido', '—'), ('Notebook de trabajo y guía', '—', 'Incluido', '—'), ('Plantillas de guion, personajes y prompts', '—', 'Incluido', '—'),
            ('Extras: Flow y videos de producto en lote', '—', 'Incluido', '—'),
            ('8 módulos de páginas web con IA', '—', '—', 'Incluido'), ('Plantillas de textos, estructura y propuesta', '—', '—', 'Incluido'), ('Cómo ofrecer páginas a marcas nuevas', '—', '—', 'Incluido'),
            ('Acceso privado a las clases', '—', 'Incluido', 'Incluido'), ('Consultas por WhatsApp', '—', 'Incluido', 'Incluido')]) + '</tbody></table></div>')
    pagos = ('<div class="grid-2"><div class="card"><h3>Desde Perú</h3><p>Pagas en soles con el medio que prefieras.</p><div class="pay" style="margin-top:6px"><span>Yape</span><span>Plin</span><span>QR de Yape</span><span>Tarjeta (Mercado Pago)</span></div></div>'
             '<div class="card"><h3>Desde el extranjero</h3><p>Pagas en dólares con un medio de pago internacional.</p><div class="pay" style="margin-top:6px"><span>Tarjeta internacional (Mercado Pago)</span></div></div></div>'
             '<div class="note" style="margin-top:18px"><strong>Importante:</strong> los datos de pago solo se envían por nuestro WhatsApp oficial al confirmar tu reserva. No pagues a cuentas que no te haya enviado Trax IA Class por ese canal.</div>')
    body = (page_hero(ac_crumbs(('', 'Precios y pagos')), 'Precios y pagos', 'Empieza gratis. Paga solo si quieres ir más lejos.',
                      'Lo introductorio no cuesta nada. El programa de video y el curso de web son de pago único, sin suscripciones. ¿Buscas precios de videos o webs por encargo? Están en <a class="link" href="/servicios/">Servicios</a>.',
                      '<div style="margin-top:22px"><div class="seg" role="group" aria-label="Moneda"><button type="button" data-cur="PEN" aria-pressed="true">Perú · S/</button><button type="button" data-cur="USD" aria-pressed="false">Internacional · US$</button></div></div>')
            + section('<div class="grid-3">' + gratis + prog + web + '</div><p class="launch hide" data-launch style="margin-top:16px"></p>')
            + pack_section()
            + section(head('Cursos especializados', 'Un curso por proyecto: elige solo lo que necesitas.', 'Incluye el tronco común de video, con temario y comparación de precios en cada uno.') + espec_grid(), alt=True)
            + section(head('Comparativa', 'Qué incluye cada nivel.') + comp, alt=True)
            + split(head('Formas de pago', 'Pagos locales e internacionales.', 'Mostramos el precio en soles o en dólares según tu ubicación; puedes cambiarlo arriba.'), pagos)
            + split(head('Preguntas', 'Sobre precios y pagos.'), faq([
                ('¿Es una suscripción?', 'No. Cada programa es un pago único. No hay cargos recurrentes.'), ('¿Hasta cuándo dura el precio de los primeros alumnos?', 'Es el precio del primer grupo de alumnos. Después pasa al precio regular, que ves tachado junto al monto.'),
                ('¿Por qué hay dos precios?', 'Para que el programa sea accesible en Perú sin perder valor en el extranjero. El contenido es el mismo.'),
                ('¿Cómo recibo el acceso?', 'Después de confirmar tu pago te enviamos el acceso privado por WhatsApp o correo.'),
                ('¿Hay devolución?', 'Al ser contenido digital con acceso inmediato, las condiciones se acuerdan por escrito antes del pago. Consúltalas por WhatsApp.')]), alt=True))
    write('academia/precios/index.html', 'Precios y pagos de la Academia',
          'Precios de la Academia: lo introductorio es gratis; el programa de video y el curso de web son de pago único en soles o dólares. Pagos con Yape, Plin, transferencia y PayPal.', body, 'academia')


# ============================================================ ACCESO ALUMNOS (por curso)
def alumnos():
    cards = ('<div class="grid-2">'
             '<div class="card"><div style="display:flex;justify-content:space-between"><div class="icon">IA</div><span class="badge free">Abierta</span></div><h3>Masterclass</h3><p>Disponible para todos, sin acceso privado.</p><a class="link push" href="/academia/masterclass/">Ir a la masterclass →</a></div>'
             '<div class="card"><div style="display:flex;justify-content:space-between"><div class="icon">6</div><span class="badge free">Abierto</span></div><h3>Minicurso</h3><p>Gratuito. Si aún no ves el video, pide el acceso por WhatsApp.</p><a class="link push" href="/academia/minicurso/">Ir al minicurso →</a></div>'
             '<div class="card gold"><div style="display:flex;justify-content:space-between"><div class="icon">▶</div><span class="badge paid">Acceso privado</span></div><h3>Programa de video con IA</h3><p>Recibes el enlace privado a las clases cuando se confirma tu pago.</p><a class="link push" href="/academia/video-ia/">Ver el programa →</a></div>'
             '<div class="card gold"><div style="display:flex;justify-content:space-between"><div class="icon">W</div><span class="badge paid">Acceso privado</span></div><h3>Curso de páginas web con IA</h3><p>Recibes el enlace privado a las clases cuando se confirma tu pago.</p><a class="link push" href="/academia/web-ia/">Ver el curso →</a></div></div>')
    pasos = ('<div class="grid-3"><div class="step"><span class="n">01</span><h3>Reserva tu cupo</h3><p>Escríbenos por WhatsApp desde la página del programa o del curso.</p></div>'
             '<div class="step"><span class="n">02</span><h3>Confirma tu pago</h3><p>Te enviamos los datos de pago. Aceptamos Yape, Plin, transferencia y PayPal.</p></div>'
             '<div class="step"><span class="n">03</span><h3>Recibe tu acceso</h3><p>Te enviamos el enlace privado a las clases por WhatsApp o correo.</p></div></div>')
    ayuda = ('<div class="grid-2" style="margin-top:28px"><div class="card"><h3>¿Aún no tienes acceso?</h3><p>Conoce los programas y reserva tu cupo.</p><a class="btn gold push" href="/academia/precios/" style="align-self:flex-start">Ver programas y precios</a></div>'
             '<div class="card"><h3>¿Ya eres alumno y necesitas ayuda?</h3><p>Escríbenos con tu nombre y te ayudamos a recuperar tu acceso.</p><a class="btn ghost push" data-wa="Hola, soy alumno y necesito ayuda con mi acceso" href="/contacto/" style="align-self:flex-start">Pedir ayuda por WhatsApp</a></div></div>'
             '<div class="note" style="margin-top:24px"><strong>Aula virtual con inicio de sesión:</strong> ya está disponible. <a class="link" href="/cuenta/">Entra o crea tu cuenta →</a></div>')
    body = (page_hero(ac_crumbs(('', 'Acceso alumnos')), 'Acceso alumnos', 'Entra a tus clases.', 'Cada curso tiene su propia forma de acceso. Aquí ves cuál es la tuya.')
            + section(head('Mi lista', 'Lo que guardaste.', 'Guarda clases con el marcador y encuéntralas aquí. Se guarda en este navegador.')
                      + '<div class="catalog" data-mylist></div><p class="muted" data-mylist-empty>Aún no guardaste nada. <a class="link" href="/academia/clases/">Explora el catálogo →</a></p>', 'mi-lista')
            + section(head('Tu ruta', 'Marca tu avance.', 'Una lista simple para saber en qué paso vas. Se guarda en este navegador.')
                      + '<div data-ruta><div class="progress-track"><i data-ruta-bar></i></div><p class="muted small" data-ruta-text></p><div class="ruta">'
                      + ''.join('<label><input type="checkbox" value="%s"><span>%s</span><a class="link" href="%s">Ir →</a></label>' % x for x in [
                          ('mc', 'Ver la masterclass', '/academia/masterclass/'), ('guia', 'Descargar la guía de prompts', '/academia/masterclass/#guia'), ('mini', 'Hacer el minicurso (5 clases)', '/academia/minicurso/'),
                          ('esp', 'Elegir una especialidad', '/academia/precios/'), ('proy', 'Terminar tu primer proyecto', '/academia/')]) + '</div></div>', 'ruta', alt=True)
            + section(head('Tus cursos', 'Elige el curso al que quieres entrar.') + cards)
            + section(head('Programas de pago', 'Así recibes tu acceso.') + pasos + ayuda))
    write('academia/alumnos/index.html', 'Acceso alumnos', 'Cómo entrar a cada curso de Trax IA Class y cómo recibir o recuperar el acceso al programa.', body, 'academia')


# ============================================================ CATÁLOGO (explorar clases)
def clases():
    chips = [('todo', 'Todo'), ('gratis', 'Gratis'), ('pago', 'De pago'), ('principiante', 'Principiante'), ('intermedio', 'Intermedio')] + TOPICS
    flt = '<div class="filters" role="group" aria-label="Filtrar clases">' + ''.join('<button type="button" data-filter="%s" aria-pressed="false">%s</button>' % c for c in chips) + '</div>'
    items = [poster(k) for k in ('masterclass', 'minicurso', 'video', 'web')] + [lesson_poster(l) for l in LESSONS]
    body = (page_hero(ac_crumbs(('', 'Explorar clases')), 'Catálogo', 'Explora las clases y programas de la Academia.',
                      'Filtra por tema, nivel o precio. Guarda lo que te interese con el marcador y encuéntralo después en Mi lista.',
                      '<div class="actions"><button class="btn ghost" type="button" data-search>Buscar una clase</button><a class="btn gold" href="/academia/precios/">Ver programas y precios</a></div>')
            + section('<div data-catalog-wrap>' + flt + '<p class="muted small" data-count style="margin:14px 0 22px"></p><div class="catalog">' + ''.join(items) + '</div>'
                      '<div class="card hide" data-empty><h3>No hay clases con ese filtro</h3><p>Prueba con otro tema o elige "Todo".</p></div></div>', pad_top=False)
            + section(band('¿No sabes por dónde empezar?', 'Empieza por la masterclass gratuita. En una hora tendrás una base sólida y sabrás cuál es tu siguiente paso.', '<a class="btn" href="/academia/masterclass/">Ver la masterclass gratis</a>'), pad_top=False))
    write('academia/clases/index.html', 'Explorar clases y programas de IA', 'Catálogo de la Academia Trax IA Class: masterclass, minicurso y programas de video y páginas web con IA. Filtra por tema, nivel y precio.', body, 'academia')


def build():
    hub(); clases(); masterclass(); siguiente(); minicurso(); programa_video(); curso_web(); precios(); alumnos()
