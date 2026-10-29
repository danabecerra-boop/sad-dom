# SAD DOM — pipeline editorial autónomo de Siempre Al Día República Dominicana

Agente de contenido para **`https://siemprealdia.co/republica-dominicana`**, el portal contable y
tributario de Alegra para el **contador dominicano**. Produce artículos largos con el formato visual
del portal, verifica cada cifra contra el archivo normativo, los publica y avisa al canal; y un
segundo agente audita la credibilidad de lo ya publicado.

No confundir con `blog.alegra.com/republica-dominicana` (blog *Inteligencia Empresarial*, público
empresario, otro pipeline).

- **Owner**: Dana Becerra · Content Manager, Alegra
- **Destino**: subsitio WordPress de `siemprealdia.co` (multisitio)
- **Canal**: espacio de Google Chat del equipo (webhook en `.env`, nunca en el repo)
- **Modelo**: gateway LiteLLM de Alegra
- **Runtime**: Hermes Agent (jobs de cron)

---

## Cadencia

De lunes a viernes hay **como mínimo una pieza publicada antes de las 08:00**, con el aviso ya en el
canal. Una segunda pieza en el día es opcional y la decide el agente.

| Hora | Job | Qué hace | Modelo |
|---|---|---|---|
| 04:15 | `sad-dom-ingesta` | lee lo que dejó el agente de monitoreo normativo | no |
| 04:40 | `sad-dom-plan` | decide la tarea del día | sí |
| 04:50 | `sad-dom-producir` | escribe la pieza y pasa las tres compuertas | sí |
| 07:30 / 07:55 | `sad-dom-diario` | garantía: rescata un borrador verde o dice por qué no hay pieza | no |
| 13:00 | `sad-dom-producir` (2.ª) | segunda pieza, solo si vale la pena | sí |
| 08:05 / 16:00 | `sad-dom-vigia` | avisa si el pipeline no corrió | no |
| viernes 10:00 | `sad-dom-auditor` | credibilidad de lo publicado | sí |
| viernes 15:00 | `sad-dom-fuentes` | cierra fuentes pendientes y consolida el archivo normativo | sí |
| lunes 08:30 | `sad-dom-reporte` | reporte semanal | sí |

## Las 5 estaciones

| # | Estación | Quién | Salida |
|---|---|---|---|
| 1 | Ingesta | job `sad-dom-ingesta` | `data/inbox/*.json` → cola 0 del plan |
| 2 | Selección | `scripts/decidir.py` | `data/plan_editorial.json` + `data/plan_del_dia.json` |
| 3 | Producción | job `sad-dom-producir` (`prompts/sistema.md`) | `data/drafts/<task>.json` |
| 4 | QA + hechos | `scripts/qa.py`, `scripts/hechos.py`, `scripts/verificar.py` | semáforo VERDE/AMARILLO/ROJO |
| 5 | Publicación | `scripts/pipeline.py` → `wp_publish.py` | post vivo + aviso al canal |

Este agente **no vigila normas**. El monitoreo es un agente multi‑país (DOM, COL, MEX, CRI) que deja
tareas en `data/inbox/*.json`; el contrato está en `docs/contrato-monitoreo-multipais.md`.

## Credibilidad: tres compuertas y un auditor

Antes de publicar, una pieza tiene que pasar:

1. **QA** (`scripts/qa.py`): estructura del portal, voz, módulo de producto, cifras respaldadas.
2. **Hechos** (`scripts/hechos.py`): toda cifra está en `data/regulatory-facts.md` o es un cálculo declarado.
3. **Verificación semántica** (`prompts/verificacion-hechos.md`): cada afirmación contra el acto.

Con las tres en verde y `SAD_DOM_AUTOPUBLICAR_HASTA=VERDE`, la pieza sale publicada. Si algo falla,
queda en `draft` y el canal recibe el motivo.

Después, el **auditor independiente** (`scripts/auditar.py` + skill `sad-dom-auditor`) revisa lo
publicado: vigencia de la pieza, fechas vencidas, cifras contra el archivo, enlaces oficiales vivos,
términos de otro país y —lo importante— extrae las **afirmaciones normativas** para que un agente vaya
al acto y las clasifique `CONFIRMADO / MATIZADO / FALSO / DESACTUALIZADO / NO_VERIFICABLE`.

La estructura del manual (conclusión, checklist, pasos numerados, `class` duplicado) **no es un
problema de credibilidad**: se anota como deuda editorial y no se reporta como error. Ver
`docs/AUDITORIA-CREDIBILIDAD.md` y `prompts/auditor.md`.

## Qué hay en este repo

```
sad-dom/
├── prompts/
│   ├── sistema.md            ← PROMPT MAESTRO: voz, formato medido, estructura, compuertas, JSON
│   ├── auditor.md            ← criterio de credibilidad del auditor
│   ├── qa.md                 ← checklist legible (el que bloquea es scripts/qa.py)
│   ├── radar.md              ← contrato del agente de monitoreo externo
│   └── verificacion-hechos.md
├── data/
│   ├── regulatory-facts.md   ← fuente de verdad de cifras RD, marcada dato por dato (✅/🟨/⛔)
│   ├── manual-maestro-sad-dom.md
│   ├── perfil.json           ← el destino medido: taxonomías, estándar, GSC/GA4
│   ├── productos_dom.json    ← landings de Alegra RD verificadas con HTTP real
│   ├── taxonomias.json       ← IDs de categorías y tags del portal
│   ├── interlinks.json       ← URLs vivas (enlaces internos y anti-canibalización)
│   ├── fuentes.yaml          ← fuentes con su condición medida (403/404/RSS)
│   └── investigacion/        ← corpus de hechos con cita textual
├── scripts/                  ← motor determinista (decidir, qa, hechos, auditar, wp_publish…)
├── skills/                   ← SKILL.md operativas (sad-dom-blog, sad-dom-auditor)
├── deploy/                   ← instalador de jobs, prompts de cron, scripts de vigilancia
└── docs/
```

## Puesta en marcha

```bash
python scripts/pre_vuelo.py          # ¿está todo en su sitio?
python scripts/test_qa.py            # ¿el QA aprueba lo correcto y bloquea lo incorrecto?
python scripts/decidir.py            # plan del día
python scripts/pipeline.py --tarea task_001
python scripts/wp_publish.py --check # credencial y capacidades de WordPress
python scripts/auditar.py --ultimos 5
git config core.hooksPath .githooks  # candado de secretos (no se hereda: hay que activarlo)
```

Los secretos viven en `.env` (ver `.env.example`). `git config core.hooksPath .githooks` es
obligatorio en cada clon: sin eso el hook existe pero nadie lo ejecuta.

## Despliegue

En contenedor (Coolify): ver `docs/COOLIFY.md`. El `Dockerfile` se apoya en la imagen oficial de
Hermes y `deploy/entrypoint.sh` reconstruye el `.env` desde las variables del panel, siembra el estado
y registra los jobs en el primer arranque.

## Regla de oro

El agente no se autoaprueba: las compuertas no se relajan y una cifra en `datos_por_verificar` no
puede salir VERDE. Un día sin pieza, con el motivo dicho en el canal, es preferible a una pieza sin
control.

## Estado

Ver `docs/ESTADO_Y_PENDIENTES.md`.
