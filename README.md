# Daniela Tirado Studio — sitio web

Sitio estático (HTML + CSS + JS, sin dependencias ni build) listo para GitHub y Netlify.

```
index.html      Home (una sola página)
portafolio.html Página de portafolio con filtros
daniela.html    Página personal (experiencia y formación; sin CV descargable)
en/             Versión en inglés: index.html, portfolio.html, about.html
portfolio-data.js  Lista de proyectos (aquí se agregan webs nuevas)
styles.css      Estilos, animaciones y responsive
main.js         Menú móvil, animaciones al hacer scroll, contadores, parallax
netlify.toml    Configuración de Netlify (build, headers, caché y redirecciones)
tools/build.py  Genera TODAS las páginas ES/EN, SEO, blog y sitemap (textos de las páginas viven aquí)
content/cases.json  Casos de éxito (Meta Ads / Google Ads) y sus métricas
tools/og.py     Genera las imágenes para compartir en redes (assets/og/)
content/        Artículos del blog (es/ y en/) y preguntas frecuentes
blog/, en/blog/ Blog generado (no editar a mano: se regenera)
analytics-config.js  Aquí va tu ID de Google Analytics
SEO-GUIA.md     Guía de SEO: qué está hecho y qué activar
assets/         Logo, ilustraciones y capturas de proyectos (webp)
```

## 1. Subir a GitHub

1. Crea un repositorio vacío en github.com (por ejemplo `danielatirado-studio`), sin README.
2. En la terminal, dentro de esta carpeta:

```bash
git init
git add .
git commit -m "Sitio Daniela Tirado Studio"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/danielatirado-studio.git
git push -u origin main
```

## 2. Publicar en Netlify

1. Entra a app.netlify.com → **Add new site → Import an existing project → GitHub**.
2. Elige el repositorio.
3. Build command: `python3 tools/build.py` (ya está en netlify.toml) · Publish directory: `.`
4. **Deploy**. Cada `git push` a `main` vuelve a publicar solo.

## 3. Formulario → correo

El formulario envía los mensajes con **FormSubmit** directamente desde el código (`main.js`), sin configurar nada en Netlify.

1. Publica el sitio y envía un mensaje de prueba desde el formulario.
2. Llega un correo de **FormSubmit** a `hola@danielatiradostudio.com` pidiendo activar el formulario: haz clic en **Activate Form** (solo la primera vez).
3. Desde ahí, cada envío llega a ese correo con asunto "Nuevo contacto web: …". Al darle *Responder* le contestas directo al cliente.

Si quieres recibirlo en otro correo, cambia `CORREO_DESTINO` al inicio de `main.js`. Revisa la carpeta de spam la primera vez.

## 4. Conectar tu dominio

**Domain management → Add a domain** → `danielatiradostudio.com`, y sigue las instrucciones de DNS (Netlify activa HTTPS automáticamente).

## Editar contenido

- **Versión en inglés:** los textos en inglés viven en `en/`. Si cambias un texto en español, cambia también su par en `en/`. Los proyectos usan los campos `*_en` de `portfolio-data.js`.

- Textos: `index.html`.
- Colores: variables al inicio de `styles.css` (`--morado-profundo`, `--morado`, `--rosa`…).
- Nuevo proyecto: agrega un bloque en `portfolio-data.js` y su captura en `assets/portafolio/` (webp, 1200 px). Con `destacado: true` también aparece en el home.
- Redes: busca `Instagram` y `LinkedIn` en el footer de `index.html` y `portafolio.html` y reemplaza el `href="#"`.

## Probar en local

```bash
python3 -m http.server 8080
```
Abre http://localhost:8080 (el formulario también funciona en local).
