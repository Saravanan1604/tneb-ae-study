// TNPSC AE app – offline support. The shell is saved on install; every picture and data file is saved the first
// time it is opened (or when "Save this unit for offline" is pressed). Data files are refreshed from the network
// when online so new questions arrive; pictures never change, so they come from the cache.
const V = 'tnpsc-app-32';
const SHELL = ['./', 'index.html', 'app.js?v=12', 'manifest.json', 'icon-192.png', 'data/units.json',
  'fonts/stix-two-text-latin-400-normal.woff2', 'fonts/stix-two-text-latin-400-italic.woff2'];
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== V).map(x => caches.delete(x)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  const fresh = /\/data\/|\.js|\.html$|\/$/.test(u.pathname);
  e.respondWith(caches.open(V).then(async c => {
    const hit = await c.match(e.request);
    const net = fetch(e.request).then(r => { if (r.ok) c.put(e.request, r.clone()); return r; });
    if (hit && !fresh) return hit;
    return fresh ? net.catch(() => hit || Response.error()) : net;
  }));
});
