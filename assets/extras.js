/* Trax IA Class · extras
   1) Registro al tocar contenido gratis (masterclass, minicurso, guía de prompts): ventana con Google/correo + términos y privacidad.
   2) Cursos especializados leídos desde Supabase: precios, títulos, temario y comparación se editan en la tabla "courses".
   No contiene ninguna clave secreta (solo la publishable key que ya está en config.js). */
(function () {
  const T = window.TRAX || {}, cfg = T.supabase || {};
  if (!cfg.url || !cfg.anonKey) return;
  const isCuenta = /\/cuenta\//.test(location.pathname);   // en /cuenta/ ya existe su propio sistema de ingreso
  const SUPA_JS = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.75.0/dist/umd/supabase.js';
  const esc = (t) => String(t == null ? '' : t).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const store = {
    get: (k) => { try { return localStorage.getItem(k); } catch (e) { return null; } },
    set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} },
    del: (k) => { try { localStorage.removeItem(k); } catch (e) {} },
  };
  const logged = () => { try { return Object.keys(localStorage).some((k) => /^sb-.*-auth-token$/.test(k) && localStorage.getItem(k)); } catch (e) { return false; } };

  /* ---------- cliente de Supabase (se carga solo cuando hace falta) ---------- */
  let clientP = null;
  function client() {
    if (clientP) return clientP;
    clientP = new Promise((ok, fail) => {
      const make = () => ok(window.supabase.createClient(cfg.url, cfg.anonKey));
      if (window.supabase && window.supabase.createClient) return make();
      const s = document.createElement('script'); s.src = SUPA_JS; s.onload = make; s.onerror = fail; document.head.appendChild(s);
    });
    return clientP;
  }

  /* ---------- 1) Registro al tocar contenido gratis ---------- */
  const css = document.createElement('style');
  css.textContent = '#tg-o{position:fixed;inset:0;z-index:10000;background:rgba(4,3,20,.72);backdrop-filter:blur(6px);display:none;align-items:center;justify-content:center;padding:16px}#tg-o.on{display:flex}' +
    '#tg-c{position:relative;width:min(420px,100%);max-height:92vh;overflow:auto;background:rgba(16,14,46,.96);color:#f2f0ff;border:1px solid rgba(120,110,230,.5);border-radius:18px;padding:24px 22px;font:15px/1.5 system-ui,sans-serif;box-shadow:0 20px 60px rgba(0,0,0,.6)}' +
    '#tg-c h2{margin:0 0 6px;font-size:1.3rem}#tg-c p{margin:0 0 12px;color:#c9c5f2}#tg-x{position:absolute;top:10px;right:12px;background:none;border:0;color:#c9c5f2;font-size:22px;cursor:pointer}' +
    '#tg-c label.ck{display:flex;gap:10px;align-items:flex-start;font-size:.86rem;color:#d9d6f7;margin:14px 0}#tg-c label.ck input{margin-top:3px;width:18px;height:18px;flex:none}#tg-c a{color:#f5c542}' +
    '#tg-c button.b{width:100%;padding:12px;border-radius:12px;border:0;font-weight:700;font-size:15px;cursor:pointer;background:#f5c542;color:#1a1400}#tg-c button.b:disabled{opacity:.45;cursor:not-allowed}' +
    '#tg-c button.g{background:#fff;color:#222;display:flex;align-items:center;justify-content:center;gap:10px}#tg-c .or{text-align:center;margin:14px 0 8px;font-size:.82rem;color:#9f9bd0}' +
    '#tg-c input.t{width:100%;box-sizing:border-box;margin:0 0 8px;padding:11px;border-radius:10px;border:1px solid #3a3670;background:rgba(10,9,34,.8);color:#f2f0ff;font-size:15px}' +
    '#tg-c .row{display:grid;grid-template-columns:1fr 1fr;gap:8px}#tg-c button.s{background:#23205a;color:#f2f0ff;border:1px solid #3a3670}#tg-m{min-height:1.2em;font-size:.86rem;margin-top:8px;color:#ffb3c7}' +
    '#tg-b{position:fixed;left:14px;bottom:14px;z-index:9998;max-width:min(340px,calc(100vw - 28px));background:#fff;color:#1a1735;border-radius:14px;padding:12px 34px 12px 14px;font:14px/1.4 system-ui,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.45)}#tg-b a{color:#5b2bd9;font-weight:700}#tg-bx{position:absolute;top:4px;right:8px;background:none;border:0;font-size:18px;color:#777;cursor:pointer}';
  document.head.appendChild(css);

  let ctx = null;
  function build() {
    if (document.getElementById('tg-o')) return;
    const d = document.createElement('div'); d.id = 'tg-o';
    d.innerHTML = '<div id="tg-c" role="dialog" aria-modal="true" aria-labelledby="tg-t"><button id="tg-x" type="button" aria-label="Cerrar">×</button>' +
      '<h2 id="tg-t">Crea tu cuenta gratis para continuar</h2><p>Así guardamos tu avance y, cuando quieras un curso, ya estás listo para comprar sin volver a registrarte.</p>' +
      '<label class="ck"><input type="checkbox" id="tg-k"><span>Acepto los <a href="/legal/terminos/" target="_blank" rel="noopener">Términos y condiciones</a> y la <a href="/legal/privacidad/" target="_blank" rel="noopener">Política de privacidad</a>.</span></label>' +
      '<button class="b g" id="tg-g" type="button" disabled><svg width="18" height="18" viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.8 2.4 30.3 0 24 0 14.6 0 6.5 5.4 2.6 13.2l7.9 6.1C12.4 13.6 17.7 9.5 24 9.5z"/><path fill="#4285F4" d="M46.5 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.7c-.6 3-2.3 5.5-4.8 7.2l7.6 5.9c4.5-4.1 7-10.2 7-17.6z"/><path fill="#FBBC05" d="M10.5 28.7A14.5 14.5 0 0 1 9.5 24c0-1.6.3-3.2.8-4.7l-7.9-6.1A24 24 0 0 0 0 24c0 3.9.9 7.5 2.6 10.8l7.9-6.1z"/><path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.6-5.9c-2.1 1.4-4.9 2.3-8.3 2.3-6.3 0-11.6-4.1-13.5-9.8l-7.9 6.1C6.5 42.6 14.6 48 24 48z"/></svg>Continuar con Google</button>' +
      '<div class="or">o con tu correo</div><input class="t" id="tg-e" type="email" placeholder="Correo" autocomplete="email"><input class="t" id="tg-p" type="password" placeholder="Contraseña (mínimo 6 caracteres)" autocomplete="current-password">' +
      '<div class="row"><button class="b" id="tg-in" type="button" disabled>Ingresar</button><button class="b s" id="tg-up" type="button" disabled>Crear cuenta</button></div>' +
      '<div id="tg-m" role="status"></div></div>';
    document.body.appendChild(d);
    const say = (t) => { document.getElementById('tg-m').textContent = t || ''; };
    const k = document.getElementById('tg-k');
    k.onchange = () => { ['tg-g', 'tg-in', 'tg-up'].forEach((id) => { document.getElementById(id).disabled = !k.checked; }); say(''); };
    document.getElementById('tg-x').onclick = () => d.classList.remove('on');
    d.onclick = (e) => { if (e.target === d) d.classList.remove('on'); };
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') d.classList.remove('on'); });
    const prepare = () => {
      store.set('trax_terms_ok', '1'); store.set('trax_next', ctx.redirect);
      if (ctx.pending) store.set('trax_pending', JSON.stringify(ctx.pending)); else store.del('trax_pending');
    };
    document.getElementById('tg-g').onclick = async () => {
      try { prepare(); const sb = await client(); const { error } = await sb.auth.signInWithOAuth({ provider: 'google', options: { redirectTo: ctx.redirect } }); if (error) say('No se pudo iniciar con Google: ' + error.message); }
      catch (e) { say('No se pudo conectar. Revisa tu internet e intenta de nuevo.'); }
    };
    const mail = async (create) => {
      const email = document.getElementById('tg-e').value.trim(), pass = document.getElementById('tg-p').value;
      if (!email || pass.length < 6) return say('Escribe tu correo y una contraseña de al menos 6 caracteres.');
      try {
        prepare(); const sb = await client(); say('Un momento…');
        if (create) {
          const { data, error } = await sb.auth.signUp({ email, password: pass });
          if (error) return say('No pudimos crear la cuenta: ' + error.message);
          if (!data.session) return say('Cuenta creada. Revisa tu correo para confirmarla y luego ingresa.');
        } else {
          const { error } = await sb.auth.signInWithPassword({ email, password: pass });
          if (error) return say('No pudimos ingresar: revisa tu correo y contraseña.');
        }
        location.href = ctx.redirect;
      } catch (e) { say('No se pudo conectar. Intenta de nuevo.'); }
    };
    document.getElementById('tg-in').onclick = () => mail(false);
    document.getElementById('tg-up').onclick = () => mail(true);
  }
  function openGate(c) {
    ctx = c; build();
    const o = document.getElementById('tg-o'); o.classList.add('on');
    document.getElementById('tg-m').textContent = '';
    setTimeout(() => { const g = document.getElementById('tg-k'); if (g) g.focus(); }, 50);
  }

  if (!isCuenta) {
    document.addEventListener('click', (e) => {
      const a = e.target.closest && e.target.closest('a'); if (!a || logged()) return;
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey) return;
      if (a.hasAttribute('data-guia')) {   // guía de prompts: tras ingresar, vuelve a esta página y aparece un aviso para abrirla
        e.preventDefault(); e.stopPropagation();
        return openGate({ redirect: location.href.split('#')[0], pending: { url: a.href, label: 'Abrir mi guía de prompts' } });
      }
      let u; try { u = new URL(a.href, location.href); } catch (err) { return; }
      if (u.origin === location.origin && /\/academia\/(masterclass|minicurso)\//.test(u.pathname) && u.pathname !== location.pathname) {
        e.preventDefault(); e.stopPropagation(); openGate({ redirect: u.href });
      }
    }, true);
  }

  /* Al volver de Google (o al cargar con sesión): guarda que aceptó los términos, lo lleva a donde iba y muestra su aviso pendiente */
  function afterLogin(session) {
    const u = session && session.user; if (!u) return;
    if (store.get('trax_terms_ok') && !(u.user_metadata && u.user_metadata.terms_accepted_at)) {
      client().then((sb) => sb.auth.updateUser({ data: { terms_accepted_at: new Date().toISOString(), terms_version: '2026-12' } })).catch(() => {});
    }
    const next = store.get('trax_next');
    if (next) {
      store.del('trax_next');
      if (next.split('#')[0] !== location.href.split('#')[0]) { location.replace(next); return; }
    }
    const raw = store.get('trax_pending'); if (!raw) return;
    try {
      const p = JSON.parse(raw); store.del('trax_pending');
      const b = document.createElement('div'); b.id = 'tg-b';
      b.innerHTML = '¡Listo, ya tienes tu cuenta! <a href="' + esc(p.url) + '" target="_blank" rel="noopener">' + esc(p.label || 'Continuar') + ' →</a><button id="tg-bx" type="button" aria-label="Cerrar">×</button>';
      document.body.appendChild(b);
      b.querySelector('a').onclick = () => b.remove(); document.getElementById('tg-bx').onclick = () => b.remove();
    } catch (e) { store.del('trax_pending'); }
  }
  if (!isCuenta) {
    const back = /access_token=|[?&]code=/.test(location.hash + location.search);
    if (back) client().then((sb) => sb.auth.getSession().then(({ data }) => {
      afterLogin(data.session);
      if (/access_token=|[?&]code=/.test(location.hash + location.search)) history.replaceState(null, '', location.pathname);
    })).catch(() => {});
    else if (logged() && (store.get('trax_next') || store.get('trax_pending'))) client().then((sb) => sb.auth.getSession().then(({ data }) => afterLogin(data.session))).catch(() => {});
  }

  /* ---------- 2) Cursos leídos desde Supabase (tabla "courses") ---------- */
  const money = (n) => 'S/ ' + (Number(n) % 1 ? Number(n).toFixed(2) : Number(n));
  const lines = (t) => String(t || '').split('\n').map((x) => x.trim()).filter(Boolean);
  const cardHtml = (c) => {
    const tem = lines(c.temario).map((x) => '<li>' + esc(x) + '</li>').join('');
    const vs = c.mercado_precio ? '<div class="vs"><div><span>En el mercado</span><b>' + esc(c.mercado_precio) + '</b><small>' + esc(c.mercado_etiqueta) + (c.mercado_fuente ? ' · ' + esc(c.mercado_fuente) : '') + '</small></div><div class="us"><span>Aquí</span><b>' + money(c.price) + '</b><small>pago único</small></div></div>' : '';
    return '<div class="card spec" id="' + esc(c.slug) + '"><span class="badge paid">Pago único</span><h3>' + esc(c.title) + '</h3><p>' + esc(c.description) + '</p>' +
      (c.obtienes ? '<p class="get"><b>Lo que obtienes:</b> ' + esc(c.obtienes) + '</p>' : '') + (tem ? '<details class="tem"><summary>Ver temario</summary><ol>' + tem + '</ol></details>' : '') + vs +
      '<div class="price"><span class="amt">' + money(c.price) + '</span></div><a class="btn gold push" href="/cuenta/comprar/?t=course&amp;s=' + encodeURIComponent(c.slug) + '">Comprar</a></div>';
  };
  function fill(el, c) {
    const set = (sel, fn) => { const n = el.querySelector(sel); if (n) fn(n); };
    set('h3', (n) => { n.textContent = c.title; });
    set('p:not(.get)', (n) => { n.textContent = c.description; });
    if (c.obtienes) set('.get', (n) => { n.innerHTML = '<b>Lo que obtienes:</b> ' + esc(c.obtienes); });
    const tem = lines(c.temario); if (tem.length) set('.tem ol', (n) => { n.innerHTML = tem.map((x) => '<li>' + esc(x) + '</li>').join(''); });
    set('.price .amt', (n) => { n.textContent = money(c.price); });
    set('.vs .us b', (n) => { n.textContent = money(c.price); });
    if (c.mercado_precio) set('.vs > div:first-child', (n) => { n.innerHTML = '<span>En el mercado</span><b>' + esc(c.mercado_precio) + '</b><small>' + esc(c.mercado_etiqueta) + (c.mercado_fuente ? ' · ' + esc(c.mercado_fuente) : '') + '</small>'; });
  }
  async function hydrate() {
    let rows;
    try {
      const r = await fetch(cfg.url.replace(/\/$/, '') + '/rest/v1/courses?select=slug,title,line,description,price,position,obtienes,temario,mercado_etiqueta,mercado_precio,mercado_fuente&order=position', { headers: { apikey: cfg.anonKey } });
      if (!r.ok) return; rows = await r.json();
    } catch (e) { return; }
    if (!Array.isArray(rows) || !rows.length) return;   // si algo falla, se queda la versión escrita en la página
    const by = {}; rows.forEach((c) => { by[c.slug] = c; });
    const gridOf = {};
    document.querySelectorAll('.card.spec').forEach((el) => {
      const c = by[el.id];
      if (!c) { el.style.display = 'none'; return; }   // curso oculto (is_active = false) o borrado
      fill(el, c); gridOf[c.line] = gridOf[c.line] || el.parentElement;
    });
    rows.forEach((c) => {   // cursos nuevos: se agregan en la sección de su línea
      if (Number(c.price) > 0 && !document.getElementById(c.slug) && gridOf[c.line]) gridOf[c.line].insertAdjacentHTML('beforeend', cardHtml(c));
    });
    document.querySelectorAll('a[href*="especializados/"]').forEach((a) => {   // tarjetas pequeñas y carteles de portada, academia y precios
      const m = (a.getAttribute('href') || '').match(/especializados\/(?:index\.html)?#([\w-]+)/); if (!m) return;
      const box = a.closest('.poster, .card.minic'); if (!box) return;
      const c = by[m[1]];
      if (!c) { box.style.display = 'none'; return; }
      const price = box.querySelector('.pprice, .amt'); if (price) price.textContent = money(c.price);
      const title = box.querySelector('h3 a, b'); if (title) title.textContent = c.title;
    });
  }
  if (document.querySelector('.card.spec, .card.minic, .poster a[href*="especializados/#"], .poster a[href*="especializados/index.html#"]')) hydrate();
})();
