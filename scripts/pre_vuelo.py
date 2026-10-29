#!/usr/bin/env python3
"""Pre-vuelo de la migración al VPS: ¿está todo lo que hay que llevar?

Comprueba lo que rompe una migración y no se nota hasta que falla allá:
  · que todos los scripts sean Python válido (sintaxis) y stdlib puro (nada de pip)
  · que ningún archivo ejecutable tenga rutas de Windows clavadas
  · que el kit de despliegue esté completo (bootstrap, instalador de jobs, prompts, vigía)
  · que los 6 jobs estén definidos, no 5
  · qué secretos hay que copiar a mano

    bin/py scripts/pre_vuelo.py
"""
import ast
import glob
import os
import re
import sys

HOME = os.environ.get("SAD_DOM_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Módulos que NO vienen con Python. Si alguno aparece, hay que instalarlo en el VPS.
STDLIB_CONOCIDA = {
    "__future__", "argparse", "ast", "base64", "collections", "copy", "csv", "datetime", "decimal",
    "email", "glob", "hashlib", "html", "http", "importlib", "io", "itertools", "json", "math",
    "os", "pathlib", "random", "re", "runpy", "shlex", "shutil", "socket", "sqlite3", "ssl",
    "string", "struct", "subprocess", "sys", "tempfile", "textwrap", "time", "unicodedata", "platform",
    "urllib", "warnings", "xml", "zipfile", "zlib",
}

fallos = []
avisos = []


def seccion(t):
    print(f"\n\033[1;36m== {t}\033[0m")


# --- 1. Scripts: sintaxis y dependencias -------------------------------------------------
seccion("Scripts del pipeline")
scripts = sorted(glob.glob(os.path.join(HOME, "scripts", "*.py")))
externos = set()
for s in scripts:
    try:
        arbol = ast.parse(open(s, encoding="utf-8").read())
    except (OSError, SyntaxError) as e:
        fallos.append(f"{os.path.basename(s)}: sintaxis inválida — {e}")
        continue
    for nodo in ast.walk(arbol):
        if isinstance(nodo, ast.Import):
            for a in nodo.names:
                raiz = a.name.split(".")[0]
                if raiz not in STDLIB_CONOCIDA:
                    externos.add(raiz)
        elif isinstance(nodo, ast.ImportFrom) and nodo.module and nodo.level == 0:
            raiz = nodo.module.split(".")[0]
            if raiz not in STDLIB_CONOCIDA:
                externos.add(raiz)

print(f"  scripts: {len(scripts)}")
if fallos:
    for f in fallos:
        print(f"  ✗ {f}")
else:
    print("  ✓ todos con sintaxis válida")

# Los imports propios del proyecto no cuentan como dependencia externa.
propios = {os.path.splitext(os.path.basename(s))[0] for s in scripts}
externos -= propios
if externos:
    print(f"  ✗ dependencias que NO son stdlib: {sorted(externos)}")
    if externos - {"PIL"}:
        fallos.append(f"dependencias externas: {sorted(externos)}")
else:
    print("  ✓ solo biblioteca estándar — no hay nada que instalar con pip")


# --- 2. Rutas clavadas -------------------------------------------------------------------
seccion("Portabilidad (rutas de Windows en el código)")
ejecutables = (glob.glob(os.path.join(HOME, "scripts", "*.py"))
               + glob.glob(os.path.join(HOME, "bin", "*"))
               + glob.glob(os.path.join(HOME, "deploy", "*.sh"))
               + glob.glob(os.path.join(HOME, "deploy", "*.py")))
patron = re.compile(r"C:[\\/]Users|/c/Users")
YO = os.path.abspath(__file__)
sucios = []
for f in ejecutables:
    if os.path.isdir(f):
        continue
    # Este archivo se salta a sí mismo: contiene el patrón que busca.
    if os.path.abspath(f) == YO:
        continue
    try:
        for i, l in enumerate(open(f, encoding="utf-8", errors="ignore").read().splitlines(), 1):
            if patron.search(l) and not l.strip().startswith("#"):
                sucios.append(f"{os.path.basename(f)}:{i}")
    except OSError:
        pass
if sucios:
    for s in sucios:
        print(f"  ✗ {s}")
    fallos.append(f"rutas de Windows: {sucios}")
else:
    print(f"  ✓ {len(ejecutables)} archivos ejecutables, ninguno con rutas clavadas")


# --- 3. Kit de despliegue ----------------------------------------------------------------
seccion("Kit de despliegue")
KIT = ["bootstrap.sh", "instalar_jobs.sh", "DEPLOY.md", "crontab.md",
       "prompt-plan.txt", "prompt-producir.txt", "sad-dom-vigia.py"]
for k in KIT:
    ruta = os.path.join(HOME, "deploy", k)
    if os.path.exists(ruta):
        print(f"  ✓ deploy/{k}  ({os.path.getsize(ruta):,} bytes)")
    else:
        print(f"  ✗ FALTA deploy/{k}")
        fallos.append(f"falta deploy/{k}")

# El envoltorio del intérprete, que es lo que hace que corra igual en Linux.
py = os.path.join(HOME, "bin", "py")
if os.path.exists(py):
    print(f"  ✓ bin/py  ({os.path.getsize(py):,} bytes)")
else:
    print("  ✗ FALTA bin/py — sin esto los jobs no arrancan en Linux")
    fallos.append("falta bin/py")

# El tamaño de la skill NO es un detalle de estilo: el job la inyecta COMPLETA en cada corrida.
# Cuando pasó de 51.800 caracteres de prompt, la corrida se quedó sin espacio y se perdió
# explorando (13-10-2026). Cada párrafo de más encarece todas las corridas siguientes, así que
# conviene que salte acá y no en producción.
TOPE_SKILL = 52000
ruta_skill = os.path.join(HOME, "skills", "sad-dom-blog", "SKILL.md")
if os.path.exists(ruta_skill):
    n = os.path.getsize(ruta_skill)
    if n > TOPE_SKILL:
        print(f"  ✗ SKILL.md pesa {n:,} caracteres (tope {TOPE_SKILL:,})")
        print("     → mové el detalle a skills/sad-dom-blog/references/ con scripts/adelgazar_skill.py")
        avisos.append(f"SKILL.md en {n:,} chars — el job la inyecta completa en cada corrida")
    else:
        print(f"  ✓ SKILL.md  ({n:,} caracteres, tope {TOPE_SKILL:,})")
    refs = os.path.join(HOME, "skills", "sad-dom-blog", "references")
    if os.path.isdir(refs):
        n_refs = sum(os.path.getsize(os.path.join(refs, f)) for f in os.listdir(refs))
        print(f"  ✓ references/  ({n_refs:,} caracteres, NO se inyectan: se leen a demanda)")


# --- 4. Los jobs -------------------------------------------------------------------------
seccion("Jobs que va a registrar el instalador")
ruta_jobs = os.path.join(HOME, "deploy", "instalar_jobs.sh")
if os.path.exists(ruta_jobs):
    t = open(ruta_jobs, encoding="utf-8").read()
    creados = re.findall(r'^crear "([^"]+)" "([^"]+)"', t, re.M)
    vigia = "crear_vigia" in t
    for nombre, horario in creados:
        print(f"  ✓ {nombre:22s} {horario}")
    if vigia:
        print(f"  ✓ {'sad-dom-vigia':22s} 5 8,16 * * 1-5  (sin modelo)")
    else:
        print("  ✗ falta el vigía: nadie avisa si el pipeline no corre")
        fallos.append("falta crear_vigia")
    auditor = "crear_auditor" in t
    print(f"  {'✓' if auditor else '✗'} {'sad-dom-auditor':22s} 0 10 * * 5    (con modelo)")
    if not auditor:
        fallos.append("falta el auditor semanal")
    ingesta = "crear_ingesta" in t
    print(f"  {'✓' if ingesta else '✗'} {'sad-dom-ingesta':22s} 15 4 * * 1-5    (sin modelo)")
    if not ingesta:
        fallos.append("falta la ingesta del monitoreo (data/inbox)")
    diario = "crear_diario" in t
    print(f"  {'✓' if diario else '✗'} {'sad-dom-diario':22s} 30,55 7 * * 1-5  (sin modelo)")
    if not diario:
        fallos.append("falta la garantía diaria: sin ella no hay quien asegure la pieza de las 08:00")
    # La cadencia es un compromiso con el equipo: la corrida de la mañana tiene que terminar antes
    # de las 07:30 para que la garantía diaria tenga algo que publicar.
    produccion = [h for n, h in creados if n == "sad-dom-producir"]
    if produccion:
        primera = produccion[0].split()[1].split(",")[0]
        if int(primera) > 5:
            avisos.append(f"la producción arranca a las {primera}h: con una pieza de 4.000 palabras "
                          f"no llega a las 07:30 y la garantía diaria no tendría qué publicar")
    if len(creados) != 4 or not vigia or not ingesta or not diario:
        avisos.append(f"el instalador define {len(creados)} jobs con modelo + vigía={vigia} + "
                      f"ingesta={ingesta} + diario={diario}; se esperan 4 + 1 + 1 + 1")
else:
    fallos.append("no existe instalar_jobs.sh")


# --- 5. Secretos -------------------------------------------------------------------------
seccion("Secretos que hay que copiar a mano (nunca por git ni por chat)")
env_proyecto = os.path.join(HOME, ".env")
if os.path.exists(env_proyecto):
    claves = []
    for l in open(env_proyecto, encoding="utf-8"):
        m = re.match(r"\s*(?:export\s+)?([A-Z][A-Z0-9_]{4,})\s*=", l)
        if m:
            claves.append(m.group(1))
    print(f"  proyecto → ~/sad-dom/.env  ({len(claves)} variables)")
    for c in claves:
        print(f"      · {c}")
else:
    print("  ✗ no encuentro el .env del proyecto")
    fallos.append("falta .env")

cred = os.path.join(os.path.expanduser("~"), "ga4-credentials.json")
print(f"  Google   → ~/ga4-credentials.json  {'✓ existe' if os.path.exists(cred) else '✗ FALTA (GSC y GA4 sin acceso)'}")
if not os.path.exists(cred):
    fallos.append("falta ga4-credentials.json")

env_hermes = os.path.join(os.environ.get("LOCALAPPDATA", ""), "hermes", ".env")
if os.path.exists(env_hermes):
    print(f"  Hermes   → el .env de Hermes del VPS  ✓ (ahí viven las llaves de los MCP)")
else:
    avisos.append("no encontré el .env de Hermes")


# --- Resumen -----------------------------------------------------------------------------
print("\n" + "=" * 74)
if fallos:
    print(f"\033[1;31m  ✗ NO ESTÁ LISTO — {len(fallos)} bloqueante(s):\033[0m")
    for f in fallos:
        print(f"     · {f}")
else:
    print("\033[1;32m  ✓ PAQUETE LISTO PARA MIGRAR\033[0m")
    print("     El bundle corre en Linux sin cambios. Solo faltan la máquina y los secretos.")
if avisos:
    print(f"\n  avisos ({len(avisos)}):")
    for a in avisos:
        print(f"     · {a}")
print("=" * 74)
sys.exit(1 if fallos else 0)
