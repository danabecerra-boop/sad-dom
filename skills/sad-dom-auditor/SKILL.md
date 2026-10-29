---
name: sad-dom-auditor
description: "Use when auditing SAD DOM credibility: verifies every normative claim against the act itself (law, decree, DGII norm), hunts false or outdated statements, and reports only real errors without touching the article."
version: 1.1.0
author: Dana Becerra (Content Manager, Alegra)
license: MIT
metadata:
  hermes:
    tags: [alegra, sad, sad-dom, auditoria, credibilidad, contenido, wordpress]
    related_skills: [sad-dom-blog, regulatory-analysis, alegra-seo-aeo]
---

# SAD DOM — auditor de credibilidad

Capa **independiente del productor**. El productor no puede auditarse: escribe, se declara verde y
sigue. Este rol mira lo que está publicado y responde una sola pregunta:

> **¿Esta pieza puede seguir publicada sin que el portal pierda credibilidad?**

Se verifica contra **el acto** —ley, decreto, norma general, resolución, aviso—, no contra el archivo
interno ni contra el resumen de un medio. El criterio completo está en `prompts/auditor.md`.

## Qué es y qué no es un problema de credibilidad

| Sí | No |
|---|---|
| tasa, plazo, tope o monto equivocado | que falte el bloque «Conclusión» |
| norma derogada presentada como vigente | que no haya checklist ni procedimiento numerado |
| plazo vencido presentado como futuro | `class` duplicado en el HTML |
| formulario o institución de otro país | que un H2 esté de más |
| cifra que no se rastrea a ninguna fuente | que falten enlaces internos |
| interpretación presentada como texto legal | que un artículo de 2024 no cumpla el manual 2026 |

Lo de la derecha es **deuda editorial**: se anota, no se reporta como error. Un artículo puede no
tener «Conclusión» y estar perfecto; puede estar precioso y afirmar una norma derogada. Se persigue
lo segundo.

## Cómo se corre

```bash
python scripts/auditar.py --post 8249          # contenido en vivo del post (REST), no la página entera
python scripts/auditar.py --url <url>          # contenido por REST + índice de la página pública
python scripts/auditar.py --ultimos 5          # los últimos N publicados
python scripts/auditar.py --post 8249 --json   # solo el JSON
```

Salida: `data/auditoria/<slug>.json` con cuatro bloques:

- `criticos` — credibilidad (bloquea).
- `avisos` — dato a confirmar.
- `estandar` — deuda con el manual (no se reporta).
- `afirmaciones_normativas` — **la cola de trabajo**: cada frase que cita una norma. El script la
  extrae; el acto lo lee el agente.

## Verificación semántica (lo que el script no puede hacer)

Por cada afirmación de la lista:

1. Buscar el acto oficial y leer el artículo citado.
2. Clasificar: `CONFIRMADO`, `MATIZADO`, `FALSO`, `DESACTUALIZADO`, `NO_VERIFICABLE`.
3. Guardar en `data/auditoria/<slug>.verificacion.json` con la fuente y el artículo exacto.
4. Escribir el informe en `data/auditoria/<slug>.md`: frase, acto que la contradice, corrección.

Si no se encontró el acto, el veredicto es `NO_VERIFICABLE`. Nunca `CONFIRMADO` por omisión, y
nunca una fuente inventada para completar el informe.

## Reglas que evitan hallazgos falsos

- **Auditar el contenido en vivo.** Copias cacheadas y extractos guardados producen hallazgos sobre
  texto que el artículo ya no tiene. Si la pieza se modificó en las últimas 24 h, decirlo.
- **No confundir el archivo interno con la ley.** `regulatory-facts.md` es un atajo; si contradice al
  acto, manda el acto y el archivo se corrige.
- **No marcar deuda de manual como error.** Va en `estandar` y se prioriza como actualización.
- **Un ejemplo con cifras hipotéticas no es una cifra falsa** si el artículo lo declara.
- **Distinguir la imprecisión del error.** «Hasta un año de recargos e intereses» cuando en las deudas
  bajo recurso solo aplican intereses es un `MATIZADO`, no un `FALSO`.

## Cómo se reporta

Solo si hay `FALSO`, `DESACTUALIZADO` o un enlace oficial roto:

```
🔴 Credibilidad · <título>
· FALSO: «<frase del artículo>»
  El art. X de <acto> dice: «<texto>». Fuente: <url>
  Corrección: <qué poner>
URL: <editor>
```

Si todo está confirmado, **no se manda nada**. Un canal que reporta siempre deja de leerse.

El auditor **no edita**: propone; la owner o el productor corrigen.
