// Crea un pago de Mercado Pago (Checkout Pro) para un pedido del alumno logueado.
// Secrets necesarios: MP_ACCESS_TOKEN, SITE_URL (ej. https://usuario.github.io/repo)
import { createClient } from 'https://esm.sh/@supabase/supabase-js@2';

const cors = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
};
const json = (b: unknown, s = 200) =>
  new Response(JSON.stringify(b), { status: s, headers: { ...cors, 'Content-Type': 'application/json' } });

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: cors });
  try {
    const { order_id } = await req.json();
    // Cliente con el token del alumno: la RLS garantiza que solo ve SUS pedidos.
    const sb = createClient(Deno.env.get('SUPABASE_URL')!, Deno.env.get('SUPABASE_ANON_KEY')!, {
      global: { headers: { Authorization: req.headers.get('Authorization') ?? '' } },
    });
    const { data: order } = await sb.from('orders')
      .select('id, amount, status, course_id, pack_id, courses(title), packs(title)')
      .eq('id', order_id).maybeSingle();
    if (!order) return json({ error: 'Pedido no encontrado' }, 404);
    if (order.status === 'aprobado') return json({ error: 'Este pedido ya está pagado' }, 400);

    const title = (order as any).courses?.title ?? (order as any).packs?.title ?? 'Curso Trax IA Class';
    const site = (Deno.env.get('SITE_URL') ?? '').replace(/\/$/, '');
    const back = site + '/cuenta/panel/';
    const r = await fetch('https://api.mercadopago.com/checkout/preferences', {
      method: 'POST',
      headers: { Authorization: 'Bearer ' + Deno.env.get('MP_ACCESS_TOKEN'), 'Content-Type': 'application/json' },
      body: JSON.stringify({
        items: [{ id: order.id, title, quantity: 1, currency_id: 'PEN', unit_price: Number(order.amount) }],
        external_reference: order.id,
        notification_url: Deno.env.get('SUPABASE_URL') + '/functions/v1/mp-webhook',
        back_urls: { success: back + '?pago=ok', pending: back + '?pago=pendiente', failure: back + '?pago=error' },
        auto_return: 'approved',
      }),
    });
    const pref = await r.json();
    if (!r.ok) return json({ error: 'Mercado Pago rechazó la solicitud', detail: pref }, 502);
    await sb.from('orders').update({ method: 'mercadopago' }).eq('id', order.id);
    // Con credenciales TEST se usa sandbox_init_point; con producción, init_point.
    const test = (Deno.env.get('MP_ACCESS_TOKEN') ?? '').startsWith('TEST-');
    return json({ url: test ? pref.sandbox_init_point : pref.init_point });
  } catch (e) {
    return json({ error: String(e) }, 500);
  }
});
