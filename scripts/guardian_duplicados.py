#!/usr/bin/env python3
"""Guardian de duplicados: detecta una URL duplicada y la corrige en el acto.

Por que existe: el 15-10-2026 la tarea dom-pareto-003 pedia ACTUALIZAR
`/regimen-simplificado/` y el pipeline creo un post nuevo con slug `-revision`. Quedaron dos URLs
vivas compitiendo por la misma keyword, y el arreglo tenia que esperar a la corrida siguiente.

Un pareto que se convierte en una URL nueva es una firma reconocible: el duplicado termina en
`-revision` mientras la URL que hay que defender vive sin sufijo. Este guardian busca esa firma,
pasa el contenido del duplicado a la URL que corresponde y saca el duplicado de circulacion.

Corre por el planificador cada 30 minutos y NO usa modelo: es barato y no depende del agente.
Si no hay nada que corregir no imprime nada, asi que un job silencioso no manda mensaje.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp_publish as wp

HOME = os.environ.get("SAD_DOM_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUFIJOS = ("-revision", "-actualizado", "-copia", "-copy", "-dup")


def limpio(html):
    h = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", html or "", flags=re.S | re.I)
    return len([x for x in re.sub(r"<[^>]+>", " ", h).split() if any(c.isalnum() for c in x)])


def cliente():
    env = wp.load_env(os.path.join(HOME, ".env"))
    usuario = env.get("WP_USER", "")
    return wp.WordPress(env.get("WP_SITE_URL"), usuario,
                        wp.normalize_password(usuario, env.get("WP_APP_PASSWORD", "")))


def publicados(w, paginas=3):
    """Los posts vivos, con su contenido crudo."""
    vistos = {}
    for pag in range(1, paginas + 1):
        codigo, r = w._req("GET", f"/posts?status=publish&per_page=100&page={pag}&context=edit"
                                    f"&orderby=modified&order=desc")
        if codigo != 200 or not isinstance(r, list) or not r:
            break
        for p in r:
            vistos[p["id"]] = p
    return vistos


def main():
    revisar = "--revisar" in sys.argv
    w = cliente()
    posts = publicados(w)
    por_slug = {p["slug"]: p for p in posts.values()}

    if revisar:
        print(f"  {len(posts)} posts publicados en el sitio")
        recientes = sorted(posts.values(), key=lambda p: p.get("modified", ""), reverse=True)[:6]
        for p in recientes:
            print(f"  {p['id']:>7}  {p['modified'][:16]}  {p['slug'][:46]}  "
                  f"({limpio(p['content']['raw'])} palabras)")

    problemas = []
    ya_vistos = set()

    # Firma 1: un `-revision` vivo al lado de la URL que hay que defender.
    for slug, p in por_slug.items():
        for sufijo in SUFIJOS:
            if not slug.endswith(sufijo):
                continue
            original = por_slug.get(slug[: -len(sufijo)])
            if original:
                problemas.append((p, original, f"slug «{slug}» junto a «{original['slug']}»"))
                ya_vistos.add(p["id"])
            break

    # Firma 2: el MISMO titulo vivo dos veces. Es el caso general: dos posts creados para la misma
    # keyword se canibalizan aunque el slug no delate nada. Gana el que tiene mas antiguedad,
    # porque es el que acumulo los enlaces y el historial.
    por_titulo = {}
    for p in posts.values():
        if p["id"] in ya_vistos:
            continue
        clave = re.sub(r"[^a-z0-9 ]", "", (p["title"]["raw"] or "").lower())
        clave = " ".join(clave.split())[:60]
        if clave:
            por_titulo.setdefault(clave, []).append(p)
    for clave, grupo in por_titulo.items():
        if len(grupo) > 1:
            grupo.sort(key=lambda p: p.get("date", ""))     # el mas viejo primero
            for sobrante in grupo[1:]:
                problemas.append((sobrante, grupo[0], f"mismo titulo: «{clave[:44]}…»"))
                ya_vistos.add(sobrante["id"])

    if not problemas:
        if revisar:
            print("\n  ✓ sin duplicados")
        return 0                      # silencio = todo bien

    for duplicado, original, motivo in problemas:
        print(f"\n  DUPLICADO DETECTADO — {motivo}")
        print(f"    duplicado : {duplicado['id']}  /{duplicado['slug']}  ({limpio(duplicado['content']['raw'])} palabras)")
        print(f"    original  : {original['id']}  /{original['slug']}  ({limpio(original['content']['raw'])} palabras)")
        if revisar:
            print("    (modo revision: no se toca nada)")
            continue

        # El contenido del duplicado pasa a la URL buena, conservando su slug, su estado y su
        # antiguedad. Se usa el mismo camino que una actualizacion normal.
        draft = {
            "accion": "actualizar",
            "slug": original["slug"],
            "h1": duplicado["title"]["raw"],
            "html": duplicado["content"]["raw"],
            "wp_post_id": original["id"],
            "url_canonica": original["link"],
        }
        ruta = os.path.join(HOME, "data", "drafts", f"_guardian_{duplicado['id']}.json")
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(draft, f, ensure_ascii=False, indent=2)

        import subprocess
        r = subprocess.run([sys.executable, os.path.join(HOME, "scripts", "wp_publish.py"),
                            "--draft", ruta, "--aplicar", str(original["id"])],
                           capture_output=True, text=True, cwd=HOME,
                           env={**os.environ, "SAD_DOM_HOME": HOME})
        if r.returncode != 0:
            print(f"    ✗ no se pudo aplicar el contenido a la URL buena")
            print("      " + ((r.stdout or "") + (r.stderr or "")).strip()[-300:].replace("\n", "\n      "))
            continue
        print(f"    ✓ contenido pasado a /{original['slug']} (URL y antiguedad conservadas)")

        codigo, _ = w._req("DELETE", f"/posts/{duplicado['id']}")
        if codigo == 200:
            print(f"    ✓ duplicado fuera de circulacion (papelera, restaurable)")
        else:
            print(f"    ⚠ el duplicado sigue vivo (HTTP {codigo}) — hay que sacarlo a mano")

        # Se avisa a #sad-dom: es una correccion que Dana tiene que poder auditar.
        try:
            import notificar
            env = wp.load_env(os.path.join(HOME, ".env"))
            n_dup = limpio(duplicado["content"]["raw"])
            n_orig = limpio(original["content"]["raw"])
            # Si el contenido que entra es MAS CORTO que el que sale, hay que decirlo: puede
            # haber perdido secciones que ya rankeaban. La primera vez que paso (regimen
            # simplificado) la diferencia era del 43 % y nadie se habria enterado.
            aviso = ""
            if n_dup < n_orig:
                aviso = (f"\n⚠ OJO: la version que entro es {n_orig - n_dup} palabras mas corta que "
                         f"la anterior ({n_orig} → {n_dup}). Revisar que no haya perdido secciones "
                         f"que ya rankeaban. La version previa queda en el historial de WordPress.")
            texto = (f"*Duplicado corregido automáticamente*\n"
                     f"La URL /{duplicado['slug']} competia con /{original['slug']} por la misma "
                     f"keyword. El contenido se movio a la URL original (conserva su antiguedad y "
                     f"sus enlaces) y el duplicado salio de circulacion.\n"
                     f"Motivo de la deteccion: {motivo}"
                     f"{aviso}\n"
                     f"Revisar: {original['link']}")
            notificar.enviar(texto, env, dry=False)
        except Exception as e:
            print(f"    (no se pudo avisar: {e})")

    return 0


if __name__ == "__main__":
    sys.exit(main())
