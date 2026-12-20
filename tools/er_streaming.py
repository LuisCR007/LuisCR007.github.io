"""ER de las tendencias en tiempo real (proyecto 3). Kafka y Redis tambien tienen llaves: se dibujan como tablas."""
import sys
from pathlib import Path
import er as _er
from er import ER
_er.ER.tabla.__defaults__ = (250, "#2f6f9f")

d = ER(1240, 510, "Modelo entidad-relación: cada canción pertenece a un artista; cada reproducción en Kafka referencia a un "
       "usuario seudónimo y a una canción; el conteo por minuto y la marca anti-duplicado en Redis referencian a la canción; "
       "las playlists editoriales ordenan canciones.")
d.tabla("artista", 20, 20, [("id", "TEXT", "PK"), ("nombre", "TEXT", ""), ("pais", "CHAR(2)", "")])
d.tabla("cancion", 345, 20, [("id", "TEXT c0000", "PK"), ("artista_id", "TEXT", "FK"), ("titulo", "TEXT", ""),
        ("duracion_s", "INT", ""), ("genero", "TEXT", "")])
d.tabla("reproduccion (Kafka)", 670, 20, [("particion", "INT", "PK"), ("offset", "BIGINT", "PK"), ("usuario_hash", "TEXT", "FK"),
        ("cancion_id", "TEXT", "FK"), ("segundos", "INT", ""), ("ts", "EPOCH s", "")])
d.tabla("usuario", 965, 20, [("usuario_hash", "TEXT seudónimo", "PK"), ("plan", "free | premium", ""), ("pais", "CHAR(2)", "")])
d.tabla("playlist_editorial", 20, 280, [("id", "UUID", "PK"), ("fecha", "DATE", ""), ("curador", "TEXT", "")])
d.tabla("playlist_item", 20, 400, [("playlist_id", "UUID", "PK FK"), ("cancion_id", "TEXT", "PK FK"), ("posicion", "INT", "")])
d.tabla("conteo_minuto (Redis)", 345, 280, [("minuto", "EPOCH/60", "PK"), ("cancion_id", "TEXT", "PK FK"),
        ("reproducciones", "INT", ""), ("expira", "30 min", "")])
d.tabla("visto (Redis)", 670, 280, [("usuario_hash", "TEXT", "PK FK"), ("cancion_id", "TEXT", "PK FK"),
        ("minuto", "EPOCH/60", "PK"), ("expira", "10 min", "")])

d.rel("cancion", "artista_id", "artista", "id", "N:1", lado_o="izq", lado_d="der")
d.rel("reproduccion (Kafka)", "cancion_id", "cancion", "id", "N:1", lado_o="izq", lado_d="der", via_x=640)
d.rel("reproduccion (Kafka)", "usuario_hash", "usuario", "usuario_hash", "N:1")
d.rel("conteo_minuto (Redis)", "cancion_id", "cancion", "id", "N:1", lado_o="der", lado_d="der", via_x=605)
d.rel("visto (Redis)", "cancion_id", "cancion", "id", "N:1", lado_o="izq", lado_d="der", via_x=618)
d.rel("visto (Redis)", "usuario_hash", "usuario", "usuario_hash", "N:1", lado_o="der", lado_d="izq", via_x=945)
d.rel("playlist_item", "cancion_id", "cancion", "id", "N:1", lado_o="der", lado_d="izq", via_x=325)
d.rel("playlist_item", "playlist_id", "playlist_editorial", "id", "N:1", lado_o="izq", lado_d="izq", via_x=8)
Path(sys.argv[1] if len(sys.argv) > 1 else "er_streaming.svg").write_text(d.svg(), encoding="utf-8")
print("ok")
