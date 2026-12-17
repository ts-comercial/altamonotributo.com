# Contenido de las guías. Datos verificados el 9/10/2026 en fuentes oficiales
# (tabla de ARCA "Valores de aplicación desde el 1/08/2026"). Cuando ARCA publique
# la tabla nueva (febrero 2027), actualizar CATEGORIAS, ACTUALIZADO y regenerar.

ACTUALIZADO = 'octubre de 2026'
ACTUALIZADO_ISO = '2026-10-09'
VIGENCIA = 'valores vigentes desde el 1 de agosto de 2026'

ARCA_CATEGORIAS = ('ARCA — Categorías y montos', 'https://www.afip.gob.ar/monotributo/categorias.asp')

# Cat, ingresos brutos anuales, superficie, energía, alquileres, imp. integrado (serv/venta), SIPA, obra social, total (serv/venta)
CATEGORIAS = [
    ('A', '12.009.410,45', '30 m²', '3.330 kW', '2.792.886,15', '5.585,77', '5.585,77', '18.246,86', '25.694,55', '49.527,18', '49.527,18'),
    ('B', '17.595.182,74', '45 m²', '5.000 kW', '2.792.886,15', '10.612,98', '10.612,98', '20.071,55', '25.694,55', '56.379,08', '56.379,08'),
    ('C', '24.670.494,31', '60 m²', '6.700 kW', '3.816.944,41', '18.246,86', '16.757,32', '22.078,71', '25.694,55', '66.020,12', '64.530,58'),
    ('D', '30.628.651,43', '85 m²', '10.000 kW', '3.816.944,41', '29.790,79', '27.742,67', '24.286,58', '30.535,56', '84.612,93', '82.564,81'),
    ('E', '36.028.231,33', '110 m²', '13.000 kW', '4.841.002,66', '55.857,73', '44.313,79', '26.715,24', '37.238,48', '119.811,45', '108.267,51'),
    ('F', '45.151.659,41', '150 m²', '16.500 kW', '4.841.002,66', '78.573,20', '57.719,64', '29.386,76', '42.824,25', '150.784,21', '129.930,65'),
    ('G', '53.995.798,87', '200 m²', '20.000 kW', '5.771.964,69', '142.995,76', '71.497,87', '41.141,46', '46.175,72', '230.312,94', '158.815,05'),
    ('H', '81.924.660,37', '200 m²', '20.000 kW', '8.378.658,45', '409.623,31', '204.811,64', '57.598,04', '55.485,33', '522.706,68', '317.895,01'),
    ('I', '91.699.761,90', '200 m²', '20.000 kW', '8.378.658,45', '814.591,79', '325.836,71', '80.637,26', '68.518,81', '963.747,86', '474.992,78'),
    ('J', '105.012.519,20', '200 m²', '20.000 kW', '8.378.658,45', '977.510,14', '391.004,07', '112.892,16', '76.897,46', '1.167.299,76', '580.793,69'),
    ('K', '126.610.838,75', '200 m²', '20.000 kW', '8.378.658,45', '1.368.514,20', '456.171,40', '158.049,02', '87.882,82', '1.614.446,04', '702.103,24'),
]


def tabla_topes():
    filas = ''.join(f'<tr><td><strong>{c[0]}</strong></td><td>${c[1]}</td><td>${c[9]}</td><td>${c[10]}</td></tr>' for c in CATEGORIAS)
    return ('<div class="tabla"><table><thead><tr><th>Categoría</th><th>Facturación anual máxima</th>'
            '<th>Cuota mensual servicios</th><th>Cuota mensual venta de cosas</th></tr></thead>'
            f'<tbody>{filas}</tbody></table></div>'
            f'<p class="nota">Fuente: ARCA, {VIGENCIA}. La cuota incluye impuesto integrado, aporte jubilatorio (SIPA) y obra social.</p>')


def tabla_parametros():
    filas = ''.join(f'<tr><td><strong>{c[0]}</strong></td><td>${c[1]}</td><td>Hasta {c[2]}</td><td>Hasta {c[3]}</td><td>${c[4]}</td></tr>' for c in CATEGORIAS)
    return ('<div class="tabla"><table><thead><tr><th>Cat.</th><th>Ingresos brutos anuales</th><th>Superficie</th>'
            f'<th>Energía anual</th><th>Alquileres anuales</th></tr></thead><tbody>{filas}</tbody></table></div>'
            f'<p class="nota">Fuente: ARCA, {VIGENCIA}. La superficie no se considera en localidades de menos de 40.000 habitantes (salvo excepciones).</p>')


def tabla_componentes():
    filas = ''.join(f'<tr><td><strong>{c[0]}</strong></td><td>${c[5]}</td><td>${c[6]}</td><td>${c[7]}</td><td>${c[8]}</td></tr>' for c in CATEGORIAS)
    return ('<div class="tabla"><table><thead><tr><th>Cat.</th><th>Impuesto integrado (servicios)</th>'
            '<th>Impuesto integrado (venta)</th><th>Jubilación (SIPA)</th><th>Obra social</th></tr></thead>'
            f'<tbody>{filas}</tbody></table></div><p class="nota">Fuente: ARCA, {VIGENCIA}. Importes mensuales.</p>')


GUIAS = [
    {
        'slug': 'categorias-monotributo',
        'corto': 'Categorías del monotributo',
        'titulo': 'Categorías del Monotributo 2026: topes y cuotas | AltaMonotributo',
        'descripcion': 'Tabla de categorías del monotributo de la A a la K con los topes de facturación y las cuotas vigentes desde agosto de 2026. Qué define tu categoría y cómo elegir la correcta.',
        'h1': 'Categorías del monotributo 2026: topes de facturación y cuotas',
        'bajada': 'La tabla completa de la A a la K con los valores vigentes desde agosto de 2026, y cómo saber en qué categoría te corresponde estar.',
        'respuesta': '<strong>El monotributo tiene 11 categorías, de la A a la K.</strong> Tu categoría depende principalmente de cuánto facturás en los últimos 12 meses: con los '
                     'valores vigentes desde agosto de 2026, la categoría A llega hasta <strong>$12.009.410,45</strong> anuales y la K hasta <strong>$126.610.838,75</strong>. '
                     'También cuentan la superficie del local, la energía que consumís y el alquiler que pagás: quedás en la categoría más alta que te marque cualquiera de esos parámetros.',
        'cuerpo': f"""<h2>Tabla de categorías y cuotas 2026</h2>
<p>Estos son los topes de facturación anual y la cuota mensual que pagás en cada categoría:</p>
{tabla_topes()}
<h2>¿Qué define tu categoría?</h2>
<p>ARCA mira cuatro parámetros. Te corresponde la categoría más alta que resulte de cualquiera de ellos:</p>
<ol>
<li><strong>Ingresos brutos de los últimos 12 meses</strong>: es el parámetro principal. Se cuenta lo que facturaste por tu actividad independiente.</li>
<li><strong>Superficie afectada a la actividad</strong>: si tenés local, oficina o depósito.</li>
<li><strong>Energía eléctrica consumida</strong> en el año en ese lugar.</li>
<li><strong>Alquileres devengados</strong> en el año por ese lugar.</li>
</ol>
{tabla_parametros()}
<h2>Cómo elegir la categoría correcta</h2>
<p>Si recién empezás, la categoría se define con lo que estimás facturar en los próximos 12 meses. Elegir una categoría más baja de la que corresponde puede generar diferencias, intereses y una recategorización de oficio por parte de ARCA; elegir una más alta te hace pagar de más todos los meses.</p>
<p>Después del alta, la categoría se revisa dos veces por año en la <a href="/blog/recategorizacion-monotributo">recategorización</a>. Si superás el tope de la categoría K, quedás excluido del monotributo y pasás al régimen general.</p>
<h2>Servicios o venta de cosas muebles</h2>
<p>Desde la categoría C, la cuota es distinta según si prestás servicios o vendés productos: el componente impositivo es más alto para servicios. Si hacés las dos cosas, consultá con un asesor cuál te corresponde.</p>""",
        'faq': [
            ('¿Cuál es el tope de la categoría A en 2026?', 'Con los valores vigentes desde el 1 de agosto de 2026, el tope de ingresos brutos anuales de la categoría A es de $12.009.410,45.'),
            ('¿Cuántas categorías tiene el monotributo?', 'Once, de la A a la K. La A es la de menor facturación y cuota; la K, la más alta.'),
            ('¿Qué pasa si facturo más que el tope de la categoría K?', 'Quedás excluido del monotributo y tenés que pasar al régimen general (IVA y Ganancias). Antes de llegar a ese punto conviene revisarlo con un asesor.'),
            ('¿Cada cuánto se actualizan los valores?', 'Los montos se actualizan dos veces por año. La tabla de esta guía corresponde a los valores vigentes desde agosto de 2026.'),
        ],
        # Recuadro «Darme de alta» arriba y al final (plan del 16/12/2026: es la nota más vista del blog).
        'recuadro': {'id': 'categorias', 'titulo': '¿Te querés dar de alta en el monotributo?',
                     'texto': 'Hacemos tu alta ante ARCA con la categoría que te corresponde. Constancia en 24 hs hábiles, $60.000 pago único.',
                     'boton': 'Darme de alta'},
        'cta_titulo': '¿No sabés qué categoría te toca?',
        'cta_texto': 'Hacemos tu alta y elegimos la categoría correcta según tu actividad e ingresos. Constancia oficial en menos de 24 hs hábiles.',
        'wa': 'Hola, quiero saber qué categoría de monotributo me corresponde',
        'fuentes': [ARCA_CATEGORIAS],
    },
    {
        'slug': 'cuanto-se-paga-monotributo',
        'corto': 'Cuánto se paga de monotributo',
        'titulo': '¿Cuánto se paga de monotributo en 2026? | AltaMonotributo',
        'descripcion': 'Cuánto se paga de monotributo por mes en 2026: cuota de cada categoría desde $49.527,18, qué incluye (impuesto, jubilación y obra social), cuándo vence y cómo pagarlo.',
        'h1': '¿Cuánto se paga de monotributo en 2026?',
        'bajada': 'La cuota mensual de cada categoría, qué estás pagando en cada componente y cuándo vence.',
        'respuesta': '<strong>Con los valores vigentes desde agosto de 2026, la cuota mensual del monotributo va de $49.527,18 (categoría A) a $1.614.446,04 (categoría K, servicios).</strong> '
                     'La cuota incluye tres cosas: el impuesto integrado, el aporte jubilatorio (SIPA) y la obra social. Se paga todos los meses y vence el día 20.',
        'cuerpo': f"""<h2>Cuota mensual por categoría</h2>
{tabla_topes()}
<h2>Qué incluye la cuota</h2>
<p>La cuota del monotributo reemplaza varios impuestos y aportes que de otra forma pagarías por separado:</p>
<ul>
<li><strong>Impuesto integrado</strong>: reemplaza al IVA y a Ganancias por tu actividad.</li>
<li><strong>Aporte jubilatorio (SIPA)</strong>: cada mes pago suma para tu jubilación.</li>
<li><strong>Obra social</strong>: te da cobertura médica (y podés sumar a tu grupo familiar pagando un adicional).</li>
</ul>
{tabla_componentes()}
<h2>Casos en los que pagás menos</h2>
<p>Si además trabajás <a href="/blog/monotributo-y-relacion-de-dependencia">en relación de dependencia</a>, tu empleador ya hace los aportes de jubilación y obra social, así que en el monotributo no elegís obra social. Los jubilados tampoco pagan el componente de obra social. Cada caso tiene sus reglas: conviene revisarlo con un asesor antes de inscribirte.</p>
<h2>Cuándo vence y cómo se paga</h2>
<p>La cuota vence el <strong>20 de cada mes</strong>. Se puede pagar con un VEP desde home banking, con débito automático en cuenta o tarjeta, o con los medios de pago habilitados por ARCA. Si no la pagás a tiempo se generan intereses: mirá <a href="/blog/que-pasa-si-no-pago-monotributo">qué pasa si no pagás el monotributo</a>.</p>""",
        'faq': [
            ('¿Cuánto se paga de monotributo en la categoría A?', 'Con los valores vigentes desde agosto de 2026, la cuota mensual de la categoría A es de $49.527,18, tanto para servicios como para venta de cosas muebles.'),
            ('¿Cuándo vence el monotributo?', 'La cuota vence el día 20 de cada mes.'),
            ('¿La cuota del monotributo incluye obra social?', 'Sí. La cuota incluye el impuesto integrado, el aporte jubilatorio y la obra social. Si trabajás en relación de dependencia, la obra social te la da tu empleador.'),
            ('¿El precio del alta incluye la cuota mensual?', 'No. La cuota mensual se paga directamente a ARCA. El servicio de alta de AltaMonotributo es un honorario único por hacer el trámite por vos.'),
        ],
        'cta_titulo': 'Empezá a facturar este mes',
        'cta_texto': 'Hacemos tu alta en el monotributo con la categoría correcta para que no pagues de más. Menos de 24 hs hábiles.',
        'wa': 'Hola, quiero saber cuánto voy a pagar de monotributo',
        'fuentes': [ARCA_CATEGORIAS],
    },
    {
        'slug': 'factura-c-monotributo',
        'corto': 'Cómo hacer una factura C',
        'titulo': 'Cómo hacer una factura C: paso a paso (2026) | AltaMonotributo',
        'descripcion': 'Guía paso a paso para hacer una factura C en ARCA: punto de venta, Comprobantes en línea y la app Facturador. Qué necesitás y errores comunes.',
        'h1': 'Cómo hacer una factura C como monotributista, paso a paso',
        'bajada': 'Qué necesitás, cómo dar de alta el punto de venta y cómo emitir la factura en ARCA o desde el celular.',
        'respuesta': '<strong>Los monotributistas emiten factura C.</strong> Para hacerla necesitás tu CUIT, Clave Fiscal nivel 3 y un punto de venta habilitado. '
                     'Se emite gratis desde el servicio <strong>Comprobantes en línea</strong> de ARCA, o desde la app <strong>Facturador</strong> en el celular.',
        'cuerpo': """<h2>Qué necesitás antes de facturar</h2>
<ul>
<li>Estar inscripto en el monotributo (si todavía no lo estás, <a href="/#formulario">te damos de alta</a>).</li>
<li>CUIT y Clave Fiscal nivel 3 o superior.</li>
<li>Los servicios <em>Comprobantes en línea</em> y <em>Administración de puntos de venta y domicilios</em> habilitados en tu Clave Fiscal.</li>
</ul>
<h2>Paso 1: dar de alta el punto de venta</h2>
<p>Si no tenés un punto de venta, ARCA puede crearlo de oficio en Comprobantes en línea con la opción "Factura en línea - Monotributo", asociado a tu domicilio fiscal. Para hacerlo vos, entrá al servicio <strong>Administración de puntos de venta y domicilios</strong>, elegí la opción de alta, cargá un número (por ejemplo 0002) y seleccioná "Factura en línea - Monotributo".</p>
<h2>Paso 2: configurar tus datos</h2>
<p>Entrá a <strong>Comprobantes en línea</strong>, elegí tu nombre y completá los <em>Datos adicionales del comprobante</em> (por ejemplo, la condición frente al IVA y el domicilio comercial). Se hace una sola vez.</p>
<h2>Paso 3: generar la factura C</h2>
<ol>
<li>En Comprobantes en línea, elegí <strong>Generar comprobantes</strong>, tu punto de venta y el tipo <strong>Factura C</strong>.</li>
<li>Completá la fecha y el concepto: productos, servicios o ambos. Si son servicios, indicá el período facturado y el vencimiento del pago.</li>
<li>Cargá los datos del receptor: si es consumidor final podés no identificarlo (según el monto); si es una empresa, su CUIT y su condición frente al IVA.</li>
<li>Agregá el detalle (descripción, cantidad y precio) y confirmá. ARCA asigna un CAE y la factura queda emitida.</li>
<li>Descargá el PDF para mandarlo. Siempre podés volver a buscarla en la opción de consultas.</li>
</ol>
<h2>Facturar desde el celular</h2>
<p>ARCA tiene la app <strong>Facturador</strong>, para emitir tiques y notas de crédito C a consumidores finales desde el celular o la computadora, si cumplís los requisitos. Si no, usás Comprobantes en línea desde el navegador del celular.</p>
<h2>Errores comunes</h2>
<ul>
<li><strong>Facturar más que el tope de tu categoría</strong>: antes de emitir, revisá cuánto llevás facturado en los últimos 12 meses (mirá las <a href="/blog/categorias-monotributo">categorías</a>).</li>
<li><strong>Equivocarse en el tipo de comprobante o en el receptor</strong>: no se borra, se corrige con una nota de crédito C.</li>
<li><strong>Olvidarse del período en servicios</strong>: las fechas del servicio son obligatorias.</li>
</ul>""",
        'faq': [
            ('¿Qué tipo de factura hace un monotributista?', 'Factura C. Las facturas A y B son para responsables inscriptos en IVA.'),
            ('¿Tiene costo hacer una factura en ARCA?', 'No. Emitir comprobantes desde Comprobantes en línea o desde el Facturador de ARCA es gratuito.'),
            ('¿Cómo anulo una factura C mal hecha?', 'Las facturas electrónicas no se anulan: se emite una nota de crédito C por el mismo importe que la factura equivocada.'),
            ('¿Puedo facturar sin estar inscripto en el monotributo?', 'No. Para emitir facturas a tu nombre tenés que estar inscripto en algún régimen; el monotributo es el más simple para empezar.'),
        ],
        'cta_titulo': '¿Todavía no podés facturar?',
        'cta_texto': 'Te damos de alta en el monotributo y te dejamos listo para emitir tu primera factura C. Menos de 24 hs hábiles.',
        'wa': 'Hola, quiero darme de alta para poder facturar',
        'fuentes': [('ARCA — Facturación del monotributo', 'https://www.afip.gob.ar/monotributo/ayuda/facturacion.asp'),
                    ('Argentina.gob.ar — Emitir factura electrónica', 'https://www.argentina.gob.ar/emitir-factura-electronica-para-monotributistas'),
                    ('ARCA — Facturador', 'https://www.arca.gob.ar/facturador/caracteristicas-y-funciones/que-es.asp')],
    },
    {
        'slug': 'monotributo-y-relacion-de-dependencia',
        'corto': 'Monotributo y relación de dependencia',
        'titulo': 'Monotributo y relación de dependencia: ¿se puede? | AltaMonotributo',
        'descripcion': 'Sí, podés ser monotributista y empleado a la vez. Qué pagás, qué declarás al inscribirte, por qué no elegís obra social y qué ingresos cuentan para la categoría.',
        'h1': '¿Puedo tener monotributo y trabajar en relación de dependencia?',
        'bajada': 'Sí, y es muy común. Te explicamos qué pagás, qué tenés que declarar y qué ingresos cuentan para tu categoría.',
        'respuesta': '<strong>Sí, podés.</strong> Ser monotributista por una actividad independiente es compatible con tener un empleo en relación de dependencia. '
                     'Al inscribirte declarás el CUIT de tu empleador y la fecha de inicio del empleo, y <strong>no elegís obra social</strong> en el monotributo porque te la da tu empleador. '
                     'Tu sueldo no cuenta para la categoría: solo cuenta lo que facturás por tu actividad independiente.',
        'cuerpo': """<h2>Qué pagás si sos empleado y monotributista</h2>
<p>Tu empleador ya hace los aportes de jubilación y obra social por tu sueldo. Por eso, según el caso, en el monotributo no pagás de nuevo esos componentes: la obra social no la elegís en el monotributo, y el aporte jubilatorio depende de si el monotributo es tu única fuente de ingresos o si también trabajás en relación de dependencia. El impuesto integrado se paga siempre.</p>
<h2>Qué declarás al inscribirte</h2>
<p>En el alta elegís la opción de trabajador en relación de dependencia e informás:</p>
<ul>
<li>El <strong>CUIT de tu empleador</strong>.</li>
<li>La <strong>fecha en que empezaste</strong> a trabajar.</li>
</ul>
<p>Si cambiás de trabajo o dejás de ser empleado, hay que actualizarlo, porque cambia lo que pagás.</p>
<h2>Qué ingresos cuentan para la categoría</h2>
<p>La <a href="/blog/categorias-monotributo">categoría</a> se calcula solo con lo que facturás por tu actividad independiente. El sueldo no se suma.</p>
<h2>Casos para revisar con un asesor</h2>
<ul>
<li>Si facturás servicios a la misma empresa que te paga el sueldo.</li>
<li>Si querés inscribirte en el monotributo social o promovido: tienen requisitos distintos.</li>
<li>Si tenés más de un empleo o trabajás en el exterior.</li>
</ul>""",
        'faq': [
            ('¿Pago obra social dos veces si soy empleado y monotributista?', 'No. Si trabajás en relación de dependencia, la obra social te la da tu empleador y en el monotributo no elegís una.'),
            ('¿Mi sueldo cuenta para el tope del monotributo?', 'No. Para la categoría solo cuentan los ingresos de tu actividad independiente.'),
            ('¿Qué datos del empleo tengo que informar?', 'El CUIT de tu empleador y la fecha en que empezaste a trabajar.'),
        ],
        'cta_titulo': 'Te damos de alta aunque tengas un empleo',
        'cta_texto': 'Nos encargamos del alta, elegimos tu categoría y configuramos bien los aportes para que no pagues de más.',
        'wa': 'Hola, trabajo en relación de dependencia y quiero darme de alta en el monotributo',
        'fuentes': [('ARCA — Jubilación y obra social', 'https://www.afip.gob.ar/monotributo/ayuda/jubilacion.asp')],
    },
    {
        'slug': 'recategorizacion-monotributo',
        'corto': 'Recategorización',
        'titulo': 'Recategorización del monotributo 2026: cuándo y cómo | AltaMonotributo',
        'descripcion': 'Qué es la recategorización del monotributo, cuándo se hace (febrero y agosto), quién está obligado, cómo calcular tu categoría y qué pasa si no te recategorizás.',
        'h1': 'Recategorización del monotributo: cuándo es y cómo hacerla',
        'bajada': 'Dos veces por año tenés que revisar si tu categoría sigue siendo la correcta. Te contamos cuándo, cómo y qué pasa si no lo hacés.',
        'respuesta': '<strong>La recategorización es la revisión semestral de tu categoría.</strong> En 2026 se hizo en dos ventanas: hasta el <strong>5 de febrero</strong> y hasta el <strong>5 de agosto</strong>. '
                     'Se calcula con tus ingresos, superficie, energía y alquileres de los últimos 12 meses. Si tus parámetros te cambian de categoría, tenés que recategorizarte; si no, ARCA puede hacerlo de oficio.',
        'cuerpo': """<h2>Cuándo se hace</h2>
<p>La recategorización es dos veces por año. En 2026, el plazo venció el <strong>5 de febrero</strong> y el <strong>5 de agosto</strong>; después de cada ventana, ARCA puede recategorizar de oficio a quienes no lo hicieron. La próxima ventana corresponde a principios de 2027: confirmá la fecha exacta en ARCA cuando se publique.</p>
<h2>Quién tiene que recategorizarse</h2>
<ul>
<li>Quienes, con los últimos 12 meses, quedan en una categoría distinta de la que tienen.</li>
<li>No tienen que hacerlo quienes llevan menos de seis meses en el régimen, ni quienes siguen dentro de los parámetros de su categoría actual.</li>
</ul>
<h2>Cómo calcular tu nueva categoría</h2>
<ol>
<li>Sumá lo que facturaste en los últimos 12 meses.</li>
<li>Revisá superficie, energía y alquileres si tenés local.</li>
<li>Buscá en la <a href="/blog/categorias-monotributo">tabla de categorías</a> la categoría más alta que te marque cualquiera de esos parámetros.</li>
<li>Si cambia, hacé el trámite en el Portal Monotributo con tu Clave Fiscal, dentro del plazo.</li>
</ol>
<h2>Qué pasa si no te recategorizás</h2>
<p>Si te correspondía subir y no lo hiciste, ARCA puede recategorizarte de oficio, cobrarte la diferencia con intereses y aplicar sanciones. Si te correspondía bajar y no lo hiciste, simplemente seguís pagando de más hasta la próxima ventana. Y si superaste el tope de la categoría más alta, ya no es una recategorización: es una exclusión del régimen.</p>""",
        'faq': [
            ('¿Cuándo es la recategorización del monotributo?', 'Dos veces por año. En 2026 los plazos vencieron el 5 de febrero y el 5 de agosto. La próxima es a principios de 2027.'),
            ('¿Qué período se toma para recategorizarme?', 'Los últimos 12 meses anteriores a la recategorización: ingresos, superficie, energía y alquileres.'),
            ('¿Tengo que recategorizarme si sigo en la misma categoría?', 'No. Solo si tus parámetros te llevan a una categoría distinta.'),
            ('¿Qué pasa si no me recategorizo?', 'ARCA puede recategorizarte de oficio, cobrarte la diferencia con intereses y aplicar sanciones.'),
        ],
        'cta_titulo': '¿Querés que te recategoricemos?',
        'cta_texto': 'Revisamos tus ingresos, te decimos qué categoría te toca y hacemos el trámite por vos.',
        'wa': 'Hola, quiero ayuda con la recategorización del monotributo',
        'fuentes': [ARCA_CATEGORIAS, ('ARCA — Ayuda del monotributo', 'https://www.arca.gob.ar/monotributo/ayuda/tutoriales.asp')],
    },
    {
        'slug': 'que-pasa-si-no-pago-monotributo',
        'corto': 'Qué pasa si no pago el monotributo',
        'titulo': '¿Qué pasa si no pago el monotributo? | AltaMonotributo',
        'descripcion': 'Qué pasa si dejás de pagar el monotributo: intereses, baja de oficio después de 10 meses sin pagar, cómo regularizar la deuda y cómo volver a inscribirte.',
        'h1': '¿Qué pasa si no pago el monotributo?',
        'bajada': 'Intereses, deuda y baja de oficio: qué pasa si dejás de pagar y cómo regularizarlo.',
        'respuesta': '<strong>Si no pagás el monotributo, la deuda genera intereses todos los meses.</strong> Si dejás de pagar <strong>10 meses seguidos</strong>, ARCA puede darte de baja de oficio, sin aviso previo. '
                     'Para volver tenés que regularizar la deuda (pagarla o entrar en un plan de pagos) y recién ahí inscribirte de nuevo.',
        'cuerpo': """<h2>Intereses desde el día siguiente al vencimiento</h2>
<p>La cuota vence el 20 de cada mes. Si no la pagás, la deuda empieza a generar intereses y sigue acumulándose mes a mes. Además, tener deuda puede trabar otros trámites, como recategorizarte o acceder a algunos planes de pago.</p>
<h2>Baja de oficio por falta de pago</h2>
<p>Si no pagás durante <strong>10 meses consecutivos</strong>, ARCA puede darte de baja del monotributo automáticamente, sin notificación previa. La deuda no desaparece con la baja: sigue a tu nombre.</p>
<h2>Cómo regularizar la deuda</h2>
<ol>
<li>Revisá cuánto debés en tu cuenta corriente de monotributo en ARCA (con Clave Fiscal).</li>
<li>Pagala con VEP desde home banking o, si no te alcanza, adherí a un <strong>plan de facilidades de pago</strong>.</li>
<li>Si te habían dado de baja, una vez cancelada la deuda o incluida en un plan, podés volver a inscribirte. El reingreso no es automático.</li>
</ol>
<h2>Si querés dejar la actividad</h2>
<p>No dejes de pagar para "darte de baja": pedí la <strong>baja por cese de actividad</strong>. El mes en que pedís la baja tiene que quedar pago. Así no se acumula deuda a tu nombre.</p>""",
        'faq': [
            ('¿Cuántos meses sin pagar el monotributo te dan de baja?', 'Si no pagás 10 meses consecutivos, ARCA puede darte de baja de oficio.'),
            ('¿La deuda desaparece si me dan de baja?', 'No. La deuda sigue a tu nombre y para volver al monotributo tenés que regularizarla.'),
            ('¿Puedo pagar la deuda del monotributo en cuotas?', 'Sí, ARCA tiene planes de facilidades de pago. Las condiciones dependen del plan vigente y de tu situación.'),
            ('¿Cómo vuelvo al monotributo después de una baja por deuda?', 'Primero cancelás la deuda o la incluís en un plan de pagos; después hacés una nueva inscripción. Nosotros podemos hacer la reinscripción por vos.'),
        ],
        'cta_titulo': '¿Te dieron de baja? Te reinscribimos',
        'cta_texto': 'Revisamos tu situación y hacemos la reinscripción en el monotributo. Si tenés deuda, te orientamos para regularizarla.',
        'wa': 'Hola, tengo deuda de monotributo y quiero regularizar mi situación',
        'fuentes': [('ARCA — Baja de oficio', 'https://arca.gob.ar/monotributo/ayuda/de-oficio.asp'),
                    ('Argentina.gob.ar — Darme de baja en el monotributo', 'https://www.argentina.gob.ar/servicio/darme-de-baja-en-el-monotributo')],
    },
    {
        'slug': 'alta-monotributo-paso-a-paso',
        'corto': 'Alta en el monotributo',
        'titulo': 'Cómo darse de alta en el monotributo paso a paso | AltaMonotributo',
        'descripcion': 'Qué necesitás para inscribirte en el monotributo, cómo elegir actividad y categoría, qué pasa después del alta y cuándo pagás la primera cuota.',
        'h1': 'Cómo darse de alta en el monotributo paso a paso',
        'bajada': 'Lo que necesitás tener a mano, las decisiones que tomás en el alta y lo que pasa después.',
        'respuesta': '<strong>Para darte de alta en el monotributo necesitás CUIT, Clave Fiscal nivel 3 y un domicilio fiscal.</strong> '
                     'En el alta elegís tu actividad, estimás tus ingresos para definir la categoría, elegís obra social (si no sos empleado) y declarás tu domicilio. '
                     'Al terminar, ARCA te da la <strong>constancia de inscripción</strong> y ya podés facturar.',
        'cuerpo': """<h2>Qué necesitás antes de empezar</h2>
<ul>
<li><strong>CUIT:</strong> si todavía no tenés, se obtiene con tu DNI. Si solo tenés CUIL, en la inscripción se convierte en CUIT.</li>
<li><strong>Clave Fiscal nivel 3:</strong> es la que te deja hacer trámites en ARCA. Mirá <a href="/blog/clave-fiscal-nivel-3">cómo sacarla</a>.</li>
<li><strong>Domicilio fiscal:</strong> el lugar donde desarrollás tu actividad o, si trabajás desde tu casa, tu domicilio.</li>
<li><strong>Qué vas a hacer:</strong> la actividad (servicios o venta de cosas) y cuánto pensás facturar por año.</li>
</ul>
<h2>Las decisiones que tomás en el alta</h2>
<ol>
<li><strong>Actividad:</strong> se elige del nomenclador de ARCA. Una actividad mal elegida trae problemas en la facturación y en la categoría.</li>
<li><strong>Categoría:</strong> si recién empezás, se estima con lo que pensás facturar en el año. Mirá la <a href="/blog/categorias-monotributo">tabla de categorías</a>.</li>
<li><strong>Obra social:</strong> si no trabajás en relación de dependencia, elegís una. Si sos empleado, no, porque ya la tenés por tu trabajo (<a href="/blog/monotributo-y-relacion-de-dependencia">más sobre esto</a>).</li>
<li><strong>Ingresos Brutos:</strong> en muchas provincias el alta en el monotributo también te inscribe en Ingresos Brutos. Mirá <a href="/blog/ingresos-brutos-monotributo">cómo funciona</a>.</li>
</ol>
<h2>Qué pasa después del alta</h2>
<ul>
<li>Descargás la <strong>constancia de inscripción</strong>: es lo que te piden tus clientes.</li>
<li>Habilitás un punto de venta y ya podés <a href="/blog/factura-c-monotributo">emitir factura C</a>.</li>
<li>Pagás la cuota todos los meses: mirá <a href="/blog/como-pagar-monotributo">cómo y cuándo pagar</a>.</li>
</ul>
<h2>Errores comunes en el alta</h2>
<ul>
<li>Elegir una categoría más alta de lo necesario "por las dudas" y pagar de más todos los meses.</li>
<li>Elegir una actividad que no coincide con lo que facturás.</li>
<li>No darse de alta en Ingresos Brutos cuando la provincia no está unificada con el monotributo.</li>
</ul>""",
        'faq': [
            ('¿Cuánto tarda el alta en el monotributo?', 'Con la Clave Fiscal nivel 3 y los datos listos, el trámite se hace en el día. Nosotros lo hacemos en menos de 24 hs hábiles.'),
            ('¿Necesito tener clientes para darme de alta?', 'No. Podés inscribirte antes de empezar a facturar; la categoría se estima con lo que pensás facturar.'),
            ('¿Puedo darme de alta si soy empleado?', 'Sí. Declarás el CUIT de tu empleador y no elegís obra social en el monotributo.'),
            ('¿Qué es la constancia de inscripción?', 'Es el comprobante de que estás inscripto en el monotributo, con tu categoría y actividad. Te la piden tus clientes para pagarte.'),
        ],
        'cta_titulo': 'Hacemos tu alta en 24 hs hábiles',
        'cta_texto': 'Elegimos tu actividad y tu categoría, hacemos el trámite ante ARCA y te entregamos la constancia de inscripción.',
        'wa': 'Hola, quiero darme de alta en el monotributo',
        'fuentes': [('ARCA — Monotributo', 'https://www.afip.gob.ar/monotributo/'),
                    ('ARCA — Ayuda del monotributo', 'https://www.arca.gob.ar/monotributo/ayuda/tutoriales.asp')],
    },
    {
        'slug': 'clave-fiscal-nivel-3',
        'corto': 'Clave Fiscal nivel 3',
        'titulo': 'Clave Fiscal nivel 3: qué es y cómo obtenerla | AltaMonotributo',
        'descripcion': 'Qué es la Clave Fiscal de ARCA, para qué sirve el nivel 3 y cómo obtenerla o subir de nivel desde la app Mi ARCA o en una dependencia.',
        'h1': 'Clave Fiscal nivel 3: qué es y cómo obtenerla',
        'bajada': 'Sin Clave Fiscal nivel 3 no podés darte de alta ni facturar. Te contamos cómo sacarla.',
        'respuesta': '<strong>La Clave Fiscal es tu usuario y contraseña para hacer trámites en ARCA</strong>, y el nivel indica qué trámites te deja hacer. '
                     'Para inscribirte en el monotributo y facturar necesitás <strong>nivel 3 o superior</strong>. '
                     'Se puede obtener desde el celular con la <strong>app Mi ARCA</strong>, validando tu identidad con el DNI y una foto, o en una dependencia de ARCA.',
        'cuerpo': """<h2>Para qué sirve el nivel 3</h2>
<p>Con niveles más bajos solo hacés consultas. Con nivel 3 podés inscribirte en el monotributo, emitir facturas, pagar, recategorizarte y hacer la mayoría de los trámites del día a día.</p>
<h2>Cómo obtenerla desde el celular</h2>
<ol>
<li>Descargá la app <strong>Mi ARCA</strong> desde la tienda oficial de tu celular.</li>
<li>Elegí la opción para obtener o recuperar la Clave Fiscal.</li>
<li>Escaneá tu DNI y sacate una foto: ARCA valida tu identidad con el RENAPER.</li>
<li>Creá tu contraseña. Guardala bien: es personal y no se comparte.</li>
</ol>
<h2>Cómo obtenerla en persona</h2>
<p>Si la app no te valida (por ejemplo, porque tu DNI es viejo), podés sacar turno en una dependencia de ARCA y hacerlo con tu DNI.</p>
<h2>Si ya tenés Clave Fiscal de nivel más bajo</h2>
<p>Podés subirla a nivel 3 con el mismo proceso de validación de identidad, desde la app o en una dependencia.</p>
<h2>Cuidados</h2>
<ul>
<li>No compartas tu Clave Fiscal por mensaje ni la escribas en páginas que no sean de ARCA.</li>
<li>Si alguien te hace un trámite, no hace falta que le des tu clave: podés autorizarlo desde el "Administrador de Relaciones" de ARCA.</li>
</ul>""",
        'faq': [
            ('¿Qué nivel de Clave Fiscal necesito para el monotributo?', 'Nivel 3 o superior.'),
            ('¿Puedo sacar la Clave Fiscal nivel 3 sin ir a ARCA?', 'Sí, desde la app Mi ARCA validando tu identidad con el DNI y una foto.'),
            ('¿Qué hago si me olvidé la Clave Fiscal?', 'Podés recuperarla desde la app Mi ARCA con el mismo proceso de validación, o en una dependencia de ARCA.'),
        ],
        'cta_titulo': '¿Ya tenés tu Clave Fiscal? Hacemos el resto',
        'cta_texto': 'Con tu Clave Fiscal nivel 3 hacemos tu alta en el monotributo en menos de 24 hs hábiles.',
        'wa': 'Hola, tengo Clave Fiscal y quiero darme de alta en el monotributo',
        'fuentes': [('ARCA — Clave Fiscal', 'https://www.afip.gob.ar/clavefiscal/')],
    },
    {
        'slug': 'como-pagar-monotributo',
        'corto': 'Cómo pagar el monotributo',
        'titulo': 'Cómo pagar el monotributo: vencimiento y medios de pago | AltaMonotributo',
        'descripcion': 'Cuándo vence la cuota del monotributo, cómo pagarla (VEP, débito automático, tarjeta, billeteras, efectivo) y cómo revisar si quedó registrada.',
        'h1': 'Cómo pagar el monotributo: vencimiento y medios de pago',
        'bajada': 'La cuota vence todos los meses el día 20. Estas son las formas de pagarla y cómo controlar que esté todo al día.',
        'respuesta': '<strong>La cuota del monotributo vence el día 20 de cada mes</strong> (si cae en día inhábil, pasa al siguiente hábil). '
                     'Se puede pagar con <strong>VEP</strong> desde el home banking, con <strong>débito automático</strong> en cuenta o tarjeta de crédito, con billeteras virtuales habilitadas o en efectivo. '
                     'El débito automático es la forma más simple de no olvidarte.',
        'cuerpo': """<h2>Cuándo vence</h2>
<p>La cuota de cada mes vence el <strong>día 20</strong> de ese mismo mes. Pagar tarde genera intereses: mirá <a href="/blog/que-pasa-si-no-pago-monotributo">qué pasa si no pagás</a>.</p>
<h2>Formas de pago</h2>
<ul>
<li><strong>VEP (Volante Electrónico de Pago):</strong> lo generás en el Portal Monotributo y lo pagás desde el home banking.</li>
<li><strong>Débito automático:</strong> en tu cuenta bancaria o en tu tarjeta de crédito. Se adhiere una vez y se paga solo todos los meses.</li>
<li><strong>Billeteras virtuales:</strong> desde el Portal Monotributo podés pagar con las billeteras habilitadas.</li>
<li><strong>Efectivo:</strong> con tu credencial de pago, en los lugares de cobro habilitados.</li>
</ul>
<h2>Cómo saber si quedó pago</h2>
<p>En el Portal Monotributo, con tu Clave Fiscal, entrás a tu cuenta corriente y ves mes por mes qué está pago y qué no. Conviene mirarlo de vez en cuando, sobre todo si pagás con débito automático.</p>
<h2>Si cambiás de categoría</h2>
<p>Cuando te <a href="/blog/recategorizacion-monotributo">recategorizás</a>, la cuota cambia. Si tenés débito automático se actualiza solo; si pagás con VEP, generá el VEP nuevo con el importe nuevo.</p>""",
        'faq': [
            ('¿Qué día vence el monotributo?', 'El día 20 de cada mes. Si cae en un día inhábil, se corre al siguiente día hábil.'),
            ('¿Puedo pagar el monotributo con tarjeta de crédito?', 'Sí, adhiriendo el débito automático en tu tarjeta de crédito.'),
            ('¿Cómo sé si debo cuotas del monotributo?', 'En el Portal Monotributo, en tu cuenta corriente, ves qué meses están pagos y cuáles no.'),
        ],
        'cta_titulo': 'Empezá a facturar en regla',
        'cta_texto': 'Hacemos tu alta en el monotributo en menos de 24 hs hábiles y te dejamos todo listo para pagar sin complicaciones.',
        'wa': 'Hola, quiero darme de alta en el monotributo',
        'fuentes': [('ARCA — Monotributo', 'https://www.afip.gob.ar/monotributo/'),
                    ('ARCA — Ayuda del monotributo', 'https://www.arca.gob.ar/monotributo/ayuda/tutoriales.asp')],
    },
    {
        'slug': 'ingresos-brutos-monotributo',
        'corto': 'Ingresos Brutos y monotributo',
        'titulo': 'Ingresos Brutos en el monotributo: cómo funciona | AltaMonotributo',
        'descripcion': 'Qué es Ingresos Brutos, por qué es aparte del monotributo, qué es el Monotributo Unificado y qué pasa si trabajás en más de una provincia.',
        'h1': 'Ingresos Brutos en el monotributo: cómo funciona',
        'bajada': 'El monotributo es nacional; Ingresos Brutos es provincial. En algunas provincias se pagan juntos y en otras, por separado.',
        'respuesta': '<strong>Ingresos Brutos es un impuesto provincial, distinto del monotributo.</strong> '
                     'En muchas provincias (entre ellas Buenos Aires, la Ciudad de Buenos Aires y Córdoba) existe el <strong>Monotributo Unificado</strong>: al darte de alta en el monotributo quedás inscripto también en Ingresos Brutos y pagás todo junto en una sola cuota. '
                     'En las provincias que no están unificadas, tenés que inscribirte y pagar Ingresos Brutos aparte, en el organismo de la provincia.',
        'cuerpo': """<h2>Qué es Ingresos Brutos</h2>
<p>Es un impuesto que cobra cada provincia sobre lo que facturás. El monotributo es nacional (lo cobra ARCA), así que Ingresos Brutos va por otro lado, aunque a veces se pague junto.</p>
<h2>Monotributo Unificado</h2>
<p>En las provincias adheridas, el monotributo y el régimen simplificado de Ingresos Brutos se unifican: una sola inscripción, una sola cuota y un solo vencimiento. Lo que pagás de Ingresos Brutos depende de tu categoría y de la provincia.</p>
<h2>Provincias no unificadas</h2>
<p>Si tu provincia no está unificada, además del alta en el monotributo tenés que inscribirte en Ingresos Brutos en el organismo tributario provincial y pagarlo por separado, con sus propios vencimientos.</p>
<h2>Si trabajás en más de una provincia</h2>
<p>Si vendés o prestás servicios en varias provincias, puede corresponderte el <strong>Convenio Multilateral</strong>, que reparte lo que pagás entre las provincias. Es un régimen distinto del simplificado y conviene revisarlo con un asesor.</p>
<h2>Errores comunes</h2>
<ul>
<li>Creer que con el monotributo ya está todo pago, en una provincia que no está unificada.</li>
<li>Mudarse de provincia y no actualizar el domicilio fiscal: cambia dónde pagás Ingresos Brutos.</li>
</ul>""",
        'faq': [
            ('¿El monotributo incluye Ingresos Brutos?', 'Depende de la provincia. En las adheridas al Monotributo Unificado se paga junto; en las demás, aparte.'),
            ('¿Qué es el Monotributo Unificado?', 'Es un sistema en el que el monotributo y el régimen simplificado de Ingresos Brutos de la provincia se pagan en una sola cuota.'),
            ('¿Qué pasa si trabajo para clientes de otras provincias?', 'Puede corresponderte el Convenio Multilateral. Conviene revisarlo con un asesor.'),
        ],
        'cta_titulo': 'Te damos de alta en el monotributo y en Ingresos Brutos',
        'cta_texto': 'Hacemos el alta ante ARCA y te decimos qué corresponde en tu provincia.',
        'wa': 'Hola, quiero darme de alta en el monotributo y en Ingresos Brutos',
        'fuentes': [('ARCA — Monotributo', 'https://www.afip.gob.ar/monotributo/')],
    },
    {
        'slug': 'obra-social-monotributo',
        'corto': 'Obra social en el monotributo',
        'titulo': 'Obra social en el monotributo: cómo elegirla y sumar familiares | AltaMonotributo',
        'descripcion': 'Cómo funciona la obra social de los monotributistas: cuándo la elegís, cómo sumar a tu familia, qué pasa si sos empleado y cómo cambiarla.',
        'h1': 'Obra social en el monotributo: cómo elegirla y sumar familiares',
        'bajada': 'Parte de tu cuota es para la obra social. Te contamos cómo elegirla, a quién podés sumar y qué pasa si ya tenés una por tu trabajo.',
        'respuesta': '<strong>La cuota del monotributo incluye un aporte a la obra social</strong>, que elegís al darte de alta. '
                     'Podés sumar a tu familia (cónyuge o conviviente e hijos) pagando un <strong>aporte adicional por cada integrante</strong>. '
                     'Si trabajás en relación de dependencia, no elegís obra social en el monotributo: ya la tenés por tu empleo.',
        'cuerpo': """<h2>Cuándo la elegís</h2>
<p>En el <a href="/blog/alta-monotributo-paso-a-paso">alta</a> elegís una obra social de las inscriptas para monotributistas. Después tenés que hacer la afiliación con la obra social para empezar a usarla.</p>
<h2>Cómo sumar a tu familia</h2>
<p>Podés agregar como adherentes a tu cónyuge o conviviente y a tus hijos. Por cada uno pagás un aporte adicional de obra social, que se suma a tu cuota mensual. Los adherentes se declaran desde el Portal Monotributo.</p>
<h2>Si sos empleado</h2>
<p>Si además trabajás en relación de dependencia, tu obra social es la de tu empleo y en el monotributo no elegís una. Mirá <a href="/blog/monotributo-y-relacion-de-dependencia">monotributo y relación de dependencia</a>.</p>
<h2>Cómo cambiarla</h2>
<p>Podés cambiar de obra social con el trámite de cambio, según las condiciones vigentes. El cambio no es inmediato: revisá desde cuándo te cubre la nueva antes de dar de baja la anterior.</p>
<h2>Qué pasa si no pagás</h2>
<p>Si dejás de pagar la cuota, también dejás de aportar a la obra social y podés perder la cobertura. Mirá <a href="/blog/que-pasa-si-no-pago-monotributo">qué pasa si no pagás</a>.</p>""",
        'faq': [
            ('¿El monotributo incluye obra social?', 'Sí. Parte de la cuota mensual es el aporte a la obra social que elegís.'),
            ('¿Puedo sumar a mi familia a la obra social del monotributo?', 'Sí, a tu cónyuge o conviviente y a tus hijos, pagando un aporte adicional por cada uno.'),
            ('¿Si soy empleado tengo que elegir obra social en el monotributo?', 'No. Tu obra social es la de tu empleo.'),
        ],
        'cta_titulo': 'Te damos de alta con la obra social que elijas',
        'cta_texto': 'Hacemos tu alta en el monotributo en menos de 24 hs hábiles y te orientamos con la obra social.',
        'wa': 'Hola, quiero darme de alta en el monotributo y tengo dudas con la obra social',
        'fuentes': [('ARCA — Jubilación y obra social', 'https://www.afip.gob.ar/monotributo/ayuda/jubilacion.asp')],
    },
    {
        'slug': 'facturar-al-exterior-monotributo',
        'corto': 'Facturar al exterior',
        'titulo': 'Cómo facturar al exterior siendo monotributista | AltaMonotributo',
        'descripcion': 'Si trabajás para clientes de afuera: qué es la factura E, cómo se emite desde el monotributo, cómo cuentan esos ingresos para tu categoría y errores comunes.',
        'h1': 'Cómo facturar al exterior siendo monotributista',
        'bajada': 'Si trabajás para clientes de otro país, podés facturarles desde el monotributo con factura E.',
        'respuesta': '<strong>Si sos monotributista y trabajás para clientes del exterior, les facturás con factura E</strong> (de exportación). '
                     'Se emite desde ARCA con un punto de venta habilitado para exportación, y puede ir en moneda extranjera. '
                     'Lo que cobrás del exterior <strong>cuenta para tu categoría</strong>, convertido a pesos.',
        'cuerpo': """<h2>Qué es la factura E</h2>
<p>Es el comprobante para exportaciones, también de servicios. Si tu cliente está en otro país y el servicio se usa afuera, no le hacés factura C: le hacés factura E.</p>
<h2>Cómo se emite</h2>
<ol>
<li>Habilitá en ARCA un punto de venta para comprobantes de exportación.</li>
<li>Emití la factura E con los datos del cliente del exterior: nombre, país e identificación fiscal de su país.</li>
<li>Elegí la moneda (por ejemplo, dólares) y describí el servicio.</li>
</ol>
<h2>Cómo cuenta para tu categoría</h2>
<p>Lo que facturás al exterior se suma a lo que facturás en el país para tu <a href="/blog/categorias-monotributo">categoría</a>, convertido a pesos. Si tus clientes de afuera te pagan bien, revisá que no te pases del tope: mirá la <a href="/blog/recategorizacion-monotributo">recategorización</a>.</p>
<h2>Errores comunes</h2>
<ul>
<li>Hacerle factura C a un cliente del exterior.</li>
<li>No sumar lo que cobrás de afuera al calcular la categoría.</li>
<li>No tener en la actividad declarada el servicio que exportás.</li>
</ul>
<p>Si exportás mucho o tenés dudas con el cobro y el ingreso de las divisas, conviene revisarlo con un asesor.</p>""",
        'faq': [
            ('¿Un monotributista puede facturar al exterior?', 'Sí, con factura E (de exportación).'),
            ('¿Puedo facturar en dólares siendo monotributista?', 'Sí. La factura E puede emitirse en moneda extranjera.'),
            ('¿Lo que facturo al exterior cuenta para la categoría?', 'Sí. Se suma a tus ingresos, convertido a pesos.'),
        ],
        'cta_titulo': '¿Trabajás para afuera? Te damos de alta',
        'cta_texto': 'Hacemos tu alta en el monotributo con la actividad correcta para que puedas facturar al exterior.',
        'wa': 'Hola, trabajo para clientes del exterior y quiero darme de alta en el monotributo',
        'fuentes': [('ARCA — Monotributo', 'https://www.afip.gob.ar/monotributo/')],
    },
    {
        'slug': 'baja-monotributo',
        'corto': 'Baja del monotributo',
        'titulo': 'Cómo darse de baja del monotributo | AltaMonotributo',
        'descripcion': 'Cómo pedir la baja del monotributo por cese de actividad, qué tenés que tener pago, en qué se diferencia de la renuncia y de la exclusión, y cómo volver.',
        'h1': 'Cómo darse de baja del monotributo',
        'bajada': 'Si dejás tu actividad, pedí la baja: dejar de pagar no te da de baja y te genera deuda.',
        'respuesta': '<strong>Para salir del monotributo tenés que pedir la baja por cese de actividad</strong> en el Portal Monotributo, con tu Clave Fiscal. '
                     'La cuota del mes en que pedís la baja tiene que quedar paga. '
                     '<strong>Dejar de pagar no es darse de baja</strong>: la deuda sigue creciendo a tu nombre.',
        'cuerpo': """<h2>Cómo pedir la baja</h2>
<ol>
<li>Entrá al Portal Monotributo con tu Clave Fiscal.</li>
<li>Elegí la opción de baja y el motivo (cese de actividad).</li>
<li>Pagá la cuota del mes de la baja y revisá que no quede deuda anterior.</li>
<li>Si estás en una provincia no unificada, date de baja también en <a href="/blog/ingresos-brutos-monotributo">Ingresos Brutos</a>.</li>
</ol>
<h2>Baja, renuncia y exclusión no son lo mismo</h2>
<ul>
<li><strong>Baja por cese:</strong> dejás la actividad. Si más adelante volvés a trabajar por tu cuenta, podés volver a inscribirte.</li>
<li><strong>Renuncia:</strong> dejás el monotributo para pasar al régimen general (IVA y Ganancias). Después de renunciar, no podés volver al monotributo por tres años.</li>
<li><strong>Exclusión:</strong> la decide ARCA cuando dejás de cumplir los requisitos. Mirá <a href="/blog/exclusion-monotributo">qué es la exclusión</a>.</li>
</ul>
<h2>Lo que no conviene hacer</h2>
<p>Dejar de pagar esperando que te den de baja. ARCA puede darte de baja de oficio después de 10 meses sin pagar, pero la deuda sigue y tenés que regularizarla para volver. Mirá <a href="/blog/que-pasa-si-no-pago-monotributo">qué pasa si no pagás</a>.</p>""",
        'faq': [
            ('¿Cómo me doy de baja del monotributo?', 'Desde el Portal Monotributo, con tu Clave Fiscal, pidiendo la baja por cese de actividad.'),
            ('¿Si dejo de pagar me dan de baja?', 'Después de 10 meses sin pagar ARCA puede darte de baja de oficio, pero la deuda sigue a tu nombre. Lo correcto es pedir la baja.'),
            ('¿Puedo volver al monotributo después de la baja?', 'Sí, si fue una baja por cese de actividad. Si renunciaste para pasar al régimen general, tenés que esperar tres años.'),
        ],
        'cta_titulo': '¿Volvés a trabajar por tu cuenta?',
        'cta_texto': 'Hacemos tu nueva alta en el monotributo en menos de 24 hs hábiles.',
        'wa': 'Hola, me di de baja del monotributo y quiero volver a inscribirme',
        'fuentes': [('Argentina.gob.ar — Darme de baja en el monotributo', 'https://www.argentina.gob.ar/servicio/darme-de-baja-en-el-monotributo')],
    },
    {
        'slug': 'exclusion-monotributo',
        'corto': 'Exclusión del monotributo',
        'titulo': 'Exclusión del monotributo: causas y consecuencias | AltaMonotributo',
        'descripcion': 'Qué es la exclusión del monotributo, por qué puede excluirte ARCA, qué pasa después (régimen general) y cómo evitarla.',
        'h1': 'Exclusión del monotributo: causas y consecuencias',
        'bajada': 'Si dejás de cumplir los requisitos del monotributo, ARCA puede excluirte. Te contamos por qué pasa y cómo evitarlo.',
        'respuesta': '<strong>La exclusión es cuando ARCA te saca del monotributo porque dejaste de cumplir sus requisitos</strong>, por ejemplo, por facturar más que el tope de la categoría más alta. '
                     'Desde la exclusión pasás al <strong>régimen general</strong> (IVA y Ganancias) y no podés volver al monotributo por un tiempo. '
                     'Se evita controlando tus ingresos y <a href="/blog/recategorizacion-monotributo">recategorizándote</a> a tiempo.',
        'cuerpo': """<h2>Por qué puede excluirte ARCA</h2>
<ul>
<li>Facturar en los últimos 12 meses más que el tope de la categoría más alta.</li>
<li>Superar los límites de superficie, energía o alquileres de la categoría más alta.</li>
<li>Tener gastos, compras o depósitos bancarios que no se condicen con lo que declarás.</li>
<li>Realizar más actividades o tener más unidades de explotación que las permitidas.</li>
</ul>
<h2>Qué pasa si te excluyen</h2>
<ul>
<li>Pasás al régimen general: tenés que inscribirte en IVA y Ganancias.</li>
<li>Tenés que facturar con otro tipo de comprobante y presentar declaraciones juradas.</li>
<li>No podés volver al monotributo por un período.</li>
</ul>
<h2>Cómo evitarla</h2>
<ol>
<li>Llevá la cuenta de lo que facturás en los últimos 12 meses, no solo en el año calendario.</li>
<li>Compará con la <a href="/blog/categorias-monotributo">tabla de categorías</a> y recategorizate cuando corresponda.</li>
<li>Cuidá que tus movimientos bancarios y tus gastos tengan relación con lo que facturás.</li>
</ol>
<p>Si ves que te estás acercando al tope, conviene planificar con un asesor el paso al régimen general antes de que llegue la exclusión.</p>""",
        'faq': [
            ('¿Qué es la exclusión del monotributo?', 'Es cuando ARCA te saca del monotributo porque dejaste de cumplir sus requisitos, por ejemplo, por superar el tope de facturación.'),
            ('¿Qué pasa si me excluyen del monotributo?', 'Pasás al régimen general (IVA y Ganancias) y no podés volver al monotributo por un período.'),
            ('¿Cómo evito la exclusión?', 'Controlando lo que facturás en los últimos 12 meses y recategorizándote a tiempo.'),
        ],
        'cta_titulo': 'Empezá en la categoría correcta',
        'cta_texto': 'Hacemos tu alta y elegimos tu categoría según tu actividad e ingresos, para que arranques en regla.',
        'wa': 'Hola, quiero darme de alta en el monotributo',
        'fuentes': [ARCA_CATEGORIAS, ('ARCA — Monotributo', 'https://www.afip.gob.ar/monotributo/')],
    },
]
