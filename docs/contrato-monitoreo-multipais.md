# Contrato del agente de monitoreo normativo → agentes de contenido SAD

Este documento define cómo el **agente de monitoreo** (uno solo, multi-país) le pasa trabajo a los
**agentes de contenido** de cada versión de SAD (DOM, COL, MEX, CRI, VEN). No es código de este
repo: es el acuerdo para que los dos lados encajen sin hablar entre sí.

## Principio

El monitoreo **detecta y prioriza**; el agente de contenido **decide y produce**. El monitor nunca
escribe artículos, nunca decide crear versus actualizar y nunca toca WordPress. Su salida es una
tarea con fuente; la comprobación contra el archivo vivo es del productor, que es quien ve la
canibalización.

## Ruta de entrega

Cada agente de contenido tiene un buzón:

```
<home del agente>/data/inbox/*.json
```

El monitor escribe un archivo por corrida y por país (`2026-10-29_dom.json`). El agente de contenido
lo procesa con `scripts/ingesta.py`, que lo mueve a `data/inbox/procesados/` y deja las tareas en
`data/tareas_entrantes.json` como **Cola 0**.

## Esquema

```json
{
  "origen": "radar-normativo",
  "pais": "dom",
  "detectado": "2026-10-29T06:00:00-04:00",
  "ventana_horas": 48,
  "fuentes_ok": ["dgii.gov.do", "tss.gob.do"],
  "fuentes_fallidas": [{"dominio": "eldinero.com.do", "http": 403}],
  "tareas": [
    {
      "titulo": "Aviso 06-26: prórroga de seis meses para pequeños, micros y no clasificados",
      "tema": "facturación electrónica",
      "norma": "Aviso 06-26",
      "url_fuente": "https://dgii.gov.do/publicacionesOficiales/avisosInformativos/...",
      "fecha_norma": "2026-05-06",
      "accion_sugerida": "actualizar",
      "slug_objetivo": "calendario-de-implementacion-de-facturacion-electronica",
      "urgencia": "ALTA",
      "resumen": "Qué cambió y a quién aplica, en dos o tres líneas."
    }
  ]
}
```

Campos obligatorios: `pais`, `titulo`, `url_fuente`. Sin URL no entra: una tarea sin fuente
verificable es una opinión.

`accion_sugerida` es **una sugerencia** (`actualizar` | `crear`). El productor la usa como pista y la
verifica contra el inventario de URLs vivas.

## Reglas del monitor

1. **Un país por archivo.** `pais` en `dom | col | mex | cri | ven`. El agente de contenido rechaza
   lo que no sea de su país.
2. **Dedupe por (norma, slug_objetivo, título)**: lo ya entregado no se repite aunque la corrida
   vuelva a ver la noticia.
3. **Prensa no es acto oficial.** Si la novedad viene de un medio, la tarea se entrega con
   `procedencia: "prensa"` y el aviso dice que hay que ir al acto oficial antes de producir.
4. **Fuente caída se registra, no se disimula**: `fuentes_fallidas` con su código HTTP. Un 403 es
   «cambiá el cliente», no «la URL no existe».
5. **Sin novedad, no hay mensaje.** El monitor calla cuando no hay nada; el ruido diario hace que el
   canal se ignore.
6. **El monitor no promete publicación.** Informa lo detectado; el desenlace lo cuenta el agente de
   contenido, que es el único que lo conoce.

## Reglas del agente de contenido

1. Procesa el inbox **antes** del planificador (job `sad-dom-ingesta`, sin modelo).
2. Las tareas entrantes van a **Cola 0**, por delante de actualizaciones y gaps: una norma con
   ventana de vigencia pierde valor al envejecer.
3. Antes de crear, comprueba el inventario; si el tema ya tiene URL viva, la acción es `actualizar`.
4. Toda cifra que la tarea traiga **se confirma contra la fuente primaria** antes de escribirla; la
   tarea no es fuente de verdad, es una pista.
5. Si la tarea está mal formada o es de otro país, se rechaza y se deja constancia en el log.

## Estado en SAD DOM

- Buzón: `data/inbox/` (creado), procesados en `data/inbox/procesados/`.
- Ingesta: `scripts/ingesta.py` + job `sad-dom-ingesta` (15:05 UTC-4, sin modelo).
- Cola: `data/tareas_entrantes.json`, integrada al plan por `decidir.cola0_entrantes()`.
- El radar **ya no corre** dentro de este agente: `prompts/radar.md` y `data/fuentes.yaml` quedaron
  como el contrato de vigilancia que usa el monitor.
