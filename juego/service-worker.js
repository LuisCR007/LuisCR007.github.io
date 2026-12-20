/**
 * Service worker mínimo: cachea el "app shell" para permitir instalación PWA
 * y un soporte offline básico (cache-first para los archivos propios del
 * juego). No cachea el script de Phaser servido por CDN a propósito, para no
 * fijar una versión obsoleta silenciosamente; requiere red la primera vez.
 */

const CACHE_NAME = 'block-merge-v2';
const APP_SHELL = [
  './',
  './index.html',
  './css/style.css',
  './js/board-logic.js',
  './js/game.js',
  './manifest.json',
  './icons/icon.svg',
  './icons/icon-192.svg',
  './icons/icon-512.svg',
  './icons/icon-maskable.svg'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(APP_SHELL)).catch(() => {
      // Si algún recurso falla (p.ej. entorno de dev distinto), no bloquear la instalación.
    })
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET') return;

  // No interceptar el CDN de Phaser ni otros orígenes externos.
  if (new URL(request.url).origin !== self.location.origin) return;

  event.respondWith(
    caches.match(request).then((cached) => {
      if (cached) return cached;
      return fetch(request)
        .then((response) => {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(request, copy));
          return response;
        })
        .catch(() => cached);
    })
  );
});
