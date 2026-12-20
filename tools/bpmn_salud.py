"""BPMN de negocio del proyecto 4: campaña de tamizaje de hipertensión, del cuestionario al tratamiento."""
import sys
from pathlib import Path
from bpmn import D
AZUL, VERDE, GRIS, AMBAR, ROJO, MORADO = "#3b7dd8", "#0b7a75", "#7c8597", "#d9681a", "#c0392b", "#7d5bbe"
d = D(1240, 680, "BPMN de la campaña de tamizaje: la persona llega; el promotor aplica un cuestionario sin DNI; el servicio calcula "
      "el riesgo; si es bajo recibe consejería; si es alto la enfermera mide la presión; si supera 130/80 el médico confirma el "
      "diagnóstico; cada mes epidemiología revisa el recall por edad y sexo y puede volver a la versión previa del modelo.",
      "Red de salud · Campaña de tamizaje de hipertensión")
for y, h, n, r, c in [(20, 100, "Persona", "Vecino del distrito", AZUL), (120, 105, "Promotor de salud", "App del cuestionario", VERDE),
                      (225, 100, "Servicio de tamizaje", "Modelo + API", GRIS), (325, 105, "Enfermería", "Triaje", AMBAR),
                      (430, 100, "Médico", "Consultorio", ROJO), (530, 130, "Epidemiología", "Vigilancia del modelo", MORADO)]:
    d.lane(y, h, n, r, c)
d.evento(200, 70, "mensaje", "Llega a la campaña")
d.tarea(330, 172, ["Aplicar cuestionario", "(sin DNI)"], w=150, usuario=True)
d.tarea(480, 275, ["Calcular riesgo"], servicio=True)
d.xor(620, 275, "¿riesgo ≥ umbral?")
d.tarea(770, 172, ["Dar consejería de", "estilo de vida"], w=150, usuario=True)
d.evento(910, 70, "fin", "Consejería recibida", ly=-24)
d.tarea(620, 377, ["Medir presión", "(2 tomas)"], usuario=True)
d.xor(780, 377, "¿≥ 130/80 mmHg?")
d.evento(900, 377, "fin", "Sin hipertensión")
d.tarea(780, 480, ["Confirmar", "diagnóstico"], sub=True, usuario=True)
d.evento(940, 480, "fin", "Inicia tratamiento")
d.evento(200, 590, "temporizador", "Cada mes")
d.tarea(380, 590, ["Revisar recall", "por edad y sexo"], w=160, usuario=True)
d.xor(560, 590, "¿pasa compuertas?")
d.evento(660, 590, "fin", "Modelo vigente")
d.tarea(820, 625, ["Volver a la", "versión previa"], w=150, usuario=True)
d.evento(970, 625, "fin", "Modelo restaurado")
d.flecha("M200 86V172H253")
d.flecha("M405 172H480V248")
d.flecha("M545 275H596")
d.flecha("M620 253V172H693", "no", 628, 230)
d.flecha("M845 172H910V88")
d.flecha("M620 297V350", "sí", 628, 330)
d.flecha("M685 377H756")
d.flecha("M802 377H882", "no", 812, 370)
d.flecha("M780 399V453", "sí", 788, 430)
d.flecha("M845 480H922")
d.flecha("M216 590H298")
d.flecha("M460 590H536")
d.flecha("M582 590H642", "sí", 592, 583)
d.flecha("M560 612V625H743", "no", 568, 640)
d.flecha("M895 625H952")
Path(sys.argv[1] if len(sys.argv) > 1 else "bpmn_salud.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
