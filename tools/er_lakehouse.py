"""ER de la capa silver (nucleo relacional) y del linaje a gold del proyecto de retencion estudiantil."""
import sys
from pathlib import Path
from er import ER

d = ER(1240, 470, "Modelo entidad-relación de la capa silver: students es la entidad central; enrollments, tickets, status y "
       "legacy_notas apuntan a students por student_id; enrollments y legacy_notas apuntan a courses por course_id.")
d.tabla("silver.tickets", 20, 30, [("ticket_id", "STRING", "PK"), ("student_id", "STRING", "FK"), ("channel", "STRING", ""),
        ("created_at", "DATE", ""), ("text", "STRING (sin PII)", ""), ("text_len", "INT", "")])
d.tabla("silver.status", 20, 250, [("student_id", "STRING", "PK FK"), ("dropped_out", "INT 0/1", ""), ("status_date", "DATE", "")])
d.tabla("silver.students", 485, 30, [("student_id", "STRING", "PK"), ("dni_hash", "STRING sha256", ""), ("name_initials", "STRING", ""),
        ("email_masked", "STRING", ""), ("age_band", "STRING", ""), ("career", "STRING", ""), ("campus", "STRING", ""),
        ("admission_year", "INT", ""), ("scholarship", "BOOLEAN", "")])
d.tabla("silver.legacy_notas", 485, 280, [("student_id", "STRING", "FK"), ("term", "STRING", ""), ("course_id", "STRING", "FK"),
        ("dni_hash", "STRING", ""), ("grade", "DOUBLE", ""), ("acta_date", "DATE", ""), ("estado", "STRING", "")])
d.tabla("silver.enrollments", 915, 30, [("student_id", "STRING", "PK FK"), ("course_id", "STRING", "PK FK"), ("term", "STRING", "PK"),
        ("grade", "DOUBLE 0–20", ""), ("attendance_pct", "DOUBLE 0–100", ""), ("credits", "INT", "")])
d.tabla("silver.courses", 915, 280, [("course_id", "STRING", "PK"), ("name", "STRING", ""), ("credits", "INT > 0", "")])

d.rel("silver.tickets", "student_id", "silver.students", "student_id", "N:1")
d.rel("silver.status", "student_id", "silver.students", "student_id", "1:1", via_x=400)
d.rel("silver.enrollments", "student_id", "silver.students", "student_id", "N:1", lado_o="izq", lado_d="der")
d.rel("silver.enrollments", "course_id", "silver.courses", "course_id", "N:1", lado_o="der", lado_d="der", via_x=1215)
d.rel("silver.legacy_notas", "student_id", "silver.students", "student_id", "N:1", lado_o="izq", lado_d="izq", via_x=460)
d.rel("silver.legacy_notas", "course_id", "silver.courses", "course_id", "N:1")
Path(sys.argv[1] if len(sys.argv) > 1 else "er_silver.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
