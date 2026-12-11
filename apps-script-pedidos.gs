/**
 * Trax IA Class · Apps Script: avisos por correo + registro de ventas en Google Sheets.
 * Supabase (Database Webhook en la tabla "orders") -> esta Web App.
 * Propiedades del script (Configuración del proyecto > Propiedades): WEBHOOK_KEY, SUPABASE_URL,
 * SERVICE_KEY (service_role: SOLO aquí, nunca en la web), ADMIN_EMAIL, SHEET_ID.
 */
const P = PropertiesService.getScriptProperties();
const out = (o) => ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);

function sbGet(path) {
  const r = UrlFetchApp.fetch(P.getProperty('SUPABASE_URL') + '/rest/v1/' + path, {
    headers: { apikey: P.getProperty('SERVICE_KEY'), Authorization: 'Bearer ' + P.getProperty('SERVICE_KEY') },
    muteHttpExceptions: true });
  const j = JSON.parse(r.getContentText() || '[]');
  return Array.isArray(j) && j[0] ? j[0] : {};
}

function doPost(e) {
  try {
    if (!e.parameter || e.parameter.key !== P.getProperty('WEBHOOK_KEY')) return out({ ok: false, error: 'key' });
    const ev = JSON.parse(e.postData.contents);
    if (ev.table !== 'orders') return out({ ok: true });
    const r = ev.record, old = ev.old_record || {};
    if (ev.type === 'UPDATE' && r.status === old.status) return out({ ok: true });
    if (r.status === 'pendiente') return out({ ok: true }); // pedido recién creado, aún sin pago: no avisar
    const u = sbGet('profiles?id=eq.' + r.user_id + '&select=email,full_name');
    const t = r.course_id ? sbGet('courses?id=eq.' + r.course_id + '&select=title').title
                          : sbGet('packs?id=eq.' + r.pack_id + '&select=title').title;
    const monto = 'S/ ' + Number(r.amount).toFixed(2);
    SpreadsheetApp.openById(P.getProperty('SHEET_ID')).getSheetByName('Pedidos')
      .appendRow([new Date(), r.id, u.email, t, r.amount, r.status]);
    if (r.status === 'comprobante_enviado') {
      MailApp.sendEmail(P.getProperty('ADMIN_EMAIL'), 'Nuevo comprobante: ' + t,
        u.email + ' envió el comprobante de ' + monto + ' por "' + t + '". Revísalo en /cuenta/admin/');
    } else if (r.status === 'aprobado') {
      MailApp.sendEmail(u.email, 'Tu acceso está activo · Trax IA Class',
        'Hola ' + (u.full_name || '') + ', ya puedes entrar a "' + t + '" desde tu panel: https://traxiaclass.github.io/cuenta/panel/');
    } else if (r.status === 'rechazado') {
      MailApp.sendEmail(u.email, 'Revisa tu pago · Trax IA Class',
        'No pudimos validar tu comprobante de "' + t + '". Súbelo de nuevo desde tu panel o escríbenos por WhatsApp.');
    }
    return out({ ok: true });
  } catch (err) { return out({ ok: false, error: String(err) }); }
}

/** Ejecútala una vez a mano para autorizar permisos (Gmail, Sheets, URL externas). */
function probar() {
  MailApp.sendEmail(P.getProperty('ADMIN_EMAIL'), 'Prueba Trax', 'Apps Script funciona.');
  Logger.log(sbGet('courses?select=title&limit=1'));
}
