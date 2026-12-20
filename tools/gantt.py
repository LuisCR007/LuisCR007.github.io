"""Gantt en SVG a color: una barra por tarea coloreada por fase, rombos para los hitos y una columna por semana."""
from html import escape as e

FASES = {"Descubrimiento": "#3b7dd8", "Construcción": "#0b7a75", "Pruebas": "#d9681a",
         "Producción": "#7d5bbe", "Operación": "#c0392b"}


def gantt(semanas: int, tareas: list[tuple[str, str, float, float]], hitos: list[tuple[str, float]], aria: str) -> str:
    """tareas: (nombre, fase, semana_inicio desde 0, duracion en semanas); hitos: (nombre, semana)."""
    izq, ancho, fila, cab = 250, 1240, 30, 70
    col = (ancho - izq - 20) / semanas
    alto = cab + fila * len(tareas) + 50
    o = [f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{e(aria)}">',
         '<g font-family="IBM Plex Sans, sans-serif" font-size="12" fill="currentColor">']
    for s in range(semanas):   # columnas por semana
        x = izq + s * col
        o.append(f'<rect x="{x:.1f}" y="{cab - 22}" width="{col:.1f}" height="{alto - cab - 28}" fill="currentColor" '
                 f'fill-opacity="{.04 if s % 2 else .0}"/><text x="{x + col / 2:.1f}" y="{cab - 8}" text-anchor="middle" '
                 f'font-size="11" opacity=".7">S{s + 1}</text>')
    for nombre, semana in hitos:   # hitos arriba, con linea punteada hacia abajo
        x = izq + semana * col
        o.append(f'<path d="M{x:.1f} {cab - 50}l7 7l-7 7l-7 -7z" fill="#d97706"/>'
                 f'<line x1="{x:.1f}" y1="{cab - 36}" x2="{x:.1f}" y2="{alto - 30}" stroke="#d97706" stroke-dasharray="4 4"/>'
                 f'<text x="{x + 10:.1f}" y="{cab - 39}" font-size="11" font-weight="600">{e(nombre)}</text>')
    for i, (nombre, fase, ini, dur) in enumerate(tareas):
        y = cab + i * fila
        o.append(f'<text x="{izq - 12}" y="{y + 19}" text-anchor="end">{e(nombre)}</text>'
                 f'<rect x="{izq + ini * col + 2:.1f}" y="{y + 6}" width="{max(dur * col - 4, 6):.1f}" height="{fila - 12}" rx="5" '
                 f'fill="{FASES[fase]}"/>')
    x = izq
    for fase, color in FASES.items():   # leyenda
        o.append(f'<rect x="{x}" y="{alto - 22}" width="12" height="12" rx="3" fill="{color}"/>'
                 f'<text x="{x + 18}" y="{alto - 12}" font-size="11">{e(fase)}</text>')
        x += 30 + 7 * len(fase)
    o.append(f'<path d="M{x + 6} {alto - 22}l6 6l-6 6l-6 -6z" fill="#d97706"/><text x="{x + 18}" y="{alto - 12}" font-size="11">Hito</text>')
    return "".join(o) + "</g></svg>"
