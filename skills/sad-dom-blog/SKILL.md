---
name: sad-dom-blog
description: "Use when producing, updating or publishing content for Siempre Al Día República Dominicana (siemprealdia.co/republica-dominicana). Runs the autonomous 5-station pipeline (radar DGII/TSS/MT, selección, producción con el formato del portal, QA, publicación como draft) for the Dominican accountant ICP."
version: 1.0.0
author: Dana Becerra (Content Manager, Alegra)
license: MIT
metadata:
  hermes:
    tags: [alegra, sad, sad-dom, republica-dominicana, blog, wordpress, contentops]
    related_skills: [alegra-base, alegra-core-features-intelligence, alegra-insights-usuarios, ie-estrategia-editorial, regulatory-analysis]
---

# SAD DOM — agente editorial autónomo

Produce artículos para **Siempre Al Día República Dominicana**
(`https://siemprealdia.co/republica-dominicana`), el portal de contenido contable y tributario de
Alegra para el **contador dominicano**. No es el blog Inteligencia Empresarial
(`blog.alegra.com/republica-dominicana`): ese tiene otro público (empresario) y otro pipeline.

- **Owner**: Dana Becerra · Content Manager, Alegra
- **Destino**: subsitio WordPress de `siemprealdia.co` · categorías `impuestos` 1, `contabilidad` 19,
  `derecho-laboral` 31, `finanzas` 20, `estudiantes` 33
- **Canal**: Google Chat del equipo SAD DOM (webhook en `GCHAT_WEBHOOK_SADDOM`)
- **Salida**: siempre `draft`. **El agente no publica.**

## Reglas duras (no se negocian nunca)

1. **Cero errores factuales.** Toda cifra sale de `data/regulatory-facts.md`; si no está ahí, no se
   escribe (va a `datos_por_verificar` y el semáforo no puede ser VERDE).
2. **El índice lo genera el plugin.** El productor nunca escribe `ez-toc-container` ni
   `ez-toc-section`: en el archivo vivo eso produjo 57 de 60 posts con un índice que apuntaba a otro
   artículo.
3. **Voz: tuteo.** Cero usted y cero voseo (medido: 306 marcas de tuteo frente a 8 de usted).
4. **Formato del portal**: wrapper CSS propio `.sad-<clave>26` + componentes `panel/light/dark/
   eyebrow/grid/tile/tag/scroll/note` + `details` + cierre `p.tip-entrada` con «Conclusión:».
5. **Nada de otro país**: DIAN, SAT, CFDI, RUC, ATV, CCSS, «IVA» — prohibidos. La moneda es RD$.
6. **Solo landings verificadas** de `data/productos_dom.json`, con UTM completo.
7. **El artículo nuevo no canibaliza**: antes de crear, comprobar contra `data/interlinks.json`
   (506 URLs vivas). Si el tema existe, la acción es `actualizar` sobre esa URL.

## Qué hace y qué NO hace

**Hace:** investiga, escribe, actualiza, verifica y publica como `draft`; deja en el canal la
recomendación de **lead magnet** para content strategy.

**NO hace:** monitoreo normativo. Ese trabajo lo hace **otro agente** (multi-país), que deja en
`data/inbox/*.json` las tareas de DOM; `scripts/ingesta.py` las valida, deduplica y las convierte en
**Cola 0** del plan. Si el inbox está vacío, el planificador trabaja solo con actualizaciones, gaps y
métricas.

Contrato del inbox (lo escribe el agente de monitoreo):

```json
{"origen":"radar-normativo","pais":"dom","detectado":"2026-10-29T06:00:00-04:00",
 "tareas":[{"titulo":"…","norma":"Aviso 06-26","url_fuente":"https://dgii.gov.do/…",
            "fecha_norma":"2026-05-06","accion_sugerida":"actualizar|crear",
            "slug_objetivo":"…","urgencia":"ALTA","resumen":"…"}]}
```

Sin `url_fuente` la tarea se rechaza. La tarea **no** decide crear o actualizar: eso se comprueba
contra las 506 URLs vivas en el productor.

## Lead magnet

Cada pieza entrega, además del Gutenberg, una herramienta propuesta para el equipo de content
strategy (calculadora, plantilla, matriz, checklist, guía). Se declara en `lead_magnet` del JSON con
tipo, título, para qué, qué incluye, dónde se usa, por qué ahora y prioridad. El QA lo exige como
crítico y el aviso al canal lo publica como tarea para el equipo.

## Las 5 estaciones

| # | Estación | Quién | Qué escribe |
|---|---|---|---|
| 1 | Radar normativo | job `sad-dom-radar` | `data/radar/historial.jsonl` + `data/radar_latest.json` |
| 2 | Selección | `scripts/decidir.py` (sin modelo) | `data/plan_editorial.json` |
| 3 | Producción | job `sad-dom-producir` + `prompts/sistema.md` | `data/drafts/<task>.json` |
| 4 | QA + hechos | `scripts/qa.py`, `scripts/hechos.py` | `data/drafts/qa_<task>.json` |
| 5 | Publicación | `scripts/wp_publish.py` + `scripts/cerrar_draft.py` | `draft` en WordPress |

```bash
python scripts/decidir.py                 # plan del día
python scripts/pipeline.py --decidir      # lo mismo, con log y aviso
python scripts/pipeline.py --tarea task_001 --sin-publicar
python scripts/qa.py --task task_001 --guardar
python scripts/hechos.py --task task_001 --json
python scripts/wp_publish.py --draft data/drafts/task_001.json --estado draft
python scripts/verificar.py --post <ID> --draft task_001
```

**El estándar editorial manda el manual maestro de la owner**: `references/manual-maestro.md`
(estructura de 14 componentes, respuestas rápidas, procedimiento, ejemplo con asiento, errores
frecuentes, checklist, módulo Agente IA v1.3 e infografía 1080×1350). El prompt lo operacionaliza.

El detalle de cada estación, con los contratos de archivo, está en
`references/las-5-estaciones.md`. El formato exacto del HTML, con el esqueleto copiable y las
frecuencias medidas del archivo vivo, en `references/formato-sad-dom.md`.

## Contrato del borrador (`data/drafts/<task>.json`)

Campos obligatorios: `tarea_id`, `accion` (`nuevo_articulo` | `actualizar`), `wp_post_id`,
`keyword_principal`, `categoria_id`, `tag_ids`, `meta_title`, `meta_description`, `slug`, `h1`,
`html`, `wrapper_clase`, `faqs`, `schema`, `interlinks_usados`, `fuentes_oficiales`, `landings_usadas`,
`imagen`, `semaforo`, `datos_por_verificar`.

El esquema completo está en `prompts/sistema.md` §9. Si el JSON no trae un campo que el notificador
lee, el aviso miente: el paso de cierre escribe `semaforo` y `wp_post_id` desde la respuesta real del
CMS, no desde lo que el productor creyó.

## Qué NO se escribe

- La **infografía vertical de marca** («Infografía siempre al día …», PNG 960×1200): la produce
  diseño. El agente genera la imagen destacada horizontal y nada más.
- El **H1** en el HTML: se envía en `h1` y el tema lo pinta desde el título.
- El **puntaje SEO de Rank Math**: lo calcula el editor al abrir el artículo; no se puede escribir
  por API ni se finge.

## Operación

```bash
hermes cron list                    # ¿qué jobs hay?
hermes cron run <job>               # disparar una corrida
python scripts/pre_vuelo.py         # ¿está todo en su sitio?
python scripts/auditoria.py         # salud del pipeline (jobs, logs, último draft)
```

Los jobs se instalan con `deploy/instalar_jobs.sh`. Horarios en `deploy/crontab.md`; la zona del
host manda: el VPS está en `America/Santo_Domingo` (UTC-4 fijo), no en hora de RD ni de Costa Rica.

## Si algo falla

- **El pipeline dejó de producir y los jobs de script siguen corriendo** → mirar el log del job de
  agente antes que el código: `hermes cron runs`. Un 429 de presupuesto del gateway se ve igual que
  un bug, y no lo es.
- **Un borrador sale ROJO por un check estructural** → leer el fallo concreto en
  `data/drafts/qa_<task>.json`; casi siempre es el índice escrito a mano, el cierre sin «Conclusión»
  o un enlace a una landing no verificada.
- **El aviso dice «publicado» y el post sigue en draft** → el notificador está decidiendo por
  `accion` en vez de por el estado confirmado. Es el peor error posible: el dueño deja de revisar
  justo lo que le dijeron que ya estaba al aire.

## pipeline.py no escribe: compuerta y publica

`python scripts/pipeline.py --tarea <id>` **no produce el artículo**. Espera el borrador en
`data/drafts/<id>.json` y si no existe termina en EST 3 con «no existe el borrador». El artículo lo
escribe el agente del job (`sad-dom-producir`, con este skill y el prompt maestro); el script corre
después las tres compuertas, aplica sobre la URL existente y avisa al canal.

Corolario: para producir a mano hay que hacer los dos pasos en ese orden — escribir el JSON con el
esquema de `data/drafts/task_001.json` y solo entonces llamar al pipeline. Y el JSON tiene que traer
`wp_post_id` y `url_canonica`: sin ellos una ACTUALIZAR crea `<slug>-revision`.

## Trampas de las compuertas (medidas el 02-11-2026)

- **`hechos.py` contaba las citas como cifras.** «artículo 80» o «artículo 113-J» salían como
  «afirmación sin fuente» y bloqueaban piezas correctas. El filtro `SOLO_CITA` las excluye: una cita
  se comprueba auditando el acto, no contra el archivo de cifras.
- **`sin_respaldo` es un conteo, no una lista.** El detalle está en `detalle_sin_respaldo`; tratarlo
  como lista rompía el paso con «object of type int has no len()» y el chequeo se saltaba con un
  aviso, sin bloquear nada.
- **Un `datos_por_verificar` no vacío topa el semáforo en AMARILLO**, aunque el artículo no afirme
  esas cifras. Si la pieza las declara como omisión, es decisión del dueño publicar en AMARILLO; si
  no, hay que verificarlas y vaciar la lista.
- **`. ./.env` no sirve:** la contraseña de aplicación de WordPress lleva espacios y el shell
  intenta ejecutar la segunda palabra. Se lee `clave=valor` línea por línea.
