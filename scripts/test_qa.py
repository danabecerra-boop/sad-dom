#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Suite de control del QA de SAD DOM — se prueba en las DOS direcciones.

1. **Control positivo**: un artículo armado con el estándar del portal tiene que dar **VERDE**.
   Si el QA no puede aprobar un artículo correcto, no es una compuerta: es un muro.
2. **Controles negativos**: cada ruptura concreta tiene que dar **ROJO** y además por el motivo
   correcto — no alcanza con que se bloquee por casualidad.

Uso:  python scripts/test_qa.py
"""
import os, sys, re, copy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("SAD_DOM_HOME", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import qa
# Enlaces del estándar (herramienta + descargable con anchor descriptivo): el fixture los lleva
# porque el QA los exige como crítico desde el 01-12-2026.
_ENLACES = ('<p>Para aplicarlo, revisa <a href="https://www.alegra.com/rdominicana/contabilidad/?utm_source=siempre_al_dia&utm_medium=referral&utm_campaign=dom-herramienta-contable&utm_term=enlace-herramienta&utm_content=abierta-click" target="_blank" rel="noopener">el software contable para tu despacho</a> y descarga <a href="https://siemprealdia.co/republica-dominicana/wp-content/uploads/sites/5/2026/11/Ebook-SAD-Cierre-Contable-y-Fiscal-2026-Republica-Dominicana.pptx.pdf" target="_blank" rel="noopener">el ebook de cierre contable y fiscal 2026 (PDF)</a>.</p>')


BASE = "https://siemprealdia.co/republica-dominicana"
SLUG = "costo-de-un-empleado-en-republica-dominicana"
KW = "costo de un empleado"

FRASES = [
    "El contador revisa cada partida antes de cerrar el período y deja constancia del soporte.",
    "La planilla se liquida con los topes vigentes y con el desglose de cada ramo por separado.",
    "Cuando el salario supera el tope, la cotización se calcula solo sobre la base máxima.",
    "El empleador presenta la declaración dentro del plazo y conserva el acuse de recibo.",
    "Los aportes se remiten por el portal de la Tesorería y el comprobante queda archivado.",
    "Si el pago se hace fuera de fecha, el recargo se calcula por cada mes o fracción.",
    "El expediente del trabajador incluye contrato, afiliación y las novedades del período.",
    "La conciliación entre la planilla y el estado de cuenta evita diferencias al cierre.",
    "El criterio del contador se documenta para que la revisión del próximo mes sea trazable.",
    "La norma se cita con su número y su fecha, no de memoria y no por referencia indirecta.",
    "Si tienes un cliente con planilla, verifica el tope de cada ramo antes de liquidar.",
    "Puedes separar el aporte patronal del que retienes al trabajador en dos asientos distintos.",
    "Cuando revisas el expediente, debes comprobar que la afiliación esté al día.",
    "Tu cliente te va a preguntar por qué el costo sube si el salario no cambió.",
    "El art. 199 de la Ley 87-01 permite una cuota variable de hasta 0,60 %; el 0,10 % a 0,30 % es el acuerdo operativo, así que 1,10 % no es un rango legal sino el aplicado.",
]

ESTILO = """
.sad-costo26{--navy:#18283F;--mint:#00D6BC;--teal:#00BFA6;--pale:#F2FBF9;--line:#CFF2F1;--ink:#26394A;color:var(--ink);font-family:Inter,Arial,sans-serif}
.sad-costo26 *{box-sizing:border-box}
.sad-costo26 .panel{background:#fff;border:1px solid var(--line);border-radius:15px;padding:24px;margin:25px 0}
.sad-costo26 .light{background:var(--pale)}
.sad-costo26 .dark{background:var(--navy);color:#fff;border-color:var(--navy)}
.sad-costo26 .dark h3{color:#fff}
.sad-costo26 .eyebrow{font-size:12px;font-weight:800;letter-spacing:.7px;color:#087B70}
.sad-costo26 .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(205px,1fr));gap:12px}
.sad-costo26 .tile{background:#fff;border:1px solid var(--line);border-radius:11px;padding:17px;color:var(--ink)}
.sad-costo26 .tag{display:inline-block;background:#DAF8F3;color:#086C62;padding:5px 9px;border-radius:7px;font-size:12px;font-weight:800}
.sad-costo26 .scroll{overflow-x:auto;margin:17px 0}
.sad-costo26 table{width:100%;min-width:560px;border-collapse:collapse;font-size:14px}
.sad-costo26 th{background:var(--navy);color:#fff;padding:12px;text-align:left}
.sad-costo26 td{padding:12px;border-bottom:1px solid #DCEAE8;vertical-align:top}
.sad-costo26 details{background:#fff;border:1px solid var(--line);border-radius:10px;padding:15px 17px;margin:9px 0}
.sad-costo26 summary{cursor:pointer;color:var(--navy);font-weight:750}
"""


def parrafos(n, semilla=0):
    return " ".join(FRASES[(i + semilla) % len(FRASES)] for i in range(n))


def articulo():
    h = []
    h.append("<!-- wp:html -->\n<style>%s</style>\n<!-- /wp:html -->" % ESTILO)
    h.append("<!-- wp:paragraph -->\n<p>El costo de un empleado en República Dominicana no es el salario: "
             "es el salario más los aportes que paga el empleador. Si tu cliente liquida planilla, "
             "el error más caro es presentar un porcentaje único. %s</p>\n<!-- /wp:paragraph -->" % parrafos(3, 1))
    h.append("<!-- wp:html -->\n<div class=\"sad-costo26\"><div class=\"panel dark\">"
             "<span class=\"eyebrow\">PLANILLA · LEY 87-01</span>"
             "<h3>El costo real se explica ramo por ramo</h3><p>%s</p></div></div>\n<!-- /wp:html -->"
             % parrafos(2, 2))

    h.append("<!-- wp:html -->\n<div class=\"sad-costo26\"><div class=\"panel light\">"
             "<span class=\"eyebrow\">RESPUESTAS RÁPIDAS</span><div class=\"grid\">"
             "<div class=\"tile\"><h4>¿Cuánto paga el empleador por SFS?</h4><p>7,09 % con tope de RD$232,230.00.</p></div>"
             "<div class=\"tile\"><h4>¿El FSS es adicional?</h4><p>No: va dentro del 9,97 % del SVDS.</p></div>"
             "<div class=\"tile\"><h4>¿Qué pasa sobre el tope?</h4><p>No se cotiza ese ramo sobre el excedente.</p></div>"
             "</div></div></div>\n<!-- /wp:html -->")

    h.append("<!-- wp:html -->\n<div class=\"sad-costo26\"><div class=\"panel\">"
             "<span class=\"eyebrow\">PROCEDIMIENTO</span><ol>"
             "<li><strong>Verifica la clasificación.</strong> Soporte: constancia de la TSS.</li>"
             "<li><strong>Calcula cada ramo.</strong> Control: aplicar el tope antes del porcentaje.</li>"
             "</ol></div></div>\n<!-- /wp:html -->")

    h.append("<!-- wp:html -->\n<div class=\"sad-costo26\"><div class=\"panel\">"
             "<span class=\"eyebrow\">EJEMPLO ILUSTRATIVO</span>"
             "<p>Salario de RD$60.000,00: SFS RD$4.254,00 + AFP RD$4.260,00 + SRL RD$660,00 = RD$9.174,00; "
             "con INFOTEP RD$600,00 el costo sube a RD$9.774,00.</p>"
             "</div></div>\n<!-- /wp:html -->")

    h.append("<!-- wp:html -->\n<div class=\"sad-costo26\"><div class=\"panel\">"
             "<span class=\"eyebrow\">ERRORES FRECUENTES</span><div class=\"grid\">"
             "<div class=\"tile\"><h4>Sumar el FSS aparte</h4><p>Causa: leer el 0,40 % como aporte extra. "
             "Corrección: va dentro del 9,97 % del SVDS.</p></div></div></div></div>\n<!-- /wp:html -->")

    h.append("<!-- wp:html -->\n<div class=\"sad-costo26\"><div class=\"panel light\">"
             "<span class=\"eyebrow\">CHECKLIST ANTES DE CERRAR</span><ul>"
             "<li>¿Aplicaste el tope de cada ramo antes del porcentaje?</li>"
             "<li>¿Separaste el aporte patronal de la retención al trabajador?</li>"
             "</ul></div></div>\n<!-- /wp:html -->")

    for i in range(14):
        h.append("<!-- wp:heading -->\n<h2 class=\"wp-block-heading\" id=\"seccion-%d\">"
                 "Cómo se calcula el costo de un empleado: punto %d</h2>\n<!-- /wp:heading -->" % (i + 1, i + 1))
        h.append("<!-- wp:paragraph -->\n<p>%s</p>\n<!-- /wp:paragraph -->" % parrafos(6, i))
        h.append("<!-- wp:heading {\"level\":3} -->\n<h3 class=\"wp-block-heading\">Qué revisa el contador</h3>\n<!-- /wp:heading -->")
        h.append("<!-- wp:paragraph -->\n<p>%s</p>\n<!-- /wp:paragraph -->" % parrafos(6, i + 3))
        if i == 2:
            h.append("<!-- wp:html -->\n<div class=\"sad-costo26\"><div class=\"scroll\">\n"
                     "<table class=\"wp-block-table\"><thead><tr><th>Ramo</th><th>Empleador</th><th>Tope</th></tr></thead>"
                     "<tbody><tr><td>SFS</td><td>7,09 %</td><td>RD$232.230</td></tr>"
                     "<tr><td>AFP</td><td>7,10 %</td><td>RD$464.460</td></tr>"
                     "<tr><td>SRL</td><td>1,10 %–1,30 %</td><td>RD$92.892</td></tr></tbody></table>\n"
                     "</div></div>\n<!-- /wp:html -->")
        if i == 5:
            h.append("<!-- wp:html -->\n<div class=\"sad-costo26\"><div class=\"note\"><p><strong>Ojo:</strong> "
                     "el 14,19 %% solo suma salud y pensiones; deja fuera el riesgo laboral y el INFOTEP. %s</p></div></div>"
                     "\n<!-- /wp:html -->" % parrafos(1, 4))
        if i == 7:
            h.append("<!-- wp:list -->\n<ul class=\"wp-block-list\"><li>Verificar el tope de cada ramo.</li>"
                     "<li>Separar el aporte del empleador del que se retiene al trabajador.</li></ul>\n<!-- /wp:list -->")
        if i in (4, 9):
            h.append("<!-- wp:paragraph -->\n<p>Para ampliar, revisa <a href=\"%s/derecho-laboral/prestaciones-laborales-por-renuncia/\">"
                     "prestaciones laborales por renuncia</a> y <a href=\"%s/impuestos/que-es-el-isr/\">qué es el ISR</a>.</p>"
                     "\n<!-- /wp:paragraph -->" % (BASE, BASE))

    h.append("<!-- wp:paragraph -->\n<p>La planilla se puede llevar en una hoja de cálculo, pero el control "
             "de topes y la conciliación con la <a href=\"https://www.alegra.com/rdominicana/nomina/?utm_source=siempre_al_dia"
             "&amp;utm_medium=referral&amp;utm_campaign=dom-contador-%s&amp;utm_term=%s&amp;utm_content=abierta-clicks\">"
             "nómina de Alegra</a> ahorran el reproceso.</p>\n<!-- /wp:paragraph -->" % (SLUG, SLUG))

    h.append("<!-- wp:html -->\n<div class=\"sad-costo26\"><div class=\"panel light\">"
             "<span class=\"eyebrow\">SIGUE LEYENDO</span><div class=\"grid\">"
             "<div class=\"tile\"><span class=\"tag\">TSS</span><h4>Calendario de pagos</h4><p>Fechas del período.</p>"
             "<p><a href=\"%s/derecho-laboral/calendario-de-pagos-a-la-tss/\">Ver el calendario</a></p></div>"
             "<div class=\"tile\"><span class=\"tag\">ISR</span><h4>Retención de asalariados</h4><p>Tramos vigentes.</p>"
             "<p><a href=\"%s/impuestos/retencion-isr-a-personas-fisicas/\">Revisar la tabla</a></p></div>"
             "</div></div></div>\n<!-- /wp:html -->" % (BASE, BASE))

    h.append("<!-- wp:html -->\n<div class=\"sad-costo26\"><details><summary>¿El 14,19 % es la carga patronal?</summary>"
             "<p>No. Ese porcentaje suma salud y pensiones del empleador; el riesgo laboral y el INFOTEP van aparte.</p>"
             "</details><details><summary>¿Sobre qué salario se calculan los topes?</summary>"
             "<p>Sobre el salario mínimo nacional vigente para el cálculo de los topes de la TSS.</p></details>"
             "<details><summary>¿Quién paga el riesgo laboral?</summary><p>Solo el empleador.</p></details>"
             "<details><summary>¿Dónde se remiten los aportes?</summary><p>Por el portal de la Tesorería de la "
             "Seguridad Social.</p></details></div>\n<!-- /wp:html -->")

    # Bloque de Alegra Bot (estándar del portal, 30-11-2026): se genera con el mismo script que
    # usa el productor.
    import bloque_alegra_bot as _bot
    h.append(_bot.generar("dom", "obligaciones-tributarias",
        "¿Cómo puede ayudarte Alegra Bot a organizar el cumplimiento del periodo?",
        "¿Tienes el cierre del mes bajo control?",
        "Analiza mis reportes contables del periodo y señala las partidas que debo revisar antes "
        "de declarar. No determines el tratamiento tributario: indícame qué requiere validación."))
    h.append("<!-- wp:heading -->\n<h2 class=\"wp-block-heading\" id=\"fuentes-oficiales\">Fuentes oficiales</h2>\n<!-- /wp:heading -->")
    h.append("<!-- wp:list -->\n<ul class=\"wp-block-list\">"
             "<li><a href=\"https://tss.gob.do\" target=\"_blank\" rel=\"noopener\">TSS: topes y porcentajes de cotización.</a></li>"
             "<li><a href=\"https://mt.gob.do\" target=\"_blank\" rel=\"noopener\">Ministerio de Trabajo: Código de Trabajo.</a></li>"
             "<li><a href=\"https://dgii.gov.do\" target=\"_blank\" rel=\"noopener\">DGII: retenciones de ISR a asalariados.</a></li>"
             "<li><a href=\"https://infotep.gob.do\" target=\"_blank\" rel=\"noopener\">INFOTEP: aportes de la Ley 116-80.</a></li>"
             "</ul>\n<!-- /wp:list -->")
    h.append("<!-- wp:paragraph -->\n<p></p>\n<!-- /wp:paragraph -->")
    h.append("<!-- wp:paragraph {\"className\":\"tip-entrada\"} -->\n<p class=\"tip-entrada\"><strong>Conclusión:</strong> "
             "el costo de un empleado en República Dominicana se explica ramo por ramo, con el tope de cada seguro y "
             "separando lo que paga el empleador de lo que se retiene al trabajador. Presentar un porcentaje único sin "
             "desglose es el error que más caro sale en una revisión, porque mezcla ramos con bases distintas.</p>\n"
             "<!-- /wp:paragraph -->")
    return "\n\n".join(h)


DRAFT = {
    "tarea_id": "task_test",
    "accion": "nuevo_articulo",
    "categoria_id": 31,
    "keyword_principal": KW,
    "meta_title": "Costo de un empleado en RD: SFS, AFP, SRL e INFOTEP",
    "meta_description": "Costo de un empleado en República Dominicana: cómo se calcula ramo por "
                        "ramo, con los topes de SFS, AFP, SRL e INFOTEP y sin mezclar bases.",
    "lead_magnet": {
        "tipo": "calculadora",
        "titulo": "Calculadora de costo patronal por empleado (TSS + INFOTEP, 2026)",
        "para_que": "Pasar de la tasa suelta al costo real de una plaza.",
        "que_incluye": ["salario", "tope por ramo", "SRL 1,10 %-1,30 %", "INFOTEP 1 %"],
        "donde_se_usa": "CTA tras el ejemplo con asiento",
        "por_que_ahora": "La ola de e-CF obliga a revisar planillas.",
        "prioridad": "ALTA",
        "insumos_del_articulo": "tabla de ramos y ejemplo de RD$60.000,00",
    },
    "slug": SLUG,
    "h1": "El costo de un empleado en República Dominicana: SFS, AFP, SRL e INFOTEP",
    "faqs": [{"pregunta": "¿El 14,19 % es la carga patronal?", "respuesta": "No."},
             {"pregunta": "¿Quién paga el riesgo laboral?", "respuesta": "El empleador."},
             {"pregunta": "¿Dónde se remiten los aportes?", "respuesta": "Por la TSS."},
             {"pregunta": "¿Sobre qué se calculan los topes?", "respuesta": "Sobre el salario mínimo."}],
    "schema": {"primary": "BlogPosting", "secondary": "FAQPage"},
}


def correr(h, **kw):
    d = copy.deepcopy(DRAFT)
    d["html"] = h + _ENLACES
    d.update(kw)
    return qa.revisar(d)


NEGATIVOS = [
    ("índice escrito a mano", lambda h: h.replace(
        "<!-- wp:paragraph -->\n<p>El costo", '<!-- wp:html --><div id="ez-toc-container"></div><!-- /wp:html -->\n'
        "<!-- wp:paragraph -->\n<p>El costo", 1), "índice"),
    ("voseo", lambda h: h.replace("<p>El costo de un empleado", "<p>Si vos tenés planilla, el costo de un empleado", 1), "voseo"),
    ("imperativo de usted", lambda h: h.replace("El contador revisa cada partida", "Descargue la plantilla de cada partida", 1), "imperativos de usted"),
    ("IVA en vez de ITBIS", lambda h: h.replace("qué es el ISR", "qué es el IVA", 1), "IVA"),
    ("sin tabla", lambda h: re.sub(r"<!-- wp:html -->\n<div class=\"sad-costo26\"><div class=\"scroll\">.*?</div></div>\n<!-- /wp:html -->",
                                   "", h, flags=re.S), "tabla"),
    ("sin cierre tip-entrada", lambda h: re.sub(r"<!-- wp:paragraph \{\"className\":\"tip-entrada\"\} -->.*?<!-- /wp:paragraph -->",
                                                "", h, flags=re.S), "tip-entrada"),
    ("cierre sin conclusión", lambda h: h.replace("<strong>Conclusión:</strong>", "<strong>Nota:</strong>"), "conclusión"),
    ("landing inexistente", lambda h: h.replace("/rdominicana/nomina/", "/rdominicana/software-contable/"), "landings"),
    ("utm de otro país", lambda h: h.replace("utm_campaign=dom-contador", "utm_campaign=cri_content"), "utm_campaign"),
    ("fuentes ausentes", lambda h: re.sub(r"<h2 class=\"wp-block-heading\" id=\"fuentes-oficiales\">.*?</ul>\n<!-- /wp:list -->",
                                          "", h, flags=re.S), "Fuentes"),
    ("sin wrapper", lambda h: h.replace("sad-costo26", "costo26"), "wrapper"),
    ("bloques desbalanceados", lambda h: h.replace("<!-- /wp:paragraph -->", "", 1), "desbalanceados"),
]


def main():
    ok = True
    print("=" * 72)
    print("CONTROL POSITIVO — un artículo con el estándar del portal debe dar VERDE")
    print("=" * 72)
    r = correr(articulo())
    print(f"  semáforo: {r['semaforo']} · {r['palabras']} palabras · "
          f"críticos {r['criticos']['ok']}/{r['criticos']['total']} · "
          f"importantes {r['importantes']['ok']}/{r['importantes']['total']}")
    if r["semaforo"] != "VERDE":
        ok = False
        print("  ✗ el control positivo NO da VERDE:")
        for f in r["fallos_criticos"]:
            print("     CRIT:", f)
        for f in r["fallos_importantes"]:
            print("     IMP :", f)

    print()
    print("=" * 72)
    print("CONTROLES NEGATIVOS — cada ruptura debe dar ROJO por el motivo correcto")
    print("=" * 72)
    for nombre, mutar, esperado in NEGATIVOS:
        h = mutar(articulo())
        r = correr(h)
        textos = " ".join(r["fallos_criticos"]).lower()
        acierto = r["semaforo"] == "ROJO" and esperado.lower() in textos
        ok &= acierto
        print(f"  {'✓' if acierto else '✗'} {nombre:32s} {r['semaforo']:8s} "
              f"{'· ' + esperado if acierto else '· NO lo detectó como ' + esperado}")

    print()
    if ok:
        print("✓ QA CALIBRADO — el artículo correcto pasa y cada ruptura se bloquea por su motivo.")
        return 0
    print("✗ QA MAL CALIBRADO — no se publica nada hasta arreglarlo.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
