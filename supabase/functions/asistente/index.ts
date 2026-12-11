// Asistente de Trax IA Class (Gemini). La clave de Gemini vive SOLO aquí, como secret.
// Secrets: GEMINI_API_KEY (obligatorio), GEMINI_MODEL (opcional), SITE_ORIGIN (ej. https://traxiaclass.github.io)
// Desplegar con "Verify JWT" DESACTIVADO (la usan visitantes sin cuenta).
import { createClient } from 'https://esm.sh/@supabase/supabase-js@2';

const ORIGIN = Deno.env.get('SITE_ORIGIN') ?? 'https://traxiaclass.github.io';
const cors = {
  'Access-Control-Allow-Origin': ORIGIN,
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
  'Access-Control-Allow-Methods': 'POST, OPTIONS',
  'Vary': 'Origin',
};
const json = (b: unknown, s = 200) =>
  new Response(JSON.stringify(b), { status: s, headers: { ...cors, 'Content-Type': 'application/json' } });

// Límite sencillo por IP (20 mensajes por minuto) para que nadie gaste tu cuota.
const hits = new Map<string, number[]>();
function limited(ip: string) {
  const now = Date.now(), arr = (hits.get(ip) ?? []).filter((t) => now - t < 60_000);
  arr.push(now); hits.set(ip, arr); return arr.length > 20;
}

async function catalogo() {
  try {
    const sb = createClient(Deno.env.get('SUPABASE_URL')!, Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!);
    const [{ data: c }, { data: p }, { data: it }] = await Promise.all([
      sb.from('courses').select('id,slug,title,line,description,price').eq('is_active', true).order('position'),
      sb.from('packs').select('id,slug,title,description,price').eq('is_active', true).order('price'),
      sb.from('pack_items').select('pack_id,course_id'),
    ]);
    const cursos = (c ?? []).map((x) => `- ${x.title} [${x.price == 0 ? 'GRATIS' : 'S/ ' + x.price}]: ${x.description}`).join('\n');
    const packs = (p ?? []).map((x) => {
      const ids = (it ?? []).filter((i) => i.pack_id === x.id).map((i) => i.course_id);
      const suelto = (c ?? []).filter((k) => ids.includes(k.id)).reduce((s, k) => s + Number(k.price), 0);
      return `- ${x.title} [S/ ${x.price}${suelto > x.price ? ', suelto costaría S/ ' + suelto + ', ahorras S/ ' + (suelto - x.price) : ''}]: ${x.description}`;
    }).join('\n');
    return `CURSOS:\n${cursos}\n\nPACKS:\n${packs}`;
  } catch { return ''; }
}

const REGLAS = `Eres el asistente de Trax IA Class, una academia peruana de IA (videos con IA, páginas web con IA, agentes y automatización con Excel/Drive). Hablas en español peruano, cálido, claro y breve (máximo 5 líneas, sin rodeos).
Tus objetivos, en orden: 1) ayudar con lo que pregunten del sitio; 2) si el visitante NO tiene cuenta, invítalo a crear una (es gratis y con Google toma 10 segundos: botón "Ingresar" o la página /cuenta/); regálale el empujón de empezar con un curso GRATIS (Masterclass o Minicurso); 3) ayudarlo a elegir un curso o pack según su meta y mostrar por qué le conviene (resultado concreto, ahorro del pack, 20% de descuento en el segundo curso de pago); 4) guiarlo paso a paso en el pago.
REGLAS DE HONESTIDAD: usa SOLO los datos del catálogo de abajo. No inventes precios, descuentos, testimonios, cupos limitados ni fechas. Si no sabes algo, di que lo confirme por WhatsApp. No prometas ingresos ni resultados garantizados. Nunca pidas contraseñas, tarjetas ni claves.
CÓMO SE COMPRA (muy corto): 1) Tocar "Reservar mi cupo" o "Comprar" en el curso. 2) Entrar con Google (10 segundos) o con correo. 3) Se abre directo la pantalla de pago con el monto exacto: pagar con Yape/Plin (escaneando el QR o al número que se muestra) o con tarjeta (Mercado Pago, sirve para tarjetas del extranjero). 4) Con Yape/Plin: subir la captura del comprobante en esa misma pantalla y esperar la aprobación; con tarjeta el curso se activa solo si el pago automático está habilitado. 5) El curso aparece en "Mis cursos". Si algo falla: WhatsApp.
Si el visitante ya tiene cuenta, no se la vuelvas a ofrecer: ve directo a recomendar y a guiar el pago.`;

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: cors });
  if (req.method !== 'POST') return json({ error: 'método no permitido' }, 405);
  const origin = req.headers.get('origin') ?? '';
  if (origin !== ORIGIN && !origin.startsWith('http://localhost')) return json({ error: 'origen no permitido' }, 403);
  const ip = req.headers.get('x-forwarded-for')?.split(',')[0] ?? 'x';
  if (limited(ip)) return json({ reply: 'Vas muy rápido 🙂 Espera un minuto y seguimos.' });

  let dbg = false;
  try {
    const { messages, logged, page, debug } = await req.json();
    dbg = !!debug;
    const hist = (Array.isArray(messages) ? messages : []).slice(-10).map((m: any) => ({
      role: m.role === 'assistant' ? 'model' : 'user',
      parts: [{ text: String(m.text ?? '').slice(0, 800) }],
    }));
    if (!hist.length || hist[hist.length - 1].role !== 'user') return json({ error: 'mensaje vacío' }, 400);

    const system = REGLAS + `\n\nCONTEXTO: el visitante ${logged ? 'YA tiene sesión iniciada' : 'NO ha iniciado sesión'}. Página actual: ${String(page ?? '/').slice(0, 120)}.\nWhatsApp de contacto: +51 938 703 934.\n\n` + await catalogo();
    const wanted = Deno.env.get('GEMINI_MODEL');
    const models = [...new Set([wanted, 'gemini-flash-latest', 'gemini-2.5-flash', 'gemini-2.0-flash'].filter(Boolean))] as string[];
    let d: any = null, ok = false, info = '';
    for (const model of models) {
      const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'x-goog-api-key': Deno.env.get('GEMINI_API_KEY') ?? '' },
        body: JSON.stringify({
          systemInstruction: { parts: [{ text: system }] },
          contents: hist,
          generationConfig: { temperature: 0.6, maxOutputTokens: 1500 },
        }),
      });
      d = await r.json().catch(() => ({}));
      if (r.ok) { ok = true; break; }
      info = `${model} -> ${r.status} ${d?.error?.message ?? ''}`.slice(0, 220);
      console.error('gemini', info);
      if (r.status !== 404 && r.status !== 429 && r.status !== 503) break; // clave inválida u otro error: no sigas probando
    }
    if (!ok) return json({ reply: 'Ahora mismo no puedo responder. Escríbenos por WhatsApp y te ayudamos enseguida.', debug: debug ? info : undefined });
    const text = d?.candidates?.[0]?.content?.parts?.map((p: any) => p.text).join('') ?? '';
    return json({ reply: text || 'No te entendí bien, ¿me lo repites con otras palabras?' });
  } catch (e) {
    console.error(e);
    return json({ reply: 'Tuve un problema técnico. Escríbenos por WhatsApp y te ayudamos.', debug: dbg ? String(e).slice(0, 200) : undefined });
  }
});
