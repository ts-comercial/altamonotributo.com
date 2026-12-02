# Genera el blog de altamonotributo.com en /blog/ (notas y guías), las redirecciones
# desde las URLs viejas /blog/* y actualiza sitemap.xml.
# Uso: python _herramientas/generar_guias.py   (desde la raíz del repo)
# El contenido vive en _herramientas/guias_contenido.py. GitHub Pages (Jekyll) no
# publica carpetas que empiezan con "_", así que esto no queda visible en el sitio.
import html, io, json, os, sys

sys.path.insert(0, os.path.dirname(__file__))
from guias_contenido import GUIAS, ACTUALIZADO, ACTUALIZADO_ISO  # noqa: E402

SITIO = 'https://altamonotributo.com'
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WA = 'https://wa.me/5491124039191?text='

CSS = """
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{--paper:#F7F5EF;--ink:#14212C;--ink-2:#263947;--muted:#5B6871;--soft:#8A958F;--line:#DCDFD8;--aqua:#10C6B7;--aqua-ink:#067A71;--aqua-wash:#E8F7F4;--deep:#073F3D;--lime:#C9F12B;--nav-h:72px;--display:"Schibsted Grotesk","Figtree",system-ui,sans-serif}
body{font-family:"Figtree",system-ui,sans-serif;color:var(--ink);background:var(--paper);-webkit-font-smoothing:antialiased;font-size:17px;line-height:1.7}
a{color:inherit}
:focus-visible{outline:3px solid var(--aqua);outline-offset:2px}
nav{position:sticky;top:0;z-index:400;height:var(--nav-h);display:flex;align-items:center;justify-content:space-between;padding:0 max(4vw,20px);background:rgba(247,245,239,.94);backdrop-filter:blur(14px);border-bottom:1px solid rgba(20,33,44,.08)}
.logo{display:flex;align-items:center;gap:10px;font-size:19px;font-weight:700;letter-spacing:-.04em;color:var(--ink);text-decoration:none}
.logo img{display:block;height:20px;width:auto}
.logo span{color:var(--aqua-ink);font-weight:800}
.nav-links{display:flex;align-items:center;gap:26px}
.nav-links a{font-size:14px;font-weight:600;color:var(--ink);text-decoration:none}
.nav-links a:hover{color:var(--aqua-ink)}
.btn-nav{background:var(--ink);color:#fff!important;padding:11px 16px;border-radius:4px}
.btn-nav:hover{background:var(--ink-2)}
header.hero{padding:56px 24px 40px;border-bottom:1px solid var(--line)}
.wrap{max-width:760px;margin:0 auto}
.migas{font-size:14px;color:var(--muted);margin-bottom:18px}
.migas a{color:var(--muted)}
h1{font-family:var(--display);font-size:clamp(34px,5.4vw,56px);line-height:1.02;letter-spacing:-.035em;font-weight:800}
.bajada{margin-top:18px;font-size:19px;color:var(--muted);line-height:1.6}
.meta{margin-top:16px;font-size:14px;color:var(--soft)}
main{padding:40px 24px 72px}
.respuesta{background:var(--aqua-wash);border-left:4px solid var(--aqua);padding:18px 20px;margin-bottom:32px;font-size:17px}
main h2{font-family:var(--display);font-size:28px;line-height:1.15;letter-spacing:-.025em;margin:44px 0 12px}
main h3{font-size:19px;margin:26px 0 8px}
main p{margin:0 0 14px;color:#2B3A45}
main ul,main ol{margin:0 0 16px 22px;color:#2B3A45}
main li{margin:6px 0}
main a{color:var(--aqua-ink);font-weight:600}
.tabla{overflow-x:auto;margin:16px 0 8px;border:1px solid var(--line);background:#fff}
table{border-collapse:collapse;width:100%;font-size:15px}
th,td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;white-space:nowrap}
th{background:#F1EFE8;font-weight:700}
tr:last-child td{border-bottom:0}
.nota{font-size:14px;color:var(--soft);margin-bottom:20px}
.cta{margin:44px 0;padding:30px 28px;background:var(--deep);color:#fff;position:relative}
.cta::before{content:"";position:absolute;left:-8px;right:18px;top:-8px;height:8px;background:var(--lime)}
.cta h2{color:#fff;margin:0 0 8px;font-size:28px}
.cta p{color:#B9CFCC;margin-bottom:18px}
.cta .botones{display:flex;flex-wrap:wrap;gap:10px}
.btn{display:inline-block;padding:13px 20px;border-radius:4px;font-weight:700;font-size:15px;text-decoration:none}
.btn-p{background:var(--lime);color:var(--ink)!important}
.btn-s{background:transparent;color:#fff!important;border:1px solid rgba(255,255,255,.35)}
details{border-top:1px solid var(--line);padding:16px 0}
details:last-of-type{border-bottom:1px solid var(--line)}
summary{font-weight:700;cursor:pointer}
details p{margin:10px 0 0}
.relacionadas{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:0 24px;margin-top:12px;border-top:1px solid var(--line)}
.relacionadas a{display:block;padding:18px 0;border-bottom:1px solid var(--line);text-decoration:none;color:var(--ink);font-family:var(--display);font-weight:800;font-size:18px;letter-spacing:-.02em;line-height:1.25}
.relacionadas a:hover{color:var(--aqua-ink)}
.fuentes{font-size:14px;color:var(--soft)}
.aviso{font-size:14px;color:var(--muted);padding:20px 24px 36px;text-align:center;max-width:900px;margin:0 auto}
footer{background:#111C26;color:#9AA7B0;font-size:14px;padding:32px max(4vw,20px);display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer a{color:#C3CCD2;text-decoration:none}
footer a:hover{color:var(--lime)}
@media(max-width:700px){.nav-links a:not(.btn-nav){display:none}.logo{font-size:17px}}
"""

HEAD_COMUN = """  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
  <meta name="theme-color" content="#F7F5EF">
  <script async src="https://www.googletagmanager.com/gtag/js?id=AW-18313714699"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','AW-18313714699');</script>
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
  <link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;700&family=Schibsted+Grotesk:wght@800&display=swap" rel="stylesheet"/>"""

NAV = """<nav>
  <a class="logo" href="/"><img src="/logo-ts-80.png" alt="" width="40" height="20">Alta<span>Monotributo</span></a>
  <div class="nav-links">
    <a href="/blog/">Blog</a>
    <a href="/acerca-de-nosotros">Nosotros</a>
    <a href="/#formulario" class="btn-nav">Darme de alta</a>
  </div>
</nav>"""

PIE = """<div class="aviso"><strong>Aviso legal:</strong> AltaMonotributo.com es un servicio privado de asistencia. No somos ARCA ni estamos afiliados al gobierno. La información de estas guías es general: para tu caso puntual, consultá con un contador.</div>
<footer>
  <div>© 2026 AltaMonotributo</div>
  <div style="display:flex;gap:16px;flex-wrap:wrap">
    <a href="/blog/">Blog</a>
    <a href="/acerca-de-nosotros">Nosotros</a>
    <a href="/terminos-y-condiciones">Términos y condiciones</a>
    <a href="/politica-de-privacidad">Política de privacidad</a>
  </div>
</footer>"""


def esc(s):
    return html.escape(s, quote=True)


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'


def pagina(titulo, descripcion, url, cuerpo_header, cuerpo_main, schemas):
    return f"""<!DOCTYPE html>
<html lang="es-AR">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{esc(titulo)}</title>
  <meta name="description" content="{esc(descripcion)}"/>
  <meta name="robots" content="index, follow, max-image-preview:large"/>
  <link rel="canonical" href="{url}"/>
  <meta property="og:type" content="article"/>
  <meta property="og:url" content="{url}"/>
  <meta property="og:title" content="{esc(titulo)}"/>
  <meta property="og:description" content="{esc(descripcion)}"/>
  <meta property="og:image" content="{SITIO}/og-image.png"/>
  <meta property="og:locale" content="es_AR"/>
  <meta property="og:site_name" content="AltaMonotributo"/>
{HEAD_COMUN}
  <style>{CSS}</style>
  {''.join(ld(s) for s in schemas)}
</head>
<body>
{NAV}
<header class="hero"><div class="wrap">
{cuerpo_header}
</div></header>
<main><div class="wrap">
{cuerpo_main}
</div></main>
{PIE}
</body>
</html>
"""


def guia(g, todas):
    url = f"{SITIO}/blog/{g['slug']}"
    migas = f'<div class="migas"><a href="/">Inicio</a> / <a href="/blog/">Blog</a> / {esc(g["corto"])}</div>'
    header = (f'{migas}\n<h1>{esc(g["h1"])}</h1>\n<p class="bajada">{esc(g["bajada"])}</p>\n'
              f'<p class="meta">Actualizado: {ACTUALIZADO} · Equipo de AltaMonotributo</p>')
    faq_html = ''.join(f'<details><summary>{esc(q)}</summary><p>{a}</p></details>' for q, a in g['faq'])
    rel = [x for x in todas if x['slug'] != g['slug']][:4]
    rel_html = ''.join(f'<a href="/blog/{x["slug"]}">{esc(x["h1"])}</a>' for x in rel)
    fuentes = ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{esc(t)}</a>' for t, u in g['fuentes'])
    wa = WA + html.escape(g['wa'].replace(' ', '%20'))
    cta = f"""<div class="cta">
  <h2>{esc(g['cta_titulo'])}</h2>
  <p>{esc(g['cta_texto'])}</p>
  <div class="botones"><a class="btn btn-p" href="/#formulario">Darme de alta en 24 hs</a><a class="btn btn-s" href="{wa}" target="_blank" rel="noopener">Consultar por WhatsApp</a></div>
</div>"""
    main = (f'<div class="respuesta">{g["respuesta"]}</div>\n{g["cuerpo"]}\n{cta}\n'
            f'<h2>Preguntas frecuentes</h2>\n{faq_html}\n'
            f'<h2>Seguí leyendo</h2>\n<div class="relacionadas">{rel_html}</div>\n'
            f'<p class="fuentes" style="margin-top:28px">Fuentes oficiales: {fuentes}</p>')
    schemas = [
        {'@context': 'https://schema.org', '@type': 'Article', 'headline': g['h1'], 'description': g['descripcion'],
         'datePublished': ACTUALIZADO_ISO, 'dateModified': ACTUALIZADO_ISO, 'inLanguage': 'es-AR',
         'mainEntityOfPage': url, 'image': f'{SITIO}/og-image.png',
         'author': {'@type': 'Organization', 'name': 'AltaMonotributo', 'url': SITIO},
         'publisher': {'@type': 'Organization', 'name': 'AltaMonotributo', 'url': SITIO,
                       'logo': {'@type': 'ImageObject', 'url': f'{SITIO}/android-chrome-512x512.png'}}},
        {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': html.unescape(_sin_tags(a))}}
            for q, a in g['faq']]},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': SITIO + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': SITIO + '/blog/'},
            {'@type': 'ListItem', 'position': 3, 'name': g['corto'], 'item': url}]},
    ]
    return pagina(g['titulo'], g['descripcion'], url, header, main, schemas)


def _sin_tags(s):
    import re
    return re.sub(r'<[^>]+>', '', s)


def indice(todas):
    url = f'{SITIO}/blog/'
    header = ('<div class="migas"><a href="/">Inicio</a> / Blog</div>\n<h1>Blog de monotributo</h1>\n'
              '<p class="bajada">Novedades y guías del monotributo, explicadas simple y con los valores vigentes. '
              'Escrito por el equipo de AltaMonotributo.</p>'
              f'\n<p class="meta">Actualizado: {ACTUALIZADO}</p>')
    items = ''.join(f'<a href="/blog/{g["slug"]}">{esc(g["h1"])}</a>' for g in todas)
    main = (f'<div class="relacionadas">{items}</div>'
            '<div class="cta"><h2>¿Todavía no sos monotributista?</h2><p>Hacemos tu alta en menos de 24 hs hábiles: '
            'elegimos tu categoría y te entregamos la constancia oficial.</p><div class="botones">'
            '<a class="btn btn-p" href="/#formulario">Darme de alta</a></div></div>')
    schemas = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Blog de monotributo', 'url': url,
                'hasPart': [{'@type': 'Article', 'headline': g['h1'], 'url': f"{SITIO}/blog/{g['slug']}"} for g in todas]}]
    return pagina('Blog de monotributo 2026 | AltaMonotributo',
                  'Notas y guías claras sobre el monotributo: categorías y cuotas 2026, factura C, recategorización, relación de dependencia y qué pasa si no pagás.',
                  url, header, main, schemas)


# Slugs que se publicaron en /guias/ antes de que la sección pasara a /blog/.
# No sacar: mantienen vivas las URLs viejas (Google, links compartidos).
VIEJAS_GUIAS = ['categorias-monotributo', 'cuanto-se-paga-monotributo', 'factura-c-monotributo',
                'monotributo-y-relacion-de-dependencia', 'que-pasa-si-no-pago-monotributo',
                'recategorizacion-monotributo']


def redireccion(destino):
    url = SITIO + destino
    return f"""<!DOCTYPE html>
<html lang="es-AR">
<head>
  <meta charset="UTF-8"/>
  <title>Se mudó al blog | AltaMonotributo</title>
  <link rel="canonical" href="{url}"/>
  <meta name="robots" content="noindex, follow"/>
  <meta http-equiv="refresh" content="0; url={destino}"/>
  <script>location.replace({json.dumps(destino)} + location.search + location.hash);</script>
</head>
<body><p>Esta página se mudó a <a href="{destino}">{url}</a>.</p></body>
</html>
"""


def escribir(ruta, texto):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with io.open(ruta, 'w', encoding='utf-8', newline='\n') as f:
        f.write(texto)


def main():
    for g in GUIAS:
        escribir(os.path.join(RAIZ, 'blog', g['slug'] + '.html'), guia(g, GUIAS))
    escribir(os.path.join(RAIZ, 'blog', 'index.html'), indice(GUIAS))
    # Redirecciones desde las URLs viejas (/guias/...), que ya estaban indexadas.
    for slug in VIEJAS_GUIAS:
        escribir(os.path.join(RAIZ, 'guias', slug + '.html'), redireccion(f'/blog/{slug}'))
    escribir(os.path.join(RAIZ, 'guias', 'index.html'), redireccion('/blog/'))
    urls = [('/', '1.0'), ('/blog/', '0.8')] + [(f"/blog/{g['slug']}", '0.8') for g in GUIAS] + \
           [('/acerca-de-nosotros', '0.5'), ('/terminos-y-condiciones', '0.2'), ('/politica-de-privacidad', '0.2')]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f'  <url><loc>{SITIO}{u}</loc><lastmod>{ACTUALIZADO_ISO}</lastmod><priority>{p}</priority></url>' for u, p in urls]
    xml.append('</urlset>')
    escribir(os.path.join(RAIZ, 'sitemap.xml'), '\n'.join(xml) + '\n')
    print(f'{len(GUIAS)} notas + índice + {len(VIEJAS_GUIAS) + 1} redirecciones + sitemap ({len(urls)} URLs)')


if __name__ == '__main__':
    main()
