/* Trax IA Class — comportamiento del sitio (lee assets/config.js) */
(() => {
  const BASE = ((document.currentScript && document.currentScript.src) || '').replace(/assets\/app\.js.*$/, '');
  const T = window.TRAX || {};
  const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const store = { get: k => { try { return localStorage.getItem(k); } catch (_) { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch (_) {} } };
  const wa = m => `https://wa.me/${T.whatsapp}?text=${encodeURIComponent(m)}`;

  // Menú móvil
  const toggle = $('.menu-toggle'), nav = $('.nav-links');
  const setMenu = o => { nav.classList.toggle('open', o); toggle.setAttribute('aria-expanded', String(o)); toggle.textContent = o ? '✕' : '☰'; };
  if (toggle && nav) {
    toggle.addEventListener('click', () => setMenu(!nav.classList.contains('open')));
    nav.addEventListener('click', e => e.target.closest('a') && setMenu(false));
    document.addEventListener('keydown', e => e.key === 'Escape' && setMenu(false));
    document.addEventListener('click', e => !e.target.closest('.site-header') && setMenu(false));
  }

  // Enlaces de contacto desde la configuración
  $$('[data-wa]').forEach(a => {
  if (/reserv/i.test(a.textContent)) { a.href = (BASE || '/') + 'reservar/'; a.target = '_blank'; a.rel = 'noopener'; return; }
  a.href = wa(a.dataset.wa || `Hola, quiero información sobre ${T.brand}`); a.target = '_blank'; a.rel = 'noopener';});
  $$('[data-mail]').forEach(a => { a.href = `mailto:${T.email}`; if (!a.textContent.trim()) a.textContent = T.email; });
  $$('[data-email-text]').forEach(el => el.textContent = T.email);
  $$('[data-yt-channel]').forEach(a => { if (T.youtubeChannel) { a.href = T.youtubeChannel; a.target = '_blank'; a.rel = 'noopener'; } else a.remove(); });
  $$('[data-year]').forEach(el => el.textContent = new Date().getFullYear());
    // Todo botón "Reservar mi cupo" va directo a la landing, con el curso ya elegido
  const cursoDe = h => /video/i.test(h) ? 'programa' : /web/i.test(h) ? 'web' : /precios/i.test(h) ? 'pack' : '';
  $$('a').forEach(a => {
    if (!/reservar mi cupo/i.test(a.textContent)) return;
    const k = cursoDe(a.getAttribute('href') || '') || cursoDe(location.pathname);
    a.href = (BASE || '/') + 'reservar/' + (k ? '?curso=' + k : '');
    a.target = '_blank'; a.rel = 'noopener'; a.removeAttribute('data-wa');
  });

  // Moneda y precios
  const SYM = { PEN: 'S/ ', USD: 'US$ ' };
  let cur = store.get('trax-cur') || T.moneda;
  if (cur !== 'PEN' && cur !== 'USD') { let tz = ''; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (_) {} cur = tz === 'America/Lima' ? 'PEN' : 'USD'; }
  // Oferta de primeros alumnos: mientras esté activa se muestra el precio de oferta (con el regular tachado)
  const L = T.lanzamiento || {}, until = L.hasta ? new Date(L.hasta + 'T23:59:59') : null;
  let live = L.activa !== false && (!until || until > new Date());
  const price = (k, c) => { const p = (T.precios || {})[k]; if (!p) return null; return live ? p[c] : (p.reg ? p.reg[c] : p[c]); };
  const was = (k, c) => { const p = (T.precios || {})[k]; return live && p && p.reg && p.reg[c] > p[c] ? p.reg[c] : null; };
  const applyCur = () => {
    $$('[data-price]').forEach(el => { const v = price(el.dataset.price, cur); if (v != null) el.textContent = SYM[cur] + v; });
    // precio regular tachado junto a los montos grandes
    $$('.price .amt[data-price]').forEach(el => {
      let w = el.parentElement.querySelector('s.was'); const v = was(el.dataset.price, cur);
      if (v == null) { if (w) w.remove(); return; }
      if (!w) { w = document.createElement('s'); w.className = 'was'; el.after(w); }
      w.textContent = SYM[cur] + v; w.title = 'Precio regular';
    });
    $$('[data-price-old]').forEach(el => { const v = was(el.dataset.priceOld, cur); el.textContent = v != null ? SYM[cur] + v : ''; el.classList.toggle('hide', v == null); });
    $$('[data-zero]').forEach(el => el.textContent = SYM[cur] + '0');
    $$('[data-cur-only]').forEach(el => el.classList.toggle('hide', el.dataset.curOnly !== cur));
    $$('.seg button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.cur === cur)));
    $$('[data-ahorro]').forEach(el => { const a = price('programa', cur), w = price('web', cur), k = price('pack', cur); if (a != null && w != null && k != null) el.textContent = SYM[cur] + (a + w - k); });
  };
  $$('.seg button').forEach(b => b.addEventListener('click', () => { cur = b.dataset.cur; store.set('trax-cur', cur); applyCur(); }));
  applyCur();
  // Precios en vivo desde la hoja "Precios" (si falla, quedan los de config.js)
  if (T.leadsEndpoint) {
    fetch(T.leadsEndpoint + '?accion=precios').then(r => r.json()).then(j => {
      if (j && j.ok && j.precios) { T.precios = j.precios; live = true; applyCur(); }
    }).catch(() => {});
  }
  // Compra: pago manual por WhatsApp; si hay enlace en config.checkout, el botón pasa a pago automático (por producto)
  $$('[data-checkout]').forEach(a => {
    const url = (T.checkout || {})[a.dataset.checkout], box = a.closest('[data-buybox]') || a.parentElement;
    $$('[data-manual]', box).forEach(el => el.classList.toggle('hide', !!url));
    $$('[data-auto]', box).forEach(el => el.classList.toggle('hide', !url));
    if (url) { a.href = url; a.target = '_blank'; a.rel = 'noopener'; a.removeAttribute('data-wa'); a.textContent = a.dataset.buy || a.textContent; }
  });
  // Línea de oferta (solo mientras la oferta esté activa; sin cuentas regresivas inventadas)
  $$('[data-launch]').forEach(el => {
    const bits = [];
    if (live) bits.push('Precio para los primeros alumnos');
    if (until && live) bits.push('hasta el ' + until.toLocaleDateString('es-PE', { day: 'numeric', month: 'long' }));
    if (L.cupos && live) bits.push('primer grupo de ' + L.cupos + ' alumnos');
    el.textContent = bits.join(' · '); el.classList.toggle('hide', !bits.length);
  });
  $$('[data-offer-only]').forEach(el => el.classList.toggle('hide', !live));
  // Ahorro del pack, calculado desde los precios
  // Barra de compra fija en móvil (aparece al bajar)
  const dock = $('.buy-dock'); if (dock) { const f = () => dock.classList.toggle('on', scrollY > 600); addEventListener('scroll', f, { passive: true }); f(); }
  // Barra de progreso de lectura y aparición suave
  const pr = $('.progress'); if (pr) addEventListener('scroll', () => { const h = document.documentElement; pr.style.width = Math.min(100, scrollY / Math.max(1, h.scrollHeight - innerHeight) * 100) + '%'; }, { passive: true });
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.documentElement.classList.add('js');
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 });
    $$('.section-head,.card,.plan,.tl,.step,.flow li,.faq details,.vtile,.webtile,.row-head,.how li,.inc div,.poster:not(.row .poster),.instructor').forEach(el => { el.classList.add('rv'); io.observe(el); });
  }
  // Guía de prompts: se muestra el botón solo si hay enlace en config.guiaUrl
  $$('[data-guia]').forEach(a => { if (T.guiaUrl) { a.href = T.guiaUrl; a.target = '_blank'; a.rel = 'noopener'; } else a.classList.add('hide'); });
  $$('[data-guia-none]').forEach(el => el.classList.toggle('hide', !!T.guiaUrl));
  $$('[data-pay-link]').forEach(a => { if (T.paypalUrl) { a.href = T.paypalUrl; a.target = '_blank'; a.rel = 'noopener'; } });

  // YouTube: carga bajo demanda (no descarga nada hasta que se pulsa play)
  const ytParse = v => { v = (v || '').trim(); if (!v) return null; const l = v.match(/[?&]list=([\w-]+)/); if (l && !/[?&]v=/.test(v)) return { list: l[1] };
    const m = v.match(/(?:youtu\.be\/|v=|embed\/|shorts\/)([\w-]{11})/) || v.match(/^([\w-]{11})$/); return m ? { id: m[1] } : (/^PL[\w-]+$/.test(v) ? { list: v } : null); };
  $$('[data-yt]').forEach(box => {
    const y = ytParse((T.videos || {})[box.dataset.yt]); if (!y) return;
    const title = box.dataset.title || 'Video';
    const src = y.id ? `https://www.youtube-nocookie.com/embed/${y.id}?autoplay=1&rel=0` : `https://www.youtube-nocookie.com/embed/videoseries?list=${y.list}&autoplay=1&rel=0`;
    box.innerHTML = '';
    const btn = document.createElement('button'); btn.type = 'button'; btn.setAttribute('aria-label', `Reproducir: ${title}`);
    if (y.id) btn.style.backgroundImage = `url(https://i.ytimg.com/vi/${y.id}/hqdefault.jpg)`; else btn.style.background = 'var(--panel2)';
    btn.addEventListener('click', () => { const f = document.createElement('iframe'); f.src = src; f.title = title; f.allow = 'accelerometer; autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin'; box.innerHTML = ''; box.append(f); });
    box.append(btn);
  });

  // Webs de ejemplo
  $$('[data-webs]').forEach(box => (T.webs || []).forEach(w => {
    const el = document.createElement(w.url ? 'a' : 'div'); el.className = 'webtile';
    if (w.url) { el.href = w.url; el.target = '_blank'; el.rel = 'noopener'; }
    el.innerHTML = `<div class="bar"><i></i><i></i><i></i></div>${w.img ? '<img class="shot" alt="" loading="lazy">' : ''}<span class="badge">${w.tipo || 'Web'}</span><h3></h3><p class="muted small"></p>`;
    $('h3', el).textContent = w.titulo; $('p', el).textContent = w.url ? 'Ver sitio publicado →' : 'Se publica pronto.';
    if (w.img) { const im = $('img', el); im.src = BASE + w.img; im.alt = 'Vista de ' + w.titulo; }
    box.append(el);
  }));

  // Preselección de interés (?interes=...)
  const INT = { 'masterclass': 'Masterclass gratuita', 'minicurso': 'Minicurso de IA', 'programa': 'Programa: Genera videos con IA', 'web-curso': 'Curso: Crea páginas web con IA', 'pack': 'Pack: video + páginas web',
    'videos': 'Videos cortos en lote', 'anuncio': 'Anuncio o proyecto audiovisual', 'web': 'Página web o catálogo', 'agente': 'Agente de IA / automatización', 'otro': 'Otro' };
  const sel = $('#interes'); if (sel) { const v = INT[new URLSearchParams(location.search).get('interes')]; if (v) sel.value = v; }

  // Formularios
  const labelOf = el => { const l = el.id && $(`label[for="${el.id}"]`); return (l ? l.textContent : el.name).replace('*', '').trim(); };
  $$('[data-form]').forEach(form => form.addEventListener('submit', async e => {
    e.preventDefault(); if (!form.reportValidity()) return;
    const status = $('.form-status', form), say = (t, err) => { status.textContent = t; status.classList.toggle('err', !!err); };
    const lines = [], data = {};
    $$('input[name],select[name],textarea[name]', form).forEach(el => { if (el.type === 'checkbox' && !el.checked) return; const v = (el.type === 'checkbox' ? 'Sí' : el.value).trim(); if (!v) return; data[el.name] = v; lines.push(`${labelOf(el)}: ${v}`); });
    const subject = form.dataset.form, text = `Hola, soy ${data.nombre || ''}. ${subject}.\n` + lines.join('\n');
    let saved = false;
    if (T.leadsEndpoint) { try { await fetch(T.leadsEndpoint, { method: 'POST', mode: 'no-cors', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify({ fecha: new Date().toISOString(), formulario: subject, pagina: location.pathname, ...data }) }); saved = true; } catch (_) {} }
    const next = form.dataset.next;
    if (next) {
      if (!saved) window.open(wa(text), '_blank', 'noopener');
      say('¡Listo! Te llevamos a los siguientes pasos…'); form.reset();
      setTimeout(() => { location.href = next; }, saved ? 400 : 900); return;
    }
    const via = form.dataset.via || 'whatsapp';
    if (via === 'sheet' && saved) { say('¡Listo! Recibimos tus datos y te escribiremos pronto.'); form.reset(); return; }
    if (via === 'mail') { location.href = `mailto:${T.email}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(text)}`; say('Se abrió tu correo con el mensaje listo para enviar.'); return; }
    say(saved ? 'Recibimos tus datos. Abriendo WhatsApp para continuar…' : 'Abriendo WhatsApp con tu mensaje…'); window.open(wa(text), '_blank', 'noopener');
  }));

  // Estimador (empresas)
  $$('[data-est]').forEach(f => { const out = $('.est-out', f), calc = () => { let a = 0, b = 0; $$('input:checked', f).forEach(i => { a += +i.dataset.min; b += +i.dataset.max; }); out.textContent = !a ? 'US$ 0' : a === b ? `US$ ${a}` : `US$ ${a} – ${b}`; }; f.addEventListener('change', calc); calc(); });

  // ===== v8: comportamiento de plataforma de clases =====
  const href = u => { let [p, f] = u.split('#'); p = p.replace(/^\//, ''); if ((p === '' || p.endsWith('/')) && location.protocol === 'file:') p += 'index.html'; return BASE + p + (f ? '#' + f : ''); };
  // Aviso superior (se puede cerrar)
  const tb = $('[data-topbar]'); if (tb && store.get('trax-bar') !== '1') { tb.hidden = false; $('button', tb).addEventListener('click', () => { tb.hidden = true; store.set('trax-bar', '1'); }); }
  // Menú Explorar
  const ex = $('.explore-btn'), mega = $('#mega');
  if (ex && mega) {
    const setEx = o => { mega.hidden = !o; ex.setAttribute('aria-expanded', String(o)); };
    ex.addEventListener('click', () => setEx(mega.hidden));
    document.addEventListener('keydown', e => e.key === 'Escape' && setEx(false));
    document.addEventListener('click', e => !e.target.closest('.site-header') && setEx(false));
    mega.addEventListener('click', e => e.target.closest('a') && setEx(false));
  }
  // Buscador
  const ov = $('#search');
  if (ov) {
    const inp = $('input', ov), res = $('.ov-res', ov), idx = window.TRAX_INDEX || [];
    const norm = t => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    const render = q => { q = norm(q.trim()); const hits = (q ? idx.filter(i => norm(i.t + ' ' + i.d + ' ' + i.k).includes(q)) : idx.filter(i => i.g !== 'pagina').slice(0, 6)).slice(0, 8);
      res.innerHTML = hits.length ? hits.map(i => `<a href="${href(i.u)}"><b>${i.t}</b><span>${i.d}</span></a>`).join('') : '<p class="muted">Sin resultados. Prueba con "prompts", "video" o "web".</p>'; };
    const open = () => { ov.hidden = false; inp.value = ''; render(''); setTimeout(() => inp.focus(), 30); }, close = () => { ov.hidden = true; };
    $$('[data-search]').forEach(b => b.addEventListener('click', open));
    inp.addEventListener('input', () => render(inp.value));
    $('.x', ov).addEventListener('click', close); ov.addEventListener('click', e => e.target === ov && close());
    document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); else if ((e.key === '/' || ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k')) && !/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)) { e.preventDefault(); open(); } });
  }
  // Mi lista (se guarda en el navegador)
  const LST = { get: () => { try { return JSON.parse(store.get('trax-list') || '[]'); } catch (_) { return []; } }, set: a => store.set('trax-list', JSON.stringify(a)) };
  const paint = () => { const l = LST.get(); $$('[data-save]').forEach(b => b.setAttribute('aria-pressed', String(l.includes(b.dataset.save)))); $$('[data-list-count]').forEach(c => { c.textContent = l.length; c.hidden = !l.length; });
    $$('[data-mylist]').forEach(box => { const idx = window.TRAX_INDEX || []; box.innerHTML = ''; l.forEach(id => { const it = idx.find(x => x.id === id); if (!it) return; const a = document.createElement('a'); a.className = 'mylist-item'; a.href = href(it.u);
      a.innerHTML = '<b></b><span></span>'; $('b', a).textContent = it.t; $('span', a).textContent = it.g === 'gratis' ? 'Gratis' : 'De pago'; box.append(a); });
      const em = $('[data-mylist-empty]'); if (em) em.classList.toggle('hide', !!box.children.length); }); };
  document.addEventListener('click', e => { const b = e.target.closest('[data-save]'); if (!b) return; e.preventDefault(); const l = LST.get(), k = b.dataset.save, i = l.indexOf(k); if (i < 0) l.push(k); else l.splice(i, 1); LST.set(l); paint(); });
  paint();
  // Carruseles
  $$('.rowsec').forEach(sec => { const r = $('.row', sec); $$('.row-btn', sec).forEach(b => b.addEventListener('click', () => r.scrollBy({ left: +b.dataset.dir * r.clientWidth * .85, behavior: 'smooth' }))); });
  // Catálogo con filtros
  $$('[data-catalog-wrap]').forEach(w => { const items = $$('.poster', w), chips = $$('[data-filter]', w), empty = $('[data-empty]', w), cnt = $('[data-count]', w);
    const apply = f => { let n = 0; items.forEach(it => { const ok = f === 'todo' || it.dataset.tags.split(' ').includes(f); it.classList.toggle('hide', !ok); if (ok) n++; }); chips.forEach(c => c.setAttribute('aria-pressed', String(c.dataset.filter === f))); if (empty) empty.classList.toggle('hide', n > 0); if (cnt) cnt.textContent = n + (n === 1 ? ' resultado' : ' resultados'); };
    chips.forEach(c => c.addEventListener('click', () => apply(c.dataset.filter))); const q = new URLSearchParams(location.search).get('tema'); apply(q && chips.some(c => c.dataset.filter === q) ? q : 'todo'); });
  // Tu ruta (progreso guardado en el navegador)
  $$('[data-ruta]').forEach(box => { let st; try { st = JSON.parse(store.get('trax-ruta') || '[]'); } catch (_) { st = []; } const bar = $('[data-ruta-bar]', box), txt = $('[data-ruta-text]', box), bx = $$('input[type=checkbox]', box);
    const pt = () => { const n = bx.filter(b => b.checked).length; bar.style.width = (n / bx.length * 100) + '%'; txt.textContent = n + ' de ' + bx.length + ' pasos completados'; };
    bx.forEach(b => { b.checked = st.includes(b.value); b.addEventListener('change', () => { store.set('trax-ruta', JSON.stringify(bx.filter(x => x.checked).map(x => x.value))); pt(); }); }); pt(); });
  // Pestañas fijas en páginas de clase
  const pgt = $('.page-tabs'), hd = $('.site-header');
  if (pgt && hd) { const d = pgt.cloneNode(true); d.className = 'tabs-dock'; document.body.append(d); const f = () => { d.style.top = hd.offsetHeight + 'px'; d.classList.toggle('on', pgt.getBoundingClientRect().bottom < hd.offsetHeight); }; addEventListener('scroll', f, { passive: true }); addEventListener('resize', f); f(); }

  // Reproductor del inicio: videos propios, cambio aleatorio y miniaturas (lee T.reel en config.js)
  const reel = $('[data-reel]');
  if (reel) {
    const item = r => { const y = ytParse(r.yt); const id = y && y.id; return { t: r.titulo || '', k: r.tipo || '', v: r.video || '', id, auto: !!r.auto,
      p: r.poster || (id ? `https://i.ytimg.com/vi/${id}/hqdefault.jpg` : ''), big: id ? `https://i.ytimg.com/vi/${id}/maxresdefault.jpg` : '', url: id ? `https://youtu.be/${id}` : (r.url || '') }; };
    let list = (T.reel || []).map(item).filter(x => x.v || x.p);
    if (!list.length) list = ['hiperrealista', 'storytelling', 'anime', 'otro'].map(k => item({ yt: (T.videos || {})[k], titulo: ({ hiperrealista: 'Historia hiperrealista', storytelling: 'Storytelling', anime: 'Anime 2D', otro: 'Otros estilos' })[k] })).filter(x => x.id);
    const media = $('[data-reel-media]', reel), title = $('[data-reel-title]', reel), type = $('[data-reel-type]', reel), open = $('[data-reel-open]', reel),
      thumbs = $('[data-reel-thumbs]', reel), playBtn = $('[data-reel-play]', reel), scr = $('.reel-screen', reel), prog = $('[data-reel-prog]', reel), count = $('[data-reel-count]', reel), next = $('[data-reel-next]', reel);
    if (!list.length) { reel.hidden = true; } else {
      let playing = false;
      // referrerPolicy evita el "Error 153/450" de YouTube (el embed necesita recibir un Referer válido).
      const embed = (it, mute) => { const f = document.createElement('iframe'); f.src = `https://www.youtube-nocookie.com/embed/${it.id}?autoplay=1&mute=${mute ? 1 : 0}&playsinline=1&rel=0&modestbranding=1&loop=1&playlist=${it.id}`;
        f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; f.title = it.t || 'Video'; f.setAttribute('frameborder', '0'); f.referrerPolicy = 'strict-origin-when-cross-origin'; return f; };
      let cur = -1, hov = false;
      const rand = () => { if (list.length < 2) return 0; let n; do { n = Math.floor(Math.random() * list.length); } while (n === cur); return n; };
      const show = (n, play, mute) => {
        cur = n; const it = list[n]; media.innerHTML = ''; playing = !!(play && it.id && !it.v); scr.classList.toggle('is-playing', playing); playBtn.hidden = !(it.id && !it.v) || playing;
        let el;
        if (playing) { el = embed(it, mute); }
        else if (it.v) { el = document.createElement('video'); el.src = BASE + it.v; el.muted = true; el.loop = true; el.playsInline = true; el.autoplay = true; if (it.p) el.poster = it.p.startsWith('http') ? it.p : BASE + it.p; el.play && el.play().catch(() => {}); }
        else { el = new Image(); el.alt = it.t; el.src = it.big || it.p; el.onerror = () => { if (it.p && el.src !== it.p) el.src = it.p; }; el.onload = () => { if (el.naturalWidth <= 120 && it.p) el.src = it.p; }; }
        media.append(el);
        title.textContent = it.t; type.textContent = it.k; if (it.url) { open.href = it.url; open.hidden = false; } else open.hidden = true;
        $$('.reel-thumb', thumbs).forEach((b, i) => { b.classList.toggle('on', i === n); b.setAttribute('aria-current', i === n ? 'true' : 'false'); });
        count.textContent = `Video ${n + 1} de ${list.length}`;
      };
      // Miniaturas y botón "Otro video": navegación manual (el video destacado NO cambia solo).
      list.forEach((it, i) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'reel-thumb'; b.setAttribute('role', 'listitem'); b.setAttribute('aria-label', it.t || `Video ${i + 1}`);
        if (it.p) { const im = new Image(); im.src = it.p.startsWith('http') ? it.p : BASE + it.p; im.alt = ''; im.loading = 'lazy'; b.append(im); } b.addEventListener('click', () => show(i, true, true)); thumbs.append(b); });
      next && next.addEventListener('click', () => show(rand(), true, true));
      reel.addEventListener('mouseenter', () => hov = true); reel.addEventListener('mouseleave', () => hov = false);
      playBtn.addEventListener('click', () => show(cur, true, false));
      // Barra de progreso: solo decoraba el cambio automático; como ahora no hay cambio automático, se oculta.
      const progWrap = prog && prog.closest('.reel-prog'); if (progWrap) progWrap.hidden = true;
      // El video marcado con auto:true en config.js es el que se muestra siempre, reproduciéndose solo (silenciado) sin pulsar play.
      const first = list.findIndex(x => x.auto && x.id);
      first >= 0 ? show(first, true, true) : show(0, true, true);
    }
  }
})();
