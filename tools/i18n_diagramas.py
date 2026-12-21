"""Traduccion al ingles de los textos de los diagramas (BPMN y ER) que generan los scripts tools/bpmn_*.py y tools/er_*.py.
Se traduce linea por linea, igual que se dibuja: asi las cajas no cambian de tamano. Los nombres de tablas y columnas
(identificadores de codigo) no se traducen."""
import html
import re

ES_EN = {
    # comunes
    "sí": "yes", "no": "no", "Cada mes": "Every month", "Investigar": "Investigate", "¿aprobada?": "approved?",
    "Calcular riesgo": "Calculate risk", "Agentes de IA": "AI agents", "TEXT sha256": "TEXT sha256",
    # P1 agentes
    "3 agentes": "3 agents", "Acción registrada": "Action logged", "Agente ajustado": "Agent adjusted", "Analista": "Analyst",
    "Aprobar o rechazar": "Approve or reject", "Atender caso": "Handle case", "Buscar política y": "Find policy and",
    "Certificar": "Certify", "Colaborador": "Employee", "Comité de riesgo IA": "AI risk committee", "Cualquier área": "Any department",
    "Cumplimiento": "Compliance", "Ejecutar acción": "Execute action",
    "Empresa · Mesa de ayuda de RRHH con agentes": "Company · HR help desk with agents", "Envía consulta": "Sends a question",
    "Gobierno": "Governance", "Interpretar": "Interpret", "Legal": "Legal", "Norma nueva": "New regulation",
    "Pausar o volver a": "Pause or roll back to", "Publicado en la base": "Published to the base", "Rechazo comunicado": "Rejection sent",
    "Respuesta con cita": "Answer with citation", "Respuesta de RRHH": "HR answer", "Revisar trazas, costo": "Review traces, cost",
    "Sigue en producción": "Stays in production", "Validar respuesta": "Validate answer", "con citas": "with citations",
    "datos permitidos": "allowed data", "intención y rol": "intent and role", "la acción": "the action",
    "la versión previa": "the previous version", "vía gateway": "via gateway", "y evaluaciones": "and evaluations",
    "¿alto impacto?": "high impact?", "¿riesgo aceptable?": "acceptable risk?", "¿válida?": "valid?", "RRHH": "HR",
    "TEXT sin prompt": "TEXT no prompt",
    # P2 lakehouse
    "(medallón)": "(medallion)", "Asignar tutor": "Assign tutor", "Bienestar": "Student welfare", "Cerrar actas": "Close grade records",
    "Ciclo cerrado": "Term closed", "Cierre de ciclo": "End of term", "Comité académico": "Academic committee", "Contactar al": "Contact the",
    "Data / ML": "Data / ML", "Dirección": "Leadership", "Equipo de datos": "Data team", "Estudiante": "Student",
    "Preparar datos": "Prepare data", "Registrar motivo": "Record reason", "Registro académico": "Registrar",
    "Revisar KPIs y": "Review KPIs and", "Secretaría": "Registrar's office", "Seguir plan de": "Follow support",
    "Sin alerta": "No alert", "Tutores": "Tutors", "Universidad · Proceso de retención estudiantil": "University · Student retention process",
    "acompañamiento": "plan", "de deserción": "of dropout", "sesgo del modelo": "model bias", "y alertar": "and alert",
    "y matrículas": "and enrollments", "¿acepta acompañamiento?": "accepts support?", "¿riesgo alto?": "high risk?",
    "STRING (sin PII)": "STRING (no PII)",
    # P3 streaming
    "(clave = canción)": "(key = song)", "(sin datos personales)": "(no personal data)", "Antifraude": "Anti-fraud",
    "App móvil o web": "Mobile or web app", "Cada 5 min": "Every 5 min", "Cuentas bloqueadas": "Accounts blocked",
    "Curadores": "Curators", "Destacar en": "Feature on", "Editorial": "Editorial", "Escuchar": "Listen to", "Ingesta": "Ingestion",
    "No cuenta": "Not counted", "Oyente": "Listener", "Plataforma de streaming · Tendencias en tiempo real": "Streaming platform · Real-time trends",
    "Playlist actualizada": "Playlist updated", "Publicar en Kafka": "Publish to Kafka", "Pulsa play": "Presses play",
    "Ranking al día": "Ranking up to date", "Rechazado (422)": "Rejected (422)", "Revisar top 10": "Review top 10",
    "Seguridad": "Security", "Servicio en Go": "Go service", "Servicio en Java": "Java service", "Sumar en Redis": "Add up in Redis",
    "Tendencias": "Trends", "Validar evento": "Validate event", "canción": "song", "por minuto": "per minute", "portada": "homepage",
    "cuentas": "accounts", "¿evento válido?": "valid event?", "¿pico sospechoso?": "suspicious spike?",
    "¿≥ 30 s y 1.ª vez en el minuto?": "≥ 30 s and 1st time this minute?", "TEXT seudónimo": "TEXT pseudonym",
    # P4 salud
    "(2 tomas)": "(2 readings)", "(sin DNI)": "(no national ID)", "Aplicar cuestionario": "Apply questionnaire",
    "App del cuestionario": "Questionnaire app", "Confirmar": "Confirm", "Consejería recibida": "Counseling received",
    "Consultorio": "Clinic", "Dar consejería de": "Give counseling on", "Enfermería": "Nursing", "Epidemiología": "Epidemiology",
    "Inicia tratamiento": "Starts treatment", "Llega a la campaña": "Arrives at the campaign", "Medir presión": "Measure blood pressure",
    "Modelo + API": "Model + API", "Modelo restaurado": "Model restored", "Modelo vigente": "Current model", "Médico": "Physician",
    "Persona": "Person", "Promotor de salud": "Health promoter",
    "Red de salud · Campaña de tamizaje de hipertensión": "Health network · Hypertension screening campaign",
    "Revisar recall": "Review recall", "Servicio de tamizaje": "Screening service", "Sin hipertensión": "No hypertension",
    "Triaje": "Triage", "Vecino del distrito": "District resident", "Vigilancia del modelo": "Model monitoring",
    "Volver a la": "Roll back to the", "diagnóstico": "diagnosis", "estilo de vida": "lifestyle", "por edad y sexo": "by age and sex",
    "versión previa": "previous version", "¿pasa compuertas?": "passes gates?", "¿riesgo ≥ umbral?": "risk ≥ threshold?",
    "¿≥ 130/80 mmHg?": "≥ 130/80 mmHg?", "UUID seudónimo": "UUID pseudonym", "champion | retirado": "champion | retired", "enfermera | médico": "nurse | physician",
    # P5 retail
    "(1 transacción)": "(1 transaction)", "(IGV incluido)": "(VAT included)", "(debe = haber)": "(debits = credits)",
    "Armar": "Build", "Buscador": "Search", "Buscar con": "Search in", "Cadena ferretera · Venta en línea y contabilidad": "Hardware chain · Online sales and accounting",
    "Cierre del día": "End of day", "Cliente": "Customer", "Contador": "Accountant", "Corregido": "Fixed", "Corregir tipeo": "Fix typos",
    "Cotizar": "Quote", "Declarar IGV": "File VAT", "Día cerrado": "Day closed", "Finanzas": "Finance", "Mismo pedido": "Same order",
    "Mostrar": "Show", "Necesita un producto": "Needs a product", "Pagar": "Pay", "Pedido + asiento": "Order + journal entry",
    "Pedidos": "Orders", "Revisar balance": "Review trial balance", "Servicio en Rust": "Rust service", "Tienda web": "Web store",
    "Venta registrada": "Sale recorded", "Web o celular": "Web or phone", "sus palabras": "their own words",
    "y ordenar (BM25)": "and rank (BM25)", "¿compra ya recibida?": "purchase already received?", "¿cuadra?": "balanced?",
    "carrito": "cart", "resultados": "results", "a SUNAT": "to SUNAT", "diferencia": "difference",
    "= valor + igv": "= net + VAT", "BIGINT único": "BIGINT unique", "NUMERIC con IGV": "NUMERIC incl. VAT", "TEXT único": "TEXT unique",
    "cuenta (PCGE)": "cuenta (chart of accounts)", "INT ≥ 0": "INT ≥ 0", "INT ≥ 1": "INT ≥ 1", "producto (catálogo)": "producto (catalog)",
    # P6 vision
    "(con el GSD)": "(using the GSD)", "Agente normativo": "Standards agent", "Aprobar orden": "Approve order", "Bacheo o": "Patching or",
    "Buscar norma": "Find the rule", "Campaña mensual": "Monthly campaign", "Conservación vial": "Road maintenance",
    "Conservación vial · Inspección con dron y visión computacional": "Road maintenance · Drone inspection with computer vision",
    "Cuadrilla": "Crew", "Falso positivo": "False positive", "Mantenimiento": "Maintenance", "Medir en metros": "Measure in meters",
    "Orden registrada": "Order recorded", "Piloto de dron": "Drone pilot", "Plataforma": "Platform", "RAG sobre el manual": "RAG over the manual",
    "Registrar orden": "Record order", "Subir": "Upload", "Supervisor": "Supervisor", "Teselar y": "Tile and", "Topografía": "Surveying",
    "Visión computacional": "Computer vision", "Volar tramo": "Fly the section", "Vía reparada": "Road repaired", "¿prioridad P1?": "P1 priority?",
    "ancho x alto": "width x height", "baja|media|alta": "low|medium|high", "caja x1..y2": "box x1..y2", "champion|retirado": "champion|retired",
    "fisura|bache|parche": "crack|pothole|patch", "pendiente_aprob...": "pending_approval...",
    # Fabrica
    "Abrir PR": "Open PR", "Ambientes": "Environments", "Dueño de producto": "Product owner", "En producción": "In production",
    "Equipo": "Team", "Fábrica de software · Del pedido a producción": "Software factory · From request to production",
    "Independientes del autor": "Independent of the author", "PR bloqueado": "PR blocked", "Pedido o bug": "Request or bug",
    "Priorizar": "Prioritize", "Programar en": "Code in an", "Pruebas y": "Tests and", "Revisar con": "Review with", "Revisores": "Reviewers",
    "Versión previa": "Previous version", "automático": "automatic", "copia aislada": "isolated copy", "en el tablero": "on the board",
    "no: corregir": "no: fix", "ponytail y thermos": "ponytail and thermos", "¿aprobado?": "approved?", "¿responde?": "responds?",
    "¿todo en verde?": "all green?", "issue | triaje": "issue | triage", "ok | fallo": "ok | failure",
}

# El aria-label resume el diagrama completo: se traduce entero.
ARIA = {
    "BPMN de la mesa de ayuda de RRHH": "BPMN of the HR help desk: the employee sends a question; the agents interpret it and find the policy; if the action is high impact, an HR analyst approves it before it runs; if the answer fails validation, HR handles it; Legal certifies each new regulation and the risk committee reviews every month and can roll the agent back to its previous version.",
    "Modelo entidad-relación de la plataforma de agentes": "Entity-relationship model of the agent platform: each agent belongs to a use case and uses tools through a bridge table; each trace links a session with an agent and may have an approval; documents are split into chunks and the role policy filters which audience can retrieve them.",
    "BPMN del proceso de retención estudiantil": "BPMN of the student retention process: at the end of term the registrar closes grade records; the data team prepares the data and calculates the risk; if the risk is high, Student welfare assigns a tutor and contacts the student; if they accept they follow a support plan, otherwise the reason is recorded; the academic committee reviews KPIs and model bias every month.",
    "Modelo entidad-relación de la capa silver": "Entity-relationship model of the silver layer: students is the central entity; enrollments, tickets, status and legacy_notas point to students by student_id; enrollments and legacy_notas point to courses by course_id.",
    "BPMN de las tendencias en tiempo real": "BPMN of real-time trends: the listener presses play; ingestion validates the event and rejects it if it carries personal data; if valid it publishes it to Kafka; the trends engine only counts it if it lasted 30 seconds and is that person's first play of that song in the minute; every 5 minutes the editorial team reviews the top 10 and, if it sees a suspicious spike, sends it to anti-fraud; otherwise it features it on the homepage.",
    "Modelo entidad-relación: cada canción": "Entity-relationship model: each song belongs to an artist; each play in Kafka references a pseudonymous user and a song; the per-minute count and the anti-duplicate mark in Redis reference the song; editorial playlists order songs.",
    "BPMN de la campaña de tamizaje": "BPMN of the screening campaign: the person arrives; the promoter applies a questionnaire without a national ID; the service calculates the risk; if low, they receive counseling; if high, the nurse measures blood pressure; above 130/80 the physician confirms the diagnosis; every month epidemiology reviews recall by age and sex and can roll the model back.",
    "Modelo entidad-relación de la campaña": "Entity-relationship model of the campaign: each screened person belongs to a campaign; each screening uses a model version and may have a blood-pressure reading and a referral; nurses and physicians are professionals.",
    "BPMN de la tienda": "BPMN of the store: the customer searches in their own words; search fixes typos and ranks; the store shows results; the customer builds a cart; the system quotes with VAT included; the customer pays; if the purchase was already received (double click) the same order is returned; otherwise order and journal entry are recorded in one transaction. Every day the accountant checks that the trial balance balances and files VAT; if it does not, they investigate.",
    "Modelo entidad-relación: cada pedido": "Entity-relationship model: each order belongs to a store, has lines that reference catalog products and generates a journal entry; each credit note returns part of an order and generates its own entry; each entry has lines that reference an account in the chart of accounts; stock is kept per store and product.",
    "BPMN de la inspeccion vial": "BPMN of road inspection: every month the pilot flies the section and uploads the orthophotos; the platform tiles them, detects defects and measures them in meters; the standards agent looks up the intervention and deadline in the manual; if the priority is not P1 it records the order; if it is P1 the supervisor approves it or discards it as a false positive; the crew patches or seals.",
    "Modelo entidad-relacion: un tramo": "Entity-relationship model: a road section has flights; a flight has orthophotos; each finding belongs to an orthophoto and records the model version that detected it; each work order handles one finding and cites the manual fragment that applies.",
    "BPMN de la fabrica de software": "BPMN of the software factory: a request arrives; the team prioritizes it; an agent codes in an isolated copy and opens the PR; independent reviewers approve or return it; the pipeline tests and scans; if everything is green it deploys to dev, test and prod; if the version does not respond, it rolls back to the previous one on its own.",
    "Modelo entidad-relacion de la fabrica": "Entity-relationship model of the factory: a request generates pull requests; each PR has reviews and CI runs; each run deploys to one or more environments; each failed deployment has at most one rollback.",
}


def traducir(svg: str) -> str:
    def texto(m: re.Match) -> str:
        crudo = html.unescape(m.group(1))
        return ">" + html.escape(ES_EN[crudo], quote=False) + "<" if crudo in ES_EN else m.group(0)

    def aria(m: re.Match) -> str:
        crudo = html.unescape(m.group(1))
        for inicio, en in ARIA.items():
            if crudo.startswith(inicio):
                return f'aria-label="{html.escape(en)}"'
        return m.group(0)

    svg = re.sub(r">([^<>]+)<", texto, svg)
    return re.sub(r'aria-label="([^"]+)"', aria, svg)
