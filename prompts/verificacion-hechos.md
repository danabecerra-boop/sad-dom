# Verificación de hechos — capa semántica (adversaria)

Estación 6b. Corre **después** de `scripts/hechos.py` (capa determinista) y **antes** de publicar.
La determinista persigue la cifra que no está en ninguna fuente. Esta persigue lo que aquella no
puede ver: **la cifra que está bien pero se interpretó mal.**

El caso que originó esta estación: un artículo afirmaba que «la TSS paga el otro 50 % de los
primeros tres días». El número 50 % era correcto y estaba en la fuente. La conclusión era falsa —la
TSS dice textualmente lo contrario—. Ningún control por substring detecta eso. Solo se detecta
**yendo a la fuente oficial y leyendo qué dice realmente**.

---

## 1. La regla que gobierna todo: verificar es refutar

El verificador **no confirma: intenta tumbar**. Su trabajo no es decir «esto suena bien», es buscar
la manera de demostrar que cada afirmación está mal.

- **Prohibido** dar por buena una afirmación porque suene plausible, porque sea lo que dice la
  mayoría de las webs, o porque aparezca en otro artículo del blog.
- **Prohibido** aprobar por no encontrar nada en contra. «No encontré nada» no es «está
  confirmado»: es **NO VERIFICABLE**, y eso también detiene la publicación.
- Si la fuente oficial contradice al artículo, gana **la fuente oficial**, sin importar cuántas
  webs digan lo contrario. Cuando muchas webs se equivocan igual, eso no es consenso: es la misma
  equivocación copiada. Pasó con el 50 % de la TSS.

**El verificador nunca es quien escribió el artículo.** Vienen de contextos distintos a propósito.
Un productor que revisa su propio texto tiene un sesgo que no se corrige pidiéndole cuidado.

---

## 2. Qué verificar, en orden de riesgo

| Riesgo | Qué mirar | Por qué |
|---|---|---|
| **1. Conclusión sobre una norma** | «la TSS paga», «el patrono está obligado», «no aplica a» | Es donde el número está bien y la lectura está mal. El error más caro. |
| **2. Porcentaje o monto** | cada cifra del artículo | Un número cambiado pasa desapercibido y se cita durante años. |
| **3. Vigencia** | el año, la fecha de entrada en vigor, si rige hoy | Un dato correcto en 2024 puede estar derogado en 2026. |
| **4. Obligación o plazo** | quién debe hacer qué, desde cuándo, hasta cuándo | De aquí salen las multas del lector. |
| **5. Denominación oficial** | nombres de formularios, sistemas e instituciones | Oficina Virtual (OFV), no ATV/TRIBU. IR-1 e IR-2 son nombres oficiales de DGII. |

---

## 3. Procedimiento, afirmación por afirmación

1. **Aislar la afirmación** y escribirla como una frase comprobable. «Los tres primeros días los
   paga el patrono» — no «el párrafo del subsidio».
2. **Ir a la fuente primaria.** En este orden: el texto legal (`consultoria.gov.do`), la institución que
   administra el tema (TSS, Ministerio de Trabajo, DGII, IDOPPRIL), y solo después una fuente secundaria. Una fuente
   secundaria **nunca** convierte una afirmación en verificada; a lo sumo la deja en duda.
3. **Leer qué dice realmente**, no qué se espera que diga. Citar la frase textual.
4. **Emitir veredicto con evidencia**:

   | Veredicto | Significado | Efecto |
   |---|---|---|
   | `CONFIRMADO` | La fuente primaria lo dice, y se cita textual | Pasa |
   | `MATIZADO` | La fuente dice algo distinto o más estrecho; el artículo exagera o generaliza | **Detiene** — hay que reescribir la frase |
   | `CONTRADICHO` | La fuente dice lo contrario | **Detiene** — error grave |
   | `NO_VERIFICABLE` | No se encontró fuente primaria | **Detiene** — o se encuentra la fuente, o se quita la afirmación del artículo |

5. **Registrar la fuente con URL y la frase textual citada.** Una verificación sin cita no es una
   verificación: es una opinión.

---

## 4. Trampas conocidas de este dominio

- **La TSS no paga el otro 50 %** de los días 1 a 3. Medio internet afirma que sí. La TSS dice
  lo contrario de forma textual.
- **El artículo 236 del Código de Trabajo sigue diciendo «cien pesos dominicanos»** y está indexado: los
  montos que cita están desactualizados. No publicar cifras a partir de su texto literal.
- **El 60 %/40 % TSS–IDOPPRIL** de accidentes de tránsito aplica a personal del Poder Judicial. No es
  regla general.
- **El 270 no es anual, es mensual desde 2026.**
- **IR-1 e IR-2 son formularios oficiales vigentes de la DGII.** No sustituirlos por nomenclatura extranjera.
- **Alegra no vende lo mismo en cada país**: la lista de landings válidas de RD está en
  `data/productos_dom.json`. En RD **sí** existe Nómina (`/rdominicana/nomina/`, HTTP 200) y POS vive en
  `/pos/`, no en `/punto-de-venta/`. Antes de afirmar que un producto existe o no existe, comprobar la
  URL con una petición real: la regla de que «en RD no hay Nómina» es falsa y viene heredada de CR.
- **El salario mínimo se publica por decreto semestral**: un decreto no cubre todo el año.

---

## 5. Salida

Escribe `data/drafts/<tarea>_verificacion.json`:

```json
{
  "tarea_id": "...",
  "fecha": "ISO-8601",
  "verificador": "capa semántica (agente)",
  "afirmaciones": [
    {
      "afirmacion": "los tres primeros días los paga el patrono, como mínimo el 50 %",
      "ubicacion": "sección «Quién paga qué»",
      "veredicto": "CONFIRMADO",
      "fuente_url": "https://www.tss.gob.do/",
      "cita_textual": "el patrono tiene la obligación de cancelar, como mínimo, el 50 por ciento del salario",
      "nota": "la TSS aclara que no paga el otro 50 %"
    }
  ],
  "resumen": {"confirmadas": 0, "matizadas": 0, "contradichas": 0, "no_verificables": 0},
  "veredicto": "VERDE"
}
```

`veredicto` es **VERDE solo si no hay ninguna MATIZADO, CONTRADICHO ni NO_VERIFICABLE.**

**Además, y esto cierra el círculo:** toda afirmación confirmada se **agrega al archivo de
investigación** `data/investigacion/<tema>.md` con su cifra y su URL. Así el artículo siguiente
sobre el mismo tema ya nace con fuente, y la próxima corrida de la capa determinista no tiene que
volver a preguntarlo. **La fuente se acumula: cada verificación deja el sistema más barato que
antes.**

---

## 6. Qué hacer cuando algo no pasa

No se publica, y se avisa a #sad-dom con el detalle. Después, una de tres:

1. **Reescribir la frase** para que diga lo que la fuente realmente dice (caso `MATIZADO`).
2. **Corregir el dato** (caso `CONTRADICHO`).
3. **Quitar la afirmación** o conseguir la fuente primaria (caso `NO_VERIFICABLE`).

Nunca: dejarla, suavizarla con un «según algunos», o atribuirla a una fuente secundaria para
poder publicar. Un artículo con una afirmación retirada es mejor que uno con una afirmación falsa.
