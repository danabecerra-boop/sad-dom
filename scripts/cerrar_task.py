#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Cierre del borrador: corre las tres compuertas y, solo si NO sale ROJO, actualiza el
draft canónico en WordPress (8275) leyendo de vuelta para verificar.

    python scripts/cerrar_task.py --task task_003 --post 8275
    python scripts/cerrar_task.py --task task_003 --post 8275 --sin-publicar   # solo compuertas

Compuertas, en orden de costo:
    1. QA estructural   (scripts/qa.py)
    2. Hechos           (scripts/hechos.py)  — ninguna cifra sin respaldo ni cálculo declarado
    3. Semántica        (data/drafts/<task>_verificacion.json) — veredicto sin MATIZADO/CONTRADICHO/NO_VERIFICABLE
"""
import argparse, json, os, subprocess, sys

HOME = os.environ.get("SAD_DOM_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable


def correr(script, *args):
    r = subprocess.run([PY, os.path.join(HOME, "scripts", script), *args],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", required=True)
    ap.add_argument("--post", type=int, default=8275)
    ap.add_argument("--sin-publicar", action="store_true")
    a = ap.parse_args()

    draft_path = os.path.join(HOME, "data", "drafts", f"{a.task}.json")
    if not os.path.exists(draft_path):
        print(f"✗ no existe el borrador {draft_path}")
        return 1
    draft = json.load(open(draft_path, encoding="utf-8"))

    print("=" * 70)
    print(f"1) QA estructural · {a.task}")
    rc, out = correr("qa.py", "--task", a.task, "--guardar")
    try:
        qa = json.loads(out[out.find("{"): out.rfind("}") + 1])
        print(f"   semáforo {qa['semaforo']} · críticos {qa['criticos']['ok']}/{qa['criticos']['total']} · "
              f"importantes {qa['importantes']['ok']}/{qa['importantes']['total']} · {qa['palabras']} palabras")
        for f in qa["fallos_criticos"]:
            print("   CRIT:", f[:150])
        for f in qa["fallos_importantes"][:5]:
            print("   imp :", f[:150])
    except Exception:
        print(out[-1200:])
        return 1
    if qa["semaforo"] == "ROJO":
        print("\n✗ ROJO en QA: no se toca WordPress.")
        return 1

    print("\n2) Verificación de hechos")
    rc, out = correr("hechos.py", "--task", a.task, "--json")
    try:
        h = json.loads(out[out.find("{"): out.rfind("}") + 1])
        print(f"   afirmaciones {h.get('total_afirmaciones')} · respaldadas {h.get('respaldadas')} · "
              f"derivadas {h.get('derivadas')} · sin respaldo {h.get('sin_respaldo')} · {h.get('veredicto')}")
    except Exception:
        print(out[-1200:])
        return 1
    if h.get("veredicto") != "VERDE":
        print("\n✗ Hechos sin respaldo: no se toca WordPress.")
        return 1

    print("\n3) Verificación semántica")
    vpath = os.path.join(HOME, "data", "drafts", f"{a.task}_verificacion.json")
    if not os.path.exists(vpath):
        print("   ⛔ falta la verificación semántica: no se publica (es la compuerta que ve lo que las otras no ven)")
        return 1
    v = json.load(open(vpath, encoding="utf-8"))
    print(f"   veredicto {v.get('veredicto')} · {v.get('resumen')}")
    if v.get("veredicto") != "VERDE":
        print("\n✗ Semántica en rojo: reescribir, corregir o quitar las afirmaciones marcadas.")
        return 1

    if a.sin_publicar:
        print("\n✓ Tres compuertas en verde. (--sin-publicar: no se escribió en WordPress)")
        return 0

    print(f"\n4) Actualizando el draft {a.post} en WordPress")
    rc, out = correr("wp_publish.py", "--draft", draft_path, "--estado", "draft", "--aplicar", str(a.post))
    print("\n".join("   " + l for l in out.strip().splitlines()[-8:]))
    if rc != 0:
        return rc

    print("\n5) Lectura de vuelta")
    rc, out = correr("verificar.py", "--post", str(a.post), "--draft", a.task)
    print("\n".join("   " + l for l in out.strip().splitlines()[-12:]))
    return rc


if __name__ == "__main__":
    sys.exit(main())
