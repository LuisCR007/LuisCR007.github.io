"""Genera la pagina de un proyecto desde su ficha (tools/fichas/<slug>.py) con la estructura del skill
portfolio-case-standard: del problema de negocio a los resultados, y la tecnologia al final.
Uso: python tools/ficha.py <slug> [<slug> ...]
"""
from __future__ import annotations

import importlib
import subprocess
import sys
import tempfile
from html import escape as e
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAIZ = HERE.parent
sys.path.insert(0, str(HERE))
from arq import arquitectura  # noqa: E402
from gantt import gantt  # noqa: E402

SECCIONES = [("resumen", "Resumen"), ("problema", "Problema"), ("negocio", "Negocio"), ("solucion", "Solución"),
             ("arquitectura", "Arquitectura"), ("datos", "Datos"), ("plan", "Plan"), ("desarrollo", "Desarrollo"),
             ("pruebas", "Pruebas"), ("produccion", "Producción"), ("resultados", "Resultados"), ("riesgos", "Riesgos"),
             ("recomendaciones", "Recomendaciones"), ("conclusiones", "Conclusiones"), ("stack", "Stack")]


def svg_de(script: str) -> str:
    with tempfile.TemporaryDirectory() as d:
        salida = Path(d) / "x.svg"
        subprocess.run([sys.executable, str(HERE / f"{script}.py"), str(salida)], check=True, capture_output=True)
        return salida.read_text(encoding="utf-8")


def tabla(cabecera: list[str], filas: list[list[str]], clases: list[str] | None = None) -> str:
    cuerpo = "".join(f'<tr{f" class={chr(34)}{clases[i]}{chr(34)}" if clases and clases[i] else ""}>' + "".join(f"<td>{c}</td>" for c in f) + "</tr>"
                     for i, f in enumerate(filas))
    return f'<div class="table-wrap"><table><thead><tr>{"".join(f"<th>{e(c)}</th>" for c in cabecera)}</tr></thead><tbody>{cuerpo}</tbody></table></div>'


def seccion(id_: str, titulo: str, sub: str, cuerpo: str) -> str:
    return f'<section id="{id_}"><div class="wrap"><h2>{e(titulo)}</h2>{f"<p class=sub>{sub}</p>" if sub else ""}{cuerpo}</div></section>\n'


def render(f: dict) -> str:
    base = "../" * len(f["ruta"].strip("/").split("/"))   # ruta relativa a la raiz del sitio
    r = f["resumen"]
    resumen = '<div class="resumen">' + "".join(
        f'<div class="card r-{k}"><span class="chip">{t}</span><strong>{r[k][0]}</strong><p>{r[k][1]}</p></div>'
        for k, t in (("problema", "Problema"), ("solucion", "Solución"), ("resultado", "Resultado"))) + "</div>"
    problema = "<ul class=puntos>" + "".join(f"<li>{x}</li>" for x in f["problema"]) + "</ul>"
    negocio = f'<figure>{svg_de(f["negocio"]["script"])}<figcaption>{f["negocio"]["pie"]}</figcaption></figure>'
    sol = f["solucion"]
    solucion = tabla(["Opción", "A favor", "En contra", "Decisión"],
                     [[o, a, c, "<b>Elegida</b>" if el else "Descartada"] for o, a, c, el in sol["opciones"]],
                     ["elegida" if el else "" for *_, el in sol["opciones"]])
    a = f["arquitectura"]
    arq = (f'<figure>{arquitectura(a["capas"], a["flechas"], a["aria"])}<figcaption>{a["pie"]}</figcaption></figure>'
           + tabla(["Pieza", "Para qué sirve", "Tecnología"], [list(p) for p in a["piezas"]]))
    datos = f'<figure>{svg_de(f["datos"]["script"])}<figcaption>{f["datos"]["pie"]}</figcaption></figure>'
    p = f["plan"]
    kb = p["kanban"]
    plan = (f'<figure>{gantt(p["semanas"], p["tareas"], p["hitos"], p["aria"])}<figcaption>{p["pie"]}</figcaption></figure>'
            + "<h3 class=h3s>Ceremonias Scrum</h3>"
            + tabla(["Ceremonia", "Cuándo", "Para qué sirve"], [list(c) for c in p["ceremonias"]])
            + '<h3 class=h3s>Kanban</h3><div class="kanban">'
            + "".join(f'<div class="col"><h3>{t} · {len(kb[k])}</h3>' + "".join(f'<div class="ticket"><b>{x}</b>{y}</div>' for x, y in kb[k]) + "</div>"
                      for k, t in (("backlog", "Por hacer"), ("curso", "En curso"), ("hecho", "Hecho")))
            + "</div>" + (f'<p class="note">{p["nota"]}</p>' if p.get("nota") else ""))
    desarrollo = tabla(["Etapa", "Entregable", "Decisión clave"], [list(d) for d in f["desarrollo"]])
    pruebas = tabla(["Prueba", "Qué evita", "Herramienta"], [list(x) for x in f["pruebas"]])
    pr = f["produccion"]
    produccion = ('<div class="cascada">' + "".join(f'<div class="etapa {c}"><span class="env">{env}</span><h4>{t}</h4><ul>'
                                                     + "".join(f"<li>{i}</li>" for i in items) + "</ul></div>" for env, c, t, items in pr["etapas"])
                  + f'</div><div class="rollback"><strong>Rollback automático, también en test:</strong> {pr["rollback"]}</div>'
                  + (f'<p class="note">{pr["log_intro"]}</p><pre class="log">{e(pr["log"])}</pre>' if pr.get("log") else ""))
    res = f["resultados"]
    resultados = ("<h3 class=h3s>KPIs: antes y después</h3>" + tabla(["Indicador", "Antes", "Después"], [list(k) for k in res["kpis"]])
                  + "<h3 class=h3s>OKRs</h3>" + tabla(["Objetivo", "Resultado clave", "Hoy", "Estado"],
                                                      [[o, kr, hoy, '<span class="ok">Cumplido</span>' if ok else '<span class="warn">En curso</span>']
                                                       for o, kr, hoy, ok in res["okrs"]])
                  + (f'<p class="note">{res["nota"]}</p>' if res.get("nota") else ""))
    riesgos = '<div class="qa">' + "".join(f"<details{' open' if i == 0 else ''}><summary>{q}</summary><p>{a_}</p></details>"
                                           for i, (q, a_) in enumerate(f["riesgos"])) + "</div>"
    reco = '<div class="grid">' + "".join(f'<div class="card"><span class="mono">Paso {i + 1}</span><h3>{t}</h3><p>{x}</p></div>'
                                          for i, (t, x) in enumerate(f["recomendaciones"])) + "</div>"
    concl = '<div class="grid">' + "".join(f'<div class="card"><h3>{t}</h3><p>{x}</p></div>' for t, x in f["conclusiones"]) + "</div>"
    stack = "".join(f'<h3 class=h3s>{capa}</h3><div class="tags">' + "".join(f"<span>{e(t)}</span>" for t in tags) + "</div>"
                    for capa, tags in f["stack"].items())
    s = f["subtitulos"]
    cuerpos = {"resumen": resumen, "problema": problema, "negocio": negocio, "solucion": solucion, "arquitectura": arq,
               "datos": datos, "plan": plan, "desarrollo": desarrollo, "pruebas": pruebas, "produccion": produccion,
               "resultados": resultados, "riesgos": riesgos, "recomendaciones": reco, "conclusiones": concl, "stack": stack}
    titulos = f.get("titulos", {})
    main = "".join(seccion(i, titulos.get(i, t), s.get(i, ""), cuerpos[i]) for i, t in SECCIONES)
    nav = "".join(f'<a href="#{i}">{t}</a>' for i, t in SECCIONES)
    tags = "".join(f"<span>{e(t)}</span>" for t in f["tags"])
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(f["titulo"])} · Luis Carrión</title>
<meta name="description" content="{e(f["descripcion"])}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="{base}assets/site.css">
<script src="{base}assets/site.js"></script>
</head>
<body>
<header class="hero">
  <div class="toolbar" role="group" aria-label="Tema"><button type="button" data-tema="light">Claro</button><button type="button" data-tema="dark">Oscuro</button><button type="button" data-tema="sistema">Sistema</button></div>
  <div class="wrap">
    <p class="kicker"><a href="{base}">← Portafolio</a> · <b>{e(f["kicker"])}</b></p>
    <h1>{e(f["titulo"])}</h1>
    <p class="lead">{f["lead"]}</p>
    <div class="tags">{tags}</div>
  </div>
</header>
<div class="toc-bar"><div class="wrap"><nav class="toc" aria-label="Secciones">{nav}</nav></div></div>
<main>
{main}</main>
<footer><div class="wrap"><a href="{base}">← Volver al portafolio</a> · {f["pie"]}</div></footer>
</body>
</html>
"""


if __name__ == "__main__":
    for slug in sys.argv[1:]:
        ficha = importlib.import_module(f"fichas.{slug}").FICHA
        destino = RAIZ / ficha["ruta"] / "index.html"
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(render(ficha), encoding="utf-8", newline="\n")
        print(f"{slug} -> {destino.relative_to(RAIZ).as_posix()}")
