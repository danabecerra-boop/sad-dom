# Estación 4 — Checklist de calidad (SAD DOM)

Este documento es la versión legible de `scripts/qa.py`. **Si los dos se contradicen, manda el
script** (es el que bloquea) y el documento se corrige en el mismo cambio.

El QA no se autoevalúa: el productor declara `semáforo` y el script calcula el real. Si no coinciden,
el informe lo dice.

## Semáforo

| Resultado | Significa | Qué se hace |
|---|---|---|
| **VERDE** | Ningún crítico y ningún importante falla | El borrador se publica como `draft` y se avisa |
| **AMARILLO** | Falla algo importante, ningún crítico | Se publica como `draft` con el detalle de lo que falta |
| **ROJO** | Falla al menos un crítico | **No se publica**. Se corrige y se vuelve a pasar |

## Críticos — bloquean la publicación

1. **Sin índice escrito a mano.** Cero `ez-toc-container`, `ez-toc-section` o `[ez-toc]` en el HTML:
   lo genera el plugin al renderizar. Si el productor lo escribe, sale duplicado o apuntando a otro
   artículo (defecto real del archivo: 57 de 60 posts lo tuvieron).
2. **Bloques Gutenberg equilibrados.** Cada `<!-- wp:x -->` tiene su `<!-- /wp:x -->`.
3. **Voz.** Cero voseo y cero imperativos de usted. El portal tutea (306 marcas de tuteo contra 8 de
   usted en la muestra medida).
4. **Nada de otro mercado.** Cero DIAN, SAT, CFDI, RUC, ATV, CCSS, IMSS, «IVA». La moneda es RD$.
5. **Cierre.** Existe `p.tip-entrada` final y es una **conclusión** de 3-4 líneas («Conclusión: …»),
   no un tip suelto.
6. **Fuentes oficiales.** Si el artículo afirma algo normativo (ley, decreto, aviso, tasa, plazo,
   artículo), hay un bloque «Fuentes oficiales» **antes** de la conclusión, con al menos un dominio
   oficial dominicano y sin fuentes de otro país.
7. **UTMs y landings.** Ningún `utm_campaign` de otro país; las landings de Alegra son solo las de
   `data/productos_dom.json`; la URL lleva `www`.
8. **Sitio correcto.** Cero enlaces a `blog.alegra.com` y cero rutas muertas
   (`/republica-dominicana/`, `/rd/`, `/dominicana/`, `/rdominicana/software-contable/`).
9. **Estructura mínima.** Al menos una tabla, el wrapper `sad-<clave>` con su `<style>`, y cero
   `<iframe>`, `<script>` con `onclick`, o formularios.
10. **Cifras con base.** Si el tema es ITBIS: aparece el 18 % y el 16 % va acotado a la Guía 7. Si es
    ISR: se cita su base (DGII / Ley 11-92 / Código Tributario). Si es seguridad social: Ley 87-01, y
    el 14,19 % nunca se presenta como carga patronal total. Si es facturación electrónica: Ley 32-23 y
    la prórroga del Aviso 06-26 cuando se cita el 15 de mayo de 2026. Si es salario mínimo: CNS/TSS.
11. **Keyword.** Aparece en H1, primeros párrafos, al menos un H2, meta título, meta descripción y
    slug; y su densidad no supera el techo según el número de palabras de la keyword.
12. **HTML válido.** Ninguna etiqueta con el atributo `class` (o `style`) duplicado: el navegador
    descarta el segundo y el estilo no se aplica. El archivo vivo arrastra 85 H2 así.
13. **Cifras que ya se publicaron mal.** Prohibido «16,19 %», «17,19 %» y «14,59 %» como carga
    patronal, y prohibido presentar el FSS del 0,40 % como aporte **adicional** (va dentro del
    9,97 % del SVDS).

## Importantes — no bloquean, pero se reportan

- Pronombre «usted» (máximo 2 apariciones, solo en citas textuales) y suficientes marcas de tuteo.
- **10 a 16 H2** y al menos 4 H3.
- Componentes: panel (y su variante light/dark), bloque de tarjetas `grid`+`tile` con los enlaces
  internos, FAQ plegable (`details`), tablas dentro de `div.scroll`, al menos una lista.
- **Ninguna rejilla con 4+ columnas fijas**: en la columna del portal las cifras se recortan.
- **3 o más enlaces internos** a URLs vivas del portal.
- **4 a 6 FAQs** en el JSON y el schema declarado.
- Un solo `<style>` (máximo 3) y al menos 10 reglas colgando de `.sad-<clave>`.
- **Meta título 20-60** caracteres, **meta descripción 130-158**, **H1 ≤ 100** (el archivo vivo llega
  a 107: es el estándar medido, no el ideal de SEO).
- **Slug perenne**: sin año, salvo tablas anuales (salario mínimo, calendario, obligaciones del mes).
- **Extensión 2.200-6.000 palabras**; por debajo de 2.500 se reporta como corto (el portal mide p25
  2.715, mediana 3.648, p75 4.302).
- Si es una actualización, no puede quedar más corta que el artículo vivo que reemplaza.
- La categoría existe en el portal (IDs en `data/taxonomias.json`).

## Lo que el QA **no** puede verificar (y hay que hacer a mano)

- **Que la cifra siga vigente hoy.** Un dato correcto el año pasado y derogado después pasa cualquier
  control determinista si sigue en el corpus. Cuando la tarea es de actualización normativa se
  descarga el acto que modifica, se releen los artículos afectados y se anota desde cuándo rige.
- **Que el artículo se lea bien.** Después de cualquier cambio estructural hay que extraer el texto
  plano y leerlo completo como adversario: frases que responden a una pregunta que ya no existe,
  secciones que se contradicen, aritmética correcta con conclusión falsa.
- **Que el puntaje SEO de Rank Math esté bien.** Lo calcula el editor al abrir el artículo; no se
  escribe por API.

## Después de publicar

1. **Leer de vuelta** lo escrito (`scripts/verificar.py --post <ID> --draft <task>`): slug, estado,
  categoría, meta, imagen y HTML tienen que coincidir con lo enviado. El script que escribió no es
  testigo.
2. Comprobar que el índice que muestra la página apunta a **este** artículo (en la página viva los
  enlaces del índice son relativos, `#ancla`).
3. Recién entonces avisar al canal, con el estado real del post (draft creado / vivo actualizado /
   nada escrito), no con la intención de la tarea.
