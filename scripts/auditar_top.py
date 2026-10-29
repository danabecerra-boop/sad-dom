#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Auditoría de credibilidad sobre las piezas que más tráfico reciben (GSC, 90 días).

No es lo mismo que auditar lo último publicado: el riesgo de credibilidad vive en el archivo
viejo —normas que cambiaron, tops de salario que se movieron, años vencidos— y en las URLs que
Google muestra a diario. Este script toma el top N por clics, corre `auditar.py` sobre cada una y
deja una tabla con lo que hay que revisar.
"""
import json, os, re, subprocess, sys

HOME = os.environ.get("SAD_DOM_HOME") or os.path.expanduser("~/sad-dom")
sys.path.insert(0, os.path.join(HOME, "scripts"))
import gsc  # noqa: E402

N = int(sys.argv[1]) if len(sys.argv) > 1 else 20
SALIDA = os.path.join(HOME, "data", "auditoria", "top_trafico.json")

filas, _, _ = gsc.consultar(["page"], dias=90, limite=1000)
paginas, _anclas = gsc.agrupar_por_pagina(filas)
top = sorted(paginas.items(), key=lambda x: -x[1]["clics"])[:N]
print(f"{len(top)} URLs del top por clics (90 días)\n")

res = []
for i, (url, datos) in enumerate(top, 1):
    clics = datos.get("clics")
    r = subprocess.run([sys.executable, os.path.join(HOME, "scripts", "auditar.py"), "--url", url,
                        "--json"], capture_output=True, text=True, encoding="utf-8", errors="replace",
                       cwd=HOME, env={**os.environ, "SAD_DOM_HOME": HOME}, timeout=300)
    try:
        datos = json.loads((r.stdout or "")[(r.stdout or "").find("["):(r.stdout or "").rfind("]") + 1])
        d = datos[0] if datos else {}
    except Exception:
        d = {"veredicto": "ERROR", "criticos": ["no se pudo auditar"], "avisos": [], "estandar": []}
    d["url_gsc"] = url
    d["clics_90d"] = clics
    res.append(d)
    print(f"{i:2d}. {d.get('veredicto','?'):8s} {d.get('slug','?')[:58]:58s} "
          f"crit={len(d.get('criticos') or [])} avis={len(d.get('avisos') or [])} "
          f"est={len(d.get('estandar') or [])}")

os.makedirs(os.path.dirname(SALIDA), exist_ok=True)
json.dump(res, open(SALIDA, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"\nguardado en {SALIDA}")
