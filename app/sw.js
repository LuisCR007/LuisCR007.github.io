// Primero la red (para tener siempre el ultimo modelo); sin senal, la copia guardada.
const COPIA = "tamizaje", RUTAS = ["/app/", "/app/modelo.json", "/app/riesgo.js", "/app/icono.svg", "/app/app.webmanifest"];
self.addEventListener("install", e => e.waitUntil(caches.open(COPIA).then(c => c.addAll(RUTAS))));
self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin || !RUTAS.includes(url.pathname)) return;
  e.respondWith(fetch(e.request, { signal: AbortSignal.timeout(5000) }).then(async r => {
    if (!r.ok) throw Error(r.status);
    await (await caches.open(COPIA)).put(url.pathname, r.clone());
    return r;
  }).catch(async x => (await caches.match(url.pathname)) || Promise.reject(x)));
});
