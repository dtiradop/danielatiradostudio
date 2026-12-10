#!/usr/bin/env python3
"""
Daniela Tirado Studio — generador del sitio.

Qué hace (sin dependencias, solo Python 3):
  1. Escribe en cada página el bloque SEO del <head> (title, description,
     canonical, hreflang, Open Graph, Twitter y datos estructurados).
  2. Regenera el menú y el footer en todas las páginas (ES y EN).
  3. Pinta las tarjetas del portafolio en HTML desde portfolio-data.js
     (así Google las puede leer).
  4. Arma el blog (índice + artículos) desde content/blog/{es,en}/*.html.
  5. Genera sitemap.xml con las versiones de idioma.

Uso:  python3 tools/build.py
Netlify lo ejecuta solo en cada deploy (ver netlify.toml).
"""
import json, os, re, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://danielatiradostudio.com'
BRAND = 'Daniela Tirado Studio'
GA_ID_FILE = 'analytics-config.js'

def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def wr(p, s):
    full = os.path.join(ROOT, p)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(s)
def esc(s): return html.escape(str(s), quote=True)

# ------------------------------------------------------------------ datos
def load_portfolio():
    src = rd('portfolio-data.js')
    arr = src[src.index('['):src.rindex(']') + 1]
    arr = re.sub(r'(\n\s*)(\w+):', r'\1"\2":', arr)
    return json.loads(arr)

ORG_ID = SITE + '/#org'
PERSON_ID = SITE + '/#daniela'
WEBSITE_ID = SITE + '/#website'

SERVICES = {
 'es': ['Diseño y desarrollo de tiendas Shopify', 'Páginas web en WordPress y WooCommerce', 'Landing pages para campañas',
        'SEO técnico y optimización de conversión', 'Automatizaciones para ecommerce', 'Marketing digital y pauta en Meta Ads'],
 'en': ['Shopify store design and development', 'WordPress and WooCommerce websites', 'Campaign landing pages',
        'Technical SEO and conversion optimization', 'Ecommerce automations', 'Digital marketing and Meta Ads'],
}
COURSES = {
 'es': [('Tu primera tienda en Shopify', 'Desde cero hasta tu primera venta: configuración, productos, pagos, envíos y diseño de tu tienda.'),
        ('Shopify con IA', 'Usa inteligencia artificial para crear descripciones, imágenes, contenido y automatizaciones en tu tienda.'),
        ('Dropshipping con IA', 'Encuentra productos ganadores, arma tu tienda y crea tus anuncios apoyándote en herramientas de IA.')],
 'en': [('Your first Shopify store', 'From zero to your first sale: setup, products, payments, shipping and store design.'),
        ('Shopify with AI', 'Use artificial intelligence to create descriptions, images, content and automations for your store.'),
        ('Dropshipping with AI', 'Find winning products, build your store and create your ads with the help of AI tools.')],
}

def org_schema(lang):
    return {
        '@type': ['ProfessionalService', 'Organization'], '@id': ORG_ID, 'name': BRAND,
        'url': SITE + '/', 'logo': SITE + '/assets/logo.png', 'image': SITE + '/assets/og/default-es.png',
        'description': ('Estudio de diseño web, ecommerce y marketing digital en Cali, Colombia. Tiendas Shopify, sitios WordPress, SEO y automatizaciones.'
                        if lang == 'es' else 'Web design, ecommerce and digital marketing studio in Cali, Colombia. Shopify stores, WordPress sites, SEO and automations.'),
        'email': 'hola@danielatiradostudio.com', 'telephone': '+57 322 625 8475',
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Cali', 'addressRegion': 'Valle del Cauca', 'addressCountry': 'CO'},
        'areaServed': ['CO', 'MX', 'ES', 'US'], 'founder': {'@id': PERSON_ID},
        'knowsAbout': ['Shopify', 'WordPress', 'WooCommerce', 'SEO', 'Ecommerce', 'Marketing digital', 'Meta Ads', 'UX/UI'],
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Servicios' if lang == 'es' else 'Services',
                            'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s}} for s in SERVICES[lang]]},
        'contactPoint': {'@type': 'ContactPoint', 'contactType': 'sales', 'email': 'hola@danielatiradostudio.com',
                         'telephone': '+57 322 625 8475', 'availableLanguage': ['es', 'en']},
    }

def person_schema():
    return {
        '@type': 'Person', '@id': PERSON_ID, 'name': 'Daniela Tirado', 'url': SITE + '/daniela',
        'image': SITE + '/assets/retrato.webp', 'jobTitle': 'Ecommerce & Digital Marketing Strategist',
        'worksFor': {'@id': ORG_ID}, 'alumniOf': {'@type': 'CollegeOrUniversity', 'name': 'Universidad Autónoma de Occidente'},
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Cali', 'addressCountry': 'CO'},
        'knowsAbout': ['Shopify', 'WordPress', 'SEO', 'Google Ads', 'Meta Ads', 'HubSpot', 'Klaviyo', 'UX/UI', 'Marketing digital'],
        'sameAs': ['https://www.behance.net/danielatirado'],
    }

def website_schema(lang):
    return {'@type': 'WebSite', '@id': WEBSITE_ID, 'url': SITE + '/', 'name': BRAND, 'inLanguage': ['es', 'en'], 'publisher': {'@id': ORG_ID}}

def breadcrumb(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(items)]}

def faq_schema(lang):
    qs = json.load(open(os.path.join(ROOT, f'content/faq_{lang}.json'), encoding='utf-8'))
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q,
            'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in qs]}

def course_schemas(lang):
    return [{'@type': 'Course', 'name': n, 'description': d, 'inLanguage': 'es',
             'provider': {'@id': ORG_ID}, 'instructor': {'@id': PERSON_ID}} for n, d in COURSES[lang]]

# ------------------------------------------------------------------ navegación
NAV = {
 'es': [('servicios', '/#servicios', None), ('portafolio', '/portafolio', 'portfolio'), ('cursos', '/#cursos', None),
        ('blog', '/blog/', 'blog'), ('sobre mí', '/daniela', 'about')],
 'en': [('services', '/en/#servicios', None), ('portfolio', '/en/portfolio', 'portfolio'), ('courses', '/en/#cursos', None),
        ('blog', '/en/blog/', 'blog'), ('about me', '/en/about', 'about')],
}
CTA = {'es': ('Hablemos de tu proyecto', '/#contacto'), 'en': ('Let’s talk', '/en/#contacto')}

def header(lang, section, es_url, en_url):
    links = '\n'.join(
        f'      <a href="{u}"{" aria-current=\"page\"" if key and key == section else ""}><b>[0{i+1}]</b> {t}</a>'
        for i, (t, u, key) in enumerate(NAV[lang]))
    if lang == 'es':
        sw = f'<div class="lang" aria-label="Idioma"><span aria-current="true">ES</span><a href="{en_url}" hreflang="en" lang="en">EN</a></div>' if en_url else ''
    else:
        sw = f'<div class="lang" aria-label="Language"><a href="{es_url}" hreflang="es" lang="es">ES</a><span aria-current="true">EN</span></div>' if es_url else ''
    home = '/' if lang == 'es' else '/en/'
    cta_t, cta_u = CTA[lang]
    return f'''<header class="nav" id="top">
  <div class="container nav__inner">
    <a href="{home}" class="nav__logo" aria-label="{BRAND}, {'inicio' if lang == 'es' else 'home'}"><img src="/assets/logo.svg" alt="{BRAND}" width="120" height="48"></a>
    <button class="nav__toggle" aria-label="{'Abrir menú' if lang == 'es' else 'Open menu'}" aria-expanded="false" aria-controls="menu"><span></span><span></span></button>
    <nav class="nav__menu" id="menu" aria-label="{'Principal' if lang == 'es' else 'Main'}">
{links}
      {sw}
      <a href="{cta_u}" class="btn btn--primary btn--sm">{cta_t}</a>
    </nav>
  </div>
</header>'''

def footer(lang):
    if lang == 'es':
        blurb = 'Webs que se ven bien y venden mejor. Diseño web, tiendas Shopify y marketing digital desde Cali para Colombia, México, España y EE. UU.'
        site = [('Servicios', '/#servicios'), ('Portafolio', '/portafolio'), ('Cursos', '/#cursos'), ('Blog', '/blog/'), ('Sobre Daniela', '/daniela'), ('Preguntas frecuentes', '/#faq'), ('Contacto', '/#contacto')]
        h1, h2, copy = '[ sitio ]', '[ hablemos ]', 'Cali, Colombia · Shopify Partner'
    else:
        blurb = 'Websites that look good and sell better. Web design, Shopify stores and digital marketing from Cali, Colombia, for brands in Colombia, Mexico, Spain and the US.'
        site = [('Services', '/en/#servicios'), ('Portfolio', '/en/portfolio'), ('Courses', '/en/#cursos'), ('Blog', '/en/blog/'), ('About Daniela', '/en/about'), ('FAQ', '/en/#faq'), ('Contact', '/en/#contacto')]
        h1, h2, copy = '[ site ]', '[ let’s talk ]', 'Cali, Colombia · Shopify Partner'
    links = ''.join(f'<a href="{u}">{t}</a>' for t, u in site)
    return f'''<footer class="footer">
  <div class="container">
    <div class="footer__inner">
      <div class="footer__brand">
        <img src="/assets/logo.svg" alt="{BRAND}" width="110" height="44" loading="lazy">
        <p>{blurb}</p>
      </div>
      <div class="footer__col">
        <h4>{h1}</h4>
        {links}
      </div>
      <div class="footer__col">
        <h4>{h2}</h4>
        <a href="mailto:hola@danielatiradostudio.com">hola@danielatiradostudio.com</a>
        <a href="https://wa.me/573226258475" target="_blank" rel="noopener">+57 322 625 8475</a>
        <div class="footer__social">
          <a href="https://wa.me/573226258475" target="_blank" rel="noopener" aria-label="WhatsApp"><svg class="icon icon--fill"><use href="#i-whatsapp"/></svg></a>
          <a href="https://www.behance.net/danielatirado" target="_blank" rel="noopener" aria-label="Behance"><svg class="icon"><use href="#i-external"/></svg></a>
        </div>
      </div>
    </div>
    <div class="footer__copy"><span>© <span id="year">{datetime.date.today().year}</span> {BRAND}</span><span>{copy}</span></div>
  </div>
</footer>'''

# ------------------------------------------------------------------ head SEO
def head_block(p):
    lang = p['lang']
    url = SITE + p['url']
    og = SITE + p.get('og', f'/assets/og/default-{lang}.png')
    alts = ''
    if p.get('es') and p.get('en'):
        alts = (f'<link rel="alternate" hreflang="es" href="{SITE}{p["es"]}">\n'
                f'<link rel="alternate" hreflang="en" href="{SITE}{p["en"]}">\n'
                f'<link rel="alternate" hreflang="x-default" href="{SITE}{p["es"]}">\n')
    graph = {'@context': 'https://schema.org', '@graph': p['schema']}
    robots = p.get('robots', 'index, follow, max-image-preview:large')
    otype = p.get('ogtype', 'website')
    extra = ''
    if otype == 'article':
        extra = (f'<meta property="article:published_time" content="{p["date"]}">\n'
                 f'<meta property="article:modified_time" content="{p.get("updated", p["date"])}">\n'
                 f'<meta property="article:author" content="Daniela Tirado">\n')
    return f'''<!-- seo:start (generado por tools/build.py: no editar a mano) -->
<title>{esc(p["title"])}</title>
<meta name="description" content="{esc(p["desc"])}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
{alts}<meta property="og:type" content="{otype}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:locale" content="{'es_CO' if lang == 'es' else 'en_US'}">
<meta property="og:title" content="{esc(p.get("ogtitle", p["title"]))}">
<meta property="og:description" content="{esc(p["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(p.get("ogtitle", p["title"]))}">
{extra}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(p.get("ogtitle", p["title"]))}">
<meta name="twitter:description" content="{esc(p["desc"])}">
<meta name="twitter:image" content="{og}">
<meta name="author" content="Daniela Tirado">
<meta name="theme-color" content="#422C59">
<link rel="icon" href="/assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False, separators=(",", ":"))}</script>
<!-- seo:end -->'''

def apply_head(s, p):
    blk = head_block(p)
    if '<!-- seo:start' in s:
        return re.sub(r'<!-- seo:start.*?<!-- seo:end -->', lambda m: blk, s, flags=re.S)
    # primera vez: quitar etiquetas SEO viejas y meter el bloque
    s = re.sub(r'<title>.*?</title>\n', '', s, flags=re.S)
    s = re.sub(r'<meta (name="(description|theme-color|robots|author)"|property="og:[^"]+"|name="twitter:[^"]+")[^>]*>\n', '', s)
    s = re.sub(r'<link rel="(alternate|canonical|icon|apple-touch-icon)"[^>]*>\n', '', s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n', '', s, flags=re.S)
    return s.replace('<meta name="viewport" content="width=device-width, initial-scale=1">\n',
                     '<meta name="viewport" content="width=device-width, initial-scale=1">\n' + blk + '\n', 1)

ANALYTICS = '<script src="/analytics-config.js"></script>\n<script src="/analytics.js" defer></script>\n'
def apply_shell(s, p, section):
    s = re.sub(r'<header class="nav" id="top">.*?</header>', lambda m: header(p['lang'], section, p.get('es'), p.get('en')), s, count=1, flags=re.S)
    s = re.sub(r'<footer class="footer">.*?</footer>', lambda m: footer(p['lang']), s, count=1, flags=re.S)
    for a, b in (('/portafolio.html', '/portafolio'), ('/daniela.html', '/daniela'), ('/en/portfolio.html', '/en/portfolio'), ('/en/about.html', '/en/about')):
        s = s.replace(f'href="{a}', f'href="{b}')
    s = s.replace('<script src="/portfolio-data.js" defer></script>\n', '')
    if 'analytics.js' not in s:
        s = s.replace('<script src="/main.js" defer></script>', ANALYTICS + '<script src="/main.js" defer></script>')
    return s

# ------------------------------------------------------------------ portafolio
def card(p, i, lang):
    L = lambda k: (lang == 'en' and p.get(k + '_en')) or p[k]
    url = p['url']
    short = re.sub(r'^https?://(www\.)?', '', url).rstrip('/')
    shot = p['imagen'] or 'https://s0.wp.com/mshots/v1/' + __import__('urllib.parse').parse.quote(url, safe='') + '?w=1200&h=750'
    alt = ('Sitio web de ' if lang == 'es' else 'Website of ') + p['nombre']
    return f'''
    <a class="project reveal" data-cat="{esc(L("categoria"))}" style="--d:{(i % 2) * 0.1}s" href="{esc(url)}" target="_blank" rel="noopener">
      <div class="project__img"><div class="project__ph" aria-hidden="true"><span class="project__ph-glyph">&lt;/&gt;</span><span class="project__ph-name">{esc(p["nombre"])}</span><span class="project__ph-url">{esc(short)}</span></div><img class="project__shot" src="{esc(shot)}" alt="{esc(alt)}" loading="lazy" decoding="async" width="1200" height="750" onerror="this.remove()"></div>
      <div class="project__meta"><h3>{esc(p["nombre"])}</h3><span class="tags"><span class="tag tag--brand">{esc(p["plataforma"])}</span><span class="tag">{esc(L("pais"))} · {esc(L("categoria"))}</span></span></div>
      <p>{esc(L("descripcion"))}</p>
    </a>'''

def apply_cards(s, data, lang, which):
    lst = [p for p in data if p.get('destacado')][:4] if which == 'featured' else data
    inner = ''.join(card(p, i, lang) for i, p in enumerate(lst)) + '\n    '
    return re.sub(r'(<div [^>]*data-portfolio="' + which + r'"[^>]*>).*?(</div>\s*\n\s*(?:<p class="empty|</div>))',
                  lambda m: m.group(1) + inner + m.group(2), s, count=1, flags=re.S)

def itemlist(data, lang):
    return {'@type': 'ItemList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'item': {'@type': 'CreativeWork', 'name': p['nombre'], 'url': p['url'],
         'description': (lang == 'en' and p.get('descripcion_en')) or p['descripcion']}} for i, p in enumerate(data)]}

# ------------------------------------------------------------------ blog
MONTHS = {'es': ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'],
          'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']}
def fdate(d, lang):
    y, m, dd = map(int, d.split('-'))
    return f'{dd} de {MONTHS["es"][m-1]} de {y}' if lang == 'es' else f'{MONTHS["en"][m-1]} {dd}, {y}'

def load_posts(lang):
    out = []
    folder = os.path.join(ROOT, 'content/blog', lang)
    for fn in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if not fn.endswith('.html'): continue
        raw = open(os.path.join(folder, fn), encoding='utf-8').read()
        m = re.match(r'\s*<!--\s*(\{.*?\})\s*-->\s*(.*)', raw, flags=re.S)
        meta = json.loads(m.group(1)); body = m.group(2)
        meta['body'] = body; meta['lang'] = lang
        words = len(re.sub(r'<[^>]+>', ' ', body).split())
        meta['minutes'] = max(2, round(words / 200))
        meta['url'] = ('/blog/' if lang == 'es' else '/en/blog/') + meta['slug']
        out.append(meta)
    return sorted(out, key=lambda x: x['date'], reverse=True)

def shell_parts(lang):
    base = rd('portafolio.html' if lang == 'es' else 'en/portfolio.html')
    pre = base[:base.index('<main>')]
    post = base[base.index('</main>') + len('</main>'):]
    return pre, post

def post_card(m, lang):
    return f'''
      <a class="post-card reveal" href="{m["url"]}">
        <span class="post-card__tag">{esc(m["category"])}</span>
        <h3>{esc(m["title"])}</h3>
        <p>{esc(m["excerpt"])}</p>
        <span class="post-card__meta">{fdate(m["date"], lang)} · {m["minutes"]} min</span>
      </a>'''

def build_blog(posts, lang, other_posts):
    pre, post = shell_parts(lang)
    es = lang == 'es'
    blog_url = '/blog/' if es else '/en/blog/'
    alt_blog = '/en/blog/' if es else '/blog/'
    pages = []
    # índice
    idx = {'lang': lang, 'url': blog_url, 'es': '/blog/', 'en': '/en/blog/',
           'title': ('Blog de diseño web, Shopify y marketing | ' + BRAND) if es else ('Web Design, Shopify & Marketing Blog | ' + BRAND),
           'desc': ('Guías prácticas sobre tiendas Shopify, WordPress, SEO, inteligencia artificial y marketing digital para vender más en internet.' if es else
                    'Practical guides on Shopify stores, WordPress, SEO, artificial intelligence and digital marketing to sell more online.'),
           'schema': [website_schema(lang), org_schema(lang),
                      {'@type': 'Blog', '@id': SITE + blog_url + '#blog', 'name': 'Blog · ' + BRAND, 'url': SITE + blog_url, 'inLanguage': lang,
                       'publisher': {'@id': ORG_ID},
                       'blogPost': [{'@type': 'BlogPosting', 'headline': m['title'], 'url': SITE + m['url'], 'datePublished': m['date']} for m in posts]},
                      breadcrumb([('Inicio' if es else 'Home', '/' if es else '/en/'), ('Blog', blog_url)])]}
    main = f'''<main>
<section class="container page-hero">
  <p class="marker reveal"><b>[04]</b><span>blog</span></p>
  <h1 class="display reveal" style="--d:.1s">{'Ideas para <strong class="kw">vender mejor</strong> en internet.' if es else 'Ideas to <strong class="kw">sell better</strong> online.'}</h1>
  <p class="lead reveal" style="--d:.2s">{'Guías prácticas sobre Shopify, WordPress, SEO, inteligencia artificial y marketing digital, escritas desde la experiencia de construir tiendas que venden.' if es else 'Practical guides on Shopify, WordPress, SEO, artificial intelligence and digital marketing, written from the experience of building stores that sell.'}</p>
</section>
<section class="container" style="padding-bottom:96px">
  <div class="post-grid">{''.join(post_card(m, lang) for m in posts)}
  </div>
</section>
</main>'''
    s = pre + main + post
    s = apply_head(s, idx); s = apply_shell(s, idx, 'blog')
    wr(('blog/index.html' if es else 'en/blog/index.html'), s)
    pages.append(idx)
    # artículos
    trans = {m['slug']: m for m in other_posts}
    for m in posts:
        t = trans.get(m.get('translation'))
        p = {'lang': lang, 'url': m['url'], 'ogtype': 'article', 'date': m['date'], 'updated': m.get('updated', m['date']),
             'title': m['seo_title'], 'ogtitle': m['title'], 'desc': m['description'],
             'og': f'/assets/og/blog-{m["slug"]}.png' if os.path.exists(os.path.join(ROOT, f'assets/og/blog-{m["slug"]}.png')) else f'/assets/og/default-{lang}.png'}
        if t: p['es'], p['en'] = (m['url'], t['url']) if es else (t['url'], m['url'])
        else: p['es'], p['en'] = (m['url'], None) if es else (None, m['url'])
        p['schema'] = [website_schema(lang), org_schema(lang), person_schema(),
            {'@type': 'BlogPosting', '@id': SITE + m['url'] + '#post', 'headline': m['title'], 'description': m['description'],
             'image': SITE + p['og'], 'datePublished': m['date'], 'dateModified': m.get('updated', m['date']), 'inLanguage': lang,
             'author': {'@id': PERSON_ID}, 'publisher': {'@id': ORG_ID}, 'mainEntityOfPage': SITE + m['url'],
             'keywords': ', '.join(m.get('keywords', [])), 'wordCount': len(re.sub(r'<[^>]+>', ' ', m['body']).split())},
            breadcrumb([('Inicio' if es else 'Home', '/' if es else '/en/'), ('Blog', blog_url), (m['title'], m['url'])])]
        related = [x for x in posts if x['slug'] != m['slug']][:2]
        cta = m.get('cta', {})
        main = f'''<main class="post">
<article class="container post__wrap">
  <nav class="crumbs" aria-label="{'Ruta' if es else 'Breadcrumb'}"><a href="{'/' if es else '/en/'}">{'Inicio' if es else 'Home'}</a><span aria-hidden="true">/</span><a href="{blog_url}">Blog</a><span aria-hidden="true">/</span><span aria-current="page">{esc(m["category"])}</span></nav>
  <header class="post__head">
    <p class="marker"><b>[ {esc(m["category"]).lower()} ]</b></p>
    <h1>{esc(m["title"])}</h1>
    <p class="lead">{esc(m["excerpt"])}</p>
    <div class="post__meta"><img src="/assets/retrato.webp" alt="" width="40" height="40"><span><strong>Daniela Tirado</strong><br>{'Publicado el' if es else 'Published'} <time datetime="{m["date"]}">{fdate(m["date"], lang)}</time> · {m["minutes"]} min {'de lectura' if es else 'read'}</span></div>
  </header>
  <div class="post__body">
{m["body"]}
  </div>
  <aside class="post__cta">
    <p class="marker"><b>[ {'hablemos' if es else 'let’s talk'} ]</b></p>
    <h2>{esc(cta.get("title", "¿Quieres que lo hagamos juntas?" if es else "Want us to do it together?"))}</h2>
    <p>{esc(cta.get("text", "Cuéntanos de tu proyecto y te respondemos con una propuesta clara, sin tecnicismos." if es else "Tell us about your project and we’ll reply with a clear proposal, no jargon."))}</p>
    <div class="hero__ctas"><a class="btn btn--accent" href="{'/#contacto' if es else '/en/#contacto'}">{'Cotiza tu proyecto' if es else 'Get a quote'} <span class="arrow">→</span></a><a class="btn btn--secondary" style="color:#fff;border-color:#fff" href="{'/#cursos' if es else '/en/#cursos'}">{'Ver cursos' if es else 'See courses'}</a></div>
  </aside>
  {('<section class="post__related"><h2>' + ('Sigue leyendo' if es else 'Keep reading') + '</h2><div class="post-grid">' + ''.join(post_card(r, lang) for r in related) + '</div></section>') if related else ''}
</article>
</main>'''
        s = pre + main + post
        s = apply_head(s, p); s = apply_shell(s, p, 'blog')
        wr(('blog/' if es else 'en/blog/') + m['slug'] + '.html', s)
        pages.append(p)
    return pages

# ------------------------------------------------------------------ páginas
def main():
    data = load_portfolio()
    pages = []
    defs = [
     dict(file='index.html', lang='es', url='/', es='/', en='/en/', section=None,
          title='Diseño web y tiendas Shopify en Cali | Daniela Tirado Studio',
          desc='Estudio de diseño web y marketing digital en Cali, Colombia. Creamos tiendas Shopify, páginas en WordPress, landing pages y SEO para que tu marca venda más.',
          ogtitle='Daniela Tirado Studio · Webs que se ven bien y venden mejor',
          schema=lambda: [website_schema('es'), org_schema('es'), person_schema(), faq_schema('es')] + course_schemas('es'), cards='featured'),
     dict(file='en/index.html', lang='en', url='/en/', es='/', en='/en/', section=None,
          title='Shopify & WordPress Web Design Studio | Daniela Tirado Studio',
          desc='Web design and digital marketing studio based in Cali, Colombia. We build Shopify stores, WordPress websites, landing pages and SEO that help your brand sell more.',
          ogtitle='Daniela Tirado Studio · Websites that look good and sell better',
          schema=lambda: [website_schema('en'), org_schema('en'), person_schema(), faq_schema('en')] + course_schemas('en'), cards='featured'),
     dict(file='portafolio.html', lang='es', url='/portafolio', es='/portafolio', en='/en/portfolio', section='portfolio',
          title='Portafolio de páginas web y tiendas Shopify | Daniela Tirado Studio',
          desc=f'Conoce {len(data)} tiendas Shopify y sitios WordPress que diseñamos para marcas de Colombia, México, España y EE. UU.: moda, belleza, joyería, hoteles y más.',
          schema=lambda: [website_schema('es'), org_schema('es'), {'@type': 'CollectionPage', 'name': 'Portafolio', 'url': SITE + '/portafolio', 'inLanguage': 'es', 'about': {'@id': ORG_ID}, 'mainEntity': itemlist(data, 'es')},
                          breadcrumb([('Inicio', '/'), ('Portafolio', '/portafolio')])], cards='all'),
     dict(file='en/portfolio.html', lang='en', url='/en/portfolio', es='/portafolio', en='/en/portfolio', section='portfolio',
          title='Shopify & Web Design Portfolio | Daniela Tirado Studio',
          desc=f'Explore {len(data)} Shopify stores and WordPress websites we designed for brands in Colombia, Mexico, Spain and the US: fashion, beauty, jewelry, hotels and more.',
          schema=lambda: [website_schema('en'), org_schema('en'), {'@type': 'CollectionPage', 'name': 'Portfolio', 'url': SITE + '/en/portfolio', 'inLanguage': 'en', 'about': {'@id': ORG_ID}, 'mainEntity': itemlist(data, 'en')},
                          breadcrumb([('Home', '/en/'), ('Portfolio', '/en/portfolio')])], cards='all'),
     dict(file='daniela.html', lang='es', url='/daniela', es='/daniela', en='/en/about', section='about',
          title='Daniela Tirado · Estratega de marketing digital y desarrolladora web',
          desc='Ingeniera Multimedia y estratega de marketing digital 360° en Cali: estrategia, contenido, pauta, tiendas Shopify, automatización, SEO y analítica.',
          schema=lambda: [website_schema('es'), org_schema('es'), dict(person_schema(), **{'description': 'Estratega de marketing digital 360° e Ingeniera Multimedia en Cali, Colombia.'}),
                          {'@type': 'ProfilePage', 'url': SITE + '/daniela', 'mainEntity': {'@id': PERSON_ID}, 'inLanguage': 'es'},
                          breadcrumb([('Inicio', '/'), ('Sobre mí', '/daniela')])]),
     dict(file='en/about.html', lang='en', url='/en/about', es='/daniela', en='/en/about', section='about',
          title='Daniela Tirado · Digital Marketing Strategist & Web Developer',
          desc='Multimedia Engineer and 360° digital marketing strategist in Cali, Colombia: strategy, content, paid ads, Shopify stores, automation, SEO and analytics.',
          schema=lambda: [website_schema('en'), org_schema('en'), dict(person_schema(), **{'description': '360° digital marketing strategist and Multimedia Engineer based in Cali, Colombia.'}),
                          {'@type': 'ProfilePage', 'url': SITE + '/en/about', 'mainEntity': {'@id': PERSON_ID}, 'inLanguage': 'en'},
                          breadcrumb([('Home', '/en/'), ('About', '/en/about')])]),
    ]
    for d in defs:
        s = rd(d['file'])
        d['schema'] = d['schema']()
        s = apply_head(s, d)
        s = apply_shell(s, d, d['section'])
        if d.get('cards'):
            s = apply_cards(s, data, d['lang'], d['cards'])
        wr(d['file'], s)
        pages.append(d)
    # 404
    for lang, f in (('es', '404.html'),):
        if os.path.exists(os.path.join(ROOT, f)):
            p = dict(lang='es', url='/404', title='Página no encontrada | ' + BRAND, desc='La página que buscas no existe.', robots='noindex, follow',
                     schema=[website_schema('es')])
            s = apply_head(rd(f), p); s = apply_shell(s, p, None); wr(f, s)
    # blog
    es_posts, en_posts = load_posts('es'), load_posts('en')
    for f, lang, lst in (('index.html', 'es', es_posts), ('en/index.html', 'en', en_posts)):
        s = rd(f)
        s = re.sub(r'<!-- blog:latest -->.*?<!-- /blog:latest -->', lambda m: '<!-- blog:latest -->' + ''.join(post_card(x, lang) for x in lst[:3]) + '\n    <!-- /blog:latest -->', s, flags=re.S)
        wr(f, s)
    pages += build_blog(es_posts, 'es', en_posts)
    pages += build_blog(en_posts, 'en', es_posts)
    # sitemap
    today = datetime.date.today().isoformat()
    rows = []
    for p in pages:
        if 'noindex' in p.get('robots', ''): continue
        alts = ''
        if p.get('es') and p.get('en'):
            alts = (f'\n    <xhtml:link rel="alternate" hreflang="es" href="{SITE}{p["es"]}"/>'
                    f'\n    <xhtml:link rel="alternate" hreflang="en" href="{SITE}{p["en"]}"/>'
                    f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{p["es"]}"/>')
        pri = '1.0' if p['url'] in ('/', '/en/') else ('0.6' if '/blog/' in p['url'] and not p['url'].endswith('/') else '0.8')
        rows.append(f'  <url>\n    <loc>{SITE}{p["url"]}</loc>\n    <lastmod>{p.get("updated", today)}</lastmod>\n    <priority>{pri}</priority>{alts}\n  </url>')
    wr('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(rows) + '\n</urlset>\n')
    print(f'OK · {len(pages)} páginas · {len(es_posts)} artículos ES · {len(en_posts)} artículos EN')

if __name__ == '__main__':
    main()
