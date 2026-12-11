/* Trax IA Class · asistente con IA (Gemini vía Supabase Edge Function). No contiene ninguna clave secreta. */
(function () {
  const T = window.TRAX || {}, cfg = T.supabase || {};
  if (!T.asistente || !cfg.url || !cfg.anonKey) return;
  const ENDPOINT = cfg.url.replace(/\/$/, '') + '/functions/v1/asistente';
  const KEY = 'trax_chat';
  const esc = (t) => String(t).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  // texto seguro: escapa, luego convierte **negrita** y enlaces https
  const fmt = (t) => esc(t).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/(https?:\/\/[^\s<]+[^\s<.,;)])/g, '<a href="$1" target="_blank" rel="noopener">$1</a>').replace(/\n/g, '<br>');
  const logged = () => { try { return Object.keys(localStorage).some((k) => /^sb-.*-auth-token$/.test(k) && localStorage.getItem(k)); } catch (e) { return false; } };
  let msgs = []; try { msgs = JSON.parse(sessionStorage.getItem(KEY) || '[]'); } catch (e) {}
  const save = () => { try { sessionStorage.setItem(KEY, JSON.stringify(msgs.slice(-20))); } catch (e) {} };

  const css = document.createElement('style');
  css.textContent = '#tx-b{position:fixed;right:14px;bottom:78px;z-index:9999;width:76px;height:84px;border:0;padding:0;cursor:pointer;background:none;filter:drop-shadow(0 6px 14px rgba(0,0,0,.5));animation:txf 3.2s ease-in-out infinite}#tx-b:hover{transform:scale(1.07)}' +
    '@keyframes txf{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}@keyframes txp{0%{opacity:0;transform:translateY(8px) scale(.95)}100%{opacity:1;transform:none}}@keyframes txe{0%,92%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}#tx-b .eye{transform-box:fill-box;transform-origin:center;animation:txe 4s infinite}' +
    'body:has(.buy-dock) #tx-b{bottom:138px}body:has(.buy-dock) #tx-t{bottom:226px}body:has(.buy-dock) #tx-w{bottom:228px}@media (max-width:620px){#tx-b{bottom:66px}}@media (prefers-reduced-motion:reduce){#tx-b,#tx-b .eye,#tx-t{animation:none!important}}' +
    '#tx-t{position:fixed;right:14px;bottom:166px;z-index:9998;max-width:min(260px,calc(100vw - 40px));display:none;background:#fff;color:#1a1735;border-radius:14px 14px 4px 14px;padding:10px 28px 10px 12px;font:13.5px/1.4 system-ui,sans-serif;box-shadow:0 8px 28px rgba(0,0,0,.4);cursor:pointer;animation:txp .35s ease}#tx-t.on{display:block}#tx-t a{color:#5b2bd9;font-weight:700}#tx-tx{position:absolute;top:4px;right:6px;background:none;border:0;color:#777;font-size:16px;cursor:pointer;line-height:1}' +
    '#tx-w{position:fixed;right:16px;bottom:168px;z-index:9999;width:min(360px,calc(100vw - 32px));height:min(500px,calc(100vh - 190px));display:none;flex-direction:column;background:rgba(16,14,46,.80);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);color:#f2f0ff;border:1px solid rgba(120,110,230,.45);border-radius:16px;box-shadow:0 12px 40px rgba(0,0,0,.55);overflow:hidden;font:14px/1.45 system-ui,sans-serif}' +
    '#tx-w.on{display:flex}#tx-h{padding:12px 14px;background:rgba(27,24,69,.65);font-weight:600;display:flex;justify-content:space-between}#tx-h button{background:none;border:0;color:inherit;font-size:18px;cursor:pointer}' +
    '#tx-m{flex:1;overflow:auto;padding:12px;display:flex;flex-direction:column;gap:8px}.tx-u,.tx-a{max-width:86%;padding:8px 11px;border-radius:12px;word-wrap:break-word}.tx-u{align-self:flex-end;background:#f5c542;color:#1a1400}.tx-a{align-self:flex-start;background:rgba(48,43,120,.72)}.tx-a a{color:#f5c542}' +
    '#tx-q{display:flex;flex-wrap:wrap;gap:6px;padding:0 12px 8px}#tx-q button{background:#23205a;color:#f2f0ff;border:1px solid #3a3670;border-radius:999px;padding:5px 10px;font-size:12px;cursor:pointer}' +
    '#tx-f{display:flex;gap:6px;padding:10px;border-top:1px solid #2b2860}#tx-i{flex:1;background:rgba(10,9,34,.7);color:#f2f0ff;border:1px solid #3a3670;border-radius:10px;padding:9px;font-size:14px}#tx-s{background:#f5c542;color:#1a1400;border:0;border-radius:10px;padding:0 14px;font-weight:700;cursor:pointer}';
  document.head.appendChild(css);

  const root = document.createElement('div');
  root.innerHTML = '<button id="tx-b" type="button" aria-label="Abrir asistente Trax IA"><svg viewBox="0 0 76 84" width="76" height="84" aria-hidden="true">'
  + '<ellipse cx="38" cy="80" rx="20" ry="3" fill="rgba(0,0,0,.25)"/>'
  + '<line x1="38" y1="26" x2="38" y2="19" stroke="#c9c4ff" stroke-width="2.5"/><circle cx="38" cy="17" r="3.5" fill="#f5c542"/>'
  + '<rect x="14" y="30" width="48" height="40" rx="14" fill="#e9e6ff" stroke="#6c5ce7" stroke-width="3"/>'
  + '<rect x="8" y="42" width="6" height="14" rx="3" fill="#6c5ce7"/><rect x="62" y="42" width="6" height="14" rx="3" fill="#6c5ce7"/>'
  + '<rect x="20" y="38" width="36" height="22" rx="9" fill="#1b1845"/>'
  + '<ellipse class="eye" cx="30" cy="48" rx="4" ry="5" fill="#5ef2d6"/><ellipse class="eye" cx="46" cy="48" rx="4" ry="5" fill="#5ef2d6"/>'
  + '<path d="M31 55 Q38 60 45 55" stroke="#5ef2d6" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
  + '<rect x="24" y="27" width="28" height="7" rx="2" fill="#2a2370"/>'
  + '<polygon points="38,12 70,24 38,34 6,24" fill="#2a2370" stroke="#f5c542" stroke-width="1.5" stroke-linejoin="round"/>'
  + '<line x1="62" y1="26" x2="62" y2="42" stroke="#f5c542" stroke-width="2"/><circle cx="62" cy="44" r="3" fill="#f5c542"/>'
  + '</svg></button><div id="tx-t" role="status"></div>' +
    '<div id="tx-w" role="dialog" aria-label="Asistente Trax IA"><div id="tx-h"><span>Asistente Trax IA</span><button id="tx-x" type="button" aria-label="Cerrar">×</button></div><div id="tx-m"></div><div id="tx-q"></div>' +
    '<form id="tx-f"><input id="tx-i" maxlength="500" placeholder="Escribe tu pregunta…" autocomplete="off"><button id="tx-s" type="submit">Enviar</button></form></div>';
  document.body.appendChild(root);
  const $ = (id) => document.getElementById(id), box = $('tx-m');
  const add = (role, text) => { const d = document.createElement('div'); d.className = role === 'user' ? 'tx-u' : 'tx-a'; d.innerHTML = role === 'user' ? esc(text) : fmt(text); box.appendChild(d); box.scrollTop = box.scrollHeight; return d; };
  const quick = () => {
    const q = logged() ? ['¿Qué curso me conviene?', '¿Cómo pago?', '¿Hay descuentos?'] : ['¿Qué puedo aprender gratis?', '¿Qué curso me conviene?', '¿Cómo pago?'];
    $('tx-q').innerHTML = q.map((x) => '<button type="button">' + esc(x) + '</button>').join('');
    $('tx-q').onclick = (e) => { if (e.target.tagName === 'BUTTON') send(e.target.textContent); };
  };
  const hello = () => add('assistant', logged() ? '¡Hola! Soy el asistente de Trax IA. Te ayudo a elegir tu curso y a completar tu pago. ¿Qué quieres lograr con la IA?' : '¡Hola! Soy el asistente de Trax IA. Crea tu cuenta gratis y empieza hoy con una clase gratuita. ¿Quieres que te recomiende por dónde empezar?');
  if (msgs.length) msgs.forEach((m) => add(m.role, m.text)); else hello();
  quick();

  let busy = false;
  async function send(text) {
    text = (text || '').trim(); if (!text || busy) return;
    busy = true; $('tx-q').innerHTML = ''; add('user', text); msgs.push({ role: 'user', text }); $('tx-i').value = '';
    const wait = add('assistant', '…');
    try {
      const r = await fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', apikey: cfg.anonKey },
        body: JSON.stringify({ messages: msgs.slice(-10), logged: logged(), page: location.pathname, debug: /asistente_debug=1/.test(location.search) }) });
      const d = await r.json();
      const reply = (d.reply || 'No pude responder ahora. Escríbenos por WhatsApp.') + (d.debug ? '\n\n[diagnóstico: ' + d.debug + ']' : '');
      wait.innerHTML = fmt(reply); msgs.push({ role: 'assistant', text: reply });
    } catch (e) { wait.innerHTML = fmt('No pude conectarme. Escríbenos por WhatsApp: https://wa.me/' + (T.whatsapp || '')); }
    save(); busy = false; box.scrollTop = box.scrollHeight;
  }
  $('tx-f').onsubmit = (e) => { e.preventDefault(); send($('tx-i').value); };
  const hideTip = () => { $('tx-t').classList.remove('on'); };
  const openChat = () => { hideTip(); try { sessionStorage.setItem('trax_t_off', '1'); } catch (e) {} $('tx-w').classList.add('on'); setTimeout(() => $('tx-i').focus(), 50); };
  $('tx-b').onclick = () => { $('tx-w').classList.contains('on') ? $('tx-w').classList.remove('on') : openChat(); };
  $('tx-x').onclick = () => $('tx-w').classList.remove('on');

  /* Mensajitos del robot: amables, sin presión falsa, se detienen si los cierras o abres el chat */
  const yt = T.youtubeChannel || '';
  const tips = () => {
    const l = logged(), pay = /\/cuenta\/comprar/.test(location.pathname), a = [];
    if (pay) a.push('¿Dudas con el pago? Te guío paso a paso, escríbeme 💳');
    a.push('¡Hola! Estoy aquí para ayudarte si no entiendes algo 👋');
    if (!l) a.push('Crea tu cuenta gratis y empieza hoy con una clase sin costo 🎓');
    if (yt) a.push('🔔 Suscríbete a nuestro canal de YouTube y no te pierdas las clases: <a href="' + esc(yt) + '" target="_blank" rel="noopener">Ir al canal</a>');
    a.push('¿No sabes qué curso elegir? Cuéntame tu meta y te recomiendo uno ✨');
    a.push('Si algo no te queda claro, pregúntame. ¡No hay preguntas tontas!');
    if (!pay) a.push('¿Listo para comprar? Te guío en todo el proceso de pago 🙌');
    return a;
  };
  let ti = 0, shown = 0;
  const off = () => { try { return sessionStorage.getItem('trax_t_off') === '1'; } catch (e) { return false; } };
  function nextTip() {
    if (off() || shown >= 8) return;
    if ($('tx-w').classList.contains('on')) return setTimeout(nextTip, 20000);
    const list = tips(), t = $('tx-t');
    t.innerHTML = list[ti++ % list.length] + '<button id="tx-tx" type="button" aria-label="Cerrar mensaje">×</button>';
    t.classList.add('on'); shown++;
    $('tx-tx').onclick = (e) => { e.stopPropagation(); hideTip(); try { sessionStorage.setItem('trax_t_off', '1'); } catch (er) {} };
    setTimeout(() => { hideTip(); setTimeout(nextTip, 22000); }, 9000);
  }
  $('tx-t').onclick = (e) => { if (e.target.closest('a') || e.target.id === 'tx-tx') return; openChat(); };
  setTimeout(nextTip, 6000);
})();
