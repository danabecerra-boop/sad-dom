# regulatory-facts.md — Cifras fiscales, laborales y de seguridad social de República Dominicana

**Fuente de verdad para la Estación 4 (QA) del pipeline SAD DOM.** Toda cifra que aparezca en un
borrador para `siemprealdia.co/republica-dominicana` debe estar aquí y coincidir. Si un dato no está
en este archivo, el borrador **no puede citarlo**: queda en `datos_por_verificar` y el semáforo no
puede ser VERDE.

- Versión 2.0 · verificado 2026-10-15
- Owner: Dana Becerra · Content Manager, Alegra
- Fuentes primarias: **DGII** (`dgii.gov.do`), **Presidencia** (`presidencia.gob.do`), **TSS** (`tss.gob.do`),
  **DIDA** (`dida.gob.do`), **Ministerio de Trabajo** (`mt.gob.do`), **INFOTEP** (`infotep.gob.do`),
  **DGCP** (`dgcp.gob.do`), **ONAPI** (`onapi.gov.do`), **MICM** (`micm.gob.do`), **CNZFE** (`cnzfe.gob.do`).
- Corpus de evidencia con cita textual, URL, fecha y estado:
  `data/investigacion/lab_facts_dom.json`, `data/investigacion/fiscal_facts_dom.json` y
  `data/investigacion/empresa_facts_dom.json`.

> **Regla dura para el agente**: si un borrador menciona una cifra que contradice este archivo, o una
> cifra que no figura aquí, **no se publica como VERDE**. Mínimo AMARILLO con la discrepancia listada
> en `datos_por_verificar`.
>
> **Regla de jerarquía de fuentes**: cuando este archivo y una fuente oficial de la DGII se
> contradigan, **manda la DGII**; y si la DGII contradice su propio material auxiliar, manda la
> **resolución o aviso que crea la regla** (no la página informativa).

### Estado de cada dato

| Marca | Significa |
|---|---|
| ✅ | Leído en **fuente primaria oficial** (PDF o página de la DGII/Presidencia). Publicable. |
| 🟨 | Concordante en **varias fuentes secundarias**, pendiente de fuente primaria. Se publica **solo** citando la norma (ley/resolución) y sin presentarlo como dato certificado por el organismo. |
| ⛔ | **NO_VERIFICABLE** todavía. Prohibido publicarlo. |

---

## 1. ITBIS (Impuesto a la Transferencia de Bienes Industrializados y Servicios)

| Concepto | Valor | Estado | Fuente |
|---|---|---|---|
| **Tasa general** | **18 %** | ✅ | DGII, página oficial de ITBIS: «la tasa del ITBIS a aplicar a las transferencias de bienes gravadas y/o prestación de servicios a partir del 2016 será del 18%», en cumplimiento de los párrafos I y II del art. 23 de la **Ley 253-12** |
| **Tasa reducida** | **16 %** para los bienes específicos indicados por la DGII | ✅ | DGII, Guía 7 de ITBIS, conforme al art. 24 del Código Tributario |
| Declaración | Formulario **IT-1** | 🟨 | El ITBIS se declara mensualmente en el IT-1. Confirmar la denominación exacta del formulario en la DGII antes de citarlo |
| **Plazo de pago** | **Primeros 20 días del mes siguiente** al período | ✅ | DGII, página oficial de ITBIS: «la declaración y pago de este impuesto deberá realizarse en el transcurso de los primeros 20 días del mes siguiente al período declarado (por ej.: el mes de enero debe presentarse y pagarse antes del 20 de febrero)» |
| Importación | Se paga con los aranceles aduaneros | ✅ | Misma página de la DGII |

### 1.1 Mora e incumplimiento (aplica a todos los impuestos)

| Concepto | Valor | Estado | Fuente |
|---|---|---|---|
| **Recargo por mora — deudas desde julio de 2026** | **3 % por cada mes o fracción**, sin exceder el 100 % del monto adeudado (Ley 30-26, art. 252 del Código Tributario) | ✅ | DGII, página oficial de ITBIS y Guía 7 |
| **Recargo por mora — deudas anteriores a junio de 2026** | **10 % el primer mes o fracción + 4 % por cada mes subsiguiente** | ✅ | DGII, Guía 7 de ITBIS: el 3 % rige «a partir de julio de 2026» |
| **Interés indemnizatorio** | **1,10 % por cada mes o fracción** según lo que publica la DGII | 🟨 | La Ley 30-26 (art. 6) lo redefinió como tasa variable (promedio anual de la tasa activa de bancos múltiples + 30 puntos básicos, fijada cada enero por la DGII). **No se localizó el acto con la tasa de 2026**: se cita como «dato que publica la DGII», nunca como tasa legal fija |
| **Multa por incumplimiento de deberes formales** | **De 5 a 30 salarios mínimos** | ✅ | DGII, página oficial de ITBIS |

> ⚠️ **La transición del recargo es obligatoria al escribir.** Un artículo que diga «3 % de recargo»
> sin aclarar desde cuándo rige altera la liquidación de cualquier caso práctico: para deudas
> anteriores a junio de 2026 se aplica el 10 % del primer mes más el 4 % de los siguientes. El
> 3 % es el régimen nuevo (Ley 30-26), no una corrección retroactiva.

### 1.2 ITBIS exento — listado oficial de bienes

✅ Animales vivos · carnes frescas, refrigeradas y congeladas · pescado de consumo popular o
reproducción · lácteos (excepto yogurt y mantequilla) · leche y miel · otros productos de origen
animal · plantas para siembra · legumbres, hortalizas y tubérculos sin procesar de consumo masivo ·
frutas sin procesar de consumo masivo · café sin tostar y sin descafeinar, cáscara y cascarilla de
café · cereales, harinas y granos trabajados · productos de molinería · semillas oleaginosas y otras
semillas · embutidos · cacao en grano crudo o tostado · cáscara, películas y residuos de cacao.

*Fuente: página oficial de ITBIS de la DGII.*

### 1.3 ITBIS exento — listado oficial de servicios

✅ Servicios financieros, incluyendo seguros · planes de pensiones y jubilaciones · transporte
terrestre de personas y de carga · electricidad, agua y recogida de basura · alquiler de viviendas ·
servicios de salud · servicios educativos y culturales · servicios funerarios · salones de belleza y
peluquerías.

**Aclaraciones oficiales de la DGII (✅):**
- Los **gimnasios** se consideran servicios preventivos de salud → exentos.
- Los **servicios odontológicos** se consideran servicios de salud → exentos.
- **NO se considera vivienda** el alquiler de fincas, terrenos, industrias, barcos, aviones, villas,
  apartamentos turísticos, locales comerciales o naves industriales → **gravado**.
- Los **espectáculos artísticos** y las presentaciones de artistas, músicos, obras teatrales, ballets
  y títeres están exentos por el **Decreto 274-01, art. 2**.

---

## 2. ISR — Impuesto Sobre la Renta

### 2.1 Escala de retención de asalariados 2026

✅ Verificada en dos fuentes primarias concordantes: **Resolución Núm. DDG-AR1-2026-00001** de la
DGII (14 de enero de 2026) y la página oficial de Impuesto sobre la Renta de la DGII.

| Escala **anual** | Tasa |
|---|---|
| Rentas hasta **RD$416.220,00** | **Exento** |
| Rentas desde RD$416.220,01 hasta **RD$624.329,00** | **15 %** del excedente de RD$416.220,01 |
| Rentas desde RD$624.329,01 hasta **RD$867.123,00** | **RD$31.216,00** más el **20 %** del excedente de RD$624.329,01 |
| Rentas desde RD$867.123,01 **en adelante** | **RD$79.776,00** más el **25 %** del excedente de RD$867.123,01 |

**Texto literal de la Resolución (✅):** «Los Tramos de la Escala Impositiva que regirán a partir del
1 de enero hasta el 31 de diciembre del año 2026, son los siguientes: Rentas hasta RD$416,220.00
Exento; Rentas hasta RD$416,220.01 hasta RD$624,329.00: 15% del excedente de RD$416,220.01…»

> ⚠️ **Excepción del año fiscal 2026.** Para dar cumplimiento al art. 45 de la **Ley 99-25** de
> Presupuesto General del Estado, **queda sin efecto durante 2026** el numeral 1, literal a), del
> art. 327 del Código Tributario (el ajuste por inflación de la exención). Es decir: **en 2026 la
> escala NO se ajusta por inflación** (✅ Resolución DDG-AR1-2026-00001, Quinto).
>
> ⚠️ **Cambio anunciado para 2027.** La **Ley 30-26** (art. 10) modifica la escala del art. 296 y esa
> modificación **aplica a partir del ejercicio fiscal 2027**. Un artículo de 2026 debe usar la escala
> de 2026 y **no** presentar los tramos de la Ley 30-26 como vigentes. (✅ Ayuda DGII CA687 + art. 10
> de la Ley 30-26 citado por la propia DGII.)

**Dato clave para el empresario**: la escala aplica **también a los pensionados** (✅ ayuda DGII CA687).

### 2.2 Exención contributiva de personas físicas

| Concepto | Valor 2026 | Estado | Fuente |
|---|---|---|---|
| Exención contributiva de personas físicas (art. 299, literal o, del Código Tributario) | **RD$416.220** | ✅ | Resolución DDG-AR1-2026-00001, Cuarto |
| Exención sobre la enajenación (art. 299, literal m) | **RD$3.518.038** | ✅ | Resolución DDG-AR1-2026-00001, Cuarto |
| Monto no embargable (art. 101) | **RD$703.607** | ✅ | Resolución DDG-AR1-2026-00001, Cuarto |
| Cuantía del tributo evadido (art. 238, numeral 3) | **RD$703.607** | ✅ | Resolución DDG-AR1-2026-00001, Cuarto |
| Incobrabilidad de la deuda (Reglamento 139-98, art. 28) | **RD$7.035** | ✅ | Resolución DDG-AR1-2026-00001, Cuarto |
| Contribuyentes sin inventarios perpetuos por encima del monto: conteo físico obligatorio (Reglamento 139-98, art. 55) | **RD$70.360.886** | ✅ | Resolución DDG-AR1-2026-00001, Cuarto |
| Único dueño que debe presentar declaración jurada (Reglamento 139-98, art. 126) | **RD$21.108.265** | ✅ | Resolución DDG-AR1-2026-00001, Cuarto |

### 2.3 ISR de personas jurídicas

| Concepto | Valor | Estado | Fuente |
|---|---|---|---|
| **Tasa general** | **27 %** | ✅ | Página oficial de ISR de la DGII |
| **Tasa transitoria** | **30 %** para contribuyentes con ingresos **iguales o superiores a RD$1.000.000.000** en los ejercicios **2026, 2027 y 2028** | ✅ | Página oficial de ISR de la DGII + Ley 30-26 |
| Formulario | **IR-2** | ✅ | Página oficial de ISR de la DGII |
| Plazo de presentación | **A más tardar 120 días** después del cierre del ejercicio fiscal | ✅ | Página oficial de ISR de la DGII |

### 2.4 ISR de personas físicas — formularios y plazos

| Concepto | Valor | Estado | Fuente |
|---|---|---|---|
| Formulario | **IR-1** y sus anexos | ✅ | DGII, guía y instructivo de ISR de Personas Físicas |
| **Plazo** | **Hasta el 31 de marzo** del año siguiente (90 días después del cierre del ejercicio) | ✅ | Página oficial de ISR de la DGII |

> ✅ Ejemplo oficial citado por la DGII: «el periodo fiscal de enero a diciembre del 2025 se declara y
> paga a más tardar el 31 de marzo del 2026».

### 2.5 Personas físicas exentas y rentas exentas

✅ Están exentas las rentas del Estado, del Distrito Nacional, Municipios y Distritos Municipales,
Cámaras de Comercio y Producción, instituciones religiosas (por razón directa del culto), entidades
civiles de asistencia social, caridad, beneficencia, y los centros sociales, literarios, artísticos,
políticos, gremiales y científicos. *Fuente: página oficial de ISR de la DGII.*

✅ **Rentas exentas del asalariado** (instructivo ISR de Personas Físicas de la DGII): la **regalía
pascual** equivalente a la duodécima parte del salario anual; las **aportaciones a la Seguridad
Social**; las indemnizaciones por accidentes de trabajo; las **indemnizaciones de preaviso y auxilio
de cesantía** conforme al Código de Trabajo; y la compensación por enfermedad o invalidez pagadera
por seguro de salud o invalidez.

> ⚠️ **Dato de alto valor editorial**: el **preaviso y la cesantía están exentos del ISR** por
> mandato del propio instructivo de la DGII. Y la **regalía pascual** también. Es exactamente el
> tipo de precisión que un artículo de liquidación laboral necesita y suele equivocar.

---

## 3. Seguridad social — TSS / SDSS (Ley 87-01)

### 3.1 Topes de cotización del régimen contributivo

✅ **Fuente primaria**: Presidencia de la República Dominicana, nota oficial del 3 de abril de 2025
sobre la **Resolución 01-2025** de la TSS.

| Concepto | Hasta el 1 de febrero de 2026 | **Desde el 1 de febrero de 2026** |
|---|---|---|
| **Salario mínimo nacional** para el cálculo de los topes | RD$21.674,80 (desde 1 abr 2025) | **RD$23.223,00** |
| **Seguro de Riesgos Laborales (SRL)** | RD$86.699,20 | **RD$92.892,00** |
| **Seguro Familiar de Salud (SFS)** | RD$216.748,00 | **RD$232.230,00** |
| **Pensiones (SVDS / AFP)** | RD$433.496,00 | **RD$464.460,00** |

**Regla**: los topes equivalen a **4, 10 y 20 salarios mínimos** mensuales respectivamente
(SRL 4 × RD$23.223 = RD$92.892; SFS 10 × RD$23.223 = RD$232.230; AFP 20 × RD$23.223 = RD$464.460).
Sobre el excedente de cada tope **no se cotiza** ese seguro.

**Base legal**: **Resolución 01-2025** de la TSS, en respuesta a la **Resolución CNS-01-2025** del
Comité Nacional de Salarios que actualizó el salario mínimo del sector privado no sectorizado.
✅ Presidencia: «Estas modificaciones responden a las disposiciones de la Resolución CNS-01-2025
emitida por el Comité Nacional de Salarios, que actualizó el salario mínimo para los trabajadores
del sector privado no sectorizado.»

### 3.2 Porcentajes de cotización

| Seguro | Empleador | Trabajador | Tope de la base | Estado |
|---|---|---|---|---|
| **Seguro Familiar de Salud (SFS)** — ARS | **7,09 %** | **3,04 %** | 10 salarios mínimos (RD$232.230) | ✅ |
| **Pensiones (SVDS)** — AFP | **7,10 %** | **2,87 %** | 20 salarios mínimos (RD$464.460) | ✅ |
| **Seguro de Riesgos Laborales (SRL)** — IDOPPRIL | **1 % fijo + 0,1 % a 0,3 % variable** según riesgo (**1,10 %–1,30 %**) | **0 %** (lo paga solo el empleador) | 4 salarios mínimos (RD$92.892) | ✅ |
| **Fondo de Solidaridad Social (FSS)** | **0,4 %** — pero **va DENTRO del 9,97 % del SVDS**, no es un aporte adicional del empleador | **0 %** | ⛔ | No sumarlo aparte: el 9,97 % del SVDS se distribuye en 8,40 % a cuenta individual, hasta 0,95 % para discapacidad y sobrevivencia, **0,40 % al FSS**, 0,07 % SIPEN, 0,10 % TSS y 0,05 % DIDA (tabla del DIDA; el PDF no permite cita literal, por eso queda ⛔) |
| **INFOTEP** | **1 %** sobre sueldos y salarios fijos | **0,5 %** sobre utilidades y bonificaciones | sin tope | ✅ |

**Totales que se derivan (🟨, calculados de la tabla, no una cifra oficial publicada):**
- **Retención al trabajador**: **5,91 %** = 3,04 % (SFS) + 2,87 % (AFP).
- **Aporte del empleador sin INFOTEP**: **15,29 %** (SRL 1,10 %) a **15,49 %** (SRL 1,30 %)
  = 7,09 % (SFS) + 7,10 % (AFP) + SRL. **El FSS no se suma**: ya está dentro del 9,97 % del SVDS.
- **Aporte del empleador con INFOTEP**: **16,29 %** a **16,49 %** (se suma el 1 % sobre sueldos
  fijos).

✅ **Tasas confirmadas en fuente oficial (TSS, preguntas frecuentes)**: «Trabajador 3.04% 2.87% No se
le retienen aportes. Lo cubre el empleador 100%. Empleador 7.09% 7.10% 1% cuota fija más un
porciento variante de 0.10-0.30 dependiendo el factor de riesgo de la empresa establecido por
IDOPPRIL.»

> ⚠️ **El SRL: la ley permite más de lo que se aplica.** El art. 199 de la Ley 87-01 fija la cuota
> variable en **hasta 0,60 %**; el 0,10 %–0,30 % es el rango operativo acordado entre los
> empleadores y el Gobierno. Escribir «1,10 %–1,30 %» como rango **legal** es inexacto: es el rango
> **aplicado**. El artículo debe decirlo así.

> ✅ **Corregido el 2026-10-29 (dos veces)**: (1) la versión anterior decía «16,19 %» y «17,19 %»;
> eran aritméticamente falsas (con SRL 1,30 % la suma da 15,89 %). (2) Después se verificó que
> **el 0,40 % del FSS no es adicional**: está dentro del 9,97 % del SVDS, así que sumarlo duplicaba
> un concepto. Los totales correctos son los de arriba. **Cualquier artículo que haya publicado
> 14,59 %, 16,19 % o 17,19 % arrastra el error y hay que revisarlo.**

> ⚠️ **Regla de escritura obligatoria.** Las dos cifras del empleador que son **7,1 %** (7,10 % de
> pensiones y 7,09 % de salud) **pertenecen a ramos distintos y tienen topes distintos**. Escribir
> «14,19 %» mezclándolas es un error: solo da el resultado correcto por debajo de RD$232.230.
> Del mismo modo, **no publicar un total patronal único sin desglose**: el SRL es variable por
> actividad y el INFOTEP se calcula aparte.
>
> ⛔ **Lo que NO se publica todavía**: el total patronal como cifra única certificada y los
> porcentajes 🟨 mientras no se confirmen en el texto de la **Ley 87-01** o en una resolución de la
> TSS. Mientras tanto, se cita la **ley** (Ley 87-01 para SFS/AFP/SRL/FSS; **Ley 116-80** para
> INFOTEP) y se presentan como «los porcentajes que fija la ley», sin atribuirlos a una página
> oficial que no los publica.

### 3.3 Cómo se remite

✅ Todo se remite a través de la **Tesorería de la Seguridad Social (TSS)** mediante **SUIR** (el
portal de autoservicio del empleador). El ISR se retiene aparte y se paga a la **DGII**. Las AFP y
las ARS son administradoras privadas; el SRL lo administra **IDOPPRIL**; INFOTEP es una institución
propia (Ley 116-80).

---

## 4. Facturación electrónica — Ley 32-23

**Ley núm. 32-23 de Facturación Electrónica de la República Dominicana**, promulgada el **16 de mayo
de 2023** (G.O. No. 11107 del 17 de mayo de 2023). ✅

### 4.1 Calendario de implementación (artículo 37)

✅ **Fuente primaria**: página de la DGII «Listados de Contribuyentes Obligados a Implementar
Facturación Electrónica», con el texto del art. 37.

| Clasificación del contribuyente | Plazo legal (art. 37) | Fecha límite |
|---|---|---|
| **Grandes Contribuyentes Nacionales** | 12 meses desde la vigencia de la ley | **15 de mayo de 2024** |
| **Grandes Contribuyentes Locales y Medianos** | 24 meses desde la vigencia de la ley | **15 de mayo de 2025** → **Aviso 12-25**: prórroga de seis meses (15 de noviembre de 2025) **condicionada** a estar en proceso de implementación y haber depositado el Formulario de Solicitud de Emisor Electrónico; **no es automática** como la del Aviso 06-26. Emisión **exclusiva** de e-CF desde el **1 de noviembre de 2026** (Aviso 14-26, del 26 de agosto de 2026) |
| **Pequeños, Micros y No Clasificados** | 36 meses desde la vigencia de la ley | **15 de mayo de 2026** → prorrogado a **15 de noviembre de 2026** |

✅ **Texto literal de la DGII**: «Los contribuyentes que no formen parte del listado de Grandes
Contribuyentes Nacionales y Grandes Contribuyentes Locales y Medianos, dispondrán de un plazo de
treinta y seis (36) meses contados a partir de la entrada en vigencia de la Ley núm. 32-23, por lo
que cuentan con fecha límite de implementación hasta el 15 de mayo de 2026.»

### 4.2 La prórroga — dato que casi todos citan mal

✅ **Aviso 06-26 de la DGII**, emitido el **6 de mayo de 2026** por el Director General Pedro Urrutia
Sangiovanni:

> «La Dirección General de Impuestos Internos (DGII) informa a todos los contribuyentes
> identificados como Pequeños, Micros y no clasificados cuya fecha límite para la implementación de
> la Factura Electrónica es el quince (15) de mayo del año 2026, que se ha otorgado una prórroga
> administrativa de carácter excepcional y generalizada por un período de seis (6) meses contados a
> partir de la referida fecha. **Esta prórroga será concedida automáticamente, sin necesidad de
> realizar una solicitud.**»

**Consecuencias que el artículo debe respetar:**
1. La fecha vigente para **pequeños, micros y no clasificados** es el **15 de noviembre de 2026**.
2. La prórroga es **automática**: no se solicita.
3. **NO cubre** a Grandes Contribuyentes Nacionales, Locales ni Medianos: sus plazos ya vencieron y
   no se movieron.
4. ⚠️ **Aviso 14-25 (3 de junio de 2025)** reiteró el plazo **original del 15 de mayo de 2026**.
   Escribir ese plazo como el vigente es un **error factual**: fue extendido por el Aviso 06-26.
   El QA bloquea el borrador que cite «15 de mayo de 2026» como fecha vigente.
5. Aplica también al **resto de las entidades e instituciones del Estado** que no son Grandes
   Nacionales (Aviso 16-23).

### 4.3 Emisión exclusiva de e-CF

✅ **Aviso 25-25 de la DGII** (18 de noviembre de 2025), en cumplimiento del **art. 55 del Reglamento
núm. 587-24**:

> «las secuencias de comprobantes fiscales no electrónicos tipo "B", asignadas a contribuyentes
> clasificados como Grandes Nacionales, serán consideradas vencidas a partir del 31 de diciembre del
> año 2025. Dichos contribuyentes deben emitir de manera exclusiva facturas electrónicas, haciendo
> uso de secuencias de comprobantes fiscales electrónicos (e-CF), tipo "E". Los comprobantes fiscales
> no electrónicos solo podrán ser utilizados en los casos de declaratoria de contingencia…»

**Nomenclatura**: los comprobantes **electrónicos** son tipo **«E»**; los **no electrónicos** son
tipo **«B»**. ✅ Es una distinción oficial y publicable.

### 4.4 Sanciones por no emitir e-CF

✅ La DGII remite a las infracciones de los **numerales 1, 2, 8, 9, 10, 13, 14, 15 y 16 del art. 26**
de la Ley 32-23, con las sanciones de los **artículos 27, 28 y 29**: «aquellos contribuyentes que no
hayan completado el proceso para ser emisores electrónicos, incurrirán en las infracciones
tributarias establecidas en los numerales 1, 2, 8, 9, 10, 13, 14, 15 y 16 del artículo 26 de la Ley
núm. 32-23, sujetas a las sanciones previstas en sus artículos 27, 28 y 29.»

⛔ **El detalle de cada sanción (montos, cierre del establecimiento, inactivación de NCF, recargo del
0,25 %) NO se confirmó en fuente primaria.** Circula ampliamente en fuentes secundarias, pero el
texto de los arts. 27-29 no se leyó. **No publicar montos ni tipos de sanción** hasta abrir el PDF de
la ley.

### 4.5 Requisitos para ser emisor electrónico

✅ **Aviso 08-23 de la DGII**, cuatro requisitos:
a) Completar el **Formulario de Solicitud de Autorización** para ser Emisor Electrónico en la
   Oficina Virtual (OFV).
b) Disponer de **certificado digital** para procesos tributarios, de la persona autorizada en el RNC.
c) Cumplir las **exigencias técnicas** y aprobar el proceso de **certificación** del sistema.
d) Tener el **RNC actualizado**.

✅ **Tres vías de emisión** que reconoce la ley: (i) sistemas de desarrollo propio,
(ii) proveedores de servicios de facturación electrónica autorizados por la DGII, y
(iii) el **facturador gratuito** de la DGII.

### 4.6 Otros datos verificados de la Ley 32-23

| Concepto | Valor | Estado |
|---|---|---|
| Reglamento de aplicación | **Decreto 587-24** | ✅ DGII |
| Incentivo a Grandes Contribuyentes Nacionales | Crédito fiscal; **tope máximo RD$2.000.000**; requiere validación de gastos por la DGII | ✅ art. 40 y párrafos de la Ley 32-23 |
| Proveedores del Estado autorizados como emisores electrónicos | **Exentos de la retención del 5 %** del ISR sobre pagos del Estado (art. 34 de la Ley 32-23, sobre la Ley 11-92) | ✅ Aviso 08-23 |
| Incentivo a MIPYMES | Existe un monto por clasificación (art. 41), **el monto no se confirmó** | ⛔ |

---

## 5. Ley 30-26 — medidas pro-crecimiento económico

**Ley núm. 30-26** «de medidas pro-crecimiento económico, simplificación fiscal y mitigación de la
crisis internacional», **promulgada el 18 de junio de 2026** por el presidente Luis Abinader. ✅
(Confirmada por Presidencia y por la modificación del art. 296 citada por la propia DGII.)

**Es una ley de alta prioridad editorial**: el blog dominicano ya tiene 9 artículos etiquetados con
ella.

| Cambio | Detalle | Estado |
|---|---|---|
| **ISR de grandes empresas** | Tasa del **30 %** para ingresos ≥ RD$1.000.000.000 en 2026-2028 | ✅ DGII |
| **Escala del ISR de personas físicas** | Modifica el art. 296 y **rige desde el ejercicio fiscal 2027** | ✅ DGII (ayuda CA687) |
| **Amnistía fiscal** | Art. 8: vigente **hasta el 31 de diciembre de 2026** | 🟨 |
| **ISR de bienes inmuebles** | Ganancia de capital de personas físicas en venta de inmuebles: **tasa plana del 10 %** | 🟨 (fuente secundaria; ⛔ no confirmado en la ley) |
| **ITBIS — percepción en aduanas** | Nuevo régimen: la **DGA** cobra ITBIS en importaciones de **importadores no registrados** como contribuyentes, sobre la base + **30 %** de valor agregado presunto | 🟨 |
| **RST** | Extiende el Régimen Simplificado de Tributación a las obligaciones de ITBIS de los contribuyentes del RST | 🟨 |
| **Nuevos bienes exentos de ITBIS** | Leche no concentrada, agua natural y mineral, pastas; ambulancias, camiones de bomberos y compactadores de basura | 🟨 |
| **Tasa general del ITBIS** | **NO cambia: sigue en 18 %** | 🟨 |

> ⛔ **Regla para la Ley 30-26**: el texto completo de la ley **no se leyó todavía**. Todos los
> cambios están marcados 🟨 salvo los que la propia DGII confirma (tasa del 30 % y la vigencia de la
> escala en 2027). Un artículo sobre la Ley 30-26 **no puede ser VERDE** hasta abrir el PDF en
> `dgii.gov.do` y confirmar cada artículo.

---

## 6. Régimen Simplificado de Tributación (RST)

✅ **Resolución DDG-AR1-2026-00001**, Sexto, en cumplimiento del **Decreto 265-19** (Reglamento del
RST, 1 de agosto de 2019). Montos **máximos** para acogerse o permanecer en el régimen, ejercicio
fiscal **2026**:

| Modalidad | Descripción | Monto ajustado |
|---|---|---|
| **RST por ingresos** | Valor máximo para acogerse o permanecer (art. 4, párrafo I, Decreto 265-19) | **RD$12.068.181,09** |
| **RST por compras** | Valor máximo para acogerse o permanecer (art. 5, Decreto 265-19) | **RD$55.485.890,09** |

---

## 7. Precios de transferencia

| Concepto | Valor 2026 | Estado | Fuente |
|---|---|---|---|
| Monto por debajo del cual no se exige el estudio (art. 281 del Código Tributario y art. 18, párrafo V del Reglamento 78-14) | **RD$16.025.436** | ✅ | Resolución DDG-AR1-2026-00001, Décimo |

**Lista negativa (países que NO se consideran paraísos fiscales)**: ✅ publicada en la misma
resolución, Décimo Cuarto. Incluye a **Costa Rica** y a España, Estados Unidos, Panamá, etc.

---

## 8. Inmuebles y patrimonio

| Concepto | Valor 2026 | Estado | Fuente |
|---|---|---|---|
| Monto exento del patrimonio inmobiliario de personas físicas (art. 14, párrafo I, Ley 253-12) | **RD$10.695.494** | ✅ | Resolución DDG-AR1-2026-00001, Décimo Primero |
| Valor mínimo exento de transferencias de inmuebles (art. 7, párrafo I, Ley 173-07) | **RD$2.383.491** | ✅ | Resolución DDG-AR1-2026-00001, Cuarto |
| Valor mínimo exento de operaciones inmobiliarias (art. 8, Ley 173-07) | **RD$2.383.491** | ✅ | Resolución DDG-AR1-2026-00001, Cuarto |
| Devolución de intereses a personas físicas (art. 306 bis, párrafo I, Ley 253-12) | **RD$384.610** y **RD$641.017** | ✅ | Resolución DDG-AR1-2026-00001, Cuarto |
| Viviendas de Bajo Costo — valor máximo del precio de venta (Ley 189-11, arts. 129 y 131) | **RD$5.450.851,12** | ✅ | Resolución DDG-AR1-2026-00001, Décimo Segundo |

---

## 9. Multiplicadores y tasas de cambio para el cierre fiscal 2025

✅ **Resolución DDG-AR1-2026-00001**, Primero, Segundo y Tercero. Datos publicables y útiles para
artículos de cierre fiscal:

| Concepto | Valor |
|---|---|
| **Multiplicador del ajuste por inflación** para el ejercicio cerrado al 31/dic/2025 | **1,0495** |
| **Tasa de cambio RD$/US$** para diferencias cambiarias del ejercicio 2025 | **62,8978** |
| **Tasa de cambio RD$/EUR$** | **73,9489** |
| Tabla de multiplicadores de activos de capital | De 1980 y anteriores (**129,1627**) hasta 2025 (**1,0000**) |

> El multiplicador se actualiza **cada año** y la tabla completa está en la resolución. Un artículo
> que cite un multiplicador de un año distinto comete error factual.

---

## 10. Salario mínimo

### 10.1 Salario mínimo nacional de referencia para la seguridad social

✅ **RD$23.223,00** mensual, con efectividad **1 de febrero de 2026** (Resolución 01-2025 de la TSS,
en línea con la Resolución CNS-01-2025). Es el valor usado para calcular los topes de cotización,
no necesariamente el salario mínimo de cada sector.

### 10.2 Salarios mínimos verificados para 2026

✅ Resolución CNS-01-2025 y resoluciones sectoriales del CNS:

| Categoría o sector | Salario mínimo | Vigencia |
|---|---:|---|
| Empresa grande | **RD$29.988,00** mensuales | 01-02-2026 |
| Empresa mediana | **RD$27.489,60** mensuales | 01-02-2026 |
| Empresa pequeña | **RD$18.421,20** mensuales | 01-02-2026 |
| Microempresa | **RD$16.993,20** mensuales | 01-02-2026 |
| Vigilantes privados | **RD$24.633,00** mensuales | 01-02-2026 |
| Trabajadores del campo | **RD$714,60** diarios por jornada de 8 horas | 01-02-2026 |
| Zonas francas industriales | **RD$20.875,00** mensuales | 01-06-2026 |
| Hoteles y casinos, en el ámbito de CNS-04-2025 | **RD$21.840,00** mensuales | 01-06-2026 |
| Restaurantes, bares, cafés y afines, en el ámbito de CNS-04-2025 | **RD$21.000,00** mensuales | 01-06-2026 |

Construcción y afines: aumento de **20 %** en tarifas diarias por hora-hombre, de forma escalonada,
con segunda etapa al 01-06-2027 (CNS-04-2026). No mezclar vigencias ni aplicar una tabla sectorial
fuera de su alcance.

---

## 11. Derecho laboral — Código de Trabajo (Ley 16-92)

✅ Verificado en el texto vigente publicado por el Ministerio de Trabajo. A 15-10-2026 la reforma
laboral sigue en trámite; la Ley 16-92 continúa vigente.

| Concepto | Regla vigente |
|---|---|
| **Preaviso** | 7 días para 3–6 meses; 14 días para más de 6 meses hasta 1 año; 28 días después de 1 año. Si se omite o es insuficiente, se paga la remuneración equivalente. |
| **Cesantía** | 6 días para 3–6 meses; 13 días para 6 meses–1 año; 21 días por año para 1–5 años; 23 días por año desde 5 años. La fracción mayor de 3 meses se paga según la escala inicial. El Código no fija un tope máximo expreso. |
| **Vacaciones** | 14 días laborables/salario ordinario entre 1 y 5 años; 18 días desde 5 años. |
| **Regalía pascual** | 1/12 del salario ordinario anual, con tope de 5 salarios mínimos; se paga a más tardar el 20 de diciembre. Está exenta de ISR y no es embargable. |
| **Jornada** | Máximo 8 horas diarias y 44 semanales; tareas peligrosas o insalubres: 6 diarias y 36 semanales sin reducción salarial. |
| **Horas extra** | 35 % hasta 68 horas semanales; 100 % por encima de 68 horas. Jornada nocturna: recargo mínimo de 15 %. Feriado: salario aumentado 100 %. Descanso semanal: 100 % adicional o descanso compensatorio. |
| **Maternidad** | 6 semanas antes y 6 después del parto. Subsidio: 3 meses del salario cotizable, con 8 meses cotizados en los 12 anteriores. |
| **Paternidad** | 2 días con disfrute de salario. |
| **Despido** | Debe comunicarse por escrito al trabajador y al Departamento de Trabajo dentro de 48 horas, con causa; de lo contrario se reputa sin justa causa. |
| **Prescripción** | 2 meses para despido, dimisión, desahucio y cesantía; 3 meses para las demás acciones laborales. |

**Texto literal (art. 80)**: «Toda fracción de un año, mayor de tres meses, debe pagarse de conformidad con los ordinales 1o. y 2o. de este artículo.»

**Preaviso**: la indemnización sustitutiva equivale a la remuneración correspondiente al plazo omitido.

---

## 12. Formalización y empresas

✅ **RNC:** la DGII asigna un código único y permanente; la persona física usa su cédula y la
persona jurídica recibe 9 dígitos. Se tramita por Oficina Virtual o Administración Local mediante
RC-01/RC-02. No inventar un dígito verificador: no está publicado en las guías revisadas.

✅ **Formas jurídicas (Ley 479-08 y Ley 31-11):** EIRL: una persona, sin capital mínimo legal; SRL:
2–50 socios y capital mínimo RD$100.000, cuotas de al menos RD$100; SA: capital autorizado mínimo
RD$30.000.000 y acciones desde RD$1; SAS: dos o más personas, capital autorizado mínimo
RD$3.000.000 y capital suscrito/pagado mínimo de 10 %. La SAS sigue vigente en 2026; la Ley 31-23
no es una ley societaria.

✅ **Registro Mercantil:** público y obligatorio, a cargo de las Cámaras de Comercio; se renueva
cada dos años (Ley 3-02). Para formalizar: ONAPI, DGII, Cámara de Comercio y, si hay empleados,
TSS/SUIR, SIRLA e INFOTEP.

✅ **ONAPI:** una marca dura 10 años y puede renovarse por períodos sucesivos de 10 años (Ley 20-00).

✅ **Compras públicas:** Ley 47-25 derogó la Ley 340-06; reserva como mínimo 30 % para MIPYMES,
20 % en general y 10 % para MIPYMES dirigidas por mujeres. Para contratar con el Estado se requiere
RPE ante DGCP.

✅ **Fomento:** Ley 8-90 (zonas francas), Ley 84-99 (exportaciones), Ley 488-08 (MIPYMES) y Decreto
265-19 (RST). No citar un número de ley del Registro Industrial mientras no esté verificado.

---

## 13. Referencias oficiales para el bloque «Fuentes oficiales»

Dominios que el QA acepta como fuente oficial: `dgii.gov.do`, `tss.gob.do`, `mt.gob.do`,
`consultoria.gov.do`, `presidencia.gob.do`, `bancentral.gov.do`, `cnss.gob.do`, `sipen.gob.do`,
`idoppril.gob.do`, `infotep.gob.do`, `gacetaoficial.gob.do`.

| Documento | URL |
|---|---|
| Ley 32-23 de Facturación Electrónica | `https://dgii.gov.do/transparencia/baseLegal/Documents/Leyes/Ley%2032-23.pdf` |
| Resolución DDG-AR1-2026-00001 | `https://dgii.gov.do/legislacion/resoluciones/Documents/DDG-%20AR1-2026-00001.pdf` |
| Aviso 06-26 (prórroga e-CF) | `https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Documents/2026/06-26.pdf` |
| Aviso 25-25 (emisión exclusiva e-CF) | `https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Documents/2025/25-25.pdf` |
| Aviso 14-25 (plazo original) | `https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Documents/2025/14-25.pdf` |
| Aviso 08-23 (requisitos y grupos GCN) | `https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Documents/2023/08-23.pdf` |
| Calendario de implementación e-CF | `https://dgii.gov.do/cicloContribuyente/facturacion/comprobantesFiscalesElectronicosE-CF/Paginas/Listados-contribuyentes-obligados-implementar-facturacion-electronica.aspx` |
| Marco legal del e-CF | `https://dgii.gov.do/cicloContribuyente/facturacion/comprobantesFiscalesElectronicosE-CF/Paginas/marcoLegal.aspx` |
| ITBIS (tasa, exenciones, plazos, mora) | `https://dgii.gov.do/cicloContribuyente/obligacionesTributarias/principalesImpuestos/Paginas/Itbis.aspx` |
| Impuesto Sobre la Renta | `https://dgii.gov.do/cicloContribuyente/obligacionesTributarias/principalesImpuestos/Paginas/impuestoSobreRenta.aspx` |
| Ayuda DGII — escala ISR 2026 (CA687) | `https://ayuda.dgii.gov.do` |
| Topes TSS 2026 (Presidencia) | `https://www.presidencia.gob.do/noticias/tesoreria-de-la-seguridad-social-informa-nuevos-topes-de-cotizacion-para-el-regimen` |

---

## 14. Lo que este archivo prohíbe explícitamente

Estos son errores que un artículo de este blog **no puede cometer**:

1. ❌ Escribir **«15 de mayo de 2026»** como fecha vigente del e-CF para pequeños, micros y no clasificados: fue prorrogada al **15 de noviembre de 2026** por el Aviso 06-26.
2. ❌ Decir que la prórroga cubre a grandes contribuyentes o medianos.
3. ❌ Publicar la escala ISR de 2027 como si rigiera en 2026.
4. ❌ Mezclar los porcentajes TSS de SFS y AFP o presentar una tasa patronal única sin topes y ramos.
5. ❌ Usar una tasa ITBIS general distinta de 18 % o usar 16 % fuera de los bienes específicos.
6. ❌ Publicar cifras de salarios mínimos, preaviso, cesantía, vacaciones, jornada, licencias o regalía sin fuente oficial y vigencia exactas.
7. ❌ Confundir el mínimo exento de transferencia inmobiliaria (RD$2.383.491) con el mínimo exento del IPI (RD$10.695.494).
8. ❌ Citar sanciones específicas no verificadas de e-CF, formatos o INFOTEP.
9. ❌ Inventar un dígito verificador del RNC, una ley del Registro Industrial o una «Ley 31-23» societaria.
10. ❌ Usar terminología de Costa Rica (`TRIBU-CR`, `D-104`, `D-150`, `CCSS`, `MTSS`, `FODESAF`, `IVM`, `SEM`, colones) ni de otro país.

### Verificado el 02-11-2026 contra el Código de Trabajo (PDF del Ministerio de Trabajo)

| Dato | Valor | Marca | Fuente |
|---|---|---|---|
| Divisor del salario diario (Reglamento 258-93, art. 32) | **23,83** mensual · **11,91** quincenal · **5,5** semanal | ✅ | Reglamento para la aplicación del Código de Trabajo, art. 32, literales c y d (mod. Decreto 565-99) |
| Preaviso (art. 76) | **7 días** (3-6 meses) · **14 días** (6 meses-1 año) · **28 días** (más de 1 año) | ✅ | Código de Trabajo (Ley 16-92), texto del Ministerio de Trabajo (mt.gob.do), art. 76 |
| Cesantía (art. 80) | **6 días** (3-6 meses) · **13 días** (6 meses-1 año) · **21 días por año** (1-5 años) · **23 días por año** (5 años o más); fracción mayor de 3 meses se paga como 6 o 13 días | ✅ | Código de Trabajo (Ley 16-92), texto del Ministerio de Trabajo (mt.gob.do), art. 80 |
| Cesantía de años anteriores al Código | **15 días** de salario ordinario por año | ✅ | Código de Trabajo (Ley 16-92), texto del Ministerio de Trabajo (mt.gob.do), art. 80, último párrafo |
| Vacaciones (art. 177) | **14 días** laborables (1-5 años) · **18 días** (5 años o más) | ✅ | Código de Trabajo (Ley 16-92), texto del Ministerio de Trabajo (mt.gob.do), art. 177 |
| Salario de Navidad (art. 219) | Duodécima parte del salario ordinario devengado en el año; **tope de 5 salarios mínimos**; excluye horas extras y participación en beneficios | ✅ | Código de Trabajo (Ley 16-92), texto del Ministerio de Trabajo (mt.gob.do), art. 219 |
| Bonificación legal (art. 223) | **10 %** de las utilidades netas anuales; tope individual **45 días** de salario (menos de 3 años) y **60 días** (3 años o más); pago entre **90 y 120 días** tras el cierre | ✅ | Código de Trabajo (Ley 16-92), texto del Ministerio de Trabajo (mt.gob.do), arts. 223 y 224 |
| Salario diario del ejemplo (cálculo) | RD$45.000,00 ÷ 23,83 = RD$1.888,38 | ✅ derivado | Reglamento 258-93, art. 32, literal d, aplicado al salario del ejemplo |
| Liquidación del ejemplo (cálculo) | 125 días × RD$1.888,38 = RD$236.047,00 | ✅ derivado | 125 días = 28 de preaviso (art. 76) + 84 + 13 de cesantía (art. 80) |

---

## Actualizaciones verificadas — 01-12-2026

- ✅ **Facturación electrónica, nuevos plazos:** la DGII comunicó el **30 de noviembre de 2026** que
  definirá nuevos plazos **durante el primer trimestre de 2027** para colmados, pequeñas empresas,
  microempresas y no clasificados. **No hay fechas definitivas publicadas**, la obligación sigue
  vigente y no se aplican sanciones ni bloqueos por ahora. Fuente: DGII, comunicación del 30-11-2026.
- ✅ **Ganancia de capital inmobiliaria (Ley 30-26, art. 296-1 CT):** la DGII abrió el **Aviso 18-26**,
  foro público sobre el **borrador de Norma General** que fijará el procedimiento de determinación,
  declaración y pago. El foro está abierto del **13 de noviembre de 2026 al 19 de enero de 2027**.
  La tasa del 10 % y el plazo de seis meses siguen siendo la regla aplicable; el borrador no la
  cambia. Fuente: DGII, Aviso 18-26 (PDF oficial).
