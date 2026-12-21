"""ER de la inspeccion vial (proyecto 6): el mismo esquema que db/esquema.sql del repositorio."""
import sys
from pathlib import Path

import er as _er
from er import ER

_er.ER.tabla.__defaults__ = (250, "#2f6f9f")

d = ER(1240, 480, "Modelo entidad-relacion: un tramo tiene vuelos; un vuelo, ortofotos; cada hallazgo pertenece a una ortofoto y "
       "registra la version del modelo que lo detecto; cada orden de trabajo atiende un hallazgo y cita el fragmento del manual que aplica.")
d.tabla("tramo", 20, 20, [("id", "BIGSERIAL", "PK"), ("via", "TEXT", ""), ("km_inicio", "NUMERIC", ""), ("km_fin", "NUMERIC", "")])
d.tabla("vuelo", 345, 20, [("id", "BIGSERIAL", "PK"), ("tramo_id", "BIGINT", "FK"), ("fecha", "DATE", ""), ("gsd_cm", "NUMERIC", "")])
d.tabla("ortofoto", 670, 20, [("id", "BIGSERIAL", "PK"), ("vuelo_id", "BIGINT", "FK"), ("archivo", "TEXT", ""),
        ("sha256", "CHAR(64) UNIQUE", ""), ("ancho x alto", "INT", "")])
d.tabla("norma_fragmento", 20, 250, [("id", "BIGSERIAL", "PK"), ("codigo", "TEXT UNIQUE", ""), ("titulo", "TEXT", ""),
        ("intervencion", "TEXT", ""), ("plazo_dias", "INT", ""), ("tsv", "TSVECTOR (GIN)", "")])
d.tabla("orden_trabajo", 345, 250, [("id", "BIGSERIAL", "PK"), ("hallazgo_id", "BIGINT UNIQUE", "FK"), ("norma_id", "BIGINT", "FK"),
        ("prioridad", "P1 | P2 | P3", ""), ("plazo_dias", "INT", ""), ("estado", "pendiente_aprob...", "")])
d.tabla("hallazgo", 670, 250, [("id", "BIGSERIAL", "PK"), ("ortofoto_id", "BIGINT", "FK"), ("modelo_version", "TEXT", "FK"),
        ("clase", "fisura|bache|parche", ""), ("caja x1..y2", "INT", ""), ("puntaje", "NUMERIC", ""),
        ("magnitud", "m | m2", ""), ("severidad", "baja|media|alta", "")])
d.tabla("modelo_version", 965, 250, [("version", "TEXT sha256", "PK"), ("tipo", "TEXT", ""), ("metrica", "NUMERIC", ""),
        ("estado", "champion|retirado", "")])

d.rel("vuelo", "tramo_id", "tramo", "id", "N:1", lado_o="izq", lado_d="der", logica=False)
d.rel("ortofoto", "vuelo_id", "vuelo", "id", "N:1", lado_o="izq", lado_d="der", logica=False)
d.rel("hallazgo", "ortofoto_id", "ortofoto", "id", "N:1", lado_o="der", lado_d="der", via_x=935, logica=False)
d.rel("hallazgo", "modelo_version", "modelo_version", "version", "N:1", lado_o="der", lado_d="izq", via_x=955, logica=False)
d.rel("orden_trabajo", "hallazgo_id", "hallazgo", "id", "0..1:1", lado_o="der", lado_d="izq", logica=False)
d.rel("orden_trabajo", "norma_id", "norma_fragmento", "id", "N:1", lado_o="izq", lado_d="der", logica=False)
Path(sys.argv[1] if len(sys.argv) > 1 else "er_vision.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
