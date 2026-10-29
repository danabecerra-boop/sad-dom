# Verificación de vuelta en WordPress (lecciones medidas)

Referencia de `skills/sad-dom-blog/SKILL.md`. Cargar cuando haya que LEER lo que se
escribió en WordPress, o cuando una ruta REST devuelva 404 y parezca que el plugin
no está.

## Lectura de vuelta en WordPress (verificado 2026-10-22)

Tres rutas distintas viven en bases distintas. Confundirlas da 404 que parecen
«el plugin no está»:

| Qué | Ruta | Base |
|---|---|---|
| Posts, categorías, tags | `/wp-json/wp/v2/...` | subpath del subsitio |
| `POST /rankmath/v1/updateMeta` | raíz del sitio | `siemprealdia.co` |
| Abilities (`ewpa/get-post-meta`, `rank-math/get-post-seo-meta`) | `/wp-json/wp-abilities/v1/abilities/<n>/run` | subpath del subsitio |

- **`/rankmath/v1/getMeta` no existe** (404 `rest_no_route`). Para leer SEO usa
  `ewpa/get-post-meta` con **POST** (GET da 405) y el input anidado bajo `input`:
  `{"input": {"post_id": N, "meta_key": "rank_math_schema_FAQPage"}}`.
- Las claves reales de schema son `rank_math_schema_FAQPage` y
  `rank_math_schema_BlogPosting` (no `schema_Article`).
- `updateMeta` no devuelve los campos escritos: hay que leerlos aparte para probar
  que persistieron. Hacerlo siempre — el script puede imprimir «✓ escrito» y el
  schema no haber quedado.
- Los bloques `<!-- wp:html -->` vuelven de REST byte a byte iguales: comparar
  longitud y contenido es una verificación válida de que no se corrompió el HTML.

## Enlaces: verificar antes de entregar

Un enlace roto en un artículo «listo» es un error factual para la owner. Recorrer
todos los `href` con petición real y User-Agent de navegador; Cloudflare devuelve
403 a clientes sin UA y eso NO es un enlace roto, pero un 404 sí lo es.

Caso medido: `mt.gob.do/temas-laborales/salarios/` daba 404. La URL vigente de las
resoluciones del Comité Nacional de Salarios es
`https://transparencia.mt.gob.do/index.php/base-legal/category/resoluciones-comite-nacional-de-salarios`.
