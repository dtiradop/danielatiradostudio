#!/usr/bin/env python3
"""
Daniela Tirado Studio — generador del sitio (sin dependencias, Python 3).

Arma TODAS las páginas (ES y EN) desde este archivo y la carpeta content/:
  - home, portafolio (+ casos de éxito), sobre mí, blog, artículos y 404
  - bloque SEO del <head>: title, description, canonical, hreflang, Open Graph y schema.org
  - sitemap.xml

Para cambiar textos de las páginas: edita los diccionarios de este archivo.
Para agregar proyectos: portfolio-data.js · casos: content/cases.json · artículos: content/blog/{es,en}/
Uso:  python3 tools/build.py      (Netlify lo corre solo en cada deploy)
"""
import json, os, re, html, datetime, urllib.parse, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://danielatiradostudio.com'
BRAND = 'Daniela Tirado Studio'
WA = 'https://wa.me/573226258475'
MAIL = 'hola@danielatiradostudio.com'
LINKEDIN = 'https://www.linkedin.com/in/dtiradop'
BEHANCE = 'https://www.behance.net/danielatirado'

def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, s):
    full = os.path.join(ROOT, p); os.makedirs(os.path.dirname(full) or '.', exist_ok=True)
    open(full, 'w', encoding='utf-8').write(s)
def esc(s): return html.escape(str(s), quote=True)
def short(url): return re.sub(r'^https?://(www\.)?', '', url).rstrip('/')
def shot(p): return p.get('imagen') or 'https://s0.wp.com/mshots/v1/' + urllib.parse.quote(p['url'], safe='') + '?w=1200&h=750'

def load_portfolio():
    src = rd('portfolio-data.js')
    arr = src[src.index('['):src.rindex(']') + 1]
    return json.loads(re.sub(r'(\n\s*)(\w+):', r'\1"\2":', arr))
DATA = load_portfolio()
CASES = json.loads(rd('content/cases.json'))['casos']
FAQ = {l: json.loads(rd(f'content/faq_{l}.json')) for l in ('es', 'en')}

# ============================================================ textos
TXT = {
'es': dict(
  home='/', port='/portafolio', about='/daniela', blog='/blog/',
  tabs=[('index.html', '/', 'home'), ('portafolio/', '/portafolio', 'portfolio'), ('casos.log', '/portafolio#casos', None),
        ('sobre-mi.md', '/daniela', 'about'), ('blog/', '/blog/', 'blog')],
  cta='Cotizar', menu='menú', open_menu='Abrir menú',
  hero_h1='Webs que se ven bien y venden mejor.',
  hero_lead='Estudio de diseño web y marketing digital en Cali, Colombia. Tiendas Shopify, sitios WordPress, SEO y pauta para marcas que quieren vender en internet.',
  hero_cta1='Cotiza tu proyecto', hero_cta2='Ver portafolio',
  hero_meta=[('+5', 'años en Shopify y WordPress'), ('4', 'países'), ('Shopify', 'Partner oficial')],
  term_title='~/estudio — zsh',
  term=[('<span class="pr">$</span> npm run lanzar --marca', None), ('<span class="dim">› compilando tu tienda…</span>', None),
        ('<span class="ok">✓</span> diseño a medida, nada de plantillas', None), ('<span class="ok">✓</span> shopify · wordpress · woocommerce', None),
        ('<span class="ok">✓</span> seo técnico + velocidad', None), ('<span class="ok">✓</span> pauta en meta ads y google ads', None),
        ('<span class="hl">→ ventas: subiendo ▂▃▅▇</span>', None)],
  avatar='<strong>Daniela Tirado</strong><br>Ingeniera Multimedia · estratega digital',
  svc_file='servicios.json', svc_h='Lo que hacemos para que vendas en internet.',
  svc=[('tiendas_shopify', 'Tiendas a medida con secciones propias, listas para vender y escalar.'),
       ('webs_wordpress', 'Sitios corporativos y WooCommerce rápidos y fáciles de editar.'),
       ('landing_pages', 'Páginas de campaña que convierten la pauta en clientes.'),
       ('pauta_digital', 'Meta Ads y Google Ads con estrategia, creativos y medición.'),
       ('seo', 'SEO técnico y de contenido para aparecer en Google sin pagar cada clic.'),
       ('automatizaciones', 'Shopify Flow, Klaviyo e integraciones que ahorran horas.')],
  cases_file='casos.log', cases_h='Casos de éxito en pauta digital.', cases_lead='Estrategias de Meta Ads y Google Ads para marcas que ya venden con nosotras.',
  c_reto='# el reto', c_hicimos='# lo que hicimos', c_ver='ver marca',
  port_file='portafolio/', port_h='Marcas con las que hemos trabajado.', port_all='Ver todo el portafolio',
  pipe_file='proceso.sh', pipe_h='Así trabajamos contigo.',
  pipe=[('Diagnóstico', 'Entendemos tu negocio, tu cliente y tus metas.'), ('Estrategia y diseño', 'Arquitectura y diseño pensados para convertir.'),
        ('Desarrollo', 'Código limpio, rápido y fácil de administrar.'), ('Lanzamiento', 'Publicamos, medimos y optimizamos.')],
  courses_file='cursos/', courses_h='Aprende a vender en línea.', course_btn='Inscribirme',
  course_msg='Hola Daniela, quiero información del curso "{}"',
  courses=[('tuPrimeraTiendaShopify', 'Tu primera tienda en Shopify', 'De cero a tu primera venta: productos, pagos, envíos y diseño.'),
           ('shopifyConIA', 'Shopify con IA', 'Descripciones, imágenes y automatizaciones con inteligencia artificial.'),
           ('dropshippingConIA', 'Dropshipping con IA', 'Productos ganadores, tienda y anuncios con apoyo de IA.')],
  blog_file='blog/', blog_h='Ideas para vender mejor.', blog_all='Ver todos los artículos',
  faq_file='man preguntas', faq_h='Preguntas frecuentes.',
  contact_file='contacto.sh', contact_h='¿Lista tu marca para su próximo click?',
  contact_lead='Cuéntanos qué necesitas y te respondemos con una propuesta clara, sin tecnicismos.',
  f_name='nombre', f_mail='correo', f_wa='whatsapp', f_svc='servicio', f_msg='mensaje', f_send='Enviar mensaje',
  f_ph=('Tu nombre', 'tu@marca.com', '+57 300 000 0000', 'Cuéntanos de tu marca y lo que necesitas'),
  f_opts=['Tienda Shopify', 'Sitio WordPress', 'Landing page', 'Pauta Meta / Google Ads', 'SEO', 'Automatizaciones', 'Curso', 'Otro'],
  f_note='Respondemos en menos de 24 horas hábiles.',
  foot_blurb='Diseño web, tiendas Shopify y marketing digital desde Cali para Colombia, México, España y EE. UU.',
  foot_site='sitio', foot_talk='hablemos',
  foot_links=[('Servicios', '/#servicios'), ('Portafolio', '/portafolio'), ('Casos de éxito', '/portafolio#casos'), ('Cursos', '/#cursos'), ('Blog', '/blog/'), ('Sobre Daniela', '/daniela'), ('Preguntas frecuentes', '/#faq')],
  status=['● main', '✓ 0 errores', 'UTF-8', 'Cali, CO'],
  wa_label='Escríbenos por WhatsApp',
),
'en': dict(
  home='/en/', port='/en/portfolio', about='/en/about', blog='/en/blog/',
  tabs=[('index.html', '/en/', 'home'), ('portfolio/', '/en/portfolio', 'portfolio'), ('cases.log', '/en/portfolio#casos', None),
        ('about-me.md', '/en/about', 'about'), ('blog/', '/en/blog/', 'blog')],
  cta='Get a quote', menu='menu', open_menu='Open menu',
  hero_h1='Websites that look good and sell better.',
  hero_lead='Web design and digital marketing studio in Cali, Colombia. Shopify stores, WordPress sites, SEO and paid ads for brands that want to sell online.',
  hero_cta1='Get a quote', hero_cta2='See portfolio',
  hero_meta=[('5+', 'years in Shopify & WordPress'), ('4', 'countries'), ('Shopify', 'Official Partner')],
  term_title='~/studio — zsh',
  term=[('<span class="pr">$</span> npm run launch --brand', None), ('<span class="dim">› building your store…</span>', None),
        ('<span class="ok">✓</span> custom design, no templates', None), ('<span class="ok">✓</span> shopify · wordpress · woocommerce', None),
        ('<span class="ok">✓</span> technical seo + speed', None), ('<span class="ok">✓</span> meta ads & google ads', None),
        ('<span class="hl">→ sales: going up ▂▃▅▇</span>', None)],
  avatar='<strong>Daniela Tirado</strong><br>Multimedia Engineer · digital strategist',
  svc_file='services.json', svc_h='What we do so you sell online.',
  svc=[('shopify_stores', 'Custom stores with bespoke sections, ready to sell and scale.'),
       ('wordpress_sites', 'Fast corporate and WooCommerce sites that are easy to edit.'),
       ('landing_pages', 'Campaign pages that turn ad clicks into customers.'),
       ('paid_ads', 'Meta Ads and Google Ads with strategy, creatives and tracking.'),
       ('seo', 'Technical and content SEO to show up on Google without paying per click.'),
       ('automations', 'Shopify Flow, Klaviyo and integrations that save hours.')],
  cases_file='cases.log', cases_h='Paid media success stories.', cases_lead='Meta Ads and Google Ads strategies for brands already selling with us.',
  c_reto='# the challenge', c_hicimos='# what we did', c_ver='visit brand',
  port_file='portfolio/', port_h='Brands we’ve worked with.', port_all='See the full portfolio',
  pipe_file='process.sh', pipe_h='How we work with you.',
  pipe=[('Discovery', 'We learn your business, your customer and your goals.'), ('Strategy & design', 'Architecture and design built to convert.'),
        ('Development', 'Clean, fast code that’s easy to manage.'), ('Launch', 'We publish, measure and optimize.')],
  courses_file='courses/', courses_h='Learn to sell online.', course_btn='Sign me up',
  course_msg='Hi Daniela, I’d like information about the course "{}"',
  courses=[('yourFirstShopifyStore', 'Your first Shopify store', 'From zero to your first sale: products, payments, shipping and design.'),
           ('shopifyWithAI', 'Shopify with AI', 'Descriptions, images and automations with artificial intelligence.'),
           ('dropshippingWithAI', 'Dropshipping with AI', 'Winning products, store and ads with the help of AI.')],
  blog_file='blog/', blog_h='Ideas to sell better.', blog_all='See all articles',
  faq_file='man faq', faq_h='Frequently asked questions.',
  contact_file='contact.sh', contact_h='Is your brand ready for its next click?',
  contact_lead='Tell us what you need and we’ll reply with a clear proposal, no jargon.',
  f_name='name', f_mail='email', f_wa='whatsapp', f_svc='service', f_msg='message', f_send='Send message',
  f_ph=('Your name', 'you@brand.com', '+1 555 000 0000', 'Tell us about your brand and what you need'),
  f_opts=['Shopify store', 'WordPress site', 'Landing page', 'Meta / Google Ads', 'SEO', 'Automations', 'Course', 'Other'],
  f_note='We reply within 24 business hours.',
  foot_blurb='Web design, Shopify stores and digital marketing from Cali, Colombia, for brands in Colombia, Mexico, Spain and the US.',
  foot_site='site', foot_talk='let’s talk',
  foot_links=[('Services', '/en/#servicios'), ('Portfolio', '/en/portfolio'), ('Success stories', '/en/portfolio#casos'), ('Courses', '/en/#cursos'), ('Blog', '/en/blog/'), ('About Daniela', '/en/about'), ('FAQ', '/en/#faq')],
  status=['● main', '✓ 0 errors', 'UTF-8', 'Cali, CO'],
  wa_label='Message us on WhatsApp',
)}

# ============================================================ schema.org
ORG_ID, PERSON_ID, WEBSITE_ID = SITE + '/#org', SITE + '/#daniela', SITE + '/#website'
def org(lang):
    t = TXT[lang]
    return {'@type': ['ProfessionalService', 'Organization'], '@id': ORG_ID, 'name': BRAND, 'url': SITE + '/',
            'logo': SITE + '/assets/logo.png', 'image': SITE + f'/assets/og/default-{lang}.png', 'description': t['hero_lead'],
            'email': MAIL, 'telephone': '+57 322 625 8475',
            'address': {'@type': 'PostalAddress', 'addressLocality': 'Cali', 'addressRegion': 'Valle del Cauca', 'addressCountry': 'CO'},
            'areaServed': ['CO', 'MX', 'ES', 'US'], 'founder': {'@id': PERSON_ID}, 'sameAs': [LINKEDIN, BEHANCE],
            'knowsAbout': ['Shopify', 'WordPress', 'WooCommerce', 'SEO', 'Meta Ads', 'Google Ads', 'Ecommerce', 'UX/UI'],
            'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Servicios' if lang == 'es' else 'Services',
                                'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': k.replace('_', ' '), 'description': d}} for k, d in t['svc']]}}
def person(desc=None):
    p = {'@type': 'Person', '@id': PERSON_ID, 'name': 'Daniela Tirado', 'url': SITE + '/daniela', 'image': SITE + '/assets/retrato.webp',
         'jobTitle': 'Ecommerce & Digital Marketing Strategist', 'worksFor': {'@id': ORG_ID},
         'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Universidad Autónoma de Occidente'},
         'address': {'@type': 'PostalAddress', 'addressLocality': 'Cali', 'addressCountry': 'CO'},
         'knowsAbout': ['Shopify', 'WordPress', 'SEO', 'Google Ads', 'Meta Ads', 'HubSpot', 'Klaviyo', 'UX/UI'], 'sameAs': [LINKEDIN, BEHANCE]}
    if desc: p['description'] = desc
    return p
def website(): return {'@type': 'WebSite', '@id': WEBSITE_ID, 'url': SITE + '/', 'name': BRAND, 'inLanguage': ['es', 'en'], 'publisher': {'@id': ORG_ID}}
def crumbs(items): return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(items)]}
def faq_schema(lang): return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ[lang]]}
def courses_schema(lang): return [{'@type': 'Course', 'name': n, 'description': d, 'inLanguage': 'es', 'provider': {'@id': ORG_ID}, 'instructor': {'@id': PERSON_ID}} for _, n, d in TXT[lang]['courses']]

# ============================================================ piezas comunes
SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <symbol id="i-whatsapp" viewBox="0 0 24 24"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.07-.3-.15-1.26-.46-2.39-1.47-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.03-.52-.07-.15-.67-1.61-.92-2.2-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.07c.15.2 2.1 3.2 5.08 4.49.71.31 1.26.49 1.7.63.71.22 1.36.19 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.17-1.41-.07-.13-.27-.2-.57-.35m-5.42 7.4h-.01a9.87 9.87 0 0 1-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 0 1-1.51-5.26c0-5.45 4.44-9.88 9.89-9.88 2.64 0 5.12 1.03 6.99 2.9a9.83 9.83 0 0 1 2.89 6.99c0 5.45-4.44 9.88-9.88 9.88m8.41-18.3A11.82 11.82 0 0 0 12.05 0C5.5 0 .16 5.34.16 11.89c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 0 0 5.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89a11.82 11.82 0 0 0-3.48-8.41Z"/></symbol>
</svg>'''

def header(lang, section, es_url, en_url):
    t = TXT[lang]
    tabs = '\n'.join(f'      <a class="tab" href="{u}"{" aria-current=\"page\"" if k and k == section else ""}>{n}</a>' for n, u, k in t['tabs'])
    if lang == 'es':
        sw = f'<div class="lang" aria-label="Idioma"><span aria-current="true">ES</span><a href="{en_url}" hreflang="en" lang="en">EN</a></div>' if en_url else ''
    else:
        sw = f'<div class="lang" aria-label="Language"><a href="{es_url}" hreflang="es" lang="es">ES</a><span aria-current="true">EN</span></div>' if es_url else ''
    return f'''<header class="bar" id="top">
  <div class="wrap bar__inner">
    <a class="bar__logo" href="{t["home"]}" aria-label="{BRAND}"><img src="/assets/logo.svg" alt="{BRAND}" width="100" height="40"></a>
    <nav class="tabs" id="menu" aria-label="{'Principal' if lang == 'es' else 'Main'}">
{tabs}
    </nav>
    <div class="bar__end">
      {sw}
      <a class="btn btn--run" href="{t["home"]}#contacto">{t["cta"]}</a>
      <button class="bar__menu" type="button" aria-label="{t["open_menu"]}" aria-expanded="false" aria-controls="menu">{t["menu"]}</button>
    </div>
  </div>
</header>'''

def footer(lang):
    t = TXT[lang]
    links = ''.join(f'<a href="{u}">{n}</a>' for n, u in t['foot_links'])
    status = ''.join(f'<span>{s}</span>' for s in t['status']) + f'<span>© {datetime.date.today().year} {BRAND}</span>'
    return f'''<footer class="foot">
  <div class="wrap foot__grid">
    <div class="foot__brand"><img src="/assets/logo.svg" alt="{BRAND}" width="100" height="40" loading="lazy"><p>{t["foot_blurb"]}</p></div>
    <div class="foot__col"><h4>// {t["foot_site"]}</h4>{links}</div>
    <div class="foot__col"><h4>// {t["foot_talk"]}</h4><a href="mailto:{MAIL}">{MAIL}</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp +57 322 625 8475</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a href="{BEHANCE}" target="_blank" rel="noopener">Behance</a></div>
  </div>
  <div class="status">{status}</div>
</footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="{t["wa_label"]}"><svg class="icon icon--fill"><use href="#i-whatsapp"/></svg></a>'''

def head(p):
    lang = p['lang']; url = SITE + p['url']; og = SITE + p.get('og', f'/assets/og/default-{lang}.png')
    alts = ''
    if p.get('es') and p.get('en'):
        alts = (f'<link rel="alternate" hreflang="es" href="{SITE}{p["es"]}">\n<link rel="alternate" hreflang="en" href="{SITE}{p["en"]}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{SITE}{p["es"]}">\n')
    art = ''
    if p.get('ogtype') == 'article':
        art = f'<meta property="article:published_time" content="{p["date"]}">\n<meta property="article:author" content="Daniela Tirado">\n'
    ogt = p.get('ogtitle', p['title'])
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["desc"])}">
<meta name="robots" content="{p.get('robots', 'index, follow, max-image-preview:large')}">
<link rel="canonical" href="{url}">
{alts}<meta property="og:type" content="{p.get('ogtype', 'website')}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:locale" content="{'es_CO' if lang == 'es' else 'en_US'}">
<meta property="og:title" content="{esc(ogt)}">
<meta property="og:description" content="{esc(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
{art}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(ogt)}">
<meta name="twitter:description" content="{esc(p["desc"])}">
<meta name="twitter:image" content="{og}">
<meta name="author" content="Daniela Tirado">
<meta name="theme-color" content="#422C59">
<link rel="icon" href="/assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@500;700&family=Source+Code+Pro:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": p["schema"]}, ensure_ascii=False, separators=(",", ":"))}</script>
</head>
<body>
'''

def page(p, section, main):
    return (head(p) + SPRITE + '\n' + header(p['lang'], section, p.get('es'), p.get('en')) + '\n' + main + '\n' + footer(p['lang']) +
            '\n<script src="/analytics-config.js"></script>\n<script src="/analytics.js" defer></script>\n<script src="/main.js" defer></script>\n</body>\n</html>\n')

def L(p, k, lang): return (lang == 'en' and p.get(k + '_en')) or p[k]
def ln(n, inner, cls=''): return f'<div class="ln {cls}"><span class="ln__n">{n:02d}</span><div>{inner}</div></div>'
def sec_head(n, file, h2, lead=None, tag='h2'):
    out = ln(n, f'<p class="file">// {file}</p>') + ln(n + 1, f'<{tag}>{h2}</{tag}>')
    if lead: out += ln(n + 2, f'<p class="head__lead">{lead}</p>')
    return f'<div class="head">{out}</div>'

# ============================================================ bloques
def b_cases(lang, n):
    t = TXT[lang]; out = []
    for i, c in enumerate(CASES):
        d = c[lang]
        mets = [m for m in d['metricas'] if m.get('valor')]
        mhtml = ('<div class="metrics">' + ''.join(f'<div><b>{esc(m["valor"])}</b><span>{esc(m["etiqueta"])}</span></div>' for m in mets) + '</div>') if mets else ''
        out.append(f'''
    <article class="case">
      <div class="case__side">
        <span class="case__hash">commit {hashlib.md5(c["id"].encode()).hexdigest()[:7]}</span>
        <span class="case__chan">{esc(d["canal"])}</span>
        <h3>{esc(c["marca"])}</h3>
        <p>{esc(d["resumen"])}</p>
        <a class="case__link" href="{esc(c["url"])}" target="_blank" rel="noopener">{t["c_ver"]}: {esc(short(c["url"]))} ↗</a>
      </div>
      <dl class="case__body">
        <dt>{t["c_reto"]}</dt><dd>{esc(d["reto"])}</dd>
        <dt>{t["c_hicimos"]}</dt><dd><ul>{"".join(f"<li>{esc(x)}</li>" for x in d["hicimos"])}</ul>{mhtml}</dd>
      </dl>
    </article>''')
    return f'''<section class="block block--dark" id="casos" aria-labelledby="casos-h">
  <div class="wrap">
    {sec_head(n, t["cases_file"], t["cases_h"], t["cases_lead"]).replace("<h2>", '<h2 id="casos-h">', 1)}
    <div class="cases">{"".join(out)}
    </div>
  </div>
</section>'''

def file_row(p, lang):
    cat = L(p, 'categoria', lang)
    return f'''
      <li><a class="file-row" href="{esc(p["url"])}" target="_blank" rel="noopener" data-cat="{esc(cat)}" data-name="{esc(p["nombre"])}" data-short="{esc(short(p["url"]))}" data-desc="{esc(L(p, "descripcion", lang))}" data-shot="{esc(shot(p))}">
        <span class="file-row__ico" aria-hidden="true">{'{}' if p["plataforma"] == 'WordPress' else '&lt;/&gt;'}</span>
        <span><h3>{esc(p["nombre"])}</h3><small>{esc(L(p, "pais", lang))} · {esc(cat)}</small></span>
        <span class="file-row__tag">{esc(p["plataforma"].lower())}</span>
      </a></li>'''

def b_explorer(lang, items, with_filters):
    top = (f'<span>~/{TXT[lang]["port_file"]} — {len(items)} {"proyectos" if lang == "es" else "projects"}</span>' +
           ('<div class="filters" id="filters" role="group" aria-label="' + ('Filtrar' if lang == 'es' else 'Filter') + '"></div>' if with_filters else ''))
    return f'''<div class="explorer">
      <div class="explorer__top">{top}</div>
      <div class="explorer__body">
        <ul class="files" data-portfolio="all">{"".join(file_row(p, lang) for p in items)}
        </ul>
        <aside class="preview" aria-live="polite"></aside>
      </div>
      <p class="empty hidden" id="empty">{"No hay proyectos en esta categoría." if lang == "es" else "No projects in this category."}</p>
    </div>'''

def ls_row(m, lang):
    return f'''
      <a class="ls__row" href="{m["url"]}"><span class="ls__date">{m["date"]}</span><span><h3>{esc(m["title"])}</h3><p>{esc(m["excerpt"])}</p></span><span class="ls__tag">{esc(m["category"].lower())}</span></a>'''

def b_form(lang):
    t = TXT[lang]
    opts = ''.join(f'<option>{o}</option>' for o in t['f_opts'])
    ph = t['f_ph']
    return f'''<form class="form" id="contact-form" novalidate>
      <div class="term__top"><i></i><i></i><i></i><span>{t["contact_file"]}</span></div>
      <div class="form__body">
        <div class="field"><label for="f-n">{t["f_name"]}</label><input class="input" id="f-n" name="nombre" required placeholder="{ph[0]}" autocomplete="name"></div>
        <div class="field"><label for="f-e">{t["f_mail"]}</label><input class="input" id="f-e" name="email" type="email" required placeholder="{ph[1]}" autocomplete="email"></div>
        <div class="field"><label for="f-w">{t["f_wa"]}</label><input class="input" id="f-w" name="whatsapp" type="tel" placeholder="{ph[2]}" autocomplete="tel"></div>
        <div class="field"><label for="f-s">{t["f_svc"]}</label><select class="input" id="f-s" name="servicio">{opts}</select></div>
        <div class="field field--area"><label for="f-m">{t["f_msg"]}</label><textarea class="input" id="f-m" name="mensaje" rows="4" required placeholder="{ph[3]}"></textarea></div>
        <input type="text" name="_honey" class="hidden" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn btn--run" type="submit">{t["f_send"]}</button>
        <div class="form__status" role="status" aria-live="polite"></div>
        <p class="form__note">// {t["f_note"]}</p>
      </div>
    </form>'''

# ============================================================ páginas
def home(lang, posts):
    t = TXT[lang]
    term = ''.join(f'<div class="term__line">{l}</div>' for l, _ in t['term'])
    meta = ''.join(f'<span><b>{a}</b> {b}</span>' for a, b in t['hero_meta'])
    brands = ''.join(f'<span>{esc(p["nombre"])}</span>' for p in DATA) * 2
    svc = ''.join(f'''
      <div class="svc__item"><span class="svc__n">{i+1:02d}</span><div><h3><span class="s">"{k}"</span><span class="p">:</span></h3><p>{d}</p></div></div>''' for i, (k, d) in enumerate(t['svc']))
    featured = [p for p in DATA if p.get('destacado')] + [p for p in DATA if not p.get('destacado')]
    pipe = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in t['pipe'])
    courses = ''.join(f'''
      <div class="course"><span class="course__n">{i+1:02d}</span><div><h3><span class="k">fn</span> {fn}<span class="p">()</span></h3><p><strong>{n}.</strong> {d}</p></div><a class="btn btn--ghost btn--sm" href="{WA}?text={urllib.parse.quote(t["course_msg"].format(n))}" target="_blank" rel="noopener">{t["course_btn"]}</a></div>''' for i, (fn, n, d) in enumerate(t['courses']))
    faq = ''.join(f'''
      <details><summary><span>{i+1:02d}</span><h3>{esc(q)}</h3></summary><p>{esc(a)}</p></details>''' for i, (q, a) in enumerate(FAQ[lang]))
    blog = ''.join(ls_row(m, lang) for m in posts[:3])
    return f'''<main>
<section class="block hero">
  <div class="wrap hero__grid">
    <div>
      {ln(1, f'<p class="file">// {"diseño web, tiendas shopify y marketing digital en cali" if lang == "es" else "web design, shopify stores & digital marketing in cali"}</p>')}
      <div class="indent" style="margin-top:20px">
        <h1>{t["hero_h1"]}<span class="cursor" aria-hidden="true"></span></h1>
        <p class="hero__lead">{t["hero_lead"]}</p>
        <div class="hero__ctas"><a class="btn btn--run" href="#contacto">{t["hero_cta1"]}</a><a class="btn btn--ghost" href="{t["port"]}">{t["hero_cta2"]}</a></div>
        <div class="hero__meta">{meta}</div>
      </div>
    </div>
    <div class="term" role="img" aria-label="{"Terminal: lanzamiento de una tienda" if lang == "es" else "Terminal: launching a store"}">
      <div class="term__top"><i></i><i></i><i></i><span>{t["term_title"]}</span></div>
      <div class="term__body">{term}
        <div class="term__avatar"><img src="/assets/retrato.webp" alt="" width="56" height="56"><p>{t["avatar"]}</p></div>
      </div>
    </div>
  </div>
</section>
<div class="brands" aria-hidden="true"><div class="brands__row">{brands}</div></div>

<section class="block" id="servicios">
  <div class="wrap">
    {sec_head(10, t["svc_file"], t["svc_h"])}
    <div class="svc">{svc}
    </div>
  </div>
</section>

{b_cases(lang, 20)}

<section class="block" id="proyectos">
  <div class="wrap">
    {sec_head(30, t["port_file"], t["port_h"])}
    {b_explorer(lang, featured[:8], False)}
    <p style="margin-top:24px" class="indent"><a class="btn btn--ghost" href="{t["port"]}">{t["port_all"]} ({len(DATA)})</a></p>
  </div>
</section>

<section class="block block--dark" id="proceso">
  <div class="wrap">
    {sec_head(40, t["pipe_file"], t["pipe_h"])}
    <ol class="pipe indent">{pipe}</ol>
  </div>
</section>

<section class="block" id="cursos">
  <div class="wrap">
    {sec_head(50, t["courses_file"], t["courses_h"])}
    <div class="courses">{courses}
    </div>
  </div>
</section>

<section class="block block--tint" id="blog">
  <div class="wrap">
    {sec_head(60, t["blog_file"], t["blog_h"])}
    <div class="ls">{blog}
    </div>
    <p style="margin-top:24px"><a class="btn btn--ghost" href="{t["blog"]}">{t["blog_all"]}</a></p>
  </div>
</section>

<section class="block" id="faq">
  <div class="wrap">
    {sec_head(70, t["faq_file"], t["faq_h"])}
    <div class="faq">{faq}
    </div>
  </div>
</section>

<section class="block block--dark" id="contacto">
  <div class="wrap contact">
    <div>
      {ln(80, f'<p class="file">// {t["contact_file"]}</p>')}
      <div class="indent" style="margin-top:14px"><h2>{t["contact_h"]}</h2>
        <p class="head__lead" style="margin-top:18px">{t["contact_lead"]}</p>
        <div class="contact__lines">
          <a href="{WA}" target="_blank" rel="noopener"><span class="c">whatsapp:</span> +57 322 625 8475</a>
          <a href="mailto:{MAIL}"><span class="c">email:</span> {MAIL}</a>
          <span><span class="c">location:</span> Cali, Colombia</span>
        </div>
      </div>
    </div>
    {b_form(lang)}
  </div>
</section>
</main>'''

def portfolio(lang):
    t = TXT[lang]
    h1 = 'Portafolio de tiendas Shopify y páginas web.' if lang == 'es' else 'Shopify store and website portfolio.'
    lead = (f'{len(DATA)} proyectos para marcas de moda, belleza, joyería, hoteles y más en Colombia, México, España y EE. UU.' if lang == 'es'
            else f'{len(DATA)} projects for fashion, beauty, jewelry, hospitality brands and more in Colombia, Mexico, Spain and the US.')
    return f'''<main>
<section class="page-top">
  <div class="wrap">
    {ln(1, f'<p class="file">// ~/{t["port_file"]}</p>')}
    {ln(2, f'<h1>{h1}</h1>')}
    {ln(3, f'<p class="page-top__lead">{lead}</p>')}
  </div>
</section>
<section class="block" style="padding-top:0;border-top:0">
  <div class="wrap">{b_explorer(lang, DATA, True)}</div>
</section>
{b_cases(lang, 20)}
<section class="block">
  <div class="wrap contact" style="align-items:center">
    <div>{ln(30, f'<p class="file">// {t["contact_file"]}</p>')}<div class="indent" style="margin-top:14px"><h2 style="font-size:clamp(32px,4vw,52px)">{"¿Tu marca es la próxima?" if lang == "es" else "Is your brand next?"}</h2><p class="head__lead" style="margin-top:14px">{t["contact_lead"]}</p></div></div>
    <div class="hero__ctas" style="justify-content:flex-start"><a class="btn btn--run" href="{t["home"]}#contacto">{t["hero_cta1"]}</a><a class="btn btn--ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div>
  </div>
</section>
</main>'''

EXP = {
'es': [('2025 — hoy', 'Fundadora & estratega de ecommerce', 'Daniela Tirado Studio', 'Dirijo proyectos de tiendas Shopify y WordPress, pauta en Meta Ads y Google Ads, embudos, automatizaciones y SEO para marcas de cuatro países.', True),
       ('2025 — hoy', 'Web Master', 'Suncoast Interactive', 'Desarrollo de sitios en WordPress y Shopify para clientes de la agencia.', True),
       ('2025 — hoy', 'Docente', 'Universidad Autónoma de Occidente', 'Enseño herramientas digitales orientadas a negocio, ecommerce y experiencia de usuario.', True),
       ('2024 — 2026', 'Web Designer', 'Dropi', 'SEO técnico, flujos de usuario e interfaces junto al equipo de producto.', False),
       ('2024', 'Web Master', 'Dermaly Laboratorio', 'Ecommerce Shopify de una marca DTC de skincare: experiencia de compra y pruebas de usuario.', False),
       ('2023', 'Web Master', 'WD Estudios · Espacio Digital', 'Ecommerce en Shopify, WooCommerce y VTEX; investigación de usuarios y buyer persona.', False),
       ('2021 — 2022', 'Web Designer', 'Acsendo (luego Crehana)', 'Landing pages de captación, email marketing y automatización en HubSpot, SEO y SEM para B2B y B2C.', False),
       ('2020 — 2021', 'Diseñadora gráfica', 'Corporación Talentum', 'Identidad visual, piezas digitales e investigación de usuarios.', False),
       ('2019 — 2020', 'Web Master', 'Inversiones Orbitapps', 'Sitios web, SEO técnico y email marketing con HubSpot.', False)],
'en': [('2025 — present', 'Founder & Ecommerce Strategist', 'Daniela Tirado Studio', 'I lead Shopify and WordPress builds, Meta Ads and Google Ads, funnels, automations and SEO for brands in four countries.', True),
       ('2025 — present', 'Web Master', 'Suncoast Interactive', 'Building WordPress and Shopify websites for the agency’s clients.', True),
       ('2025 — present', 'Lecturer', 'Universidad Autónoma de Occidente', 'I teach business-oriented digital tools, ecommerce and user experience.', True),
       ('2024 — 2026', 'Web Designer', 'Dropi', 'Technical SEO, user flows and interfaces alongside the product team.', False),
       ('2024', 'Web Master', 'Dermaly Laboratorio', 'Shopify ecommerce for a DTC skincare brand: shopping experience and user testing.', False),
       ('2023', 'Web Master', 'WD Estudios · Espacio Digital', 'Ecommerce on Shopify, WooCommerce and VTEX; user research and buyer personas.', False),
       ('2021 — 2022', 'Web Designer', 'Acsendo (later Crehana)', 'Lead-capture landing pages, HubSpot email marketing and automation, SEO and SEM for B2B and B2C.', False),
       ('2020 — 2021', 'Graphic Designer', 'Corporación Talentum', 'Visual identity, digital assets and user research.', False),
       ('2019 — 2020', 'Web Master', 'Inversiones Orbitapps', 'Websites, technical SEO and email marketing with HubSpot.', False)]}
STACK = {
'es': [('Estrategia y pauta', ['Meta Ads', 'Google Ads', 'Embudos de venta', 'Lanzamientos', 'Buyer persona', 'Investigación de mercado']),
       ('Web y ecommerce', ['Shopify', 'Liquid', 'WordPress', 'WooCommerce', 'Elementor', 'HTML · CSS · JS', 'SEO técnico']),
       ('Automatización y datos', ['HubSpot', 'Klaviyo', 'Shopify Flow', 'Google Analytics', 'Figma', 'UX/UI'])],
'en': [('Strategy & paid media', ['Meta Ads', 'Google Ads', 'Sales funnels', 'Launches', 'Buyer personas', 'Market research']),
       ('Web & ecommerce', ['Shopify', 'Liquid', 'WordPress', 'WooCommerce', 'Elementor', 'HTML · CSS · JS', 'Technical SEO']),
       ('Automation & data', ['HubSpot', 'Klaviyo', 'Shopify Flow', 'Google Analytics', 'Figma', 'UX/UI'])]}
EDU = {
'es': [('Esp. en Gerencia de la Productividad e Innovación', 'Universidad Autónoma de Occidente'), ('Ingeniería Multimedia', 'Universidad Autónoma de Occidente'),
       ('Diplomado en Marketing Digital', 'Universidad Autónoma de Occidente'), ('MicroDegree UX/UI Designer', 'Crehana · UTEC Perú'),
       ('Growth-Driven Design · SEO · CMS for Developers', 'HubSpot Academy'), ('Google Analytics · Big Data', 'Crehana · UAO')],
'en': [('Postgrad in Productivity & Innovation Management', 'Universidad Autónoma de Occidente'), ('B.Eng. in Multimedia Engineering', 'Universidad Autónoma de Occidente'),
       ('Diploma in Digital Marketing', 'Universidad Autónoma de Occidente'), ('MicroDegree UX/UI Designer', 'Crehana · UTEC Peru'),
       ('Growth-Driven Design · SEO · CMS for Developers', 'HubSpot Academy'), ('Google Analytics · Big Data', 'Crehana · UAO')]}

def about(lang):
    t = TXT[lang]; es = lang == 'es'
    commits = ''.join(f'''
      <li class="commit{' now' if now else ''}"><span class="commit__date">{d}</span><div><h3>{r} <span class="p">@</span> {c}</h3><p>{x}</p></div></li>''' for d, r, c, x, now in EXP[lang])
    stack = ''.join(f'<div class="stack__col"><h3>{h}</h3><ul>{"".join(f"<li>{i}</li>" for i in items)}</ul></div>' for h, items in STACK[lang])
    edu = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in EDU[lang])
    h1 = 'Daniela Tirado: marketing digital 360°, de la estrategia a la venta.' if es else 'Daniela Tirado: 360° digital marketing, from strategy to sale.'
    lead = ('Soy Ingeniera Multimedia de Cali. Desde 2019 conecto estrategia, pauta, web, automatización y analítica para que las marcas atraigan, conviertan y vuelvan a vender.'
            if es else 'I’m a Multimedia Engineer from Cali, Colombia. Since 2019 I’ve connected strategy, paid media, web, automation and analytics so brands attract, convert and sell again.')
    card = (f'<dl><dt>{"rol" if es else "role"}</dt><dd>{"Estratega digital" if es else "Digital strategist"}</dd><dt>{"base" if es else "based in"}</dt><dd>Cali, Colombia</dd>'
            f'<dt>{"idiomas" if es else "languages"}</dt><dd>{"Español · Inglés" if es else "Spanish · English"}</dd><dt>{"también" if es else "also"}</dt><dd>{"Docente UAO" if es else "Lecturer at UAO"}</dd></dl>')
    return f'''<main>
<section class="page-top">
  <div class="wrap about-top">
    <div>
      {ln(1, f'<p class="file">// {t["tabs"][3][0]}</p>')}
      {ln(2, f'<h1>{h1}</h1>')}
      {ln(3, f'<p class="page-top__lead">{lead}</p>')}
      {ln(4, f'<div class="hero__ctas"><a class="btn btn--run" href="{t["home"]}#contacto">{"Trabajemos juntas" if es else "Work with me"}</a><a class="btn btn--ghost" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></div>')}
    </div>
    <div class="about-card"><img src="/assets/retrato.webp" alt="{"Ilustración de Daniela Tirado" if es else "Illustration of Daniela Tirado"}" width="480" height="480">{card}</div>
  </div>
</section>
<section class="block block--dark">
  <div class="wrap">
    {sec_head(10, "git log --experiencia" if es else "git log --experience", "Experiencia." if es else "Experience.")}
    <ol class="gitlog">{commits}
    </ol>
  </div>
</section>
<section class="block">
  <div class="wrap">
    {sec_head(20, "stack.json", "Con qué trabajo." if es else "What I work with.")}
    <div class="stack">{stack}</div>
  </div>
</section>
<section class="block block--tint">
  <div class="wrap">
    {sec_head(30, "formacion.md" if es else "education.md", "Formación." if es else "Education.")}
    <ul class="edu">{edu}</ul>
  </div>
</section>
</main>'''

# ============================================================ blog
MONTHS = {'es': ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'],
          'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']}
def fdate(d, lang):
    y, m, dd = map(int, d.split('-'))
    return f'{dd} de {MONTHS["es"][m-1]} de {y}' if lang == 'es' else f'{MONTHS["en"][m-1]} {dd}, {y}'

def load_posts(lang):
    out, folder = [], os.path.join(ROOT, 'content/blog', lang)
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith('.html'): continue
        raw = open(os.path.join(folder, fn), encoding='utf-8').read()
        m = re.match(r'\s*<!--\s*(\{.*?\})\s*-->\s*(.*)', raw, flags=re.S)
        meta = json.loads(m.group(1)); meta['body'] = m.group(2); meta['lang'] = lang
        meta['minutes'] = max(2, round(len(re.sub(r'<[^>]+>', ' ', meta['body']).split()) / 200))
        meta['url'] = ('/blog/' if lang == 'es' else '/en/blog/') + meta['slug']
        out.append(meta)
    return sorted(out, key=lambda x: x['date'], reverse=True)

def blog_index(lang, posts):
    t = TXT[lang]; es = lang == 'es'
    cats = sorted(set(m['category'] for m in posts))
    groups = ''.join(f'''
<section class="block" style="padding:48px 0">
  <div class="wrap">
    {ln(10 + i * 10, f'<p class="file">// blog/{c.lower().replace(" ", "-")}/</p>')}
    {ln(11 + i * 10, f'<h2 style="font-size:clamp(26px,3vw,36px);font-weight:700">{esc(c)}</h2>')}
    <div class="ls" style="margin-top:24px">{"".join(ls_row(m, lang) for m in posts if m["category"] == c)}
    </div>
  </div>
</section>''' for i, c in enumerate(cats))
    h1 = 'Blog de diseño web, Shopify, SEO y marketing digital.' if es else 'Blog on web design, Shopify, SEO and digital marketing.'
    lead = 'Guías prácticas para vender más en internet, escritas desde la experiencia de construir tiendas que venden.' if es else 'Practical guides to sell more online, written from the experience of building stores that sell.'
    return f'''<main>
<section class="page-top">
  <div class="wrap">
    {ln(1, '<p class="file">// ls -la blog/</p>')}
    {ln(2, f'<h1>{h1}</h1>')}
    {ln(3, f'<p class="page-top__lead">{lead}</p>')}
  </div>
</section>{groups}
</main>'''

def post_page(m, lang, posts):
    t = TXT[lang]; es = lang == 'es'
    related = [x for x in posts if x['slug'] != m['slug']][:2]
    cta = m.get('cta', {})
    rel = ('<section class="post__related"><h2>' + ('Sigue leyendo' if es else 'Keep reading') + '</h2><div class="ls">' + ''.join(ls_row(r, lang) for r in related) + '</div></section>') if related else ''
    return f'''<main>
<article class="post__wrap">
  <nav class="crumbs" aria-label="{'Ruta' if es else 'Breadcrumb'}"><a href="{t["home"]}">~</a><span aria-hidden="true">/</span><a href="{t["blog"]}">blog</a><span aria-hidden="true">/</span><span aria-current="page">{esc(m["slug"])}</span></nav>
  <header class="post__head">
    <span class="post__tag">// {esc(m["category"].lower())}</span>
    <h1>{esc(m["title"])}</h1>
    <p class="lead">{esc(m["excerpt"])}</p>
    <div class="post__meta"><img src="/assets/retrato.webp" alt="" width="40" height="40"><span><strong>Daniela Tirado</strong><br><time datetime="{m["date"]}">{fdate(m["date"], lang)}</time> · {m["minutes"]} min</span></div>
  </header>
  <div class="post__body">
{m["body"]}
  </div>
  <aside class="post__cta">
    <p class="file">// {t["contact_file"]}</p>
    <h2>{esc(cta.get("title", t["contact_h"]))}</h2>
    <p>{esc(cta.get("text", t["contact_lead"]))}</p>
    <div class="hero__ctas"><a class="btn btn--light" href="{t["home"]}#contacto">{t["hero_cta1"]}</a><a class="btn btn--ghost" href="{t["home"]}#cursos">{"Ver cursos" if es else "See courses"}</a></div>
  </aside>
  {rel}
</article>
</main>'''

# ============================================================ main
def main():
    pages = []
    posts = {l: load_posts(l) for l in ('es', 'en')}
    def emit(file, p, section, body):
        wr(file, page(p, section, body)); pages.append(p)

    for lang in ('es', 'en'):
        es = lang == 'es'
        H = '/' if es else '/en/'
        # home
        emit('index.html' if es else 'en/index.html',
             dict(lang=lang, url=H, es='/', en='/en/',
                  title='Diseño web y tiendas Shopify en Cali | Daniela Tirado Studio' if es else 'Shopify & WordPress Web Design Studio | Daniela Tirado Studio',
                  desc=TXT[lang]['hero_lead'], ogtitle=f'{BRAND} · {TXT[lang]["hero_h1"]}',
                  schema=[website(), org(lang), person(), faq_schema(lang)] + courses_schema(lang)), 'home', home(lang, posts[lang]))
        # portafolio
        purl = '/portafolio' if es else '/en/portfolio'
        emit('portafolio.html' if es else 'en/portfolio.html',
             dict(lang=lang, url=purl, es='/portafolio', en='/en/portfolio',
                  title='Portafolio de tiendas Shopify y páginas web | Daniela Tirado Studio' if es else 'Shopify & Web Design Portfolio | Daniela Tirado Studio',
                  desc=(f'{len(DATA)} tiendas Shopify y sitios WordPress, más casos de éxito en Meta Ads y Google Ads, para marcas de Colombia, México, España y EE. UU.' if es
                        else f'{len(DATA)} Shopify stores and WordPress sites, plus Meta Ads and Google Ads success stories, for brands in Colombia, Mexico, Spain and the US.'),
                  schema=[website(), org(lang),
                          {'@type': 'CollectionPage', 'name': 'Portafolio' if es else 'Portfolio', 'url': SITE + purl, 'inLanguage': lang, 'about': {'@id': ORG_ID},
                           'mainEntity': {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': {'@type': 'CreativeWork', 'name': p['nombre'], 'url': p['url'], 'description': L(p, 'descripcion', lang)}} for i, p in enumerate(DATA)]}},
                          crumbs([('Inicio' if es else 'Home', H), ('Portafolio' if es else 'Portfolio', purl)])]), 'portfolio', portfolio(lang))
        # sobre mí
        aurl = '/daniela' if es else '/en/about'
        emit('daniela.html' if es else 'en/about.html',
             dict(lang=lang, url=aurl, es='/daniela', en='/en/about',
                  title='Daniela Tirado · Estratega de marketing digital y desarrolladora web' if es else 'Daniela Tirado · Digital Marketing Strategist & Web Developer',
                  desc=('Ingeniera Multimedia y estratega de marketing digital 360° en Cali: Meta Ads, Google Ads, tiendas Shopify, WordPress, automatización y SEO.' if es
                        else 'Multimedia Engineer and 360° digital marketing strategist in Cali, Colombia: Meta Ads, Google Ads, Shopify, WordPress, automation and SEO.'),
                  schema=[website(), org(lang), person('Estratega de marketing digital 360° e Ingeniera Multimedia en Cali, Colombia.' if es else '360° digital marketing strategist and Multimedia Engineer in Cali, Colombia.'),
                          {'@type': 'ProfilePage', 'url': SITE + aurl, 'mainEntity': {'@id': PERSON_ID}, 'inLanguage': lang},
                          crumbs([('Inicio' if es else 'Home', H), ('Sobre mí' if es else 'About', aurl)])]), 'about', about(lang))
        # blog
        burl = TXT[lang]['blog']
        emit('blog/index.html' if es else 'en/blog/index.html',
             dict(lang=lang, url=burl, es='/blog/', en='/en/blog/',
                  title='Blog de diseño web, Shopify y marketing | Daniela Tirado Studio' if es else 'Web Design, Shopify & Marketing Blog | Daniela Tirado Studio',
                  desc='Guías prácticas sobre tiendas Shopify, WordPress, SEO, inteligencia artificial y marketing digital para vender más en internet.' if es else 'Practical guides on Shopify stores, WordPress, SEO, AI and digital marketing to sell more online.',
                  schema=[website(), org(lang), {'@type': 'Blog', 'name': 'Blog · ' + BRAND, 'url': SITE + burl, 'inLanguage': lang, 'publisher': {'@id': ORG_ID},
                          'blogPost': [{'@type': 'BlogPosting', 'headline': m['title'], 'url': SITE + m['url'], 'datePublished': m['date']} for m in posts[lang]]},
                          crumbs([('Inicio' if es else 'Home', H), ('Blog', burl)])]), 'blog', blog_index(lang, posts[lang]))
        other = {m['slug']: m for m in posts['en' if es else 'es']}
        for m in posts[lang]:
            tr = other.get(m.get('translation'))
            og = f'/assets/og/blog-{m["slug"]}.png'
            if not os.path.exists(os.path.join(ROOT, og.lstrip('/'))): og = f'/assets/og/default-{lang}.png'
            p = dict(lang=lang, url=m['url'], ogtype='article', date=m['date'], title=m['seo_title'], ogtitle=m['title'], desc=m['description'], og=og,
                     es=(m['url'] if es else (tr['url'] if tr else None)), en=((tr['url'] if tr else None) if es else m['url']),
                     schema=[website(), org(lang), person(),
                             {'@type': 'BlogPosting', 'headline': m['title'], 'description': m['description'], 'image': SITE + og, 'datePublished': m['date'],
                              'dateModified': m.get('updated', m['date']), 'inLanguage': lang, 'author': {'@id': PERSON_ID}, 'publisher': {'@id': ORG_ID},
                              'mainEntityOfPage': SITE + m['url'], 'keywords': ', '.join(m.get('keywords', []))},
                             crumbs([('Inicio' if es else 'Home', H), ('Blog', burl), (m['title'], m['url'])])])
            emit(('blog/' if es else 'en/blog/') + m['slug'] + '.html', p, 'blog', post_page(m, lang, posts[lang]))

    # 404 (no entra al sitemap)
    p404 = dict(lang='es', url='/404', title='Página no encontrada | ' + BRAND, desc='La página que buscas no existe.', robots='noindex, follow', schema=[website()])
    wr('404.html', page(p404, None, f'''<main><section class="page-top"><div class="wrap">
    {ln(404, '<p class="file">// error: archivo no encontrado · file not found</p>')}
    {ln(405, '<h1>Este link se perdió en el código.</h1>')}
    {ln(406, '<p class="page-top__lead">La página que buscas no existe o cambió de dirección. <span lang="en">This page doesn’t exist.</span></p>')}
    {ln(407, '<div class="hero__ctas"><a class="btn btn--run" href="/">Ir al inicio</a><a class="btn btn--ghost" href="/portafolio">Portafolio</a><a class="btn btn--ghost" href="/en/">English</a></div>')}
    </div></section></main>'''))

    # sitemap
    today = datetime.date.today().isoformat(); rows = []
    for p in pages:
        alts = ''
        if p.get('es') and p.get('en'):
            alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{p[k]}"/>' for h, k in (('es', 'es'), ('en', 'en'), ('x-default', 'es')))
        pri = '1.0' if p['url'] in ('/', '/en/') else ('0.6' if p.get('ogtype') == 'article' else '0.8')
        rows.append(f'  <url>\n    <loc>{SITE}{p["url"]}</loc>\n    <lastmod>{p.get("date", today)}</lastmod>\n    <priority>{pri}</priority>{alts}\n  </url>')
    wr('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(rows) + '\n</urlset>\n')
    print(f'OK · {len(pages)} páginas · {len(posts["es"])} artículos ES · {len(posts["en"])} EN · {len(DATA)} proyectos · {len(CASES)} casos')

if __name__ == '__main__':
    main()
