#!/usr/bin/env python3
"""Reemplaza la portada de los articulos que quedaron con la imagen generica.

Contexto: el generador venia usando una plantilla que fijaba el sujeto —«un empresario de mediana
edad, camisa clara, oficina luminosa con laptop»— asi que TODAS las portadas del blog salieron
siendo la misma foto. Dana lo vio en «Lo mas reciente»: tres articulos, tres veces el mismo hombre.
La plantilla ya se corrigio (la escena ahora se deriva del tema y se prohibe repetir); esto aplica
las portadas nuevas a los articulos que todavia tienen la vieja.

    bin/py scripts/aplicar_portadas.py --dry-run
    bin/py scripts/aplicar_portadas.py --aplicar
"""
import argparse
import json
import os
import sys

HOME = os.environ.get("SAD_DOM_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HOME, "scripts"))

# post -> (archivo, alt con la palabra clave)
CAMBIOS = {
    231178: ("data/img-liquidacion-v2.png",
             "Pago de liquidación en República Dominicana: revisión del finiquito con cesantía, "
             "preaviso, aguinaldo y vacaciones"),
    231174: ("data/img-incapacidad-v3.png",
             "Incapacidad TSS en República Dominicana: boleta de incapacidad y planilla de asistencia "
             "sobre el escritorio de planilla"),
}


def main():
    p = argparse.ArgumentParser(description="Aplica las portadas nuevas")
    p.add_argument("--aplicar", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    aplicar = a.aplicar and not a.dry_run

    for post, (archivo, alt) in CAMBIOS.items():
        ruta = os.path.join(HOME, archivo)
        ok = os.path.exists(ruta)
        kb = os.path.getsize(ruta) // 1024 if ok else 0
        print(f"  post {post}")
        print(f"    archivo: {archivo}  ({kb} KB)  {'✓' if ok else '✗ FALTA'}")
        print(f"    alt    : {alt[:88]}")
        if not ok:
            continue
        if not aplicar:
            continue

        from wp_publish import WordPress, load_env, normalize_password
        env = load_env(os.path.join(HOME, ".env"))
        wp = WordPress(env["WP_SITE_URL"].rstrip("/"), env["WP_USER"],
                       normalize_password(env["WP_USER"], env["WP_APP_PASSWORD"]))

        codigo, cuerpo = wp.upload_media(ruta, alt=alt)
        if not (200 <= codigo < 300) or not isinstance(cuerpo, dict) or not cuerpo.get("id"):
            print(f"    ✗ subida FALLÓ — HTTP {codigo}: {str(cuerpo)[:180]}")
            continue
        media_id = cuerpo["id"]
        print(f"    ✓ imagen subida: media {media_id}")

        codigo, cuerpo = wp._req("POST", f"/posts/{post}", {"featured_media": media_id})
        if not (200 <= codigo < 300):
            print(f"    ✗ asignación FALLÓ — HTTP {codigo}: {str(cuerpo)[:180]}")
            continue
        print(f"    ✓ post {post} apunta a la imagen {media_id}")

        # Verificación: releer del sitio. El cliente NO lanza excepción, así que el código de
        # respuesta no alcanza como prueba.
        codigo2, leido = wp._req("GET", f"/posts/{post}?context=edit")
        if isinstance(leido, dict):
            real = leido.get("featured_media")
            print(f"    {'✓ verificado' if real == media_id else '✗ sigue en ' + str(real)}")

    if not aplicar:
        print("\n  (dry-run: no se subió nada)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
