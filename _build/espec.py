"""Detalle de cada curso especializado: qué obtienes, temario y referencia de mercado.
Los temarios son un resumen del contenido; ajústalos aquí si cambias las clases. Referencias de precio: fuentes públicas de 2026, no son cotizaciones."""

REF = {
    'landing': ('Landing page hecha por una agencia en Perú', 'S/ 950 – 1,850', 'kom.pe, precios 2026, sin IGV'),
    'webwa': ('Web pequeña con WhatsApp hecha por una agencia en Perú', 'S/ 1,250 – 2,250', 'kom.pe, precios 2026, sin IGV'),
    'ads': ('Un anuncio de video con IA en plataformas de pago', 'US$ 30 – 1,300 por anuncio', 'invideo.io, 2026'),
    'corto': ('Corto de 3 min con IA, producción documentada', 'US$ 750 – 5,000', 'artículos de precios 2026'),
    'academia': ('Academia en línea de IA (suscripción mensual)', 'desde S/ 65 al mes', 'Coderhouse Pro, 2026'),
}

DETALLE = {
    'base-prompts-personajes': ('Una ficha de personaje y un banco de prompts que reutilizas en todos tus videos.', 'academia',
        ['Cómo pensar un personaje para video', 'Ficha de personaje paso a paso', 'Prompts base y variaciones', 'Control de ambientes y estilo', 'Cómo mantener al personaje igual entre escenas']),
    'video-ia': ('El flujo completo para terminar un video de 1 minuto: guion, personajes, generación, corrección y montaje. Incluye notebook y plantillas.', 'corto',
        ['Configuración: Kaggle, Drive y notebook', 'Idea y guion', 'Personajes e imágenes maestras', 'Prompts y unidades de 5 s', 'Lanzar el motor y corregir', 'Voces, montaje y publicación']),
    'video-pelicula': ('Una historia larga, con personajes y escenarios que se ven iguales de principio a fin.', 'corto',
        ['Estructura de una historia larga', 'Escenarios y estética hiperrealista', 'Consistencia de personajes en muchas tomas', 'Planificación por capítulos y escenas', 'Montaje final y cierre']),
    'video-anime': ('Un episodio o historieta con estilo anime y personajes propios.', 'academia',
        ['Estilo anime: referencias y prompts', 'Diseño de personajes propios', 'Escenas y encuadres con Google Flow Labs', 'Narración y ritmo', 'Exportar y publicar']),
    'video-empresa': ('Videos institucionales y de producto listos para mostrar tu negocio o el de un cliente.', 'ads',
        ['Qué mostrar: guion institucional y de producto', 'Imagen de marca y estilo visual', 'Generar tomas de producto', 'Voz y música profesional gratuita', 'Formatos para web y redes']),
    'video-marketing': ('Anuncios cortos y piezas para redes, con un método para hacer varios en lote.', 'ads',
        ['Idea de campaña y gancho de 3 segundos', 'Guion corto para anuncio', 'Generación en lote de variantes', 'Textos, voz y llamada a la acción', 'Medir y mejorar tus anuncios']),
    'video-voz-audio': ('Narraciones y voces claras para tus videos, con herramientas gratuitas y de pago.', 'academia',
        ['Voz con EdgeTTS (gratis)', 'Voces con ElevenLabs', 'Mejorar la calidad del audio en tu computadora', 'Sincronizar voz y video', 'Música y efectos']),
    'web-ia': ('Una página web real, publicada y con WhatsApp, formulario y agente de IA. Además aprendes a ofrecerla.', 'webwa',
        ['Preparación y plan de la página', 'Textos con IA', 'Diseño y construcción', 'WhatsApp y formularios', 'Agente de IA en tu web', 'Publicar y ofrecer páginas a marcas nuevas']),
    'web-landing': ('Una landing que explica, convence y recibe contactos, publicada y lista.', 'landing',
        ['Qué debe tener una landing que vende', 'Textos con gancho y llamada a la acción', 'Diseño con IA', 'Formulario y botón de WhatsApp', 'Publicar y medir visitas']),
    'web-negocio-local': ('La página de tu negocio con botón directo a WhatsApp, lista para que te encuentren.', 'webwa',
        ['Qué necesita un negocio local en su web', 'Secciones: servicios, ubicación y horarios', 'Botón de WhatsApp con mensaje listo', 'Google Maps y presencia local', 'Publicar y compartir']),
    'web-excel': ('Que los datos de tu formulario lleguen solos a una hoja de Excel o Google Sheets.', 'academia',
        ['Formulario en tu web', 'Conectar con Google Sheets', 'Recibir los datos ordenados', 'Avisos por correo', 'Pruebas y seguridad básica']),
    'web-agente': ('Un agente que responde las preguntas frecuentes de tus clientes en tu página.', 'academia',
        ['Qué puede y qué no puede hacer un agente', 'Preparar las respuestas y la información', 'Crear el agente con IA', 'Ponerlo en tu página web', 'Probar y mejorar sus respuestas']),
    'excel-drive-ia': ('Reportes, formularios y archivos de tu negocio ordenados y automatizados.', 'academia',
        ['Ordenar tus datos en Excel y Drive', 'Fórmulas y reportes con ayuda de IA', 'Formularios conectados a hojas', 'Automatizar tareas repetidas', 'Plantillas para tu negocio']),
}


def vs_block(slug, price):
    obtienes, ref, _ = DETALLE[slug]
    label, rango, fuente = REF[ref]
    return ('<div class="vs"><div><span>En el mercado</span><b>%s</b><small>%s · %s</small></div>'
            '<div class="us"><span>Aquí</span><b>S/ %d</b><small>pago único</small></div></div>') % (rango, label, fuente, price)
