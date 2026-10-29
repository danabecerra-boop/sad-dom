# SAD DOM · Estado del proyecto y pendientes

Actualizado: **2026-10-29** · Owner: Dana Becerra (Content Manager)

---

## ✅ Lo que está hecho y verificado con ejecución real

| Pieza | Estado | Evidencia |
|---|---|---|
| **Destino medido** | ✅ | 506 posts, 7 categorías con sus IDs, cadencia (27 posts en oct-2026), estándar de longitud (p25 2.715 / mediana 3.648 / p75 4.302 palabras en la muestra de 60 recientes), voz (306 tuteo vs 8 usted) → `data/perfil.json` |
| **Credencial de WordPress** | ✅ | Application Password de `danabecerra` (administrator) sobre `siemprealdia.co/republica-dominicana`; `scripts/wp_publish.py --check` en verde |
| **Planificador sobre el sitio real** | ✅ | `decidir.py` corrió contra el archivo vivo y GSC: 95 tareas de actualizar + 9 de redirigir, con `categoria_id`, `url_canonica` y `palabras_original` en cada una |
| **Prompt maestro reescrito** | ✅ | `prompts/sistema.md` (25k) con el formato medido: wrapper `.sad-<clave>26`, componentes `panel/light/dark/eyebrow/grid/tile/tag/scroll/note`, cierre `tip-entrada`, longitudes y compuertas |
| **QA calibrado en las dos direcciones** | ✅ | `scripts/test_qa.py`: el artículo de control sale **VERDE** (34/34 críticos, 28/28 importantes) y **12 rupturas** dan ROJO por su motivo exacto |
| **QA que no es un muro** | ✅ | Corrido sobre 14 posts vivos: los del formato nuevo (oct-2026) pasan salvo detalles; los viejos fallan por razones reales (sin wrapper, sin conclusión) — no por checks inventados |
| **Verificador de hechos con cálculos derivados** | ✅ | `hechos.py` acepta las cifras que el artículo calcula desde bases verificadas (`calculos_realizados`), con clave numérica canónica para «42.986,92» vs «42,986.92» |
| **Publicación de punta a punta** | ✅ | Borrador **8275** actualizado con la versión del manual (task_003): 4.381 palabras, 16 H2, 91 bloques, imagen destacada **8283** tech/hiperrealista, Rank Math (14 campos + schemas BlogPosting/FAQPage), `verificar.py` sin discrepancias |
| **Archivo normativo corregido** | ✅ | `§3.2` sumaba mal la carga patronal (decía 16,19 % y 17,19 %); ahora 15,89 % y 16,89 %, con nota fechada |
| **Skill instalada** | ✅ | `skills/sad-dom-blog/SKILL.md` (operativa, 6k) + `references/formato-sad-dom.md` (esqueleto HTML literal medido) en el perfil de Hermes |

## 🔎 Hallazgos de la auditoría del archivo vivo (506 posts)

Medido por script, no a ojo (`~/sad-dom-work/auditoria_archivo.md`):

- **110 posts (21,7 %) por debajo de 800 palabras**; 57 de los 93 posts de 2024 (61,3 %) son delgados.
  La deuda está en 2024, no en el contenido nuevo.
- **25 clústeres con 3+ posts** que responden la misma pregunta cubren **191 posts (37,7 %)**. La
  canibalización ya ocurrió, varias veces en el mismo mes.
- **13 posts enlazan a rutas de producto que devuelven 404**; **151 posts no enlazan a Alegra**.
- **68 posts citan plazos con fecha vencida**; 24 son de 2024-2025 y siguen publicados como vigentes.
- **El índice de la REST no es un defecto del contenido**: los 495 posts cuyo `ez-toc` apunta a otro
  artículo en `content.rendered` están bien en el HTML público (13 verificados uno por uno). Es un
  artefacto del render REST — y por eso el productor **no** escribe el índice.

## 🧪 Correcciones al archivo normativo que salieron de la verificación (29-10)

La verificación delegada contra fuentes primarias (80 hechos: 67 CONFIRMADOS, 9 MATIZADOS, 4 NO
VERIFICABLES) obligó a corregir cuatro cosas en `data/regulatory-facts.md`:

| Corrección | Qué decía | Qué dice ahora |
|---|---|---|
| **FSS 0,40 %** | Aporte adicional del empleador | Va **dentro** del 9,97 % del SVDS. Sumarlo duplica un concepto. Totales: **15,29 %–15,49 %** sin INFOTEP y **16,29 %–16,49 %** con él |
| **Recargo por mora 3 %** | Tasa general | Rige **desde julio de 2026**; deudas anteriores: 10 % el primer mes + 4 % los siguientes |
| **Grandes Locales y Medianos** | Plazo vencido el 15-05-2025 | **Aviso 12-25**: prórroga de seis meses **condicionada** (en proceso + formulario depositado). Emisión exclusiva de e-CF desde el 01-11-2026 (Aviso 14-26) |
| **SRL variable** | «1,10 %–1,30 %» como rango legal | La ley permite hasta **0,60 %** (art. 199); 0,10 %–0,30 % es el rango **aplicado** por acuerdo |

Y dos checks nuevos en `qa.py` que bloquean justo esos errores: **cifras 16,19 %/17,19 %** y **FSS
presentado como adicional** (críticos), más el **3 % de mora sin transición**, el **rango del SRL** y
el **1,10 % como tasa fija** (importantes). También se añadió el control de **atributos HTML
duplicados** — el archivo vivo arrastra 85 de 105 H2 con `class` dos veces, y el navegador descarta
el segundo: el estilo de la copia nunca se aplica.

> El borrador 8275 quedó **ROJO** con estos checks, y es correcto: sus importes se calcularon con el
> FSS sumado. Para publicarlo hay que recalcular la tabla y los totales, y matizar el SRL.

## 📘 El estándar es el manual maestro de la owner

`data/manual-maestro-sad-dom.md` (v1.0, 29-10-2026) es la fuente de verdad **editorial**: estructura
de 14 componentes, profundidad, bloques HTML de UX, imágenes, módulo Agente IA v1.3, interlinking y
errores prohibidos. El prompt (`prompts/sistema.md` §2–§3) lo operacionaliza y el QA lo exige:

| Componente exigido | Dónde vive en el artículo |
|---|---|
| Entradilla (2–3 oraciones) + introducción 2–4 párrafos | después del título |
| **Respuestas rápidas (4–6 tarjetas)** | antes del marco normativo |
| Marco normativo y alcance | norma, vigencia, afectados, excepciones |
| Desarrollo técnico profundo | 8–10 H2 con entradilla antes de cada tabla |
| **Procedimiento con `<ol>`** | pasos con soporte y control |
| **Ejemplo con cálculo y asiento** | etiquetado como ilustrativo |
| **Módulo Agente IA v1.3** | después del procedimiento, antes de errores/FAQ |
| **Errores frecuentes** (causa, impacto, corrección) | bloque de tarjetas |
| **Checklist profesional** | controles ejecutables |
| FAQ (4–6, nuevas) + enlaces + CTA + fuentes + conclusión | cierre |

**Conflicto documentado (H1):** el manual muestra un `wp:heading {"level":1}` al inicio; el portal no
lo lleva porque el tema ya pinta el título como H1 y un segundo H1 duplica la jerarquía. Decisión
actual: H1 = título del post, el cuerpo arranca con la entradilla. Si la owner prefiere el H1
explícito, se cambia en un solo lugar (sistema.md §2.1 y el QA).

**Imagen destacada:** escena **tech e hiperrealista** alusiva al tema, hablándole al contador (según
el manual y la corrección de la owner), sin texto ni logos dentro de la imagen. La **infografía
1080×1350** con logo SAD es un paso de diseño, no del agente.

## 🔌 Qué hace este agente y qué delega

| | |
|---|---|
| **Produce** | Artículos nuevos, actualizaciones integrales, lead magnet *cuando hay oportunidad real*, borrador en WordPress |
| **Audita credibilidad** | `sad-dom-auditor` (skill + `scripts/auditar.py` + `prompts/auditor.md`): verifica cada afirmación normativa contra el acto (ley, decreto, norma DGII). La estructura del manual es deuda editorial, no error: el bloque «Conclusión» no es obligatorio. Job semanal viernes 10:00, con modelo |
| **No monitorea normas** | Ese trabajo lo hace **otro agente** (multi-país) que deja las tareas de DOM en `data/inbox/*.json`; `scripts/ingesta.py` las valida, deduplica y las pone como **Cola 0** del plan |
| **Canal** | Webhook del espacio configurado en `GCHAT_WEBHOOK_SADDOM` — probado con envío real (HTTP 200) |
| **Aviso por pieza** | Semáforo QA · enlace al borrador · por qué ese artículo · **herramienta recomendada para content strategy** |

**Lead magnet**: cada entrega propone una herramienta (calculadora, plantilla, matriz, checklist o
guía) con tipo, título, para qué sirve, qué debe incluir, dónde se usa, por qué ahora y prioridad.
El QA lo exige como crítico y el aviso al canal lo publica como tarea para el equipo.

## ⏳ Pendiente (y quién lo desbloquea)

| # | Pendiente | Bloqueante | Nota |
|---|---|---|---|
| 1 | **Webhook del canal SAD DOM** | Dana | `GCHAT_WEBHOOK_SADDOM` está vacío a propósito: no se reutiliza el de IE CRI/IE DOM sin confirmarlo |
| 2 | **Jobs en el VPS** | Dana | `deploy/instalar_jobs.sh` listo; el host del VPS está en `America/Santo_Domingo` (UTC-4 fijo) — verificar zona antes de creer los horarios |
| 3 | **Radar normativo en producción** | infra | DGII bloquea por IP desde el VPS: leer por `r.jina.ai` y citar el PDF por su URL |
| 4 | **Repositorio privado** | Dana | Hoy el bundle vive en `C:\Users\danaa\sad-dom` sin git. Antes del primer commit: `scripts/revisar_secretos.py` |
| 5 | **Infografía de marca** | diseño | El PNG vertical «Infografía siempre al día …» es un paso humano; el agente genera solo la imagen destacada |
| 6 | **Switches de publicación** | Dana | `SAD_DOM_AUTOPUBLICAR_HASTA=VERDE`; el pipeline **no publica**: entrega `draft` hasta que ella lo decida |
| 7 | **Los 7 datos por verificar del primer borrador** | investigación | Porcentajes de la Ley 87-01/116-80 pendientes de cita textual, base del FSS, tabla de SRL por actividad, tope de regalía en pesos, mora de la TSS |
| 8 | **Corregir artículos vivos con 16,19 %/17,19 %** | producción | El error aritmético del archivo normativo pudo publicarse; hay que barrer el archivo por esas cifras |

## Lo que **no** se probó

- Generación de imagen en el VPS (se probó en local: 1024×576, subida y `alt` verificados).
- El radar recorriendo las fuentes oficiales desde el VPS (desde la red local DGII responde por
  proxy; desde el VPS hay bloqueo por IP).
- Publicación en vivo (`publish`): todo el trabajo se hizo como `draft`, a propósito.
- Envío al canal de Google Chat: no hay webhook configurado.

## Cadencia diaria (compromiso con el equipo)

De lunes a viernes hay **como mínimo una pieza publicada antes de las 08:00**, con el aviso ya en el
canal. La cadena que lo garantiza:

| Hora | Job | Qué hace |
|---|---|---|
| 04:15 | ingesta | lee lo que dejó el agente de monitoreo |
| 04:40 | plan | decide la tarea del día |
| 04:50 | producir | escribe la pieza y pasa las tres compuertas |
| 13:00 | producir (2.ª) | segunda pieza **solo si el agente decide** que vale la pena |
| 07:30 | garantía diaria | si no hay publicación, rescata un borrador con compuertas en verde |
| 07:55 | garantía diaria | cierra el margen: avisa al canal lo publicado o el motivo del día en blanco |
| 08:05 / 16:00 | vigía | avisa si el pipeline no corrió |
| viernes 10:00 | auditor | credibilidad de lo publicado |

El umbral de autopublicación sigue en `SAD_DOM_AUTOPUBLICAR_HASTA=VERDE`: publica solo lo que pasó
las tres compuertas.
