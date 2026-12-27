"""Compuerta antes de publicar: secciones obligatorias en cada caso de negocio y nada privado en ninguna pagina.
Uso: python tools/check_fichas.py   (exit 1 si algo falla)"""
import re
import sys
from pathlib import Path

from estado import PAUSA, PROYECTOS

RAIZ = Path(__file__).resolve().parent.parent
SECCIONES = ["resumen", "problema", "negocio", "solucion", "arquitectura", "datos", "plan", "desarrollo", "pruebas", "produccion",
             "resultados", "riesgos", "recomendaciones", "conclusiones", "stack"]   # orden del skill portfolio-case-standard
# .prohibidas (regex, ignorado por git): este repo es publico, los nombres no pueden estar aqui. Sin el archivo, falla.
PROHIBIDO = re.compile((RAIZ / ".prohibidas").read_text(encoding="utf-8").strip() + r"|github\.com/LuisCR007/(?!LuisCR007\.github\.io|retail-ai-platform\b)", re.I)

errores = []
vigilados = set(re.findall(r"\{id: (\w+),", (RAIZ / ".github/workflows/estado.yml").read_text(encoding="utf-8")))
if vigilados != {i for i, _, _ in PROYECTOS} - PAUSA:
    errores.append(f"estado.yml vigila {sorted(vigilados)}: no coincide con los proyectos sin pausa de tools/estado.py")
for html in sorted(RAIZ.glob("**/*.html")):
    if "juego" in html.parts:
        continue
    texto = html.read_text(encoding="utf-8")
    rel = html.relative_to(RAIZ).as_posix()
    for m in PROHIBIDO.finditer(texto):
        errores.append(f"{rel}: texto privado o prohibido '{m.group(0)}'")
    if rel.removeprefix("en/").startswith("proyectos/") and 'http-equiv="refresh"' not in texto:
        ids = re.findall(r'<section id="([^"]+)"', texto)
        faltan = [s for s in SECCIONES if s not in ids]
        if faltan:
            errores.append(f"{rel}: faltan secciones {faltan}")
        elif [i for i in ids if i in SECCIONES] != SECCIONES:
            errores.append(f"{rel}: las secciones no siguen el orden del estandar")
        if texto.count("<svg") < 4:   # BPMN, arquitectura, ER y Gantt
            errores.append(f"{rel}: faltan diagramas (BPMN, arquitectura, ER y Gantt)")
        if not re.search(r"PK", texto):
            errores.append(f"{rel}: el modelo de datos no marca llaves primarias (PK)")

print("\n".join(errores) or "OK: todas las fichas cumplen el estándar")
sys.exit(1 if errores else 0)
