"""BPMN de negocio de la fabrica de software: del pedido a produccion, con revisores independientes y rollback."""
import sys
from pathlib import Path

from bpmn import D

AZUL, VERDE, MORADO, AMBAR, ROJO = "#3b7dd8", "#0b7a75", "#7d5bbe", "#d9681a", "#c0392b"
d = D(1240, 590, "BPMN de la fabrica de software: llega un pedido; el equipo lo prioriza; un agente programa en una copia aislada y "
      "abre el PR; revisores independientes lo aprueban o lo devuelven; el pipeline prueba y escanea; si todo esta en verde "
      "se despliega en dev, test y prod; si la version no responde, se revierte sola a la previa.",
      "Fábrica de software · Del pedido a producción")
for y, h, n, r, c in [(20, 100, "Equipo", "Dueño de producto", AZUL), (120, 100, "Agentes de IA", "Claude · Codex · Gemini", VERDE),
                      (220, 110, "Revisores", "Independientes del autor", MORADO), (330, 120, "Pipeline CI", "GitHub Actions", AMBAR),
                      (450, 120, "Ambientes", "Kubernetes", ROJO)]:
    d.lane(y, h, n, r, c)
d.evento(200, 70, "mensaje", "Pedido o bug")
d.tarea(340, 70, ["Priorizar", "en el tablero"], usuario=True)
d.tarea(340, 170, ["Programar en", "copia aislada"], servicio=True)
d.tarea(500, 170, ["Abrir PR"], servicio=True)
d.tarea(500, 275, ["Revisar con", "ponytail y thermos"], w=160, servicio=True)
d.xor(660, 275, "¿aprobado?", dx=40)
d.tarea(660, 390, ["Pruebas y", "escaneos"], servicio=True)
d.xor(820, 390, "¿todo en verde?", dx=-62, dy=-28)
d.evento(900, 300, "fin", "PR bloqueado", ly=-24)
d.tarea(820, 510, ["dev → test → prod"], w=150, servicio=True)
d.xor(980, 510, "¿responde?", dx=55, dy=-28)
d.evento(1100, 510, "fin", "En producción")
d.tarea(980, 390, ["Rollback", "automático"], servicio=True)
d.evento(1100, 390, "fin", "Versión previa")
d.flecha("M216 70H273")
d.flecha("M340 95V143")
d.flecha("M405 170H433")
d.flecha("M500 195V248")
d.flecha("M580 275H636")
d.flecha("M660 253V210H340V197", "no: corregir", 560, 206)
d.flecha("M660 297V363", "sí", 668, 330)
d.flecha("M725 390H796")
d.flecha("M820 368V300H882", "no", 828, 340)
d.flecha("M820 412V483", "sí", 828, 450)
d.flecha("M895 510H956")
d.flecha("M1002 510H1082", "sí", 1012, 503)
d.flecha("M980 488V417", "no", 988, 470)
d.flecha("M1045 390H1082")
Path(sys.argv[1] if len(sys.argv) > 1 else "bpmn_fabrica.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
