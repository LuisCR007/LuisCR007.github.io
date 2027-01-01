"""Genera la pagina de un proyecto desde su ficha (tools/fichas/<slug>.py) con la estructura del skill
portfolio-case-standard: del problema de negocio a los resultados, y la tecnologia al final.
Si existe tools/fichas_en/<slug>.py genera tambien la version en ingles en en/<ruta>/ (mismas secciones, mismos diagramas
traducidos con tools/i18n_diagramas.py).
Uso: python tools/ficha.py <slug> [<slug> ...]
"""
from __future__ import annotations

import importlib
import os
import subprocess
import sys
import tempfile
from html import escape as e
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAIZ = HERE.parent
sys.path.insert(0, str(HERE))
from arq import arquitectura  # noqa: E402
from estado import PAUSA, dora, semaforo  # noqa: E402
from gantt import gantt  # noqa: E402
from i18n_diagramas import traducir_aria  # noqa: E402
from practicas import historias, practicas  # noqa: E402
from roles import bloque as bloque_roles  # noqa: E402

SECCIONES = [("resumen", "Resumen"), ("problema", "Problema"), ("negocio", "Negocio"), ("solucion", "Solución"),
             ("arquitectura", "Arquitectura"), ("datos", "Datos"), ("plan", "Plan"), ("desarrollo", "Desarrollo"),
             ("pruebas", "Pruebas"), ("produccion", "Producción"), ("resultados", "Resultados"), ("riesgos", "Riesgos"),
             ("recomendaciones", "Recomendaciones"), ("conclusiones", "Conclusiones"), ("stack", "Stack")]
SECCIONES_EN = ["Summary", "Problem", "Business", "Solution", "Architecture", "Data", "Plan", "Build", "Testing", "Production",
                "Results", "Risks", "Recommendations", "Conclusions", "Stack"]
# Textos fijos de la plantilla. La ficha trae el contenido; esto es solo el "marco" de la pagina.
UI = {
    "es": {"opcion": "Opción", "favor": "A favor", "contra": "En contra", "decision": "Decisión", "elegida": "Elegida",
           "descartada": "Descartada", "pieza": "Pieza", "para_que": "Para qué sirve", "tec": "Tecnología",
           "ceremonias": "Ceremonias Scrum", "ceremonia": "Ceremonia", "cuando": "Cuándo", "backlog": "Por hacer",
           "curso": "En curso", "hecho": "Hecho", "nada": "Nada pendiente", "etapa": "Etapa", "entregable": "Entregable", "decision_clave": "Decisión clave",
           "prueba": "Prueba", "evita": "Qué evita", "herramienta": "Herramienta",
           "rollback": "Rollback automático, también en test:", "kpis": "KPIs: antes y después", "indicador": "Indicador",
           "antes": "Antes", "despues": "Después", "objetivo": "Objetivo", "kr": "Resultado clave", "hoy": "Hoy",
           "estado": "Estado", "cumplido": "Cumplido", "en_curso": "En curso", "paso": "Paso", "tema": "Tema",
           "claro": "Claro", "oscuro": "Oscuro", "sistema": "Sistema", "volver_corto": "← Portafolio",
           "volver": "← Volver al portafolio", "secciones": "Secciones", "otro_idioma": "EN", "otro_nombre": "English"},
    "en": {"opcion": "Option", "favor": "Pros", "contra": "Cons", "decision": "Decision", "elegida": "Chosen",
           "descartada": "Discarded", "pieza": "Component", "para_que": "What it is for", "tec": "Technology",
           "ceremonias": "Scrum ceremonies", "ceremonia": "Ceremony", "cuando": "When", "backlog": "To do",
           "curso": "In progress", "hecho": "Done", "nada": "Nothing pending", "etapa": "Stage", "entregable": "Deliverable", "decision_clave": "Key decision",
           "prueba": "Test", "evita": "What it prevents", "herramienta": "Tool",
           "rollback": "Automatic rollback, in test too:", "kpis": "KPIs: before and after", "indicador": "Indicator",
           "antes": "Before", "despues": "After", "objetivo": "Objective", "kr": "Key result", "hoy": "Today",
           "estado": "Status", "cumplido": "Met", "en_curso": "In progress", "paso": "Step", "tema": "Theme",
           "claro": "Light", "oscuro": "Dark", "sistema": "System", "volver_corto": "← Portfolio",
           "volver": "← Back to portfolio", "secciones": "Sections", "otro_idioma": "ES", "otro_nombre": "Español"},
}


def svg_de(script: str, lang: str = "es") -> str:
    with tempfile.TemporaryDirectory() as d:
        salida = Path(d) / "x.svg"
        subprocess.run([sys.executable, str(HERE / f"{script}.py"), str(salida)], check=True, capture_output=True,
                       env={**os.environ, "DIAGRAMA_LANG": lang})
        svg = salida.read_text(encoding="utf-8")
    return traducir_aria(svg) if lang == "en" else svg


SITIO = "https://luiscr007.github.io/"
# Tableros publicos de Grafana Cloud. shortcut: BigQuery sin facturacion borra las tablas a los 60 dias; recargar antes del 2027-02-23.
TABLEROS = {"retail": "27f4e6c6f55b4508bb0138fee474a119", "salud": "8e72aca14df04dfc9be70746545b8e69"}


# Servicios publicos: Cloud Run (se apagan solos sin visitas) y, para streaming y lakehouse, una maquina en AWS.
EN_VIVO = {"retail": ("https://tienda-mw5t276tlq-uc.a.run.app", "Abrir la tienda en vivo", "Open the live store"),
           "salud": ("https://tamizaje-mw5t276tlq-uc.a.run.app", "Probar el tamizaje en vivo", "Try the live screening"),
           "vision": ("https://inspeccion-mw5t276tlq-uc.a.run.app", "Inspeccionar una pista en vivo", "Inspect a road live"),
           "agentes": ("https://agentes-mw5t276tlq-uc.a.run.app/salud", "Ver el estado del servicio en vivo", "See the live service status"),
           "streaming": ("https://d1gxn4cuz96gwx.cloudfront.net", "Abrir el ranking en vivo", "Open the live ranking"),
           "lakehouse": ("https://d1gxn4cuz96gwx.cloudfront.net/pasarela/health", "Ver el estado de la pasarela en vivo", "See the live gateway status")}


# Demos que corren en el navegador del visitante: no dependen de ninguna nube ni gastan.
DEMOS = {"retail": ("/tienda/?q=talador+inalanbrico#es", "Abrir la tienda", "La tienda corre entera en tu navegador. El buscador es el mismo programa en Rust, compilado a WebAssembly. Los pedidos dieron lo mismo que el servicio .NET en 300 ventas de prueba. El asesor es una versión simple del de la nube.",
                    "/tienda/?q=cordlss+drill#en", "Open the store", "The whole store runs in your browser. The search engine is the same Rust program, compiled to WebAssembly. Orders matched the .NET service on 300 test sales. The assistant is a simple version of the one in the cloud."),
         "salud": ("/app/#es", "Abrir o instalar la app", "Funciona en el navegador y se instala en Android. Calcula el riesgo en el teléfono, sin internet, y nada de lo que escribes sale del equipo.",
                   "/app/#en", "Open or install the app", "It works in the browser and installs on Android. It calculates the risk on the phone, without a connection, and nothing you type leaves the device.")}


def demo(slug: str, lang: str) -> str:
    if slug not in DEMOS:
        return ""
    url, boton, texto = DEMOS[slug][3:] if lang == "en" else DEMOS[slug][:3]
    return f'<h3 class=h3s id="demo">{"Try it now" if lang == "en" else "Pruébalo ahora"}</h3><p>{texto}</p><p><a class="btn primary" href="{url}">{boton}</a></p>'


def en_vivo(slug: str, lang: str) -> str:
    if slug not in EN_VIVO:
        return ""
    url, es, en = EN_VIVO[slug]
    if slug in PAUSA:
        return (('<h3 class=h3s id="en-vivo">Running in the cloud, paused until January 1</h3><p>It runs on Google Cloud with synthetic data. The monthly spending cap was reached and billing was cut automatically, as designed. The service comes back on January 1.</p>') if lang == "en" else
                ('<h3 class=h3s id="en-vivo">En la nube, en pausa hasta el 1 de enero</h3><p>Corre en Google Cloud con datos sintéticos. Se alcanzó el tope de gasto del mes y la facturación se cortó sola, como estaba previsto. El servicio vuelve el 1 de enero.</p>'))
    if slug in ("salud", "vision", "streaming"):   # pantallas en dos idiomas
        url += "/#" + lang
    # la API de agentes no es para visitantes: sin token responde 401
    token = "" if slug != "agentes" else (" Everything except the status page needs a token with a role; without one, the answer is 401." if lang == "en" else
                                          " Salvo el estado, todo pide un token con rol; sin él, la respuesta es 401.")
    if slug in ("streaming", "lakehouse"):
        que = {"streaming": ("La web, el ranking y el asistente corren en AWS, con oyentes y canciones sintéticos.",
                             "The site, the ranking and the assistant run on AWS, with synthetic listeners and songs."),
               "lakehouse": ("La pasarela de IA corre en AWS: tapa los datos personales y consulta a Amazon Bedrock. Salvo el estado, todo pide una llave; sin ella, la respuesta es 401.",
                             "The AI gateway runs on AWS: it masks personal data and calls Amazon Bedrock. Everything except the status page needs a key; without one, the answer is 401.")}[slug][lang == "en"]
        titulo, pie, boton = (("Running in the cloud", "If a new version fails the customer test, the previous one comes back on its own. A spending cap shuts the machine down.", en) if lang == "en" else
                              ("Funcionando en la nube", "Si una versión nueva falla la prueba de cliente, la anterior vuelve sola. Un tope de gasto apaga la máquina.", es))
        return f'<h3 class=h3s id="en-vivo">{titulo}</h3><p>{que} {pie}</p><p><a class="btn" href="{url}">{boton}</a></p>'
    if lang == "en":
        return (f'<h3 class=h3s id="en-vivo">Running in the cloud</h3><p>It runs on Google Cloud with synthetic data. A new version gets no visitors until it passes the same customer test, '
                f'and a spending cap disconnects billing. It sleeps when idle, so the first visit can take up to a minute.{token}</p><p><a class="btn" href="{url}">{en}</a></p>')
    return (f'<h3 class=h3s id="en-vivo">Funcionando en la nube</h3><p>Corre en Google Cloud con datos sintéticos. Una versión nueva no recibe visitas hasta pasar la misma prueba de cliente, '
            f'y un tope de gasto desconecta la facturación. Sin visitas se duerme: la primera puede tardar hasta un minuto.{token}</p><p><a class="btn" href="{url}">{es}</a></p>')


def tablero(slug: str, lang: str, base: str) -> str:
    if slug not in TABLEROS:
        return ""
    url = f"https://luckyreindeer1697.grafana.net/public-dashboards/{TABLEROS[slug]}"
    titulo, abrir, pie, alt = (("Live dashboard", "Open the live dashboard", "Grafana Cloud reading BigQuery, with synthetic data. Dashboard text is in Spanish. No account needed.", "Screenshot of the dashboard")
                               if lang == "en" else
                               ("Tablero en vivo", "Abrir el tablero en vivo", "Grafana Cloud leyendo BigQuery, con datos sintéticos. No necesitas cuenta.", "Captura del tablero"))
    return (f'<h3 class=h3s id="tablero">{titulo}</h3><figure><a href="{url}"><img src="{base}assets/tablero-{slug}.png" width="1440" height="1070" loading="lazy" '
            f'alt="{alt}" style="width:100%;height:auto;border-radius:10px"></a><figcaption>{pie} <a href="{url}">{abrir}</a></figcaption></figure>')


def tabla(cabecera: list[str], filas: list[list[str]], clases: list[str] | None = None) -> str:
    cuerpo = "".join(f'<tr{f" class={chr(34)}{clases[i]}{chr(34)}" if clases and clases[i] else ""}>' + "".join(f"<td>{c}</td>" for c in f) + "</tr>"
                     for i, f in enumerate(filas))
    return f'<div class="table-wrap"><table><thead><tr>{"".join(f"<th>{e(c)}</th>" for c in cabecera)}</tr></thead><tbody>{cuerpo}</tbody></table></div>'


def seccion(id_: str, titulo: str, sub: str, cuerpo: str) -> str:
    return f'<section id="{id_}"><div class="wrap"><h2>{e(titulo)}</h2>{f"<p class=sub>{sub}</p>" if sub else ""}{cuerpo}</div></section>\n'


def render(f: dict, lang: str = "es") -> str:
    u = UI[lang]
    base = "../" * len(f["ruta"].strip("/").split("/"))   # ruta relativa a la raiz del sitio
    # enlace a la misma pagina en el otro idioma: proyectos/x <-> en/proyectos/x
    otro = base + (f["ruta"].removeprefix("en/") if lang == "en" else "en/" + f["ruta"]) + "/"
    r = f["resumen"]
    resumen = '<div class="resumen">' + "".join(
        f'<div class="card r-{k}"><span class="chip">{t}</span><strong>{r[k][0]}</strong><p>{r[k][1]}</p></div>'
        for k, t in zip(("problema", "solucion", "resultado"), (SECCIONES_EN[1], SECCIONES_EN[3], "Result") if lang == "en"
                       else ("Problema", "Solución", "Resultado"))) + "</div>"
    problema = "<ul class=puntos>" + "".join(f"<li>{x}</li>" for x in f["problema"]) + "</ul>"
    negocio = f'<figure class="ancho" tabindex="0">{svg_de(f["negocio"]["script"], lang)}<figcaption>{f["negocio"]["pie"]}</figcaption></figure>'
    sol = f["solucion"]
    solucion = tabla([u["opcion"], u["favor"], u["contra"], u["decision"]],
                     [[o, a, c, f"<b>{u['elegida']}</b>" if el else u["descartada"]] for o, a, c, el in sol["opciones"]],
                     ["elegida" if el else "" for *_, el in sol["opciones"]])
    a = f["arquitectura"]
    arq = (f'<figure class="ancho" tabindex="0">{arquitectura(a["capas"], a["flechas"], a["aria"])}<figcaption>{a["pie"]}</figcaption></figure>'
           + tabla([u["pieza"], u["para_que"], u["tec"]], [list(p) for p in a["piezas"]]))
    datos = f'<figure class="ancho" tabindex="0">{svg_de(f["datos"]["script"], lang)}<figcaption>{f["datos"]["pie"]}</figcaption></figure>'
    p = f["plan"]
    kb = p["kanban"]
    plan = (f'<figure>{gantt(p["semanas"], p["tareas"], p["hitos"], p["aria"], lang)}<figcaption>{p["pie"]}</figcaption></figure>'
            + f"<h3 class=h3s>{u['ceremonias']}</h3>"
            + tabla([u["ceremonia"], u["cuando"], u["para_que"]], [list(c) for c in p["ceremonias"]])
            + '<h3 class=h3s>Kanban</h3><div class="kanban">'
            + "".join(f'<div class="col"><h3>{t} · {len(kb[k])}</h3>' + "".join(f'<div class="ticket"><b>{x}</b>{y}</div>' for x, y in kb[k] or [(u["nada"], "")]) + "</div>"
                      for k, t in ((k, u[k]) for k in ("backlog", "curso", "hecho")))
            + "</div>" + (f'<p class="note">{p["nota"]}</p>' if p.get("nota") else ""))
    desarrollo = tabla([u["etapa"], u["entregable"], u["decision_clave"]], [list(d) for d in f["desarrollo"]])
    pruebas = tabla([u["prueba"], u["evita"], u["herramienta"]], [list(x) for x in f["pruebas"]])
    pr = f["produccion"]
    produccion = ('<div class="cascada">' + "".join(f'<div class="etapa {c}"><span class="env">{env}</span><h4>{t}</h4><ul>'
                                                     + "".join(f"<li>{i}</li>" for i in items) + "</ul></div>" for env, c, t, items in pr["etapas"])
                  + f'</div><div class="rollback"><strong>{u["rollback"]}</strong> {pr["rollback"]}</div>'
                  + (f'<p class="note">{pr["log_intro"]}</p><pre class="log">{e(pr["log"])}</pre>' if pr.get("log") else ""))
    res = f["resultados"]
    resultados = (f"<h3 class=h3s>{u['kpis']}</h3>" + tabla([u["indicador"], u["antes"], u["despues"]], [list(k) for k in res["kpis"]])
                  + "<h3 class=h3s>OKRs</h3>" + tabla([u["objetivo"], u["kr"], u["hoy"], u["estado"]],
                                                      [[o, kr, hoy, f'<span class="ok">{u["cumplido"]}</span>' if ok else f'<span class="warn">{u["en_curso"]}</span>']
                                                       for o, kr, hoy, ok in res["okrs"]])
                  + (f'<p class="note">{res["nota"]}</p>' if res.get("nota") else ""))
    riesgos = '<div class="qa">' + "".join(f"<details{' open' if i == 0 else ''}><summary>{q}</summary><p>{a_}</p></details>"
                                           for i, (q, a_) in enumerate(f["riesgos"])) + "</div>"
    reco = '<div class="grid">' + "".join(f'<div class="card"><span class="mono">{u["paso"]} {i + 1}</span><h3>{t}</h3><p>{x}</p></div>'
                                          for i, (t, x) in enumerate(f["recomendaciones"])) + "</div>"
    concl = '<div class="grid">' + "".join(f'<div class="card"><h3>{t}</h3><p>{x}</p></div>' for t, x in f["conclusiones"]) + "</div>"
    stack = "".join(f'<h3 class=h3s>{capa}</h3><div class="tags">' + "".join(f"<span>{e(t)}</span>" for t in tags) + "</div>"
                    for capa, tags in f["stack"].items())
    s = f["subtitulos"]
    cuerpos = {"resumen": resumen, "problema": problema, "negocio": negocio, "solucion": solucion, "arquitectura": arq,
               "datos": datos, "plan": plan, "desarrollo": desarrollo, "pruebas": pruebas, "produccion": produccion,
               "resultados": resultados, "riesgos": riesgos, "recomendaciones": reco, "conclusiones": concl, "stack": stack}
    titulos = f.get("titulos", {})
    nombres = [(i, en if lang == "en" else t) for (i, t), en in zip(SECCIONES, SECCIONES_EN)]
    slug = f["ruta"].strip("/").split("/")[-1]
    cuerpos["resumen"] += demo(slug, lang) + bloque_roles(slug, lang, dict(nombres))
    cuerpos["negocio"] += historias(slug, lang, tabla)
    cuerpos["produccion"] = en_vivo(slug, lang) + cuerpos["produccion"]
    cuerpos["resultados"] += tablero(slug, lang, base) + (semaforo(lang == "en") + dora(lang == "en") if slug == "fabrica" else "")
    cuerpos["stack"] = practicas(slug, lang, tabla) + cuerpos["stack"]
    main = "".join(seccion(i, titulos.get(i, t), s.get(i, ""), cuerpos[i]) for i, t in nombres)
    nav = "".join(f'<a href="#{i}">{t}</a>' for i, t in nombres)
    tags = "".join(f"<span>{e(t)}</span>" for t in f["tags"])
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(f["titulo"])} · Luis Carrión</title>
<link rel="alternate" hreflang="{"es" if lang == "en" else "en"}" href="{otro}">
<meta name="description" content="{e(f["descripcion"])}">
<meta property="og:type" content="article">
<meta property="og:title" content="{e(f["titulo"])} · Luis Carrión">
<meta property="og:description" content="{e(f["descripcion"])}">
<meta property="og:url" content="{SITIO}{f["ruta"].strip("/")}/">
<meta property="og:image" content="{SITIO}assets/vista-previa.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{base}assets/site.css">
<script src="{base}assets/site.js"></script>
</head>
<body>
<header class="hero">
  <div class="toolbar" role="group" aria-label="{u["tema"]}"><a href="{otro}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}" title="{u["otro_nombre"]}">{u["otro_idioma"]}</a><button type="button" data-tema="light">{u["claro"]}</button><button type="button" data-tema="dark">{u["oscuro"]}</button><button type="button" data-tema="sistema">{u["sistema"]}</button></div>
  <div class="wrap">
    <p class="kicker"><a href="{base}{"en/" if lang == "en" else ""}">{u["volver_corto"]}</a> · <b>{e(f["kicker"])}</b></p>
    <h1>{e(f["titulo"])}</h1>
    <p class="lead">{f["lead"]}</p>
    <div class="tags">{tags}</div>
  </div>
</header>
<div class="toc-bar"><div class="wrap"><nav class="toc" aria-label="{u["secciones"]}">{nav}</nav></div></div>
<main>
{main}</main>
<footer><div class="wrap"><a href="{base}{"en/" if lang == "en" else ""}">{u["volver"]}</a> · {f["pie"]}</div></footer>
</body>
</html>
"""


if __name__ == "__main__":
    for slug in sys.argv[1:]:
        versiones = [("es", importlib.import_module(f"fichas.{slug}").FICHA)]
        if (HERE / "fichas_en" / f"{slug}.py").exists():
            en = importlib.import_module(f"fichas_en.{slug}").FICHA
            versiones.append(("en", {**en, "ruta": "en/" + versiones[0][1]["ruta"]}))
        for lang, ficha in versiones:
            destino = RAIZ / ficha["ruta"] / "index.html"
            destino.parent.mkdir(parents=True, exist_ok=True)
            destino.write_text(render(ficha, lang), encoding="utf-8", newline="\n")
            print(f"{slug} ({lang}) -> {destino.relative_to(RAIZ).as_posix()}")
