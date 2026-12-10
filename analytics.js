// Carga Google Analytics 4 solo si hay un ID configurado en analytics-config.js
(function () {
  var id = (window.DTS_ANALYTICS || {}).ga4;
  if (!id) return;
  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(id);
  document.head.appendChild(s);
  window.dataLayer = window.dataLayer || [];
  window.gtag = function () { dataLayer.push(arguments); };
  gtag('js', new Date());
  gtag('config', id, { anonymize_ip: true });

  // Eventos de conversión: clics a WhatsApp, correo y envío del formulario
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var h = a.getAttribute('href');
    if (h.indexOf('wa.me') > -1) gtag('event', 'contact_whatsapp', { link_url: h, page_path: location.pathname });
    else if (h.indexOf('mailto:') === 0) gtag('event', 'contact_email', { page_path: location.pathname });
    else if (/\.pdf$/.test(h)) gtag('event', 'file_download', { file_name: h });
  });
  document.addEventListener('dts:lead', function () { gtag('event', 'generate_lead', { form: 'contacto', page_path: location.pathname }); });
})();
