"""Mini generador BPMN 2.0 en SVG: pool con carriles de color, tareas, subprocesos colapsados, compuertas y eventos."""
from html import escape as e

class D:
    def __init__(s, w, h, aria, pool):
        s.w, s.h, s.o = w, h, []
        s.aria, s.pool = aria, pool
    def lane(s, y, h, nombre, rol, color):
        s.o.append(f'<rect x="40" y="{y}" width="{s.w-50}" height="{h}" fill="{color}" fill-opacity=".09" stroke="currentColor" stroke-opacity=".5"/>'
                   f'<rect x="40" y="{y}" width="120" height="{h}" fill="{color}" fill-opacity=".22" stroke="currentColor" stroke-opacity=".5"/>'
                   f'<text x="100" y="{y+h/2-4}" text-anchor="middle" font-weight="600">{e(nombre)}</text>'
                   f'<text x="100" y="{y+h/2+12}" text-anchor="middle" font-size="10" opacity=".8">{e(rol)}</text>')
    def tarea(s, cx, cy, lineas, w=130, sub=False, usuario=False, servicio=False):
        x, y = cx - w/2, cy - 25
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="50" rx="10" fill="var(--panel)" stroke="currentColor"/>')
        tx = cx + (7 if (usuario or servicio) else 0)
        for i, l in enumerate(lineas):
            s.o.append(f'<text x="{tx}" y="{cy-3+i*14-(len(lineas)-1)*7}" text-anchor="middle">{e(l)}</text>')
        if sub:
            s.o.append(f'<rect x="{cx-7}" y="{y+36}" width="14" height="12" fill="none" stroke="currentColor"/><path d="M{cx-4} {y+42}H{cx+4}M{cx} {y+38}V{y+46}" stroke="currentColor"/>')
        if usuario:
            s.o.append(f'<circle cx="{x+11}" cy="{y+10}" r="3.5" fill="none" stroke="currentColor"/><path d="M{x+5} {y+20}q6 -8 12 0" fill="none" stroke="currentColor"/>')
        if servicio:
            s.o.append(f'<circle cx="{x+11}" cy="{y+11}" r="5" fill="none" stroke="currentColor" stroke-dasharray="2 2"/><circle cx="{x+11}" cy="{y+11}" r="2" fill="currentColor"/>')
    def xor(s, cx, cy, pregunta, dx=0, dy=-30):
        s.o.append(f'<path d="M{cx} {cy-22}L{cx+22} {cy}L{cx} {cy+22}L{cx-22} {cy}Z" fill="var(--panel)" stroke="currentColor"/>'
                   f'<path d="M{cx-7} {cy-7}L{cx+7} {cy+7}M{cx+7} {cy-7}L{cx-7} {cy+7}" stroke="currentColor" stroke-width="2"/>'
                   f'<text x="{cx+dx}" y="{cy+dy}" text-anchor="middle" font-size="11" font-style="italic">{e(pregunta)}</text>')
    def evento(s, cx, cy, tipo, etiqueta, ly=30):
        borde = {"inicio": 1.5, "fin": 4}.get(tipo, 1.5)
        color = "#dc2626" if tipo == "fin" else "#16a34a"   # inicio verde, fin rojo
        s.o.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="var(--panel)" stroke="{color}" stroke-width="{borde}"/>')
        if tipo == "temporizador":
            s.o.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="none" stroke="currentColor"/><path d="M{cx} {cy-7}V{cy}H{cx+5}" fill="none" stroke="currentColor"/>')
        if tipo == "mensaje":
            s.o.append(f'<rect x="{cx-8}" y="{cy-5}" width="16" height="11" fill="none" stroke="currentColor"/><path d="M{cx-8} {cy-5}L{cx} {cy+1}L{cx+8} {cy-5}" fill="none" stroke="currentColor"/>')
        s.o.append(f'<text x="{cx}" y="{cy+ly}" text-anchor="middle" font-size="11">{e(etiqueta)}</text>')
    def flecha(s, d, etiqueta="", lx=0, ly=0):
        s.o.append(f'<path d="{d}" fill="none" stroke="currentColor" marker-end="url(#fl)"/>')
        if etiqueta:
            s.o.append(f'<text x="{lx}" y="{ly}" font-size="11" font-weight="600">{e(etiqueta)}</text>')
    def svg(s):
        cab = (f'<svg viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{e(s.aria)}"><defs><marker id="fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>'
               f'<g font-family="IBM Plex Sans, sans-serif" font-size="12" fill="currentColor">'
               f'<rect x="10" y="10" width="{s.w-20}" height="{s.h-20}" fill="none" stroke="currentColor"/>'
               f'<text transform="translate(28 {s.h/2}) rotate(-90)" text-anchor="middle" font-weight="600">{e(s.pool)}</text>')
        return cab + "".join(s.o) + "</g></svg>"
