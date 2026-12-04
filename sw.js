/* Service worker de Ruta Quisqueya.
   - La página siempre se pide primero a la red, así cada cambio publicado se ve al abrir la app.
     Solo si no hay conexión se muestra la última copia guardada.
   - Fuentes, iconos y librerías se sirven de la copia guardada y se refrescan en segundo plano.
   Cambia VERSION en cada publicación que toque este archivo. */
const VERSION = 'rq-2026-12-04c';
const SHELL = ['./', './index.html', './manifest.webmanifest', './icons/icon-192.png', './icons/icon-512.png', './icons/apple-touch-icon.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)));
});

self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    for (const k of await caches.keys()) if (k !== VERSION && k.startsWith('rq-')) await caches.delete(k); /* no toca la caché de /presentacion/ */
    await self.clients.claim();
  })());
});

/* la página pide activar la versión nueva cuando la persona pulsa «Actualizar» */
self.addEventListener('message', e => { if (e.data === 'skipWaiting') self.skipWaiting(); });

const RUNTIME_HOSTS = ['fonts.googleapis.com', 'fonts.gstatic.com', 'cdnjs.cloudflare.com'];

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.pathname.endsWith('/version.json')) return; /* siempre de la red: dice si hay versión nueva */

  /* /presentacion/ tiene su propio service worker */
  if (url.pathname.includes('/presentacion/')) return;

  if (req.mode === 'navigate') {
    e.respondWith((async () => {
      try {
        const res = await fetch(req, { cache: 'no-store' });
        const c = await caches.open(VERSION);
        c.put('./index.html', res.clone());
        return res;
      } catch (err) {
        return (await caches.match('./index.html')) || (await caches.match('./')) || Response.error();
      }
    })());
    return;
  }

  if (url.origin === location.origin || RUNTIME_HOSTS.includes(url.hostname)) {
    e.respondWith((async () => {
      const c = await caches.open(VERSION);
      const hit = await c.match(req);
      const net = fetch(req).then(res => { if (res.ok || res.type === 'opaque') c.put(req, res.clone()); return res; }).catch(() => hit);
      return hit || net;
    })());
  }
});
