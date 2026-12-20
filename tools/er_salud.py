"""ER de la campaña de tamizaje de hipertensión (proyecto 4). La persona se guarda con seudónimo, nunca con DNI."""
import sys
from pathlib import Path
import er as _er
from er import ER
_er.ER.tabla.__defaults__ = (250, "#2f6f9f")

d = ER(1240, 600, "Modelo entidad-relación de la campaña: cada persona tamizada pertenece a una campaña; cada tamizaje usa "
       "una versión del modelo y puede tener una medición de presión y una derivación; enfermeras y médicos son profesionales.")
d.tabla("campana", 20, 20, [("id", "UUID", "PK"), ("distrito", "TEXT", ""), ("fecha_inicio", "DATE", ""), ("fecha_fin", "DATE", "")])
d.tabla("persona_tamizada", 345, 20, [("id", "UUID seudónimo", "PK"), ("campana_id", "UUID", "FK"), ("banda_edad", "TEXT", ""),
        ("sexo", "TEXT", ""), ("distrito", "TEXT", "")])
d.tabla("tamizaje", 670, 20, [("id", "UUID", "PK"), ("persona_id", "UUID", "FK"), ("modelo_version", "TEXT", "FK"),
        ("probabilidad", "NUMERIC(4,3)", ""), ("banda", "TEXT", ""), ("derivar", "BOOLEAN", ""), ("fecha", "TIMESTAMP", "")])
d.tabla("modelo_version", 965, 20, [("version", "TEXT sha256", "PK"), ("auc", "NUMERIC", ""), ("recall", "NUMERIC", ""),
        ("brecha_recall", "NUMERIC", ""), ("estado", "champion | retirado", "")])
d.tabla("profesional", 20, 280, [("id", "UUID", "PK"), ("rol", "enfermera | médico", ""), ("establecimiento", "TEXT", "")])
d.tabla("medicion_pa", 345, 260, [("id", "UUID", "PK"), ("tamizaje_id", "UUID UNIQUE", "FK"), ("enfermera_id", "UUID", "FK"),
        ("sistolica", "INT mmHg", ""), ("diastolica", "INT mmHg", ""), ("fecha", "TIMESTAMP", "")])
d.tabla("derivacion", 345, 440, [("id", "UUID", "PK"), ("tamizaje_id", "UUID UNIQUE", "FK"), ("medico_id", "UUID", "FK"),
        ("cita", "DATE", ""), ("resultado", "TEXT", "")])

d.rel("persona_tamizada", "campana_id", "campana", "id", "N:1", lado_o="izq", lado_d="der")
d.rel("tamizaje", "persona_id", "persona_tamizada", "id", "N:1", lado_o="izq", lado_d="der")
d.rel("tamizaje", "modelo_version", "modelo_version", "version", "N:1")
d.rel("medicion_pa", "tamizaje_id", "tamizaje", "id", "0..1:1", lado_o="der", lado_d="izq", via_x=640)
d.rel("medicion_pa", "enfermera_id", "profesional", "id", "N:1", lado_o="izq", lado_d="der")
d.rel("derivacion", "tamizaje_id", "tamizaje", "id", "0..1:1", lado_o="der", lado_d="der", via_x=940)
d.rel("derivacion", "medico_id", "profesional", "id", "N:1", lado_o="izq", lado_d="der", via_x=305)
Path(sys.argv[1] if len(sys.argv) > 1 else "er_salud.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
