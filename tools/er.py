"""Diagrama ER en SVG desde datos: PK resaltada, FK unida a su PK con linea y cardinalidad.
Linea continua = FK declarada; punteada = relacion logica (validada por join, no declarada)."""
from html import escape as e

FILA, CAB = 18, 28


class ER:
    def __init__(self, ancho, alto, aria):
        self.ancho, self.alto, self.aria, self.t, self.out = ancho, alto, aria, {}, []

    def tabla(self, nombre, x, y, cols, w=270, color="#2f6f9f"):
        """cols: lista de (columna, tipo, marca) con marca en {"PK", "FK", "PK FK", ""}."""
        h = CAB + FILA * len(cols) + 6
        self.t[nombre] = dict(x=x, y=y, w=w, filas={c[0]: i for i, c in enumerate(cols)})
        s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="var(--panel, #fff)" stroke="{color}" stroke-width="1.5"/>',
             f'<rect x="{x}" y="{y}" width="{w}" height="{CAB - 4}" rx="6" fill="{color}"/>',
             f'<text x="{x + 10}" y="{y + 17}" fill="#fff" font-weight="600">{e(nombre)}</text>']
        for i, (col, tipo, marca) in enumerate(cols):
            yy = y + CAB + FILA * i + 12
            if "PK" in marca:
                s.append(f'<rect x="{x + 1}" y="{yy - 12}" width="{w - 2}" height="{FILA}" fill="#d97706" fill-opacity=".16"/>')
            s.append(f'<text x="{x + 10}" y="{yy + 1}" font-weight="{600 if marca else 400}">{e(marca)}</text>' if marca else "")
            s.append(f'<text x="{x + 58}" y="{yy + 1}">{e(col)}</text><text x="{x + w - 10}" y="{yy + 1}" text-anchor="end" opacity=".7">{e(tipo)}</text>')
        self.out.append("".join(s))

    def _punto(self, nombre, col, lado):
        t = self.t[nombre]
        return (t["x"] + (t["w"] if lado == "der" else 0), t["y"] + CAB + FILA * t["filas"][col] + 7)

    def rel(self, origen, fk, destino, pk, card="N:1", lado_o="der", lado_d="izq", logica=True, via_x=None):
        """Une la FK de origen con la PK de destino. card se lee origen:destino."""
        (x1, y1), (x2, y2) = self._punto(origen, fk, lado_o), self._punto(destino, pk, lado_d)
        mx = via_x if via_x is not None else (x1 + x2) / 2
        dash = ' stroke-dasharray="6 4"' if logica else ""
        self.out.insert(0, f'<path d="M{x1},{y1} H{mx} V{y2} H{x2}" fill="none" stroke="currentColor" stroke-width="1.4"{dash}/>')
        a, b = card.split(":")
        d1, d2 = (6 if lado_o == "der" else -14), (-14 if lado_d == "izq" else 6)
        self.out.insert(1, f'<text x="{x1 + d1}" y="{y1 - 4}" font-weight="700" fill="#d97706">{a}</text>'
                        f'<text x="{x2 + d2}" y="{y2 - 4}" font-weight="700" fill="#d97706">{b}</text>')

    def svg(self):
        return (f'<svg viewBox="0 0 {self.ancho} {self.alto}" role="img" aria-label="{e(self.aria)}">'
                f'<g font-family="IBM Plex Mono, monospace" font-size="11" fill="currentColor">{"".join(self.out)}</g></svg>')
