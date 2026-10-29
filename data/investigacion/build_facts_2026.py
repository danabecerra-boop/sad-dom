# -*- coding: utf-8 -*-
import json, os, collections

FV = "2026-10-29"

L3223 = "https://dgii.gov.do/transparencia/baseLegal/Documents/Leyes/Ley%2032-23.pdf"
CAL   = "https://dgii.gov.do/cicloContribuyente/facturacion/comprobantesFiscalesElectronicosE-CF/Paginas/Listados-contribuyentes-obligados-implementar-facturacion-electronica.aspx"
AV0626= "https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Documents/2026/06-26.pdf"
AV1225= "https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Documents/2025/12-25.pdf"
AV1425= "https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Documents/2025/14-25.pdf"
AV2525= "https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Documents/2025/25-25.pdf"
AV0525= "https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Documents/2025/05-25.pdf"
AV1426= "https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Documents/2026/14-26.pdf"
AV2419= "https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Documents/2019/24-19.pdf"
TIPOS = "https://dgii.gov.do/cicloContribuyente/facturacion/comprobantesFiscalesElectronicosE-CF/Paginas/TipoyEstructurae-CF.aspx"
MARCO = "https://dgii.gov.do/cicloContribuyente/facturacion/comprobantesFiscalesElectronicosE-CF/Paginas/marcoLegal.aspx"
RES26 = "https://dgii.gov.do/legislacion/resoluciones/Documents/DDG-%20AR1-2026-00001.pdf"
ISR   = "https://dgii.gov.do/cicloContribuyente/obligacionesTributarias/principalesImpuestos/Paginas/impuestoSobreRenta.aspx"
ITBIS = "https://dgii.gov.do/cicloContribuyente/obligacionesTributarias/principalesImpuestos/Paginas/Itbis.aspx"
G7    = "https://dgii.gov.do/publicacionesOficiales/bibliotecaVirtual/contribuyentes/itbis/Documents/1-Guia%207%20-%20(ITBIS).pdf"
CT    = "https://dgii.gov.do/legislacion/leyesTributarias/Documents/Codigo%20Tributario%20y%20Leyes%20que%20lo%20modifican%20y%20complementan/11-92.pdf"
L3026 = "https://dgii.gov.do/legislacion/leyesTributarias/Documents/Codigo%20Tributario%20y%20Leyes%20que%20lo%20modifican%20y%20complementan/30-26.pdf"
PAGOS = "https://dgii.gov.do/cicloContribuyente/obligacionesTributarias/declaracionPagoImpuestos/Paginas/PagodeImpuesto.aspx"
FMT   = "https://dgii.gov.do/cicloContribuyente/obligacionesTributarias/remisionInformacion/Paginas/formatoEnvioDatos.aspx"
GNUEV = "https://dgii.gov.do/publicacionesOficiales/bibliotecaVirtual/contribuyentes/Otros/Documents/Guia-Cumplimiento-Tributario-Nuevos-Contribuyentes.pdf"
TSS   = "https://tss.gob.do/preguntas-frecuentes/"
PTOP  = "https://presidencia.gob.do/noticias/tss-informa-nuevos-topes-de-cotizacion-del-regimen-contributivo-del-sdss"
MT8   = "https://mt.gob.do/ministerio-de-trabajo-llama-a-empresarios-a-cumplir-con-el-pago-del-aumento-del-8-del-salario-minimo/"
CNS   = "https://hahnceara.do/wp-content/uploads/Salario-Minimo-Trabajadores-Sector-Privado-No-Sectorizado-Resolucion-01-2025-CNS.pdf"
DIDA  = "https://www.dida.gob.do/wp-content/uploads/2025/04/ABC-No.-40-Febrero-2024-generalidades-del-Sistema-Dominicano-de-la-Seguridad-Social.pdf"
INFOT = "https://infotep.gob.do/sobre-nosotros/financiamiento/"
CTRA  = "https://mt.gob.do/wp-content/uploads/2024/07/codigo_de_trabajo.pdf"
EY    = "https://www.ey.com/es_ce/technical/tax/tax-alerts/republica-dominicana-salario-minimo-2026"

F = []
def add(tema, dato, url, cita, estado="CONFIRMADO", nota=None):
    d = {"tema": tema, "dato": dato, "fuente_url": url, "cita_textual": cita,
         "fecha_verificacion": FV, "estado": estado}
    if nota: d["dato"] = dato + " [" + nota + "]"
    F.append(d)

# ---------------- BLOQUE 1: FACTURACIÓN ELECTRÓNICA ----------------
T = "1. Facturación electrónica"
add(T, "Ley 32-23 promulgada el 16 de mayo de 2023; Gaceta Oficial 11107 del 17 de mayo de 2023. Los plazos del art. 37 se computan desde esa fecha.",
    L3223, "Ley núm. 32-23 de Facturación Electrónica de la República Dominicana. G. O. No. 11107 del 17 de mayo de 2023.")
add(T, "La DGII computa los plazos del art. 37 desde el 16 de mayo de 2023 (fecha de promulgación), no desde la publicación en Gaceta.",
    CAL, "El 16 de mayo del 2023 fue promulgada la Ley de Facturación Electrónica de la República Dominicana (Ley núm. 32-23) con su entrada en vigor empiezan a computarse los plazos establecidos en su artículo 37")
add(T, "Cronograma legal del art. 37: Grandes Nacionales 12 meses; Grandes Locales y Medianos 24 meses; Pequeños, Micro y no clasificados 36 meses.",
    L3223, "1) Grandes contribuyentes nacionales: Doce (12) meses contados a partir de la vigencia de la ley; 2) Grandes contribuyentes locales y medianos: Veinticuatro (24) meses contados a partir de la vigencia de la ley; y 3) Pequeños, Micro y no clasificados: Treinta y seis (36) meses contados a partir de la vigencia de la ley.")
add(T, "Plazo original de Pequeños, Micro y no clasificados: 15 de mayo de 2026 (36 meses). Es el plazo que la DGII sigue publicando en su página de calendario.",
    CAL, "Los contribuyentes que no formen parte del listado de Grandes Contribuyentes Nacionales y Grandes Contribuyentes Locales y Medianos, dispondrán de un plazo de treinta y seis (36) meses contados a partir de la entrada en vigencia de la Ley núm. 32-23, por lo que cuentan con fecha límite de implementación hasta el 15 de mayo de 2026.")
add(T, "FECHA VIGENTE para Pequeños, Micros y no clasificados: 15 de noviembre de 2026 (prórroga de seis meses desde el 15 de mayo de 2026). Es automática: no requiere solicitud.",
    AV0626, "La Dirección General de Impuestos Internos (DGII) informa a todos los contribuyentes identificados como Pequeños, Micros y no clasificados cuya fecha límite para la implementación de la Factura Electrónica es el quince (15) de mayo del año 2026, que se ha otorgado una prórroga administrativa de carácter excepcional y generalizada por un período de seis (6) meses contados a partir de la referida fecha. Esta prórroga será concedida automáticamente, sin necesidad de realizar una solicitud.")
add(T, "Aviso 06-26 emitido el 6 de mayo de 2026 por el Director General Pedro Urrutia Sangiovanni.",
    AV0626, "Emitido en Santo Domingo de Guzmán, Distrito Nacional, capital de la República Dominicana, a los seis (06) días del mes de mayo del año dos mil veintiséis (2026).")
add(T, "La prórroga del Aviso 06-26 NO cubre a Grandes Nacionales, Locales ni Medianos: el aviso solo nombra a Pequeños, Micros y no clasificados; para el resto rige el calendario propio de cada grupo.",
    AV0626, "EXTENSIÓN DEL PLAZO DE IMPLEMENTACIÓN DE FACTURACIÓN ELECTRÓNICA PARA CONTRIBUYENTES PEQUEÑOS, MICROS Y NO CLASIFICADOS", "MATIZADO",
    "El encabezado del aviso delimita el universo; no se localizó ningún aviso que extienda el plazo de los grandes contribuyentes más allá de lo indicado en los avisos 12-25 y 14-26")
add(T, "Grandes Contribuyentes Nacionales: 15 de enero (grupo 1), 15 de marzo (grupo 2) y 15 de mayo de 2024 (grupo 3).",
    CAL, "Cronograma implementación Grandes Contribuyentes Nacionales … 15 de enero 2024 … 15 de marzo 2024 … 15 de mayo 2024")
add(T, "Grandes Contribuyentes Locales y Medianos: plazo legal de 24 meses, con fecha límite 15 de mayo de 2025.",
    AV1225, "La Dirección General de Impuestos Internos (DGII) informa a todos los contribuyentes identificados como Grandes Locales y Medianos cuya fecha límite para la implementación de la Factura Electrónica es el quince (15) de mayo del año 2025")
add(T, "Aviso 12-25 (15 de mayo de 2025): prórroga de 6 meses a Grandes Locales y Medianos, pero CONDICIONADA — solo aplica a quienes estén en proceso de implementación y hayan completado el Formulario de Solicitud para ser Emisor Electrónico. No es automática.",
    AV1225, "Esta prórroga aplicará exclusivamente a aquellos contribuyentes que se encuentren en el proceso de implementación de la Factura Electrónica; para los fines, deberán completar el Formulario de Solicitud para ser Emisor Electrónico, disponible en la Oficina Virtual DGII o depositando dicho formulario en el Centro de Asistencia Presencial (CAP), Sede Central o en las Administraciones Locales.", "MATIZADO",
    "La condición es la diferencia clave frente al Aviso 06-26, que sí es automático")
add(T, "Aviso 14-26 (26 de agosto de 2026): Grandes Locales y Medianos deben emitir de forma EXCLUSIVA e-CF tipo 'E' a partir del 1 de noviembre de 2026; las secuencias tipo 'B' solo valen hasta el 31 de octubre de 2026.",
    AV1426, "los contribuyentes clasificados como Grandes Locales y Medianos conforme a la Ley Núm. 32-23 de Facturación Electrónica de la República Dominicana, deberán emitir de manera exclusiva facturas electrónicas, haciendo uso de secuencias de comprobantes fiscales electrónicos (e-CF) tipo “E”, a partir de 01 de noviembre del 2026.", "CONFIRMADO",
    "El PDF es una imagen escaneada sin capa de texto: la cita se obtuvo por OCR de la página 1; el número 14-26 consta en el listado de Marco Legal de la DGII, no en el cuerpo del documento")
add(T, "Aviso 25-25 (18 de noviembre de 2025): las secuencias tipo 'B' de los Grandes Nacionales quedaron vencidas desde el 31 de diciembre de 2025; emisión exclusiva e-CF tipo 'E'.",
    AV2525, "las secuencias de comprobantes fiscales no electrónicos tipo \"B\", asignadas a contribuyentes clasificados como Grandes Nacionales, serán consideradas vencidas a partir del 31 de diciembre del año 2025.")
add(T, "Aviso 14-25 (3 de junio de 2025): reiteró el plazo del 15 de mayo de 2026 para Micro, Pequeños, No Clasificados y demás entidades estatales. Es la fuente que sigue circulando y quedó superada por el Aviso 06-26.",
    AV1425, "el último plazo para la incorporación obligatoria al Sistema de Facturación Electrónica vence el quince (15) de mayo del año dos mil veintiséis (2026), aplicable para los contribuyentes clasificados como Micro, Pequeños, No Clasificados y demás entidades estatales.")
add(T, "Sanciones por no implementar el e-CF: el art. 27 de la Ley 32-23 remite al art. 257 del Código Tributario para los numerales 1 a 15 del art. 26.",
    L3223, "Lo dispuesto en los numerales 1), 2), 3), 4), 5), 6), 7), 8), 9), 10), 11), 12), 13), 14) y 15) del artículo 26 será sancionado según lo establecido por el artículo 257 de la Ley núm.11-92, del 16 de mayo de 1992, que aprueba el Código Tributario de la República Dominicana y sus modificaciones.")
add(T, "Sanción aplicable (art. 257 del Código Tributario): multa de 5 a 30 salarios mínimos, más sanción accesoria de suspensión o clausura de locales según agravantes.",
    CT, "El incumplimiento de los deberes formales será sancionado con multa de cinco (5) a treinta (30) salarios mínimos. Párrafo I. Esta sanción es independiente de las sanciones accesorias de suspensión de concesiones, privilegios, prerrogativas y ejercicio de actividades o clausura de locales, según se establezcan las circunstancias agravantes en el caso.")
add(T, "Sanción adicional por incumplir la remisión de información: 0,25 % de los ingresos declarados en el período fiscal anterior.",
    CT, "En los casos de incumplimientos de los deberes formales referentes a la remisión de información a la Administración Tributaria, en adición a la multa establecida en la parte principal de este artículo, podrá aplicarse una sanción de un cero punto veinticinco por ciento (0.25%) de los ingresos declarados en el período fiscal anterior.")
add(T, "El no envío oportuno del e-CF (numeral 16 del art. 26) se sanciona por el numeral 3 del art. 205 del Código Tributario.",
    L3223, "Lo dispuesto en el numeral 16) del artículo 26 será sancionado según lo establecido por el numeral 3) del artículo 205 de la Ley núm.11-92")
add(T, "Incentivo a Grandes Contribuyentes Nacionales: certificado de crédito fiscal imputable a anticipos de ISR, ITBIS operacional, ISR o Impuesto sobre los Activos, con tope de RD$2.000.000 y validación previa de gastos por la DGII.",
    L3223, "El tope máximo del crédito fiscal autorizado para grandes contribuyentes nacionales será de dos millones de pesos dominicanos (RD$2,000,000.00).")
add(T, "Requisitos y plazo del incentivo (Aviso 05-25, 10 de febrero de 2025): solicitud motivada dentro de los seis meses siguientes a la publicación del aviso.",
    AV0525, "Los contribuyentes dispondrán de un plazo máximo de hasta seis (06) meses para someter su solicitud, luego de la publicación del presente Aviso.")
add(T, "Quedan excluidos del incentivo los contribuyentes que usen el facturador gratuito y los acogidos a regímenes especiales con exención.",
    AV0525, "Conforme lo indicado en el párrafo IV del artículo 40 de la Ley núm. 32-23, quedan excluidos los contribuyentes beneficiados por la DGII en la facilidad tecnológica del facturador gratuito, así como los acogidos a regímenes especiales de tributación con exenciones del pago de impuestos.")
add(T, "Incentivo a MIPYMES (art. 41): RD$300.000 grandes MIPYMES, RD$200.000 medianos, RD$75.000 pequeños, RD$25.000 microempresas y no clasificados.",
    L3223, "1) RD$300,000.00 a grandes MIPYMES; 2) RD$200,000.00 a medianos contribuyentes; 3) RD$75,000.00 a pequeños contribuyentes; y 4) RD$25,000.00 a microempresas y no clasificados.")
add(T, "Los diez tipos de e-CF vigentes y su código: 31 Crédito Fiscal, 32 Consumo, 33 Nota de Débito, 34 Nota de Crédito, 41 Compras, 43 Gastos Menores, 44 Regímenes Especiales, 45 Gubernamental, 46 Exportaciones, 47 Pagos al Exterior.",
    TIPOS, "Factura de Crédito Fiscal Electrónica (Tipo 31) ... Factura de Consumo Electrónica (Tipo 32) ... Nota de Débito Electrónica (Tipo 33) ... Nota de Crédito Electrónica (Tipo 34) ... Comprobante Electrónico de Compras (Tipo 41) ... Comprobante Electrónico para Gastos Menores (Tipo 43) ... Comprobante Electrónico para Regímenes Especiales (Tipo 44) ... Comprobante Electrónico Gubernamental (Tipo 45) ... Comprobante Electrónico para Exportaciones (Tipo 46) ... Comprobante Electrónico para Pagos al Exterior (Tipo 47)")
add(T, "Estructura del e-NCF: letra 'E' + 2 dígitos de tipo + 10 dígitos de secuencia = 13 caracteres.",
    TIPOS, "La letra “E” indica la serie, los próximos 2 dígitos especifican el tipo de comprobante y los últimos 10 dígitos corresponden al secuencial, para un total de 13 caracteres.")
add(T, "El Aviso 24-19 creó la estructura del e-NCF pero solo listó ocho tipos (31, 32, 33, 34, 41, 43, 44 y 45); los tipos 46 y 47 no figuran en ese aviso.",
    AV2419, "Los tipos de Comprobantes Fiscales Electrónicos son: … 31 Factura de Crédito Fiscal Electrónica … 32 Factura de Consumo Electrónica … 33 Nota de Débito Electrónica … 34 Nota de Crédito Electrónica … 41 Compras Electrónico … 43 Gastos Menores Electrónico … 44 Regímenes Especiales Electrónico … 45 Gubernamental Electrónico", "MATIZADO",
    "Los tipos 46 y 47 aparecen en la página oficial de tipos de e-CF y en el formato XML de la DGII, no en el Aviso 24-19")
add(T, "Reglamento de aplicación de la Ley 32-23: Decreto 587-24.",
    MARCO, "Aviso 20-24: Promulgación del Decreto 587-24 que establece el Reglamento para la aplicación de la Ley núm. 32-23 de Facturación Electrónica de la República Dominicana.")

# ---------------- BLOQUE 2: ISR ----------------
T = "2. ISR"
add(T, "Escala anual de retención de asalariados 2026 (Resolución DDG-AR1-2026-00001, Quinto): exento hasta RD$416.220; 15 % del excedente hasta RD$624.329; RD$31.216 + 20 % hasta RD$867.123; RD$79.776 + 25 % en adelante.",
    RES26, "Los Tramos de la Escala Impositiva que regirán a partir del 1 de enero hasta el 31 de diciembre del año 2026, son los siguientes: … Rentas hasta RD$416,220.00 Exento … Rentas hasta RD$416,220.01 15% del excedente de … hasta RD$624,329.00 RD$416,220.01 … Rentas hasta RD$624,329.01 RD$31,216.00 más el 20% del … hasta RD$867,123.00 excedente de RD$624,329.01 … Rentas desde RD$867,123.01 en RD$79,776.00 más el 25% del … adelante excedente de RD$867,123.01")
add(T, "En 2026 la escala NO se ajusta por inflación: queda sin efecto el numeral 1, literal a), del art. 327 del Código Tributario por el art. 45 de la Ley 99-25 (Presupuesto 2026).",
    RES26, "Para dar cumplimiento a lo establecido en el artículo 45 de la Ley No. 99-25 de Presupuesto General del Estado para el ejercicio presupuestario del 2026, quedará sin efecto durante el citado año fiscal, el numeral 1, literal a), del Artículo 327 del Código Tributario de la República Dominicana.")
add(T, "Exención contributiva de personas físicas 2026: RD$416.220.",
    RES26, "Rentas hasta RD$416,220.00 Exento")
add(T, "Tasa de ISR de personas jurídicas: 27 % sobre la renta neta gravable, a partir del ejercicio fiscal 2026 (art. 15 de la Ley 30-26, que reescribe el art. 297 del Código Tributario).",
    L3026, "Articulo 297.- Tasa del Impuesto de las Personas Jurídicas. A partir del ejercicio fiscal 2026, las personas jurídicas domiciliadas en el pais pagarán el veintisiete por ciento (27%)")
add(T, "Tasa transitoria del 30 % para contribuyentes con ingresos desde RD$1.000.000.000, solo en los períodos fiscales 2026, 2027 y 2028; desde 2029 vuelven al 27 %.",
    L3026, "De manera transitoria y únicamente … aplicable para los periodos fiscales 2026, 2027 y 2028, los contribuyentes que presenten ingresos a partir de los mil millones de pesos dominicanos 00/100 (RD$1,000,000,000.00) deberán pagar el treinta por ciento (30%)")
add(T, "IR-1 (personas físicas): presentación y pago hasta el 31 de marzo del año siguiente (90 días tras el cierre).",
    ISR, "La fecha límite para la presentación y pago de la Declaración Jurada del Impuesto Sobre la Renta para Personas Físicas (IR-1) es hasta el día 31 de marzo del siguiente año. Es decir, dentro de los noventa (90) días después de la fecha de cierre del ejercicio fiscal anterior")
add(T, "IR-2 (sociedades): a más tardar 120 días después del cierre. Cierre 31/dic/2025 vence el 30 de abril de 2026; cierre 31/mar/2026 vence el 29 de julio de 2026.",
    ISR, "La fecha límite para la presentación de la Declaración Jurada del Impuesto Sobre la Renta de Sociedades (IR-2) y el pago del impuesto resultante es a más tardar 120 días después de la fecha de cierre de la empresa")
add(T, "IR-17 (otras retenciones y retribuciones complementarias): a más tardar los días 10 del mes siguiente al período declarado.",
    ISR, "Las retenciones del Impuesto Sobre la Renta (ISR) deben ser presentadas en el formulario de Declaración Jurada y/o pago de otras Retenciones y Retribuciones Complementarias (IR-17) a más tardar los días 10 del mes siguiente al periodo declarado.")
add(T, "Anticipos de ISR (art. 314 del Código Tributario, reescrito por el art. 23 de la Ley 30-26): si la tasa efectiva es ≤1,5 %, se pagan 12 cuotas mensuales iguales del 1,5 % de los ingresos brutos del año anterior; si es mayor, la doceava parte del impuesto liquidado.",
    L3026, "Aquellos contribuyentes que fueren personas jurídicas y entidades clasificadas como medianas y grandes empresas cuya tasa efectiva de tributación sea menor o igual a 1.5% (uno punto cinco por ciento), pagarán sus anticipos correspondientes sobre la base de doce cuotas mensuales iguales, resultantes de aplicar el 1.5% a los ingresos brutos declarados en el año fiscal anterior.")
add(T, "La nueva escala del ISR de personas físicas de la Ley 30-26 (art. 10) rige 'A partir del ejercicio fiscal 2027': exento hasta RD$480.000; 15 % hasta RD$685.000; RD$30.750 + 20 % hasta RD$910.000; RD$75.750 + 25 % hasta RD$4.800.000; RD$1.048.250 + 27 % en adelante. NO aplica al año fiscal 2026.",
    L3026, "A partir del ejercicio fiscal 2027 … Rentas hasta los RD$480,000.00 Exentas … Rentas desde RD$480,000.01 15% del excedente de … hasta RD$685,000.00 RD$480,000.01 … Rentas desde RD$685,000.01 RD$30,750.00 más el 20 % del … hasta RD$910,000.00 excedente de RD$685,000.01 … Rentas desde RD$910,000.01 RD$75,750.00 más el 25% del … hasta RD$4,800,000.00 excedente de RD$910,000.01 … Rentas desde RD$4,800,000.01 en RD$1,048,250.00 más el 27% del … adelante excedente de RD$4,800,000.01")
add(T, "Retención del 15 % sobre alquiler o arrendamiento de bienes muebles e inmuebles pagados a personas físicas, con carácter de pago único y definitivo (art. 17 de la Ley 30-26, párrafo del art. 309 del Código Tributario).",
    L3026, "a) 15% sobre las sumas pagadas o acreditadas en cuenta por concepto de alquiler o arrendamiento de cualquier tipo de bienes muebles e inmuebles provistos por personas físicas, con o sin bienes muebles accesorios, con carácter de pago único y definitivo.")
add(T, "Retención del 15 % sobre honorarios, comisiones y demás remuneraciones por servicios de personas físicas sin relación de dependencia, con carácter de PAGO A CUENTA (no definitivo).",
    L3026, "b) 15% sobre los honorarios, comisiones y demás remuneraciones y pagos por la prestación de servicios en general provistos por personas físicas, no ejecutados en relación de dependencia, cuya provisión requiere la … intervención directa del recurso humano, con carácter de pago a cuenta.")
add(T, "Ganancia de capital por enajenación de inmuebles de personas físicas: tasa del 10 % como pago único y definitivo; se liquida dentro de los 6 meses del acto traslativo (art. 296-1, introducido por el art. 14 de la Ley 30-26).",
    L3026, "Las ganancias de capital generadas en la enajenación de bienes inmuebles propiedad de personas físicas estarán sujetas al pago de este impuesto a tasa de diez por ciento (10%) como pago único y definitivo. Párrafo I.- Este impuesto deberá ser liquidado dentro del plazo de los seis (6) meses contados a partir del momento en que se hubiese perfeccionado dicho acto traslativo de propiedad.")
add(T, "Exención de esa ganancia si es vivienda habitual y se reinvierte en otra vivienda habitual dentro de 6 meses; proporcional si la reinversión es parcial.",
    L3026, "Las ganancias de capital obtenidas por una persona fisica con ocasión de la transferencia de un bien inmueble que constituya su vivienda habitual, estarán exentas de este impuesto cuando el importe total obtenido en la transferencia sea reinvertido en la adquisición de una nueva vivienda habitual dentro del plazo de los seis (6) meses")
add(T, "Recargo por mora: 3 % por cada mes o fracción de mes, con tope del 100 % de los tributos adeudados (art. 252 del Código Tributario, reescrito por el art. 7 de la Ley 30-26).",
    L3026, "La infracción de mora dará lugar a la aplicación de recargos moratorios equivalentes al tres por ciento (3%) por cada mes o … fracción de mes en mora, calculados sobre el monto de los tributos dejados de pagar, sin que su acumulación pueda exceder del cien por ciento (100%) de los tributos adeudados.")
add(T, "Transición del recargo: el 3 % corre a partir de julio de 2026; para deudas anteriores a junio de 2026 sigue aplicando 10 % el primer mes o fracción y 4 % por cada mes subsiguiente.",
    G7, "A partir de julio de 2026, si realiza el pago después de la fecha límite, se aplicará un 3 % de recargo por mora y un 1.10 % de interés indemnizatorio por cada mes o fracción de mes de retraso. Nota: Para deudas anteriores a junio de 2026, se aplicará un 10 % de recargo por mora por el primer mes o fracción de mes de retraso, más 4 % por cada mes o fracción de mes subsiguiente y un 1.10 % de interés indemnizatorio por cada mes o fracción de mes de retraso.")
add(T, "El interés indemnizatorio ya no es una tasa fija legal: la Ley 30-26 (art. 6) lo fija como el promedio anual de la tasa activa de los bancos múltiples más 30 puntos básicos, que la DGII determina cada enero; sin embargo, la DGII sigue publicando 1,10 % mensual.",
    L3026, "Se establece un interés indemnizatorio por mes o fracción de mes de mora, igual al promedio anual de la tasa activa nominal promedio cobrada por los bancos múltiples según publicación del Banco Central de la República Dominicana más 30 puntos básicos", "MATIZADO",
    "Contradicción abierta: la Guía 7 de ITBIS y la página de ISR de la DGII siguen usando 1,10 % mensual; no se localizó la comunicación de la tasa aplicable a 2026")
add(T, "Descuentos por pronto pago (art. 252, párrafo II): 90 % de reducción de recargos si se rectifica voluntariamente sin requerimiento previo y 70 % si se rectifica durante una auditoría.",
    L3026, "Una reducción del noventa por ciento (90%) de los recargos moratorios, cuando presente voluntariamente su rectificación sin previo requerimiento de la Administración. … b) Unareducción delsetenta por ciento (70%) de los recargos moratorios, cuando, iniciada una auditoria respecto del impuesto o periodo correspondiente, el contribuyente acepte voluntariamente la deuda potencial determinada y rectifique voluntariamente")
add(T, "Amnistía fiscal de la Ley 30-26: aplicable hasta el 31 de diciembre de 2026.",
    L3026, "Las disposiciones del presente articulo serán aplicables hasta el treinta y uno (31) de diciembre de 2026.")

# ---------------- BLOQUE 3: ITBIS ----------------
T = "3. ITBIS"
add(T, "Tasa general del ITBIS: 18 %, vigente desde 2016 (párrafos I y II del art. 23 de la Ley 253-12).",
    ITBIS, "En cumplimiento con lo establecido en los párrafos I y II del art. 23 de la Ley 253-12, se informa a los contribuyentes que la tasa del ITBIS a aplicar a las transferencia de bienes gravadas y/o prestación de servicios a partir del 2016 será del 18%.")
add(T, "Tasa reducida del 16 % solo para productos específicos: yogurt y mantequilla, café, grasas animales o vegetales comestibles, azúcares, cacao y chocolate.",
    G7, "Este impuesto se aplicará sobre las transferencias e importaciones gravadas y/o servicios prestados con una tasa general de un 18% y una tasa reducida de un 16% para los productos que se indican a continuación: Yogurt y mantequilla, Café, Grasas animales o vegetales comestibles, Azúcares, Cacao y chocolate")
add(T, "El art. 345 del Código Tributario (texto consolidado de la DGII) todavía dice '18 % para 2013, 18 % para 2014, 16 % a partir del año 2015', pero esa reducción estaba condicionada a la meta de presión tributaria del art. 26 de la Ley 01-12 y no se aplicó: la tasa operativa sigue en 18 %.",
    CT, "La tasa a aplicar a las transferencias gravadas y/o servicios prestados serán como se indica a continuación; i) 18% para el año 2013, ii) 18% para el año 2014; iii) 16% a partir del año 2015. Párrafo I. La reducción contemplada en la parte capital de este artículo se aplicara en la medida que permita alcanzar y mantener la meta de presión tributaria al año 2015", "MATIZADO",
    "Leer el art. 345 aislado lleva a publicar un 16 % general que no rige; la DGII aplica 18 % y la reducción del 16 % es solo por producto")
add(T, "El ITBIS se declara y paga en el formulario IT-1 a más tardar el día 20 de cada mes (el período de enero se paga dentro de los primeros 20 días de febrero).",
    ITBIS, "La declaración y pago de este impuesto deberá realizarse en el transcurso de los primeros 20 días del mes siguiente al período declarado (por ej.: el mes de enero debe presentarse y pagarse antes del 20 de febrero).")
add(T, "Recargos e intereses por pago tardío del ITBIS: 3 % de recargo por mora por cada mes o fracción (tope 100 %) y 1,10 % de interés indemnizatorio mensual.",
    ITBIS, "3 % de recargo por mora por cada mes o fracción de mes de atraso, sin que su acumulación exceda el cien por ciento (100 %) del monto adeudado. 1.10% de interés indemnizatorio por cada mes o fracción de mes, hasta la extinción de la deuda.")
add(T, "Multa por incumplimiento de deberes formales (no presentar la declaración, información falsa o inexacta): de 5 a 30 salarios mínimos.",
    ITBIS, "El incumplimiento de los deberes formales, tales como la no presentación de la Declaración Jurada, suministrar información falsa o inexacta, entre otros, se penaliza con multas de cinco (5) a treinta (30) salarios mínimos.")
add(T, "La Ley 30-26 no cambió la tasa del ITBIS: la Guía 7 de ITBIS, que ya incorpora la Ley 30-26 en su base legal, sigue fijando 18 % general y 16 % reducido.",
    G7, "Base Legal: Código Tributario, Ley No. 11-92, d/f 16/05/92, modificada por la Ley No. 557-05 d/f 13/12/05; Norma 08-04 ... Ley No. 253-12 d/f 09/11/12, Reglamento 265-19 y Ley No. 30-26 d/f 18/06/2026.")
add(T, "La Ley 30-26 creó un régimen de percepción de ITBIS en aduanas para importadores NO registrados como contribuyentes, calculado sobre la base imponible más un 30 % de valor agregado bruto (art. 354-1).",
    L3026, "Articulo 354-1. Percepción del ITBIS importadores informales ... Párrafo III.- La percepción se calculará sobre la base imponible del ITBIS más un treinta (30%) de valor agregado bruto.")
add(T, "La Ley 30-26 extendió el RST a las obligaciones de ITBIS de los contribuyentes acogidos a ese régimen (art. 35).",
    L3026, "El Régimen Simplificado de Tributación (RST) establecido en el articulo 290 de este Código Tributario para el cumplimiento de las obligaciones del Impuesto Sobre la Renta, también se aplicará a las obligaciones de ITBIS para … contribuyentes acogidos a este régimen que sean sujetos pasivos de este impuesto.")
add(T, "Nuevos bienes exentos de ITBIS por la Ley 30-26 (art. 38): leche y nata sin concentrar (subpartida 04.01), agua natural y mineral, y pastas alimenticias (1902.11.00 y 1902.19.00).",
    L3026, "Se adiciona a la lista establecida en el párrafo III del articulo 343 del Código Tributario … concentrar, sin adición de azúcar ni otro edulcorante … Agua natural y agua mineral natural embotellada o no … 1902.11.00 y 1902.19.00 Las demás pastas alimenticias")
add(T, "También quedaron exentos (art. 36) ambulancias, camiones de bomberos y recolectores de basura con compactador, además de manufacturas de asfalto para pavimentación vial.",
    L3026, "Se adiciona a la lista de bienes exentos establecida en el articulo 343 ... Manufacturas de asfalto, cemento asfáltico y similares ... Camiones de bomberos, recogedores de basura con compactadoras y ambulancias")

# ---------------- BLOQUE 4: SEGURIDAD SOCIAL Y LABORAL ----------------
T = "4. Seguridad social y laboral"
add(T, "Tasas de cotización: SFS 7,09 % empleador / 3,04 % trabajador; SVDS (pensiones) 7,10 % empleador / 2,87 % trabajador; SRL 1 % fijo + 0,10 % a 0,30 % variable, solo a cargo del empleador.",
    TSS, "Trabajador 3.04% 2.87% No se le retienen aportes. Lo cubre el empleador 100%. Empleador 7.09% 7.10% 1% cuota fija más un porciento variante de 0.10-0.30 dependiendo el factor de riesgo de la empresa establecido por IDOPPRIL.")
add(T, "Topes de cotización vigentes desde el 1 de febrero de 2026: SRL RD$92.892 (4 salarios mínimos), SFS RD$232.230 (10), SVDS RD$464.460 (20). Salario mínimo de referencia: RD$23.223.",
    PTOP, "mediante la Resolución 01-2025, fue fijado el monto del salario mínimo nacional para el cálculo de los topes de cotización del Régimen Contributivo, el cual asciende a RD 23,223.00, con efectividad a partir del 1 de febrero de 2026 ... Seguro de Riesgos Laborales, RD 92,892.00; Seguro Familiar de Salud, RD 232,230.00, y Seguro de Vejez, Discapacidad y Sobrevivencia (pensiones), RD 464,460.00")
add(T, "El 0,4 % del Fondo de Solidaridad Social figura DENTRO del 9,97 % total del SVDS, no como aporte adicional del empleador: ese total se distribuye en 8,40 % a la cuenta individual, hasta 0,95 % para discapacidad y sobrevivencia, 0,4 % al FSS, 0,07 % SIPEN, 0,1 % TSS y 0,05 % DIDA.",
    DIDA, "(sin cita literal utilizable: la extracción de texto del PDF intercala las dos columnas de la revista, de modo que la frase del 0,4 % no es contigua; el dato proviene de la tabla de distribución del 9,97 %)", "NO_VERIFICABLE",
    "Confirmar contra el texto de la Ley 87-01 antes de publicar; mientras tanto, no sumar 0,4 % aparte al costo patronal")
add(T, "El SRL tiene un tope legal de cuota variable de hasta 0,6 % (art. 199 de la Ley 87-01); en la práctica se aplica de 0,1 % a 0,3 % por acuerdo entre empleadores y Gobierno.",
    DIDA, "Nota: el Art. 199 de la Ley 87-01, específica que la cuota adicional variable es hasta 0.6%. Hasta 0.3%, es el resultado del acuerdo a que arribaron los empleadores con el gobierno para posibilitar el inicio del SFS.", "MATIZADO",
    "La ley permite hasta 0,6 %; el rango operativo publicado por la TSS es 0,1 %-0,3 %")
add(T, "INFOTEP: 1 % de los salarios pagados mensualmente a cargo de la empresa y 0,5 % deducible de las utilidades anuales que reciben los trabajadores (art. 24 de la Ley 116-80).",
    INFOT, "el financiamiento del INFOTEP se realiza mediante las fuentes consignadas en el Art. 24 de su ley de creación, la cual establece sendos aportes obligatorios del 1 porciento de los salarios pagados mensualmente por las empresas con fines lucrativos, y del 0.5 porciento deducible de las utilidades anuales que los trabajadores reciben de sus empleadores.")
add(T, "Salario mínimo 2026 del sector privado no sectorizado desde el 1 de febrero de 2026: grandes RD$29.988,00; medianas RD$27.489,60; pequeñas RD$18.421,20; micro RD$16.993,20 (Resolución CNS-01-2025, segunda etapa del 20 %).",
    MT8, "a partir del día 1 de febrero de 2026 entró en vigor un aumento de un 8 por ciento del salario mínimo ... los trabajadores de las empresas grandes tendrán un salario de 29,988.00 ... los de las medianas 27,489.60 ... las pequeñas 18,421.20 ... y las micro 16,993.20")
add(T, "Vigilantes de empresas de guardianes privados: RD$24.633,00 mensuales desde el 1 de febrero de 2026; trabajadores del campo: RD$714,60 diarios por jornada de 8 horas.",
    CNS, "la suma de ... (RD$24,633.00) mensuales, para los trabajadores que prestan servicios como vigilantes en las empresas de guardianes privados ... SETECIENTOS CATORCE PESOS DOMINICANOS CON 60/100 (RD$714.60) diarios", "MATIZADO",
    "Texto de la Resolución CNS-01-2025 reproducido en un boletín de firma privada; las cuatro cifras principales sí están confirmadas en el comunicado del Ministerio de Trabajo")
add(T, "Zonas francas: RD$20.875,00 desde el 1 de junio de 2026 (CNS-03-2025). Hoteles y casinos: RD$21.840,00 para 151 trabajadores o más y RD$18.409,30 para 150 o menos, desde el 1 de junio de 2026 (CNS-04-2025).",
    EY, "Resolución Núm. CNS-03-2025 ... Zona Franca Salario mensual: 20,875.00 ... CNS-04-2025 ... Hoteles y Casinos 151 trabajadores o más Salario mensual: 21,840.00; 150 trabajadores o menos Salario mensual: 18,409.30", "MATIZADO",
    "Cifras tomadas de un resumen de firma internacional; no se abrió el PDF de las resoluciones CNS-03-2025 ni CNS-04-2025")
add(T, "Preaviso (art. 76): 7 días de 3 a 6 meses; 14 días de más de 6 meses hasta 1 año; 28 días después de 1 año.",
    CTRA, "La parte que ejerce el derecho de desahucio debe dar aviso previo a la otra, de acuerdo con las reglas siguientes: 1. Después de un trabajo continuo no menor de tres meses ni mayor de seis, con un mínimo de siete días de anticipación; 2. Después de un trabajo continuo que exceda de seis meses y no sea mayor de un año, con un mínimo de catorce días de anticipación; 3. Después de un año de trabajo continuo, con un mínimo de veintiocho días de anticipación.")
add(T, "Si se omite el preaviso o es insuficiente, se paga una indemnización sustitutiva igual a la remuneración del plazo omitido (art. 79).",
    CTRA, "La parte que omita el preaviso o lo otorgue de modo insuficiente debe pagar a la otra una indemnización sustitutiva equivalente a la remuneración que correspondería al trabajador durante los plazos señalados por el artículo 76.")
add(T, "Cesantía (art. 80): 6 días de 3 a 6 meses; 13 días de 6 meses a 1 año; 21 días por año de 1 a 5 años; 23 días por año desde 5 años. La fracción mayor de 3 meses se paga con los ordinales 1 y 2. No hay tope legal de años.",
    CTRA, "1. Después de un trabajo continuo no menor de tres meses ni mayor de seis, una suma igual a seis días de salario ordinario; 2. Después de un trabajo continuo no menor de seis meses ni mayor de un año, una suma igual a trece días de salario ordinario; 3. Después de un trabajo continuo no menor de un año ni mayor de cinco, una suma igual a veintiún días de salario ordinario, por cada año de servicio prestado; 4. Después de un trabajo continuo no menor de cinco años, una suma igual a veintitrés días de salario ordinario, por cada año de servicio prestado. Toda fracción de un año, mayor de tres meses, debe pagarse de conformidad con los ordinales 1o. y 2o. de este artículo.")
add(T, "Vacaciones (art. 177): 14 días laborables con salario de 1 a 5 años; 18 días desde 5 años.",
    CTRA, "Los empleadores tienen la obligación de conceder a todo trabajador un período de vacaciones de catorce (14) días laborables con disfrute de salario ... 1. Después de un trabajo continuo no menor de un año ni mayor de cinco, catorce días de salario ordinario; 2. Después de un trabajo continuo no menor de cinco años, dieciocho (18) días de salario ordinario.")
add(T, "Regalía pascual (art. 219): duodécima parte del salario ordinario del año calendario, con tope de cinco salarios mínimos; se paga a más tardar el 20 de diciembre (art. 220).",
    CTRA, "el salario de Navidad, consistente en la duodécima parte del salario ordinario devengado por el trabajador en el año calendario ... en ningún caso el salario de Navidad será mayor del monto de cinco salarios mínimos legalmente establecido.")
add(T, "Las indemnizaciones de preaviso y cesantía no pagan ISR, no son embargables y deben pagarse dentro de los 10 días siguientes a la terminación del contrato; por cada día de retardo se debe un día de salario (art. 86).",
    CTRA, "Las indemnizaciones por omisión del preaviso y por el auxilio de cesantía no están sujetas al pago del impuesto sobre la renta, ni son susceptibles de gravamen, embargo, compensación, traspaso o venta ... Dichas indemnizaciones deben ser pagadas al trabajador en un plazo de diez días, a contar de la fecha de la terminación del contrato. En caso de incumplimiento, el empleador debe pagar, en adición, una suma igual a un día del salario devengado por el trabajador por cada día de retardo.")
add(T, "Despido: debe comunicarse con indicación de causa al trabajador y al Departamento de Trabajo dentro de las 48 horas siguientes; si no se hace, se reputa sin justa causa (arts. 91 y 93).",
    CTRA, "En las cuarenta y ocho horas siguientes al despido, el empleador lo comunicará, con indicación de causa, tanto al trabajador como al Departamento de Trabajo o a la autoridad local que ejerza sus funciones. ... El despido que no haya sido comunicado a la autoridad de trabajo correspondiente en la forma y en el término indicado en el artículo 91, se reputa que carece de justa causa.")
add(T, "Desahucio: se comunica por escrito al trabajador y dentro de las 48 horas siguientes se participa al Departamento de Trabajo (art. 77).",
    CTRA, "El desahucio se comunicará por escrito al trabajador y dentro de las cuarenta y ocho horas siguientes se participará al Departamento de Trabajo o a la autoridad local que ejerza sus funciones, mediante carta depositada en estas oficinas.")

# ---------------- BLOQUE 5: FORMULARIOS 606/607/608 ----------------
T = "5. Formularios 606, 607 y 608"
add(T, "606 = formato de envío de compras de bienes y servicios: costos y gastos para ISR, adelantos usados como crédito de ITBIS, retenciones de ITBIS e ISR a terceros y percepciones.",
    FMT, "Se utiliza para enviar las informaciones relativas a los costos y gastos para fines del Impuesto Sobre la Renta (ISR), los adelantos utilizados como créditos del Impuesto a las Transferencias de Bienes Industrializados y Servicios (ITBIS) y las retenciones del ITBIS e ISR realizadas a terceros.")
add(T, "607 = formato de envío de ventas de bienes y servicios. Los contribuyentes acogidos al PST están excluidos de remitirlo (Reglamento 758-08).",
    FMT, "Se utiliza para enviar las informaciones relativas a las ventas y operaciones efectuadas por el contribuyente ... Nota 1: los contribuyentes acogidos al Procedimiento Simplificado de Tributación (PST) están excluidos de la remisión de este formato de conformidad con el reglamento 758-08.")
add(T, "608 = formato de envío de comprobantes fiscales anulados: NCF anulados en el período y razón de la anulación.",
    FMT, "Es el que deben utilizar todos los contribuyentes para remitir de manera mensual un reporte conteniendo los números de comprobantes fiscal que fueron anulados durante el periodo, especificando las razones de la anulación de los mismos.")
add(T, "Plazo de los tres formatos: mensual, a más tardar los días 15 de cada mes (primeros 15 días del mes siguiente, art. 8 de la Norma General 07-2018).",
    PAGOS, "Formato de envió 606 ... A más tardar los días 15 de cada mes. Formato de envió 607 ... A más tardar los días 15 de cada mes. Formato de envió 608 ... A más tardar los días 15 de cada mes.")
add(T, "El 606 debe remitirse antes del vencimiento del IT-1 para que la DGII acepte los adelantos usados como crédito.",
    FMT, "El formato 606 requiere ser previamente validado por la institución, por lo que deberá ser remitido antes de la fecha límite de presentación de la declaración del Impuesto sobre Transferencias de Bienes Industrializados (ITBIS), a los fines de que sean aceptados los adelantos utilizados como créditos.")
add(T, "Los formatos se envían aunque no haya operaciones (declaraciones en cero) y el 607 deja de ser obligatorio para quien emite facturas electrónicas.",
    GNUEV, "El Formato 607 se usa para enviar las ventas de bienes y servicios. Si emites facturas electrónicas no tienes la obligación de remitir este formato. El Formato 608 se usa para enviar los comprobantes fiscales anulados. El envío de estos formatos es obligatorio aunque no tengas operaciones. Se remite mensualmente, a más tardar el día 15 de cada mes.", "MATIZADO",
    "La dispensa del 607 se afirma en una guía de la DGII para nuevos contribuyentes, no en la Norma General 07-2018")

# ---------------- NO VERIFICABLES (datos que circulan y no se pudieron leer) ----------------
T = "6. Datos en circulación que NO se pudieron verificar"
add(T, "Salario mínimo de restaurantes, bares, cafés y afines (Resolución CNS-04-2025) de RD$21.000 mensuales que figuraba en la base anterior: no se localizó la resolución ni una fuente oficial que lo respalde.",
    EY, "(sin cita: EY solo publica hoteles y casinos — RD$21,840.00 para 151 trabajadores o más y RD$18,409.30 para 150 o menos — y zonas francas RD$20,875.00, sin mencionar una tarifa de RD$21.000 para restaurantes)", "NO_VERIFICABLE",
    "No publicar RD$21.000 hasta abrir la CNS-04-2025")
add(T, "Aumento escalonado del 20 % en tarifas diarias por hora-hombre de la construcción (CNS-04-2026) con segunda etapa al 01-06-2027: no se abrió ninguna resolución del CNS sobre construcción.",
    CNS, "(sin cita verificada: el PDF revisado es la CNS-01-2025 y no trata construcción)", "NO_VERIFICABLE",
    "Falta la resolución sectorial de construcción")
add(T, "Tasa de interés indemnizatorio fijada por la DGII para 2026 conforme al art. 27 del Código Tributario reformado: no se localizó el acto administrativo que publica el porcentaje anual.",
    ISR, "(sin cita: la página de ISR y la Guía 7 de ITBIS siguen publicando 1.10% mensual sin indicar el acto que fija la tasa del año)", "NO_VERIFICABLE",
    "Mientras no aparezca, citar el 1,10 % como dato de la DGII, nunca como tasa legal fija")

out = {
    "titulo": "Verificación de cifras y plazos normativos 2026 — República Dominicana",
    "fecha_verificacion": FV,
    "verificado_por": "Hermes Agent (subagente de verificación)",
    "alcance": "Facturación electrónica, ISR, ITBIS, seguridad social y derecho laboral, formularios 606/607/608",
    "regla_de_estado": "CONFIRMADO = cita literal leída en el acto normativo o página oficial; MATIZADO = confirmado pero depende de condición (segmento, fecha, tamaño) o la fuente es reproducción/secundaria; NO_VERIFICABLE = no se pudo leer la fuente.",
    "corpus_local": "C:/Users/danaa/sad-dom/data/investigacion/_src/ (PDF y HTML descargados el 2026-10-29)",
    "hechos": F
}

base = "C:/Users/danaa/sad-dom/data/investigacion"
with open(base + "/facts_dom_verificacion_2026.json", "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=2)

c = collections.Counter(x["estado"] for x in F)
print(len(F), dict(c))

# ---- Markdown ----
rows = []
for x in F:
    tema = x["tema"]
    dato = x["dato"].replace("|", "/")
    cita = x["cita_textual"].replace("|", "/")
    if len(cita) > 320:
        cita = cita[:317] + "..."
    icon = {"CONFIRMADO": "CONFIRMADO", "MATIZADO": "MATIZADO", "NO_VERIFICABLE": "NO VERIFICABLE"}[x["estado"]]
    rows.append(f"| {tema} | {dato} | **{icon}** | [{x['fuente_url'].split('/')[2]}]({x['fuente_url']})<br><sub>{cita}</sub> |")

md = f"""# Verificación de cifras y plazos normativos 2026 — República Dominicana

**Fecha de verificación:** {FV} · **Hechos:** {len(F)} · **CONFIRMADOS:** {c['CONFIRMADO']} · **MATIZADOS:** {c['MATIZADO']} · **NO VERIFICABLES:** {c['NO_VERIFICABLE']}

Fuente de verdad para la Estación 4 (QA) del pipeline SAD DOM. Toda cifra que un artículo cite debe estar
aquí con su cita literal. Corpus descargado en `C:/Users/danaa/sad-dom/data/investigacion/_src/`.

## Tabla: tema | dato | estado | fuente (con cita literal)

| Tema | Dato | Estado | Fuente y cita |
|---|---|---|---|
""" + "\n".join(rows) + """

## Las 5 contradicciones o datos dudosos más importantes

1. **La página oficial del calendario de e-CF sigue publicando el 15 de mayo de 2026** para Pequeños, Micros y
   no clasificados. Esa fecha **ya no rige**: el Aviso 06-26 (6 de mayo de 2026) otorgó seis meses, o sea
   **15 de noviembre de 2026**, y de forma automática. Cualquier artículo que copie la página de la DGII publica
   una fecha vencida.
2. **La prórroga de los Grandes Locales y Medianos no es automática ni nació del Aviso 06-26.** El Aviso 12-25
   (15 de mayo de 2025) les dio seis meses, pero **solo a quienes estaban en proceso y habían depositado el
   Formulario de Solicitud**. El plazo de ese segmento venció el 15 de noviembre de 2025 y su emisión exclusiva
   de e-CF arranca el **1 de noviembre de 2026** (Aviso 14-26).
3. **El recargo por mora del 3 % no aplica a deudas viejas.** La DGII precisa que el 3 % corre **a partir de
   julio de 2026**; para deudas anteriores a junio de 2026 sigue el esquema de **10 % el primer mes + 4 % por
   cada mes subsiguiente**. Escribir «3 %» sin la transición cambia la liquidación de intereses de un cliente.
4. **El interés indemnizatorio está en contradicción abierta.** La Ley 30-26 (art. 6) lo redefinió como la tasa
   activa promedio de los bancos múltiples **más 30 puntos básicos**, fijada cada enero por la DGII; pero la
   Guía 7 de ITBIS y la página de ISR siguen publicando **1,10 % mensual**. No se localizó la comunicación de
   la tasa 2026: se recomienda citar «1,10 % según la DGII» y no presentarlo como tasa legal fija.
5. **Tres trampas de tabla.** (a) El **0,4 % del Fondo de Solidaridad Social** no es un aporte adicional:
   forma parte del 9,97 % del SVDS y sumarlo aparte infla el costo patronal (queda como NO VERIFICABLE
   porque el PDF del DIDA no permite cita literal). (b) El salario mínimo de **hoteles y casinos de
   RD$21.840** aplica solo a **151 trabajadores o más**; con 150 o menos es **RD$18.409,30**. (c) El art. 345
   del Código Tributario, leído aislado, hace creer que el ITBIS general es 16 % desde 2015: la tasa vigente
   es **18 %** y el 16 % es una lista cerrada de productos.

## Lo que sigue sin verificarse

- Las resoluciones **CNS-03-2025 (zonas francas)** y **CNS-04-2025 (hoteles, casinos y restaurantes)** no se
  abrieron en PDF oficial: sus montos figuran como MATIZADO con fuente secundaria. El dato de **restaurantes,
  bares y cafés** que circulaba en la base anterior (RD$21.000) **no se pudo confirmar** y no debe publicarse.
- El **Aviso 14-26** es un PDF escaneado sin capa de texto: la cita proviene de OCR y así se anota; conviene
  re-verificarlo contra el original antes de citarlo en un artículo con nota al pie.
- La **tasa de interés indemnizatorio 2026** publicada por la DGII no se localizó como acto administrativo.
- El **0,4 % del Fondo de Solidaridad Social** dentro del 9,97 % del SVDS: el PDF del DIDA intercala columnas
  y no admite cita literal; verificar contra la Ley 87-01.

## Método y control de calidad

1. Descarga directa con User-Agent de navegador (los PDF escaneados y el bloqueo 403 se resolvieron con
   `r.jina.ai` cuando hizo falta); texto extraído con `pdftotext -layout` y `pymupdf`.
2. Cada cita se comparó **literalmente** contra el texto descargado, ignorando tildes, puntuación y espacios
   (`check2.py`): las 74 citas con corpus descargado coinciden; las 2 restantes no tienen corpus local (Aviso 14-26,
   PDF escaneado leído por OCR, y cifras de zonas francas/hoteles de fuente secundaria).
3. Las citas de tablas o de páginas con salto de página se escriben por tramos literales unidos con `…`,
   nunca como una frase inventada que suene a la norma.
"""
with open(base + "/facts_dom_verificacion_2026.md", "w", encoding="utf-8") as fh:
    fh.write(md)
print("ok")
