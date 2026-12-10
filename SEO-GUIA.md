# Guía SEO · Daniela Tirado Studio

Lo que ya quedó hecho en el código y lo que te toca activar a ti (una sola vez).

## 1. Lo que ya está hecho en la web

- **Títulos y descripciones** únicos y optimizados en todas las páginas, en español e inglés.
- **URLs limpias**: `/portafolio`, `/daniela`, `/blog/…`, `/en/portfolio`, `/en/about`, `/en/blog/…` (las viejas con `.html` redirigen solas).
- **Canonical y hreflang** (ES ↔ EN) en cada página, para que Google muestre el idioma correcto.
- **Datos estructurados (schema.org)**: negocio local (ProfessionalService en Cali), Daniela como persona, cursos, preguntas frecuentes, portafolio, blog, artículos y migas de pan.
- **Portafolio en HTML**: los 19 proyectos ahora se leen sin JavaScript, así Google los indexa.
- **Sección de preguntas frecuentes** en el home (ES/EN), que además puede salir como resultado enriquecido.
- **Blog** en `/blog/` y `/en/blog/` con 3 artículos por idioma, enlazados entre sí, con el home y el portafolio.
- **Imágenes para compartir** (Open Graph) de marca para el sitio y cada artículo.
- **sitemap.xml**, **robots.txt**, **llms.txt** (para asistentes de IA como ChatGPT o Claude) y página **404**.
- **Analítica lista**: solo falta pegar tu ID de Google Analytics (paso 3). Ya mide clics a WhatsApp, correo, descargas del CV y envíos del formulario.

## 2. Google Search Console (obligatorio · 10 min)

1. Entra a https://search.google.com/search-console con tu cuenta de Google.
2. **Agregar propiedad → Dominio** → escribe `danielatiradostudio.com`.
3. Google te da un registro **TXT**. Pégalo en el DNS de tu dominio (donde compraste el dominio, o en Netlify si el DNS está ahí: *Domain management → DNS records → Add record → TXT*).
4. Vuelve a Search Console y presiona **Verificar** (puede tardar unos minutos).
5. Ve a **Sitemaps** y envía: `sitemap.xml`.
6. En **Inspección de URL**, pega la URL del home y pide **Solicitar indexación**. Repite con `/portafolio`, `/blog/` y `/en/`.

## 3. Google Analytics 4 (recomendado · 10 min)

1. Entra a https://analytics.google.com → **Administrar → Crear → Propiedad** (zona horaria Colombia, moneda COP).
2. Crea un **flujo de datos web** con `https://danielatiradostudio.com`.
3. Copia el **ID de medición** (empieza por `G-`).
4. Ábrelo en el archivo `analytics-config.js` y pégalo así: `ga4: 'G-XXXXXXXXXX'`. Sube el cambio.
5. En GA4 → **Administrar → Eventos**, marca como **evento clave** (conversión): `generate_lead`, `contact_whatsapp` y `contact_email`.
6. Vincula GA4 con Search Console (*Administrar → Vinculaciones de productos*).

> Si vas a recibir visitas desde Europa (España), conviene agregar un aviso de cookies antes de activar Analytics.

## 4. Google Business Profile (muy importante para Cali · 15 min)

Es lo que te hace aparecer en Google Maps y en búsquedas como "diseño web Cali".
1. Entra a https://business.google.com y crea el perfil **Daniela Tirado Studio**.
2. Categoría principal: *Diseñador de sitios web*. Secundarias: *Agencia de marketing*, *Servicio de comercio electrónico*.
3. Si no atiendes en un local, elige **empresa de servicios en una zona** y pon Cali, Valle del Cauca, Colombia (y las ciudades que quieras).
4. Sitio web, WhatsApp, horario, logo, fotos de proyectos y la descripción del estudio.
5. Pide **reseñas a tus clientes** reales: es el factor que más pesa en lo local.

## 5. Otras señales (cuando puedas)

- **Bing Webmaster Tools** (https://www.bing.com/webmasters): importa directo desde Search Console. Bing también alimenta a ChatGPT.
- **Redes**: pon el link de la web en Instagram, LinkedIn y Behance; y en tu firma de correo.
- **Créditos en webs de clientes**: el "Diseñado por Daniela Tirado Studio" en el footer de cada sitio con enlace a la web es de los backlinks más valiosos que tienes. Revisa que todos lo tengan.
- **Directorios**: Shopify Partners Directory (eres Partner), Clutch, Sortlist, Behance.

## 6. Blog: cómo publicar un artículo nuevo

1. Copia un archivo de `content/blog/es/` (o `en/`) y cambia el bloque de datos de arriba: `slug`, `title`, `seo_title` (máx. 60 caracteres), `description` (máx. 155), `excerpt`, `date`, `category`, `keywords` y `translation` (el slug de su versión en el otro idioma, si existe).
2. Escribe el contenido en HTML sencillo (`<h2>`, `<p>`, `<ul>`, enlaces).
3. Sube el cambio: Netlify ejecuta `python3 tools/build.py` y genera la página, el índice, el home y el sitemap.
4. (Opcional) Imagen para redes: `python3 tools/og.py` en tu computador, o pídemela.

## 7. Plan de contenidos sugerido (2 artículos al mes)

Pensado para las búsquedas de tus clientes ideales y para tus cursos.

| Mes | Artículo (ES) | Palabra clave principal |
|---|---|---|
| Ene | ¿Cuánto cuesta una tienda online en Colombia? Qué incluye el precio | cuánto cuesta una página web en colombia |
| Ene | Cómo recibir pagos en tu tienda online en Colombia (Wompi, Mercado Pago, PayU, contraentrega) | pasarelas de pago colombia |
| Feb | Dropshipping en Colombia: cómo empezar paso a paso | dropshipping colombia |
| Feb | Landing page vs. página web: cuál necesitas para tus anuncios | qué es una landing page |
| Mar | 10 errores que hacen que tu tienda Shopify no venda | tienda shopify no vende |
| Mar | Cómo vender por WhatsApp e integrarlo con tu tienda | vender por whatsapp |
| Abr | Guía de SEO local para negocios en Cali | seo cali / posicionamiento web cali |
| Abr | Qué es Shopify Flow y 5 automatizaciones que ahorran horas | shopify flow |
| May | Cómo escribir descripciones de producto que vendan (con IA) | descripciones de producto |
| May | Rediseño web: señales de que tu página necesita uno | rediseño de página web |

Cada artículo debe enlazar a 1–2 artículos anteriores, al portafolio y a un curso o al contacto.

## 8. Próximos pasos de SEO que recomiendo

- **Páginas de servicio propias** (ES/EN): "Diseño de tiendas Shopify", "Páginas web en WordPress", "Landing pages", "SEO para ecommerce". Son las que más posicionan para búsquedas con intención de compra ("diseño de páginas web en Cali").
- **Casos de estudio**: 3–4 proyectos del portafolio con reto, solución y resultados (números reales).
- **Páginas por curso** con temario, duración y precio, para posicionar "curso de Shopify".
- **Capturas reales** de los proyectos que aún usan captura automática.
- Revisar Search Console cada mes y ajustar títulos de las páginas con muchas impresiones y pocos clics.
