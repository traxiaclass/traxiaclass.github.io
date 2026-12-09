# Estructura del sitio Trax IA Class (v5)

Dos áreas de negocio separadas, cada una con su propio menú, y una marca que las une.

| Área | Para quién | Páginas |
|---|---|---|
| **Marca** | Todos | Inicio, Resultados, Nosotros, Contacto |
| **Academia** (aprender) | Alumnos | Tu ruta · Masterclass (gratis) · ¿Y ahora qué? · Minicurso (gratis) · **Programa de video (estrella)** · Curso de web (de pago) · Precios y pagos · Acceso alumnos |
| **Servicios** (encargar) | Empresas y startups | Resumen · Videos · Webs · Agentes y automatización · Pedir propuesta |
| **Legal** | Todos | Términos · Privacidad · Reclamos |

## Embudo de la Academia
Video de YouTube (enlace en la descripción) → Masterclass (registro) → **¿Y ahora qué?** (no aparece en menús ni buscadores) → Minicurso → Programa de video (venta) o Curso de web (de pago).

## Qué es público y qué es de pago
- Público: nombres de las 7 etapas del método, temario del programa, requisitos y límites.
- De pago (dentro del programa): clases de cada etapa, notebook y guía, plantillas, checklist, cómo corregir con IA.
- Ya no está en la web: la explicación detallada del método y la tabla de horas de GPU por entregable.

## Pago y videos (se cambia solo en assets/config.js)
- Hoy: pago manual (Yape, Plin, transferencia, PayPal) por WhatsApp.
- Con plataforma de pago: pega el enlace en `checkout.programa` y el botón pasa a "Comprar ahora" en todo el sitio.
- Masterclass y minicurso: YouTube público (campo `videos`).
- Programa de pago: lista "no listada" de YouTube enviada a cada alumno. No va en config.js porque ese archivo es público.

## Productos de pago (v7)
Programa de video · Curso de web · Pack de los dos. Todos: pago único, acceso privado por WhatsApp/correo. Precios y enlaces de pago en `assets/config.js`.
