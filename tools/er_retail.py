"""ER de la tienda ferretera (proyecto 5): pedidos y contabilidad en PostgreSQL; el catalogo vive en el buscador."""
import sys
from pathlib import Path
import er as _er
from er import ER
_er.ER.tabla.__defaults__ = (250, "#2f6f9f")

d = ER(1240, 415, "Modelo entidad-relación: cada pedido tiene líneas que referencian productos del catálogo y genera "
       "exactamente un asiento; cada asiento tiene líneas que referencian una cuenta del plan contable.")
d.tabla("producto (catálogo)", 20, 20, [("sku", "TEXT", "PK"), ("nombre", "TEXT", ""), ("marca", "TEXT", ""),
        ("categoria", "TEXT", ""), ("precio", "NUMERIC con IGV", "")])
d.tabla("linea_pedido", 345, 20, [("pedido_id", "BIGINT", "PK FK"), ("linea", "SMALLINT", "PK"), ("sku", "TEXT", "FK"),
        ("cantidad", "INT 1..999", ""), ("importe", "NUMERIC(12,2)", "")])
d.tabla("pedido", 670, 20, [("id", "BIGINT", "PK"), ("clave_idempotencia", "TEXT único", ""), ("valor_venta", "NUMERIC(12,2)", ""),
        ("igv", "NUMERIC(12,2)", ""), ("total", "= valor + igv", "")])
d.tabla("asiento", 670, 270, [("id", "BIGINT", "PK"), ("pedido_id", "BIGINT único", "FK"), ("fecha", "TIMESTAMPTZ", "")])
d.tabla("linea_asiento", 345, 270, [("asiento_id", "BIGINT", "PK FK"), ("linea", "SMALLINT", "PK"), ("cuenta", "TEXT", "FK"),
        ("debe", "NUMERIC(12,2)", ""), ("haber", "NUMERIC(12,2)", "")])
d.tabla("cuenta (PCGE)", 20, 270, [("codigo", "1212 · 40111 · 70121", "PK"), ("nombre", "TEXT", "")])

d.rel("linea_pedido", "sku", "producto (catálogo)", "sku", "N:1", lado_o="izq", lado_d="der")
d.rel("linea_pedido", "pedido_id", "pedido", "id", "N:1", lado_o="der", lado_d="izq", logica=False)
d.rel("asiento", "pedido_id", "pedido", "id", "1:1", lado_o="der", lado_d="der", via_x=945, logica=False)
d.rel("linea_asiento", "asiento_id", "asiento", "id", "N:1", lado_o="der", lado_d="izq", logica=False)
d.rel("linea_asiento", "cuenta", "cuenta (PCGE)", "codigo", "N:1", lado_o="izq", lado_d="der", logica=False)
Path(sys.argv[1] if len(sys.argv) > 1 else "er_retail.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
