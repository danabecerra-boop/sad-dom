#!/usr/bin/env python3
"""Lista las novedades ya registradas en radar_latest.json (para no repetirlas)."""
import json
import os

HOME = os.environ.get("SAD_DOM_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d = json.load(open(os.path.join(HOME, "data", "radar_latest.json"), encoding="utf-8"))
print("generado:", d.get("generado"), "| ventana:", d.get("ventana_horas"), "h | novedades:", len(d.get("novedades", [])))
for n in d.get("novedades", []):
    print("-", n.get("fecha"), "|", n.get("fuente"), "|", n.get("titulo")[:100])
    print("  ", n.get("url"))
