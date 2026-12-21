"""BPMN de negocio del proyecto 6: del vuelo del dron a la via reparada, con aprobacion humana de lo urgente."""
import sys
from pathlib import Path

from bpmn import D

AZUL, VERDE, GRIS, AMBAR, ROJO = "#3b7dd8", "#0b7a75", "#7c8597", "#d9681a", "#c0392b"
d = D(1240, 590, "BPMN de la inspeccion vial: cada mes el piloto vuela el tramo y sube las ortofotos; la plataforma las corta "
      "en teselas, detecta defectos y los mide en metros; el agente normativo busca en el manual la intervencion y el plazo; "
      "si la prioridad no es P1 registra la orden; si es P1 el supervisor la aprueba o la descarta como falso positivo; "
      "la cuadrilla ejecuta el bacheo o el sellado.",
      "Conservación vial · Inspección con dron y visión computacional")
for y, h, n, r, c in [(20, 100, "Piloto de dron", "Topografía", AZUL), (120, 100, "Plataforma", "Visión computacional", VERDE),
                      (220, 110, "Agente normativo", "RAG sobre el manual", GRIS), (330, 120, "Supervisor", "Conservación vial", AMBAR),
                      (450, 120, "Cuadrilla", "Mantenimiento", ROJO)]:
    d.lane(y, h, n, r, c)
d.evento(200, 70, "temporizador", "Campaña mensual")
d.tarea(340, 70, ["Volar tramo", "(GSD 2 cm)"], usuario=True)
d.tarea(500, 70, ["Subir", "ortofotos"], usuario=True)
d.tarea(500, 170, ["Teselar y", "detectar"], servicio=True)
d.tarea(660, 170, ["Medir en metros", "(con el GSD)"], w=150, servicio=True)
d.tarea(660, 275, ["Buscar norma", "(RAG)"], servicio=True)
d.xor(820, 275, "¿prioridad P1?")
d.tarea(970, 275, ["Registrar orden", "P2 / P3"], servicio=True)
d.evento(1100, 275, "fin", "Orden registrada")
d.tarea(820, 390, ["Aprobar orden", "P1"], usuario=True)
d.xor(980, 390, "¿aprobada?")
d.evento(1100, 390, "fin", "Falso positivo")
d.tarea(980, 510, ["Bacheo o", "sellado"], usuario=True)
d.evento(1100, 510, "fin", "Vía reparada")
d.flecha("M216 70H273")
d.flecha("M405 70H433")
d.flecha("M500 95V143")
d.flecha("M565 170H583")
d.flecha("M660 195V248")
d.flecha("M725 275H796")
d.flecha("M842 275H903", "no", 852, 268)
d.flecha("M1035 275H1082")
d.flecha("M820 297V363", "sí", 828, 330)
d.flecha("M885 390H956")
d.flecha("M1002 390H1082", "no", 1012, 383)
d.flecha("M980 412V483", "sí", 988, 450)
d.flecha("M1045 510H1082")
Path(sys.argv[1] if len(sys.argv) > 1 else "bpmn_vision.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
