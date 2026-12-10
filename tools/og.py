#!/usr/bin/env python3
"""
Genera las imágenes para compartir en redes (Open Graph, 1200x630) en assets/og/.
Solo hace falta correrlo cuando se agrega un artículo nuevo al blog.
Requiere Playwright (node) y las fuentes de @fontsource en /home/claude/fonts.

Uso: python3 tools/og.py  (después: python3 tools/build.py)
"""
import base64, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.environ.get('FONTS_DIR', '/home/claude/fonts')
OUT = os.path.join(ROOT, 'assets/og')
TMP = os.path.join(ROOT, '.og-tmp')

def b64(p, mt): return f'data:{mt};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
def font(pkg, fam, w):
    import glob
    f = glob.glob(f'{FONTS}/fontsource-{pkg}-*/package/files/{pkg}-latin-{w}-normal.woff2')[0]
    return f"@font-face{{font-family:'{fam}';font-weight:{w};src:url({b64(f,'font/woff2')})}}"

FONTCSS = ''.join(font('poppins', 'Poppins', w) for w in (500, 700)) + ''.join(font('source-code-pro', 'SCP', w) for w in (400, 700))
logo = open(os.path.join(ROOT, 'assets/logo.svg')).read().replace('fill:#422c59', 'fill:#ffffff')
LOGO = 'data:image/svg+xml;base64,' + base64.b64encode(logo.encode()).decode()
RET = b64(os.path.join(ROOT, 'assets/retrato.webp'), 'image/webp')

def page(kicker, title, foot):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{FONTCSS}
*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;background:#422C59;color:#fff;font-family:Poppins;position:relative;overflow:hidden}}
.sym{{position:absolute;font:700 30px SCP;color:#907ABF;opacity:.35}}
.wrap{{position:absolute;left:72px;top:64px;bottom:64px;width:720px;display:flex;flex-direction:column}}
.logo{{width:190px}} .k{{margin-top:auto;font:700 24px SCP;color:#F2C4E2;letter-spacing:-.02em}}
h1{{font:700 {58 if len(title) < 60 else 48}px/1.08 SCP;letter-spacing:-.03em;margin:18px 0 26px}}
.f{{font:500 20px Poppins;color:#E9DDF0}}
.circle{{position:absolute;right:-70px;top:95px;width:470px;height:470px;border-radius:50%;background:#F2C4E2;overflow:hidden}}
.circle img{{width:100%;height:100%}}
</style></head><body>
{''.join(f'<span class="sym" style="left:{x}px;top:{y}px">{t}</span>' for x,y,t in [(860,30,'&lt;/&gt;'),(1080,60,'{ }'),(800,560,'#'),(1120,575,';'),(760,120,'@')])}
<div class="circle"><img src="{RET}"></div>
<div class="wrap"><img class="logo" src="{LOGO}"><p class="k">{kicker}</p><h1>{title}</h1><p class="f">{foot}</p></div>
</body></html>'''

def posts(lang):
    d = os.path.join(ROOT, 'content/blog', lang)
    for fn in sorted(os.listdir(d)):
        raw = open(os.path.join(d, fn), encoding='utf-8').read()
        yield json.loads(re.match(r'\s*<!--\s*(\{.*?\})\s*-->', raw, re.S).group(1))

jobs = [('default-es', page('[ diseño web · shopify · marketing ]', 'Webs que se ven bien y venden mejor.', 'Estudio de diseño web en Cali, Colombia · danielatiradostudio.com')),
        ('default-en', page('[ web design · shopify · marketing ]', 'Websites that look good and sell better.', 'Web design studio in Cali, Colombia · danielatiradostudio.com'))]
for lang in ('es', 'en'):
    for m in posts(lang):
        name = f'blog-{m["slug"]}'
        if os.path.exists(os.path.join(OUT, name + '.png')) and '--all' not in sys.argv: continue
        jobs.append((name, page(f'[ blog · {m["category"].lower()} ]', m['title'], 'Daniela Tirado Studio · danielatiradostudio.com')))

os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True)
for name, h in jobs: open(os.path.join(TMP, name + '.html'), 'w', encoding='utf-8').write(h)
js = f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1200,height:630}}}});
for(const n of {json.dumps([n for n,_ in jobs])}){{await p.goto('file://{TMP}/'+n+'.html');await p.waitForTimeout(150);await p.screenshot({{path:'{OUT}/'+n+'.png'}});}}await b.close()}})()'''
open(os.path.join(TMP, 'run.js'), 'w').write(js)
npm_root = subprocess.check_output(['npm', 'root', '-g']).decode().strip()
subprocess.check_call(['node', os.path.join(TMP, 'run.js')], env=dict(os.environ, NODE_PATH=npm_root))
subprocess.call(['rm', '-rf', TMP])
print('OG:', ', '.join(n for n, _ in jobs))
