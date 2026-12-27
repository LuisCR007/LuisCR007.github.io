"""Historias de usuario (sección Negocio) y tabla de prácticas (sección Stack) de cada ficha.
Regla: cada práctica lleva su estado real. "ok" = corrió en este proyecto; "dis" = escrito y validado, sin desplegar;
"eq" = lo que usaría un equipo en una empresa, no está en el proyecto."""

ESTADO = {"ok": ("ok", "Aplicado", "Applied"), "dis": ("warn", "Validado, sin desplegar", "Validated, not deployed"),
          "eq": ("mono", "Propuesta para un equipo", "Proposed for a team")}

# (como, quiero, para, criterio de aceptación)
HISTORIAS = {
    "agentes": {"es": [
        ("Colaborador", "preguntar por mis vacaciones con mis palabras", "no esperar días una respuesta", "La respuesta cita el documento y solo usa los que mi rol puede ver"),
        ("Analista de RR. HH.", "aprobar o rechazar lo que tenga impacto", "que la IA no decida sola", "Sin mi firma la acción no se ejecuta, y mi aprobación sirve una sola vez"),
        ("Comité de riesgo", "volver a la versión anterior de un agente", "cortar un problema el mismo día", "La versión previa queda activa y el cambio, registrado")],
        "en": [
        ("Employee", "ask about my vacation in my own words", "I do not wait days for an answer", "The answer cites the document and only uses those my role may see"),
        ("HR analyst", "approve or reject anything with impact", "AI does not decide alone", "Without my signature the action does not run, and my approval works only once"),
        ("Risk committee", "return to an agent's previous version", "a problem is stopped the same day", "The previous version is active and the change is logged")]},
    "lakehouse": {"es": [
        ("Tutor de Bienestar", "ver a tiempo quién está en riesgo", "llamar antes de que abandone", "La lista ordena por riesgo y no muestra DNI, nombre ni correo"),
        ("Registro académico", "saber qué filas no cuadran y por qué", "corregirlas en el origen", "Cada fila apartada lleva su motivo; ninguna se borra"),
        ("Dirección", "ver la aprobación por ciclo y carrera", "decidir dónde reforzar", "El indicador sale igual con dos motores distintos")],
        "en": [
        ("Student welfare tutor", "see in time who is at risk", "I can call before they drop out", "The list is ordered by risk and shows no ID, name or email"),
        ("Registrar", "know which rows do not add up and why", "I can fix them at the source", "Every row set aside carries its reason; none is deleted"),
        ("Leadership", "see pass rates by term and program", "we decide where to reinforce", "The indicator matches when computed by two different engines")]},
    "streaming": {"es": [
        ("Editor de la portada", "ver lo que se escucha ahora", "destacar un tema antes que la competencia", "Un play aparece en el ranking en segundos"),
        ("Artista", "que los bots no compren puestos", "competir en igualdad", "Diez repeticiones en un minuto cuentan como una"),
        ("Oyente", "pedir una lista con mis palabras", "descubrir música sin buscar", "El asistente cita de dónde sale la respuesta o dice que no sabe")],
        "en": [
        ("Homepage editor", "see what is being played now", "I can feature a song before competitors do", "A play shows up in the ranking within seconds"),
        ("Artist", "stop bots from buying positions", "I compete on equal terms", "Ten repeats in one minute count as one"),
        ("Listener", "ask for a playlist in my own words", "I discover music without searching", "The assistant cites its source or says it does not know")]},
    "salud": {"es": [
        ("Promotor de salud", "saber a quién medir primero", "usar bien los pocos tensiómetros", "El riesgo sale de un cuestionario, sin DNI"),
        ("Médico", "recibir el resultado en el formato de mi sistema", "no volver a digitarlo", "La respuesta cumple FHIR, el estándar de historias clínicas"),
        ("Epidemióloga", "enterarme si la población cambió", "revisar el modelo a tiempo", "Una alerta salta cuando los datos de la campaña se alejan de los del entrenamiento")],
        "en": [
        ("Health promoter", "know whom to measure first", "the few monitors are well used", "Risk comes from a questionnaire, with no national ID"),
        ("Physician", "receive the result in my system's format", "I do not type it again", "The response follows FHIR, the health-record standard"),
        ("Epidemiologist", "find out if the population changed", "I can review the model in time", "An alert fires when campaign data drifts from the training data")]},
    "retail": {"es": [
        ("Cliente", "encontrar el taladro aunque escriba «talador»", "no irme a otra tienda", "El producto correcto aparece entre los primeros resultados"),
        ("Cajero", "que un doble clic no cobre dos veces", "no pedir disculpas ni anular ventas", "La segunda petición devuelve el mismo pedido"),
        ("Contador", "que cada venta traiga su asiento", "no digitar a fin de mes", "Debe y haber son iguales en cada pedido; si no, no se guarda")],
        "en": [
        ("Customer", "find the drill even if I misspell it", "I do not leave for another store", "The right product appears among the first results"),
        ("Cashier", "a double click not to charge twice", "I do not apologize or void sales", "The second request returns the same order"),
        ("Accountant", "every sale to bring its journal entry", "I do not type at month end", "Debits equal credits on every order; otherwise it is not saved")]},
    "vision": {"es": [
        ("Supervisor vial", "aprobar solo las órdenes urgentes", "decidir rápido lo que importa", "Toda orden P1 espera mi aprobación; las demás se registran solas"),
        ("Jefe de cuadrilla", "saber dónde está la fisura y cuánto mide", "llevar el material justo", "La orden trae ubicación, metros y plazo según el manual"),
        ("Digitador", "no copiar órdenes al sistema antiguo", "evitar errores de tipeo", "El robot las registra y concilia enviadas contra registradas")],
        "en": [
        ("Road supervisor", "approve only urgent orders", "I decide quickly on what matters", "Every P1 order waits for my approval; the rest are recorded on their own"),
        ("Crew lead", "know where the crack is and how long it is", "I bring the right material", "The order carries location, meters and deadline from the manual"),
        ("Data-entry clerk", "stop copying orders into the old system", "typos are avoided", "The robot records them and reconciles sent versus recorded")]},
    "fabrica": {"es": [
        ("Gerente", "ver cuántas entregas fallan y cuánto tarda recuperarse", "invertir donde duele", "El reporte semanal muestra las 4 métricas DORA"),
        ("Líder técnico", "que nadie apruebe su propio trabajo", "no depender de la confianza", "Cada cambio lo revisa un agente distinto de su autor"),
        ("Usuario final", "que una versión rota no me llegue", "seguir trabajando", "Si la versión nueva no responde, vuelve la anterior sola")],
        "en": [
        ("Manager", "see how many deliveries fail and how long recovery takes", "I invest where it hurts", "The weekly report shows the 4 DORA metrics"),
        ("Tech lead", "nobody to approve their own work", "we do not rely on trust", "Every change is reviewed by an agent other than its author"),
        ("End user", "a broken version never to reach me", "I keep working", "If the new version does not respond, the previous one returns on its own")]},
}

# Filas iguales en todos los casos (van al final de la tabla).
COMUNES = {"es": [
    ("Gestión · ágil + cascada (híbrido)", "Ágil para construir: tablero Kanban y entregas por etapa. Cascada para publicar: dev → test → prod, sin saltos.", "ok"),
    ("Entrega en el cliente (Forward Deployed)", "Descubrir el problema, probar con datos, integrar, evaluar, asegurar, publicar y operar. Falta el último paso, medir el valor en uso: eso solo lo da un piloto con usuarios reales.", "ok"),
    ("Herramientas de equipo", "Aquí, el código, la revisión y la publicación viven en GitHub (pull requests y GitHub Actions). En una empresa, el tablero iría en Jira o Azure DevOps y la documentación en Confluence.", "eq")],
    "en": [
    ("Management · agile + waterfall (hybrid)", "Agile to build: Kanban board and staged deliveries. Waterfall to release: dev → test → prod, no skipping.", "ok"),
    ("Delivery at the customer (Forward Deployed)", "Discover the problem, test with data, integrate, evaluate, secure, release and operate. The last step is missing, measuring value in use: only a pilot with real users can provide it.", "ok"),
    ("Team tools", "Here, code, review and release live in GitHub (pull requests and GitHub Actions). In a company, the board would go in Jira or Azure DevOps and the documentation in Confluence.", "eq")]}

# (área, cómo se ve en este caso, estado)
PRACTICAS = {
    "agentes": {"es": [
        ("Arquitectura · hexagonal", "Las reglas no conocen al proveedor: cambiar de Claude a Gemini es configuración.", "ok"),
        ("Backend", "API en FastAPI con validación estricta (Pydantic) y PostgreSQL.", "ok"),
        ("Orquestación de agentes", "LangGraph lleva el flujo y se detiene a esperar la firma humana. LangChain y CrewAI se probaron sobre el mismo caso.", "ok"),
        ("LLMOps · AgentOps", "Cada respuesta deja traza de tokens, costo y tiempo (OpenTelemetry), sin guardar lo que escribió la persona.", "ok"),
        ("Guardrails (barreras de la IA)", "Filtro de inyección de instrucciones, permisos por rol y respuesta con cita obligatoria.", "ok"),
        ("Datos personales (PII)", "DNI, RUC, correo y teléfono se tapan antes de llegar al modelo y a los registros (Presidio).", "ok"),
        ("Cifrado", "Avisos de aprobación firmados (HMAC). Claves de AWS KMS para registros e imágenes, como código.", "dis"),
        ("DevSecOps", "Cada cambio pasa por bandit, pip-audit, gitleaks y Trivy.", "ok"),
        ("Infraestructura como código (IaC)", "Terraform: Google Cloud en producción; Azure y AWS validados, sin desplegar.", "ok")],
        "en": [
        ("Architecture · hexagonal", "The rules do not know the provider: switching from Claude to Gemini is configuration.", "ok"),
        ("Backend", "FastAPI service with strict validation (Pydantic) and PostgreSQL.", "ok"),
        ("Agent orchestration", "LangGraph runs the flow and stops to wait for a human signature. LangChain and CrewAI were tried on the same case.", "ok"),
        ("LLMOps · AgentOps", "Every answer leaves a trace of tokens, cost and time (OpenTelemetry), without storing what the person wrote.", "ok"),
        ("Guardrails", "Prompt-injection filter, role-based permissions and mandatory citation.", "ok"),
        ("Personal data (PII)", "ID, tax number, email and phone are masked before reaching the model and the logs (Presidio).", "ok"),
        ("Encryption", "Signed approval notices (HMAC). AWS KMS keys for logs and images, as code.", "dis"),
        ("DevSecOps", "Every change goes through bandit, pip-audit, gitleaks and Trivy.", "ok"),
        ("Infrastructure as code (IaC)", "Terraform: Google Cloud in production; Azure and AWS validated, not deployed.", "ok")]},
    "lakehouse": {"es": [
        ("Arquitectura · medallón", "Tres capas: datos crudos, limpios y listos para negocio.", "ok"),
        ("DataOps", "Reglas de calidad que detienen el proceso, y dos motores (Spark y dbt) que deben coincidir fila por fila.", "ok"),
        ("MLOps", "MLflow registra cada modelo; solo pasa si supera la compuerta de calidad. La deriva se vigila.", "ok"),
        ("Gobierno de datos", "Catálogo como código (dueño, sensibilidad, permisos) y linaje: de dónde sale cada número.", "ok"),
        ("Datos personales (PII)", "El DNI se convierte en huella irreversible y el correo se tapa antes de la capa limpia.", "ok"),
        ("Business Intelligence", "Tablero de Power BI como código, con 2 páginas. Falta abrirlo en Power BI Desktop.", "dis"),
        ("Cifrado", "Almacenamiento cifrado con clave propia (AWS KMS), como código.", "dis"),
        ("Orquestación", "El flujo completo corrió en Airflow, 7 de 7 tareas. La repetición diaria está programada, sin servidor encendido.", "ok")],
        "en": [
        ("Architecture · medallion", "Three layers: raw data, clean data and business-ready data.", "ok"),
        ("DataOps", "Quality rules that stop the process, and two engines (Spark and dbt) that must match row by row.", "ok"),
        ("MLOps", "MLflow registers every model; it only passes if it clears the quality gate. Drift is monitored.", "ok"),
        ("Data governance", "Catalog as code (owner, sensitivity, permissions) and lineage: where each number comes from.", "ok"),
        ("Personal data (PII)", "The national ID becomes an irreversible fingerprint and the email is masked before the clean layer.", "ok"),
        ("Business Intelligence", "Power BI dashboard as code, with 2 pages. It has yet to be opened in Power BI Desktop.", "dis"),
        ("Encryption", "Storage encrypted with a customer-managed key (AWS KMS), as code.", "dis"),
        ("Orchestration", "The full flow ran in Airflow, 7 of 7 tasks. The daily schedule is defined, with no server kept running.", "ok")]},
    "streaming": {"es": [
        ("Arquitectura · eventos y microservicios", "Tres servicios que no se llaman entre sí: se pasan mensajes por Kafka.", "ok"),
        ("Backend", "Go para recibir, Java con Spring Boot para contar y Node con TypeScript para entregar.", "ok"),
        ("Contrato primero", "El formato del evento tiene versión: las apps viejas siguen funcionando.", "ok"),
        ("LLMOps", "Cada cambio se evalúa con 79 preguntas y se detiene si baja la nota. Otras 24, que nadie usa para ajustar, dan la cifra que se publica.", "ok"),
        ("Orquestación de agentes", "LangGraph reparte entre listas, descubrimiento y soporte; responde con cita (RAG).", "ok"),
        ("Observabilidad · SRE", "Métricas en Prometheus y tablero en Grafana. Objetivo: 95 de cada 100 respuestas en menos de 0,3 s.", "ok"),
        ("Control de calidad (QA)", "Pruebas unitarias en 3 lenguajes, de punta a punta y de carga (k6).", "ok"),
        ("Nube e infraestructura como código", "Terraform: AWS en producción con tope de gasto; Google Cloud (Pub/Sub, BigQuery) validado, sin desplegar.", "ok")],
        "en": [
        ("Architecture · events and microservices", "Three services that never call each other: they pass messages through Kafka.", "ok"),
        ("Backend", "Go to receive, Java with Spring Boot to count and Node with TypeScript to serve.", "ok"),
        ("Contract first", "The event format is versioned: old apps keep working.", "ok"),
        ("LLMOps", "Every change is scored on 79 questions and stops if the score drops. Another 24, never used for tuning, give the published figure.", "ok"),
        ("Agent orchestration", "LangGraph routes between playlists, discovery and support; it answers with a source (RAG).", "ok"),
        ("Observability · SRE", "Prometheus metrics and a Grafana dashboard. Target: 95 of every 100 responses under 0.3 s.", "ok"),
        ("Quality assurance (QA)", "Unit tests in 3 languages, end-to-end and load tests (k6).", "ok"),
        ("Cloud and infrastructure as code", "Terraform: AWS in production with a spending cap; Google Cloud (Pub/Sub, BigQuery) validated, not deployed.", "ok")]},
    "salud": {"es": [
        ("Arquitectura · servicio único", "Una sola API: para este tamaño, dividirla en microservicios solo agregaría costo.", "ok"),
        ("Backend", "FastAPI con validación estricta (Pydantic) y respuesta en FHIR.", "ok"),
        ("MLOps", "El modelo no sale si falla en un grupo de edad; la deriva se mide en cada campaña.", "ok"),
        ("IA responsable", "Mujeres y hombres reciben el mismo trato: la diferencia tiene un tope y bloquea la salida.", "ok"),
        ("Datos personales (PII)", "Si llega un DNI, la API rechaza la petición: el dato nunca se guarda.", "ok"),
        ("Control de calidad (QA)", "Pruebas automáticas del modelo, de la API y de la justicia entre grupos.", "ok"),
        ("DevSecOps", "bandit, pip-audit y Trivy en cada cambio.", "ok"),
        ("Business Intelligence", "Tablero público en Grafana Cloud con datos en BigQuery.", "ok"),
        ("Power BI y avisos", "Tablero de Power BI como código y alerta hacia Power Automate o n8n.", "dis")],
        "en": [
        ("Architecture · single service", "One API: at this size, splitting it into microservices would only add cost.", "ok"),
        ("Backend", "FastAPI with strict validation (Pydantic) and FHIR responses.", "ok"),
        ("MLOps", "The model does not ship if it fails an age group; drift is measured in every campaign.", "ok"),
        ("Responsible AI", "Women and men get the same treatment: the gap has a ceiling and blocks the release.", "ok"),
        ("Personal data (PII)", "If a national ID arrives, the API rejects the request: the data is never stored.", "ok"),
        ("Quality assurance (QA)", "Automated tests of the model, the API and fairness between groups.", "ok"),
        ("DevSecOps", "bandit, pip-audit and Trivy on every change.", "ok"),
        ("Business Intelligence", "Public Grafana Cloud dashboard reading BigQuery.", "ok"),
        ("Power BI and alerts", "Power BI dashboard as code and an alert to Power Automate or n8n.", "dis")]},
    "retail": {"es": [
        ("Arquitectura · microservicios", "Buscador, pedidos y asesor por separado: si uno se cae, los otros siguen.", "ok"),
        ("Frontend", "Angular 22 con TypeScript y RxJS, servido por nginx.", "ok"),
        ("Backend", "Rust para buscar y .NET 10 (C#) para el dinero, con PostgreSQL. Redis es una caché opcional: si se cae, la tienda sigue.", "ok"),
        ("Guardrails (barreras de la IA)", "El asesor no inventa precios: el descuento sale de una tabla con tope y la IA solo redacta.", "ok"),
        ("Control de calidad (QA)", "Pruebas unitarias, compra completa en el navegador (Playwright) y carga (k6).", "ok"),
        ("DevSecOps", "Contraseñas fuera del código; cargo audit, NuGet, npm audit y Trivy en cada cambio.", "ok"),
        ("DataOps", "Debezium copia cada cambio de PostgreSQL a Kafka sin tocar la tienda; se prueba con una compra real en el pipeline.", "ok"),
        ("Almacén analítico", "Snowflake recibe esa copia: escrito en Terraform.", "dis"),
        ("Business Intelligence", "Tablero público en Grafana Cloud con datos en BigQuery.", "ok"),
        ("Power BI", "Modelo como código: ventas, margen, devoluciones y stock.", "dis"),
        ("Automatización", "n8n avisa cuando baja el stock; se prueba con una compra real en el pipeline.", "ok")],
        "en": [
        ("Architecture · microservices", "Search, orders and advisor are separate: if one goes down, the others keep running.", "ok"),
        ("Frontend", "Angular 22 with TypeScript and RxJS, served by nginx.", "ok"),
        ("Backend", "Rust for search and .NET 10 (C#) for money, with PostgreSQL. Redis is an optional cache: if it goes down, the store keeps working.", "ok"),
        ("Guardrails", "The advisor does not invent prices: the discount comes from a capped table and the AI only writes the text.", "ok"),
        ("Quality assurance (QA)", "Unit tests, a full purchase in the browser (Playwright) and load tests (k6).", "ok"),
        ("DevSecOps", "Passwords outside the code; cargo audit, NuGet, npm audit and Trivy on every change.", "ok"),
        ("DataOps", "Debezium copies every PostgreSQL change to Kafka without touching the store; tested with a real purchase in the pipeline.", "ok"),
        ("Analytics warehouse", "Snowflake receives that copy: written in Terraform.", "dis"),
        ("Business Intelligence", "Public Grafana Cloud dashboard reading BigQuery.", "ok"),
        ("Power BI", "Model as code: sales, margin, returns and stock.", "dis"),
        ("Automation", "n8n warns when stock runs low; tested with a real purchase in the pipeline.", "ok")]},
    "vision": {"es": [
        ("Arquitectura · orquestador y subagentes", "Uno coordina y tres hacen: detectar, buscar la norma y redactar.", "ok"),
        ("Backend", "FastAPI con ONNX Runtime, y la misma detección en C++.", "ok"),
        ("MLOps", "Se entrena en GPU y se publica en ONNX; el modelo no pasa si baja de sus métricas mínimas.", "ok"),
        ("Aprobación humana", "Toda orden urgente espera a un supervisor.", "ok"),
        ("RAG y MCP", "El agente busca el plazo en el manual. MCP permite conectar otras herramientas de IA.", "ok"),
        ("Automatización (RPA)", "Un robot con pywinauto registra las órdenes en un sistema antiguo sin API.", "ok"),
        ("Control de calidad (QA)", "Los modelos se miden con fotos que no vieron al entrenar.", "ok"),
        ("DevSecOps", "bandit, pip-audit y Trivy en cada cambio.", "ok")],
        "en": [
        ("Architecture · orchestrator and subagents", "One coordinates and three do the work: detect, look up the standard and write.", "ok"),
        ("Backend", "FastAPI with ONNX Runtime, and the same detection in C++.", "ok"),
        ("MLOps", "Trained on GPU and published in ONNX; the model does not ship below its minimum metrics.", "ok"),
        ("Human approval", "Every urgent order waits for a supervisor.", "ok"),
        ("RAG and MCP", "The agent looks up the deadline in the manual. MCP lets other AI tools connect.", "ok"),
        ("Automation (RPA)", "A pywinauto robot records the orders in an old system that has no API.", "ok"),
        ("Quality assurance (QA)", "Models are measured on photos they did not see in training.", "ok"),
        ("DevSecOps", "bandit, pip-audit and Trivy on every change.", "ok")]},
    "fabrica": {"es": [
        ("Especificación primero (SDD)", "Cada agente recibe un encargo escrito: qué hacer, qué no tocar y cómo se comprueba.", "ok"),
        ("Integración y entrega continuas (CI/CD)", "GitHub Actions prueba, escanea y despliega; vuelve atrás solo si algo falla.", "ok"),
        ("DevSecOps", "Permisos mínimos, acciones fijadas por versión exacta y escaneo de secretos, dependencias e imágenes.", "ok"),
        ("Infraestructura como código (IaC)", "Bicep para Azure y Terraform para AWS, sin claves guardadas (OIDC).", "ok"),
        ("AgentOps", "Una flota de agentes con revisión cruzada: ninguno aprueba lo que escribió.", "ok"),
        ("Medición · DORA", "Frecuencia de entrega, tiempo de cambio, fallas y recuperación, cada semana.", "ok"),
        ("Servicio · ITIL 4", "Cada despliegue es un cambio con registro; cada falla abre un incidente y prepara la reversión.", "ok"),
        ("FinOps", "Presupuesto y alertas de gasto en la nube.", "ok")],
        "en": [
        ("Spec-driven development (SDD)", "Every agent gets a written brief: what to do, what not to touch and how it is checked.", "ok"),
        ("Continuous integration and delivery (CI/CD)", "GitHub Actions tests, scans and deploys; it rolls back on its own if something fails.", "ok"),
        ("DevSecOps", "Least privilege, actions pinned to an exact version, and scanning of secrets, dependencies and images.", "ok"),
        ("Infrastructure as code (IaC)", "Bicep for Azure and Terraform for AWS, with no stored keys (OIDC).", "ok"),
        ("AgentOps", "A fleet of agents with cross-review: none approves what it wrote.", "ok"),
        ("Measurement · DORA", "Delivery frequency, lead time, failures and recovery, every week.", "ok"),
        ("Service · ITIL 4", "Every deployment is a logged change; every failure opens an incident and prepares the revert.", "ok"),
        ("FinOps", "Cloud budget and spending alerts.", "ok")]},
}


def historias(slug: str, lang: str, tabla) -> str:
    """`tabla` es ficha.tabla: se recibe para no importar en círculo."""
    en = lang == "en"
    cab = ["As a", "I want", "So that", "Done when"] if en else ["Como", "Quiero", "Para", "Se acepta cuando"]
    filas = [[f"<b>{a}</b>", b, c, d] for a, b, c, d in HISTORIAS[slug][lang]]
    return f'<h3 class=h3s>{"User stories" if en else "Historias de usuario"}</h3>' + tabla(cab, filas)


def practicas(slug: str, lang: str, tabla) -> str:
    en = lang == "en"
    cab = ["Practice", "How it shows in this case", "Status"] if en else ["Práctica", "Cómo se ve en este caso", "Estado"]
    filas = [[f"<b>{a}</b>", b, f'<span class="{ESTADO[e][0]}">{ESTADO[e][2 if en else 1]}</span>'] for a, b, e in PRACTICAS[slug][lang] + COMUNES[lang]]
    return f'<h3 class=h3s>{"Methods and practices" if en else "Métodos y prácticas"}</h3>' + tabla(cab, filas)
