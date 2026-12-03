# Medición de altamonotributo.com

Todo pasa por `js/medicion.js` (cargado en todas las páginas) y el `<script>` de la portada.

## Dónde llegan los datos
| Destino | Qué recibe |
|---|---|
| Google Ads (`AW-18313714699`) | eventos + conversiones `alta pagada` (con `transaction_id` = id de pago de MP) |
| GA4 | todos los eventos — se prende pegando el ID `G-…` en `GA4_ID` de `js/medicion.js` |
| Meta (dataset `2178599816032793`) | PageView en todo el sitio + eventos del formulario + `Purchase` |
| Microsoft Clarity (`xpfe4klzc8`) | grabaciones, con etiquetas `utm_source/medium/campaign` y eventos |
| CRM (`/api/lead-intake`) | cada paso del formulario con la atribución completa (ver abajo) |

## Atribución que viaja con cada lead al CRM
- Último contacto: `utm_source, utm_medium, utm_campaign, utm_term, utm_content, utm_id, gclid, gbraid, wbraid, fbclid, msclkid, ttclid, twclid, li_fat_id, referrer, landing, captured_at`.
- Primer contacto: los mismos con prefijo `ft_`.
- Además: `visitas`, `fbp`, `fbc` (para la API de conversiones de Meta), `ga_client_id`.
- Sin UTM se clasifica sola: `google / organic`, `<sitio> / social`, `<sitio> / referral`, `(direct) / (none)`.
- Vence a los 90 días sin volver. Un toque nuevo (UTM o llegada desde otro sitio) pisa el último contacto, nunca el primero.

## Eventos (mismo nombre en GA4, Ads y dataLayer)
| Evento | Cuándo |
|---|---|
| `page_view` | automático (gtag) |
| `scroll` (`percent_scrolled` 25/50/75/90) | al bajar |
| `cta_click` (`cta_texto`, `cta_ubicacion`) | clic a cualquier botón que lleva al formulario |
| `click_nota`, `nota_vista` (`nota`) | blog |
| `click_saliente` | links a otros sitios |
| `form_start` | primer clic en el formulario |
| `lead_paso1` | datos de contacto enviados |
| `lead_apto` / `lead_no_apto` | resultado del filtro |
| `wizard_completo`, `dni_duplicado` | paso 2 |
| `generate_lead`, `form_completo` | confirmó para pagar |
| `begin_checkout` (`via` dinamico/respaldo) | sale a Mercado Pago |
| `purchase` (`transaction_id`, `value`) | vuelve de MP con pago aprobado |

## Convención de UTM (obligatoria en todo link que saquemos afuera)
Todo en minúsculas, sin espacios ni acentos, guiones medios.

| Parámetro | Valores |
|---|---|
| `utm_source` | `google`, `meta`, `x`, `linkedin`, `instagram`, `whatsapp`, `email`, `tribu`, `youtube`, `tiktok` |
| `utm_medium` | `cpc` (pauta de búsqueda), `paid-social` (pauta en redes), `social` (orgánico en redes), `email`, `chat`, `referral`, `video` |
| `utm_campaign` | `<marca>-<objetivo>-<aaaamm>`: `alta-busqueda-202612`, `infomonotributo`, `recuperacion` |
| `utm_content` | pieza o variante: `nota-<slug>`, `anuncio-a`, `carrusel-3` |
| `utm_term` | palabra clave (Google Ads lo completa con `{keyword}`) |

Ejemplos:
- Bot de @infomonotributo en X: `?utm_source=x&utm_medium=social&utm_campaign=infomonotributo&utm_content=nota-<slug>`
- Canal de WhatsApp: `?utm_source=whatsapp&utm_medium=chat&utm_campaign=infomonotributo&utm_content=nota-<slug>`
- Google Ads (plantilla de seguimiento a nivel cuenta): `{lpurl}?utm_source=google&utm_medium=cpc&utm_campaign={_campaign}&utm_term={keyword}&utm_content={creative}` (el gclid lo agrega Ads solo).
- Meta Ads (parámetros de URL): `utm_source=meta&utm_medium=paid-social&utm_campaign={{campaign.name}}&utm_content={{ad.name}}`
- Links internos del sitio: **nunca** llevan UTM (pisarían el origen real).

## Probar sin ensuciar
En `localhost` o abriendo el archivo, nada sale a Ads, Meta ni GA4: los eventos se ven en la consola como `[medición]`.
