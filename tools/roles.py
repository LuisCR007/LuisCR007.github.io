"""Bloque 'Léelo según tu rol' de cada ficha: una frase por lector y tres enlaces a las secciones que le sirven."""
LECTORES = [  # (español, inglés, secciones a las que salta)
    ("Selección y RR. HH.", "Recruiting and HR", ("problema", "resultados", "conclusiones")),
    ("Gerencia y dirección", "Management and executives", ("resultados", "plan", "recomendaciones")),
    ("Liderazgo técnico", "Technical leadership", ("arquitectura", "pruebas", "riesgos")),
]
FRASES = {
    "agentes": {
        "es": ["Demuestra que sé llevar un asistente de IA hasta algo que un comité de riesgo puede firmar, no solo hacer una demo.",
               "Respuestas en minutos con su fuente, y ninguna acción con dinero o datos personales sin la firma de una persona.",
               "Los permisos los decide el código y no el modelo. Una aprobación se consume una sola vez, aunque haya dos servidores a la vez."],
        "en": ["It shows I can take an AI assistant to something a risk committee can sign, not just a demo.",
               "Answers in minutes with their source, and no action involving money or personal data without a person's signature.",
               "Permissions are decided by code, not by the model. An approval is consumed exactly once, even with two servers running."]},
    "lakehouse": {
        "es": ["Demuestra que sé ordenar datos que no cuadran y convertirlos en una alerta que Bienestar puede usar.",
               "Avisa a tiempo a quién apoyar: en el 10 % de mayor riesgo hay 3,8 veces más casos reales que al azar.",
               "La misma tabla se calcula con dos motores (Spark y dbt) y una prueba exige que coincidan fila por fila."],
        "en": ["It shows I can bring order to data that does not add up and turn it into an alert the welfare team can use.",
               "It flags in time who needs support: the top 10% by risk holds 3.8 times more real cases than chance.",
               "The same table is computed by two engines (Spark and dbt) and a test requires them to match row by row."]},
    "streaming": {
        "es": ["Demuestra que sé construir sistemas que responden al instante cuando mucha gente los usa a la vez.",
               "La portada muestra lo que se escucha ahora, y una granja de bots no puede comprar un puesto en el ranking.",
               "Si el conteo se reintenta tras una falla, el número no se duplica ni retrocede. La carga se mide antes de cada paso a producción."],
        "en": ["It shows I can build systems that respond instantly when many people use them at once.",
               "The front page shows what is being played now, and a bot farm cannot buy a spot in the ranking.",
               "If counting is retried after a failure, the number neither doubles nor goes backwards. Load is measured before each move to production."]},
    "salud": {
        "es": ["Demuestra que sé usar IA en un tema sensible con cuidado: sin datos personales y revisando que sea justa.",
               "Con los mismos tensiómetros se encuentra a más personas en riesgo. El costo está a la vista: se mide a 12 de cada 100 personas más.",
               "El modelo no pasa si falla en algún grupo de edad o si trata distinto a mujeres y hombres. Un aviso salta cuando la población cambia."],
        "en": ["It shows I can use AI carefully in a sensitive area: no personal data and checking that it is fair.",
               "The same blood-pressure monitors find more people at risk. The cost is in plain sight: 12 more people out of 100 are measured.",
               "The model does not ship if it fails any age group or treats women and men differently. An alert fires when the population changes."]},
    "retail": {
        "es": ["Demuestra que sé unir la tienda, el almacén y la contabilidad en un solo sistema que no se contradice.",
               "Menos ventas perdidas por una letra mal escrita, y una contabilidad que cuadra todos los días y no solo a fin de mes.",
               "Pedido, asiento y stock se guardan en una sola transacción. Un doble clic no cobra dos veces, y la base de datos lo garantiza."],
        "en": ["It shows I can join the store, the warehouse and the books in one system that does not contradict itself.",
               "Fewer sales lost to a typo, and books that balance every day instead of only at month end.",
               "Order, journal entry and stock are saved in a single transaction. A double click does not charge twice, and the database guarantees it."]},
    "vision": {
        "es": ["Demuestra que sé enseñarle a una cámara a encontrar daños y convertirlos en trabajo para una cuadrilla.",
               "Una mañana de vuelo en vez de semanas a pie, y las órdenes urgentes siempre pasan por un supervisor.",
               "Encuentra las 26 fisuras de prueba. Las falsas alarmas se redujeron con datos de validación, sin tocar los de prueba."],
        "en": ["It shows I can teach a camera to find damage and turn it into work for a crew.",
               "One morning of flight instead of weeks on foot, and urgent orders always go through a supervisor.",
               "It finds all 26 test cracks. False alarms were cut using validation data, without touching the test set."]},
    "fabrica": {
        "es": ["Demuestra cómo dirijo un equipo de agentes de IA: cada trabajo lo revisa otro, nunca su autor.",
               "Más entregas sin más incidentes, y cada semana se mide cuántas fallan y cuánto se tarda en recuperar.",
               "Permisos mínimos, versiones fijadas y vuelta atrás probada con fallas reales, no supuesta."],
        "en": ["It shows how I lead a team of AI agents: every piece of work is reviewed by another one, never by its author.",
               "More deliveries without more incidents, and every week we measure how many fail and how long recovery takes.",
               "Least privilege, pinned versions and rollback proven with real failures, not assumed."]},
}


def bloque(slug: str, lang: str, nombres: dict[str, str]) -> str:
    """HTML del bloque; `nombres` es {id de sección: título en el idioma de la página}."""
    i = 1 if lang == "en" else 0
    tarjetas = "".join(
        f'<div class="rol"><h3>{lector[i]}</h3><p>{frase}</p><p class="ir">' + " · ".join(f'<a href="#{s}">{nombres[s]}</a>' for s in lector[2]) + "</p></div>"
        for lector, frase in zip(LECTORES, FRASES[slug][lang]))
    return f'<h3 class=h3s>{("Léelo según tu rol", "Read it by your role")[i]}</h3><div class="roles">{tarjetas}</div>'
