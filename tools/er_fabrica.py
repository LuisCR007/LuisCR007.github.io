"""ER de la fabrica de software: cada cambio deja rastro desde el pedido hasta el rollback."""
import sys
from pathlib import Path

import er as _er
from er import ER

_er.ER.tabla.__defaults__ = (250, "#2f6f9f")
d = ER(1240, 430, "Modelo entidad-relacion de la fabrica: un pedido genera pull requests; cada PR tiene revisiones y ejecuciones "
       "de CI; cada ejecucion despliega en uno o mas ambientes; cada despliegue fallido tiene a lo sumo un rollback.")
d.tabla("pedido", 20, 20, [("id", "BIGINT", "PK"), ("titulo", "TEXT", ""), ("prioridad", "P1 | P2 | P3", ""), ("origen", "issue | triaje", "")])
d.tabla("pull_request", 345, 20, [("id", "BIGINT", "PK"), ("pedido_id", "BIGINT", "FK"), ("agente", "TEXT", ""),
        ("rama", "TEXT", ""), ("estado", "TEXT", "")])
d.tabla("revision", 670, 20, [("id", "BIGINT", "PK"), ("pr_id", "BIGINT", "FK"), ("revisor", "TEXT", ""),
        ("veredicto", "PASS | BLOCK", "")])
d.tabla("rollback", 965, 20, [("id", "BIGINT", "PK"), ("despliegue_id", "BIGINT UQ", "FK"), ("version_previa", "TEXT", ""),
        ("verificado", "BOOLEAN", "")])
d.tabla("ejecucion_ci", 345, 230, [("id", "BIGINT", "PK"), ("pr_id", "BIGINT", "FK"), ("workflow", "TEXT", ""),
        ("resultado", "TEXT", ""), ("duracion_s", "INT", "")])
d.tabla("despliegue", 670, 230, [("id", "BIGINT", "PK"), ("ejecucion_id", "BIGINT", "FK"), ("ambiente_id", "BIGINT", "FK"),
        ("version", "TEXT sha", ""), ("resultado", "ok | fallo", "")])
d.tabla("ambiente", 965, 230, [("id", "BIGINT", "PK"), ("nombre", "dev | test | prod", ""), ("namespace", "TEXT", "")])
d.rel("pull_request", "pedido_id", "pedido", "id", "N:1", lado_o="izq", lado_d="der", logica=False)
d.rel("revision", "pr_id", "pull_request", "id", "N:1", lado_o="izq", lado_d="der", logica=False)
d.rel("ejecucion_ci", "pr_id", "pull_request", "id", "N:1", lado_o="izq", lado_d="izq", via_x=325, logica=False)
d.rel("despliegue", "ejecucion_id", "ejecucion_ci", "id", "N:1", lado_o="izq", lado_d="der", logica=False)
d.rel("despliegue", "ambiente_id", "ambiente", "id", "N:1", lado_o="der", lado_d="izq", via_x=935, logica=False)
d.rel("rollback", "despliegue_id", "despliegue", "id", "0..1:1", lado_o="izq", lado_d="der", via_x=952, logica=False)
Path(sys.argv[1] if len(sys.argv) > 1 else "er_fabrica.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
