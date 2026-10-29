#!/usr/bin/env python3
"""Muestra lo descargado por radar_fetch.py de forma compacta."""
import json
import os
import sys

HOME = os.environ.get("SAD_DOM_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(HOME, "tmp", "radar", "index.json")
d = json.load(open(p, encoding="utf-8"))
q = sys.argv[1] if len(sys.argv) > 1 else None
for f in d["fuentes"]:
    if q and q != f["id"]:
        continue
    print("=" * 70)
    print(f["id"], "|", f["nombre"], "| HTTP", f["http"], f["error"] or "")
    if f.get("items"):
        for it in f["items"]:
            print("  *", it.get("fecha"), "|", it["titulo"][:110])
            print("    ", it.get("url", ""))
    for l in (f.get("links") or [])[:40]:
        print("  -", l["titulo"][:100], "\n    ", l["url"])
    if q and q == f["id"] and f.get("texto"):
        print("--- TEXTO ---")
        print(f["texto"][:4000])
