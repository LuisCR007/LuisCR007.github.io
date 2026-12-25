"""Arquitectura en SVG a color por capas: una columna por capa (con su color), piezas apiladas y flechas con etiqueta.
Cada flecha dice QUE viaja (datos, modelo, orden), no solo que dos cajas se conectan."""
from collections import Counter

from trazo import CHICA, HALO, NORMAL, marco, partir, texto

PALETA = [f"var(--c{i})" for i in (1, 2, 4, 3, 5, 6)]


def arquitectura(capas: list[tuple[str, list[tuple[str, str]]]], flechas: list[tuple[str, str, str]], aria: str) -> str:
    """capas: [(nombre_capa, [(pieza, tecnologia), ...])]; flechas: [(pieza_origen, pieza_destino, etiqueta)]."""
    w, sep, cab, gap, alto_pieza = 194, 90, 48, 36, 82   # entre caja y caja quedan sep + 20 px para la etiqueta
    n = len(capas)
    if n <= 4:
        w, sep = 216, 112
    ancho = 20 + n * w + (n - 1) * sep
    filas = max(len(p) for _, p in capas)
    alto = cab + 20 + filas * (alto_pieza + gap) - gap + 24
    pos, o, etiquetas = {}, [], []
    for i, (capa, piezas) in enumerate(capas):
        x = 10 + i * (w + sep)
        c = PALETA[i % len(PALETA)]
        o.append(f'<rect x="{x}" y="10" width="{w}" height="{alto - 20}" rx="12" fill="{c}" fill-opacity=".08" stroke="{c}" stroke-opacity=".6"/>'
                 f'<rect x="{x}" y="10" width="{w}" height="{cab - 10}" rx="12" fill="{c}"/>'
                 + texto(x + w / 2, cab - 13, [capa], extra='style="fill:var(--sobre)" font-weight="600"'))
        for j, (pieza, tec) in enumerate(piezas):
            y = cab + 20 + j * (alto_pieza + gap)
            pos[pieza] = (x, y)
            a, b = partir(pieza, w - 34), partir(tec, w - 30, CHICA)
            y0 = y + alto_pieza / 2 - (len(a) * NORMAL + len(b) * CHICA) * 1.18 / 2 + NORMAL - 2
            o.append(f'<rect x="{x + 10}" y="{y}" width="{w - 20}" height="{alto_pieza}" rx="9" fill="var(--panel)" stroke="{c}" stroke-width="1.8"/>'
                     + texto(x + w / 2, y0, a, extra='font-weight="600"') + texto(x + w / 2, y0 + len(a) * NORMAL * 1.18 + 1, b, CHICA, 'opacity=".85"'))
    entradas = Counter(b for _, b, _ in flechas)
    linea = '<path d="{}" stroke="currentColor" stroke-width="1.4" fill="none" marker-end="url(#fl)"/>'
    for a, b, etiqueta in flechas:
        (xa, ya), (xb, yb) = pos[a], pos[b]
        if xa == xb:            # misma capa: vertical
            cx = xa + w / 2
            y1, y2 = (ya + alto_pieza, yb) if yb > ya else (ya, yb + alto_pieza)
            o.append(linea.format(f"M{cx} {y1}V{y2}"))
            etiquetas.append(texto(cx + 9, (y1 + y2) / 2 + 5, [etiqueta], CHICA, f'font-style="italic" {HALO}', "start"))
            continue
        x1, x2 = (xa + w - 10, xb + 10) if xb > xa else (xa + 10, xb + w - 10)
        y1, y2 = ya + alto_pieza / 2, yb + alto_pieza / 2
        mx = (x1 + x2) / 2 if abs(xb - xa) <= w + sep else x1 + (sep + 20) / 2
        o.append(linea.format(f"M{x1} {y1}H{mx}V{y2}H{x2}"))
        # Si varias flechas llegan a la misma pieza, la etiqueta va junto al origen; si no, junto al destino.
        y = y1 if entradas[b] > 1 else y2
        l, medio = partir(etiqueta, sep, CHICA), (sep + 20) / 2 * (1 if xb > xa else -1)
        etiquetas.append(texto(x1 + medio if y == y1 else x2 - medio, y - 7 - (len(l) - 1) * CHICA * 1.18, l, CHICA, f'font-style="italic" {HALO}'))
    return marco(ancho, alto, aria, "".join(o + etiquetas))
