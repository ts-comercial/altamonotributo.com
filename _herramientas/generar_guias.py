# Genera el blog de altamonotributo.com en /blog/ (notas y guías), las redirecciones
# desde las URLs viejas /blog/* y actualiza sitemap.xml.
# Uso: python _herramientas/generar_guias.py   (desde la raíz del repo)
# Las guías viven en _herramientas/guias_contenido.py; las notas de novedades, en _blog/<slug>.json
# (las escribe el bot de @infomonotributo al aprobarlas en el Estudio, ver bot-redes-tributo/src/sitio.js).
# GitHub Pages (Jekyll) no publica carpetas que empiezan con "_", así que esto no queda visible en el sitio.
import glob, html, io, json, os, re, sys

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
.recuadro-alta{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px 24px;background:var(--deep);color:#fff;padding:22px 24px;margin:0 0 32px;border-left:6px solid var(--lime)}
.recuadro-alta.final{margin:36px 0}
.recuadro-alta strong{display:block;font-size:20px;color:#fff;margin-bottom:4px}
.recuadro-alta p{margin:0;color:#B9CFCC;font-size:16px;max-width:520px}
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
.relacionadas .fecha{display:block;font-family:"Figtree",system-ui,sans-serif;font-weight:600;font-size:13px;letter-spacing:0;color:var(--soft);margin-bottom:4px}
.fuentes{font-size:14px;color:var(--soft)}
.aviso{font-size:14px;color:var(--muted);padding:20px 24px 36px;text-align:center;max-width:900px;margin:0 auto}
footer{background:#111C26;color:#9AA7B0;font-size:14px;padding:32px max(4vw,20px);display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
footer a{color:#C3CCD2;text-decoration:none}
footer a:hover{color:var(--lime)}
.btn-hero{display:inline-flex;align-items:center;gap:10px;margin-top:22px;background:var(--ink);color:#fff;padding:14px 20px;border-radius:4px;font-weight:700;font-size:16px;text-decoration:none}
.btn-hero:hover{background:var(--ink-2)}
.btn-hero small{font-weight:600;opacity:.75;font-size:14px}
.cta-tira{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px 20px;background:#fff;border:1px solid var(--line);border-left:4px solid var(--lime);padding:16px 18px;margin:0 0 32px}
.cta-tira p{margin:0;color:var(--ink);font-weight:600;font-size:16px}
.cta-tira p span{color:var(--muted);font-weight:400}
.cta-tira a{background:var(--ink);color:#fff!important;padding:11px 16px;border-radius:4px;font-weight:700;font-size:15px;text-decoration:none;white-space:nowrap}
.cta-medio{margin:36px 0;padding:24px 24px 22px;background:var(--aqua);color:var(--ink)}
.cta-medio strong{display:block;font-family:var(--display);font-size:26px;letter-spacing:-.025em;line-height:1.1;margin-bottom:8px}
.cta-medio p{color:var(--ink);margin:0 0 16px}
.cta-medio a{display:inline-block;background:var(--ink);color:#fff!important;padding:13px 20px;border-radius:4px;font-weight:700;text-decoration:none}
.barra-alta{position:fixed;left:0;right:0;bottom:0;z-index:300;display:flex;align-items:center;justify-content:center;gap:18px;padding:12px max(4vw,16px) calc(12px + env(safe-area-inset-bottom));background:var(--deep);color:#fff;transform:translateY(110%);transition:transform .3s ease}
.barra-alta.visible{transform:none}
.barra-alta p{margin:0;font-size:15px;color:#E3EFEC}
.barra-alta p b{color:#fff}
.barra-alta a{background:var(--lime);color:var(--ink);padding:11px 18px;border-radius:4px;font-weight:800;font-size:15px;text-decoration:none;white-space:nowrap}
body.con-barra footer{padding-bottom:90px}
@media(max-width:700px){.barra-alta{justify-content:space-between;gap:10px}.barra-alta p{font-size:13px}.barra-alta p .largo{display:none}.cta-tira a{width:100%;text-align:center}
.nav-links a:not(.btn-nav){display:none}.logo{font-size:17px}}
"""

HEAD_COMUN = """  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
  <meta name="theme-color" content="#F7F5EF">
  <!-- Microsoft Clarity (proyecto "Alta Monotributo", mismo que la portada): visitas, páginas y de dónde vienen -->
  <script type="text/javascript">
    if (window.location.protocol !== 'file:') {
      (function(c,l,a,r,i,t,y){
          c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
          t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
          y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
      })(window, document, "clarity", "script", "xpfe4klzc8");
    }
  </script>
  <script async src="https://www.googletagmanager.com/gtag/js?id=AW-18313714699"></script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag('js',new Date());gtag('config','AW-18313714699');</script>
  <script src="/js/medicion.js"></script>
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

PIE = """<div class="aviso"><strong>Aviso legal:</strong> AltaMonotributo.com es un servicio privado de asistencia. No somos ARCA ni estamos afiliados al gobierno. La información de estas guías es general: para tu caso puntual, consultá con un asesor.</div>
<footer>
  <div>© 2026 AltaMonotributo</div>
  <div style="display:flex;gap:16px;flex-wrap:wrap">
    <a href="/blog/">Blog</a>
    <a href="/acerca-de-nosotros">Nosotros</a>
    <a href="/terminos-y-condiciones">Términos y condiciones</a>
    <a href="/politica-de-privacidad">Política de privacidad</a>
  </div>
</footer>"""


PROMESA = 'Alta ante ARCA en 24 hs hábiles · $60.000, pago único'


def cta_encabezado():
    return '<a class="btn-hero" href="/#formulario" data-cta="nota-encabezado">Darme de alta en el monotributo <small>· $60.000</small> →</a>'


def cta_tira():
    return ('<div class="cta-tira"><p>¿Todavía no sos monotributista? <span>Te damos de alta en 24 hs hábiles.</span></p>'
            '<a href="/#formulario" data-cta="nota-arriba">Empezar mi alta →</a></div>')


def cta_medio():
    return ('<div class="cta-medio"><strong>¿Preferís que lo hagamos por vos?</strong>'
            '<p>Un asesor hace tu alta ante ARCA, elige la categoría correcta y te manda la constancia '
            'en menos de 24 hs hábiles. $60.000, pago único.</p>'
            '<a href="/#formulario" data-cta="nota-medio">Completar el formulario →</a></div>')


def recuadro_alta(r, donde):
    """Recuadro «Darme de alta» de una guía (campo 'recuadro'): va arriba (en lugar de la tira) y al final."""
    return (f'<div class="recuadro-alta{" final" if donde == "final" else ""}"><div><strong>{esc(r["titulo"])}</strong><p>{esc(r["texto"])}</p></div>'
            f'<a class="btn btn-p" href="/#formulario" data-cta="{r["id"]}-recuadro-{donde}">{esc(r["boton"])} →</a></div>')


def insertar_en_medio(cuerpo, bloque):
    """Mete el bloque antes del subtítulo (h2) del medio; si no hay subtítulos, después del párrafo del medio."""
    import re
    h2 = [m.start() for m in re.finditer(r'<h2[\s>]', cuerpo)]
    if len(h2) >= 2:
        i = h2[len(h2) // 2]
        return cuerpo[:i] + bloque + '\n' + cuerpo[i:]
    cierres = [m.end() for m in re.finditer(r'</p>', cuerpo)]
    if len(cierres) >= 3:
        i = cierres[len(cierres) // 2]
        return cuerpo[:i] + '\n' + bloque + cuerpo[i:]
    return cuerpo


BARRA = """<div class="barra-alta" id="barra-alta"><p><b>Alta de monotributo en 24 hs hábiles</b><span class="largo"> · ante ARCA · $60.000</span></p><a href="/#formulario" data-cta="barra-fija">Darme de alta</a></div>
<script>(function(){var b=document.getElementById('barra-alta');if(!b)return;document.body.classList.add('con-barra');
function f(){var h=document.documentElement;b.classList.toggle('visible',(h.scrollTop||document.body.scrollTop)>420);}
window.addEventListener('scroll',f,{passive:true});f();})();</script>"""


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
{BARRA}
</body>
</html>
"""


def guia(g, todas):
    url = f"{SITIO}/blog/{g['slug']}"
    migas = f'<div class="migas"><a href="/">Inicio</a> / <a href="/blog/">Blog</a> / {esc(g["corto"])}</div>'
    header = (f'{migas}\n<h1>{esc(g["h1"])}</h1>\n<p class="bajada">{esc(g["bajada"])}</p>\n'
              f'<p class="meta">Actualizado: {ACTUALIZADO} · Equipo de AltaMonotributo</p>\n{cta_encabezado()}')
    faq_html = ''.join(f'<details><summary>{esc(q)}</summary><p>{a}</p></details>' for q, a in g['faq'])
    rel = [x for x in todas if x['slug'] != g['slug']][:4]
    rel_html = ''.join(f'<a href="/blog/{x["slug"]}">{esc(x["h1"])}</a>' for x in rel)
    fuentes = ' · '.join(f'<a href="{u}" target="_blank" rel="noopener">{esc(t)}</a>' for t, u in g['fuentes'])
    wa = WA + html.escape(g['wa'].replace(' ', '%20'))
    cta = f"""<div class="cta">
  <h2>{esc(g['cta_titulo'])}</h2>
  <p>{esc(g['cta_texto'])}</p>
  <div class="botones"><a class="btn btn-p" href="/#formulario" data-cta="nota-final">Darme de alta en 24 hs</a></div>
</div>"""
    rec = g.get('recuadro')
    main = (f'<div class="respuesta">{g["respuesta"]}</div>\n{recuadro_alta(rec, "arriba") if rec else cta_tira()}\n{insertar_en_medio(g["cuerpo"], cta_medio())}\n{cta}\n'
            f'<h2>Preguntas frecuentes</h2>\n{faq_html}\n{recuadro_alta(rec, "final") if rec else ""}\n'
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


MESES = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']


def fecha_larga(iso):
    a, m, d = iso[:10].split('-')
    return f'{int(d)} de {MESES[int(m) - 1]} de {a}'


def cargar_notas():
    """Notas de _blog/*.json, la más nueva primero. Campos: slug, titulo, descripcion, fecha (AAAA-MM-DD), html."""
    notas = []
    for f in glob.glob(os.path.join(RAIZ, '_blog', '*.json')):
        if os.path.basename(f).startswith('_'):
            continue
        with io.open(f, encoding='utf-8') as fh:
            n = json.load(fh)
        if not re.fullmatch(r'[a-z0-9-]{3,90}', n.get('slug', '')) or not n.get('html') or not n.get('titulo') \
                or not re.fullmatch(r'\d{4}-\d\d-\d\d', n.get('fecha', '')):
            print(f'  ! nota inválida, la salteo: {os.path.basename(f)}')
            continue
        n.setdefault('descripcion', '')
        notas.append(n)
    return sorted(notas, key=lambda n: (n['fecha'], n['slug']), reverse=True)


CTA_NOTA = """<div class="cta">
  <h2>¿Todavía no sos monotributista?</h2>
  <p>Hacemos tu alta en el monotributo en menos de 24 hs hábiles: elegimos tu categoría y te entregamos la constancia oficial.</p>
  <div class="botones"><a class="btn btn-p" href="/#formulario" data-cta="nota-final">Darme de alta en 24 hs</a></div>
</div>"""


def nota(n, notas, guias):
    url = f"{SITIO}/blog/{n['slug']}"
    migas = '<div class="migas"><a href="/">Inicio</a> / <a href="/blog/">Blog</a> / Novedades</div>'
    header = (f'{migas}\n<h1>{esc(n["titulo"])}</h1>\n<p class="bajada">{esc(n["descripcion"])}</p>\n'
              f'<p class="meta">Publicado: {fecha_larga(n["fecha"])} · Equipo de AltaMonotributo</p>\n{cta_encabezado()}')
    otras = [(x['slug'], x['titulo']) for x in notas if x['slug'] != n['slug']][:2] + [(g['slug'], g['h1']) for g in guias]
    rel_html = ''.join(f'<a href="/blog/{s}">{esc(t)}</a>' for s, t in otras[:4])
    main = (f'{cta_tira()}\n<article>\n{insertar_en_medio(n["html"], cta_medio())}\n</article>\n{CTA_NOTA}\n'
            f'<h2>Seguí leyendo</h2>\n<div class="relacionadas">{rel_html}</div>')
    schemas = [
        {'@context': 'https://schema.org', '@type': 'NewsArticle', 'headline': n['titulo'], 'description': n['descripcion'],
         'datePublished': n['fecha'], 'dateModified': n.get('modificada', n['fecha']), 'inLanguage': 'es-AR',
         'mainEntityOfPage': url, 'image': f'{SITIO}/og-image.png',
         'author': {'@type': 'Organization', 'name': 'AltaMonotributo', 'url': SITIO},
         'publisher': {'@type': 'Organization', 'name': 'AltaMonotributo', 'url': SITIO,
                       'logo': {'@type': 'ImageObject', 'url': f'{SITIO}/android-chrome-512x512.png'}}},
        {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': SITIO + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Blog', 'item': SITIO + '/blog/'},
            {'@type': 'ListItem', 'position': 3, 'name': n['titulo'], 'item': url}]},
    ]
    return pagina(f"{n['titulo']} | AltaMonotributo", n['descripcion'], url, header, main, schemas)


def indice(todas, notas=()):
    url = f'{SITIO}/blog/'
    actualizado = fecha_larga(notas[0]['fecha']) if notas and notas[0]['fecha'] > ACTUALIZADO_ISO else ACTUALIZADO
    header = ('<div class="migas"><a href="/">Inicio</a> / Blog</div>\n<h1>Blog de monotributo</h1>\n'
              '<p class="bajada">Novedades y guías del monotributo, explicadas simple y con los valores vigentes. '
              'Escrito por el equipo de AltaMonotributo.</p>'
              f'\n<p class="meta">Actualizado: {actualizado}</p>')
    items = ''.join(f'<a href="/blog/{g["slug"]}">{esc(g["h1"])}</a>' for g in todas)
    novedades = ''.join(f'<a href="/blog/{n["slug"]}"><span class="fecha">{fecha_larga(n["fecha"])}</span>{esc(n["titulo"])}</a>' for n in notas[:30])
    main = ((f'<h2 style="margin-top:0">Novedades</h2>\n<div class="relacionadas">{novedades}</div>\n<h2>Guías</h2>\n' if notas else '') +
            f'<div class="relacionadas">{items}</div>'
            '<div class="cta"><h2>¿Todavía no sos monotributista?</h2><p>Hacemos tu alta en menos de 24 hs hábiles: '
            'elegimos tu categoría y te entregamos la constancia oficial.</p><div class="botones">'
            '<a class="btn btn-p" href="/#formulario" data-cta="blog-indice">Darme de alta</a></div></div>')
    schemas = [{'@context': 'https://schema.org', '@type': 'CollectionPage', 'name': 'Blog de monotributo', 'url': url,
                'hasPart': [{'@type': 'Article', 'headline': n['titulo'], 'url': f"{SITIO}/blog/{n['slug']}"} for n in notas[:30]] +
                           [{'@type': 'Article', 'headline': g['h1'], 'url': f"{SITIO}/blog/{g['slug']}"} for g in todas]}]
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
    reservados = {g['slug'] for g in GUIAS} | set(VIEJAS_GUIAS) | {'index'}
    notas = [n for n in cargar_notas() if n['slug'] not in reservados]
    for g in GUIAS:
        escribir(os.path.join(RAIZ, 'blog', g['slug'] + '.html'), guia(g, GUIAS))
    for n in notas:
        escribir(os.path.join(RAIZ, 'blog', n['slug'] + '.html'), nota(n, notas, GUIAS))
    escribir(os.path.join(RAIZ, 'blog', 'index.html'), indice(GUIAS, notas))
    # Lista de artículos para que el bot elija los links internos (no se publica: está en _blog/).
    arts = [{'url': f"{SITIO}/blog/{g['slug']}", 'slug': g['slug'], 'titulo': g['h1'],
             'texto': html.unescape(_sin_tags(g['respuesta'] + ' ' + g['cuerpo']))[:6000]} for g in GUIAS] + \
           [{'url': f"{SITIO}/blog/{n['slug']}", 'slug': n['slug'], 'titulo': n['titulo'],
             'texto': html.unescape(_sin_tags(n['html']))[:6000]} for n in notas]
    escribir(os.path.join(RAIZ, '_blog', '_articulos.json'), json.dumps(arts, ensure_ascii=False, indent=1) + '\n')
    # Redirecciones desde las URLs viejas (/guias/...), que ya estaban indexadas.
    for slug in VIEJAS_GUIAS:
        escribir(os.path.join(RAIZ, 'guias', slug + '.html'), redireccion(f'/blog/{slug}'))
    escribir(os.path.join(RAIZ, 'guias', 'index.html'), redireccion('/blog/'))
    urls = [('/', '1.0'), ('/blog/', '0.8')] + [(f"/blog/{g['slug']}", '0.8') for g in GUIAS] + \
           [('/acerca-de-nosotros', '0.5'), ('/terminos-y-condiciones', '0.2'), ('/politica-de-privacidad', '0.2')]
    urls = [(u, p, ACTUALIZADO_ISO) for u, p in urls] + [(f"/blog/{n['slug']}", '0.6', n['fecha']) for n in notas]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f'  <url><loc>{SITIO}{u}</loc><lastmod>{f}</lastmod><priority>{p}</priority></url>' for u, p, f in urls]
    xml.append('</urlset>')
    escribir(os.path.join(RAIZ, 'sitemap.xml'), '\n'.join(xml) + '\n')
    print(f'{len(GUIAS)} guías + {len(notas)} novedades + índice + {len(VIEJAS_GUIAS) + 1} redirecciones + sitemap ({len(urls)} URLs)')


if __name__ == '__main__':
    main()
