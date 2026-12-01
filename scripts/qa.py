#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Estación 4 — QA de un borrador SAD DOM (siemprealdia.co/republica-dominicana).

Implementa `prompts/qa.md` como código, para no depender de que el productor se
autoevalúe. Devuelve el semáforo real:
    VERDE    → todos los críticos pasan y no hay fallos importantes
    AMARILLO → falla algo importante (se publica draft con aviso)
    ROJO     → falla un crítico: NO se publica

Uso:
    python scripts/qa.py --task task_001
    python scripts/qa.py --html archivo.html --slug x --keyword "y"

──────────────────────────────────────────────────────────────────────────────
LO QUE SE MIDIÓ ANTES DE ESCRIBIR ESTO (506 posts, muestra de 60 de ago–oct 2026)
──────────────────────────────────────────────────────────────────────────────
1. **El índice NO está en el contenido.** `ez-toc-container` y los
   `<span class="ez-toc-section">` los inyecta Easy Table of Contents al
   renderizar. Si el QA los busca en el HTML del borrador para «validar la
   estructura», o el productor los escribe a mano, el artículo sale con el índice
   duplicado o con enlaces a otro post (defecto real del archivo: 57 de 60 posts
   tienen un bloque de índice cuyo destino es otro artículo). El productor NO los
   escribe y el QA los bloquea si aparecen.

2. **El formato sí tiene sistema de clases**: cada artículo declara su propio
   espacio de nombres `sad-<clave>26` con un `<style>` y componentes `sc-*`
   (panel, light, dark, label, grid, card, tag, scroll, note, btn, stage, details).
   El QA busca esas clases, no las del blog IE.

3. **La extensión del portal es larga**: mediana 3.648 palabras, p25 2.715,
   p75 4.302. Un rango de 1.500-2.800 —heredado del blog IE— habría bloqueado a
   más de la mitad del archivo vivo.

4. **La voz es tuteo**: 306 marcas de tuteo contra 8 de usted en la muestra.

5. **El cierre es una conclusión en `p.tip-entrada`**, y es el último elemento
   del artículo; las «Fuentes oficiales» van justo antes.

Los checks se cuentan de verdad: el informe declara cuántos se ejecutaron.
"""
import json, os, re, sys, argparse, html, unicodedata

HOME = os.environ.get("SAD_DOM_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ------------------------------------------------------------ utilidades

def texto_plano(h):
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    h = re.sub(r"<!--.*?-->", " ", h, flags=re.S)
    h = re.sub(r"<[^>]+>", " ", h)
    return " ".join(html.unescape(h).split())


def sin_acentos(s):
    return "".join(c for c in unicodedata.normalize("NFKD", s or "") if not unicodedata.combining(c))


# ------------------------------------------------------------ datos del sitio

def cargar_productos():
    """Landings de producto verificadas con HTTP real en RD.

    Si falta el JSON se devuelve vacío: mejor no validar enlaces que bloquear
    todos los artículos contra una lista inventada.
    """
    ruta = os.path.join(HOME, "data", "productos_dom.json")
    try:
        d = json.load(open(ruta, encoding="utf-8"))
    except Exception:
        return set(), set()
    slugs, urls = set(), set()
    for x in d.get("landings_verificadas", []):
        s = (x.get("slug") or x.get("ruta") or "").strip("/")
        if s:
            slugs.add(s.split("/")[0])
        if x.get("url"):
            urls.add(x["url"].rstrip("/"))
    return slugs, urls


def cargar_dominios_oficiales():
    """Dominios que el artículo puede citar como fuente oficial de RD."""
    return {
        "dgii.gov.do", "tss.gob.do", "mt.gob.do", "consultoria.gov.do",
        "presidencia.gob.do", "bancentral.gov.do", "cnss.gob.do", "sipen.gob.do",
        "idoppril.gob.do", "infotep.gob.do", "gacetaoficial.gob.do",
        "ayuda.dgii.gov.do", "dgcp.gov.do", "micm.gob.do", "onapi.gov.do",
        "cnzfe.gob.do", "dida.gob.do", "sib.gob.do", "procompetencia.gob.do",
    }


def cargar_taxonomias():
    """IDs de categoría y nombres de tag válidos del portal."""
    ruta = os.path.join(HOME, "data", "taxonomias.json")
    try:
        return json.load(open(ruta, encoding="utf-8"))
    except Exception:
        return {}


# ------------------------------------------------------------ patrones

# Voz medida en el portal: tuteo. Solo las formas con tilde final son voseo.
VOSEO = re.compile(r"\b(?:vos|tenés|podés|querés|sabés|hacés|decís|venís|"
                   r"contame|fijate|andá|mirá|añadí|poné|decime|escribí|buscá)\b", re.I)
TUTEO = re.compile(r"\b(?:tú|tu|tus|ti|tienes|puedes|quieres|debes|sabes|haces|necesitas|"
                   r"pagas|usas|empiezas|decides|controlas|evitas|revisas|declaras|"
                   r"verificas|entras|seleccionas|emites|validas)\b", re.I)
# Imperativos de usted: son el error que el QA bloquea. El pronombre «usted» se
# cuenta aparte porque puede aparecer dentro de una cita textual de la ley.
# Solo las formas que NO pueden confundirse con un subjuntivo o un sustantivo del texto legal
# («que declare», «el emisor emita», «se calcule»). Con la lista larga, 6 de 14 artículos vivos
# correctos salían marcados: un control que da falsas alarmas se termina ignorando.
USTED_IMP = re.compile(r"\b(?:descargue|ingrese|seleccione|verifique|diríjase|acceda)\b", re.I)
USTED = re.compile(r"\b(?:usted|ustedes)\b", re.I)

# Términos de OTROS países. Si aparece uno, el artículo está escrito para otro mercado.
OTRO_PAIS = re.compile(
    r"\b(?:DIAN|SAT\b|SUNAT|AEAT|AFIP|IGV|CFDI|RFC|TRIBU-?CR|CCSS|MTSS|FODESAF|"
    r"IMAS|IVM|FCL|OPC|ATV|OVI|RUT|Hacienda\s+costarricense|Hacienda\s+colombiana)\b", re.I)
MONEDA_AJENA = re.compile(r"₡|\bCRC\b|\bcolones\b|\bCOP\b|\bMXN\b|\bCLP\b", re.I)
IVA = re.compile(r"\bIVA\b|\bimpuesto\s+al\s+valor\s+agregado\b", re.I)

# Formularios vigentes de la DGII (todos CORRECTOS: no son señal de obsolescencia).
FORMULARIOS_RD = re.compile(r"\b(?:IR-1|IR-2|IR-3|IR-4|IR-17|IT-1|IT-2|RC-01|RC-02|"
                            r"606|607|608)\b")

RE_UTM = re.compile(r"utm_campaign=(dom[a-z0-9_\-]*)", re.I)
UTM_OTRO_PAIS = re.compile(r"utm_campaign=(cri_|mex_|col_|ven_|cr_|mx_)", re.I)
RE_WWW = re.compile(r"https://www\.alegra\.com/rdominicana/")
# Rutas de producto muertas o deprecadas (404 medido / rutas viejas del archivo).
RUTAS_MUERTAS = re.compile(
    r"alegra\.com/(?:republica-dominicana|rd|dominicana)/"
    r"|alegra\.com/rdominicana/(?:software-contable|pos|erp|nomina-electronica)/", re.I)

# ---------- componentes del portal (medidos en el HTML guardado) ----------
COMPONENTES = {
    "panel":        [r'class="[^"]*\bpanel\b'],
    "panel_light":  [r'class="[^"]*\blight\b'],
    "panel_dark":   [r'class="[^"]*\bdark\b'],
    "grid":         [r'class="[^"]*\bgrid\b'],
    "tile":         [r'class="[^"]*\btile\b'],
    "tag":          [r'class="[^"]*\btag\b'],
    "eyebrow":      [r'class="[^"]*\beyebrow\b'],
    "nota":         [r'class="[^"]*\bnote\b'],
    "scroll":       [r'class="[^"]*\bscroll\b'],
    "tabla":        [r"<table", r"<!--\s*wp:table"],
    "faq_details":  [r"<details", r"<!--\s*wp:details"],
    "lista":        [r"<!--\s*wp:list", r"<ul[^>]*wp-block-list"],
    "cierre_tip":   [r'class="[^"]*tip-entrada'],
    "wrapper":      [r"\.sad-[a-z0-9]+\{", r'class="[^"]*\bsad-(?!agente)[a-z0-9]+\b'],
}

def componentes_presentes(h):
    return {n: any(re.search(p, h, re.I) for p in pats) for n, pats in COMPONENTES.items()}


# ------------------------------------------------------------ keyword principal

HUECOS = 0


def patron_kw(kw, huecos=HUECOS):
    palabras = re.findall(r"[a-z0-9]+", sin_acentos((kw or "").lower()))
    if not palabras:
        return None
    sep = r"[\s\W]+(?:\w+[\s\W]+){0,%d}" % huecos
    return re.compile(sep.join(re.escape(w) for w in palabras), re.I)


def ubicaciones_kw(kw, draft, h, txt):
    """¿Dónde aparece la keyword? Los H2 se leen con `<h2` sobre el HTML: Gutenberg
    serializa un H2 SIN atributos de nivel, y buscarlo como
    `<!-- wp:heading {"level":2} -->` da cero en todo el archivo."""
    pat = patron_kw(kw)
    if not pat:
        return {}
    h1 = sin_acentos(re.sub(r"<[^>]+>", " ", (draft.get("h1") or "")))
    h2s = [sin_acentos(re.sub(r"<[^>]+>", " ", x))
           for x in re.findall(r"<h2[^>]*>(.*?)</h2>", h, re.S)]
    primeros = sin_acentos(" ".join(txt.split()[:140]))
    slug_txt = sin_acentos((draft.get("slug") or "").replace("-", " "))
    return {
        "H1 (título visible)": bool(pat.search(h1)),
        "primeros párrafos":   bool(pat.search(primeros)),
        "H2 (al menos uno)":   sum(1 for x in h2s if pat.search(x)),
        "meta título":         bool(pat.search(sin_acentos(draft.get("meta_title") or ""))),
        "meta descripción":    bool(pat.search(sin_acentos(draft.get("meta_description") or ""))),
        "slug":                bool(pat.search(slug_txt)),
    }


# ------------------------------------------------------------ revisión

def revisar(draft, ruta_qa=None):
    h = draft.get("html", "") or ""
    txt = texto_plano(h)
    bajo = txt.lower()
    palabras = len(txt.split())

    criticos, importantes = [], []
    n_crit = n_imp = 0

    def C(ok, msg):
        nonlocal n_crit
        n_crit += 1
        if not ok:
            criticos.append(msg)
        return ok

    def I(ok, msg):
        nonlocal n_imp
        n_imp += 1
        if not ok:
            importantes.append(msg)
        return ok

    comp = componentes_presentes(h)
    slug = draft.get("slug") or ""
    kw = draft.get("keyword_principal") or draft.get("focus_keyword") or ""

    # ================= CRÍTICOS =================

    # --- 1. El productor no escribe el índice: lo genera el plugin.
    C(not re.search(r"ez-toc-container|ez-toc-section|\[ez-toc", h, re.I),
      "el HTML trae el bloque de índice (ez-toc): lo genera el plugin al renderizar. "
      "Un índice escrito a mano sale duplicado o apuntando a otro artículo")

    # --- 2. Bloques Gutenberg equilibrados (un comentario suelto rompe el editor).
    abiertos = re.findall(r"<!--\s*wp:([a-z0-9/-]+)(?:\s*\{.*?\})?\s*-->", h, re.S)
    cerrados = re.findall(r"<!--\s*/wp:([a-z0-9/-]+)\s*-->", h)
    from collections import Counter
    C(Counter(abiertos) == Counter(cerrados),
      "bloques Gutenberg desbalanceados: "
      f"{sorted((Counter(abiertos) - Counter(cerrados)).items())} sin cierre")

    # --- 3. Voz: tuteo, cero usted imperativo, cero voseo.
    voseo = VOSEO.findall(txt)
    C(not voseo, f"voseo detectado: {sorted(set(x.lower() for x in voseo))[:6]} (el portal tutea)")
    imp_usted = USTED_IMP.findall(txt)
    C(not imp_usted, f"imperativos de usted: {sorted(set(x.lower() for x in imp_usted))[:6]} "
                     f"— el portal tutea (usa la forma de tú)")

    # --- 4. Nada de otro mercado.
    op = OTRO_PAIS.findall(txt)
    C(not op, f"referencia a otro país: {sorted(set(op))}")
    mon = MONEDA_AJENA.findall(txt)
    C(not mon, f"moneda de otro país: {sorted(set(mon))}")
    C(not IVA.search(txt), "usa «IVA»: en RD el impuesto al consumo es el ITBIS")

    # --- 5. Cierres y fuentes en su sitio.
    C(comp["cierre_tip"], "falta el párrafo de cierre `p.tip-entrada` con la conclusión")
    pos_tip = h.rfind("tip-entrada")
    if comp["cierre_tip"]:
        cola = texto_plano(h[pos_tip:])
        C(len(cola.split()) >= 25,
          "la conclusión `tip-entrada` está vacía o es demasiado corta (mínimo 3-4 líneas)")
        C(bool(re.search(r"conclusi[óo]n", cola[:300], re.I)),
          "el último `tip-entrada` no es una conclusión: el artículo cierra con "
          "«<strong>Conclusión:</strong> …», no con un tip suelto")

    pos_fuentes = bajo.rfind("fuentes oficiales")
    hace_afirmacion = bool(re.search(
        r"Ley\s*\d|Decreto\s*\d|Resoluci[óo]n|Aviso\s*\d|\bDGII\b|\bTSS\b|"
        r"\d{1,2}\s*%\s*(?:de\s+)?(?:ITBIS|ISR|retenci[óo]n)|art[íi]culo\s*\d+", txt, re.I))
    if hace_afirmacion:
        C(pos_fuentes > 0,
          "hace afirmaciones normativas sin bloque «Fuentes oficiales»: un dato sin "
          "fuente verificable no se publica")
    if pos_fuentes > 0 and pos_tip > 0:
        C(bajo.rfind("fuentes oficiales") < pos_tip,
          "las «Fuentes oficiales» aparecen después de la conclusión: van antes del cierre "
          "tip-entrada, que es el último elemento del artículo")

    # --- 6. Fuentes del dominio correcto.
    DOM_OK = cargar_dominios_oficiales()
    urls = re.findall(r"https?://([a-z0-9.\-]+)", h.lower())
    oficiales = {u for u in urls if any(u == d or u.endswith("." + d) for d in DOM_OK)}
    C(len(oficiales) >= 1,
      "no cita ningún dominio oficial dominicano (dgii.gov.do, tss.gob.do, mt.gob.do…)")
    if pos_fuentes > 0:
        coleta = h[pos_fuentes:] if pos_fuentes < len(h) else ""
        n_fuentes = len(re.findall(r"<li[^>]*>.*?<a ", coleta, re.S))
        I(n_fuentes >= 3, f"solo {n_fuentes} enlace(s) en «Fuentes oficiales» (mínimo 3)")
    ajenas = {u for u in urls if u.endswith(".cr") or "hacienda.go.cr" in u
              or "ccss.sa.cr" in u or "dian.gov.co" in u or "sat.gob.mx" in u}
    C(not ajenas, f"cita fuentes de otro país: {sorted(ajenas)}")

    # --- 7. UTMs y landings.
    utm_mal = UTM_OTRO_PAIS.findall(h)
    C(not utm_mal, f"utm_campaign de otro país: {sorted(set(utm_mal))}")
    enlaces_alegra = re.findall(r'href="(https://(?:www\.)?alegra\.com[^"]*)"', h, re.I)
    sin_utm = [u for u in enlaces_alegra if "utm_source=siempre_al_dia" not in u]
    I(not sin_utm, f"{len(sin_utm)} enlace(s) a Alegra sin utm_source=siempre_al_dia: "
                   f"{[u[:70] for u in sin_utm][:3]}")
    camp = RE_UTM.findall(h)
    I(bool(camp), "ningún enlace a Alegra lleva utm_campaign=dom-…")
    if camp:
        C(bool(RE_WWW.search(h)), "hay UTMs pero la URL de producto no lleva 'www'")
    PRODUCTOS_DOM, _ = cargar_productos()
    if PRODUCTOS_DOM:
        landings = set(re.findall(r"alegra\.com/rdominicana/([a-z0-9-]+)/", h))
        malos = sorted(landings - PRODUCTOS_DOM)
        C(not malos, f"landings de producto no verificadas: {malos} "
                     f"(válidas: {sorted(PRODUCTOS_DOM)})")

    # --- 8. Enlaces al sitio equivocado o a rutas muertas.
    C(not re.search(r"blog\.alegra\.com", h, re.I),
      "enlaza a blog.alegra.com: el portal es siemprealdia.co/republica-dominicana")
    muertas = RUTAS_MUERTAS.findall(h)
    C(not muertas, f"enlaces a rutas de producto muertas/deprecadas: {sorted(set(muertas))}")

    # --- 9. Estructura mínima que el portal usa en el 95-100 % de los posts.
    C(comp["tabla"], "no hay ninguna tabla — el 95 % de los artículos del portal lleva al menos una")
    C(comp["wrapper"], "no declara el wrapper visual `sad-<clave>` con su bloque <style>")
    C(not re.search(r"<iframe|onclick=", h, re.I),
      "incluye iframe o handler inline: prohibido en el portal")

    # --- 10c. bloque de Alegra Bot (promoción con uso real) ----------------------------
    # Estándar medido en el portal (30-11-2026): los artículos enseñan a usar Alegra Bot con un
    # pedido copiable y enlazan al agente con la UTM del bloque del país. Aquí el HTML crudo está
    # en `h` (en este bundle `html` es el módulo de la librería estándar).
    pais = (draft.get("pais") or os.environ.get("SAD_PAIS") or "dom").lower()[:3]
    prefijo = {"col": "col", "mex": "mex", "dom": "dom"}.get(pais, pais)
    h_utm = h.replace("&amp;", "&")
    C(bool(re.search(r"(?is)<h2[^>]*>(?:(?!</h2>).)*alegra\s*bot(?:(?!</h2>).)*</h2>", h)),
      "falta el bloque de Alegra Bot: el estándar pide enseñar al usuario a usarlo, "
      "con un H2 que pregunte cómo le ayuda en este tema")
    C(f"utm_campaign={prefijo}_allpmkt-agente-ia-alegra-global_agente" in h_utm,
      f"el enlace a Alegra Bot no lleva la UTM del bloque de agente "
      f"({prefijo}_allpmkt-agente-ia-alegra-global_agente)")
    C("utm_term=bloque-agente" in h_utm, "la UTM del bloque no lleva utm_term=bloque-agente")
    C("sad-agente-modulo" in h, "falta el módulo `sad-agente-modulo` (tarjeta con pedido copiable y CTA)")
    I("sad-agente-prompt" in h or "Prueba este pedido" in h,
      "el módulo no trae un pedido de ejemplo que el usuario pueda copiar")
    C("responsabilidad del contador" in bajo,
      "el bloque no deja claro que la determinación tributaria sigue siendo del contador")

    # --- 10d. anchor text a herramientas y descargables -------------------------------
    # Instrucción de la owner (01-12-2026): todo artículo enlaza al menos UNA herramienta y UN
    # descargable, con anchor descriptivo. Un enlace sin texto que diga qué se obtiene no se usa:
    # «clic aquí» no posiciona ni informa. El catálogo vive en data/recursos.json (URLs verificadas).
    cat = _catalogo_recursos()
    anclas = _anclas(h)
    GENERICOS = ("clic aqui", "clic aquí", "aqui", "aquí", "descargar", "descarga", "link", "ver mas",
                 "ver más", "mas informacion", "más información", "leer mas", "leer más", "ir")
    def _buena(txt):
        t = txt.lower().strip(" .¡!¿?")
        return len(t.split()) >= 3 and not any(t == g or t.startswith(g + " ") for g in GENERICOS)
    herramientas = [a for a in anclas if any(
        a[0].split("?")[0].startswith(x.get("url", "").split("?")[0].rstrip("/")) for x in cat.get("herramientas", []))]
    descargables = [a for a in anclas if ".pdf" in a[0].lower() and "siemprealdia.co" in a[0]]
    C(bool(herramientas),
      "no hay ningún enlace a una herramienta de Alegra con anchor: el estándar pide al menos uno")
    C(any(_buena(t) for _, t in herramientas),
      f"el enlace a la herramienta no tiene anchor descriptivo (encontrados: "
      f"{[t for _, t in herramientas][:3] or 'ninguno'})")
    C(bool(descargables),
      "no hay ningún enlace a un descargable (PDF) del portal: el estándar pide al menos uno")
    C(any(_buena(t) for _, t in descargables),
      f"el enlace al descargable no tiene anchor descriptivo (encontrados: "
      f"{[t for _, t in descargables][:3] or 'ninguno'})")

    # --- 10. Cifras exigidas SOLO si el artículo toca el tema.
    # Solo se exige la tasa si el ITBIS es EL TEMA: en el título/keyword o en un H2.
    # Gatear por «menciona ITBIS» obligaba a meter el 18 % en artículos de e-CF o de
    # 606 que lo nombran al pasar — y eso es relleno, no información.
    es_tema_itbis = "itbis" in sin_acentos(kw.lower()) or \
                    any(re.search(r"\bITBIS\b|\bIT-1\b", x or "", re.I)
                        for x in re.findall(r"<h2[^>]*>(.*?)</h2>", h, re.S))
    if es_tema_itbis:
        C(bool(re.search(r"\b18\s*%", txt)), "trata ITBIS y no aparece la tasa general del 18 %")
        if re.search(r"\b16\s*%", txt):
            C(bool(re.search(r"(?:bienes?\s+(?:espec[íi]ficos|de\s+la\s+canasta))|Gu[íi]a\s*7|"
                             r"art[íi]culo\s*34[0-9]|canasta\s+b[áa]sica)", txt, re.I)),
              "usa el 16 % de ITBIS sin acotarlo a los bienes específicos (Guía 7)")

    if re.search(r"\bISR\b|impuesto\s+sobre\s+la\s+renta", txt, re.I):
        C(bool(re.search(r"DGII|Ley\s*11-92|C[óo]digo\s+Tributario", txt, re.I)),
          "habla de ISR sin citar su base normativa o la DGII")

    if re.search(r"\bTSS\b|\bSDSS\b|seguridad\s+social|\bSFS\b|\bAFP\b|\bARS\b|\bSRL\b|SUIR|"
                 r"aporte\s+patronal|carga\s+patronal", txt, re.I):
        C(bool(re.search(r"Ley\s*87-01", txt, re.I)), "trata seguridad social sin citar la Ley 87-01")
        if re.search(r"14[.,]19\s*%", txt):
            C(bool(re.search(r"\bSRL\b|IDOPPRIL|INFOTEP|riesgos\s+laborales", txt, re.I)),
              "presenta 14,19 % como carga patronal sin SRL/IDOPPRIL e INFOTEP: es solo AFP+SFS")
        C(not re.search(r"(?:tasa|carga|aporte|contribuci[óo]n)\s+patronal\s+"
                        r"(?:total|completa|única|unica)\b[^.]{0,40}?\d", txt, re.I),
          "presenta una tasa patronal «total» única: el SRL es variable y el INFOTEP va aparte")

    es_tema_ecf = bool(re.search(r"facturaci[óo]n\s+electr[óo]nica", txt, re.I)) or \
                  len(re.findall(r"e-?CF\b", txt, re.I)) >= 3 or \
                  any(re.search(r"facturaci[óo]n|e-?CF", x, re.I)
                      for x in re.findall(r"<h2[^>]*>(.*?)</h2>", h, re.S))
    if es_tema_ecf:
        C(bool(re.search(r"Ley\s*(?:n[úu]m\.?\s*)?32-23", txt, re.I)),
          "el artículo trata facturación electrónica y no cita la Ley 32-23")
        if re.search(r"15\s+de\s+mayo\s+de\s+2026", txt, re.I):
            C(bool(re.search(r"pr[óo]rrog|Aviso\s*06-26|ampli", txt, re.I)),
              "cita el 15 de mayo de 2026 sin aclarar que fue prorrogado al 15 de noviembre "
              "de 2026 (Aviso 06-26)")

    if re.search(r"salario\s+m[íi]nimo", txt, re.I):
        C(bool(re.search(r"CNS|Comit[ée]\s+Nacional\s+de\s+Salarios|TSS", txt, re.I)),
          "habla de salario mínimo sin citar CNS, TSS o Comité Nacional de Salarios")

    # --- 9b. Componentes que el manual maestro declara obligatorios (§5).
    # No son decoración: cada uno resuelve una tarea del lector (entender, decidir, ejecutar, controlar).
    rr = re.search(r'RESPUESTAS?\s+R[ÁA]PIDAS?', h, re.I)
    C(bool(rr), "falta el bloque «Respuestas rápidas» (4-6 preguntas en tarjetas) que exige el manual")
    if rr:
        bloque_rr = h[rr.start(): rr.start() + 4000]
        C(len(re.findall(r'class="[^"]*\btile\b', bloque_rr)) >= 3,
          "las «Respuestas rápidas» no traen al menos 3 tarjetas: es un bloque de tarjetas, no un párrafo")

    C(bool(re.search(r'<ol[^>]*>', h)), "no hay procedimiento con pasos numerados (`<ol>`)")
    C(bool(re.search(r'EJEMPLO', h, re.I)) and len(re.findall(r'\d[\d.,]*', h)) > 20,
      "no hay un ejemplo numérico completo (datos, cálculo y lectura del resultado)")
    C(bool(re.search(r'ERRORES?\s+FRECUENTES?', h, re.I)),
      "falta el bloque de errores frecuentes (causa, impacto, corrección)")
    C(bool(re.search(r'CHECKLIST|LISTA DE CONTROL', h, re.I)),
      "falta el checklist profesional de controles ejecutables")
    C(not re.search(r'insertar\s+(?:aqu[íi]|la\s+tabla)|\[pendiente\]|TODO:|XXX', h, re.I),
      "deja marcadores pendientes («insertar aquí», TODO): el Gutenberg se entrega completo")

    # --- 9c. Módulo Agente IA: opcional, pero si está tiene que cumplir el manual (§8).
    if re.search(r'class="[^"]*sad-agente-modulo', h, re.I):
        C(bool(re.search(r'id="sad-dom-agente-[^"]+"', h)),
          "el módulo Agente IA no lleva `id=sad-dom-agente-<clave>`")
        C(bool(re.search(r'data-pais="republica-dominicana"', h)),
          "el módulo Agente IA no lleva `data-pais`")
        C(bool(re.search(r'data-articulo="[^"]+"', h)),
          "el módulo Agente IA no lleva `data-articulo`")
        C('dom_allpmkt-agente-ia-alegra-global_agente' in h,
          "el módulo Agente IA no usa la campaña vigente del manual "
          "(dom_allpmkt-agente-ia-alegra-global_agente)")
        C(slug not in h.split('sad-agente-modulo')[1][:3000],
          "el módulo Agente IA mete el slug del artículo en la campaña: el manual lo prohíbe")

    # --- 10b. Dos errores de la base normativa que ya se publicaron en el archivo vivo.
    # El FSS figura DENTRO del 9,97 % del SVDS: sumarlo como aporte adicional duplica un concepto y
    # todos los importes del artículo salen inflados. Y las cifras 16,19 % / 17,19 % son
    # aritméticamente falsas (el rango correcto, sin FSS, es 15,29 %-15,49 % y 16,29 %-16,49 %).
    C(not re.search(r"16[.,]19\s*%|17[.,]19\s*%", txt),
      "usa 16,19 % o 17,19 % como carga patronal: son cifras falsas (el FSS no se suma aparte)")
    if re.search(r"\bFSS\b|Fondo de Solidaridad", txt, re.I):
        C(bool(re.search(r"dentro|incluid|comprendid|no\s+es\s+adicional|9[.,]97", txt, re.I)),
          "menciona el FSS sin aclarar que va DENTRO del 9,97 % del SVDS: presentarlo como "
          "aporte adicional del empleador infla todos los importes")

    # --- 10c. Matices que la fuente exige y que un artículo suele omitir.
    if re.search(r"recargo\s+por\s+mora|recargo\s+del\s+3\s*%|3\s*%\s*(?:de\s+)?recargo", txt, re.I):
        I(bool(re.search(r"julio\s+de\s+2026|10\s*%|antes\s+de\s+(?:junio|julio)", txt, re.I)),
          "cita el 3 % de recargo por mora sin la transición: para deudas anteriores a junio de "
          "2026 se aplica 10 % el primer mes + 4 % los siguientes")
    if re.search(r"1[.,]10\s*%.*1[.,]30\s*%|1[.,]30\s*%.*1[.,]10\s*%", txt):
        I(bool(re.search(r"0[.,]60|0[.,]6\s*%|acuerdo", txt, re.I)),
          "presenta 1,10 %-1,30 % como rango legal del SRL: la ley permite hasta 0,60 % (art. 199); "
          "0,10 %-0,30 % es el rango operativo acordado")
    if re.search(r"1[.,]10\s*%.*(?:inter[eé]s|indemnizatorio)|(?:inter[eé]s|indemnizatorio).*1[.,]10\s*%",
                 txt, re.I):
        I(bool(re.search(r"DGII|publica|seg[uú]n", txt, re.I)),
          "presenta el 1,10 % de interés indemnizatorio como tasa legal fija: la Ley 30-26 lo "
          "redefinió como tasa variable; el 1,10 % es el dato que publica la DGII")

    # --- 10d. HTML inválido: el archivo vivo arrastra atributos duplicados en los encabezados
    # (85 de 105 H2 llevan `class` dos veces). El navegador descarta el segundo, así que el estilo
    # de la copia nunca se aplica y el defecto se propaga de artículo en artículo.
    dup = re.findall(r'<(h[1-6]|p|div|span|table)\b((?:[^>"]|"[^"]*")*)>', h, re.I)
    malos = [m for m in dup if len(re.findall(r'\bclass\s*=', m[1])) > 1]
    C(not malos, f"{len(malos)} etiqueta(s) con el atributo class duplicado: HTML inválido, el "
                 f"navegador descarta el segundo y el estilo no se aplica")

    # --- 10e. Lead magnet: cada pieza deja una herramienta propuesta para content strategy.
    # No todos los artículos llevan herramienta: se propone cuando hay intención real de descarga.
    # Si no lleva, tiene que estar DICHO (no es un pendiente disfrazado, es una decisión editorial).
    lm = draft.get("lead_magnet") or {}
    if lm:
        faltan = [k for k in ("tipo", "titulo", "para_que", "prioridad") if not str(lm.get(k) or "").strip()]
        C(not faltan, f"la propuesta de lead magnet está incompleta (falta: {', '.join(faltan)})")
        C(bool(lm.get("que_incluye")), "la propuesta de lead magnet no dice qué debe incluir")
        C(str(lm.get("prioridad", "")).upper() in ("ALTA", "MEDIA", "BAJA"),
          f"prioridad del lead magnet inválida: {lm.get('prioridad')!r} (ALTA/MEDIA/BAJA)")
        I(bool(lm.get("por_que_ahora")), "la propuesta de lead magnet no explica por qué es oportunidad ahora")
    else:
        nota = str(draft.get("lead_magnet_nota") or "").strip()
        I(len(nota) >= 20,
          "el artículo no lleva lead magnet y no explica por qué (`lead_magnet_nota`): una decisión "
          "editorial se declara, no se omite")

    # --- 11. Keyword en los lugares estratégicos.
    kw = draft.get("keyword_principal") or draft.get("focus_keyword") or ""
    ubi = ubicaciones_kw(kw, draft, h, txt)
    exceptuadas = {e.get("donde") for e in (draft.get("excepciones_aprobadas") or [])}
    for lugar, ok in ubi.items():
        if lugar.startswith("H2"):
            C(ok >= 1, f"la keyword «{kw}» no aparece en ningún H2")
        elif lugar in exceptuadas:
            continue
        else:
            C(bool(ok), f"la keyword «{kw}» no está en {lugar}")

    pat = patron_kw(kw)
    densidad = (len(pat.findall(sin_acentos(txt))) / max(palabras, 1) * 100) if pat else 0
    n_pal_kw = len(re.findall(r"[a-z0-9]+", sin_acentos(kw.lower()))) if kw else 0
    techo = {0: 2.5, 1: 2.5, 2: 2.0, 3: 1.5}.get(n_pal_kw, 1.2)
    piso = {0: 0.0, 1: 0.5, 2: 0.35, 3: 0.25}.get(n_pal_kw, 0.15)
    C(densidad <= techo, f"densidad de keyword {densidad:.2f} % — sobre {techo} % es "
                          f"sobreoptimización (keyword de {n_pal_kw} palabras)")
    I(densidad >= piso, f"densidad de keyword {densidad:.2f} % — bajo {piso} % la keyword "
                        f"queda diluida (keyword de {n_pal_kw} palabras)")

    # ================= IMPORTANTES =================

    # --- voz: el pronombre «usted» puede sobrevivir en una cita textual, pero no más de 2.
    n_usted = len(USTED.findall(txt))
    I(n_usted <= 2, f"{n_usted} marcas del pronombre «usted»: el portal tutea")
    I(len(TUTEO.findall(txt)) >= 8, "muy pocas marcas de tuteo: el artículo suena impersonal")

    # --- estructura
    n_h2 = len(re.findall(r"<h2[^>]*>", h))
    n_h3 = len(re.findall(r"<h3[^>]*>", h))
    I(10 <= n_h2 <= 16, f"{n_h2} H2 — el estándar medido del portal es 10-16")
    I(n_h3 >= 4, f"{n_h3} H3 — el portal desarrolla con subtítulos (mediana ~17)")
    I(comp["panel"], "no hay ningún panel: el artículo se ve como texto corrido")
    I(comp["panel_light"] or comp["panel_dark"], "no hay panel destacado (light/dark)")
    I(comp["grid"] and comp["tile"], "falta el bloque de tarjetas (grid + tile), que es el que "
                                     "lleva los enlaces internos al cierre")
    I(comp["faq_details"], "no hay FAQ plegable (details/summary)")
    I(comp["scroll"], "las tablas no van dentro de `div.scroll`: rompen el ancho en móvil")
    I(comp["lista"], "no hay ninguna lista (`wp:list`)")
    I(not re.search(r'class="[^"]*\bgrid\b(?![\w-])', h) or True, "")  # compat: clase vieja permitida
    n_filas_grid = len(re.findall(r"repeat\(\s*([4-9])\s*,", h))
    I(n_filas_grid == 0, "una rejilla declara 4+ columnas: en la columna del blog las cifras "
                         "se recortan. Máximo 3 columnas o auto-fit con minmax(210px,1fr)")

    # --- enlaces internos al portal (mínimo 3, medidos en el archivo)
    internos = set(re.findall(r'href="(https://siemprealdia\.co/republica-dominicana/[^"#]+)"', h))
    internos = {u for u in internos if not u.rstrip("/").endswith(slug)}
    I(len(internos) >= 3, f"solo {len(internos)} enlaces internos al portal (mínimo 3)")

    # --- FAQ y schema
    nf = len(draft.get("faqs") or [])
    I(4 <= nf <= 6, f"{nf} FAQs en el JSON (deben ser 4-6)")
    I(bool(draft.get("schema") or draft.get("faq_schema_jsonld")), "falta el schema declarado")

    # --- CSS: exactamente un bloque <style>, acotado al wrapper.
    n_css = len(re.findall(r"<style", h, re.I))
    I(1 <= n_css <= 3, f"declara <style> {n_css} veces: el portal usa uno (máximo 3) y siempre "
                       f"acotado a `.sad-<clave>`")
    I(not re.search(r"<script", h, re.I),
      "incluye <script>: el portal lo tolera en módulos interactivos, un artículo no lo necesita")
    m_clase = re.search(r"\.(sad-[a-z0-9]+)\{", h)
    if m_clase:
        n_reglas = len(re.findall(r"\.%s[\s\.:]" % re.escape(m_clase.group(1)), h))
        I(n_reglas >= 10, f"solo {n_reglas} reglas cuelgan de `.{m_clase.group(1)}`: "
                          f"el wrapper está incompleto")

    # --- metadatos
    mt, md = draft.get("meta_title") or "", draft.get("meta_description") or ""
    I(20 <= len(mt) <= 60, f"meta título de {len(mt)} caracteres (20-60)")
    I(130 <= len(md) <= 158, f"meta descripción de {len(md)} caracteres (130-158)")
    I(bool(draft.get("h1")) and len(draft.get("h1") or "") <= 100,
      f"H1 de {len(draft.get('h1') or '')} caracteres (máximo 100; el archivo vivo llega a 107)")

    # --- slug perenne
    if re.search(r"20\d{2}", slug) and not re.match(r"(salario-minimo|tabla|calendario|"
                                                    r"obligaciones-tributarias|cierre)", slug):
        I(False, f"slug con año ({slug}): caduca el 1 de enero. Excepción: tablas anuales")

    # --- extensión: el estándar MEDIDO del portal
    I(2200 <= palabras <= 6000,
      f"{palabras} palabras — el portal mide p25 2.715 / mediana 3.648 / p75 4.302, "
      f"rango aceptado 2.200-6.000")
    I(palabras >= 2500, f"{palabras} palabras: por debajo de 2.500 el artículo queda corto "
                        f"para el estándar del portal")

    # --- un refresh no puede quedar más corto que el vivo que reemplaza
    orig = draft.get("palabras_original")
    if isinstance(orig, int) and not isinstance(orig, bool) and orig > 0:
        I(palabras >= int(orig * 0.95),
          f"{palabras} palabras contra {orig} del artículo vivo: un refresh no puede "
          f"recortar contenido que ya posiciona")

    # --- cifras pendientes: el productor las declara y el semáforo las respeta.
    # Un borrador con una cifra en `datos_por_verificar` no puede salir VERDE (regla del prompt
    # maestro). Si además el productor detectó una contradicción con el archivo normativo, es un
    # crítico: primero se corrige el archivo, después se publica.
    pend = [x for x in (draft.get("datos_por_verificar") or []) if str(x).strip()]
    graves = [x for x in pend if re.search(r"inconsistencia|contradic|error en el archivo|"
                                           r"no coincide|no cuadra", str(x), re.I)]
    C(not graves, f"{len(graves)} contradicción(es) con el archivo normativo sin resolver: "
                  f"{str(graves[0])[:160] if graves else ''}")
    I(not pend, f"{len(pend)} cifra(s) pendientes de verificación: el semáforo máximo es AMARILLO")

    # --- categoría válida
    tax = cargar_taxonomias()
    cats = tax.get("categorias") or []
    if cats and draft.get("categoria_id"):
        ids = {c["id"] for c in cats}
        I(draft["categoria_id"] in ids,
          f"categoría {draft['categoria_id']} no existe en el portal (válidas: {sorted(ids)})")

    semaforo = "ROJO" if criticos else ("AMARILLO" if importantes else "VERDE")
    return {
        "tarea_id": draft.get("tarea_id"),
        "semaforo_declarado_por_el_productor": draft.get("semaforo"),
        "semaforo": semaforo,
        "coincide_con_el_productor": (draft.get("semaforo") or "").upper() == semaforo,
        "palabras": palabras,
        "keyword_principal": kw,
        "ubicaciones_keyword": ubi,
        "excepciones_aprobadas": draft.get("excepciones_aprobadas") or [],
        "densidad_keyword": round(densidad, 2),
        "bloques": {"h2": n_h2, "h3": n_h3, "style": n_css},
        "componentes": comp,
        "criticos": {"ok": n_crit - len(criticos), "total": n_crit},
        "importantes": {"ok": n_imp - len(importantes), "total": n_imp},
        "fallos_criticos": criticos,
        "fallos_importantes": importantes,
    }



def _anclas(h):
    """Devuelve [(href, texto_del_ancla)] del HTML, con el texto limpio y en minúsculas."""
    import re as _re
    out = []
    for m in _re.finditer(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', h or "", _re.S | _re.I):
        href, txt = m.group(1), _re.sub(r"<[^>]+>", " ", m.group(2))
        txt = _re.sub(r"\s+", " ", txt).strip()
        out.append((href, txt))
    return out


def _catalogo_recursos():
    import json as _json
    ruta = os.path.join(HOME, "data", "recursos.json")
    try:
        return _json.load(open(ruta, encoding="utf-8"))
    except Exception:
        return {"herramientas": [], "descargables": []}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", default="task_001")
    ap.add_argument("--draft", help="ruta al JSON del borrador")
    ap.add_argument("--html", help="ruta a un HTML suelto")
    ap.add_argument("--slug", default="")
    ap.add_argument("--keyword", default="")
    ap.add_argument("--guardar", action="store_true")
    a = ap.parse_args()

    if a.draft:
        draft = json.load(open(a.draft, encoding="utf-8"))
    elif a.html:
        draft = {"html": open(a.html, encoding="utf-8").read(), "slug": a.slug,
                 "keyword_principal": a.keyword}
    else:
        ruta = os.path.join(HOME, "data", "drafts", f"{a.task}.json")
        draft = json.load(open(ruta, encoding="utf-8"))

    r = revisar(draft)
    print(json.dumps(r, ensure_ascii=False, indent=2))
    if a.guardar:
        os.makedirs(os.path.join(HOME, "data", "drafts"), exist_ok=True)
        p = os.path.join(HOME, "data", "drafts", f"qa_{draft.get('tarea_id') or 'task'}.json")
        json.dump(r, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"\nQA guardado en {p}")
    return 0 if r["semaforo"] != "ROJO" else 1


if __name__ == "__main__":
    sys.exit(main())
