# Auditoría de credibilidad — cómo funciona y qué encontró

El productor no puede auditarse. Este documento describe la capa independiente que revisa lo ya
publicado, el criterio con el que decide, y el resultado de la primera pasada completa sobre el
archivo vivo.

## La pregunta

> ¿Esta pieza puede seguir publicada sin que el portal pierda credibilidad?

Todo lo demás —estructura, longitud, checklist, bloques de UX— es **deuda editorial**: se anota y se
prioriza, pero no se reporta como error. Un artículo puede no cerrar con «Conclusión» y estar
perfecto. Puede estar impecable y afirmar una norma derogada: eso es lo que se persigue.

## Dos capas

**1. Determinista** (`scripts/auditar.py`). Lee el contenido **en vivo** (REST con `context=edit`; la
página pública solo para el índice) y comprueba:

| Bloque | Qué mira |
|---|---|
| vigencia | año del titular vs. hoy (calendarios vencidos), fechas pasadas en el cuerpo |
| cifras | cada porcentaje y monto contra `data/regulatory-facts.md` o contra un cálculo declarado |
| lo que no se puede decir | «IVA» en lugar de ITBIS, instituciones y formularios de otro país, FSS sumado al SVDS |
| fuentes | al menos un dominio oficial dominicano; enlaces oficiales vivos; landings de Alegra que respondan |
| estructura | se anota aparte (`estandar`), no afecta el veredicto |

**2. Semántica** (agente + skill `sad-dom-auditor`). El script extrae las **afirmaciones normativas**
—cada frase que cita una ley, decreto, norma general, resolución o artículo— y el agente va al acto:
lee el artículo citado en el texto oficial y clasifica `CONFIRMADO`, `MATIZADO`, `FALSO`,
`DESACTUALIZADO` o `NO_VERIFICABLE`, con la fuente y el artículo exacto.

La regla: **la fuente es el acto, no el archivo interno**. Si `regulatory-facts.md` contradice a la
ley, manda la ley y el archivo se corrige.

## Reglas que evitan hallazgos falsos

Estas salieron de errores reales del propio auditor, el 29-10-2026:

- **Auditar el contenido vivo.** Un extracto cacheado puede describir un texto que el artículo ya no
  tiene. Dos piezas se reportaron mal por auditar copias viejas: el vivo ya estaba corregido.
- **La ausencia de un bloque del manual no es un error.** Se llegó a reportar «no cierra con
  conclusión» como crítico en una pieza que no lo necesitaba.
- **Los subdominios no son rutas muertas.** `blog.alegra.com` y `escuela-emprendedores.alegra.com`
  responden 200 aunque su ruta se llame igual que una landing deprecada.
- **`RD$` no es la abreviatura «RD».** El patrón tiene que excluir el símbolo de moneda.
- **Hablar de un error no es cometerlo.** Un artículo que explica «no sumes el FSS aparte» no está
  sumando el FSS: el chequeo solo dispara ante la suma explícita.

## Primera pasada: top 20 por tráfico (90 días de GSC)

| Resultado | Piezas |
|---|---|
| Con hallazgo de credibilidad | **3** |
| Con algún dato a confirmar | **15** |
| Limpias | **2** |

Los tres hallazgos son el mismo patrón: **piezas que no citan ninguna fuente oficial** —
`prestaciones-laborales-por-renuncia` (1.025 clics), `salario-de-navidad-en-republica-dominicana`
(278) y `formula-para-calcular-el-salario-diario` (179). Citan artículos del Código de Trabajo sin
enlazar el texto: el lector no puede comprobarlo.

Verificado contra el acto en esa pasada, sin errores:

- `recargos-por-mora-e-interes-indemnizatorio-dgii` → 3 % mensual, tope 100 %, contraste correcto con
  el esquema anterior (10 % + 4 %) y pronto pago del 90 %. (Ley 30-26, art. 7 — nuevo art. 252.)
- `topes-cotizables-para-seguridad-social` → 232.230 / 464.460 / 92.892.
- `tabla-de-retencion-del-isr` → exención 416.220 y tramos 15/20/25 %.
- `salario-minimo-en-republica-dominicana` → 29.988,00 / 27.489,60 / 18.421,20 / 16.993,20
  (CNS-01-2025, desde 01-02-2026) y el ajuste de junio de 2026.

## Cómo se corre

```bash
python scripts/auditar.py --post 8249        # un post por ID
python scripts/auditar.py --url <url>        # una URL pública
python scripts/auditar.py --ultimos 5        # los últimos publicados
python scripts/auditar_top.py 20             # las N con más tráfico según GSC
```

Salida: `data/auditoria/<slug>.json`. El informe con las piezas ordenadas por clics queda en
`data/auditoria/informe_top20.md`.

## Qué se reporta al canal

Solo si hay `FALSO`, `DESACTUALIZADO` o un enlace oficial roto. Si todo está confirmado, no se manda
nada: un canal que reporta siempre deja de leerse, y el día que hay un error real nadie mira.
