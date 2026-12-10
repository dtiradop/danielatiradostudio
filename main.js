// Daniela Tirado Studio — interacciones
(function () {
  /* ============================================================
     CONFIGURACIÓN DEL FORMULARIO
     Los mensajes se envían con FormSubmit (formsubmit.co), gratis
     y sin servidor. El primer envío manda un correo de activación
     a este correo: ábrelo y haz clic en "Activate Form" una vez.
     ============================================================ */
  const CORREO_DESTINO = 'hola@danielatiradostudio.com';

  const EN = document.documentElement.lang === 'en';
  const T = EN ? {
    all: 'All', close: 'Close menu', open: 'Open menu', site: 'Website of ', sending: 'Sending…',
    ok: 'Thank you! We got your message and will reply within 24 business hours.',
    err: 'We couldn’t send your message. Reach us on <a href="https://wa.me/573226258475" target="_blank" rel="noopener">WhatsApp</a> or at ',
    subject: 'New website inquiry (EN): '
  } : {
    all: 'Todos', close: 'Cerrar menú', open: 'Abrir menú', site: 'Sitio web de ', sending: 'Enviando…',
    ok: '¡Gracias! Recibimos tu mensaje y te escribimos en menos de 24 horas hábiles.',
    err: 'No pudimos enviar el mensaje. Escríbenos por <a href="https://wa.me/573226258475" target="_blank" rel="noopener">WhatsApp</a> o a ',
    subject: 'Nuevo contacto web: '
  };

  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const nav = document.querySelector('.nav');
  const toggle = document.querySelector('.nav__toggle');

  // ---------- Menú móvil ----------
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', open);
    toggle.setAttribute('aria-label', open ? T.close : T.open);
  });
  document.querySelectorAll('.nav__menu a').forEach(a =>
    a.addEventListener('click', () => { nav.classList.remove('open'); toggle.setAttribute('aria-expanded', false); })
  );
  const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 10);
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  // ---------- Animación al hacer scroll ----------
  const io = 'IntersectionObserver' in window
    ? new IntersectionObserver(entries => {
        entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
      }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' })
    : null;
  const observe = root => root.querySelectorAll('.reveal:not(.in)').forEach(el => io ? io.observe(el) : el.classList.add('in'));

  // ---------- Portafolio ----------
  // Las tarjetas vienen en el HTML (las genera tools/build.py desde portfolio-data.js),
  // así Google las lee. Aquí solo se arman los filtros.
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const grid = document.querySelector('[data-portfolio="all"]');
  const filters = document.getElementById('filters');
  if (grid && filters) {
    const cards = [...grid.querySelectorAll('.project')];
    const cats = [T.all, ...new Set(cards.map(c => c.dataset.cat))];
    const count = c => c === T.all ? cards.length : cards.filter(x => x.dataset.cat === c).length;
    filters.innerHTML = cats.map(c =>
      `<button type="button" class="filter" data-cat="${esc(c)}" aria-pressed="${c === T.all}">${esc(c)}<span class="count">${count(c)}</span></button>`
    ).join('');
    filters.addEventListener('click', e => {
      const b = e.target.closest('.filter');
      if (!b) return;
      filters.querySelectorAll('.filter').forEach(x => x.setAttribute('aria-pressed', x === b));
      let shown = 0;
      cards.forEach(c => {
        const on = b.dataset.cat === T.all || c.dataset.cat === b.dataset.cat;
        c.hidden = !on;
        if (on) { shown++; c.classList.add('in'); }
      });
      document.getElementById('empty').classList.toggle('hidden', shown > 0);
    });
  }

  observe(document);

  // ---------- Contadores ----------
  document.querySelectorAll('[data-count]').forEach(el => {
    if (reduce || !io) return;
    const target = +el.dataset.count, prefix = el.dataset.prefix || '';
    const obs = new IntersectionObserver(([e]) => {
      if (!e.isIntersecting) return;
      obs.disconnect();
      const t0 = performance.now(), dur = 1200;
      const tick = now => {
        const p = Math.min((now - t0) / dur, 1);
        el.textContent = prefix + Math.round(target * (1 - Math.pow(1 - p, 3)));
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    });
    obs.observe(el);
  });

  // ---------- Parallax suave del hero ----------
  const art = document.querySelector('.hero__art');
  if (art && !reduce && window.matchMedia('(pointer:fine)').matches) {
    art.style.transition = 'transform .6s cubic-bezier(.22,1,.36,1)';
    window.addEventListener('mousemove', e => {
      const x = (e.clientX / window.innerWidth - 0.5) * 14;
      const y = (e.clientY / window.innerHeight - 0.5) * 14;
      art.style.transform = `translate(${x}px, ${y}px)`;
    }, { passive: true });
  }

  // ---------- Formulario de contacto ----------
  const form = document.getElementById('contact-form');
  if (form) {
    const status = form.querySelector('.form__status');
    const show = (type, msg) => {
      status.className = 'form__status is-' + type;
      status.innerHTML = `<svg class="icon"><use href="#i-${type === 'ok' ? 'check' : 'alert'}"/></svg><span>${msg}</span>`;
    };
    form.addEventListener('submit', async e => {
      e.preventDefault();
      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }
      const fd = new FormData(form);
      if (fd.get('_honey')) return; // bot
      const payload = Object.fromEntries(fd.entries());
      delete payload._honey;
      Object.assign(payload, {
        _subject: `${T.subject}${payload.nombre} — ${payload.servicio}`,
        _replyto: payload.email,
        _template: 'table',
        _captcha: 'false'
      });

      form.classList.add('is-sending');
      const btn = form.querySelector('button[type="submit"]');
      const label = btn.innerHTML;
      btn.textContent = T.sending;
      try {
        const res = await fetch(`https://formsubmit.co/ajax/${CORREO_DESTINO}`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify(payload)
        });
        const json = await res.json().catch(() => ({}));
        if (!res.ok || json.success === 'false' || json.success === false) throw new Error(json.message || 'Error');
        form.reset();
        show('ok', T.ok);
        document.dispatchEvent(new CustomEvent('dts:lead'));
      } catch (err) {
        show('error', T.err + '<a href="mailto:' + CORREO_DESTINO + '">' + CORREO_DESTINO + '</a>.');
      } finally {
        form.classList.remove('is-sending');
        btn.innerHTML = label;
      }
    });
  }

  const y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
