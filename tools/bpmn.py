"""Mini generador BPMN 2.0 en SVG: pool con carriles de color, tareas, subprocesos colapsados, compuertas y eventos."""
from trazo import CHICA, HALO, NORMAL, ancho, color, marco, partir, t, texto


class D:
    def __init__(s, w, h, aria, pool):
        s.w, s.h, s.o, s.etiquetas = w, h, [], []   # las etiquetas se dibujan al final: ninguna flecha las tapa
        s.aria, s.pool = aria, pool
    def lane(s, y, h, nombre, rol, col):
        c = color(col)
        n, r = partir(t(nombre), 112), partir(t(rol), 114, CHICA)
        y0 = y + h/2 - (len(n)*NORMAL + len(r)*CHICA)*1.18/2 + NORMAL
        s.o.append(f'<rect x="40" y="{y}" width="{s.w-50}" height="{h}" fill="{c}" fill-opacity=".08" stroke="{c}" stroke-opacity=".55"/>'
                   f'<rect x="40" y="{y}" width="120" height="{h}" fill="{c}" fill-opacity=".24" stroke="{c}" stroke-opacity=".55"/>'
                   + texto(100, y0, n, extra='font-weight="600"') + texto(100, y0 + len(n)*NORMAL*1.18 + 1, r, CHICA))
    def tarea(s, cx, cy, lineas, w=130, sub=False, usuario=False, servicio=False):
        icono = usuario or servicio
        lineas = [t(l) for l in lineas]
        x, y = cx - w/2, cy - 27
        libre = w - (30 if icono else 12)
        px = max(12.5, min(NORMAL, NORMAL * libre / max(ancho(l) for l in lineas)))   # solo la línea larga baja un poco
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="54" rx="10" fill="var(--panel)" stroke="currentColor" stroke-width="1.3"/>'
                   + texto(cx + (9 if icono else 0), cy + 5 - (len(lineas)-1)*px*.59 - (4 if sub else 0), lineas, px))
        if sub:
            s.o.append(f'<path d="M{cx-4} {y+48}H{cx+4}M{cx} {y+44}V{y+52}" stroke="currentColor"/>')
        if usuario:
            s.o.append(f'<circle cx="{x+12}" cy="{y+11}" r="4" fill="none" stroke="currentColor"/><path d="M{x+5} {y+23}q7 -9 14 0" fill="none" stroke="currentColor"/>')
        if servicio:
            s.o.append(f'<circle cx="{x+12}" cy="{y+12}" r="6" fill="none" stroke="currentColor" stroke-dasharray="2 2"/><circle cx="{x+12}" cy="{y+12}" r="2.4" fill="currentColor"/>')
    def xor(s, cx, cy, pregunta, dx=0, dy=-30):
        l = partir(t(pregunta), 125, CHICA)
        s.o.append(f'<path d="M{cx} {cy-22}L{cx+22} {cy}L{cx} {cy+22}L{cx-22} {cy}Z" fill="var(--panel)" stroke="var(--c3)" stroke-width="2"/>'
                   f'<path d="M{cx-7} {cy-7}L{cx+7} {cy+7}M{cx+7} {cy-7}L{cx-7} {cy+7}" stroke="currentColor" stroke-width="2"/>')
        s.etiquetas.append(texto(cx+dx, cy+dy - ((len(l)-1)*CHICA*1.18 if dy < 0 else 0), l, CHICA, f'font-style="italic" {HALO}'))
    def evento(s, cx, cy, tipo, etiqueta, ly=30):
        c = "var(--bad)" if tipo == "fin" else "var(--ok)"   # inicio verde, fin rojo
        s.o.append(f'<circle cx="{cx}" cy="{cy}" r="16" fill="var(--panel)" stroke="{c}" stroke-width="{4 if tipo == "fin" else 2}"/>')
        if tipo == "temporizador":
            s.o.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="none" stroke="currentColor"/><path d="M{cx} {cy-7}V{cy}H{cx+5}" fill="none" stroke="currentColor"/>')
        if tipo == "mensaje":
            s.o.append(f'<rect x="{cx-8}" y="{cy-5}" width="16" height="11" fill="none" stroke="currentColor"/><path d="M{cx-8} {cy-5}L{cx} {cy+1}L{cx+8} {cy-5}" fill="none" stroke="currentColor"/>')
        l = partir(t(etiqueta), 100, CHICA)
        if cy + ly + 18*len(l) > s.h - 8:   # pegado al borde inferior: una sola linea
            l = [t(etiqueta)]
        mitad = max(ancho(x, CHICA) for x in l)/2
        s.etiquetas.append(texto(min(max(cx, 164 + mitad), s.w - 16 - mitad), cy + (ly + 2 if ly > 0 else ly - (len(l)-1)*CHICA*1.18), l, CHICA, HALO))
    def flecha(s, d, etiqueta="", lx=0, ly=0):
        s.o.append(f'<path d="{d}" fill="none" stroke="currentColor" stroke-width="1.3" marker-end="url(#fl)"/>')
        if etiqueta:
            s.etiquetas.append(texto(lx, ly, [t(etiqueta)], CHICA, f'font-weight="600" {HALO}', "start"))
    def svg(s):
        return marco(s.w, s.h, s.aria, f'<rect x="10" y="10" width="{s.w-20}" height="{s.h-20}" fill="none" stroke="currentColor" stroke-opacity=".6"/>'
                     f'<text transform="translate(30 {s.h/2}) rotate(-90)" text-anchor="middle" font-weight="600">{t(s.pool)}</text>'
                     + "".join(s.o + s.etiquetas))
