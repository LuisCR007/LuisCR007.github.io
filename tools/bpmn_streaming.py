"""BPMN de negocio del proyecto 3: de un play a la portada, con el filtro anti-granjas en el medio."""
import sys
from pathlib import Path
from bpmn import D
AZUL, VERDE, GRIS, AMBAR, ROJO = "#3b7dd8", "#0b7a75", "#7c8597", "#d9681a", "#c0392b"
d = D(1240, 590, "BPMN de las tendencias en tiempo real: el oyente da play; la ingesta valida el evento y lo rechaza si trae "
      "datos personales; si es válido lo publica en Kafka; el motor de tendencias solo lo cuenta si duró 30 segundos y es la "
      "primera vez de esa persona con esa canción en el minuto; cada 5 minutos el equipo editorial revisa el top 10 y, si ve un "
      "pico sospechoso, lo deriva a antifraude; si no, lo destaca en portada.",
      "Plataforma de streaming · Tendencias en tiempo real")
for y, h, n, r, c in [(20, 100, "Oyente", "App móvil o web", AZUL), (120, 100, "Ingesta", "Servicio en Go", VERDE),
                      (220, 110, "Tendencias", "Servicio en Java", GRIS), (330, 120, "Editorial", "Curadores", AMBAR),
                      (450, 120, "Antifraude", "Seguridad", ROJO)]:
    d.lane(y, h, n, r, c)
d.evento(200, 70, "mensaje", "Pulsa play")
d.tarea(340, 70, ["Escuchar", "canción"], usuario=True)
d.tarea(340, 170, ["Validar evento", "(sin datos personales)"], w=170, servicio=True)
d.xor(500, 170, "¿evento válido?", dy=40)
d.evento(500, 70, "fin", "Rechazado (422)", ly=-24)
d.tarea(650, 170, ["Publicar en Kafka", "(clave = canción)"], w=160, servicio=True)
d.xor(650, 275, "¿≥ 30 s y 1.ª vez en el minuto?", dx=-130, dy=-24)
d.evento(520, 275, "fin", "No cuenta")
d.tarea(815, 275, ["Sumar en Redis", "por minuto"], servicio=True)
d.evento(970, 275, "fin", "Ranking al día")
d.evento(200, 390, "temporizador", "Cada 5 min")
d.tarea(350, 390, ["Revisar top 10", "(API)"], usuario=True)
d.xor(500, 390, "¿pico sospechoso?")
d.tarea(660, 390, ["Destacar en", "portada"], usuario=True)
d.evento(800, 390, "fin", "Playlist actualizada")
d.tarea(660, 510, ["Investigar", "cuentas"], sub=True, usuario=True)
d.evento(800, 510, "fin", "Cuentas bloqueadas")
d.flecha("M216 70H273")
d.flecha("M340 95V143")
d.flecha("M425 170H476")
d.flecha("M500 148V88", "no", 508, 138)
d.flecha("M522 170H568", "sí", 530, 163)
d.flecha("M650 195V251")
d.flecha("M628 275H538", "no", 595, 268)
d.flecha("M672 275H748", "sí", 680, 268)
d.flecha("M880 275H952")
d.flecha("M216 390H283")
d.flecha("M415 390H476")
d.flecha("M522 390H593", "no", 530, 383)
d.flecha("M725 390H782")
d.flecha("M500 412V510H593", "sí", 508, 440)
d.flecha("M725 510H782")
Path(sys.argv[1] if len(sys.argv) > 1 else "bpmn_streaming.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
