// El mismo calculo que POST /riesgo, dentro del telefono: el promotor trabaja sin senal y las respuestas no salen del equipo.
// tests/test_movil.py compara los dos resultados.
function calcularRiesgo(modelo, perfil) {
  let z = modelo.base;
  for (const [k, [media, escala, peso]] of Object.entries(modelo.numericas)) z += (perfil[k] - media) / escala * peso;
  for (const [k, pesos] of Object.entries(modelo.categoricas)) z += pesos[perfil[k]];
  const p = 1 / (1 + Math.exp(-z)), umbral = modelo.umbrales[perfil.Age <= 39 ? "18-39" : perfil.Age <= 59 ? "40-59" : "60+"];
  return { probabilidad: p, banda: p >= 0.7 ? "alto" : p >= umbral ? "moderado" : "bajo", derivar_a_medicion: p >= umbral };
}
if (typeof module !== "undefined") module.exports = calcularRiesgo;
