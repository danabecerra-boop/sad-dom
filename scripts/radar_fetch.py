#!/usr/bin/env python3
"""Radar Estación 1 SAD DOM — descarga de fuentes y extracción de titulares/enlaces.

Uso:  bin/py scripts/radar_fetch.py
Guarda el crudo en tmp/radar/<slug>.{html,xml,txt} y un resumen en tmp/radar/index.json
No decide nada: solo trae. El filtro y la redaccion los hace el agente.
"""
import json
import os
import re
import ssl
import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone

HOME = os.environ.get("SAD_DOM_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HOME, "tmp", "radar")
os.makedirs(OUT, exist_ok=True)

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/128.0.0.0 Safari/537.36")

FUENTES = [
    # DGII: 403 por IP del VPS a cualquier cliente directo. Se lee por proxy de lectura
    # (r.jina.ai), verificado el 2026-10-23. Ver data/fuentes.yaml.
    {"id": "dgii", "nombre": "DGII portada", "url": "https://dgii.gov.do", "tipo": "md", "proxy": True},
    {"id": "dgii_noticias", "nombre": "DGII noticias", "url": "https://dgii.gov.do/noticias/Paginas/default.aspx", "tipo": "md", "proxy": True},
    {"id": "dgii_avisos", "nombre": "DGII avisos informativos", "url": "https://dgii.gov.do/publicacionesOficiales/avisosInformativos/Paginas/default.aspx", "tipo": "md", "proxy": True},
    {"id": "tss", "nombre": "TSS", "url": "https://tss.gob.do", "tipo": "html"},
    {"id": "mt", "nombre": "MT portada", "url": "https://mt.gob.do", "tipo": "html"},
    {"id": "mt_noticias", "nombre": "MT noticias", "url": "https://mt.gob.do/noticias/", "tipo": "html"},
    {"id": "mt_marco", "nombre": "MT marco legal", "url": "https://mt.gob.do/sobre-nosotros/marco-legal-2/", "tipo": "html"},
    {"id": "cns", "nombre": "CNS resoluciones", "url": "https://transparencia.mt.gob.do/index.php/base-legal/category/resoluciones-comite-nacional-de-salarios", "tipo": "html"},
    {"id": "sad_feed", "nombre": "Siempre Al Dia RSS", "url": "https://siemprealdia.co/republica-dominicana/feed/", "tipo": "xml"},
    {"id": "dl_feed", "nombre": "Diario Libre economia RSS", "url": "https://www.diariolibre.com/rss/economia.xml", "tipo": "xml"},
    {"id": "listin", "nombre": "Listin economia", "url": "https://www.listindiario.com/economia", "tipo": "html"},
    {"id": "acento", "nombre": "Acento", "url": "https://acento.com.do", "tipo": "html"},
    # El Dinero: 403 a clientes automatizados. Solo lectura por extraccion del agente.
    {"id": "dinero", "nombre": "El Dinero", "url": "https://eldinero.com.do", "tipo": "html"},
]

PROXY = "https://r.jina.ai/"


def traer(url, proxy=False):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    pedida = (PROXY + url) if proxy else url
    req = urllib.request.Request(pedida, headers={
        "User-Agent": UA,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "es-DO,es;q=0.9,en;q=0.8",
    })
    try:
        with urllib.request.urlopen(req, timeout=45, context=ctx) as r:
            raw = r.read()
            try:
                txt = raw.decode("utf-8")
            except UnicodeDecodeError:
                txt = raw.decode("latin-1", "replace")
            return r.status, txt, None
    except urllib.error.HTTPError as e:
        return e.code, "", "HTTP %s" % e.code
    except Exception as e:  # noqa: BLE001
        return 0, "", "%s: %s" % (type(e).__name__, e)


def limpia_html(h):
    h = re.sub(r"(?is)<(script|style|noscript)[^>]*>.*?</\1>", " ", h)
    h = re.sub(r"(?s)<[^>]+>", "\n", h)
    h = h.replace("&nbsp;", " ").replace("&amp;", "&").replace("&quot;", '"')
    h = h.replace("&#39;", "'").replace("&aacute;", "á").replace("&eacute;", "é")
    h = h.replace("&iacute;", "í").replace("&oacute;", "ó").replace("&uacute;", "ú")
    h = h.replace("&ntilde;", "ñ").replace("&laquo;", '"').replace("&raquo;", '"')
    lines = [re.sub(r"[ \t]+", " ", l).strip() for l in h.splitlines()]
    return "\n".join([l for l in lines if l])


def extrae_xml(txt):
    items = []
    for m in re.finditer(r"(?is)<item>(.*?)</item>", txt):
        b = m.group(1)

        def campo(tag):
            mm = re.search(r"(?is)<%s[^>]*>(.*?)</%s>" % (tag, tag), b)
            if not mm:
                return ""
            v = mm.group(1)
            v = re.sub(r"(?s)^\s*<!\[CDATA\[(.*?)\]\]>\s*$", r"\1", v.strip())
            return re.sub(r"(?s)<[^>]+>", "", v).strip()

        items.append({
            "titulo": campo("title"),
            "url": campo("link"),
            "fecha": campo("pubDate") or campo("dc:date"),
            "resumen": campo("description")[:400],
        })
    if not items:
        for m in re.finditer(r"(?is)<entry>(.*?)</entry>", txt):
            b = m.group(1)
            t = re.search(r"(?is)<title[^>]*>(.*?)</title>", b)
            l = re.search(r'(?is)<link[^>]*href="([^"]+)"', b)
            d = re.search(r"(?is)<(published|updated)>(.*?)</", b)
            items.append({
                "titulo": re.sub(r"(?s)<[^>]+>", "", t.group(1)).strip() if t else "",
                "url": l.group(1) if l else "",
                "fecha": d.group(2) if d else "",
                "resumen": "",
            })
    return items


def extrae_links(html, base_re):
    """Devuelve pares (titulo, url) de anclas que parezcan nota."""
    pares = []
    for m in re.finditer(r'(?is)<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', html):
        url, texto = m.group(1), re.sub(r"(?s)<[^>]+>", " ", m.group(2))
        texto = re.sub(r"\s+", " ", texto).strip()
        if len(texto) < 35 or len(texto) > 220:
            continue
        if not base_re.search(url):
            continue
        pares.append({"titulo": texto, "url": url})
    # dedupe conservando orden
    vistos, out = set(), []
    for p in pares:
        k = p["url"].split("#")[0]
        if k in vistos:
            continue
        vistos.add(k)
        out.append(p)
    return out


DOMINIOS = {
    "dgii": r"dgii\.gov\.do",
    "dgii_noticias": r"dgii\.gov\.do",
    "tss": r"tss\.gob\.do",
    "mt": r"mt\.gob\.do",
    "mt_noticias": r"mt\.gob\.do",
    "mt_marco": r"mt\.gob\.do",
    "cns": r"mt\.gob\.do",
    "listin": r"listindiario\.com",
    "acento": r"acento\.com\.do",
    "dinero": r"eldinero\.com\.do",
}


def fechas_md(txt):
    """Del markdown del proxy saca los pares (fecha, titular) de las notas y avisos."""
    pares = []
    for ln in txt.splitlines():
        m = re.search(r"####\s*(.+?)\s*\[(\d{2}/\d{2}/\d{4})\]", ln)
        if m:
            pares.append({"titulo": m.group(1).strip(), "fecha": m.group(2)})
            continue
        m = re.search(r"\[(Aviso\s+[\w-]+[^\]]{0,120}?)\s*Modificado:\s*(\d{2}/\d{2}/\d{4})", ln)
        if m:
            pares.append({"titulo": m.group(1).strip(), "fecha": m.group(2)})
    return pares


def main():
    index = {"generado": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"), "fuentes": []}
    for f in FUENTES:
        code, txt, err = traer(f["url"], proxy=bool(f.get("proxy")))
        info = {"id": f["id"], "nombre": f["nombre"], "url": f["url"], "http": code, "error": err,
                "bytes": len(txt), "items": [], "links": [], "via": "proxy" if f.get("proxy") else "directo"}
        if code == 200 and txt:
            ext = {"xml": "xml", "md": "md"}.get(f["tipo"], "html")
            with open(os.path.join(OUT, "%s.%s" % (f["id"], ext)), "w", encoding="utf-8") as fh:
                fh.write(txt)
            if f["tipo"] == "xml":
                info["items"] = extrae_xml(txt)
            elif f["tipo"] == "md":
                info["items"] = fechas_md(txt)
            else:
                info["links"] = extrae_links(txt, re.compile(DOMINIOS[f["id"]]))[:60]
            info["texto"] = (txt if f["tipo"] == "md" else limpia_html(txt))[:6000]
        index["fuentes"].append(info)
        print("%-16s HTTP %-4s items=%-3s links=%-3s %s" % (
            f["id"], code, len(info["items"]), len(info["links"]), err or ""))
    with open(os.path.join(OUT, "index.json"), "w", encoding="utf-8") as fh:
        json.dump(index, fh, ensure_ascii=False, indent=1)
    print("crudo en", OUT)


if __name__ == "__main__":
    main()
