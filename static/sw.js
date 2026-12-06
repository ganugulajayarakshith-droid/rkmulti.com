/* RK Multi service worker — network-first app shell, cache for offline. */
const VERSION = 'rkmulti-v2';

// Critical app shell: always try the network first so app updates are picked
// up immediately instead of serving a stale HTML/JS/CSS mix (which caused a
// blank Shop tab after updates). Falls back to cache only when offline.
const NETWORK_FIRST = [
  '/',
  '/static/app.js',
  '/static/style.css'
];

// Pre-cache the shell for offline fallback.
const SHELL = [
  '/',
  '/static/app.js',
  '/static/style.css',
  '/static/icon.svg',
  '/manifest.json'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(VERSION)
      .then((cache) => Promise.all(SHELL.map((url) => cache.add(url).catch(() => null))))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== VERSION).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  // Never cache API / docs traffic.
  if (url.pathname.startsWith('/api/') || url.pathname.startsWith('/docs') || url.pathname.startsWith('/openapi')) {
    return;
  }

  // Navigation (HTML) and critical JS/CSS: network-first with cache fallback.
  if (request.mode === 'navigate' || NETWORK_FIRST.indexOf(url.pathname) !== -1) {
    event.respondWith(
      fetch(request)
        .then((res) => {
          const copy = res.clone();
          caches.open(VERSION).then((cache) => cache.put(request, copy));
          return res;
        })
        .catch(() => caches.match(request).then((hit) => hit || caches.match('/')))
    );
    return;
  }

  // Everything else (icons, manifest): stale-while-revalidate.
  event.respondWith(
    caches.match(request).then((cached) => {
      const network = fetch(request)
        .then((res) => {
          if (res && res.status === 200) {
            const copy = res.clone();
            caches.open(VERSION).then((cache) => cache.put(request, copy));
          }
          return res;
        })
        .catch(() => cached);
      return cached || network;
    })
  );
});
