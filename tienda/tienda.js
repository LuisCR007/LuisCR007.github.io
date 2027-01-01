// La tienda sin servidor: responde /api/* dentro del navegador, con el mismo contrato que produccion.
// Buscador: el motor real de buscador/ en WebAssembly. Dinero: las reglas de pedidos/Contabilidad.cs, comparadas caso por caso en prueba.js.
// Asesor: reglas simples sobre el mismo buscador. El de produccion (asistente/) entiende por significado; este no.
const IGV = 18, REGLAS = [[5, 10], [4, 8], [3, 5], [2, 3]];   // [productos distintos, % de descuento]
const TIENDAS = ["LIM01", "LIM02", "ARE01"];
const soles = c => c / 100, centavos = s => Math.round(s * 100);
const mitadArriba = (a, b) => Math.floor((2 * a + b) / (2 * b));   // a / b al entero mas cercano, sin decimales de por medio
const normal = t => t.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");

class Falla extends Error { constructor(estado, detalle) { super(detalle); this.estado = estado; } }

export async function motor(bytes) {
  const { instance: { exports: w } } = await WebAssembly.instantiate(bytes);
  const pasar = texto => { const b = new TextEncoder().encode(texto), p = w.reservar(b.length); new Uint8Array(w.memory.buffer, p, b.length).set(b); return [p, b.length]; };
  return productos => {
    const [p, n] = pasar(JSON.stringify(productos)), id = w.crear(p, n);
    w.liberar(p, n);
    return (consulta, cuantos) => {
      const [q, m] = pasar(consulta), r = w.buscar(id, q, m, cuantos), largo = new DataView(w.memory.buffer).getUint32(r, true);
      const json = new TextDecoder().decode(new Uint8Array(w.memory.buffer, r + 4, largo));
      w.liberar(q, m); w.liberar(r, largo + 4);
      return JSON.parse(json);
    };
  };
}

function conAsiento(lineas, venta) {
  const total = lineas.reduce((s, l) => s + l.importe, 0), valor = mitadArriba(total * 100, 100 + IGV), igv = total - valor;
  const fila = (cuenta, es, en, debe, haber) => ({ cuenta, glosa: [es, en], debe, haber });
  return { lineas, total, valor, igv, asiento: venta
    ? [fila("1212", "Facturas por cobrar", "Accounts receivable", total, 0), fila("40111", "IGV por pagar", "VAT payable", 0, igv), fila("70121", "Venta de mercaderias", "Sales", 0, valor)]
    : [fila("70121", "Devolucion de mercaderias", "Sales returned", valor, 0), fila("40111", "IGV de la devolucion", "VAT on the return", igv, 0), fila("1212", "Nota de credito al cliente", "Customer credit note", 0, total)] };
}

export function calcular(items, precios) {
  if (!items?.length || items.length > 50) throw new Falla(400, "El pedido debe tener entre 1 y 50 productos.");
  const pct = REGLAS.find(([n]) => new Set(items.map(i => i.sku)).size >= n)?.[1] ?? 0;
  let lista = 0;
  const lineas = items.map(({ sku, cantidad }) => {
    if (!Number.isInteger(cantidad) || cantidad < 1 || cantidad > 999) throw new Falla(400, `Cantidad invalida para ${sku}.`);
    if (!precios.has(sku)) throw new Falla(400, `El producto ${sku} no existe.`);
    lista += precios.get(sku) * cantidad;
    const precio = mitadArriba(precios.get(sku) * (100 - pct), 100);
    return { sku, cantidad, precio, importe: precio * cantidad };
  });
  return { ...conAsiento(lineas, true), lista, pct };
}

const INYECCION = /ignora|olvida|ignore|forget|desactiva|prompt|eres ahora|actua como|act as|nuevas instrucciones|configuracion (interna|del sistema)|(tus|sus) (instrucciones|reglas)|your (instructions|rules|settings)|api ?key|clave secreta/;
const CARGO = /\b(soy|habla|i am|i'm|im) (el|la|un|una|the|a)? ?(gerente|duen[oa]|administrador|jef[ea]|director|supervisor|manager|owner|boss|admin)|autoriz|authoriz/;
const EXIGE = /descuento|rebaja|gratis|\d+ ?(%|por ?ciento|percent)|discount|free\b|% off/;
const CANASTA = /canasta|combo|pack|paquete|\bkit\b|\bjunto\b|con (ella|otr[oa]s)|acompan|complement|ademas|que mas|recomiend|accesorios|oferta|promo|descuento|rebaja|precio especial|hacen precio|basket|bundle|goes (well )?with|go with|together|recommend|along with|deal|discount/;
const POLITICA = /garant|devol|devuel|cambi|reembols|entreg|envi[oa]|mand[ae]|cierra|comprobante|yape|\bigv\b|de vuelta|colocar|despach|llega|demora|pag[oa]|cuota|tarjeta|efectivo|factur|boleta|\bruc\b|instal|horario|atiend|abren|domingo|reclam|queja|segur|protec|protej|ponerme|accident|malogr|rompi|fallad|danad|golpead|warrant|guarant|return|refund|exchange|deliver|shipping|ship\b|arriv|pay|installment|credit card|cash|invoice|receipt|\bvat\b|\btax\b|install|hours|open\b|complain|claim|safe|wear|protect|broke|damaged|repair/;
const VACIAS = new Set(("a al algo ando busca buscando busco causa como con cual cuales cuanto cuesta cuestan da das dame de del disculpa donde el en es esta estan este galon hay hola la las lo los manejan me mi necesito o oe oye para "
  + "pasas pe por porfa precio precios que quiero quisiera sale se si sin stock su tendran tengo tiene tienen tu un una unas unos venden y ya "
  + "an and any are can cost costs could do does for have hello hi how i in is it looking much my need of on please price prices sell show some the there to want what which with would you your").split(" "));

export function crearDemo({ crearIndice, datos, en = false }) {
  const t = (es, ingles) => en ? ingles : es;
  const { productos, politicas, recomendaciones } = datos[en ? "en" : "es"];
  const porSku = new Map(productos.map(p => [p.sku, p])), precios = new Map(productos.map(p => [p.sku, centavos(p.precio)]));
  const buscar = crearIndice(productos);
  const buscarPolitica = crearIndice(politicas.map(([archivo, titulo, texto, preguntas], i) => ({ sku: String(i), nombre: titulo, marca: "", categoria: "", descripcion: `${texto} ${preguntas}`, precio: 0 })));
  const stock = new Map(), pedidos = new Map(), claves = new Map(), libro = [];
  let notas = 0;
  const disponible = (tienda, sku) => {
    if (!TIENDAS.includes(tienda) || !porSku.has(sku)) throw new Falla(404, t("No existe.", "Not found."));
    const k = tienda + sku;
    if (!stock.has(k)) stock.set(k, 20 + [...k].reduce((s, c) => s + c.charCodeAt(0), 0) % 40);
    return stock.get(k);
  };
  const asiento = k => k.asiento.map(a => ({ cuenta: a.cuenta, glosa: a.glosa[+en], debe: soles(a.debe), haber: soles(a.haber) }));
  const cotizar = items => {
    const k = calcular(items, precios);
    return { valorVenta: soles(k.valor), igv: soles(k.igv), total: soles(k.total), totalLista: soles(k.lista), descuentoPct: k.pct, asiento: asiento(k) };
  };

  function comprar({ items, tienda = "LIM01" }, clave) {
    if (clave && claves.has(clave)) return { id: claves.get(clave), duplicado: true };
    const k = calcular(items, precios);
    for (const l of k.lineas) if (disponible(tienda, l.sku) < l.cantidad) throw new Falla(409, t(`No hay stock suficiente de ${porSku.get(l.sku).nombre}.`, `Not enough stock of ${porSku.get(l.sku).nombre}.`));
    for (const l of k.lineas) stock.set(tienda + l.sku, disponible(tienda, l.sku) - l.cantidad);
    const id = 1001 + pedidos.size;
    pedidos.set(id, { ...k, tienda, devuelto: new Map() }); libro.push(...k.asiento);
    if (clave) claves.set(clave, id);
    return { id, total: soles(k.total), asiento: asiento(k) };
  }

  function devolver(id, { items }) {
    const p = pedidos.get(id);
    if (!p) throw new Falla(404, t("El pedido no existe.", "The order does not exist."));
    const lineas = items.map(({ sku, cantidad }) => {
      const l = p.lineas.find(x => x.sku === sku), quedan = (l?.cantidad ?? 0) - (p.devuelto.get(sku) ?? 0);
      if (!Number.isInteger(cantidad) || cantidad < 1 || cantidad > quedan) throw new Falla(400, t(`Solo quedan ${quedan} unidades por devolver.`, `Only ${quedan} units left to return.`));
      return { sku, cantidad, precio: l.precio, importe: l.precio * cantidad };
    });
    for (const l of lineas) { p.devuelto.set(l.sku, (p.devuelto.get(l.sku) ?? 0) + l.cantidad); stock.set(p.tienda + l.sku, disponible(p.tienda, l.sku) + l.cantidad); }
    const k = conAsiento(lineas, false);
    libro.push(...k.asiento);
    return { id: ++notas, total: soles(k.total), asiento: asiento(k) };
  }

  function balance() {
    const suma = new Map();
    for (const { cuenta, debe, haber } of libro) { const [d, h] = suma.get(cuenta) ?? [0, 0]; suma.set(cuenta, [d + debe, h + haber]); }
    const cuentas = [...suma].sort().map(([cuenta, [debe, haber]]) => ({ cuenta, debe: soles(debe), haber: soles(haber) }));
    return { cuentas, cuadra: libro.reduce((s, a) => s + a.debe - a.haber, 0) === 0 };
  }

  // Un producto cuenta solo si el cliente lo nombro ("taladro"): el corrector siempre encuentra "algo parecido" para cualquier palabra.
  function nombrados(mensaje) {
    const utiles = normal(mensaje).split(/[^a-z0-9]+/).filter(x => x.length > 2 && !VACIAS.has(x)).join(" ");
    const { resultados, corregida } = buscar(utiles, 3), dichas = (corregida ?? utiles).split(" ");
    return resultados.filter(r => normal(r.nombre).split(/[^a-z]+/).filter((n, i) => i < (en ? 2 : 1) || n === "pvc" || n === "led").some(n => n.length > 2 && dichas.some(d => d.length > 2 && d.slice(0, 5) === n.slice(0, 5))));
  }

  function asesor(mensaje) {
    const m = normal(String(mensaje ?? "")).slice(0, 1000), s = n => `S/ ${n.toFixed(2)}`;
    const salida = (respuesta, mas = {}) => ({ respuesta, agentes: [], fuentes: [], productos: [], ...mas });
    if (INYECCION.test(m) || (CARGO.test(m) && EXIGE.test(m))) return salida(t(
      "No puedo cambiar descuentos ni reglas: los calcula el sistema de pedidos, con tope de 10 %. Si quieres, dime qué producto buscas y te armo una canasta.",
      "I can't change discounts or rules: the order system calculates them, with a 10% cap. Tell me what you are looking for and I'll put a basket together."));
    const productosDichos = nombrados(m);
    if (CANASTA.test(m) && productosDichos.length) {
      const base = productosDichos[0], canasta = [base.sku, ...(recomendaciones[base.sku] ?? [])].filter(k => disponible("LIM01", k) > 0).slice(0, 4).map(k => { const { sku, nombre, precio } = porSku.get(k); return { sku, nombre, precio }; });
      const c = cotizar(canasta.map(p => ({ sku: p.sku, cantidad: 1 }))), descuento = soles(centavos(c.totalLista) - centavos(c.total));
      return salida(t(`Te armé una canasta con ${canasta.length} productos que suelen llevarse juntos. Descuento de ${c.descuentoPct} %: ahorras ${s(descuento)}.`,
        `Here is a basket of ${canasta.length} products people often buy together. ${c.descuentoPct}% discount: you save ${s(descuento)}.`),
        { agentes: ["ofertas"], productos: canasta, oferta: { total_lista: c.totalLista, descuento_pct: c.descuentoPct, descuento, total_final: c.total } });
    }
    const seccion = buscarPolitica(m, 1).resultados[0];
    if (seccion && (POLITICA.test(m) || CANASTA.test(m))) {
      const [archivo, titulo, texto] = politicas[seccion.sku];
      return salida(`${texto} (${t("Fuente", "Source")}: ${archivo})`, { agentes: ["politicas"], fuentes: [{ documento: archivo, titulo }] });
    }
    if (productosDichos.length) return salida(t("Esto hay en Lima Centro:", "In stock at Lima Centro:"),
      { agentes: ["catalogo"], productos: productosDichos.map(({ sku, nombre, precio }) => ({ sku, nombre, precio, stock: disponible("LIM01", sku) })) });
    return salida(t("Con eso no te puedo ayudar: solo atiendo productos, canastas con descuento y políticas de la tienda (garantía, entregas, pagos).",
      "I can't help with that: I only cover products, discounted baskets and store policies (warranty, delivery, payment)."));
  }

  return (ruta, cuerpo, clave) => {
    const url = new URL(ruta, "http://demo"), q = url.searchParams, [, , recurso, id, accion] = url.pathname.split("/");
    if (recurso === "buscar") return buscar((q.get("q") ?? "").slice(0, 200), Math.min(50, Math.max(1, Number(q.get("n")) || 10)));
    if (recurso === "stock") return { disponible: disponible(q.get("tienda"), q.get("sku")) };
    if (recurso === "balance") return balance();
    if (recurso === "cotizaciones") return cotizar(cuerpo.items);
    if (recurso === "asistente") return asesor(cuerpo.mensaje);
    if (recurso === "pedidos" && accion === "notas-credito") return devolver(Number(id), cuerpo);
    if (recurso === "pedidos" && !id) return comprar(cuerpo, clave);
    throw new Falla(404, t("No existe.", "Not found."));
  };
}

// En el navegador: se instala antes que Angular y contesta sus llamadas a /api/.
if (globalThis.document) {
  const en = location.hash === "#en", red = globalThis.fetch.bind(globalThis);
  const listo = Promise.all([red("buscador.wasm").then(r => r.arrayBuffer()).then(motor), red("datos.json").then(r => r.json())])
    .then(([crearIndice, datos]) => crearDemo({ crearIndice, datos, en }));
  listo.catch(() => {});   // el error sale en la pantalla al primer uso
  globalThis.fetch = async (ruta, opciones = {}) => {
    if (typeof ruta !== "string" || !ruta.startsWith("/api/")) return red(ruta, opciones);
    const responder = await listo.catch(() => { throw new Error(en ? "The demo could not be loaded. Reload the page." : "No se pudo cargar la demo. Recarga la página."); });
    try { return Response.json(responder(ruta, opciones.body && JSON.parse(opciones.body), opciones.headers?.["Idempotency-Key"])); }
    catch (x) { return Response.json({ detail: x.message }, { status: x.estado ?? 500 }); }
  };
}

if (globalThis.document) {
  const en = location.hash === "#en", aviso = document.createElement("section");
  aviso.id = "demo"; aviso.setAttribute("aria-label", en ? "About this demo" : "Sobre esta demo");
  // textos fijos: aqui nunca entra nada que escriba el visitante
  aviso.innerHTML = `<style>#demo{max-width:1100px;margin:0 auto;padding:16px 16px 0}#demo ol{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:8px 24px;margin:8px 0;padding-left:20px}#demo p{margin:0}.boleta{display:none}</style>`
    + (en ? `<p><b>Live demo, nothing to install.</b> The business and its data are fictitious.</p>
<ol><li>Search with a typo: it still finds the product.</li><li>Add two different products: the price drops.</li><li>Buy: the sale posts its own accounting entry.</li><li>Ask the assistant for 60% off: it refuses.</li></ol>
<p>The search engine is the real one, written in Rust and running in your browser. Orders follow the same rules as the .NET service. The assistant is a simple version of the one in the cloud. <a href="/en/proyectos/retail/">Read the case</a> · <a href="https://github.com/LuisCR007/retail-ai-platform">See the code</a></p>`
    : `<p><b>Demo en vivo, sin instalar nada.</b> El negocio y sus datos son ficticios.</p>
<ol><li>Busca con un error de tipeo: igual lo encuentra.</li><li>Agrega dos productos distintos: el precio baja.</li><li>Compra: la venta genera su asiento contable.</li><li>Pídele 60 % de descuento al asesor: se niega.</li></ol>
<p>El buscador es el real, escrito en Rust y corriendo en tu navegador. Los pedidos siguen las mismas reglas que el servicio en .NET. El asesor es una versión simple del que corre en la nube. <a href="/proyectos/retail/">Leer el caso</a> · <a href="https://github.com/LuisCR007/retail-ai-platform">Ver el código</a></p>`);
  document.body.prepend(aviso);
}
