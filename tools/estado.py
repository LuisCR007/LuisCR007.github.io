"""Dos vistas de la pagina de la fabrica: el semaforo de cada proyecto (lo llena el workflow `estado`) y las 4 metricas DORA (tools/dora.json).
PAUSA: proyectos apagados a proposito; al volver, vaciarla, sumar su URL en .github/workflows/estado.yml y regenerar las fichas."""
import json
from datetime import date, timedelta
from pathlib import Path

from trazo import marco, texto

PAUSA = {"retail", "vision", "agentes", "salud"}   # Google Cloud llego a su tope de gasto de diciembre
PROYECTOS = [("retail", "Tienda en línea", "Online store"), ("streaming", "Tendencias de música", "Music trends"), ("vision", "Inspección vial", "Road inspection"),
             ("agentes", "Back office con agentes", "Back office with agents"), ("lakehouse", "Retención estudiantil", "Student retention"),
             ("salud", "Tamizaje de salud", "Health screening"), ("pagina", "Esta página", "This site")]
GUION = """<script>
(async function () {
  var api = "https://api.github.com/repos/LuisCR007/LuisCR007.github.io/actions/", lista = document.getElementById("semaforo"), nota = document.getElementById("semaforo-nota");
  try {
    var pedir = async function (u) { var r = await fetch(u); if (!r.ok) throw Error(r.status); return r.json(); };
    var corrida = (await pedir(api + "workflows/estado.yml/runs?status=completed&per_page=1")).workflow_runs[0];
    var viejo = Date.now() - new Date(corrida.updated_at) > 864e5;
    (await pedir(api + "runs/" + corrida.id + "/jobs")).jobs.forEach(function (j) {
      var s = lista.querySelector('[data-id="' + j.name + '"] span');
      if (!s || viejo) return;
      var bien = j.conclusion === "success"; s.className = bien ? "ok" : "bad"; s.textContent = (bien ? "● " : "▲ ") + lista.dataset[bien ? "bien" : "mal"];
    });
    nota.textContent = (viejo ? lista.dataset.viejo : lista.dataset.revisado) + " " + new Date(corrida.updated_at).toLocaleString(document.documentElement.lang);
  } catch (e) { nota.textContent = lista.dataset.nada; }
})();
</script>"""


def semaforo(en: bool) -> str:
    t = lambda es, ing: ing if en else es
    filas = "".join(f'<tr data-id="{i}"><td>{b if en else a}</td><td><span class="warn">{t("■ En pausa hasta el 1 de enero", "■ Paused until January 1") if i in PAUSA else t("○ Sin dato reciente", "○ No recent data")}</span></td></tr>'
                    for i, a, b in PROYECTOS)
    return (f'<h3 class=h3s id="estado">{t("Estado de cada proyecto", "Status of each project")}</h3><p>{t("Cada seis horas un robot visita los servicios como lo haría una persona.", "Every six hours a robot visits the services the way a person would.")}'
            + (t(" Los de Google Cloud están en pausa: el tope de gasto del mes los apagó, como estaba previsto.", " Those on Google Cloud are paused: the monthly spending cap switched them off, as designed.") if PAUSA else "")
            + f'</p><div class="table-wrap"><table id="semaforo" data-bien="{t("Responde", "Responding")}" data-mal="{t("No responde", "Not responding")}" data-revisado="{t("Última revisión:", "Last check:")}" '
              f'data-viejo="{t("La última revisión tiene más de un día:", "The last check is more than a day old:")}" data-nada="{t("Ahora no se pudo leer la última revisión.", "The last check could not be read right now.")}">'
              f'<thead><tr><th>{t("Proyecto", "Project")}</th><th>{t("Estado", "Status")}</th></tr></thead><tbody>{filas}</tbody></table></div><p class="sub" id="semaforo-nota" role="status"></p>{GUION}')


def dora(en: bool) -> str:
    t = lambda es, ing: ing if en else es
    d = json.loads((Path(__file__).parent / "dora.json").read_text(encoding="utf-8"))
    ini, fin = date.fromisoformat(d["desde"]), date.fromisoformat(d["hasta"])
    dias = [ini + timedelta(n) for n in range((fin - ini).days + 1)]
    paso, alto, base = 62, 12, 175   # px por dia, px por cambio
    cuerpo = f'<path d="M20 {base}H{20 + paso * len(dias)}" stroke="var(--line)"/>'
    for n, dia in enumerate(dias):
        bien, mal = d["dias"].get(dia.isoformat(), [0, 0])
        x, y = 20 + paso * n + paso / 2, base
        for cuantos, color, que in ((bien, "var(--c1)", t("llegaron a producción", "reached production")), (mal, "var(--c3)", t("frenados", "stopped"))):
            if cuantos:
                y -= cuantos * alto
                cuerpo += f'<rect x="{x - 12}" y="{y}" width="24" height="{cuantos * alto - 2}" rx="3" fill="{color}"><title>{dia.day}: {cuantos} {que}</title></rect>' + texto(x + 18, y + cuantos * alto / 2 + 4, [str(cuantos)], ancla="start")
        cuerpo += texto(x, base + 22, [t(f"{dia.day} dic", f"Dec {dia.day}")])
    grafico = marco(40 + paso * len(dias), base + 34, t("Cambios por día: los que llegaron a producción y los que el pipeline frenó", "Changes per day: those that reached production and those the pipeline stopped"), cuerpo)
    grafico = grafico.replace('style="', f'style="max-width:{40 + paso * len(dias)}px;', 1)   # sin esto la letra crece con la pantalla
    clave = lambda c, que: f'<span style="display:inline-block;width:12px;height:12px;border-radius:3px;background:var({c});margin-right:6px"></span>{que}'
    tasa = lambda v: f'{100 * v["frenados"] / (v["pasaron"] + v["frenados"]):.0f}{"" if en else " "}%'
    a, b = d["inicio"], d["ahora"]
    filas = [(t("Entregas que llegaron a producción", "Deliveries that reached production"), a["pasaron"], b["pasaron"]),
             (t("Del commit a producción (mediana)", "From commit to production (median)"), f'{a["entrega_min"]} min', f'{b["entrega_min"]} min'),
             (t("Cambios que fallaron y el pipeline frenó", "Changes that failed and the pipeline stopped"), tasa(a), tasa(b)),
             (t("Tiempo hasta volver a verde (mediana)", "Time to get back to green (median)"), f'{a["recuperacion_min"]} min', f'{b["recuperacion_min"]} min')]
    return (f'<h3 class=h3s id="dora">{t("Las 4 métricas DORA", "The 4 DORA metrics")}</h3><p>{t("DORA mide qué tan rápido y qué tan seguro se entrega software. Al inicio fallaba más de la mitad de los cambios; ahora, uno de cada diez.", "DORA measures how fast and how safely software is delivered. At first more than half of the changes failed; now, one in ten does.")}</p>'
            f'<figure>{grafico}<figcaption>{clave("--c1", t("Llegó a producción", "Reached production"))} &nbsp; {clave("--c3", t("El pipeline lo frenó antes de producción", "The pipeline stopped it before production"))}</figcaption></figure>'
            f'<div class="table-wrap"><table><thead><tr><th>{t("Métrica", "Metric")}</th><th>{t("20 y 21 de diciembre", "December 20 and 21")}</th><th>{t("22 al 27 de diciembre", "December 22 to 27")}</th></tr></thead><tbody>'
            + "".join(f"<tr><td>{x}</td><td>{y}</td><td>{z}</td></tr>" for x, y, z in filas)
            + f'</tbody></table></div><p class="sub">{t("Historial real de los pipelines que despliegan cuatro de los casos. Hasta el 25 de diciembre, producción era un clúster temporal; desde el 26, la nube. Son pocos días: cuando haya más historia se verá mes a mes. No cuenta los intentos que GitHub no arrancó por facturación.", "Real history of the pipelines that deploy four of the cases. Until December 25, production was a temporary cluster; since the 26th, the cloud. It covers only a few days: with more history it will show month by month. It leaves out attempts GitHub did not start because of billing.")}</p>')
