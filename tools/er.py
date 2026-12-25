"""Diagrama ER en SVG desde datos: PK resaltada, FK unida a su PK con linea y cardinalidad.
Linea continua = FK declarada; punteada = relacion logica (validada por join, no declarada).
Los scripts dan coordenadas en una rejilla de filas de 18; aqui se estiran para que entre la letra de la pagina."""
from html import escape as e

from trazo import CHICA, HALO, color, marco, t

FILA, CAB, KX, KY = 24, 38, 1.1, 24 / 18


class ER:
    def __init__(self, ancho, alto, aria):
        self.ancho, self.alto, self.aria, self.t, self.out, self.card = ancho, alto, aria, {}, [], []

    def tabla(self, nombre, x, y, cols, w=270, color_="#2f6f9f"):
        """cols: lista de (columna, tipo, marca) con marca en {"PK", "FK", "PK FK", ""}."""
        x, y, w, c = x * KX, y * KY, w * KX, color(color_)
        h = CAB + FILA * len(cols) + 4
        self.t[nombre] = dict(x=x, y=y, w=w, filas={col[0]: i for i, col in enumerate(cols)})
        s = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" rx="7" fill="var(--panel)" stroke="{c}" stroke-width="1.6"/>'
             f'<path d="M{x:.1f} {y + 30:.1f}v-23q0 -7 7 -7h{w - 14:.1f}q7 0 7 7v23z" fill="{c}"/>'
             f'<text x="{x + 10:.1f}" y="{y + 20:.1f}" fill="var(--sobre)" font-weight="600">{e(t(nombre))}</text>']
        for i, (col, tipo, marca) in enumerate(cols):
            yy = y + CAB + FILA * i
            if "PK" in marca:
                s.append(f'<rect x="{x + 1:.1f}" y="{yy - 1:.1f}" width="{w - 2:.1f}" height="{FILA}" fill="var(--c3)" fill-opacity=".18"/>')
            s.append(f'<text x="{x + 8:.1f}" y="{yy + 16:.1f}" font-size="12.5" font-weight="600">{e(marca)}</text>' if marca else "")
            s.append(f'<text x="{x + 54:.1f}" y="{yy + 16:.1f}">{e(col)}</text>'
                     f'<text x="{x + w - 8:.1f}" y="{yy + 16:.1f}" text-anchor="end" font-size="12.5" opacity=".75">{e(t(tipo))}</text>')
        self.out.append("".join(s))

    def _punto(self, nombre, col, lado):
        tb = self.t[nombre]
        return (tb["x"] + (tb["w"] if lado == "der" else 0), tb["y"] + CAB + FILA * tb["filas"][col] + FILA / 2)

    def rel(self, origen, fk, destino, pk, card="N:1", lado_o="der", lado_d="izq", logica=True, via_x=None):
        """Une la FK de origen con la PK de destino. card se lee origen:destino."""
        (x1, y1), (x2, y2) = self._punto(origen, fk, lado_o), self._punto(destino, pk, lado_d)
        mx = via_x * KX if via_x is not None else (x1 + x2) / 2
        dash = ' stroke-dasharray="6 4"' if logica else ""
        self.out.insert(0, f'<path d="M{x1:.1f},{y1:.1f} H{mx:.1f} V{y2:.1f} H{x2:.1f}" fill="none" stroke="currentColor" stroke-width="1.5"{dash}/>')
        for x, y, lado, n in ((x1, y1, lado_o, card.split(":")[0]), (x2, y2, lado_d, card.split(":")[1])):
            pos = f'x="{x + 5:.1f}"' if lado == "der" else f'x="{x - 5:.1f}" text-anchor="end"'
            self.card.append(f'<text {pos} y="{y - 4:.1f}" font-size="{CHICA}" font-weight="700" {HALO} style="fill:var(--c3)">{n}</text>')

    def svg(self):
        return marco(self.ancho * KX, self.alto * KY, self.aria, "".join(self.out + self.card))
