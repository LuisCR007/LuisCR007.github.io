"""BPMN de negocio del proyecto 5: de la busqueda a la venta contabilizada, y el cierre diario del contador."""
import sys
from pathlib import Path
from bpmn import D
AZUL, VERDE, GRIS, AMBAR, MORADO = "#3b7dd8", "#0b7a75", "#7c8597", "#d9681a", "#7d5bbe"
d = D(1240, 600, "BPMN de la tienda: el cliente busca con sus palabras; el buscador corrige errores de tipeo y ordena; la "
      "tienda muestra resultados; el cliente arma su carrito; el sistema cotiza con IGV incluido; el cliente paga; si la "
      "compra ya se había recibido (doble clic) se devuelve el mismo pedido; si no, se registran pedido y asiento en una "
      "sola transacción. Cada día el contador revisa que el balance cuadre y declara el IGV; si no cuadra, investiga.",
      "Cadena ferretera · Venta en línea y contabilidad")
for y, h, n, r, c in [(20, 110, "Cliente", "Web o celular", AZUL), (130, 110, "Tienda web", "Angular + nginx", VERDE),
                      (240, 110, "Buscador", "Servicio en Rust", GRIS), (350, 120, "Pedidos", ".NET + PostgreSQL", AMBAR),
                      (470, 120, "Contador", "Finanzas", MORADO)]:
    d.lane(y, h, n, r, c)
d.evento(190, 75, "inicio", "Necesita un producto")
d.tarea(320, 75, ["Buscar con", "sus palabras"], usuario=True)
d.tarea(320, 295, ["Corregir tipeo", "y ordenar (BM25)"], w=150, servicio=True)
d.tarea(480, 185, ["Mostrar", "resultados"], servicio=True)
d.tarea(640, 75, ["Armar", "carrito"], usuario=True)
d.tarea(640, 410, ["Cotizar", "(IGV incluido)"], servicio=True)
d.tarea(800, 75, ["Pagar"], usuario=True)
d.xor(940, 410, "¿compra ya recibida?", dx=-66, dy=-32)
d.evento(860, 410, "fin", "Mismo pedido")
d.tarea(1060, 410, ["Pedido + asiento", "(1 transacción)"], w=140, servicio=True)
d.evento(1180, 410, "fin", "Venta registrada", ly=30)
d.evento(190, 530, "temporizador", "Cierre del día")
d.tarea(340, 530, ["Revisar balance", "(debe = haber)"], w=150, usuario=True)
d.xor(500, 530, "¿cuadra?", dy=-30)
d.tarea(660, 530, ["Declarar IGV", "a SUNAT"], usuario=True)
d.evento(800, 530, "fin", "Día cerrado")
d.tarea(960, 530, ["Investigar", "diferencia"], sub=True, usuario=True)
d.evento(1100, 530, "fin", "Corregido")
d.flecha("M206 75H253")
d.flecha("M320 100V268")
d.flecha("M395 295H480V212")
d.flecha("M545 185H620V100")
d.flecha("M660 100V383")
d.flecha("M705 410H800V100")
d.flecha("M865 75H940V388")
d.flecha("M918 410H878", "sí", 900, 402)
d.flecha("M962 410H988", "no", 965, 402)
d.flecha("M1130 410H1162")
d.flecha("M206 530H263")
d.flecha("M415 530H476")
d.flecha("M522 530H593", "sí", 530, 522)
d.flecha("M725 530H782")
d.flecha("M500 552V578H960V557", "no", 508, 572)
d.flecha("M1025 530H1082")
Path(sys.argv[1] if len(sys.argv) > 1 else "bpmn_retail.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
