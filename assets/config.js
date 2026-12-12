/* ============================================================
   TRAX IA CLASS — CONFIGURACIÓN
   Edita SOLO este archivo para cambiar contacto, precios, videos y webs.
   No hace falta tocar el HTML.
   ============================================================ */
window.TRAX = {
  brand: 'Trax IA Class',
  titular: 'Eliot Brayan Ttito Carrion',

  // Contacto
  whatsapp: '51938703934',                       // código de país + número, solo dígitos
  precioPen: 149,
  precioUsd: 40,
  yape: '938703934',
  yapeQr: 'assets/yape-qr.png',   // sube tu QR de Yape (imagen) con ese nombre a la carpeta assets
  tarjetaUrl: '',
  cuenta: '',
  email: 'ttitocarrioneliotbrayan@gmail.com',

  // Guardado de contactos en Google Sheets (ver README, sección "Guardar contactos")
  leadsEndpoint: 'https://script.google.com/macros/s/AKfycbw85rgn1JoI24pCBYTg8Swo5gzuHf_PD3KVIVUMXcEciHlyI0aYew4Ri34QSwG7hJfZ/exec',// pega aquí la URL de tu Apps Script

  // Cuentas y compras con Supabase (ver supabase/LEEME-SUPABASE.md). Vacío = la compra se hace por WhatsApp.
  // La anon key es pública por diseño. NUNCA pongas aquí la service_role.
  supabase: { url: 'https://pfrcvpvfjagszdwoaldi.supabase.co', anonKey: 'sb_publishable_lud0ueIBuFWqBB-idF06MA_HxJ3I0DN' },
  plin: '',          // opcional: si es distinto de Yape

  // Pago internacional (opcional): enlace de PayPal.me u otro. Si lo dejas vacío, el enlace se envía por WhatsApp.
  paypalUrl: '',

  // Pago con tarjeta vía Mercado Pago ("Tu link"): el alumno escribe el monto y paga con tarjeta (nacional o extranjera).
  // No confirma el pago automáticamente: el alumno igual sube su comprobante y tú lo apruebas en /cuenta/admin/.
  // Vacío = no se muestra esta opción.
  mercadoPagoLink: 'https://link.mercadopago.com.pe/eliotcarrion',
  // true cuando las Edge Functions de Mercado Pago estén desplegadas: el botón de tarjeta cobra el monto exacto y activa el curso solo.
  mercadoPagoAuto: true,

  // Asistente con IA (Gemini). Pon true DESPUÉS de desplegar la función "asistente" en Supabase. La clave de Gemini NUNCA va aquí.
  asistente: true,

  // Canal de YouTube (opcional, se mostrará en el pie de página)
  youtubeChannel: 'https://www.youtube.com/@TraxIAclass',

  // Pago del programa. Hoy el pago es manual (Yape, Plin, transferencia, PayPal) por WhatsApp.
  // Cuando abras una plataforma de pago (Hotmart u otra), pega aquí el enlace de compra: el botón
  // "Reservar mi cupo" pasa solo a "Comprar ahora" en todo el sitio. Vacío = pago manual.
  checkout: {
    programa: '',     // Programa de video
    web: '',          // Curso de páginas web con IA
    pack: ''          // Pack: video + web
  },

  // Guía de prompts descargable (enlace público a un PDF en Drive, etc.). Vacío = se envía por correo o WhatsApp.
  guiaUrl: '',

  // Moneda por defecto en Precios: 'PEN', 'USD' o 'auto' (soles si el navegador está en hora de Perú)
  moneda: 'auto',

  // Precios (pago único). Cambia aquí y se actualiza en todo el sitio.
  // PEN / USD = precio para los PRIMEROS ALUMNOS (es el que se muestra mientras la oferta esté activa).
  // reg = precio regular: se muestra tachado junto al precio de los primeros alumnos y pasa a ser el precio
  // cuando termina la oferta (ver "lanzamiento" más abajo). Los soles son estimados (~3.45 por dólar).
  precios: {
    programa: { PEN: 99,  USD: 29, reg: { PEN: 135, USD: 39 } },   // Programa: Genera videos con IA
    web:      { PEN: 69,  USD: 20, reg: { PEN: 85,  USD: 25 } },   // Curso: Crea páginas web con IA
    pack:     { PEN: 135, USD: 39, reg: { PEN: 169, USD: 49 } }    // Pack video + web (ahorro frente a comprarlos por separado)
  },

  // Oferta de primeros alumnos. activa: false => se muestran solo los precios regulares (reg).
  // Si pones una fecha límite (AAAA-MM-DD) aparece "hasta ..."; cuando pasa, el sitio vuelve solo al precio regular.
  // cupos: pon un número SOLO si de verdad limitas el primer grupo (ej. '20'). Vacío = no se muestra.
  lanzamiento: {
    activa: true,
    hasta: '',                                   // ej. '2027-01-31'
    cupos: ''                                    // ej. '20'
  },

  // Videos de YouTube: pega el enlace completo o solo el ID (11 caracteres).
  // Para una lista de reproducción pega el enlace de la lista. Vacío = se muestra "Próximamente".
  // IMPORTANTE: este archivo es público. NO pegues aquí enlaces de los videos del programa de pago;
  // esos se entregan por WhatsApp o correo a cada alumno (lista "no listada" de YouTube al inicio).
  videos: {
    masterclass: '',      // Masterclass gratuita (45–60 min)
    minicurso: '',        // Lista de reproducción PÚBLICA del minicurso (gratis)
    hiperrealista: 'https://youtu.be/ehZzAcrWewo',    // Resultados: historia hiperrealista
    storytelling: 'https://youtu.be/LA0decE5z1s',     // Resultados: storytelling
    anime: 'https://www.youtube.com/watch?v=KD8500yL7Go&t=248s',            // Resultados: anime 2D
    otro: 'https://www.youtube.com/watch?v=sSZS1EICj-I&t=15s'              // Resultados: otro estilo
  },

  // Reproductor del inicio ("Trabajos hechos con IA"). Cada elemento es un video tuyo.
  //  - yt:    enlace de YouTube (la miniatura se toma sola). Al pulsar "Ver completo" se abre el video.
  //  - video: (opcional) clip corto propio, ej. 'assets/reel/clip1.mp4' (5–10 s, sin audio, menos de 8 MB). Se reproduce en bucle en la pantalla.
  //  - poster: (opcional) imagen de portada para el clip, ej. 'assets/reel/clip1.jpg'.
  // Solo videos públicos. Cambia el orden o agrega los que quieras: se muestran de forma aleatoria.
  reel: [
    // auto: true => este video se reproduce solo (sin sonido) al abrir el inicio; con un clic se oye. Los demás cambian al azar.
    { titulo: 'Mi trabajo con IA', tipo: 'Video destacado', yt: 'https://youtu.be/SmNQ6ngxRP4', auto: true },
    { titulo: 'Storytelling', tipo: 'Historia contada con IA', yt: 'https://youtu.be/LA0decE5z1s' },
    { titulo: 'Anime 2D', tipo: 'Estilo anime con personajes propios', yt: 'https://www.youtube.com/watch?v=KD8500yL7Go' },
    { titulo: 'Otros estilos', tipo: 'Producto, publicidad y formatos cortos', yt: 'https://www.youtube.com/watch?v=sSZS1EICj-I' }
  ],

  // Páginas web de ejemplo (sección Resultados). Pon la URL cuando estén publicadas.
  webs: [
    { titulo: 'SmartFit Mode', tipo: 'Página de presencia', img: 'assets/web-smartfit.jpg', url: 'https://61239578-cell.github.io/qtrabajo-20-11-2026-propuesta-de-valor-pivoteado/' },
    { titulo: 'Empresa 4 Gatos-Cusco', tipo: 'Catálogo', img: 'assets/web-gatos-cusco.jpg', url: 'https://61239578-cell.github.io/Empresa_4_gatos/' },
    { titulo: 'Empresa NiadiShoes', tipo: 'Tienda comercial', img: 'assets/web-niadishoes.jpg', url: 'https://61239578-cell.github.io/catalago_2/' },
    { titulo: 'Tienda virtual Zumo', tipo: 'Tienda comercial', img: 'assets/web-zumo.jpg', url: 'https://61239578-cell.github.io/Zumo/' }
  ]
};

// Extras: registro al tocar contenido gratis + cursos leídos desde Supabase (archivo assets/extras.js)
(function () { var s = document.createElement('script'); s.src = (document.currentScript && document.currentScript.src || '').replace('config.js', 'extras.js'); s.defer = true; document.head.appendChild(s); })();
