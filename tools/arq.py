"""Arquitectura en SVG a color por capas: una columna por capa (con su color), piezas apiladas y flechas con etiqueta.
Cada flecha dice QUE viaja (datos, modelo, orden), no solo que dos cajas se conectan."""
from collections import Counter
from html import escape as e

PALETA = ["#3b7dd8", "#0b7a75", "#7d5bbe", "#d9681a", "#c0392b", "#2f6f9f"]


def arquitectura(capas: list[tuple[str, list[tuple[str, str]]]], flechas: list[tuple[str, str, str]], aria: str,
                 ancho: int = 1240) -> str:
    """capas: [(nombre_capa, [(pieza, tecnologia), ...])]; flechas: [(pieza_origen, pieza_destino, etiqueta)]."""
    n = len(capas)
    sep = 40
    w = (ancho - 40 - sep * (n - 1)) / n
    alto_pieza, gap, cab = 64, 22, 46
    filas = max(len(p) for _, p in capas)
    alto = cab + 20 + filas * (alto_pieza + gap) + 10
    pos = {}
    o = [f'<svg viewBox="0 0 {ancho} {alto}" role="img" aria-label="{e(aria)}">',
         '<defs><marker id="fa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         '<path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>',
         '<g font-family="IBM Plex Sans, sans-serif" font-size="12" fill="currentColor">']
    for i, (capa, piezas) in enumerate(capas):
        x = 20 + i * (w + sep)
        color = PALETA[i % len(PALETA)]
        o.append(f'<rect x="{x:.1f}" y="10" width="{w:.1f}" height="{alto - 20}" rx="12" fill="{color}" fill-opacity=".07" '
                 f'stroke="{color}" stroke-opacity=".5"/><rect x="{x:.1f}" y="10" width="{w:.1f}" height="{cab - 10}" rx="12" '
                 f'fill="{color}"/><text x="{x + w / 2:.1f}" y="{cab - 8}" text-anchor="middle" fill="#fff" font-weight="600" '
                 f'font-size="13">{e(capa)}</text>')
        for j, (pieza, tec) in enumerate(piezas):
            y = cab + 20 + j * (alto_pieza + gap)
            pos[pieza] = (x, y, w)
            o.append(f'<rect x="{x + 12:.1f}" y="{y}" width="{w - 24:.1f}" height="{alto_pieza}" rx="9" fill="var(--panel, #fff)" '
                     f'stroke="{color}" stroke-width="1.6"/><text x="{x + w / 2:.1f}" y="{y + 27}" text-anchor="middle" '
                     f'font-weight="600">{e(pieza)}</text><text x="{x + w / 2:.1f}" y="{y + 46}" text-anchor="middle" '
                     f'font-size="11" opacity=".75">{e(tec)}</text>')
    entradas = Counter(b for _, b, _ in flechas)
    salidas = Counter(a for a, _, _ in flechas)
    for a, b, etiqueta in flechas:
        xa, ya, wa = pos[a]
        xb, yb, wb = pos[b]
        if xb > xa:      # hacia la derecha
            x1, x2 = xa + wa - 12, xb + 12
        elif xb < xa:    # hacia la izquierda (retroalimentacion)
            x1, x2 = xa + 12, xb + wb - 12
        else:            # misma capa: vertical
            cx = xa + wa / 2
            y1, y2 = (ya + alto_pieza, yb) if yb > ya else (ya, yb + alto_pieza)
            o.append(f'<path d="M{cx:.1f} {y1}V{y2}" stroke="currentColor" fill="none" marker-end="url(#fa)"/>'
                     f'<text x="{cx + 8:.1f}" y="{(y1 + y2) / 2 + 4:.1f}" font-size="11" font-style="italic">{e(etiqueta)}</text>')
            continue
        y1, y2 = ya + alto_pieza / 2, yb + alto_pieza / 2
        mx = (x1 + x2) / 2
        # Con varias flechas que llegan a (o salen de) una misma pieza, cada etiqueta va junto a su extremo propio.
        if y1 != y2 and entradas[b] > 1:
            tx, ty, ancla = mx - 4, y1 - 6, "end"
        elif y1 != y2 and salidas[a] > 1:
            tx, ty, ancla = mx + 4, y2 - 6, "start"
        else:
            tx, ty, ancla = mx, min(y1, y2) - 6, "middle"
        o.append(f'<path d="M{x1:.1f} {y1}H{mx:.1f}V{y2}H{x2:.1f}" stroke="currentColor" fill="none" marker-end="url(#fa)"/>'
                 f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{ancla}" font-size="11" font-style="italic">{e(etiqueta)}</text>')
    return "".join(o) + "</g></svg>"
