"""ER de la tienda ferretera (proyecto 5): pedidos, stock, notas de credito y contabilidad en PostgreSQL;
el catalogo vive en el buscador."""
import sys
from pathlib import Path
import er as _er
from er import ER
_er.ER.tabla.__defaults__ = (250, "#2f6f9f")

d = ER(1300, 600, "Modelo entidad-relación: cada pedido pertenece a una tienda, tiene líneas que referencian productos del "
       "catálogo y genera un asiento; cada nota de crédito devuelve parte de un pedido y genera su propio asiento; cada "
       "asiento tiene líneas que referencian una cuenta del plan contable; el stock se lleva por tienda y producto.")
d.tabla("producto (catálogo)", 20, 20, [("sku", "TEXT", "PK"), ("nombre", "TEXT", ""), ("marca", "TEXT", ""),
        ("precio", "NUMERIC con IGV", "")])
d.tabla("linea_pedido", 345, 20, [("pedido_id", "BIGINT", "PK FK"), ("linea", "SMALLINT", "PK"), ("sku", "TEXT", "FK"),
        ("cantidad", "INT 1..999", ""), ("importe", "NUMERIC(12,2)", "")])
d.tabla("pedido", 670, 20, [("id", "BIGINT", "PK"), ("clave_idempotencia", "TEXT único", ""), ("tienda", "TEXT", "FK"),
        ("valor_venta", "NUMERIC(12,2)", ""), ("igv", "NUMERIC(12,2)", ""), ("total", "= valor + igv", "")])
d.tabla("tienda", 1030, 20, [("codigo", "TEXT", "PK"), ("nombre", "TEXT", "")])
d.tabla("cuenta (PCGE)", 20, 250, [("codigo", "1212 · 40111 · 70121", "PK"), ("nombre", "TEXT", "")])
d.tabla("linea_asiento", 345, 250, [("asiento_id", "BIGINT", "PK FK"), ("linea", "SMALLINT", "PK"), ("cuenta", "TEXT", "FK"),
        ("debe", "NUMERIC(12,2)", ""), ("haber", "NUMERIC(12,2)", "")])
d.tabla("asiento", 670, 250, [("id", "BIGINT", "PK"), ("pedido_id", "BIGINT", "FK"), ("nota_credito_id", "BIGINT único", "FK"),
        ("fecha", "TIMESTAMPTZ", "")])
d.tabla("stock", 1030, 250, [("tienda", "TEXT", "PK FK"), ("sku", "TEXT", "PK"), ("disponible", "INT ≥ 0", "")])
d.tabla("linea_nota_credito", 345, 440, [("nota_credito_id", "BIGINT", "PK FK"), ("linea", "SMALLINT", "PK"),
        ("sku", "TEXT", ""), ("cantidad", "INT ≥ 1", ""), ("importe", "NUMERIC(12,2)", "")])
d.tabla("nota_credito", 670, 440, [("id", "BIGINT", "PK"), ("pedido_id", "BIGINT", "FK"), ("valor_venta", "NUMERIC(12,2)", ""),
        ("igv", "NUMERIC(12,2)", ""), ("total", "= valor + igv", "")])

d.rel("linea_pedido", "sku", "producto (catálogo)", "sku", "N:1", lado_o="izq", lado_d="der")
d.rel("linea_pedido", "pedido_id", "pedido", "id", "N:1", lado_o="der", lado_d="izq", logica=False)
d.rel("pedido", "tienda", "tienda", "codigo", "N:1", lado_o="der", lado_d="izq", via_x=1012, logica=False)
d.rel("stock", "tienda", "tienda", "codigo", "N:1", lado_o="der", lado_d="der", via_x=1290, logica=False)
d.rel("asiento", "pedido_id", "pedido", "id", "N:1", lado_o="der", lado_d="der", via_x=945, logica=False)
d.rel("asiento", "nota_credito_id", "nota_credito", "id", "0..1:1", lado_o="der", lado_d="der", via_x=960, logica=False)
d.rel("nota_credito", "pedido_id", "pedido", "id", "N:1", lado_o="der", lado_d="der", via_x=985, logica=False)
d.rel("linea_asiento", "asiento_id", "asiento", "id", "N:1", lado_o="der", lado_d="izq", logica=False)
d.rel("linea_asiento", "cuenta", "cuenta (PCGE)", "codigo", "N:1", lado_o="izq", lado_d="der", logica=False)
d.rel("linea_nota_credito", "nota_credito_id", "nota_credito", "id", "N:1", lado_o="der", lado_d="izq", logica=False)
Path(sys.argv[1] if len(sys.argv) > 1 else "er_retail.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
