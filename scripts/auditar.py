#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Auditor de contenido publicado — capa independiente del productor.

El productor no puede auditarse: escribe, se declara verde y sigue. Este script mira lo que
**está en el aire**, no lo que el pipeline creía haber escrito, y responde tres preguntas:

    1. ¿La página se ve y se enlaza como debe?        (estructura, índice, enlaces, imagen)
    2. ¿Las cifras que afirma están respaldadas?      (contra data/regulatory-facts.md)
    3. ¿Dice algo que no puede decir?                  (voz, otro país, promesas de producto)

Uso:
    python scripts/auditar.py --post 8249               # un post por ID (usa el HTML guardado)
    python scripts/auditar.py --url https://…            # una URL pública (usa el HTML renderizado)
    python scripts/auditar.py --ultimos 10               # los últimos 10 publicados
    python scripts/auditar.py --post 8249 --json         # solo el JSON

Salida: data/auditoria/<slug>.json + <slug>.md. Código 1 si hay hallazgos críticos.
"""
import argparse, html, json, os, re, sys, urllib.request, urllib.error
from datetime import datetime

HOME = os.environ.get("SAD_DOM_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HOME, "scripts"))
import hechos  # noqa: E402

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
BASE = "https://siemprealdia.co/republica-dominicana"
OUT = os.path.join(HOME, "data", "auditoria")


# ------------------------------------------------------------------ utilidades

def _env():
    env = {}
    p = os.path.join(HOME, ".env")
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            l = l.strip()
            if l and not l.startswith("#") and "=" in l:
                k, v = l.split("=", 1)
                env[k.strip()] = v.strip()
    return env


def _auth_header():
    import base64
    env = _env()
    user, pw = env.get("WP_USER", ""), env.get("WP_APP_PASSWORD", "")
    if not (user and pw):
        return None
    return "Basic " + base64.b64encode(f"{user}:{pw}".encode()).decode()


def _get(url, auth=False, timeout=60):
    h = {"User-Agent": UA, "Accept": "application/json, text/html;q=0.9"}
    if auth:
        a = _auth_header()
        if a:
            h["Authorization"] = a
    r = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(r, timeout=timeout) as f:
        return f.read().decode("utf-8", "ignore"), f.status


def _post(pid):
    cuerpo, _ = _get(f"{BASE}/wp-json/wp/v2/posts/{pid}?context=edit", auth=True)
    return json.loads(cuerpo)


def _landings_validas():
    p = os.path.join(HOME, "data", "productos_dom.json")
    if not os.path.exists(p):
        return set(), set()
    d = json.load(open(p, encoding="utf-8"))
    slugs = {(x.get("slug") or "").strip("/").split("/")[0]
             for x in d.get("landings_verificadas", []) if x.get("slug")}
    urls = {x["url"].rstrip("/") for x in d.get("landings_verificadas", []) if x.get("url")}
    return {s for s in slugs if s}, urls


DOMINIOS_OFICIALES = {
    "dgii.gov.do", "ayuda.dgii.gov.do", "tss.gob.do", "mt.gob.do", "consultoria.gov.do",
    "presidencia.gob.do", "bancentral.gov.do", "cnss.gob.do", "sipen.gob.do", "idoppril.gob.do",
    "infotep.gob.do", "gacetaoficial.gob.do", "dgcp.gov.do", "micm.gob.do", "onapi.gov.do",
    "cnzfe.gob.do", "dida.gob.do", "sib.gob.do",
}

RE_VOSEO = re.compile(r"\b(?:vos|tenés|podés|querés|sabés|hacés|decís|venís|mirá|poné|fijate)\b", re.I)
RE_USTED_IMP = re.compile(r"\b(?:descargue|ingrese|seleccione|verifique|diríjase|acceda)\b", re.I)
RE_OTRO_PAIS = re.compile(r"\b(?:DIAN|SAT\b|SUNAT|AEAT|AFIP|IGV|CFDI|RFC|CSSS?|CCSS|IMSS|ATV|RUT)\b")
RE_RUTAS_MUERTAS = re.compile(r"https?://(?:www\.)?alegra\.com/(?:republica-dominicana|rd|dominicana)/"
                              r"|alegra\.com/rdominicana/(?:software-contable|punto-de-venta)/", re.I)



def _cuerpo(pagina):
    """Saca el cuerpo del artículo de la página completa.

    La página trae barra lateral, relacionados y pie: enlazan a otros posts y a otros sitios, y
    contarlos como si fueran del artículo produce hallazgos falsos («enlaza a blog.alegra.com»).
    """
    m = re.search(r'<div[^>]+class="[^"]*entry-content[^"]*"[^>]*>', pagina)
    if not m:
        m = re.search(r'<article[^>]*>', pagina)
    if not m:
        return pagina
    cuerpo = pagina[m.end():]
    fin = re.search(r'</article>|</main>|<footer', cuerpo)
    return cuerpo[:fin.start()] if fin else cuerpo


# ------------------------------------------------------------------ checks

RE_NORMA = re.compile(r"\b(?:Ley|Decreto|Resoluci[óo]n|Norma General|Aviso|Circular)\s+"
                      r"(?:n[uú]m\.?\s*)?[\dA-Z]+(?:-\d{2})?\b", re.I)
RE_ART = re.compile(r"\bart(?:[íi]culo|\.)\s*\d+", re.I)
RE_FORM_OK = {"IT-1", "IT-2", "IR-1", "IR-2", "IR-3", "IR-17", "IR-18", "ISR", "ISC",
              "606", "607", "608", "609", "ITBIS"}
RE_FORM_MAL = re.compile(r"\b(?:D-\d{1,3}|ATV|DIAN|SUNAT|CFDI|RUT|F29)\b", re.I)
RE_MESES = ("enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|"
            "octubre|noviembre|diciembre")
RE_FECHA = re.compile(rf"\b(\d{{1,2}})\s+de\s+({RE_MESES})\s+(?:de|del)\s+(\d{{4}})", re.I)
RE_TITULAR_CALENDARIO = re.compile(r"vencimiento|calendario|obligaciones tributarias|"
                                   r"fechas? (?:clave|para)|plazos? de", re.I)


def _oraciones(txt):
    return [s.strip() for s in re.split(r"(?<=[.;:])\s+|\n+", txt) if len(s.strip()) > 40]


def auditar(html_pagina, url, draft=None, fuente="html", html_indice=None, fecha=None):
    """Audita CREDIBILIDAD. La estructura del manual es deuda editorial, no error: va aparte.

    Un artículo puede estar mal escrito y ser cierto, o estar precioso y afirmar una norma
    derogada. Lo que se vigila aquí es lo segundo.
    """
    if fuente == "rest":
        html_pagina = re.sub(r'<div id="ez-toc-container".*?</nav>\s*</div>', " ", html_pagina, flags=re.S)
    txt = hechos.texto_visible(html_pagina)
    criticos, avisos, estandar, ok = [], [], [], []
    hoy = datetime.now().year

    def C(cond, msg):
        (ok.append(msg) if cond else criticos.append(msg))
        return cond

    def W(cond, msg):
        if not cond:
            avisos.append(msg)
        return cond

    def E(cond, msg):
        if not cond:
            estandar.append(msg)
        return cond

    # ------------------------------------------------ 1. vigencia de la pieza
    anios = [int(a) for a in re.findall(r"\b(20\d{2})\b", txt)]
    titulo = (draft or {}).get("titulo") or (draft or {}).get("title") or ""
    if isinstance(titulo, dict):
        titulo = hechos.texto_visible(titulo.get("rendered", "") or "")
    titulo = str(titulo)
    if not titulo:
        m_h1 = re.search(r"<h1[^>]*>(.*?)</h1>", html_pagina, re.S)
        titulo = hechos.texto_visible(m_h1.group(1)) if m_h1 else url

    anios_titulo = [int(y) for y in re.findall(r"\b(20\d{2})\b", titulo)]
    if anios_titulo and RE_TITULAR_CALENDARIO.search(titulo) and max(anios_titulo) < hoy:
        C(False, f"pieza de calendario de {max(anios_titulo)} publicada como vigente: "
                 f"los plazos que da ya pasaron")
    elif anios and max(anios) < hoy - 1:
        W(False, f"el texto no menciona ningún año posterior a {max(anios)}: revisar si sigue vigente")

    # fechas explícitas ya vencidas
    vencidas = [f"{d}/{m}/{y}" for d, m, y in RE_FECHA.findall(txt) if int(y) < hoy]
    W(len(vencidas) < 3, f"{len(vencidas)} fecha(s) de años anteriores en el cuerpo "
                         f"({vencidas[:3]}): pueden leerse como plazos vigentes")

    # ------------------------------------------------ 2. afirmaciones normativas
    # Lo que el auditor con modelo tiene que comprobar contra el acto: norma + la frase que la usa.
    por_linea, completo = hechos.cargar_corpus()
    corpus_normas = " ".join(x[0] for x in por_linea) + " " + " ".join(x[0] for x in completo)
    afirmaciones, normas_sueltas = [], set()
    for s in _oraciones(txt):
        normas = set(RE_NORMA.findall(s)) | set(RE_ART.findall(s))
        if not normas:
            continue
        afirmaciones.append({"normas": sorted(normas), "oracion": s[:400]})
        for n in normas:
            clave = re.sub(r"\s+", " ", n).strip()
            if clave.lower() not in corpus_normas.lower():
                normas_sueltas.add(clave)
    C(len(afirmaciones) < 400, "demasiadas afirmaciones normativas para auditar de una vez")

    verificacion = (draft or {}).get("verificacion_normativa") or {}
    no_ok = [k for k, v in verificacion.items() if str(v).upper() in ("NO_VERIFICABLE", "FALSO", "DEROGADO")]
    C(not no_ok, f"afirmaciones normativas sin respaldo o derogadas: {no_ok[:4]}")

    # ------------------------------------------------ 3. cifras
    derivados = hechos.valores_derivados(draft or {})
    sin_respaldo, falsas = [], []
    for a in hechos.extraer(html_pagina):
        if a["tipo"] not in ("porcentaje", "monto"):
            continue
        norm = hechos.normalizar(a["afirmacion"])
        if hechos.respaldo(norm, por_linea, completo):
            continue
        if norm in derivados or hechos.clave_num(a["afirmacion"]) in derivados:
            continue
        if re.match(r"1[67][.,](?:19|99)\s*%|14[.,]59\s*%", a["afirmacion"].strip()):
            falsas.append(a["afirmacion"])
        else:
            sin_respaldo.append(a["afirmacion"])
    C(not falsas, f"cifras marcadas como falsas en el archivo normativo: {falsas[:5]}")
    if (draft or {}).get("calculos_realizados"):
        C(not sin_respaldo, f"{len(sin_respaldo)} cifra(s) sin respaldo ni cálculo declarado: {sin_respaldo[:5]}")
    else:
        W(not sin_respaldo, f"{len(sin_respaldo)} cifra(s) que no están en el archivo normativo "
                            f"(confirmar si son cálculos propios): {sin_respaldo[:5]}")

    # ------------------------------------------------ 4. lo que no se puede decir
    C(not re.search(r"\bIVA\b", txt), "usa «IVA» en lugar de ITBIS")
    op = RE_OTRO_PAIS.findall(txt)
    C(not op, f"términos de otro país: {sorted(set(op))}")
    fm = RE_FORM_MAL.findall(txt)
    C(not fm, f"formularios o siglas de otro país: {sorted(set(fm))}")
    # El FSS va DENTRO del 9,97 % del SVDS. Solo es error si el texto hace la suma de verdad:
    # hablar del error («se lee como un 0,40 % adicional») no es cometerlo.
    suma_fss = re.search(r"(?:9[.,]97|7[.,]10)\s*%\s*(?:\+|m[áa]s)\s*0[.,]40\s*%"
                         r"|0[.,]40\s*%\s*(?:\+|m[áa]s)\s*(?:el\s*)?(?:9[.,]97|7[.,]10)", txt, re.I)
    C(not suma_fss, "el 0,40 % del FSS aparece sumado al SVDS: ya está dentro del 9,97 %")

    # ------------------------------------------------ 5. fuentes y enlaces
    hrefs = re.findall(r'href="([^"]+)"', html_pagina)
    externos = [h for h in hrefs if h.startswith("http")]
    muertas = [h for h in externos if RE_RUTAS_MUERTAS.search(h)]
    C(not muertas, f"enlaces a rutas de producto muertas: {muertas[:3]}")
    a_blog = [h for h in externos if "blog.alegra.com" in h]
    E(not a_blog, f"{len(a_blog)} enlace(s) a blog.alegra.com (otro sitio)")
    oficiales = {re.sub(r"^https?://", "", h).split("/")[0].lower() for h in externos}
    oficiales = {d for d in oficiales if any(d == o or d.endswith("." + o) for o in DOMINIOS_OFICIALES)}
    C(bool(oficiales), "no cita ningún dominio oficial dominicano: la pieza no es verificable")
    W(len(oficiales) >= 2, f"solo {len(oficiales)} dominio(s) oficial(es) citados")

    cand = sorted({h for h in externos if re.match(r"https://(?:www\.)?alegra\.com/", h)})[:10]
    rotas = []
    for u in cand:
        try:
            urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=20)
        except urllib.error.HTTPError as e:
            if e.code >= 400:
                rotas.append(f"{u} → HTTP {e.code}")
        except Exception:
            pass
    C(not rotas, f"enlaces que no responden: {rotas[:4]}")

    # ------------------------------------------------ 6. estándar del manual (deuda, no error)
    n_h2 = len(re.findall(r"<h2[^>]*>", html_pagina, re.I))
    E(n_h2 >= 8, f"solo {n_h2} H2")
    E(bool(re.search(r"RESPUESTAS?\s+R[ÁA]PIDAS?", txt, re.I)), "sin respuestas rápidas")
    E(bool(re.search(r"<ol[^>]*>", html_pagina, re.I)), "sin procedimiento numerado")
    E(bool(re.search(r"ERRORES?\s+FRECUENTES?", txt, re.I)), "sin errores frecuentes")
    E(bool(re.search(r"CHECKLIST|LISTA DE CONTROL", txt, re.I)), "sin checklist")
    E(bool(re.search(r"fuentes\s+oficiales", txt, re.I)), "sin bloque «Fuentes oficiales»")
    E(not re.search(r"insertar\s+(?:aqu[íi]|la\s+tabla)|TODO:|\[pendiente\]", html_pagina, re.I),
      "quedaron marcadores pendientes")
    dup = [m for m in re.findall(r'<(h[1-6]|p|div|span|table)\b((?:[^>"]|"[^"]*")*)>', html_pagina, re.I)
           if len(re.findall(r"\bclass\s*=", m[1])) > 1]
    E(not dup, f"{len(dup)} etiqueta(s) con class duplicado")
    E(not RE_VOSEO.findall(txt), "voseo")
    E(not RE_USTED_IMP.findall(txt), "imperativos de usted")
    E(not re.search(r"\bRD\b(?!\$)", txt), "abreviatura «RD»")

    # ------------------------------------------------ 7. índice (página pública)
    if fuente != "rest":
        m_toc = re.search(r'id="ez-toc-container".*?</nav>', html_indice or html_pagina, re.S)
        if m_toc:
            anclas = [a for a in re.findall(r'href="([^"]+)"', m_toc.group(0)) if a.startswith("#")]
            ids = set(re.findall(r'\bid="([^"]+)"', html_pagina))
            rotas_toc = [a for a in anclas if a != "#" and a[1:] not in ids]
            C(not rotas_toc, f"índice con {len(rotas_toc)} ancla(s) que no existen: {rotas_toc[:4]}")

    return {
        "url": url,
        "auditado": datetime.now().isoformat(timespec="seconds"),
        "fecha_pieza": fecha,
        "palabras": len(txt.split()),
        "h2": n_h2,
        "criticos": criticos,
        "avisos": avisos,
        "estandar": estandar,
        "afirmaciones_normativas": afirmaciones[:120],
        "normas_por_verificar": sorted(normas_sueltas),
        "veredicto": "ROJO" if criticos else ("AMARILLO" if avisos else "VERDE"),
    }


# ------------------------------------------------------------------ main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--post", type=int)
    ap.add_argument("--url")
    ap.add_argument("--ultimos", type=int)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)

    def borrador_local(slug):
        """El JSON del pipeline, si existe: es lo que declara los cálculos del artículo."""
        carpeta = os.path.join(HOME, "data", "drafts")
        if not os.path.isdir(carpeta):
            return None
        for f in sorted(os.listdir(carpeta), reverse=True):
            if not f.endswith(".json"):
                continue
            # solo borradores reales: los reportes (_qa, _hechos, _verificacion) no traen el HTML
            if any(f.endswith(x) for x in ("_qa.json", "_hechos.json", "_verificacion.json")):
                continue
            try:
                d = json.load(open(os.path.join(carpeta, f), encoding="utf-8"))
            except Exception:
                continue
            if d.get("slug") == slug and d.get("html"):
                return d
        return None

    objetivos, html_previo = [], {}
    if a.post:
        d = _post(a.post)
        d = {**d, **(borrador_local(d["slug"]) or {})}
        objetivos.append((d["link"], d["slug"], d))
        # El HTML del post, no la página entera: la página trae relacionados y barra lateral
        # de otros artículos y contamina el conteo de palabras, la voz y las cifras.
        html_previo[d["slug"]] = (d.get("content") or {}).get("rendered", "")
    elif a.url:
        objetivos.append((a.url, a.url.rstrip("/").split("/")[-1], None))
    elif a.ultimos:
        cuerpo, _ = _get(f"{BASE}/wp-json/wp/v2/posts?per_page={min(a.ultimos,50)}&orderby=date&order=desc"
                         f"&_fields=id,link,slug")
        for p in json.loads(cuerpo):
            objetivos.append((p["link"], p["slug"], None))
    else:
        ap.error("indicá --post, --url o --ultimos")

    resultados, con_criticos = [], 0
    for url, slug, draft in objetivos:
        completa, pagina, fuente, fecha = None, None, "html", None

        # 1) contenido del artículo: del REST (limpio, sin el tema alrededor) cuando se puede
        contenido = html_previo.get(slug)
        if not contenido:
            try:
                cuerpo, _ = _get(f"{BASE}/wp-json/wp/v2/posts?slug={slug}&context=edit", auth=True)
                arr = json.loads(cuerpo)
                if arr:
                    contenido = (arr[0].get("content") or {}).get("rendered")
                    fecha = arr[0].get("date")
                    titulo_rest = hechos.texto_visible(
                        (arr[0].get("title") or {}).get("rendered", ""))
                    if not draft:
                        draft = borrador_local(slug) or {}
                    if titulo_rest:
                        draft = {**draft, "titulo": draft.get("titulo") or titulo_rest}
            except Exception:
                contenido = None
        if contenido:
            pagina, fuente = contenido, "rest"
            # 2) y la página pública solo para el índice (los anclas del Ez-TOC se generan al render)
            try:
                completa, _ = _get(url)
            except Exception:
                completa = None
        else:
            try:
                pagina, _ = _get(url)
            except urllib.error.HTTPError as e:
                resultados.append({"url": url, "slug": slug, "veredicto": "ROJO",
                                   "criticos": [f"HTTP {e.code} al pedir la página"], "avisos": []})
                con_criticos += 1
                continue

        r = auditar(pagina, url, draft, fuente=fuente, html_indice=completa, fecha=fecha)
        r["slug"] = slug
        resultados.append(r)
        con_criticos += 1 if r["veredicto"] == "ROJO" else 0
        if not a.json:
            print(f"\n{'🔴' if r['veredicto']=='ROJO' else ('🟡' if r['veredicto']=='AMARILLO' else '🟢')} "
                  f"{slug} · {r['veredicto']} · {r['palabras']} palabras · {r['h2']} H2")
            for c in r["criticos"]:
                print(f"   CRIT: {c[:150]}")
            for w in r["avisos"][:4]:
                print(f"   aviso: {w[:150]}")
            if r.get("estandar"):
                print(f"   estándar: {len(r['estandar'])} punto(s) de manual — {r['estandar'][:2]}")
        json.dump(r, open(os.path.join(OUT, f"{slug}.json"), "w", encoding="utf-8"),
                  ensure_ascii=False, indent=2)

    if a.json:
        print(json.dumps(resultados, ensure_ascii=False, indent=2))
    return 1 if con_criticos else 0


if __name__ == "__main__":
    sys.exit(main())
