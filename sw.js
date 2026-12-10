// Caches the app shell so it opens instantly and works offline.
// Rates are NOT cached here; the page keeps the last values itself.
// Bump VERSION when you change the cached files; the page auto-reloads when a new worker takes over.
const VERSION = 'v19';
const SHELL = ['./', 'index.html', 'manifest.json', 'icon.svg', 'icon-192.png', 'icon-512.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (url.origin !== location.origin) return; // let API calls go straight to the network

  // Network first, so updates show up right away; fall back to the cache when offline.
  e.respondWith(
    // no-cache = always revalidate with the server (cheap ETag check), so updates show on next open
    fetch(e.request.url, {cache: 'no-cache', credentials: 'same-origin'})
      .then(res => {
        const copy = res.clone();
        caches.open(VERSION).then(c => c.put(e.request, copy));
        return res;
      })
      .catch(() => caches.match(e.request).then(r => r || caches.match('index.html')))
  );
});
