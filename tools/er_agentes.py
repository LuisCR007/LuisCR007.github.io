"""ER logico de la plataforma de agentes (proyecto 1): gobierno de casos de uso, agentes, herramientas, trazas y RAG."""
import sys
from pathlib import Path
from er import ER
import er as _er
_er.ER.tabla.__defaults__ = (250, "#2f6f9f")

d = ER(1240, 670, "Modelo entidad-relación de la plataforma de agentes: cada agente pertenece a un caso de uso y usa herramientas "
       "por una tabla puente; cada traza une una sesión con un agente y puede tener una aprobación; los documentos se parten en "
       "fragmentos y la política del rol filtra qué audiencia puede recuperar.")
d.tabla("caso_uso", 20, 20, [("id", "UUID", "PK"), ("area", "TEXT", ""), ("clasificacion", "TEXT", ""), ("riesgo", "TEXT", ""),
        ("estado", "TEXT", ""), ("dueno_negocio", "TEXT", "")])
d.tabla("agente", 345, 20, [("id", "UUID", "PK"), ("caso_id", "UUID", "FK"), ("version", "TEXT", ""), ("def_sha", "CHAR(64)", ""),
        ("proveedor_llm", "TEXT", "")])
d.tabla("agente_herramienta", 670, 20, [("agente_id", "UUID", "PK FK"), ("herramienta_id", "UUID", "PK FK")])
d.tabla("herramienta", 965, 20, [("id", "UUID", "PK"), ("nombre", "TEXT", ""), ("esquema_sha", "CHAR(64)", ""),
        ("scopes", "TEXT[]", ""), ("alto_impacto", "BOOLEAN", "")])
d.tabla("evaluacion", 20, 250, [("id", "UUID", "PK"), ("agente_id", "UUID", "FK"), ("golden_set", "TEXT", ""), ("metrica", "TEXT", ""),
        ("valor", "NUMERIC", "")])
d.tabla("traza", 345, 250, [("id", "UUID", "PK"), ("sesion_id", "UUID", "FK"), ("agente_id", "UUID", "FK"), ("tokens_in", "INT", ""),
        ("tokens_out", "INT", ""), ("costo_usd", "NUMERIC", ""), ("latencia_ms", "INT", ""), ("resultado", "TEXT sin prompt", "")])
d.tabla("sesion", 670, 250, [("id", "UUID", "PK"), ("usuario_sub", "TEXT OIDC", ""), ("rol", "TEXT", "FK"), ("inicio", "TIMESTAMP", "")])
d.tabla("politica", 965, 250, [("id", "UUID", "PK"), ("rol", "TEXT UNIQUE", ""), ("scopes", "TEXT[]", ""), ("limite_tasa", "INT", ""),
        ("requiere_aprobacion", "BOOLEAN", ""), ("audiencias", "TEXT[]", "")])
d.tabla("bitacora_auditoria", 20, 480, [("id", "BIGINT", "PK"), ("evento", "JSONB", ""), ("hash_prev", "CHAR(64)", ""), ("hash", "CHAR(64)", "")])
d.tabla("aprobacion", 345, 480, [("id", "UUID", "PK"), ("traza_id", "UUID", "FK"), ("revisor", "TEXT", ""), ("decision", "TEXT", ""),
        ("fecha", "TIMESTAMP", "")])
d.tabla("fragmento", 670, 480, [("id", "UUID", "PK"), ("documento_id", "UUID", "FK"), ("texto", "TEXT", ""), ("embedding", "VECTOR", "")])
d.tabla("documento", 965, 480, [("id", "UUID", "PK"), ("sha256", "CHAR(64)", ""), ("fuente", "TEXT", ""), ("audiencia", "TEXT", "")])

d.rel("agente", "caso_id", "caso_uso", "id", "N:1", lado_o="izq", lado_d="der", via_x=290)
d.rel("agente_herramienta", "agente_id", "agente", "id", "N:1", lado_o="izq", lado_d="der")
d.rel("agente_herramienta", "herramienta_id", "herramienta", "id", "N:1")
d.rel("traza", "agente_id", "agente", "id", "N:1", lado_o="izq", lado_d="izq", via_x=330)
d.rel("evaluacion", "agente_id", "agente", "id", "N:1", via_x=315)
d.rel("traza", "sesion_id", "sesion", "id", "N:1")
d.rel("sesion", "rol", "politica", "rol", "N:1")
d.rel("aprobacion", "traza_id", "traza", "id", "0..1:1", lado_o="der", lado_d="der", via_x=612)
d.rel("fragmento", "documento_id", "documento", "id", "N:1")
d.rel("politica", "audiencias", "documento", "audiencia", "N:M", lado_o="der", lado_d="der", via_x=1230)
Path(sys.argv[1] if len(sys.argv) > 1 else "er_agentes.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
