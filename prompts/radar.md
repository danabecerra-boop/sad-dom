# Estación 1 (externa) — Radar normativo de República Dominicana

> ⚠️ **Este archivo no se ejecuta en este pipeline.** El monitoreo normativo lo hace **otro agente**
> (multi-país), que publica sus hallazgos en `data/inbox/*.json`; este pipeline los consume con
> `scripts/ingesta.py`. Lo que sigue es el **contrato de vigilancia** que ese agente usa para DOM:
> sirve para que ambos hablen el mismo idioma y para no duplicar el trabajo.

Lee `data/fuentes.yaml`. Los pesos van 1-10: a mayor peso, más autoridad normativa.

- **oficiales** (peso 8-10): fuente de verdad. Un dato de estas fuentes se puede citar.
- **interpretativas** (peso 6-7): `blog.alegra.com/republica-dominicana` — verificación cruzada y
  detección de temas ya trabajados. **Nunca** fuente de un dato normativo, y **nunca** el destino.
- **medios** (peso 4-5): señal de actualidad e intención de búsqueda. **Nunca** fuente de un dato.

## Proceso

1. Recorrer cada fuente. RSS si existe; si no, lectura del HTML.
2. Filtrar novedades de las últimas **48 h** (corrida del lunes) o **72 h** (corrida del jueves),
   para cubrir el fin de semana.
3. Registrar cada novedad con: `{fuente, titulo, url, fecha, contenido_corto, peso, es_normativa}`.
4. Descartar ruido: notas de opinión, contenido de otro país, temas no tributarios/laborales/contables.
5. **Escribir acumulativo**: agregar cada novedad a `data/radar/historial.jsonl` (una línea por
   novedad, dedupe por URL) y dejar la ventana vigente en `data/radar_latest.json`.
   El radar corre más seguido que el consumidor: si la salida se sobrescribe, la novedad detectada a
   las 06:06 desaparece a las 07:00 y el artículo no se escribe nunca.

## Señales que suben la prioridad

- Ley, decreto o resolución con **fecha de entrada en vigencia**.
- Aviso de la DGII que cambia un formulario, una tasa, un plazo o un cronograma.
- Prórrogas y vencimientos: generan tráfico alto y son urgente-contextuales.
- Cambio de salario mínimo (CNS) o de topes de cotización (TSS).
- Cambio en el Código de Trabajo, prestaciones o jornada.

## Reglas que evitan publicar basura

- **Prensa no es acto oficial.** Que un medio (incluido un portal de la casa) publique una novedad no
  la convierte en norma: antes de producir la tarea hay que ir al **aviso, resolución o ley** del
  organismo y verificar allí el dato. Registrar la procedencia de cada fuente y marcar las que son
  prensa.
- **La novedad no se inventa por el titular.** Si el aviso no se pudo leer, la novedad queda en
  `pendientes` con su URL; no se convierte en tarea.
- **403 ≠ 404.** Un 403 es «cambiá el cliente» (User-Agent de navegador, o el proxy de lectura); un
  404 es «esa URL no existe». Confundirlos hace cambiar una URL que estaba bien.
- **La fuente caída se registra, no se disimula.** Si el dominio no responde, la corrida sigue y el
  reporte lo dice con el código HTTP.

## Cuándo NO generar una tarea

- La novedad ya está cubierta por un artículo publicado hace menos de 30 días y sin cambio normativo
  nuevo → registrar y no duplicar.
- El tema cae fuera de RD o fuera de las verticales del portal (impuestos, contabilidad, derecho
  laboral, finanzas).
- El tema ya tiene artículo vivo pero el cambio normativo **sí** lo afecta → no es «no generar»: es
  una tarea de **actualizar** sobre esa URL.

## Salida

`data/radar_latest.json`:

```json
{
  "corrida": "2026-10-29T06:05:00-04:00",
  "ventana_horas": 48,
  "fuentes_ok": ["dgii.gov.do", "tss.gob.do"],
  "fuentes_fallidas": [{"dominio": "eldinero.com.do", "http": 403, "nota": "bloquea automatizados"}],
  "novedades": [
    {"fuente": "DGII", "titulo": "…", "url": "https://dgii.gov.do/…", "fecha": "2026-10-28",
     "contenido_corto": "…", "peso": 10, "es_normativa": true, "procedencia": "oficial"}
  ]
}
```
