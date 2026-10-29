# Formato canónico y sistema de componentes — blog SAD República Dominicana

Referencia de extracción. Fuente: 8 artículos vivos de `https://siemprealdia.co/republica-dominicana/` descargados por REST público (`/wp-json/wp/v2/posts?_fields=id,date,slug,link,title,content`) el 2026-10-29. JSON crudo: `C:/Users/danaa/sad-dom-work/formato_posts.json`.

Idioma del blog: **español de República Dominicana, tuteo**. Todo el archivo está medido, no inferido: cada cifra de la sección (d) sale de contar sobre el HTML guardado, y todo el HTML de las secciones (b) y (c) está copiado literal de un post real.

---

## Corpus medido (n = 8)

| id | fecha | categoría | slug |
|---|---|---|---|
| 8249 | 2026-10-28 | impuestos | `cierre-anual-con-facturacion-electronica-ecf` |
| 3609 | 2026-10-27 | impuestos | `beneficios-y-desafios-de-la-facturacion-electronica` |
| 8240 | 2026-10-27 | impuestos | `e-cf-recibidos-de-proveedores-dgii` |
| 5755 | 2026-10-22 | contabilidad | `cierre-contable-y-fiscal-en-republica-dominicana` |
| 8113 | 2026-09-28 | contabilidad | `cuentas-por-pagar-con-emisores-e-cf-controles-antes-del-pago` |
| 8023 | 2026-09-10 | derecho-laboral | `reforma-al-codigo-de-trabajo-en-republica-dominicana` |
| 7811 | 2026-07-23 | derecho-laboral | `desahucio-en-republica-dominicana` |
| 6364 | 2026-02-26 | finanzas | `centros-de-costos` |

**Advertencia estructural antes de seguir:** el archivo vivo **no es homogéneo**. Conviven dos familias de maquetación y hay que elegir una por artículo, no mezclarlas:

- **Familia A — "panel / grid / tile"** (8249, 3609, 8240): CSS propio en `<style>` con scope por artículo, paneles `div.panel.dark|light`, tarjetas `div.tile` con `span.tag`, `nav` de índice manual, FAQ en `<details>`. Es la familia **más reciente** (oct-2026) y la que define el esqueleto canónico de este documento.
- **Familia B — "Gutenberg puro"** (8023, 7811, 6364 y en parte 5755): sin CSS propio, solo `wp-block-paragraph`, `wp-block-heading`, `wp-block-list`, `figure.wp-block-table`, `p.tip-entrada`. Es la **base compartida** por todos los posts.
- **Huérfano** (8113, 5755): CSS inline suelto (`style="..."` en cada `<div>`, `<style>` dentro de un `<div>`) sin sistema. No lo copies como modelo.

En finanzas solo hay **1** artículo de 2026 en todo el sitio (`6364`, 1.024 palabras); el resto es de 2025. La muestra de finanzas es, por definición, la más débil.

---

## (a) Regla de oro: qué escribe el productor y qué genera el plugin o el tema

### Lo que SÍ escribe el productor (va en el contenido)

1. Los párrafos de apertura: `<p class="wp-block-paragraph">`. Siempre. 8/8.
2. Los encabezados H2 de sección: `<h2 class="wp-block-heading" id="slug-del-titulo">`. Siempre con `id` (el ancla la usa el índice del plugin). 8/8.
3. Los H3 de subsección y de FAQ: `<h3 class="wp-block-heading" id="...">`.
4. Las listas: `<ul class="wp-block-list">` / `<ol class="wp-block-list">`.
5. Las tablas.
6. Las notas internas y la conclusión: `<p class="tip-entrada wp-block-paragraph">`.
7. El bloque de **Fuentes** al final: H2 + `ul.wp-block-list` de enlaces oficiales. 8/8.
8. Los `<div class="panel">`, `<div class="grid">`, `<div class="tile">`, `<span class="tag">`, `<span class="eyebrow">` y el `<style>` con scope por artículo (solo Familia A).
9. Los enlaces a Alegra, con UTM, en tres posiciones fijas (intro, sección "¿Cómo puede ayudarte…?", fuentes).

### Lo que NO escribe el productor (lo genera el plugin o el tema — no lo pegues nunca)

1. **El índice `#ez-toc-container`.** Lo inserta el plugin *Easy Table of Contents* al renderizar. En la página viva los enlaces son relativos (`#Ancla`). En `content.rendered` de la REST aparece con URL absoluta y a veces apuntando a **otro post** (arrastre de copiar/pegar): es un artefacto del contexto REST, no contenido. **No se escribe, no se pega, no se migra.**
2. **Los `<span class="ez-toc-section" id="..."></span>` y `<span class="ez-toc-section-end"></span>`** dentro de los encabezados. Los inyecta el mismo plugin. Si los ves en un HTML de origen, bórralos antes de reutilizarlo.
3. El `<p class="ez-toc-title">Índice</p>`, el `nav` del plugin, el botón "Toggle" y sus SVG.
4. Encabezado H1, fecha, autor, imagen destacada, breadcrumbs, schema JSON-LD, metadatos RankMath, botones de compartir y el bloque de "posts relacionados" del tema.
5. El CSS global del tema. El CSS propio del artículo (Familia A) sí lo escribe el productor, pero **con scope**, nunca selectores sueltos.

**Consecuencia práctica:** el esqueleto de un artículo **empieza en el primer `<p class="wp-block-paragraph">`** y **termina en el `<p class="tip-entrada wp-block-paragraph">` de la conclusión**. Nada de índice antes, nada de comentario después.

---

## (b) Esqueleto HTML completo y copiable

Un solo bloque, de la primera línea a la última. Copiá tal cual y reemplazá los `{{PLACEHOLDER}}`. Los comentarios `<!-- ... -->` son instructivos: se pueden borrar antes de publicar.

> `SLUG` = slug del artículo (kebab-case, sin años ni números). `sad-dom-<SLUG>` es el wrapper de CSS y se repite en **cada** componente de la Familia A, no se abre una vez y se cierra al final.
> `.sad-c26` del CSS real se reemplaza por `.sad-dom-<SLUG>` con buscar/reemplazar **antes** de pegar.

```html
<style>
.sad-dom-SLUG{
 --navy:#18283F;--mint:#00D6BC;--teal:#00BFA6;
 --pale:#F2FBF9;--line:#CFF2F1;--ink:#26394A;
 color:var(--ink);font-family:Inter,Arial,sans-serif;
}
.sad-dom-SLUG *{box-sizing:border-box}
.sad-dom-SLUG .panel{background:#fff;border:1px solid var(--line);border-radius:15px;padding:24px;margin:25px 0}
.sad-dom-SLUG .light{background:var(--pale)}
.sad-dom-SLUG .dark{background:var(--navy);color:#fff;border-color:var(--navy)}
.sad-dom-SLUG .dark h3{color:#fff}
.sad-dom-SLUG .eyebrow{font-size:12px;font-weight:800;letter-spacing:.7px;color:#087B70}
.sad-dom-SLUG .dark .eyebrow{color:#66E5D3}
.sad-dom-SLUG .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(205px,1fr));gap:12px}
.sad-dom-SLUG .tile{background:#fff;border:1px solid var(--line);border-radius:11px;padding:17px;color:var(--ink)}
.sad-dom-SLUG .tile h4{font-size:17px;color:var(--navy);margin:9px 0}
.sad-dom-SLUG .tile p{font-size:14px;line-height:1.65;margin:7px 0}
.sad-dom-SLUG .tag{display:inline-block;background:#DAF8F3;color:#086C62;padding:5px 9px;border-radius:7px;font-size:12px;font-weight:800}
.sad-dom-SLUG .scroll{overflow-x:auto;margin:17px 0}
.sad-dom-SLUG table{width:100%;min-width:560px;border-collapse:collapse;font-size:14px}
.sad-dom-SLUG th{background:var(--navy);color:#fff;padding:12px;text-align:left}
.sad-dom-SLUG td{padding:12px;border-bottom:1px solid #DCEAE8;vertical-align:top}
.sad-dom-SLUG tbody tr:nth-child(even) td{background:#F6FBFA}
.sad-dom-SLUG .note{background:var(--pale);border-left:5px solid var(--teal);border-radius:9px;padding:19px 21px;margin:22px 0}
.sad-dom-SLUG details{background:#fff;border:1px solid var(--line);border-radius:10px;padding:15px 17px;margin:9px 0}
.sad-dom-SLUG summary{cursor:pointer;color:var(--navy);font-weight:750}
.sad-dom-SLUG details p{line-height:1.7;margin:12px 0 0}
.sad-dom-SLUG .btn{display:inline-block;background:var(--mint);color:var(--navy);border-radius:9px;padding:13px 20px;font-weight:800;text-decoration:none}
.sad-dom-SLUG [id]{scroll-margin-top:100px}
@media(max-width:600px){.sad-dom-SLUG .panel{padding:17px}.sad-dom-SLUG .grid{grid-template-columns:1fr}}
</style>
<!-- ↑ CSS UNA sola vez, al principio del artículo. Si hay dos bloques <style> con dos
      nombres de wrapper distintos (como en 8249), uno queda muerto: ver defecto D2. -->


<!-- ══════════ 1. APERTURA · 3–4 párrafos, sin encabezado previo ══════════ -->
<!-- Párrafo 1: keyword exacta en <strong> + qué exige el tema. -->
<p class="wp-block-paragraph">El <strong>{{KEYWORD_PRINCIPAL}}</strong> requiere {{OBLIGACION_O_DATO_DURO}}. Para {{SUPUESTO_REAL}}, también es necesario {{SEGUNDO_CONTROL}}.</p>

<!-- Párrafo 2: qué NO resuelve / advertencia de alcance. -->
<p class="wp-block-paragraph">{{QUE_NO_RESUELVE}}. Al {{MOMENTO_DEL_AÑO}}, debes comprobar {{LISTA_DE_3_A_5_CONTROLES}}.</p>

<!-- Párrafo 3: enlace a Alegra contextual (anchor descriptivo, no "clic aquí"). -->
<p class="wp-block-paragraph">Para organizar este trabajo, puedes apoyarte en {{HERRAMIENTA}}, como el <a href="https://ayuda.alegra.com/dom/{{RUTA_DOC}}" target="_blank" rel="noopener">{{ANCHOR_DESCRIPTIVO}}</a>. {{LIMITE_DE_LA_HERRAMIENTA}}.</p>

<!-- Párrafo 4 (opcional, 50%): promesa del artículo. -->
<p class="wp-block-paragraph">En esta guía aprenderás {{PROMESA_1}}, {{PROMESA_2}} y {{PROMESA_3}}.</p>


<!-- ══════════ 2. HERO · panel oscuro con eyebrow + H3 + 3 tarjetas ══════════ -->
<!-- Va una sola vez, antes del primer H2. El H3 lleva id porque el índice del
     plugin lo indexa: que el id sea corto y legible, no un slug de 80 caracteres. -->
<div class="sad-dom-SLUG">
 <div class="panel dark">
  <span class="eyebrow">{{CATEGORIA_MAYUS · TEMA_MAYUS}}</span>
  <h3 style="font-size:25px;line-height:1.3;margin:11px 0" id="{{id-hero-corto}}">{{TESIS_DEL_ARTICULO_EN_UNA_LINEA}}</h3>
  <p style="color:#E2F0ED">{{QUE_DEBE_PODER_RELACIONARSE}}</p>
  <div class="grid">
   <div class="tile"><span class="tag">01</span><h4>{{PILAR_1}}</h4><p>{{DETALLE_1}}</p></div>
   <div class="tile"><span class="tag">02</span><h4>{{PILAR_2}}</h4><p>{{DETALLE_2}}</p></div>
   <div class="tile"><span class="tag">03</span><h4>{{PILAR_3}}</h4><p>{{DETALLE_3}}</p></div>
  </div>
 </div>
</div>


<!-- ══════════ 3. RESPUESTAS RÁPIDAS · respuesta directa en 6–7 viñetas ══════════ -->
<!-- Síntesis citable: cada <li> empieza con <strong>etiqueta:</strong>. Va antes del primer H2. -->
<div class="sad-dom-SLUG">
 <div class="panel light">
  <span class="eyebrow">RESPUESTAS RÁPIDAS</span>
  <h3 style="color:#18283F;margin:9px 0 14px" id="{{id-respuestas-rapidas}}">{{PREGUNTA_MADRE_DEL_ARTICULO}}</h3>
  <ul style="padding-left:20px;line-height:1.85;margin:0">
   <li><strong>{{ETIQUETA_1}}:</strong> {{RESPUESTA_1}}</li>
   <li><strong>{{ETIQUETA_2}}:</strong> {{RESPUESTA_2}}</li>
   <li><strong>{{ETIQUETA_3}}:</strong> {{RESPUESTA_3}}</li>
   <li><strong>{{ETIQUETA_4}}:</strong> {{RESPUESTA_4}}</li>
   <li><strong>{{ETIQUETA_5}}:</strong> {{RESPUESTA_5}}</li>
   <li><strong>{{ETIQUETA_6}}:</strong> {{RESPUESTA_6}}</li>
  </ul>
 </div>
</div>


<!-- ══════════ 4. ÍNDICE MANUAL · OPCIONAL (37,5%) ══════════ -->
<!-- Solo si el artículo tiene 5+ secciones. Los href="#..." deben apuntar a ids que
     existan de verdad (los del H2), si no quedan anclas muertas. -->
<nav class="sad-dom-SLUG" aria-label="{{TITULO_DEL_ARTICULO}}">
 <div class="panel">
  <span class="eyebrow">ÍNDICE DE LA GUÍA</span>
  <div class="grid" style="margin-top:15px">
   <a class="tile" href="#{{id-h2-1}}" style="text-decoration:none"><strong>01 · {{SECCION_1}}</strong><p>{{SUBTITULO_1}}</p></a>
   <a class="tile" href="#{{id-h2-2}}" style="text-decoration:none"><strong>02 · {{SECCION_2}}</strong><p>{{SUBTITULO_2}}</p></a>
   <a class="tile" href="#{{id-h2-3}}" style="text-decoration:none"><strong>03 · {{SECCION_3}}</strong><p>{{SUBTITULO_3}}</p></a>
   <a class="tile" href="#{{id-h2-4}}" style="text-decoration:none"><strong>04 · {{SECCION_4}}</strong><p>{{SUBTITULO_4}}</p></a>
   <a class="tile" href="#{{id-h2-5}}" style="text-decoration:none"><strong>05 · {{SECCION_5}}</strong><p>{{SUBTITULO_5}}</p></a>
   <a class="tile" href="#{{id-h2-6}}" style="text-decoration:none"><strong>06 · {{SECCION_6}}</strong><p>{{SUBTITULO_6}}</p></a>
  </div>
 </div>
</nav>


<!-- ══════════ 5. CUERPO · H2 de sección + párrafos + componentes ══════════ -->
<!-- Un H2 por pregunta real del lector, en el orden en que la haría. El id del H2:
     kebab-case, sin acentos ni signos (¿?→fuera), corto si es posible. -->
<h2 class="wp-block-heading" id="{{id-h2-1}}">{{PREGUNTA_1}}</h2>

<p class="wp-block-paragraph">{{DESARROLLO_1}}. {{CIFRA_O_NORMA_CON_FUENTE}}.</p>
<p class="wp-block-paragraph">{{DESARROLLO_2_CON_EJEMPLO_RD$}}.</p>

<!-- H3 solo si el H2 se parte en dos o tres bloques reales; nunca para una sola frase. -->
<h3 class="wp-block-heading" id="{{id-h3-1}}">{{SUBPREGUNTA}}</h3>
<p class="wp-block-paragraph">{{DESARROLLO_H3}}.</p>

<!-- Lista de control: viñetas con <strong>etiqueta:</strong> -->
<ul class="wp-block-list">
 <li><strong>{{CONTROL_1}}:</strong> {{DETALLE}}.</li>
 <li><strong>{{CONTROL_2}}:</strong> {{DETALLE}}.</li>
 <li><strong>{{CONTROL_3}}:</strong> {{DETALLE}}.</li>
</ul>

<!-- Tabla dentro de panel (Familia A). Encabezado SIEMPRE en <thead>. -->
<div class="sad-dom-SLUG">
 <div class="panel light">
  <span class="eyebrow">{{TITULO_MATRIZ_MAYUS}}</span>
  <div class="scroll">
   <table>
    <thead><tr><th>{{COL_1}}</th><th>{{COL_2}}</th><th>{{COL_3}}</th></tr></thead>
    <tbody>
     <tr><td>{{FILA_1_COL_1}}</td><td>{{FILA_1_COL_2}}</td><td>{{FILA_1_COL_3}}</td></tr>
     <tr><td>{{FILA_2_COL_1}}</td><td>{{FILA_2_COL_2}}</td><td>{{FILA_2_COL_3}}</td></tr>
     <tr><td>{{FILA_3_COL_1}}</td><td>{{FILA_3_COL_2}}</td><td>{{FILA_3_COL_3}}</td></tr>
    </tbody>
   </table>
  </div>
 </div>
</div>

<!-- Nota lateral: el único bloque de "aviso" que existe en el archivo. -->
<div class="sad-dom-SLUG">
 <div class="note"><strong>{{TITULO_DE_LA_NOTA}}:</strong> {{ACLARACION_QUE_EVITA_UN_ERROR_CARO}}.</div>
</div>

<!-- tip-entrada como puente: enlaza otra guía del sitio a mitad del cuerpo. -->
<p class="tip-entrada wp-block-paragraph">Para {{TAREA_RELACIONADA}}, revisa la guía de <a href="https://siemprealdia.co/republica-dominicana/{{CATEGORIA}}/{{SLUG_DESTINO}}/">{{ANCHOR_DESCRIPTIVO}}</a>. {{QUE_APORTA_LA_OTRA_GUIA}}.</p>


<!-- ══════════ 6. BLOQUE ALEGRA · sección "¿Cómo puede ayudarte…?" + CTA ══════════ -->
<h2 class="wp-block-heading" id="como-puede-ayudarte-{{SLUG}}">¿Cómo puede ayudarte {{PRODUCTO_ALEGRA}} a {{BENEFICIO}}?</h2>
<p class="wp-block-paragraph">{{QUE_HACE_EL_PRODUCTO}}. Es importante comprobar {{LIMITE}}.</p>
<p class="wp-block-paragraph">Con una <a href="https://www.alegra.com/rdominicana/{{RUTA}}/?utm_source=siempre_al_dia&amp;utm_medium=referral&amp;utm_campaign=dom-{{TEMA}}-{{SLUG}}&amp;utm_term={{KEYWORD}}&amp;utm_content=abierta-clicks" target="_blank" rel="noopener">{{ANCHOR_INLINE}}</a>, {{BENEFICIO_CONCRETO}}.</p>

<div class="sad-dom-SLUG">
  <div class="panel dark">
    <div class="eyebrow">{{TITULO_COMERCIAL_MAYUS}}</div>
    <h3 style="font-size:24px;margin:11px 0" id="{{id-cta-comercial}}">{{BENEFICIO_EN_UNA_LINEA}}</h3>
    <p style="color:#DFEFEC">{{QUE_VERA_EL_USUARIO_EN_LA_HERRAMIENTA}}.</p>
    <a href="https://www.alegra.com/rdominicana/{{RUTA}}/?utm_source=siempre_al_dia&amp;utm_medium=referral&amp;utm_campaign=dom-{{TEMA}}-{{SLUG}}&amp;utm_term={{KEYWORD}}&amp;utm_content=abierta-clicks" class="btn" target="_blank" rel="noopener">{{TEXTO_DEL_BOTON}} ↗</a>
  </div>
</div>


<!-- ══════════ 7. PREGUNTAS FRECUENTES · 6–8, en <details> (Familia A) ══════════ -->
<!-- Si el artículo es de Familia B, usá H3 + párrafo. NO mezcles los dos formatos. -->
<h2 class="wp-block-heading" id="preguntas-frecuentes-sobre-{{SLUG}}">Preguntas frecuentes sobre {{TEMA}}</h2>
<p class="wp-block-paragraph">Estas respuestas reúnen {{ALCANCE_DE_LAS_DUDAS}}.</p>

<div class="sad-dom-SLUG">
 <div class="panel light">
  <details><summary>{{PREGUNTA_FRECUENTE_1}}</summary><p>{{RESPUESTA_DIRECTA_1}}</p></details>
  <details><summary>{{PREGUNTA_FRECUENTE_2}}</summary><p>{{RESPUESTA_DIRECTA_2}}</p></details>
  <details><summary>{{PREGUNTA_FRECUENTE_3}}</summary><p>{{RESPUESTA_DIRECTA_3}}</p></details>
  <details><summary>{{PREGUNTA_FRECUENTE_4}}</summary><p>{{RESPUESTA_DIRECTA_4}}</p></details>
  <details><summary>{{PREGUNTA_FRECUENTE_5}}</summary><p>{{RESPUESTA_DIRECTA_5}}</p></details>
  <details><summary>{{PREGUNTA_FRECUENTE_6}}</summary><p>{{RESPUESTA_DIRECTA_6}}</p></details>
 </div>
</div>


<!-- ══════════ 8. CONTENIDO RELACIONADO · 6 tarjetas con tag + h4 + p + enlace ══════════ -->
<!-- Este es el bloque "grid > tile > span.tag + h4 + p + p>a" clásico del sitio.
     Los enlaces apuntan a guías del propio portal, nunca a Alegra. -->
<h2 class="wp-block-heading" id="contenido-relacionado-{{SLUG}}">Contenido relacionado para {{OBJETIVO}}</h2>

<div class="sad-dom-SLUG">
 <div class="panel light">
  <span class="eyebrow">SIGUE PROFUNDIZANDO</span>
  <div class="grid" style="margin-top:15px">
   <div class="tile"><span class="tag">{{ETIQUETA_1}}</span><h4>{{TITULO_GUIA_1}}</h4><p>{{QUE_CUBRE_1}}</p><p><a href="https://siemprealdia.co/republica-dominicana/{{CAT}}/{{SLUG_1}}/">{{TEXTO_DEL_ENLACE_1}}</a></p></div>
   <div class="tile"><span class="tag">{{ETIQUETA_2}}</span><h4>{{TITULO_GUIA_2}}</h4><p>{{QUE_CUBRE_2}}</p><p><a href="https://siemprealdia.co/republica-dominicana/{{CAT}}/{{SLUG_2}}/">{{TEXTO_DEL_ENLACE_2}}</a></p></div>
   <div class="tile"><span class="tag">{{ETIQUETA_3}}</span><h4>{{TITULO_GUIA_3}}</h4><p>{{QUE_CUBRE_3}}</p><p><a href="https://siemprealdia.co/republica-dominicana/{{CAT}}/{{SLUG_3}}/">{{TEXTO_DEL_ENLACE_3}}</a></p></div>
   <div class="tile"><span class="tag">{{ETIQUETA_4}}</span><h4>{{TITULO_GUIA_4}}</h4><p>{{QUE_CUBRE_4}}</p><p><a href="https://siemprealdia.co/republica-dominicana/{{CAT}}/{{SLUG_4}}/">{{TEXTO_DEL_ENLACE_4}}</a></p></div>
   <div class="tile"><span class="tag">{{ETIQUETA_5}}</span><h4>{{TITULO_GUIA_5}}</h4><p>{{QUE_CUBRE_5}}</p><p><a href="https://siemprealdia.co/republica-dominicana/{{CAT}}/{{SLUG_5}}/">{{TEXTO_DEL_ENLACE_5}}</a></p></div>
   <div class="tile"><span class="tag">{{ETIQUETA_6}}</span><h4>{{TITULO_GUIA_6}}</h4><p>{{QUE_CUBRE_6}}</p><p><a href="https://siemprealdia.co/republica-dominicana/{{CAT}}/{{SLUG_6}}/">{{TEXTO_DEL_ENLACE_6}}</a></p></div>
  </div>
 </div>
</div>


<!-- ══════════ 9. FUENTES · H2 + ul de enlaces oficiales, target=_blank rel=noopener ══════════ -->
<!-- 3 a 5 enlaces. Texto descriptivo terminado en punto, formato "Emisor: qué es".
     Nada de "haz clic aquí" ni de URLs peladas. -->
<h2 class="wp-block-heading" id="fuentes-oficiales">{{FUENTES | FUENTES OFICIALES | REFERENCIAS}}</h2>

<ul class="wp-block-list">
<li><a href="https://dgii.gov.do/{{RUTA_1}}" target="_blank" rel="noopener">DGII: {{QUE_DOCUMENTO_ES}}.</a></li>
<li><a href="https://dgii.gov.do/{{RUTA_2}}" target="_blank" rel="noopener">DGII: {{QUE_DOCUMENTO_ES}}.</a></li>
<li><a href="https://dgii.gov.do/{{RUTA_3}}" target="_blank" rel="noopener">DGII: {{QUE_DOCUMENTO_ES}}.</a></li>
<li><a href="https://ayuda.alegra.com/dom/{{RUTA_DOC}}" target="_blank" rel="noopener">Alegra: {{QUE_DOCUMENTO_ES}}.</a></li>
</ul>


<!-- ══════════ 10. SEPARADOR · párrafo vacío (residuo real del editor) ══════════ -->
<!-- Existe en 6/8. Se deja tal cual: es el patrón del archivo. -->
<p class="wp-block-paragraph"></p>


<!-- ══════════ 11. CIERRE · conclusión en tip-entrada ══════════ -->
<!-- Cierra el artículo. Empieza SIEMPRE con <strong>Conclusión:</strong> -->
<p class="tip-entrada wp-block-paragraph"><strong>Conclusión:</strong> {{SINTESIS_DE_3_IDEAS}}. {{QUE_DEBE_VALIDAR_EL_CONTADOR}}.</p>
```

**Extensión objetivo:** 3.000–4.000 palabras de texto plano (la mediana real es 3.329; el rango del archivo va de 1.024 a 3.976). Con 7–14 H2.

---

## (c) Catálogo de componentes

Cada componente con su HTML literal del archivo vivo. Entre paréntesis, en cuántos de los 8 aparece.

### C1 · Párrafo de apertura (8/8) — obligatorio

```html
<p class="wp-block-paragraph">El <strong>cierre anual con facturación electrónica</strong> requiere verificar que los comprobantes fiscales electrónicos (e-CF), los registros contables y las declaraciones tributarias del ejercicio 2026 sean consistentes. Para las empresas que migraron durante el año, también es necesario revisar las operaciones documentadas con NCF tradicionales y evitar duplicidades entre las secuencias serie B y E.</p>
```
Regla medida: **3 o 4 párrafos** antes del primer encabezado (4/4/4 en Familia A; 3/3/3/2/1 en el resto). Siempre con la keyword en `<strong>` en el primero, y un enlace contextual a Alegra en el tercero.

### C2 · Hero: panel oscuro con eyebrow, H3 y 3 tarjetas (3/8 = 37,5%) — **opcional**

```html
<div class="sad-c26">
 <div class="panel dark">
  <span class="eyebrow">CIERRE 2026 · FACTURACIÓN ELECTRÓNICA</span>
  <h3 style="font-size:25px;line-height:1.3;margin:11px 0" id="el-cierre-no-consiste-en-sumar-facturas-consiste-en-explicar-las-diferencias">El cierre no consiste en sumar facturas: consiste en explicar las diferencias</h3>
  <p style="color:#E2F0ED">Cada operación debe poder relacionarse con su soporte fiscal, su registro contable y las declaraciones correspondientes.</p>
  <div class="grid">
   <div class="tile"><span class="tag">01</span><h4>Documentos</h4><p>e-CF emitidos, recibidos y NCF de transición.</p></div>
   <div class="tile"><span class="tag">02</span><h4>Impuestos</h4><p>ITBIS generado, adelantado y retenciones.</p></div>
   <div class="tile"><span class="tag">03</span><h4>Análisis</h4><p>Reportes contables, diferencias y validación profesional.</p></div>
  </div>
 </div>
</div>
```
Nota: en el original esta `<h3>` lleva el texto completo del titular, `id` largo, y **`style` duplicado** (ver D1). En la versión limpia va un `id` corto, un solo `style`, y `h4` sin `span.ez-toc-section`.

### C3 · Respuestas rápidas (6/8 = 75%) — recomendado

Es la "respuesta directa" del artículo: 6–7 viñetas con etiqueta en negrita, antes del primer H2.

```html
<div class="sad-c26">
 <div class="panel light">
  <span class="eyebrow">RESPUESTAS RÁPIDAS</span>
  <h3 style="color:#18283F;margin:9px 0 14px" id="que-revisar-en-el-cierre-anual-con-e-cf">¿Qué revisar en el cierre anual con e-CF?</h3>
  <ul style="padding-left:20px;line-height:1.85;margin:0">
   <li><strong>Ventas:</strong> compara los e-CF y los NCF tradicionales aplicables con los ingresos contables.</li>
   <li><strong>Compras:</strong> verifica los e-CF recibidos, sus soportes y el Formato 606.</li>
   <li><strong>ITBIS:</strong> concilia las declaraciones mensuales IT-1 y los anexos correspondientes.</li>
   <li><strong>Notas:</strong> relaciona las notas de crédito y débito con sus documentos originales.</li>
   <li><strong>Serie B y E:</strong> identifica la fecha de transición para evitar duplicar facturas.</li>
   <li><strong>Agente IA:</strong> utiliza reportes de ventas, gastos, resultados y cartera como insumos de revisión.</li>
   <li><strong>IR-2:</strong> el cierre de e-CF no reemplaza la conciliación fiscal del impuesto sobre la renta.</li>
  </ul>
 </div>
</div>
```
Variantes medidas (usá una, no las tres): panel `light` con `h3` (8249, 3609, 8240); `div` con `style` inline azul y `h2` (5755); `div.sad-quick-answer` (8113).

### C4 · Índice manual de secciones (3/8 = 37,5%) — **opcional**

```html
<nav class="sad-c26" aria-label="Contenido del cierre anual 2026 con e-CF">
 <div class="panel">
  <span class="eyebrow">ÍNDICE DE LA GUÍA</span>
  <div class="grid" style="margin-top:15px">
   <a class="tile" href="#sad26-alcance" style="text-decoration:none"><strong>01 · Alcance</strong><p>Qué cambia en 2026</p></a>
   <a class="tile" href="#sad26-ventas" style="text-decoration:none"><strong>02 · Ventas</strong><p>e-CF y serie B/E</p></a>
   <a class="tile" href="#sad26-compras" style="text-decoration:none"><strong>03 · Compras</strong><p>606 e ITBIS</p></a>
  </div>
 </div>
</nav>
```
Solo tiene sentido si el artículo repite el plugin de índice con 5+ secciones: en el archivo conviven **dos índices** (el del plugin y este), lo que es un defecto (D3). Si no vas a mantener los `id` a mano, **no lo pongas**.

### C5 · Enlaces internos en tarjetas — `div.grid > div.tile > span.tag + h4 + p + p>a` (3/8 = 37,5%) — **opcional**

```html
<div class="sad-c26">
 <div class="panel light">
  <span class="eyebrow">SIGUE PROFUNDIZANDO</span>
  <div class="grid" style="margin-top:15px">
   <div class="tile"><span class="tag">PILAR</span><h4>Facturación electrónica</h4><p>Normativa y comprobantes.</p><p><a href="https://siemprealdia.co/republica-dominicana/impuestos/facturacion-electronica/">Consultar guía</a></p></div>
   <div class="tile"><span class="tag">CIERRE GENERAL</span><h4>Cierre contable y fiscal 2026</h4><p>Estados financieros e IR-2.</p><p><a href="https://siemprealdia.co/republica-dominicana/contabilidad/cierre-contable-y-fiscal-en-republica-dominicana/">Ver artículo</a></p></div>
   <div class="tile"><span class="tag">CIERRE MENSUAL</span><h4>Primer cierre con e-CF</h4><p>Controles de implementación.</p><p><a href="https://siemprealdia.co/republica-dominicana/impuestos/primer-cierre-mensual-con-e-cf/">Consultar guía</a></p></div>
  </div>
 </div>
</div>
```
El `span.tag` va en MAYÚSCULAS cortas (PILAR, ITBIS, IA, VALIDACIÓN) y actúa como categoría. El enlace va en un `<p>` propio, con texto de acción ("Consultar guía", "Ver artículo", "Revisar procedimiento"), no con la URL.

### C6 · Tabla — dos marcados distintos, ambos reales (8/8 tienen tabla; 100%)

**C6a · Familia A:** `div.scroll > table > thead + tbody`, sin `figure`, sin clases (3/8).

```html
  <div class="scroll">
   <table>
    <thead><tr><th>Fuente</th><th>Revisión</th><th>Alerta frecuente</th></tr></thead>
    <tbody>
     <tr><td>e-CF recibido</td><td>RNC, e-NCF, XML y estado</td><td>Documento incorrecto o rechazado</td></tr>
     <tr><td>Formato 606</td><td>Compras y gastos reportables</td><td>Omisiones y duplicados</td></tr>
     <tr><td>ITBIS adelantado</td><td>Condiciones del crédito fiscal</td><td>Impuesto no acreditable</td></tr>
    </tbody>
   </table>
  </div>
```

**C6b · Familia B (Gutenberg):** `figure.wp-block-table > table.has-fixed-layout`, `tbody` obligatorio y `thead` opcional — hay tablas que arrancan con fila de encabezado dentro del `tbody` (3/8).

```html
<figure class="wp-block-table"><table><tbody><tr><td><strong>Figura</strong></td><td><strong>¿Quién termina?</strong></td><td class="has-text-align-center" data-align="center"><strong>¿Requiere causa?</strong></td><td><strong>Prestaciones que aplican</strong></td></tr><tr><td><strong>Desahucio</strong></td><td>Cualquiera de las partes</td><td class="has-text-align-center" data-align="center">No</td><td>Preaviso + cesantía + proporcionales</td></tr></tbody></table></figure>
```
Uso: matrices de decisión, comparativas antes/después, escalas de días, tasas. 2 a 5 tablas por artículo. Nunca tabla para dos filas de texto.

### C7 · `p.tip-entrada` — tres usos distintos (7/8 = 88%) — casi obligatorio

Es el mismo marcado para tres funciones. **No** es solo la conclusión.

**(i) Puente a otra guía, a mitad del cuerpo** (el uso más frecuente):
```html
<p class="tip-entrada wp-block-paragraph">Para el procedimiento mensual, revisa la guía de <a href="https://siemprealdia.co/republica-dominicana/impuestos/conciliacion-del-itbis-dgii/">conciliación entre 606, e-CF, Anexo A e IT-1</a>. En el cierre anual debes consolidar las conclusiones y diferencias de los doce períodos, considerando las rectificativas que correspondan.</p>
```

**(ii) Aviso normativo, dentro de un `blockquote`** (1/8, solo 8023):
```html
<blockquote class="wp-block-quote is-layout-flow wp-block-quote-is-layout-flow">
<p class="tip-entrada wp-block-paragraph"><strong>Aviso normativo:</strong> La reforma al Código de Trabajo todavía no es ley. El proyecto que avanzó durante la legislatura anterior perimió en la Cámara de Diputados y una nueva iniciativa fue presentada en el Senado el 27 de agosto de 2026. Por tanto, los cambios explicados en este artículo corresponden a propuestas legislativas y no pueden aplicarse todavía en contratos, licencias, liquidaciones ni provisiones laborales. Hasta que el Congreso apruebe un texto definitivo y este sea promulgado por el Poder Ejecutivo, continúa vigente la Ley 16-92.</p>
</blockquote>
```

**(iii) Conclusión final** (3/8 = 37,5%, ver C11).

Variante antigua, **no usar**: `Tip Alegra: …` como párrafo `tip-entrada` con enlace a Alegra en medio del cuerpo (7811, 6364). Es el patrón que el sitio está abandonando.

### C8 · FAQ en `<details>` (3/8 = 37,5%) — Familia A

```html
<div class="sad-c26">
 <div class="panel light">
  <details><summary>¿Qué debo revisar en el cierre anual con facturación electrónica?</summary><p>Los e-CF emitidos y recibidos, las operaciones con NCF tradicionales, las notas relacionadas, el ITBIS, los registros contables y las declaraciones.</p></details>
  <details><summary>¿Los e-CF deben presentarse en el Formato 607?</summary><p>No deben duplicarse en el 607. Los comprobantes tradicionales reportables se revisan conforme a las reglas aplicables.</p></details>
  <details><summary>¿El Formato 606 sigue siendo obligatorio para compras electrónicas?</summary><p>Las compras y gastos reportables respaldados por e-CF recibidos continúan sujetos al Formato 606 cuando corresponde.</p></details>
 </div>
</div>
```
6 `details` por artículo en los tres casos. Sin `h3`: el `summary` hace de pregunta.

### C9 · FAQ en H3 (4/8 = 50%) — Familia B

```html
<h2 class="wp-block-heading" id="preguntas-frecuentes-sobre-el-cierre-contable-y-fiscal-2026">Preguntas frecuentes sobre el cierre contable y fiscal 2026</h2>

<p class="wp-block-paragraph">Estas respuestas resumen las principales dudas que pueden presentarse durante la revisión del ejercicio y la preparación de las obligaciones ante la DGII.</p>

<h3 class="wp-block-heading" id="todas-las-empresas-dominicanas-deben-cerrar-el-31-de-diciembre">¿Todas las empresas dominicanas deben cerrar el 31 de diciembre?</h3>

<p class="wp-block-paragraph">No. Existen fechas de cierre fiscal distintas del 31 de diciembre para personas jurídicas, según el régimen y las condiciones autorizadas. Debes confirmar la fecha correspondiente al contribuyente.</p>
```
Siempre precedido de un párrafo introductorio. 3 a 10 preguntas.

### C10 · CTA Alegra (8/8 tienen enlaces a Alegra; el panel de CTA aparece en 3/8)

```html
<div class="sad-dom-rec">
  <div class="panel dark">
    <div class="eyebrow">GESTIÓN CONTABLE PARA EMPRESAS</div>
    <h3 style="font-size:24px;margin:11px 0" id="organiza-tus-compras-y-el-seguimiento-de-tus-proveedores">Organiza tus compras y el seguimiento de tus proveedores</h3>
    <p style="color:#DFEFEC">Conoce herramientas para controlar compras, cuentas por pagar y operaciones contables desde un entorno integrado.</p>
    <a href="https://www.alegra.com/rdominicana/" class="btn" target="_blank" rel="noopener">Conocer la solución contable ↗</a>
  </div>
</div>
```
**Patrones de enlace a Alegra medidos** (importante, porque están desordenados — ver D4):

| Dónde | URL base | Anchor |
|---|---|---|
| Intro (párrafo 3) | `https://ayuda.alegra.com/dom/agente-ia-de-alegra` o `https://www.alegra.com/rdominicana/` | descriptivo largo, sin CTA |
| Sección "¿Cómo puede ayudarte…?" | `https://www.alegra.com/rdominicana/` o `/rdominicana/ia/agente/` o `/rdominicana/contadores/` | descriptivo, en medio de la frase |
| CTA en panel oscuro | igual, con UTM | botón: "Conoce el Agente IA de Alegra y solicita acceso →", "Conocer la solución contable ↗", "Prueba Alegra gratis por 15 días" |
| Fuentes | `https://ayuda.alegra.com/dom/...` | "Alegra: documentación oficial del …" |

UTM real, la más usada (5 de los 8 posts):
```
?utm_source=siempre_al_dia&utm_medium=referral&utm_campaign=dom-{{TEMA}}-{{SLUG}}&utm_term={{KEYWORD}}&utm_content=abierta-clicks
```
En HTML los `&` van como `&amp;`.

### C11 · Conclusión final (3/8 = 37,5%) — recomendada, no universal

```html
<p class="tip-entrada wp-block-paragraph"><strong>Conclusión:</strong> el cierre anual 2026 con facturación electrónica exige conciliar los e-CF, los comprobantes tradicionales, las notas de ajuste y el ITBIS con la contabilidad y las declaraciones. El Agente IA de Alegra puede facilitar la consulta y el análisis de reportes financieros; el contador debe validar las cifras, verificar los soportes y determinar los ajustes y conclusiones fiscales del ejercicio.</p>
```
Tres ideas, cierre en la responsabilidad del contador. No lleva enlace en el cuerpo (el enlace va en "Fuentes").

### C12 · Bloque de Fuentes (8/8 = 100%) — obligatorio

```html
<h2 class="wp-block-heading" id="fuentes-oficiales-y-documentacion-de-producto">Fuentes oficiales y documentación de producto</h2>

<ul class="wp-block-list">
<li><a href="https://dgii.gov.do/cicloContribuyente/facturacion/comprobantesFiscalesElectronicosE-CF/Paginas/marcoLegal.aspx" target="_blank" rel="noopener">DGII: marco legal de facturación electrónica y Ley 32-23.</a></li>
<li><a href="https://dgii.gov.do/cicloContribuyente/facturacion/comprobantesFiscales/Paginas/formatos-envio-datos.aspx" target="_blank" rel="noopener">DGII: formatos de envío de datos 606 y 607.</a></li>
<li><a href="https://dgii.gov.do/cicloContribuyente/obligacionesTributarias/principalesImpuestos/Paginas/impuestoSobreRenta.aspx" target="_blank" rel="noopener">DGII: impuesto sobre la renta y fechas fiscales.</a></li>
<li><a href="https://ayuda.alegra.com/dom/agente-ia-de-alegra" target="_blank" rel="noopener">Alegra: documentación oficial del Agente IA para República Dominicana.</a></li>
</ul>
```
Reglas del bloque: 3–5 ítems · `target="_blank"` en todos · `rel="noopener"` (o `rel="noreferrer noopener"`, las dos formas existen) · texto "Emisor: qué documento es" terminado en punto · sin URL visible. Fuentes admitidas: `dgii.gov.do`, `ayuda.dgii.gov.do`, `mt.gob.do`, `senadord.gob.do`, `presidencia.gob.do`, `natlex.ilo.org`, `ayuda.alegra.com`. En 8023 aparece además prensa (`elcaribe.com.do`): evitá como fuente normativa.

### C13 · Separador `<p>` vacío (6/8 = 75%)

```html
<p class="wp-block-paragraph"></p>
```
Va entre el `</ul>` de Fuentes y la conclusión. Es residuo del editor, pero es el patrón del archivo. Uno solo, nunca varios.

### C14 · Infografía (4/8 = 50%) — opcional

```html
<figure class="wp-block-image aligncenter size-large is-resized"><img fetchpriority="high" decoding="async" width="960" height="1200" src="https://siemprealdia.co/republica-dominicana/wp-content/uploads/sites/5/2026/10/Infografia-siempre-al-dia-Cierre-anual-2026-con-facturacion-electronica-960x1200.png" alt="Infografia siempre al día Cierre anual 2026 con facturación electrónica" class="wp-image-8251" style="width:722px;height:auto" /></figure>
```
Siempre es la **infografía del artículo** (vertical 960×1200 o 1122×1402), nunca una foto de stock. `alt` = "Infografia siempre al día {título}". Clase `wp-image-{id-de-adjunto}` la pone WordPress al subirla. Variante sin `aligncenter` en 8023 (`size-full`).

### C15 · Aviso en nota lateral (1/8 = 12,5%) — **opcional**

```html
<div class="sad-c26">
 <div class="note"><strong>Plazo y beneficio no son lo mismo:</strong> cumplir con la obligación de emitir no equivale a aprovechar el e-CF.</div>
</div>
```

### C16 · Widget de Agente IA con `<script>` (1/8 = 12,5%) — **exclusivo de 8249, no replicar a mano**

Bloque de 4 KB (`<style>` + `div.cabecera` + `div.interior` + `div.pie-comercial` + `<script>` con `document.getElementById`). Se pega desde la plantilla del equipo, no se escribe.

---

## (d) Tabla de frecuencias medidas

### d.1 Recuento por artículo

| id | palabras | H2 | H3 | H4 | tablas | grid / tile / tag | tip-entrada | details | img | enlaces Alegra | enlaces internos | conclusión | p vacío | related final |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8249 | 3.505 | 14 | 10 | 36 | 2 | 10 / 43 / 33 | 5 | 18 | 1 | 4 | 10 | sí | sí | sí |
| 3609 | 3.644 | 12 | 20 | 18 | 4 | 5 / 24 / 18 | 5 | 18 | 1 | 3 | 12 | sí | sí | sí |
| 8240 | 3.520 | 14 | 18 | 38 | 4 | 11 / 44 / 26 | 7 | 18 | 0 | 3 | 12 | sí | sí | sí |
| 5755 | 3.976 | 14 | 24 | 0 | 5 | 0 / 0 / 0 | 6 | 0 | 1 | 7 | 12 | no | sí | sí |
| 8113 | 2.422 | 22 | 19 | 0 | 2 | 0 / 0 / 0 | 0 | 0 | 0 | 1 | 6 | no | no | sí |
| 8023 | 3.152 | 11 | 25 | 0 | 5 | 0 / 0 / 0 | 3 | 0 | 1 | 1 | 7 | no | sí | no |
| 7811 | 1.855 | 11 | 0 | 0 | 4 | 0 / 0 / 0 | 5 | 0 | 0 | 2 | 3 | no | sí | no |
| 6364 | 1.024 | 7 | 3 | 0 | 2 | 0 / 0 / 0 | 3 | 0 | 0 | 4 | 3 | no | no | no |

Palabras: mínimo 1.024 · mediana 3.329 · media 2.887 · máximo 3.976 · total del corpus 23.098.
H2 por artículo: mínimo 7 · mediana 13 · máximo 22.
Párrafos antes del primer encabezado: 4 (8249, 3609, 8240), 3 (5755, 8113, 8023), 2 (7811), 1 (6364).

### d.2 Presencia por componente (n = 8)

| Componente | Apariciones | % | Decisión |
|---|---|---|---|
| `p.wp-block-paragraph` | 8/8 | 100% | obligatorio |
| `h2.wp-block-heading` con `id` | 8/8 | 100% | obligatorio |
| `ul.wp-block-list` | 8/8 | 100% | obligatorio |
| Tabla (`<table>`) | 8/8 · 28 tablas en total | 100% | obligatorio |
| H2 de Fuentes + `ul` de enlaces | 8/8 | 100% | obligatorio |
| Enlaces a Alegra | 8/8 · 25 enlaces | 100% | obligatorio |
| `p.tip-entrada` (algún uso) | 7/8 | 88% | obligatorio de facto |
| `p` vacío separador antes del cierre | 6/8 | 75% | recomendado |
| Bloque de respuesta rápida | 6/8 | 75% | recomendado |
| Bloque de enlaces internos al cierre | 5/8 | 63% | recomendado |
| FAQ con H3 | 4/8 | 50% | obligatorio en Familia B |
| Infografía `<img>` | 4/8 | 50% | opcional |
| H4 en el cuerpo | 3/8 | 38% | opcional |
| `div.grid` + `div.tile` + `span.tag` | 3/8 | 38% | opcional |
| Sección `Contenido relacionado` como H2 | 3/8 | 38% | opcional |
| FAQ en `<details>` | 3/8 | 38% | opcional |
| `figure.wp-block-table` | 3/8 | 38% | opcional |
| CSS propio en `<style>` | 3/8 | 38% | opcional |
| `p.tip-entrada` de conclusión final | 3/8 | 38% | recomendado |
| Índice manual (`nav` + `a.tile`) | 3/8 | 38% | opcional |
| `blockquote.wp-block-quote` de aviso | 1/8 | 13% | opcional |
| `div.note` | 1/8 | 13% | opcional |
| Widget Agente IA con `<script>` | 1/8 | 13% | opcional |
| `div.panel.dark` como CTA final | 3/8 | 38% | opcional |

Todo lo que está por debajo del 30% queda marcado arriba como **opcional**; nada de esta lista baja del 30% salvo el aviso en `blockquote`, el `div.note` y el widget del agente, que son de un solo artículo cada uno.

### d.3 Nombres usados para el mismo bloque

- H2 de fuentes: `Fuentes oficiales y documentación de producto` (8249) · `Fuentes oficiales` (3609, 8240, 8113) · `Fuentes` (8023, 7811) · `Referencias` (6364) · `Fuentes oficiales y documentación de consulta` (5755). **Cinco nombres para un bloque.** En contenido nuevo, usá `Fuentes oficiales`.
- H2 de FAQ: `Preguntas frecuentes sobre {tema}` (5/8) · `Preguntas frecuentes` (7811).
- H2 de relacionado: `Contenido relacionado para {objetivo}` (8249, 3609) · `Contenido relacionado sobre {tema}` (8240) · `Sigue preparando {tema}` (5755) · `Sigue fortaleciendo {tema}` (8113).

---

## (e) Defectos observados en el archivo vivo que un artículo nuevo NO debe repetir

**D1 · Atributos duplicados en los encabezados (8/8 posts).** El patrón del archivo es literalmente:

```html
<h2 class="wp-block-heading" class="wp-block-heading" id="que-es-el-desahucio-en-republica-dominicana">
```

85 de los 105 H2 del corpus llevan `class` dos veces, y en Familia A hay además `style` dos veces (`<h3 style="…" style="…" id="…">`, entre 2 y 7 casos por post). Es HTML inválido: el navegador toma el primer atributo y descarta el segundo, así que cualquier ajuste de estilo escrito en la segunda copia **no se aplica**. Escribí un solo `class` y un solo `style` por etiqueta.

**D2 · CSS huérfano y CSS muerto.** El post 8249 declara **tres** bloques `<style>`: uno con scope `.sad-cierre26` (2,4 KB) que **no se usa en ninguna parte del marcado**, otro con scope `.sad-c26` (2 KB) que sí se usa, y un tercero para el widget del agente. Resultado: ~2,4 KB de CSS inútil en cada carga y un `.sad-c26 .panel` que solo funciona por coincidencia de nombre. Además, el `<style>` va suelto **antes** del primer párrafo, no dentro del wrapper: si el tema cambia el orden de renderizado, el CSS puede quedar inerte. Regla: un solo bloque `<style>` por artículo, con **un** nombre de wrapper, y ese nombre presente en el marcado.

**D3 · Índice duplicado y anclas frágiles.** Hay tres posts con **dos índices** a la vez: el que genera el plugin (`#ez-toc-container`, que ya lista todos los encabezados) y el `nav` manual "ÍNDICE DE LA GUÍA". Peor: el índice del plugin indexa también los `H4` de las tarjetas, así que en 8249 el índice automático tiene **60 entradas** (todos los títulos de tarjeta incluidos) y arranca en nivel 3 porque el primer encabezado del artículo es un `H3` del hero. Consecuencias: (i) el lector ve una lista de 60 ítems; (ii) el primer nivel del índice está roto respecto de la jerarquía real. Regla: los títulos de tarjeta no van como `H4` indexable si hay índice automático; el hero no va como `H3` suelto antes del primer `H2`.

**D4 · UTMs ausentes, inconsistentes o de otro artículo (8/8 con algún problema).**

- 3609 y 8240 enlazan a `https://www.alegra.com/rdominicana/` **sin ningún UTM**.
- `utm_content` aparece como `abierta-click` (singular) en 8249 y como `abierta-clicks` en el resto.
- 8113 usa otra convención completa: `utm_source=siemprealdia` (sin guion bajo) y `utm_campaign=contenido_sad`, en vez de `siempre_al_dia` + `dom-…`.
- 6364 lleva `utm_campaign=dom-multiple-valores-seguridad-social-tmd_siempre_al_dia` y `utm_term=valores_seguridad_social` en un artículo sobre centros de costos: es la UTM de **otro** artículo.
- El dominio base alterna entre `/rdominicana/`, `/republica-dominicana/` y `app.alegra.com/user/register/country/republicadominicana`.

Efecto: la atribución del portal queda fragmentada en cuatro convenciones. Regla: una sola plantilla `utm_source=siempre_al_dia&utm_medium=referral&utm_campaign=dom-{{tema}}-{{slug}}&utm_term={{keyword}}&utm_content=abierta-clicks`, y una sola base `https://www.alegra.com/rdominicana/…`.

**D5 · Rastros de copiar/pegar de la página viva.** El bloque de referencias de 6364 termina en:

```
https://dgii.gov.do/legislacion/leyesTributarias/Documents/…/11-92.pdf?from_url=https://siemprealdia.co/republica-dominicana/impuestos/cuando-llevar-el-itbis-al-costo/
```

Es decir: un enlace oficial con un parámetro `from_url` que apunta a **otro** artículo del sitio. En el mismo sentido, el `ez-toc-container` que arrastra la REST apunta en 4 de 8 posts al índice de **otro** post (3609, 8240 y 8113 heredan el de `cierre-anual-con-facturacion-electronica-ecf` / `cierre-contable-y-fiscal`; 7811 hereda el de `reforma-al-codigo-de-trabajo`). Si algún día se pega HTML de la página viva al editor, esos artefactos entran al contenido y hay que limpiarlos antes de publicar.

**D6 · Párrafos vacíos sueltos.** Entre 0 y 13 `<p class="wp-block-paragraph"></p>` por artículo (7811 tiene 13; 8113 y 6364 ninguno). El patrón de un separador antes de la conclusión es aceptable; las docenas de párrafos vacíos en el cuerpo son ruido de edición y ensucian el DOM.

**D7 · `alt` incorrecto en la infografía.** En 5755 el `alt` es literalmente `alt="tip-entrada"` — el nombre de una clase CSS. El `alt` debe describir la imagen: "Infografia siempre al día cierre contable y fiscal República Dominicana".

**D8 · Jerarquía de encabezados inconsistente entre artículos.** De 7 H2 (6364) a 22 H2 (8113); de 0 H3 (7811) a 25 H3 (8023); H4 solo en Familia A. Un mismo tipo de artículo (guía de obligación tributaria) no tiene dos esqueletos distintos. Regla: 7–14 H2, H3 solo dentro de un H2 que se parte en bloques reales, H4 reservado a títulos de tarjeta.

**D9 · Altitud del titular.** 1.024 palabras en 6364 contra 3.976 en 5755 (3,9×). Los cuatro artículos más recientes están en 3.500–3.976; los dos más viejos, por debajo de 2.000. Para contenido nuevo, apuntá a 3.000–4.000.

**D10 · Mezcla de finales de línea y etiquetas sin cerrar.** Los posts de Familia A mezclan `\r\n` y `\n` en el mismo archivo, y hay cierres mal armados como `<br></a><br></li>` (8113, en el último ítem de Fuentes). Limpiá el HTML antes de guardar.

---

## Resumen operativo para el productor

1. Elegí **una** familia por artículo. Por defecto: Familia A (panel/grid/tile) con la base de Familia B (`p.wp-block-paragraph`, `h2.wp-block-heading` + `id`, `ul.wp-block-list`). Nunca CSS inline suelto como 8113.
2. 3–4 párrafos de apertura, keyword en `<strong>`, enlace a Alegra en el tercero.
3. Hero oscuro + respuestas rápidas antes del primer H2.
4. 7–14 H2, 2–5 tablas, 1 bloque de tarjetas de enlaces internos, 3–5 `tip-entrada` de puente.
5. Sección "¿Cómo puede ayudarte Alegra…?" + CTA con UTM antes de la FAQ.
6. 6–8 preguntas, en `<details>` (Familia A) o `H3` (Familia B), nunca las dos.
7. `H2 Fuentes oficiales` + 3–5 enlaces `target="_blank" rel="noopener"`.
8. `<p class="wp-block-paragraph"></p>` y `<p class="tip-entrada wp-block-paragraph"><strong>Conclusión:</strong> …</p>` para cerrar.
9. Nada de índice manual si ya hay índice de plugin; nada de `ez-toc-section`, nada de `class` duplicada.
