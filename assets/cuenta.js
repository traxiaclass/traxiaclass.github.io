/* Trax IA Class · cuentas, compras y panel (Supabase). Usa window.TRAX.supabase de config.js */
(function () {
  const run = () => {
    const T = window.TRAX || {}, cfg = T.supabase || {};
    const app = document.getElementById('cuenta-app'); if (!app) return;
    const view = app.dataset.view;
    const base = location.href.split('/cuenta/')[0] + '/cuenta/';
    const root = base.replace(/cuenta\/$/, '');
    const go = (p) => { location.href = base + p; };
    const esc = (t) => String(t == null ? '' : t).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
    const safeUrl = (u) => (/^https?:\/\//i.test(u || '') ? u : '#');
    const money = (n) => (Number(n) === 0 ? 'Gratis' : 'S/ ' + Number(n).toFixed(2).replace(/\.00$/, ''));
    const qs = (k) => new URLSearchParams(location.search).get(k);
    const ST = { pendiente: ['Pendiente de pago', 'st-wait'], comprobante_enviado: ['En revisión', 'st-wait'], aprobado: ['Activo', 'st-ok'], rechazado: ['Rechazado', 'st-bad'] };
    const wa = (txt) => 'https://wa.me/' + (T.whatsapp || '') + '?text=' + encodeURIComponent(txt);
    const status = (t, kind) => '<p class="form-status ' + (kind || '') + '" role="status">' + esc(t) + '</p>';
    const say = (t, kind) => { const el = document.getElementById('msg'); if (el) { el.textContent = t; el.className = 'form-status ' + (kind || ''); } };

    if (app.dataset.ready) return; app.dataset.ready = '1';
    if (!cfg.url || !cfg.anonKey || typeof supabase === 'undefined') {
      app.innerHTML = '<div class="note gold"><strong>Las cuentas aún no están activadas en este sitio.</strong> Mientras tanto puedes reservar tu cupo por WhatsApp y te enviamos los datos de pago.</div>' +
        '<p style="margin-top:18px"><a class="btn gold" href="' + esc(wa('Hola, quiero reservar mi cupo en Trax IA Class')) + '">Reservar por WhatsApp</a></p>';
      return;
    }
    const sb = supabase.createClient(cfg.url, cfg.anonKey);

    async function user(required) {
      const { data: { session } } = await sb.auth.getSession();
      if (!session && required) { go('?next=' + encodeURIComponent(location.pathname.split('/cuenta/')[1] + location.search)); return null; }
      return session ? session.user : null;
    }
    function bar(u) {
      app.insertAdjacentHTML('afterbegin', '<div class="cuenta-bar"><span>Sesión: <b>' + esc(u.email) + '</b></span><span><a class="link" href="' + base + 'panel/">Mis cursos</a> · <button class="btn ghost small" id="salir" type="button">Salir</button></span></div>');
      document.getElementById('salir').onclick = async () => { await sb.auth.signOut(); go(''); };
    }

    const views = {
      async login() {
        const nx = qs('next') || '', next = /^(panel|comprar|curso|admin)\/(index\.html)?(\?[\w=&%.\-]*)?$/.test(nx) ? nx : 'panel/';
        if (await user(false)) return go(next);
        app.innerHTML = '<div class="card narrow"><button class="btn gold block" id="g" type="button">Continuar con Google</button><p class="muted small" style="text-align:center;margin:14px 0">o con tu correo</p>' +
          '<div class="field"><label for="email">Correo</label><input id="email" type="email" autocomplete="email"></div>' +
          '<div class="field"><label for="pass">Contraseña (mínimo 6 caracteres)</label><input id="pass" type="password" autocomplete="current-password"></div>' +
          '<div class="row2"><button class="btn gold" id="in" type="button">Ingresar</button><button class="btn ghost" id="up" type="button">Crear cuenta</button></div><div id="msg" class="form-status" role="status"></div></div>';
        document.getElementById('g').onclick = () => sb.auth.signInWithOAuth({ provider: 'google', options: { redirectTo: base + next } });
        document.getElementById('in').onclick = async () => {
          const { error } = await sb.auth.signInWithPassword({ email: email.value.trim(), password: pass.value });
          error ? say('No pudimos ingresar: revisa tu correo y contraseña.', 'err') : go(next);
        };
        document.getElementById('up').onclick = async () => {
          const { data, error } = await sb.auth.signUp({ email: email.value.trim(), password: pass.value });
          if (error) return say('No pudimos crear la cuenta: ' + error.message, 'err');
          data.session ? go(next) : say('Cuenta creada. Revisa tu correo para confirmarla y luego ingresa.');
        };
      },

      async panel() {
        const u = await user(true); if (!u) return; bar(u);
        if (qs('pago') === 'ok') app.insertAdjacentHTML('beforeend', status('¡Pago recibido! Tu curso se activa en unos segundos; si no aparece, recarga la página.'));
        if (qs('pago') === 'pendiente') app.insertAdjacentHTML('beforeend', status('Tu pago está pendiente. Cuando Mercado Pago lo confirme, tu curso se activará solo.'));
        const [{ data: courses }, { data: packs }, { data: enr }, { data: items }, { data: peds }] = await Promise.all([
          sb.from('courses').select('*').order('position'), sb.from('packs').select('*').order('price'),
          sb.from('enrollments').select('course_id').eq('user_id', u.id), sb.from('pack_items').select('*'),
          sb.from('orders').select('amount,status,courses(title),packs(title)').eq('user_id', u.id).order('created_at', { ascending: false })]);
        const owned = new Set((enr || []).map((e) => e.course_id));
        const paidOwned = (courses || []).some((c) => owned.has(c.id) && c.price > 0);
        const card = (c) => '<div class="card"><span class="badge ' + (c.price == 0 ? 'free' : 'paid') + '">' + (c.price == 0 ? 'Gratis' : 'Pago único') + '</span><h3>' + esc(c.title) + '</h3><p>' + esc(c.description) + '</p>' +
          (owned.has(c.id) ? '<a class="btn gold push" href="' + base + 'curso/?c=' + esc(c.slug) + '">Entrar al curso</a>'
            : c.price == 0 ? '<button class="btn gold push" data-free="' + esc(c.slug) + '" type="button">Empezar gratis</button>'
            : '<div class="price"><span class="amt">' + money(c.price) + '</span></div><a class="btn ghost" href="' + base + 'comprar/?t=course&s=' + esc(c.slug) + '">Comprar</a>') + '</div>';
        const mine = (courses || []).filter((c) => owned.has(c.id)), rest = (courses || []).filter((c) => !owned.has(c.id));
        const pk = (packs || []).map((p) => {
          const ids = (items || []).filter((i) => i.pack_id === p.id).map((i) => i.course_id);
          const suelto = (courses || []).filter((c) => ids.includes(c.id)).reduce((s, c) => s + Number(c.price), 0);
          return '<div class="card"><span class="badge paid">Pack</span><h3>' + esc(p.title) + '</h3><p>' + esc(p.description) + '</p><div class="price"><span class="amt">' + money(p.price) + '</span><span class="per">suelto: ' + money(suelto) + '</span></div><a class="btn ghost" href="' + base + 'comprar/?t=pack&s=' + esc(p.slug) + '">Comprar pack</a></div>'; }).join('');
        app.insertAdjacentHTML('beforeend', '<div id="msg" class="form-status" role="status"></div><h2>Mis cursos</h2><div class="grid-3" style="margin-top:16px">' + (mine.map(card).join('') || '<p class="muted">Aún no tienes cursos. Empieza por uno gratis.</p>') + '</div>' +
          '<h2 style="margin-top:44px">Packs con ahorro</h2><div class="grid-3" style="margin-top:16px">' + pk + '</div>' +
          '<h2 style="margin-top:44px">Más cursos</h2>' + (paidOwned ? '<p class="note gold" style="margin:12px 0">Por ser alumno tienes 20% de descuento en tu siguiente curso.</p>' : '') + '<div class="grid-3" style="margin-top:16px">' + rest.map(card).join('') + '</div>' +
          '<h2 style="margin-top:44px">Mis pedidos</h2><div style="margin-top:16px">' + ((peds || []).map((o) => { const s = ST[o.status] || [o.status, '']; return '<div class="lesson"><span>' + esc((o.courses && o.courses.title) || (o.packs && o.packs.title)) + ' · ' + money(o.amount) + '</span><b class="' + s[1] + '">' + s[0] + '</b></div>'; }).join('') || '<p class="muted">Aún no tienes pedidos.</p>') + '</div>');
        app.addEventListener('click', async (e) => {
          const slug = e.target.dataset && e.target.dataset.free; if (!slug) return;
          const { error } = await sb.rpc('enroll_free', { p_slug: slug });
          error ? say('No se pudo activar el curso: ' + error.message, 'err') : go('curso/?c=' + slug);
        });
      },

      async comprar() {
        const u = await user(true); if (!u) return; bar(u);
        const kind = qs('t') === 'pack' ? 'pack' : 'course', slug = (qs('s') || '').trim();
        const { data: item, error: ierr } = await sb.from(kind === 'pack' ? 'packs' : 'courses').select('*').eq('slug', slug).maybeSingle();
        if (!item) return app.insertAdjacentHTML('beforeend', status('Ese producto no existe. Vuelve al panel y elige otro. (código: ' + kind + ' / ' + (slug || 'vacío') + (ierr ? ' / ' + ierr.message : '') + ')', 'err'));
        if (Number(item.price) === 0 && kind === 'course') {   // curso gratis: se activa sin pagar
          const { error } = await sb.rpc('enroll_free', { p_slug: slug });
          return error ? app.insertAdjacentHTML('beforeend', status('No se pudo activar el curso: ' + error.message, 'err')) : go('curso/?c=' + slug);
        }
        app.insertAdjacentHTML('beforeend', '<div class="checkout"><h2>' + esc(item.title) + '</h2><p class="muted">' + esc(item.description) + '</p><div id="msg" class="form-status" role="status">Preparando tu pedido…</div><div id="pago"></div></div>');
        const { data: order, error: oerr } = await sb.rpc('create_order', { p_kind: kind, p_slug: slug });
        if (oerr || !order) return say('No se pudo crear tu pedido: ' + (oerr ? oerr.message : 'intenta de nuevo') + '. También puedes escribirnos por WhatsApp.', 'err');
        say('');
        const yapeNum = esc(T.yape), plinNum = esc(T.plin || T.yape), qr = esc(root + (T.yapeQr || 'assets/yape-qr.png'));
        const tarjeta = T.mercadoPagoAuto
          ? '<button class="btn gold block" id="mp" type="button">Pagar con tarjeta</button><p class="small muted" style="margin-top:10px">Visa, Mastercard, American Express y otras, nacionales o extranjeras. Pago seguro con Mercado Pago. <b>Tu curso se activa solo</b> al pagar: no necesitas subir nada.</p>'
          : (T.mercadoPagoLink ? '<a class="btn gold block" target="_blank" rel="noopener" href="' + esc(safeUrl(T.mercadoPagoLink)) + '">Pagar con tarjeta (Mercado Pago)</a><p class="small muted" style="margin-top:10px">En el link escribe el monto exacto <b>' + money(order.amount) + '</b>. Después sube la captura del pago abajo y activamos tu acceso.</p>'
            : '<p class="muted">Pago con tarjeta próximamente. Mientras tanto usa Yape o Plin.</p>');
        document.getElementById('pago').innerHTML =
          '<div class="pago"><b style="font-size:1.25rem">Total a pagar: ' + money(order.amount) + '</b> ' + (order.discount_applied ? '<span class="badge free">20% de descuento aplicado</span>' : '') + '</div>' +
          '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px;margin-top:16px">' +
            '<div class="card"><span class="badge paid">Perú · Yape / Plin</span><h3 style="margin:10px 0 6px">Escanea el QR o yapea</h3>' +
              '<img src="' + qr + '" alt="QR de Yape" width="190" height="190" style="display:block;margin:10px auto;border-radius:12px;background:#fff;max-width:100%;height:auto" onerror="this.remove()">' +
              '<p style="text-align:center">Yape: <b>' + yapeNum + '</b><br>Plin: <b>' + plinNum + '</b><br><span class="small muted">A nombre de ' + esc(T.titular) + '</span></p>' +
              '<p class="small muted">Paga el monto exacto y sube la captura abajo.</p></div>' +
            '<div class="card"><span class="badge paid">Internacional · Tarjeta</span><h3 style="margin:10px 0 6px">Paga con tarjeta</h3>' + tarjeta + '</div>' +
          '</div>' +
          '<div class="card" style="margin-top:16px"><h3>¿Pagaste con Yape o Plin? Sube tu comprobante</h3><div class="field"><label for="foto">Captura del pago (imagen o PDF, máximo 5 MB)</label><input id="foto" type="file" accept="image/*,application/pdf"></div>' +
            '<button class="btn gold" id="subir" type="button">Enviar comprobante</button> <a class="link" href="' + esc(wa('Hola, necesito ayuda con mi pago de ' + item.title)) + '">¿Problemas? Escríbenos</a></div>';
        if (order.status === 'comprobante_enviado') say('Ya enviaste un comprobante y está en revisión. Si te equivocaste, puedes enviar otro.');
        const mp = document.getElementById('mp');
        if (mp) mp.onclick = async () => {
          mp.disabled = true; mp.textContent = 'Abriendo pago seguro…';
          const { data, error } = await sb.functions.invoke('mp-crear-pago', { body: { order_id: order.id } });
          if (error || !data || !data.url) { mp.disabled = false; mp.textContent = 'Pagar con tarjeta'; return say('No se pudo abrir el pago con tarjeta. Intenta de nuevo o paga con Yape/Plin.', 'err'); }
          location.href = data.url;
        };
        document.getElementById('subir').onclick = async (ev) => {
          const f = document.getElementById('foto').files[0]; if (!f) return say('Elige la captura de tu comprobante.', 'err');
          if (f.size > 5 * 1024 * 1024) return say('El archivo pesa más de 5 MB. Sube una imagen más liviana.', 'err');
          ev.target.disabled = true;
          const path = u.id + '/' + order.id + '-' + Date.now() + '-' + f.name.replace(/[^\w.\-]/g, '_');
          const up = await sb.storage.from('vouchers').upload(path, f, { upsert: false });
          if (up.error) { ev.target.disabled = false; return say('No se pudo subir: ' + up.error.message, 'err'); }
          const { error } = await sb.rpc('submit_voucher', { p_order: order.id, p_path: path });
          if (error) { ev.target.disabled = false; return say(error.message, 'err'); }
          say('Comprobante enviado. Revisamos tu pago y activamos tu curso; te avisamos por correo.');
        };
      },

      async curso() {
        const u = await user(true); if (!u) return; bar(u);
        const { data: c } = await sb.from('courses').select('*').eq('slug', qs('c') || '').maybeSingle();
        if (!c) return app.insertAdjacentHTML('beforeend', status('Ese curso no existe.', 'err'));
        const { data: ls } = await sb.from('lessons').select('*').eq('course_id', c.id).order('position');
        app.insertAdjacentHTML('beforeend', '<h2>' + esc(c.title) + '</h2><p class="muted" style="margin:8px 0 20px">' + esc(c.description) + '</p>' +
          ((ls && ls.length) ? ls.map((x) => '<div class="lesson"><span>' + esc(x.title) + '</span><span>' + (x.video_url ? '<a class="btn gold small" target="_blank" rel="noopener" href="' + esc(safeUrl(x.video_url)) + '">Ver clase</a> ' : '') + (x.resource_url ? '<a class="btn ghost small" target="_blank" rel="noopener" href="' + esc(safeUrl(x.resource_url)) + '">Material</a>' : '') + '</span></div>').join('')
            : '<div class="note">Aún no hay clases visibles. Si ya pagaste, tu acceso se activa cuando se aprueba el pago.</div>'));
      },

      async admin() {
        const u = await user(true); if (!u) return; bar(u);
        const { data: isAdm } = await sb.rpc('is_admin');
        if (isAdm !== true) return app.insertAdjacentHTML('beforeend', status('Esta página es solo para administradores.', 'err'));
        app.insertAdjacentHTML('beforeend', '<div id="msg" class="form-status" role="status"></div><div class="table-wrap"><table><thead><tr><th>Fecha</th><th>Alumno</th><th>Producto</th><th>Monto</th><th>Estado</th><th>Acción</th></tr></thead><tbody id="b"></tbody></table></div>');
        const load = async () => {
          const { data, error } = await sb.from('orders').select('*, profiles(email,full_name,whatsapp), courses(title), packs(title)').in('status', ['comprobante_enviado']).order('created_at', { ascending: false });
          if (error) return say(error.message, 'err');
          const rows = [];
          for (const o of data) {
            let link = '';
            if (o.voucher_path) { const s = await sb.storage.from('vouchers').createSignedUrl(o.voucher_path, 600); if (s.data) link = '<a class="link" target="_blank" rel="noopener" href="' + esc(s.data.signedUrl) + '">Ver comprobante</a>'; }
            const s = ST[o.status] || [o.status, ''];
            rows.push('<tr><td>' + new Date(o.created_at).toLocaleString('es-PE') + '</td><td>' + esc(o.profiles && o.profiles.full_name) + '<br>' + esc(o.profiles && o.profiles.email) + '<br>' + esc(o.profiles && o.profiles.whatsapp) + '</td><td>' + esc((o.courses && o.courses.title) || (o.packs && o.packs.title)) + '</td><td>' + money(o.amount) + (o.discount_applied ? '<br><small>con 20% dto</small>' : '') + '</td><td><b class="' + s[1] + '">' + s[0] + '</b><br>' + link + '</td><td><button class="btn gold small" data-a="approve_order" data-id="' + o.id + '" type="button">Aprobar</button> <button class="btn ghost small" data-a="reject_order" data-id="' + o.id + '" type="button">Rechazar</button></td></tr>');
          }
          document.getElementById('b').innerHTML = rows.join('') || '<tr><td colspan="6">No hay comprobantes por revisar.</td></tr>';
        };
        await load();
        app.addEventListener('click', async (e) => {
          const a = e.target.dataset && e.target.dataset.a; if (!a) return;
          const { error } = await sb.rpc(a, { p_order: e.target.dataset.id });
          error ? say(error.message, 'err') : load();
        });
      }
    };
    (views[view] || (async () => {}))()
      .catch((err) => { app.insertAdjacentHTML('beforeend', status('Algo salió mal: ' + err.message, 'err')); })
      .finally(() => { const c = document.getElementById('cargando'); if (c) c.remove(); });
  };
  if (document.readyState === 'complete') run(); else window.addEventListener('load', run);
})();
