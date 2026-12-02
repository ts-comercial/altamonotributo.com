# AltaMonotributo — sistema de diseño

Dirección: misma familia visual que monotributolisto.com (papel cálido, títulos enormes con
cursiva de color, tira oscura con ✦, pasos numerados, formulario tranquilo con el precio
arriba), con logo, tipografías y fotos propias. Vive en el `<style>` de cada página; el blog
(/blog) lo toma de `generar_guias.py`.

## Color
| Token | Valor | Rol |
|---|---|---|
| `--paper` | #F7F5EF | fondo de página |
| `--white` | #FFFFFF | formulario, secciones claras alternadas |
| `--ink` | #14212C | texto y botón principal |
| `--ink-2` | #263947 | hover del botón |
| `--muted` | #5B6871 | texto secundario (AA sobre papel) |
| `--soft` | #8A958F | metadatos, numeración |
| `--line` | #DCDFD8 | bordes y divisores |
| `--aqua` | #10C6B7 | acento en superficies (barras, puntos, CTA final) |
| `--aqua-ink` | #067A71 | acento como texto: cursivas, links (AA) |
| `--aqua-wash` | #E8F7F4 | tarjeta de precio, opción elegida |
| `--deep` | #073F3D | sección oscura, botón fijo en celular, pantallas de pago |
| `--lime` | #C9F12B | ✦, borde superior del formulario, etiquetas sobre foto |
| `--red` | #B3372B | errores |

## Tipografía
- Títulos: Schibsted Grotesk 800 (cursiva 800 para la parte destacada), interletra −0,035em.
- Texto: Figtree 400/600/700, 16–19px, interlineado 1,5–1,7.
- Escala: h1 48–92px · h2 44–78px · título de tarjeta 22–28px · cuerpo 16–19px · etiquetas 12–13px en mayúsculas con +0,16em.

## Espacio y forma
- Secciones de 112px (80px en celular); contenido hasta 1240px; márgenes laterales `max(4vw, 24px)`.
- Esquinas de 4px en botones y campos; tarjetas rectas. Una sola sombra grande para el formulario.

## Componentes
- Botón principal tinta (`.btn`, `.btn-submit`), link subrayado (`.text-cta`), etiqueta con punto aqua (`.tag`).
- Listas numeradas con divisores finos (`.steps`, `.benefit-grid`, FAQ).
- Imágenes: fotos reales (Unsplash, licencia libre) en `img/`, recorte 4:5. Nada de ilustraciones genéricas ni emojis como íconos; íconos de línea de 1,6px.

## No tocar sin revisar
- El formulario (`#formulario`) y el `<script>` del final: CRM, Mercado Pago, conversiones de Google Ads.
- Aviso legal antes del formulario en celular, y precio visible arriba del formulario (compliance de Google Ads).
