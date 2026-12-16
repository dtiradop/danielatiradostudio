// Daniela Tirado Studio — interacciones
(function () {
  /* ============================================================
     CORREO DEL FORMULARIO
     Los mensajes se envían con FormSubmit (formsubmit.co). El primer
     envío manda un correo de activación a esta dirección: ábrelo y
     haz clic en "Activate Form" una sola vez.
     ============================================================ */
  const CORREO_DESTINO = 'hola@danielatiradostudio.com';

  document.documentElement.classList.add('js');
  const EN = document.documentElement.lang === 'en';
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const T = EN ? {
    all: 'all', open: 'Open menu', close: 'Close menu', sending: 'Sending…',
    ok: 'Message sent. We’ll reply within 24 business hours.',
    err: 'The message couldn’t be sent. Write to us on <a href="https://wa.me/573226258475" target="_blank" rel="noopener">WhatsApp</a> or at ',
    subject: 'New website inquiry (EN): '
  } : {
    all: 'todos', open: 'Abrir menú', close: 'Cerrar menú', sending: 'Enviando…',
    ok: 'Mensaje enviado. Te respondemos en menos de 24 horas hábiles.',
    err: 'No se pudo enviar el mensaje. Escríbenos por <a href="https://wa.me/573226258475" target="_blank" rel="noopener">WhatsApp</a> o a ',
    subject: 'Nuevo contacto web: '
  };

  // ---------- Menú móvil ----------
  const bar = document.querySelector('.bar');
  const menuBtn = document.querySelector('.bar__menu');
  if (bar && menuBtn) {
    menuBtn.addEventListener('click', () => {
      const open = bar.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', open);
      menuBtn.setAttribute('aria-label', open ? T.close : T.open);
    });
    bar.querySelectorAll('.tab').forEach(a => a.addEventListener('click', () => bar.classList.remove('open')));
  }

  // ---------- Terminal del hero: un solo momento animado ----------
  const lines = [...document.querySelectorAll('.term__line')];
  if (lines.length) {
    if (reduce) lines.forEach(l => l.classList.add('on'));
    else lines.forEach((l, i) => setTimeout(() => l.classList.add('on'), 350 + i * 330));
  }

  // ---------- Portafolio: filtros + vista previa ----------
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const list = document.querySelector('[data-portfolio="all"]');
  const filters = document.getElementById('filters');
  const preview = document.querySelector('.preview');
  if (list) {
    const rows = [...list.querySelectorAll('.file-row')];
    const show = row => {
      if (!preview || !row) return;
      rows.forEach(r => r.classList.toggle('is-active', r === row));
      const d = row.dataset;
      preview.innerHTML = `
        <div class="preview__frame"><div class="preview__ph"><b>${esc(d.name)}</b><span>${esc(d.short)}</span></div>
          <img src="${esc(d.shot)}" alt="" loading="lazy" onerror="this.remove()"></div>
        <div class="preview__meta"><h3>${esc(d.name)}</h3><p>${esc(d.desc)}</p>
          <a class="btn btn--ghost btn--sm" href="${esc(row.href)}" target="_blank" rel="noopener">${esc(d.short)} ↗</a></div>`;
    };
    rows.forEach(r => { r.addEventListener('mouseenter', () => show(r)); r.addEventListener('focus', () => show(r)); });
    show(rows[0]);

    if (filters) {
      const cats = [T.all, ...new Set(rows.map(r => r.dataset.cat))];
      const count = c => c === T.all ? rows.length : rows.filter(r => r.dataset.cat === c).length;
      filters.innerHTML = cats.map(c =>
        `<button type="button" class="filter" data-cat="${esc(c)}" aria-pressed="${c === T.all}">${esc(c.toLowerCase())}<span class="count">${count(c)}</span></button>`).join('');
      filters.addEventListener('click', e => {
        const b = e.target.closest('.filter');
        if (!b) return;
        filters.querySelectorAll('.filter').forEach(x => x.setAttribute('aria-pressed', x === b));
        let first = null, n = 0;
        rows.forEach(r => {
          const on = b.dataset.cat === T.all || r.dataset.cat === b.dataset.cat;
          r.hidden = !on;
          if (on) { n++; first = first || r; }
        });
        document.getElementById('empty').classList.toggle('hidden', n > 0);
        show(first);
      });
    }
  }

  // ---------- Formulario ----------
  const form = document.getElementById('contact-form');
  if (form) {
    const status = form.querySelector('.form__status');
    const say = (type, msg) => { status.className = 'form__status is-' + type; status.innerHTML = msg; };
    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      const fd = new FormData(form);
      if (fd.get('_honey')) return;
      const payload = Object.fromEntries(fd.entries());
      delete payload._honey;
      Object.assign(payload, {
        _subject: `${T.subject}${payload.nombre} — ${payload.servicio}`,
        _replyto: payload.email, _template: 'table', _captcha: 'false'
      });
      const btn = form.querySelector('button[type="submit"]');
      const label = btn.innerHTML;
      form.classList.add('is-sending');
      btn.textContent = T.sending;
      try {
        const res = await fetch(`https://formsubmit.co/ajax/${CORREO_DESTINO}`, {
          method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(payload)
        });
        const json = await res.json().catch(() => ({}));
        if (!res.ok || json.success === 'false' || json.success === false) throw new Error('fail');
        form.reset();
        say('ok', '✓ ' + T.ok);
        document.dispatchEvent(new CustomEvent('dts:lead'));
      } catch (err) {
        say('error', '✗ ' + T.err + `<a href="mailto:${CORREO_DESTINO}">${CORREO_DESTINO}</a>.`);
      } finally {
        form.classList.remove('is-sending');
        btn.innerHTML = label;
      }
    });
  }

  const y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
