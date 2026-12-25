"""Gantt en SVG a color: una barra por tarea coloreada por fase, rombos para los hitos y una columna por semana.
Las posiciones van en porcentaje y la letra en px: el calendario se adapta al ancho y la letra no cambia de tamaño."""
from html import escape as e

from trazo import CHICA, FUENTE, NORMAL, ancho as mide

FASES = {"Descubrimiento": 1, "Construcción": 2, "Pruebas": 3, "Producción": 4, "Operación": 5}   # número de color --cN
EN = {"Descubrimiento": "Discovery", "Construcción": "Build", "Pruebas": "Testing", "Producción": "Production",
      "Operación": "Operations", "Hito": "Milestone", "S": "W"}
ETIQUETAS, MINIMO = 250, 470   # px de la columna de nombres y ancho minimo del calendario


def gantt(semanas: int, tareas: list[tuple[str, str, float, float]], hitos: list[tuple[str, float]], aria: str,
          lang: str = "es") -> str:
    """tareas: (nombre, fase, semana_inicio desde 0, duracion en semanas); hitos: (nombre, semana). Las fases se escriben
    siempre en espanol (son la clave del color); lang="en" solo traduce la leyenda."""
    t = (lambda x: EN.get(x, x)) if lang == "en" else (lambda x: x)
    pct = lambda s: f"{100 * s / semanas:.2f}%"  # noqa: E731
    # Cada hito va en la primera fila donde no choca, medido en el ancho minimo; cerca del borde derecho se escribe hacia la izquierda.
    ocupado, colocados = [], []
    for nombre, semana in hitos:
        x, largo = MINIMO * semana / semanas, mide(nombre, CHICA) + 26
        izq = x + largo > MINIMO
        ini, fin = (x - largo, x + 10) if izq else (x - 10, x + largo)
        fila = next((i for i, f in enumerate(ocupado) if all(fin < a or ini > b for a, b in f)), len(ocupado))
        if fila == len(ocupado):
            ocupado.append([])
        ocupado[fila].append((ini, fin))
        colocados.append((nombre, semana, fila, izq))
    paso, cab = 34, 24 * len(ocupado) + 34
    alto = cab + paso * len(tareas) + 6
    base = f'font-family="{FUENTE}" font-size="{NORMAL}" fill="currentColor"'
    nombres = "".join(f'<text x="{ETIQUETAS - 12}" y="{cab + i * paso + 22}" text-anchor="end">{e(n)}</text>' for i, (n, *_) in enumerate(tareas))
    o = []
    for s in range(semanas):
        o.append(f'<rect x="{pct(s)}" y="{cab - 24}" width="{pct(1)}" height="{alto - cab + 24}" fill="currentColor" fill-opacity="{.06 if s % 2 else 0}"/>'
                 f'<text x="{pct(s + .5)}" y="{cab - 7}" text-anchor="middle" font-size="{CHICA}" opacity=".8">{t("S")}{s + 1}</text>')
    for i, (_, fase, ini, dur) in enumerate(tareas):
        o.append(f'<rect x="{pct(ini)}" y="{cab + i * paso + 6}" width="{pct(dur)}" height="{paso - 12}" rx="5" fill="var(--c{FASES[fase]})"/>')
    for nombre, semana, fila, izq in colocados:
        y = 14 + fila * 24
        o.append(f'<svg x="{pct(semana)}" overflow="visible" role="presentation"><path d="M0 {y + 8}V{alto}" stroke="currentColor" stroke-opacity=".55" stroke-dasharray="4 4"/>'
                 f'<path d="M0 {y - 7}l7 7l-7 7l-7 -7z" fill="var(--hito)"/>'
                 f'<text x="{-12 if izq else 12}" y="{y + 5}" text-anchor="{"end" if izq else "start"}" font-size="{CHICA}" font-weight="600">{e(nombre)}</text></svg>')
    leyenda = "".join(f'<span style="--c:var(--c{n})">{t(f)}</span>' for f, n in FASES.items()) + f'<span class="hito">{t("Hito")}</span>'
    return (f'<div class="gantt" style="grid-template-columns:{ETIQUETAS}px minmax({MINIMO}px,1fr)">'
            f'<svg style="--alto:{alto}px" aria-hidden="true"><g {base}>{nombres}</g></svg>'
            f'<svg style="--alto:{alto}px" role="img" aria-label="{e(aria)}"><g {base}>{"".join(o)}</g></svg></div>'
            f'<div class="lane-legend">{leyenda}</div>')
