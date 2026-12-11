// Recibe el aviso de pago de Mercado Pago y activa el curso automáticamente.
// Desplegar con "Verify JWT" DESACTIVADO (Mercado Pago no envía JWT de Supabase).
// Seguridad: NO confiamos en el aviso; consultamos el pago a Mercado Pago con nuestro token.
// Secrets: MP_ACCESS_TOKEN (SUPABASE_URL y SUPABASE_SERVICE_ROLE_KEY ya existen por defecto).
import { createClient } from 'https://esm.sh/@supabase/supabase-js@2';

Deno.serve(async (req) => {
  try {
    const url = new URL(req.url);
    let paymentId = url.searchParams.get('data.id') ?? url.searchParams.get('id');
    let topic = url.searchParams.get('type') ?? url.searchParams.get('topic');
    if (req.method === 'POST') {
      const body = await req.json().catch(() => ({}));
      paymentId = body?.data?.id ?? paymentId;
      topic = body?.type ?? topic;
    }
    if (topic !== 'payment' || !paymentId) return new Response('ignored', { status: 200 });

    const r = await fetch('https://api.mercadopago.com/v1/payments/' + paymentId, {
      headers: { Authorization: 'Bearer ' + Deno.env.get('MP_ACCESS_TOKEN') },
    });
    if (!r.ok) return new Response('payment not found', { status: 200 });
    const pay = await r.json();
    if (pay.status !== 'approved') return new Response('not approved', { status: 200 });

    const admin = createClient(Deno.env.get('SUPABASE_URL')!, Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!);
    const { data: o } = await admin.from('orders').select('*').eq('id', pay.external_reference).maybeSingle();
    if (!o) return new Response('order not found', { status: 200 });
    if (o.status === 'aprobado') return new Response('already', { status: 200 });
    if (pay.currency_id && pay.currency_id !== 'PEN') return new Response('currency mismatch', { status: 200 });
    if (Number(pay.transaction_amount) + 0.001 < Number(o.amount))
      return new Response('amount mismatch', { status: 200 });

    await admin.from('orders').update({ status: 'aprobado', method: 'mercadopago', reviewed_at: new Date().toISOString() }).eq('id', o.id);
    let courseIds: string[] = [];
    if (o.course_id) courseIds = [o.course_id];
    else {
      const { data: items } = await admin.from('pack_items').select('course_id').eq('pack_id', o.pack_id);
      courseIds = (items ?? []).map((i: any) => i.course_id);
    }
    if (courseIds.length)
      await admin.from('enrollments').upsert(
        courseIds.map((c) => ({ user_id: o.user_id, course_id: c, order_id: o.id })),
        { onConflict: 'user_id,course_id', ignoreDuplicates: true },
      );
    return new Response('ok', { status: 200 });
  } catch (e) {
    return new Response('error ' + e, { status: 500 }); // MP reintenta
  }
});
