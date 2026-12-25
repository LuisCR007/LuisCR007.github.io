"""Letra y color comunes de los diagramas. 1 unidad del SVG = 1 px, así la letra mide lo mismo que el texto de la página:
el diagrama no se encoge en pantallas angostas, se desplaza dentro de su marco. Los colores son variables de site.css
(una versión para tema claro y otra para oscuro)."""
import os
from html import escape

from i18n_diagramas import ES_EN

FUENTE = "IBM Plex Sans, sans-serif"
NORMAL, CHICA = 15, 13.5
COLOR = {"#3b7dd8": "var(--c1)", "#0b7a75": "var(--c2)", "#d9681a": "var(--c3)", "#7d5bbe": "var(--c4)", "#c0392b": "var(--c5)",
         "#7c8597": "var(--c6)", "#2f6f9f": "var(--c1)"}   # los scripts de cada proyecto siguen usando estos hex como nombre
HALO = 'paint-order="stroke" stroke="var(--panel)" stroke-width="5" stroke-linejoin="round"'   # etiqueta legible sobre una línea


def color(c: str) -> str:
    return COLOR.get(c, c)


def t(texto: str) -> str:
    """Traduce antes de medir y partir: en inglés las líneas no miden igual."""
    return ES_EN.get(texto, texto) if os.environ.get("DIAGRAMA_LANG") == "en" else texto


def ancho(texto: str, px: float = NORMAL) -> float:
    return len(texto) * px * .54   # promedio de IBM Plex Sans


def partir(texto: str, maximo: float, px: float = NORMAL) -> list[str]:
    """Reparte las palabras en líneas que no pasan de `maximo` px (una palabra sola no se corta)."""
    lineas = [""]
    for palabra in texto.split():
        junta = f"{lineas[-1]} {palabra}".strip()
        if lineas[-1] and ancho(junta, px) > maximo:
            lineas.append(palabra)
        else:
            lineas[-1] = junta
    return lineas


def texto(x: float, y: float, lineas: list[str], px: float = NORMAL, extra: str = "", ancla: str = "middle") -> str:
    """Bloque de líneas; `y` es la base de la primera."""
    return "".join(f'<text x="{x:.1f}" y="{y + i * px * 1.18:.1f}" text-anchor="{ancla}" font-size="{px}" {extra}>{escape(l)}</text>'
                   for i, l in enumerate(lineas))


def marco(w: float, h: float, aria: str, cuerpo: str) -> str:
    return (f'<svg viewBox="0 0 {w:.0f} {h:.0f}" style="min-width:{w:.0f}px" role="img" aria-label="{escape(aria)}">'
            '<defs><marker id="fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
            '<path d="M0 0L10 5L0 10z" fill="currentColor"/></marker></defs>'
            f'<g font-family="{FUENTE}" font-size="{NORMAL}" fill="currentColor">{cuerpo}</g></svg>')
