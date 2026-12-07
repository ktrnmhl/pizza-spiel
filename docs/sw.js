// Offline-Speicher: legt das Spiel beim ersten Öffnen im Tablet ab.
// Bei jeder neuen Version VERSION hochzählen, damit das iPad die neue Fassung holt.
const VERSION = 'pizza-spiel-v12';
const FILES = ['./', 'index.html', 'manifest.webmanifest', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png'];

// cache: 'reload' umgeht den Browser-Zwischenspeicher, damit wirklich die neue Fassung gespeichert wird
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION)
    .then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' }))))
    .then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  // Das Kuchen-Spiel unter kuchen/ hat seinen eigenen Offline-Speicher
  if (new URL(e.request.url).pathname.includes('/kuchen/')) return;
  // Die Spielseite selbst: erst aus dem Netz (damit Änderungen sofort ankommen), offline aus dem Speicher
  if (e.request.mode === 'navigate') {
    e.respondWith(
      fetch(e.request, { cache: 'no-cache' }).then(res => {
        if (res.ok) { const copy = res.clone(); caches.open(VERSION).then(c => c.put('index.html', copy)); }
        return res;
      }).catch(() => caches.match('index.html').then(hit => hit || caches.match('./')))
    );
    return;
  }
  // Alles andere (Icons, Manifest): erst aus dem Speicher, sonst aus dem Netz
  e.respondWith(
    caches.match(e.request, { ignoreSearch: true }).then(hit => hit || fetch(e.request).then(res => {
      if (res.ok) { const copy = res.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); }
      return res;
    }))
  );
});
