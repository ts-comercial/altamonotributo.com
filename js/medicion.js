/* ═══ AltaMonotributo — medición común a todo el sitio ═══
   Se carga en <head> de TODAS las páginas (portada, blog, Nosotros, legales), después
   del snippet de gtag. Hace cuatro cosas:
     1. Atribución: guarda primer y último contacto (UTM, ids de clic, referrer, página
        de entrada) en localStorage 'am_atrib', con vencimiento a los 90 días.
     2. Píxel de Meta y GA4 en todas las páginas (GA4 se prende al cargar GA4_ID).
     3. AM.medir(evento, params): un solo punto que manda el evento a GA4/Ads (gtag),
        a dataLayer (por si se suma GTM) y a Clarity. Nombres de evento: ver
        _herramientas/MEDICION.md.
     4. Eventos automáticos: clics a CTA, links salientes, scroll 25/50/75/90.
   En localhost / file:// no manda nada a Meta, Ads ni GA4 (solo dataLayer y consola). */
(function () {
  'use strict';
  var GA4_ID = 'G-JCSZP8JD22';                       // ← pegar acá el ID de medición de GA4 (G-XXXXXXX)
  var META_PIXEL = '2178599816032793';     // dataset "Alta Monotributo Web"
  var VENCE_DIAS = 90;
  var CLAVE = 'am_atrib';
  var PARAMS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'utm_id',
                'gclid', 'gbraid', 'wbraid', 'fbclid', 'msclkid', 'ttclid', 'twclid', 'li_fat_id'];
  var DOMINIO = 'altamonotributo.com';

  var prueba = location.protocol === 'file:' || /^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname);
  window.dataLayer = window.dataLayer || [];
  if (typeof window.gtag !== 'function') window.gtag = function () { window.dataLayer.push(arguments); };

  function leer() { try { return JSON.parse(localStorage.getItem(CLAVE) || 'null'); } catch (e) { return null; } }
  function guardar(v) { try { localStorage.setItem(CLAVE, JSON.stringify(v)); } catch (e) {} }
  function ahora() { return new Date().toISOString(); }

  /* Origen sin UTM: clasifica el referrer como hace GA (orgánico, social, referido, directo). */
  function canalDeReferrer(ref) {
    if (!ref) return { utm_source: '(direct)', utm_medium: '(none)' };
    var h = '';
    try { h = new URL(ref).hostname.replace(/^www\./, ''); } catch (e) { return { utm_source: '(direct)', utm_medium: '(none)' }; }
    if (/(^|\.)google\.|bing\.com$|duckduckgo\.com$|yahoo\.|ecosia\.org$/.test(h)) return { utm_source: h.split('.')[0] === 'google' ? 'google' : h, utm_medium: 'organic' };
    if (/(^|\.)(facebook|instagram|t|x|twitter|linkedin|lnkd|youtube|tiktok|whatsapp|wa)\.(com|co|me|in)$|l\.facebook\.com$|lm\.facebook\.com$/.test(h)) return { utm_source: h, utm_medium: 'social' };
    return { utm_source: h, utm_medium: 'referral' };
  }

  /* 1) Atribución */
  var atrib = (function capturar() {
    var q = new URLSearchParams(location.search);
    var ref = document.referrer || '';
    var interno = false;
    try {
      var hRef = new URL(ref).hostname.replace(/^www\./, '');
      interno = !!ref && (hRef === DOMINIO || hRef === location.hostname.replace(/^www\./, ''));
    } catch (e) {}
    var toque = {}, hayParams = false;
    PARAMS.forEach(function (k) { var v = q.get(k); if (v) { toque[k] = v.slice(0, 200); hayParams = true; } });
    var a = leer();
    if (a && a.vence && Date.parse(a.vence) < Date.now()) a = null;   // atribución vieja: se descarta
    var nuevoToque = hayParams || (!interno && ref);                    // campaña o llegada desde otro sitio
    if (!a || nuevoToque) {
      if (!hayParams) { var c = canalDeReferrer(interno ? '' : ref); toque.utm_source = c.utm_source; toque.utm_medium = c.utm_medium; }
      toque.referrer = interno ? '' : ref.slice(0, 300);
      toque.landing = (location.origin + location.pathname).slice(0, 300);
      toque.ts = ahora();
      a = a || { primer: toque };
      a.ultimo = toque;
      a.visitas = (a.visitas || 0);
    }
    a.visitas = (a.visitas || 0) + (sessionStorage.getItem('am_sesion') ? 0 : 1);
    try { sessionStorage.setItem('am_sesion', '1'); } catch (e) {}
    a.vence = new Date(Date.now() + VENCE_DIAS * 864e5).toISOString();
    guardar(a);
    return a;
  })();

  /* Datos planos para mandar al CRM con cada lead: último contacto con nombres sin prefijo
     (compatibles con lo que el CRM ya lee) y primer contacto con prefijo ft_. */
  function datosAtribucion() {
    var a = leer() || atrib || {};
    var out = {}, u = a.ultimo || {}, p = a.primer || {};
    Object.keys(u).forEach(function (k) { out[k === 'ts' ? 'captured_at' : k] = u[k]; });
    Object.keys(p).forEach(function (k) { out['ft_' + k] = p[k]; });
    out.visitas = a.visitas || 1;
    var fbp = (document.cookie.match(/(?:^|; )_fbp=([^;]+)/) || [])[1];
    var fbc = (document.cookie.match(/(?:^|; )_fbc=([^;]+)/) || [])[1];
    if (!fbc && u.fbclid) fbc = 'fb.1.' + Date.parse(u.ts || ahora()) + '.' + u.fbclid;
    if (fbp) out.fbp = fbp;
    if (fbc) out.fbc = fbc;
    var ga = (document.cookie.match(/(?:^|; )_ga=GA\d\.\d\.(\d+\.\d+)/) || [])[1];
    if (ga) out.ga_client_id = ga;
    return out;
  }

  /* 2) Píxel de Meta (si la página no lo cargó) y GA4 */
  if (!prueba) {
    if (!window.fbq) {
      !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
        if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = '2.0'; n.queue = []; t = b.createElement(e); t.async = !0;
        t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
      fbq('set', 'autoConfig', false, META_PIXEL);
      fbq('init', META_PIXEL);
      fbq('track', 'PageView');
    }
    if (GA4_ID) {
      var s = document.createElement('script'); s.async = true; s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA4_ID;
      document.head.appendChild(s);
      gtag('config', GA4_ID, {
        campaign_source: (atrib.ultimo || {}).utm_source, campaign_medium: (atrib.ultimo || {}).utm_medium
      });
    }
  }

  /* 3) Un solo punto para medir */
  function seccion() { var p = location.pathname; return p === '/' || p === '/index.html' ? 'portada' : p.indexOf('/blog') === 0 ? 'blog' : p.replace(/^\/|\.html$/g, '') || 'portada'; }
  function medir(evento, params) {
    params = params || {};
    params.seccion = params.seccion || seccion();
    window.dataLayer.push(Object.assign({ event: evento }, params));
    if (prueba) { try { console.debug('[medición]', evento, params); } catch (e) {} return; }
    try { gtag('event', evento, params); } catch (e) {}
    try { if (typeof window.clarity === 'function') { window.clarity('event', evento); } } catch (e) {}
  }
  function medirMeta(evento, params, estandar) {
    if (prueba || typeof window.fbq !== 'function') return;
    try { fbq(estandar ? 'track' : 'trackCustom', evento, params || {}); } catch (e) {}
  }

  /* Clarity: etiquetas de la sesión para filtrar grabaciones por origen */
  function etiquetarClarity() {
    if (typeof window.clarity !== 'function') return;
    var u = atrib.ultimo || {};
    ['utm_source', 'utm_medium', 'utm_campaign'].forEach(function (k) { if (u[k]) window.clarity('set', k, u[k]); });
    window.clarity('set', 'seccion', seccion());
  }

  /* 4) Eventos automáticos */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]');
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var texto = (a.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 60);
    if (/#formulario$/.test(href)) {
      medir('cta_click', { cta_texto: texto, cta_ubicacion: a.getAttribute('data-cta') || (a.closest('nav') ? 'nav' : a.closest('footer') ? 'pie' : (a.closest('section,header,.final,.cta,div[id]') || {}).id || seccion()) });
      return;
    }
    if (/^https?:\/\//.test(href) && href.indexOf(DOMINIO) === -1 && href.indexOf(location.host) === -1) {
      medir('click_saliente', { link_url: href.slice(0, 200), link_texto: texto });
    } else if (/^\/blog\/./.test(href) || (seccion() === 'blog' && /^\/blog\//.test(href))) {
      medir('click_nota', { link_url: href, link_texto: texto });
    }
  }, true);

  var marcas = [25, 50, 75, 90], hechas = {};
  window.addEventListener('scroll', function () {
    var h = document.documentElement, total = h.scrollHeight - h.clientHeight;
    if (total <= 0) return;
    var pct = Math.round((h.scrollTop || document.body.scrollTop) / total * 100);
    marcas.forEach(function (m) { if (pct >= m && !hechas[m]) { hechas[m] = 1; medir('scroll', { percent_scrolled: m }); } });
  }, { passive: true });

  window.AM = { medir: medir, medirMeta: medirMeta, atribucion: datosAtribucion, esPrueba: prueba };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', etiquetarClarity); else etiquetarClarity();
  setTimeout(etiquetarClarity, 3000);
  if (seccion() === 'blog' && /\/blog\/./.test(location.pathname)) medir('nota_vista', { nota: location.pathname.replace('/blog/', '') });
})();
